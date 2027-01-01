// Exact integer Horner columns for the pinned thermal construction.
// Zero-dependency C++20 std::thread version of compute_quarter_moments.cpp.
// Supports twists 0 (identity), 1 (pi), 2 (2pi/3, Eisenstein), 3 (pi/2, Gaussian).
// Specializes real twists (0, 1) to omit imaginary coordinates and uses dynamic
// work-stealing across all (M, batch) blocks.
// No floating-point arithmetic enters the returned integer total.
#include <algorithm>
#include <array>
#include <atomic>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <thread>
#include <vector>

using I = std::int64_t;
using Wide = __int128_t;

static_assert((-1 >> 5) == -1 && (-32 >> 5) == -1 && (-33 >> 5) == -2,
              "Arithmetic right shift required for floor32");

inline I floor32(I x) { return x >> 5; }

struct Big {
    std::array<std::uint64_t, 4> limbs{};
    Big(int zero = 0) { if (zero) throw std::runtime_error("Nonzero initializer"); }
    Big& operator+=(const Big& other) {
        __uint128_t carry = 0;
        for (int k = 0; k < 4; k++) {
            carry += static_cast<__uint128_t>(limbs[k]) + other.limbs[k];
            limbs[k] = static_cast<std::uint64_t>(carry);
            carry >>= 64;
        }
        if (carry) throw std::runtime_error("256-bit addition overflow");
        return *this;
    }
    std::string str() const {
        auto a = limbs;
        std::string out;
        while (a[0] || a[1] || a[2] || a[3]) {
            __uint128_t rem = 0;
            for (int k = 3; k >= 0; k--) {
                auto x = (rem << 64) + a[k];
                a[k] = static_cast<std::uint64_t>(x / 10);
                rem = x % 10;
            }
            out.push_back('0' + static_cast<int>(rem));
        }
        if (out.empty()) out = "0";
        std::reverse(out.begin(), out.end());
        return out;
    }
};

inline Big widen(Wide x) {
    if (x < 0) throw std::runtime_error("Negative norm total");
    auto u = static_cast<__uint128_t>(x);
    Big b;
    b.limbs[0] = static_cast<std::uint64_t>(u);
    b.limbs[1] = static_cast<std::uint64_t>(u >> 64);
    return b;
}

struct Row {
    int diag;
    int plain_off, plain_len;
    int plus_off, plus_len;
    int minus_off, minus_len;
};

struct Block {
    int m;
    int d;
    std::vector<Row> rows;
    std::vector<int> plain_idx, plus_idx, minus_idx;
    std::vector<int> reps, weights;
    std::vector<int> batch_offsets;
};

