# C3-121: Recentered graph prisms beat the critical \(T^{12}\) budget

**Status:** unconditional upper-bound proof candidate, 31 December 2026; independently cross-audited by multiple AI reviewers. This note provides a strict count for the entire unique critical box of the prior \(12/35\) candidate, not merely a prescribed-witness sector. Global transfer is in C3-122. External human peer review and a full formal proof are still pending.

## 1. Statement and shear

Let \(X=T^{35}\). Count actual primitive positive solutions to the complete equation
\[
 kabc=m(ab+bc+ca)+a+b+c,\qquad
 (a,b,c,m)\asymp(T^4,T^5,T^5,T^7)
\]
with the usual order and pairwise coprimality. Put \(s=b+c,\ h=ak-m,\ t=1+a^2k,\ Q=(a+b)s-b^2,\ U=(a+b)h-t\). In this box \(h\asymp T^6,k\asymp T^3\); the exact equations are \(hQ=ts+a\), \(UQ=R(b;k)=a^2b^2k+b^2+ab+a^2\).

**Theorem.** In the central box,
\[
 N_{\rm actual}\ll_\varepsilon T^{335/28+\sigma+\varepsilon},
 \qquad 0<\sigma\le1/200\ \text{fixed}.
 \tag{1}
\]
The same argument gives \(N_{\rm actual}\ll_\varepsilon T^{11.975+\varepsilon}\) uniformly when each of the four physical logarithmic exponents of \(a,b,c,m\) lies within \(10^{-4}\) of \(4,5,5,7\), respectively. This is a strict generic local saving; there is no assumption on divisors of \(s\) or the norm.

Fix \(a,b\) (at most \(O(T^9)\) choices). Write \(A=a+b,B=b^2\); subdivide the \(s\)-range into intervals of width \(T^{15/4}\), at most \(O(T^{5/4})\) per base. In each occupied interval take an integer center \(s_c\), so \(Q_c=A s_c-B\asymp T^{10}\). This holds for any center in an occupied interval since \(Q\asymp T^{10}\) and the change is \(O(T^{35/4})\). Set \(x=s-s_c\). The exact relation gives
\[
 h=g(s)k+j(s),\quad g(s)=a^2s/(As-B),\quad
 g'(s)=-a^2B/(As-B)^2=O(T^{-2}),\quad j(s)=(s+a)/(As-B)=O(1).
\]
Take \(\ell\) the nearest integer to \(g(s_c)\) and set \(w=h-\ell k,\ y=k\). Hence
\[
 |x|\ll T^{15/4},\quad |w|\ll T^{19/4},\quad |y|\ll T^3.
\]
There are \(O(T^{41/4})\) base intervals. The equation is now the primitive quadric
\[
 \mathcal F=(Q_c+Ax)w+[(Q_c+Ax)\ell-a^2(s_c+x)]y-s_c-x-a=0. \tag{2}
\]
It is primitive (the original polynomial contains \(-s\) and the shifts/shear are unimodular; also \((A,a^2)=1\)), exactly bidegree \((1,1)\) in groups \(x,(w,y)\). It is irreducible: the rational graph \(w=J(x,y)/(Q_c+Ax)\) has coprime numerator and denominator, since at \(x_*=-Q_c/A\) its numerator's \(y\) coefficient is nonzero, of magnitude \(a^2B/A\). Each projected \((x,y)\) uniquely fixes the actual tuple. The scaled Mahler measure has lower bound \(\gg T^{59/4}\), from the \(Q_c w\) coefficient scaled by \(T^{19/4}\), using the fixed-degree coefficient–Mahler comparison.

## 2. Prism determinant with height excess

We apply the complementary-minor and refinement mechanism reviewed in [C3-115](C3-115-opposite-coordinate-prime-prisms.md), now with \(\theta=4/5\), weights \((w_x,w_w,w_y)=(15/4,19/4,3)\), and scaled Mahler height exponent \(H_F=59/4\). For clarity the changed monomial arithmetic and the rank/refinement arguments are given here.

