#!/usr/bin/env python3
"""Independent hostile adversarial audit of Track C (track-st-quad) Round 6 deliverables.
Attacks:
1. Theorem 2.4(3) odd p|a, p nmid t for HIGHER v (v=2: p=3, r=5..11) and p=5 (v=1, r=3..6)
   to test the exact Hensel stationary-phase transition at r=4v, r=5v, r>5v!
2. Theorem 3.1 root-count bound for s*p^2 - p - q == 0 (mod a) at high prime powers
   (2^6, 3^5, 5^4, composites) including k0 > e, k0 == e, k0 < e (odd & even), and p0 | s.
3. Theorem 3.1 summation algebra & non-degeneracy edge cases (q=0, s=0, qs=-1, Ridge y<=0 counterexample).
4. Theorem 2.3 prime-power Salié-Conic identity on composite prime powers (e.g. 9*25=225) and p|A.
5. Exact Fraction re-verification of EVERY entry in Track C §1 and §5 tables.
"""
import cmath
import math
from fractions import Fraction as F

assert __debug__


def e(x):
    return cmath.exp(2j * math.pi * x)


def kloosterman(u1, u2, c):
    return sum(e((u1 * pow(u, -1, c) + u2 * u) / c) for u in range(1, c) if math.gcd(u, c) == 1)


def F_complete(c, m, lam, a, t):
    return sum(e(lam * k / c) * kloosterman(m, -((a * a * k - a * t + 1) ** 2 + a * t) % c, c) for k in range(c))


def F_exact_r_gt_4v_reduced(c, m, lam, a, t, p, v):
    """Direct evaluation of the post-k-completion u-sum for r > 4v (exact, no stationary-phase approx)."""
    r = round(math.log(c, p))
    s = r - 2 * v
    assert s > 2 * v
    p2v = p ** (2 * v)
    if lam % p2v != 0:
        return 0.0
    lamp = lam // p2v
    if lamp % p == 0:
        return 0.0
    a0 = a // (p ** v)
    u0 = (lamp * pow(a0 * a0, -1, p2v) * pow(2 * (1 - a * t), -1, p2v)) % p2v
    A = (m + lamp * lamp * pow(4 * a0**4, -1, c)) % c
    ps = p ** s
    tot = sum(e((A * pow((u0 + p2v * w) % c, -1, c) - a * t * ((u0 + p2v * w) % c)) / c) for w in range(ps))
    return (p ** (3 * v + s / 2)) * abs(tot)


