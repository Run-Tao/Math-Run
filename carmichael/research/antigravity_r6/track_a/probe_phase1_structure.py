"""Phase 1 structural probe for Track A (track-low-gcd):
1. Verify all new exact triple identities (determinants, pair/fiber hyperbolas,
   reciprocity for q0/(a1*a2*a3), Hensel mod a2^2 & a3^2 congruences, e=0 check)
   on both c3_1e14.csv and synthetic small boxes (b<c<=130).
2. Check general low-gcd (r_ij >= 1) version of the Hensel congruence and CRT modulus.
3. Exact LP check of A^3 vs L_tgt = X/Q^2 and savings required on Codex 26 polytope.
4. Empirical check of relaxed-vs-full survival decomposed by:
   (i) q0 in box, (ii) q0 = b*c factorization, (iii) m1 in box, (iv) 3 full congruences.
"""
import csv
from fractions import Fraction as F
from itertools import combinations
from math import gcd, lcm

def check_identities_on_triples():
    # Collect genuine triples from synthetic small box b < c <= 120, a < b, m < q
    all_triples = 0
    coprime_triples = 0
    e_zero_all = 0
    e_zero_coprime = 0
    hensel_low_gcd_ok = 0
    crt_recip_ok = 0
    fiber_counts_by_triple = {}

    for b in range(5, 100):
        for c in range(b + 1, 125):
            if gcd(b, c) != 1:
                continue
            q, s = b * c, b + c
            sols = []
            for a in range(2, b):
                if gcd(a, q) != 1:
                    continue
                m = (-(a + s) * pow(q + a * s, -1, a * q)) % (a * q)
                if 0 < m < q:
                    k = (m * (q + a * s) + a + s) // (a * q)
                    h = a * k - m
                    n = a * m + 1
                    u = a * a * k + 1
                    # Single-fiber hyperbola:
                    assert (a * s + q) * (k * q - m * s - 1) == q * (k * q - 1) + s * s
                    assert a * h + n == u
                    assert h * q - n * s == a
                    assert (h * b - n) * (h * c - n) == n * n + a * h
                    sols.append((a, m, k, h, n, u))
            for t1, t2, t3 in combinations(sols, 3):
                all_triples += 1
                a1, m1, k1, h1, n1, u1 = t1
                a2, m2, k2, h2, n2, u2 = t2
                a3, m3, k3, h3, n3, u3 = t3

                t12 = h1 * n2 - h2 * n1
                t13 = h1 * n3 - h3 * n1
                t23 = h2 * n3 - h3 * n2
                assert t12 != 0 and t13 != 0 and t23 != 0
                assert a1 * n2 - a2 * n1 == q * t12
                assert a1 * h2 - a2 * h1 == s * t12
                assert a3 * t12 == a2 * t13 - a1 * t23

                # Exact pair hyperbolas:
                assert (n1 + a2 * h1) * (n2 + a1 * h2) == u1 * u2 - (a1 - a2) * t12
                assert (n1 + a3 * h1) * (n3 + a1 * h3) == u1 * u3 - (a1 - a3) * t13
                assert (n2 + a3 * h2) * (n3 + a2 * h3) == u2 * u3 - (a2 - a3) * t23

                # Exact 3x3 determinants for e, s*e, q*e:
                e = t12 + t23 - t13
                det_e = (h2 * n3 - h3 * n2) - (h1 * n3 - h3 * n1) + (h1 * n2 - h2 * n1)
                det_se = h1 * (a3 - a2) + h2 * (a1 - a3) + h3 * (a2 - a1)
                det_qe = n1 * (a3 - a2) + n2 * (a1 - a3) + n3 * (a2 - a1)
                assert e == det_e and s * e == det_se and q * e == det_qe
                if e == 0:
                    e_zero_all += 1

                # General Hensel congruence mod a2^2 and mod a3^2 (even for non-coprime a_i!):
                # Check: a1*a2*(m1*q + s) + q*(q*t12 - a1 + a2) == a1*a2*(m2*q + s) == 0 mod (a1*a2^2 / gcd(a1,a2)?)
                # Specifically, a2 | (m2*q + s), so a1*a2*(m2*q + s) is ALWAYS divisible by a1 * a2^2!
                # Wait: check a2^2 AND check a1*a2^2? No, a1 | a1, a2 | a2, a2 | (m2*q+s) => ALWAYS divisible by a1*a2^2!
                lhs2 = t12 * q * q + (a1 * a2 * m1 - a1 + a2) * q + a1 * a2 * s
                lhs3 = t13 * q * q + (a1 * a3 * m1 - a1 + a3) * q + a1 * a3 * s
                assert lhs2 % (a1 * a2 * a2) == 0
                assert lhs3 % (a1 * a3 * a3) == 0
                hensel_low_gcd_ok += 1

                # Check pairwise coprime specific identities:
                if gcd(a1, a2) == 1 and gcd(a1, a3) == 1 and gcd(a2, a3) == 1:
                    coprime_triples += 1
                    if e == 0:
                        e_zero_coprime += 1
                    key = (a1, a2, a3)
                    fiber_counts_by_triple[key] = fiber_counts_by_triple.get(key, 0) + 1
                    # Check exact reciprocity for q0 / (a1*a2*a3) mod 1:
                    A123 = a1 * a2 * a3
                    q0 = q % A123
                    assert gcd(a3 * t12, a1) == 1
                    assert gcd(a3 * t12, a2) == 1
                    assert gcd(a2 * t13, a3) == 1
                    rhs = (
                        -F(pow(a3 * t12, -1, a1), a1)
                        + F(pow(a3 * t12, -1, a2), a2)
                        + F(pow(a2 * t13, -1, a3), a3)
                    )
                    diff = F(q0, A123) - rhs
                    assert diff.denominator == 1, f"Reciprocity failed: {diff}"
                    crt_recip_ok += 1

    print(f"Synthetic box (b<c<=125): total triples={all_triples}, coprime={coprime_triples}")
    print(f"  e==0: all={e_zero_all}, coprime={e_zero_coprime}")
    print(f"  Exact mod a1*a2^2 & a1*a3^2 Hensel identity verified: {hensel_low_gcd_ok}/{all_triples}")
    print(f"  Exact CRT reciprocity for q0/(a1*a2*a3) verified:     {crt_recip_ok}/{coprime_triples}")
    mult_dist = {}
    for k, v in fiber_counts_by_triple.items():
        mult_dist[v] = mult_dist.get(v, 0) + 1
    print(f"  Distribution of #fibers (b,c) per fixed coprime (a1,a2,a3): {sorted(mult_dist.items())}")
    top = sorted(fiber_counts_by_triple.items(), key=lambda kv: -kv[1])[:5]
    print(f"  Top coprime (a1,a2,a3) fiber multiplicities: {top}")

