"""Exhaustive finite verification of the unconditional e=0 full-equation theorem:
  1. delta = gcd(|a1*t23_tilde|, |a3*t12_tilde|) == d * j * i' * l' EXACTLY
  2. (d * i'' * j'' * l'') | r0 EXACTLY
  3. (l' // gcd(l', s2)) | k0 EXACTLY (where t23_tilde = l' * s2, d12 = k0 * v)
  4. Compare relaxed vs full e=0 behavior (verify step 3 FAILS in relaxed model!)
  5. Exact Fraction LP check of AM <= X/Q^2 on Codex 26 polytope.
"""
from fractions import Fraction as F
from itertools import combinations
from math import gcd

def verify_e0_full_and_relaxed():
    full_e0 = 0
    full_e0_noncoprime = 0
    full_e0_lp_gt1 = 0
    full_e0_pp = 0  # prime-power gcd > 1
    relaxed_step3_fail = None

    for b in range(5, 130):
        for c in range(b + 1, 160):
            if gcd(b, c) != 1:
                continue
            q, s = b * c, b + c
            full_sols = []
            rel_sols = []
            for a in range(1, b):
                if gcd(a, q) != 1:
                    continue
                m0 = (-pow(a, -1, q) - pow(s, -1, q)) % q
                if 0 < m0 < q:
                    if relaxed_step3_fail is None and len(rel_sols) < 60:
                        rel_sols.append((a, m0))
                    if (m0 * q + s) % a == 0:
                        full_sols.append((a, m0))

            # Check all ordered triples (a1,a2,a3) of genuine full solutions with e == 0
            for (a1, m1), (a2, m2), (a3, m3) in combinations(full_sols, 3):
                t12 = (a1 * a2 * (m2 - m1) + a1 - a2) // q
                t13 = (a1 * a3 * (m3 - m1) + a1 - a3) // q
                t23 = (a2 * a3 * (m3 - m2) + a2 - a3) // q
                e = t12 + t23 - t13
                if e != 0:
                    continue
                # Test ALL 6 orderings of the triple!
                for (x1, y1), (x2, y2), (x3, y3) in [
                    ((a1, m1), (a2, m2), (a3, m3)),
                    ((a1, m1), (a3, m3), (a2, m2)),
                    ((a2, m2), (a1, m1), (a3, m3)),
                    ((a2, m2), (a3, m3), (a1, m1)),
                    ((a3, m3), (a1, m1), (a2, m2)),
                    ((a3, m3), (a2, m2), (a1, m1)),
                ]:
                    T12 = (x1 * x2 * (y2 - y1) + x1 - x2) // q
                    T13 = (x1 * x3 * (y3 - y1) + x1 - x3) // q
                    T23 = (x2 * x3 * (y3 - y2) + x2 - x3) // q
                    assert T12 + T23 - T13 == 0
                    gt = gcd(abs(T12), abs(T23))
                    tt12, tt23, tt13 = T12 // gt, T23 // gt, T13 // gt
                    assert gcd(abs(tt12), abs(tt23)) == 1
                    assert tt12 + tt23 == tt13 and tt13 != 0
                    r0, rem1 = divmod(x2 - x1, tt12)
                    r0b, rem2 = divmod(x3 - x2, tt23)
                    assert rem1 == 0 and rem2 == 0 and r0 == r0b and r0 != 0

                    r12, r13, r23 = gcd(x1, x2), gcd(x1, x3), gcd(x2, x3)
                    d = gcd(r12, r13)
                    i, j, l = r12 // d, r13 // d, r23 // d
                    assert gcd(i, j) == gcd(i, l) == gcd(j, l) == 1
                    ip, jp, lp = gcd(i, abs(tt12)), gcd(j, abs(tt13)), gcd(l, abs(tt23))
                    ipp, jpp, lpp = i // ip, j // jp, l // lp

                    # Claim 1: delta == d * j * ip * lp EXACTLY
                    delta = gcd(abs(x1 * tt23), abs(x3 * tt12))
                    assert delta == d * j * ip * lp, f"delta mismatch: {delta} vs {d*j*ip*lp} at {(b,c,x1,x2,x3)}"

                    # Claim 2: (d * ipp * jpp * lpp) | r0
                    assert r0 % (d * ipp * jpp * lpp) == 0, f"r0 div fail at {(b,c,x1,x2,x3)}"

                    # Claim 3: (lp // gcd(lp, s2)) | k0
                    u = (x1 * tt23) // delta
                    v = (x3 * tt12) // delta
                    assert gcd(abs(u), abs(v)) == 1
                    k0, remk = divmod(y2 - y1, v)
                    assert remk == 0 and k0 != 0
                    assert y3 - y2 == k0 * u
                    s2 = tt23 // lp
                    cl = gcd(lp, abs(s2))
                    lp1 = lp // cl
                    assert k0 % lp1 == 0, f"k0 div fail at {(b,c,x1,x2,x3)}"

                    full_e0 += 1
                    if max(r12, r13, r23) > 1:
                        full_e0_noncoprime += 1
                    if lp > 1:
                        full_e0_lp_gt1 += 1
                    if any(r % 4 == 0 or r % 9 == 0 for r in (r12, r13, r23)):
                        full_e0_pp += 1

            # Find a relaxed counterexample to Claim 3 (showing full equation is required!)
            if relaxed_step3_fail is None:
                for (a1, m1), (a2, m2), (a3, m3) in combinations(rel_sols, 3):
                    T12 = (a1 * a2 * (m2 - m1) + a1 - a2) // q
                    T13 = (a1 * a3 * (m3 - m1) + a1 - a3) // q
                    T23 = (a2 * a3 * (m3 - m2) + a2 - a3) // q
                    if T12 + T23 - T13 != 0:
                        continue
                    gt = gcd(abs(T12), abs(T23))
                    tt12, tt23 = T12 // gt, T23 // gt
                    r12, r13, r23 = gcd(a1, a2), gcd(a1, a3), gcd(a2, a3)
                    d = gcd(r12, r13)
                    l = r23 // d
                    lp = gcd(l, abs(tt23))
                    if lp <= 1:
                        continue
                    delta = gcd(abs(a1 * tt23), abs(a3 * tt12))
                    v = (a3 * tt12) // delta
                    k0 = (m2 - m1) // v
                    s2 = tt23 // lp
                    lp1 = lp // gcd(lp, abs(s2))
                    if lp1 > 1 and k0 % lp1 != 0:
                        relaxed_step3_fail = (b, c, a1, a2, a3, m1, m2, m3, lp, lp1, k0)
                        break

    print(f"Verified ALL ordered e=0 full triples: {full_e0} (noncoprime={full_e0_noncoprime}, l'>1={full_e0_lp_gt1}, prime-power={full_e0_pp})")
    print(f"Relaxed counterexample to Claim 3 (k0 % l'_1 == 0): {relaxed_step3_fail}")
    assert full_e0 > 0 and full_e0_lp_gt1 > 0 and full_e0_pp > 0

