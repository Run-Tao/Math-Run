# Dot-C3-28 — Positive local estimates beyond coordinate diagonals

2026-12-30. The following local lemmas and their scale calculations have passed independent internal review. They exclude nontrivial sectors, including some collisions where both coordinates differ. They do not control the generic cross-energy or give a new global exponent.

Use \(\mathcal W\), \(Q=q+as=(ts+a)/h\), \(\Delta=s^2-4q>0\), \(t=1+ka^2\), \(H=AM/B\), \(K=M/A\) as in C3-24. The total candidate mass is \(\ll_\varepsilon X^\varepsilon MC\).

## 1. A cubic fiber and near-ratio collisions

For fixed \(k,h,\Delta>0\), the positive integer pairs \(a,s\) lie on
\[
h s^2+4(ha-1-ka^2)s-4a-h\Delta=0.
\tag{1}
\]
This cubic (total degree three, since \(k>0\)) is absolutely irreducible. Regarding it as a quadratic in \(s\), its discriminant is
\[
16(ha-1-ka^2)^2+16ha+4h^2\Delta.
\]
If this were a square in \(\mathbb C(a)\), it would be the square of a polynomial. Subtracting the square of \(4(ha-1-ka^2)\) then gives a product of two polynomials equal to a nonzero linear polynomial. Their difference has degree two, a contradiction. The coefficient of \(s^2\) is the nonzero constant \(h\), so the irreducibility over \(\mathbb C(a)\) implies irreducibility in \(\mathbb C[a,s]\). Pila's uniform integer-point theorem for absolutely irreducible plane curves of degree \(d\ge2\), [Density of integer points on plane algebraic curves](https://people.maths.ox.ac.uk/pila/alcurves.pdf), bounds the count in an axis-parallel square of side \(N\) by \(O_d(N^{1/d}(\log N)^{2d+3})\). With \(A\le C\), (1) gives
\[
w_{k,h}(\Delta)\ll_\varepsilon X^\varepsilon C^{1/3}.
\tag{2}
\]

We use the elementary slope count: for fixed positive integer \(u,v\) of sizes \(U,V\), with \(g=(u,v)\le D\), the number of pairs \(u'\asymp U,v'\asymp V\) satisfying
\(|uv'-u'v|\le R\)
is \(O(R+D)\). The determinant is a multiple of \(g\); at each fixed value its solution set lies on one line with primitive step \((u/g,v/g)\), giving \(O(g)\) points in the box.

Large common divisors of \((a,s),(a,k),(k,s)\) can be discarded at direct counting cost \(O_\varepsilon(X^\varepsilon MC/D)\), for \(1\le D\le\min(A,K,C)\), by counting their divisor multiples and recovering divisor-many \(h\) for fixed \(a,k,s\). Also \((a,h)\) and \((s,h)\) both divide \((a,s)\). The sector \((k,h)>D\) is removed at the same scale: any shared divisor \(d\mid k,h\) forces \(d\mid s+a\), and for fixed \(a,k\) there are \(O_\varepsilon(X^\varepsilon(1+C/D))\) possible \(s\); again recover divisor-many \(h\).

On the remaining set, combine the slope count with the exact pointwise fixed-parameter bounds of C3-24. Fixed \((a,k,\Delta)\), \((a,h,\Delta)\), and \((k,s,\Delta)\) each have divisor-many possibilities. Fixed \((h,s,\Delta)\) determines \(4a\equiv-h\Delta\bmod s\); since \(A\le C\asymp s\) this allows \(O(1)\) \(a\), and each then gives \(k\). Thus for \((u,v)\) chosen from \((a,k),(a,h),(k,s),(h,s)\), the collision sector
\[
|uv'-u'v|\le R
\]
has energy \(\ll_\varepsilon X^\varepsilon MC(R+D)\).

For \((a,s)\), the same conclusion holds with an additional factor \(1+HD^3/(A^2C)\): fixed \((a',s',\Delta)\) has \(Q'=q'+a's'>0\) fixed, and \(h'Q'\equiv s'+a'\bmod (a'^2s')\). The gcd of this coefficient and modulus, if solvable, is at most \((a',s')^3\), so \(h'\) has at most \(O(1+HD^3/(A^2 C))\) choices; each fixes \(k'\).

For \((k,h)\), the slope count and (2) similarly bound its sector energy by
\[
\ll_\varepsilon X^\varepsilon MC(R+D)C^{1/3}.
\tag{3}
\]

At the \(T^{35}\) hard box, take \(D=T^2\). The direct deletion is negligible at the endpoint, \(HD^3/(A^2 C)=T^{-1}\). Thus slope sectors with \(R\le T^{19/3}\) for the first five pairs, or \(R\le T^{14/3}\) for \((k,h)\), cost at most the \(T^{55/3+\varepsilon}\) energy budget. They include pairs with unequal, widely separated individual coordinates but nearly proportional coordinate pairs. At the \(T^{169}\) critical box, take \(D=T^3\). The direct deletion has exponent \(57<58\), and the same estimates allow \(R=T^{29-\delta}\) or \(T^{20-\delta}\), respectively, for any fixed small \(\delta>0\). Those sectors cost at most \(T^{89-\delta+\varepsilon}\), with a power saving relative to the required critical energy scale. The far-ratio cross sector is not controlled by these lemmas.