def check_csv_triples():
    path = str(__import__("pathlib").Path(__file__).resolve().parents[3] / "empirical" / "c3_1e14.csv")
    fibers = {}
    with open(path, "r") as f:
        for row in csv.DictReader(f):
            a, b, c = int(row["a"]), int(row["b"]), int(row["c"])
            m, k, h = int(row["m"]), int(row["k"]), int(row["h"])
            if m < b * c: # M < Q regime
                fibers.setdefault((b, c), []).append((a, m, k, h))
    triples_lt_q = 0
    coprime_lt_q = 0
    for (b, c), lst in fibers.items():
        # deduplicate by a (since m < q implies at most one m per a)
        by_a = {t[0]: t for t in lst}
        vals = list(by_a.values())
        for t1, t2, t3 in combinations(vals, 3):
            triples_lt_q += 1
            a1, m1, k1, h1 = t1
            a2, m2, k2, h2 = t2
            a3, m3, k3, h3 = t3
            q, s = b*c, b+c
            t12 = h1*(a2*m2+1) - h2*(a1*m1+1)
            lhs2 = t12*q*q + (a1*a2*m1 - a1 + a2)*q + a1*a2*s
            assert lhs2 % (a1*a2*a2) == 0
            if gcd(a1,a2)==1 and gcd(a1,a3)==1 and gcd(a2,a3)==1:
                coprime_lt_q += 1
    print(f"\nc3_1e14.csv (with m < bc): fibers={len(fibers)}, triples={triples_lt_q}, coprime={coprime_lt_q}")

