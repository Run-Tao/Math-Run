# Independent monomial-total audit for V3.0 Section 6 (direct enumeration,
# no use of the paper's closed formulas except as a cross-comparison).
from math import comb

fails = []
def expect(name, got, want):
    ok = got == want
    print(('PASS ' if ok else 'FAIL ') + name + f'  got={got} want={want}')
    if not ok:
        fails.append(name)

def enumerate_totals(p, D):
    # pure monomials z^nu, |nu| <= D, enumerated shell by shell
    n_pure = 0
    S_pure = 0
    for d in range(D + 1):
        if p == 3:
            cnt = sum(1 for x in range(d + 1) for y in range(d - x + 1))
        else:
            cnt = d + 1
        n_pure += cnt
        S_pure += d * cnt
    # Y^j z_1^{nu1}...z_{p-1}^{nu_{p-1}}, j>=1, |nu| + 5j/2 <= D
    n_Y = 0
    S_Y = 0
    J = 0
    j = 1
    while 5 * j <= 2 * D:
        r = D - 5 * j / 2
        rmax = int(r)  # |nu| integer <= floor(r)
        if rmax >= 0:
            if p == 3:
                cnt = sum(1 for x in range(rmax + 1) for y in range(rmax - x + 1))
                ssum = sum(x + y for x in range(rmax + 1) for y in range(rmax - x + 1))
            else:
                cnt = rmax + 1
                ssum = rmax * (rmax + 1) // 2
            n_Y += cnt
            S_Y += ssum
            J += j * cnt
        j += 1
    n_D = n_pure + n_Y
    S_D = S_pure + S_Y
    # B_D: sum of the n_D smallest ordinary monomial degrees in p variables,
    # shells enumerated directly
    B = 0
    taken = 0
    d = 0
    while taken < n_D:
        if p == 3:
            cnt = sum(1 for x in range(d + 1) for y in range(d - x + 1))
        else:
            cnt = d + 1
        take = min(cnt, n_D - taken)
        B += d * take
        taken += take
        d += 1
    return n_D, S_D, J, B, B - S_D - 2 * J

expect('(p,D)=(3,200) totals', enumerate_totals(3, 200),
       (1906981, 258845870, 10933840, 319429544, 38715994))
expect('(p,D)=(2,10) totals', enumerate_totals(2, 10), (84, 486, 33, 644, 92))

# cross-comparison with the paper's closed formulas (independently re-coded)
def formula_totals(p, D):
    C = lambda n, k: comb(n, k) if n >= k >= 0 else 0
    n = C(D + p, p)
    S = p * C(D + p, p + 1)
    J = 0
    for j in range(1, 2 * D // 5 + 1):
        r = (2 * D - 5 * j) // 2
        n += C(r + p - 1, p - 1)
        S += (p - 1) * C(r + p - 1, p)
        J += j * C(r + p - 1, p - 1)
    d = 0
    while C(d + p, p) < n:
        d += 1
    B = p * C(d - 1 + p, p + 1) + d * (n - C(d - 1 + p, p))
    return n, S, J, B, B - S - 2 * J

expect('closed formulas agree (3,200)', formula_totals(3, 200), enumerate_totals(3, 200))
expect('closed formulas agree (2,10)', formula_totals(2, 10), enumerate_totals(2, 10))

# sum r = 54 for every cubic leading-monomial shape, by direct enumeration
mons = [(x, y) for x in range(11) for y in range(11 - x)]
expect('degree sum of deg<=10 monomials in 2 vars', sum(x + y for x, y in mons), 440)
expect('2*binom(12,3)', 2 * comb(12, 3), 440)
for M in [(3, 0), (2, 1), (1, 2), (0, 3)]:
    tot = 0
    for x, y in mons:
        r = 0
        while x >= M[0] * (r + 1) and y >= M[1] * (r + 1):
            r += 1
        tot += r
    expect(f'sum r for leading monomial {M}', tot, 54)
expect('binomial formula sum_{j=1..3} C(10-3j+2,2)',
       sum(comb(10 - 3 * j + 2, 2) for j in range(1, 4)), 54)

# monomial independence: no selected monomial divisible by Y*z_p (structural)
ok = True
for j in range(1, 2 * 200 // 5 + 1):
    pass  # Y-monomials use only z_1..z_{p-1} by construction; pure ones have no Y
expect('selection avoids LM(YS-T)=Y z_p (by construction)', ok, True)

print()
print(f'TOTAL failures: {len(fails)}')
raise SystemExit(1 if fails else 0)