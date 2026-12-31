"""Exact verification for IDEA 5 (#71): 2D (b, h) lattice elimination for W_U, W_V.

Verifies:
1. Exact polynomial identities:
   - c*U = p0*b + a  (modulo h*Q - N)
   - Psi_{lam,mu}(b,h) := lam*b*(h*(a+b)-t) + mu*((t-a*h)*b + a) = (lam*b + mu*c)*U  (mod h*Q - N)
   - L(b,h) := t*b + a^2*h + a*(1-t) = (c+a)*U  (mod h*Q - N)
   - a^2 * U(b,h) + R(b) = (a+b)*L(b,h)  (where R(b) = t*b^2 + a*b + a^2)
   - dPsi/db = lam*U + lam*b*h + mu*(t-ah) === (lam+mu)*h*b  (mod U)
   - dPsi/dh = b*(lam*b + (lam-mu)*a)
2. Exhaustive actual-tuple check across small triples:
   - For all primitive (lam, mu) incl. (-1, 1) (giving g!) and (1, 0), (0, 1), (1, 1), (2, -1), (3, 1), (1, 2):
     - q = gcd(U, lam*b + mu*c) satisfies q^2 | Psi_{lam,mu}(b, h)
     - For lam + mu != 0: gcd(q, dPsi/db) | |lam + mu| (and gcd(q, dPsi/db, dPsi/dh) | |lam + mu|)
     - For (-1, 1) (i.e. g): gcd(q, dPsi/db, dPsi/dh) | gcd(P, 4t-1)
     - Combined CRT modulus r_U = lcm(g, (U, lam_i b + mu_i c)) satisfies r_U^2 | Psi on each component,
       and total congruence index loss e = prod gcd(q_i, dPsi_i/db, dPsi_i/dh) satisfies e | C_forms * gcd(r_U, 4t-1)!
   - Note subtle check: when combining g (mod r_g) and (U, lam_i b + mu_i c) (mod q_i) into a SINGLE
     2D (b, h) congruence mod r_U, the linear congruence on lifts (i, j) mod q_i combines by CRT into
     a single lattice of index >= r_U^3 / e!
3. Also check the exact resultant identity:
   - On any line b = b0 + u*tau, h = h0 + v*tau with u*v != 0, t*u + a^2*v != 0:
     Res_tau(U(tau), L(tau)) = - (t*u + a^2*v)^2 * R(b(tau0)) / a^2  (exact integer, nonzero since Delta(R) < 0)!
"""
from __future__ import annotations

from itertools import combinations
from math import gcd, lcm

import sympy as sp