For integer \(D\), let \(d_1=\lfloor\theta D\rfloor\). Use monomials \(x^i w^j y^k,\ 0\le i\le d_1,\ j+k\le D\), total \(M=(d_1+1)(D+1)(D+2)/2\). Multiplication by \(\mathcal F\) from the smaller prism \(i\le d_1-1,\ j+k\le D-1\) gives the integral relation matrix \(B_{\rm rel}\) of rank \(K=d_1 D(D+1)/2\). Its full row rank persists modulo every prime because the primitive polynomial is nonzero and multiplication in a polynomial domain injective. Thus the maximal relation minors have gcd one. The quotient rank is
\[
 n=M-K=(D+1)(d_1+(D+2)/2)=(13/10)D^2+O(D).
\]
For \(n\) independent evaluation rows \(E\), \(EB_{\rm rel}^{\top}=0\); complementary maximal minors are \(\det E_I=\pm\lambda\det(B_{\rm rel})_{I^c}\). Since the relation minors generate the unit ideal, \(\lambda\) is a nonzero integer and every common divisor of the evaluation minors divides it.

Scale the evaluation columns by inverse box monomial weights and relation columns by their weights; Cauchy–Binet on the complementary minors bounds \(|\lambda|\) by the quotient of monomial weight products divided by the Gram volume of multiplication by the scaled polynomial, up to \(\exp O(n\log D+D^3)\) for fixed box constants. This volume is at least \(\operatorname{Mahler}(\mathcal F_{\rm scaled})^K\): use lexicographic Gram–Schmidt of multiplier monomials, normalize each residual multiplier to a monic Laurent polynomial, and apply torus Parseval and iterated Jensen to bound its Mahler measure below by one. The differences of total monomial exponents of the two prisms are \((\theta^2+\theta)D^3/2+O(D^2)\) for \(x\) and \((\theta/2+1/6)D^3+O(D^2)\) for each of \(w,y\); \(K=(\theta/2)D^3+O(D^2)\). It follows that
\[
 \log|\lambda|\le \left[\frac{\theta^2+\theta}{2}w_x+
   \left(\frac\theta2+\frac16\right)(w_w+w_y)-\frac{\theta}2H_F\right]D^3\log T
 +O(D^2\log T+D^3+n\log D).
\]
The displayed leading coefficient is exactly \(143/120\).

Let \(M_0\) be a squarefree product of boundedly many refinement primes, and restrict to one class of \((x,y)\bmod M_0\) at which every point's graph denominator \(Q\) is coprime to \(M_0\). Integral local Taylor expansion in those two coordinates shows the common valuation \(B(n)=c_0 n^{3/2}+O(n)\), \(c_0=2\sqrt2/3\), at each such prime: all repeated bivariate monomial indices cancel in the determinant and the minimum total degree of \(n\) distinct indices is \(B(n)\). For other primes \(p\le D\), leave the \(e_p\) bad rows with \(p\mid Q\) and group the rest into at most \(p^2\) classes, giving common valuation \(\ge c_0(n-e_p)^{3/2}/p-O(n)\). Nonzero denominators of polynomial height imply \(\sum e_p\log p\ll n\log T\); splitting at \((\log T)^2\) bounds \(\sum_{p\le D}e_p\log p/p\ll n\log\log T\). The ordinary prime sums give
\[
 \log|\lambda|\ge c_0 n^{3/2}(\log M_0+\log D)-
 O(n^{3/2}\log\log T+nD+n\log M_0).
\]
The divisibility of \(\lambda\) follows from the primitive complementary minors, not from dividing any one potentially nonunit relation minor.

The squared ratio of leading archimedean coefficient to \(c_0(13/10)^{3/2}\) is exactly \(102245/140608<36/49\). Take \(R_0=6/7\). For sufficiently large fixed \(D_0\), \(D\ge D_0,\ D M_0\gg T^{R_0}\), \(D\ll T^{R_0}\), the above inequalities give contradiction to full rank (the asymptotic strict gap absorbs the stated lower-order terms, also at bounded final \(D\) by choosing \(D_0\) large). Thus an auxiliary polynomial exists outside the multiplication image, by evaluation dependency on a complement of relation pivot columns. Its substitution into the graph is not identically zero: the kernel is the ideal \((\mathcal F)\), and separate degree additivity in the two groups forces any multiplier in the original prism into the smaller prism. Clearing the graph denominator yields a nonzero polynomial in \(x,y\) of degree \(O(D)\).

