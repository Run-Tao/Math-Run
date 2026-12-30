#!/usr/bin/env python3
"""
Track C (c3-empirical): Exact lossless enumeration of ALL 3-prime Carmichael numbers
n = p*q*r <= X (p < q < r primes) using Pinch's (1993) Korselt parameterization,
accelerated via Numba LLVM JIT with zero-overflow exact int64 arithmetic.

Exact parameterization (iff):
  Let p < q < r be odd primes with p*q*r <= X.
  (r-1) | (p*q - 1) => p*q - 1 = D*(r - 1), with 2 <= D <= p - 1.
  (q-1) | (p*r - 1) => p*r - 1 = C*(q - 1).
  Eliminating r gives Delta := C*D - p^2 >= 1 and:
      q - 1 = (p - 1)*(p + D) / Delta
      r - 1 = (p*q - 1) / D = (p - 1)*(p + C) / Delta.
  In addition, (p - 1) | (q*r - 1), q >= p + 2, r >= q + 2, p*q*r <= X.
  Bounds:
      Delta <= (p - 1)*(p + D) / (p + 1)
      Delta >  p*(p - 1)*(p + D) / sqrt(X * D)
      D     >  p^2 * (p + 1)^2 / X
      Delta == -p^2 (mod D).
  Cross-checked against OEIS A087788:
    C3(10^6)  = 23
    C3(10^7)  = 47
    C3(10^8)  = 84
    C3(10^9)  = 172
    C3(10^10) = 335
    C3(10^11) = 590
    C3(10^12) = 1000
    (and C3(10^13) computed directly!)
"""

import csv
import math
import os
import sys
import time
import numpy as np
from numba import njit


@njit
def mul_mod_exact(a, b, mod):
    """Exact (a * b) % mod for 0 <= a, b < mod <= 4e18 without int64 overflow."""
    res = 0
    a = a % mod
    b = b % mod
    while b > 0:
        if b & 1:
            res += a
            if res >= mod:
                res -= mod
        a <<= 1
        if a >= mod:
            a -= mod
        b >>= 1
    return res


@njit
def pow_mod_exact(base, exp, mod):
    res = 1
    base = base % mod
    while exp > 0:
        if exp & 1:
            res = mul_mod_exact(res, base, mod)
        base = mul_mod_exact(base, base, mod)
        exp >>= 1
    return res


@njit
def is_prime_u64(n):
    """Deterministic Miller-Rabin for all n < 3.317e24."""
    if n < 2:
        return False
    small = np.array([2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37], dtype=np.int64)
    for i in range(small.shape[0]):
        s = small[i]
        if n == s:
            return True
        if n % s == 0:
            return False
    d = n - 1
    r_cnt = 0
    while (d & 1) == 0:
        d >>= 1
        r_cnt += 1
    for i in range(small.shape[0]):
        a = small[i]
        if a >= n:
            break
        x = pow_mod_exact(a, d, n)
        if x == 1 or x == n - 1:
            continue
        comp = True
        for _ in range(r_cnt - 1):
            x = mul_mod_exact(x, x, n)
            if x == n - 1:
                comp = False
                break
        if comp:
            return False
    return True


@njit
def isqrt_i64(n):
    if n <= 0:
        return 0
    x = int(math.sqrt(float(n)))
    while (x + 1) * (x + 1) <= n:
        x += 1
    while x * x > n:
        x -= 1
    return x


