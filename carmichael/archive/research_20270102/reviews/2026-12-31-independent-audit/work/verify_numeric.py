# Independent numeric / adversarial audit of the number-theoretic claims
# in V2.1 and V3.0. Reviewer-written; no author code imported.
import math, random, cmath
from math import gcd, isqrt
import numpy as np
import sympy as sp

random.seed(20261231)
fails = []
counts = {}
def ok(name, cond):
    counts[name] = counts.get(name, [0, 0])
    counts[name][0] += 1
    if not cond:
        counts[name][1] += 1
        if counts[name][1] <= 3:
            fails.append(name)
            print('FAIL', name)

def inv(x, m):
    return pow(x, -1, m)

def factorize(n):
    f = {}
    if n <= N:
        while n > 1:
            p = spf[n]
            while n % p == 0:
                f[p] = f.get(p, 0) + 1
                n //= p
        return f
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f

# ---------- Part A: all 3-prime Carmichael numbers up to 300000 ----------
N = 1000000
spf = list(range(N + 1))
for i in range(2, isqrt(N) + 1):
    if spf[i] == i:
        for j in range(i * i, N + 1, i):
            if spf[j] == j:
                spf[j] = i
tuples = []
for n in range(561, N + 1):
    f = factorize(n)
    if len(f) != 3 or any(e != 1 for e in f.values()):
        continue
    ps = sorted(f)
    if all((n - 1) % (p - 1) == 0 for p in ps):
        m = gcd(gcd(ps[0] - 1, ps[1] - 1), ps[2] - 1)
        a, b, c = ((p - 1) // m for p in ps)
        tuples.append((n, a, b, c, m))
print(f'Carmichael 3-prime tuples up to {N}: {len(tuples)}')

# synthetic full-equation solutions: m solved from the congruence mod abc
synth = []
tries = 0
while len(synth) < 300 and tries < 20000:
    tries += 1
    a = random.randint(2, 60)
    b = random.randint(a + 1, 90)
    c = random.randint(b + 1, 140)
    if gcd(a, b) != 1 or gcd(b, c) != 1 or gcd(a, c) != 1:
        continue
    den = a * b + b * c + c * a
    abc = a * b * c
    m0 = (-(a + b + c) * inv(den % abc, abc)) % abc
    m = m0 + abc * random.randint(0, 3)
    if m == 0:
        m += abc
    k = (m * den + a + b + c) // abc
    synth.append((0, a, b, c, m))
print(f'synthetic full-equation tuples: {len(synth)}')
tuples.extend(synth)

for n, a, b, c, m in tuples:
    num = m * (a * b + b * c + c * a) + a + b + c
    ok('A: abc | numerator (k integer)', num % (a * b * c) == 0)
    k = num // (a * b * c)
    ok('A: k>=1', k >= 1)
    ok('A: pairwise coprime a,b,c', gcd(a, b) == gcd(b, c) == gcd(a, c) == 1)
    h, t, q, s = a * k - m, a * a * k + 1, b * c, b + c
    Q = q + a * s
    ok('A: h>0', h > 0)
    ok('A: hq=(am+1)s+a', h * q == (a * m + 1) * s + a)
    ok('A: hQ=ts+a', h * Q == t * s + a)
    ok('A: s|hb^2+a', (h * b * b + a) % s == 0)
    ok('A: hQ≡s+a mod a^2', (h * Q - s - a) % (a * a) == 0)
    ok('A: eq:rel m≡-abar-sbar mod q', (m + inv(a, q) + inv(s, q)) % q == 0)
    ok('A: (Q,a^2 s)=1', gcd(Q, a * a * s) == 1)
    ok('A: (h,t)=1', gcd(h, t) == 1)
    ok('A: G=h^2(c-b)^2', h * h * s * s + 4 * h * (a * h - t) * s - 4 * a * h == h * h * (c - b) ** 2)
    ok('A: s≡-a/t mod h', (s + a * inv(t, h)) % h == 0)
    # s_* structural bound: s <= s_* * (a,s) * sqmax^{3/2}
    fs = factorize(s)
    sstar = math.prod(p for p, e in fs.items() if e == 1 and a % p != 0)
    sqmax = math.prod(p ** (e // 2) for p, e in fs.items())
    ok('F: s <= s_* (a,s) sqmax^3 (squared)', s * s <= sstar * sstar * gcd(a, s) ** 2 * sqmax ** 6)

# ---------- Part B: exact period formula on structured random triples ----------
def lcm(x, y):
    return x // gcd(x, y) * y

small_primes = [2, 3, 5, 7, 11, 13]
for trial in range(3000):
    aa = []
    for _ in range(3):
        v = 1
        for p in small_primes:
            if random.random() < 0.45:
                v *= p ** random.randint(1, 3)
        aa.append(v)
    a1, a2, a3 = aa
    if len(set(aa)) < 3:
        continue
    L1 = 1
    for x, y in ((a1, a2), (a1, a3), (a2, a3)):
        L1 = lcm(L1, x * y // gcd(x * y, x - y))
    d = gcd(gcd(a1, a2), a3)
    u1, u2, u3 = a1 // d, a2 // d, a3 // d
    g = gcd(gcd(d, u1 - u2), u1 - u3)
    i0, j0, k0 = gcd(u1, u2), gcd(u1, u3), gcd(u2, u3)
    L2 = lcm(lcm(a1, a2), a3) // g
    L3 = a1 * a2 * a3 // (d * d * g * i0 * j0 * k0)
    ok('B: L1=L2=L3', L1 == L2 == L3)
    ok('B: g|d', d % g == 0)
    ok('B: g,i,j,k pairwise coprime',
       gcd(g, i0) == gcd(g, j0) == gcd(g, k0) == gcd(i0, j0) == gcd(i0, k0) == gcd(j0, k0) == 1)

# fiber construction + single-class check
for trial in range(400):
    b = random.randint(2, 40)
    c = random.randint(b + 1, 60)
    if gcd(b, c) != 1:
        continue
    q, s = b * c, b + c
    aa = []
    while len(aa) < 3:
        x = random.randint(1, 25)
        if gcd(x, q) == 1 and x not in aa:
            aa.append(x)
    ms = [(-inv(x, q) - inv(s, q)) % q + q * random.randint(0, 2) for x in aa]
    ts = {}
    good = True
    for i in range(3):
        for j in range(i + 1, 3):
            numij = aa[i] * aa[j] * (ms[j] - ms[i]) + aa[i] - aa[j]
            if numij % q != 0:
                good = False
            ts[(i, j)] = numij // q
    ok('B: t_ij integers', good)
    ok('B: syzygy', aa[0] * ts[(1, 2)] - aa[1] * ts[(0, 2)] + aa[2] * ts[(0, 1)] == 0)
    for (i, j), tij in ts.items():
        ok('B: q t_ij ≡ a_i-a_j mod a_i a_j',
           (q * tij - (aa[i] - aa[j])) % (aa[i] * aa[j]) == 0)
        ok('B: t_ij nonzero', tij != 0)
    L1 = 1
    for i in range(3):
        for j in range(i + 1, 3):
            x, y = aa[i], aa[j]
            L1 = lcm(L1, x * y // gcd(x * y, x - y))
    if L1 <= 60000:
        cnt = 0
        for qp in range(L1):
            if all((qp * ts[(i, j)] - (aa[i] - aa[j])) % (aa[i] * aa[j]) == 0
                   for i in range(3) for j in range(i + 1, 3)):
                cnt += 1
        ok('B: exactly one q-class mod L', cnt == 1)

# ---------- Parts C/D: line invariants and T(z) on actual cells ----------
z1, z2, z3 = sp.symbols('z1 z2 z3')
tested_T = 0
for n, a, b, c, m in tuples:
    if a < 2:
        continue
    k = (m * (a * b + b * c + c * a) + a + b + c) // (a * b * c)
    h, t, q, s = a * k - m, a * a * k + 1, b * c, b + c
    v, w = b % a, c % a
    if gcd(v, a) != 1 or gcd(w, a) != 1:
        ok('C: residues are units', False)
        continue
    vb, wb = inv(v, a), inv(w, a)
    e1 = (1, 0, (-vb * vb) % a)
    for_dir = [(1, 0, (-vb * vb) % a), (0, 1, (-wb * wb) % a), (0, 0, a)]
    dirs = set()
    for c1 in range(-2, 3):
        for c2 in range(-2, 3):
            for c3 in range(-1, 2):
                dvec = tuple(c1 * e1[t] + c2 * for_dir[1][t] + c3 * for_dir[2][t] for t in range(3))
                if dvec == (0, 0, 0):
                    continue
                gg = gcd(gcd(abs(dvec[0]), abs(dvec[1])), abs(dvec[2]))
                dvec = tuple(x // gg for x in dvec)
                if dvec[0] < 0 or (dvec[0] == 0 and dvec[1] < 0):
                    dvec = tuple(-x for x in dvec)
                dirs.add(dvec)
    for (I, K, J) in dirs:
        D = I + K
        Rs = []
        for ell in range(-4, 5):
            bl, cl, hl = b + a * ell * I, c + a * ell * K, h + a * ell * J
            sl = bl + cl
            Rs.append((D * hl - J * sl) * (D * bl - I * sl) ** 2 + a * D ** 3)
        ok('C: R constant along line', len(set(Rs)) == 1)
        R = Rs[4]
        ok('C: s|R at solution', R % s == 0)
        if D != 0 and R == 0:
            E = D * b - I * s
            ok('C: R=0 => E≠0', E != 0)
            ok('C: E^2 | aD^3', (a * D ** 3) % (E * E) == 0)
            A2, A1 = I * (D - I), E * (D - 2 * I) + a * D * D
            Fs = A2 * s * s + A1 * s - E * E
            ok('C: F(s)=D^2 Q', Fs == D * D * (q + a * s))
            ok('C: F(s)>0', Fs > 0)
            ok('C: F(s)|D^2(ts+a)', (D * D * (t * s + a)) % Fs == 0)
            Rp = D ** 4 * (A2 * a * a - A1 * a * t - E * E * t * t)
            ok("C: R'≠0", Rp != 0)
            ok("C: F(s)|R'", Rp % Fs == 0)
        # V3.0 (b,s,h) form
        u, w2, v2 = I, D, J
        D0s = []
        for ell in range(-4, 5):
            bl, sl, hl = b + a * ell * u, s + a * ell * w2, h + a * ell * v2
            D0s.append((w2 * hl - v2 * sl) * (w2 * bl - u * sl) ** 2 + a * w2 ** 3)
        ok('C: D0 constant along line', len(set(D0s)) == 1)
        D0 = D0s[4]
        ok('C: s|D0', D0 % s == 0)
        if w2 != 0 and D0 == 0:
            e = w2 * b - u * s
            ok('C: e≠0', e != 0)
            ok('C: e^2 | a w^3', (a * w2 ** 3) % (e * e) == 0)
            P2 = w2 * w2 * (q + a * s)
            ok('C: P2|w^2(ts+a)', (w2 * w2 * (t * s + a)) % P2 == 0)
            A2p, A1p = u * (w2 - u), e * (w2 - 2 * u) + a * w2 * w2
            Rp2 = w2 ** 4 * (A2p * a * a - A1p * a * t - e * e * t * t)
            ok('C: P2 nonzero and divides resultant', P2 > 0 and Rp2 != 0 and Rp2 % P2 == 0)
    # Part D: T(z) integrality on the full lattice basis (sample to bound runtime)
    if tested_T < 120:
        tested_T += 1
        g = gcd(a, s % a)
        ap = a // g
        bz = b + a * (for_dir[0][0] * z1 + for_dir[1][0] * z2 + for_dir[2][0] * z3)
        sz = s + a * ((for_dir[0][0] + for_dir[0][1]) * z1 + (for_dir[1][0] + for_dir[1][1]) * z2 + (for_dir[2][0] + for_dir[2][1]) * z3)
        hz = h + a * (for_dir[0][2] * z1 + for_dir[1][2] * z2 + for_dir[2][2] * z3)
        Tnum = sp.expand(hz * ((a + bz) * sz - bz ** 2) - sz - a)
        Tpoly = sp.Poly(sp.expand(Tnum / a ** 2), z1, z2, z3)
        ok('D: T(z) integer coefficients', all(co.denominator == 1 for co in Tpoly.coeffs()))
        cubic_ok = True
        for mon, co in zip(Tpoly.monoms(), Tpoly.coeffs()):
            if sum(mon) == 3:
                if (co / a).denominator != 1:
                    cubic_ok = False
        ok('D: cubic coefficients divisible by a', cubic_ok)
        ok('D: T(0)=k s', Tpoly.eval({z1: 0, z2: 0, z3: 0}) == k * s)
        Sz = sp.Poly(sp.expand(sz / g), z1, z2, z3)
        ok('D: S(z) integer coefficients', all(co.denominator == 1 for co in Sz.coeffs()))
        ok('D: S constant coprime to a\'', gcd(int(Sz.eval({z1: 0, z2: 0, z3: 0})), ap) == 1)
        lin_ok = all((co / ap).denominator == 1 for mon, co in zip(Sz.monoms(), Sz.coeffs()) if sum(mon) == 1)
        ok('D: S linear coefficients divisible by a\'', lin_ok)
        ok('D: Y S = T at anchor (Y=gk)', g * k * (s // g) == k * s)

# ---------- Part E: flat Fourier columns and Kloosterman bounds ----------
def jacobi(x, p):
    x %= p
    if x == 0:
        return 0
    r = pow(x, (p - 1) // 2, p)
    return 1 if r == 1 else -1

for (l1, l2) in [(3, 5), (5, 7), (3, 11), (7, 11), (5, 13), (7, 13)]:
    L = l1 * l2
    for h in [7, 11, 16, 25]:
        if gcd(h, L) != 1:
            continue
        for k in [1, 2, 4]:
            chi = np.zeros((L, L), dtype=float)
            for x in range(L):
                t = x * x * k + 1
                for y in range(L):
                    G = (h * h * y * y + 4 * h * (x * h - t) * y - 4 * x * h) % L
                    chi[x, y] = jacobi(G, l1) * jacobi(G, l2)
            c = np.fft.fft2(chi) / L ** 2
            colmax = np.abs(c).sum(axis=0).max()
            ok('E: column l1 norm <= 4', colmax <= 4.0)
            ok('E: |total sum| <= 4L', abs(chi.sum()) <= 4 * L)
            ok('E: sum_a |sum_s chi| <= 26L (abs constant)', np.abs(chi.sum(axis=1)).sum() <= 26 * L)

for ell in [3, 5, 7, 11, 13, 17, 19, 23]:
    for d0 in range(1, ell):
        for w in range(1, ell):
            ssum = sum(jacobi(x * x - d0, ell) * cmath.exp(-2j * cmath.pi * w * x / ell) for x in range(ell))
            ok('E: Kloosterman-type <= 2 sqrt(ell)', abs(ssum) <= 2 * math.sqrt(ell) + 1e-9)
        s0 = sum(jacobi(x * x - d0, ell) for x in range(ell))
        ok('E: w=0 sum = -1 for d0≠0', s0 == -1)
    for hh in [2, 3, 5]:
        if hh % ell == 0:
            continue
        for kk in [1, 2]:
            for x in range(ell):
                t = x * x * kk + 1
                disc = ((x * hh - t) ** 2 + x * hh) % ell
                ss = sum(jacobi((hh * y) ** 2 + 4 * hh * (x * hh - t) * y - 4 * x * hh, ell) for y in range(ell))
                want = ell - 1 if disc == 0 else -1
                ok('E: quadratic s-sum = -1 or ell-1', ss == want)

print()
total = sum(v[0] for v in counts.values())
bad = sum(v[1] for v in counts.values())
for name, (tot, f) in sorted(counts.items()):
    print(f'{name}: {tot} checks, {f} failures')
print(f'TOTAL {total} checks, {bad} failures')
raise SystemExit(1 if bad else 0)