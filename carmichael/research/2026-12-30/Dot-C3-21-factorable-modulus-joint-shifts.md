# Dot-C3-21 — Joint shift estimates for a restricted family of factorable moduli

2026-12-30. Proof candidate for a restricted family, checked internally by an independent arithmetic/geometry reviewer and the coordinating agent, including the specialization argument, the uniform exceptional-set references, and CRT masking. This is not a global improvement of \(58/169\); prime or rough moduli outside the indicated family are not controlled.

## 1. Complete mixed-shift correlation modulo a prime

Let \(p\) be odd, \(f_k(a)=-a/(1+ka^2)\), and \(\nu\ne0\bmod p\). Define
\[
T(u,v;n,m)=\sum_{a,k\bmod p}^{*}
 e_p(\nu[f_{k+v}(a+u)-f_k(a)]+na+mk),
\]
omitting terms with either denominator zero. For each fixed \(v\ne0,\nu,n,m\), the estimate is \(O(p)\) outside \(O(1)\) exceptional \(u\bmod p\), and \(O(p^{3/2})\) on that exceptional set. All constants are uniform.

Discard \(a=0,-u\) and the roots of \(\delta=v+(a+u)^{-2}-a^{-2}=0\). There are \(O(1)\) such rows for each \(u\), costing \(O(p)\). On the remaining open let
\[
z=\frac{k+a^{-2}}{k+v+(a+u)^{-2}},
\quad P=\frac{\nu}{a\delta},\quad Q=\frac{\nu}{(a+u)\delta}.
\]
The phase becomes
\[
P/z+Qz+m\delta z/(1-z)-P-Q-ma^{-2}+na,\qquad z\ne0,1.
\tag{1}
\]
If \(m=0\), the row sum is a twist of the unnormalized rank-two Kloosterman sum with argument \(PQ=\nu^2/[a(a+u)\delta^2]\), minus the omitted \(z=1\) summand. This rational argument is nonconstant (it tends to zero at infinity for \(v\ne0\)). The nonconstant rational pullback of the Kloosterman sheaf remains geometrically irreducible: its connected geometric monodromy is \(\mathrm{SL}_2\), and a separable finite pullback gives a finite-index subgroup. For bounded-degree rational maps in sufficiently large characteristic this applies directly, and the finitely many small characteristics are absorbed in the constants. See Fouvry–Kowalski–Michel, [Algebraic Twists of Modular Forms and Hecke Orbits](https://www.epfl.ch/labs/tan/wp-content/uploads/2018/10/Algebraic-Twists-of-Modular-Forms-and-Hecke-Orbits.pdf), proof of Proposition 10.3. Twisting by the outer rank-one character preserves irreducibility. The outer sum has size \(O(p)\) by the bounded-conductor trace estimate.

Now \(m\ne0\). Over the open parameter space \(\mathcal U=\{(u,a):a(a+u)\delta\ne0\}\), the \(z\)-phase (1) has three fixed simple poles \(0,1,\infty\), all with nonzero principal coefficients. On the relative smooth proper curve \(\mathbb P^1\) minus these three disjoint sections the rank-one Artin–Schreier sheaf has Swan conductor one at each section, uniformly. Consequently the compactly supported direct image in \(z\) is concentrated in degree one and has rank four by Grothendieck–Ogg–Shafarevich, and is lisse over \(\mathcal U\) by Laumon, [Semi-continuité du conducteur de Swan](https://www.numdam.org/article/AST_1981__82-83__173_0.pdf), Corollary 2.1.2.

At \(u=0\) put \(x=a^{-1}, w=(k+x^2)/v\); (1) equals
\[
\nu x/[v w(w+1)]+n/x+mvw-mx^2.
\]
The inner sum is the Fourier transform of the finite degree-two pushforward of the sheaf for \(e_p(mvw)\) under \(w\mapsto1/[w(w+1)]\), from \(\mathbb A^1\setminus\{0,-1\}\) to \(\mathbb G_m\). On the unramified locus the pushforward is geometrically irreducible by the index-two induction criterion: the deck transformation \(w\mapsto-w-1\) produces a distinct rank-one sheaf since \(2mv\ne0\). At the branch value \(-4\) the finite pushforward stalk equals the inertia invariants; at zero, the above point \(w=\infty\) is tamely ramified of degree two and the original sheaf has nontrivial wild inertia, so the induced inertia invariants vanish. Thus extension to the line is the middle extension, with zero stalk at zero. The geometrically irreducible rank-two sheaf is not an additive rank-one sheaf; its Fourier transform remains geometrically irreducible (Fouvry–Kowalski–Michel, Lemma 8.1(3)), with rank four by the same three-simple-pole cohomology calculation. Inversion, scaling and rank-one twisting preserve irreducibility on the nonempty open. Hence the \(u=0\) fiber of the rank-four direct-image sheaf is geometrically irreducible.

For the specialization argument, take the strict henselization \(S\) of the \(u\)-line at zero over the algebraic closure. The base change \(\mathcal U_S\) is a normal integral open of \(\mathbb A^1_S\), with a section \(a=a_0\ne0\), since the excluded factors are units on that section at the closed point. Every connected finite étale cover of \(\mathcal U_S\) is integral and remains connected over its dense generic fiber, so the arithmetic generic fundamental group maps onto the fundamental group of \(\mathcal U_S\). The section splits the arithmetic–geometric exact sequence over the generic field; its base-Galois subgroup maps trivially to the fundamental group of \(\mathcal U_S\) because the section extends over the strictly henselian base. Therefore the geometric generic fundamental group maps onto the total one. Any subspace invariant under generic geometric monodromy would also be invariant under the special fiber. The irreducibility at zero proves generic geometric irreducibility. In particular the degree-two outer compactly supported cohomology vanishes generically, including the \(na\) twist.

Uniformity of the exceptional set follows from Sawin–Forey–Fresán–Kowalski, [Quantitative Sheaf Theory](https://javier.fresan.perso.math.cnrs.fr/conductors.pdf). Represent the two-dimensional phase, including all excluded loci, by a rational function on a principal open in affine three-space (multiply numerator and denominator by removed factors as necessary). Its degrees are absolutely bounded. Corollary 7.7 bounds the complexity of the extension-by-zero Artin–Schreier sheaf; the coordinate projection to the \(u\)-line has bounded complexity, and Theorem 1.1 and (6.6) in Theorem 6.8 bound the complexity of the compact-support direct image. Theorem 6.23 bounds the degree of the complement of the smooth/lisse locus; here the base is the smooth affine line. Thus the generically vanishing third cohomology of the two-dimensional direct image vanishes outside \(O(1)\) points. Proposition 7.1 bounds the Betti numbers uniformly. Deligne's weight bound then gives the claimed \(O(p)\) sum on the nonexceptional fibers. At exceptional \(u\), individual good rows have a bounded-pole Weil estimate \(O(\sqrt p)\), and the discarded rows cost \(O(p)\). This gives \(O(p^{3/2})\). The exceptional set is permitted to depend on all of \((v,\nu,n,m)\), a dependence addressed by averaging below.

For \(v=0,\ u\ne0\), do not complete in \(k\). At each \(k\ne0\bmod p\), the two translated simple geometric pole sets in the \(a\)-variable differ (their sums differ by \(2u\)). An unmatched simple pole supplies a one-dimensional Weil bound for every linear completion frequency; exceptional \(k=0\bmod p\) rows use the trivial bound.

## 2. Incomplete joint van der Corput

Take \(h=qr\), \(r\) prime, \((q,r)=1\), \(q\le K\le r\asymp A\), with \(h\asymp H\). Suppose \(r\nmid\nu\). With arbitrary real linear twists consider
\[
S_h=\sum_{a\asymp A,\ k\sim K}^{*}
e_h(\nu f_k(a))e(\theta a+\phi k).
\]
The same argument works for a positive \(k\)-interval of length \(O(K)\). By CRT the summand has a \(q\)-periodic factor and an \(r\)-periodic factor, each set to zero at nonunit denominators. Thus the \(q\)-mask need not be invertible. Shift by multiples of \(q\) in both variables, averaging over \(U\asymp A/q,\ V\asymp K/q\) shifts, with constant fractions chosen so that their differences inject modulo \(r\). The common \(q\)-periodic factor is factored out before applying Cauchy–Schwarz; the expanded support has \(O(AK)\) pairs and the factor has modulus at most one. Arbitrary linear twists become constant factors of modulus one in correlations. This avoids imposing an extra signed \(q\)-weight on complete sums modulo \(r\).

For a nonzero \(k\)-shift difference, completing the shifted interval intersections has geometric Fourier weights bounded by fixed majorants independently of both shifts (normalized weights bounded by a constant times \(\min(A/r,1/|n|_r)\) and \(\min(K/r,1/|m|_r)\) off the zero frequencies). Their total absolute weight is logarithmic. For every fixed pair of completion frequencies, the exceptional \(a\)-shift differences from Section 1 affect at most \(O(1)\) among \(O(U)\) possibilities; each difference is counted at most \(O(U)\) times in the double shift average. The completed bound averaged over these shifts is therefore \(O(r+r^{3/2}/U)\), with logarithmic losses. The \(v=0,u\ne0\) pairs cost \(O((K\sqrt r+A)\log r)\) before their relative frequency \(O(1/V)\); the joint diagonal costs \(O(AK/(UV))\). Hence
\[
|S_h|^2\ll AK\left(\frac{AK}{UV}+r+\frac{r^{3/2}}{U}+
\frac{K\sqrt r+A}{V}\right)\log^2(2h),
\]
in particular
\[
|S_h|\ll \sqrt{AK(A+q^2)}\,\log(2h).
\tag{2}
\]

## 3. Consequence for the restricted square sieve

Use the discriminant \(G\) from C3-14 and a product \(L\) of two distinct probes coprime to \(h\). The \(L\)-periodic Fourier expansion is now over \((a,k,s)\). For any fixed \(s\)-frequency \(w\), the quadratic row estimates of C3-14 give the squared norm summed over \((a,k)\) bounded by \(O(L^3)\). Parseval over the two coordinates consequently bounds the sum of absolute normalized Fourier coefficients over \((i,j)\) by \(O(\sqrt L)\), uniformly in \(w\).

If \(b_{i,j}(\nu)\) are the resulting Fourier coefficients of the \(s\)-interval congruence weights, the same nearest-frequency calculation as in C3-14, with this extra \(\sqrt L\), gives for every \(g\mid h\)
\[
\sum_{i,j}\sum_{\substack{\nu\ne0\bmod h\\g\mid\nu}}
|b_{i,j}(\nu)|\ll L^{3/2}\log(2hL)/g.
\]
Use (2) for \(r\nmid\nu\), and the trivial \(AK\) bound on the grid \(r\mid\nu\), whose coefficient cost includes \(1/r\). The \(\nu=0\) term is treated for each \(k\) using C3-14's row means and unit-density estimates. Add over the restricted \(h\), whose number is at most \(O(H)\). For the diagonal, the raw candidate count is \(O_\varepsilon(X^\varepsilon MC)\) by C3-17. The square sieve with probe primes of size \(P\) now gives for the factorable-modulus sector
\[
N_{\rm fact}\ll_\varepsilon X^\varepsilon
\left[ MC/P+HP^3\sqrt{AK(A+(H/A)^2)}+KC+AKP^2\right].
\tag{3}
\]
The lower-order zero-mode \(MC/P^2\) is absorbed in \(MC/P\).

At the original \(58/169\) extremal scale \((A,K,H,M,C)=(T^{18},T^{15},T^{26},T^{33},T^{27})\), choose \(P=T^{17/8}\). The first two terms have exponent \(463/8=57.875\), strictly less than \(58\), while the last two terms are smaller. Thus (3) achieves a strict *restricted-sector* gain there. At the \(T^{35}\) hard box, the analogous optimization gives \(T^{95/8}\), still above \(T^{35/3}\).

The hypothesis on \(h\) is substantial; prime moduli and many rough composite moduli fail it. They cannot be discarded as a power-small exceptional set. No global exponent, uniform signed mean of C3-17/C3-18, or endpoint bound is claimed.
