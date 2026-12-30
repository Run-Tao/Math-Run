# C3-72 — A mixed-modulus determinant and Salberger line cleanup for factorable \(a\)

**Scope and provenance (independently reconstructed and cross-audited by AI mathematical reviewers).** Restricted theorem at the critical \(T^{35}\)
box. Uses Antigravity-R2 Energy-Geom's composite-divisor cell grouping,
cellwise determinant, line bound, and quadric Hilbert-function determinant
(as independently audited), and the two-stage subdivision in
[C3-67](Dot-C3-67-factorable-a-two-stage-subdivision.md). The new ingredients are the
coprime \(e_0\)-divisibility of the *same integer determinants* (full
3D mixed-column enhancement independently cross-checked by two routes,
plus extension to planes and quadrics)
and application of Salberger's affine covering theorem with a direct
arithmetic cleanup of its low-degree curves (independently reconstructed in the line-count audit).
The global exponent \(12/35\) is unchanged.

## Theorem
Let \(X=T^{35}\) and
\((A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3)\).
For every fixed
\[
 0<\delta\le\Delta_0<
 \frac{190975769290}{394050605161}=0.4846478264\ldots,
\]
there is some \(c=c(\delta,\Delta_0)>0\) such that the number of actual
three-prime tuples in this box for which \(a\) has any divisor
\(e\in[T^\delta,T^{\Delta_0}]\) is
\(O_{\delta,\Delta_0,\varepsilon}(T^{12-c+\varepsilon})\).
The strict estimate persists in a sufficiently small neighborhood of
the critical ordered box in exponent space. There is no assertion
that \(c=2\delta/9\), nor that the complement is power-sparse.

The preliminary deletions and notation are as in the preceding
two-stage subdivision note. In particular, after
\(O_\varepsilon(T^{12-\min(\eta,\eta_a)+\varepsilon})\) deletions,
\[
 (a,s)\le T^\eta,\quad
 s_*=\prod_{p\parallel s,p\nmid a}p\gg T^{5-4\eta},\quad
 a_{\mathrm{pow}}\le T^{3\eta_a}.
\]
Choose \(e\asymp T^\Delta\) canonically by dyadic grouping; \(d=a/e\).
Writing \(e=e_0e_b\) with \(e_b\) supported precisely on primes of \(e\)
which divide \(d\), one has \((e_0,d)=1\),
\(e_b\le T^{3\eta_a}\), \(e_0\gg T^{\Delta-3\eta_a}\).
As before \(g_d=(d,s_0)\), \(d'=d/g_d\), \(S_0(\ell)=s/g_d\),
\(R_0=(hQ-s-a)/d^2\), \(Q=(a+b)s-b^2\) (the physical quadratic),
\(Y=g_d e_b^2 k\), and \(YS_0=R_0/e_0^2\).
The \(d'\)-adic arguments hold in \(\mathbf Z_{(d')}\), with integer
evaluated \(Y\) of archimedean size at most \(T^\kappa\), where
\[
 \theta=4-\Delta-\eta,\qquad \kappa=3+\eta+6\eta_a,\qquad
 d'\gg T^\theta .
\]
The affine physical map from integer lattice coordinates \(\ell\) to
\((b,s,h)\) has integral matrix determinant \(\pm d^4\).

## 1. A second coprime determinant divisor