@njit
def enumerate_c3_core(X, primes):
    """
    Returns arrays (ns, ps, qs, rs, inner_iters) for all 3-prime Carmichael numbers <= X.
    Assumes X <= 10^14 so X * D < 5e18 < int64_max.
    """
    cap = 16384
    ns = np.empty(cap, dtype=np.int64)
    ps = np.empty(cap, dtype=np.int64)
    qs = np.empty(cap, dtype=np.int64)
    rs = np.empty(cap, dtype=np.int64)
    idx = 0
    inner_iters = 0

    for pi in range(primes.shape[0]):
        p = primes[pi]
        p1 = p - 1
        p2 = p * p
        pp1 = p * (p + 1)
        # Note: pp1 <= 2.2e9 for X <= 1e14 => pp1*pp1 <= 4.84e18 < 9.22e18
        D_min = (pp1 * pp1) // X + 1
        if D_min < 2:
            D_min = 2

        for D in range(D_min, p):
            pD = p + D
            num_q = p1 * pD
            delta_max = num_q // (p + 1)
            sq_xd = isqrt_i64(X * D) + 1
            delta_min = (num_q * p) // sq_xd
            if delta_min > 1:
                delta_min -= 1
            else:
                delta_min = 1
            if delta_min > delta_max:
                continue

            rem = (D - (p2 % D)) % D
            if rem == 0:
                continue
            delta = delta_min + ((rem + D - (delta_min % D)) % D)

            while delta <= delta_max:
                inner_iters += 1
                if num_q % delta == 0:
                    q1 = num_q // delta
                    if (q1 & 1) == 0:
                        q = q1 + 1
                        if q > p and q <= X // p:
                            pq = p * q
                            if q + 2 <= X // pq:
                                pq_m1 = pq - 1
                                if pq_m1 % D == 0:
                                    r1 = pq_m1 // D
                                    if (r1 & 1) == 0:
                                        r = r1 + 1
                                        if r > q and r <= X // pq:
                                            qr_m1 = q * r - 1
                                            if qr_m1 % p1 == 0:
                                                if is_prime_u64(q) and is_prime_u64(r):
                                                    if idx >= cap:
                                                        # Grow arrays
                                                        new_cap = cap * 2
                                                        ns2 = np.empty(new_cap, dtype=np.int64)
                                                        ps2 = np.empty(new_cap, dtype=np.int64)
                                                        qs2 = np.empty(new_cap, dtype=np.int64)
                                                        rs2 = np.empty(new_cap, dtype=np.int64)
                                                        ns2[:cap] = ns
                                                        ps2[:cap] = ps
                                                        qs2[:cap] = qs
                                                        rs2[:cap] = rs
                                                        ns, ps, qs, rs = ns2, ps2, qs2, rs2
                                                        cap = new_cap
                                                    ns[idx] = pq * r
                                                    ps[idx] = p
                                                    qs[idx] = q
                                                    rs[idx] = r
                                                    idx += 1
                delta += D

    return ns[:idx], ps[:idx], qs[:idx], rs[:idx], inner_iters


def sieve_odd_primes(limit):
    sieve = np.ones(limit + 1, dtype=np.bool_)
    sieve[0:2] = False
    sieve[4::2] = False
    for i in range(3, math.isqrt(limit) + 1, 2):
        if sieve[i]:
            sieve[i * i : limit + 1 : 2 * i] = False
    return np.nonzero(sieve)[0][1:].astype(np.int64)  # skip 2


