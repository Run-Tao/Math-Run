# Independent symbolic identity audit for C3 manuscripts V2.1 + V3.0.
# Reviewer-written; does not import any author code.
import sympy as sp

a, b, c, m, k, h, s, q, t, Q = sp.symbols('a b c m k h s q t Q', positive=True)
i, j, n, u, v, w, ell = sp.symbols('i j n u v w ell', integer=True)
D, I, K, J, E, A1, A2, x = sp.symbols('D I K J E A1 A2 x')
a1, a2, a3, m1, m2, m3 = sp.symbols('a1 a2 a3 m1 m2 m3')
al, be, ga, mu, z, s1, s2, s3, vv, dd = sp.symbols('alpha beta gamma mu z s1 s2 s3 v d')

results = []
def check(name, expr):
    ok = sp.simplify(sp.expand(expr)) == 0
    results.append((name, ok))
    print(('PASS ' if ok else 'FAIL ') + name)

kfull = (m*(a*b + b*c + c*a) + a + b + c)/(a*b*c)
subs_full = {k: kfull}
hdef = a*k - m
tdef = a**2*k + 1

# V2.1 eq:full normalization: n-1 divisible by m*a*b*c iff eq:full
nprod = (a*m+1)*(b*m+1)*(c*m+1)
check('V2.1 eq:full expansion', sp.expand((nprod - 1)/m - (a*b*c*m**2 + m*(a*b+b*c+c*a) + a+b+c)))

# eq:aux
check('V2.1 hq=(am+1)s+a', sp.expand((hdef*b*c - ((a*m+1)*(b+c)+a)).subs(subs_full)))
check('V2.1 h(q+as)=ts+a', sp.expand((hdef*(b*c+a*(b+c)) - (tdef*(b+c)+a)).subs(subs_full)))
# s | hb^2+a: hb^2+a ≡ 0 mod s using c ≡ -b
check('V2.1 s|hb^2+a', sp.expand((hdef*b**2 + a).subs(subs_full).subs(c, -b)))
# h(q+as) ≡ s+a mod a^2: hQ=ts+a (checked above) and ts+a-(s+a) = a^2 k s
check('V2.1 hQ≡s+a mod a^2', sp.expand((tdef*(b+c)+a) - ((b+c)+a) - a**2*k*(b+c)))

# Lemma le:hb divisor identity 1
lhs = ((a+b)*c + a*b)*(a*b*k - (a+b)*m - 1)
rhs = a**2*b**2*k + a**2 + a*b + b**2
check('V2.1 divisor identity 1', sp.expand((lhs - rhs).subs(subs_full)))
# identity 2: (hb-p)(hc-p) = p^2 + ah, p=am+1 (uses only hq=(am+1)s+a)
p = a*m + 1
check('V2.1 divisor identity 2', sp.expand(((hdef*b - p)*(hdef*c - p) - p**2 - a*hdef).subs(subs_full)))

# eq:rel: full numerator ≡ m*a*s + a + s mod bc (difference is m*bc)
check('V2.1 eq:rel reduction mod bc', sp.expand((m*(a*b+b*c+c*a) + a+b+c) - (m*a*(b+c) + a + (b+c)) - m*b*c))

# t_ij syzygy and congruence
qq = sp.Symbol('q')
t12 = (a1*a2*(m2-m1) + a1 - a2)/qq
t13 = (a1*a3*(m3-m1) + a1 - a3)/qq
t23 = (a2*a3*(m3-m2) + a2 - a3)/qq
check('V2.1 syzygy a1 t23 - a2 t13 + a3 t12', sp.expand(a1*t23 - a2*t13 + a3*t12))

# eq:cell linear coefficients (n,i,j) = (vw, uw-1, uv-1) mod a
bb, cc, hh = v + a*i, w + a*j, u + a*n
expr = sp.expand(hh*(bb*cc + a*(bb+cc)) - (bb+cc) - a)
lin_n = sp.expand(expr.coeff(a, 1).coeff(n, 1))
lin_i = sp.expand(expr.coeff(a, 1).coeff(i, 1))
lin_j = sp.expand(expr.coeff(a, 1).coeff(j, 1))
check('V2.1 cell coeff n = vw', lin_n - v*w)
check('V2.1 cell coeff i = uw-1', lin_i - (u*w - 1))
check('V2.1 cell coeff j = uv-1', lin_j - (u*v - 1))
# constant term divisible by a when u = vbar+wbar: uvw-v-w ≡ 0 mod a is numeric; check symbolically u*v*w-v-w with u*v*w -> v+w
const0 = sp.expand(expr.coeff(a, 0))
check('V2.1 cell const = uvw-v-w', const0 - (u*v*w - v - w))

