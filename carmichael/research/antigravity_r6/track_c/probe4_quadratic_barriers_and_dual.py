"""
Probe 4:
1. Verify simplified D = at identity:
     sum_{k mod c} e_c(a^2 V k) S(m, -R(a,t,k); c) = c * (-D/c) * sum_{Z^2 + D(V^2 + 4m) == 0 (mod c)} e_c((D-1)V + Z)
   for odd c coprime to 2D.
2. Check Weil/Deligne shift-correlation of f(lam) = T_p(lam; a, t, m):
     C(r) = sum_{lam mod p} f(lam) * conj(f(lam + r))
   Verify exact bad shifts r == 0 and r^2 == -16 a^4 m (mod p) (when -m is a QR mod p),
   and |C(r)| / sqrt(p) = O(1) for all generic r!
3. Check exact 2D delta-method (m_2 = 0 Ramanujan vs m_2 != 0 Kloosterman) and how
   d = t / gcd(h, t) behaves in the m_2 = 0 term!
4. Check (a, t)-averaged cancellation of K_{c,t}(m(c,t,h), h) at HB scaling,
   plus test whether the m_1-fixed sub-interval sum of S(-m1*m2, -R; c) shows sqrt cancellation!
5. Exact Fraction barrier ledger for all Track C candidate mechanisms.
"""
import math, cmath
from fractions import Fraction
import numpy as np

def e(x):
    return cmath.exp(2j * math.pi * x)

def jacobi(a, n):
    a %= n
    res = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: res = -res
        a %= n
    return res if n == 1 else 0

