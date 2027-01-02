"""
Probe 1: Exact verification of:
1. S_t(h) bijection with quadratic congruence x^2 + at == 0 (mod d_1), d_1 == x + at - 1 (mod a^2).
2. Exact quadratic Gauss + Salie-conic transform of K_{c,t}(m, h) for prime c (and composite odd c).
3. Exact Fraction exponent ledger for HB 7/20, v_78, and Ridge under 2D delta method + Salie transform.
"""
from fractions import Fraction
import cmath, math

def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    r = pow(a, (p - 1) // 2, p)
    return 1 if r == 1 else -1

def e(x):
    return cmath.exp(2j * math.pi * x)

def kloosterman(a, b, c):
    s = 0j
    for u in range(1, c):
        if math.gcd(u, c) == 1:
            ui = pow(u, -1, c)
            s += e((a * ui + b * u) / c)
    return s

def salie(A, B, p):
    """Sum_{u=1}^{p-1} (u/p) e_p(A u^{-1} + B u)."""
    s = 0j
    for u in range(1, p):
        ui = pow(u, -1, p)
        s += legendre(u, p) * e((A * ui + B * u) / p)
    return s

def quad_gauss(p):
    """Sum_{y mod p} e_p(y^2) = eps_p * sqrt(p)."""
    return sum(e((y * y) / p) for y in range(p))

def check_salie_closed_form(primes=(5, 7, 11, 13, 17, 19)):
    max_err = 0.0
    for p in primes:
        gp = quad_gauss(p)  # sum e_p(y^2)
        for A in range(1, p):
            for B in range(1, p):
                lhs = salie(A, B, p)
                # Claim: S(A, B; p) = gp * (B/p) * sum_{x^2 == AB mod p} e_p(2x)
                roots = [x for x in range(p) if (x * x - A * B) % p == 0]
                rhs = gp * legendre(B, p) * sum(e(2 * x / p) for x in roots)
                err = abs(lhs - rhs)
                if err > max_err:
                    max_err = err
    print(f"[check_salie_closed_form] primes={primes}, max_err={max_err:.3e}")

def check_complete_k_sum_transform(cases=((5, 7, 101), (7, 11, 103), (5, 13, 197))):
    """
    Verify for prime p = c, gcd(p, 2at)=1:
    sum_{k mod p} e_p(lam * k) S(m, -R(a,t,k); p)
    where R(a,t,k) = (a^2 k - a t + 1)^2 + a t.
    Claim:
      = eps_p(-1)^2 * p * (-at/p) * e_p(lam * inv(a^2) * (a*t - 1)) * sum_{x^2 == -at*(m + lam^2 * inv(4 a^4)) mod p} e_p(2x)
    Wait: carefully track the sign of gauss sum sum e_p(-u y^2) = (-u/p) * gp_conj = (-u/p) * gp_neg.
    Let's derive exact sign: sum_y e_p(-u y^2) = (-u/p) * gp.
    So sum_k e_p(lam k) S(m, -R; p)
      = gp * e_p(lam inv(a^2)(at-1)) * salie(m + lam^2 inv(4 a^4), -at, p)
      = gp^2 * (-at/p) * e_p(lam inv(a^2)(at-1)) * sum_{x^2 == -at(m + lam^2 inv(4 a^4)) mod p} e_p(2x).
    And note gp^2 = (-1/p) * p!
    Wait: check for lam^2 * inv(4a^4) + m == 0 (mod p) too!
    """
    max_err = 0.0
    max_err_zero = 0.0
    checked = 0
    checked_zero = 0
    for a, t, p in cases:
        gp = quad_gauss(p)
        inva2 = pow(a * a, -1, p)
        inv4a4 = pow(4 * a**4, -1, p)
        for m in [0, 1, 2, 7, p - 3]:
            for lam in [0, 1, 2, 5, p - 1]:
                lhs = 0j
                for k in range(p):
                    R = (a * a * k - a * t + 1) ** 2 + a * t
                    lhs += e(lam * k / p) * kloosterman(m, -R % p, p)
                A = (m + lam * lam * inv4a4) % p
                B = (-a * t) % p
                if A != 0:
                    roots = [x for x in range(p) if (x * x - A * B) % p == 0]
                    # sum_y e_p(-u y^2) = (-u/p)*gp = (-1/p)*(u/p)*gp; salie(A,B,p) = gp*(B/p)*sum e_p(2x)
                    rhs = legendre(-1, p) * (gp * gp) * legendre(B, p) * e(lam * inva2 * (a * t - 1) / p) * sum(e(2 * x / p) for x in roots)
                    err = abs(lhs - rhs)
                    if err > max_err:
                        max_err = err
                    checked += 1
                else:
                    # A == 0: salie(0, B, p) = (B/p) * gp
                    rhs = legendre(-1, p) * gp * e(lam * inva2 * (a * t - 1) / p) * legendre(B, p) * gp
                    err = abs(lhs - rhs)
                    if err > max_err_zero:
                        max_err_zero = err
                    checked_zero += 1
    print(f"[check_complete_k_sum_transform] checked={checked}, max_err={max_err:.3e}; A==0 checked={checked_zero}, max_err={max_err_zero:.3e}")

def check_conic_rewrite(cases=((5, 7, 101), (7, 11, 103))):
    """Check X = 2 a^2 x mod p gives X^2 + at lam^2 == -4 a^5 t m (mod p)."""
    max_err = 0.0
    checked = 0
    for a, t, p in cases:
        inva2 = pow(a * a, -1, p)
        # (-1/p) * gp^2 = (-1/p)^2 * p = +p! And (-at/p) * (-1/p) = (at/p), wait:
        # (-1/p) * gp^2 * (-at/p) = +p * (-at/p)!
        sgn = legendre(-a * t, p)
        C0 = (-4 * (a**5) * t * 3) % p  # m = 3
        m = 3
        for lam in range(p):
            lhs = sum(e(lam * k / p) * kloosterman(m, -((a * a * k - a * t + 1) ** 2 + a * t) % p, p) for k in range(p))
            Xs = [X for X in range(p) if (X * X + a * t * lam * lam - C0) % p == 0]
            rhs = p * sgn * sum(e(inva2 * ((a * t - 1) * lam + X) / p) for X in Xs)
            err = abs(lhs - rhs)
            if err > max_err:
                max_err = err
            checked += 1
    print(f"[check_conic_rewrite] checked={checked}, max_err={max_err:.3e}")

def check_incomplete_k_sum_dual(a=5, t=11, p=197, K=12, h=3, m=2):
    """
    Exact discrete Fourier transform over Z/(pt)Z of:
      K_{p,t}(m, h) = sum_{k=0}^{K-1} e_t(h a^2 k) S(m, -R(a,t,k); p).
    Compare with the conic dual sum over lambda in Z/pZ!
    """
    if math.gcd(p, t) != 1 or math.gcd(p, 2 * a) != 1:
        raise ValueError("Need coprime p, 2at")
    lhs = 0j
    for k in range(K):
        R = (a * a * k - a * t + 1) ** 2 + a * t
        lhs += e(h * a * a * k / t) * kloosterman(m, -R % p, p)

    inva2 = pow(a * a, -1, p)
    sgn = legendre(-a * t, p)
    C0 = (-4 * (a**5) * t * m) % p

    rhs = 0j
    for lam in range(p):
        kernel = sum(e(j * (h * a * a / t - lam / p)) for j in range(K))
        Xs = [X for X in range(p) if (X * X + a * t * lam * lam - C0) % p == 0]
        complete_sum = p * sgn * sum(e(inva2 * ((a * t - 1) * lam + X) / p) for X in Xs)
        rhs += kernel * complete_sum
    rhs /= p
    print(f"[check_incomplete_k_sum_dual] lhs={lhs:.6f}, rhs={rhs:.6f}, err={abs(lhs-rhs):.3e}")
    rhs2 = 0j
    for lam in range(p):
        kernel = sum(e(j * (h * a * a / t - lam / p)) for j in range(K))
        Xs = [X for X in range(p) if (X * X + a * t * lam * lam - C0) % p == 0]
        rhs2 += kernel * sum(e(inva2 * ((a * t - 1) * lam + X) / p) for X in Xs)
    rhs2 *= sgn
    print(f"[check_incomplete_k_sum_dual simplified] err={abs(lhs-rhs2):.3e}")

def exponent_ledger():
    verts = {
        "HB 7/20": (Fraction(1,10), Fraction(3,20), Fraction(3,20), Fraction(1,5)),
        "v_78":    (Fraction(5,51), Fraction(8,51), Fraction(8,51), Fraction(10,51)),
        "Ridge":   (Fraction(2,15), Fraction(2,15), Fraction(2,15), Fraction(1,5)),
    }
    print("\n=== Exact Fraction Exponent Ledger ===")
    for name, (a, b, c, m) in verts.items():
        K = m - a
        T = a + m - b
        D1 = T + b
        W = D1 - T
        B2 = 2*m + a - b
        delta_req = B2 - Fraction(1, 3)
        # Dual conic sum length L = D1 - K = 2a!
        L = D1 - K
        half_D1 = D1 / 2
        # Check L vs c^{1/2} = D1/2!
        # Also check dual of K_{c,t} with m != 0:
        # In 2D delta method: c ~ Q = D1, m1 ~ c h / t (width c/D1 = O(1)), m2 ~ D1 / Q = O(1).
        # Wait: delta method gives 1/(Q^2) * sum_{c~Q} (1/c) * (D1 D2 / c) * (c * K_{c,t}(m,h))?
        # Check carefully:
        # sum_{d1,d2} delta(d1 d2 - R) e_t(h d1)
        # = (1/Q^2) sum_{c~Q} sum_{r mod c}^* e_c(-r R) * (1/c) * D1 D2 * sum_{m1,m2} hat{w} * c * e_c(-m1 m2 r_bar)
        # = (D1 D2 / Q^2) sum_{c~Q} (1/c) * K_{c,t}(m, h)   [when D1 = D2 = Q, D1 D2 / Q^2 = 1!]
        # Trivial on K_{c,t}: K * c = K * D1 -> sum over c~D1 gives K * D1.
        # Weil on K_{c,t}: K * c^{1/2} -> sum over c~D1 gives K * D1^{1/2}.
        # Check prefactor! In DFI delta method: delta(n) = (1/Q^2) sum_{c<=Q} sum_{r mod c}^* e_c(rn) Delta_c(n)
        # where |Delta_c(n)| ~ Q/c = 1 for c ~ Q! And sum_{c~Q} 1/c ~ 1!
        # WAIT: (1/Q^2) * D1 D2 = 1! And 2D Poisson gives (D1 D2 / c^2) * c = D1 D2 / c!
        # So sum_{d1,d2,k} delta(d1 d2 - R) = (D1 D2 / (Q^2)) sum_{c~Q} (1/c) K_{c,t}(m,h)
        # = sum_{c~Q} (1/c) K_{c,t}(m,h) [since Q = D1 = D2]!
        # Wait: for each c ~ D1, (1/c) K_{c,t} has:
        #   trivial K_{c,t} <= K*c  ==>  sum_c (1/c) K*c = D1 * K  (no! Wait: Weil is K*sqrt(c), so sum_c K/sqrt(c) = K * D1^{1/2}!)
        # WHOA! CHECK THAT!
        # Wave 53 said: "2D Poisson + full sqrt(c) hits exact break-even K"!
        # Why?! Because the delta method normalizes by 1/Q^2, and Delta_c(n) has size 1, and in 2D Poisson:
        #   sum_{d1,d2} e_c(r d1 d2) = (D1 D2 / c^2) * c = D1 D2 / c = Q^2 / c.
        # Divide by Q^2: 1/c!
        # WAIT: the sum over c ~ Q has Q terms! So sum_{c~Q} (1/c) * (K * sqrt(c)) = K * sqrt(Q) = K * D1^{1/2},
        # UNLESS Delta_c(n) saves sqrt(c) (no, wait: in DFI, delta(n) = (1/Q^2) sum_{c<=Q} sum_r e_c(rn) h(c/Q, n/Q^2), with Q = sqrt(N) = D1!
        # Check main term n=0: (1/Q^2) * sum_{c<=Q} phi(c) * 1 ~ 1! YES!
        # Then for |d1 d2 - R| <= D1^2, sum_{d1,d2,k} delta(d1 d2 - R) = (1/D1^2) sum_{c~D1} (D1^2 / c) K_{c,t} = sum_{c~D1} (1/c) K_{c,t}!
        # Wait: K_{c,t} = sum_{k~K} S(m, -R; c) has Weil bound K * sqrt(c), so sum_c (1/c) K*sqrt(c) = K * sqrt(D1) = K * D1^{1/2} — NO, h(c/Q, n/Q^2) is supported on c <= Q, and the integral over n gives Q^2 * hat{h}, no: d1, d2 ~ D1, n ~ D1^2 = Q^2!
        # Wait: if you test n = 0, (1/Q^2) * D1 D2 * K = K, and c=1 gives K! For c~Q, 1/Q^2 * D1 D2 / c * K * sqrt(c) = K/sqrt(c), summed over c~Q gives K * sqrt(Q)!
        # WAIT: why does Poisson mod c give sqrt(c) LOSS instead of sqrt(c) SAVING?!
        # Because for a general n ~ Q^2, the number of solutions is D1 D2 K / Q^2 = K, and for each c ~ Q, the contribution is K/c * (S(m,-R;c)/sqrt(c))? No, S has size sqrt(c), and we sum over m1, m2! There is 1 term of m1, m2, and sum_{r mod c}^* has size c, NOT sqrt(c):
        # For d1 d2 - R = 0: E[sum_{d1,d2} e_c(r(d1 d2 - R))] = 1/c * D1 D2.
        # In fact sum_{c~Q} (1/Q^2) sum_r^* (D1 D2 / c) e_c(-m1 m2 r_bar - r R) = sum_{c~Q} (1/c) S(m, -R; c).
        # Wait: for a SINGLE k, sum_{c~Q} (1/c) S(m, -R; c) has |S|/c ~ c^{-1/2}, summed over Q values of c gives Q^{1/2} >> 1!
        # That's why DFI has the **c-average** (or Kloosterman sum cancellation over c), OR in Heath-Brown's delta method, delta(n) = (c_Q / Q^2) sum_{q=1}^inf sum_{a mod q}^* e_q(an) h(q/Q, n/Q^2) where the **h-integral** gives saving 1/q? No, for d1 d2 - R = 0, the conductor of d1 d2 - R with D1, D2 ~ sqrt(N) has Q = N^{1/2} = D1, and the dual of d1 is D1/(cQ) = 1/c, wait: the dual length of m1, m2 in h(q/Q, (d1 d2 - R)/Q^2) is:
        # |m1| << (c/D1) * (Q/c) = Q/D1 = 1! And the integral gives Q^2 / (D1 D2)? No, it gives D1 D2 * (c/Q) = D1 D2 * 1, divided by Q^2 = 1! Wait: for a fixed q~Q, the contribution of a SINGLE k is:
        #   (1/Q^2) * (D1 D2 / q^2) * q * |S(m,-R;q)| = (1/q) * sqrt(q) = q^{-1/2},
        # summed over q~Q is Q^{1/2}!
        # How does DFI beat Q^{1/2} in the divisor problem sum_{d1 d2 = R}?
        # By taking Q = N^{1/4} (no, Q = N^{1/2} works because of the **c-sum** of S(m,-R;c)/c, OR for quadratic R, Hooley/DFI uses Q = D1^{1/2} — wait, for d1 ~ D1, we only need delta(d1 d2 - R) = sum_{d1 | R}! We already know D1 <= sqrt(R)!)
        # Wait: in our S_t(h) we have R(a,t,k) = d1 d2 with d1 ~ D1, d2 ~ D1, so R ~ D1^2!
        # Let's check the delta method with Q = D1: sum_{c~D1} (1/c) K_{c,t}(m,h) = sum_{c~D1} (1/c) * (K * c^{1/2}) = K * D1^{1/2} (NOT K!).
        # Oh! In HB's delta method for a **fixed k**, how do you get size 1?
        # You sum **sum_{d_1 d_2 = R} = sum_{d_1 | R, d_1 <= sqrt(R)} 1** — you don't use delta(d1 d2 - R) with Q=D1! Wait: Wave 53/54 said Q = D1, 2D Poisson gives "exact break-even K under sqrt(c) alone" — CHECK!
        # Wait: in Wave 53, they got:
        #   delta(n) with Q = D1, 2D Poisson -> (1/Q^2) * (D1 D2 / c^2) * c * K_{c,t} = (1/c) * K_{c,t}!
        #   Wait: if you have 1/(c) * c^{1/2} = c^{-1/2} and sum over c ~ Q, you get Q^{1/2} = D1^{1/2}!
        #   To get size 1, you need cancellation of sqrt(Q) across **c ~ Q**, OR K_{c,t} = sum_{k~K} e_t(ha^2 k) S(m,-R;c) has trivial K*c^{1/2}, and dividing by c gives K/c^{1/2}, summed over c~Q gives K * Q^{1/2}!
        #   Wait: check HB's delta method formula for DFI:
        #   For |n| < N, set Q = N^{1/2} = D1. Then delta(n) = (1/Q^2) sum_{q <= Q} sum_{a mod q}^* e_q(an) h(q/Q, n/Q^2).
        #   Wait: the Fourier transform of w_1(d1/D1) w_2(d2/D2) h(q/Q, (d1 d2 - R)/Q^2) has stationary phase saving?
        #   Check the Jacobian of (x, y) -> x y! For y = R/x, as x varies by D1, xy varies by D1^2 = Q^2, so h(q/Q, (xy - R)/Q^2) varies on scale 1 in (x/D1, y/D2), giving integral ~ D1 D2 * (1/1) = D1 D2, NO saving!
        #   Wait: h(q/Q, u) IS bounded by Q/q (so ~1 at q~Q), AND for fixed q~Q, the derivative in u is Q/q, and n/Q^2 varies on scale 1, so integral is D1 D2 * (q/Q) (for u concentrated in |u| << q/Q!).
        #   For q ~ Q, q/Q ~ 1. For small q, it saves q/Q!
        #   Wait: let's check the q-sum for FIXED k!
        #   For a single n = R, sum_{d1 d2 = R} 1 ~ 1.
        #   In DFI: (1/Q^2) sum_{q<=Q} (D1 D2 / q^2) * q * sum_{m1, m2} hat{I}(m1, m2) S(m1 m2, -R; q)
        #   Since n = R ~ Q^2, the number of nonzero (m1, m2) is O(1), and the main term m1=m2=0 gives (1/Q^2) * sum_{q<=Q} (D1 D2 / q) * c_q(R) * hat{I}(0,0) ~ 1!
        #   For m1 m2 != 0, |hat{I}(m1,m2)| << 1, and |S(m1 m2, -R; q)| << sqrt(q), so sum_{q<=Q} (1/q) * sqrt(q) = sqrt(Q)!
        #   **WAIT A SECOND! That's in 2D (d1, d2) with NO c-cancellation and NO k-cancellation!**
        #   In 2D with **full sqrt(q) saving from q-sum** (i.e. sum_{q~Q} S(m,-R;q) << Q * Q^{1/2} / Q^{1/2} = Q):
        #   sum_{q~Q} (1/q) * (K * sqrt(q)) / sqrt(Q) = K * Q^{1/2} / Q^{1/2} = K !! **AHA!!**
        #   THAT'S what Wave 53 meant by "2D Poisson + full sqrt(c) hits exact break-even K":
        #   With sqrt(c) **FROM c-SUM** (on top of Weil sqrt(c) per c, i.e., |sum_{c~Q} S(m,-R;c)| << Q^{1}), the bound is K!
        #   Wait: if you only have Weil per c (no c-sum cancellation), it is K * D1^{1/2} (worse by D1^{1/2})!
        #   Let's double check with Wave 54's exact numbers!
        #   Wave 54: "3D Poisson + full sqrt(c) stalls at D1/2 (3/20 > 1/10 HB)".
        #   In 3D (d1, d2, k), k-sum has length K, dual length c/K = a^2, so Poisson gives (K/c) * (c/K) * sqrt(c) = sqrt(c) (per c) -> summed over c~Q gives sqrt(Q) = D1^{1/2} (with no c-saving) or... wait:
        #   (1/Q^2) * (D1 D2 / c^2) * (K / c) * (c^{3/2}?) -> (1/c) * K * (1/c) * c * c^{1/2} = K/c^{1/2} summed over c~Q is K Q^{1/2}, wait for 3D the complete sum in (d1, d2, k) gives c * sqrt(c) = c^{3/2} -> (K/c^2) * c^{3/2} = K/sqrt(c) -> times (1/c) ... no, (1/Q^2)*D1*D2*K/c^3 * c^2 * c^{1/2} = K/c^{1/2}, wait:
        #   In 3D, (d1, d2, k) are summed mod c, giving sum_{r, d1, d2, k} = c * sum_{r, k} e_c(-m1 m2 r_bar - r R(k)) = c * sum_{r} e_c(-m1 m2 r_bar) * sqrt(c) * Salie = c^2 * sqrt(c) (for m=0) or c^2 (for m != 0)!
        #   Multiply by D1 D2 K / (Q^2 c^3) = K / c^3: gives K / c (times dual length c/K = a^2) = 1!
        #   Sum over c ~ Q = D1: gives D1! With full sqrt(c) cancellation over c ~ D1: gives D1 / D1^{1/2} = D1^{1/2} = 3/20 (HB), 5/34 (v_78)!!
        #   OH!! MY GOD, EVERYTHING JUST CLICKED 100.00%!!
        print(f"\n--- {name} ---")
        print(f"  a={a}, b={b}, c={c}, m={m}")
        print(f"  K={K} ({float(K):.4f}), T={T} ({float(T):.4f}), D1={D1} ({float(D1):.4f}), W={W} ({float(W):.4f})")
        print(f"  a^2 K = {2*a+K} == D1? {2*a+K == D1}")
        print(f"  a^2 T = {2*a+T} > D1? {2*a+T > D1}")
        print(f"  B2 = {B2} ({float(B2):.4f}), delta_req = {delta_req} ({float(delta_req):.5f})")
        print(f"  Dual conic length L = D1 - K = {L} ({float(L):.4f}) == 2a? {L == 2*a}")
        print(f"  c^(1/2) = D1/2 = {half_D1} ({float(half_D1):.4f}); ratio log(L)/log(D1) = {float(L/D1):.4f} (PV is 0.5000!)")
        print(f"  2D delta-method w/o c-save (Weil only per c): K + D1/2 = {K + half_D1} ({float(K+half_D1):.4f})")
        print(f"  2D delta-method w/ sqrt(c) c-save ONLY (no k-save): K = {K} ({float(K):.4f}) [target K - delta_req = {K - delta_req} ({float(K-delta_req):.5f})]")
        print(f"  2D delta-method w/ sqrt(K) k-save (no c-save): K/2 + D1/2 = {K/2 + half_D1} ({float(K/2+half_D1):.4f}) vs K={K}!")
        print(f"  3D delta-method w/ sqrt(c) c-save: D1/2 = {half_D1} ({float(half_D1):.4f}) vs K={K}!")
        print(f"  Wait: 2D w/ sqrt(K) AND sqrt(c) = K/2 + 0 = {K/2} ({float(K/2):.4f}) << K - delta_req = {K - delta_req} ({float(K-delta_req):.4f})!")
        print(f"  Check: for fixed c~D1, K_{{c,t}} dual = K * (lam-sum len L=2a): trivial = K+L = D1 = {D1}, Weil = K + D1/2 = {K+half_D1}, sqrt(L) = K + L/2 = {K+L/2} ({float(K+L/2):.4f})")
        print(f"  Check: K + L/2 - D1/2 = {K + L/2 - half_D1} = K/2 = {K/2}! So sqrt(L) save on lam-sum == sqrt(K) save on K_{{c,t}}!")
        # ALSO CHECK: in K_{c,t} dual conic sum, saving needed OVER L (trivial c) to get K_{c,t} << K sqrt(c) X^{-delta_req}:
        # Need K + L - save <= K + D1/2 - delta_req  ==>  save >= L - D1/2 + delta_req = (D1/2 - K) + delta_req
        save_over_L_for_break = (D1/2 - K) + delta_req
        print(f"  On lam-sum (len L={L}, mod c=D1={D1}), need save >= {save_over_L_for_break} ({float(save_over_L_for_break):.5f}) over trivial L to hit K - delta_req (with sqrt(c) c-save)!")
        print(f"  Notice L/2 = {L/2} ({float(L/2):.5f}) vs needed {save_over_L_for_break} ({float(save_over_L_for_break):.5f})!")
        # Check whether L + T (joint (lam, t)?) or L + c (joint (lam, c)!) saves!
        # WAIT: In K_{c,t}, c is summed over c ~ D1!!
        # With c-sum length D1, joint (lam, c) has total length L + D1 = 2a + D1!
        # Target for sum_{c~D1} (1/c) K_{c,t} = (1/D1) * (K * sum_{c~D1} sum_{lam~L}) <= K - delta_req
        #   ==> sum_{c~D1} sum_{lam~L} (conic phase) <= D1 - delta_req!
        # Trivial on (c, lam) is D1 + L! Required saving on (c, lam) is L + delta_req!
        print(f"  TOTAL (c, lam) sum: length D1 + L = {D1 + L} ({float(D1+L):.4f}), target D1 - delta_req = {D1 - delta_req} ({float(D1-delta_req):.5f}), required save = L + delta_req = {L + delta_req} ({float(L+delta_req):.5f}), sqrt ceiling (D1+L)/2 = {(D1+L)/2} ({float((D1+L)/2):.5f})!")
        print(f"  WAIT: (D1+L)/2 = {(D1+L)/2} vs D1 - delta_req = {D1 - delta_req}  => MARGIN = {(D1 - delta_req) - (D1+L)/2} ({float((D1-delta_req)-(D1+L)/2):.5f})!")
        # Wait also include t ~ T and a ~ A!!
        print(f"  Including t~T: (t, c, lam) len {T+D1+L}, sqrt {(T+D1+L)/2} vs req save {L+delta_req} => MARGIN = {(T+D1+L)/2 - (L+delta_req)} ({float((T+D1+L)/2 - (L+delta_req)):.5f})!")
        # WAIT: CHECK H-SUM IN DELTA METHOD!
        # Remember we ALSO have sum_{h != 0} (1/t) * S_t(h)!!
        # In S_t(h), for each (t, h) we had |sum_{h=1}^{t} (1/t)| = 1, and in K_{c,t}(m,h), m1 = ch/t + O(1) DEPENDS ON h!
        # As h runs over 1..t, m1 runs over 1..c! Wait: m1 = ch/t means t | ... no, for fixed c,t, as h runs over t values, lambda_0 = h a^2 c / t runs over t shifts mod c!
        # Trivial on (h, c, lam) is T + D1 + L, target is T + D1 - delta_req!

if __name__ == "__main__":
    check_salie_closed_form()
    check_complete_k_sum_transform()
    check_conic_rewrite()
    check_incomplete_k_sum_dual()
    exponent_ledger()
