"""Optional independent numerical challenge after the full orbit rebuild.

Use the same dependencies as rebuild.py. This command explicitly imports
ephem.py and dynamics.py from the version-checked public archive:

  python3 belt_challenge.py --run-nominal-code ANALYSIS_ZIP REBUILD_OUTPUT_DIRECTORY

Input credits: Leandros Perivolaropoulos, doi:10.5281/zenodo.25684819 v4.0.0,
CC BY 4.0 for the original materials. Uses ESA Gaia DR4 (DPAC), JPL DE440s
and CODES through the archive. See the paper for credits and limitations.

The script reads the existing nominal fits in series/ and compact summary
in derived/. It uses a private temporary extraction of the audited sources,
reads the original observations from the archive and writes no extra files
to the rebuild directory. It independently integrates four contacts,
all 16 volume columns and nine thin probes away from the contacts. The
continuous bound still relies on the signed-strip argument in the paper.
"""

from hashlib import sha256
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import os, json

for key in (
    "OPENBLAS_NUM_THREADS",
    "MKL_NUM_THREADS",
    "OMP_NUM_THREADS",
    "VECLIB_MAXIMUM_THREADS",
    "NUMBA_NUM_THREADS",
):
    os.environ[key] = "1"
import sys, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import pandas as pd
from numba import njit
from jplephem.spk import SPK


def inputs(archive, where):
    if (
        sha256(archive.read_bytes()).hexdigest()
        != "bcac02dede3b14e79b9346528eb34b952dccebbc3d658f782993aa1a63c77ffa"
    ):
        raise ValueError("Archive checksum mismatch")
    with ZipFile(archive) as bundle:
        for name in (
            "ephem.py",
            "dynamics.py",
            "header.440",
            "transits.csv",
            "sample.csv",
            "de440s.bsp",
            "impulses.npy",
            "ephem.npz",
        ):
            (where / name).write_bytes(bundle.read("analysis/" + name))


knots = np.array([1.5, 2.400390625, 2.6279296875, 3.5])
probe_id = np.array([1, 4096, 8192, 14761, 16384, 18432, 22528, 28672, 32767])
probes = 1.5 + probe_id / 16384
edges = np.linspace(1.5, 3.5, 17)
edge3 = edges**3
# First seven states as in the original replay. Additional columns below
# integrate direct forcing. They bypass the archive's large-array templates.
NC = 7 + len(probes) + 16
UNIT = 1.0e-9
MAS = 180 / np.pi * 3600000