def sqrt_mod_p(n, p):
    n %= p
    if n == 0: return [0]
    if pow(n, (p - 1) // 2, p) != 1: return []
    if p % 4 == 3:
        r = pow(n, (p + 1) // 4, p)
        return [r, p - r]
    q, s = p - 1, 0
    while q % 2 == 0:
        q //= 2
        s += 1
    z = 2
    while pow(z, (p - 1) // 2, p) != p - 1:
        z += 1
    M, c, t_, R = s, pow(z, q, p), pow(n, q, p), pow(n, (q + 1) // 2, p)
    while t_ != 1:
        i = 1
        tt = (t_ * t_) % p
        while tt != 1:
            tt = (tt * tt) % p
            i += 1
        b = pow(c, 1 << (M - i - 1), p)
        M, c, t_, R = i, (b * b) % p, (t_ * b * b) % p, (R * b) % p
    return [R, p - R]

def kloosterman(u1, u2, c):
    return sum(e((u1 * pow(u, -1, c) + u2 * u) / c) for u in range(1, c) if math.gcd(u, c) == 1)

def test_D_form_identity():
    print("=== 1. Simplified D = at Conic Identity Verification ===")
    cases = [(5, 7, 101, 2), (7, 11, 103, 3), (5, 7, 33, 2), (5, 7, 27, 4), (5, 7, 121, 0)]
    for a, t, c, m in cases:
        D = a * t
        sgn = jacobi(-D, c)
        max_err = 0.0
        for V in [0, 1, 2, 5, c - 3]:
            lhs = sum(e((a * a * V * k) / c) * kloosterman(m, -((a*a*k - D + 1)**2 + D) % c, c) for k in range(c))
            rhs_val = (-D * (V * V + 4 * m)) % c
            Zs = [Z for Z in range(c) if (Z * Z - rhs_val) % c == 0]
            rhs = c * sgn * sum(e(((D - 1) * V + Z) / c) for Z in Zs)
            max_err = max(max_err, abs(lhs - rhs))
        print(f"  a={a}, t={t}, D={D:2d}, c={c:3d}, m={m}: max_err={max_err:.3e}")

def test_shift_correlation_weil():
    print("\n=== 2. Shift-Correlation / Deligne Monodromy Check on f(V) ===")
    # Use the simplified V-variable form g(V) = sum_{Z^2 + D(V^2 + 4m) == 0 (mod p)} e_p((D-1)V + Z)
    # Note f(a^2 V) = g(V), so bad shift in V is dV^2 == -16 m (mod p), i.e., -m is a QR!
    for p, D, m in [(101, 35, 1), (101, 35, 2), (103, 77, 1), (199, 55, 3), (307, 77, 2), (307, 77, 1)]:
        g = []
        for V in range(p):
            rhs = (-D * (V * V + 4 * m)) % p
            Zs = sqrt_mod_p(rhs, p)
            g.append(sum(e(((D - 1) * V + Z) / p) for Z in Zs))
        bad_shifts = set(sqrt_mod_p((-16 * m) % p, p))
        gen_vals = []
        bad_vals = []
        diag = sum(abs(z)**2 for z in g)
        for r in range(1, p):
            cr = sum(g[V] * g[(V + r) % p].conjugate() for V in range(p))
            if r in bad_shifts:
                bad_vals.append((r, abs(cr) / p))
            else:
                gen_vals.append(abs(cr) / math.sqrt(p))
        print(f"  p={p:3d}, D={D:2d}, m={m}, (-m/p)={jacobi(-m,p):+d}: diag/p={diag/p:.3f}, "
              f"generic max|C(r)|/sqrt(p)={max(gen_vals):.3f}, mean={np.mean(gen_vals):.3f}, "
              f"bad_shifts={[(r, round(v,3)) for r, v in bad_vals]}")

def test_exact_2d_poisson_and_m2_zero():
    """
    Exact check of 2D Poisson on sum_{d1, d2} w(d1) w(d2) e_t(h d1) e_c(r d1 d2) for general g = gcd(c, t)!
    Verify formula numerically to machine precision AND measure the m_2 = 0 Ramanujan term!
    """
    print("\n=== 3. Exact 2D Poisson (with g=gcd(c,t)) Verification ===")
    def gauss_w(x, x0, sig):
        return math.exp(-((x - x0) / sig) ** 2)

    for c, t, h in [(15, 10, 3), (12, 18, 5), (11, 7, 2), (21, 14, 7)]:
        g = math.gcd(c, t)
        c1, t1 = c // g, t // g
        r = 1
        while math.gcd(r, c) != 1: r += 1
        x0, sig = 20.0, 5.0
        # Direct sum
        lhs = 0j
        for d1 in range(-20, 65):
            w1 = gauss_w(d1, x0, sig)
            if w1 < 1e-14: continue
            for d2 in range(-20, 65):
                w2 = gauss_w(d2, x0, sig)
                if w2 < 1e-14: continue
                lhs += w1 * w2 * e(h * d1 / t) * e(r * d1 * d2 / c)
        # Poisson mod c in BOTH d1 and d2:
        #   sum_{d1,d2} w1(d1) e(h d1/t) w2(d2) e(r d1 d2 / c)
        #   = (1/c) sum_{m1, m2 in Z} W1(m1/c - h/t) W2(m2/c) e_c(-m1 m2 r_bar)
        # where W(xi) = int w(x) e(-x xi) dx = sqrt(pi)*sig * exp(-pi^2 sig^2 xi^2) * e(-x0 xi).
        def W(xi):
            return math.sqrt(math.pi) * sig * math.exp(-(math.pi * sig * xi) ** 2) * e(-x0 * xi)
        ri = pow(r, -1, c)
        rhs = 0j
        # Choose m1 around c*h/t, m2 around 0
        m1_c = round(c * h / t)
        for m1 in range(m1_c - 20, m1_c + 21):
            w1h = W(m1 / c - h / t)
            if abs(w1h) < 1e-14: continue
            for m2 in range(-20, 21):
                w2h = W(m2 / c)
                if abs(w2h) < 1e-14: continue
                rhs += w1h * w2h * e((-m1 * m2 * ri) / c)
        rhs /= c
        print(f"  c={c:2d}, t={t:2d}, g={g}, h={h}: lhs={lhs:.6f}, err={abs(lhs-rhs):.3e}")
        # Check exact identity m1*t1 - c1*h == n1' (dual freq mod c*t1):
        # Notice m1/c - h/t = (m1*t1 - c1*h) / (c*t1)!
        # So the ONLY condition on n1' = m1*t1 - c1*h is n1' == -c1*h (mod t1),
        # and e_c(-m1 m2 r_bar) = e_c(-(n1' + c1*h)*m2*inv(t1)_c1 ...)! Wait: when g > 1, t1 is NOT coprime to g!
        # That's why doing Poisson mod c in (d1, d2) directly works uniformly for ALL g = gcd(c, t)!

def test_m2_zero_ramanujan_vs_mnz():
    """
    Compare m2 = 0 (Ramanujan sum) vs m2 != 0 in the true 2D delta-method proxy
    for BOTH small d = t/gcd(h,t) = 2 (parity lock) and large d!
    """
    print("\n=== 4. Ramanujan (m2=0) vs Kloosterman (m2=1) for d=2 vs d=t (prime t) ===")
    for a, t, K in [(5, 10, 5), (5, 11, 5), (7, 14, 7), (7, 19, 7)]:
        D1 = a * a * K
        hs = [t // 2, 1, 3] if t % 2 == 0 else [1, 3, 5]
        cs = [c for c in range(D1, D1 + 60) if math.gcd(c, 2 * a * t) == 1][:25]
        for h in hs:
            den = t // math.gcd(h, t)
            s_m0 = 0j
            s_m1 = 0j
            for c in cs:
                m1_c = round(c * h / t)
                ram = 0j
                klo = 0j
                for k in range(K, 2 * K):
                    R = (a * a * k - a * t + 1) ** 2 + a * t
                    pk = e(h * a * a * k / t)
                    for m1 in range(m1_c - 1, m1_c + 2):
                        w1 = math.exp(-((m1 * t - c * h) / t) ** 2)
                        if w1 < 1e-3: continue
                        ram += w1 * pk * kloosterman(0, -R % c, c)
                        klo += w1 * pk * kloosterman((-m1) % c, -R % c, c)
                s_m0 += ram / c
                s_m1 += klo / c
            print(f"  a={a:2d}, t={t:2d}, h={h:2d} (d={den:2d}): |m2=0|/K={abs(s_m0)/K:.3f}, |m2=1|/K={abs(s_m1)/K:.3f}")

def test_at_averaged_kloosterman():
    """
    Test joint (a, t)-averaged cancellation of K_{p,t}(m, h) at fixed prime p ~ A^3,
    with a in [A, 2A), t in [T, 2T), K = A, h = 1.
    """
    print("\n=== 5. Joint (a, t)-Averaged Cancellation of K_{p,t}(m, h) (fixed prime p ~ A^3) ===")
    for A, T, p in [(5, 11, 251), (7, 19, 683), (9, 27, 1459)]:
        K = A
        pairs = [(a, t) for a in range(A, 2 * A) for t in range(T, 2 * T) if math.gcd(p, 2 * a * t) == 1]
        if len(pairs) > 40:
            step = max(1, len(pairs) // 40)
            pairs = pairs[::step]
        vals = []
        # Precompute inverses mod p once!
        invs = [0] + [pow(u, -1, p) for u in range(1, p)]
        us = np.arange(1, p, dtype=np.int64)
        uis = np.array(invs[1:], dtype=np.int64)
        two_pi_i_over_p = 2j * math.pi / p
        for a, t in pairs:
            h = 1
            m1 = round(p * h / t)
            m = (-m1) % p
            D = a * t
            Kc = 0j
            for k in range(K, 2 * K):
                R = (a * a * k - D + 1) ** 2 + D
                phases = ((m * uis + (-R % p) * us) % p) * two_pi_i_over_p
                kl = np.exp(phases).sum()
                Kc += e(h * a * a * k / t) * kl
            vals.append(Kc)
        rms = math.sqrt(sum(abs(z)**2 for z in vals) / len(vals))
        tot = abs(sum(vals))
        N = len(vals)
        print(f"  A={A}, T={T}, p={p:4d}, K={K}, #at={N:2d}: "
              f"RMS/(K*sqrt(p))={rms/(K*math.sqrt(p)):.3f}, "
              f"RMS/sqrt(K*p)={rms/math.sqrt(K*p):.3f}, "
              f"|sum_at|/sqrt(#at*K*p)={tot/math.sqrt(N*K*p):.3f}")

def fraction_barrier_ledger():
    print("\n=== 6. Exact Fraction Barrier Ledger (Track C) ===")
    verts = {
        "HB 7/20": (Fraction(1,10), Fraction(3,20), Fraction(3,20), Fraction(1,5)),
        "v_78":    (Fraction(5,51), Fraction(8,51), Fraction(8,51), Fraction(10,51)),
        "Ridge":   (Fraction(2,15), Fraction(2,15), Fraction(2,15), Fraction(1,5)),
    }
    for name, (a, b, c, m) in verts.items():
        K = m - a
        T = a + m - b
        D1 = T + b
        L = D1 - K  # = 2a
        B2 = 2*m + a - b
        delta_req = B2 - Fraction(1, 3)
        print(f"\n  [{name}] a={a}, b={b}, c={c}, m={m} | K={K}, T={T}, D1={D1}, L={L}, delta_req={delta_req}")
        # 1. CS(mu | c) diagonal: D1/2 vs K
        print(f"    1. CS(mu|c) diag = D1/2 = {D1/2} vs K = {K}  (excess {D1/2 - K})")
        # 2. CS(k | c) off-diag Weil: (K + D1)/2 vs K
        print(f"    2. CS(k|c) c1!=c2 Weil (sqrt) = (K+D1)/2 = {(K+D1)/2} vs K = {K}  (excess {(K+D1)/2 - K})")
        # 3. Additive mod a^2 detection under sqrt(D1): D1/2 vs K
        print(f"    3. Additive mod-a^2 detection + sqrt(D1) = D1/2 = {D1/2} vs K = {K}  (excess {D1/2 - K})")
        # 4. Shift lam -> lam + r (Holder 2l) at R = L: exponent approaches L - 1/(2l)*(L - D1/2)
        lim_exp = L - (L - D1/2) * 0  # as l -> inf
        l1_exp = L/2 + D1/4
        print(f"    4. Shift lam+r (l=1) = L/2+D1/4 = {l1_exp} vs Weil D1/2 = {D1/2} (excess {l1_exp - D1/2}); inf-l lim = {L}")
        # 5. Shift k -> k + r (Holder 2l) on K_{p,t}: K^{-1/(2l)} * p^{1/(4l)} factor
        k_ratio = D1/2 - K
        print(f"    5. Shift k+r on K_{{p,t}}: log(p^(1/2)/K) = {k_ratio} > 0 (LOSES for all l!)")
        # 6. Single-(m,R) Gamma_0(t) Kuznetsov: T/2 + K vs K (and with sqrt(K): T/2 + K/2 vs K)
        print(f"    6. Single-(m,R) Gamma_0(t) Kuz = K+T/2 = {K+T/2} vs K={K}; w/ sqrt(K): {K/2+T/2} vs K={K}")
        # 7. Exact 0 < at < d1 gap: D1 - (a+T)
        print(f"    7. Discriminant gap D1 - (a+T) = {D1 - (a + T)} ({float(D1 - (a+T)):.5f})")
        # 8. Small denominator d <= H0 free range: H0 + a + K <= 1/3
        print(f"    8. Free small-denom cutoff H0 <= 1/3 - M = {Fraction(1,3) - m} ({float(Fraction(1,3)-m):.5f})")
        # 9. Farey LS (IF c(x) were t-indep!): max(D1, 2T) + K - T + a vs 2/3 - a - t -> check a + max(D1, 2T) + K - T vs 2/3 - t
        lhs_ls = a + max(D1, 2*T) + K - T
        rhs_ls = Fraction(2, 3) - a - T
        print(f"    9. Idealized (t-indep) Farey LS: {lhs_ls} vs {rhs_ls} (margin {rhs_ls - lhs_ls}; penalty for t-dep via CS(t) = +{T})")
        # 10. Dual conic length ratio log(L)/log(D1)
        print(f"   10. log(L)/log(D1) = {L/D1} = {float(L/D1):.4f}; log(K)/log(D1) = {K/D1} = {float(K/D1):.4f}")
        # 11. Joint (c, lam) sqrt ceiling vs target D1 - delta_req
        print(f"   11. Joint (c,lam) sqrt=(D1+L)/2={(D1+L)/2} vs target D1-delta_req={D1-delta_req} (margin {(D1-delta_req)-(D1+L)/2})")
        # 12. E_1(a,m) j-range J = T - a
        print(f"   12. E_1(a,m) length J = T - a = {T - a} ({float(T-a):.5f}), J/2 = {(T-a)/2} vs delta_req={delta_req}")
        # 13. Conic divisor swap c | Y^2 + a*eta^2 + 4a^5 t^2 n1 m2: a*eta^2 = a + 2(T + 2a) = 5a + 2T
        rhs_sz = 5*a + 2*T
        print(f"   13. Conic divisor swap: rhs size 5a+2T = {rhs_sz} vs c=D1={D1} (comp c'={rhs_sz-D1} >> D1!)")

if __name__ == "__main__":
    test_D_form_identity()
    test_shift_correlation_weil()
    test_exact_2d_poisson_and_m2_zero()
    test_m2_zero_ramanujan_vs_mnz()
    test_at_averaged_kloosterman()
    fraction_barrier_ledger()
