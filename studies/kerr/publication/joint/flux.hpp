#pragma once
#include "orbit.hpp"
// Polynomial in X,Y and logarithms multiplying P², PB or B².
struct Source {
  Poly src[3];
  J norm;
  Source(int l, int m, F q, F kap, int probe, bool both = true) {
    Radial s(l, m, q, kap, probe);
    auto R = kernel(s, both);
    if (both)
      validate(s, R);
    int j0 = max(m, 2);
    F sigma =
        F(32) * fact(2 * j0 + 1) / (5 * F(2).pow(2 * j0 + 1) * fact(abs(m - 2)) * fact(m + 2));
    F g = 1, v = 1, d = min(m, 2), old = 0, od = 0;
    J S, Sp, sq;
    for (int j = j0; j < min(41, l + 17); j++) {
      const J &c = s.ang.y[j];
      S += v * c;
      Sp += d * c;
      sq += g * c * c;
      F b = F(2 * m) / (j * (j + 1));
      F next = -b * v - normC(j, m) * old, nd = v - b * d - normC(j, m) * od;
      old = v;
      od = d;
      v = next;
      d = nd;
      g = g * normC(j + 1, m);
    }
    F sc = F(4) * F(2).pow(l) * fact(l - 2) / fact(2 * l + 1) * F(15) / 2;
    norm = (sc * sc * sigma) / sq;
    J c = q * w;
    Poly az = Poly::jet(S);
    Poly H = Poly::jet((c - m) * S - Sp);
    Poly G = Poly::jet((2 * (c - m) * (c - m) - s.ang.lam) * S + 2 * (m - c) * Sp);
    Poly K = X * (1 + q * q * Y * Y) - m * q * Y, inv = 1;
    for (int i = 0; i <= 22; i++)
      inv = 1 + (2 * Y - q * q * Y * Y) * inv;
    auto deriv = [&](const Poly &f) { return f.dr(l) - I * K * inv * f; };
    Poly dr = deriv(R);
    src[0] = F(1) / 12 * inv * inv * (G - 2 * I * q * Y * H) * R;
    src[1] = -I / 6 * inv * H * (dr - 2 * R);
    src[2] = -F(1) / 12 * az * (deriv(dr) - 3 * dr);
  }
};
struct Wts {
  Diag b[3][2 * EM + 1];
  Wts(const Source &src, int l, int m, int n, const Diag &freq) {
    Diag wp[46], logd[9];
    wp[0] = 1;
    for (int i = 1; i <= M; i++)
      wp[i] = freq * wp[i - 1];
    logd[0] = 1;
    {
      Diag lead = freq;
      if (m + n == 0) {
        for (int i = 0; i + 2 <= M; i++)
          for (int j = 0; j <= EM; j++)
            lead.c[i][j] = freq.c[i + 2][j];
        for (int i = M - 1; i <= M; i++)
          for (int j = 0; j <= EM; j++)
            lead.c[i][j] = 0;
      }
      logd[1] = lead.log0() + Diag(logint(m + n == 0 ? 3 * m : abs(m + n)) - F(87) / 2 -
                                   (m + n == 0 ? F(29) : F(0)));
      for (int i = 2; i <= 8; i++)
        logd[i] = logd[1] * logd[i - 1];
    }
    Diag pw[46][9];
    for (int i = 0; i <= M; i++)
      for (int o = 0; o <= 8; o++)
        pw[i][o] = wp[i] * logd[o];
    for (int f = 0; f < 3; f++)
      for (auto &[key, c] : src.src[f]) {
        auto [y, x, r, o] = key;
        int p = 2 * y + x;
        if (p > M)
          continue;
        assert(o <= 8 && r <= 8 && abs(y - x - l) < 72);
        auto &sw = pw[x][o];
        auto &urow = Ucoeff[72 + y - x - l][r];
        for (int i = 0; i + p <= M; i++)
          for (int j = 0; j + abs(n) <= EM; j++) {
            F val = c * sw.c[i][j];
            if (!val.a)
              continue;
            for (int d = 0; d <= 2 * EM - abs(n) - 2 * j; d++)
              b[f][d].c[i + p][j] += urow[d] * val;
          }
      }
  }
};
Diag contract(const A &phase, const Orbit &o, const Wts &wt, int n) {
  Diag out;
  for (int f = 0; f < 3; f++) {
    A p = phase * (o.coeff[f][0] + I * o.coeff[f][1]);
    // Successive powers of (h+k)/2. In-place descending shifts preserve old cells.
    for (int d = 0; d <= 2 * EM - abs(n); d++) {
      Diag a;
      for (int i = 0; i <= M; i++)
        for (int j = 0; j <= EM - abs(n); j++)
          a.c[i][j] = p.c[i][j + max(0, -n)][j + max(n, 0)];
      out += a * wt.b[f][d];
      for (int i = 0; i <= M; i++)
        for (int a = EM - max(n, 0); a >= 0; a--)
          for (int b = EM + min(n, 0); b >= 0; b--)
            p.c[i][a][b] = half * ((a ? p.c[i][a - 1][b] : F(0)) + (b ? p.c[i][a][b - 1] : F(0)));
    }
  }
  return out;
}
Diag precession, angular, angularSlow;
Diag sector(int l, int m, F q, F kap, const Orbit &o, int probe, bool both = true) {
  M = 45 - 2 * (l - 2);
  cutoff = M;
  Source a(l, m, q, kap, probe, both);
  I = -I;
  Source ac(l, m, q, kap, probe, both);
  I = -I;
  // Only the sidebands crossing zero frequency need the opposite continuation.
  Source *b = nullptr, *bc = nullptr;
  if (m && m < EM) {
    pi = -pi;
    b = new Source(l, m, q, kap, probe, both);
    I = -I;
    bc = new Source(l, m, q, kap, probe, both);
    I = -I;
    pi = -pi;
  }
  Diag sum;
  for (int n = -EM; n <= EM; n++) {

    if (m == 0 && n <= 0)
      continue;
    if (n == -m && M < 2 * (2 * l + 1))
      continue;
    auto freq = m * o.fp + n * o.fr;
    A phase = (freq * o.pt - m * o.pp).exp0();
    Diag fr = freq;
    Wts wp(m + n < 0 ? *b : a, l, m, n, fr), wm(m + n < 0 ? *bc : ac, l, m, n, fr);
    auto s = contract(phase, o, wp, n);
    I = -I;
    auto sc = contract(phase, o, wm, n);
    I = -I;
    Diag angle;
    for (int j = 0; 3 * j <= M; j++)
      angle.c[3 * j][0] = a.norm[j];
    // normalization is a series in omega=v^3*w
    Diag scale;
    for (int j = M / 3; j >= 0; j--) {
      Diag next = a.norm[j];
      if (3 * j + 3 <= M) {
        auto x = scale * fr;
        for (int i = 3; i <= M; i++)
          for (int h = 0; h <= EM; h++)
            next.c[i][h] = x.c[i - 3][h];
      }
      scale = next;
    }
    Diag base = scale * fr.powi(2 * l + 1) * s * sc * Diag(F(1) / 64);
    Diag out = base * fr, angularMode = base * Diag(F(m));
    for (int i = 0; i <= M; i++) {
      for (int j = abs(n); j <= EM; j++) {
        int r = i + 2 * (l - 2), c = j - abs(n);
        sum.c[r][j] += out.c[i][c];
        angular.c[r][j] += angularMode.c[i][c];
        if (l == 2 && m == 2 && n == -2) {
          precession.c[r][j] = out.c[i][c];
          angularSlow.c[r][j] = angularMode.c[i][c];
        }
      }
    }
  }
  delete b;
  delete bc;
  M = 45;
  return sum;
}
