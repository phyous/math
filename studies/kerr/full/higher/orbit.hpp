#pragma once
#include "kernel.hpp"
#ifndef EM
#define EM 11
#endif
constexpr int D1 = EM + 1, V = 24;
int M = 23; // retained velocity order for current l
struct A {
  F c[V][D1][D1];
  A() = default;
  A(int s) { c[0][0][0] = s; }
  A(F s) { c[0][0][0] = s; }
  static A mon(int i, int j, int k, F f = 1) {
    A a;
    a.c[i][j][k] = f;
    return a;
  }
  A &operator+=(const A &b) {
    for (int i = 0; i <= M; i++)
      for (int j = 0; j < D1; j++)
        for (int k = 0; k < D1; k++)
          c[i][j][k] += b.c[i][j][k];
    return *this;
  }
  A &operator-=(const A &b) {
    for (int i = 0; i <= M; i++)
      for (int j = 0; j < D1; j++)
        for (int k = 0; k < D1; k++)
          c[i][j][k] -= b.c[i][j][k];
    return *this;
  }
  friend A operator+(A a, const A &b) { return a += b; }
  friend A operator-(A a, const A &b) { return a -= b; }
  friend A operator*(F s, A a) {
    for (auto &i : a.c)
      for (auto &j : i)
        for (auto &k : j)
          k = s * k;
    return a;
  }
  friend A operator*(const A &a, F s) { return s * a; }
  friend A operator*(const A &a, int s) { return F(s) * a; }
  friend A operator*(int s, const A &a) { return F(s) * a; }
  friend A operator*(const A &a, const A &b) {
    A out;
    for (int j = 0; j <= M; j++)
      for (int h = 0; h < D1; h++)
        for (int k = 0; k < D1; k++) {
          F x = a.c[j][h][k];
          if (!x.a)
            continue;
          for (int s = 0; s <= M - j; s++)
            for (int t = 0; t < D1 - h; t++)
              for (int w = 0; w < D1 - k; w++)
                out.c[j + s][h + t][k + w] += x * b.c[s][t][w];
        }
    return out;
  }
  A shift(int d) const {
    A a;
    for (int i = 0; i + d <= M; i++)
      for (int j = 0; j < D1; j++)
        for (int k = 0; k < D1; k++)
          a.c[i + d][j][k] = c[i][j][k];
    return a;
  }
  A pow(F p) const { // constant 1, differences start in v^2 except for H²
    assert(c[0][0][0] == 1);
    A t = 1, out = 1, f = *this - 1;
    for (int j = 1; j <= M; j++) {
      t = (p + 1 - j) / j * (f * t);
      out += t;
    }
    return out;
  }
  A mean() const {
    A a;
    for (int i = 0; i <= M; i++)
      for (int j = 0; j < D1; j++)
        a.c[i][j][j] = c[i][j][j];
    return a;
  }
  A idt() const {
    A a;
    for (int i = 0; i <= M; i++)
      for (int j = 0; j < D1; j++)
        for (int k = 0; k < D1; k++)
          if (j != k)
            a.c[i][j][k] = c[i][j][k] / (j - k);
    return a;
  }
  A exp0() const { // Euler derivative wrt eccentricity, f has zero constant at all v
    A out = 1;
    for (int d = 1; d <= 2 * EM; d++) {
      for (int j = max(d - EM, 0); j <= min(d, EM); j++) {
        int k = d - j;
        for (int h = 0; h <= j; h++)
          for (int b = 0; b <= k; b++) {
            if (!h && !b)
              continue;
            for (int u = 0; u <= M; u++) {
              F x = c[u][h][b] * (h + b);
              if (!x.a)
                continue;
              for (int i = u; i <= M; i++)
                out.c[i][j][k] += x * out.c[i - u][j - h][k - b];
            }
          }
        for (int i = 0; i <= M; i++)
          out.c[i][j][k] = out.c[i][j][k] / d;
      }
    }
    return out;
  }
};
struct Diag {
  F c[V][D1];
  Diag() = default;
  Diag(F f) { c[0][0] = f; }
  Diag(int f) { c[0][0] = f; }
  Diag(const A &f) {
    for (int i = 0; i <= M; i++)
      for (int j = 0; j < D1; j++)
        c[i][j] = f.c[i][j][j];
  }
  Diag &operator+=(const Diag &b) {
    for (int i = 0; i <= M; i++)
      for (int j = 0; j < D1; j++)
        c[i][j] += b.c[i][j];
    return *this;
  }
  friend Diag operator+(Diag a, const Diag &b) { return a += b; }
  friend Diag operator*(const Diag &f, const Diag &b) {
    Diag z;
    for (int i = 0; i <= M; i++)
      for (int j = 0; j < D1; j++) {
        F c = f.c[i][j];
        if (!c.a)
          continue;
        for (int s = 0; s + i <= M; s++)
          for (int k = 0; k + j < D1; k++)
            z.c[i + s][j + k] += c * b.c[s][k];
      }
    return z;
  }
  Diag powi(int n) const {
    Diag t = 1, b = *this;
    for (; n; n >>= 1, b = b * b)
      if (n & 1)
        t = t * b;
    return t;
  }
  Diag log0() const { // formal log after removing its constant
    Diag d = *this, r, t = 1;
    F g = c[0][0];
    assert(g.a);
    d = d * Diag(F(1) / g);
    d.c[0][0] = 0;
    for (int j = 1; j <= EM + M / 2 + 1; j++) {
      t = d * t;
      r += t * Diag(F(j % 2 ? 1 : -1) / j);
    }
    return r;
  }
};
F Ucoeff[80][5][2 * EM + 1], half = F(1) / 2;
void initU() {
  // u^z (-log u)^r in powers of (h+k)/2, via derivatives of binomial(z,d)
  for (int z = -40; z < 40; z++) {
    auto &c = Ucoeff[z + 40];
    for (int r = 0; r <= 4; r++)
      c[r][0] = F(29).pow(r);
    for (int d = 1; d <= 2 * EM; d++)
      for (int r = 0; r <= 4; r++)
        c[r][d] = ((z + 1 - d) * c[r][d - 1] - (r ? r * c[r - 1][d - 1] : F(0))) / d;
  }
}
A h = A::mon(0, 1, 0), k = A::mon(0, 0, 1), u = 1 + half * (h + k), esq = h * k, s = 1 - esq;
A upow(int p) {
  A out, t = 1;
  for (int i = 0; i <= 2 * EM; i++) {
    if (i)
      t = half * (h + k) * t;
    out += Ucoeff[p + 40][0][i] * t;
  }
  return out;
}
A diagpow(F p) {
  A a = 1;
  for (int j = 1; j <= EM; j++)
    a.c[0][j][j] = a.c[0][j - 1][j - 1] * (j - 1 - p) / j;
  return a;
}
struct Orbit {
  A fr, fp, pt, pp;
  A coeff[3][2]; // even and coefficient of i, where Fourier sines count as imaginary
  Orbit(F q) {
    F q2 = q * q;
    A rt = (1 + A(-4).shift(2) + (4 * s + 2 * q2 * (1 + esq)).shift(4) - (4 * q2 * s).shift(6) +
            (q2 * q2 * (s * s)).shift(8))
               .pow(half);
    A b = 1 - (3 + esq).shift(2);
    A hs = (b + A(q2).shift(2) + (q2 * (1 + 3 * esq)).shift(4) - (2 * q * rt).shift(1)) *
           (b * b - (4 * q2 * (s * s)).shift(6)).pow(-1);
    A H = hs.pow(half), E = (1 - s.shift(2) + (s * s * hs).shift(4)).pow(half);
    A B2 = 1 - ((s + 2 * u) * hs).shift(2), Bi = B2.pow(-half), B = Bi * B2;
    A inv = (1 - 2 * u.shift(2) + q2 * (u * u).shift(4)).pow(-1);
    A proper = upow(-2) * Bi;
    A dt = proper * (E * (1 + q2 * (u * u).shift(4)) - 2 * q * (H * (u * u * u)).shift(5)) * inv;
    A dp = Bi * (H + q * E.shift(1) - 2 * (u * H).shift(2)) * inv;
    A frac = diagpow(-3 * half);
    fr = diagpow(3 * half) * (diagpow(3 * half) * dt.mean()).pow(-1);
    fp = fr * dp.mean();
    pt = dt.idt();
    pp = dp.idt();
    A norm = fr * proper;
    A P0 = E - q * (H * (u * u)).shift(3), P1 = half * ((k - h) * B).shift(1),
      Bsrc = -1 * (H * u).shift(1);
    coeff[0][0] = norm * (P0 * P0 - P1 * P1);
    coeff[0][1] = 2 * norm * P0 * P1;
    coeff[1][0] = norm * Bsrc * P0;
    coeff[1][1] = norm * Bsrc * P1;
    coeff[2][0] = norm * Bsrc * Bsrc;
  }
};
