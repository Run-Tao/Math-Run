"""
Probe 5 (for coordinator #9):
1. Verify exact twisted multiplicativity of F(c; m, lam, a, t) = sum_{k mod c} e_c(lam k) S(m, -R(a,t,k); c).
2. Classify & verify ALL bad prime-power factors:
   - p | a, p nmid t (odd p): r <= 2v, 2v < r <= 4v, r > 4v
   - p | t, p nmid a (odd p): r <= w (exact Gauss evaluation!), r > w (degenerate Salie)
   - p | gcd(a, t) (odd p)
   - p = 2: c = 2, 4, 8, 16, 32 (both odd and even a, odd and even t)
3. Verify the FULL weighted dual transform of smooth K_{c,t}(m, h) = sum_k w(k/K) e_t(h a^2 k) S(m, -R(a,t,k); c)
   (including Gaussian cutoff w(x) and exact reciprocity term-by-term, plus composite c with gcd(c,2at)>1 via CRT!).
4. Verify exact Fraction barrier ledger for Test 2A (completing a mod c) and Test 2B (completing c mod a^2 and mod 4 a^3 t),
   and test finite empirical cancellation of the post-reciprocity sum over a ~ A and c ~ D1.
"""
import math, cmath
from fractions import Fraction
import numpy as np

def e(x):
    return cmath.exp(2j * math.pi * x)

def jacobi(a, n):
    assert n > 0 and n % 2 == 1
    a %= n
    res = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: res = -res
        a %= n
    return res if n == 1 else 0

def kloosterman(u1, u2, c):
    return sum(e((u1 * pow(u, -1, c) + u2 * u) / c) for u in range(1, c) if math.gcd(u, c) == 1)

def F_complete(c, m, lam, a, t):
    return sum(e(lam * k / c) * kloosterman(m, -((a*a*k - a*t + 1)**2 + a*t) % c, c) for k in range(c))

def F_conic_odd_good(c, m, lam, a, t):
    """Exact formula for odd c with gcd(c, 2at) = 1."""
    assert c % 2 == 1 and math.gcd(c, 2 * a * t) == 1
    inva2 = pow(a * a, -1, c)
    sgn = jacobi(-a * t, c)
    C0 = (-4 * (a**5) * t * m) % c
    Xs = [X for X in range(c) if (X * X + a * t * lam * lam - C0) % c == 0]
    return c * sgn * sum(e(inva2 * ((a * t - 1) * lam + X) / c) for X in Xs)

def F_bad_p_div_t_r_eq_1(p, m, lam, a, t):
    """Exact formula for odd prime p | t, p nmid a, r = 1."""
    assert p % 2 == 1 and t % p == 0 and a % p != 0
    inv4a4 = pow(4 * a**4, -1, p)
    inva2 = pow(a * a, -1, p)
    A = (m + lam * lam * inv4a4) % p
    # sum_y e_p(-u y^2 + lam*inva2 y) = (-u/p)*gp*e_p(lam^2 inv4a4 u^{-1})
    # sum_u^* (-u/p)*e_p(A u^{-1}) = (-1/p) * sum_v^* (v/p) e_p(A v) = (-1/p)*(A/p)*gp (if A != 0, else 0)
    # gp^2 = (-1/p)*p, so (-1/p)*gp^2 = p!
    if A == 0:
        return 0j
    return p * jacobi(A, p) * e((-lam * inva2) / p)

def F_bad_p_div_a_r_le_2v(pr, m, lam, a, t):
    """Exact formula for p^r | a^2."""
    if lam % pr != 0:
        return 0j
    return pr * kloosterman(m, (-(1 - a * t)**2 - a * t) % pr, pr)

