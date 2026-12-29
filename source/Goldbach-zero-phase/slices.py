"""Exact certificate for the p=2 slice, diagonal sums and CRT projections."""
from fractions import Fraction as F
from math import ceil, log
import argparse
import csv
from pathlib import Path


def sieve(limit):
    """Moebius, Euler phi and Liouville on [1, limit]."""
    if limit < 1:
        raise ValueError("limit must be positive")
    mu = [1] * (limit + 1)
    phi = list(range(limit + 1))
    lam = [1] * (limit + 1)
    for p in range(2, limit + 1):
        if phi[p] != p:
            continue
        for d in range(p, limit + 1, p):
            mu[d] *= -1
            phi[d] -= phi[d] // p
        power = p
        while power <= limit:
            for d in range(power, limit + 1, power):
                lam[d] *= -1
                if power != p:
                    mu[d] = 0
            power *= p
    return mu, phi, lam


def log_bounds(n, k=8):
    """Rational enclosure of log(1+1/n) from its atanh series."""
    if n < 1 or k < 1:
        raise ValueError("need n,k >= 1")
    z = F(1, 2*n+1)
    lo = 2 * sum(z**j / j for j in range(1, 2*k, 2))
    return lo, lo + 2 * z**(2*k+1) / ((2*k+1) * (1-z*z))


def certificate():
    """Return a rigorous bound, conditional only on Ramare's published estimate."""
    mu, _, _ = sieve(686)
    m, units = F(), 0
    scale = 10**13
    for n in range(1, 687):
        m += F(mu[n], n)
        units += ceil(scale * m*m * log_bounds(n)[1])
    finite = F(units, scale)
    # log 687 > 6, since e < 11/4 and (11/4)^6 < 687.
    assert F(11, 4)**6 < 687
    upper_I = finite + F(1, 864)
    log2lo, log2hi = log_bounds(1)
    upper_slice = upper_I * log2hi**2
    assert finite < F(815, 1000)
    assert upper_I < F(817, 1000)
    assert upper_slice < F(393, 1000) < F(693, 1000) < log2lo
    return finite, upper_I, upper_slice


def coeff(R, p, mu):
    if R < 1 or p < 2:
        raise ValueError("R >= 1 and p >= 2 required")
    return [0.] + [mu[d] * log(min(p, R/d)) if d % p else 0.
                  for d in range(1, R+1)]


def diagonal(R, p, tables=None):
    """B_p(R)/p from the exact Selberg diagonalization, evaluated as floats."""
    mu, phi, _ = tables if tables is not None else sieve(max(R, p))
    if len(mu) <= max(R, p) or phi[p] != p-1:
        raise ValueError("prime p and sufficient tables required")
    a = coeff(R, p, mu)
    c = [a[d]/d if d else 0. for d in range(R+1)]
    return sum(phi[r] * sum(c[r::r])**2 for r in range(1, R+1) if r % p) / p


def crt_energy(N, signs):
    """Bessel's inequality with all squarefree divisors. Exact small-N check."""
    if N < 1 or len(signs) <= N:
        raise ValueError("need a sign table up to N")
    mu, phi, _ = sieve(N)
    divisors = [d for d in range(1, N+1) if N % d == 0 and mu[d]]
    def mean(m):
        return F(1 + sum(signs[k]*signs[m-k] for k in range(1, m)), m)
    A = {d: mean(N//d) for d in divisors}
    energy = {d: sum(mu[d//e]*A[e] for e in divisors if d % e == 0)**2 / phi[d]
              for d in divisors}
    singles = sum((energy[d] for d in divisors if d > 1 and phi[d] == d-1), F())
    return A[1], singles, sum(energy.values(), F())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path)
    parser.add_argument("--R", type=int, nargs="+", default=[100, 1000, 10000, 100000, 500000])
    parser.add_argument("--primes", type=int, nargs="+", default=[2, 3, 5, 11])
    a = parser.parse_args()
    for name, value in zip(("finite", "I", "slice2"), certificate()):
        print(f"{name} <= {value}   (about {float(value):.12g})")
    table = sieve(max(max(a.R), max(a.primes)))
    rows = []
    for R in a.R:
        for p in a.primes:
            v = diagonal(R, p, table)
            print(f"R={R:7} p={p:2}  B/p={v:.10f}   log(p)/(p-1)={log(p)/(p-1):.10f}")
            rows.append((R, p, v, log(p)/(p-1)))
    if a.csv:
        with a.csv.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["R", "p", "B_over_p", "claimed_limit"])
            writer.writerows(rows)


if __name__ == "__main__":
    main()
