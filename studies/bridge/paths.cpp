// Positive random flights.  C++17, no external libraries.
// Output one block of unnormalized sufficient statistics per line.
// Changing the normal to be orthogonal to the free displacement implements
// the coarea factor.  A cyclic shift and a first-flight correction follow.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <random>
#include <vector>

struct V {
  double x, y, z;
  V operator+(V v) const { return {x + v.x, y + v.y, z + v.z}; }
  V operator-(V v) const { return {x - v.x, y - v.y, z - v.z}; }
  V operator*(double a) const { return {a * x, a * y, a * z}; }
  double dot(V v) const { return x * v.x + y * v.y + z * v.z; }
  double norm() const { return std::sqrt(dot(*this)); }
  V unit() const { return *this * (1 / norm()); }
  V cross(V v) const {
    return {y * v.z - z * v.y, z * v.x - x * v.z, x * v.y - y * v.x};
  }
};
constexpr V pole{0, 0, 1};
struct Rng {
  std::mt19937_64 engine;
  double u() { return ((engine() >> 12) + .5) * 0x1p-52; }
  double length() { return -std::log(u()); }
  // Marsaglia's disk mapping
  V sphere() {
    double x, y, r;
    do {
      x = 2 * u() - 1;
      y = 2 * u() - 1;
      r = x * x + y * y;
    } while (r >= 1);
    double a = 2 * std::sqrt(1 - r);
    return {a * x, a * y, 1 - 2 * r};
  }
  V next(V v, double g) {
    if (!g)
      return sphere();
    const double a = (1 - g * g) / (1 - g + 2 * g * u());
    const double b = (1 + g * g - a * a) / (2 * g);
    const double t = 6.2831853071795864769 * u();
    V e = v.cross(std::abs(v.z) < .8 ? pole : V{0, 1, 0}).unit();
    V h = v.cross(e);
    return (v * b + (e * std::cos(t) + h * std::sin(t)) *
                        std::sqrt(std::max(0., 1 - b * b)))
        .unit();
  }
};
double phase(V a, V b, double g) {
  double h = 1 + g * g - 2 * g * a.dot(b);
  return (1 - g * g) / (h * std::sqrt(h));
}
struct Flight {
  V u;
  double l;
};
struct Block {
  double peak = 0;
  std::array<double, 15> sums{};
  void add(int n, double g, double w, double mid, double quarter, double cosine,
           double prev, double lateral, double length) {
    double h = std::sqrt((2. / 3) * n / (1 - g));
    double y = mid / h, r = lateral / (h * h), a = length - (n - 1.);
    std::array<double, 15> stats{1,
                                 w,
                                 y,
                                 y * y,
                                 quarter / h,
                                 cosine,
                                 r,
                                 r * y,
                                 a,
                                 a * a,
                                 std::exp(-0.01 * length + n * std::log1p(.01)),
                                 y < .5 ? 1. : 0.,
                                 y < 1 ? 1. : 0.,
                                 cosine * y,
                                 prev};
    for (size_t i = 0; i < stats.size(); ++i)
      sums[i] += w * stats[i];
    peak = std::max(peak, w);
  }
};

void cycle(int n, double g, Rng &rng, Block &out, std::vector<Flight> &f,
           bool average) {
  V W{0, 0, 0}, u = rng.sphere();
  double length = 0;
  for (int i = 0; i < n; ++i) {
    if (i)
      u = rng.next(u, g);
    double l = rng.length();
    f[i] = {u, l};
    W = W + u * l;
    length += l;
  }
  V e = W.cross(rng.sphere()).unit();
  double z = 0, minimum = 0;
  int first = 0;
  for (int i = 0; i < n - 1; ++i) {
    z += e.dot(f[i].u) * f[i].l;
    if (z < minimum) {
      minimum = z;
      first = i + 1;
    }
  }
  Flight a = f[first], b = f[(first + 1) % n], d = f[(first + n - 1) % n];
  double mu = e.dot(a.u), q = -e.dot(d.u);
  assert(mu > 0 && q > 0);
  double weight = a.l * q / W.norm();
  if (g > 0) {
    double closure = phase(f.back().u, f.front().u, g);
    if (average) {
      double denom = 0;
      for (int i = 0; i < n; ++i)
        denom += 1 / phase(f[i].u, f[(i + 1) % n].u, g);
      closure = n / denom;
    }
    weight *=
        closure * phase(e, b.u, g) / (phase(d.u, a.u, g) * phase(a.u, b.u, g));
  }
  double x = a.l * mu;
  V T = W - a.u * a.l + e * x;
  length += x - a.l;
  z = 0;
  double quarter = 0;
  for (int i = 0; i < n / 2; ++i) {
    Flight r = f[(first + i) % n];
    z += e.dot(r.u) * r.l;
    if (i + 1 == n / 4)
      quarter = z;
  }
  out.add(n, g, weight, z, quarter, q,
          n == 2 ? -1. : -e.dot(f[(first + n - 2) % n].u), T.dot(T), length);
}

void direct(int n, double g, Rng &rng, Block &out) {
  V u = pole, W{0, 0, 0};
  double length = 0, mid = 0, quarter = 0, prev = 0;
  for (int i = 1; i <= n; ++i) {
    prev = -u.z;
    if (i > 1)
      u = rng.next(u, g);
    double l = rng.length();
    if (W.z + l * u.z < 0) {
      if (i != n)
        return;
      l = -W.z / u.z;
      W = W + u * l;
      out.add(n, g, n, mid, quarter, -u.z, prev, W.x * W.x + W.y * W.y,
              length + l);
      return;
    }
    length += l;
    W = W + u * l;
    if (i == n / 2)
      mid = W.z;
    if (i == n / 4)
      quarter = W.z;
  }
}
int main(int argc, char **argv) {
  if (argc != 7)
    return 2;
  int n = std::atoi(argv[1]), blocks = std::atoi(argv[3]),
      per = std::atoi(argv[4]);
  double g = std::atof(argv[2]);
  std::uint64_t seed = std::strtoull(argv[5], nullptr, 10);
  int reject = std::atoi(argv[6]);
  assert(n >= 2 && n % 2 == 0 && blocks > 1 && per > 0 && g >= 0 && g < 1);
  std::cout << std::setprecision(17);
  std::vector<Flight> f(n);
  for (int j = 0; j < blocks; ++j) {
    Rng rng{std::mt19937_64(seed + j)};
    Block out;
    for (int i = 0; i < per; ++i) {
      if (reject == 1)
        direct(n, g, rng, out);
      else
        cycle(n, g, rng, out, f, reject == 2);
    }
    std::cout << out.peak;
    for (double x : out.sums)
      std::cout << ' ' << x;
    std::cout << '\n';
  }
}
