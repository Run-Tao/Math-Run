"""
probe6_bqf_bilinear.py — Testing @inspirer #14 Spark 2:
Gauss-reduction bilinear collapse of x^2 + at = d_1 d_2 (Q(u,v) = d_1 u^2 + 2y uv + d_2 v^2, disc = -4at):
  U = 2*alpha*p + beta*q, V = 2*alpha*r + beta*s, p*s - q*r = 1
  4*alpha*d_1 = U^2 + 4*a*t*q^2,  4*alpha*d_2 = V^2 + 4*a*t*s^2
  4*alpha*y = U*V + 4*a*t*q*s,    4*alpha*(y + d_1) == U*(U + V) (mod t)
1. Exact integer verification across all (a,t,k,d_1) tuples for a=7,11,13.
2. Exact Fraction analysis of:
   - Small-alpha slice (alpha ~ X^f, f < f_0) via pure counting (NO e_t cancellation!)
   - Wait: verify the exact integer counting bound on small alpha (catching s = O(1) vs s = O(q) carefully!)
   - Generic alpha ~ sqrt(at) barrier (dropping mod a^2 vs keeping (p,q,r,s) fixed).
"""
import math
from fractions import Fraction
from collections import Counter

def divisors(n):
    f = {}
    tmp = n
    d = 2
    while d * d <= tmp:
        if tmp % d == 0:
            c = 0
            while tmp % d == 0:
                tmp //= d
                c += 1
            f[d] = c
        d += 1 if d == 2 else 2
    if tmp > 1:
        f[tmp] = 1
    divs = [1]
    for p, ex in f.items():
        nxt = []
        pe = 1
        for _ in range(ex + 1):
            for x in divs:
                nxt.append(x * pe)
            pe *= p
        divs = nxt
    return divs

def gauss_reduce_with_mat(A, B, C):
    """
    Return reduced (alpha, beta, gamma) and unimodular matrix M = [[p, r], [q, s]] (det=1)
    such that Q(u,v) = Q_0(p*u + r*v, q*u + s*v), i.e., M^T [alpha, beta/2; beta/2, gamma] M = [A, B/2; B/2, C].
    """
    # Track T = M^{-1} initially I, then update Q <- S^T Q S, so M_tot = M_tot * S, wait:
    # We want Q = M^T Q_0 M  <=>  Q_0 = N^T Q N where N = M^{-1}.
    n00, n01, n10, n11 = 1, 0, 0, 1
    while True:
        if A > C:
            # S = [[0, -1], [1, 0]] sends (A, B, C) -> (C, -B, A)
            A, B, C = C, -B, A
            n00, n01 = n01, -n00
            n10, n11 = n11, -n10
        elif A == C and B < 0:
            A, B, C = C, -B, A
            n00, n01 = n01, -n00
            n10, n11 = n11, -n10
        if -A < B <= A:
            if A == C and B < 0:
                A, B, C = C, -B, A
                n00, n01 = n01, -n00
                n10, n11 = n11, -n10
            break
        # Shift B' = B - 2*k*A into (-A, A], S = [[1, -k], [0, 1]]
        k = (B + A) // (2 * A)
        if B - 2 * k * A == -A:
            k -= 1
        C = A * k * k - B * k + C
        B = B - 2 * A * k
        # N <- N * [[1, -k], [0, 1]]
        n01 = n01 - k * n00
        n11 = n11 - k * n10
    # M = N^{-1} = [[n11, -n01], [-n10, n00]] (since det N = 1)
    assert n00 * n11 - n01 * n10 == 1
    p, r, q, s = n11, -n01, -n10, n00
    assert p * s - q * r == 1
    return (A, B, C), (p, r, q, s)

