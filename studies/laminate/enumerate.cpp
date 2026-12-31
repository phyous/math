// Exhaustive inventory, C++17. A bit denotes a symmetric pair of plies.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <string>
#include <vector>
using Mask = std::uint64_t;
using Integer = std::int64_t;

struct Search {
  std::array<Integer, 65> first{}, second{};
  std::vector<Mask> choices;
  std::array<Integer, 64> histogram{};
  std::string representative;
  int jumps = 64, winners = 0;
  Integer partitions = 0;
  int n;

  explicit Search(int n) : n(n) {
    for (int i = 1; i <= n; ++i) {
      Integer a = Integer(i) * (i - 1) / 2;
      first[i] = first[i - 1] + a;
      second[i] = second[i - 1] + a * a;
    }
  }
  // Bounds for selecting h objects among 1..k with two prescribed moments.
  void take(int k, int h, Integer a, Integer b, Mask selected) {
    if (!h) {
      if (!a && !b)
        choices.push_back(selected);
      return;
    }
    if (h > k || a < first[h] || a > first[k] - first[k - h] || b < second[h] ||
        b > second[k] - second[k - h])
      return;
    auto last = first[k] - first[k - 1];
    if (a * a > h * b || b > a * last)
      return;
    take(k - 1, h - 1, a - last, b - last * last,
         selected | (Mask(1) << (k - 1)));
    take(k - 1, h, a, b, selected);
  }
  void accept(Mask a, Mask b, Mask c) {
    ++partitions;
    std::string colors(n, '0');
    for (int j = 0; j < n; j++) {
      Mask m = Mask(1) << j;
      colors[j] += a & m ? 0 : b & m ? 1 : c & m ? 2 : 3;
    }
    int best = 64;
    // Each labelling of the four orientations induces one of three
    // disjoint pairings for the two possible ninety-degree differences.
    for (int pairing = 1; pairing <= 3; pairing++) {
      int score = 0;
      for (int j = 1; j < n; j++)
        score += ((colors[j] - '0') ^ (colors[j - 1] - '0')) == pairing;
      best = std::min(best, score);
    }
    histogram[best]++;
    if (best < jumps) {
      jumps = best;
      representative = colors;
      winners = 1;
    } else if (best == jumps)
      winners++;
  }
  void run() {
    assert(n % 8 == 0 && n <= 64);
    take(n, n / 4, first[n] / 4, second[n] / 4, 0);
    // Fixing the first uncovered index gives a unique order to every partition.
    std::vector<Mask> free;
    Mask all = n == 64 ? ~Mask(0) : (Mask(1) << n) - 1;
    for (Mask a : choices) {
      if (!(a & 1))
        continue;
      free.clear();
      for (Mask b : choices)
        if (!(b & a))
          free.push_back(b);
      Mask next = (all ^ a) & -(all ^ a);
      for (Mask b : free)
        if (next & b) {
          Mask r = all ^ a ^ b;
          Mask index = r & -r;
          // The fourth group has all target sums by subtraction.
          for (Mask c : free)
            if (!(b & c) && (c & index))
              accept(a, b, c);
        }
    }
    std::cout << 2 * n << ' ' << choices.size() << ' ' << partitions
              << std::endl;
    if (partitions) {
      std::cout << "best " << jumps << " winners " << winners << " word "
                << representative << std::endl;
      for (int i = 0; i < 64; i++)
        if (histogram[i])
          std::cout << i << ' ' << histogram[i] << '\n';
    }
  }
};
int main() {
  for (int n = 8; n <= 64; n += 8)
    Search(n).run();
}
