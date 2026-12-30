// Bond percolation on a free-edged Mobius strip. C++17.
// Edges carry signed seam-crossing numbers. The gcd of cycle values
// gives the winding subgroup of a connected component.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <random>
#include <vector>
using namespace std;

struct Strip {
    vector<int> parent, displacement, winding;
    explicit Strip(int n) : parent(n), displacement(n), winding(n) {}

    void reset() {
        fill(parent.begin(), parent.end(), -1);
        fill(displacement.begin(), displacement.end(), 0);
        fill(winding.begin(), winding.end(), 0);
    }

    int find(int a) {
        if (parent[a] < 0) return a;
        int b = parent[a], r = find(b);
        displacement[a] += displacement[b];
        return parent[a] = r;
    }

    void connect(int a, int b, int step) {
        int x = find(a), y = find(b);
        int delta = displacement[b] - displacement[a] - step;
        if (x == y) {
            if (delta) winding[x] = gcd(winding[x], abs(delta));
            return;
        }
        if (parent[x] < parent[y]) {
            swap(x,y);
            delta = -delta;
        }
        parent[y] += parent[x];
        parent[x] = y;
        displacement[x] = delta;
        winding[y] = gcd(winding[y], winding[x]);
    }

    int count() const {
        int total = 0, singles = 0;
        for (int i = 0; i < (int)parent.size(); ++i) {
            if (parent[i] >= 0 || !winding[i]) continue;
            assert(winding[i] == 1 || winding[i] == 2);
            total += winding[i];
            singles += (winding[i] == 1);
        }
        assert(singles <= 1);
        return total;
    }

    template<class Bit> int trial(int w, int l, Bit& next) {
        reset();
        for (int x = 0; x < l; ++x) {
            for (int y = 0; y < w; ++y) {
                int a = x*w + y;
                if (y+1 < w && next()) connect(a, a+1, 0);
                if (next()) {
                    if (x+1 < l) connect(a,a+w,0);
                    else connect(a,w-1-y,1);
                }
            }
        }
        return count();
    }
};

int main() {
    cout << "mode,width,length,trials,N0,N1,N2,N3,N4,N5,N6,N7plus\n";
    for (int w : {2,3,64,128}) {
        for (int r : {1,2,4,8}) {
            int l = w/r;
            bool exact = w <= 3;
            if (exact && r>1) continue;
            int trials = exact ? 1 << ((2*w-1)*l) : 50000;
            mt19937_64 rng(967657421ULL + 1000*w + l);
            Strip state(w*l);
            array<int,8> counts{};
            uint64_t bits=0;
            int available=0;
            for (int i=0; i<trials; ++i) {
                if (exact) { bits=i; available=64; }
                auto next = [&]() {
                    if (available == 0) { bits = rng(); available = 64; }
                    bool b = bits & 1;
                    bits >>= 1;
                    --available;
                    return b;
                };
                int n = state.trial(w,l,next);
                ++counts[min(n,7)];
            }
            cout << (exact ? "exact" : "mc") << ',' << w << ',' << l << ',' << trials;
            for (int n : counts) cout << ',' << n;
            cout << '\n' << flush;
        }
    }
}