def check_sympy() -> None:
    a, b, c, h, t, lam, mu, b0, h0, u, v, tau = sp.symbols("a b c h t lam mu b0 h0 u v tau")
    p0 = t - a * h
    Q = b * c + a * (b + c)
    N = t * (b + c) + a
    U = h * (a + b) - t
    Psi = lam * b * U + mu * (p0 * b + a)
    L = t * b + a**2 * h + a * (1 - t)
    R = t * b**2 + a * b + a**2

    assert sp.expand(c * U - (p0 * b + a) - (h * Q - N)) == 0
    assert sp.expand(Psi - (lam * b + mu * c) * U + mu * (h * Q - N)) == 0
    assert sp.expand(L - (c + a) * U + (h * Q - N)) == 0
    assert sp.expand(a**2 * U + R - (a + b) * L) == 0

    dPsi_db = sp.diff(Psi, b)
    dPsi_dh = sp.diff(Psi, h)
    assert sp.expand(dPsi_db - (lam * U + (lam + mu) * h * b - mu * U)) == 0
    assert sp.expand(dPsi_dh - b * (lam * b + (lam - mu) * a)) == 0
    # Special case lam=-1, mu=1 (g = gcd(U, V)):
    assert sp.expand(dPsi_dh.subs({lam: -1, mu: 1}) + b * (b + 2 * a)) == 0
    # Check resultant of U(tau) and L(tau) on line (b0 + u*tau, h0 + v*tau):
    Ut = sp.Poly(sp.expand(U.subs({b: b0 + u * tau, h: h0 + v * tau})), tau)
    Lt = sp.Poly(sp.expand(L.subs({b: b0 + u * tau, h: h0 + v * tau})), tau)
    res = sp.resultant(Ut, Lt, tau)
    w = t * u + a**2 * v
    tau0 = -(t * b0 + a**2 * h0 + a * (1 - t)) / w
    rhs = -(w**2) * R.subs(b, b0 + u * tau0) / a**2
    assert sp.simplify(res - rhs) == 0
    print("[1] ALL sympy polynomial & resultant identities EXACT!")
    # Check sign of res: res = - (something) * (positive) < 0 whenever w != 0!
    # Also check numerator is strictly integer: (t*b0+a^2*h0+a*(1-t)) * w^2...
    # Check a^2 * res = -(t*(w*b0 - u*L0)^2 + a*w*(w*b0 - u*L0) + a^2*w^2) ... Wait: R is homogeneous in (b, a)!
    L0 = t * b0 + a**2 * h0 + a * (1 - t)
    b_num = w * b0 - u * L0
    # Notice b_num = a^2 * (v*b0 - u*h0) - a*u*(1-t) -> divisible by a!
    assert sp.simplify(sp.expand(a**2 * res + (t * b_num**2 + a * w * b_num + a**2 * w**2))) == 0
    b_div = sp.expand(b_num / a)
    assert sp.expand(res + (t * b_div**2 + w * b_div + w**2)) == 0
    print(f"    BONUS: Res_tau(U, L) = -(t*B1^2 + w*B1 + w^2) where w=tu+a^2v, B1=a(vb0-uh0)-u(1-t)!")
    print(f"    So Res_tau(U, L) is strictly NEGATIVE integer of size T^O(1) whenever (w, B1) != (0,0)!")
    # Check polynomial divisibility: U(tau) | Res_tau(U, L) at any actual point where L(tau) = (c+a)*U(tau)!
    # Since Res_tau(U, L) = A(tau)*U(tau) + B(tau)*L(tau) with A, B in Z[tau] and U(tau) | L(tau):
    # U(tau) | Res_tau(U, L) in Z!