def verify_AM_vs_target():
    # Exact algebraic proof that AM <= X/Q^2 whenever V0<=1, B1>=1/3, B2>=1/3, x<=y:
    # V0: x + y + z + 3w <= 1
    # Target: x + w <= 1 - 2y - 2z  <=>  x + 2y + 2z + w <= 1.
    # Notice: (x + 2y + 2z + w) = (x + y + z + 3w) + (y + z - 2w).
    # We have B1 = y + w >= 1/3 and B2 = x - y + 2w >= 1/3, and x <= y:
    # From B2 >= 1/3 and x <= y => 2w >= 1/3 + (y - x) >= 1/3.
    # From V0 <= 1 and B1 + B2 = x + 3w >= 2/3 => y + z <= 1/3.
    # Therefore y + z - 2w <= 1/3 - 1/3 = 0!
    # Exact dual certificate:
    #   V0:   ( 1,  1,  1,  3) <= 1
    #   O:    ( 1, -1,  0,  0) <= 0  (x <= y)
    #   -B1:  ( 0, -1,  0, -1) <= -1/3
    #   -B2:  (-1,  1,  0, -2) <= -1/3
    # Combine: 2*V0 + 1*O + 1*(-B1) + 2*(-B2) = (2+1-2, 2-1-1+2, 2, 6-1-4) = (1, 2, 2, 1) <= 2 - 1/3 - 2/3 = 1!
    V0 = (1, 1, 1, 3, 1)
    O  = (1, -1, 0, 0, 0)
    B1 = (0, -1, 0, -1, F(-1, 3))
    B2 = (-1, 1, 0, -2, F(-1, 3))
    res = tuple(2*V0[i] + 1*O[i] + 1*B1[i] + 2*B2[i] for i in range(5))
    assert res == (1, 2, 2, 1, 1), f"Bad dual cert: {res}"
    print("Exact dual certificate for AM <= X/Q^2: 2*V0 + O - B1 - 2*B2 == (1,2,2,1) <= 1: OK!")

if __name__ == "__main__":
    verify_e0_full_and_relaxed()
    verify_AM_vs_target()
