# Two-coordinate small-box spacing for an inverse-linear modular trace

January 2, 2027. Independently checked elementary lemma to use in the joint partial-c Kloosterman transform J1/J2, not a complete high-frequency bound.

## 1. Small-box lemma, arbitrary composite modulus

Let P>=2, alpha be a unit modulo P, beta arbitrary. In intervals I,J of lengths U,V>=1, count integer pairs v,y satisfying v unit modulo P and
y ≡ alpha/v + beta v (mod P).
Assume U,V<P, and fixed sufficiently small constants in U^4 V^2 < c P and U^6 < c P. Then the count is O_epsilon(P^epsilon) (assuming all numbers polynomially bounded in P, or reduce interval centers modulo P first). The constants in these strict inequalities can be chosen absolute.

Translate v=v0+x, y=y0+z, with x,z integers in intervals of size O(U),O(V). The congruence is
(v0+x)(y0+z)-beta(v0+x)^2-alpha ≡0 (P).
It is a nontrivial relation modulo P on the five columns [1,x,z,x²,xz], with coefficient of xz equal to 1. Every five-row determinant is thus divisible by P, whereas its absolute value is O(U^4 V²)<P by the column bounds. Rank <=4 over Q, so a nonzero integer relation
c x z+d x²+e x+f z+g=0
holds on every point, with coefficients polynomially bounded in P (choose a nonzero maximal-rank minor/cofactors).

If c≠0, exact factorization gives
(c x+f)(c² z+c d x+c e-d f) = -c² g+c e f-d f².
For nonzero right side, divisor-many x, and then unique z. If zero, points lie on a vertical line or an affine line. A fixed x has at most one y in the interval by v being unit and V<P.
If c=f=0, there are at most two x by a nonzero polynomial. If c=0,f≠0, z is a rational quadratic polynomial in x. Thus the only further cases needed are a rational line or quadratic graph, including the degenerate line above.

For a line with at least two distinct x or a quadratic graph with at least three distinct x, use those integer points to write y=(A v²+B v+C)/F, where F is a positive integer O(U³), with A=0 and F=O(U) for a line. This follows directly from the Vandermonde determinant at the chosen x values, and translation back to v does not change the denominator. (Fewer than the requisite number of points are harmless.) Substituting, every point satisfies
A v³+(B-F beta)v²+C v-F alpha ≡0 (P).
The common content of this polynomial with P divides F since alpha is a P-unit. Divide it out, leaving modulus P'≥P/F and a polynomial primitive modulo every prime divisor of P'. It has degree at most three (at most two for a line).

For completeness, if a degree <=k integer polynomial is primitive at p and vanishes modulo p^e, its roots occupy at most k residue classes modulo p^ceil(e/k). Otherwise choose k+1 roots in distinct such classes. Lagrange interpolation over Q_p expresses each coefficient as a sum of terms whose numerators are divisible by p^e and denominators are products of k differences, each of valuation <=ceil(e/k)-1<e/k. All coefficients would be divisible by p, contradiction. CRT therefore covers all roots by O_epsilon(P^epsilon) classes modulo an integer >=(P')^(1/k). On the quadratic graph, F≪U³, and U^6<cP ensures U<(P/F)^(1/3) by the chosen absolute constant. A line needs only U³<cP. Each class contributes O(1) v in I, and then y is unique. This proves the lemma.

Intervals with x or z near arbitrary modular centers need no extra assumptions. The proof makes no primality assumption on P beyond alpha being a unit.

## 2. Exact cross-b one- and two-coordinate trace form

Use normalized K_b(A,B) from J1. For fixed n, shared lambda0 mod L and fixed stationary roots x_b,x_b' in J2, write lambda=lambda0+Lj. The L² root phases differ by a LINEAR j twist. For smooth weights of length Jlen, uniformly in that real twist, the cross product of the two normalized b Kloosterman factors summed over j is O(1+Jlen/[b,b']). Expand both in the second parameter; their combined frequencies form the 1/[b,b'] grid, and each residue receives at most gcd(b,b') pairs of unit variables. Normalized mass per residue <=1/lcm. Fourier decay of the smooth j weight proves the assertion. No Weil bound needed. This includes arbitrary real modulation and both signs.