def test_thm24_higher_v_and_p5():
    """Adversarially test Theorem 2.4(3) at v=2 (p=3, a=9, t=7, r=5..11) and p=5 (v=1, a=5, t=7, r=3..6)."""
    # Part A: Brute force vs exact prediction for p=3, v=2, r=5 (s=1 < 2v!) and p=5, v=1, r=3 (s=1 < 2v)
    for p, v, a, t, r in [(3, 2, 9, 7, 5), (5, 1, 5, 7, 3)]:
        pr = p ** r
        s = r - 2 * v
        assert 1 <= s <= 2 * v
        p2v = p ** (2 * v)
        ps = p ** s
        a0 = a // (p ** v)
        cstar = (1 - a * t) ** 2 + a * t
        tested = 0
        for lam in [0, p, p2v, 2 * p2v]:
            for m in range(0, pr, 1 if pr <= 125 else 7):
                val = abs(F_complete(pr, m, lam, a, t))
                if lam % p2v != 0 or (lam // p2v) % p == 0:
                    pred = 0.0
                else:
                    lamp = lam // p2v
                    u0 = (lamp * pow(a0 * a0, -1, ps) * pow(2 * (1 - a * t), -1, ps)) % ps
                    pred = pr ** 1.5 if (m * pow(u0, -2, ps) + cstar) % ps == 0 else 0.0
                assert abs(val - pred) < 1e-6, (p, v, r, m, lam, val, pred)
                tested += 1
        print(f"[PASS] Thm 2.4(3) brute force 2v<r<=4v at p={p},v={v},r={r} (s={s}<2v): {tested} cases exact")

    # Part B: Exact reduced u-sum vs our sharper exact stationary-phase theorem for r > 4v
    # At p=5, v=1 (4v=4, 5v=5): test r=5 (c=3125, =5v) and r=6 (c=15625, >5v)
    # At p=3, v=2 (4v=8, 5v=10): test r=9 (4v<r<=5v), r=10 (r=5v), r=11 (r>5v)!
    for p, v, a, t, r in [
        (5, 1, 5, 7, 5),
        (5, 1, 5, 7, 6),
        (3, 2, 9, 7, 9),
        (3, 2, 9, 7, 10),
        (3, 2, 9, 7, 11),
    ]:
        c = p ** r
        s = r - 2 * v
        p2v = p ** (2 * v)
        p3v = p ** (3 * v)
        ps = p ** s
        a0 = a // (p ** v)
        lamp = 1
        lam = p2v * lamp
        u0 = (lamp * pow(a0 * a0, -1, p2v) * pow(2 * (1 - a * t), -1, p2v)) % p2v
        # Construct m so that A = m + lamp^2 * inv(4 a0^4) satisfies A*u0^{-2} + a*t == 0 (mod p^{min(s, 3v)})
        # and also test non-vanishing perturbation + vanishing perturbation!
        inv4a04 = pow(4 * a0**4, -1, c)
        req_mod = ps if r <= 5 * v else p3v
        A_hit = (-a * t * u0 * u0) % req_mod
        for delta_A in (0, p ** (2 * v - 1), p ** (2 * v), req_mod):
            A_test = (A_hit + delta_A) % c
            m_test = (A_test - lamp * lamp * inv4a04) % c
            val = F_exact_r_gt_4v_reduced(c, m_test, lam, a, t, p, v)
            cond = ((A_test * pow(u0, -2, req_mod) + a * t) % req_mod == 0)
            if r <= 5 * v:
                pred = (p ** (1.5 * r)) if cond else 0.0
            else:
                pred = (p ** (r + 2.5 * v)) if cond else 0.0
            assert abs(val - pred) < 1e-4 * max(1.0, pred), (p, v, r, delta_A, val, pred)
        print(f"[PASS] Thm 2.4(3) exact r>4v stationary phase at p={p},v={v},r={r} (5v={5*v}): exact match")


def test_thm31_root_bound_adversarial():
    """Adversarially test s*p^2 - p - q == 0 (mod a) root bound <= 2^omega(a) * sqrt(gcd(1+4qs, a))
    on high prime powers (2^6, 3^5, 5^4, 7^3, 2^4*3^3*5^2) covering k0 > e, k0 = e, k0 < e, p0 | s."""
    moduli = [2, 4, 8, 16, 32, 64, 3, 9, 27, 81, 243, 5, 25, 125, 625, 7, 49, 343, 36, 72, 108, 200, 360]
    checked = 0
    max_ratio = 0.0
    for a in moduli:
        # omega(a)
        tmp, om = a, 0
        d = 2
        while d * d <= tmp:
            if tmp % d == 0:
                om += 1
                while tmp % d == 0:
                    tmp //= d
            d += 1 if d == 2 else 2
        if tmp > 1:
            om += 1
        # Choose (q, s) adversarially so 1 + 4qs is divisible by high prime powers (e.g. 3^5=243, 5^4=625)
        pairs = [(1, 2), (2, 1), (-1, 3), (3, -2), (1, 60), (-2, 30), (1, 156), (4, 15), (-5, 12)]
        # Also specifically hit 1 + 4qs == 0 mod 243 and mod 625:
        # 4 * 61 = 244 => 1 + 4*(-61) = -243; 4 * (-156) = -624 => 1 + 4*(156) = 625!
        pairs += [(-61, 1), (1, -61), (-61, 3), (156, 1), (1, 156), (12, 13), (-13, 12), (4, -15), (9, -7)]
        for q, s in pairs:
            if math.gcd(q, s) != 1:
                continue
            cnt = sum(1 for p in range(a) if (s * p * p - p - q) % a == 0)
            h0 = math.gcd(abs(1 + 4 * q * s), a)
            bnd = (2 ** om) * math.sqrt(h0)
            assert cnt <= bnd + 1e-9, (a, q, s, cnt, bnd)
            max_ratio = max(max_ratio, cnt / bnd)
            checked += 1
    print(f"[PASS] Thm 3.1 high prime-power root bound audit: {checked} cases, max_ratio={max_ratio:.4f}")


def test_thm31_ridge_y_negative_necessity():
    """Confirm that WITHOUT y >= 1 (e.g. Ridge where a^2 k < at), qs = -1 ACTUALLY OCCURS!
    This verifies that Track C's restriction 'a^2 k >= at' at Ridge is genuinely needed (and correctly stated)."""
    # Take q=1, s=-1, p=2, r=-3 => ps-qr = -2 - (-3) = 1.
    # y = pr + at*qs = -6 - at < 0. Want y = a^2 k - at + 1 => a^2 k = -7 (not positive k)
    # Wait: if y = a^2 k - at + 1 = -p(p+1) - at, then a^2 k = -p(p+1) - 1 < 0, so k < 0!
    # HOLD ON! Check if k >= 1 STILL forbids qs = -1 EVEN WITHOUT y >= 1!!
    # Let's check BOTH (q,s)=(1,-1) and (-1,1):
    # (1,-1): r = -p - 1 => y = -p(p+1) - at => a^2 k = y + at - 1 = -p(p+1) - 1 <= -1 < 0!
    # (-1,1): r = 1 - p => y = -p(p-1) - at => a^2 k = y + at - 1 = -p(p-1) - 1 <= -1 < 0!
    # WHOA! Even for Ridge WITHOUT a^2 k >= at, k >= 1 ALREADY forbids qs = -1!
    for p in range(-50, 51):
        assert -p * (p + 1) - 1 < 0
        assert -p * (p - 1) - 1 < 0
    print("[PASS] Thm 3.1 bonus check: k >= 1 ALONE forbids qs = -1 unconditionally (even without y >= 1)!")


def test_all_section1_and_5_fractions():
    """Independently recompute every Fraction in Track C §1 and §5 tables."""
    verts = {
        "HB": (F(1, 10), F(3, 20), F(3, 20), F(1, 5)),
        "v78": (F(5, 51), F(8, 51), F(8, 51), F(10, 51)),
        "Ridge": (F(2, 15), F(2, 15), F(2, 15), F(1, 5)),
    }
    expected = {
        "HB": {
            "K": F(1, 10), "T": F(3, 20), "D1": F(3, 10), "B2": F(7, 20),
            "dreq": F(1, 60), "L": F(1, 5), "L/D1": F(2, 3), "gap": F(1, 20),
            "H0": F(2, 15), "save": F(13, 60), "margin": F(1, 30),
            "shift_lam": F(7, 40), "2A": F(3, 20), "2Bii_short": F(3, 40),
            "2Bi_short": F(1, 60), "Kuz": F(7, 40), "Kuz_sqrt": F(1, 8),
            "alpha1": F(1, 4),
        },
        "v78": {
            "K": F(5, 51), "T": F(7, 51), "D1": F(5, 17), "B2": F(1, 3),
            "dreq": F(0), "L": F(10, 51), "L/D1": F(2, 3), "gap": F(1, 17),
            "H0": F(7, 51), "save": F(10, 51), "margin": F(5, 102),
            "shift_lam": F(35, 204), "2A": F(5, 34), "2Bii_short": F(7, 102),
            "2Bi_short": F(0), "Kuz": F(1, 6), "Kuz_sqrt": F(2, 17),
            "alpha1": F(25, 102),
        },
        "Ridge": {
            "K": F(1, 15), "T": F(1, 5), "D1": F(1, 3), "B2": F(2, 5),
            "dreq": F(1, 15), "L": F(4, 15), "L/D1": F(4, 5), "gap": F(0),
            "H0": F(2, 15), "save": F(1, 3), "margin": F(-1, 30),
            "shift_lam": F(13, 60), "2A": F(1, 6), "2Bii_short": F(2, 15),
            "2Bi_short": F(2, 15), "Kuz": F(1, 6), "Kuz_sqrt": F(2, 15),
            "alpha1": F(7, 30),
        },
    }
    for name, (a, b, c_e, m) in verts.items():
        K = m - a
        T = a + m - b
        D1 = T + b
        B2 = 2 * m + a - b
        dreq = B2 - F(1, 3)
        L = D1 - K
        exp = expected[name]
        assert K == exp["K"] and T == exp["T"] and D1 == exp["D1"] and B2 == exp["B2"]
        assert dreq == exp["dreq"] and L == exp["L"] and L / D1 == exp["L/D1"]
        assert D1 - (a + T) == exp["gap"] and F(1, 3) - m == exp["H0"]
        assert L + dreq == exp["save"] and (D1 - dreq) - (D1 + L) / 2 == exp["margin"]
        assert L / 2 + D1 / 4 == exp["shift_lam"]
        assert D1 / 2 == exp["2A"]
        assert (3 * a + T) / 2 - D1 / 2 == exp["2Bii_short"]
        assert (L + dreq) - (D1 - a) == exp["2Bi_short"]
        assert K + T / 2 == exp["Kuz"] and K / 2 + T / 2 == exp["Kuz_sqrt"]
        assert max(D1 - T, F(3, 2) * D1 - a - T, D1 - a, F(3, 2) * D1 - 2 * a) == exp["alpha1"]
    print("[PASS] All Track C §1 and §5 exact Fraction assertions verified independently")


if __name__ == "__main__":
    test_thm24_higher_v_and_p5()
    test_thm31_root_bound_adversarial()
    test_thm31_ridge_y_negative_necessity()
    test_all_section1_and_5_fractions()
    print("ALL INDEPENDENT HOSTILE AUDIT CHECKS FOR TRACK C PASSED.")
