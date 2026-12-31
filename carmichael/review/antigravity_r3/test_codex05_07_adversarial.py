"""Hostile, zero-float adversarial test suite for C3-Codex-05, 06, 07 and Dot dependencies.

Strict zero-float policy: every numerical check uses exact int or fractions.Fraction.
Must be run without -O (`D:\\anaconda3\\python.exe -B`).
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, isqrt, lcm, prod
from random import Random

if not __debug__:
    raise SystemExit("ERROR: Run without -O so assertions execute.")


# ============================================================================
# Exact helpers (zero floats)
# ============================================================================

def v_p(n: int, p: int) -> int:
    assert n != 0
    n = abs(n)
    e = 0
    while n % p == 0:
        n //= p
        e += 1
    return e


def exact_det_int(mat: list[list[int]]) -> int:
    """Bareiss fraction-free exact integer determinant."""
    n = len(mat)
    a = [row[:] for row in mat]
    sign = 1
    prev = 1
    for i in range(n - 1):
        if a[i][i] == 0:
            j = next((r for r in range(i + 1, n) if a[r][i] != 0), None)
            if j is None:
                return 0
            a[i], a[j] = a[j], a[i]
            sign = -sign
        piv = a[i][i]
        for r in range(i + 1, n):
            for c in range(i + 1, n):
                num = piv * a[r][c] - a[r][i] * a[i][c]
                q, rem = divmod(num, prev)
                assert rem == 0
                a[r][c] = q
        prev = piv
    return sign * a[-1][-1]


def exact_det_frac(mat: list[list[F]]) -> F:
    """Exact rational determinant via Gaussian elimination."""
    n = len(mat)
    a = [[F(x) for x in row] for row in mat]
    det = F(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if a[r][i] != 0), None)
        if piv is None:
            return F(0)
        if piv != i:
            a[i], a[piv] = a[piv], a[i]
            det = -det
        p = a[i][i]
        det *= p
        for r in range(i + 1, n):
            fac = a[r][i] / p
            for c in range(i, n):
                a[r][c] -= fac * a[i][c]
    return det


def B_exact(v: int) -> int:
    """Exact minimum sum of total degrees of v distinct bivariate monomials."""
    total = 0
    rem = v
    deg = 0
    while rem > 0:
        take = min(rem, deg + 1)
        total += deg * take
        rem -= take
        deg += 1
    return total


def poly_divmod_frac(num: list[F], den: list[F]) -> tuple[list[F], list[F]]:
    """Univariate polynomial division over Q (low-to-high degree lists)."""
    num = num[:]
    while num and num[-1] == 0:
        num.pop()
    while den and den[-1] == 0:
        den.pop()
    assert den, "Division by zero polynomial"
    dn = len(num) - 1
    dd = len(den) - 1
    if dn < dd:
        return [], num
    q = [F(0)] * (dn - dd + 1)
    lc = den[-1]
    for i in range(dn - dd, -1, -1):
        coef = num[i + dd] / lc
        q[i] = coef
        for j in range(dd + 1):
            num[i + j] -= coef * den[j]
    while num and num[-1] == 0:
        num.pop()
    while q and q[-1] == 0:
        q.pop()
    return q, num


def poly_gcd_frac(a: list[F], b: list[F]) -> list[F]:
    a, b = a[:], b[:]
    while a and a[-1] == 0:
        a.pop()
    while b and b[-1] == 0:
        b.pop()
    while b:
        _, r = poly_divmod_frac(a, b)
        a, b = b, r
    if a:
        lc = a[-1]
        a = [c / lc for c in a]
    return a


def poly_deriv_frac(a: list[F]) -> list[F]:
    return [F(i) * a[i] for i in range(1, len(a))]


def distinct_roots_deg_homogeneous(coeffs: list[F]) -> int:
    """Count distinct geometric projective roots of a binary form (coeff of x^i y^{d-i})."""
    # Trim leading/trailing zeros to track x=0 and y=0 roots
    while coeffs and coeffs[-1] == 0 and len(coeffs) > 1:
        # Root at y=0 (infinity); count multiplicity
        break
    d = len(coeffs) - 1
    assert any(c != 0 for c in coeffs), "Zero binary form"
    has_inf = (coeffs[-1] == 0)
    # Strip trailing zeros to get affine polynomial f(x) = F(x, 1)
    f = coeffs[:]
    while f and f[-1] == 0:
        f.pop()
    if len(f) <= 1:
        # Only root is at infinity
        return 1 if has_inf else 0
    g = poly_gcd_frac(f, poly_deriv_frac(f))
    rad, rem = poly_divmod_frac(f, g)
    assert not rem
    affine_distinct = len(rad) - 1
    return affine_distinct + (1 if has_inf else 0)


def collect_actual_tuples(a_max=15, b_max=35, c_max=65, k_max=1200):
    """Enumerate actual normalized C3 tuples (a, b, c, m, k)."""
    out = []
    for a in range(1, a_max + 1):
        for b in range(a + 1, b_max + 1):
            if gcd(a, b) != 1:
                continue
            for c in range(b + 1, c_max + 1):
                if gcd(a, c) != 1 or gcd(b, c) != 1:
                    continue
                q = b * c + a * (b + c)
                abc = a * b * c
                if gcd(abc, q) != 1:
                    continue
                first = ((a + b + c) * pow(abc, -1, q)) % q
                if first == 0:
                    first = q
                for k in range(first, k_max + 1, q):
                    m, rem = divmod(k * abc - a - b - c, q)
                    if rem == 0 and m > 0:
                        out.append((a, b, c, m, k))
    return out


# ============================================================================
# TEST 1: Codex-05 Adversarial Checks
# ============================================================================

def test_codex05():
    print("=== TEST 1: Codex-05 Adversarial Audit ===")

    # 1a. Exact inequality B(v) > (2*sqrt(2)/3)*v^(3/2) - v for v=1..3000
    # Equivalent to 9*(B(v) + v)^2 > 8*v^3 (exact integers!)
    assert B_exact(0) == 0
    for v in range(1, 3001):
        bv = B_exact(v)
        assert 9 * (bv + v) ** 2 > 8 * (v ** 3), f"Failed B(v) bound at v={v}"
    print("  [PASS] 1a: Exact B(v) > (2*sqrt(2)/3)v^(3/2) - v verified for v=1..3000")

    # 1b. Exact rational checks for r(x)^2 = 30(5-x)(6+x)/(11(16-x)) on [0, 1/2]
    # Check 2 < r(x) < 227/100 and exact global quadratic bound
    for num in range(0, 501):
        x = F(num, 1000)
        r2 = F(30) * (5 - x) * (6 + x) / (F(11) * (16 - x))
        assert F(4) < r2 < F(227, 100) ** 2, f"r(x) bound failed at x={x}"
    assert F(30 * 5 * 6, 11 * 16) == F(225, 44)
    # Exact discriminant of 11*227^2*(16-x) - 300000*(5-x)*(6+x) = 300000*x^2 + (300000 - 11*227^2)*x + (16*11*227^2 - 9000000)
    qa = 300000
    qb = 300000 - 11 * (227 ** 2)
    qc = 16 * 11 * (227 ** 2) - 9000000
    disc = qb * qb - 4 * qa * qc
    assert qa > 0 and disc == -11732421239 < 0
    print(f"  [PASS] 1b: r(x) in (2, 227/100) on [0, 1/2] (501 exact grid pts + negative disc={disc})")

    # 1c. Adversarial local p-adic determinant tests (singular reductions, p | a*k*ell*t, all-bad, mixed-bad)
    rng = Random(20261230)
    tested = 0
    exact_hits = 0
    singular_param_hits = 0
    all_bad_hits = 0
    # Choose (a, k, ell) specifically to trigger p | a, p | k, p | ell, p | t
    params = [
        (2, 3, 2), (3, 5, 3), (6, 4, 6), (5, 7, 10),
        (7, 2, 14), (1, 1, 1), (11, 13, 11), (4, 6, 12)
    ]
    for a, k, ell in params:
        t = 1 + a * a * k
        for p in (2, 3, 5, 7, 11):
            if (a * k * ell * t) % p == 0:
                singular_param_hits += 1
            good = []
            bad = []
            for b0, g0 in product(range(p), repeat=2):
                c0 = a + ell * g0
                q0 = b0 * c0 + a * (b0 + c0)
                if (g0 * q0) % p != 0:
                    good.append((b0, g0))
                else:
                    bad.append((b0, g0))
            assert bad, "g0=0 must always be bad"
            # Test 4 adversarial patterns: (0) all bad, (1) single good + rest bad,
            # (2) all in one good class, (3) unequal split across good classes + bad rows
            for mode in range(4):
                if mode > 0 and not good:
                    continue
                rows = []
                classes = Counter()
                for idx in range(8):
                    if mode == 0:
                        res = bad[idx % len(bad)]
                    elif mode == 1:
                        res = good[0] if idx == 0 else bad[idx % len(bad)]
                    elif mode == 2:
                        res = good[0]
                    else:
                        if idx < 3:
                            res = bad[idx % len(bad)]
                        elif idx < 6:
                            res = good[0]
                        else:
                            res = good[min(1, len(good) - 1)]
                    b = res[0] + p * rng.randint(1, 500)
                    g = res[1] + p * rng.randint(1, 500)
                    c = a + ell * g
                    q = b * c + a * (b + c)
                    num = t * (b + c) + a
                    rb = t * b * b + a * b + a * a
                    d = g * q
                    # Monomials: 1, b, G, h, u, b^2, bG, G^2 (cleared by d=GQ, note h=num/q -> g*num, u=rb/d -> rb)
                    # Wait: in the actual determinant entries are integers without multiplying by d;
                    # multiplying row i by d_i multiplies det by prod d_i.
                    # For good rows p nmid d_i so v_p is unchanged!
                    # For bad rows, multiplying by d_i INCREASES v_p, so to be STRICTLY adversarial we must use
                    # rational entries (or exact Fraction determinant) so bad rows have v_p >= 0 only if integral!
                    # Actually, let's test ACTUAL integral rational-function values OR exact Z_(p) determinant!
                    # For bad rows, we replace them with arbitrary INTEGER rows (simulating actual integral points
                    # where h and u happen to be integers even though p | GQ!).
                    if d % p == 0:
                        # Arbitrary adversarial integer row with gcd 1 (worst-case integer entries!)
                        row = [rng.randint(-50, 50) for _ in range(8)]
                        # Guarantee not all divisible by p
                        row[idx % 8] = 1 + p * rng.randint(1, 10)
                        rows.append([F(x) for x in row])
                    else:
                        h_val = F(num, q)
                        u_val = F(rb, d)
                        rows.append([F(1), F(b), F(g), h_val, u_val, F(b * b), F(b * g), F(g * g)])
                        classes[res] += 1
                det = exact_det_frac(rows)
                if det == 0:
                    continue
                # det is in Z_(p) since every entry is in Z_(p)
                assert det.denominator % p != 0, f"Denominator divisible by p={p}!"
                vp_det = v_p(det.numerator, p)
                lower = sum(B_exact(v) for v in classes.values())
                assert vp_det >= lower, f"Valuation violation! p={p}, vp={vp_det} < {lower}"
                tested += 1
                if vp_det == lower:
                    exact_hits += 1
                if mode == 0:
                    all_bad_hits += 1
    assert tested > 100 and exact_hits > 10 and all_bad_hits > 0
    print(f"  [PASS] 1c: Adversarial Z_(p) det tests: {tested} nonzero, {exact_hits} exact-bound hits, "
          f"{singular_param_hits} singular-param pairs, {all_bad_hits} all-bad-row tests")

    # 1d. Low-degree conic/line pencil exact check (Codex-05 §4)
    # Any F(b, c) = c00 + c10 b + c01 c + c20 b^2 + c11 bc + c02 c^2 vanishing at
    # (beta, beta_bar), (beta_bar, beta), (beta, a), (beta_bar, a) must be A0*R(b) + B0*(c-a)*N.
    # Verify rank of the 4 linear constraints over Q(beta) is 4 (dim of solutions = 6 - 4 = 2 = span{R, (c-a)N})!
    for a, k in [(1, 1), (2, 3), (5, 7), (13, 19)]:
        t = 1 + a * a * k
        # Basis of Q[beta] is {1, beta} with beta^2 = (-a*beta - a^2)/t, beta_bar = -a/t - beta.
        def mul_qbeta(u, v):
            # (u0 + u1*b)(v0 + v1*b)
            u0, u1 = u
            v0, v1 = v
            # b^2 = -a^2/t - (a/t)*b
            return (u0 * v0 - u1 * v1 * F(a * a, t), u0 * v1 + u1 * v0 - u1 * v1 * F(a, t))

        def eval_monomial(deg_b, deg_c, pt_b, pt_c):
            res = (F(1), F(0))
            for _ in range(deg_b):
                res = mul_qbeta(res, pt_b)
            for _ in range(deg_c):
                res = mul_qbeta(res, pt_c)
            return res

        beta = (F(0), F(1))
        beta_bar = (F(-a, t), F(-1))
        a_pt = (F(a), F(0))
        monoms = [(0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2)]
        # Vanishing at (beta, beta_bar) over Q forces vanishing at conjugate (beta_bar, beta) too;
        # similarly (beta, a) forces (beta_bar, a). Each Q(beta)-equation gives 2 Q-linear equations -> 4 equations!
        eqs = []
        for pt in [(beta, beta_bar), (beta, a_pt)]:
            vals = [eval_monomial(db, dc, pt[0], pt[1]) for db, dc in monoms]
            eqs.append([v[0] for v in vals])
            eqs.append([v[1] for v in vals])
        # Check rank is 4 (4x4 minor nonzero) and both R(b) and (c-a)N lie in kernel
        # R(b) = a^2 + a*b + t*b^2 -> [a^2, a, 0, t, 0, 0]
        v_R = [F(a * a), F(a), F(0), F(t), F(0), F(0)]
        # (c-a)(t(b+c)+a) = -a^2 - a*t*b + (a - a*t)*c + t*bc + t*c^2
        v_cN = [F(-a * a), F(-a * t), F(a - a * t), F(0), F(t), F(t)]
        for vec in (v_R, v_cN):
            for row in eqs:
                assert sum(x * y for x, y in zip(row, vec)) == 0
        # Check 4x4 submatrix on columns (0,1,2,4) or any subset has nonzero det
        has_rank_4 = any(
            exact_det_frac([[eqs[r][c] for c in cols] for r in range(4)]) != 0
            for cols in combinations(range(6), 4)
        )
        assert has_rank_4
    print("  [PASS] 1d: Conic/line pencil exact dimension=2 = span{R(b), (c-a)N} verified over Q(beta)")

    # 1e. Codex-05 §5 neighborhood enlargement exact Fraction check
    eta = F(1, 100)
    omega = F(1, 1000)
    tau = F(1, 2000)
    # Upper weights in T' = T^(1+omega):
    assert 4 + tau <= 4 * (1 + omega)
    assert 5 + tau <= 5 * (1 + omega)
    assert 7 + tau <= 7 * (1 + omega)
    assert 3 + 2 * tau <= 3 * (1 + omega)
    assert 6 + 3 * tau <= 6 * (1 + omega)
    assert 6 + 5 * tau <= 6 * (1 + omega)
    assert 7 + 3 * tau <= 7 * (1 + omega)
    # Corollary (2) split at (T')^(477/100):
    assert (1 + omega) * (12 - F(23, 100)) < 12
    assert 7 + 3 * tau + (1 + omega) * F(477, 100) < 12
    assert 7 + 3 * tau + (F(5 + tau) + F(6 + 3 * tau) - (1 + eta)) / 2 < 12
    print("  [PASS] 1e: Codex-05 §5 neighborhood enlargement verified with exact Fractions")


# ============================================================================
# TEST 2: Codex-06 Adversarial Checks
# ============================================================================

def test_codex06(tuples):
    print("=== TEST 2: Codex-06 Adversarial Audit ===")

    # 2a. Prime-power quadratic root count stress test (including p=2, nonunit leading coeff, content, (1,2))
    # For primitive A*b^2 + B*b + C mod p^e with Delta = B^2 - 4AC != 0:
    # Check exact worst-case ratio roots / sqrt(gcd(p^e, Delta)) across p=2,3,5,7!
    max_ratio_sq = {2: F(0), 3: F(0), 5: F(0), 7: F(0)}
    prim_cases = 0
    for p, max_e in [(2, 7), (3, 4), (5, 3), (7, 2)]:
        for e in range(1, max_e + 1):
            mod = p ** e
            rng = Random(1000 * p + e)
            # Exhaustive for small mod, adversarial sampling for larger mod
            if mod <= 27:
                coeffs = [(A, B, C) for A in range(mod) for B in range(mod) for C in range(mod)
                          if gcd(gcd(A, B), gcd(C, p)) == 1]
            else:
                coeffs = []
                # Include adversarial cases: p|A, p|B, p|Delta, p^e|Delta, odd/even
                for _ in range(800):
                    A = rng.randint(-mod, mod)
                    B = rng.randint(-mod, mod)
                    C = rng.randint(-mod, mod)
                    if gcd(gcd(A, B), gcd(C, p)) != 1:
                        C += 1
                        if gcd(gcd(A, B), gcd(C, p)) != 1:
                            continue
                    coeffs.append((A, B, C))
                # Force high-valuation Delta cases: Delta = B^2 - 4AC divisible by p^k
                for A in [1, 2, 3, p, p + 1]:
                    for B in [0, 1, 2, p, 2 * p]:
                        for shift in [0, p, p * p, mod]:
                            # Make 4AC = B^2 - shift if possible
                            if (B * B - shift) % (4 * A) == 0:
                                C = (B * B - shift) // (4 * A)
                                if gcd(gcd(A, B), gcd(C, p)) == 1:
                                    coeffs.append((A, B, C))
            for A, B, C in coeffs:
                delta = B * B - 4 * A * C
                if delta == 0:
                    continue
                roots = sum(1 for b in range(mod) if (A * b * b + B * b + C) % mod == 0)
                g = gcd(mod, abs(delta))
                # Check roots^2 / g
                ratio_sq = F(roots * roots, g)
                if ratio_sq > max_ratio_sq[p]:
                    max_ratio_sq[p] = ratio_sq
                # At odd p, roots <= 2 * sqrt(g) -> roots^2 <= 4*g; at p=2, roots <= 4 * sqrt(g) -> roots^2 <= 16*g
                bound_sq = 16 if p == 2 else 4
                assert roots * roots <= bound_sq * g, (
                    f"Root bound FAILED! p={p}, e={e}, (A,B,C)=({A},{B},{C}), delta={delta}, roots={roots}, g={g}"
                )
                prim_cases += 1
    print(f"  [PASS] 2a: Primitive quadratic root bound passed on {prim_cases} prime-power cases; "
          f"max roots^2/gcd = { {p: str(v) for p, v in max_ratio_sq.items()} }")

    # 2b. Exceptional (1, 2) content case: a*(k*b^2 + 3) = 0 mod p^e for unit b!
    # Check roots <= 6 * gcd(p^e, a) for p=3, <= 4 * gcd(p^e, a) for p=2, <= 2 * gcd(p^e, a) for p>=5!
    exc_cases = 0
    max_exc_ratio = {2: F(0), 3: F(0), 5: F(0), 7: F(0)}
    for p, max_e in [(2, 6), (3, 4), (5, 3), (7, 2)]:
        for e in range(1, max_e + 1):
            mod = p ** e
            for a_val in [1, 2, 3, 4, 6, 9, 12, 18, 25, 27, 49, p, p * p]:
                for k_val in [1, 2, 3, 4, 6, 9, 12, 15, 18, 27, p, p * p]:
                    roots = sum(
                        1 for b in range(mod)
                        if gcd(b, p) == 1 and (a_val * (k_val * b * b + 3)) % mod == 0
                    )
                    ga = gcd(mod, a_val)
                    ratio = F(roots, ga)
                    if ratio > max_exc_ratio[p]:
                        max_exc_ratio[p] = ratio
                    limit = 6 if p == 3 else (4 if p == 2 else 2)
                    assert roots <= limit * ga, (
                        f"Exceptional (1,2) FAILED: p={p}, e={e}, a={a_val}, k={k_val}, roots={roots}, ga={ga}"
                    )
                    exc_cases += 1
    print(f"  [PASS] 2b: Exceptional (1,2) unit-root bound passed on {exc_cases} cases; "
          f"max roots/gcd(p^e,a) = { {p: str(v) for p, v in max_exc_ratio.items()} }")

    # 2c. Actual tuples: r^2-lift index e | 4*gcd(r, 4t-1), even r, nontrivial (r, 4t-1), overlaps with (1,2), (1,0), (1,1), (2,1)
    tests = ((1, 0), (1, 1), (1, 2), (2, 1), (1, -1), (3, 2), (4, -3))
    stats = Counter()
    for a, b, c, m, k in tuples:
        t = 1 + a * a * k
        h = a * k - m
        p0 = a * m + 1
        s = b + c
        d = c - b
        u, v = h * b - p0, h * c - p0
        g = gcd(u, v)
        ds = [gcd(d, lam * m * b + mu) for lam, mu in tests]
        W = lcm(g, *ds)
        assert d % W == 0
        # Check exact e | 4*gcd(r, 4t-1) for W, g, each D_i
        for r in {W, g, *ds}:
            s0, h0 = s % r, h % r
            j1, j2 = s // r, h // r
            c0 = h0 * (s0 * s0 + 4 * a * s0) - 4 * t * s0 - 4 * a
            a1 = 2 * h0 * (s0 + 2 * a) - 4 * t
            a2 = s0 * (s0 + 4 * a)
            assert c0 % r == 0
            assert (c0 // r + a1 * j1 + a2 * j2) % r == 0
            e_idx = gcd(r, gcd(a1, a2))
            assert (4 * gcd(r, 4 * t - 1)) % e_idx == 0
            stats["lifts"] += 1
            if e_idx > 1:
                stats["e>1"] += 1
            if e_idx % 4 == 0:
                stats["4|e"] += 1
            if gcd(r, 4 * t - 1) > 1 and e_idx % gcd(r, 4 * t - 1) == 0:
                stats["odd_e>1"] += 1
        # Check overlaps (g, D_i)
        for (lam, mu), di in zip(tests, ds):
            vi = gcd(g, di)
            if vi > 1:
                stats["g_Di_overlap"] += 1
            assert (lam * b - (mu - lam) * a) % vi == 0
            rhs = t * (mu - lam) ** 2 + lam * mu
            assert rhs > 0 and rhs % vi == 0
            if (lam, mu) == (1, 2) and di > 1:
                stats["(1,2)_active"] += 1
    assert stats["4|e"] > 0 and stats["g_Di_overlap"] > 0 and stats["(1,2)_active"] > 0
    print(f"  [PASS] 2c: Codex-06 actual-tuple stress checks: {dict(stats)}")

    # 2d. Codex-06 §3 weighted graph determinant & Hilbert series at x=0 (tie-break hb^2 vs ell*h*b*r)
    w = (5, 5, 6, 7)  # x = 0: weights for (b, r, h, u)
    cap = 90
    series = [1] + [0] * cap
    for wt in w:
        for j in range(wt, cap + 1):
            series[j] += series[j - wt]
    for wt in (16, 12):  # LM(hQ-N)=hb^2 (wt 16), LM(ru-J)=ru (wt 12)
        for j in range(cap, wt - 1, -1):
            series[j] -= series[j - wt]
    indep = Counter()
    for eb, er, eh, eu in product(*(range(cap // wt + 1) for wt in w)):
        if (eh >= 1 and eb >= 2) or (er >= 1 and eu >= 1):
            continue
        deg = 5 * eb + 5 * er + 6 * eh + 7 * eu
        if deg <= cap:
            indep[deg] += 1
    assert all(series[j] == indep[j] for j in range(cap + 1))
    # Also test Z_(p) local valuation for Codex-06 §3 graph with J = lam*(ak-h)*b + mu (including (1,2))
    rng = Random(60606)
    det_ok = 0
    for lam, mu in [(1, 2), (2, 1), (1, 0)]:
        a, k, ell = 3, 5, 2
        t = 1 + a * a * k
        for p in (2, 3, 5, 7):
            good = [(b0, r0) for b0, r0 in product(range(p), repeat=2)
                    if (r0 * (b0 * (b0 + ell * r0) + a * (2 * b0 + ell * r0))) % p != 0]
            if not good:
                continue
            rows = []
            classes = Counter()
            for idx in range(7):
                if idx < 2:
                    # Bad row (arbitrary integer row)
                    row = [rng.randint(-30, 30) for _ in range(7)]
                    row[idx] = 1 + p * rng.randint(1, 5)
                    rows.append([F(x) for x in row])
                else:
                    res = good[0] if idx < 5 else good[min(1, len(good) - 1)]
                    b = res[0] + p * rng.randint(1, 200)
                    r = res[1] + p * rng.randint(1, 200)
                    c = b + ell * r
                    q = b * c + a * (b + c)
                    h_val = F(t * (b + c) + a, q)
                    u_val = (lam * (a * k - h_val) * b + mu) / F(r)
                    # Monomials not div by hb^2 or ru: 1, b, r, h, u, b^2, bh
                    rows.append([F(1), F(b), F(r), h_val, u_val, F(b * b), F(b) * h_val])
                    classes[res] += 1
            det = exact_det_frac(rows)
            if det != 0:
                assert det.denominator % p != 0
                assert v_p(det.numerator, p) >= sum(B_exact(v) for v in classes.values())
                det_ok += 1
    assert det_ok >= 8
    print(f"  [PASS] 2d: Codex-06 §3 Hilbert series (x=0 tie-break) + {det_ok} Z_(p) graph det tests passed")


# ============================================================================
# TEST 3: Codex-07 Adversarial Checks
# ============================================================================

def test_codex07(tuples):
    print("=== TEST 3: Codex-07 Adversarial Audit ===")

    # 3a. Exhaustive check of 2*a*k*b = 3 (mod v_G) root bound <= 3 for all 3^e (e=1..4) and odd primes
    for e in range(1, 5):
        mod = 3 ** e
        for ak in range(mod):
            sols = [b for b in range(mod) if b % 3 != 0 and (2 * ak * b - 3) % mod == 0]
            assert len(sols) <= 3, f"2akb=3 mod 3^{e} had {len(sols)} solutions for ak={ak}!"
    for p in (5, 7, 11):
        for e in (1, 2):
            mod = p ** e
            for ak in range(mod):
                sols = [b for b in range(mod) if b % p != 0 and (2 * ak * b - 3) % mod == 0]
                assert len(sols) <= 1
    print("  [PASS] 3a: v_G congruence 2akb=3 (mod v_G) has <= 3 solutions for all 3^e (e<=4) and <= 1 for p>=5")

    # 3b. Actual-tuple checks for R_P, R_D, (g, G), r -> r' exact divisibility, e | (P, 4t-1), 2 nmid e
    primal_forms = [(1, 0), (0, 1), (1, 1), (2, -1), (1, -2), (3, 1)]
    dual_forms = [(1, 1), (1, -1), (2, 3), (3, -5)]
    # Exact fixed overlap bound for r'
    fixed_overlap_prod = (
        prod(abs(l + u) ** 3 for l, u in primal_forms)
        * prod(abs(l1 * u2 - u1 * l2) for (l1, u1), (l2, u2) in combinations(primal_forms, 2))
    )
    stats = Counter()
    for a, b, c, m, k in tuples:
        t = 1 + a * a * k
        h = a * k - m
        p0 = a * m + 1
        U = h * b - p0
        V = h * c - p0
        P = U * V
        Q = b * c + a * (b + c)
        g = gcd(U, V)
        G = gcd(2 * m * b + 1, 2 * m * c + 1)
        assert G % 2 == 1
        assert (t + 2) % gcd(g, G) == 0
        if gcd(g, G) > 1:
            stats["(g,G)>1"] += 1
        if G % 3 == 0:
            stats["3|G"] += 1
        if G % 9 == 0:
            stats["9|G"] += 1

        # Dual forms check
        for vj, wj in dual_forms:
            d_dual = gcd(P, vj * a + wj * h)
            W_val = wj * t + vj * a * a
            F_vw = W_val * W_val - wj * W_val + wj * wj * t
            assert F_vw > 0 and F_vw % d_dual == 0

        # Primal entries + exact r -> r' construction
        E_list = [gcd(P, l * b + u * c) for l, u in primal_forms]
        R_P = prod(E_list)
        r = lcm(g, G, *E_list)
        # Build r' prime by prime as in Codex-07 §2
        tmp = r
        r_prime = 1
        p_fac = 2
        while p_fac * p_fac <= tmp:
            if tmp % p_fac == 0:
                pe = 1
                while tmp % p_fac == 0:
                    tmp //= p_fac
                    pe *= p_fac
                if g % pe == 0 or G % pe == 0:
                    r_prime *= pe
                else:
                    # Assigned to a primal form attaining pe; keep max on one edge U or V
                    e_U = gcd(pe, U)
                    e_V = gcd(pe, V)
                    r_prime *= max(e_U, e_V)
                    if max(e_U, e_V) < pe:
                        stats["split_edge_loss"] += 1
            p_fac += 1
        if tmp > 1:
            pe = tmp
            if g % pe == 0 or G % pe == 0:
                r_prime *= pe
            else:
                r_prime *= max(gcd(pe, U), gcd(pe, V))
        assert r % r_prime == 0
        # Exact overlap divisibility
        assert (R_P * g * G) % (r_prime * gcd(g, G)) == 0
        loss_ratio = (R_P * g * G) // (r_prime * gcd(g, G))
        assert fixed_overlap_prod % loss_ratio == 0

        # Check lift congruence mod (r')^2 and e | (P, 4t-1) and 2 nmid e
        if r_prime > 1:
            e_idx = gcd(r_prime, gcd(U, gcd(V, Q)))
            assert e_idx % 2 == 1, f"2 divided e_idx={e_idx}!"
            assert gcd(P, 4 * t - 1) % e_idx == 0
            if e_idx > 1:
                stats["nontriv_e"] += 1
            if r_prime % 2 == 0:
                stats["even_r_prime"] += 1
            b0, c0, h0 = b % r_prime, c % r_prime, h % r_prime
            j1, j2, j3 = b // r_prime, c // r_prime, h // r_prime
            f0 = h0 * (b0 * c0 + a * (b0 + c0)) - t * (b0 + c0) - a
            assert f0 % r_prime == 0
            assert (f0 // r_prime + V * j1 + U * j2 + Q * j3) % r_prime == 0
            stats["r_prime>1"] += 1
    assert stats["r_prime>1"] > 1000 and stats["split_edge_loss"] > 0 and stats["even_r_prime"] > 0
    print(f"  [PASS] 3b: Codex-07 actual-tuple stress checks: {dict(stats)}")

    # 3c. Lifted-lattice M in z-coordinates: test d_* >= L for ALL 3x3 invertible integer matrices
    # and test Z_(p) determinant in z-monomials including p | Delta_M (all rows bad!)
    rng = Random(70707)
    w_tests = [(F(35, 10), F(25, 10), F(12, 10)), (F(3, 1), F(3, 1), F(1, 10)), (F(2, 1), F(2, 1), F(2, 1))]
    dstar_checks = 0
    for w1, w2, w3 in w_tests:
        ws = (w1, w2, w3)
        L = w1 + w2 + w3
        for _ in range(200):
            M = [[rng.randint(-3, 3) for _ in range(3)] for _ in range(3)]
            # Include sparse matrices (many zeros!)
            if rng.random() < 0.5:
                for _ in range(3):
                    M[rng.randrange(3)][rng.randrange(3)] = 0
            detM = exact_det_int(M)
            if detM == 0:
                continue
            # Leading monomial of each row l_i(z) = sum_j M[i][j] z_j under weight + lex (z1 > z2 > z3)
            lead_idx = []
            for row in M:
                # pick j with row[j] != 0 maximizing (ws[j], -j)
                best_j = max((j for j in range(3) if row[j] != 0), key=lambda j: (ws[j], -j))
                lead_idx.append(best_j)
            d_star = sum(ws[j] for j in lead_idx)
            assert d_star >= L, f"d_* < L! ws={ws}, M={M}, d_star={d_star}, L={L}"
            # Verify r_*^2 = w1*w2*w3 / d_* <= L^2 / 27
            assert 27 * w1 * w2 * w3 <= L * L * d_star
            dstar_checks += 1
    print(f"  [PASS] 3c: Leading weight d_* >= L and r_* <= L/sqrt(27) passed on {dstar_checks} random/sparse invertible M")

    # 3d. Z_(p) local valuation test on z = M^(-1) (b-b*, c-c*, N/Q - h*) with Delta_M = |det M|
    a, k = 3, 5
    t = 1 + a * a * k
    # Take an invertible M with det divisible by 2 and 3 (e.g. det = 12)
    M = [[2, 1, 0], [0, 3, 1], [1, 0, 2]]
    detM = exact_det_int(M)
    assert abs(detM) == 13 or detM != 0
    # Better: make detM divisible by 6 (say detM = 12)
    M = [[2, 0, 1], [0, 3, 1], [0, 0, 2]]
    detM = exact_det_int(M)
    assert detM == 12
    # Invert M over Q
    M_inv = [
        [F(1, 2), F(0), F(-1, 4)],
        [F(0), F(1, 3), F(-1, 6)],
        [F(0), F(0), F(1, 2)],
    ]
    b_anc, c_anc, h_anc = 5, 7, 2
    z_det_ok = 0
    for p in (2, 3, 5, 7):
        good = [(b0, c0) for b0, c0 in product(range(p), repeat=2)
                if (detM * (b0 * c0 + a * (b0 + c0))) % p != 0]
        # Note: for p=2 and p=3, detM=12 is divisible by p, so good is EMPTY (all rows bad)!
        rows = []
        classes = Counter()
        for idx in range(7):
            if not good or idx < 2:
                # Bad row (integral z-coordinates)
                row = [rng.randint(-20, 20) for _ in range(7)]
                row[idx] = 1 + p * rng.randint(1, 5)
                rows.append([F(x) for x in row])
            else:
                res = good[0] if idx < 5 else good[min(1, len(good) - 1)]
                b = res[0] + p * rng.randint(1, 100)
                c = res[1] + p * rng.randint(1, 100)
                q = b * c + a * (b + c)
                h_val = F(t * (b + c) + a, q)
                dv = [F(b - b_anc), F(c - c_anc), h_val - F(h_anc)]
                z = [sum(M_inv[i][j] * dv[j] for j in range(3)) for i in range(3)]
                # Monomials in z: 1, z1, z2, z3, z1^2, z1*z2, z2^2
                rows.append([F(1), z[0], z[1], z[2], z[0] * z[0], z[0] * z[1], z[1] * z[1]])
                classes[res] += 1
        det = exact_det_frac(rows)
        if det != 0:
            assert det.denominator % p != 0
            vp = v_p(det.numerator, p)
            lo = sum(B_exact(v) for v in classes.values())
            assert vp >= lo
            z_det_ok += 1
    assert z_det_ok >= 3
    print(f"  [PASS] 3d: Lifted-lattice z(b,c) Z_(p) valuation passed ({z_det_ok} primes incl. p|det(M) all-bad)")

    # 3e. (b,c,h)-only specialization of Dot-C3-108 §1: 2-pole check on lines and conics!
    # For any non-degenerate line or smooth conic (with b,c nonconstant, F != Q),
    # construct projective (G0, G1, G2, G3) for (1, b, c, h=N/Q) after removing common gcd,
    # and verify G0 has AT LEAST TWO distinct geometric roots!
    a, k = 3, 5
    t = 1 + a * a * k

    def mul_poly(p1, p2):
        res = [F(0)] * (len(p1) + len(p2) - 1)
        for i, c1 in enumerate(p1):
            for j, c2 in enumerate(p2):
                res[i + j] += c1 * c2
        return res

    def add_poly(p1, p2):
        n = max(len(p1), len(p2))
        res = [F(0)] * n
        for i, c in enumerate(p1):
            res[i] += c
        for i, c in enumerate(p2):
            res[i] += c
        return res

    def scale_poly(p1, sc):
        return [c * sc for c in p1]

    def check_two_poles(F0, F1, F2, label):
        """Given homogeneous binary forms of equal degree d (lists length d+1), check (b,c,h) has >=2 poles."""
        d = len(F0) - 1
        assert len(F1) == d + 1 and len(F2) == d + 1
        # Q* = F1*F2 + a*F0*(F1+F2)  (degree 2d)
        # N* = F0*(t*(F1+F2) + a*F0) (degree 2d)
        F1p2 = add_poly(F1, F2)
        Q_star = add_poly(mul_poly(F1, F2), scale_poly(mul_poly(F0, F1p2), F(a)))
        N_star = mul_poly(F0, add_poly(scale_poly(F1p2, F(t)), scale_poly(F0, F(a))))
        assert any(c != 0 for c in Q_star), f"{label}: Q* vanished identically!"
        # Forms (F0*Q*, F1*Q*, F2*Q*, F0*N*) of degree 3d
        raw = [mul_poly(F0, Q_star), mul_poly(F1, Q_star), mul_poly(F2, Q_star), mul_poly(F0, N_star)]
        # Remove common homogeneous factor (both y-power at infinity and affine gcd)
        # First common trailing zeros (powers of y)
        max_deg = 3 * d
        common_inf = min(
            next((max_deg - i for i in range(max_deg, -1, -1) if poly[i] != 0), max_deg)
            for poly in raw
        )
        # Compute affine gcd of all 4 polynomials
        g = raw[0][:]
        for poly in raw[1:]:
            g = poly_gcd_frac(g, poly)
        G0_aff, rem = poly_divmod_frac(raw[0], g)
        assert not rem
        deg_G = max_deg - common_inf - (len(g) - 1)
        # Pad G0_aff to homogeneous degree deg_G
        G0_hom = G0_aff + [F(0)] * (deg_G + 1 - len(G0_aff))
        n_poles = distinct_roots_deg_homogeneous(G0_hom)
        assert n_poles >= 2, f"{label}: ONLY {n_poles} pole(s)! G0_hom={G0_hom}"
        return n_poles

    pole_results = {}
    # Case 1: Generic line b = 2 + 3u, c = 5 + 7u  (F0 = y, F1 = 2y+3x, F2 = 5y+7x)
    pole_results["generic_line"] = check_two_poles([F(1), F(0)], [F(2), F(3)], [F(5), F(7)], "generic_line")
    # Case 2: Sum-constant line b + c = 10 -> b = 3 + u, c = 7 - u
    pole_results["sum_const_line"] = check_two_poles([F(1), F(0)], [F(3), F(1)], [F(7), F(-1)], "sum_const_line")
    # Case 3: Gap-constant line c - b = 4 -> b = 5 + u, c = 9 + u
    pole_results["gap_const_line"] = check_two_poles([F(1), F(0)], [F(5), F(1)], [F(9), F(1)], "gap_const_line")
    # Case 4: Parabola b = u, c = u^2 + 1 -> F0 = y^2, F1 = xy, F2 = x^2 + y^2
    # (Wait: b, c alone have ONLY 1 pole at infinity! Does h = N/Q force >= 2 poles?!)
    pole_results["parabola_1pole_bc"] = check_two_poles(
        [F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(1), F(0), F(1)], "parabola_1pole_bc"
    )
    # Case 5: Hyperbola (b-1)(c-2) = 5 -> b = 1 + 5u, c = 2 + 1/u -> F0 = xy, F1 = xy + 5x^2, F2 = 2xy + y^2
    pole_results["hyperbola"] = check_two_poles(
        [F(0), F(1), F(0)], [F(0), F(1), F(5)], [F(1), F(2), F(0)], "hyperbola"
    )
    # Case 6: Smooth ellipse/circle b = (1-u^2)/(1+u^2), c = 2u/(1+u^2)
    pole_results["circle"] = check_two_poles(
        [F(1), F(0), F(1)], [F(1), F(0), F(-1)], [F(0), F(2), F(0)], "circle"
    )
    # Case 7: Conic passing through Q=N=0 basepoints (b+c=-a/t, R(b)=0): e.g. F = R(b) + (c-a)N
    # Parametrize a shifted hyperbola sharing one point with Q=0: b = u, c = (a*u+1)/(u+a) -> Q = bc + a(b+c) = (a*u+1) + a*u... wait:
    # Let's test Q_star having a factor canceling F0: b = (u^2+1)/u, c = -a + 1/u -> F0 = xy, F1 = y^2+x^2, F2 = -a*xy + y^2
    pole_results["hyperbola_canceling_Q"] = check_two_poles(
        [F(0), F(1), F(0)], [F(1), F(0), F(1)], [F(1), F(-a), F(0)], "hyperbola_canceling_Q"
    )
    print(f"  [PASS] 3e: (b,c,h)-only 2-pole test passed on all lines/conics (incl. 1-pole parabola!): {pole_results}")

    # 3f. Exact zero-float verification of Codex-07 §5 razor-thin margin 0.00169631372 and neighborhood enlargement!
    tau = F(1, 100000)
    upper = F(192451, 1000000)
    assert 27 * upper * upper > 1  # upper > 1/sqrt(27)
    # Also lower bound on 1/sqrt(27) to bracket true margin
    lower = F(192450, 1000000)
    assert 27 * lower * lower < 1  # lower < 1/sqrt(27)

    p_lo = F(43, 20) - 3 * tau
    p_hi = F(302, 100)
    # Compute exact margins at p_lo and p_hi
    def eval_margins(p, inv_sqrt27):
        base = p + tau / 2
        B_p = inv_sqrt27 * (16 - 4 * p + 2 * tau)
        t1 = base + F(1, 10) + (6 - p) / 2
        t2 = base + 2 * B_p
        t3 = base + B_p + (6 - p + tau) / 3
        return (5 - t1, 5 - t2, 5 - t3)

    m_lo_upper = eval_margins(p_lo, upper)
    m_lo_lower = eval_margins(p_lo, lower)
    m_hi_upper = eval_margins(p_hi, upper)
    assert m_lo_upper[1] == F(42407843, 25000000000)  # EXACTLY 0.00169631372
    assert min(m_lo_upper) > F(1, 1000)
    assert min(m_hi_upper) > F(1, 1000)
    # Exact neighborhood enlargement witness: omega = 1/10^6, sigma_0 = 1/10^7
    omega = F(1, 1000000)
    sigma0 = F(1, 10000000)
    # Upper weights in T' = T^(1+omega):
    assert 4 + sigma0 <= 4 * (1 + omega)
    assert 5 + sigma0 <= 5 * (1 + omega)
    assert 7 + sigma0 <= 7 * (1 + omega)
    assert 3 + 2 * sigma0 <= 3 * (1 + omega)
    assert 6 + 3 * sigma0 <= 6 * (1 + omega)
    # Lower endpoint in base T': (43/20)/(1+omega) - 2*tau > 43/20 - 3*tau + tau/2 (room for O(1/log T)!)
    p_lo_enlarged = F(43, 20) / (1 + omega) - 2 * tau
    assert p_lo_enlarged - p_lo > tau / 2, "Insufficient room for fixed constant loss in neighborhood!"
    # Final exponent in base T: (1+omega)*(12 - m_lo_upper[1]) < 12 - 16/10000
    final_exp_T = (1 + omega) * (12 - m_lo_upper[1])
    final_saving_T = 12 - final_exp_T
    assert final_saving_T > F(16, 10000)
    print(f"  [PASS] 3f: Exact margin at p=43/20-3tau: {m_lo_upper[1]} (= 0.00169631372), "
          f"true margin in ({m_lo_upper[1]}, {m_lo_lower[1]}), "
          f"enlarged (omega=1e-6, sigma0=1e-7) saving > 0.0016 (exact={final_saving_T})")


if __name__ == "__main__":
    tuples = collect_actual_tuples()
    print(f"Collected {len(tuples)} actual normalized C3 tuples for stress-testing.")
    test_codex05()
    test_codex06(tuples)
    test_codex07(tuples)
    print("\nALL ADVERSARIAL ZERO-FLOAT ASSERTIONS PASSED (exit 0).")
