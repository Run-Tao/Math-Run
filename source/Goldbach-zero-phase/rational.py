"""Demodulate a single positive window at 2*pi/q for several denominators."""
import argparse
from math import gcd, pi, sqrt
from pathlib import Path
from statistics import mean

import numpy as np
from scipy.integrate import quad
import phase
import transfer
from slices import sieve

ROOT = Path(__file__).resolve().parent


def prediction(c):
    """Complex critical profile at pi, shared by the rescaled windows."""
    def f(y):
        return phase.bump(y)*np.exp(1j*(pi/4 - c*c*y*y/(2*pi)))
    x = quad(lambda y: float(f(y).real), 0, 1, points=[.5], epsabs=1e-12, epsrel=1e-12)[0]
    y = quad(lambda y: float(f(y).imag), 0, 1, points=[.5], epsabs=1e-12, epsrel=1e-12)[0]
    return complex(x, y) * sqrt(2) * c/pi


def demodulated(n, a, q, c, s, coeff):
    if not (0 < a < q and gcd(a, q) == 1 and c > 0):
        raise ValueError("need 0<a<q, (a,q)=1 and c>0")
    theta = 2*pi*a/q
    width = c*sqrt(n*(2*a/q))
    if width >= n*theta:
        raise ValueError("window reaches the origin")
    i, j = np.searchsorted(s, [n*theta-width, n*theta+width])
    z = np.sum(coeff[i:j] * phase.bump((s[i:j]-n*theta)/width)
               * np.exp(1j*(np.log(n)*s[i:j]-n*theta)))
    return z/n


def arithmetic(n, a, q, c, r, nodes):
    """Same normalized single center, using only the Mangoldt convolution."""
    theta = 2*pi*a/q
    eta = c*sqrt(2*a/(q*n))
    m = np.arange((n+1)//2, 3*n//2 + 1)
    t = n*np.log1p((m-n)/n)
    signal = (eta/m)*phase.bump(2*(m-n)/n)*transfer.inverse_b(eta*t, nodes)*r[m]
    return np.sum(signal*np.exp(-1j*theta*(t+n)))


def run(ns, qs, c, zeros):
    if min(qs) < 2 or not c > 0 or min(ns) < 2:
        raise ValueError("need q,N >= 2 and c>0")
    s, coeff = phase.pairs(zeros, max(ns)*pi + c*sqrt(max(ns)))
    mu, phi, _ = sieve(max(qs))
    v = phase.mangoldt(3*max(ns)//2)
    r = np.convolve(v, v)
    nodes = transfer.rule(112)
    P = prediction(c)
    rows = []
    for q in qs:
        scale = (mu[q]/phi[q])**2
        expected = scale*P
        block, errors = [], []
        for n in ns:
            v = demodulated(n, 1, q, c, s, coeff)
            arithmetic_v = arithmetic(n, 1, q, c, r, nodes)
            rows.append(dict(N=n, q=q, c=c, coefficient=scale, real=v.real, imag=v.imag,
                             theory_real=expected.real, theory_imag=expected.imag,
                             arithmetic_real=arithmetic_v.real, arithmetic_imag=arithmetic_v.imag))
            block.append(v)
            errors.append(abs(v-arithmetic_v)**2)
        avg = sum(block)/len(block)
        rms = sqrt(mean(abs(z-expected)**2 for z in block))
        print(f"{q:2d}  {scale:.5f}  {avg:.7f}  {expected:.7f}  {rms:.7f}  {sqrt(mean(errors)):.7f}")
    return rows


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--zeros", type=Path, default=ROOT/"zeros.txt")
    p.add_argument("--out", type=Path, default=ROOT)
    p.add_argument("--first", type=int, default=300)
    p.add_argument("--last", type=int, default=462)
    p.add_argument("--q", type=int, nargs="+", default=[2, 3, 4, 5, 6, 7, 8, 9, 10])
    p.add_argument("--c", type=float, default=5.)
    a = p.parse_args()
    print(" q  scale    mean                    profile*scale          rms to limit  rms to arith.")
    rows = run(range(a.first, a.last+1), a.q, a.c, np.loadtxt(a.zeros))
    a.out.mkdir(exist_ok=True, parents=True)
    phase.save(a.out/"rational.csv", rows)