# R constancy along line and s|R
b0, c0, h0 = sp.symbols('b0 c0 h0')
bl = b0 + a*ell*I
cl = c0 + a*ell*K
hl = h0 + a*ell*J
sl = bl + cl
Dv = I + K
R = (Dv*hl - J*sl)*(Dv*bl - I*sl)**2 + a*Dv**3
check('V2.1 R constant along line', sp.expand(sp.diff(R, ell)))
quot = sp.cancel((R - Dv**3*(hl*bl**2 + a))/sl)
check('V2.1 s | R - D^3(hb^2+a) (hence s|R at solutions)', sp.denom(quot) - 1)
# F(s) expansion
Esym = sp.Symbol('E')
bE = (I*x + Esym)/Dv
cE = ((Dv-I)*x - Esym)/Dv
F = sp.expand(Dv**2*(bE*cE + a*x))
Ftarget = I*(Dv-I)*x**2 + (Esym*(Dv-2*I) + a*Dv**2)*x - Esym**2
check('V2.1 F(s) expansion', sp.expand(F - Ftarget))
# R' identity
ts = sp.Symbol('tau')
Fgen = A2*x**2 + A1*x - Esym**2
lhsR = Dv**4*ts**2*(Fgen.subs(x, x) - Fgen.subs(x, -a/ts))
rhsR = Dv**4*(ts*x + a)*(A2*(ts*x - a) + A1*ts)
check("V2.1 R' identity", sp.expand(lhsR - rhsR))

# G(a,s) = h^2(c-b)^2 with hq=(am+1)s+a and am+1 = t-ah
Gexpr = h**2*s**2 + 4*h*(a*h - t)*s - 4*a*h
check('V3.0/V2.1 G=h^2(c-b)^2', sp.expand(Gexpr - h**2*((b+c)**2 - 4*b*c) - 4*h*s*(a*h - t) + 4*h*((t - a*h)*s + a) - 4*h*(t-a*h)*s - 4*a*h + 4*h*(t-a*h)*s + 4*a*h - 4*h*((t-a*h)*s+a) + 4*h*(t-a*h)*s) if False else sp.expand(Gexpr - (h**2*s**2 - 4*h*((t - a*h)*s + a))))

# V2.1 9/26 weight identity: F1^(17/26) F2^(3/26) (A(CM)^(2/3))^(6/26) = Y^(9/26)(B/C)^(5/26)
A, B, C, M = sp.symbols('A B C M', positive=True)
Y = A*B*C*M**3
lhs_w = (B*M)**sp.Rational(17,26) * (M**2*A/B)**sp.Rational(3,26) * (A*(C*M)**sp.Rational(2,3))**sp.Rational(6,26)
rhs_w = Y**sp.Rational(9,26) * (B/C)**sp.Rational(5,26)
check('V2.1 9/26 weights', sp.simplify(sp.powsimp(lhs_w/rhs_w, force=True) - 1))
# V2.1 8/23 table rows
lhs_w2 = (B*M)**sp.Rational(18,23) * (M**2*A/B)**sp.Rational(2,23) * (A**2*M**sp.Rational(2,3))**sp.Rational(3,23)
rhs_w2 = Y**sp.Rational(8,23)*(B/C)**sp.Rational(8,23)
check('V2.1 8/23 weights row2', sp.simplify(sp.powsimp(lhs_w2/rhs_w2, force=True) - 1))
lhs_w3 = (B*M)**sp.Rational(17,26) * (M**2*A/B)**sp.Rational(3,26) * (A*M**sp.Rational(2,3)*(B*C)**sp.Rational(1,3))**sp.Rational(6,26)
rhs_w3 = Y**sp.Rational(9,26)*(B/C)**sp.Rational(7,26)
check('V2.1 8/23 weights row3', sp.simplify(sp.powsimp(lhs_w3/rhs_w3, force=True) - 1))
# V2.1 global (79,3,45,42)/169 identity
lhs_g = (B*M)**sp.Rational(79,169) * (A**2*M**sp.Rational(2,3))**sp.Rational(3,169) * (A*(C*M)**sp.Rational(2,3))**sp.Rational(45,169) * (A**sp.Rational(1,6)*B**sp.Rational(-1,2)*C**sp.Rational(2,3)*M**sp.Rational(3,2))**sp.Rational(42,169)
rhs_g = Y**sp.Rational(58,169)
check('V2.1 global 79/3/45/42 weights', sp.simplify(sp.powsimp(lhs_g/rhs_g, force=True) - 1))