def main():
    X = int(sys.argv[1]) if len(sys.argv) >= 2 else 10**12
    out_csv = sys.argv[2] if len(sys.argv) >= 3 else os.path.join(os.path.dirname(__file__), f"c3_{X}.csv")

    p_max = int(round(X ** (1.0 / 3.0))) + 5
    while p_max ** 3 >= X:
        p_max -= 1
    primes = sieve_odd_primes(p_max)

    # Warm-up JIT on tiny X
    _ = enumerate_c3_core(10000, sieve_odd_primes(25))

    t0 = time.time()
    ns, ps, qs, rs, inner_iters = enumerate_c3_core(X, primes)
    dt = time.time() - t0

    order = np.argsort(ns)
    ns, ps, qs, rs = ns[order], ps[order], qs[order], rs[order]

    # Verify uniqueness and Korselt on every single hit
    assert len(ns) == len(np.unique(ns)), "Duplicate Carmichael number found!"
    rows = []
    for i in range(len(ns)):
        n, p, q, r = int(ns[i]), int(ps[i]), int(qs[i]), int(rs[i])
        assert n == p * q * r and p < q < r and n <= X
        assert (n - 1) % (p - 1) == 0 and (n - 1) % (q - 1) == 0 and (n - 1) % (r - 1) == 0
        m = math.gcd(p - 1, q - 1, r - 1)
        a, b, c = (p - 1) // m, (q - 1) // m, (r - 1) // m
        assert math.gcd(a, b) == 1 and math.gcd(a, c) == 1 and math.gcd(b, c) == 1
        num = (a * b + a * c + b * c) * m + a + b + c
        den = a * b * c
        assert num % den == 0
        k = num // den
        h = a * k - m
        assert h > 0
        rows.append((n, p, q, r, a, b, c, m, k, h))

    with open(out_csv, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "p", "q", "r", "a", "b", "c", "m", "k", "h"])
        w.writerows(rows)

    print(f"X = {X} | p_max = {p_max} ({len(primes)} odd primes) | inner_iters = {inner_iters:,} | "
          f"total C3(X) = {len(rows)} | time = {dt:.2f}s | saved = {out_csv}")

    oeis = {6: 23, 7: 47, 8: 84, 9: 172, 10: 335, 11: 590, 12: 1000}
    max_e = int(math.floor(math.log10(X) + 1e-12))
    for e in range(3, max_e + 1):
        cnt = int(np.sum(ns <= 10 ** e))
        tag = ""
        if e in oeis:
            tag = f"  [OEIS A087788 = {oeis[e]} -> {'EXACT MATCH' if cnt == oeis[e] else 'MISMATCH!'}]"
        print(f"  C3(10^{e:2d}) = {cnt:5d}{tag}")

    # Analyze distribution of (alpha, beta, gamma, mu, kappa) = log_x(a, b, c, m, k)
    print("\n=== Distribution of (alpha, beta, gamma, mu, kappa) = log_X(...) [for X = max scale] ===")
    arr = np.array(rows, dtype=np.float64)
    # Also compute normalized to each number's OWN n: log_n(a, b, c, m, k)!
    for mode_label, denom in [("Normalized to log_n (scale-invariant per number!)", np.log(arr[:, 0])),
                              (f"Normalized to log_{X} (in dyadic box up to X)", np.full(len(arr), math.log(X)))]:
        al = np.log(arr[:, 4]) / denom
        be = np.log(arr[:, 5]) / denom
        ga = np.log(arr[:, 6]) / denom
        mu = np.log(arr[:, 7]) / denom
        ka = np.log(arr[:, 8]) / denom
        hi = np.log(arr[:, 9]) / denom
        # Distance to HB bottleneck (0.10, 0.15, 0.15, 0.20)
        dist = np.sqrt((al - 0.10) ** 2 + (be - 0.15) ** 2 + (ga - 0.15) ** 2 + (mu - 0.20) ** 2)
        print(f"\n  [{mode_label}] (N = {len(arr)})")
        print(f"    alpha: min={al.min():.4f} p10={np.percentile(al,10):.4f} med={np.median(al):.4f} p90={np.percentile(al,90):.4f} max={al.max():.4f}")
        print(f"    beta : min={be.min():.4f} p10={np.percentile(be,10):.4f} med={np.median(be):.4f} p90={np.percentile(be,90):.4f} max={be.max():.4f}")
        print(f"    gamma: min={ga.min():.4f} p10={np.percentile(ga,10):.4f} med={np.median(ga):.4f} p90={np.percentile(ga,90):.4f} max={ga.max():.4f}")
        print(f"    mu   : min={mu.min():.4f} p10={np.percentile(mu,10):.4f} med={np.median(mu):.4f} p90={np.percentile(mu,90):.4f} max={mu.max():.4f}")
        print(f"    kappa: min={ka.min():.4f} p10={np.percentile(ka,10):.4f} med={np.median(ka):.4f} p90={np.percentile(ka,90):.4f} max={ka.max():.4f}")
        print(f"    eta=log(h): min={hi.min():.4f} p10={np.percentile(hi,10):.4f} med={np.median(hi):.4f} p90={np.percentile(hi,90):.4f} max={hi.max():.4f}")
        for r_ball in [0.05, 0.08, 0.10, 0.15]:
            c_in = int(np.sum(dist <= r_ball))
            print(f"    Within L2 ball r={r_ball:.2f} of (0.10, 0.15, 0.15, 0.20): {c_in:4d} ({100*c_in/len(arr):.2f}%)")
        print(f"    Count with a=1: {int(np.sum(arr[:,4]==1))} ({100*np.sum(arr[:,4]==1)/len(arr):.2f}%)")
        print(f"    Count with a<=5: {int(np.sum(arr[:,4]<=5))} ({100*np.sum(arr[:,4]<=5)/len(arr):.2f}%)")
        print(f"    Count with a>10: {int(np.sum(arr[:,4]>10))} ({100*np.sum(arr[:,4]>10)/len(arr):.2f}%)")
        # Top 10 closest to (0.10, 0.15, 0.15, 0.20)
        order_d = np.argsort(dist)[:10]
        print("    10 closest to HB bottleneck (0.10, 0.15, 0.15, 0.20):")
        for idx_r in order_d:
            r = rows[idx_r]
            print(f"      n={r[0]} = {r[1]}*{r[2]}*{r[3]} | (a,b,c,m,k,h)=({r[4]},{r[5]},{r[6]},{r[7]},{r[8]},{r[9]}) | "
                  f"exps=({al[idx_r]:.3f},{be[idx_r]:.3f},{ga[idx_r]:.3f},{mu[idx_r]:.3f}) dist={dist[idx_r]:.4f}")


if __name__ == "__main__":
    main()
