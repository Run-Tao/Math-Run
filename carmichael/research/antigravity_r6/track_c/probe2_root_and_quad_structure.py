"""
Probe 2: Deep structural probes on S_t(h) and the Salié-conic dual of K_{c,t}(m,h).
1. Verify composite odd c multiplicative / Salie-conic formula (and prime power p^2, p^3!).
2. Check conic dual sum C_{p,t}(m, h) cancellation across:
   - fixed (a, t, p, m, h): partial sums in lambda around lambda_0 = round(h a^2 p / t)
   - m = 0 (Ramanujan) vs m != 0 (genuine Kloosterman)
   - joint (p, lambda) cancellation over p in [P, 2P]!
3. Check S_t(h) exact root distribution in (x, d_1) picture:
   - Parity lock at d = t/gcd(h,t) = 2, plus check d = 3, 4, 6, 8, and prime-power t (p^2 | t)!
   - Correlation between e_t(h a^2 k) and e_t(h d_1).
   - Check gcd(a, t) > 1 and even a!
   - Check binary quadratic form class / genus bias of d_1 | x^2 + at with d_1 == x + at - 1 (mod a^2).
"""
import cmath, math
from collections import defaultdict
import numpy as np

def e(x):
    return cmath.exp(2j * math.pi * x)

def jacobi(a, n):
    """Exact Jacobi symbol (a/n) for odd positive n."""
    assert n > 0 and n % 2 == 1
    a %= n
    res = 1
    while a != 0:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            res = -res
        a %= n
    return res if n == 1 else 0

def kloosterman(a, b, c):
    s = 0j
    for u in range(1, c):
        if math.gcd(u, c) == 1:
            ui = pow(u, -1, c)
            s += e((a * ui + b * u) / c)
    return s

def check_composite_salie_conic():
    """
    Test whether the complete k-sum identity:
      sum_{k mod c} e_c(lam * k) S(m, -R(a,t,k); c)
        == c * (-at/c) * sum_{X mod c: X^2 + at lam^2 == -4 a^5 t m (mod c)} e_c(inv(a^2) * ((at-1)*lam + X))
    holds for ALL odd composite squarefree c with gcd(c, 2at)=1, and check prime powers p^2!
    """
    cases = [
        (5, 7, 33, 2),    # 3*11, gcd(33, 70)=1
        (5, 7, 39, 3),    # 3*13
        (5, 7, 51, 4),    # 3*17
        (5, 7, 143, 2),   # 11*13
        (5, 7, 9, 2),     # p^2 = 3^2
        (5, 7, 27, 2),    # p^3 = 3^3
        (5, 7, 121, 2),   # p^2 = 11^2
    ]
    print("=== Composite / Prime-Power Complete k-Sum Conic Identity ===")
    for a, t, c, m in cases:
        if math.gcd(c, 2 * a * t) != 1:
            print(f"  SKIP c={c}")
            continue
        inva2 = pow(a * a, -1, c)
        sgn = jacobi(-a * t, c)
        C0 = (-4 * (a**5) * t * m) % c
        max_err = 0.0
        for lam in [0, 1, 2, 5, 11, c - 1]:
            lam %= c
            lhs = sum(e(lam * k / c) * kloosterman(m, -((a * a * k - a * t + 1) ** 2 + a * t) % c, c) for k in range(c))
            Xs = [X for X in range(c) if (X * X + a * t * lam * lam - C0) % c == 0]
            rhs = c * sgn * sum(e(inva2 * ((a * t - 1) * lam + X) / c) for X in Xs)
            err = abs(lhs - rhs)
            if err > max_err:
                max_err = err
        # Also test when gcd(m, c) > 1 or p | (X^2 + at lam^2 - C0)!
        max_err_m0 = 0.0
        for lam in [0, 1, 3, c - 2]:
            lam %= c
            lhs = sum(e(lam * k / c) * kloosterman(0, -((a * a * k - a * t + 1) ** 2 + a * t) % c, c) for k in range(c))
            Xs = [X for X in range(c) if (X * X + a * t * lam * lam) % c == 0]
            rhs = c * sgn * sum(e(inva2 * ((a * t - 1) * lam + X) / c) for X in Xs)
            err = abs(lhs - rhs)
            if err > max_err_m0:
                max_err_m0 = err
        print(f"  a={a}, t={t}, c={c:3d}, m={m}: max_err={max_err:.3e}, m=0 max_err={max_err_m0:.3e}")