## 2. A divisor/prime-power estimate for prime h dividing the true root difference

For full integer tuples with \(h=p\) an odd prime and \(p\mid c-b\), write \(c=b+pz\), where \(z\ge1\), \(z\ll C/H\). If \(a\) were even, pairwise coprimality would give \(b,c\) odd and hence \(Q=bc+a(b+c)\) odd, while \(ts+a\) is even, contradicting \(pQ=ts+a\). Thus \(a\) is odd.

The exact equation modulo \(a^2\) yields
\[
z(a+b)p^2+[b(b+2a)-z]p-(2b+a)\equiv0\bmod a^2.
\tag{4}
\]
For fixed \(a,b,z,p\), the full equation determines \(k\) uniquely if it exists. For each odd prime \(\ell\mid a\), \(b\) is a unit. If \(\ell\mid z\), the coefficient of \(p\) in (4) is a unit and the leading coefficient vanishes modulo \(\ell\); the root is simple and uniquely lifts. Otherwise the quadratic leading coefficient is a unit, and the usual square-root count applies to its discriminant \(D_b\). Modulo \(\ell\) this discriminant reduces to \(b^4+6zb^2+z^2\). This polynomial has only simple roots at unit \(b\): its derivative is \(4b(b^2+3z)\), and substituting \(b^2=-3z\) gives \(-8z^2\ne0\bmod\ell\). If \(\ell\mid z\), the discriminant is a unit instead. Thus for every \(d\mid a^2\) the number of unit root residues of \(D_b\bmod d\) is at most \(4^{\omega(d)}\). Prime-power root counting in (4) gives \(X^\varepsilon\sqrt{(D_b,a^2)}\) choices of residues for \(p\), and averaging the latter factor over \(b\sim B\) costs
\[
X^\varepsilon\sum_{d\mid a^2}\sqrt d(B/d+1)\ll_\varepsilon X^\varepsilon (B+A)\ll X^\varepsilon B .
\]
The interval \(p\asymp H\) contributes the lift factor \(1+H/A^2\). Therefore
\[
\boxed{
N_{\{h\ {\rm odd\ prime},\,h\mid(c-b)\}}
\ll_\varepsilon X^\varepsilon AB(1+C/H)(1+H/A^2).
}
\tag{5}
\]
At the critical \(T^{169}\) box this is \(T^{44+\varepsilon}\), far below \(T^{58}\). This removes the nonunit-root branch when using the prime-modulus squared-root injectivity criterion modulo \(p^2\). It does not bound the generic unit-root branch or the \(h\) composite domain.

All asserted gains concern specific sectors. They complement, rather than solve, the critical cross-collision estimate.


## 3. Sharper absolute-irreducible fiber bound in a lopsided box

Independently checked against Browning–Heath-Brown, [Plane curves in boxes and equal sums of two powers](https://arxiv.org/pdf/math/0506497), equation (3) and its stated uniformity in degree and epsilon.

At fixed positive \(\Delta\), the original candidate ranges give
\[
|s-\sqrt\Delta|=\frac{4|q|}{s+\sqrt\Delta}\ll B,
\qquad |q|\ll BC,\quad s\asymp C.
\]
Translate the second coordinate by the integer \(\lfloor\sqrt\Delta\rfloor\), writing \(y=s-\lfloor\sqrt\Delta\rfloor\). The absolutely irreducible cubic of Section 1 is unchanged in degree and irreducibility. Its translated polynomial contains the monomial \(a^2y\) with nonzero coefficient \(-4k\). Homogenize it in variables \((x_0,a,y)\); it is absolutely irreducible (dehomogenization is irreducible and the monomial \(a^2y\) prevents an additional \(x_0\) factor). Each counted integer pair gives a primitive triple \((1,a,y)\).

Apply the cited affine-box bound with sides \(1,O(A),O(B)\). The maximum monomial box weight is at least a constant times \(A^2B\). Thus
\[
w_{k,h}(\Delta)
\ll_\varepsilon X^\varepsilon
\exp\left(\frac{\log A\log B}{\log(A^2B)}\right),
\]
with harmless adjustment when box sizes are bounded. At the critical scale this has exponent \(450/61\approx7.377\) in base \(T\), strictly better than the square-box \(C^{1/3}=T^9\). (One can also derive the weaker \(A^{1/9}B^{2/9}\) using the earlier ternary-form theorem.) This sharper fiber bound replaces \(C^{1/3}\) in (3). It remains a fiber estimate, not by itself a global cross-energy bound.
