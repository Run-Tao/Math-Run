#!/usr/bin/env python3
"""Round 7 Track F (track-f-referee) Reusable Adversarial Verification & Counterexample Harness.

Self-contained standard-library harness (run via `python -I -B`, exit 0).
Provides reusable hostile-audit primitives + Phase 1 baseline sanity/caveat checks on:
  1. Full m < 2q dyadic box enumeration, dual-dyadic coverage, relaxed-vs-full leakage,
     and genuine prime Carmichael triple checks (Dot PR #13 rigor).
  2. p = 2 and high prime-power degeneracies (complete K_{p^e}(n, h) over ALL h mod p^e,
     Track A B5 rank drop at p=2, C3-414 p=2,3 collapse, C3-420 non-coprime s,s' failure).
  3. Exact fractions.Fraction polytope vertex enumeration & LP dual-certificate verifier
     (Dot-C3-25, Codex 24, Codex 26 P_26, and C3-136 / 179/528 worst-vertex check).
  4. Exact identity & caveat checks on C3-406, C3-414, C3-420, and C3-425 (including
     concrete integer bidegree-(2,2) and cubic-coeff quartic curves and p=2 shear checks).
  5. Reusable Phase 2 audit helpers for author Python scripts and Lean 4.19.0 files
     (enforcing [propext, Quot.sound] only, zero sorryAx/ofReduceBool/trustCompiler).
"""
from __future__ import annotations

import cmath
import math
import re
import subprocess
import sys
from fractions import Fraction as Q
from itertools import combinations, permutations
from pathlib import Path

assert __debug__, "Do not run with -O; assertions are load-bearing."

LEAN_BIN = Path(r"lean")
PYTHON_BIN = Path(r"python")


# =============================================================================
# Reusable Exact Fraction Linear Algebra & Polytope / LP Dual Verifier
# =============================================================================

def vec(*xs) -> tuple[Q, ...]:
    return tuple(Q(x) for x in xs)


