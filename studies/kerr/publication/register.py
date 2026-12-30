"""Build the prospective predictions without using a wave calculation."""

from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
import json

here = Path(__file__).resolve().parent
source = here.parent / "family" / "leading.json"
doc = json.loads(source.read_text())


def expand(f, count):
    a = [Q(1)]
    for i in range(1, count):
        a.append(a[-1] * Q(2 * i - 5, 2 * i))
    p = list(map(Q, f["P"])) + [Q(0)] * count
    q = list(map(Q, f["Q"]))
    return [
        str(p[i] + sum(c * a[i - d] for d, c in enumerate(q) if d <= i))
        for i in range(count)
    ]


pred = {
    "basis_sha256": sha256(source.read_bytes()).hexdigest(),
    "L9": expand(doc["L"][9], 21),
    "L": {k: expand(doc["L"][k], 5) for k in range(19, 26)},
    "E": {k: expand(doc["E"][k], 5) for k in range(21, 24)},
}
print(json.dumps(pred, indent=2))
