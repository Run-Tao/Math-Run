"""Signed, absolute and parity-band sums over a finite file of zeta zeros.

All frequencies are in radians. Positive ordinates are counted with their
multiplicities. The parity window has weight 1/2 at each of +pi and -pi.
"""
import csv
import argparse
from pathlib import Path
import numpy as np
from scipy.special import loggamma, expit
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parent
DELTA = np.pi/4
C_VALUES = (0.25, 0.5, 1., 1.5, 2., 3., 4., 5., 6., 7., 8., 10., 12.)


def transition(u):
    """C-infinity decrease from one to zero on the unit interval."""
    u = np.asarray(u, float)
    inside = (u > 0) & (u < 1)
    t = np.where(inside, u, 0.5)
    return np.where(inside, expit(1/t-1/(1-t)), (u <= 0).astype(float))


def cardinal(nu):
    return transition((np.abs(nu) - (np.pi-DELTA))/(2*DELTA))


def bump(x):
    return transition(2*np.abs(x)-1)


def profile(c):
    """Real part of the critical Fresnel integral, in compact Fourier form."""
    if c <= 0:
        raise ValueError("positive c required")
    def f(x):
        return float(bump(x))*np.cos(np.pi/4 - c*c*x*x/(2*np.pi))
    v, err = quad(f, 0, 1, points=(0.5,), epsabs=1e-12, epsrel=1e-12, limit=300)
    if err > 1e-9:
        raise ArithmeticError("Fresnel integral error")
    return np.sqrt(2.) * c * v / np.pi


def mangoldt(n):
    out = np.zeros(n+1, float)
    composite = np.zeros(n+1, bool)
    for p in range(2, n+1):
        if not composite[p]:
            composite[p*p::p] = True
            x = p
            while x <= n:
                out[x] = np.log(p)
                x *= p
    return out


def pairs(zeros, ceiling):
    zs = np.asarray(zeros, float)
    if (zs.ndim != 1 or len(zs) < 1 or not np.all(np.isfinite(zs))
            or zs[0] <= 0 or np.any(np.diff(zs) < 0)):
        raise ValueError("need ordered positive ordinates")
    if zs[-1] + zs[0] <= ceiling:
        raise ValueError("zero file too short for the sum cutoff")
    zs = zs[zs <= ceiling-zs[0]]
    if len(zs) == 0:
        return np.empty(0), np.empty(0, complex)
    # i <= j with weight two on distinct indices. Use loggamma before exponentiating.
    i, j = np.triu_indices(len(zs))
    s = zs[i]+zs[j]
    keep = s <= ceiling
    s, i, j = s[keep], i[keep], j[keep]
    lg = loggamma(.5+1j*zs)
    coeff = (1+(i != j).astype(float))*np.exp(lg[i]+lg[j]-loggamma(1+1j*s))
    order = np.argsort(s)
    return s[order], coeff[order]


def series(n, s, coeff, weights):
    """2 Re of the positive ordered double sum, and the corresponding L1 cost."""
    z = weights*coeff*np.exp(1j*np.log(n)*s)
    return 2*z.real.sum(), 2*np.abs(z).sum()


def experiment(targets, zeros, cs=C_VALUES):
    targets = tuple(targets)
    if not targets or min(targets) < 4 or len(cs) == 0 or min(cs) <= 0:
        raise ValueError("nonempty inputs and N >= 4, c > 0 required")
    if max(cs) >= np.pi*np.sqrt(min(targets)):
        raise ValueError("parity window would reach the origin")
    top = max(targets)
    limit = max((np.pi+DELTA)*top, np.pi*top+max(cs)*np.sqrt(top))
    s, coeff = pairs(zeros, limit)
    lam = mangoldt(top)
    psi = np.cumsum(lam)
    full_results, bands = [], []
    profiles = {c: profile(c) for c in cs}
    for n in targets:
        r = float(lam[1:n] @ lam[n-1:0:-1])
        m = np.searchsorted(s, (np.pi+DELTA)*n, side="right")
        z, absolute = series(n, s[:m], coeff[:m], cardinal(s[:m]/n))
        row = dict(N=n, R=r, psi=psi[n], Z=z, absolute=absolute, R_over_N=r/n,
                   one_plus_Z_over_N=1+z/n, centered_error=(r-(2*psi[n]-n)-z)/n)
        full_results.append(row)
        # Centered index in units of sqrt(N). The half weight cancels 2 Re.
        a, b = np.searchsorted(s, np.pi*n+np.array([-max(cs), max(cs)])*np.sqrt(n))
        u = (s[a:b]-np.pi*n)/np.sqrt(n)
        real = (coeff[a:b]*np.exp(1j*np.log(n)*s[a:b])).real
        for c in cs:
            j, k = np.searchsorted(u, [-c, c])
            value = np.sum(real[j:k]*bump(u[j:k]/c))
            bands.append(dict(N=n, c=c, eta=c/np.sqrt(n), Zpi=value,
                              normalized=(-1)**n*value/n, profile=profiles[c]))
    return full_results, bands


def save(file, rows):
    with file.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--zeros", type=Path, default=ROOT/"zeros.txt")
    p.add_argument("--first", type=int, default=300)
    p.add_argument("--last", type=int, default=462)
    p.add_argument("--out", type=Path, default=ROOT)
    args = p.parse_args()
    targets = range(args.first, args.last+1)
    full, bands = experiment(targets, np.loadtxt(args.zeros))
    args.out.mkdir(exist_ok=True, parents=True)
    save(args.out/"phase.csv", full)
    save(args.out/"bands.csv", bands)
    print("N   R/N   1+Z/N   absolute/N   (R-2psi+N-Z)/N")
    for row in full:
        n = row["N"]
        if n % 30 in (0, 1) or n == args.last:
            print(n, *(f"{x:.6f}" for x in [row["R_over_N"], row["one_plus_Z_over_N"],
                                            row["absolute"]/n, row["centered_error"]]))
    print("c    mean signed ratio    limiting profile   rms deviation")
    for c in C_VALUES:
        selected = np.array([r["normalized"] for r in bands if r["c"] == c])
        ref = profile(c)
        print(f"{c:5g}    {np.mean(selected):.7f}          {ref:.7f}       {np.sqrt(np.mean((selected-ref)**2)):.7f}")


if __name__ == "__main__":
    main()