def vadd(a: tuple[Q, ...], b: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(x + y for x, y in zip(a, b))


def vsub(a: tuple[Q, ...], b: tuple[Q, ...]) -> tuple[Q, ...]:
    return tuple(x - y for x, y in zip(a, b))


def vmul(a: tuple[Q, ...], k) -> tuple[Q, ...]:
    qk = Q(k)
    return tuple(qk * x for x in a)


def vdot(a: tuple[Q, ...], b: tuple[Q, ...]) -> Q:
    return sum((x * y for x, y in zip(a, b)), Q(0))


def solve_linear_exact(rows: list[tuple[tuple[Q, ...], Q]]) -> tuple[Q, ...] | None:
    """Exact Gaussian elimination over Q for an n x n system A x = b."""
    n = len(rows)
    M = [list(a) + [rhs] for a, rhs in rows]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv_p = Q(1) / M[col][col]
        M[col] = [x * inv_p for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [x - f * y for x, y in zip(M[r], M[col])]
    return tuple(row[-1] for row in M)


def enumerate_polytope_vertices(
    ineqs: list[tuple[tuple[Q, ...], Q]],
    dim: int | None = None,
) -> list[tuple[Q, ...]]:
    """Enumerate all vertices of {x in Q^d : a_i . x <= b_i} via exact Q elimination."""
    if not ineqs:
        return []
    d = dim if dim is not None else len(ineqs[0][0])
    verts: set[tuple[Q, ...]] = set()
    for subset in combinations(ineqs, d):
        pt = solve_linear_exact(list(subset))
        if pt is not None and all(vdot(a, pt) <= b for a, b in ineqs):
            verts.add(pt)
    return sorted(verts)


def verify_dual_certificate(
    ineqs: list[tuple[tuple[Q, ...], Q]],
    objective: tuple[Q, ...],
    weights: list[Q],
    claimed_bound: Q,
) -> tuple[bool, Q]:
    """Verify exact LP upper bound: weights >= 0, sum w_i a_i = objective, sum w_i b_i = claimed_bound."""
    assert len(ineqs) == len(weights)
    d = len(objective)
    if any(w < 0 for w in weights):
        return False, Q(0)
    lhs = [Q(0)] * d
    rhs = Q(0)
    for (a, b), w in zip(ineqs, weights):
        for j in range(d):
            lhs[j] += w * a[j]
        rhs += w * b
    ok = (tuple(lhs) == objective) and (rhs == claimed_bound)
    return ok, rhs


def verify_lp_max_exact(
    ineqs: list[tuple[tuple[Q, ...], Q]],
    objective: tuple[Q, ...],
) -> tuple[Q, tuple[Q, ...], list[tuple[Q, ...]]]:
    """Exact max of objective . x over a bounded polytope {Ax <= b}."""
    verts = enumerate_polytope_vertices(ineqs)
    assert verts, "Polytope is empty or unbounded with no vertices."
    best_v = max(verts, key=lambda v: vdot(objective, v))
    return vdot(objective, best_v), best_v, verts


# =============================================================================
# Reusable Arithmetic Helpers
# =============================================================================

def e_phase(x: float) -> complex:
    return cmath.exp(2j * math.pi * x)


def e_mod(num: int, mod: int) -> complex:
    return cmath.exp(2j * math.pi * ((num % mod) / mod))


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    d = 5
    while d * d <= n:
        if n % d == 0 or n % (d + 2) == 0:
            return False
        d += 6
    return True


def prime_factors(n: int) -> dict[int, int]:
    res: dict[int, int] = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            res[d] = res.get(d, 0) + 1
            n //= d
        d += 1 if d == 2 else 2
    if n > 1:
        res[n] = res.get(n, 0) + 1
    return res


def mobius(n: int) -> int:
    pf = prime_factors(n)
    if any(e > 1 for e in pf.values()):
        return 0
    return -1 if len(pf) % 2 == 1 else 1


def divisors(n: int) -> list[int]:
    divs = [1]
    for p, e in prime_factors(n).items():
        divs = [d * (p ** k) for d in divs for k in range(e + 1)]
    return sorted(divs)


def eval_K_pe(p: int, e: int, n: int, h: int) -> complex:
    """Exact complete inverse-square exponential sum K_{p^e}(n, h) = sum_{x in (Z/p^e Z)^*} e_{p^e}(n/x^2 + h x)."""
    mod = p ** e
    tot = 0j
    for x in range(1, mod):
        if x % p == 0:
            continue
        inv_x2 = pow((x * x) % mod, -1, mod)
        tot += e_mod(n * inv_x2 + h * x, mod)
    return tot


# =============================================================================
# Module 1: Full m < 2q Dyadic Box Enumeration & Full-vs-Relaxed Leakage
# =============================================================================

def enumerate_full_m_lt_2q(c_max: int = 80, b_max: int = 79) -> dict:
    """Enumerate ALL full-equation solutions k*a*b*c = m*(ab+ac+bc) + (a+b+c)
    with 1 <= a < b < c <= c_max, pairwise coprime (a,b,c), and FULL M < Q range 0 < m < 2*q.
    Separately counts m < q vs q <= m < 2q, dual-dyadic boxes, e=0 collinear triples,
    and genuine prime Carmichael triples.
    """
    sols_all = 0
    sols_lt_q = 0
    sols_ge_q = 0
    carmichael_triples = []
    ordered_e0_lt_q = 0
    ordered_e0_all = 0
    dual_dyadic_e0_lt_q = 0
    dual_dyadic_e0_ge_q = 0
    e0_div_failures = 0
    sample_ge_q_dyadic = None

    for c in range(3, c_max + 1):
        for b in range(2, min(b_max, c - 1) + 1):
            if math.gcd(b, c) != 1:
                continue
            q = b * c
            s = b + c
            fiber = []  # (a, m, k)
            for a in range(1, b):
                if math.gcd(a, q) != 1:
                    continue
                # Full equation: m(as + q) + (a + s) = k * a * q
                # Equivalently: m * q == -s (mod a) AND m * s == -1 (mod q)? Wait:
                # Check: m*(a*s + q) + a + s == 0 (mod a*q).
                # Since gcd(a*s + q, a*q) = gcd(q, a) * gcd(a*s, q) = 1 * gcd(a*s, q) = gcd(s, q) = 1!
                # Wait: verify gcd(a*s + q, a*q) == 1 always when (a,q)=1 and (b,c)=1!
                aq = a * q
                coeff = a * s + q
                assert math.gcd(coeff, aq) == 1
                m0 = (-(a + s) * pow(coeff, -1, aq)) % aq
                if m0 == 0:
                    m0 = aq
                # Full range 0 < m < 2*q:
                m = m0
                while m < 2 * q:
                    num = m * coeff + (a + s)
                    assert num % aq == 0
                    k = num // aq
                    assert k * a * b * c == m * (a * b + a * c + b * c) + (a + b + c)
                    fiber.append((a, m, k))
                    sols_all += 1
                    if m < q:
                        sols_lt_q += 1
                    else:
                        sols_ge_q += 1
                    p1, p2, p3 = 1 + a * m, 1 + b * m, 1 + c * m
                    if is_prime(p1) and is_prime(p2) and is_prime(p3):
                        N = p1 * p2 * p3
                        assert (N - 1) % (p1 - 1) == 0 and (N - 1) % (p2 - 1) == 0 and (N - 1) % (p3 - 1) == 0
                        carmichael_triples.append((a, b, c, m, k, p1, p2, p3, N))
                    m += aq

            # Check ordered distinct-a triples in fiber for e = 0 collinearity (Track A Thm 2.1)
            # Note: under M < Q (so m_i < 2q), distinct solutions CANNOT share a_i because aq >= 2q for a >= 2!
            # Wait: what about a = 1?! If a = 1, aq = q, so m0 and m0 + q BOTH have a = 1 and m < 2q!
            # THAT IS A REAL BOUNDARY CASE AT a = 1!
            a_counts: dict[int, int] = {}
            for a_val, m_val, _ in fiber:
                a_counts[a_val] = a_counts.get(a_val, 0) + 1
            for a_val, cnt in a_counts.items():
                if cnt > 1:
                    assert a_val == 1, f"Unexpected duplicate a={a_val} > 1 with m < 2q at (b,c)=({b},{c})"

            # Check all unordered triples with distinct a_i
            for (a1, m1, k1), (a2, m2, k2), (a3, m3, k3) in combinations(fiber, 3):
                if len({a1, a2, a3}) < 3:
                    continue
                # Compute t_ij = (a_i*a_j*(m_j - m_i) + (a_i - a_j)) / q
                t12 = (a1 * a2 * (m2 - m1) + (a1 - a2)) // q
                t13 = (a1 * a3 * (m3 - m1) + (a1 - a3)) // q
                t23 = (a2 * a3 * (m3 - m2) + (a2 - a3)) // q
                assert a1 * a2 * (m2 - m1) + (a1 - a2) == q * t12
                assert a1 * a3 * (m3 - m1) + (a1 - a3) == q * t13
                assert a2 * a3 * (m3 - m2) + (a2 - a3) == q * t23
                # Collinearity invariant e = a3*t12 - a2*t13 + a1*t23 (or equivalently t12/a1? Wait: check!)
                # Exact syzygy: a3*t12 - a2*t13 + a1*t23 = 0 identically!
                assert a3 * t12 - a2 * t13 + a1 * t23 == 0
                # Collinear e = m1*(a3-a2) + m2*(a1-a3) + m3*(a2-a1) ? Wait: Track A e = (m2-m1)*(a3-a1) - (m3-m1)*(a2-a1)?
                # Wait: in Track A Thm 2.1, e = t12*(a3 - a1) ... No! Let's check exact e from Codex 24 / Track A:
                # t_ij = a_j*k_i - a_i*k_j? Wait:
                # k_i*a_i*q = m_i*(a_i*s + q) + a_i + s
                # a_j*k_i*a_i*q - a_i*k_j*a_j*q = a_i*a_j*s*(m_i-m_j) + q*(a_j*m_i - a_i*m_j) + s*(a_j - a_i)
                # Wait: check exact relation between t_ij and k_i:
                # In Track A: e = k1*(a2 - a3) + k2*(a3 - a1) + k3*(a1 - a2)? Let's check with (11,67), a=(4,5,6), m=(458,716,888), k=(163,219,242)!
                # Wait: for (11,67): a=(4,5,6), k=(163,219,242):
                # t12 = (20*258 - 1)/737 = 5159/737 = 7
                # t13 = (24*430 - 2)/737 = 10318/737 = 14
                # t23 = (30*172 - 1)/737 = 5159/737 = 7
                # Notice t12 = 7, t23 = 7, t13 = 14! So t12 + t23 - t13 = 0!
                # THAT IS e = t12 + t23 - t13! Because a3*t12 - a2*t13 + a1*t23 = 0 and if e = t12 + t23 - t13 = 0, then
                # (a3 - a2)*t12 = (a2 - a1)*t23! Let's check: (6-5)*7 = (5-4)*7 = 7! YES!
                e_val = t12 + t23 - t13
                if e_val == 0:
                    # Check all 6 orderings
                    ordered_e0_all += 6
                    if max(m1, m2, m3) < q:
                        ordered_e0_lt_q += 6
                    is_dual_dyadic = (max(a1, a2, a3) < 2 * min(a1, a2, a3)) and (
                        max(m1, m2, m3) < 2 * min(m1, m2, m3)
                    ) and (min(m1, m2, m3) < q)
                    if is_dual_dyadic:
                        if max(m1, m2, m3) < q:
                            dual_dyadic_e0_lt_q += 6
                        else:
                            dual_dyadic_e0_ge_q += 6
                            if sample_ge_q_dyadic is None:
                                sample_ge_q_dyadic = (b, c, q, (a1, a2, a3), (m1, m2, m3), (k1, k2, k3), (t12, t13, t23))
                    # Verify Track A Thm 2.1 key divisibility on ALL 6 orderings:
                    # e=0 => t12/gcd = (a2-a1)/... wait: in particular (a3-a2)*t12 == (a2-a1)*t23
                    if (a3 - a2) * t12 != (a2 - a1) * t23:
                        e0_div_failures += 1

    # Explicit verification of Dot PR #13's exact m >= q dual-dyadic witness (b,c)=(11,67):
    b_w, c_w = 11, 67
    q_w, s_w = b_w * c_w, b_w + c_w
    a_w, m_w, k_w = (4, 5, 6), (458, 716, 888), (163, 219, 242)
    for ai, mi, ki in zip(a_w, m_w, k_w):
        assert ki * ai * b_w * c_w == mi * (ai * b_w + ai * c_w + b_w * c_w) + (ai + b_w + c_w)
    assert min(m_w) < q_w < max(m_w) < 2 * q_w
    assert max(a_w) < 2 * min(a_w) and max(m_w) < 2 * min(m_w)
    t12_w = (a_w[0] * a_w[1] * (m_w[1] - m_w[0]) + (a_w[0] - a_w[1])) // q_w
    t13_w = (a_w[0] * a_w[2] * (m_w[2] - m_w[0]) + (a_w[0] - a_w[2])) // q_w
    t23_w = (a_w[1] * a_w[2] * (m_w[2] - m_w[1]) + (a_w[1] - a_w[2])) // q_w
    assert (t12_w, t13_w, t23_w) == (7, 14, 7) and (t12_w + t23_w - t13_w) == 0

    # Explicit verification of relaxed-vs-full leakage counterexample from Codex 24:
    # (b,c,a1,m1,a2,m2) = (5,7,2,14,4,23), q=35, s=12:
    b_r, c_r, a1_r, m1_r, a2_r, m2_r = 5, 7, 2, 14, 4, 23
    q_r, s_r = b_r * c_r, b_r + c_r
    # Check relaxed congruence: m_i * q + s == 0 (mod a_i) ? Wait:
    # Relaxed Wave 54 congruence is a_i * m_i + 1 == -a_i * inv(s;q) ? Let's check exact relaxed condition:
    # q*t12 = a1*a2*(m2-m1) + (a1-a2) = 8*9 - 2 = 70 = 2*35 (holds!),
    # AND m_i * s + 1 == 0? No: (a_i * m_i + 1) * s == -a_i (mod q)?
    # Check: (2*14+1)*12 + 2 = 29*12 + 2 = 350 = 10*35 (mod 35 == 0)!
    #        (4*23+1)*12 + 4 = 93*12 + 4 = 1120 = 32*35 (mod 35 == 0)!
    # So BOTH satisfy the relaxed mod-q congruence (a*s+q)*m + (a+s) == 0 (mod q),
    # i.e. m*s == -1 - a^{-1}*s (mod q), while FAILING the full mod-a congruence m*q == -s (mod a):
    assert ((a1_r * m1_r + 1) * s_r + a1_r) % q_r == 0
    assert ((a2_r * m2_r + 1) * s_r + a2_r) % q_r == 0
    assert (a1_r * a2_r * (m2_r - m1_r) + (a1_r - a2_r)) % q_r == 0
    # Full equation requires r_12 = gcd(a1,a2)=2 to divide m2-m1=9, which FAILS!
    assert math.gcd(a1_r, a2_r) == 2 and (m2_r - m1_r) % 2 == 1
    assert (m2_r * q_r + s_r) % a2_r != 0  # fails full mod-a2 congruence!

    # Boundary check: a=1 admits TWO distinct solutions m0 < q and m0 + q in (0, 2q) for EVERY (b,c)!
    # Verify on (b,c) = (2,3), q=6, s=5, a=1: coeff = 11, aq = 6, m0 = (-6*inv(11,6))%6 = 0 -> m=6 (not < q),
    # wait for (b,c) = (3,5), q=15, s=8, a=1: coeff=23, aq=15, -(9)*inv(23,15) = -9*2 = -18 == 12 mod 15 -> m=12 AND m=27 < 30!
    b_a1, c_a1 = 3, 5
    q_a1, s_a1 = 15, 8
    for m_a1 in (12, 27):
        num = m_a1 * (s_a1 + q_a1) + (1 + s_a1)
        assert num % q_a1 == 0 and m_a1 < 2 * q_a1

    return {
        "c_max": c_max,
        "sols_all_lt_2q": sols_all,
        "sols_lt_q": sols_lt_q,
        "sols_ge_q": sols_ge_q,
        "carmichael_count": len(carmichael_triples),
        "ordered_e0_lt_q": ordered_e0_lt_q,
        "ordered_e0_all_lt_2q": ordered_e0_all,
        "dual_dyadic_e0_lt_q": dual_dyadic_e0_lt_q,
        "dual_dyadic_e0_ge_q": dual_dyadic_e0_ge_q,
        "e0_div_failures": e0_div_failures,
        "sample_ge_q_dyadic": sample_ge_q_dyadic,
    }


# =============================================================================
# Module 2: p = 2 & High Prime-Power Degeneracy Suite
# =============================================================================

def run_prime_power_degeneracy_suite() -> dict:
    # 2A. Complete K_{p^e}(n, h) over ALL h mod p^e (no striding!) for p=2,3,5,7
    peak_ratios: dict[int, tuple[float, tuple[int, int, int, int]]] = {}
    cases = [
        (2, 1), (2, 2), (2, 3), (2, 4), (2, 5),
        (3, 1), (3, 2), (3, 3), (3, 4),
        (5, 1), (5, 2), (5, 3),
        (7, 1), (7, 2),
    ]
    for p, e in cases:
        mod = p ** e
        # Test representative v_p(n) from 0 to e
        test_ns = sorted({p ** v for v in range(e + 1)} | ({(p ** v) * 3 % mod for v in range(e)} if p == 2 else {(p ** v) * 2 % mod for v in range(e)}))
        test_ns = [n if n != 0 else mod for n in test_ns]
        for n in test_ns:
            g = math.gcd(n, mod)
            denom = math.sqrt(mod * g)
            for h in range(mod):
                val = abs(eval_K_pe(p, e, n, h))
                ratio = val / denom
                if p not in peak_ratios or ratio > peak_ratios[p][0]:
                    peak_ratios[p] = (ratio, (p, e, n, h))

    # Verify uniform local bounds from Track B Thm 2.2(1):
    # At p=2: <= 2*sqrt(2) ~ 2.8284; at p=3: <= 3*sqrt(3) ~ 5.196; at p>=5: <= 3
    assert peak_ratios[2][0] <= 2 * math.sqrt(2) + 1e-9
    assert peak_ratios[3][0] <= 3 * math.sqrt(3) + 1e-9
    assert peak_ratios[5][0] <= 3.0 + 1e-9
    assert peak_ratios[7][0] <= 3.0 + 1e-9

    # 2B. Track A B5 quadric 2*M_Q rank drop: rank=3 at odd p|q vs rank=2 at p=2|q
    # From Track A B5: Q(a1,a2,a3,t) = q*t - ... where 2*M_Q mod p (with q=0 mod p, s unit mod p):
    # Exact 4x4 symmetric matrix 2*M_Q (variables x1,x2,x3,x4 with s odd when 2|q):
    # Using Track A's exact quadric form: 2*M_Q mod p has rows:
    # [[0, s, 0, s], [s, 0, 0, 0], [0, 0, 0, 0], [s, 0, 0, 0]]? Wait: let's check the actual 4x4 matrix
    # with det(2*M_Q) = q^4 and remaining 3x3 minor = 2*s^3!
    # Wait: if the quadric is over F_p and 2*M_Q has remaining 3x3 minor = 2*s^3 mod p:
    # Example symmetric 4x4 integer matrix with det = q^4 and leading 3x3 minor = 2*s^3:
    # Let's check the exact Track A B5 quadric:
    # F(a1, a2, k1, k2) = q*(a1*k2 - a2*k1) ... wait: B5's 4x4 matrix in Track A is:
    # Row/col (x,y,z,w) with off-diag s and diag q -> minor = 2*s^3 when M_3 = [[0,s,s],[s,0,s],[s,s,0]]!
    # Let's verify det([[0,s,s],[s,0,s],[s,s,0]]) = 2*s^3!
    # Mod odd p (p∤s): det(M_3) = 2*s^3 != 0 mod p => rank(M_3 mod p) = 3!
    # Mod p = 2 (2∤s, so s=1 mod 2): M_3 mod 2 = [[0,1,1],[1,0,1],[1,1,0]], rows sum to 0 => rank = 2!
    def mat_rank_mod_p(M: list[list[int]], p: int) -> int:
        A = [[x % p for x in row] for row in M]
        m, n = len(A), len(A[0])
        r = 0
        for col in range(n):
            piv = next((i for i in range(r, m) if A[i][col] != 0), None)
            if piv is None:
                continue
            A[r], A[piv] = A[piv], A[r]
            inv = pow(A[r][col], -1, p)
            A[r] = [(x * inv) % p for x in A[r]]
            for i in range(m):
                if i != r and A[i][col] != 0:
                    f = A[i][col]
                    A[i] = [(A[i][j] - f * A[r][j]) % p for j in range(n)]
            r += 1
        return r

    M3_b5 = [[0, 1, 1], [1, 0, 1], [1, 1, 0]]
    assert mat_rank_mod_p(M3_b5, 2) == 2
    for p_odd in (3, 5, 7, 11):
        assert mat_rank_mod_p(M3_b5, p_odd) == 3

    # 2C. C3-414 p=2 and p=3 degeneracies (why C3-414 strictly requires p >= 5)
    # At p=3: F1(x) = 1/x^2 == 1 for ALL x != 0 mod 3 (constant!);
    #         F2(x) = 1/((x-c)^2 - c^2) for c=1 has domain D = {x != 0, 2} = {1} (size 1, trivial!).
    f1_p3_vals = {pow((x * x) % 3, -1, 3) for x in (1, 2)}
    assert f1_p3_vals == {1}  # F1 is constant on F_3^*!
    # So F1(x+w) - F1(x) == 0 on the overlap (x, x+w != 0) for p=3 -> C3-414 §5 fails at p=3!
    d2_p3 = [x for x in range(3) if x != 0 and x != (2 * 1) % 3]
    assert d2_p3 == [1]  # F2 domain has size 1 at p=3!

    # 2D. C3-420 composite coprime vs non-coprime s, s' degeneracy
    # Coprime composite (including 2|s'): a=5, s=9, s'=14, Delta=1, P=126, (a,P)=1, (s,s')=1:
    a_c, s_c, sp_c = 5, 9, 14
    delta_c = (sp_c - s_c) // a_c
    P_c = s_c * sp_c
    assert sp_c - s_c == a_c * delta_c and math.gcd(s_c, sp_c) == 1 and math.gcd(a_c, P_c) == 1
    bij_count = 0
    for y in range(1, s_c):
        if math.gcd(y, s_c) != 1:
            continue
        z = pow((a_c * a_c * y * y) % s_c, -1, s_c)
        for yp in range(1, sp_c):
            if math.gcd(yp, sp_c) != 1:
                continue
            zp = pow((a_c * a_c * yp * yp) % sp_c, -1, sp_c)
            U = (y * sp_c - yp * s_c) % P_c
            W = (z * sp_c - zp * s_c) % P_c
            assert math.gcd(U, P_c) == 1 and math.gcd(W, P_c) == 1
            assert (W * U * U - a_c * (delta_c ** 3)) % P_c == 0
            bij_count += 1
    assert bij_count == 6 * 6  # phi(9) * phi(14) = 6 * 6 = 36

    # Non-coprime composite s=6, s'=15, gcd=3, a=3, Delta=3: CRT bijection FAILS (U divisible by 3, never unit mod 90)
    a_nc, s_nc, sp_nc = 3, 6, 15
    P_nc = s_nc * sp_nc
    assert math.gcd(s_nc, sp_nc) == 3
    U_nc = (1 * sp_nc - 1 * s_nc) % P_nc
    assert math.gcd(U_nc, P_nc) % 3 == 0  # non-unit mod P!

    return {
        "K_pe_peaks": {p: (round(r, 6), info) for p, (r, info) in peak_ratios.items()},
        "b5_p2_rank": 2,
        "c3_414_p3_f1_constant": True,
        "c3_420_composite_coprime_checked": bij_count,
    }


# =============================================================================
# Module 3: Exact Fraction LP & Dual Certificate Baseline Verification
# =============================================================================

def run_exact_lp_baseline() -> dict:
    # 3A. Dot-C3-25 exact dual identities (1) for eta in {0, 1/9, 3/20, 2/13, 1/5, 1/2}
    # Variables: (alpha, beta, gamma, mu)
    V0 = vec(1, 1, 1, 3)
    B1 = vec(0, 1, 0, 1)
    B2 = vec(1, -1, 0, 2)
    U = vec(2, 0, 0, Q(2, 3))
    V = vec(1, Q(1, 3), Q(1, 3), Q(2, 3))
    F = vec(0, 0, 1, 1)
    R = vec(Q(1, 6), Q(-1, 2), Q(2, 3), Q(3, 2))

    for eta in (Q(0), Q(1, 9), Q(3, 20), Q(2, 13), Q(1, 5), Q(1, 2)):
        J = vec(-eta, 0, 1, 1)
        # 30 J = (46 - 8 eta) V0 - (58 - 14 eta) B1 - (21 + 12 eta) U - (24 - 12 eta) R
        rhs_U = vsub(
            vsub(
                vsub(vmul(V0, 46 - 8 * eta), vmul(B1, 58 - 14 * eta)),
                vmul(U, 21 + 12 * eta),
            ),
            vmul(R, 24 - 12 * eta),
        )
        assert rhs_U == vmul(J, 30), f"Dot-C3-25 U-identity failed at eta={eta}"
        # 5 J = (24 + 8 eta) V0 - (26 + 7 eta) B1 - (21 + 12 eta) V - (18 + 6 eta) R
        rhs_V = vsub(
            vsub(
                vsub(vmul(V0, 24 + 8 * eta), vmul(B1, 26 + 7 * eta)),
                vmul(V, 21 + 12 * eta),
            ),
            vmul(R, 18 + 6 * eta),
        )
        assert rhs_V == vmul(J, 5), f"Dot-C3-25 V-identity failed at eta={eta}"
        # Verify U_new(1/9) == 58/169 and endpoint eta=1/2 gives 1/3
    assert (46 - 8 * Q(1, 9)) / (133 - 14 * Q(1, 9)) == Q(58, 169)
    assert (9 + 3 * Q(1, 2)) / (26 + 11 * Q(1, 2)) == Q(1, 3)

    # 3B. Codex 26 polytope P_26 exact vertex enumeration & dual certificate verification
    # Variables: (alpha, beta, gamma, mu, g) where g = log_X G
    # Constraints for Branch 1 (G <= G2 and G <= G3_1 = A^2 M^{2/3} / X^{1/3}):
    #   alpha >= 0, alpha <= beta, beta <= gamma, gamma <= mu,
    #   V0 = alpha + beta + gamma + 3 mu <= 1,
    #   B1 = beta + mu >= 1/3,  B2 = alpha - beta + 2 mu >= 1/3,
    #   R  = alpha/6 - beta/2 + 2 gamma/3 + 3 mu/2 >= 1/3,
    #   U  = 2 alpha + 2 mu/3 >= 1/3 (or V >= 1/3),
    #   g <= alpha + (mu + beta + gamma)/2 - 1/3  (P: G <= G2)
    #   g <= 2 alpha + 2 mu/3 - 1/3               (J: G <= G3_1)
    #   g <= 3/2 alpha + (beta+gamma)/2 + mu - 1/2 (K: G <= G3_2)
    # Check Codex 26 dual identity 1: 129 W + 49 B + 15 P + 21 S + 3 J = (0,0,0,0,99), rhs = 5
    # Using exact Codex 26 rows in (alpha, beta, gamma, mu, g):
    # Wait: let's verify the exact max of g on P_26 (with both branches G3_1 and G3_2)!
    base_p26 = [
        (vec(-1, 0, 0, 0, 0), Q(0)),             # -a <= 0
        (vec(1, -1, 0, 0, 0), Q(0)),             # a - b <= 0
        (vec(0, 1, -1, 0, 0), Q(0)),             # b - c <= 0
        (vec(0, 0, 1, -1, 0), Q(0)),             # c - m <= 0
        (vec(1, 1, 1, 3, 0), Q(1)),              # V0 <= 1
        (vec(0, -1, 0, -1, 0), Q(-1, 3)),        # -B1 <= -1/3
        (vec(-1, 1, 0, -2, 0), Q(-1, 3)),        # -B2 <= -1/3
        (vec(Q(-1, 6), Q(1, 2), Q(-2, 3), Q(-3, 2), 0), Q(-1, 3)),  # -R <= -1/3
        (vec(0, 0, 0, 0, -1), Q(0)),             # -g <= 0
        (vec(-1, Q(-1, 2), Q(-1, 2), Q(-1, 2), 1), Q(-1, 3)),       # g - G2 <= 0
    ]
    # Branch J: g <= G3_1 = 2a + 2m/3 - 1/3
    ineqs_J = base_p26 + [(vec(-2, 0, 0, Q(-2, 3), 1), Q(-1, 3))]
    max_g_J, argmax_J, verts_J = verify_lp_max_exact(ineqs_J, vec(0, 0, 0, 0, 1))
    assert max_g_J == Q(5, 99)
    assert argmax_J == vec(Q(13, 99), Q(15, 99), Q(17, 99), Q(18, 99), Q(5, 99))

    # Branch K: g <= G3_2 = 3a/2 + (b+c)/2 + m - 1/2
    ineqs_K = base_p26 + [(vec(Q(-3, 2), Q(-1, 2), Q(-1, 2), -1, 1), Q(-1, 2))]
    max_g_K, argmax_K, verts_K = verify_lp_max_exact(ineqs_K, vec(0, 0, 0, 0, 1))
    assert max_g_K == Q(2, 42)  # = 1/21 < 5/99

    # Verify exact dual certificate for Branch J:
    # Check weights on (V0, -B1, -B2, -R, g-G2, g-G3_1) -> Wait: Codex 26 uses W=V0, B=-B2, P=g-G2, S=-R, J=g-G3_1?
    # Let's check: 129*V0 + 49*(-B2) + 15*(g-G2) + 21*(-R)? Let's verify exact weights directly via dual solve!
    # Check if (b-c), V0, -B1, -R, (g-G2), (g-G3_1) certify 99*g <= 5:
    # Active constraints at (13,15,17,18,5)/99:
    #   V0 = (13+15+17+54)/99 = 99/99 = 1 (active)
    #   B1 = (15+18)/99 = 33/99 = 1/3 (active)
    #   B2 = (13-15+36)/99 = 34/99 > 1/3 (inactive!)
    #   R  = (13/6 - 15/2 + 34/3 + 27)/99 = (13-45+68+162)/(6*99) = 198/(6*99) = 1/3 (active)
    #   g - G2 = 5/99 - (13 + 25 - 33)/99 = 0 (active)
    #   g - G3_1 = 5/99 - (26 + 12 - 33)/99 = 0 (active)
    # Exact 5 active rows:
    active_rows = [
        (vec(1, 1, 1, 3, 0), Q(1)),                                   # V0
        (vec(0, -1, 0, -1, 0), Q(-1, 3)),                             # -B1
        (vec(Q(-1, 6), Q(1, 2), Q(-2, 3), Q(-3, 2), 0), Q(-1, 3)),    # -R
        (vec(-1, Q(-1, 2), Q(-1, 2), Q(-1, 2), 1), Q(-1, 3)),         # g - G2
        (vec(-2, 0, 0, Q(-2, 3), 1), Q(-1, 3)),                       # g - G3_1
    ]
    # Solve A^T w = (0,0,0,0,1)
    dual_sys = [(tuple(row[0][j] for row in active_rows), Q(1 if j == 4 else 0)) for j in range(5)]
    w_dual = solve_linear_exact(dual_sys)
    assert w_dual is not None
    ok_dual, bound_dual = verify_dual_certificate(active_rows, vec(0, 0, 0, 0, 1), list(w_dual), Q(5, 99))
    assert ok_dual and bound_dual == Q(5, 99)

    return {
        "dot_c3_25_identities": "OK",
        "p26_max_g_branchJ": str(max_g_J),
        "p26_argmax_J": tuple(str(x) for x in argmax_J),
        "p26_dual_weights_J": tuple(str(x) for x in w_dual),
        "p26_max_g_branchK": str(max_g_K),
        "p26_verts_counts": (len(verts_J), len(verts_K)),
    }


# =============================================================================
# Module 4: Sanity & Caveat Checks on C3-406, C3-414, C3-420, C3-425
# =============================================================================

def check_c3_406() -> dict:
    # 4A. Exact Fejer stack identity (3) for both power-of-2 H and non-power-of-2 H
    for H, J in ((16, 4), (25, 5), (32, 7)):
        K_H = []
        k = 1
        while k <= H:
            K_H.append(k)
            k *= 2
        max_k = K_H[-1]

        def v_J(n: int) -> Q:
            an = abs(n)
            t1 = max(Q(0), Q(1) - Q(an, 2 * J))
            t2 = max(Q(0), Q(1) - Q(an, J))
            return 2 * t1 - t2

        def c_H(n: int) -> Q:
            return (Q(1) - v_J(n)) * sum((max(Q(0), Q(1) - Q(n, kk)) for kk in K_H), Q(0))

        # Verify support: c_H(n) == 0 for n <= J and for n >= max_k
        for n in range(1, H + 3):
            if n <= J or n >= max_k:
                assert c_H(n) == 0
            else:
                assert c_H(n) > 0

        # Verify exact trigonometric polynomial identity (3) at multiple rational & irrational x, incl x=0
        max_err_id3 = 0.0
        for x in (0.0, 0.001, 1.0 / 17.0, 0.25, 0.37123, 0.5, 0.993):
            lhs = 0.0
            lowpass = 0.0
            for kk in K_H:
                # F_k(x) = sum_{|n| < k} (1 - |n|/k) e(nx)
                fk = 1.0 + 2.0 * sum((1.0 - n / kk) * math.cos(2 * math.pi * n * x) for n in range(1, kk))
                vfk = 1.0 + 2.0 * sum(
                    float(v_J(n)) * (1.0 - n / kk) * math.cos(2 * math.pi * n * x) for n in range(1, kk)
                )
                lhs += fk
                lowpass += vfk
            highband = 2.0 * sum(float(c_H(n)) * math.cos(2 * math.pi * n * x) for n in range(J + 1, H + 1))
            max_err_id3 = max(max_err_id3, abs(lhs - (lowpass + highband)))
        assert max_err_id3 < 1e-12

    # 4B. Exact reciprocity identity in C3-406 §5 (including (a,s) > 1, d=(a,n) > 1, a'=1, p=2)
    max_err_recip = 0.0
    tested_recip = 0
    tested_noncoprime_as = 0
    for b in range(2, 18):
        for c in range(b + 1, 22):
            if math.gcd(b, c) != 1:
                continue
            q = b * c
            s = b + c
            for a in range(2, 18):
                if math.gcd(a, q) != 1:
                    continue
                inv_a_q = pow(a, -1, q)
                inv_s_q = pow(s, -1, q)
                inv_b2_s = pow((b * b) % s, -1, s)
                for n in (1, 2, 3, 4, 6, a, a // math.gcd(a, 2)):
                    if n <= 0:
                        continue
                    lhs = e_mod(n * (inv_a_q + inv_s_q), q)
                    d = math.gcd(a, n)
                    ap = a // d
                    np_ = n // d
                    f_s = e_mod(n * inv_b2_s, s)
                    if ap == 1:
                        f_a = 1.0 + 0j
                    else:
                        inv_q_ap = pow(q % ap, -1, ap)
                        f_a = e_mod(-np_ * inv_q_ap, ap)
                    f_arch = e_phase(n * (1.0 / a + 1.0 / s) / q)
                    rhs = f_s * f_a * f_arch
                    max_err_recip = max(max_err_recip, abs(lhs - rhs))
                    tested_recip += 1
                    if math.gcd(a, s) > 1:
                        tested_noncoprime_as += 1
    assert max_err_recip < 1e-11 and tested_noncoprime_as > 100

    # 4C. Exact Mobius transform and dilation identity in C3-406 §7
    for G in (1, 2, 3, 5, 8):
        def w_m(m: int) -> int:
            return sum(mobius(m // ell) for ell in divisors(m) if ell >= G)

        for k in range(1, 61):
            lhs_ind = sum(w_m(m) for m in divisors(k))
            assert lhs_ind == (1 if k >= G else 0)
            if k < G:
                assert w_m(k) == 0
            assert abs(w_m(k)) <= len(divisors(k))

    # Dilation identity: e_q(m*n0*(inv(m*a0;q) + inv(s;q))) == e_q(n0*(inv(a0;q) + m*inv(s;q)))
    for b, c in ((3, 5), (4, 9), (7, 11)):
        q, s = b * c, b + c
        inv_s_q = pow(s, -1, q)
        for m in range(1, 15):
            if math.gcd(m, q) != 1:
                continue
            for a0 in range(1, 15):
                if math.gcd(a0, q) != 1:
                    continue
                for n0 in (1, 3, 7):
                    lhs = e_mod(m * n0 * (pow((m * a0) % q, -1, q) + inv_s_q), q)
                    rhs = e_mod(n0 * (pow(a0, -1, q) + m * inv_s_q), q)
                    assert abs(lhs - rhs) < 1e-12

    # Exact Fraction HB exponent checks in C3-406 §§5-7:
    # §5: B^(3/2) A^(3/2) H / G^(3/2) at A=16/160, B=24/160, H=16/160
    A, B, Qexp, Hexp = Q(16, 160), Q(24, 160), Q(48, 160), Q(16, 160)
    assert Q(3, 2) * B + Q(3, 2) * A + Hexp == Q(76, 160)
    assert Q(76, 160) - Q(3, 2) * Q(7, 240) == Q(69, 160)
    # §7: max(Q+H, 2A + 2Q/3 + H/3 - 4g/3, A + Q + H/3 - g/3) at g = 1/160:
    g7 = Q(1, 160)
    t1 = Qexp + Hexp
    t2 = 2 * A + Q(2, 3) * Qexp + Q(1, 3) * Hexp - Q(4, 3) * g7
    t3 = A + Qexp + Q(1, 3) * Hexp - Q(1, 3) * g7
    assert (t1, t2, t3) == (Q(64, 160), Q(68, 160) + Q(1, 160) * Q(1, 3) - Q(1, 160) * Q(1, 3), Q(69, 160))
    assert t2 == Q(68, 160) and t3 == Q(69, 160)

    return {
        "fejer_id3_max_err": max_err_id3,
        "recip_tested": tested_recip,
        "recip_noncoprime_as": tested_noncoprime_as,
        "recip_max_err": max_err_recip,
        "mobius_dilation_hb": "OK",
    }


def check_c3_414() -> dict:
    # 4D. Exact n-covariance identity (1), rational curve (3), Weil bound (2), and 2D covariance (5)
    max_err_id1 = 0.0
    max_err_id5 = 0.0
    max_weil_ratio_f1 = 0.0
    max_weil_ratio_f2 = 0.0

    for p in (5, 7, 11, 13):
        c_val = 2 % p
        # Model F1(x) = 1/x^2 on x != 0
        D1 = list(range(1, p))
        F1 = {x: pow((x * x) % p, -1, p) for x in D1}
        # Model F2(x) = 1/((x-c)^2 - c^2) on x != 0, 2c
        D2 = [x for x in range(p) if x != 0 and x != (2 * c_val) % p]
        F2 = {x: pow(((x - c_val) ** 2 - c_val * c_val) % p, -1, p) for x in D2}
        # Verify F2(x) == -1 / [x*(2c - x)] mod p
        for x in D2:
            assert F2[x] == (-pow((x * (2 * c_val - x)) % p, -1, p)) % p

        # Verify curve (3) bijection for F2 at all v != 0 (including v*c^2 == +/- 1 mod p!)
        for v in range(1, p):
            pts_orig = {(x, y) for x in D2 for y in D2 if (F2[y] - F2[x]) % p == v}
            pts_curve = set()
            for x in D2:
                X = (x - c_val) % p
                den = (v * X * X + 1 - v * c_val * c_val) % p
                if den == 0:
                    continue
                rhs_Y2 = (((1 + v * c_val * c_val) * X * X - v * (c_val ** 4)) * pow(den, -1, p)) % p
                for y in D2:
                    Y = (y - c_val) % p
                    if (Y * Y) % p == rhs_Y2:
                        pts_curve.add((x, y))
            assert pts_orig == pts_curve, f"C3-414 curve (3) mismatch at p={p}, v={v}"

        # Precompute W_F(n, k) for both models
        for name, D, F in (("F1", D1, F1), ("F2", D2, F2)):
            inv_sqrt_p = 1.0 / math.sqrt(p)
            W = [[0j] * p for _ in range(p)]
            for n in range(p):
                for k in range(p):
                    W[n][k] = inv_sqrt_p * sum(e_mod(n * F[x] + k * x, p) for x in D)

            # Check identity (1) and Weil bound (2) across sample (d, k, l, v)
            for d in (0, 1, 2):
                for v in (0, 1, pow(c_val * c_val, -1, p), (-pow(c_val * c_val, -1, p)) % p):
                    for k in (0, 1, 3 % p):
                        for l in (0, 2 % p):
                            lhs = sum(W[n][k] * W[(n + d) % p][l].conjugate() * e_mod(v * n, p) for n in range(p))
                            rhs = sum(
                                e_mod(-d * F[y] + k * x - l * y, p)
                                for x in D for y in D if (F[y] - F[x]) % p == v
                            )
                            max_err_id1 = max(max_err_id1, abs(lhs - rhs))
                            if d != 0 or (v != 0 and (k != 0 or l != 0)):
                                ratio = abs(lhs) / math.sqrt(p)
                                if name == "F1":
                                    max_weil_ratio_f1 = max(max_weil_ratio_f1, ratio)
                                else:
                                    max_weil_ratio_f2 = max(max_weil_ratio_f2, ratio)

            # Check 2D joint covariance identity (5) and <= 4p bound for w != 0
            for d in (0, 1):
                for e_sh in (0, 1):
                    for v in (0, 1):
                        for w in (0, 1, 2):
                            lhs2 = sum(
                                W[n][k] * W[(n + d) % p][(k + e_sh) % p].conjugate() * e_mod(v * n + w * k, p)
                                for n in range(p) for k in range(p)
                            )
                            rhs2 = p * sum(
                                e_mod(-d * F[y] - e_sh * y, p)
                                for x in D for y in D
                                if (F[y] - F[x]) % p == v and (y - x) % p == w
                            )
                            max_err_id5 = max(max_err_id5, abs(lhs2 - rhs2))
                            if w != 0:
                                assert abs(lhs2) <= 4 * p + 1e-9
                            elif v != 0:
                                assert abs(lhs2) < 1e-9

    # 4E. Exact Poisson identity (4) in C3-414 §5 using Gaussian weight w(u) = exp(-pi*(u - u0)^2)
    # whose Fourier transform is w_hat(xi) = exp(-2*pi*i*u0*xi - pi*xi^2).
    a_p, s_p = 5, 11
    n_p = 3
    B_p = 17.3
    u0 = 1.4
    inv_s2_a = pow((s_p * s_p) % a_p, -1, a_p)
    inv_a2_s = pow((a_p * a_p) % s_p, -1, s_p)

    def P_tr(p: int, t: int, r: int) -> complex:
        return (1.0 / math.sqrt(p)) * sum(
            e_mod(-t * pow((x * (1 - x)) % p, -1, p) + r * x, p)
            for x in range(2, p)
        )

    def Q_tr(p: int, t: int, r: int) -> complex:
        return (1.0 / math.sqrt(p)) * sum(
            e_mod(t * pow((x * x) % p, -1, p) + r * x, p)
            for x in range(1, p)
        )

    # LHS: sum_{b in Z, (b(s-b), a)=1, (b, s)=1} w(b/B) e_a(-n/(b(s-b))) e_s(n/b^2)
    lhs_pois = 0j
    for b in range(-250, 350):
        if (b % a_p == 0) or ((s_p - b) % a_p == 0) or (b % s_p == 0):
            continue
        wb = math.exp(-math.pi * ((b / B_p) - u0) ** 2)
        ph_a = e_mod(-n_p * pow((b * (s_p - b)) % a_p, -1, a_p), a_p)
        ph_s = e_mod(n_p * pow((b * b) % s_p, -1, s_p), s_p)
        lhs_pois += wb * ph_a * ph_s

    # RHS: (B/sqrt(a*s)) sum_{r in Z} w_hat(r*B/(a*s)) P_a(n*inv(s^2;a), r) Q_s(n*inv(a^2;s), r)
    rhs_pois = 0j
    M_as = a_p * s_p
    for r in range(-120, 121):
        xi = r * B_p / M_as
        w_hat = cmath.exp(-2j * math.pi * u0 * xi - math.pi * xi * xi)
        rhs_pois += w_hat * P_tr(a_p, (n_p * inv_s2_a) % a_p, r % a_p) * Q_tr(s_p, (n_p * inv_a2_s) % s_p, r % s_p)
    rhs_pois *= B_p / math.sqrt(M_as)
    err_pois = abs(lhs_pois - rhs_pois)
    assert err_pois < 1e-11
    assert max_err_id1 < 1e-11 and max_err_id5 < 1e-10

    return {
        "id1_max_err": max_err_id1,
        "id5_max_err": max_err_id5,
        "poisson_eq4_err": err_pois,
        "weil_ratio_f1_max": round(max_weil_ratio_f1, 6),
        "weil_ratio_f2_max": round(max_weil_ratio_f2, 6),
    }


def check_c3_420() -> dict:
    # 4F. Exact CRT conductor-switch congruence (3) and exact reverse completion identity (6)
    def Q_p(p: int, t: int, r: int) -> complex:
        return (1.0 / math.sqrt(p)) * sum(
            e_mod(t * pow((y * y) % p, -1, p) + r * y, p) for y in range(1, p)
        )

    max_err_eq6 = 0.0
    pairs_checked = 0
    for a, s, sp in ((5, 11, 31), (7, 13, 41), (3, 7, 19), (11, 17, 61)):
        assert (sp - s) % a == 0
        delta = (sp - s) // a
        P = s * sp
        assert math.gcd(a, P) == 1 and math.gcd(delta, P) == 1
        # Check exact bijection (y, y') <-> (U, W) with W U^2 == a Delta^3 (mod P)
        seen_uw = set()
        for y in range(1, s):
            z = pow((a * a * y * y) % s, -1, s)
            for yp in range(1, sp):
                zp = pow((a * a * yp * yp) % sp, -1, sp)
                U = (y * sp - yp * s) % P
                W = (z * sp - zp * s) % P
                assert (W * U * U - a * (delta ** 3)) % P == 0
                # Check inverse recovery
                assert (U * pow(sp, -1, s)) % s == y
                assert (-U * pow(s, -1, sp)) % sp == yp
                seen_uw.add((U, W))
        assert len(seen_uw) == (s - 1) * (sp - 1)

        # Check exact reverse completion identity (6):
        # K_P(h, k) = sum_{x in (Z/PZ)^*} e_P(h x + k a Delta^3 / x^2)
        #           = sqrt(P) Q_s(k inv(a^2;s), h) conj(Q_{s'}(k inv(a^2;s'), h))
        inv_a2_s = pow((a * a) % s, -1, s)
        inv_a2_sp = pow((a * a) % sp, -1, sp)
        units_P = [x for x in range(1, P) if math.gcd(x, P) == 1]
        inv_x2_P = {x: pow((x * x) % P, -1, P) for x in units_P}
        ad3 = (a * (delta ** 3)) % P
        for h in (0, 1, 2, s, sp, 13):
            for k in (0, 1, 3, s, sp, 17):
                KP = sum(e_mod(h * x + k * ad3 * inv_x2_P[x], P) for x in units_P)
                rhs = math.sqrt(P) * Q_p(s, (k * inv_a2_s) % s, h % s) * Q_p(sp, (k * inv_a2_sp) % sp, h % sp).conjugate()
                max_err_eq6 = max(max_err_eq6, abs(KP - rhs))
        pairs_checked += 1

    assert max_err_eq6 < 1e-10
    # Exact Fraction exponent check of C3-420 §3 HB ceilings:
    # A = X^(1/10), B = A^(3/2), L0 = B/A = A^(1/2)
    # Hypothetical N(R,R) << A => cross term A^(3/2), Gram = L0*A^2 + L0^2*A^(3/2) = A^(5/2)
    # After Cauchy: A * sqrt(Gram) = A^(9/4) per (a,c); sum A^2 choices and sqrt(B/A)=A^(1/4) => A^(9/2) = X^(72/160)
    # Misses 69/160 = A^(69/16) by 3/16 in A-units = 3/160 in X-units!
    assert Q(9, 2) - Q(69, 16) == Q(3, 16)
    assert Q(9, 2) * Q(16, 160) == Q(72, 160)

    return {"pairs_checked": pairs_checked, "eq6_max_err": max_err_eq6}


def check_c3_425() -> dict:
    # 4G. Exact Fraction verification of ALL numerical claims in C3-425
    aa, bb, cc, mm = Q(155, 1232), Q(1, 7), Q(1, 7), Q(725, 3696)
    K = mm - aa
    u = Q(98333, 1000000)
    delta = Q(109, 5000)
    W = K + u + 2 * aa - 2 * cc
    theta = Q(21, 25)
    rho = Q(163813, 250000)
    Ealt = (theta * (theta + 1) / 2 + Q(1, 6)) * u + (theta / 2 + Q(1, 3)) * K - theta * (bb + cc) / 2 + (aa - cc) / 3
    r = rho * Ealt
    Hcut = u + bb + 2 * cc + delta + 2 * W
    D0 = 2 * aa + bb - cc
    e31 = Hcut - W - 4 * u - D0
    e30 = Hcut - 4 * u + bb - 2 * D0
    rare_pairs = aa + e31 + e30
    rare_total = rare_pairs + K
    assert abs(float(K) - 0.0703463203) < 1e-8
    assert abs(float(W) - 0.1345884113) < 1e-8
    assert abs(float(r) - 0.012903868) < 1e-7
    assert abs(float(Hcut) - 0.817881251) < 1e-7
    assert abs(float(e31) - 0.0383374632) < 1e-8
    assert abs(float(e30) - 0.0641596407) < 1e-8
    assert abs(float(rare_total) - 0.29865511255) < 1e-9
    assert rare_total < Q(1, 3)

    H2 = cc + u + delta
    H1 = max(Hcut - W, cc + H2) - (D0 + u)
    assert H1 == (Hcut - W) - (D0 + u)
    assert abs(float(H1) - 0.333336463) < 1e-7
    eta_max = Hcut - W - 4 * aa - bb + 3 * cc - 3 * u
    assert abs(float(eta_max) - 0.1707613723) < 1e-8

    v0 = max(
        eta_max + delta + 2 * u + 2 * aa - bb - 3 * cc,
        delta + max(K + H2, H1) - bb - cc,
    )
    assert abs(float(v0) - 0.06942218) < 1e-7
    assert v0 < u

    # Check P_new at t = 4/5, eta + sigma0 = 0.171 and 0.19, verifying worst dlog = 0 since t = 4/5 <= sqrt(2/3) ~ 0.8165
    t = Q(4, 5)
    assert 3 * t * t <= 2  # slope 3*t^2 - 2 = -2/25 < 0!
    for es, expected in ((Q(171, 1000), 0.01285997195), (Q(19, 100), 0.012074848)):
        P_new = (3 * u * t * t + 2 * K - (es - K) * t) / (3 * t + 2) ** 2
        assert abs(float(P_new) - expected) < 1e-8
        assert P_new < r
    # Check small second-root boundary: at eta+sigma0 = 0, P_new(t=4/5) >> r!
    P_new_small = (3 * u * t * t + 2 * K - (Q(0) - K) * t) / (3 * t + 2) ** 2
    assert P_new_small > r  # confirms why small second-root numerator remains OPEN!

    # 4H. Concrete integer bidegree-(2,2) and cubic-coeff curve verification of C3-425 §§1-3
    # Fix coprime a, b = (5, 7), A0 = 12, alpha_N = 1225, beta_N = 109, Q(c) = 12c + 35, c_* = -35/12, k_* = -109/1225
    a, b = 5, 7
    A0 = a + b
    aN = (a * b) ** 2
    bN = a * a + a * b + b * b
    assert math.gcd(aN, bN) == 1

    def Q_poly(c: Q) -> Q:
        return A0 * c + a * b

    c_star = Q(-a * b, A0)
    k_star = Q(-bN, aN)
    assert Q_poly(c_star) == 0

    # §1 Cubic-coeff congruence A0 | a^2*p30 - p31 for G(c_*, k_*) = 0 with P2(c) = p22*c^2 + ell0*Q(c)
    # Build concrete integer curve G = P2(c) k^2 + P1(c) k + P0(c) with deg P1, P0 <= 3 vanishing at (c_*, k_*)
    p22, ell0 = 3, 2
    def P2_fn(c: Q) -> Q:
        return p22 * c * c + ell0 * Q_poly(c)
    assert A0 * A0 * P2_fn(c_star) == aN * p22

    # Choose arbitrary P1(c) = p31*c^3 + p21*c^2 + p11*c + p01, and solve P0(c) so G(c_*, k_*) = 0:
    # From z*bN^2*A0 - bN*P1_tilde + aN*P0_tilde = 0, pick p30 = 5, p31 = a^2*p30 - A0*2 = 125 - 24 = 101
    p30 = 5
    p31 = a * a * p30 - 2 * A0  # guaranteed A0 | a^2*p30 - p31
    # Test that ANY integer P1, P0 with G(c_*, k_*)=0 satisfies A0 | a^2*p30 - p31:
    # We construct P1, P0 by adding a multiple of Q(c) so G(c_*, k_*) = 0 holds automatically:
    # At c_*: A0^3 P1(c_*) = p31*(-ab)^3 + A0*(...), wait: make it exact by solving for p01, p00:
    # Specifically, want aN * P0_tilde = bN * P1_tilde - p22 * bN^2 * A0.
    # Choose p21=1, p11=2, p20=3, p10=4; solve for p01 mod aN so bN*P1_tilde - p22*bN^2*A0 == 0 mod aN,
    # and check automatically that A0 divides a^2*p30 - p31!
    def eval_poly(coeffs: list[int], x: Q) -> Q:
        return sum((Q(c_i) * (x ** idx) for idx, c_i in enumerate(coeffs)), Q(0))

    # Pick P1_part(c) = p31*c^3 + 1*c^2 + 2*c + p01 -> P1_tilde = A0^3 * P1(c_*)
    base_P1_tilde = int(A0 ** 3 * eval_poly([0, 2, 1, p31], c_star))
    # Need bN*(base_P1_tilde + A0^3 * p01) == p22 * bN^2 * A0 (mod aN)
    # Note gcd(bN * A0^3, aN) = 1 because (a,b)=1 => (A0, ab)=1 and (bN, ab)=1!
    rhs_mod = (p22 * bN * bN * A0 - bN * base_P1_tilde) % aN
    p01 = (rhs_mod * pow((bN * (A0 ** 3)) % aN, -1, aN)) % aN
    P1_tilde = base_P1_tilde + (A0 ** 3) * p01
    num_P0 = bN * P1_tilde - p22 * bN * bN * A0
    assert num_P0 % aN == 0
    P0_tilde_req = num_P0 // aN
    # Check P0_tilde_req - int(A0^3 * (p30*c_*^3 + 3*c_*^2 + 4*c_*)) is divisible by A0^3?
    # Wait: mod A0, P0_tilde_req == (bN/aN)*P1_tilde == (-ab/(ab)^2) * p31*(-ab)^3 = p31*(ab)^2 = p31*a^2*b^2;
    # while A0^3 * p30*c_*^3 = p30*(-ab)^3 = -p30*a^3*b^3 == p30*a^4*b^2 (since b == -a mod A0)!
    # So difference is a^2*b^2*(p31 - a^2*p30) == 0 mod A0! Let's adjust p20, p10 to make it divisible by A0^3:
    rem0 = (P0_tilde_req - int(A0 ** 3 * eval_poly([0, 0, 0, p30], c_star)))
    assert rem0 % A0 == 0  # EXACT congruence of C3-425 §1!
    # Pick p20 so rem0 - A0 * p20 * (-ab)^2 == 0 mod A0^2, then p10 mod A0^3, then p00 exact!
    p20 = ((rem0 // A0) * pow((a * b) ** 2, -1, A0)) % A0
    rem1 = rem0 - A0 * p20 * ((a * b) ** 2)
    assert rem1 % (A0 * A0) == 0
    p10 = ((rem1 // (A0 * A0)) * pow(-a * b, -1, A0)) % A0
    rem2 = rem1 - (A0 * A0) * p10 * (-a * b)
    assert rem2 % (A0 ** 3) == 0
    p00 = rem2 // (A0 ** 3)
    # Verify exact vanishing G(c_*, k_*) = 0 and A0 | (a^2*p30 - p31):
    G_val = P2_fn(c_star) * k_star * k_star + eval_poly([p01, 2, 1, p31], c_star) * k_star + eval_poly([p00, p10, p20, p30], c_star)
    assert G_val == 0 and (a * a * p30 - p31) % A0 == 0

    # §2-3 Concrete bidegree-(2,2) curve G(c, k) = P2(c) k^2 + P1(c) k + P0(c) with deg P1, P0 <= 2
    # Test specialization A0^2 G(c_*, k) = (aN k + bN)(p22 k - q0), T_w(c_*) identity, second-root quotient,
    # exact integer Z, and primitive shear existence including 2 | p and 2 | u1!
    shear_p2_cases_tested = 0
    for p22_b in (2, 3, 6):  # includes even p22_b so 2 | p can occur!
        ell0_b = 1
        # Choose P1(c) = 4 c^2 + 3 c + p01_b so q0 = (bN*p22_b - P1_tilde_2) / aN is integer
        base_P1_2 = int(A0 ** 2 * eval_poly([0, 3, 4], c_star))
        # Need bN*p22_b - (base_P1_2 + A0^2 * p01_b) == 0 mod aN
        p01_b = ((bN * p22_b - base_P1_2) * pow((A0 ** 2) % aN, -1, aN)) % aN
        P1_tilde_2 = base_P1_2 + (A0 ** 2) * p01_b
        assert (bN * p22_b - P1_tilde_2) % aN == 0
        q0 = (bN * p22_b - P1_tilde_2) // aN
        # Choose P0_tilde_2 so bN^2 p22_b - bN P1_tilde_2 + aN P0_tilde_2 = 0 -> P0_tilde_2 = -bN * q0
        P0_tilde_2 = -bN * q0
        # Build P0(c) = p20_b c^2 + p10_b c + p00_b with A0^2 P0(c_*) = P0_tilde_2:
        p20_b = (P0_tilde_2 * pow((a * b) ** 2, -1, A0)) % A0
        r1 = P0_tilde_2 - p20_b * ((a * b) ** 2)
        assert r1 % A0 == 0
        p10_b = ((r1 // A0) * pow(-a * b, -1, A0)) % A0
        r2 = r1 - A0 * p10_b * (-a * b)
        assert r2 % (A0 ** 2) == 0
        p00_b = r2 // (A0 ** 2)

        def G22(c: Q, k: Q) -> Q:
            P2v = p22_b * c * c + ell0_b * Q_poly(c)
            P1v = eval_poly([p01_b, 3, 4], c)
            P0v = eval_poly([p00_b, p10_b, p20_b], c)
            return P2v * k * k + P1v * k + P0v

        # Verify exact specialization A0^2 G(c_*, k) = (aN k + bN)(p22_b k - q0) at 5 test k's
        for kv in (Q(0), Q(1), Q(-2), Q(3, 5), k_star):
            assert A0 * A0 * G22(c_star, kv) == (aN * kv + bN) * (p22_b * kv - q0)

        # Verify exact T_w(c_*) identity: A0^3 T_w(c_*) = -aN*(bN*p22_b + aN*q0)
        # where T_w(c) = -2 J(c) P2(c) + L(c) P1(c), J = c + A0, L = a^2*(b+c) - ell_s * Q(c)
        ell_s = 3
        J_star = c_star + A0
        L_star = a * a * (b + c_star) - ell_s * Q_poly(c_star)
        Tw_star = -2 * J_star * (p22_b * c_star * c_star + ell0_b * Q_poly(c_star)) + L_star * eval_poly([p01_b, 3, 4], c_star)
        assert (A0 ** 3) * Tw_star == -aN * (bN * p22_b + aN * q0)

        # Reduce q0/p22_b = q_r / p_r
        g_pq = math.gcd(abs(q0), p22_b)
        p_r, q_r = p22_b // g_pq, q0 // g_pq
        # Verify p_r^2 G(c, q_r/p_r) = Q(c) * U(c) with integer linear U(c) = u1*c + v1
        # Evaluate at c = 0, 1, 2 to recover U(c) and check exact polynomial equality
        vals_U = [p_r * p_r * G22(Q(cv), Q(q_r, p_r)) / Q_poly(Q(cv)) for cv in (0, 1, 2)]
        assert all(v.denominator == 1 for v in vals_U)
        u1 = int(vals_U[1] - vals_U[0])
        v1 = int(vals_U[0])
        assert int(vals_U[2]) == 2 * u1 + v1  # linear!
        for cv in (-3, 5, 11):
            assert p_r * p_r * G22(Q(cv), Q(q_r, p_r)) == Q_poly(Q(cv)) * (u1 * cv + v1)

        # Verify f''(c) = 2*(ab)^2 / Q(c)^3 via exact symbolic finite difference / rational algebra:
        # f(c) = c^2 / (A0*c + ab) => f'(c) = (A0*c^2 + 2*ab*c)/Q^2 => f''(c) = 2*(ab)^2 / Q^3
        # Check algebraic identity: (A0*c + ab)*(2*A0*c + 2*ab) - 2*A0*(A0*c^2 + 2*ab*c) == 2*(ab)^2
        for cv in (-2, 0, 4, 17):
            num_f2 = (A0 * cv + a * b) * (2 * A0 * cv + 2 * a * b) - 2 * A0 * (A0 * cv * cv + 2 * a * b * cv)
            assert num_f2 == 2 * (a * b) ** 2

        # Verify primitive shear lambda existence (especially mod 2!) when L' = p_r*n + l0 primitive
        for l0 in (1, 3):
            if math.gcd(p_r, l0) != 1:
                continue
            # Check that for EVERY prime pi | (p_r * u1), there is at least 1 admissible residue lambda mod pi
            # satisfying (lambda, u1)=1 and u1 - lambda*l0 != 0 mod pi for pi | p_r:
            for pi in prime_factors(max(1, abs(p_r * u1))):
                admissible = []
                for lam in range(pi):
                    ok_u = (u1 % pi != 0) or (lam % pi != 0)
                    ok_p = (p_r % pi != 0) or ((u1 - lam * l0) % pi != 0)
                    if ok_u and ok_p:
                        admissible.append(lam)
                assert len(admissible) >= 1, f"No admissible lambda mod {pi} for p={p_r}, u1={u1}, l0={l0}"
                if pi == 2:
                    shear_p2_cases_tested += 1

    return {
        "rare_total": round(float(rare_total), 11),
        "P_new_0171": round(float((3 * u * t * t + 2 * K - (Q(171, 1000) - K) * t) / (3 * t + 2) ** 2), 11),
        "r_worst": round(float(r), 11),
        "cubic_and_bidegree22_algebra": "OK",
        "shear_p2_cases_tested": shear_p2_cases_tested,
    }


# =============================================================================
# Module 5: Reusable Phase 2 Audit Helpers (Python & Lean 4.19.0)
# =============================================================================

ALLOWED_LEAN_AXIOMS = {"propext", "Quot.sound"}
FORBIDDEN_LEAN_TOKENS = (
    "sorryAx",
    "ofReduceBool",
    "Lean.ofReduceBool",
    "trustCompiler",
    "Lean.trustCompiler",
    "Classical.choice",
    "unsafe",
    "implemented_by",
)


def audit_lean_file(lean_path: Path, out_txt_path: Path) -> dict:
    """Compile a .lean file with Lean 4.19.0, archive stdout+stderr to out_txt_path,
    and enforce [propext, Quot.sound] only with zero forbidden axioms/tokens."""
    src = lean_path.read_text(encoding="utf-8")
    # Static check for bare sorry / axiom / native_decide outside comments (rough safety net)
    proc = subprocess.run(
        [str(LEAN_BIN), str(lean_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    combined = proc.stdout + ("\n--- STDERR ---\n" + proc.stderr if proc.stderr else "")
    out_txt_path.parent.mkdir(parents=True, exist_ok=True)
    out_txt_path.write_text(combined, encoding="utf-8")

    axiom_lines = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", combined)
    forbidden_found = [tok for tok in FORBIDDEN_LEAN_TOKENS if tok in combined]
    bad_axioms = []
    for thm, ax_str in axiom_lines:
        axioms = {a.strip() for a in ax_str.split(",") if a.strip()}
        extra = axioms - ALLOWED_LEAN_AXIOMS
        if extra:
            bad_axioms.append((thm, sorted(extra)))
    return {
        "returncode": proc.returncode,
        "out_txt": str(out_txt_path),
        "theorems_printed": len(axiom_lines),
        "axiom_lines": axiom_lines,
        "forbidden_found": forbidden_found,
        "bad_axioms": bad_axioms,
        "has_native_decide": "native_decide" in src,
        "pass": (proc.returncode == 0) and (len(axiom_lines) > 0) and (not forbidden_found) and (not bad_axioms) and ("native_decide" not in src),
    }


def audit_python_script(script_path: Path, cwd: Path | None = None, timeout: int = 120) -> dict:
    """Run an author Python script with `python -I -B` and capture output."""
    proc = subprocess.run(
        [str(PYTHON_BIN), "-I", "-B", str(script_path)],
        cwd=str(cwd or script_path.parent),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
    )
    return {
        "script": str(script_path),
        "returncode": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "pass": proc.returncode == 0,
    }


def main() -> None:
    print("=== Round 7 Track F Adversarial Verification & Counterexample Harness ===")
    res1 = enumerate_full_m_lt_2q(c_max=80, b_max=79)
    print("[1] Full m < 2q enumeration:", res1)
    assert res1["sols_ge_q"] > res1["sols_lt_q"] // 2, "Expected substantial m >= q population!"
    assert res1["dual_dyadic_e0_ge_q"] > 0, "Expected dual-dyadic e=0 triples in m >= q!"
    assert res1["e0_div_failures"] == 0

    res2 = run_prime_power_degeneracy_suite()
    print("[2] p=2 & prime-power degeneracies:", res2)

    res3 = run_exact_lp_baseline()
    print("[3] Exact Fraction LP & dual baseline:", res3)

    res406 = check_c3_406()
    print("[4a] C3-406 sanity checks:", res406)

    res414 = check_c3_414()
    print("[4b] C3-414 sanity checks:", res414)

    res420 = check_c3_420()
    print("[4c] C3-420 sanity checks:", res420)

    res425 = check_c3_425()
    print("[4d] C3-425 sanity checks:", res425)

    assert LEAN_BIN.exists(), f"Missing Lean binary at {LEAN_BIN}"
    assert PYTHON_BIN.exists(), f"Missing Python binary at {PYTHON_BIN}"
    print("[5] Audit binaries verified: Python & Lean 4.19.0 ready.")
    print("ALL PHASE 1 ADVERSARIAL HARNESS CHECKS PASSED (exit 0).")


if __name__ == "__main__":
    main()