def check_bad_primes_c_div_a_or_t_or_2():
    """Check what happens when p | t, p | a, or p = 2."""
    print("\n=== Bad-Prime Complete k-Sum Norms (vs c^(3/2) generic scale) ===")
    for a, t, c, m, label in [
        (5, 7, 7, 2, "c=t"),
        (5, 7, 49, 2, "c=t^2"),
        (5, 7, 5, 2, "c=a"),
        (5, 7, 25, 2, "c=a^2"),
        (5, 7, 2, 1, "c=2"),
        (5, 7, 4, 1, "c=4"),
        (5, 7, 8, 1, "c=8"),
        (5, 7, 16, 1, "c=16"),
    ]:
        vals = []
        for lam in range(c):
            val = sum(e(lam * k / c) * kloosterman(m, -((a * a * k - a * t + 1) ** 2 + a * t) % c, c) for k in range(c))
            vals.append(abs(val))
        print(f"  {label:6s} (c={c:2d}): max|sum|/c={max(vals)/c:.3f}, mean|sum|/c={np.mean(vals)/c:.3f}, vals[0]/c={vals[0]/c:.3f}")

def check_m0_vs_mnz_dual_c_sum():
    """
    Check joint (p, lam) sum for prime p in [P, 2P] at HB-like scaling:
    A ~ a, T ~ a^1.5, K ~ a, P ~ a^3, L ~ a^2!
    Actually compare the exact dual sum:
      S_dual(p; m, h) = (-at/p) * sum_{lam in [lam0 - L/2, lam0 + L/2]} sum_{X^2 + at lam^2 == -4 a^5 t m (mod p)} e_p(inv(a^2) ((at-1) lam + X))
    and check RMS(|S_dual|) / sqrt(L) AND the p-averaged sum |sum_{p~P} S_dual(p)| / sqrt(N_p * L)!
    Wait: ALSO check m = 0 vs m = 1, 2, and check m_1 = round(p*h/t), m_2 = 1!
    """
    def is_prime(n):
        if n < 2: return False
        if n % 2 == 0: return n == 2
        d = 3
        while d * d <= n:
            if n % d == 0: return False
            d += 2
        return True

    def sqrt_mod_p(n, p):
        n %= p
        if n == 0: return [0]
        if pow(n, (p - 1) // 2, p) != 1: return []
        if p % 4 == 3:
            r = pow(n, (p + 1) // 4, p)
            return [r, p - r]
        # Tonelli-Shanks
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

    print("\n=== Joint (p, lambda) Cancellation in Salié-Conic Dual Sum (HB scaling a, t~a^1.5, P~a^3, L=a^2) ===")
    for a in [5, 7, 11, 13]:
        t = int(round(a ** 1.5))
        if t % 2 == 0: t += 1
        while math.gcd(a, t) > 1: t += 2
        P = a ** 3
        L = a ** 2
        primes = [p for p in range(P, int(1.35 * P)) if is_prime(p) and math.gcd(p, 2 * a * t) == 1]
        if len(primes) > 120:
            step = max(1, len(primes) // 120)
            primes = primes[::step]
        h = 1 if t > 3 else 1
        for mode in ["m=0", "m=fixed_1", "m=delta_n1_m2=1"]:
            per_p = []
            tot_terms = 0
            tot_sum = 0j
            for p in primes:
                inva2 = pow(a * a, -1, p)
                sgn = jacobi(-a * t, p)
                if mode == "m=0":
                    m = 0
                elif mode == "m=fixed_1":
                    m = 1
                else:
                    # True 2D delta-method frequency: m1 = round(p*h/t), n1 = m1*t - p*h, m = -n1 * m2 * inv(t)_p with m2=1
                    m1 = round(p * h / t)
                    n1 = m1 * t - p * h
                    m = (-n1 * pow(t, -1, p)) % p
                C0 = (-4 * (a**5) * t * m) % p
                lam0 = round(h * a * a * p / t)
                val = 0j
                cnt = 0
                for dlam in range(-(L // 2), L // 2 + 1):
                    lam = (lam0 + dlam) % p
                    rhs = (C0 - a * t * lam * lam) % p
                    roots = sqrt_mod_p(rhs, p)
                    cnt += len(roots)
                    for X in roots:
                        val += e(inva2 * ((a * t - 1) * lam + X) / p)
                val *= sgn
                per_p.append(val)
                tot_terms += cnt
                tot_sum += val
            rms = math.sqrt(sum(abs(v)**2 for v in per_p) / len(per_p))
            avg_L = tot_terms / len(primes)
            print(f"  a={a:2d}, t={t:2d}, P={P:4d}, L={L:3d}, #p={len(primes):3d}, {mode:16s}: "
                  f"RMS/sqrt(L)={rms/math.sqrt(avg_L):.3f}, |sum_p|/sqrt(#p*L)={abs(tot_sum)/math.sqrt(tot_terms):.3f}, "
                  f"|sum_p|/(#p*L)={abs(tot_sum)/tot_terms:.4f}")

def check_st_root_and_conductor_anomalies():
    """
    Exact S_t(h) structural probe:
    1. Check all denominators d = t / gcd(h, t) across prime-power t (e.g. 2^k, 3^k, 5^k, 2*p, 4*p)
       and both odd and even a, to catch ANY hidden lock besides d = 2 (odd a, even t)!
    2. Check correlation between e_t(h a^2 k) and e_t(h d_1).
    3. Check exact distribution of d_1 mod a^2 and x mod t in the (x, d_1) picture.
    """
    def divisors_in_range(n, lo, hi):
        # Simple fast factoring for n <= 10^10
        f = {}
        tmp = n
        d = 2
        while d * d <= tmp:
            if tmp % d == 0:
                cnt = 0
                while tmp % d == 0:
                    tmp //= d
                    cnt += 1
                f[d] = cnt
            d += 1 if d == 2 else 2
        if tmp > 1:
            f[tmp] = 1
        divs = [1]
        for p, ex in f.items():
            cur = []
            pe = 1
            for _ in range(ex + 1):
                for x in divs:
                    cur.append(x * pe)
                pe *= p
            divs = cur
        return [x for x in divs if lo <= x <= hi]

    print("\n=== S_t(h) Denominator / Parity / Prime-Power Lock Scan ===")
    for a in [11, 12, 13, 15, 16, 17]:
        K = max(20, int(1.5 * a))
        # HB: T ~ a^1.5, D1 ~ a^3
        T = int(round(a ** 1.5))
        D1 = a * a * K
        # Test a curated set of t near T: even, mult of 4, mult of 8, mult of 3, 9, mult of a, prime
        candidates = set()
        for t in range(max(4, T - 10), T + 25):
            if t % 4 == 0 or t % 8 == 0 or t % 9 == 0 or t % a == 0 or t % 6 == 0:
                candidates.add(t)
        # Ensure at least one prime t
        for t in range(T, T + 30):
            if all(t % q != 0 for q in range(2, int(t**0.5) + 1)):
                candidates.add(t)
                break
        by_denom = defaultdict(list)
        corr_list = []
        for t in sorted(candidates):
            pairs = []
            for k in range(K, 2 * K):
                R = (a * a * k - a * t + 1) ** 2 + a * t
                for d1 in divisors_in_range(R, D1, 2 * D1):
                    pairs.append((k, d1))
            if not pairs:
                continue
            N = len(pairs)
            for h in range(1, t):
                den = t // math.gcd(h, t)
                if den <= 16 or h in (1, 2, 3, t // 3, t // 4, t // 2):
                    s_tot = 0j
                    s_k = 0j
                    s_d = 0j
                    for k, d1 in pairs:
                        pk = e(h * a * a * k / t)
                        pd = e(h * (d1 + 1) / t)
                        s_tot += pk * pd
                        s_k += pk
                        s_d += pd
                    by_denom[min(den, 999)].append(abs(s_tot) / N)
                    if den > 8 and h == 1:
                        corr_list.append((abs(s_tot)/N, abs(s_k)/N, abs(s_d)/N))
        spikes = []
        for den in sorted(by_denom):
            mean_r = np.mean(by_denom[den])
            if den <= 12 or mean_r > 0.35:
                spikes.append(f"d={den}:{mean_r:.3f}(n={len(by_denom[den])})")
        c_str = ""
        if corr_list:
            mt, mk, md = np.mean([x[0] for x in corr_list]), np.mean([x[1] for x in corr_list]), np.mean([x[2] for x in corr_list])
            c_str = f" | h=1: |S|/N={mt:.3f}, |S_k|/N={mk:.3f}, |S_d|/N={md:.3f}"
        print(f"  a={a:2d}, K={K:2d}, D1={D1:5d}: " + ", ".join(spikes[:10]) + c_str)

def check_exact_mod_m_locks():
    """Find EVERY (a, t, h) lock where (a^2 k + d_1 + 1) mod d is constant or restricted for small d!"""
    print("\n=== Exact Algebraic Restriction of (a^2 k + d_1 + 1) mod d for d in {2,3,4,5,6,8,9,12} ===")
    for d in [2, 3, 4, 5, 6, 8, 9, 12]:
        locked = []
        for a_r in range(1, min(d + 1, 13)):
            if math.gcd(a_r, d) == 1 or d in (4, 6, 8, 9, 12):
                # Since d | t, R(a,t,k) == (a^2 k + 1)^2 (mod d)!
                # So d_1 | R(a,t,k) only restricts d_1 mod d when gcd(d_1, d) = 1 or shares factor with a^2 k + 1!
                # Check all (k mod d, d1 mod d) with gcd(d1, d) | (a^2 k + 1)^2:
                residues = set()
                for k_r in range(d):
                    R_r = (a_r * a_r * k_r + 1) ** 2 % d
                    for d1_r in range(d):
                        # Possible iff exists d2_r with d1_r * d2_r == R_r (mod d)
                        if any((d1_r * d2_r) % d == R_r for d2_r in range(d)):
                            residues.add((a_r * a_r * k_r + d1_r + 1) % d)
                # Also check specifically when we restrict to coprime d1 (always true for odd/coprime if t | ... wait!)
                res_cop = set()
                counts = defaultdict(int)
                for k_r in range(d):
                    R_r = (a_r * a_r * k_r + 1) ** 2 % d
                    for d1_r in range(d):
                        if any((d1_r * d2_r) % d == R_r for d2_r in range(d)):
                            val = (a_r * a_r * k_r + d1_r + 1) % d
                            counts[val] += 1
                            if math.gcd(d1_r, d) == 1:
                                res_cop.add(val)
                # Compute |sum_{val} counts[val] * e_d(val)| / sum counts[val]
                tot = sum(counts.values())
                bias = abs(sum(c * e(v / d) for v, c in counts.items())) / tot
                if bias > 0.25 or len(residues) < d:
                    locked.append(f"a%d={a_r%d}:len={len(residues)}/{d},bias={bias:.3f}")
        if locked:
            print(f"  d={d:2d}: " + "; ".join(locked[:6]))
        else:
            print(f"  d={d:2d}: NO lock (max bias <= 0.25)")

if __name__ == "__main__":
    check_composite_salie_conic()
    check_bad_primes_c_div_a_or_t_or_2()
    check_m0_vs_mnz_dual_c_sum()
    check_exact_mod_m_locks()
    check_st_root_and_conductor_anomalies()