def test_bqf_collapse_and_alpha_dist():
    print("=== [1] Exact BQF Collapse Identity & Small-Alpha Distribution ===")
    tot = 0
    alpha_hist = Counter()
    alpha_1 = 0
    for a, t, K in [(7, 19, 14), (11, 37, 22), (13, 47, 26)]:
        D1 = a * a * K
        at = a * t
        for k in range(K, 2 * K):
            y = a * a * k - at + 1
            R = y * y + at
            for d1 in divisors(R):
                if D1 <= d1 < 2 * D1:
                    d2 = R // d1
                    (al, be, ga), (p, r, q, s) = gauss_reduce_with_mat(d1, 2 * y, d2)
                    assert be % 2 == 0
                    assert be * be - 4 * al * ga == -4 * at
                    U = 2 * al * p + be * q
                    V = 2 * al * r + be * s
                    assert U * s - V * q == 2 * al
                    assert 4 * al * d1 == U * U + 4 * at * q * q
                    assert 4 * al * d2 == V * V + 4 * at * s * s
                    assert 4 * al * y == U * V + 4 * at * q * s
                    assert (4 * al * (y + d1) - U * (U + V)) % t == 0
                    assert (4 * al * (a * a * k + d1 + 1) - U * (U + V)) % t == 0
                    assert (U * V + 4 * at * q * s - 4 * al * (1 - at)) % (a * a) == 0
                    # Check sign/bound on j = choices of (r, s) for fixed (p, q)
                    assert abs(q) <= math.sqrt(al * d1 / at) + 1e-9
                    assert abs(s) <= math.sqrt(al * d2 / at) + 1e-9
                    tot += 1
                    if al == 1:
                        alpha_1 += 1
                    bucket = int(math.floor(math.log(al) / math.log(math.sqrt(at)) * 4))
                    alpha_hist[bucket] += 1
    print(f"  Verified {tot}/{tot} exact tuples (0 failures). alpha=1: {alpha_1}/{tot} ({100*alpha_1/tot:.1f}%)")
    print(f"  log(alpha)/log(sqrt(at)) quartiles [0..0.25, 0.25..0.5, 0.5..0.75, 0.75..1.0+]: {dict(sorted(alpha_hist.items()))}")

