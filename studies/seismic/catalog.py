"""Build a fresh extract from USGS ComCat (optional network operation).

This writes into a new directory. It cannot replace the paper's frozen copy.
Use python3 catalog.py new-directory on a machine with curl and Python 3.11+.
"""

import csv
import hashlib
import io
import itertools
import json
import subprocess
import sys
import time
from pathlib import Path
from urllib.parse import urlencode

BASE = "https://earthquake.usgs.gov/fdsnws/event/1/query"
BOXES = {
    "Japan": ("30.145", "41.278", "129.792", "142.119"),
    "Indonesia": ("-7.537", "5.703", "95.142", "107.051"),
    "SEAsia": ("20.633", "35.747", "67.588", "99.000"),
    "NAmerica": ("12.383", "61.143", "-145.547", "-46.318"),
}
KEYS = ["id", "time", "mag", "latitude", "longitude", "type"]
EXTRA = {
    "Philippines": ("5.8", "20.5", "116", "130"),
    "Alaska": ("47", "66", "-180", "-146"),
    "Andes": ("-46", "-5", "-82", "-66"),
    "SWPacific": ("-12", "-2", "145", "170"),
}
STARTS = [f"{y}-01-01" for y in range(1975, 2026, 10)] + ["2025-11-01"]


def query(box, start, end):
    # USGS permits up to 3660 days within a rectangle for magnitude order.
    return (
        BASE
        + "?"
        + urlencode(
            {
                "format": "csv",
                "starttime": start,
                "endtime": end,
                "minmagnitude": "4.5",
                "minlatitude": box[0],
                "maxlatitude": box[1],
                "minlongitude": box[2],
                "maxlongitude": box[3],
                "orderby": "magnitude",
            }
        )
    )


def sha(data):
    return hashlib.sha256(data).hexdigest()


def build(out, extra=False):
    out.mkdir(exist_ok=False)
    manifest = []
    rows = []
    for name, box in (EXTRA if extra else BOXES).items():
        table = {}
        for start, end in itertools.pairwise(STARTS):
            url = query(box, start, end)
            arg = [
                "curl",
                "--fail",
                "--silent",
                "--show-error",
                "--location",
                "--max-time",
                "90",
                "--retry",
                "3",
                "--compressed",
                url,
            ]
            raw = subprocess.check_output(arg)
            received = list(csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))))
            assert 0 < len(received) < 20000
            manifest.append(
                {
                    "region": name,
                    "url": url,
                    "received": len(received),
                    "sha256": sha(raw),
                }
            )
            (out / "sources.json").write_text(json.dumps(manifest, indent=2) + "\n")
            for r in received:
                assert r["time"] >= start and r["time"][:10] <= end
                if r["time"][:10] == end:
                    continue
                assert r["id"] not in table
                assert float(r["mag"]) >= 4.5
                table[r["id"]] = [name] + [r[k] for k in KEYS]
            print(name, start, len(received), len(table), flush=True)
            time.sleep(0.65)
        rows.extend(sorted(table.values(), key=lambda r: (r[2], r[1])))
    path = out / "events.csv"
    with path.open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["region", *KEYS])
        w.writerows(rows)
    print(sha(path.read_bytes()), len(rows))


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit("Specify a new directory for the public catalog extract")
    build(Path(sys.argv[1]), sys.argv[2:] == ["--extra"])
