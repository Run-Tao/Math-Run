"""Arithmetic cross-check for the parity window and its odd-target correction."""
import argparse
import csv
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
import phase

ROOT = Path(__file__).resolve().parent


def rule(order):
    z, w = leggauss(order)
    x = (z+3)/4
    return x, w*phase.bump(x)/(4*np.pi)


def inverse_b(y, nodes):
    x, w = nodes
    # Even transform. Integral on [0,1/2] is elementary.
    return .5/np.pi*np.sinc(y/(2*np.pi)) + np.sum(np.cos(y[..., None]*x)*w, axis=-1)


def arithmetic(n, cs, r, nodes):
    m = np.arange((n+1)//2, (3*n)//2 + 1)
    t = m-n
    v = n*np.log1p(t/n)
    eta = np.array(cs)[:, None] / np.sqrt(n)
    b = inverse_b(eta*v, nodes)
    w = (eta*b * phase.bump(2*t/n) * np.cos(np.pi*(v-t))) / m
    total = np.sum(w*r[m], axis=1)
    odd = 2*np.sum(w[:, m % 2 == 1]*r[m[m % 2 == 1]], axis=1)
    return total, odd


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--folder", type=Path, default=ROOT)
    p.add_argument("--order", type=int, default=112)
    args = p.parse_args()
    with (args.folder/"bands.csv").open(encoding="utf-8") as f:
        targets = {}
        for row in csv.DictReader(f):
            targets.setdefault(int(row["N"]), []).append(row)
    nodes = rule(args.order)
    v = phase.mangoldt(3*max(targets)//2)
    r = np.convolve(v, v)
    rows = []
    for n, group in sorted(targets.items()):
        cs = [float(row["c"]) for row in group]
        plain, odds = arithmetic(n, cs, r, nodes)
        for orig, c, a, h in zip(group, cs, plain, odds):
            raw = float(orig["normalized"])
            ref = float(orig["profile"])
            rows.append(dict(N=n, c=c, spectral=raw, arithmetic=a-h, untwisted=a,
                             odd_correction=h, profile=ref, transfer_error=raw-(a-h)))
    phase.save(args.folder/"transfer.csv", rows)
    print(" c        Z/N     arithmetic   untwisted   2*odd       profile  rms(diff)")
    for c in cs:
        selected = [r for r in rows if r["c"] == c]
        means = [np.mean([r[k] for r in selected])
                 for k in ("spectral", "arithmetic", "untwisted", "odd_correction", "profile")]
        rms = np.sqrt(np.mean([r["transfer_error"]**2 for r in selected]))
        print(f"{c:5g}", *(f"{m:10.6f}" for m in means+[rms]))


if __name__ == "__main__":
    main()
