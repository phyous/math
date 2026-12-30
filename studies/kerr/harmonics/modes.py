"""Exact spin -2 separated source at leading spin order, evaluated mode by mode.

h=e exp(i chi), k=e exp(-i chi), a=q/p, v=p^(-1/2).
Extract diagonal h^i k^i from flux after pairing the two amplitudes.
No catalogued flux data or candidate formula are read by this program.
"""

import argparse
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path
import json, time, resource, sys
import flint
from flint import fmpq as Q, fmpq_mpoly_ctx

R = fmpq_mpoly_ctx.get(("h", "k", "a", "v"))
h, k, a, v = R.gens()
one = R.constant(1)
N = 13
MAX = 10


def cut(z):
    return R.from_dict(
        {
            (i, j, b, t): c
            for (i, j, b, t), c in z.to_dict().items()
            if i <= N and j <= N and b <= MAX and t <= 1
        }
    )


def mul(*f):
    out = f[0]
    for g in f[1:]:
        out = cut(out * g)
    return out


def power(z, t):
    d = z - 1
    assert not d[(0, 0, 0, 0)]
    out = term = one
    for j in range(1, 2 * N + MAX + 3):
        term = mul(term, d) * Q(t + 1 - j) / j
        if not term:
            return out
        out += term
    raise ValueError("Series not truncated")


def harmonic(z, n=0):
    # Keep exp(-i n chi). Retain h^i k^j until squaring.
    return R.from_dict(
        {(i, j, b, t): c for (i, j, b, t), c in z.to_dict().items() if j - i == n}
    )


def primitive(z):
    # i times the periodic primitive with zero mean.
    return R.from_dict(
        {(i, j, b, t): c / (i - j) for (i, j, b, t), c in z.to_dict().items() if j != i}
    )


def exponential(z):
    assert not harmonic(z)
    out = term = one
    for j in range(1, 2 * N + 1):
        term = mul(term, z) / j
        if not term:
            break
        out += term
    return out


@lru_cache(None)
def orbit(nmax):
    global N
    N = nmax
    u = 1 + (h + k) / 2
    s = 1 - h * k
    r = power(u, -1)
    D = cut(r * r + a * a)
    root = power(D, Q(1, 2))
    L = power((1 - s * a * a) ** 2 + 4 * a * a, Q(1, 2))
    j = L + v * a * (s - 4 - s * s * a * a)
    B2 = cut(1 - (s + 2 * u) * (a * a - 2 * v * a * L))
    invB = power(B2, -Q(1, 2))
    S = mul((h - k) / 2, B2, invB)  # i dr/dT
    dt = mul(r, r, invB)
    dp = mul(j + 2 * v * a * u, power(1 + a * a * u * u, -1), invB)
    fr = power(harmonic(dt), -1)
    fp = mul(harmonic(dp), fr)
    T = mul(dt, fr)
    return r, D, root, L, S, T, primitive(dt), primitive(dp), fr, fp, power(s, -Q(3, 2))


def mode(task):
    global N
    m, n, N = task
    tic = time.monotonic()
    r, D, root, L, S, T, pt, pp, fr, fp, scale = orbit(N)
    w = m * fp + n * fr
    z = mul(T, exponential(mul(w, pt) - m * pp))

    def project(f):
        return harmonic(mul(z, f), n)

    # Real components for m=2, imaginary for m=1. The unused components
    # vanish after integration, checked below. Use the pre-integration source
    # from the separated Teukolsky equation, including its frequency terms.
    if m == 2:
        raw = D + mul(2 * v * a / 3, mul(w, D) - 2 * mul(r, S) - 2 * L)
        orth = mul(v, (3 * D - 2 * a * a) * S + 2 * r * L - w * r * D)
        simple = project(D)
    else:
        inv = power(D, -Q(1, 2))
        raw = 2 * a * root + mul(
            2 * v / 3,
            mul(a * a, root, w) - 2 * mul((D + a * a) * L + a * a * r * S, inv),
        )
        orth = mul(
            v * a, 2 * mul((2 * D - a * a) * S + r * L, inv) - 2 * mul(w, r, root)
        )
        simple = mul(project(root), 2 * a - mul(2 * v / 3, a * a * w + 2 * L))
    amp = project(raw)
    assert amp == simple and not project(orth), (m, n, "integrated source")
    conjugate = R.from_dict(
        {(j, i, b, t): c for (i, j, b, t), c in amp.to_dict().items()}
    )
    flux = mul(mul(w, w), mul(w, w), w, m * scale / 64, amp, conjugate)
    row = {}
    for (i, j, b, t), c in flux.to_dict().items():
        assert i == j and i >= abs(n) and b % 2 == t
        row[f"{b},{2 * i}"] = str(c)
    rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / (
        1024**2 if sys.platform == "darwin" else 1024
    )
    elapsed = time.monotonic() - tic
    print(f"m={m} n={n:+d} e^{2 * N} {elapsed:.3f}s {rss:.1f}MiB", flush=True)
    return dict(m=m, n=n, terms=row, seconds=round(elapsed, 4), peak_mib=round(rss, 2))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--m", type=int, choices=[1, 2], nargs="+", default=[1, 2])
    parser.add_argument("--n", type=int, nargs="+")
    parser.add_argument("--half-order", type=int, default=13)
    parser.add_argument("--workers", type=int, default=1)
    parser.add_argument("--output", type=Path, required=True)
    opts = parser.parse_args()
    bound = opts.half_order
    ns = opts.n if opts.n is not None else range(-bound, bound + 1)
    tasks = [(m, n, bound) for m in opts.m for n in ns]
    tic = time.monotonic()
    if opts.workers == 1:
        rows = list(map(mode, tasks))
    else:
        with ProcessPoolExecutor(opts.workers) as pool:
            rows = list(pool.map(mode, tasks))
    out = dict(
        half_order=bound,
        spin_max=MAX,
        flint=flint.__version__,
        seconds=round(time.monotonic() - tic, 4),
        rows=rows,
    )
    opts.output.write_text(json.dumps(out, sort_keys=True, indent=1) + "\n")
    print("finished", len(rows), "modes in", out["seconds"], "seconds")


if __name__ == "__main__":
    main()
