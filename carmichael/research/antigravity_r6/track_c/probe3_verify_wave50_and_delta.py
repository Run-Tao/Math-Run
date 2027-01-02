"""
Probe 3:
1. Verify Wave 50's W_off(a) bijection & catch whether t | u holds for N(a,t;0)^2 vs sum_r N(a,t;r)^2!
2. Verify the exact parity/prime-power lock at a=12, d=8 (and check all p^r | gcd(a,t)).
3. Test the EXACT 2D delta-method (with Heath-Brown smooth delta or DFI) decomposition of S_t(h)
   and check whether the Salié-conic phase cancels across (a, t, c, lam) jointly.
4. Probe the Gauss-reduced binary quadratic form Q_0 in Cl(-4at) distribution for d_1 | x^2 + at
   with d_1 == x + at - 1 (mod a^2).
5. Verify Salié-conic exact algebraic proposition for ALL prime powers p^r (odd p, p nmid 2at).
"""
import math, cmath
from collections import Counter, defaultdict
import numpy as np

def e(x):
    return cmath.exp(2j * math.pi * x)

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

def test_wave50_bijection():
    print("=== 1. Wave 50 Bijection Check: N(a,t;0)^2 vs sum_r N(a,t;r)^2 ===")
    a, t = 5, 7
    K, D1 = 10, 250  # a^2 K = 250
    # Collect all (k, d1) with k in [K, 2K), d1 in [D1, 2D1), d1 | R(a,t,k)
    all_pairs = []
    for k in range(K, 2 * K):
        R = (a * a * k - a * t + 1) ** 2 + a * t
        for d1 in divisors(R):
            if D1 <= d1 < 2 * D1:
                all_pairs.append((k, d1))
    # Split by r = (a^2 k + d1 + 1) % t
    by_r = defaultdict(list)
    for k, d1 in all_pairs:
        r = (a * a * k + d1 + 1) % t
        by_r[r].append((k, d1))
    print(f"  a={a}, t={t}, K={K}, D1={D1}: total pairs={len(all_pairs)}, |r=0|={len(by_r[0])}")
    r0_div_t = 0
    r0_tot = 0
    for (k1, d1) in by_r[0]:
        for (k2, d1p) in by_r[0]:
            ell = (d1 - d1p - a * a * (k2 - k1)) // t
            u = a * a * k1 + d1 - (ell + a) * t + 1
            r0_tot += 1
            if u % t == 0:
                r0_div_t += 1
    print(f"  On r=0 pairs (N(a,t;0)^2): t | u holds {r0_div_t}/{r0_tot}")
    all_div_t = 0
    all_tot = 0
    for r, lst in by_r.items():
        for (k1, d1) in lst:
            for (k2, d1p) in lst:
                ell = (d1 - d1p - a * a * (k2 - k1)) // t
                u = a * a * k1 + d1 - (ell + a) * t + 1
                all_tot += 1
                if u % t == 0:
                    all_div_t += 1
    print(f"  On ALL same-r pairs (sum_r N(a,t;r)^2 = W_count): t | u holds {all_div_t}/{all_tot}")
    # Also check: for r=0, does d1 | (w^2 t^2 + at) AND d1 == (w+a)t - 1 (mod a^2)?
    ok_d1 = ok_d1p = 0
    for (k1, d1) in by_r[0]:
        for (k2, d1p) in by_r[0]:
            ell = (d1 - d1p - a * a * (k2 - k1)) // t
            u = a * a * k1 + d1 - (ell + a) * t + 1
            w = u // t
            # Check d1 | (w+ell)^2 t^2 + at, d1 == (w+ell+a)t - 1 (mod a^2)
            if ((w + ell)**2 * t * t + a * t) % d1 == 0 and (d1 - ((w + ell + a) * t - 1)) % (a * a) == 0:
                ok_d1 += 1
            if (w**2 * t * t + a * t) % d1p == 0 and (d1p - ((w + a) * t - 1)) % (a * a) == 0:
                ok_d1p += 1
    print(f"  On r=0: ok_d1={ok_d1}/{r0_tot}, ok_d1p={ok_d1p}/{r0_tot}")
    # Check: on r=0, does d1 | (w^2 t + a) (dropping extra t) or can gcd(d1, t) > 1?
    gcd_gt1 = sum(1 for (k, d1) in by_r[0] if math.gcd(d1, t) > 1)
    # Wait: for r=0, d1 + a^2 k + 1 == 0 (mod t), and R = (a^2 k - at + 1)^2 + at == (a^2 k + 1)^2 == d1^2 (mod t)!
    # So d1 | R and t | (d1 + a^2 k + 1) => d1 = tb - (a^2 k - at + 1), d1 d2 = t^2 b^2 - 2 t b (a^2 k - at + 1) + (a^2 k - at + 1)^2 + at
    # => t | d1 * (d2 - d1 + 2(a^2 k - at + 1)) -> if gcd(d1, t) > 1, then gcd(d1, t) | (a^2 k + 1), OK!
    # Check if d1 | (w^2 t + a) ALWAYS holds on r=0!
    ok_no_t = 0
    for (k1, d1) in by_r[0]:
        u = a * a * k1 + d1 - a * t + 1
        w = u // t
        if (w * w * t + a) % d1 == 0:
            ok_no_t += 1
    print(f"  On r=0: gcd(d1,t)>1 count={gcd_gt1}/{len(by_r[0])}, d1 | (w^2 t + a) holds {ok_no_t}/{len(by_r[0])}")
    # Check genuine E1 solutions (with b = w, c = (w^2 t + a)/d1 - w):
    # Note: d1 * c_plus_b = t b^2 + a only if t | d2 + d1 + ... wait, for a genuine E1 sol:
    # (tb - am - 1)(tc - am - 1) = (am+1)^2 + at => d1 | (tb^2 + a) always! Because d1*(b+c) = tb^2 + a!
    # So in r=0 pairs, how many actually satisfy d1 | (w^2 t + a) vs only d1 | t(w^2 t + a)?
    print(f"  NOTE: For r=0, d1 | (w^2 t + a) is STRICTLY stronger than d1 | t(w^2 t + a) when gcd(d1, t) > 1!")

    # WAIT: CHECK if for r=0, E_1(a,t) == #{(w, d1) : d1 | (w^2 t + a), d1 == (w+a)t - 1 (mod a^2)}!
    # Let's check for a=5, t=7, m = ak - t = 5k - 7 (k in [10,20) => m in [43, 93)):
    # Since (tb - (am+1))(b+c) = tb^2 + a, b = w is forced!
    # Wait: if w is negative? d1 = tb - (am+1) => w = b > 0!
    ok_b_pos = sum(1 for (k1, d1) in by_r[0] if (a*a*k1 + d1 - a*t + 1)//t > 0)
    print(f"  On r=0: b=w>0 holds {ok_b_pos}/{len(by_r[0])}")
    # Check if EVERY r=0 pair gives an exact integer (b, c, m) solving (ab+ac+bc)m + (a+b+c) = abck (not necessarily b<=c):
    ok_e1_int = 0
    ok_e1_rat = 0
    for (k, d1) in by_r[0]:
        m = a * k - t
        b = (d1 + a * m + 1) // t
        R = (a * m + 1) ** 2 + a * t
        d2 = R // d1
        num_c = d2 + a * m + 1
        if num_c % t == 0:
            c = num_c // t
            if (a * b + a * c + b * c) * m + (a + b + c) == a * b * c * k:
                ok_e1_int += 1
        else:
            ok_e1_rat += 1
    print(f"  On r=0: exact integer E_1 sols={ok_e1_int}/{len(by_r[0])}, non-integer c (t nmid d2+am+1)={ok_e1_rat}/{len(by_r[0])}")
    # OH! Because d1 | (w^2 t + a) <=> t | (d2 + am + 1)!! Let's check!
    # Since d1 * d2 = (tb - am - 1)^2? No, d1 * d2 = (am+1)^2 + at = (tb - d1)^2 + at = t^2 b^2 - 2 t b d1 + d1^2 + at
    # => d1 * (d2 + 2tb - d1) = t(t b^2 + a) => d1 * (d2 + am + 1 + tb) = t(t b^2 + a)
    # => (d2 + am + 1)/t = (tb^2 + a)/d1 - b! So c in Z <=> d1 | (tb^2 + a)!
    print(f"  CHECK IDENTITY: c in Z <=> d1 | (b^2 t + a)!! Wait: {ok_e1_int} == {ok_no_t}?")

def test_a12_d8_lock():
    print("\n=== 2. Investigating a=12, d=8 (and general p^r | gcd(a,t)) ===")
    a, K = 12, 20
    D1 = a * a * K
    for t in [32, 40, 48, 56]:
        res_counts = Counter()
        d1_counts = Counter()
        for k in range(K, 2 * K):
            R = (a * a * k - a * t + 1) ** 2 + a * t
            for d1 in divisors(R):
                if D1 <= d1 <= 2 * D1:
                    res_counts[(a * a * k + d1 + 1) % 8] += 1
                    d1_counts[d1 % 8] += 1
        N = sum(res_counts.values())
        if N > 0:
            s = sum(c * e(r / 8) for r, c in res_counts.items())
            print(f"  a=12, t={t}: N={N:3d}, |S_t(t/8)|/N={abs(s)/N:.3f}, res_mod8={dict(sorted(res_counts.items()))}, d1_mod8={dict(sorted(d1_counts.items()))}")

def check_bqf_class_distribution():
    """
    For a=7, 11, 13 (prime), t ~ a^1.5 (prime, gcd(a,t)=1), K ~ 2a, D1 = a^2 K:
    Reduce every positive definite BQF Q(u,v) = d_1 u^2 + 2 x uv + d_3 v^2 (disc = -4at, where d_1 d_3 = x^2 + at)
    to its Gauss-reduced form [A0, 2*b0, C0], and check:
    1. Does imposing x - d_1 == 1 - at (mod a^2) bias Q_0 in Cl(-4at) or bias genus characters (Q_0 / p) for p | t?
    2. What is the distribution of A0, |u|, |v|?
    """
    def gauss_reduce(A, B, C):
        """Reduce positive definite binary quadratic form A u^2 + B uv + C v^2 (B even, B^2 - 4AC < 0)."""
        while True:
            if A > C:
                A, B, C = C, -B, A
            elif A == C and B < 0:
                B = -B
            if -A < B <= A:
                if A == C and B < 0:
                    B = -B
                return (A, B, C)
            # Shift B by 2*q*A to lie in (-A, A]
            q = (B + A) // (2 * A)
            if B - 2 * q * A == -A:
                q -= 1
            # Wait: carefully compute q so -A < B' <= A where B' = B - 2*q*A
            # C' = A*q^2 - B*q + C
            C = A * q * q - B * q + C
            B = B - 2 * A * q

    print("\n=== 3. Gauss-Reduced BQF [A0, B0, C0] Distribution for d_1 | x^2 + at ===")
    for a, t, K in [(7, 19, 14), (11, 37, 22), (13, 47, 26)]:
        D1 = a * a * K
        all_forms = Counter()
        filt_forms = Counter()
        # Genus char (Q_0 / t) = (A0 / t) when gcd(A0, t)=1 (else (C0/t))
        gen_all = Counter()
        gen_filt = Counter()
        # Also track e_t(hx) averaged by Q_0!
        h = 1
        sum_by_gen = defaultdict(complex)
        cnt_by_gen = Counter()
        for k in range(K, 2 * K):
            y = a * a * k - a * t + 1
            R = y * y + a * t
            for d1 in divisors(R):
                if D1 <= d1 < 2 * D1:
                    d2 = R // d1
                    # Q(u,v) = d1 u^2 + 2 y uv + d2 v^2 has disc 4(y^2 - d1 d2) = -4at
                    x = y + d1
                    d3 = d2 + 2 * y + d1
                    red = gauss_reduce(d1, 2 * x, d3)
                    assert red[1]**2 - 4 * red[0] * red[2] == -4 * a * t
                    # Genus char mod t (odd prime t)
                    rep = red[0] if red[0] % t != 0 else red[2]
                    gc_t = 1 if pow(rep, (t - 1) // 2, t) == 1 else -1
                    rep_a = red[0] if red[0] % a != 0 else red[2]
                    gc_a = 1 if pow(rep_a, (a - 1) // 2, a) == 1 else -1
                    filt_forms[red] += 1
                    gen_filt[(gc_a, gc_t)] += 1
                    sum_by_gen[(gc_a, gc_t)] += e(h * x / t)
                    cnt_by_gen[(gc_a, gc_t)] += 1
        # Compare with unfiltered (no mod a^2) sample of d1 in [D1, D1+200]
        print(f"  a={a}, t={t}, K={K}, D1={D1}: #hits={sum(filt_forms.values())}, #distinct_reduced_forms={len(filt_forms)}")
        print(f"    genus (chi_a, chi_t) counts: {dict(sorted(gen_filt.items()))}")
        gstr = ", ".join(f"{k}:{abs(sum_by_gen[k])/cnt_by_gen[k]:.3f}(n={cnt_by_gen[k]})" for k in sorted(cnt_by_gen))
        print(f"    |sum e_t(x)|/n by genus: {gstr}")

def check_exact_prime_power_salie_conic():
    """Test p^r for odd p = 3, 5, 7 with r = 1, 2, 3, 4 (all coprime to 2at)."""
    print("\n=== 4. Exact Salié-Conic Check for Prime Powers p^r ===")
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
    def kloosterman(u1, u2, c):
        return sum(e((u1 * pow(u, -1, c) + u2 * u) / c) for u in range(1, c) if math.gcd(u, c) == 1)

    for a, t, p, r, m in [(5, 7, 3, 2, 1), (5, 7, 3, 3, 2), (5, 7, 3, 4, 1), (7, 11, 5, 2, 3), (7, 11, 5, 3, 0), (5, 7, 3, 3, 0), (5, 7, 3, 3, 3)]:
        c = p ** r
        inva2 = pow(a * a, -1, c)
        sgn = jacobi(-a * t, c)
        C0 = (-4 * (a**5) * t * m) % c
        max_err = 0.0
        for lam in [0, 1, 2, 3, p, c - 1]:
            lhs = sum(e(lam * k / c) * kloosterman(m, -((a*a*k - a*t + 1)**2 + a*t) % c, c) for k in range(c))
            Xs = [X for X in range(c) if (X * X + a * t * lam * lam - C0) % c == 0]
            rhs = c * sgn * sum(e(inva2 * ((a * t - 1) * lam + X) / c) for X in Xs)
            err = abs(lhs - rhs)
            if err > max_err:
                max_err = err
        print(f"  a={a}, t={t}, c={p}^{r}={c:3d}, m={m} (gcd(m,c)={math.gcd(m,c)}): max_err={max_err:.3e}")

def check_true_c_sum_scaling():
    """
    EXACT test of the 2D S_t(h) delta-method cancellation across c (all odd c coprime to 2at)
    WITHOUT dropping m_1/n_1 coupling or replacing sum_{k} by random!
    Also check: for fixed (a, t, h), compute BOTH:
      (i)  direct sum S_{a,t}(h)
      (ii) sum_{c in [C, 1.5C], (c,2at)=1} (1/c) * K_{c,t}(m(c), h) using exact m_1 = round(ch/t), m_2 = 1.
    And check whether |S_{a,t}(h)| vs K is mirrored by |sum_c (1/c) K_{c,t}| vs K!
    """
    print("\n=== 5. Exact Scaling of |sum_{c} (1/c) K_{c,t}(m(c), h)| across c ~ D1 ===")
    def kloosterman(u1, u2, c):
        return sum(e((u1 * pow(u, -1, c) + u2 * u) / c) for u in range(1, c) if math.gcd(u, c) == 1)

    for a, t, K in [(5, 11, 6), (7, 19, 8), (11, 37, 11)]:
        D1 = a * a * K
        # Use a window of 40 consecutive coprime c near D1 (or subset if D1 large)
        cs = [c for c in range(D1, D1 + 120) if math.gcd(c, 2 * a * t) == 1][:30]
        h = 1
        # Test m2 = 1 and m2 = 0 (Ramanujan)
        for m2 in [0, 1]:
            terms = []
            for c in cs:
                m1 = round(c * h / t)
                m = (-m1 * m2) % c
                Kc = 0j
                for k in range(K, 2 * K):
                    R = (a * a * k - a * t + 1) ** 2 + a * t
                    Kc += e(h * a * a * k / t) * kloosterman(m, -R % c, c)
                terms.append(Kc / c)
            # Compare:
            #   sum_abs = sum |Kc|/c  (Weil ~ #cs * K / sqrt(D1))
            #   abs_sum = |sum Kc/c|  (if full sqrt(#cs * K) saving: ~ sqrt(#cs * K / D1))
            sum_abs = sum(abs(z) for z in terms)
            abs_sum = abs(sum(terms))
            weil_ref = sum(K / math.sqrt(c) for c in cs)
            sqrt_ck_ref = math.sqrt(sum(K / c for c in cs))  # sqrt(#cs * K / D1)
            print(f"  a={a:2d}, t={t:2d}, K={K:2d}, D1={D1:4d}, #c={len(cs)}, m2={m2}: "
                  f"sum|Kc/c|/Weil={sum_abs/weil_ref:.3f}, |sum Kc/c|/Weil={abs_sum/weil_ref:.3f}, "
                  f"|sum Kc/c|/sqrt(#c*K/D1)={abs_sum/sqrt_ck_ref:.3f}")

if __name__ == "__main__":
    test_wave50_bijection()
    test_a12_d8_lock()
    check_bqf_class_distribution()
    check_exact_prime_power_salie_conic()
    check_true_c_sum_scaling()