template <int TW, int W>
void run_batch_fixed(const Block& B, const std::vector<I>& coeff, int offset, Big& out) {
    const int d = B.d;
    const auto& rows = B.rows;
    const int* plain = B.plain_idx.data();
    const int* plus = B.plus_idx.data();
    const int* minus = B.minus_idx.data();

    if constexpr (TW <= 1) {
        std::vector<I> u(static_cast<std::size_t>(d) * W, 0);
        std::vector<I> y(static_cast<std::size_t>(d) * W, 0);
        for (auto it = coeff.rbegin(); it != coeff.rend(); ++it) {
            for (int i = 0; i < d; i++) {
                const auto& r = rows[i];
                I* __restrict yi = y.data() + static_cast<std::size_t>(i) * W;
                const I* __restrict ui = u.data() + static_cast<std::size_t>(i) * W;
                const I dg = r.diag;
                for (int a = 0; a < W; a++) yi[a] = dg * ui[a];
                for (int p = r.plain_off; p < r.plain_off + r.plain_len; p++) {
                    const I* __restrict uj = u.data() + static_cast<std::size_t>(plain[p]) * W;
                    for (int a = 0; a < W; a++) yi[a] -= 2 * uj[a];
                }
                if constexpr (TW == 1) {
                    for (int p = r.plus_off; p < r.plus_off + r.plus_len; p++) {
                        const I* __restrict uj = u.data() + static_cast<std::size_t>(plus[p]) * W;
                        for (int a = 0; a < W; a++) yi[a] += 2 * uj[a];
                    }
                }
                for (int a = 0; a < W; a++) yi[a] = floor32(yi[a]);
            }
            u.swap(y);
            const I c = *it;
            for (int a = 0; a < W; a++) u[static_cast<std::size_t>(B.reps[offset + a]) * W + a] += c;
        }
        Wide norms[W] = {};
        for (int i = 0; i < d; i++) {
            const I* ui = u.data() + static_cast<std::size_t>(i) * W;
            for (int a = 0; a < W; a++) {
                Wide x = ui[a];
                norms[a] += x * x;
            }
        }
        Big subtotal = 0;
        for (int a = 0; a < W; a++) subtotal += widen(B.weights[offset + a] * norms[a]);
        out = subtotal;
    } else {
        std::vector<I> u(static_cast<std::size_t>(d) * W, 0);
        std::vector<I> v(static_cast<std::size_t>(d) * W, 0);
        std::vector<I> y(static_cast<std::size_t>(d) * W, 0);
        std::vector<I> z(static_cast<std::size_t>(d) * W, 0);
        for (auto it = coeff.rbegin(); it != coeff.rend(); ++it) {
            for (int i = 0; i < d; i++) {
                const auto& r = rows[i];
                I* __restrict yi = y.data() + static_cast<std::size_t>(i) * W;
                I* __restrict zi = z.data() + static_cast<std::size_t>(i) * W;
                const I* __restrict ui = u.data() + static_cast<std::size_t>(i) * W;
                const I* __restrict vi = v.data() + static_cast<std::size_t>(i) * W;
                const I dg = r.diag;
                for (int a = 0; a < W; a++) { yi[a] = dg * ui[a]; zi[a] = dg * vi[a]; }
                for (int p = r.plain_off; p < r.plain_off + r.plain_len; p++) {
                    const std::size_t jb = static_cast<std::size_t>(plain[p]) * W;
                    const I* __restrict uj = u.data() + jb;
                    const I* __restrict vj = v.data() + jb;
                    for (int a = 0; a < W; a++) { yi[a] -= 2 * uj[a]; zi[a] -= 2 * vj[a]; }
                }
                if constexpr (TW == 2) {
                    for (int p = r.plus_off; p < r.plus_off + r.plus_len; p++) {
                        const std::size_t jb = static_cast<std::size_t>(plus[p]) * W;
                        const I* __restrict uj = u.data() + jb;
                        const I* __restrict vj = v.data() + jb;
                        for (int a = 0; a < W; a++) {
                            yi[a] += 2 * vj[a];
                            zi[a] += 2 * vj[a] - 2 * uj[a];
                        }
                    }
                    for (int p = r.minus_off; p < r.minus_off + r.minus_len; p++) {
                        const std::size_t jb = static_cast<std::size_t>(minus[p]) * W;
                        const I* __restrict uj = u.data() + jb;
                        const I* __restrict vj = v.data() + jb;
                        for (int a = 0; a < W; a++) {
                            yi[a] += 2 * uj[a] - 2 * vj[a];
                            zi[a] += 2 * uj[a];
                        }
                    }
                } else if constexpr (TW == 3) {
                    for (int p = r.plus_off; p < r.plus_off + r.plus_len; p++) {
                        const std::size_t jb = static_cast<std::size_t>(plus[p]) * W;
                        const I* __restrict uj = u.data() + jb;
                        const I* __restrict vj = v.data() + jb;
                        for (int a = 0; a < W; a++) { yi[a] += 2 * vj[a]; zi[a] -= 2 * uj[a]; }
                    }
                    for (int p = r.minus_off; p < r.minus_off + r.minus_len; p++) {
                        const std::size_t jb = static_cast<std::size_t>(minus[p]) * W;
                        const I* __restrict uj = u.data() + jb;
                        const I* __restrict vj = v.data() + jb;
                        for (int a = 0; a < W; a++) { yi[a] -= 2 * vj[a]; zi[a] += 2 * uj[a]; }
                    }
                }
                for (int a = 0; a < W; a++) { yi[a] = floor32(yi[a]); zi[a] = floor32(zi[a]); }
            }
            u.swap(y);
            v.swap(z);
            const I c = *it;
            for (int a = 0; a < W; a++) u[static_cast<std::size_t>(B.reps[offset + a]) * W + a] += c;
        }
        Wide norms[W] = {};
        for (int i = 0; i < d; i++) {
            const I* ui = u.data() + static_cast<std::size_t>(i) * W;
            const I* vi = v.data() + static_cast<std::size_t>(i) * W;
            for (int a = 0; a < W; a++) {
                Wide x = ui[a], y0 = vi[a];
                norms[a] += (TW == 3) ? (x * x + y0 * y0) : (x * x - x * y0 + y0 * y0);
            }
        }
        Big subtotal = 0;
        for (int a = 0; a < W; a++) subtotal += widen(B.weights[offset + a] * norms[a]);
        out = subtotal;
    }
}