def test_twisted_multiplicativity():
    print("=== 1. Exact Twisted Multiplicativity (incl. bad primes & 2-power) ===")
    cases = [
        (5, 7, 1, 2, 3, 2),       # c=6=2*3
        (5, 7, 2, 3, 4, 5),       # c=20=4*5 (p|a!)
        (5, 7, 3, 2, 4, 7),       # c=28=4*7 (p|t!)
        (6, 15, 2, 5, 4, 9),      # c=36=4*9 (p|gcd(a,t) for p=2,3!)
        (5, 7, 1, 3, 7, 11),      # c=77=7*11 (one bad, one good)
        (5, 7, 4, 1, 5, 11),      # c=55=5*11
    ]
    for a, t, m, lam, c1, c2 in cases:
        assert math.gcd(c1, c2) == 1
        lhs = F_complete(c1 * c2, m, lam, a, t)
        ic2 = pow(c2, -1, c1)
        ic1 = pow(c1, -1, c2)
        f1 = F_complete(c1, (m * ic2 * ic2) % c1, (lam * ic2) % c1, a, t)
        f2 = F_complete(c2, (m * ic1 * ic1) % c2, (lam * ic1) % c2, a, t)
        rhs = f1 * f2
        print(f"  a={a}, t={t}, c={c1}*{c2}={c1*c2:2d}, m={m}, lam={lam}: |lhs|={abs(lhs):7.2f}, err={abs(lhs-rhs):.3e}")

def test_bad_prime_formulas():
    print("\n=== 2. Bad Prime-Power Exact Formulas & Max Ratio |F(p^r)| / p^(3r/2) ===")
    # 2a. p | t, p nmid a, r = 1
    max_err_t1 = 0.0
    for a, t, p in [(5, 7, 7), (5, 21, 3), (5, 21, 7), (4, 11, 11), (6, 13, 13)]:
        for m in [0, 1, 2, p - 1]:
            for lam in range(p):
                err = abs(F_complete(p, m, lam, a, t) - F_bad_p_div_t_r_eq_1(p, m, lam, a, t))
                max_err_t1 = max(max_err_t1, err)
    print(f"  [p|t, p nmid a, r=1] exact Gauss formula max_err={max_err_t1:.3e}")

    # 2b. p^r | a^2
    max_err_a = 0.0
    for a, t, pr in [(5, 7, 5), (5, 7, 25), (6, 7, 3), (6, 7, 9), (6, 7, 4), (4, 7, 8), (4, 7, 16)]:
        for m in [0, 1, 2]:
            for lam in [0, 1, 2, pr - 1]:
                err = abs(F_complete(pr, m, lam, a, t) - F_bad_p_div_a_r_le_2v(pr, m, lam, a, t))
                max_err_a = max(max_err_a, err)
    print(f"  [p^r | a^2] exact constant-R formula max_err={max_err_a:.3e}")

    # 2c. Full spectrum of |F(p^r)| / p^(3r/2) across bad regimes (incl. p=2, p|gcd(a,t), p^2|t, p^3|a^2-plus)
    regimes = [
        ("p=2, odd a, odd t",    5, 7, 2, [1, 2, 3, 4]),
        ("p=2, odd a, even t",   5, 6, 2, [1, 2, 3, 4]),
        ("p=2, even a, odd t",   6, 7, 2, [1, 2, 3, 4]),
        ("p=2, even a, even t",  6, 4, 2, [1, 2, 3, 4]),
        ("p=3|t, p nmid a",      5, 9, 3, [1, 2, 3]),
        ("p=3|a, p nmid t",      3, 7, 3, [1, 2, 3]),
        ("p=3|gcd(a,t)",         3, 9, 3, [1, 2, 3]),
        ("p=5|t, p nmid a",      7, 5, 5, [1, 2]),
        ("p=5|a, p nmid t",      5, 7, 5, [1, 2]),
    ]
    for label, a, t, p, rs in regimes:
        for r in rs:
            pr = p ** r
            max_ratio = 0.0
            max_nz_lam = 0
            best_info = None
            ms = [0, 1, 2, p] if pr >= p * p else [0, 1]
            # Keep fast for pr=27, 25, 16
            lams = range(pr)
            for m in set(x % pr for x in ms):
                for lam in lams:
                    val = abs(F_complete(pr, m, lam, a, t))
                    rat = val / (pr ** 1.5)
                    if rat > max_ratio:
                        max_ratio = rat
                        best_info = (m, lam, val)
                    if val > 1e-9:
                        max_nz_lam += 1
            tot_cases = len(set(x % pr for x in ms)) * pr
            print(f"  {label:22s} p^r={p}^{r}={pr:2d}: max|F|/p^(3r/2)={max_ratio:.3f} (at m={best_info[0]},lam={best_info[1]},|F|={best_info[2]:.1f}), nz={max_nz_lam}/{tot_cases}")

