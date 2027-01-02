# Explicit smooth-point prime-pool proof for the integral-quotient point count

January 2, 2027. This clarifies and repairs the local point-count step in the proposed 29/86 upper-bound chain (PR #14), following independent referee-style scrutiny. The argument works for singular absolutely irreducible curves as well; it does not assume the discriminant of a singular curve is nonzero. Three independent internal audits confirmed the proof and preservation of the exponent. This is not a human peer review or a proof of the endpoint 1/3.

The replacement LaTeX is below; notation is that of the quotient determinant in PR #14.

```tex
% Explicit local-prime-pool repair of the point-count paragraph in
% pr14-integral-quotient.tex, Sec. 10.3, old lines 261--282.
% Replace that paragraph, leaving the ordinary triangle sentence after it.
For clarity, \emph{global smooth reduction of the curve is not
required}.  We count the smooth residue classes using a finite pool of
primes, which may depend on the required loss but whose cardinality is
independent of \(X\), the curve, and the block.  This also applies to a
curve that is singular in characteristic zero.

Fix \(\epsilon>0\), write \(S=\max(0,P)\), and put
\(Y=X^{S+\epsilon/2}\).  The fixed-degree coefficient height of \(F\),
the actual coordinate bounds, and the polynomial height of \(D\) give
a constant \(C_{\rm ht}\) such that, at any nonsingular actual integral
point \(\mathbf z\), for either nonzero partial derivative \(F_\nu(\mathbf
z)\) we have
\[
 0<|D F_\nu(\mathbf z)|\ll X^{C_{\rm ht}} .
\]
The constant is uniform in the curves and blocks of the fixed-degree
argument.  Choose a fixed integer \(J\) with \(J\epsilon/2>C_{\rm
ht}+1\), and \(J\) distinct primes \(\varpi\) of size between \(Y\)
and \(O_J(Y)\), for instance by successive applications of Bertrand's
postulate.  The product of the primes exceeds \(|D
F_\nu(\mathbf z)|\) for all sufficiently large \(X\).  Therefore every
nonsingular characteristic-zero actual point has at least one prime
in the pool at which
\[
 \varpi\nmid D,\qquad F_\nu(\mathbf z)\not\equiv0\pmod\varpi .
\]
Assign the point to one such prime.  There is no assertion that the
same prime makes all points of the curve smooth modulo \(\varpi\).

At any assigned prime \(\varpi\nmid D\), the reduction of \(F\) is a
nonzero polynomial: this follows from the primitivity of \(G\) and
the inverse rational substitution used above (the reduction of \(Q\)
is nonzero).  It therefore has \(O(\varpi)\) affine
\(\mathbb F_\varpi\)-points, with an implicit constant depending only
on the fixed degree.  Only classes to which points were assigned
need be considered.  Each such class is smooth for \(F\bmod\varpi\)
by the displayed derivative condition.

Take one actual point of such a residue class as basepoint.
The unit partial derivative permits the corresponding coordinate
to be solved as a common convergent power series with coefficients in
\(\mathbb Z_\varpi\) in the other coordinate difference, by the
formal implicit function recursion.  This series represents every
actual point of that class: the difference parameter is in
\(\varpi\mathbb Z_\varpi\), and the lifted root in the prescribed
residue class is unique by Hensel's lemma.  Consequently every
evaluation column of the fixed monomial space has a common
\(\mathbb Z_\varpi\)-power-series expansion in this parameter.
Truncate the expansions modulo
\(\varpi^{N(N-1)/2}\) (or to any larger precision).  In the
multilinear expansion of an \(N\)-row maximal minor, any repeated
power gives proportional columns and hence zero determinant.
Distinct nonnegative powers have sum at least
\(0+1+\cdots+(N-1)\), so every such minor is divisible by
\[
 \varpi^{N(N-1)/2}.
\]
This is valid for any \(N\) points in the class, without global
assumptions on the reduction of \(F\) away from the class.

At \(\varpi\nmid D\) some complementary relation minor is a unit,
as shown in the quotient divisibility proof.  Hence the same factor
\(\varpi^{N(N-1)/2}\) divides the proportionality scalar
\(\lambda\), and, being coprime to \(D\), multiplies the divisor in
\eqref{eq:pr14-arithmetic-quotient}.  After subtracting the arithmetic
divisibility from the archimedean upper bound, its leading
coefficient of \(n^2/2\) is the numerator in
\eqref{eq:pr14-curve-bound}; also
\(N=(\ell+jp)n+O(1)\).  Since
\(\log_X\varpi\geq\max(0,P)+\epsilon/2\), this extra valuation
exceeds that upper bound for every sufficiently large fixed \(n\)
(with the fixed-degree and \(\epsilon\)-dependent losses absorbed).
Thus no \(N\)-row maximal minor can be nonzero.

It follows that the full evaluation matrix on the assigned class
has rank less than \(N=\dim{\cal V}-\dim{\cal V}'\).
If the class has fewer than \(N\) points it is already bounded;
otherwise its kernel contains a polynomial outside
\(F{\cal V}'\).  By the exact restriction-kernel identity this
polynomial is not divisible by \(F\).  Since \(F\) is absolutely
irreducible, B\'ezout bounds the size of the whole class by a constant
depending only on the fixed degrees and \(n\).
The number of singular characteristic-zero points of \(F=0\) is
also bounded in terms of its degree: intersect \(F\) with a nonzero
partial derivative, which has strictly smaller degree and no common
component with \(F\).

Finally sum the bounded smooth-class counts over the \(O(\varpi)\)
classes at each assigned prime and then over the \(J\) fixed primes;
add the bounded characteristic-zero singular points.  The result is
\[
 \#\{\text{actual points on }G\}\ll_\epsilon
   1+\sum_{\varpi\ {\rm in\ pool}}\varpi
 \ll_\epsilon X^{\max(0,P)+\epsilon},
\]
as required for \eqref{eq:pr14-curve-bound}.  In particular no
nonvanishing discriminant of a possibly singular plane curve has
been assumed.
```
