// Running empirical Lorenz statistics for a discrete magnitude grid.
// No input files or network calls. Build as a shared library as in check.py.
#include <algorithm>
#include <cmath>
#include <vector>

struct Mass {
    int n = 0;
    double energy = 0.;
};

struct State {
    const int levels;
    int mask = 1;
    const double* unit;
    int n = 0;
    double sum = 0., pairs = 0.;
    std::vector<Mass> tree;

    State(int levels, const double* unit)
        : levels(levels), unit(unit), tree(levels + 1) {
        while (2 * mask <= levels) mask *= 2;
    }
    void clear() {
        std::fill(tree.begin(), tree.end(), Mass{});
        n = 0;
        sum = pairs = 0;
    }
    void append(int k) {
        // Contribution to the unordered pairwise absolute difference.
        double x = unit[k];
        int left = 0;
        double low = 0;
        for (int i = k; i; i -= i & -i) {
            left += tree[i].n;
            low += tree[i].energy;
        }
        pairs += x * (2 * left - n) + sum - 2 * low;
        for (int i = k + 1; i <= levels; i += i & -i) {
            ++tree[i].n;
            tree[i].energy += x;
        }
        ++n;
        sum += x;
    }
    double gini() const {
        return n < 2 ? 0 : std::max(0., pairs / (n * sum));
    }
    double kolkata() const {
        if (n < 2) return .5;
        // Locate the segment where cumulative population plus cumulative
        // energy fraction reaches one, then interpolate within a tied group.
        int lo = 0, count = 0;
        double energy = 0;
        for (int step = mask; step; step >>= 1) {
            int i = lo + step;
            if (i > levels) continue;
            int size = count + tree[i].n;
            double total = energy + tree[i].energy;
            if (size * sum + total * n < n * sum) {
                count = size;
                energy = total;
                lo = i;
            }
        }
        if (lo == levels) return 1;
        return (sum - energy + count * unit[lo]) / (sum + n * unit[lo]);
    }
};

extern "C" void dynamic_scores(int n, int levels, int reset,
        const int* index, const double* unit, double* g, double* k, double* age) {
    State state(levels, unit);
    for (int i = 0; i < n; ++i) {
        const int a = index[i];
        age[i] = state.n;
        state.append(a);
        g[i] = state.gini();
        k[i] = state.kolkata();
        if (a >= reset) state.clear();
    }
}