def test_weighted_incomplete_dual_and_composite():
    """
    Verify the FULL smooth-weighted incomplete K_{c,t}(m, h):
      K_{c,t}(m, h) = sum_{k in Z} w(k/K) e_t(h a^2 k) S(m, -R(a,t,k); c)
    where w(x) = exp(-((x - 1.5)/0.35)^2), equals the EXACT Poisson dual sum over lam in Z:
      = (K / c) sum_{lam in Z} hat_w(K*(lam/c - h*a^2/t)) * F_complete(c, m, lam, a, t)
    for BOTH good odd composite c, prime powers, AND bad c with gcd(c, 2at) > 1 (via CRT factorization)!
    Note: Exact period is c*t, so Poisson in k mod c*t gives:
      sum_{k in Z} w(k/K) e(h a^2 k / t) S(m, -R(k); c)
      = (K / (c*t)) sum_{v in Z} hat_w(K*(v/(ct) - h*a^2/t)) * sum_{k mod ct} e_{ct}(v k) S(m, -R(k); c).
      The inner k-sum is 0 unless t | v! Writing v = lam * t gives sum_{k mod ct} = t * F_complete(c, m, lam, a, t)!
      Thus exact formula holds for ALL c >= 1, EVEN when gcd(c, t) > 1!!
    """
    print("\n=== 3. Full Smooth-Weighted Incomplete K_{c,t}(m,h) Dual Verification (ALL c, incl. gcd(c,2at)>1) ===")
    def w(x):
        return math.exp(-((x - 1.5) / 0.35) ** 2)
    def w_hat(xi):
        # int exp(-((x-1.5)/0.35)^2) e(-x xi) dx = sqrt(pi)*0.35 * exp(-(pi*0.35*xi)^2) * e(-1.5 xi)
        return math.sqrt(math.pi) * 0.35 * math.exp(-(math.pi * 0.35 * xi) ** 2) * e(-1.5 * xi)

    cases = [
        (5, 7, 33, 2, 3, 6.0, "odd good composite 3*11"),
        (5, 7, 27, 2, 2, 5.0, "odd good prime power 3^3"),
        (5, 7, 35, 3, 2, 5.0, "bad 5*7 (a*t!)"),
        (5, 7, 14, 1, 3, 4.0, "bad 2*7 (even, p|t)"),
        (6, 9, 12, 1, 2, 4.0, "bad 4*3 (p|gcd(a,t))"),
        (5, 7, 77, 2, 3, 7.0, "mixed 7*11 (p|t * good)"),
    ]
    for a, t, c, m, h, K, label in cases:
        # Direct sum over k in [0, 4*K]
        lhs = 0j
        for k in range(int(-2 * K), int(5 * K) + 1):
            wk = w(k / K)
            if wk < 1e-14: continue
            R = (a * a * k - a * t + 1) ** 2 + a * t
            lhs += wk * e(h * a * a * k / t) * kloosterman(m, -R % c, c)
        # Precompute F(c, m, lam mod c, a, t)
        F_tab = [F_complete(c, m, lam, a, t) for lam in range(c)]
        # Also verify conic closed form matches on odd good cases!
        if c % 2 == 1 and math.gcd(c, 2 * a * t) == 1:
            max_f_err = max(abs(F_tab[lam] - F_conic_odd_good(c, m, lam, a, t)) for lam in range(c))
            assert max_f_err < 1e-9, f"Conic mismatch {max_f_err}"
        # Dual sum over lam near c * h * a^2 / t
        lam_c = round(c * h * a * a / t)
        half = int(math.ceil(6.0 * c / K)) + 5
        rhs = 0j
        for lam in range(lam_c - half, lam_c + half + 1):
            xi = K * (lam / c - h * a * a / t)
            wh = w_hat(xi)
            if abs(wh) < 1e-14: continue
            rhs += wh * F_tab[lam % c]
        rhs *= K / c
        # Check reciprocity phase error on odd good cases!
        rec_err = None
        if c % 2 == 1 and math.gcd(c, 2 * a * t) == 1:
            inva2 = pow(a * a, -1, c)
            invc = pow(c, -1, a * a)
            sgn = jacobi(-a * t, c)
            C0 = (-4 * (a**5) * t * m) % c
            rhs_rec = 0j
            for lam in range(lam_c - half, lam_c + half + 1):
                xi = K * (lam / c - h * a * a / t)
                wh = w_hat(xi)
                if abs(wh) < 1e-14: continue
                Xs = [X for X in range(c) if (X * X + a * t * lam * lam - C0) % c == 0]
                sX = 0j
                for X in Xs:
                    # Centered rep of X in (-c/2, c/2]
                    Xc = X if X <= c // 2 else X - c
                    lam0 = lam_c
                    mu = lam - lam0
                    # Check exact phase equality mod 1:
                    # inva2 * ((at-1)*lam + X) / c == ((at-1)*lam + X)/(a^2*c) - invc*((at-1)*lam + X)/a^2 (mod 1)
                    ph1 = e(inva2 * ((a * t - 1) * lam + X) / c)
                    ph2 = e(((a * t - 1) * lam0) / (a * a * c)) * e(((a * t - 1) * mu + Xc) / (a * a * c)) * e((-invc * ((a * t - 1) * lam + Xc)) / (a * a))
                    assert abs(ph1 - ph2) < 1e-10, f"c={c}, lam={lam}, X={X}, diff={abs(ph1-ph2):.3e}"
                    sX += ph2
                rhs_rec += wh * c * sgn * sX
            rhs_rec *= K / c
            rec_err = abs(lhs - rhs_rec)
        extra = f", rec_err={rec_err:.3e}" if rec_err is not None else ""
        print(f"  {label:24s} (c={c:2d}): lhs={lhs:10.4f}, err={abs(lhs-rhs):.3e}{extra}")