Use the polynomial
\[
 \mathcal F(b,s,h)=h b^2-h(a+b)s+s+a=-a^2ks
\]
at all actual points. In particular \(e_0^2\mid\mathcal F\).
For each prime \(p\mid e_0\) the affine coordinate map has determinant
a \(p\)-adic unit. Since \(p\mid a\),
\[
 \overline{\mathcal F}=h b(b-s)+s\quad\text{over }\mathbf F_p.
\]
This polynomial is irreducible of degree three (even for \(p=2\)):
it is primitive and linear in \(h\), since \(b(b-s)\) and \(s\) are
coprime in \(\mathbf F_p[b,s]\). The same argument shows
\(\overline{\mathcal F}-c\) irreducible for every \(c\in\mathbf F_p\).
The \(\mathcal F\) below is expressed in the relevant integer coordinates
of the cell/subcube/plane. In the planes and quadrics we operate on the pure columns of the
original \(d'\)-adic evaluation determinant. For the full 3D determinant
we strengthen the coprime factor using both pure and mixed columns.

### 1.1 Full three-dimensional pure and mixed blocks
We retain the notation \(e=e_0e_b\), \((e_0,d)=1\), \(d'=d/g_d\),
\(Y=g_d e_b^2 k\), \(R_0=(hQ-s-a)/d^2\), \(S_0=s/g_d\),
\(YS_0=R_0/e_0^2\).
Use \(D\) for the fixed degree cutoff and \(w_0>2\) for the mixed
monomial weight in the three-dimensional determinant (not the
subdivision size exponent). The original evaluation columns are
all pure \(\ell^\alpha\) of degree \(\le D\), plus
\(Y^j\ell^\alpha\) (\(j\ge1\)) with
\(w_0j+|\alpha|\le D\), the mixed \(\alpha\)'s using two of the
three coordinates. Their independence over \(\mathbf Q\), and the
\(d'\)-adic divisor \(d'^{V_0}\) of the original integer determinant,
are precisely the original three-dimensional lemma.

Fix \(p\mid e_0\) and put \(Z=e_0^2Y\).
Multiply each mixed column by \(e_0^{2j}\); the determinant is
multiplied by \(e_0^{2J_1}\), where \(J_1=\sum j\).
The scaled columns are evaluations of monomials in \((Z,\ell)\)
with weighted degree \(\le D\), weights \((w_0,1,1,1)\).
The affine physical coordinate map \(\ell\mapsto (b,s,h)\) has
determinant \(\pm d^4\), a \(p\)-adic unit, so each \(\ell\) is a
\(p\)-integral affine linear form in \((b,s,h)\).
The scaled monomials therefore expand into \(p\)-integral linear
combinations of weighted-degree-\(\le D\) monomials in \((Z,b,s,h)\).
At actual points,
\[
 Zs=g_dR_0.
\]
This is an equation over \(\mathbf Z_p\), expressing the left
monomial of weight \(w_0+1>3\) by a polynomial of degree at most three
in physical coordinates (coefficients \(p\)-integral because \(p\nmid d\)).
Thus repeated replacement of \(Zs\) lowers the \(Z\)-degree without
increasing weighted degree. In particular evaluation of every
original scaled column is a \(\mathbf Z_p\)-linear combination of the
following **canonical** \(N\) evaluation columns:
\[
 b^i s^\ell h^k,\quad i+\ell+k\le D;\qquad
 Z^j b^i h^k,\quad j\ge1,\quad w_0j+i+k\le D.
\]
The count is exactly the original \(N\); no \(p\)-integral basis
assumption on the originally selected two mixed coordinates is needed.
Using physical \(s\) rather than \(S_0=s/g_d\) also avoids any need
for \(p\nmid g_d\).

Write \(\mathcal F=hb^2-h(a+b)s+s+a=-a^2ks\).
For each canonical pure or mixed column, set
\(r=\min(\lfloor i/2\rfloor,k)\). Replace respectively by
\[
 \mathcal F^r b^{i-2r}s^\ell h^{k-r},
 \qquad
 Z^j\mathcal F^r b^{i-2r}h^{k-r}.
\]
These replacements stay within the original weighted degree budget.
Reduce each occurrence of \(Zs\) as above. The transition matrix on the
canonical columns is triangular by \(Z\)-degree, because reductions
never increase that degree. The pure block has diagonal entry one in
graded lexicographic order with \(b\) first (the leading term
of \(\mathcal F\) is \(hb^2\)).
For each mixed degree \(j\), its top \(Z^j\) block comes from the
terms containing no \(s\), hence is
\[
 Z^j(hb^2+a)^r b^{i-2r}h^{k-r}.
\]
This too is triangular with diagonal entry one in the same order on
\(b,h\). All remaining terms contain \(s\) and, after \(Zs\)-reduction,
belong to lower \(Z\)-degree blocks. Thus the replacement matrix is
invertible over \(\mathbf Z_p\). At each actual point both \(Z\) and
\(\mathcal F\) are divisible by \(e_0^2\); the new column corresponding
to indices \(j,r\) is therefore divisible by \(p^{2(j+r)v_p(e_0)}\).
The determinant of the new columns, and hence that of the canonical
columns, has valuation at least \(2(J_1+E_3^{\rm full})v_p(e_0)\), where
\[
 E_3^{\rm full}=
 \sum_{r\ge1}\binom{D-3r+3}{3}
 +\sum_{j\ge1}\sum_{r\ge1}
   \binom{\lfloor D-w_0j\rfloor-3r+2}{2}.
\]
Only nonnegative remaining degrees are summed. Since the original
scaled columns were integral combinations of the canonical columns,
their determinant has at least this divisibility; after removing the
initial scaling \(e_0^{2J_1}\), the **original** integer determinant
has valuation at least \(2E_3^{\rm full}v_p(e_0)\).
Do this independently for all \(p\mid e_0\).
The resulting factor \(e_0^{2E_3^{\rm full}}\) divides the original
integer determinant. Because it is coprime to \(d'^{V_0}\), their
product divides the same determinant. No assertion about the
\(d'\)-adic valuation of the scaled/changed matrix is needed.

For the fixed \(D=1000,\ w_0=5/2\) used in the strongest version,
the exact certificate is
\[
 (N,S,J_1,B_0,V_0)=
 (234334901,159017809350,6700013200,196540422579,24122586829),
 \quad
 (E_{\mathrm{pure}},E_{\mathrm{mixed}},E_3^{\mathrm{full}})
 =(13916597139,5522227911,19438825050).
\]
The finite monomial formulas are the usual degree-count identities:
if \(r_j=\lfloor D-w_0j\rfloor\ge0\), then
\[
 N=\binom{D+3}{3}+\sum_{j=1}^{\lfloor D/w_0\rfloor}\binom{r_j+2}{2},
\quad
 S=3\binom{D+3}{4}+\sum_{j=1}^{\lfloor D/w_0\rfloor}2\binom{r_j+2}{3},
\quad
 J_1=\sum_{j=1}^{\lfloor D/w_0\rfloor}j\binom{r_j+2}{2}.
\]
Let \(D_b\) be the smallest integer with \(\binom{D_b+3}{3}\ge N\);
then
\(B_0=3\binom{D_b+2}{4}
+D_b(N-\binom{D_b+2}{3})\)
and \(V_0=B_0-S-2J_1\).
All sums use exact integers and fixed cutoffs. The smaller \(D=200\)
certificate gives \(E_{\mathrm{pure}}=22441650\),
\(E_{\mathrm{mixed}}=8622471\), \(E_3^{\mathrm{full}}=31064121\), with
\((S,J_1,V_0)=(258845870,10933840,38715994)\).
The corresponding first threshold is
\(3051561400/6429416877=0.4746249089\ldots\),
so that cutoff alone also gives a strict restricted improvement.

### 1.2 Saturated integer plane coordinates
For a rational auxiliary plane with at least three affinely independent
integer points, choose an integer anchor and a saturated basis of its
parallel rank-two lattice, as in the original proof. Modulo each
\(p\mid e_0\) this basis has rank two, since it extends to a unimodular
three-dimensional basis. The physical map remains invertible modulo
\(p\), so the restriction of \(\mathcal F\bmod p\) to the plane is a
nonconstant polynomial of degree \(m_p\in\{1,2,3\}\): otherwise the
plane would divide \(\overline{\mathcal F}-c\), contrary to irreducibility.
For the two-variable pure block of all monomials \(\beta\) of degree
at most \(D\), choose the leading monomial \(M_p\) of this restriction
in any graded monomial order.
Define
\[
 r_\beta=\max\{j\ge0:M_p^j\mid\beta,\
                 |\beta|+(3-m_p)j\le D\}.
\]
Replace \(\beta\) by \(\mathcal F^{r_\beta}\beta/M_p^{r_\beta}\).
It still has total degree at most \(D\), even if the actual degree of
\(\mathcal F\) exceeds \(m_p\) before reduction.
The transition matrix is triangular with unit diagonal *modulo \(p\)*:
the reduced leading term is a unit multiple of \(\beta\).
It is accordingly invertible over \(\mathbf Z_p\).
Moreover,
\[
 \sum_\beta r_\beta
 =\sum_{j\ge1}\#\{\beta:M_p^j\mid\beta,\
                     |\beta|+(3-m_p)j\le D\}
 =\sum_{j\ge1}\binom{D-3j+2}{2}=:E_{\rm pl}.
\]
The second equality uses \(\beta=M_p^j\gamma\); the remaining condition
is exactly \(|\gamma|\le D-3j\).
Thus the original evaluation determinant on a varying-\(s\) plane
is divisible by \(p^{2E_{\rm pl}v_p(e_0)}\).
For \(D=10\), \(E_{\rm pl}=36+15+3=54\).
The original constant-\(s\) plane argument using \(s_*\) already has
ample margin and needs no extra factor here.

### 1.3 Quadrics: a saturated filtered quotient proof
Let \(Q_{\rm aux}(\ell)\) be a rational irreducible quadratic auxiliary
polynomial. Choose its primitive integer representative. Fix
\(p\mid e_0\). Let \(M_D\) denote the \(\mathbf Z_p\)-module of
three-variable polynomials of total degree \(\le D\), and regard
\(M_r=0\) for \(r<0\).
The quotient lattice
\[
 V_D=M_D/(Q_{\rm aux}M_{D-2})
\]
is free of rank \((D+1)^2\).
Indeed, multiplication by \(Q_{\rm aux}\) is saturated: if a polynomial
in \(M_D\) is a multiple of \(Q_{\rm aux}\) over \(\mathbf Q_p\), then
its quotient has integral coefficients by the multiplicativity of
polynomial content over a DVR and the primitivity of \(Q_{\rm aux}\);
its degree is at most \(D-2\).
This is also a direct way of seeing the quotient is torsion-free, hence
free over the PID \(\mathbf Z_p\).
Reduction yields
\[
 V_D/pV_D\simeq M_{D,p}/(\overline Q_{\rm aux}M_{D-2,p}),
\]
where \(M_{r,p}\) is the polynomial space over \(\mathbf F_p\).
**The degree bound remains \(D-2\)** even if the degree of
\(\overline Q_{\rm aux}\) drops. There is no leading-coefficient
unit assumption. The reduction \(\overline Q_{\rm aux}\ne0\), and
\(\gcd(\overline{\mathcal F},\overline Q_{\rm aux})=1\) since the
former is irreducible degree three, the latter has degree at most two.
Here \(\overline{\mathcal F}\) is viewed in full \(\ell\)-coordinates,
where the affine change of variables mod \(p\) is invertible;
in particular it still has degree exactly three.

For \(j\ge0\), define a nested filtration \(W_j\subseteq V_D/pV_D\) by
\[
 W_j = \operatorname{image}(\overline{\mathcal F}^{\,j}
                          M_{D-3j,p}).
\]
The kernel of the map \(G\mapsto\overline{\mathcal F}^{\,j}G\)
to \(V_D/pV_D\) is exactly
\(\overline Q_{\rm aux} M_{D-3j-2,p}\).
For if
\(\overline{\mathcal F}^{\,j}G=\overline Q_{\rm aux}H\),
\(\deg H\le D-2\), coprimality implies
\(G=\overline Q_{\rm aux}G_0\) and
\(H=\overline{\mathcal F}^{\,j}G_0\).
Since the latter has degree \(3j+\deg G_0\) when nonzero,
\(\deg G_0\le D-3j-2\); the converse is immediate.
Thus
\[
 \dim_{\mathbf F_p}W_j=(D-3j+1)^2
 \quad(0\le3j\le D);
\]
zero for larger \(j\). This dimension calculation also covers the
case of degree drop of \(\overline Q_{\rm aux}\), and even nonzero
constant reduction (the latter would make occupied points impossible).

Choose a basis of \(W_0\) adapted to the decreasing filtration.
A basis element chosen in \(W_j\setminus W_{j+1}\) is represented by
\(\overline{\mathcal F}^{\,j}\overline G\) for
\(\deg G\le D-3j\), and can be lifted to the class of
\(\mathcal F^jG\) in \(V_D\).
The lifted classes are a \(\mathbf Z_p\)-basis
(their reductions form a basis, or equivalently the change matrix has
unit determinant over \(\mathbf Z_p\)).
Their evaluations on points of \(Q_{\rm aux}=0\) are well-defined on
the quotient and divisible by \(p^{2j v_p(e_0)}\).
Every **original** pure standard monomial column from the quadric
Hilbert-function determinant is the evaluation of a class in \(V_D\),
hence an integral \(\mathbf Z_p\)-linear combination of this new basis.
Consequently its original determinant (mixed columns unchanged) is
also divisible by
\[
 p^{2E_{\rm q}v_p(e_0)},\qquad
 E_{\rm q}=\sum_{j\ge1,\ 3j\le D}(D-3j+1)^2 .
\]
There is no need to assume that the *original* rational standard
monomial basis is saturated: a nonunit transition determinant only
adds to divisibility. For \(D_q=100\), \(E_{\rm q}=109428\).

### 1.4 Combined determinant margin
For the 3D, varying-\(s\) plane and quadric branches respectively,
multiplying the above prime-power factors gives \(e_0^{2E}\)
dividing the original integer determinant. The \(d'\)-adic valuation
already proved by the separate determinant lemmas gives \(d'^{V_0}\)
for that very same determinant. Since \((e_0,d')=1\), these factors
multiply. Hence a sufficient strict vanishing inequality is
\[
 (4-\Delta-\eta)V_0+2(\Delta-3\eta_a)E
 >
 w\Delta\,S+(3+\eta+6\eta_a)J_1,\tag{1}
\]
where \(w\Delta\) is the archimedean exponent of the local coordinate cube.
All integer determinants, polynomial degree bounds and independence
statements are otherwise unchanged. In particular the \(d'\)-adic
expansion proof is not altered based on the \(p\)-adic basis at
\(p\mid e_0\); the product follows solely from divisibility at disjoint
prime supports.

## 2. Uniform surface cover and arithmetic cleanup of lines

Use P. Salberger, *Counting rational points on projective varieties*,
Proc. Lond. Math. Soc. (3) 126 (2023), 1092–1133,
[Theorem 7.2](https://doi.org/10.1112/plms.12508).
For a geometrically integral projective surface of degree \(d_S\) with
proper intersection with the hyperplane at infinity, the theorem
provides \(O_{d_S}(L^{1/\sqrt{d_S}}\log L+1)\)
geometrically integral curves of bounded degree and at most
\(O_{d_S,\varepsilon}(L^{2/\sqrt{d_S}+\varepsilon})\)
**nonsingular affine integer points** not on these curves.
The latter follows from the theorem's
\(c/\log(1+\log L)\) error in the exponent, with \(c\) depending only
on degree. This is the covering theorem, not the stronger Corollary 7.3
which imposes a condition on the section at infinity; here no
irreducibility assumption on the top homogeneous part is used.
Affine integer points on a geometrically integral curve of degree
\(\ge2\) in the coordinate cube are
\(O_{d_S,\varepsilon}(L^{1/2+\varepsilon})\) (the standard affine-curve
bound, used also in the proof of Salberger's Corollary 7.3).
The singular locus of an irreducible surface in characteristic zero
has dimension at most one and bounded degree, costing \(O_{d_S}(L)\)
by slicing curves of bounded degree. We must separately bound actual
points on the covering *lines*.

**Global deletion of degenerate multi-point lines.**
For each dyadic divisor range \(e\asymp T^\Delta\) the original
lift-coordinate widths are \(J=Z=T^{1+\Delta}\), \(V=T^{2+\Delta}\).
Any line with at least two actual points in the same \(d\)-cell is
parallel to a primitive vector of the homogeneous carry lattice.
Write that vector in physical lift coordinates as \((u,w,v)\), so
physical differences along the line are \(d(u,w,v)\) in \((b,s,h)\).
The two observed points imply \(|u|\ll J, |w|\ll Z, |v|\ll V\):
divide their lattice-coordinate difference by its content to obtain
the primitive vector. This requires no shortest-vector assumption.

For \(w\ne0\), the invariants \(e_L=wb-us\), \(f_L=wh-vs\) are constant
along the line. Actual points satisfy \(s\mid hb^2+a\), hence
\(s\mid D_L=f_L e_L^2+a w^3\).
If \(D_L\ne0\), divisor-many values of \(s\) (hence points) occur,
uniformly since directions and invariants have polynomial height.
If \(D_L=0\), then \(e_L^2\mid a|w|^3\), \(e_L\ne0\).
Count *all* points on such lines before applying the covering theorem:
fix \(a,k,u,w,e_L\) (divisor-many signed \(e_L\) for given \(a,w\)).
Writing \(b=(us+e_L)/w\), \(c=s-b\), one has
\[
 P_2(s)=w^2Q =
 u(w-u)s^2+[e_L(w-2u)+aw^2]s-e_L^2>0 .
\]
This polynomial is not constant, since \(P_2(0)=-e_L^2<0\).
From \(hQ=ts+a\), \(t=1+a^2k\), it follows that
\(P_2(s)\mid w^2(ts+a)\).
Reducing the degree-two numerator after multiplying by \(w^4t^2\)
shows that
\(P_2(s)\mid w^4t^2 P_2(-a/t)\), a nonzero integer.
Indeed, for real \(s=-a/t\), the affine formulas for \(b,c\) give
\(b+c=s\), \(bc\le s^2/4\), so
\(P_2(-a/t)/w^2\le a^2/(4t^2)-a^2/t<0\).
Thus divisor-many positive values of \(P_2(s)\), and at most two \(s\)
per value; then \(b,c,h,m\) determined. The global cost of deleting
every such multi-point line, in this dyadic divisor range, is at most
\[
 O_\varepsilon(AK\,JZ\,T^\varepsilon)
 =O_\varepsilon(T^{9+2\Delta+\varepsilon}),\tag{2}
\]
which is strictly below \(T^{12}\) throughout the asserted range.
This bound does not count an unbounded line parameter \(v\), nor does
it require choosing a curve cover in advance.

For \(w=0\), if \(u=0\) then \(b,s\) are fixed and \(h\) is unique
modulo \(a^2s\), which exceeds its interval. Otherwise line
integrality gives
\(s\mid(h_{\rm anc}+dv j)(b_{\rm anc}+du j)^2+a\).
For each \(p\mid s_*\), \(p\nmid a\) and \(p\nmid d\).
If \(p\mid u,v\), division of the homogeneous carry vector by \(p\)
would give another integral lattice vector (because \(p\) is invertible
modulo \(d\)), contradicting primitive choice. When \(u\not\equiv0\bmod p\)
evaluate at the root of \(b_{\rm anc}+duj\bmod p\) to see the polynomial
is nonzero; otherwise \(v\bmod p\) and \(b_{\rm anc}\bmod p\) are units
and its linear coefficient is nonzero. Hence it is a nonzero cubic or
lower over every \(\mathbf F_p\). CRT gives at most
\(3^{\omega(s_*)}\) classes modulo \(s_*\), and the \(j\)-interval
has length \(O(J)\ll s_*\). The number of points is divisor-many
in this branch as well. Lines with at most one actual point need no
direction bound.

After (2), every covering line has \(O_\varepsilon(T^\varepsilon)\)
actual points. Thus in a cube of side \(L\) any geometrically integral
degree \(d_S\ge3\) auxiliary surface contributes
\[
 O_\varepsilon\!\left(
  T^\varepsilon L^{\max(1,2/\sqrt{d_S},\,1/2+1/\sqrt{d_S})+\varepsilon}
                \right)
 \ll_\varepsilon T^\varepsilon L^{2/\sqrt3+\varepsilon}.
 \tag{3}
\]
This includes noncylindrical cubics with reducible leading forms,
because the arithmetic line cleanup replaces the condition on the
section at infinity normally used to estimate the covering lines.
No unproved uniform affine cubic dimension-growth claim is invoked.

## 3. Two-stage covering and exact margins
Use the cell count, unbalanced/coplanar line branches and reduced
basis coordinate boxes as in the preceding two-stage subdivision proof.
The additional deletion (2), summed over logarithmically many
divisor ranges, has a strict margin independently of those branches.
Let \(\beta_*=2\Delta/9\); a balanced shell has at most
\(T^{12-2\Delta-3\beta+\varepsilon}\) cells with coordinate width
\(L_0=T^{4\Delta/3+\beta}\).
Set
\[
 u=\frac{271}{250}=1.084,\qquad v>\frac{229}{250}=2-u
 \quad\text{sufficiently close to }229/250.
\]
The choice \(u\) satisfies
\(u>2/(3-2/\sqrt3)\); exactly,
\(u>2/3\) and
\[
 (3u-2)^2-\frac43u^2>0,
\]
as can be checked after clearing the denominator \(3\cdot250^2\).
Take \(v<u<4/3\).
Subdivide every occupied balanced shell first into integer-coordinate
cubes of side \(L_1=T^{u\Delta}\); the total number is bounded by
\(T^{12+2\Delta-3u\Delta+\varepsilon}\).
This is the same shell cancellation as before, since
\((L_0/L_1)^3\) multiplies its cell count.
Apply the 3D determinant with (1) using \(w=u\).
On each bounded-degree auxiliary factor of degree at least three,
(3) gives total count
\[
 T^{12+(2-u(3-2/\sqrt3))\Delta+\varepsilon}.
\]
Geometrically reducible rational factors and planes give
\(O_\varepsilon(L_1T^\varepsilon)\) per subcube under the
two-dimensional plane determinant (1) with \(w=u\);
constant-\(s\) planes use the previous condition
\(54(5-4\eta)>440u\Delta\).
Their contributions have exponent at most
\(12+(2-2u)\Delta+\varepsilon\).

For quadratic factors, use the elementary quadratic grid lemma in the
preceding note to subdivide from \(L_1\) into
\(O((L_1/L_2)^2)\) grid cubes actually meeting the quadric,
\(L_2=T^{v\Delta}\). Apply the original quadric Hilbert-function
determinant with the additional factor (§1.3), using (1) with \(w=v\).
The constant nonzero restriction to \(S_0=0\) is handled by its prior
coefficient-height/resultant divisor argument, not by (1).
The \(O_\varepsilon(L_2 T^\varepsilon)\) count per occupied cube yields
\[
 T^{12+2\Delta-3u\Delta+\varepsilon}
 (L_1/L_2)^2L_2
 = T^{12+(2-u-v)\Delta+\varepsilon}.
\]

### Exact finite thresholds
At \(\eta=\eta_a=0\), \(v=229/250\) (limiting choice from above),
the strict determinant comparison (1) is
\(\Delta<(4V_0-3J_1)/(V_0+wS-2E)\).
Using the fixed determinant certificates (weight \(5/2\)), including the larger 3D cutoff:
\[
\begin{array}{c|r|r|r|r|c}
 {\rm branch}&S&J_1&V_0&E&\text{threshold}\\ \hline
 3D, D=1000&
 159017809350&6700013200&24122586829&19438825050&
 190975769290/394050605161\\
 \text{varying plane},D=10&
 486&33&92&54&33625/63853\\
 \text{quadric } \widetilde d=1,D_q=100&
 746410&27270&89225&109428&3438625/6926007\\
 \text{quadric } \widetilde d=2,D_q=100&
 811070&53720&193109&109428&3820475/4482457
\end{array}
\]
The decimal thresholds are respectively
\(0.4846478264\), \(0.5266001597\), \(0.4964801508\), \(0.8523171555\).
The constant-\(s\) plane margin \(54\cdot5/(440u)\) is also larger
than the first. All preexisting line/minor/CRT margins
remain strict there, e.g.
\(r_0^2 ZV=T^{3-2\Delta/3}\ll D=T^{4-\Delta}\),
\(s_*\gg T^{5-4\eta}\gg J=T^{1+\Delta}\),
and (2) costs \(T^{9+2\Delta}\).
Hence for fixed \(\Delta_0\) below the first threshold choose
\(v-229/250,\eta,\eta_a>0\) small enough that all determinant margins hold
uniformly on the dyadic interval \(\delta\le\Delta\le\Delta_0+o(1)\).
All terms have a common strict power saving; one may take positive \(c\)
smaller than the minimum of
\[
 \eta,\ \eta_a,\ 2\delta/9,\ 
 \bigl(u(3-2/\sqrt3)-2\bigr)\delta,\ (u+v-2)\delta,\
 (2u-2)\delta
\]
and any other fixed positive line-cutoff margins.
The \(O(\log^2 T)\) decompositions are absorbed by \(T^\varepsilon\).
The neighborhood statement follows from uniform strictness on the
compact \(\Delta\)-interval and continuity of the underlying size
inequalities, including the maximum/minimum in the cell-width formulas.

**Limitations.** Only actual Carmichael tuples in a restricted parameter
sector have been counted here. The prime/rough-\(a\) sector remains
uncontrolled at this frontier. No conclusion about the full discriminant
collision energy, a new global power exponent, or a \(1/3\) endpoint
follows from this restricted theorem.