## 3. Successive refinement and persistent factors

Take a fixed \(J\) with \(\sigma=R_0/J\le1/200\) (a smaller fixed \(\sigma\) may always be used). Choose a fixed pool of sufficiently many distinct primes \(\asymp T^\sigma\), where the number depends only on \(J,\sigma\) and the polynomial height bound. Each point has only \(O(1/\sigma)\) primes of this pool dividing its \(Q\), so can choose \(J\) good primes. Split points into finitely many groups according to a deterministic good sequence; this is necessary because \(Q\) varies. In each group use products \(M_i\) of the first \(i\) primes, classes of \((x,y)\bmod M_i\), and degrees \(D_i=\max(D_0,\lceil c T^{R_0}/M_i\rceil)\), with fixed sufficiently large \(c\). Final degree is bounded. Trace an absolutely irreducible leaf factor containing each point towards the root. If absent from a parent polynomial, Bézout charges at most the child total degree times the parent total degree to that child class; summing at most \(M_i^2\) classes per level gives \(O(T^{2R_0+\sigma})\) nonpersistent points. Remaining factors divide the root polynomial; there are \(O(T^{R_0})\), each of bounded degree because it occurs at a leaf, and polynomial height for rational factors by bounded-degree factor height (leaf auxiliary coefficients have polynomial height by fixed-size evaluation minors). Nonrational absolute factors have only bounded rational intersections with distinct conjugates per bounded-degree leaf factor; alternatively the rational irreducible factors of the root which are not absolutely irreducible have bounded rational intersections. The bound per persistent factor is thus reduced to a rational absolutely irreducible plane curve \(G(x,y)=0\), or \(O(1)\) points.

The nonpersistent contribution after all base intervals is
\[
 T^{41/4+12/7+\sigma}=T^{335/28+\sigma}.
\]

## 4. Low-degree persistent factors using the opposite rational basepoint

Put \(\alpha=a^2b^2,\ \beta=b^2+ab+a^2\), so
\[
 v=\alpha y+\beta=QU,\quad Q=Ax+Q_c,\quad
 \gcd(A,\alpha)=\gcd(\beta,\alpha)=1.
\]
The rational basepoint is \((x_*,y_*)=(-Q_c/A,-\beta/\alpha)\). Also \((A,Q_c)=1\) by pairwise coprimality. A fixed \(Q\) fixes \(s,c\), then \(h\) is unique modulo \(a^2\), a unit modulus for \(Q\), with \(h\) interval shorter than the modulus; the full equation fixes \(k=y\). The number of actual tuples for each projected point is bounded.