template <int TW>
void run_batch_dyn(const Block& B, const std::vector<I>& coeff, int offset, int w, Big& out) {
    const int d = B.d;
    const auto& rows = B.rows;
    const int* plain = B.plain_idx.data();
    const int* plus = B.plus_idx.data();
    const int* minus = B.minus_idx.data();

    if constexpr (TW <= 1) {
        std::vector<I> u(static_cast<std::size_t>(d) * w, 0);
        std::vector<I> y(static_cast<std::size_t>(d) * w, 0);
        for (auto it = coeff.rbegin(); it != coeff.rend(); ++it) {
            for (int i = 0; i < d; i++) {
                const auto& r = rows[i];
                I* yi = y.data() + static_cast<std::size_t>(i) * w;
                const I* ui = u.data() + static_cast<std::size_t>(i) * w;
                const I dg = r.diag;
                for (int a = 0; a < w; a++) yi[a] = dg * ui[a];
                for (int p = r.plain_off; p < r.plain_off + r.plain_len; p++) {
                    const I* uj = u.data() + static_cast<std::size_t>(plain[p]) * w;
                    for (int a = 0; a < w; a++) yi[a] -= 2 * uj[a];
                }
                if constexpr (TW == 1) {
                    for (int p = r.plus_off; p < r.plus_off + r.plus_len; p++) {
                        const I* uj = u.data() + static_cast<std::size_t>(plus[p]) * w;
                        for (int a = 0; a < w; a++) yi[a] += 2 * uj[a];
                    }
                }
                for (int a = 0; a < w; a++) yi[a] = floor32(yi[a]);
            }
            u.swap(y);
            const I c = *it;
            for (int a = 0; a < w; a++) u[static_cast<std::size_t>(B.reps[offset + a]) * w + a] += c;
        }
        std::vector<Wide> norms(w, 0);
        for (int i = 0; i < d; i++) {
            const I* ui = u.data() + static_cast<std::size_t>(i) * w;
            for (int a = 0; a < w; a++) {
                Wide x = ui[a];
                norms[a] += x * x;
            }
        }
        Big subtotal = 0;
        for (int a = 0; a < w; a++) subtotal += widen(B.weights[offset + a] * norms[a]);
        out = subtotal;
    } else {
        std::vector<I> u(static_cast<std::size_t>(d) * w, 0);
        std::vector<I> v(static_cast<std::size_t>(d) * w, 0);
        std::vector<I> y(static_cast<std::size_t>(d) * w, 0);
        std::vector<I> z(static_cast<std::size_t>(d) * w, 0);
        for (auto it = coeff.rbegin(); it != coeff.rend(); ++it) {
            for (int i = 0; i < d; i++) {
                const auto& r = rows[i];
                I* yi = y.data() + static_cast<std::size_t>(i) * w;
                I* zi = z.data() + static_cast<std::size_t>(i) * w;
                const I* ui = u.data() + static_cast<std::size_t>(i) * w;
                const I* vi = v.data() + static_cast<std::size_t>(i) * w;
                const I dg = r.diag;
                for (int a = 0; a < w; a++) { yi[a] = dg * ui[a]; zi[a] = dg * vi[a]; }
                for (int p = r.plain_off; p < r.plain_off + r.plain_len; p++) {
                    const std::size_t jb = static_cast<std::size_t>(plain[p]) * w;
                    const I* uj = u.data() + jb;
                    const I* vj = v.data() + jb;
                    for (int a = 0; a < w; a++) { yi[a] -= 2 * uj[a]; zi[a] -= 2 * vj[a]; }
                }
                if constexpr (TW == 2) {
                    for (int p = r.plus_off; p < r.plus_off + r.plus_len; p++) {
                        const std::size_t jb = static_cast<std::size_t>(plus[p]) * w;
                        const I* uj = u.data() + jb;
                        const I* vj = v.data() + jb;
                        for (int a = 0; a < w; a++) {
                            yi[a] += 2 * vj[a];
                            zi[a] += 2 * vj[a] - 2 * uj[a];
                        }
                    }
                    for (int p = r.minus_off; p < r.minus_off + r.minus_len; p++) {
                        const std::size_t jb = static_cast<std::size_t>(minus[p]) * w;
                        const I* uj = u.data() + jb;
                        const I* vj = v.data() + jb;
                        for (int a = 0; a < w; a++) {
                            yi[a] += 2 * uj[a] - 2 * vj[a];
                            zi[a] += 2 * uj[a];
                        }
                    }
                } else if constexpr (TW == 3) {
                    for (int p = r.plus_off; p < r.plus_off + r.plus_len; p++) {
                        const std::size_t jb = static_cast<std::size_t>(plus[p]) * w;
                        const I* uj = u.data() + jb;
                        const I* vj = v.data() + jb;
                        for (int a = 0; a < w; a++) { yi[a] += 2 * vj[a]; zi[a] -= 2 * uj[a]; }
                    }
                    for (int p = r.minus_off; p < r.minus_off + r.minus_len; p++) {
                        const std::size_t jb = static_cast<std::size_t>(minus[p]) * w;
                        const I* uj = u.data() + jb;
                        const I* vj = v.data() + jb;
                        for (int a = 0; a < w; a++) { yi[a] -= 2 * vj[a]; zi[a] += 2 * uj[a]; }
                    }
                }
                for (int a = 0; a < w; a++) { yi[a] = floor32(yi[a]); zi[a] = floor32(zi[a]); }
            }
            u.swap(y);
            v.swap(z);
            const I c = *it;
            for (int a = 0; a < w; a++) u[static_cast<std::size_t>(B.reps[offset + a]) * w + a] += c;
        }
        std::vector<Wide> norms(w, 0);
        for (int i = 0; i < d; i++) {
            const I* ui = u.data() + static_cast<std::size_t>(i) * w;
            const I* vi = v.data() + static_cast<std::size_t>(i) * w;
            for (int a = 0; a < w; a++) {
                Wide x = ui[a], y0 = vi[a];
                norms[a] += (TW == 3) ? (x * x + y0 * y0) : (x * x - x * y0 + y0 * y0);
            }
        }
        Big subtotal = 0;
        for (int a = 0; a < w; a++) subtotal += widen(B.weights[offset + a] * norms[a]);
        out = subtotal;
    }
}

