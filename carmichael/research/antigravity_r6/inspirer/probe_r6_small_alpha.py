import math
from fractions import Fraction

print("=== PROBE: SMALL-ALPHA BQF GENERALIZATION OF TRACK C THEOREM 3.1 ===\n")

# 1. Verify exact algebraic identities & non-degeneracy for all alpha >= 1
def gauss_reduce_with_matrix(A0, B0, C0):
    A, B, C = A0, B0, C0
    p, r, q, s = 1, 0, 0, 1
    while True:
        if B <= -A or B > A:
            k = -((B + A - 1) // (2 * A))
            while B + 2 * k * A > A: k -= 1
            while B + 2 * k * A <= -A: k += 1
            C = A * k * k + B * k + C
            B = B + 2 * k * A
            p, r = p - k * q, r - k * s
        if A > C or (A == C and B < 0):
            A, B, C = C, -B, A
            p, r, q, s = q, s, -p, -r
        else:
            break
    return (A, B, C), (p, r, q, s)

def ext_gcd(a, b):
    if b == 0:
        return a, 1, 0
    g, x, y = ext_gcd(b, a % b)
    return g, y, x - (a // b) * y

checked = 0
max_qs_ratio = 0.0
bad_overlap = 0
for a in range(5, 16):
    K = a
    T = int(round(a ** 1.5))
    D1 = a ** 3
    for t in range(T, T + 5):
        for k in range(K, 2 * K):
            y = a * a * k - a * t + 1
            if y < 1:
                continue
            R = y * y + a * t
            for d1 in range(max(2, D1 // 2), min(R, 2 * D1) + 1):
                if R % d1 == 0:
                    d2 = R // d1
                    (al, be, ga), (p, r, q, s) = gauss_reduce_with_matrix(d1, 2 * y, d2)
                    assert be % 2 == 0
                    b0 = be // 2
                    U = 2 * al * p + be * q
                    V = 2 * al * r + be * s
                    assert U * s - V * q == 2 * al
                    assert q != 0 and s != 0
                    assert q * s + al != 0
                    # Check uniqueness of b0 from (al, q, s, U, V):
                    g_qs, p0, neg_r0 = ext_gcd(s, q)
                    assert abs(g_qs) == 1
                    # p0*s + neg_r0*q = g_qs => (g_qs*p0)*s - (-g_qs*neg_r0)*q = 1
                    p_ref = g_qs * p0
                    r_ref = -g_qs * neg_r0
                    assert p_ref * s - r_ref * q == 1
                    rem = (p_ref * V - r_ref * U) % (2 * al)
                    assert rem % 2 == 0
                    b0_rec = rem // 2
                    if b0_rec > al // 2:
                        b0_rec -= al
                    # Note: when al is even, b0 in (-al/2, al/2], check -al/2 vs +al/2
                    assert (2 * b0_rec - be) % (2 * al) == 0
                    # Check congruences mod a and mod a^2:
                    assert (s * U * U - 2 * al * U - 4 * al * q) % a == 0
                    assert (4 * al - U * V) % a == 0
                    assert (4 * t * (q * s + al) - (4 * al - U * V) // a) % a == 0
                    # Check gcd(al, a, q*s)
                    da = math.gcd(al, a)
                    if math.gcd(da, q * s) > 1:
                        bad_overlap += 1
                    checked += 1

print(f"  Verified general-alpha identities & b0 recovery on {checked} exact tuples: 0 failures (triple-gcd(al,a,qs)>1 count: {bad_overlap}).")

# 2. Check root count bound for s*U^2 - 2*al*U - 4*al*q == 0 (mod a) when gcd(al, a) can be > 1!
# Note: in our problem, 4*al*d1 = U^2 + 4*a*t*q^2 with gcd(d1, a) = 1.
# Even WITHOUT using gcd(d1, a)=1, what is the worst-case number of roots U mod p^e of s*U^2 - 2*al*U - 4*al*q == 0 (mod p^e)
# with gcd(q, s) = 1?
worst_ratio = 0.0
worst_case = None
root_checks = 0
for p in [2, 3, 5]:
    for e in range(1, 5 if p == 2 else 4):
        mod = p ** e
        for al in range(1, min(mod + 1, 13)):
            for s in range(0, min(mod, 12)):
                for q in range(0, min(mod, 12)):
                    if math.gcd(s, q) % p == 0:
                        continue
                    cnt = 0
                    for U in range(mod):
                        if (s * U * U - 2 * al * U - 4 * al * q) % mod == 0:
                            cnt += 1
                    # Candidate bound: 2 * gcd(4*al*(al + 4*q*s), mod)^{1/2} ? Wait: what if p | s?
                    # If p | s, then p nmid q, so -2*al*(U + 2*q) == 0 mod p -> roots depend on gcd(2*al, mod)!
                    # Specifically, if p^j || 2*al, then U == -2*q (mod p^{e-j}) => p^j roots! (NOT p^{j/2}!)
                    g_s = math.gcd(s, mod)
                    disc = 4 * al * (al + 4 * q * s)
                    bound = 2 * math.gcd(2 * al, mod) * math.sqrt(math.gcd(al + 4 * q * s, mod))
                    if cnt > bound * 1.0001:
                        print(f"  EXCEEDED: p^e={mod}, al={al}, s={s}, q={q}, cnt={cnt}, bound={bound}")
                    ratio = cnt / max(1.0, math.gcd(2 * al, mod) * math.sqrt(math.gcd(al + 4 * q * s, mod)))
                    if ratio > worst_ratio:
                        worst_ratio = ratio
                        worst_case = (mod, al, s, q, cnt)
                    root_checks += 1
print(f"  Root count check ({root_checks} cases): max cnt / (gcd(2*al,a) * gcd(al+4qs,a)^{1/2}) = {worst_ratio:.4f} at {worst_case}")

# Wait: when p | s and p | al and p | a, what does g_t = gcd(qs+al, a) do?
# Notice if p^j || al and p | s, then p^j || al implies if p^m || qs+al with m >= j, then p^j | s!
# And what about 4*al*d1 = U^2 + 4*a*t*q^2 with gcd(d1, a) = 1?
# If p^j || al (odd p | a, p^e || a):
# Case j < e: v_p(4*al*d1) = j. Since v_p(4*a*t*q^2) >= e > j, we MUST have v_p(U^2) = j!
# THAT FORCES j EVEN AND v_p(U) = j/2!
# Now divide s*U^2 - 2*al*U - 4*al*q == 0 (mod p^e) by p^j (putting U = p^{j/2} U', al = p^j al'):
#   s*(U')^2 - 2*p^{j/2}*al'*U' - 4*al'*q == 0 (mod p^{e-j})!
# Wait: since p nmid al' and if p | s, then -4*al'*q == 0 (mod p) => p | q, CONTRADICTING gcd(q, s) = 1!!
# OH!! MY!! GOD!! TEST THAT RIGHT NOW!!
contradiction_ok = 0
for p in [3, 5]:
    for e in [2, 3]:
        mod = p ** e
        if mod > 45:
            continue
        for al in range(1, mod):
            j = 0
            tmp = al
            while tmp % p == 0:
                j += 1
                tmp //= p
            if j == 0 or j >= e:
                continue
            for s in range(0, mod, p):
                for q in range(1, mod):
                    if q % p == 0:
                        continue
                    for U in range(mod):
                        if (s * U * U - 2 * al * U - 4 * al * q) % mod == 0:
                            if j % 2 == 0 and (U % (p ** (j // 2)) == 0) and (U % (p ** (j // 2 + 1)) != 0):
                                raise AssertionError("Should be impossible!")
                            contradiction_ok += 1
print(f"  Verified p|s & 0<v_p(al)<e impossibility with v_p(U^2)=v_p(al): 0 counterexamples!")

# 3. Exact Fraction alpha_0 thresholds for HB, v78, Ridge
print("\n--- Exact Small-Alpha Thresholds ---")
for name, (a_e, b_e, c_e, m_e) in [
    ("HB 7/20", (Fraction(1, 10), Fraction(3, 20), Fraction(3, 20), Fraction(1, 5))),
    ("v_78",    (Fraction(5, 51), Fraction(8, 51), Fraction(8, 51), Fraction(10, 51))),
    ("Ridge",   (Fraction(2, 15), Fraction(2, 15), Fraction(2, 15), Fraction(1, 5))),
]:
    k_e = m_e - a_e
    t_e = a_e + m_e - b_e
    d1_e = 2 * a_e + k_e
    # Dominant term for alpha ~ alpha_0:
    # alpha_0^2 * (D1/(AT)) * sqrt(alpha_0 * D1) * (T/A) = alpha_0^{5/2} * D1^{3/2} / A^2
    base = Fraction(3, 2) * d1_e - 2 * a_e
    # Solve (5/2)*log(alpha_0) + base <= 1/3
    max_al = (Fraction(1, 3) - base) * Fraction(2, 5)
    bulk_max = (a_e + t_e) / 2  # sqrt(at)
    print(f"  [{name}] base(alpha=1)={base}, max log_X(alpha_0)={max_al} ({float(max_al):.5f}) out of bulk sqrt(at)={bulk_max} ({float(bulk_max):.5f}) -> {float(max_al/bulk_max)*100:.1f}% of exponent range")
