# /// script
# requires-python = ">=3.12"
# dependencies = ["numpy==2.4.2"]
# ///
import numpy as np


# mean age is a sum over tail events. Directly transfer the probability
# of no success, using physical slots read backwards from each phase.
def moments(gaps, switch):
    sent = np.zeros(sum(gaps), int)
    sent[np.cumsum(gaps) - 1] = 1
    T = np.array([[1 - switch, switch], [switch, 1 - switch]])
    R = np.array([T if not b else np.diag([1, 0]) @ T for b in sent])
    tail = []
    dist = np.ones((len(R), 2)) * 0.5
    for lag in range(440):
        dist = np.einsum("ni,nij->nj", dist, np.roll(R, lag, axis=0))
        tail.append(dist.sum() / len(R))
    assert tail[-1] < 1.0e-22
    return sum(tail), tail[3]


a, b = moments([1, 2] * 10, 0.9), moments([1] * 10 + [2] * 10, 0.9)
print("ages", a, b, "reduction", 1 - a[0] / b[0])
assert abs(a[0] - 196 / 153) < 1e-12 and abs(b[0] - 2.78464) < 0.000005
c, d = moments([1, 2], 0.25), moments([1, 1, 2, 2], 0.25)
print("deadline reversal", c, d)
assert c[0] < d[0] and abs(c[1] - 9 / 32) < 1e-11 and abs(d[1] - 53 / 192) < 1e-11