template <int TW>
int run_engine(int n, const std::vector<I>& coeff, int threads, int batch) {
    auto t0 = std::chrono::steady_clock::now();
    std::vector<int> pow3(n + 1, 1);
    for (int j = 1; j <= n; j++) pow3[j] = 3 * pow3[j - 1];
    auto digits = [&](int x) {
        std::vector<int> w(n);
        for (int j = 0; j < n; j++) w[j] = (x / pow3[n - 1 - j]) % 3 - 1;
        return w;
    };
    std::vector<std::vector<int>> raw_blocks(n + 1);
    for (int x = 0; x < pow3[n]; x++) {
        auto w = digits(x);
        int m = 0;
        for (int a : w) m += a;
        if (m >= 0) raw_blocks[m].push_back(x);
    }

    std::vector<Block> blocks(n + 1);
    long long multiplicity = 0;
    int max_row_l1 = 0;

    struct Task { int m; int offset; int w; int out_idx; };
    std::vector<Task> tasks;

    for (int m = 0; m <= n; m++) {
        auto& B = blocks[m];
        B.m = m;
        const auto& words = raw_blocks[m];
        int d = static_cast<int>(words.size());
        B.d = d;
        std::vector<int> lookup(pow3[n], -1);
        for (int i = 0; i < d; i++) lookup[words[i]] = i;
        std::map<int, int> counts;
        B.rows.resize(d);
        for (int i = 0; i < d; i++) {
            auto w = digits(words[i]);
            int rep = words[i];
            for (int rev = 0; rev < 2; rev++) {
                for (int k = 0; k < n; k++) {
                    int code = 0;
                    for (int j = 0; j < n; j++) {
                        int idx = (j + k) % n;
                        if (rev) idx = n - 1 - idx;
                        code = 3 * code + w[idx] + 1;
                    }
                    rep = std::min(rep, code);
                }
            }
            if (lookup[rep] < 0) throw std::runtime_error("Representative block");
            counts[lookup[rep]] += (m == 0 ? 1 : 2);
            int zz = 0;
            for (int j = 0; j < n; j++) zz += w[j] * w[(j + 1) % n];
            auto& r = B.rows[i];
            r.diag = 32 - 3 * n - 2 * zz;
            std::vector<int> pl, ps, ms;
            for (int j = 0; j < n; j++) {
                for (int delta : {-1, 1}) {
                    int k = (j + 1) % n;
                    if (std::abs(w[j] - delta) > 1 || std::abs(w[k] + delta) > 1) continue;
                    int code = words[i] - delta * pow3[n - 1 - j] + delta * pow3[n - 1 - k];
                    int idx = lookup[code];
                    if (idx < 0) throw std::runtime_error("Hop block");
                    int phase = (k == 0 && TW != 0) ? delta : 0;
                    if (phase == -1 && TW == 1) phase = 1;
                    (phase == 0 ? pl : phase == 1 ? ps : ms).push_back(idx);
                }
            }
            r.plain_off = static_cast<int>(B.plain_idx.size());
            r.plain_len = static_cast<int>(pl.size());
            B.plain_idx.insert(B.plain_idx.end(), pl.begin(), pl.end());
            r.plus_off = static_cast<int>(B.plus_idx.size());
            r.plus_len = static_cast<int>(ps.size());
            B.plus_idx.insert(B.plus_idx.end(), ps.begin(), ps.end());
            r.minus_off = static_cast<int>(B.minus_idx.size());
            r.minus_len = static_cast<int>(ms.size());
            B.minus_idx.insert(B.minus_idx.end(), ms.begin(), ms.end());
            int l1u = std::abs(r.diag) + 2 * r.plain_len + 2 * r.plus_len + 4 * r.minus_len;
            int l1v = std::abs(r.diag) + 2 * r.plain_len + 4 * r.plus_len + 2 * r.minus_len;
            max_row_l1 = std::max({max_row_l1, l1u, l1v});
        }
        for (auto [r, wt] : counts) {
            B.reps.push_back(r);
            B.weights.push_back(wt);
            multiplicity += wt;
        }
        for (int off = 0; off < static_cast<int>(B.reps.size()); off += batch) {
            int w = std::min(batch, static_cast<int>(B.reps.size()) - off);
            tasks.push_back({m, off, w, static_cast<int>(tasks.size())});
        }
    }

    // Sort largest-cost tasks first for better load balancing
    std::sort(tasks.begin(), tasks.end(), [&](const Task& a, const Task& b) {
        return static_cast<long long>(blocks[a.m].d) * a.w >
               static_cast<long long>(blocks[b.m].d) * b.w;
    });
    for (int i = 0; i < static_cast<int>(tasks.size()); i++) tasks[i].out_idx = i;

    std::vector<Big> subtotals(tasks.size());
    std::atomic<std::size_t> next_task{0};
    auto worker = [&]() {
        while (true) {
            std::size_t idx = next_task.fetch_add(1, std::memory_order_relaxed);
            if (idx >= tasks.size()) break;
            const auto& t = tasks[idx];
            if (t.w == 8) run_batch_fixed<TW, 8>(blocks[t.m], coeff, t.offset, subtotals[idx]);
            else if (t.w == 16) run_batch_fixed<TW, 16>(blocks[t.m], coeff, t.offset, subtotals[idx]);
            else if (t.w == 32) run_batch_fixed<TW, 32>(blocks[t.m], coeff, t.offset, subtotals[idx]);
            else if (t.w == 64) run_batch_fixed<TW, 64>(blocks[t.m], coeff, t.offset, subtotals[idx]);
            else run_batch_dyn<TW>(blocks[t.m], coeff, t.offset, t.w, subtotals[idx]);
        }
    };

    std::vector<std::thread> pool;
    for (int i = 0; i < threads; i++) pool.emplace_back(worker);
    for (auto& th : pool) th.join();

    Big total = 0;
    for (const auto& s : subtotals) total += s;
    if (multiplicity != pow3[n]) throw std::runtime_error("Multiplicity total");
    double sec = std::chrono::duration<double>(std::chrono::steady_clock::now() - t0).count();
    std::cerr << "n=" << n << " twist=" << TW << " batch=" << batch << " threads=" << threads
              << " tasks=" << tasks.size() << " seconds=" << sec << "\n";
    std::cout << "{\"n\":" << n << ",\"twist\":" << TW
              << ",\"total\":\"" << total.str()
              << "\",\"multiplicity_sum\":" << multiplicity
              << ",\"maximum_coordinate_row_l1\":" << max_row_l1 << "}\n";
    return 0;
}

int main(int argc, char** argv) {
    if (argc < 5 || argc > 6) {
        std::cerr << "usage: engine LENGTH TWIST COEFFICIENTS THREADS [BATCH]\n";
        return 2;
    }
    int n = std::stoi(argv[1]);
    int tw = std::stoi(argv[2]);
    int threads = std::stoi(argv[4]);
    int batch = (argc == 6) ? std::stoi(argv[5]) : 32;
    if (n < 4 || n > 12 || tw < 0 || tw > 3 || threads < 1 || threads > 32) return 2;
    std::ifstream input(argv[3]);
    std::vector<I> coeff;
    I c;
    while (input >> c) {
        if (c < 0 || c > (I(1) << 55)) return 2;
        coeff.push_back(c);
    }
    if (coeff.empty()) return 2;
    switch (tw) {
        case 0: return run_engine<0>(n, coeff, threads, batch);
        case 1: return run_engine<1>(n, coeff, threads, batch);
        case 2: return run_engine<2>(n, coeff, threads, batch);
        case 3: return run_engine<3>(n, coeff, threads, batch);
    }
    return 2;
}
