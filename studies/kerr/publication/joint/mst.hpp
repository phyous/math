#pragma once
#include "jet.hpp"
// Integer-index MST at finite q and kappa. Formal test values for all active constant atoms.
// The real and imaginary parts of each spin polygamma are kept separate.
#ifndef DEPTH
#define DEPTH 34
#endif
struct Radial {
  static constexpr int N = DEPTH;
  int l, m;
  F q, kap;
  J delta, tau, T;
  J f[2 * N + 1];
  Angular ang;
  J ratio, inc, rho;
  J &coef(int n) { return f[n + N]; }
  J rec() {
    J p, z;
    for (int j = N; j >= 0; j--) {
      for (int sign : {1, -1}) {
        int n = j * sign;
        J x = l + n + delta;
        J a =
            I * eps * kap * ((x - 1) * (x - 1) + eps * eps) * (x + 1 - T) / (x + 1) / ((2 * x) + 3);
        J g = -I * eps * kap * ((x + 2) * (x + 2) + eps * eps) * (x + T) / x / (2 * x - 1);
        J b = x * (x + 1) - ang.lam - 2 + eps * eps +
              eps * (eps - m * q) * (1 + (4 + eps * eps) / (x * (x + 1)));
        if (n == 0)
          return b + a * p + g * z;
        if (n > 0)
          coef(n) = p = -g / (b + a * p);
        if (n < 0)
          coef(n) = z = -a / (b + g * z);
      }
    }
    abort();
  }
  J Q(int sign) {
    // Original first ratio of matching sums C_(n,n) / D_(-n,n) relative to n=0.
    J x = (sign == 1 ? J(l) + delta : J(-l - 1) - delta);
    J c = 1, d = 1, A = 1, B = 1;
    for (int n = 1; n <= min(N, 25); n++) {
      A = -A * (2 * x + n) * (x + n - T) * (x + n - 2 + I * eps) /
          ((x + n + T) * (x + n + 2 - I * eps) * n);
      B = -B * (2 * x + 2 - n) * (x + 3 - n + I * eps) / ((x - 1 - n - I * eps) * n);
      c += coef(n * sign) * A;
      d += coef(-n * sign) * B;
    }
    return c / d;
  }
  Radial(int l, int m, F q, F kap, int probe) : l(l), m(m), q(q), kap(kap), ang(l, m, q) {
    assert(q * q + kap * kap == F(1));
    tau = (eps - m * q) / kap;
    T = -I * tau;
    delta = w * w;
    for (int runs = 0; runs < 29; runs++) {
      J r = rec();
      if (r.val() >= 24)
        break;
      assert(r.val() >= 2);
      delta -= r / (2 * l + 1);
    }
    assert(rec().val() >= 23);
    coef(0) = 1;
    for (int j = 2; j <= N; j++)
      for (int d : {1, -1})
        coef(d * j) = coef(d * j) * coef(d * (j - 1));
    for (auto &s : f)
      inc += s;
    // K-/K+ from the gamma sums; include the common A prefactor of R_C.
    J gr = 1;
    for (int j = -l; j <= l; j++)
      gr = gr * (T + j + (j > 0 ? delta : -delta));
    if (!m) {
      gr = gr * (lg(T + delta) - lg(T - delta)).exp0();
    } else if (probe) {
      J a = T - T[0], ex;
      for (int j = 1; j <= 16; j++)
        ex += ((a + delta).pow(j) - (a - delta).pow(j)) *
              (F(probe + 11 * j + m * m) + (probe >= 2 ? I * (probe + 7 * j + m) : F(0))) / fact(j);
      gr = gr * ex.exp0();
    }
    auto gammafac = [&](int k, J d) {
      return (2 * (lg(2 * d) - lg(d - I * eps))).exp0() * gamma0(2 * k + 1, 2 * d) *
             gamma0(2 * k + 2, 2 * d) / (gamma0(k + 3, d - I * eps) * gamma0(k - 1, d - I * eps));
    };
    ratio = gr * gammafac(-l - 1, -delta) / gammafac(l, delta) * Q(-1) / Q(1);
    rho = (((2 * (2 * log2v + logk) - I * pi) * delta).exp0() * ratio * I.pow(-2 * l - 1) *
           F(4 * kap).pow(2 * l + 1))
              .shift(2 * l + 1);
  }
};
