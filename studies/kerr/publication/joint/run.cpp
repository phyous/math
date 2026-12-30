#include "flux.hpp"
int main(int argc, char **argv) {
  initU();
  int start = argc > 1 ? atoi(argv[1]) : 2, stop = argc > 2 ? atoi(argv[2]) : 24;
  int t = argc > 3 ? atoi(argv[3]) : 3, probe = argc > 4 ? atoi(argv[4]) : 0;
  assert(t > 1 || t < -1);
  F q = F(2 * t) / (1 + t * t), kap = F(t * t - 1) / (1 + t * t);
  Orbit o(q);
  Diag total;
  for (int l = start; l <= stop; l++) {
    auto begin = clock();
    for (int m = 0; m <= l; m++)
      total += sector(l, m, q, kap, o, probe);
    cerr << "l " << l << " dt " << double(clock() - begin) / CLOCKS_PER_SEC << endl;
  }
  total = total * Diag(diagpow(-3 * half));
  cout << P << " " << t << " " << probe << " " << EM << endl;
  precession = precession * Diag(diagpow(-3 * half));
  angular = angular * Diag(diagpow(-3 * half));
  angularSlow = angularSlow * Diag(diagpow(-3 * half));
  for (auto &obs : {total, precession, angular, angularSlow})
    for (auto &x : obs.c) {
      for (F z : x)
        cout << z << " ";
      cout << endl;
    }
}
