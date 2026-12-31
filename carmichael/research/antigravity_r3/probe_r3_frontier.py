"""Round 3 immediate baseline probes for C_3(x).

Part (a): Exact rational sensitivity scan of C3-Codex-07 threshold p_min < 43/20.
Part (b): Empirical finite-box probe on T^35-shaped boxes (T ~ 2.0..2.8) and
          carmichael/empirical/c3_1e14.csv:
          - Codex-07 lift lattice leading monomial d_*/L and r_*/B(p)
          - Dot-C3-107 quotient Gram lattice and triple Farey adjacencies
          - C3-100/106/110 separated E_4 WITH vs WITHOUT hb^2 === -a (mod t_s).

All labels follow COLLABORATION.md §4 (PROVED-ALGEBRA / FINITE-CHECK).
"""
from __future__ import annotations

import csv
import math
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd, isqrt, lcm
from pathlib import Path

SQRT27_LO = F(5196152, 10**6)      # 5.196152^2 = 26.9999956... < 27
SQRT27_HI = F(5196153, 10**6)      # 5.196153^2 = 27.0000059... > 27
INV_SQRT27_HI = F(192451, 10**6)   # Codex-07 majorant: 27*192451^2 > 10^12
assert SQRT27_LO**2 < 27 < SQRT27_HI**2
assert 27 * INV_SQRT27_HI**2 > 1
TAU = F(1, 100000)


def bisect_pmin_rational(pred, lo: F = F(0), hi: F = F(302, 100), steps: int = 50) -> tuple[F, F]:
    """Find (p_lo, p_hi) with pred(p_lo)=False and pred(p_hi)=True (monotone increasing)."""
    if pred(lo):
        return lo, lo
    if not pred(hi):
        return hi, hi
    for _ in range(steps):
        mid = (lo + hi) / 2
        if pred(mid):
            hi = mid
        else:
            lo = mid
    return lo, hi


def r_star_sq(w: tuple[F, F, F], nu: tuple[int, int, int]) -> F:
    d_star = w[0] * nu[0] + w[1] * nu[1] + w[2] * nu[2]
    return (w[0] * w[1] * w[2]) / d_star


def codex07_ok_exact(p: F, tau: F = F(0), delta_L: F = F(0), theta_L: F = F(0),
                     alpha: F = F(1), s_add: F = F(0), theta_p: F = F(0),
                     inv_s27: F = INV_SQRT27_HI, w_ratio: F = F(1)) -> bool:
    """Check strict budget: (p - s_add - theta_p*p) + tau/2 + max(e1, e2, e3) < 5.

    Here w_ratio = (w1*w2*w3 / (L/3)^3)^{1/2} <= 1 (1 for balanced w1=w2=w3=L/3).
    """
    L = 16 - (4 + theta_L) * p - delta_L + 2 * tau
    if L <= 0:
        return False
    base = (1 - theta_p) * p - s_add + tau / 2
    B = inv_s27 * L * w_ratio
    e1 = F(1, 10) + (6 - p) / 2
    e2 = 2 * alpha * B
    e3 = alpha * B + (6 - p + tau) / 3
    return base + max(e1, e2, e3) < 5


def codex07_binding(p: F, tau: F = F(0), delta_L: F = F(0), theta_L: F = F(0),
                    alpha: F = F(1), s_add: F = F(0), theta_p: F = F(0),
                    inv_s27: F = INV_SQRT27_HI, w_ratio: F = F(1)) -> str:
    L = 16 - (4 + theta_L) * p - delta_L + 2 * tau
    B = inv_s27 * L * w_ratio
    es = {
        "low_rk": F(1, 10) + (6 - p) / 2,
        "2B": 2 * alpha * B,
        "B+deg3": alpha * B + (6 - p + tau) / 3,
    }
    return max(es, key=es.get)


