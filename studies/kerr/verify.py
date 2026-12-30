"""Test both local derivations, check source data, and certify interpolation rank.

Run with uv run --no-project --with sympy==1.14.0 python verify.py.
No access to the network is needed after SymPy is installed.
"""

import hashlib
import json
import re
from pathlib import Path

from sympy import Matrix, Rational, binomial, series, symbols
import b9_grade
import b9_local
import kerr

ROOT = Path(__file__).resolve().parent
L = ROOT / "data" / "L_Flux_EccEq_PN_10_Inf_v3.txt"
E = ROOT / "data" / "E_Flux_EccEq_PN_10_Inf_v2.txt"
E_SHA = "d0477cbbd4831d56d56a5452d22dc7d6eb5a9f33dd0116b0b3014976d889f1dc"
x, T = symbols("x T")
alpha = Rational(3, 2)


def read_published(path, digest):
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == digest
    inner = raw.decode().split("SeriesData[v, 0, {")[1].rsplit("}", 1)[0]
    terms = list(b9_grade.split_outer(inner, ","))
    assert len(terms) == 21
    return terms


def match_series(model, terms, k):
    """Check the ten explicit spin monomials in the archived small-e series."""
    order = terms[2 * k + k % 2]
    matches = re.findall(r"([+-]) \((\d+)\*a\^" + str(k) + r"\*e\^(\d+)\)/(\d+)", order)
    assert len(matches) == 10
    expected = {int(j) // 2: Rational(sign + n, d) for sign, n, j, d in matches}
    assert set(expected) == set(range(1, 11)) and all(
        int(j) % 2 == 0 for _, _, j, _ in matches
    )
    F = model[k].as_expr().subs(T, (1 - x) ** alpha)
    calculated = series(F, x, 0, 14).removeO().expand()
    assert calculated.coeff(x, 0) == 0
    for i, value in expected.items():
        assert calculated.coeff(x, i) == value, (k, i, calculated.coeff(x, i), value)
    return calculated


def check_rank():
    # Columns are 1,...,x^6, then (1-x)^(3/2) times 1,...,x^4.
    rows = Matrix(
        [
            [int(i == j) for j in range(7)]
            + [(-1) ** (i - j) * binomial(alpha, i - j) if i >= j else 0 for j in range(5)]
            for i in range(12)
        ]
    )
    assert rows[:11, :].rank() == 11
    assert rows.det() != 0
    print("PASS ranks through e^20 and e^22 in the proposed function class: 11, 12")
    print("12 by 12 determinant:", rows.det())


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so the assertions are active.")
    a = kerr.calculate()
    controls = b9_local.derive()
    b9_local.check(controls)
    for k, (p, q) in controls.items():
        target = (p + T * q).subs(b9_local.x, x)
        assert (a[k].as_expr() - target).expand() == 0, k
    print("PASS two implementations agree at every spin order 0 through 10")
    published_L = read_published(L, b9_grade.SHA)
    angular = match_series(a, published_L, 9)
    print("PASS 10 nonzero B9 coefficients from the v3 data file")
    predictions = json.loads((ROOT / "predictions.json").read_text())[
        "coefficients_by_power_of_e"
    ]
    assert set(predictions) == {"22", "24", "26"}
    for n, val in predictions.items():
        assert angular.coeff(x, int(n) // 2) == Rational(val)
    print("PASS predictions.json matches model (no new full Kerr coefficients tested)")
    energy = kerr.calculate(energy=True)
    published_E = read_published(E, E_SHA)
    for k in (7, 8, 9, 10):
        match_series(energy, published_E, k)
    print("PASS 40 nonzero energy coefficients from the v2 data file")
    check_rank()
    print("Formal spin-degree audit on the published angular momentum series at 9.5PN")
    b9_grade.main(L)


if __name__ == "__main__":
    main()
