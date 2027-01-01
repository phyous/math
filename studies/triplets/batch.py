import itertools
import sys
from concurrent.futures import ProcessPoolExecutor

from two import one


def schedule(j):
    a = 1 + j % 2
    p = [a, a + 2]
    if j <= 3:
        p.append(a + 4)
    return list(
        (112, j, i, t) for i, t in itertools.combinations_with_replacement(p, 2)
    )


if __name__ == "__main__":
    jobs = sum((schedule(j) for j in range(7)), [])
    if "cross" in sys.argv:
        jobs = [a for a in jobs if a[1] > 0 and a[2] != a[3]]
    with ProcessPoolExecutor(max_workers=int(sys.argv[1])) as pool:
        futures = [pool.submit(one, *job) for job in jobs]
        for res in futures:
            res.result()