If \(G(x_*,y_*)\ne0\), change variables to \(Q,v\) and clear denominators. Since actual \(Q\mid v\), \(Q\) divides the nonzero constant term, which has polynomial height; hence divisor-many \(Q\), and points. For degree \(d\ge5\), use the uniform integer-point estimate of Pila ([Astérisque 228 (1995), Theorem A](https://www.numdam.org/article/AST_1995__228__183_0.pdf)) in a square enclosing the \(x,y\) box, giving \(O_\varepsilon(T^{15/(4d)+\varepsilon})\le T^{3/4+\varepsilon}\).

For \(d\le4\) it remains to consider \(G(x_*,y_*)=0\). Write \(j=\deg_y G\). If \(j=0\) there are boundedly many \(x\). If \(j=1\) the graph \(y=P(x)/D(x)\) has coprime numerator/denominator. A nonconstant denominator at integral points divides the numerator and hence a fixed nonzero resultant, giving divisor-many \(x\). If the denominator is constant \(d_{\rm den}>0\) and numerator degree \(n_1\ge1\), evaluate at the rational basepoint and clear powers of \(A\): the coprimality of \(\alpha,\beta,A\) forces \(\alpha\mid d_{\rm den}\). For \(p^e\Vert d_{\rm den}\), roots of the primitive numerator occupy at most \(n_1\) classes modulo \(p^{\lceil e/n_1\rceil}\). Otherwise interpolate at \(n_1+1\) distinct projected roots: each product of differences in Lagrange denominators has valuation at most \(n_1(\lceil e/n_1\rceil-1)<e\), forcing all numerator coefficients divisible by \(p\) against primitivity with \(d_{\rm den}\). CRT gives divisor-many progressions of step at least \(d_{\rm den}^{1/n_1}\ge\alpha^{1/n_1}\gg T^{18/n_1}\), which exceeds the \(x\)-interval width for \(n_1\le4\). If the numerator is constant then \(y\) is fixed, and \(Q\mid\alpha y+\beta\ne0\) on actual positive tuples gives divisor-many points. This covers all \(j\le1\).

For \(d\le4,j\ge2\), except \(d=4,j=2\), let \(P_j(x)\) be the leading \(y\)-coefficient. If \(P_j(x_*)=0\), the primitive \(Ax+Q_c\) divides \(P_j\) integrally by Gauss. Its scaled Mahler measure is at least \(|Q_c|\asymp T^{10}\), the nonzero integer quotient at the scaled argument has Mahler at least one, so the scaled height of \(G\) is at least a constant times \(T^{10+3j}\) (use bounded-degree coefficient–Mahler comparisons). If \(P_j(x_*)\ne0\), rational root theorem for the integer polynomial \(A^dG(x_*,Y)\) at \(y_*=-\beta/\alpha\) gives \(\alpha\mid A^dP_j(x_*)\). Since \((A,\alpha)=1\), clear only \(A^{d-j}\), obtaining \(\alpha\mid A^{d-j}P_j(x_*)\ne0\). The scaled coefficient norm of \(G\), written \(T^{H_G}\) up to constants, bounds this value by \(O_d(T^{(25/4)(d-j)+H_G-3j})\), because \(\deg P_j\le d-j\) and \(\max(A,|Q_c|/T^{15/4})\ll T^{25/4}\). Thus \(H_G\ge18-(25/4)(d-j)+3j\) up to \(O(1/\log T)\). Both cases yield scaled Mahler exponent at least 16 for \(d=2,3,j\ge2\), and 19 for \(d=4,j\ge3\).

## 5. Height-sensitive and weighted plane determinant bounds

Here is the additional curve counting input. For a primitive integral absolutely irreducible curve of degree \(d\) and scaled Mahler exponent \(H_G\) in radii \(T^{w_x},T^{w_y}\), set \(L=w_x+w_y\). Ordinary monomials of total degree \(\le D\) and multiplication from degree \(\le D-d\) give quotient rank \(n=dD+O_d(1)\), relation rank \(K=D^2/2+O_d(D)\) and total exponent differences \((d/2)D^2+O_d(D)\) in each variable. The same primitive complementary-minor and scaled Mahler argument in §2 gives upper log multiplier
\[
 ((dL-H_G)/2)D^2\log T+O_d(D\log T+D^2)
\]
for fixed sufficiently large \(D\). In a smooth residue class modulo prime \(p\), a unit gradient permits an integral one-variable implicit expansion about an actual anchor, so the common \(n\)-minor valuation is at least \(n(n-1)/2\). Choose \(p\asymp T^\varrho\) with fixed \(\varrho>\max(0,(dL-H_G)/d^2)\); for \(D\) large enough full rank is impossible. A new auxiliary polynomial not divisible by \(G\) then gives \(O_{d,D}(1)\) points in the class by Bézout. Since primitive \(G\bmod p\) is nonzero it has \(O_d(p)\) classes. A fixed pool of sufficiently many such primes covers every nonsingular actual point smoothly for at least one prime (some nonzero gradient component of polynomial height cannot be divisible by the whole pool); singular rational points are \(O_d(1)\). Hence the exponent \(\max(0,(dL-H_G)/d^2)+\varepsilon\) is valid uniformly. In our case \(L=27/4\). For \(d=3,j\ge2\) this gives at most \(17/36+\varepsilon\); for \(d=4,j\ge3\) at most \(1/2+\varepsilon\); for \(d=2\) the leading exponent is negative.

For \(d=4,j=2\), use normal monomials instead of height. Let the leading monomial \(x^{i_0}y^{j_0}\) be maximal by weighted degree, breaking ties lexicographically, \(M_1=i_0w_x+j_0w_y\ge27/2\) (a total degree-four term has \(y\)-degree at most two). The normal monomials of weight \(\le D\) not divisible by it lie in strips \(i<i_0\), or \(i\ge i_0,j<j_0\). Their rank and total weight sum are respectively
\[
 n=M_1D/(w_xw_y)+O(1),\qquad
 S=M_1D^2/(2w_xw_y)+O(D).
\]
The scaled determinant ordinary upper bound \(T^{S+o(D^2)}\) and smooth one-variable class valuation \(n(n-1)/2\) contradict full rank at \(p\asymp T^\varrho,\ \varrho>w_xw_y/M_1\). A nonzero linear combination of normal monomials cannot be divisible by \(G\) by the leading-monomial property. Bézout and the same smooth-prime cover prove the uniform exponent \(w_xw_y/M_1+\varepsilon\le5/6+\varepsilon\).

The worst persistent bound per root factor is therefore \(T^{5/6+\varepsilon}\); all other degrees are cheaper. Multiplying by \(O(T^{R_0})\) factors and base intervals gives \(T^{41/4+6/7+5/6+\varepsilon}=T^{1003/84+\varepsilon}\). Together with §3, (1) follows (the nonpersistent term dominates).

## 6. Uniform critical neighborhood

Let each of the physical exponents of \(a,b,c,m\) differ by at most \(\omega=10^{-4}\) from \(4,5,5,7\). Use the same horizontal block width \(T^{15/4}\), so base exponent at most \(41/4+3\omega\). One may use conservative bounds \(k\ll T^{3+3\omega}\), \(Q_c\asymp T^{10+O(2\omega)}\), \(w\ll T^{19/4+11\omega}\) from the shear derivative and actual equations. The chosen radii give scaled height at least \(59/4\), and the prism excess increases by at most \(119\omega/15\). At \(\omega=1/10000\),
\[
 143/120+119/150000=59623/50000,\quad
 59623^2\cdot1125\cdot49=195963979861125
  <197730000000000=50000^2\cdot2197\cdot36,
\]
so \(R_0=6/7\) remains valid.

The constant-denominator step is still \(\gg T^{(18-4\omega)/4}>T^{15/4}\). The cleared leading evaluation inflation is at most \((25/4+2\omega)(d-j)\), and the enlarged \(y\) scaling is \(3+3\omega\). The lower scaled height exponents 16 and 19 used in §5 remain valid (the vanishing leading-coefficient case yields \(10-2\omega+(3+3\omega)j\)). The weighted quartic bound is \(<.834+\varepsilon\) and high degree Pila unchanged. Consequently
\[
 41/4+3\omega+12/7+1/200<11.975,\qquad
 41/4+3\omega+6/7+.834<11.975.
\]
This establishes the asserted uniform strict local saving.

## 7. Scope and review

This is a new generic bound for all actual tuples in the entire critical neighborhood, with neither modulus-factorability nor a fixed polynomial witness condition. It is qualitatively different from C3-111–120's restricted deletions. The shear, primitive relation lattice, complementary-minor divisibilities, prime refinement, persistent low-degree rational evaluation, polynomial-height and weighted curve determinant bounds, and uniform perturbation arithmetic received separate independent hostile AI reviews. See C3-122 for the global localization and finite exact arithmetic certificate. It remains an internally reviewed proof candidate, not a human peer-reviewed theorem or a proof of the \(1/3\) endpoint.
