# C3-75 — Real-analytic determinant gain for the factorable-a sector

This note is an independently audited extension of [C3-72](Dot-C3-72-factorable-a-full-mixed-determinant.md) and [C3-73](Dot-C3-73-quadratic-Taylor-recenter.md), using the same cell/line deletion, e0-adic mixed-column gain, d'-adic determinant, and Salberger curve cover. It improves the **restricted divisor cutoff** from 0.4746 to 0.5180499, not the global C3 counting exponent. Prime/rough a is not treated.

## Theorem

At the critical box X=T^35, (A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3), take any fixed 0<delta<=Delta0<38445032145310850/74211050199481351=0.5180499675179039... . The number of actual tuples with a divisor e|a in [T^delta,T^Delta0] is O_{delta,Delta0,eps}(T^{12-c+eps}) for some c>0. This includes Delta0=259/500=0.518. Strict saving persists in a sufficiently small open neighborhood of the critical exponent box. The cutoff can be slightly optimized further by increasing the fixed determinant degree; no such optimization or global effect is asserted here.

The preliminary trims, variable definitions, and cell/line arguments are as in the preceding note. All the old inequalities hold through Delta<0.519: the vertical-only minimum d/V~T^{2-2Delta} is larger than r0; the minor gap is (4-Delta)-(3-2Delta/3)=1-Delta/3>0; the lower bound for r0 T^{-2Delta/9} relative to 1/J has exponent 1-5Delta/9>0; global degenerate-line count T^{9+2Delta}<T^12; and the squarefree support CRT and all unbalanced counts retain strict margins. Keep d'=d/g>=T^{4-Delta-eta}, e0>=T^{Delta-3eta_a}, and Y=g eb^2 k, K_Y=T^{3+eta+6eta_a}.

## 1. Anisotropic fractional subdivision

In a balanced shell lambda1~r0 T^-beta, 0<=beta<=2Delta/9, take a fixed-dimensional reduced integer lattice basis with each vector's physical normalized length O(lambda_i), i=1,2,3. The occupied cell lattice coordinates have widths O(R_i), R_i=lambda_i^{-1}. Let u=271/250 and

    zeta=(4/3-u) Delta+beta, delta_real=T^-zeta, L1=T^{u Delta}.

Partition each coordinate interval into O(T^zeta) intervals of length O(R_i delta_real). If the target interval width is less than one, use singleton occupied integer coordinates instead. Thus the number of subboxes in a shell is at most T^{12-2Delta-3beta+eps}*O(T^{3zeta})=T^{12+(2-3u)Delta+eps}, and every subbox has coordinate widths <=O(L1). Translate by an occupied integer anchor. The physical normalized changes b/B,s/C,h/H within it are O(delta_real) because lambda_i R_i=1. A singleton coordinate has zero variation.

## 2. Direct real-analytic determinant bound (no integer Taylor shift needed for the first determinant)

If any coordinate is a singleton, its translated pure degree-one monomial vanishes on every point, and the first auxiliary relation is a plane. Otherwise put ell_i=L_i z_i, |z_i|<=1, L_i~R_i delta_real, enlarging constants if necessary. The physical variables are affine functions of z: their normalized linear coefficient sizes are O(delta_real). At the anchor s~C>0. The real rational function Y on the graph, extended holomorphically to complex z, is

    Y(z)=g eb^2 [h(a+b-b^2/s)-1-a/s]/a^2.

For |z_i|<=c/delta_real with a sufficiently small fixed c>0, s/C stays bounded away from zero and all normalized b,s,h are bounded. Hence |Y(z)|<<K_Y on that polydisc. For every fixed j, Cauchy's coefficient estimate bounds the coefficient of z^gamma in Y(z)^j by O_D(K_Y^j (C0 delta_real)^|gamma|), with C0 absolute; j=0 is included.

Use the same original **integer** evaluation matrix of weighted monomials ell^alpha Y^j as in the dual-modulus proof, and their integer determinant. Its column analytic expansion in z has coefficient bounds

    O_D(L1^|alpha| K_Y^j (C0 delta_real)^{|gamma|-|alpha|})

at monomial z^gamma (only gamma>=alpha componentwise). Expand the determinant absolutely convergently by multilinearity. Any repeated monomial evaluation column vanishes; thus each surviving term has sum_i |gamma_i| >= B0, where B0 is the sum of the N smallest degrees of three-variable monomials. Every monomial evaluation entry is at most one in modulus. The determinant absolute value is therefore

    O_D(L1^S K_Y^{J1} delta_real^{B0-S}).

For rigor of the infinite sum, factor (C0 delta_real)^{B0-S} from the terms; the remaining sum over all degree vectors is bounded by a fixed product of geometric series times a constant depending on N,B0 (take C0 delta_real<1/2). All determinant degrees and N are fixed before T tends to infinity. This is an upper bound on the same integer determinant, not a determinant after changing its columns by real-valued shifts. Its d'^V0 and e0^{2E} divisibilities from the preceding note are unchanged. Here B0-S=V0+2J1; in particular the gain is usually stronger than rounding a quadratic Taylor expansion of Y.

The strict sufficient condition for the first auxiliary relation is consequently

    (4-Delta-eta)V0 + 2(Delta-3eta_a)E
       > u Delta S +(3+eta+6eta_a)J1 -(4/3-u)Delta(V0+2J1).

The additional beta in zeta only helps. Clearing denominators gives a nonzero polynomial as before, by the original rational-function independence. The high-degree factors are covered by the same Salberger theorem and actual-line deletion, at exponent 12+[2-(3-2/sqrt(3))u]Delta<12.

