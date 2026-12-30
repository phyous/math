#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <iostream>
#include <map>
#include <tuple>
#include <vector>
using namespace std;
#ifndef PRIME
#define PRIME 998244353
#endif
using i64 = long long;
constexpr int P = PRIME;
struct F {
  int a;
  F() : a(0) {}
  F(i64 i) : a((i % P + P) % P) {}
  static F raw(int a) {
    F f;
    f.a = a;
    return f;
  }
  F operator-() const { return raw(a ? P - a : 0); }
  F &operator+=(F b) {
    a += b.a;
    if (a >= P)
      a -= P;
    return *this;
  }
  F &operator-=(F b) {
    a -= b.a;
    if (a < 0)
      a += P;
    return *this;
  }
  friend F operator+(F a, F b) { return a += b; }
  friend F operator-(F a, F b) { return a -= b; }
  friend F operator*(F a, F b) { return raw(i64(a.a) * b.a % P); }
  F pow(int i) const {
    if (i < 0) {
      assert(a);
      return pow(P - 1 + i);
    }
    F c = 1, b = *this;
    for (; i; i >>= 1, b = b * b)
      if (i & 1)
        c = c * b;
    return c;
  }
  friend F operator/(F a, F b) { return a * b.pow(-1); }
  friend bool operator==(F a, F b) { return a.a == b.a; }
  friend ostream &operator<<(ostream &os, F b) { return os << b.a; }
};
F sqrtminus() {
  for (int k = 2; k < 100; k++) {
    F x = F(k).pow((P - 1) / 4);
    if (x * x == F(-1))
      return x;
  }
  abort();
}
F I = sqrtminus();
F fact(int n) {
  F a = 1;
  for (int i = 2; i <= n; i++)
    a = a * i;
  return a;
}
#ifndef JMAX
#define JMAX 38
#endif
constexpr int HI = JMAX, LO = -10;
struct J {
  F c[HI - LO + 1];
  J() = default;
  J(int k) { (*this)[0] = k; }
  J(F k) { (*this)[0] = k; }
  F &operator[](int j) {
    assert(j >= LO && j <= HI);
    return c[j - LO];
  }
  F operator[](int j) const { return j < LO || j > HI ? F(0) : c[j - LO]; }
  int val() const {
    for (int j = LO; j <= HI; j++)
      if ((*this)[j].a)
        return j;
    return HI + 1;
  }
  int deg() const {
    for (int j = HI; j >= LO; j--)
      if ((*this)[j].a)
        return j;
    return LO - 1;
  }
  J operator-() const {
    J out;
    for (int j = LO; j <= HI; j++)
      out[j] = -(*this)[j];
    return out;
  }
  J &operator+=(const J &b) {
    for (int j = LO; j <= HI; j++)
      (*this)[j] += b[j];
    return *this;
  }
  J &operator-=(const J &b) {
    for (int j = LO; j <= HI; j++)
      (*this)[j] -= b[j];
    return *this;
  }
  friend J operator+(J a, const J &b) { return a += b; }
  friend J operator-(J a, const J &b) { return a -= b; }
  friend J operator*(const J &a, const J &b) {
    J z;
    int end = b.deg(), start = b.val();
    for (int j = a.val(); j <= HI; j++)
      if (a[j].a)
        for (int k = max(start, LO - j); k <= min(HI - j, end); k++)
          z[j + k] += a[j] * b[k];
    return z;
  }
  J shift(int x) const {
    J c;
    for (int i = LO; i <= HI; i++)
      c[i] = (*this)[i - x];
    return c;
  }
  J inv() const {
    int v = val();
    assert(v <= -LO);
    F iv = F(1) / (*this)[v];
    J c;
    c[-v] = iv;
    for (int j = 1; j - v <= HI; j++) {
      F s;
      for (int k = 1; k <= j && v + k <= HI; k++)
        s += (*this)[v + k] * c[j - v - k];
      c[j - v] = -iv * s;
    }
    return c;
  }
  friend J operator/(const J &a, const J &b) { return a * b.inv(); }
  J pow(int k) const {
    if (k < 0)
      return inv().pow(-k);
    J c = 1, b = *this;
    for (; k; k >>= 1, b = b * b)
      if (k & 1)
        c = c * b;
    return c;
  }
  J exp0() const {
    assert(val() > 0);
    J c = 1;
    for (int j = 1; j <= HI; j++) {
      F s;
      for (int i = 1; i <= j; i++)
        s += (*this)[i] * i * c[j - i];
      c[j] = s / j;
    }
    return c;
  }
  friend ostream &operator<<(ostream &os, const J &a) {
    for (int i = LO; i <= min(HI, 10); i++)
      if (a[i].a)
        os << " " << i << "=" << a[i];
    return os;
  }
};
J w = J(1).shift(1), eps = 2 * w;
J rise(J a, int n) {
  J p = 1;
  for (int k = 0; k < n; k++)
    p = p * (a + k);
  return p;
}
J gamma0(int n, J d) { return n >= 1 ? rise(1 + d, n - 1) : rise(n + d, 1 - n).inv(); }
F normC(int j, int m) { return F((j * j - m * m) * (j * j - 4)) / (j * j * (4 * j * j - 1)); }
struct Angular {
  // In the spherical basis scaled by its chain of cos(theta) couplings.
  // S_j component normalized by g_j with g_l=1, g_{j+1}=g_j*C_{j+1}.
  static constexpr int B = 42;
  using Vec = array<J, B>;
  J lam;
  Vec y;
  int l, m, low;
  Vec cosx(const Vec &u) {
    Vec v;
    for (int j = low; j < B - 1; j++)
      v[j] = u[j - 1] + u[j] * F(2 * m) / (j * (j + 1)) + u[j + 1] * normC(j + 1, m);
    return v;
  }
  Angular(int l, int m, F q) : l(l), m(m), low(max(2, m)) {
    J c = w * q;
    y[l] = 1;
    J dl;
    for (int k = 1; k <= min(24, HI); k++) {
      Vec f = cosx(y), g = cosx(f);
      for (int j = low; j < B - 1; j++)
        f[j] = 4 * c * f[j] + c * c * g[j];
      dl[k] = -f[l][k];
      for (int j = low; j < B - 1; j++)
        if (j != l)
          y[j][k] = (f[j] + dl * y[j])[k] / (j * (j + 1) - l * (l + 1));
    }
    lam = l * (l + 1) - 2 + dl + c * c - 2 * m * c;
  }
};

// Formal substitution homomorphism on the expansion, independent of spin.
// The phase exp(i epsilon log epsilon) drops out in the flux.
F pi = 13, eg = 17, logk = 23, log2v = 37;
F logint(int j) {
  F r;
  for (int a = 2; a <= j; a++)
    while (j % a == 0) {
      j /= a;
      r += a + 35;
    }
  return r;
}
J lg(J z) {
  J p = pi * pi;
  J coeff[] = {0,
               -eg,
               p / 6,
               19,
               p.pow(2) / 90,
               31,
               p.pow(3) / 945,
               41,
               p.pow(4) / 9450,
               43,
               p.pow(5) / 93555,
               47,
               691 * p.pow(6) / 638512875,
               53,
               2 * p.pow(7) / 18243225,
               59,
               3617 * p.pow(8) / F(325641566250LL)};
  J t;
  for (int j = 16; j >= 1; j--)
    t = (t + coeff[j] * (j > 1 && j % 2 ? -1 : 1) / j) * z;
  return t;
}