@njit(cache=False, nogil=True)
def integrate(t0, state, dates, number, pstep, pm, am, ids, p, a):
    # Output nominal phase point and direct, inhomogeneous sensitivities.
    Z = np.zeros((len(dates), 6, NC))
    stage = np.empty((6, NC))
    F = np.zeros((12, 6, NC))
    pl = np.empty((12, 3))
    ast = np.empty((len(am), 3))
    H = np.empty((3, 3))
    ix = np.searchsorted(dates, t0)
    refinements = 0
    for sign in (-1, 1):
        y = np.zeros((6, NC))
        y[:, 0] = state
        t = t0
        for i in range(
            ix - 1 if sign < 0 else ix, -1 if sign < 0 else len(dates), sign
        ):
            while abs(dates[i] - t) > 1.0e-10:
                h = sign * min(pstep, abs(dates[i] - t))
                while True:
                    low = 100.0
                    high = -1.0
                    for j in range(12):
                        stage[:, :] = y
                        for h0 in range(j):
                            c = h * D[j, h0]
                            if c != 0.0:
                                for k in range(6):
                                    for l in range(NC):
                                        stage[k, l] += c * F[h0, k, l]
                        # All linear responses start at zero. The public RHS
                        # provides gravity and the homogeneous tidal term only.
                        rhs(
                            t + h * T[j],
                            stage[:, :7],
                            F[j, :, :7],
                            pm,
                            am,
                            ids,
                            p,
                            a,
                            number,
                            pl,
                            ast,
                            H,
                            0.0,
                            0,
                        )
                        # Keep the nominal force and its 3 x 3 tidal matrix.
                        # Propagate the extra sensitivities with the same H.
                        for col in range(7, NC):
                            for h0 in range(3):
                                F[j, h0, col] = stage[h0 + 3, col]
                                F[j, h0 + 3, col] = (
                                    H[h0, 0] * stage[0, col]
                                    + H[h0, 1] * stage[1, col]
                                    + H[h0, 2] * stage[2, col]
                                )
                        x = stage[0, 0] - pl[0, 0]
                        v = stage[1, 0] - pl[0, 1]
                        z = stage[2, 0] - pl[0, 2]
                        r = np.sqrt(x * x + v * v + z * z)
                        low = min(low, r)
                        high = max(high, r)
                        vol = r**3
                        for m in range(3):
                            g = -MU * (x, v, z)[m] / vol
                            for k in range(4):
                                if r >= knots[k]:
                                    F[j, m + 3, k + 1] += g
                            F[j, m + 3, 5] += g * max(0.0, vol - 1.5**3)
                            F[j, m + 3, 6] += g * max(0.0, vol - 3.5**3)
                            for k in range(len(probes)):
                                if r >= probes[k]:
                                    F[j, m + 3, 7 + k] += g
                            for k in range(16):
                                if vol > edge3[k]:
                                    part = min(1.0, (vol - edge3[k]) /
                                               (edge3[k + 1] - edge3[k]))
                                    F[j, m + 3, NC - 16 + k] += g * part
                    # Bisect steps crossing a discontinuity until ≤ 0.01 second.
                    near = False
                    for k in range(4):
                        if low <= knots[k] <= high:
                            near = True
                    for threshold in probes:
                        if low <= threshold <= high:
                            near = True
                    # Volume forcing is continuous with a kink at each edge.
                    # For those crossings alone a one-second step suffices here.
                    kink = False
                    for threshold in edges:
                        if low <= threshold <= high:
                            kink = True
                    if ((not near or abs(h) < 0.01 / 86400.0)
                            and (not kink or abs(h) < 1.0 / 86400.0)):
                        break
                    refinements += 1
                    h *= 0.5
                for j in range(12):
                    if B[j] != 0.0:
                        for k in range(6):
                            for m in range(NC):
                                y[k, m] += h * B[j] * F[j, k, m]
                t += h
            Z[i] = y
    return Z, refinements