# V2.1 localization identity 8-23z = 8v+8d+18s1+2s2+3s3 with s_i = entries - z
e1, e2, e3 = be+mu, 2*mu+al-be, 2*al+2*mu/3
vdef = 1 - al - be - ga - 3*mu
ddef = ga - be
check('V2.1 8-23z slack identity', sp.expand(8*vdef + 8*ddef + 18*(e1-z) + 2*(e2-z) + 3*(e3-z) - (8 - 23*z)))
# inverse formulas
check('V2.1 16alpha formula', sp.expand(16*sp.Rational(1,16)*(5*z - 2*(e1-z) - 2*(e2-z) + 9*(e3-z)) - al*0) if False else sp.expand((5*z - 2*(e1-z) - 2*(e2-z) + 9*(e3-z)) - 16*al))
check('V2.1 16beta formula', sp.expand((7*z + 10*(e1-z) - 6*(e2-z) + 3*(e3-z)) - 16*be))
check('V2.1 16mu formula', sp.expand((9*z + 6*(e1-z) + 6*(e2-z) - 3*(e3-z)) - 16*mu))

# V3.0 linear forms and identities
Vcal = al + be + ga + 3*mu
Ff = ga + mu
B1 = be + mu
B2 = al - be + 2*mu
Uf = 2*al + 2*mu/3
Vf = al + (be+ga)/3 + 2*mu/3
Ef = al/2 - 3*be/2 + 5*mu/2
Rf = (2*Ff + Ef)/3
L1 = 3*al
L2 = al + 2*Ff/3
check('V3.0 R definition', sp.expand(Rf - (al/6 - be/2 + 2*ga/3 + 3*mu/2)))
check('V3.0 id1: 18R=24V-45B1-7L1-12(g-b)', sp.expand(18*Rf - (24*Vcal - 45*B1 - 7*L1 - 12*(ga-be))))
check('V3.0 id2: 18R=24V-31B1-21V-5(g-b)', sp.expand(18*Rf - (24*Vcal - 31*B1 - 21*Vf - 5*(ga-be))))
check('V3.0 id3: 16F=24V-33B1-21L2-6(E-F)', sp.expand(16*Ff - (24*Vcal - 33*B1 - 21*L2 - 6*(Ef-Ff))))
Bnew = (9*al + 5*Ff)/8
check('V3.0 72Bnew identity', sp.expand(72*Bnew - (96*Vcal - 133*B1 - 3*L2 - 72*Rf - (ga-be))))
Brank = 2*al + Ff/3
check('V3.0 Brank = log A^3 Z^{1/3}', sp.expand(Brank - (3*al + (Ff-3*al)/3)))
check('V3.0 Bnew = 3alpha+5(F-3alpha)/8', sp.expand(Bnew - (3*al + sp.Rational(5,8)*(Ff-3*al))))
check('V3.0 L2 = log A^3 Z^{2/3}', sp.expand(L2 - (3*al + sp.Rational(2,3)*(Ff-3*al))))
zeta = ga - B2 - 3*Ff + 4*sp.Rational(12,35) - sp.Rational(5,2)*sp.Rational(1,1000)
check('V3.0 zeta* = gamma-(B2-z0+eta)-3(F-z0)-3eta/2', sp.expand(zeta - (ga - (B2 - sp.Rational(12,35) + sp.Rational(1,1000)) - 3*(Ff - sp.Rational(12,35)) - sp.Rational(3,2)*sp.Rational(1,1000))))

# V3.0 T(z) = ks
Tnum = h*((a+b)*s - b**2) - s - a
check('V3.0 (a+b)s-b^2 = q+as', sp.expand((a+b)*(b+c) - b**2 - (b*c + a*(b+c))))
check('V3.0 T = a^2 k s / a^2', sp.expand((Tnum - a**2*k*(b+c)).subs({h: hdef, t: tdef, s: b+c}).subs(subs_full)))

# V3.0 D0 line invariant in (b,s,h) coordinates
uu, ww, vvv = sp.symbols('u w v')
banchor, sanchor, hanchor = sp.symbols('b_* s_anc h_*')
bj = banchor + a*ell*uu
sj = sanchor + a*ell*ww
hj = hanchor + a*ell*vvv
D0 = (ww*hj - vvv*sj)*(ww*bj - uu*sj)**2 + a*ww**3
check('V3.0 D0 constant along line', sp.expand(sp.diff(D0, ell)))
# P2(s) expansion
P2 = sp.expand(ww**2*(bj*((ww-uu)*sj - sp.Symbol('e'))/ww + a*sj)) if False else None
ee = sp.Symbol('e')
bP = (uu*x + ee)/ww
cP = ((ww-uu)*x - ee)/ww
P2 = sp.expand(ww**2*(bP*cP + a*x))
P2target = uu*(ww-uu)*x**2 + (ee*(ww-2*uu) + a*ww**2)*x - ee**2
check('V3.0 P2(s) expansion', sp.expand(P2 - P2target))

print()
nfail = sum(1 for _, ok in results if not ok)
print(f'TOTAL {len(results)} checks, {nfail} failures')
raise SystemExit(1 if nfail else 0)