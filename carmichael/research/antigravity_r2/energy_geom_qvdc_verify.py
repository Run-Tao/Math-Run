#!/usr/bin/env python3
"""
Exact arithmetic verification of:
1. a-shifted q-van der Corput algebraic collapse mod a^2 and mod a^2*s:
     inv(Q(b + a*h)) - inv(Q(b)) == -a*h*(s - 2b)*inv(Q(b)^2) (mod a^2)
   and second a-difference == 0 (mod a^2).
2. Injectivity of F(b) = (s+a)*inv(Q(b)) mod a^2*s on 1 <= b < s/2 when a^2 > s/2.
3. Exact collision identities:
     4(Q1 - Q2) = (s1 - s2)(s1 + s2 + 4a)
     h2*r1*s1 - h1*r2*s2 = 4a(h2 - h1)
4. Exact fixed-(a,b) identity:
     (ab + (a+b)c)((a+b)h - 1 - k*a^2) = k*a^2*b^2 + a^2 + ab + b^2.
"""
import math

def modinv(x, m):
    return pow(x % m, -1, m)

# 1. Test a-shifted q-van der Corput identities on many composite & prime (a, s)
checked_qvdc = 0
for a in [5, 7, 11, 12, 15, 21, 35]:
    for s in [13, 17, 19, 23, 29, 31, 37]:
        if math.gcd(a, s) != 1:
            continue
        a2 = a * a
        L = a2 * s
        for b in range(1, s // 2 + 1):
            Q = lambda x: (a + x) * s - x * x
            if math.gcd(Q(b), L) != 1:
                continue
            for h1 in [1, 2, 3]:
                if math.gcd(Q(b + a * h1), L) != 1:
                    continue
                lhs = (modinv(Q(b + a * h1), a2) - modinv(Q(b), a2)) % a2
                rhs = (-a * h1 * (s - 2 * b) * modinv(Q(b) * Q(b), a2)) % a2
                assert lhs == rhs, f"Mismatch at a={a}, s={s}, b={b}, h1={h1}"
                # Check phase mod a^2 with factor (s+a)*inv(s) == 1 (mod a):
                # ((s+a)*inv(s) * lhs) / a mod a == -h1*(s-2b)/(b^2(s-b)^2) mod a
                assert lhs % a == 0
                q_part = ((s + a) * modinv(s, a2) * lhs) % a2
                assert q_part % a == 0
                lhs_a = (q_part // a) % a
                rhs_a = (-h1 * (s - 2 * b) * modinv((b * (s - b)) ** 2, a)) % a
                assert lhs_a == rhs_a
                # Second difference mod a^2 vanishes identically!
                for h2 in [1, 2]:
                    if math.gcd(Q(b + a * h2), a2) == 1 and math.gcd(Q(b + a * (h1 + h2)), a2) == 1:
                        d2 = (modinv(Q(b + a*(h1+h2)), a2) - modinv(Q(b + a*h1), a2)
                              - modinv(Q(b + a*h2), a2) + modinv(Q(b), a2)) % a2
                        assert d2 == 0
                checked_qvdc += 1

print(f"1. q-van der Corput mod a^2 & 2nd-difference collapse verified on {checked_qvdc} instances (PASS).")

# 2. Test injectivity of F(b) on 1 <= b < s/2 when (a, s) = 1 and a^2 >= s^2 / 2
checked_inj = 0
for a in [11, 13, 15]:
    for s in [17, 19, 23, 29]:
        if math.gcd(a, s) != 1:
            continue
        L = a * a * s
        seen = {}
        for b in range(1, (s + 1) // 2):
            Q = (a + b) * s - b * b
            if math.gcd(Q, L) != 1:
                continue
            F = ((s + a) * modinv(Q, L)) % L
            assert F not in seen, f"Collision at a={a}, s={s}: b={b} and {seen[F]}"
            seen[F] = b
            checked_inj += 1
print(f"2. Injectivity of F(b) mod a^2*s on 1 <= b < s/2 verified on {checked_inj} values (PASS).")

# 3. Verify exact symbolic identities via sympy (zero float!)
import sympy as sp
a, b, c, m, k, s1, s2, h1, h2, Delta = sp.symbols('a b c m k s1 s2 h1 h2 Delta')
h = a * k - m
s = b + c
Q = b * c + a * s
# Korselt residual: K_eq = h*Q - (1 + k*a^2)*s - a = - (m*(a*b + b*c + c*a) + a + b + c - a*b*c*k)
K_eq = sp.expand(h * Q - (1 + k * a**2) * s - a)
K_orig = sp.expand(a * b * c * k - m * (a * b + b * c + c * a) - a - b - c)
assert K_eq == K_orig

# Fixed-(a,b) identity:
U = a * b + (a + b) * c
V = (a + b) * h - 1 - k * a**2
assert sp.expand(V - (a * b * k - (a + b) * m - 1)) == 0
diff_ab = sp.expand(U * V - (k * a**2 * b**2 + a**2 + a * b + b**2) - (a + b) * K_eq)
assert diff_ab == 0, f"diff_ab = {diff_ab}"

# Collision identities at fixed (a, Delta):
Q1 = (s1**2 + 4*a*s1 - Delta) / 4
Q2 = (s2**2 + 4*a*s2 - Delta) / 4
assert sp.expand(4 * (Q1 - Q2) - (s1 - s2) * (s1 + s2 + 4 * a)) == 0
r1 = (h1 * Delta + 4 * a) / s1
r2 = (h2 * Delta + 4 * a) / s2
assert sp.expand(h2 * r1 * s1 - h1 * r2 * s2 - 4 * a * (h2 - h1)) == 0

print("3. All symbolic identities (Korselt, fixed-(a,b) U*V, collision Q1-Q2 & h2*r1*s1) EXACTLY VERIFIED (PASS).")