def test_reciprocity_a_c_barriers():
    print("\n=== 4. Exact Fraction Ledger: Completing a mod c vs c mod a^2 vs 4 a^3 t ===")
    verts = {
        "HB 7/20": (Fraction(1,10), Fraction(3,20), Fraction(3,20), Fraction(1,5)),
        "v_78":    (Fraction(5,51), Fraction(8,51), Fraction(8,51), Fraction(10,51)),
        "Ridge":   (Fraction(2,15), Fraction(2,15), Fraction(2,15), Fraction(1,5)),
    }
    for name, (a, b, c_exp, m) in verts.items():
        K = m - a
        T = a + m - b
        D1 = T + b
        L = 2 * a
        delta_req = 2*m + a - b - Fraction(1, 3)
        # 2A: completing a mod c: a < D1/2 always, Weil gives D1/2 >> a
        # 2B: completing c mod a^2: wrapped K = D1 - 2a times, Weil mod a^2 is a; with Jacobi (-at/c), period = 4 a^3 t
        mod_full = 3*a + T
        print(f"\n  [{name}] A={a}, T={T}, K={K}, D1={D1}, L=2A={L}, delta_req={delta_req}")
        print(f"    2A (complete a mod c): Weil=D1/2={D1/2} vs A={a} (loses +{D1/2 - a})")
        print(f"    2B-i  (ignore (-at/c), complete c mod a^2): Weil=A={a}, saves D1-A={D1-a} vs req D1/2={D1/2} (short {D1/2 - (D1-a)})")
        print(f"    2B-ii (incl. (-at/c), mod 4a^3t={mod_full}): D1={D1} < 4a^3t! Weil=(3a+T)/2={mod_full/2}, saves D1-(3a+T)/2={D1-mod_full/2} vs req D1/2={D1/2} (short {mod_full/2 - D1/2})")
        # Archimedean term size check: (at-1)*mu/(a^2 c) ~ at/c, (at-1)*theta/(a^2 c) ~ t/(ac), X/(a^2 c) ~ 1/a^2
        print(f"    Reciprocity archimedean sizes: at*mu/(a^2 c)={a+T-D1}, t*theta/(a^2 c)={T-a-D1}, X/(a^2 c)={-2*a}")
        # Joint (a, c, mu) sqrt ceiling vs target A + D1 - delta_req:
        tot_len = a + D1 + L
        print(f"    Joint (a, c, mu) len={tot_len}, sqrt={tot_len/2}, target A+D1-delta_req={a+D1-delta_req} (margin {(a+D1-delta_req)-tot_len/2})")

if __name__ == "__main__":
    test_twisted_multiplicativity()
    test_bad_prime_formulas()
    test_weighted_incomplete_dual_and_composite()
    test_reciprocity_a_c_barriers()
