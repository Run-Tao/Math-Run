"""Independent small checks of arithmetic and spectral normalizations."""
from fractions import Fraction as F
from math import gcd, lcm, log, pi, prod, sqrt
from pathlib import Path
import unittest

import mpmath as mp
import numpy as np
from scipy.integrate import quad

import phase
import rational
import slices
import transfer

ROOT = Path(__file__).resolve().parent


def factor(n):
    factors = []
    p = 2
    while p*p <= n:
        while n % p == 0:
            n //= p
            factors.append(p)
        p += 1
    if n > 1:
        factors.append(n)
    return factors


def powers(n):
    p = set(factor(n))
    return log(next(iter(p))) if len(p) == 1 else 0.


def lcut(n, R, mu):
    return sum(mu[d]*log(R/d) for d in range(1, n+1) if n % d == 0 and d <= R)


class Arithmetic(unittest.TestCase):
    def test_sieves(self):
        mu, phi, lam = slices.sieve(400)
        v = phase.mangoldt(400)
        for n in range(1, 401):
            f = factor(n)
            self.assertEqual(lam[n], (-1)**len(f))
            self.assertEqual(mu[n], 0 if len(set(f)) != len(f) else lam[n])
            self.assertEqual(phi[n], sum(gcd(k, n) == 1 for k in range(n)))
            self.assertAlmostEqual(v[n], powers(n), places=13)

    def test_slice_and_correlation(self):
        mu, _, _ = slices.sieve(200)
        for R in (5, 17, 31):
            for p in (2, 3, 5):
                a = slices.coeff(R, p, mu)
                for n in range(p, 200, p):
                    m = n//p
                    val = sum(a[d] for d in range(1, R+1) if m % d == 0)
                    self.assertAlmostEqual(lcut(n, R, mu), val, places=12)
                    if m > 1:
                        rhs = powers(m)-lcut(m, R, mu)
                        if m % p:
                            rhs -= powers(m)-lcut(m, R/p, mu)
                        self.assertAlmostEqual(powers(n)-val, rhs, places=12)
                # Exact finite sum before replacing congruence counts by lengths.
                M = 33
                lhs = sum(lcut(p*n, R, mu)*lcut(p*(M-n), R, mu) for n in range(1, M))
                rhs = 0.
                for d in range(1, R+1):
                    for e in range(1, R+1):
                        if M % gcd(d, e) == 0:
                            count = sum((M-x) % e == 0 for x in range(d, M, d))
                            self.assertLessEqual(abs(count-M/lcm(d, e)), 1+1e-12)
                            rhs += a[d]*a[e]*count
                self.assertAlmostEqual(lhs, rhs, places=11)

    def test_middle_third(self):
        mu, _, _ = slices.sieve(151)
        for N in range(6, 152):
            R = N/3
            delta = [0.] + [powers(n)-lcut(n, R, mu) for n in range(1, N)]
            left = sum(delta[m]*delta[N-m] for m in range(1, N))
            right = -2*log(R)*delta[N-1] + sum(
                mu[m]*mu[N-m]*log(m/R)*log((N-m)/R)
                for m in range(1, N) if N < 3*m < 2*N)
            self.assertAlmostEqual(left, right, places=11)

    def test_diagonal(self):
        for R, p in ((4, 5), (17, 2), (31, 5), (64, 3)):
            mu, _, _ = slices.sieve(R)
            a = slices.coeff(R, p, mu)
            direct = sum(a[d]*a[e]/lcm(d, e) for d in range(1, R+1)
                         for e in range(1, R+1))/p
            self.assertAlmostEqual(slices.diagonal(R, p), direct, places=12)

    def test_enclosures(self):
        with mp.workdps(48):
            for n in (1, 2, 3, 5, 15, 90, 686):
                low, high = slices.log_bounds(n, k=5)
                v = mp.log1p(1/mp.mpf(n))
                self.assertLess(mp.mpf(low.numerator)/low.denominator, v)
                self.assertGreater(mp.mpf(high.numerator)/high.denominator, v)
        part, integral, energy = slices.certificate()
        self.assertEqual(part, F(2037271822623, 2500000000000))
        self.assertLess(integral, F(817, 1000))
        self.assertLess(energy, F(393, 1000))

    def test_crt(self):
        _, _, signs = slices.sieve(420)
        for n in list(range(1, 111)) + [128, 144, 210, 231, 360, 420]:
            a, one, total = slices.crt_energy(n, signs)
            self.assertLessEqual(a*a+one, total)
            self.assertLessEqual(total, 1)
            direct = [1]+[signs[j]*signs[n-j] for j in range(1, n)]
            levels = {}
            # Product indicators for prime divisibility span the partition by
            # gcd(m, rad n), also when n is not squarefree.
            rad = prod(set(factor(n)))
            for m, value in enumerate(direct):
                levels.setdefault(gcd(m, rad), []).append(value)
            norm = sum(F(sum(b)**2, n*len(b)) for b in levels.values())
            self.assertEqual(norm, total)

    def test_character_model(self):
        for q in (3, 7, 11, 19):
            n = q*60
            def f(k):
                while k % q == 0:
                    k //= q
                return 1 if pow(k, (q-1)//2, q) == 1 else -1
            signs = [0]+[f(k) for k in range(1, n+1)]
            a, _, total = slices.crt_energy(n, signs)
            self.assertLessEqual(a, -1+F(2, q))
            self.assertLessEqual(total, 1)


class Spectrum(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.zs = np.loadtxt(ROOT/"zeros.txt")

    def test_zero_table(self):
        self.assertTrue(np.all(np.diff(self.zs) > 0))
        with mp.workdps(32):
            raw = (ROOT/"zeros.txt").read_text(encoding="ascii").splitlines()
            for j in (1, 2, 11, 100, 400, 911, 1400):
                self.assertLess(abs(mp.siegelz(mp.mpf(raw[j-1]))), mp.mpf("1e-16"))
        with self.assertRaises(ValueError):
            phase.pairs(self.zs[:12], 100.)

    def test_cardinal(self):
        grid = np.linspace(-pi, pi, 2005)
        periodic = sum(phase.cardinal(grid + 2*pi*k) for k in (-1, 0, 1))
        self.assertLess(np.max(np.abs(periodic-1)), 2e-14)
        for k in (0, 1, 2, 7, 25):
            mass = quad(lambda v: float(phase.cardinal(v))*np.cos(k*v), 0, pi+phase.DELTA,
                        points=[pi-phase.DELTA, pi], epsabs=1e-12, limit=200)[0]/pi
            self.assertAlmostEqual(mass, int(k == 0), places=10)

    def test_beta_magnitudes(self):
        s, v = phase.pairs(self.zs, 65.)
        separate = []
        for i, x in enumerate(self.zs[:30]):
            for j, y in enumerate(self.zs[:30]):
                if i <= j and x+y <= 65:
                    m = (2 if i != j else 1)*sqrt(
                        pi * np.sinh(pi*(x+y))/((x+y)*np.cosh(pi*x)*np.cosh(pi*y)))
                    separate.append((x+y, m))
        self.assertTrue(np.allclose(s, [a for a, _ in sorted(separate)]))
        self.assertTrue(np.allclose(abs(v), [a for _, a in sorted(separate)], rtol=2e-12))

    def test_ordered_mpmath(self):
        # Direct complex gamma quotient, all ordered pairs, no scipy loggamma.
        with mp.workdps(45):
            z = [mp.mpf(x) for x in (ROOT/"zeros.txt").read_text().splitlines()[:24]]
            n = 15
            def W(t):
                u = (abs(t)-3*mp.pi/4)/(mp.pi/2)
                return 1 if u <= 0 else 0 if u >= 1 else 1/(1+mp.exp(1/(1-u)-1/u))
            ans, mass = mp.mpf("0"), mp.mpf("0")
            for x in z:
                for y in z:
                    w = W((x+y)/n)
                    if w:
                        b = mp.beta(mp.mpc("0.5", x), mp.mpc("0.5", y))
                        ans += 2*w*mp.re(b*mp.exp(1j*(x+y)*mp.log(n)))
                        mass += 2*w*abs(b)
            s, a = phase.pairs(self.zs, (pi+phase.DELTA)*n)
            q, cost = phase.series(n, s, a, phase.cardinal(s/n))
            self.assertAlmostEqual(q, float(ans), places=10)
            self.assertAlmostEqual(cost, float(mass), places=10)

    def test_profile(self):
        # Independent evaluation before completing the square. The compact
        # Fourier transform is integrated with a Gauss-Legendre rule.
        y, w = np.polynomial.legendre.leggauss(280)
        amp = w*phase.bump(y)/(2*pi)
        for c in (2., 3., 5.):
            pts = np.arange(-110., 110.001, .025)
            fourier = np.cos(pts[:, None]*y) @ amp
            estimate = np.trapezoid(fourier*np.cos(pi*pts**2/(2*c*c)), pts)
            self.assertAlmostEqual(estimate, phase.profile(c), delta=4e-6)

    def test_reference_rows(self):
        r, b = phase.experiment([300, 331, 420, 462], self.zs, [1., 5.])
        self.assertEqual(len(b), 8)
        self.assertLess(r[1]["R"], 1e-14)
        self.assertAlmostEqual(r[2]["R_over_N"], 3.797708, places=6)
        self.assertAlmostEqual(r[2]["one_plus_Z_over_N"], 3.838323, places=6)
        self.assertAlmostEqual(r[2]["absolute"]/420, 130.626043, places=6)

    def test_arithmetic_transfer(self):
        v = phase.mangoldt(700)
        r = np.convolve(v, v)
        cs = [1., 5., 12.]
        for n in (301, 420, 462):
            a, h = transfer.arithmetic(n, cs, r, transfer.rule(112))
            p, q = transfer.arithmetic(n, cs, r, transfer.rule(164))
            self.assertLess(np.max(abs(a-p)) + np.max(abs(q-h)), 1e-11)
            m = np.arange((n+1)//2, 3*n//2+1)
            t = n*np.log(m/n)
            for i, c in enumerate(cs):
                eta = c/sqrt(n)
                b = transfer.inverse_b(eta*t, transfer.rule(164))
                y = np.sum(eta/m*b*phase.bump(2*(m-n)/n)*np.cos(pi*t)*r[m])
                self.assertAlmostEqual((-1)**n*y, a[i]-h[i], places=10)

    def test_inverse_b(self):
        for x in (0., 6., 32., 179.):
            direct = quad(lambda z: float(phase.bump(z))*np.cos(x*z), 0., 1.,
                          points=[.5], limit=500, epsabs=1e-12)[0]/pi
            self.assertAlmostEqual(transfer.inverse_b(np.array(x), transfer.rule(112)),
                                   direct, places=11)

    def test_complex_inversion_sign(self):
        # Fourier inversion for a genuinely non-even g. A periodic integral
        # on a zero-padded grid equals the finite convolution without aliasing.
        n, q, c, period = 301, 3, 5., 2048
        theta = 2*pi/q
        v = phase.mangoldt(3*n//2)
        r = np.convolve(v, v)
        nodes = transfer.rule(112)
        eta = c*sqrt(2/(q*n))
        k = np.arange(-n//2, n//2+1)
        t = n*np.log1p(k/n)
        g = np.zeros(period, dtype=complex)
        g[k] = (phase.bump(2*k/n)*n/(n+k)*eta*
                transfer.inverse_b(eta*t, nodes)*np.exp(-1j*theta*t))
        grid = np.arange(period)*(2*pi/period)
        hat = np.fft.ifft(g)*period
        minus = np.fft.fft(v, period)
        direct = g[k] @ r[n+k]
        good = np.mean(hat*minus**2*np.exp(1j*grid*n))
        bad = np.mean(hat*np.conj(minus)**2*np.exp(-1j*grid*n))
        self.assertLess(abs(good-direct)/n, 1e-11)
        self.assertGreater(abs(bad-direct)/n, .1)
        ref = rational.arithmetic(n, 1, q, c, r, nodes)
        self.assertLess(abs(ref-direct*np.exp(-1j*theta*n)/n), 1e-12)

    def test_rational_means(self):
        # Independent complex arithmetic convolution versus a single-sided sum.
        ns = range(379, 391)
        s, coeff = phase.pairs(self.zs, 1600.)
        v = phase.mangoldt(600)
        r, nodes = np.convolve(v, v), transfer.rule(112)
        for q in (2, 3, 4, 6, 9):
            block = np.array([rational.demodulated(n, 1, q, 5., s, coeff) for n in ns])
            arith = np.array([rational.arithmetic(n, 1, q, 5., r, nodes) for n in ns])
            self.assertLess(max(abs(block-arith)), .02)
            if q in (3, 6):
                self.assertGreater(block.real.mean(), .22)
            elif q in (4, 9):
                self.assertLess(abs(block.mean()), .04)
        self.assertAlmostEqual(phase.profile(5.), rational.prediction(5.).real, places=11)


if __name__ == "__main__":
    unittest.main()
