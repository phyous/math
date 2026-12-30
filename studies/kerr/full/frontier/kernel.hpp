#pragma once
#include "mst.hpp"
// Y=M/r, X=omega*r, M=1. Keep independent log r and log omega, no expansion in spin.
int cutoff = 41;
using Key = array<int, 4>;
struct Poly : map<Key, F> {
  void add(int y, int x, int r, int o, F c) {
    if (!c.a || 2 * y + x > cutoff)
      return;
    Key key = {y, x, r, o};
    auto &p = (*this)[key];
    p += c;
    if (!p.a)
      erase(key);
  }
  Poly() = default;
  Poly(F v) { add(0, 0, 0, 0, v); }
  Poly(int v) { add(0, 0, 0, 0, v); }
  static Poly M(int y, int x, F c = 1) {
    Poly f;
    f.add(y, x, 0, 0, c);
    return f;
  }
  Poly &operator+=(const Poly &b) {
    for (auto &e : b)
      add(e.first[0], e.first[1], e.first[2], e.first[3], e.second);
    return *this;
  }
  Poly &operator-=(const Poly &b) {
    for (auto &e : b)
      add(e.first[0], e.first[1], e.first[2], e.first[3], -e.second);
    return *this;
  }
  friend Poly operator+(Poly a, const Poly &b) { return a += b; }
  friend Poly operator-(Poly a, const Poly &b) { return a -= b; }
  friend Poly operator*(const Poly &a, const Poly &b) {
    Poly t;
    for (auto &[p, c] : a)
      for (auto &[q, d] : b)
        t.add(p[0] + q[0], p[1] + q[1], p[2] + q[2], p[3] + q[3], c * d);
    return t;
  }
  Poly dr(int l) const {
    Poly t;
    for (auto &[p, c] : *this) {
      auto [y, x, r, o] = p;
      t.add(y, x, r, o, (l + 2 + x - y) * c);
      if (r)
        t.add(y, x, r - 1, o, r * c);
    }
    return t;
  }
  static Poly jet(const J &j) {
    Poly p;
    for (int i = 0; i <= 13; i++)
      p.add(i, i, 0, 0, j[i]);
    return p;
  }
  void dump(int count = 10) const {
    for (auto &[p, c] : *this)
      if (count-- > 0)
        cerr << "y=" << p[0] << " x=" << p[1] << " r=" << p[2] << " o=" << p[3] << " c=" << c
             << endl;
  }
};
Poly Y = Poly::M(1, 0), X = Poly::M(0, 1);
Poly kernel(Radial &s, bool both = true) {
  int l = s.l, m = s.m, L = 2 * l + 1;
  F q = s.q, kap = s.kap;
  Poly result;
  for (int sign : {1, -1}) {
    if (sign < 0 && (!both || l > 11))
      continue;
    int base = sign > 0 ? l : -l - 1;
    J d = sign * s.delta, eta = base + d;
    // Power z^k of shifted variable, grouped by k before changing to X,Y.
    J weight = (sign > 0 ? J(1) : (s.ratio * (2 * kap).pow(L)).shift(L)) * fact(2 * l + 1) /
               fact(l - 2) / s.inc;
    J expoIncident = (s.delta + I * eps) * log2v + (eps - I * s.delta) * pi / 2;
    J expoBranch = sign > 0 ? J(0) : 2 * s.delta * (log2v + logk);
    weight = weight * (expoIncident + expoBranch + lg(d - I * eps) - lg(2 * d)).exp0();
    map<int, J> coeff;
    for (int n = -min(s.N, 29); n <= min(s.N, 19); n++) {
      int kn = n + (sign < 0 ? -L : 0);
      J g = weight * s.coef(n * sign) * (-2 * I).pow(n) * gamma0(n + base - 1, d - I * eps);
      for (int j = 0; j <= 66; j++) {
        int k = kn + j;
        if (3 * g.val() + k > cutoff || g.val() > HI)
          break;
        int den = 2 * n + 2 * base + 2 + j;
        J recip = den >= 1 ? rise(1 + 2 * d, den - 1).inv() : rise(den + 2 * d, 1 - den);
        coeff[k] += g * recip;
        g = g * (2 * I) * (eta + n + j + 3 + I * eps) / (j + 1);
      }
    }
    // Translation from r-r_minus to r and both logarithmic power factors.
    J R = (2 - I * eps / 2 + s.T / 2);
    F rp = 1 + kap, rm = 1 - kap;
    for (auto &[k, C] : coeff) {
      if (3 * C.val() + k > cutoff)
        continue;
      J S = l + k + d + I * eps / 2 - s.T / 2;
      // (1-rp Y)^R(1-rm Y)^S
      J a = 1, prev = 0;
      for (int j = 0; j <= 26 && 2 * j + k + 3 * C.val() <= cutoff; j++) {
        J core = C * a;
        for (int h = 0; h <= 7; h++) {
          J ch = core;
          if (ch.val() * 3 + k + 2 * j > cutoff)
            break;
          for (int r = 0; r <= 8; r++) {
            J ck = ch;
            for (int o = 0; o <= 8; o++) {
              if (ck.val() * 3 + k + 2 * j > cutoff)
                break;
              for (int i = ck.val(); 3 * i + k + 2 * j <= cutoff && i <= HI; i++)
                result.add(i + j, k + i, r, o, ck[i]);
              ck = ck * s.delta * (1 + 2 * h) / (o + 1);
            }
            ch = ch * d / (r + 1);
          }
          core = -core * s.rho;
        }
        J next = ((2 * j - rp * R - rm * S) * a + q * q * (R + S - (j - 1)) * prev) / (j + 1);
        prev = a;
        a = next;
      }
    }
  }
  Poly expo;
  for (int k = 0; k <= cutoff; k++)
    expo.add(0, k, 0, 0, (-I).pow(k) / fact(k));
  result = result * expo;
  return result;
}
void validate(Radial &s, const Poly &R) {
  auto q = s.q;
  int m = s.m, l = s.l;
  Poly D = 1 - 2 * Y + q * q * Y * Y, K = X * (1 + q * q * Y * Y) - m * q * Y;
  auto rd = R.dr(l);
  auto res = D * D * (rd.dr(l) - rd) - 2 * (1 - Y) * D * rd +
             (K * K + 4 * I * (1 - Y) * K - 8 * I * X * D - Poly::jet(s.ang.lam) * D) * R;
  if (!res.empty()) {
    res.dump();
    abort();
  }
  assert(R.at({0, 0, 0, 0}) == 1);
  for (auto &[p, c] : R)
    if (p[0] < 0 || p[1] < 0) {
      R.dump();
      abort();
    }
}
