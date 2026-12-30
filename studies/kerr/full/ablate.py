"""Repeat one mode of each transition run with the variable PN part of its log removed."""

import hashlib, json, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

here = Path(__file__).resolve().parent


def main(energy):
    p = 998244353
    probe = 12 if energy else 9
    hashes = {}
    with tempfile.TemporaryDirectory() as td:
        path = Path(td)
        for f in (here / ("energy" if energy else "frontier")).glob("*.hpp"):
            src = f.read_text()
            hashes[f.name] = hashlib.sha256(f.read_bytes()).hexdigest()
            if f.name == "flux.hpp":
                # Only consider l=m=2, n=-2. Preserve all constant and eccentricity logs.
                edits = [
                    (
                        "for (int i = 2; i <= 8; i++)",
                        "for(int i=1;i<=M;i++) for(int j=0;j<=EM;j++) logd[1].c[i][j]=0;\n      for (int i = 2; i <= 8; i++)",
                    ),
                    ("for (int n = -EM; n <= EM;", "for (int n = -2; n <= -2;"),
                ]
                for a, b in edits:
                    assert src.count(a) == 1
                    src = src.replace(a, b)
            (path / f.name).write_text(src)
        (path / "ablation.cpp").write_text("""
#include "flux.hpp"
int main(int argc,char**argv) {
 initU();int t=atoi(argv[1]);F q=F(2*t)/(1+t*t),kap=F(t*t-1)/(1+t*t);
 Orbit o(q);
 auto a=sector(2,2,q,kap,o,PROBE)*Diag(diagpow(-3*half));
 for(auto &x:a.c){for(F f:x)cout<<f<<" ";cout<<endl;}
}
""")
        exe = str(path / "ablation")
        subprocess.run(
            [
                "c++",
                "-std=c++17",
                "-O3",
                "-DEM=4",
                f"-DPROBE={probe}",
                "-DPRIME=998244353",
                str(path / "ablation.cpp"),
                "-o",
                exe,
            ],
            check=True,
        )

        def calc(t):
            s = subprocess.check_output([exe, str(t)], text=True)
            return t, [list(map(int, x.split())) for x in s.splitlines()]

        with ThreadPoolExecutor(max_workers=5) as pool:
            values = dict(
                pool.map(
                    calc,
                    [
                        s * t
                        for t in (range(3, 45) if energy else range(2, 42))
                        for s in (1, -1)
                    ],
                )
            )
        data = dict(prime=p, probe=probe, hashes=hashes, rows=values)
        path = here / "results" / ("nologE.json" if energy else "nolog.json")
        if path.exists():
            assert json.loads(path.read_text()) == json.loads(json.dumps(data))
        else:
            path.write_text(json.dumps(data, indent=1) + "\n")
        print("Done", len(values))


if __name__ == "__main__":
    main(False)
    main(True)
