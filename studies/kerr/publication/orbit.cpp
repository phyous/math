// Finite-eccentricity check. A is a formal generating variable, v is a dual number.
// No coefficient of the proposed formula or of the eccentric series enters here.
#include <array>
#include <cmath>
#include <complex>
#include <iomanip>
#include <iostream>
using R = long double;
using C = std::complex<R>;
const C i(0, 1);
const R pi = acosl(-1);
struct Dual {
  C f, d;
  Dual(C v = 0, C dv = 0) : f(v), d(dv) {}
  Dual(R x) : f(x), d(0) {}
  friend Dual operator+(Dual a, Dual b) { return {a.f + b.f, a.d + b.d}; }
  friend Dual operator-(Dual a, Dual b) { return {a.f - b.f, a.d - b.d}; }
  friend Dual operator*(Dual a, Dual b) { return {a.f * b.f, a.f * b.d + a.d * b.f}; }
  friend Dual operator/(Dual a, Dual b) { return {a.f / b.f, (a.d - a.f / b.f * b.d) / b.f}; }
};
Dual root(Dual a) {
  C z = sqrt(a.f);
  return {z, a.d / (2.L * z)};
}
struct Jet {
  std::array<Dual, 5> c;
  Jet(Dual a = Dual()) { c[0] = a; }
  Dual &operator[](int n) { return c[n]; }
  friend Jet operator+(Jet a, Jet b) {
    for (int k = 0; k <= 4; k++)
      a[k] = a[k] + b[k];
    return a;
  }
  friend Jet operator-(Jet a, Jet b) {
    for (int k = 0; k <= 4; k++)
      a[k] = a[k] - b[k];
    return a;
  }
  friend Jet operator*(Jet a, Jet b) {
    Jet z;
    for (int k = 0; k <= 4; k++)
      for (int j = 0; j <= k; j++)
        z[k] = z[k] + a[j] * b[k - j];
    return z;
  }
  friend Jet operator/(Jet a, Jet b) {
    for (int k = 0; k <= 4; k++) {
      for (int j = 0; j < k; j++)
        a[k] = a[k] - a[j] * b[k - j];
      a[k] = a[k] / b[0];
    }
    return a;
  }
};
Jet root(Jet a) {
  Jet z;
  z[0] = root(a[0]);
  for (int k = 1; k <= 4; k++) {
    for (int j = 1; j < k; j++)
      a[k] = a[k] - z[j] * z[k - j];
    z[k] = a[k] / (Dual(2) * z[0]);
  }
  return z;
}
Dual integral(C A, R e, int nodes) {
  Dual x = A, v(C(0), C(1)), s = 1 - e * e;
  Dual H = root((1 - s * x * x) * (1 - s * x * x) + 4 * x * x);
  Dual K = x * x - 2 * v * x * H, J = H + v * x * (s - 4 - s * s * x * x);
  Dual nsum, dsum;
  for (int n = 0; n < nodes; n++) {
    R chi = 2 * pi * (n + 0.5L) / nodes;
    Jet u(Dual(1 + e * cosl(chi))), w(Dual(e * sinl(chi)));
    Jet phase[2] = {Jet(Dual(1)), Jet(Dual(1))};
    Dual weight;
    for (int k = 0; k < 4; k++) {
      Jet rate = u * u * root(Jet(1) - (Jet(s) + Dual(2) * u) * K);
      Jet az = u * u * (Jet(J) + (2 * v * x) * u) / (Jet(1) + (x * x) * u * u);
      if (!k)
        weight = Dual(1) / rate[0];
      for (int j = 0; j < 2; j++)
        phase[j][k + 1] = Dual(j ? i : -i) * (phase[j] * az)[k] / (k + 1);
      u[k + 1] = (Dual(-1) * w * rate)[k] / (k + 1);
      w[k + 1] = ((u - Jet(1)) * rate)[k] / (k + 1);
    }
    Jet F[2][2];
    auto radius = root(Jet(1) / (u * u) + Jet(x * x));
    for (int j = 0; j < 2; j++) {
      Dual I = j ? i : -i;
      Jet Y = radius * phase[j], dt;
      for (int k = 0; k < 4; k++)
        dt[k] = (k + 1) * Y[k + 1];
      F[0][j] = (-2 * I * x) * Y + v * ((2 * x * x / 3) * dt + (4 * I * H / 3) * Y);
      F[1][j] = Y * Y;
    }
    Dual flux;
    for (int m = 1; m <= 2; m++) {
      Jet a = F[m - 1][0], b = F[m - 1][1];
      // Symmetrize analytically. Complex conjugating A would destroy the Cauchy integral.
      flux = flux + (12 * m * Dual(i) / 128) * (b[2] * a[3] - a[2] * b[3]);
    }
    nsum = nsum + flux * weight;
    dsum = dsum + weight;
  }
  return nsum / (s * root(s) * dsum);
}
int main(int argc, char **argv) {
  if (argc != 5)
    return 2;
  R e = std::stold(argv[1]), r = std::stold(argv[2]);
  int na = std::stoi(argv[3]), nc = std::stoi(argv[4]);
  C c;
  for (int a = 0; a < na; a++) {
    R z = 2 * pi * (a + 0.125L) / na;
    c += integral(std::polar(r, z), e, nc).d * std::polar(1.L, -9 * z);
  }
  c /= na * powl(r, 9);
  std::cout << std::setprecision(19) << c.real() << " " << c.imag() << "\n";
}