def unit(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def sky(X, V, O, S):
    A = -MU * (X - S) / np.linalg.norm(X - S, axis=1, keepdims=True) ** 3
    d = X - O
    for _ in range(3):
        lag = np.linalg.norm(d, axis=1, keepdims=True) / C
        d = X - O - lag * V + 0.5 * lag**2 * A
    return unit(d), lag, A


def design(Z, O, S, odot, ra, dc, cov, geo):
    X = Z[:, :3, 0]
    V = Z[:, 3:, 0]
    p, lag, A = sky(X, V, O, S)
    b1 = np.stack([-np.sin(ra), np.cos(ra), np.zeros_like(dc)], axis=1)
    b2 = np.stack(
        [-np.cos(ra) * np.sin(dc), -np.sin(ra) * np.sin(dc), np.cos(dc)], axis=1
    )
    proj = np.stack((b1, b2), axis=1)
    white = np.linalg.inv(np.linalg.cholesky(cov + 0.25 * np.eye(2)))
    Q = white @ proj
    d = Z[:, :3, 1:] - lag[:, :, None] * Z[:, 3:, 1:]
    ve = V - lag * A
    d -= (
        ve[:, :, None]
        * np.einsum("ti,tij->tj", p, d)[:, None, :]
        / (C + np.sum(p * ve, axis=1))[:, None, None]
    )
    direct = ((Q @ d) * MAS * UNIT / (lag * C)[:, :, None]).reshape(-1, NC - 1)
    # Central numerical differential of the actual direction, including the
    # quadratic acceleration terms dropped in the first-variation convention.
    dth = 1.0e-7
    K = np.empty_like(d[:, :, :6])
    for j in range(6):
        dx = Z[:, :3, 1 + j] * dth
        dv = Z[:, 3:, 1 + j] * dth
        K[:, :, j] = (sky(X + dx, V + dv, O, S)[0] - sky(X - dx, V - dv, O, S)[0]) / (
            2 * dth
        )
    finite = ((Q @ K) * MAS * UNIT).reshape(-1, 6)
    # Differentiate by moving the clock ±2 seconds about each transit,
    # once with the standard Earth velocity, once adding Gaia geocentric speed.
    _, ev = np.linalg.eigh(cov)
    along = ev[:, :, 0]
    wm = (white @ along[:, :, None])[:, :, 0]
    axis = np.einsum("ti,tij->tj", along, proj)
    dt = 2.0 / 86400.0
    speeds = []
    for vel in (odot, odot + geo):
        pp = sky(X + dt * V + 0.5 * dt**2 * A, V + dt * A, O + dt * vel, S)[0]
        pm = sky(X - dt * V + 0.5 * dt**2 * A, V - dt * A, O - dt * vel, S)[0]
        rate = np.sum(axis * (pp - pm), axis=1) * MAS / 4
        speeds.append((wm * rate[:, None] / 1000).ravel())
    return np.column_stack([direct[:, :6], finite, *speeds, direct[:, 6:]])


def parallax_rate(t, geo):
    # Centered slope approximations spanning one day either side, using only
    # published observer positions. Diagnostic sensitivity, not a revised ephemeris.
    o = np.argsort(t)
    x = t[o]
    a = np.searchsorted(x, t - 0.5)
    b = np.minimum(len(x) - 1, np.searchsorted(x, t + 0.5))
    return (geo[o[b]] - geo[o[a]]) / (x[b] - x[a])[:, None]


def run(path):
    obs = pd.read_csv("transits.csv")
    sample = pd.read_csv("sample.csv")
    epochs = tdb(sample.epoch_state_vector.to_numpy())
    t = obs.t.to_numpy()
    md = sample.number_mp.to_numpy()
    cut = np.r_[0, sample["size"].cumsum()]
    ephem = np.load("ephem.npz")
    args = [ephem[k] for k in ("pm", "am", "ids", "p", "a")]
    sp = SPK.open("de440s.bsp")
    O0, V0 = sp[0, 3].compute_and_differentiate(JD, t)
    O1, V1 = sp[3, 399].compute_and_differentiate(JD, t)
    gv = obs[
        ["x_gaia_geocentric", "y_gaia_geocentric", "z_gaia_geocentric"]
    ].to_numpy() * (1 - LB)
    observer = (O0 + O1).T / AU + gv
    speed = (V0 + V1).T / AU
    geo = parallax_rate(t, gv)
    sun = sp[0, 10].compute(JD, t).T / AU
    sp.close()
    print(
        "geo speed km/s",
        np.quantile(np.linalg.norm(geo, axis=1) * AU / 86400, [0, 0.5, 0.99, 1]),
    )
    cov = obs[["c0", "c1", "c1", "c2"]].to_numpy().reshape((-1, 2, 2))
    start = time.time()
    nref = 0
    tables = {}
    for first in range(0, len(md), 50):
        states = np.load(path / f"{first:04d}.npz")["state"]

        def build(i):
            state = states[i - first]
            return integrate(
                epochs[i], state[:6], t[cut[i] : cut[i + 1]], md[i], state[6], *args
            )

        with ThreadPoolExecutor(2) as w:
            results = list(w.map(build, range(first, first + len(states))))
        nref += sum(res[1] for res in results)
        Z = np.concatenate([v[0] for v in results])
        j = slice(cut[first], cut[first + len(states)])
        full = design(
            Z,
            observer[j],
            sun[j],
            speed[j],
            obs.ra.to_numpy()[j],
            obs.dec.to_numpy()[j],
            cov[j],
            geo[j],
        )
        tables[first] = full
        if first % 500 == 0:
            print(
                "objects",
                first,
                "refinements",
                nref,
                "elapsed seconds",
                round(time.time() - start, 2),
                flush=True,
            )
    print("event refinements", nref)
    return tables


def time_groups(archive, obs):
    from zipfile import ZipFile

    with ZipFile(archive) as files:
        g = pd.read_csv(files.open("analysis/validation/magnitudes.csv"))
    m = (
        obs[["source_id", "transit_id"]]
        .merge(g, how="left", on=["source_id", "transit_id"], validate="one_to_one")
        .g_mag.to_numpy()
    )
    assert np.sum(~np.isfinite(m)) == 8887
    bins = np.searchsorted(np.array([17, 18, 19]), m, side="right")
    bins[~np.isfinite(m)] = 4
    p = 2010.0 + obs.t.to_numpy() / 365.25
    brk = [
        2015.05,
        2015.56,
        2016.06,
        2016.57,
        2017.07,
        2017.58,
        2018.08,
        2018.59,
        2019.09,
        2019.60,
    ]
    return 11 * bins + np.searchsorted(brk, p, side="right")


def compare(archive, path, tables, record, strips, extra=False):
    from scipy.linalg import qr, cho_factor, cho_solve

    obs = pd.read_csv("transits.csv")
    sample = pd.read_csv("sample.csv")
    times = obs.t.to_numpy()
    group = time_groups(archive, obs)
    cut = np.r_[0, sample["size"].cumsum()]
    _, week = np.unique(times // 7, return_inverse=True)
    n = 15 + 4 * int(extra) + 3 * (np.max(week) + 1)
    ng = 15 + 4 * int(extra)
    H = np.zeros((n, n))
    rhs = np.zeros((n, 123 + NC - 7))
    nlocal = 0
    records = []
    for first in range(0, len(sample), 50):
        M = np.load(path / f"{first:04d}.npz")["mat"]
        Dfull = tables[first]
        for i in range(first, min(first + 50, len(sample))):
            a, b = cut[i : i + 2]
            rows = slice(2 * (a - cut[first]), 2 * (b - cut[first]))
            X = M[rows]
            D0 = Dfull[rows]
            L = X[
                :,
                list(range(8))
                + [25]
                + ([24] if extra or sample.q.iat[i] < 1.3 else []),
            ]
            if sample.number_mp.iat[i] == 3200:
                L = np.column_stack((L, np.load("impulses.npy")))
            L /= np.linalg.norm(L, axis=0)
            rk = np.sum(np.linalg.svd(L, compute_uv=False) > 1.0e-9)
            U = qr(L, mode="economic", pivoting=True)[0][:, :rk]
            nlocal += rk
            labels, inv = np.unique(week[a:b], return_inverse=True)
            idx = np.r_[
                np.arange(ng), (ng + 3 * labels[:, None] + np.arange(3)).ravel()
            ]
            G = np.zeros((len(X), len(idx)))
            G[:, :12] = X[:, 8:20]
            G[:, 12:15] = (
                X[:, 20:23] * np.repeat((times[a:b] - 2670) / 365.25, 2)[:, None]
            )
            if extra:
                G[:, 15:19] = X[:, 47:51]
            for k in range(3):
                G[np.arange(len(X)), ng + k + 3 * np.repeat(inv, 2)] = X[:, 20 + k]
            G -= U @ (U.T @ G)
            A = np.zeros((len(X), 123 + NC - 7))
            A[:, 123:] = D0[:, 14:]
            A[:, 0] = X[:, 23]
            for offset in [1, 7]:
                A[:, offset : offset + 6] = D0[:, offset - 1 : offset + 5]
                A[:, offset + 4] = X[:, 27] * UNIT - A[:, offset + 4]
            for j in range(2):
                A[np.arange(len(X)), 13 + 55 * j + np.repeat(group[a:b], 2)] = D0[
                    :, 12 + j
                ]
            A -= U @ (U.T @ A)
            records.append((idx, G, A))
            H[np.ix_(idx, idx)] += G.T @ G
            rhs[idx] += G.T @ A
    sc = np.sqrt(H.diagonal())
    K = cho_factor(H / np.outer(sc, sc))
    for _ in range(2):
        coef = cho_solve(K, rhs / sc[:, None]) / sc[:, None]
        rhs[:] = 0.0
        for idx, G, A in records:
            A -= G @ coef[idx]
            rhs[idx] += G.T @ A
    A = np.vstack([r[2] for r in records])
    del records
    nu = len(A) - nlocal - n
    print("fit", extra, nu, "moment norm", np.max(abs(rhs / sc[:, None])))
    gram = A.T @ A
    for label, I in [
        ("none", []),
        ("Earth", np.arange(13, 68)),
        ("Gaia", np.arange(68, 123)),
    ]:
        for method, k in [("linear", 1), ("finite", 7)]:
            K = np.arange(k, k + 4)
            nuisance = np.r_[K[-1] + 1, K[-1] + 2, np.array(I, dtype=int)]
            jj = np.r_[0, K]
            P = gram[np.ix_(jj, nuisance)]
            N = gram[np.ix_(nuisance, nuisance)]
            normal = gram[np.ix_(jj, jj)] - P @ np.linalg.solve(N, P.T)
            coeff = np.linalg.solve(normal[1:, 1:], np.ones(4))
            assert np.all(coeff > 0)
            b = coeff / sum(coeff)
            wnorm = np.sqrt(sum(coeff))
            score = normal[1:, 0] @ coeff
            w = np.zeros(len(gram))
            w[K] = coeff
            w[nuisance] = -np.linalg.solve(N, P[1:].T @ coeff)
            timing = np.sum(abs(w @ gram[:, 13:68]))
            print(
                "extra",
                extra,
                "observer",
                label,
                method,
                "score",
                score,
                "norm",
                wnorm,
                "timing L1 per ms",
                timing,
            )
            if method != "linear" or label == "Gaia":
                continue
            name = (
                ("combined" if extra else "timing")
                if label == "Earth"
                else ("extra" if extra else "main")
            )
            J = [0, 17, 18, 19, 20]
            published = np.array(record["models"][name]["gram"])[np.ix_(J, J)]
            diagonals = published.diagonal()
            normerr = np.max(
                abs(published - normal) / np.sqrt(np.outer(diagonals, diagonals))
            )
            sol = np.linalg.solve(published[1:, 1:], np.ones(4))
            scoreerr = abs(published[0, 1:] @ sol - score)
            print(
                name,
                "normalized Gram discrepancy",
                normerr,
                "score discrepancy",
                scoreerr,
                "direct contacts",
                b,
            )
            assert normerr < 1.0e-6 and scoreerr < 1.0e-5
            # Additional columns never enter the nominal nonlinear fit. Test
            # all released volume and shell cross-moments and refit the scale
            # using the independently propagated linear responses.
            bins = np.arange(len(gram) - 16, len(gram))
            keep = np.r_[0, bins, K]
            cross = gram[np.ix_(keep, nuisance)]
            big = gram[np.ix_(keep, keep)] - cross @ np.linalg.solve(N, cross.T)
            pub = np.array(record["models"][name]["gram"])
            err = np.max(abs(big - pub) / np.sqrt(np.outer(pub.diagonal(), pub.diagonal())))
            df = nu - len(nuisance) - 20
            assert df == record["models"][name]["nu"]
            var = (big[0, 0] - big[0, 1:] @ np.linalg.solve(big[1:, 1:], big[1:, 0])) / df
            std = wnorm * np.sqrt(var)
            upper = (score + 1.64486 * std) * record["unit_kg"] / (0.9998e21)
            # Rational strip suffix sums have one-sided rounding error. Add
            # a numerical tolerance for the two orbit integrators.
            challenge = w @ gram[:, 123 : 123 + len(probes)]
            response = strips[name + "_atoms"].iloc[::-1].cumsum()
            diff = challenge - response.loc[probe_id].to_numpy() / 1.e10
            print(name, "all-column Gram discrepancy", err,
                  "off-contact discrepancies", diff, "standard error", std,
                  "upper in 1e21 kg", upper, flush=True)
            assert err < 1.e-5, "independent volume and shell Gram"
            assert min(diff) >= -1.e-5 and max(diff) <= len(strips) / 1.e10 + 1.e-5, (
                "independent off-contact shell integration"
            )
            if name == "main":
                assert abs(upper - 2.970024) < 0.0005, "independent reference mass limit"
            if name == "combined":
                assert 5.235 < upper < 5.245, "independent combined mass limit"
            assert abs(np.sqrt(sum(sol)) - wnorm) < 1.0e-6
            if label == "Earth":
                assert timing < 1.0e-7
            if name == "main":
                assert 0.13 < timing < 0.14


def coverage(record):
    # A thin shell at 1.5 lies in the unrestricted 20-column residual fit.
    # This gives a central chi-square denominator. Condition on true noise
    # scale equal to the measured value and use the unadjusted 16-bin score.
    from scipy.stats import t, nct, chi2
    from scipy.special import ndtr
    from scipy.integrate import quad

    data = record["models"]["main"]
    H = np.array(data["gram"])
    nu = data["nu"]
    sigma = np.sqrt((H[0, 0] - H[0, 1:] @ np.linalg.solve(H[1:, 1:], H[1:, 0])) / nu)
    active = np.array([1, 16])
    a = np.linalg.solve(H[np.ix_(active, active)], np.ones(2))
    assert np.min(a) > 0 and np.min(a @ H[active, 1:17]) > 1 - 1.0e-9
    r = a @ H[active, 17]
    delta = (1 - r) * 4.43e21 / record["unit_kg"] / (sigma * np.sqrt(a.sum()))
    tc = t.ppf(0.95, nu)
    prob = nct.cdf(tc, nu, delta)
    width = np.sqrt(2 * nu)

    def density(x):
        y = nu + width * x
        return ndtr(tc * np.sqrt(y / nu) - delta) * width * chi2.pdf(y, nu)

    other = quad(density, -11, 11, epsabs=1.0e-10)[0]
    assert abs(other - prob) < 1.0e-8 and 0.85268 < prob < 0.85271
    print("Studentized inner thin-shell coverage", prob, "quadrature", other)


def challenge():
    if len(sys.argv) != 4 or sys.argv[1] != "--run-nominal-code":
        raise SystemExit(__doc__)
    if not __debug__:
        raise SystemExit("Use a Python interpreter with assertions enabled")
    archive = Path(sys.argv[2]).resolve(strict=True)
    root = Path(sys.argv[3]).resolve(strict=True)
    path = root / "series"
    record = json.loads((root / "derived" / "gravity.json").read_text())
    coverage(record)
    strips = pd.read_csv(root / "derived" / "strips.csv").set_index("index")
    cwd = Path.cwd()
    with TemporaryDirectory() as d:
        where = Path(d)
        inputs(archive, where)
        os.chdir(where)
        sys.path.insert(0, str(where))
        try:
            global rhs, D, B, T, MU, C, tdb, AU, LB, JD
            from dynamics import rhs, D, B, T, MU, C
            from ephem import tdb, AU, LB, JD

            tables = run(path)
            for extra in (False, True):
                compare(archive, path, tables, record, strips, extra)
        finally:
            sys.path.pop(0)
            os.chdir(cwd)


if __name__ == "__main__":
    challenge()