## 3. Second fractional subdivision and integer quadratic Taylor shift (for plane/quadric only)

For degree at most two factors let v=917/1000, L2=T^{v Delta}, subdivide each of the anisotropic first-coordinate intervals further into O(T^{(u-v)Delta}) pieces. The uniform quadratic grid lemma applies after independent affine rescaling of each nonempty interval to unit size. At most O(T^{2(u-v)Delta}) subboxes can meet the quadric/plane. Singleton coordinates are allowed (one may work with a nonzero formal interval and then keep only its occupied slice). In each occupied second box choose an integer anchor anew. The physical normalized changes are O(delta2), delta2=T^{-((4/3-v)Delta+beta)}, and coordinate widths <=O(L2); empty boxes and singleton axes cause no change in the count.

For simplicity, use the independently audited integer Taylor shift on these low-degree factors, rather than another analytic-monomial expansion. Taylor-expand the original physical Y through degree two about the occupied anchor as a real polynomial in the integer lattice coordinates. The derivatives of Y with respect to normalized physical variables up to order three are O(K_Y) uniformly (s~C). The remainder is O(K_Y delta2^3). Round each polynomial coefficient to the nearest integer; since coordinates are bounded by O(L2), the rounding error is O(1+L2^2). Set Ynew=Y-P2(ell) with the resulting integral polynomial P2. Then Ynew is integer and

    |Ynew|<<T^{3+eta+6eta_a-(4-3v)Delta},

because 2v Delta <3-(4-3v)Delta over this range ((4-v)Delta<3). Its exact graph relation is e0^2 s'Ynew=R0-e0^2 s'P2. The numerator is integral, degree at most three with all cubic coefficients divisible by d', and its restriction to s'=0 is unchanged. Therefore the d'-adic determinant and rational-function independence on varying-s planes and quadrics of degree at most two remain valid. The pure e0-adic determinant gains on planes and quadrics are unchanged, since the physical congruence F=hb^2-h(a+b)s+s+a remains divisible by e0^2. On a plane restriction use the same saturated integer plane basis with coordinate widths O(L2), as in the earlier proof; the bound on Ynew already holds on all actual points of the ambient second box. A constant-s plane uses its prior s_* determinant unchanged.

The planar and quadric determinant inequalities are now

    (4-Delta-eta)V0+2(Delta-3eta_a)E
      > v Delta S+(3+eta+6eta_a-(4-3v)Delta)J1.

Each gives O(L2^{1+eps}) actual points per occupied second box (bounded-degree curves); the combined exponent is 12+(2-u-v)Delta<12 since u+v=2001/1000.

## 4. Exact finite certificate

For the first determinant take D=10000, weight w=243/100. The exact integer statistics, with the same pure/mixed bases as the prior note, are

| N | S | J1 | B0 | V0 | E_pure | E_mixed | E |
|---:|---:|---:|---:|---:|---:|---:|---:|
|235349457180|1593588154984270|70591231597393|1979939202603655|245168584424599|138916659721389|57116813227688|196033472949077|

The exact finite sums are reproducible without huge monomial matrices. With n_j=floor(D-wj), j>=1 and n_j>=0, use

    N=binom(D+3,3)+sum_j binom(n_j+2,2),
    S=3binom(D+3,4)+sum_j 2binom(n_j+2,3),
    J1=sum_j j binom(n_j+2,2).

Set t minimal with binom(t+3,3)>=N, here t=11218. Then B0=3binom(t+2,4)+t(N-binom(t+2,3)), V0=B0-S-2J1. Use E_pure=sum_{r>=1,3r<=D}binom(D-3r+3,3) and E_mixed=sum_{j>=1,r>=1,3r<=n_j}binom(n_j-3r+2,2). All of these are exact finite integer sums; the second inner sum can be evaluated by sums of r,r^2.

At eta=eta_a=0, the first determinant threshold is (4V0-3J1)/(V0+uS-2E-(4/3-u)(V0+2J1)) = 38445032145310850/74211050199481351. At Delta=259/500 its margin is 1854070989755091/25000>0. The unchanged finite lower-dimensional constants with Taylor gain are:

| Factor | S | J1 | V0 | E | Margin at Delta=259/500 |
|---|---:|---:|---:|---:|---:|
|varying-s plane, D=10|486|33|92|54|6778549/100000|
|quad restriction degree1,D=100|746410|27270|89225|109428|133320717/25000|
|quad restriction degree2,D=100|811070|53720|193109|109428|13705285131/50000|

The constant-s plane margin 270-440 v Delta=762467/12500 is positive. Their threshold values are respectively 53800/77689=0.6925047..., 13754500/26038337=0.52824034..., 61127600/65090791=0.9391128..., and 270/(440v)>0.66, all strictly above the first determinant threshold. Thus for fixed Delta0 below it, choose eta,eta_a>0 sufficiently small uniformly on the compact interval [delta,Delta0+o(1)]. The old line/cell/CRT/degenerate cutoffs and Salberger curve cover are strictly valid there. As in the preceding note all shell and dyadic logarithms are absorbed by eps and one chooses c smaller than the minimum of the preliminary deletion and geometric savings. Uniform positive margins give the neighborhood assertion.

Review: the fractional subdivision and integer Taylor shift were independently audited (Iteration, Final-Lean, root). The analytic monomial expansion bound was independently audited by English/Paper, Final-Lean and root, including convergence, singleton/anchor, and the unchanged original integer determinants. Rational/finite monomial statistics are exact, not a numerical heuristic; none of the analytic geometry is claimed proved by Lean. The e0 factors, line deletions and Salberger applicability are proved/audited in the preceding integrated note. No external human peer review is implied.
