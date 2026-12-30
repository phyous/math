# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.4.2"]
# ///
import numpy as np
from numpy.polynomial.legendre import leggauss

# shadow. integrate the seven intervals with 80 point Gauss--Legendre.
nodes, weights = leggauss(80)
end = np.arange(39, 54, 2) / 100
y = np.add.outer(end[:-1] + 0.01, nodes * 0.01)
v = np.array(
    [
        0.1164815734535922,
        -0.532286040558444,
        1,
        -0.9869143048611579,
        0.5384731442687682,
        -0.1535790509035807,
        0.01782467842704035,
    ]
)
a = np.arange(7) % 2
diff = []
for x in np.linspace(0, 0.75, 2417):
    f = 1 - np.sqrt(1 - y * y - x * x)
    sig = (1 - 0.4 * f - 0.2 * f * f) @ weights * 0.01
    diff.append((abs(v @ sig), abs(v @ sig) / (a @ sig)))
print("quadrature maxima", np.max(diff, axis=0))
assert 2.15e-12 < max(t[0] for t in diff) < 2.18e-12
assert max(t[1] for t in diff) < 5.4e-11