For the two-coordinate form, take coprime b,b', both units modulo L, and reparametrize lambda=n a0+L j with one fixed a0 modulo L shared by both roots. The first factor is
K_b(n sigma Lbar, (n a0+L j) L²bar)
= b^-1 sum_{u mod b}^* e_b(n[sigma Lbar ubar+a0 L²bar u]+j Lbar u).
Multiply by its conjugate at b'. Writing P=bb', the common j-frequency variable v is CRT defined by v ≡ b' Lbar u mod b and v ≡ -b Lbar' u' mod b'. Thus v is a unit modulo P. The n-frequency is exactly (alpha vbar+beta v)/P, with CRT coefficients
alpha≡sigma b'^2 Lbar² (b), alpha≡sigma b² Lbar² (b'), beta≡a0 Lbar (P).
In particular alpha is a P-unit, so §1 applies. Fixed L² root phases contribute linear n,j twists and do not change this inverse-linear curve. For independent smooth n,j lengths Nlen,Jlen, the absolute cross-correlation is bounded by
(Nlen Jlen/P) times the weighted modular-curve count in windows of lengths O(1+P/Jlen), O(1+P/Nlen), with arbitrary centers, and rapid Fourier tails. For a smooth real parallelogram j-centered at -n a0/L, the n-window has an additional O(P/Jlen) enlargement because 0<=a0<L can be chosen. The H dual of t may be kept as a further smooth variable with fixed root phase, introducing a fixed n-center shift; only after respecting its shared progression can this be used on actual joint weights.

At cap P~Z30, Nlen~Z25, Jlen~Z24, the resulting x,y widths are <=Z^(6+o(1)). Divide x into intervals U=Z^(9/2-eta), with eta>0 fixed arbitrarily small. Then U^4 V² <P by a power and U^6<P. The number of subintervals is <=Z^(3/2+eta+o(1)), giving cross-correlation O(X^epsilon Z^(41/2+eta)), as compared with O(Z25) by summing the one-coordinate bound in n and O(Z34) by complete square-root triangle. This is a local cross-trace saving, not yet a global signed estimate. The n,h,lambda weights and the dependence of b-root choices must be jointly respected; the missing outer Cauchy/normalization must not be inferred from this local estimate.

Independent audit requested for §1 interpolation/content and determinant exponents, and §2 CRT inverse coefficient and conditional scope.


## 3. All-gcd local trace extension

For b,b' not necessarily coprime, let g=(b,b'), P=[b,b']=bb'/g, P0=bb'/g². When P0>1, combined j and n frequency numerators v,w modulo P satisfy the same inverse-linear curve modulo P0, with v a unit there. Indeed reduce the two combined numerators modulo b/g and b'/g (these are coprime), and the opposite term vanishes; the CRT alpha coefficients are respectively sigma(b'/g)^2 Lbar² and sigma(b/g)^2 Lbar², both units at the respective modulus, and beta=a0 Lbar. This reduction is valid even if g shares primes with b/g or b'/g. The number of unit-variable pairs mapping to any given v modulo P is at most g, so every (v,w) has normalized coefficient mass <=g/(bb')=1/P. Apply §1 modulo P0 to the v,w windows whenever their lengths are <P0; reducing their centers modulo P0 causes no multiplicity beyond a bounded endpoint factor. There is no use of a false inverse modulo a nonunit overlap.

At cap put g~Z^gamma. For 0<=gamma<=6 the windows have lengths <=Z^(6-gamma+o(1)), P0~Z^(30-2gamma), and P~Z^(30-gamma). Partition the v-window to lengths <=Z^(9/2-eta), where eta>0 is arbitrarily small, retaining shorter original windows as appropriate. The inequalities of §1 hold with a fixed power margin (if gamma>3/2, the original window already has U^6<P0; use an arbitrarily small margin near equality). Thus the count is <=X^epsilon Z^(max(0,3/2-gamma)+eta), giving two-coordinate cross-correlation <=X^epsilon Z^(max(41/2,19+gamma)+eta). The number of ordered b,b' in a dyadic gcd range is O(B²/g). Their aggregate cross-local bound is <=X^epsilon Z^(101/2+eta). For gamma>=6, use the earlier one-coordinate bound summed over n: each dyad costs <=(B²/g) Nlen (1+Jlen/P) <=X^epsilon Z^49. This extension concerns only the stated smooth cross-local trace with fixed compatible a0, roots and shifts; it does not supply the required full signed normalization.

Independent internal audit passed Sections 1–3, including composite modulus root spacing and the corrected CRT coefficients. The actual outer normalization is not controlled: even perfect off-label cancellation does not close the diagonal norm budget under the examined Cauchy orders. No global gain is claimed.
