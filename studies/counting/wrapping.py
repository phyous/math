"""All-integer check for noncommuting translates on a product vacuum.
No transfer matrix or code from the scalar example is used here.
"""
from math import comb, factorial

MAX = 12


def vacuum_moments(n, closed):
    """Act with sum_j (X_j X_{j+1} + Z_j) on words, starting at the zero word."""
    length = n if closed else n + 1
    assert not closed or n >= 3
    count = 1 << length
    # The rightmost open endpoint has no Z term.
    diag = [n - 2 * (w & ((1 << n) - 1)).bit_count() for w in range(count)]
    flips = [(1 << j) | (1 << ((j + 1) % length)) for j in range(n)]
    state = [1] + [0] * (count - 1)
    moments = [1]
    for _ in range(MAX):
        state = [
            d * state[w] + sum(state[w ^ mask] for mask in flips)
            for w, d in enumerate(diag)
        ]
        moments.append(state[0])
    return moments


def log_series(m):
    """Divide the formal derivative by the moment series with integer binomial factors."""
    out = [0] * (MAX + 1)
    for r in range(MAX):
        out[r + 1] = m[r + 1] - sum(
            comb(r, j) * m[j] * out[r - j + 1] for j in range(1, r + 1)
        )
    return out


def main():
    line = [log_series(vacuum_moments(i, False)) for i in range(MAX + 1)]
    circle = {i: log_series(vacuum_moments(i, True)) for i in range(3, MAX + 1)}
    assert line[1][1:5] == [1, 1, -2, 2], "single term"
    assert line[2][3] == -6, "neighbor interaction"
    tests = 0
    for order in range(1, MAX + 1):
        delta = [0, line[1][order]] + [
            line[i][order] - 2 * line[i - 1][order] + line[i - 2][order]
            for i in range(2, MAX + 1)
        ]
        assert all(x == 0 for x in delta[order + 1 :]), "connected intervals"
        bulk = sum(delta[: order + 1])
        surface = -sum((k - 1) * delta[k] for k in range(1, order + 1))
        for n in range(max(order, 3), MAX + 1):
            assert line[n][order] == n * bulk + surface, "linear and constant"
            wrap = factorial(n) if n == order else 0
            assert circle[n][order] == n * bulk + wrap, "closed winding"
            tests += 1
    print(tests, "paired comparisons, including 10 first winding terms")


if __name__ == "__main__":
    main()
