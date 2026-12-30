# Dot-C3-30 — Projective-height collision pruning by integer resultants

2026-12-30. Independently audited positive local bounds for cross-parameter collisions. These exclude pairs with low-height rational directions, not all generic pairs.

Use \(\mathcal W\), \(t=1+ka^2\), \(s\asymp C\), \(Q=q+as=(ts+a)/h>0\), \(\Delta=s^2-4q>0\). Recall \(\sum w(\Delta)\ll_\varepsilon X^\varepsilon MC\), and \(|q|\ll BC\) in the candidate boxes. Let \(D\ge1\) be polynomially bounded in \(X\).

## 1. Fixed k: a projective line in (a,s)

Fix a positive discriminant \(\Delta\), a positive integer \(k\), and an integer line through a positive anchor \((a_0,s_0)\) with \(P(0)>0\):
\[
a=a_0+rj,\quad s=s_0+tj,\qquad (r,t)=1.
\]
Here \(t\) denotes only this line direction in the displayed parametrization, not \(1+ka^2\). Define
\(P(j)=s(s+4a)-\Delta\), \(R(j)=(1+ka^2)s+a\).
At a candidate \(P=4Q>0\) and \(hP=4R\), so \(P(j)\mid4R(j)\).

If the direction's second coordinate is nonzero, at the real parameter where \(s=0\) we have \(P=-\Delta<0\), whereas \(P(0)>0\). Thus \(P\) has a real root, and if it is quadratic all its roots are real (its discriminant is \(16(a_0t-s_0r)^2+4t(t+4r)\Delta\) in the quadratic case). If the direction's second coordinate is zero, \(P\) is linear and nonconstant since \(s_0>0\) and \(r\ne0\). The linear case \(t=-4r\) is also nonconstant, as \(s_0+4a_0>0\).

A common real root of \(P,R\) is impossible for fixed \(k\ge1\): \(R=0\) would give \(s=-a/(1+ka^2)\) and
\[
s(s+4a)=-a^2(3+4ka^2)/(1+ka^2)^2\le0<\Delta .
\]
Hence the integer resultant of \(P,4R\) is nonzero and polynomially bounded for bounded integer line coefficients. By the Sylvester determinant identity, \(P(j)\) divides this resultant. Each positive divisor gives at most two values of the integer \(j\), and then \(h\) is fixed. Thus each such fixed line, \(k,\Delta\) contains \(O_\varepsilon(X^\varepsilon)\) candidates. This holds even if the anchor's original \(k\) differs from the fixed \(k\) in the line argument.

Consequently collision pairs whose primitive difference direction in \((a,s)\) has coordinates of absolute value \(\le D\), with distinct projected points, contribute
\[
\ll_\varepsilon X^\varepsilon MC\cdot K D^2
=X^\varepsilon (M^2 C/A)D^2 .
\]
At the critical \(T^{169}\) box this is \(T^{75+o(1)}D^2\), below \(T^{89}\) by a power for \(D\le T^{7-\delta}\).

## 2. Full low-projective-height directions in (a,s,k)

Fix an anchor \((a_0,s_0,k_0,\Delta)\). For each full primitive difference direction \((r,t,\ell)\) of height at most \(D\), consider the line in the three variables. If \((r,t)\ne(0,0)\), represent its projected line in \((a,s)\) with primitive direction \((r_0,t_0)\) and parameter \(j\); then \(k=k_0+\lambda j\) for a rational slope \(\lambda\).

As above \(P(j)=s(s+4a)-\Delta\) is nonconstant with a real root \(j_*\ne0\). The new \(R=(1+k(j)a^2)s+a\) is polynomial along the full integer direction. If \(P\) divides \(R\) over \(\mathbb Q[j]\), its root must satisfy \(R(j_*)=0\). At this root \(s_*\ne0\); \(a_*=0\) would give \(R=s_*\ne0\). Otherwise
\[
k(j_*)=-(a_*+s_*)/(a_*^2s_*)
\]
uniquely determines the possible \(\lambda\). Thus for any one projected primitive direction there is at most one degenerate full line having \(P\mid R\).

On all nondegenerate integer-parameterized lines, cancel the primitive polynomial gcd of \(P,R\); by Gauss's lemma it divides both integrally. It is nonzero at any candidate since \(P(j)>0\), so the remaining nonconstant factor \(P_1\) divides \(4R_1\) at the candidate. Their resultant is nonzero. Fixed-degree factor coefficients and the resultant are polynomially bounded by the original polynomial heights. The divisor bound therefore gives \(O_\varepsilon(X^\varepsilon)\) candidates per such line. There are \(O(D^3)\) full primitive directions.

Count the degenerate lines by their projected primitive directions. If \(r_0\ne0\), the line has \(O(1+A/|r_0|)\) points in the allowed \(a\)-interval. Summing over the \(O(D^2)\) projected directions gives \(O(D^2+AD\log(2D))\). If \(r_0=0\), only one vertical direction up to sign is relevant, and for fixed \(\Delta\) its \(s\)-range has length \(O(B)\): the relation \(|s-\sqrt\Delta|=4|q|/(s+\sqrt\Delta)\ll B\) follows from \(s\asymp C\) and \(|q|\ll BC\). Finally the case \(r=t=0\) fixes \(a,s,\Delta\), leaving at most \(O(K)\) \(k\).

Consequently the full collision sector with primitive difference direction in \((a,s,k)\) of height at most \(D\) is bounded by
\[
\boxed{\mathcal E_{\rm low-height}\ll_\varepsilon X^\varepsilon MC(D^3+AD+B+K).}
\tag{1}
\]
At the critical scale, \(D\le T^{29/3-\delta}\) makes each of these terms strictly below the \(T^{89}\) target for fixed small \(\delta>0\). The bound handles degenerate lines rather than assuming they do not occur.

## 3. A complementary (a,k) line at fixed s

For this variant one may restrict to \(q\asymp BC>0\), \((q,s)=1\), since all full pairwise-coprime \(b,c\) have these properties.

Fix \(s',\Delta\), so \(q'=(s'^2-\Delta)/4\) is fixed. Along a primitive integer line
\(a=a_0+rj,\ k=k_0+tj,\ r\ne0\),
the condition is \(Q=q'+as'>0,\ Q\mid(1+ka^2)s'+a\). The linear polynomial \(Q\) has root \(a=-q'/s'\). For the right polynomial to share that root, it would require
\[
k=(q'-s'^2)/q'^2.
\]
The denominator in lowest terms is exactly \(q'^2\) since \((q',s')=1\); but evaluation on the affine line gives a denominator dividing \(r s'\). This would force \(q'^2\mid r\), impossible for directions with \(|r|\le A\ll q'^2\). Thus the resultant is nonzero and each fixed line contains divisor-many \(j\), with \(h\) determined.

For an original anchor and common \(\Delta\), there are \(O(B)\) choices for the partner \(s'\) in the restricted set, and \(O(D^2)\) directions in \((a,k)\) with \(|r|>0\) and height at most \(D\le A\). The corresponding collision sector is
\[
\ll_\varepsilon X^\varepsilon MC B D^2 .
\]
At \(T^{169}\) it has a strict saving below \(T^{89}\) whenever \(D\le T^{2-\delta}\).

These lemmas give genuine nonaxis collision deletions and allow a remaining problem to be formulated on far, high-projective-height pairs. They cannot by themselves guarantee the necessary arithmetic correlation saving for that remaining set.