def test_exact_fraction_bqf_slices():
    print("\n=== [2] Exact Fraction Analysis of Small-alpha Counting & Generic-alpha Barriers ===")
    verts = {
        "HB 7/20": (Fraction(1, 10), Fraction(3, 20), Fraction(3, 20), Fraction(1, 5)),
        "v_78":    (Fraction(5, 51), Fraction(8, 51), Fraction(8, 51), Fraction(10, 51)),
        "Ridge":   (Fraction(2, 15), Fraction(2, 15), Fraction(2, 15), Fraction(1, 5)),
    }
    for name, (a, b, c_e, m) in verts.items():
        K = m - a
        T = a + m - b
        D1 = T + b
        at = a + T
        B2 = 2 * m + a - b
        delta_req = B2 - Fraction(1, 3)
        f_max = at / 2  # alpha <= sqrt(4at/3)
        # For alpha ~ X^f (0 <= f <= f_max):
        # Number of reduced forms Q_0 over all (a,t) is A + T + f (since alpha*gamma - b0^2 = at gives b0 mod alpha -> O(1) per (a,t,alpha)).
        # Number of (p, q) per Q_0: |U| ~ (f+D1)/2, |q| ~ (f+D1-at)/2, U == 2*b0*q (mod 2*alpha) -> count = D1 - at/2.
        # Expected count WITH mod a^2: A + T + f + D1 - at/2 - 2a = B2 - (f_max - f)!
        # So pure expected count beats 1/3 whenever f < f_max - delta_req!
        f_exp_cutoff = f_max - delta_req
        # RIGOROUS pure counting (fixing (a, alpha, b0, p, q, r, s) and pinning gamma mod a^2):
        # WAIT: check whether fixing (p, q) determines (r, s) up to O(1)!
        #   Since p*s - q*r = 1, (r, s) = (r0, s0) + j*(p, q).
        #   Then d2 = Q_0(r0 + j*p, s0 + j*q) ~ D1, and Q_0(p, q) = d1 ~ D1, so |j| <= O(1)!
        #   Wait: is (r0, s0) unique with Q_0(r0, s0) minimal? YES, up to O(1) integer j!
        #   So (a, alpha, b0, p, q) gives: a + 2f + (D1 - at/2).
        #   Then gamma ~ at - f, constrained to:
        #     (1) gamma*(qs + alpha) == 1 + b0^2 - alpha*pr - b0*(ps+qr) (mod a^2)
        #     (2) alpha*gamma - b0^2 == 0 (mod a)  (divisibility by a so t is integer!)
        #   CAREFUL! Check gcd(qs + alpha, a)! Since alpha*gamma == b0^2 (mod a), multiply (1) by alpha:
        #     b0^2*qs + b0^2*alpha == alpha + alpha*b0^2 - alpha^2*pr - alpha*b0*(ps+qr) (mod a)
        #     => (alpha*p + b0*q)*(alpha*r + b0*s) == alpha (mod a) <=> U*V == 4*alpha (mod a) (i.e. y == 1 mod a)!
        #   When gcd(qs + alpha, a) = 1: (1) fixes gamma mod a^2 (saving min(2a, at - f)), and we already have gcd(t, a) = ... wait:
        #     if we do NOT double-count mod a:
        #     - Total (a, alpha, b0, p, q, gamma) with (1) alone: a + 2f + D1 - at/2 + max(0, at - f - 2a)!
        #     - When f = 0 (alpha=1, b0=0): q*s+1 could be divisible by a, so split gcd(qs+1, a) = g!
        #       Wait for f = 0, q <= X^{1/40} << a = X^{1/10}, so 0 < qs + 1 < a (NEVER 0 mod a!).
        #       In fact at f = 0 (alpha=1, b0=0), y = pr + at*qs == 1 - at (mod a^2) => pr == 1 (mod a) AND t*(qs+1) == (1-pr)/a (mod a)!
        #       Since qs+1 < a, t is uniquely fixed mod a (saving a on t)!
        #       Count at f = 0 (NO heuristic): a + (D1 - at/2 - a) + (T - a) = B2 - f_max - a? Wait: check!
        #       D1 - at/2 + T - a = (2a + K) - at/2 + T - a = a + K + T - at/2 = B2 - at/2!
        #       Wait! For f = 0: alpha=1, b0=0 gives 0, p,q gives D1-at/2, pr==1(a) saves a, t mod a gives max(0, T-a)!
        #       Total = a + (D1 - at/2 - a) + max(0, T - a) = D1 - at/2 + max(0, T - a)!
        rig_f0 = D1 - at / 2 + max(Fraction(0), T - a)
        # Rigorous (1)-only bound as function of f, at f = 0 and f = f_max:
        # Check where a + 2f + (D1 - at/2) + max(0, at - f - 2a) == 1/3 (ignoring alpha*gamma == b0^2 mod a!):
        # Note at HB: at - 2a = 1/4 - 1/5 = 1/20. For f >= 1/20, bound = a + 2f + D1 - at/2 = 11/40 + 2f.
        # Solve 11/40 + 2f = 1/3 => f = (1/3 - (a + D1 - at/2)) / 2!
        f_rig_1only = (Fraction(1, 3) - (a + D1 - at / 2)) / 2
        # Check generic f = f_max:
        #   - dropping mod a^2: A + T + D1 = 11/20 (HB)
        #   - keeping (1) mod a^2 alone (fixing gamma mod a^2): a + 2*f_max + D1 - at/2 = a + D1 + at/2!
        gen_fix_ga = a + D1 + at / 2
        #   - fixing (p, q, r, s) and summing (alpha, b0, gamma) w/ (1) + (2):
        #     Wait: at f = f_max, alpha*gamma - b0^2 = at -> 3 vars of size f_max (3*f_max), minus 2a (mod a^2), minus a (div by a) = 3*f_max - 3a?
        #     Add a + (D1 - at/2): a + D1 - at/2 + 3*f_max - 3a = D1 + at - 2a = K + at = B2!
        print(f"\n  [{name}] f_max=at/2={f_max} ({float(f_max):.4f}), B2={B2}, delta_req={delta_req}")
        print(f"    Expected small-alpha cutoff f < {f_exp_cutoff} ({float(f_exp_cutoff):.4f})")
        print(f"    Rigorous f=0 (alpha=1) count (using pr==1(a), t mod a): {rig_f0} ({float(rig_f0):.4f}) vs 1/3 (margin {Fraction(1,3)-rig_f0})")
        print(f"    Rigorous (1)-only (gamma mod a^2, assuming f>=at-2a={at-2*a}): beats 1/3 for f < {f_rig_1only} ({float(f_rig_1only):.4f})")
        print(f"    Note at f={f_rig_1only}: alpha*gamma={at} (at - 2a = {at-2*a}); gap left to f_max: {f_max - f_rig_1only} ({float(f_max-f_rig_1only):.4f})")
        print(f"    Generic f=f_max (fix p,q,gamma mod a^2): {gen_fix_ga} ({float(gen_fix_ga):.4f}) vs 1/3 (excess {gen_fix_ga - Fraction(1,3)})")
        print(f"    WAIT: check gcd(qs + alpha, a^2) > 1 trap & alpha*gamma - b0^2 == 0 (mod a)!")

if __name__ == "__main__":
    test_bqf_collapse_and_alpha_dist()
    test_exact_fraction_bqf_slices()
