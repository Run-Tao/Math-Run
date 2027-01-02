r"""
Full-range (1 <= m < 2q) finite verification of ALL Round 7 Track B full-equation identities,
prime-power / p=2 degeneracies, generalized CRT mod-L_123 reciprocity factorization,
explicit relaxed-model counterexamples, and primality local obstructions.
Self-contained; run via: python -I -B probe_full_eq_identities_2q.py
"""
import math
import cmath
from math import gcd

def lcm(x, y):
    return x // gcd(x, y) * y

def modinv(a, m):
    return pow(a, -1, m)

def is_prime(n):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True

def crt_general(congs):
    """Solve x == r_i (mod m_i) for possibly non-coprime m_i. Returns (r, M) or None."""
    r, M = 0, 1
    for r2, m2 in congs:
        g = gcd(M, m2)
        if (r2 - r) % g != 0:
            return None
        l = M // g * m2
        # r + k*M == r2 (mod m2) => k*(M/g) == (r2-r)/g (mod m2/g)
        m2g = m2 // g
        k = (((r2 - r) // g) * modinv(M // g, m2g)) % m2g
        r = (r + k * M) % l
        M = l
    return r, M

def gen_full_solutions_2q(b_max, c_max):
    """
    Enumerate ALL genuine full-equation solutions (a, b, c, m, k) with
    1 <= a < b < c, b <= b_max, c <= c_max, pairwise coprime (a,b,c),
    and FULL legal range 1 <= m < 2*q (q = b*c) for M < Q!
    """
    fibers = {}
    for b in range(2, b_max + 1):
        for c in range(b + 1, c_max + 1):
            if gcd(b, c) != 1:
                continue
            q = b * c
            s = b + c
            inv_s = modinv(s, q)
            sols = []
            for a in range(1, b):
                if gcd(a, q) != 1:
                    continue
                inv_a = modinv(a, q)
                m0 = (-inv_a - inv_s) % q
                # Test BOTH lifts in [1, 2*q): m0 (if >0) and m0 + q!
                cands = [m0 + q] if m0 == 0 else [m0, m0 + q]
                for m in cands:
                    if m <= 0 or m >= 2 * q:
                        continue
                    num = m * (q + a * s) + a + s
                    denom = a * q
                    if num % denom == 0:
                        k = num // denom
                        if k >= 1:
                            sols.append((a, m, k))
            if sols:
                fibers[(b, c)] = sols
    return fibers

print("=== 1. Enumerating FULL legal range 1 <= m < 2q (b <= 70, c <= 90) ===")
fibers = gen_full_solutions_2q(70, 90)
n_sols = sum(len(v) for v in fibers.values())
n_sols_ge_q = sum(1 for (b, c), v in fibers.items() for (a, m, k) in v if m >= b * c)
n_even_q = sum(1 for (b, c), v in fibers.items() if (b * c) % 2 == 0 for _ in v)
print(f"  Total fibers: {len(fibers)}, solutions: {n_sols} (of which m >= q: {n_sols_ge_q}, even q: {n_even_q})")

# Test ALL pair identities (including k1 == k2, m >= q, p = 2)
pair_cnt = 0
pair_same_k = 0
pair_ge_q = 0
pair_even_q = 0
pair_pp_gcd = 0
for (b, c), sols in fibers.items():
    q, s = b * c, b + c
    L = len(sols)
    for i1 in range(L):
        a1, m1, k1 = sols[i1]
        h1 = a1 * k1 - m1
        p1 = a1 * m1 + 1
        u1 = a1 * a1 * k1 + 1
        # Single-solution checks
        assert h1 > 0
        assert h1 * q - p1 * s == a1
        assert h1 * (q + a1 * s) == u1 * s + a1
        assert p1 * (q + a1 * s) == u1 * q - a1 * a1
        # Symmetric individual gcd checks
        assert gcd(m1, a1) == gcd(a1, b + c)
        assert gcd(m1, b) == gcd(b, a1 + c)
        assert gcd(m1, c) == gcd(c, a1 + b)
        gq = gcd(m1, q)
        assert gq == gcd(b, a1 + c) * gcd(c, a1 + b)
        assert (a1 + s) % gq == 0

        for i2 in range(i1 + 1, L):
            a2, m2, k2 = sols[i2]
            if a1 == a2:
                continue  # Note: in [1, 2q), same a can have m0 and m0+q if a|(m0*q+s) AND a|q -> impossible since (a,q)=1!
                # Wait: check if same a can EVER have both m0 and m0+q!
                # m0*q + s == 0 (mod a) and (m0+q)*q + s == 0 (mod a) => q^2 == 0 (mod a), impossible since (a,q)=1!
            h2 = a2 * k2 - m2
            p2 = a2 * m2 + 1
            u2 = a2 * a2 * k2 + 1
            num_t = a1 * a2 * (m2 - m1) + (a1 - a2)
            assert num_t % q == 0
            t12 = num_t // q
            if t12 == 0:
                continue
            pair_cnt += 1
            if m1 >= q or m2 >= q:
                pair_ge_q += 1
            if q % 2 == 0:
                pair_even_q += 1
            r12 = gcd(a1, a2)
            if r12 > 1 and any(r12 % (pr*pr) == 0 for pr in (2, 3, 5, 7)):
                pair_pp_gcd += 1

            # New k-shift pair identities
            assert s * t12 == a1 * a2 * (k2 - k1) + a2 * m1 - a1 * m2
            assert (q + a2 * s) * t12 == a1 * a2 * a2 * (k2 - k1) + (a2 - a1) * (a2 * m1 - 1)
            assert (q + a1 * s) * t12 == a1 * a1 * a2 * (k2 - k1) + (a2 - a1) * (a1 * m2 - 1)
            # Pair hyperbola
            assert (p1 + a2 * h1) * (p2 + a1 * h2) == u1 * u2 - (a1 - a2) * t12
            # u_i rational identity
            assert (q + a1 * s) * (q + a2 * s) * t12 == a1 * (q + a1 * s) * u2 - a2 * (q + a2 * s) * u1 + a1 * a2 * (a1 - a2)
            if k1 == k2:
                pair_same_k += 1
                if a2 > a1:
                    assert t12 > 0
                assert (q + a2 * s) * t12 == (a2 - a1) * (a2 * m1 - 1)

# Verify no a >= 2 repeats on same fiber even in [1, 2q) (only a = 1 can have both m0 and m0+q)!
dup_a1_fibers = 0
for (b, c), sols in fibers.items():
    as_ge2 = [a for (a, m, k) in sols if a >= 2]
    assert len(as_ge2) == len(set(as_ge2)), f"Duplicate a>=2 in [1, 2q) on fiber {(b, c)}!"
    as_eq1 = [m for (a, m, k) in sols if a == 1]
    if len(as_eq1) == 2:
        dup_a1_fibers += 1
        assert as_eq1[1] - as_eq1[0] == b * c
print(f"  Verified ALL {pair_cnt} distinct-a pairs (m>=q: {pair_ge_q}, even q: {pair_even_q}, same-k: {pair_same_k}, pp-gcd: {pair_pp_gcd}), 0 failures!")
print(f"  EXACT a=1 vs a>=2 UNIQUENESS CHECK in [1, 2q): 0 duplicate a>=2; {dup_a1_fibers} fibers have a=1 at both m0 and m0+q (never same dyad [M,2M) for M<Q).")

# Test ALL triples (including m >= q, p = 2, arbitrary gcds, e == 0 and e != 0)
triple_cnt = 0
triple_ge_q = 0
triple_even_q = 0
triple_noncop = 0
triple_pp = 0
triple_e0 = 0
triple_dyadic = 0
triple_dyadic_ge_q = 0
max_phase_err = 0.0

for (b, c), sols in fibers.items():
    q, s = b * c, b + c
    L = len(sols)
    if L < 3:
        continue
    for i1 in range(L):
        a1, m1, k1 = sols[i1]
        h1, p1 = a1 * k1 - m1, a1 * m1 + 1
        for i2 in range(i1 + 1, L):
            a2, m2, k2 = sols[i2]
            if a2 == a1:
                continue
            h2, p2 = a2 * k2 - m2, a2 * m2 + 1
            t12 = (a1 * a2 * (m2 - m1) + a1 - a2) // q
            for i3 in range(i2 + 1, L):
                a3, m3, k3 = sols[i3]
                if a3 == a1 or a3 == a2:
                    continue
                h3, p3 = a3 * k3 - m3, a3 * m3 + 1
                t13 = (a1 * a3 * (m3 - m1) + a1 - a3) // q
                t23 = (a2 * a3 * (m3 - m2) + a2 - a3) // q
                e = t12 + t23 - t13

                triple_cnt += 1
                if max(m1, m2, m3) >= q:
                    triple_ge_q += 1
                if q % 2 == 0:
                    triple_even_q += 1
                if e == 0:
                    triple_e0 += 1

                # Check true double-dyadic condition: max(a) < 2*min(a) and max(m) < 2*min(m) and min(m) < q
                if max(a1, a2, a3) < 2 * min(a1, a2, a3) and max(m1, m2, m3) < 2 * min(m1, m2, m3) and min(m1, m2, m3) < q:
                    triple_dyadic += 1
                    if max(m1, m2, m3) >= q:
                        triple_dyadic_ge_q += 1

                d = gcd(gcd(a1, a2), a3)
                r12, r13, r23 = gcd(a1, a2), gcd(a1, a3), gcd(a2, a3)
                ii, jj, ll = r12 // d, r13 // d, r23 // d
                if r12 > 1 or r13 > 1 or r23 > 1:
                    triple_noncop += 1
                if any(val % (pr * pr) == 0 for val in (r12, r13, r23) for pr in (2, 3, 5)):
                    triple_pp += 1

                # 1. Exact LCM identity
                L123 = lcm(lcm(a1, a2), a3)
                assert L123 == (a1 * a2 * a3) // (d * d * ii * jj * ll)

                # 2. Universal difference-GCD divisibilities
                da = gcd(a2 - a1, a3 - a1)
                dh = gcd(h2 - h1, h3 - h1)
                dp = gcd(p2 - p1, p3 - p1)
                gt = gcd(gcd(abs(t12), abs(t23)), abs(t13))
                assert e % (d * da) == 0
                assert e % (dh * dp) == 0
                assert (s * e) % (da * dh) == 0
                assert (q * e) % (da * dp) == 0
                assert e % ((da // d) * gt) == 0

                # 3. Exact e-syzygy factorizations
                assert (a3 - a1) * t12 == (a2 - a1) * t13 - a1 * e
                assert (h3 - h1) * t12 == (h2 - h1) * t13 - h1 * e
                assert (p3 - p1) * t12 == (p2 - p1) * t13 - p1 * e

                # 4. Generalized CRT mod L123 and separated reciprocity phase identity!
                d12 = m2 - m1
                d13 = m3 - m1
                assert d12 == (q * t12 - a1 + a2) // (a1 * a2)
                assert d13 == (q * t13 - a1 + a3) // (a1 * a3)
                res = crt_general([(0, a1), (d12 % a2, a2), (d13 % a3, a3)])
                assert res is not None
                delta123, M_crt = res
                assert M_crt == L123
                inv_q_L = modinv(q, L123)
                m1_star = (-s * inv_q_L - delta123) % L123
                assert m1 % L123 == m1_star

                # Reciprocity phase check for n = 1 and n = 7
                inv_L_b = modinv(L123, b)
                inv_L_c = modinv(L123, c)
                for n in (1, 7):
                    lhs = cmath.exp(2j * math.pi * (n * m1_star) / L123)
                    rhs = (
                        cmath.exp(2j * math.pi * (n * inv_L_b) / b)
                        * cmath.exp(2j * math.pi * (n * inv_L_c) / c)
                        * cmath.exp(-2j * math.pi * (n * delta123) / L123)
                        * cmath.exp(-2j * math.pi * (n * s) / (q * L123))
                    )
                    err = abs(lhs - rhs)
                    if err > max_phase_err:
                        max_phase_err = err
                    assert err < 1e-10, f"Phase mismatch {err} at {(b,c,a1,a2,a3)}"

print(f"  Verified ALL {triple_cnt} unordered triples (m>=q: {triple_ge_q}, even q: {triple_even_q}, noncop: {triple_noncop}, pp: {triple_pp}, e=0: {triple_e0})")
print(f"  Double-dyadic triples (M<Q): {triple_dyadic} (of which max(m)>=q: {triple_dyadic_ge_q})")
print(f"  Generalized CRT mod-L_123 reciprocity max phase error: {max_phase_err:.3e} (0 failures!)")

# === 2. Exact Relaxed-vs-Full Separation ===
print("\n=== 2. Exact Relaxed-vs-Full Separation ===")
found_ce_crt = None
found_ce_2q = None
rel_checked = 0
for b in range(3, 22):
    for c in range(b + 1, 30):
        if gcd(b, c) != 1:
            continue
        q, s = b * c, b + c
        inv_s = modinv(s, q)
        rel = []
        for a in range(1, b):
            if gcd(a, q) == 1:
                m0 = (-modinv(a, q) - inv_s) % q
                if m0 > 0:
                    rel.append((a, m0))
                    if found_ce_2q is None and a >= 2:
                        # In relaxed model BOTH m0 and m0+q satisfy m == -a^-1 - s^-1 (mod q),
                        # whereas full-eq allows at most one of {m0, m0+q} for a >= 2!
                        ok1 = ((m0 * q + s) % a == 0)
                        ok2 = (((m0 + q) * q + s) % a == 0)
                        assert not (ok1 and ok2)
                        found_ce_2q = (b, c, a, m0, m0 + q, ok1, ok2)
        for i1 in range(len(rel)):
            a1, m1 = rel[i1]
            p1 = 1 + a1 * m1
            assert (p1 * s + a1) % q == 0
            h1 = (p1 * s + a1) // q
            for i2 in range(i1 + 1, len(rel)):
                a2, m2 = rel[i2]
                p2 = 1 + a2 * m2
                h2 = (p2 * s + a2) // q
                t12 = (a1 * a2 * (m2 - m1) + a1 - a2) // q
                for i3 in range(i2 + 1, len(rel)):
                    a3, m3 = rel[i3]
                    p3 = 1 + a3 * m3
                    h3 = (p3 * s + a3) // q
                    t13 = (a1 * a3 * (m3 - m1) + a1 - a3) // q
                    t23 = (a2 * a3 * (m3 - m2) + a2 - a3) // q
                    e = t12 + t23 - t13
                    d = gcd(gcd(a1, a2), a3)
                    da = gcd(a2 - a1, a3 - a1)
                    dh = gcd(h2 - h1, h3 - h1)
                    dp = gcd(p2 - p1, p3 - p1)
                    assert e % (d * da) == 0
                    assert e % (dh * dp) == 0
                    rel_checked += 1
                    # Check where generalized CRT mod L_123 FAILS in relaxed model (even for pairwise coprime!)
                    if found_ce_crt is None and gcd(a1, a2) == 1 and gcd(a1, a3) == 1 and gcd(a2, a3) == 1 and a1 >= 2:
                        L123 = a1 * a2 * a3
                        d12, d13 = m2 - m1, m3 - m1
                        delta123, _ = crt_general([(0, a1), (d12 % a2, a2), (d13 % a3, a3)])
                        m1_star = (-s * modinv(q, L123) - delta123) % L123
                        if m1 % L123 != m1_star:
                            found_ce_crt = (b, c, (a1, a2, a3), (m1, m2, m3), m1 % L123, m1_star, L123)
assert found_ce_crt is not None and found_ce_2q is not None
print(f"  Verified d*Delta_a | e AND Delta_h*Delta_p | e hold on ALL {rel_checked} relaxed triples (0 failures; h_i=(p_i*s+a_i)/q is integral in relaxed!).")
print(f"  Relaxed counterexample to mod-L_123 CRT: (b,c)=({found_ce_crt[0]},{found_ce_crt[1]}), a={found_ce_crt[2]}, m={found_ce_crt[3]}, m1 mod L123={found_ce_crt[4]} != m1*={found_ce_crt[5]} (L123={found_ce_crt[6]}).")
print(f"  Relaxed [1,2q) double-lift example (a>=2): (b,c)=({found_ce_2q[0]},{found_ce_2q[1]}), a={found_ce_2q[2]}, m in {{{found_ce_2q[3]}, {found_ce_2q[4]}}} both relaxed, full-eq=({found_ce_2q[5]}, {found_ce_2q[6]}).")

# === 3. Genuine 3-Prime Carmichael Local Primality Obstruction Check ===
print("\n=== 3. Genuine 3-Prime Carmichael Primality Check (self-contained) ===")
# Check all 3-prime Carmichael numbers from small (a,b,c,m) in our full solutions!
carm_count = 0
for (b, c), sols in fibers.items():
    for a, m, k in sols:
        p1, p2, p3 = 1 + a * m, 1 + b * m, 1 + c * m
        if is_prime(p1) and is_prime(p2) and is_prime(p3):
            carm_count += 1
            assert m % 2 == 0, f"Odd m for Carmichael {(p1,p2,p3)}!"
            assert (m * a * b * c * k) % 3 == 0, f"Mod-3 theorem failed for {(a,b,c,m,k)}!"
print(f"  Found {carm_count} genuine 3-prime Carmichael numbers in sample; 100% satisfy 2|m and 3|mabck.")

# Also verify local prime density at ell = 2, 3, 5, 7, 11 for full eq + primality
print("  Local survival fractions (all full-eq mod ell vs avoiding ell | (1+am)(1+bm)(1+cm)):")
for ell in (2, 3, 5, 7, 11):
    tot = 0
    surv = 0
    # Count (a,b,c,m,k) in (Z/ell Z)^5 with a,b,c not two 0 mod ell (pairwise coprime), kabc == m(ab+ac+bc)+a+b+c mod ell
    for a in range(ell):
        for b in range(ell):
            for c in range(ell):
                if (a == 0) + (b == 0) + (c == 0) >= 2:
                    continue
                for m in range(ell):
                    rhs = (m * (a * b + a * c + b * c) + a + b + c) % ell
                    prod = (a * b * c) % ell
                    for k in range(ell):
                        if (k * prod) % ell == rhs:
                            tot += 1
                            if (1 + a * m) % ell != 0 and (1 + b * m) % ell != 0 and (1 + c * m) % ell != 0:
                                surv += 1
    ratio = surv / tot
    print(f"    ell={ell:2d}: surv/tot = {surv:5d}/{tot:5d} = {ratio:.5f} (compare 1-3/ell = {1 - 3/ell:.5f})")
