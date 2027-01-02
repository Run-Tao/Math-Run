import math
from collections import defaultdict

print("=== PROBE: MAX_theta N(q, theta; A, R) AT HB SCALING (A = Q^{1/3}, R = Q^{2/3}) ===\n")

# For prime q, compute exact max over ALL shifts theta of
# N(q, theta; A, R) = #{a in [A, 2A) : (inv(a, q) + theta) mod q in [-R, R]}
# Note: this is simply the maximum number of residues {inv(a, q) : a in [A, 2A)}
# contained in any cyclic arc of length 2*R + 1 on Z/qZ!

def is_prime(n):
    if n < 2: return False
    if n % 2 == 0: return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0: return False
        d += 2
    return True

def max_arc_count(q, A, R):
    invs = sorted(pow(a, -1, q) for a in range(A, 2 * A) if math.gcd(a, q) == 1)
    n = len(invs)
    if n == 0:
        return 0
    # Circular two-pointer scan for arc of length <= 2*R
    ext = invs + [x + q for x in invs]
    best = 0
    j = 0
    for i in range(n):
        while j < i + n and ext[j] - ext[i] <= 2 * R:
            j += 1
        if j - i > best:
            best = j - i
    return best

for Q in [1000, 4000, 16000, 64000, 200000]:
    A = int(round(Q ** (1.0 / 3.0)))
    R = int(round(Q ** (2.0 / 3.0)))
    # Test 15 primes near Q
    ps = []
    x = Q
    while len(ps) < 15:
        if is_prime(x):
            ps.append(x)
        x += 1
    maxes = [max_arc_count(p, A, R) for p in ps]
    mean_max = sum(maxes) / len(maxes)
    worst_max = max(maxes)
    q16 = Q ** (1.0 / 6.0)
    q112 = Q ** (1.0 / 12.0)
    print(f"  Q={Q:6d}, A={A:2d}, R={R:4d}: avg(max_theta N)={mean_max:5.2f}, max_q,theta N={worst_max:2d} | Q^(1/6)={q16:5.2f}, Q^(1/12)={q112:4.2f}, log(Q)={math.log(Q):4.2f}")

# Also test composite q = b*c near Q = 64000 (100 coprime pairs b,c ~ 253)
Q = 64000
A = int(round(Q ** (1.0 / 3.0)))
R = int(round(Q ** (2.0 / 3.0)))
comp_maxes = []
for b in range(245, 265):
    for c in range(b + 1, 270):
        if math.gcd(b, c) == 1:
            q = b * c
            comp_maxes.append(max_arc_count(q, A, R))
print(f"  Composite q=bc near Q=64000 ({len(comp_maxes)} pairs): avg(max_theta N)={sum(comp_maxes)/len(comp_maxes):.2f}, max={max(comp_maxes)}")

# Also test Track B's 6-line Dirichlet bound vs actual N(q, theta; A, R) when theta = -inv(u, q) for u ~ Q^{1/6}
print("\n--- Targeted adversarial test: theta = -inv(u, q) with u ~ Q^{1/6} ---")
for Q in [16000, 64000, 200000]:
    A = int(round(Q ** (1.0 / 3.0)))
    R = int(round(Q ** (2.0 / 3.0)))
    U = int(round(Q ** (1.0 / 6.0)))
    p = Q
    while not is_prime(p):
        p += 1
    best_u = (0, 0)
    for u in range(1, 2 * U + 1):
        theta = (-pow(u, -1, p)) % p
        cnt = 0
        for a in range(A, 2 * A):
            r = (pow(a, -1, p) + theta) % p
            if r > p // 2:
                r = p - r
            if r <= R:
                cnt += 1
        if cnt > best_u[0]:
            best_u = (cnt, u)
    print(f"  p={p:6d}, A={A:2d}, R={R:4d}, U={U:2d}: max over u<=2U is N={best_u[0]} at u={best_u[1]} (Q^(1/6)={Q**(1/6):.2f})")