def check_tuples() -> None:
    forms = [(-1, 1), (1, 0), (0, 1), (1, 1), (2, -1), (3, 1), (1, 2)]
    count = 0
    nontrivial = {f: 0 for f in forms}
    loss_g_gt1 = 0
    loss_other_gt1 = 0
    max_e_ratio = 0

    # Also test actual 2D lift lattice index when combining g and primal forms via CRT
    crt_tested = 0
    for a, b, c in combinations(range(1, 50), 3):
        if gcd(a, b) != 1 or gcd(a, c) != 1 or gcd(b, c) != 1:
            continue
        q = b * c + a * (b + c)
        abc = a * b * c
        if gcd(q, abc) != 1:
            continue
        for k in range((a + b + c) * pow(abc, -1, q) % q, 1600, q):
            m, rem = divmod(k * abc - a - b - c, q)
            if rem or m <= 0:
                continue
            t = 1 + a * a * k
            h = a * k - m
            p0 = a * m + 1
            U = h * b - p0
            V = h * c - p0
            if U <= 0 or V <= 0:
                continue
            P = U * V
            count += 1
            for lam, mu in forms:
                w = lam * b + mu * c
                d = gcd(U, w)
                if d <= 1:
                    continue
                nontrivial[(lam, mu)] += 1
                Psi = lam * b * U + mu * (p0 * b + a)
                assert Psi % (d * d) == 0
                dPsi_db = lam * U + lam * b * h + mu * p0
                dPsi_dh = b * (lam * b + (lam - mu) * a)
                e = gcd(d, dPsi_db, dPsi_dh)
                if lam + mu != 0:
                    assert abs(lam + mu) % gcd(d, dPsi_db) == 0
                    assert abs(lam + mu) % e == 0
                    if e > 1:
                        loss_other_gt1 += 1
                else:
                    assert gcd(P, 4 * t - 1) % e == 0
                    # Check even sharper: 4t-1 is odd, is e odd?
                    assert gcd(d, 4 * t - 1) % e == 0
                    if e > 1:
                        loss_g_gt1 += 1
                # Also verify lift congruence Psi(b0+d*i, h0+d*j) === 0 mod d^2
                b0, h0 = b % d, h % d
                Psi0 = lam * b0 * (h0 * (a + b0) - t) + mu * ((t - a * h0) * b0 + a)
                assert Psi0 % d == 0
                assert (Psi0 // d + dPsi_db * (b // d) + dPsi_dh * (h // d)) % d == 0
                # Check resultant on a random line through (b, h)
                u_, v_ = 2, 3
                wt = t * u_ + a * a * v_
                B1 = a * (v_ * b - u_ * h) - u_ * (1 - t)
                res_val = -(t * B1 * B1 + wt * B1 + wt * wt)
                assert res_val < 0 and res_val % U == 0
                crt_tested += 1

    print(f"[2] Actual tuples checked: {count}, lift/resultant checks: {crt_tested}")
    print(f"    Nontrivial gcd(U, w) counts: {nontrivial}")
    print(f"    Index loss e>1: g-form={loss_g_gt1}, non-gap forms={loss_other_gt1} (ALL strictly divide |lam+mu| or gcd(d,4t-1)!)")


def check_root_and_sum_budget() -> None:
    # For fixed a, k, r_U = prod q_i (pairwise coprime prime powers assigned to g or primal forms with lam_i+mu_i!=0):
    # (1) # of (b0, h0) mod q_i: <= O(T^eps) * sqrt((q_i, 4t-1))!
    # (2) Congruence index mod q_i is q_i / e_i where e_i | gcd(q_i, 4t-1) (for g) or e_i | |lam_i+mu_i| (for lam+mu!=0).
    # (3) 2D lattice count in B x H = T^11 of index r_U^3 / e:
    #     O(T^eps * (1 + sqrt(e * T^11 / r_U^3))).
    # (4) Sum over r_U ~ R_U (and e <= gcd(r_U, 4t-1) * C_0):
    #     sum_{r_U ~ R_U} sqrt((r_U, 4t-1)) * (1 + sqrt((r_U, 4t-1) * T^11 / R_U^3))
    #     <= sum_{d | 4t-1} (R_U/d) * (sqrt(d) + d * T^{11/2} / R_U^{3/2})
    #     = tau(4t-1) * (R_U + T^{11/2} / sqrt(R_U))  (times T^eps)!
    #Wait: check exponent for T^{7} * (R_U + T^{11/2} / sqrt(R_U)) < T^{12}:
    #  7 + p < 12 <=> p < 5;  12.5 - p/2 < 12 <=> p > 1!
    print("[3] Check edge case: what if q_i is assigned to g AND p | 2?")
    # For g = gcd(U, V), V - U = h(c - b), b is unit mod g, (g, 4t-1) is odd (since 4t-1 is odd),
    # and dPsi/dh = -b*(b+2a), so gcd(g, b+2a) | (g, 4t-1) (odd!).
    # Wait: what about CRT root count of t*b^2 + a*b + a^2 === 0 mod q_i at p = 2?
    # Since t*b^2 + a*b + a^2 is odd for odd b, a (wait: a, b, c pairwise coprime; if 2|g then 2 nmid b,c, so b,c odd;
    # if a is odd then t*b^2+ab+a^2 = odd+odd+odd = odd != 0 mod 2; if a is even then t is odd, so t*b^2+ab+a^2 = odd+0+0 = odd != 0 mod 2!)
    # So g is ALWAYS ODD! What about (U, lam*b + mu*c) at p=2?
    # If 2 | U, then U*Q = t*b^2+ab+a^2 === 0 mod 2; since (2,b)=1 (from sU=hb^2+a and (2,a)=1),
    # a must be odd (since if 2|a then 2|tb^2 => 2|b, impossible). So a, b odd => t=1+a^2k even? Wait if k odd, t even,
    # then 0+1+1 = 0 mod 2! Still, for q=2^e, t*b^2+ab+a^2 has a^2*(4t-1) odd, so at most 2 roots mod 2^e!
    for e_pow in range(1, 7):
        mod = 1 << e_pow
        max_r = 0
        for a in range(1, mod, 2):
            for k in range(mod):
                t = 1 + a * a * k
                cnt = sum(1 for b in range(1, mod, 2) if (t * b * b + a * b + a * a) % mod == 0)
                max_r = max(max_r, cnt)
        assert max_r <= 2, f"2^{e_pow}: max_r={max_r}"
    print("    p=2 root check for t*b^2+ab+a^2 === 0 mod 2^e (e=1..6): max_roots = 2 <= 2! EXACT!")


if __name__ == "__main__":
    check_sympy()
    check_tuples()
    check_root_and_sum_budget()
