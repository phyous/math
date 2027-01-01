"""Physical-vector audit. Sum the local terms before taking powers."""
from collections import Counter
from itertools import product


def operate(psi, n, closed, sign):
    out = Counter()
    sites = n if closed else n + 1
    for word, amplitude in psi.items():
        for j in range(n):
            count = (word >> j) & 1
            right = (j + 1) % sites
            out[word] += amplitude * 3 * sign * count
            out[word ^ (1 << j)] -= 2 * amplitude
            out[word ^ (1 << right)] += 2 * amplitude
    return {word: v for word, v in out.items() if v}


def moments(n, closed, sign):
    state = {0: 1}
    out = []
    for _ in range(12):
        state = operate(state, n, closed, sign)
        out.append(state.get(0, 0))
    return out


def direct(k):
    return sum(
        mult * (x + y) ** k
        for (x, mult), y in product([(-1, 4), (4, 1)], [-2, 2])
    )


def main():
    count = 0
    for n in [1, 2, 3, 4, 13, 51, 113]:
        for sign in [-1, 1]:
            measured = moments(n, False, sign)
            assert measured[:3] == [0, 8, 12 * sign], "asymmetric boundary"
            for k, m in enumerate(measured, start=1):
                assert 10 * m == sign**k * direct(k), "convolution"
                count += 1
            if n >= 2:
                assert moments(n, True, sign) == [0] * 12, "closing seam"
    print(count, "edge moments checked. Two signs of the third moment and 12 ring laws.")


if __name__ == "__main__":
    main()
