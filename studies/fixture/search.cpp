// Optional witness search. Results may differ across C++ standard libraries.
// Compile with c++ -O3 -std=c++17 search.cpp -o search
// In a scratch folder run ./search 20 142 200 40000
// Verify the stored witnesses separately using check.py.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <random>
using namespace std;
const int N = 32;
mt19937 rng;
int n, v, m, home[N][N];
struct State {
  int opp[N][N] = {}, C[N][N] = {}, score = 0;
  void match(int t, int i, int j) {
    opp[t][i] = j;
    opp[t][j] = i;
  }
  void carry(int i, int j, int s) {
    score += 1 + 2 * s * C[i][j];
    C[i][j] += s;
  }
  void init() {
    for (int t = 0; t < v; t++) {
      int r = (t + 3) % v;
      match(t, v, r);
      home[t][r] = r % 2;
      home[t][v] = 1 - r % 2;
      for (int k = 1; k <= m - 1; k++) {
        int i = (r + k) % v, j = (r + v - k) % v;
        match(t, i, j);
        home[t][i] = k % 2;
        home[t][j] = 1 - k % 2;
      }
    }
    for (int t = 0; t < v; t++)
      for (int i = 0; i < n; i++) {
        carry(opp[t][i], opp[(t + 1) % v][i], 1);
      }
  }
  void dump(string fn) {
    ofstream f(fn);
    for (int t = 0; t < v; t++) {
      for (int i = 0; i < n; i++)
        if (home[t][i])
          f << i + 1 << "-" << opp[t][i] + 1 << " ";
      f << endl;
    }
  }
};
struct Search {
  int avail[N], dest[N][N];
  int g[192][3], l;
  int tries;
  State *S;
  // Assign the most constrained remaining pair to a legal round.
  bool go(int left) {
    if (left == 0)
      return true;
    if (--tries < 0)
      return false;
    int best = 100, mark = 0;
    for (int h = 0; h < left; h++) {
      auto z = g[h];
      int mask = avail[z[0]] & avail[z[1]] & z[2], x = __builtin_popcount(mask);
      if (x < best) {
        best = x;
        mark = h;
        if (x <= 1)
          break;
      }
    }
    if (!best)
      return false;
    swap(g[mark], g[left - 1]);
    int *z = g[left - 1];
    int a = z[0], b = z[1], mask = avail[a] & avail[b] & z[2];
    while (mask) {
      int bit = mask & -mask;
      if (best > 1) {
        int tmask = mask, cnt = rng() % __builtin_popcount(mask);
        while (cnt-- > 0)
          tmask -= tmask & -tmask;
        bit = tmask & -tmask;
      }
      mask ^= bit;
      avail[a] ^= bit;
      avail[b] ^= bit;
      if (go(left - 1)) {
        S->match(__builtin_ctz(bit), a, b);
        return true;
      }
      avail[a] |= bit;
      avail[b] |= bit;
    }
    return false;
  }
  // Repartition games from the masked rounds while keeping the venue table.
  bool move(State &s, int mask) {
    S = &s;
    tries = 600;
    for (int i = 0; i < n; i++)
      avail[i] = mask;
    l = 0;
    for (int t = 0; t < v; t++)
      if (mask >> t & 1)
        for (int i = 0; i < n; i++) {
          int j = s.opp[t][i];
          if (i < j) {
            g[l][0] = i;
            g[l][1] = j;
            g[l][2] = dest[i][j];
            l++;
          }
        }
    shuffle(g, g + l, rng);
    if (!go(l))
      return false;
    s.score = 0;
    for (int i = 0; i < n; i++)
      for (int j = 0; j < n; j++)
        s.C[i][j] = 0;
    for (int i = 0; i < n; i++)
      for (int t = 0; t < v; t++)
        s.carry(s.opp[t][i], s.opp[(t + 1) % v][i], 1);
    return true;
  }
  void init() {
    for (int i = 0; i < n; i++)
      for (int j = 0; j < n; j++) {
        dest[i][j] = 0;
        for (int t = 0; t < v; t++)
          if (home[t][i] != home[t][j])
            dest[i][j] |= 1 << t;
      }
  }
};
int main(int argc, char **argv) {
  if (argc != 5) {
    cerr << "Supply team count, seed, restarts and steps per restart." << endl;
    return 1;
  }
  n = atoi(argv[1]);
  if (n < 6 || n > 20 || n % 2)
    return 2;
  v = n - 1;
  m = n / 2;
  rng.seed(atoi(argv[2]));
  int tries = atoi(argv[3]), len = atoi(argv[4]);
  State init;
  init.init();
  State best = init;
  cout << "initial " << best.score << endl;
  Search search;
  search.init();
  for (int k = 0; k < tries; k++) {
    State s = (k == 0 || rng() % 120 == 0) ? init : best;
    double T0 = k == 0 ? 30 : 0.6 + (rng() % 800) * 0.01;
    int acc = 0;
    for (int it = 0; it < len; it++) {
      double a = 1.0 * it / len, T = T0 * pow(.28 / T0, a);
      int t = rng() % v, mask = 0, w = 2 + rng() % 5;
      int mode = rng() % 4;
      for (int h = 0; h < w; h++) {
        int t2 = mode == 0 ? rng() % v : (t + h) % v;
        mask |= 1 << t2;
      }
      if (mode == 1)
        mask |= 1 << (rng() % v);
      State y = s;
      if (!search.move(y, mask))
        continue;
      if (y.score > s.score &&
          rng() >= 4294967296. * exp((s.score - y.score) / T))
        continue;
      s = y;
      acc++;
      if (s.score < best.score) {
        best = s;
        best.dump("candidate-" + to_string(n) + ".txt");
        cout << k << " " << it << " " << best.score << endl;
      }
    }
    if (k < 15 || k % 10 == 0)
      cout << "k=" << k << " final " << s.score << " acc " << acc << " best "
           << best.score << endl;
  }
}
