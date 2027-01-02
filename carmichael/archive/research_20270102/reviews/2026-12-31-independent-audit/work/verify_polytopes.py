# Independent exact-rational polytope audit for V2.1 Appendix A and V3.0 Appendix.
# Reviewer-written vertex enumeration; does not import author certificate code.
from fractions import Fraction as Q
from itertools import combinations

def solve4(rows, rhs):
    M = [list(r) + [b] for r, b in zip(rows, rhs)]
    n = 4
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [v / pv for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [vr - f * vc for vr, vc in zip(M[r], M[col])]
    return tuple(M[r][4] for r in range(n))

def vertices(cons):
    # cons: list of (coef4, bound) meaning dot(coef,x) <= bound
    out = set()
    for combo in combinations(range(len(cons)), 4):
        rows = [cons[i][0] for i in combo]
        rhs = [cons[i][1] for i in combo]
        x = solve4(rows, rhs)
        if x is None:
            continue
        if all(sum(c * xi for c, xi in zip(coef, x)) <= b + 0 for coef, b in cons):
            out.add(x)
    return sorted(out)

def dot(c, x):
    return sum(ci * xi for ci, xi in zip(c, x))

def ext(verts, c):
    vals = [dot(c, x) for x in verts]
    return (min(vals), max(vals)) if vals else (None, None)

def ge(c, b):  # dot(c,x) >= b  <=>  dot(-c,x) <= -b
    return (tuple(-ci for ci in c), -b)

A_, B_, C_, M_ = (Q(1),0,0,0), (0,Q(1),0,0), (0,0,Q(1),0), (0,0,0,Q(1))
def add(*cs):
    return tuple(sum(x) for x in zip(*cs))
def mul(k, c):
    return tuple(k * x for x in c)

ORDER = [ge(A_, Q(0)), (add(A_, mul(-1,B_)), Q(0)), (add(B_, mul(-1,C_)), Q(0)),
         ge(M_, Q(0)), (add(A_,B_,C_,mul(3,M_)), Q(1))]
B1 = add(B_, M_)
B2 = add(A_, mul(-1,B_), mul(2,M_))
U  = add(mul(2,A_), mul(Q(2,3),M_))
V  = add(A_, mul(Q(1,3),B_), mul(Q(1,3),C_), mul(Q(2,3),M_))
F  = add(C_, M_)
E  = add(mul(Q(1,2),A_), mul(Q(-3,2),B_), mul(Q(5,2),M_))
R  = add(mul(Q(1,6),A_), mul(Q(-1,2),B_), mul(Q(2,3),C_), mul(Q(3,2),M_))
L1 = mul(3, A_)
L2 = add(A_, mul(Q(2,3),F))
u1 = add(B_, mul(-1,A_)); u2 = add(C_, mul(-1,A_)); u3 = add(M_, mul(-1,B_))
r  = add(A_, mul(Q(-1,3),F))
HA2 = add(M_, mul(-1,A_), mul(-1,B_))
Bnew = add(mul(Q(9,8),A_), mul(Q(5,8),F))
Brank = add(mul(2,A_), mul(Q(1,3),F))

fails = []
def expect(name, got, want):
    ok = got == want
    print(('PASS ' if ok else 'FAIL ') + name + f'  got={got} want={want}')
    if not ok:
        fails.append(name)

def region_table(verts, z, eta):
    zeta_c = add(mul(-1,A_), B_, mul(-2,C_), mul(-5,M_))
    zeta_b = 4*z - Q(5,2)*eta
    width = min(ext(verts, u)[0] for u in (u1,u2,u3))
    minor = min(ext(verts, add(A_, mul(-2,r), mul(-1,ui), mul(-1,uj)))[0]
                for ui, uj in combinations((u1,u2,u3), 2))
    crt = min(ext(verts, add(zeta_c, mul(-1,uj)))[0] + zeta_b for uj in (u1,u2))
    ha2 = ext(verts, HA2)[1]
    strip = max(ext(verts, M_)[1], ext(verts, add(M_, mul(2,r), mul(2,u2)))[1])
    return width, minor, crt, ha2, strip

print('===== V2.1 (z=58/169) =====')
z = Q(58,169)
base = ORDER + [ge(B1,z), ge(B2,z)]
B1reg = vertices(base + [ge(U,z)])
B2reg = vertices(base + [ge(V,z)])
expect('B1 vertex count', len(B1reg), 5)
expect('B2 vertex count', len(B2reg), 5)
expect('B1 min alpha', ext(B1reg, A_)[0], Q(17,169))
expect('B2 min alpha', ext(B2reg, A_)[0], Q(131,1183))
expect('B1 max(beta-mu)', ext(B1reg, add(B_,mul(-1,M_)))[1], Q(-5,169))
expect('B2 max(beta-mu)', ext(B2reg, add(B_,mul(-1,M_)))[1], Q(-5,169))
FE3a = add(F, mul(-1,E), mul(-3,A_))
expect('B1 max(F-E-3alpha)', ext(B1reg, FE3a)[1], Q(-747,2704))
expect('B2 max(F-E-3alpha)', ext(B2reg, FE3a)[1], Q(-677,2366))

Pr = vertices(base + [ge(U,z), (add(F,mul(-1,E)), Q(0)), ge(E,z)])
Po = vertices(base + [ge(U,z), (add(E,mul(-1,F)), Q(0)), ge(R,z)])
B2r = vertices(base + [ge(V,z), (add(F,mul(-1,E)), Q(0)), ge(E,z)])
B2o = vertices(base + [ge(V,z), (add(E,mul(-1,F)), Q(0)), ge(R,z)])
expect('B2 raw intersection empty', len(B2r), 0)
expect('B2 opt intersection empty', len(B2o), 0)

tab = [((17,22,22,36),169,True,False), ((491,676,676,963),4732,True,True),
       ((158,213,223,309),1521,True,True), ((406,551,551,783),3887,True,True),
       ((389,544,544,747),3718,False,True), ((18,25,27,33),169,False,True),
       ((134,169,169,237),1183,True,True)]
listed_r = {tuple(Q(v,d) for v in num) for num,d,inr,_ in tab if inr}
listed_o = {tuple(Q(v,d) for v in num) for num,d,_,ino in tab if ino}
expect('Pr vertex set matches table', set(Pr), listed_r)
expect('Po vertex set matches table', set(Po), listed_o)

eta = Q(1,1000)
want_pr = (Q(5,169), Q(8,507), Q(8,169), Q(-3,169), Q(1201,4563))
want_po = (Q(5,169), Q(107,4563), Q(29,507), Q(-62,1521), Q(47,169))
expect('Pr (width,minor,CRT,H/A2,strip)', region_table(Pr, z, Q(0)), want_pr)
expect('Po (width,minor,CRT,H/A2,strip)', region_table(Po, z, Q(0)), want_po)
expect('Pr max 3alpha', ext(Pr, L1)[1], Q(402,1183))
expect('Po max 3alpha', ext(Po, L1)[1], Q(402,1183))
expect('Pr max(alpha+2F/3)', ext(Pr, L2)[1], Q(1214,3549))
expect('Po max(alpha+2F/3)', ext(Po, L2)[1], z)
argmax = [x for x in Po if dot(L2,x) == z]
expect('Po L2 argmax unique critical point', argmax, [tuple(Q(v,169) for v in (18,25,27,33))])
expect('Pr 3alpha < z strictly', ext(Pr, L1)[1] < z, True)
expect('Po 3alpha < z strictly', ext(Po, L1)[1] < z, True)
expect('Pr CRT margin > 1/400', region_table(Pr,z,Q(0))[2] > Q(1,400), True)
expect('Po CRT margin > 1/400', region_table(Po,z,Q(0))[2] > Q(1,400), True)

print('--- V2.1 Section 4 ranges (z in [9/26, 8/23]) ---')
e1, e2, e3 = B1, B2, U
zl, zh = Q(9,26), Q(8,23)
union = []
for ei in (e1,e2,e3):
    cons = ORDER + [ge(e1,zl), ge(e2,zl), ge(e3,zl), (ei, zh)]
    union.append(vertices(cons))
def union_ext(c):
    lo = min(ext(vs,c)[0] for vs in union if vs)
    hi = max(ext(vs,c)[1] for vs in union if vs)
    return lo, hi
expect('alpha range', union_ext(A_), (Q(11,104), Q(3,26)))
expect('beta range', union_ext(B_), (Q(15,104), Q(2,13)))
expect('gamma range', union_ext(C_), (Q(15,104), Q(5,32)))
expect('mu range', union_ext(M_), (Q(5,26), Q(21,104)))
for nm, uu in (('u1',u1),('u2',u2),('u3',u3)):
    lo, hi = union_ext(uu)
    print(f'INFO {nm} exact range [{lo}, {hi}]')
    expect(f'{nm} within claimed [3/104, 3/52]', lo >= Q(3,104) and hi <= Q(3,52), True)

print()
print('===== V3.0 (z0=12/35) =====')
z0 = Q(12,35)
base0 = ORDER + [ge(B1,z0), ge(B2,z0)]
Ureg = vertices(base0 + [ge(U,z0)])
Vreg = vertices(base0 + [ge(V,z0)])
allv = Ureg + Vreg
expect('(3.1) min alpha', min(dot(A_,x) for x in allv), Q(1,10))
expect('(3.1) max(beta-mu)', max(dot(add(B_,mul(-1,M_)),x) for x in allv), Q(-1,35))
expect('(3.1) max(F-E-3alpha)', max(dot(FE3a,x) for x in allv), Q(-11,40))

regions = {
 'U,E>=F': (U, [(add(F,mul(-1,E)), Q(0)), ge(E,z0)]),
 'U,F>=E': (U, [(add(E,mul(-1,F)), Q(0)), ge(R,z0)]),
 'V,E>=F': (V, [(add(F,mul(-1,E)), Q(0)), ge(E,z0)]),
 'V,F>=E': (V, [(add(E,mul(-1,F)), Q(0)), ge(R,z0)]),
}
want32 = {
 'U,E>=F': (5, Q(1,35), Q(1,70), Q(113,2800), Q(-1,70), Q(748,2835)),
 'U,F>=E': (6, Q(1,35), Q(13,567), Q(1297,25200), Q(-38,945), Q(442,1575)),
 'V,E>=F': (1, Q(1,35), Q(1,35), Q(233,2800), Q(-2,35), Q(9,35)),
 'V,F>=E': (1, Q(1,35), Q(1,35), Q(233,2800), Q(-2,35), Q(9,35)),
}
for nm, (br, extra) in regions.items():
    vs = vertices(base0 + [ge(br,z0)] + extra)
    got = (len(vs),) + region_table(vs, z0, eta)
    expect(f'(3.2) {nm}', got, want32[nm])

P = vertices(base0 + [ge(U,z0), ge(R,z0), ge(L2,z0)])
wantP = [(Q(4,35),Q(5,35),Q(5,35),Q(7,35)),
         tuple(Q(v,525) for v in (56,78,85,102)),
         tuple(Q(v,245) for v in (26,36,39,48)),
         tuple(Q(v,2765) for v in (294,410,441,540)),
         tuple(Q(v,1015) for v in (108,150,162,198))]
expect('P vertex set', set(P), set(wantP))
wantBnew = {wantP[0]: Q(12,35), wantP[1]: Q(1439,4200), wantP[2]: Q(669,1960),
            wantP[3]: Q(7551,22120), wantP[4]: Q(99,290)}
for x in P:
    expect(f'Bnew at {x}', dot(Bnew,x), wantBnew[x])
F3a = add(F, mul(-3,A_))
expect('P F-3alpha range', ext(P, F3a), (Q(0), Q(9,245)))
expect('P max Brank', ext(P, Brank)[1], z0)
expect('P max Bgcd = max L2 - 1/500', ext(P, L2)[1] - Q(1,500), Q(10777,31500))
expect('P max Bnew <= z0', ext(P, Bnew)[1] <= z0, True)

lam = mul(Q(1,4), F3a)
theta_c, theta_b = A_, Q(-1,500)
kappa_c, kappa_b = add(M_, mul(-1,A_)), Q(1,500)
def margin(cV, cS, cJ):
    c = add(mul(cV,theta_c), mul(-cS,lam), mul(-cJ,kappa_c))
    b = cV*theta_b - cJ*kappa_b
    return ext(P, c)[0] + b
expect('det margin p=3 D=200', margin(38715994, 258845870, 10933840), Q(3983493446,6125))
expect('det margin p=2 D=10', margin(92, 486, 33), Q(409,196))
zeta_c = add(mul(-1,A_), B_, mul(-2,C_), mul(-5,M_))
zeta_b = 4*z0 - Q(5,2)*eta
c54 = add(mul(54,zeta_c), mul(-440,lam))
expect('CRT margin 54zeta-440lambda', ext(P, c54)[0] + 54*zeta_b, Q(19557,9800))

print()
print(f'TOTAL failures: {len(fails)}')
for f in fails:
    print('FAILED:', f)
raise SystemExit(1 if fails else 0)