def part_a_sensitivity() -> None:
    print("=" * 78)
    print("PART (a): EXACT RATIONAL SENSITIVITY SCAN OF C3-Codex-07")
    print("=" * 78)

    # 0. Exact baseline
    p_lo, p_hi = bisect_pmin_rational(lambda p: codex07_ok_exact(p, tau=TAU, inv_s27=INV_SQRT27_HI))
    print(f"\n[0] Baseline (tau=1e-5, inv_s27=192451/1e6): p_min in ({float(p_lo):.8f}, {float(p_hi):.8f})")
    p_lo0, p_hi0 = bisect_pmin_rational(lambda p: codex07_ok_exact(p, tau=F(0), inv_s27=F(1) / SQRT27_LO))
    p_lo1, p_hi1 = bisect_pmin_rational(lambda p: codex07_ok_exact(p, tau=F(0), inv_s27=F(1) / SQRT27_HI))
    exact_closed = (32 - 5 * math.sqrt(27)) / (8 - math.sqrt(27))
    print(f"    Exact ideal (tau=0, exact sqrt(27)): p_min = (32 - 5*sqrt(27))/(8 - sqrt(27)) = {exact_closed:.10f}")
    print(f"    Rigorous rational bracket: ({float(p_lo1):.9f}, {float(p_hi0):.9f})")
    # Check exact rational margins at p = 43/20 = 2.15 and p = 2.14678
    for p in (F(43, 20), F(2147, 1000), F(21468, 10000)):
        L = 16 - 4 * p
        B_hi = L / SQRT27_LO
        m_2B = 5 - p - 2 * B_hi
        m_low = 5 - p - (F(1, 10) + (6 - p) / 2)
        m_d3 = 5 - p - (B_hi + (6 - p) / 3)
        print(f"    p={p} ({float(p):.4f}): 5-p-2B>={float(m_2B):+.6f}, "
              f"5-p-e_low={float(m_low):+.6f}, 5-p-(B+w1/3)>={float(m_d3):+.6f}")

    # (i) Asymmetric weights (w1, w2, w3) and leading monomial patterns nu
    print("\n[(i)] Asymmetric weights w1 >= w2 >= w3 >= 1/10, w1+w2+w3=L=16-4p, tau=0:")
    print("  (a) Effect of spread delta_w = (w1 - w3)/L at worst-case d_*=L (nu=(1,1,1)):")
    for name, u in [
        ("balanced (1/3,1/3,1/3)", (F(1, 3), F(1, 3), F(1, 3))),
        ("mild (0.40,0.33,0.27)", (F(40, 100), F(33, 100), F(27, 100))),
        ("mod  (0.45,0.35,0.20)", (F(45, 100), F(35, 100), F(20, 100))),
        ("skew (0.50,0.30,0.20)", (F(50, 100), F(30, 100), F(20, 100))),
        ("high (0.60,0.25,0.15)", (F(60, 100), F(25, 100), F(15, 100))),
        ("extr (0.70,0.20,0.10)", (F(70, 100), F(20, 100), F(10, 100))),
        ("max  (0.80,0.10,0.10)", (F(80, 100), F(10, 100), F(10, 100))),
    ]:
        # exact rational w_ratio^2 = 27 * u1*u2*u3
        wr_sq = 27 * u[0] * u[1] * u[2]
        wr_hi = F(math.ceil(math.sqrt(float(wr_sq)) * 10**6), 10**6)
        assert wr_hi**2 >= wr_sq
        lo, hi = bisect_pmin_rational(
            lambda p, wr=wr_hi: codex07_ok_exact(p, inv_s27=F(1) / SQRT27_LO, w_ratio=wr),
            lo=F(0), hi=F(302, 100),
        )
        print(f"    {name}: 27*u1u2u3={float(wr_sq):.6f}, p_min={float(hi):.6f} ({codex07_binding(hi, inv_s27=F(1)/SQRT27_LO, w_ratio=wr_hi)})")

    print("  (b) Effect of leading monomial nu != (1,1,1) at balanced w=(L/3,L/3,L/3) and skew (0.45,0.35,0.20):")
    # Since w1+w2+w3=L, r_* = sqrt(w1*w2*w3 / (w.nu)) = L * sqrt(u1*u2*u3 / (u.nu)).
    # For balanced u=(1/3,1/3,1/3), u.nu = 1 for ALL degree-3 nu! So d_* = L always at balanced weights!
    print("    NOTE: At balanced w=(L/3,L/3,L/3), EVERY cubic nu has d_* = L (no gain from nu)!")
    for nu in [(1, 1, 1), (1, 2, 0), (2, 0, 1), (2, 1, 0), (3, 0, 0)]:
        u = (F(45, 100), F(35, 100), F(20, 100))
        d_ratio = sum(ui * ni for ui, ni in zip(u, nu))
        wr_sq = 27 * u[0] * u[1] * u[2] / d_ratio
        wr_hi = F(math.ceil(math.sqrt(float(wr_sq)) * 10**6), 10**6)
        assert wr_hi**2 >= wr_sq
        lo, hi = bisect_pmin_rational(
            lambda p, wr=wr_hi: codex07_ok_exact(p, inv_s27=F(1) / SQRT27_LO, w_ratio=wr),
            lo=F(0), hi=F(302, 100),
        )
        print(f"    skew (0.45,0.35,0.20), nu={nu}: d_*/L={float(d_ratio):.4f}, "
              f"r_*/B={math.sqrt(float(wr_sq)):.5f}, p_min={float(hi):.6f} ({codex07_binding(hi, inv_s27=F(1)/SQRT27_LO, w_ratio=wr_hi)})")

    print("  (c) Worst-case vs generic nu=(3,0,0) for w1 >= w2 >= w3:")
    # With nu=(3,0,0), r_* = sqrt(w2*w3/3). Under w1+w2+w3=L and w1 <= 6-p, max of w2*w3 is ((L-w1)/2)^2 at w2=w3,
    # Wait: that's maximized when w1 is MINIMAL (w1 = L/3), giving sqrt(L^2/27) again!
    # When w1 = 6-p (forced maximal), w2=w3=(L-w1)/2 = (10-3p)/2, so r_* = (10-3p)/sqrt(12).
    for name, fn_wr in [
        ("max-skew w1=6-p, w2=w3=(10-3p)/2, nu=(1,1,1)",
         lambda p: (6 - p) * ((10 - 3 * p) / 2)**2 / (16 - 4 * p)),
        ("max-skew w1=6-p, w2=w3=(10-3p)/2, nu=(3,0,0)",
         lambda p: ((10 - 3 * p) / 2)**2 / 3),
        ("max-skew w1=6-p, w2=w3=(10-3p)/2, nu=(2,1,0)",
         lambda p: (6 - p) * ((10 - 3 * p) / 2)**2 / (2 * (6 - p) + (10 - 3 * p) / 2)),
    ]:
        def pred(p, fn=fn_wr):
            rs2 = fn(p)
            if rs2 <= 0:
                return True
            r = F(math.ceil(math.sqrt(float(rs2)) * 10**6), 10**6)
            return p + max(F(1, 10) + (6 - p) / 2, 2 * r, r + (6 - p) / 3) < 5
        # Notice at p=2.15, 6-p=3.85, (10-3p)/2=1.775, check monotonicity
        rs2_at = fn_wr(F(43, 20))
        lo, hi = bisect_pmin_rational(pred, lo=F(0), hi=F(302, 100))
        print(f"    {name}: r_*(2.15)={math.sqrt(float(rs2_at)):.5f}, p_min={float(hi):.6f}")

    # (ii) Extra lift index Delta L (L -> L - dL or L -> 16 - (4+theta)*p)
    print("\n[(ii)] Extra lift index:")
    print("  (a) Additive L <= 16 - 4p - dL (exact rational bracket, tau=0):")
    for dL in [F(0), F(1, 20), F(1, 10), F(1, 5), F(1, 2), F(1), F(3, 2), F(2), F(5, 2)]:
        lo, hi = bisect_pmin_rational(
            lambda p, dL=dL: codex07_ok_exact(p, delta_L=dL, inv_s27=F(1) / SQRT27_LO),
            lo=F(0), hi=F(302, 100),
        )
        print(f"    dL={str(dL):>4s} ({float(dL):.2f}): p_min={float(hi):.6f} ({codex07_binding(hi, delta_L=dL, inv_s27=F(1)/SQRT27_LO)})")
    print("  (b) Multiplicative L <= 16 - (4 + theta)*p (e.g. extra mod r' congruence => theta=1):")
    for th in [F(0), F(1, 10), F(1, 4), F(1, 2), F(1), F(2)]:
        lo, hi = bisect_pmin_rational(
            lambda p, th=th: codex07_ok_exact(p, theta_L=th, inv_s27=F(1) / SQRT27_LO),
            lo=F(0), hi=F(302, 100),
        )
        print(f"    theta={str(th):>4s} ({float(th):.2f}): p_min={float(hi):.6f} ({codex07_binding(hi, theta_L=th, inv_s27=F(1)/SQRT27_LO)})")
    # Exact threshold where theta=1 hits: 2B(p)+p = 5 with L=16-5p => (32 - 5*sqrt(27))/(10 - sqrt(27))
    p_th1 = (32 - 5 * math.sqrt(27)) / (10 - math.sqrt(27))
    print(f"    Closed form at theta=1 (2B+p=5): p = {p_th1:.8f} (binding vs low_rk={0.1 + (6 - p_th1)/2 + p_th1:.4f}, B+deg3={(16-5*p_th1)/math.sqrt(27)+(6-p_th1)/3+p_th1:.4f})")

    # (iii) Improved curve exponent B(p) -> alpha * B(p)
    print("\n[(iii)] Improved curve/determinant exponent B(p) -> alpha * B(p) (tau=0):")
    for alpha in [F(1), F(99, 100), F(98, 100), F(95, 100), F(90, 100), F(85, 100), F(80, 100), F(75, 100), F(2, 3), F(1, 2)]:
        lo, hi = bisect_pmin_rational(
            lambda p, a=alpha: codex07_ok_exact(p, alpha=a, inv_s27=F(1) / SQRT27_LO),
            lo=F(0), hi=F(302, 100),
        )
        b_tag = codex07_binding(hi, alpha=alpha, inv_s27=F(1) / SQRT27_LO)
        print(f"    alpha={str(alpha):>6s} ({float(alpha):.4f}): p_min={float(hi):.6f} (binding={b_tag})")
    # Check transition where 2*alpha*B = 1/10 + (6-p)/2 and B+deg3
    print("    Exact crossing of 2*alpha*B = B*alpha + (6-p)/3 <=> alpha*B = (6-p)/3:")
    # Solve p + (2/3)*(6-p) = 5 => p/3 + 4 = 5 => p = 3 (no! low_rk hits first at p + 3.1 - p/2 = 5 => p = 3.8, wait low_rk decreases as p decreases!)
    print("    Note: at p=0, low_rk = 3.1 < 5! So low_rk NEVER binds! Check B+deg3 at p=0: alpha*B(0) + 2 < 5 => alpha < 3*sqrt(27)/16 = ",
          f"{3*math.sqrt(27)/16:.6f}; 2*alpha*B(0) < 5 => alpha < 5*sqrt(27)/32 = {5*math.sqrt(27)/32:.6f}!")

    # (iv) Exact finite-D monomial-weight sum S/(c0 * n^{3/2}) vs asymptotic r_*
    print("\n[(iv)] Exact finite-D monomial-weight sums (slab enumeration) vs asymptotic r_* = sqrt(w1*w2*w3/d_*):")
    print("  c0 = 2*sqrt(2)/3; asymptotic limit is sqrt(w1*w2*w3/d_*); finite-D ratio = S / (B_exact(n) * r_*)")
    for w in [(1, 1, 1), (2, 3, 4), (3, 4, 5)]:
        for nu in [(1, 1, 1), (3, 0, 0), (0, 0, 3)]:
            d_star = sum(wi * ni for wi, ni in zip(w, nu))
            if d_star < sum(w):
                continue
            r_asym = math.sqrt((w[0] * w[1] * w[2]) / d_star)
            line = f"    w={w}, nu={nu}, d_*={d_star}, r_*={r_asym:.5f}:"
            for D in (12, 24, 36):
                # Count allowed monomials with weight <= D and sum their weights
                n = 0
                S = 0
                max_e0 = D // w[0]
                for e0 in range(max_e0 + 1):
                    rem0 = D - w[0] * e0
                    max_e1 = rem0 // w[1]
                    for e1 in range(max_e1 + 1):
                        rem1 = rem0 - w[1] * e1
                        max_e2 = rem1 // w[2]
                        # allowed if e0 < nu[0] or e1 < nu[1] or e2 < nu[2]
                        if e0 < nu[0] or e1 < nu[1]:
                            cnt = max_e2 + 1
                        else:
                            cnt = min(max_e2 + 1, nu[2])
                        if cnt > 0:
                            n += cnt
                            base_w = w[0] * e0 + w[1] * e1
                            S += cnt * base_w + w[2] * (cnt * (cnt - 1) // 2)
                # Exact B_exact(n): min sum of degrees of n distinct 2-var monomials
                # deg k has k+1 monomials, total up to k is (k+1)(k+2)/2
                k = 0
                while (k + 1) * (k + 2) // 2 < n:
                    k += 1
                prev = k * (k + 1) // 2
                # sum_{j=0}^{k-1} j*(j+1) = (k-1)*k*(k+1)/3
                B_exact = (k - 1) * k * (k + 1) // 3 + k * (n - prev)
                # exact ratio r_eff(D) = S / B_exact
                ratio = (S / B_exact) / r_asym
                line += f"  D={D}:(n={n}, r_eff/r_*={ratio:.4f})"
            print(line)

    # Check exact subboxing / C3-75 real-analytic test on Codex-07!
    print("\n  Subboxing + 2D analytic Taylor check (naive zeta split):")
    # In Codex-07, splitting 3 coords into T^zeta subboxes costs +3*zeta, reduces L by 3*zeta:
    # d/dzeta [3*zeta + 2*(L - 3*zeta)/sqrt(27)] = 3 - 6/sqrt(27) = +1.8453 > 0 (worse!)
    print(f"    Naive 3D subboxing slope d/dzeta = 3 - 6/sqrt(27) = {3 - 6/math.sqrt(27):+.6f} (WORSE)")
    # Even 2D subboxing (just b,c) costs +2*zeta, reduces L by 2*zeta? Slope = 2 - 4/sqrt(27) > 0.
    print(f"    Naive 2D subboxing slope d/dzeta = 2 - 4/sqrt(27) = {2 - 4/math.sqrt(27):+.6f} (WORSE)")
    # What if 2D analytic Taylor gain replaces w_i -> w_i (no! replaces S by S - zeta*(B0 - S)):
    # Since B0 = S/r_*, at r_* = 1.424 > 1 we have B0 < S!
    print("    Analytic-Taylor gain check at p=2.15, B(p)=1.42413: B0/S = 1/r_* = "
          f"{math.sqrt(27)/7.4:.5f} < 1 (B0 - S < 0 because r_* > 1!)")
    # Wait: what about p=2.15 WITH extra lift lowering r_* below 1?
    # r_* = 1 <=> (16-4p)/sqrt(27) = 1 <=> p = (16 - sqrt(27))/4 = 2.70096!
    print(f"    Threshold where r_* = B(p) < 1 (so B0 > S): p > (16-sqrt(27))/4 = {(16-math.sqrt(27))/4:.6f}")
    # Also check: what is the minimal improvement alpha in B(p) or dL to beat p = 2.0, 1.5, 1.0?
    print("\n  Targets needed to reach p_min <= target (exact closed forms):")
    for tgt in [F(2), F(7, 4), F(3, 2), F(1)]:
        # 2*B(tgt) + tgt = 5 => L_max = (5 - tgt)*sqrt(27)/2
        L_orig = 16 - 4 * tgt
        L_req = float(5 - tgt) * math.sqrt(27) / 2
        dL_req = float(L_orig) - L_req
        alpha_req = L_req / float(L_orig)
        s_req = float(tgt) + 2 * float(L_orig) / math.sqrt(27) - 5
        print(f"    p={str(tgt):>3s} ({float(tgt):.2f}): need dL>={dL_req:.5f} (L<={L_req:.5f} vs {float(L_orig):.2f}), "
              f"OR alpha<={alpha_req:.5f}, OR outer save s>={s_req:.5f}")

    # (v) Reducing outer p sum cost: p -> p - s_add or p -> (1 - theta_p)*p
    print("\n[(v)] Reducing outer p sum cost:")
    print("  (a) Additive p -> p - s (tau=0):")
    for s in [F(0), F(1, 100), F(1, 20), F(1, 10), F(1, 5), F(1, 2), F(1)]:
        lo, hi = bisect_pmin_rational(
            lambda p, s=s: codex07_ok_exact(p, s_add=s, inv_s27=F(1) / SQRT27_LO),
            lo=F(0), hi=F(302, 100),
        )
        print(f"    s={str(s):>5s} ({float(s):.2f}): p_min={float(hi):.6f} ({codex07_binding(hi, s_add=s, inv_s27=F(1)/SQRT27_LO)})")
    print("  (b) Multiplicative p -> (1 - theta_p)*p (tau=0):")
    for tp in [F(0), F(1, 10), F(1, 5), F(1, 4), F(1, 3), F(1, 2)]:
        lo, hi = bisect_pmin_rational(
            lambda p, tp=tp: codex07_ok_exact(p, theta_p=tp, inv_s27=F(1) / SQRT27_LO),
            lo=F(0), hi=F(302, 100),
        )
        print(f"    theta_p={str(tp):>4s} ({float(tp):.2f}): p_min={float(hi):.6f} ({codex07_binding(hi, theta_p=tp, inv_s27=F(1)/SQRT27_LO)})")

    # Quick check: what if Codex-07 keeps a 2nd lift factor from (a, k) too?
    print("\n[Bonus] Reference: Codex-07 'direct 2*B(p) + p < 5' with extra factor e|a of size T^d (so r' -> r'*e, no change to a-sum?):")
    print("  If fixing a,k gives an extra congruence mod a0 (size T^4) in b,c,h:")
    print("  Wait: in Codex-07, hQ-N === 0 mod a0 is ALREADY solved in C3-75 (only for factorable a)! Adding mod r'^3 gives dL = p => theta=1, p_min = 1.2530!")
    print("  WAIT CHECK: Adding mod r'^3 (one extra power of r' in hQ-N === 0 mod r'^3) gives L=16-5p => theta=1!")
    # Wait: if you lift b,c,h mod r' and enforce hQ-N === 0 mod r'^3, you get a quadratic congruence mod r', NOT a linear congruence!
    # Check what L=16-5p gives at p = 43/20 = 2.15: L=5.25, B = 5.25/sqrt(27) = 1.010, 2B+p = 4.170 << 5!
    # Even half a power of r' (L=16-4.5p): theta=0.5 => p_min above!
    # Check exact threshold for any p >= 0 with 2B(p) + p = 5 when L = 16 - 4p - c*p:
    # (32 - 5*sqrt(27)) / (8 + 2c - sqrt(27))!
    print("  Closed form p_min(theta) = (32 - 5*sqrt(27)) / (8 + 2*theta - sqrt(27)) for theta >= 0:")
    for th in [0, 0.25, 0.5, 1.0, 1.5, 2.0]:
        pm = (32 - 5 * math.sqrt(27)) / (8 + 2 * th - math.sqrt(27))
        print(f"    theta={th:.2f}: p_min = {pm:.6f}")

    # Wait: what about the EXACT optimal bound for a non-simplex monomial set in 2D graph?
    # Note: in Codex-07, we are counting n monomials in (z1,z2,z3) not divisible by z^nu, minimizing sum w.e.
    # Also check: what if we use a 4-variable graph (a,b,c,h) with r' | (R_P, g, G, R_D) where R_D is NOT trimmed?
    # Wait: if you keep a free (4 variables, A=T^4, B=T^5, C=T^5, H=T^6, K=T^3, total 20 -> 12 solutions, minus 1 eq h(bc+a(b+c))=t(b+c)+a,
    # Wait: hQ - N = (ak-m)(bc+a(b+c)) - (1+a^2k)(b+c) - a = 0 in (a,b,c,h,k)! That's 5 variables, 1 eq -> 4D? No, m=ak-h gives m in range T^7, k in T^3.)
    # Better: in (a,b,c,h) with k fixed (T^3 choices), hQ-N=0 is degree 3 in (b,c,h) and degree 2 in a!
    # Wait: total log box = 4+5+5+6 = 20, outer k = 3, remaining budget = 12 - 3 = 9!
    # 3-var surface in 4D: L = 20 - c_r * p, dim 3 => B_3(n) ~ c_3 n^{4/3}, r_* = (w1w2w3w4 / d_*)^{1/3}!
    # Just compute naive AM-GM for k fixed: r_* = (L/4)^{4/3} / d_*^{1/3} = L / 4^{4/3} * ... wait (L/4)^4 / (4*L/4) = (L/4)^3, cube root = L/4!
    #Wait: for 3-dim hypersurface, 3 * r_* + p < 9? No: at p=0, L=20, r_* = 20/4 = 5 (since d_* = 4*5 = 20 -> rho = d_*/w1w2w3w4 = 4/5^3, r_* = (5^3/4)^{1/3} = 5 / 4^{1/3} = 3.15).
    # 3 * 3.15 = 9.45 > 9! Wait: with p > 0, let's check what 4-variable naive exponent gives!
    print("\n[Bonus 2] Quick scaling check of 4-variable (a,b,c,h) surface (k fixed, T^3 outer, budget 9):")
    # Wait: n = (d_*/(w1w2w3w4)) * D^3 / 6, S = (3/4) D n.
    # Local divisibility in 3 variables (a,b,c): B_3(n) = (3/4) (6n)^{4/3} / 6 = (3/4) 6^{1/3} n^{4/3}.
    # S / B_3(n) = D / (6n)^{1/3} = (w1w2w3w4 / d_*)^{1/3}.
    # For hQ - N = hbc + ah(b+c) - (1+a^2k)(b+c) - a = 0, degree is 3 (hbc, ahb, ahc, a^2kb, a^2kc).
    # With weights (4, 5, 5, 6), d_* = 6+5+5 = 16 (or 4+6+5 = 15, or 4+4+5 = 13).
    # Wait: with L = 20 - 5p (4 lifts + 1 congruence mod r'), at p=0: (4*5*5*6/16)^{1/3} = (600/16)^{1/3} = 3.347.
    # Nonpersistent cost in 3 variables at level i: m_i^3 * D_i * D_{i-1} ~ T^{3*r_*}. Wait: 3*r_* > 9 at p=0,
    # Wait: for p > 0, if all 4 variables lift mod r' with 1 cong, L = 20 - 5p:
    for p in [F(0), F(1), F(3, 2), F(2), F(43, 20), F(5, 2)]:
        # best balanced weights w = (20-5p)/4, d_* = 3*w (cubic!)
        w = (20 - 5 * p) / 4
        r4 = float(w) / (3 ** (1 / 3))
        # outer sum: k (3) + r' (p) + 3*r4 (nonpersistent) vs 12!
        tot = 3 + float(p) + 3 * r4
        print(f"    p={float(p):.2f}, w={float(w):.3f}, r_4(d=3w)={r4:.4f}, 3+p+3*r_4={tot:.4f} (vs 12)")


# ---------------------------------------------------------------------------
# Part (b): Empirical finite-box probe + c3_1e14.csv
# ---------------------------------------------------------------------------

def gauss_reduce_2d(A: int, B: int, C: int) -> tuple[int, int, int, int, int]:
    """Gauss-reduce positive definite binary quadratic form A x^2 + B xy + C y^2.

    Returns (A', B', C', u11, u21) minimal basis representation; discriminant B^2 - 4AC preserved.
    """
    assert A > 0 and C > 0 and B * B - 4 * A * C < 0
    # track transform matrix U = [[u00, u01], [u10, u11]] (columns are new basis)
    a, b, c = A, B, C
    while True:
        # ensure |b| <= a
        q = round(b / (2 * a))
        if q != 0:
            # x -> x - q y
            c = c - q * b + q * q * a
            b = b - 2 * q * a
        if c < a:
            a, c = c, a
            b = -b
        else:
            break
    assert b * b - 4 * a * c == B * B - 4 * A * C
    assert a <= c and abs(b) <= a
    return a, b, c, 0, 0


def check_c3_107_and_codex07_on_tuples(label: str, tuples: list[tuple[int, int, int, int, int, int]]) -> None:
    """tuples = list of (a, b, c, m, k, h)."""
    print(f"\n--- {label}: {len(tuples)} tuples ---")
    if not tuples:
        return

    adj_ok = 0
    gram_ok = 0
    adj_cof_ok = 0
    min_norms = []
    skew_ratios = []
    # Codex-07 lift lattice stats on tuples with r > 1
    r_nontrivial = 0
    d_star_ratios = []
    r_star_ratios = []
    nu_counter = Counter()
    y_over_p_stats = []
    e_edge_min = []

    for (a, b, c, m, k, h) in tuples:
        assert k * a * b * c == m * (a * b + b * c + c * a) + a + b + c
        D = m * m + k
        Delta = 3 * m * m + 4 * k
        eab = k * a * b - m * (a + b) - 1
        eac = k * a * c - m * (a + c) - 1
        ebc = k * b * c - m * (b + c) - 1
        assert eab > 0 and eac > 0 and ebc > 0
        # Verify Gram matrix G * r = 0
        G0 = (2 * ebc, -(m * c + 2), -(m * b + 2))
        G1 = (-(m * c + 2), 2 * eac, -(m * a + 2))
        G2 = (-(m * b + 2), -(m * a + 2), 2 * eab)
        if (G0[0] * a + G0[1] * b + G0[2] * c == 0 and
            G1[0] * a + G1[1] * b + G1[2] * c == 0 and
            G2[0] * a + G2[1] * b + G2[2] * c == 0):
            gram_ok += 1
        # Verify adj(G) = Delta * r * r^T (check all 6 entries)
        c00 = G1[1] * G2[2] - G1[2] * G2[1]
        c11 = G0[0] * G2[2] - G0[2] * G2[0]
        c22 = G0[0] * G1[1] - G0[1] * G1[0]
        c01 = -(G1[0] * G2[2] - G1[2] * G2[0])
        c02 = G1[0] * G2[1] - G1[1] * G2[0]
        c12 = -(G0[0] * G2[1] - G0[1] * G2[0])
        if (c00 == Delta * a * a and c11 == Delta * b * b and c22 == Delta * c * c and
            c01 == Delta * a * b and c02 == Delta * a * c and c12 == Delta * b * c):
            adj_cof_ok += 1

        # Verify triple Farey adjacencies in explicit quotient basis!
        # Since gcd(a,b,c)=1, complete r=(a,b,c) to SL_3(Z) basis [u1, u2, r] with det=1.
        # Compute via extended gcd: g1 = gcd(b, c)
        g1 = gcd(b, c)
        # find s1, t1 with s1*b + t1*c = g1 => wait det([u1, u2, r]) = 1
        # Simpler: use Python pow to get Bezout for (g1, a) and (b//g1, c//g1)
        bp, cp = b // g1, c // g1
        if bp == 0:
            x0, y0 = 0, 1
        else:
            # x0*cp - y0*bp = 1
            x0 = pow(cp, -1, bp) if bp > 1 else 0
            y0 = (x0 * cp - 1) // bp
        # row1 = (0, x0, y0) has dot with (a,b,c) = g1*(x0*bp + y0*cp) -- wait we want det=1:
        # Put u1 = (0, -y0, x0), then [u1, u2, r] has det 1 when:
        # det([[0, u20, a], [-y0, u21, b], [x0, u22, c]]) = -u20*(-y0*c - x0*b) - u21*(-x0*a) + u22*(y0*a)
        # Wait: -y0*bp + x0*cp = 1, so set u1=(0, y0, x0) => det coeff of u20 is -(y0*c - x0*b).
        # Let's just pick s*a + t*g1 = 1:
        if a == 1:
            sa, tg = 1, 0
        else:
            tg = pow(g1, -1, a)
            sa = (1 - tg * g1) // a
        # u1 = (0, -cp, bp) (orthogonal-ish, actually determinant with r = a*(...))
        # Use [u1, u2, r] where u1 = (0, -cp, bp)? Then minor for u20 = -(-cp*c - bp*b) = g1*(bp^2+cp^2), messy.
        # Clean unimodular completion: if r = (a, g1*bp, g1*cp), choose u1 = (0, y0, x0) with x0*bp - y0*cp = 1.
        # Better: u1 = (0, y1, x1) with bp*x1 - cp*y1 = 1, u2 = (tg, -sa*cp?):
        # Just check [0, bp, cp] x [1, 0, 0] = (0, cp, -bp).
        # Let M = [[u10, u20, a], [u11, u21, b], [u12, u22, c]]:
        # Row-2,3 cofactor of col1=u1, col2=u2:
        # Let v1 = (0, y1, x1) with bp*x1 - cp*y1 = 1? No: b*x1 - c*y1 = g1!
        # Let v2 = (-g1, sa*bp, sa*cp)? Wait det = -g1*(y1*c - x1*b) - a*(...):
        # (-g1)*(y1*g1*cp - x1*g1*bp) = g1^2 (check sign!)
        # Actually just compute det([r, e_i, e_j]) directly! We don't even need a matrix for S:
        # Pick any u1, u2 with det(r, u1, u2) = 1:
        # For p_ = (1, 0, 0) if we want M = [r, u1, u2]:
        # Choose x1, y1 with x1*cp - y1*bp = 1 (so det([[a,0,tg],[b,y1,sa*bp?],[c,x1,sa*cp?]]))
        # Check: u1 = (0, y1, x1) => u1_2*b - u1_1*c = x1*b - y1*c = g1*(x1*bp - y1*cp).
        # We just set: x1 = pow(bp, -1, cp) if cp > 1 else 0; y1 = (x1*bp - 1)//cp -> x1*bp - y1*cp = 1!
        # Check det(r, u1, u2) with u1 = (0, y1, x1), u2 = (tg, -sa*x1?, ...):
        # Let u2 = (tg, 0, 0) -> det = tg*(b*x1 - c*y1) = tg*g1.
        # Add sa*(-a?) -> we want a*(u1_1*u2_2 - u1_2*u2_1) + tg*g1 = 1, i.e., y1*u2_2 - x1*u2_1 = sa!
        # Since bp*x1 - cp*y1 = 1, multiply by sa: y1*(-sa*cp) - x1*(-sa*bp) = sa!
        # So u2 = (tg, -sa*bp, -sa*cp)! Verify det(r, u1, u2):
        # = a*(y1*(-sa*cp) - x1*(-sa*bp)) - b*(0 - tg*x1) + c*(0 - tg*y1)
        # = a*sa*(bp*x1 - cp*y1) + tg*(b*x1 - c*y1) = a*sa + tg*g1 = 1! EXACT!
        x1 = pow(bp, -1, cp) if cp > 1 else 0
        y1 = (x1 * bp - 1) // cp
        u1 = (0, y1, x1)
        u2 = (tg, -sa * bp, -sa * cp)
        det_check = (a * (u1[1] * u2[2] - u1[2] * u2[1])
                     - b * (u1[0] * u2[2] - u1[2] * u2[0])
                     + c * (u1[0] * u2[1] - u1[1] * u2[0]))
        assert det_check == 1

        def bil(v, w):
            Gmat = (G0, G1, G2)
            return sum(v[i] * Gmat[i][j] * w[j] for i in range(3) for j in range(3))

        s11 = bil(u1, u1)
        s12 = bil(u1, u2)
        s22 = bil(u2, u2)
        assert s11 % 2 == 0 and s22 % 2 == 0
        assert s11 * s22 - s12 * s12 == Delta
        # Operator J = -Omega^{-1} S = [[0, 1], [-1, 0]] * [[s11, s12], [s12, s22]] = [[s12, s22], [-s11, -s12]]
        # Wait: Omega = [[0,1],[-1,0]], Omega^{-1} = [[0,-1],[1,0]], -Omega^{-1} = [[0,1],[-1,0]].
        # Check [Jv, w] = v^T J^T Omega w = S(v, w):
        # J^T Omega = [[s12,-s11],[s22,-s12]] [[0,1],[-1,0]] = [[s11,s12],[s12,s22]] = S! YES!
        assert (m + s12) % 2 == 0 and s22 % 2 == 0 and s11 % 2 == 0 and (m - s12) % 2 == 0
        W = (((m + s12) // 2, s22 // 2), (-s11 // 2, (m - s12) // 2))
        assert W[0][0] + W[1][1] == m
        assert W[0][0] * W[1][1] - W[0][1] * W[1][0] == D

        # Express v_a, v_b, v_c in basis (u1, u2) via [v, u2] = c1, [u1, v] = c2
        def coords(e):
            # det(r, e, u2)
            c1 = (a * (e[1] * u2[2] - e[2] * u2[1])
                  - b * (e[0] * u2[2] - e[2] * u2[0])
                  + c * (e[0] * u2[1] - e[1] * u2[0]))
            c2 = (a * (u1[1] * e[2] - u1[2] * e[1])
                  - b * (u1[0] * e[2] - u1[2] * e[0])
                  + c * (u1[0] * e[1] - u1[1] * e[0]))
            return (c1, c2)

        def w_apply(v):
            return (W[0][0] * v[0] + W[0][1] * v[1], W[1][0] * v[0] + W[1][1] * v[1])

        def bracket(v, w):
            return v[0] * w[1] - v[1] * w[0]

        va = coords((1, 0, 0))
        vb = coords((0, 1, 0))
        vc = coords((0, 0, 1))
        if (bracket(w_apply(vb), vc) == -1 and
            bracket(w_apply(vc), va) == -1 and
            bracket(w_apply(va), vb) == -1 and
            bracket(vb, vc) == a and bracket(vc, va) == b and bracket(va, vb) == c):
            adj_ok += 1

        # Gauss-reduce S/2 = (s11//2) x^2 + s12 x y + (s22//2) y^2
        A_r, B_r, C_r, _, _ = gauss_reduce_2d(s11 // 2, s12, s22 // 2)
        lam1 = math.sqrt(2 * A_r)
        lam2 = math.sqrt(2 * C_r)
        min_norms.append(lam1 / (Delta ** 0.25))  # normalized by det(S)^{1/4} = Delta^{1/4}
        skew_ratios.append(lam2 / lam1)
        e_edge_min.append(min(eab, eac, ebc) / math.sqrt(D * a * a))

        # Check Codex-07 r = lcm(g, G, primal forms) and leading monomial
        p0 = a * m + 1
        t = 1 + a * a * k
        U = h * b - p0
        V = h * c - p0
        P = U * V
        g_ = gcd(U, V)
        G_ = gcd(2 * m * b + 1, 2 * m * c + 1)
        r = lcm(g_, G_, gcd(P, b), gcd(P, c), gcd(P, b + c))
        if r > 1:
            r_nontrivial += 1
            y_over_p_stats.append((r, g_, G_, gcd(P, b), gcd(P, c), gcd(P, b + c)))
            # Build simple proxy weights for the 3-var lift lattice of hQ - N === 0 mod r^2
            # Physical scales: B=b, C=c, H=h; lifts scaled by (b/r, c/r, h/r)
            # Measure actual ratio log(r)/log(T) where T = (a*b*c*m)^(1/21)? Actually T = (a*b*c*m*k*h)^(1/30) or T = c^(1/5)!
            T = (a * b * c * m) ** (1 / 21)
            # Actually compute the lattice basis for V*i + U*j + Q*l === 0 mod r
            # Just check exact divisibility:
            Q = b * c + a * (b + c)
            e = gcd(r, U, V, Q)
            assert gcd(P, 4 * t - 1) % e == 0

            # Use LLL-lite: just check which coordinate dominates for the three vectors
            # Wait: construct exact leading monomial nu from a short basis of {(i,j,l) : V*i+U*j+Q*l = 0 mod r}
            # using integer LLL in 3D on scaled vectors (i*B_s, j*C_s, l*H_s)
            # For speed, only do when T >= 1.5 and r >= 2
            nu_info = lift_lattice_stats(a, b, c, h, t, r, U, V, Q, e)
            if nu_info is not None:
                nu, d_over_L, r_over_B = nu_info
                nu_counter[nu] += 1
                d_star_ratios.append(d_over_L)
                r_star_ratios.append(r_over_B)

    print(f"  C3-107 checks: Gram*r=0 {gram_ok}/{len(tuples)}, adj(G)=Delta*rr^T {adj_cof_ok}/{len(tuples)}, "
          f"triple Farey [Wv_i,v_j]=-1 {adj_ok}/{len(tuples)}")
    min_norms.sort()
    skew_ratios.sort()
    n = len(tuples)
    print(f"  Quotient Gram S: lam1/Delta^(1/4): min={min_norms[0]:.3f}, med={min_norms[n//2]:.3f}, "
          f"p90={min_norms[int(0.9*n)]:.3f}, max={min_norms[-1]:.3f} (Minkowski max=(4/3)^(1/4)=1.075)")
    print(f"  Quotient Gram S: lam2/lam1:        min={skew_ratios[0]:.3f}, med={skew_ratios[n//2]:.3f}, "
          f"p90={skew_ratios[int(0.9*n)]:.3f}, max={skew_ratios[-1]:.3f}")
    # Frequency of "small" lam1/Delta^(1/4) < 0.5, 0.3, 0.2
    c05 = sum(1 for x in min_norms if x < 0.5)
    c03 = sum(1 for x in min_norms if x < 0.3)
    c02 = sum(1 for x in min_norms if x < 0.2)
    print(f"  Fraction with lam1/Delta^(1/4) < 0.5: {c05}/{n} ({100*c05/n:.1f}%), "
          f"< 0.3: {c03}/{n} ({100*c03/n:.1f}%), < 0.2: {c02}/{n} ({100*c02/n:.1f}%)")

    # Frequency of large g, G, primal norm gcds (r > 1, r >= T^2.15)
    if y_over_p_stats:
        p_vals = []
        g_cnt = sum(1 for x in y_over_p_stats if x[1] > 1)
        G_cnt = sum(1 for x in y_over_p_stats if x[2] > 1)
        Pb_cnt = sum(1 for x in y_over_p_stats if x[3] > 1)
        Pc_cnt = sum(1 for x in y_over_p_stats if x[4] > 1)
        Ps_cnt = sum(1 for x in y_over_p_stats if x[5] > 1)
        print(f"  Nontrivial r=lcm(g,G,P_b,P_c,P_s): {r_nontrivial}/{n} ({100*r_nontrivial/n:.1f}%)"
              f" [g>1:{g_cnt}, G>1:{G_cnt}, (P,b)>1:{Pb_cnt}, (P,c)>1:{Pc_cnt}, (P,b+c)>1:{Ps_cnt}]")
    if d_star_ratios:
        d_star_ratios.sort()
        r_star_ratios.sort()
        m_ = len(d_star_ratios)
        print(f"  Codex-07 lift lattice leading monomials (n={m_} with valid R3>1): {dict(nu_counter.most_common())}")
        print(f"  d_*/L:   min={d_star_ratios[0]:.3f}, med={d_star_ratios[m_//2]:.3f}, max={d_star_ratios[-1]:.3f}")
        print(f"  r_*/B_L: min={r_star_ratios[0]:.3f}, med={r_star_ratios[m_//2]:.3f}, max={r_star_ratios[-1]:.3f}")


def lll_3d(basis: list[list[F]]) -> list[list[F]]:
    """Exact rational 3D LLL reduction (delta=3/4)."""
    b = [list(v) for v in basis]

    def dot(u, v):
        return sum(x * y for x, y in zip(u, v))

    def gs(vs):
        u = []
        mu = [[F(0)] * 3 for _ in range(3)]
        for i in range(3):
            ui = list(vs[i])
            for j in range(i):
                denom = dot(u[j], u[j])
                mu[i][j] = dot(vs[i], u[j]) / denom
                ui = [ui[t] - mu[i][j] * u[j][t] for t in range(3)]
            u.append(ui)
        return u, mu

    k = 1
    iters = 0
    while k < 3 and iters < 200:
        iters += 1
        u, mu = gs(b)
        for j in range(k - 1, -1, -1):
            m = round(mu[k][j])
            if m != 0:
                b[k] = [b[k][t] - m * b[j][t] for t in range(3)]
                u, mu = gs(b)
        if dot(u[k], u[k]) >= (F(3, 4) - mu[k][k - 1] ** 2) * dot(u[k - 1], u[k - 1]):
            k += 1
        else:
            b[k], b[k - 1] = b[k - 1], b[k]
            k = max(k - 1, 1)
    return b


def lift_lattice_stats(a: int, b: int, c: int, h: int, t: int, r: int,
                       U: int, V: int, Q: int, e: int):
    """Compute scaled LLL basis for V*i + U*j + Q*l === 0 mod r and leading monomial of hQ-N."""
    r_eff = r // e
    if r_eff <= 1:
        return None
    Vp, Up, Qp = V // e, U // e, Q // e
    # Build integer basis of Vp*i + Up*j + Qp*l === 0 mod r_eff
    if gcd(Vp, r_eff) == 1:
        iv = pow(Vp, -1, r_eff)
        B_int = [[r_eff, 0, 0], [(-Up * iv) % r_eff, 1, 0], [(-Qp * iv) % r_eff, 0, 1]]
    elif gcd(Up, r_eff) == 1:
        iu = pow(Up, -1, r_eff)
        B_int = [[1, (-Vp * iu) % r_eff, 0], [0, r_eff, 0], [0, (-Qp * iu) % r_eff, 1]]
    elif gcd(Qp, r_eff) == 1:
        iq = pow(Qp, -1, r_eff)
        B_int = [[1, 0, (-Vp * iq) % r_eff], [0, 1, (-Up * iq) % r_eff], [0, 0, r_eff]]
    else:
        return None
    # Scale coordinates by (r/b, r/c, r/h)
    sc = [F(r, b), F(r, c), F(r, h)]
    B_sc = [[F(v[j]) * sc[j] for j in range(3)] for v in B_int]
    R_sc = lll_3d(B_sc)
    # Recover integer basis vectors
    R_int = [[int(R_sc[i][j] / sc[j]) for j in range(3)] for i in range(3)]
    # Check lengths and sort shortest first (so R1 >= R2 >= R3)
    lens = [math.sqrt(float(sum(x * x for x in v))) for v in R_sc]
    order = sorted(range(3), key=lambda i: lens[i])
    R_int = [R_int[i] for i in order]
    lens = [lens[i] for i in order]
    # R_i = 1/lam_i (reciprocal of scaled minimum)
    if lens[2] >= 1.0:
        return None
    Rs = [1.0 / l for l in lens]
    ws = [math.log(x) for x in Rs]
    if min(ws) <= 0:
        return None
    L = sum(ws)
    # Linear forms of (b, c, h) in z = (z1, z2, z3): row j of R_int^T
    # b = b0 + r * sum_i R_int[i][0] * z_i, etc.
    def lead_idx(coord: int) -> int:
        best_i = -1
        best_w = -1.0
        for i in range(3):
            if R_int[i][coord] != 0 and ws[i] > best_w:
                best_w = ws[i]
                best_i = i
        return best_i

    ib, ic, ih = lead_idx(0), lead_idx(1), lead_idx(2)
    nu = [0, 0, 0]
    nu[ib] += 1
    nu[ic] += 1
    nu[ih] += 1
    nu_t = tuple(nu)
    d_star = sum(ws[i] * nu[i] for i in range(3))
    r_star = math.sqrt((ws[0] * ws[1] * ws[2]) / d_star)
    B_L = L / math.sqrt(27.0)
    return nu_t, d_star / L, r_star / B_L


def enumerate_t35_box(T: float, lo_fac: float = 0.7, hi_fac: float = 1.4, max_tuples: int = 5000):
    """Enumerate actual primitive C3 solutions in T^35-shaped box."""
    a_lo, a_hi = max(1, int(lo_fac * T**4)), max(1, int(hi_fac * T**4))
    b_lo, b_hi = max(2, int(lo_fac * T**5)), max(2, int(hi_fac * T**5))
    m_lo, m_hi = max(1, int(lo_fac * T**7)), max(1, int(hi_fac * T**7))
    k_hi = max(1, int(2.5 * hi_fac**3 * T**3))
    # Iterate a, b, c with gcd(a,b)=gcd(a,c)=gcd(b,c)=1, k from congruence
    found = []
    for a in range(a_lo, a_hi + 1):
        for b in range(max(a + 1, b_lo), b_hi + 1):
            if gcd(a, b) != 1:
                continue
            ab = a * b
            for c in range(b + 1, b_hi + 1):
                if gcd(a, c) != 1 or gcd(b, c) != 1:
                    continue
                q = b * c + a * (b + c)
                abc = ab * c
                if gcd(q, abc) != 1:
                    continue
                s = a + b + c
                k0 = (s * pow(abc, -1, q)) % q
                if k0 == 0:
                    k0 = q
                for k in range(k0, k_hi + 1, q):
                    m, rem = divmod(k * abc - s, q)
                    if rem == 0 and m_lo <= m <= m_hi:
                        h = a * k - m
                        if h > 0:
                            found.append((a, b, c, m, k, h))
                            if len(found) >= max_tuples:
                                return found
    return found


def part_b_empirical() -> None:
    print("\n" + "=" * 78)
    print("PART (b): EMPIRICAL FINITE-BOX PROBE (C3-107, Codex-07, C3-100/106/110)")
    print("=" * 78)

    # 1. Load c3_1e14.csv
    csv_path = Path(__file__).resolve().parents[2] / "empirical" / "c3_1e14.csv"
    carm_tuples = []
    with csv_path.open("r", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            a, b, c = int(row["a"]), int(row["b"]), int(row["c"])
            m, k, h = int(row["m"]), int(row["k"]), int(row["h"])
            carm_tuples.append((a, b, c, m, k, h))
    # Verify coprimality (all Carmichael 3-tuples have pairwise coprime a,b,c)
    check_c3_107_and_codex07_on_tuples("c3_1e14.csv (all Carmichael C3, n<=1e14)", carm_tuples)

    # Also check subset of c3_1e14.csv closest to T^35 balanced exponents
    balanced = []
    for (a, b, c, m, k, h) in carm_tuples:
        if a <= 1:
            continue
        T = (a * b * c * m) ** (1 / 21)
        if 0.4 * T**4 <= a <= 2.5 * T**4 and 0.4 * T**5 <= b <= 2.5 * T**5 and 0.4 * T**5 <= c <= 2.5 * T**5 and 0.4 * T**7 <= m <= 2.5 * T**7:
            balanced.append((a, b, c, m, k, h))
    check_c3_107_and_codex07_on_tuples("c3_1e14.csv balanced T^35-like subset", balanced)

    # 2. Enumerate T^35-shaped boxes for T in [2.0, 2.2, 2.4, 2.6]
    for T in (2.0, 2.3, 2.6):
        tups = enumerate_t35_box(T, lo_fac=0.65, hi_fac=1.45, max_tuples=5000)
        check_c3_107_and_codex07_on_tuples(f"T^35 box T={T:.1f} [0.65,1.45]", tups)

    # 3. C3-100 / C3-106 / C3-110 separated E_4 WITH vs WITHOUT hb^2 === -a (mod t_s)
    print("\n--- C3-100/106/110: Separated E_4 WITH vs WITHOUT hb^2 === -a (mod t_s) ---")
    print("  TRUE: h_{t_s}(b) = [-a*b^{-2}]_{t_s}, z = (f(s,b) - h_{t_s}(b))*t_s^{-1} mod a^2")
    print("  ARTF: H_tilde(b) = [f(s,b)]_s,        z_tilde = floor(f(s,b)/s)  [C3-110 §1, NO inv-sq!]")
    print("  (s in [C, 2C], b in (0, s/2) with (b,s)=1, (a,b(s-b))=1, C=round(a^{5/4}))")
    print(f"  {'a':>4s} {'kind':>5s} {'C':>4s} | {'E2_T/a^3':>8s} {'E4_T/a^3.5':>10s} {'Sep_T/a^3.5':>11s} {'%sep_T':>6s} | "
          f"{'E2_A/a^3':>8s} {'E4_A/a^3.5':>10s} {'Sep_A/a^3.5':>11s} {'%sep_A':>6s} | {'SepA/SepT':>9s}")
    primes = [11, 13, 17, 19, 23, 29, 31, 37, 41, 43]
    composites = [15, 21, 35, 39]
    for a in primes + composites:
        is_prime = a in primes
        kind = "prime" if is_prime else "comp"
        C = max(12, round(a ** 1.25))
        s_lo = C
        s_hi = int(1.8 * C)
        a2 = a * a
        # Threshold for C3-106 separation on composite a: r >= a^(23/40)
        r_cut = a ** (23 / 40)
        divs_big = [d for d in range(2, a + 1) if a % d == 0 and d >= r_cut]

        E2_T = E4_T = E4sep_T = 0
        E2_A = E4_A = E4sep_A = 0

        for s in range(s_lo, s_hi + 1):
            g_as = gcd(a, s)
            if not is_prime and g_as > 1:
                continue  # clean CRT comparison (avoid extra (a,s) noise; also matches retained set)
            # t_s = maximal divisor of s coprime to a
            t_s = s
            while gcd(t_s, a) > 1:
                t_s //= gcd(t_s, a)
            if t_s <= 1:
                continue
            inv_ts_a2 = pow(t_s, -1, a2)
            bins_T = defaultdict(list)
            bins_A = defaultdict(list)
            b_max = (s - 1) // 2
            for b in range(1, b_max + 1):
                c = s - b
                if gcd(b, s) != 1 or gcd(a, b) != 1 or gcd(a, c) != 1:
                    continue
                Q = b * c + a * s
                if gcd(Q, a) != 1:
                    continue
                f = ((s + a) * pow(Q, -1, a2)) % a2
                # TRUE model
                b_mod = b % t_s
                h_ts = (-a * pow((b_mod * b_mod) % t_s, -1, t_s)) % t_s
                z_T = ((f - h_ts) * inv_ts_a2) % a2
                bins_T[z_T].append(b)
                # ARTIFICIAL model (C3-110 §1): same f, canonical H in [0,s), NO inv-sq!
                z_A = f // s
                bins_A[z_A].append(b)

            def accum(bins):
                e2 = e4 = esep = 0
                for bs in bins.values():
                    k = len(bs)
                    e2 += k * k
                    e4 += k ** 4
                    if k < 4:
                        continue
                    if is_prime:
                        # distinct low classes mod a (and mirror b+b'===s mod a; since b,b'<s/2 check exact)
                        # count ordered 4-tuples with distinct b mod a and no b_i+b_j === s mod a
                        if k <= 40:
                            # fast exact inclusion via DFS/backtrack or simple loop for small k
                            mods = [b % a for b in bs]
                            ms = [(s - b) % a for b in bs]
                            # group by min(b mod a, (s-b) mod a)
                            cnt = Counter(min(x, y) for x, y in zip(mods, ms))
                            vals = list(cnt.values())
                            # elementary symmetric poly e_4 * 24!
                            e1 = e2s = e3s = e4s = 0
                            for v in vals:
                                e4s += e3s * v
                                e3s += e2s * v
                                e2s += e1 * v
                                e1 += v
                            esep += 24 * e4s
                    else:
                        # composite: avoid gcd(b_i-b_j,a)>=r_cut and gcd(b_i+b_j-s,a)>=r_cut
                        if k <= 30:
                            # group by exact b mod a if r_cut is only a itself
                            if len(divs_big) == 1 and divs_big[0] == a:
                                cnt = Counter(min(b % a, (s - b) % a) for b in bs)
                                e1 = e2s = e3s = e4s = 0
                                for v in cnt.values():
                                    e4s += e3s * v
                                    e3s += e2s * v
                                    e2s += e1 * v
                                    e1 += v
                                esep += 24 * e4s
                            else:
                                # build adjacency bitmask for forbidden pairs
                                bad = [0] * k
                                for i in range(k):
                                    bi = bs[i]
                                    for j in range(i + 1, k):
                                        bj = bs[j]
                                        if gcd(bi - bj, a) >= r_cut or gcd(bi + bj - s, a) >= r_cut:
                                            bad[i] |= 1 << j
                                            bad[j] |= 1 << i
                                # count unordered 4-cliques in complement * 24
                                cnt4 = 0
                                for i in range(k):
                                    m1 = ~bad[i] & ((1 << k) - (1 << (i + 1)))
                                    j = i + 1
                                    t1 = m1 >> j
                                    while t1:
                                        lsb1 = t1 & -t1
                                        jj = j + lsb1.bit_length() - 1
                                        t1 ^= lsb1
                                        m2 = m1 & ~bad[jj] & ~((1 << (jj + 1)) - 1)
                                        t2 = m2 >> (jj + 1)
                                        while t2:
                                            lsb2 = t2 & -t2
                                            kk = jj + 1 + lsb2.bit_length() - 1
                                            t2 ^= lsb2
                                            m3 = m2 & ~bad[kk] & ~((1 << (kk + 1)) - 1)
                                            cnt4 += m3.bit_count()
                                esep += 24 * cnt4
                return e2, e4, esep

            t2, t4, ts = accum(bins_T)
            E2_T += t2; E4_T += t4; E4sep_T += ts
            a2_, a4_, as_ = accum(bins_A)
            E2_A += a2_; E4_A += a4_; E4sep_A += as_

        pct_T = 100 * E4sep_T / E4_T if E4_T else 0.0
        pct_A = 100 * E4sep_A / E4_A if E4_A else 0.0
        rat = E4sep_A / E4sep_T if E4sep_T else float("inf")
        print(f"  {a:4d} {kind:>5s} {C:4d} | {E2_T/a**3:8.3f} {E4_T/a**3.5:10.3f} {E4sep_T/a**3.5:11.3f} {pct_T:5.1f}% | "
              f"{E2_A/a**3:8.3f} {E4_A/a**3.5:10.3f} {E4sep_A/a**3.5:11.3f} {pct_A:5.1f}% | {rat:9.2f}x")


if __name__ == "__main__":
    part_a_sensitivity()
    part_b_empirical()
