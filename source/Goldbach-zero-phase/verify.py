"""Re-run the numerical work in a fresh directory, then compare every cell."""
import argparse
import csv
from itertools import zip_longest
from math import isclose, isfinite
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import mpmath as mp

ROOT = Path(__file__).resolve().parent
COUNTS = {"slices.csv": 20, "phase.csv": 163, "bands.csv": 2119,
          "transfer.csv": 2119, "rational.csv": 1467}


def run(*args):
    subprocess.run([sys.executable, "-B", *args], cwd=ROOT, check=True)


def compare(file1, file2, count):
    with file1.open(encoding="utf-8", newline="") as a, file2.open(encoding="utf-8", newline="") as b:
        x, y = csv.reader(a), csv.reader(b)
        head = next(x)
        if next(y) != head:
            raise ValueError(f"headers differ in {file1.name}")
        seen, worst = 0, 0.
        for i, (old, new) in enumerate(zip_longest(x, y), 2):
            if not old or not new or len(old) != len(head) or len(new) != len(head):
                raise ValueError(f"missing field/row in {file1.name} line {i}")
            seen += 1
            for name, p, q in zip(head, old, new):
                u, v = float(p), float(q)
                if (not isfinite(u) or not isfinite(v) or
                    not isclose(u, v, rel_tol=2e-10, abs_tol=1e-9)):
                    raise ValueError(f"{file1.name} line {i} field {name} differs: {p}, {q}")
                worst = max(worst, abs(u-v))
        if count != seen:
            raise ValueError(f"{file1.name} has {seen} rows, expected {count}")
        print(f"verified {file1.name} rows={seen} max_abs_diff={worst:.4g}", flush=True)


def check_zeros():
    with mp.workdps(32):
        zs = list(map(mp.mpf, (ROOT/"zeros.txt").read_text(encoding="ascii").splitlines()))
        if len(zs) != 1400 or not all(0 < x < y for x, y in zip(zs, zs[1:])):
            raise ValueError("reference zeros must be 1400 strictly increasing positive ordinates")
        err = max(abs(mp.siegelz(g)) for g in zs)
        if not (err < mp.mpf("1e-16")):
            raise ArithmeticError(f"Hardy Z residual too large: {err}")
        print(f"checked {len(zs)} stored values, max |Z(t)| = {mp.nstr(err, 6)}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all-zeros", action="store_true", help="re-evaluate Hardy Z at all stored ordinates")
    a = parser.parse_args()
    run("-m", "unittest", "-v")
    if a.all_zeros:
        check_zeros()
    with TemporaryDirectory(dir=ROOT, prefix="verify-") as d:
        path = Path(d)
        run("slices.py", "--csv", str(path/"slices.csv"))
        run("phase.py", "--out", d)
        run("transfer.py", "--folder", d)
        run("rational.py", "--out", d)
        for name, count in COUNTS.items():
            compare(ROOT/name, path/name, count)
    print("All checks passed.")