def solve_nxn(A, b):
    n = len(b)
    M = [[F(A[i][j]) for j in range(n)] + [F(b[i])] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        div = M[col][col]
        M[col] = [x / div for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][c] - fac * M[col][c] for c in range(n + 1)]
    return tuple(M[i][n] for i in range(n))

def check_a3_vs_target():
    # Check A^3 vs L_tgt = X/Q^2 on Codex 26 surviving polytope
    base = [
        ("x>=0",     (-1, 0, 0, 0, 0), F(0)),
        ("x<=y",     (1, -1, 0, 0, 0), F(0)),
        ("y<=z",     (0, 1, -1, 0, 0), F(0)),
        ("w>=0",     (0, 0, 0, -1, 0), F(0)),
        ("g>=0",     (0, 0, 0, 0, -1), F(0)),
        ("V0<=1",    (1, 1, 1, 3, 0),  F(1)),
        ("M<=Q",     (0, -1, -1, 1, 0), F(0)),
        ("B1>=1/3",  (0, -1, 0, -1, 0), F(-1, 3)),
        ("B2>=1/3",  (-1, 1, 0, -2, 0), F(-1, 3)),
        ("R>=1/3",   (F(-1,6), F(1,2), F(-2,3), F(-3,2), 0), F(-1, 3)),
        ("g<=g2",    (-1, F(-1,2), F(-1,2), F(-1,2), 1), F(-1, 3)),
    ]
    branches = [
        ("U", ("g<=u_g", (-2, 0, 0, F(-2,3), 1), F(-1, 3))),
        ("V", ("g<=v_g", (F(-3,2), F(-1,2), F(-1,2), -1, 1), F(-1, 2))),
    ]
    verts = set()
    for _, ex in branches:
        ineqs = base + [ex]
        for comb in combinations(range(len(ineqs)), 5):
            sol = solve_nxn([ineqs[i][1] for i in comb], [ineqs[i][2] for i in comb])
            if sol is not None and all(sum(r[j]*sol[j] for j in range(5)) <= rhs for _, r, rhs in ineqs):
                verts.add(sol)
    print("\n=== Extrema of A^3 - L_tgt, A^3/C, A^3/M, and saving needed on surviving polytope ===")
    for name, fn in [
        ("A^3 - L_tgt = 3x + 2y + 2z - 1", lambda x,y,z,w,g: 3*x + 2*y + 2*z - 1),
        ("A^3 M^3/Q^2 - L_tgt = 3x+3w-1",  lambda x,y,z,w,g: 3*x + 3*w - 1),
        ("M^3/Q^2 = 3w - 2y - 2z",         lambda x,y,z,w,g: 3*w - 2*y - 2*z),
        ("A2T2 - L_tgt (max saving need)", lambda x,y,z,w,g: 6*x + 2*w - 1),
        ("QT2/A - L_tgt",                  lambda x,y,z,w,g: 3*x + y + z + 2*w - 1),
        ("3x + 2y + 2z - 1 (on g>0)",      lambda x,y,z,w,g: 3*x + 2*y + 2*z - 1),
    ]:
        sub = [v for v in verts if (v[4] > 0 if "g>0" in name else True)]
        vals = [(fn(*v), v) for v in sub]
        mn, vmn = min(vals)
        mx, vmx = max(vals)
        print(f"  {name:34s}: min={str(mn):8s} at {vmn[:4]} | max={str(mx):8s} at {vmx[:4]}")

if __name__ == "__main__":
    check_identities_on_triples()
    check_csv_triples()
    check_a3_vs_target()
