# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.6.0", "scipy==1.18.1", "python-flint==0.9.0"]
# ///
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import LinearOperator, eigs


def states(n, d):
    # encode link states as tuple: '(' ')' '|' with no pair enclosing defect
    out = []

    def go(i, s, op, df):
        if i == n:
            if op == 0 and df == d:
                out.append("".join(s))
            return
        rem = n - i
        if op > rem or df > d:
            return
        go(i + 1, s + ["("], op + 1, df)
        if op:
            go(i + 1, s + [")"], op - 1, df)
        elif df < d:
            go(i + 1, s + ["|"], op, df + 1)

    go(0, [], 0, 0)
    return out


def pair(s):
    st = []
    p = [-1] * len(s)
    for i, c in enumerate(s):
        if c == "(":
            st.append(i)
        elif c == ")":
            j = st.pop()
            p[i] = j
            p[j] = i
    return p


def tostr(p):
    return "".join("|" if q < 0 else "(" if q > i else ")" for i, q in enumerate(p))


def build(W, d):
    n = 2 * W
    S = states(n, d)
    ix = {s: i for i, s in enumerate(S)}
    N = len(S)
    P = [pair(s) for s in S]
    E = []
    for i in range(n - 1):
        r = []
        c = []
        for k, p in enumerate(P):
            a, b = p[i], p[i + 1]
            if a == -1 and b == -1:
                continue
            if a == i + 1:
                r.append(k)
                c.append(k)
                continue
            q = list(p)
            q[i] = i + 1
            q[i + 1] = i
            if a >= 0:
                q[a] = b
            if b >= 0:
                q[b] = a
            r.append(ix[tostr(q)])
            c.append(k)
        E.append(csr_matrix((np.ones(len(r)), (r, c)), shape=(N, N)))
    R = np.array(
        [
            ix[tostr([(-1 if p[n - 1 - i] < 0 else n - 1 - p[n - 1 - i]) for i in range(n)])]
            for p in P
        ]
    )

    def T(x):
        for i in list(range(0, n - 1, 2)) + list(range(1, n - 1, 2)):
            x = (x + E[i] @ x) / 2
        return x

    return N, T, R


def lev(W, d, k=9):
    N, T, R = build(W, d)
    res = []
    for sg in (1, -1):

        def pr(x):
            return (x + sg * x[R]) / 2  # x[R]: (Rx)[i]=x[R[i]] (R involution)

        A = LinearOperator((N, N), matvec=lambda x: pr(T(pr(x.ravel()))), dtype=float)
        w = eigs(
            A,
            k=k,
            which="LM",
            return_eigenvectors=False,
            tol=1e-10,
            v0=pr(np.random.default_rng(1).random(N)) if N > 50 else None,
        )
        assert abs(w.imag).max() < 1e-8, w
        res += [(x.real, "+" if sg > 0 else "-") for x in w]
    # commute test
    x = np.random.default_rng(2).random(N)
    assert abs(T(x[R]) - T(x)[R]).max() < 1e-12
    res.sort(reverse=True)
    L0 = res[0][0]
    return [(round(-W / np.pi * np.log(l / L0), 3), s) for l, s in res], N


for W in (6, 7, 8, 9, 10, 11):
    for d, signs in [(0, "++-++--++++"), (2, "+-++--++++"), (4, "+-++---"), (6, "+-++---")]:
        r, N = lev(W, d)
        print(W, d, N, " ".join(f"{a:.3f}{s}" for a, s in r[: len(signs)]), flush=True)
        if W == 11:
            assert max(signs.count("+"), signs.count("-")) < 9
            assert "".join(s for _, s in r[: len(signs)]) == signs
        if d == 2 and W in (6, 8, 10, 11):
            assert abs(r[1][0] - {6: 0.886, 8: 0.921, 10: 0.94, 11: 0.947}[W]) < 0.001
