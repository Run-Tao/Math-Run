# Primitive lattice two-jet persistence and averaged height exceptions

January 2, 2027. Independently cross-checked structural result. Exact genuine full-equation polynomial congruence in the short Gauss lattice coordinates, leading homogeneous \(q^2\)-divisibility, scaled height, and a new physical rare-row bound when a low-height persistent curve exists. The point-count transfer below uses the same reviewed smooth-prime-pool and complementary-minor analytical machinery as PR14/C3-487 in the simpler ordinary plane-curve setting. No uniform auxiliary curve cover of the actual lattice point set has been established, and no new endpoint bound is claimed from curve caps alone.

## 1. Exact primitive cubic and two-jet persistence

For a fixed actual coprime \(b,c\), set \(q=bc,s=b+c\); keep \((a,q)=1\) and \(M<q\). Take an integer Gauss-reduced basis \((w_i,u_i)\), \(i=1,2\), of ST33's normalized lattice, with \(\sigma=u_1w_2-u_2w_1=\pm1\) and \(e_i=q u_i-s w_i\). Define linear forms of integer lattice coordinates \(v=(x,y)\):
\[
 L=e_1x+e_2 y,\quad W=w_1x+w_2 y,\quad U=u_1 x+u_2 y .
\]
Then \(\gcd(e_1,e_2)=\gcd(q,s)=1\) (unimodular basis) and \(L=qU-sW\), \(\det(L,W)=e_1w_2-e_2w_1=\sigma q=:q_0\).
An actual full point has \(a=L>0,w=W=am+1,u=U=ak-m\). Both integrality conditions are exactly
\[
 a\mid W-1,\qquad a^2 k=a U+W-1,
\]
so the cubic surface in short coordinates and k is
\[
 L^2 k-L U-W+1=0.
\]
Also \(\gcd(a,W)=1\) and \(a=qU-sW\) imply \(\gcd(U,W)=1\), whence \((x,y)=1\). Conversely for integer x,y, positive \(a=L\), \((a,q)=1\), the single congruence below is equivalent to the two full integer conditions, with the original positivity and dyadic masks still to be imposed on m,k.

Multiply \(a^2 k=a U+W-1\) by q and use \(qU=a+sW\):
\[
 (q+a s)W=q+a^2(qk-1).
\]
Hence, on actual points,
\[
 W\equiv1\pmod a,\qquad
 q W-q+s a\equiv0\pmod {a^2}.                       \tag{1}
\]
Conversely (1)'s second congruence implies the first since \((a,q)=1\); then
\(q(aU+W-1)=a^2+a s W+qW-q\equiv0\pmod{a^2}\),
so \(a^2\mid a U+W-1\). This is the new exact second-integrality polynomial jet, not the relaxed \(a\mid W-1\) alone.

Let \(F(x,y)\in\mathbb Z[x,y]\) have fixed total degree d and polynomial X-height, vanishing on some actual points of this row. Define the two integer vectors
\[
 p=(-e_2,e_1),\quad R=(w_2,-w_1),\quad
 v_* = p/q_0,\quad v'_*=(R-(s/q)p)/q_0.
\]
The inverse linear map from L,W is \(v=(R L+p W)/q_0\). Thus
\[
 G(L,W):=q_0^d F((RL+pW)/q_0)\in\mathbb Z[L,W].
\]
By (1), in the localization away from a unit q we have
\(W\equiv1-s a/q\pmod {a^2}\).
In particular the integer polynomial
\[
 J(L):=q^d G(L,1-sL/q)\in\mathbb Z[L]
\]
satisfies \(a^2\mid J(a)\) on every actual solution of F. Write \(J(L)=C_0+C_1L+\cdots\). If \(C_0\ne0\), then \(a\mid C_0\) and there are divisor-many a; if \(C_0=0,C_1\ne0\), then \(a\mid C_1\) and again divisor-many a. All these integers have polynomial X-height. For fixed a the q-only m residue is unique in the original \(M<q\) interval, giving at most a bounded number of actual points per a. Thus the only possible persistent curves (not already divisor-many in this argument) satisfy
\[
 \boxed{F(v_*)=0,\qquad D_{v'_*}F(v_*)=0.}          \tag{2}
\]
Indeed \(J(0)=q^d q_0^d F(v_*)\), and \(J'(0)=q^d q_0^d D_{v'_*}F(v_*)\). This tangent test is exact, with coefficients after clearing all denominators. It uses the full k integrality. A curve merely through \(v_*\) need not satisfy it. The exceptional line \(L=0\) has no actual positive-a points.

## 2. Homogeneous arithmetic, including the leading \(q^2\) divisor

Write \(F=\sum_{j=0}^d F_j\) for its homogeneous parts, with \(F_d\ne0\), and define
\[
 A_j=F_j(p),\qquad B_j=D_R F_j(p).
\]
Since \(F_j\) has integer coefficients, these are integers. After multiplying by the appropriate powers of \(q_0\) and q, the two equations (2), using Euler's identity \(D_pF_j(p)=j F_j(p)\), become exactly
\[
 \sum_{j=0}^d q_0^{d-j}A_j=0,\qquad
 \sum_{j=0}^d q_0^{d-j}(q B_j-s j A_j)=0.            \tag{3}
\]
Here \(\gcd(p_x,p_y)=1\). Since \(\det(p,R)=-\sigma q\), there exists an integer t with \(R\equiv tp\pmod q\): take integers \(\mu,\nu\) with \(\mu p_x+\nu p_y=1\), and \(t=\mu R_x+\nu R_y\), then the coordinate differences are multiples of \(\det(p,R)\). Consequently
\(B_j\equiv t j A_j\pmod q\).

Reduce the first equation (3) modulo q to obtain \(A_d=q C_d\). Modulo \(q^2\) then gives \(C_d+\sigma A_{d-1}\equiv0\pmod q\). Divide the second equation by q (all its terms divisible by q), and reduce modulo q:
\[
 B_d-s d C_d-\sigma s(d-1)A_{d-1}\equiv0\pmod q.
\]
Substitution gives \(B_d-s C_d\equiv0\pmod q\). But \(B_d\equiv t d A_d\equiv0\pmod q\) and \((s,q)=1\), so \(q\mid C_d\). This proves
\[
 \boxed{q^2\mid F_d(p).}                            \tag{4}
\]
The sign of \(\sigma\) has been retained, and no primeness or squarefreeness of q is needed.

## 3. Scaled heights and ordinary plane-curve cap

Let \(Y\ge1\) be a fixed horizontal size enclosing the actual x,y dyad (generic cap \(Y\asymp Z^6\)). Let \(E=\max(|e_1|,|e_2|)\ge1\), and \(\mathcal H=\|F(Yx,Yy)\|_\infty\) be its scaled coefficient sup norm. Bounds below may have fixed degree-dependent constants. Then
\[
 |A_j|\ll_d \mathcal H(E/Y)^j .
\]
If every \(|A_j|<q\), successive reduction and division by \(q_0\) in the first equation (3) forces ALL \(A_j=0\). Each homogeneous part then vanishes at the rational slope \((-e_2:e_1)\) and is divisible by L over Q. Since \(L\) is primitive, Gauss's lemma gives integral division. Thus F is a multiple of L, and if irreducible it is just that line (no true points). Any other persistent irreducible F therefore satisfies
\[
 \mathcal H\gg_d q\,\max(1,E/Y)^{-d}.                \tag{5}
\]
If \(A_d\ne0\), (4) gives \(\mathcal H\gg_d q^2(Y/E)^d\). If \(A_d=0\), the nonzero top part \(F_d=L H_{d-1}\), with integer homogeneous quotient. Multiplication by a normalized nonzero linear polynomial has uniformly bounded-below coefficient norm on the unit sphere of bounded-degree homogeneous polynomials (compactness and injectivity). Thus
\[
 \mathcal H\gg_d E Y^d
 \quad\text{in the second case}.                   \tag{6}
\]
The trivial height lower bound \(\mathcal H\ge Y^d\) remains. This is an exact lower-height dichotomy, not a statement that the top part is always nonzero at p.

For clarity we give the ordinary plane-curve analytical transfer, conditional only on the standard smooth-point prime-pool and univariate p-adic determinant ingredients proved/repaired in PR14. For a fixed primitive irreducible F, take all monomials of total degree at most n, with n a sufficiently large FIXED integer. Write \(N_j=(j+1)(j+2)/2\), \(S_j=j(j+1)(j+2)/3\) (respectively number and degree sum), and \(R_n=N_n-N_{n-d}\sim d n\). Evaluation relation rows are \(F\) times all monomials of degree ≤n−d. Their integer row space is saturated, by primitive Gauss lemma, so maximal relation minors have gcd one. If R_n evaluation rows are independent, their Plücker minors are proportional (up to sign) to complementary relation minors by a single nonzero scalar \(\lambda\in\mathbb Z\). On a smooth one-dimensional mod-p class the univariate p-adic determinant estimate makes every evaluation minor divisible by \(p^{R_n(R_n-1)/2}\); gcd one of relation minors transfers this divisibility to \(\lambda\).

For the archimedean bound, scale every column by \(Y^{\deg M}\). The scaled relation rows are \(Y^{\deg M}F(Yx,Yy)M(x,y)\). By compactness and injectivity of multiplication by a unit-norm bounded-degree polynomial, their maximal scaled relation minors have maximum at least
\(c_{d,n}\mathcal H^{N_{n-d}}Y^{S_{n-d}}\)
(equivalently use smallest singular value and Cauchy–Binet; constants fixed). Select that complementary minor. The corresponding scaled evaluation determinant is bounded by \(O_{d,n}(Y^{S_n-S_I})Y^{S_I}=O_{d,n}(Y^{S_n})\) in the ratio calculation, or more directly divide the unscaled determinant bound on complement J, \(O_{d,n}(Y^{S_J})\), by the unscaled relation minor \(c_{d,n}\mathcal H^{N_{n-d}}Y^{S_{n-d}-S_I}\), with \(S_I+S_J=S_n\). Thus
\[
 |\lambda|\ll_{d,n}Y^{S_n-S_{n-d}}\mathcal H^{-N_{n-d}}.
\]
As n grows, \(S_n-S_{n-d}\sim d n^2\), \(N_{n-d}\sim n^2/2\), \(R_n^2\sim d^2 n^2\). Writing \(Y=X^\ell,\mathcal H\ge X^H\), choose fixed n large and primes at exponent greater than
\[
 P_c=\max(0,(2d\ell-H)/d^2).
\]
The p-adic divisor then exceeds the archimedean bound, contradiction, so the evaluation rank on each smooth residue class is <R_n. An extra polynomial of degree ≤n not divisible by F vanishes on the class, and Bézout bounds its F-points by O(d n). The smooth-point prime pool chooses finitely/logarithmically many primes of that scale avoiding a nonzero partial derivative for each characteristic-zero smooth point, possible by polynomial coefficient/point height and the product of distinct pool primes. Every primitive F is nonzero mod p, so the number of classes is O_d(p). Singular points contribute O_d(1); irreducible over Q but not absolutely irreducible factors have finitely many integer points from intersections of distinct conjugates. The result is \(\ll_\epsilon X^{P_c+\epsilon}\) on a fixed absolutely irreducible curve, with fixed degree constants. When treating unbounded types, invoke only an already valid fixed-degree tail cap; this is not a uniform estimate with d varying with X.

At the generic cap \(Y\asymp Z^6,E\asymp Z^7,q\asymp Z^{32}\), height in Z units obeys
\[
 H_Z\ge \max(6d,32-d,\min(64-d,7+6d)).
\]
Hence the largest ordinary persistent fixed-degree curve point exponent from these heights is \(17/16\) at d=4 (d≤2 gives 0; d=3 gives 7/9; d=5 gives 23/25; d=6 gives 29/36; d≥10 use 6/d, d7–9 smaller). This is a per-curve cap; no auxiliary curve cover of the entire primitive cubic point set is proved. The finite degree bound must be retained in every application.

## 4. Averaged physical height rarity: highest nonzero homogeneous term

Now specialize to generic cap axes where \(E\asymp Z^7\), \(Y\asymp Z^6\), and \(|u_i|\ll Z^{10}\); the latter follows from bounded Gauss lengths on the generic well-rounded axes. All fixed dyad/degree constants cost \(X^\epsilon\). Let F be a primitive irreducible persistent curve satisfying (2) with scaled height \(\mathcal H\ll Z^h\), in a fixed total degree d. Suppose
\[
 h<46-d,\qquad h<14+6d                         \tag{7}
\]
by fixed positive margins. Let \(f=\max\{j:A_j\ne0\}\). This exists because otherwise L divides F. From (4) and \(|A_d|\ll Z^{h+d}\ll q^2\), \(A_d=0\), so \(f<d\). For all \(j>f\) write \(F_j=L G_{j-1}\) with integer homogeneous quotients (zero allowed). Then \(B_j=\sigma q G_{j-1}(p)\). Coefficient multiplication as in (6) yields
\[
 |G_{j-1}(p)|\ll_d \mathcal H E^{j-2}/Y^j
                 \ll Z^{h+j-14}\ll q .              \tag{8}
\]
Also by the first equation (3), \(A_f=q C_f\ne0\), \(C_f+\sigma A_{f-1}\equiv0\pmod q\) (with the second term omitted for f=0; f=0 is impossible since then that equation would force A_0=0).

Descending through \(j=d,d-1,\ldots,f+2\), assume the quotients of all higher parts vanish at p. Divide the second equation (3) by \(q_0^{d-j}q^2\) and reduce mod q. The term at index j is \(\sigma G_{j-1}(p)\). Terms at lower indices >f contain an extra q; terms at ≤f contain \(q_0^{j-f}\) with \(j-f\ge2\) and a further q because \(A_f\) is divisible by q (for still lower terms the power is larger), so all those vanish mod q. Thus \(q\mid G_{j-1}(p)\), whence (8) gives \(G_{j-1}(p)=0\). This is legitimate sequential integer division; the same divisibilities justify each step. Consequently every \(F_j\) for j>f+1 is divisible by \(L^2\). If \(d>f+1\) then \(\mathcal H\gg E^2Y^d\asymp Z^{14+6d}\), contradicting the second condition (7) by a fixed margin. Therefore \(f=d-1\).

At j=f+1 divide the tangent equation by \(q q_0^{d-f}\); the latter is integral on these terms since \(A_f\) is divisible by q. Reduce mod q. Exactly
\[
 G_f(p)+B_f-s f C_f-\sigma s(f-1)A_{f-1}\equiv0\pmod q .
\]
Using \(B_f\equiv0\) and \(C_f+\sigma A_{f-1}\equiv0\) gives
\[
 G_f(p)\equiv s C_f\pmod q .
\]
Both sides are \(o(q)\) with fixed margins, since (8) and
\(|s C_f|\ll C\mathcal H(E/Y)^f/Q\ll Z^{h+f-15}\), using (7). Thus this is the exact equality
\[
 \boxed{G_{d-1}(p)=s C_{d-1}\ne0,\qquad s\mid G_{d-1}(p).} \tag{9}
\]
This new s-divisibility of a nonzero evaluation of the top quotient is genuinely a second-jet consequence, not present in the single L-divisibility argument.

### Count the physical rows with such a small-height curve.

Choose the two signed e coefficients in \(O(E^2)\ll Z^{14}\) ways, hence p, and the integer homogeneous polynomial \(G_{d-1}\). Its coefficient bound is
\(O_d(\mathcal H/(E Y^d))=O_d(Z^{h-7-6d})\),
so there are \(O_d((1+Z^{h-7-6d})^d)\) choices (d coefficients). By (9) s is a positive divisor of a nonzero integer of polynomial height, giving divisor-many choices.

For fixed e1,e2,s and sign \(\sigma\), the actual basis integers \(u_1,u_2\) satisfy
\[
 e_1u_2-e_2u_1
  =s(u_1w_2-u_2w_1)=\sigma s,\qquad (e_1,e_2)=1.
\]
Their integer solutions form an affine progression of step \((e_1,e_2)\), with at most \(O(1+Z^{10}/E)\ll Z^3\) choices. Also \((u_1,u_2)=1\) by the unimodular basis, and both satisfy \(s\mid b^2u_i+e_i\) since \(q\equiv-b^2\pmod s\). Choose integers \(\mu,\nu\) with \(\mu u_1+\nu u_2=1\). Combining gives a single \(b^2\) residue class modulo s. It is a unit if any actual coprime physical factorization exists. Unit square roots modulo a composite s number at most \(2^{\omega(s)+1}\) (elementary prime-power roots and CRT, including 2-adic factor), and \(B<C\asymp s\) gives O(1) physical b lifts per root. Then c=s-b is fixed. Thus the actual physical rows admitting any such persistent low-height curve are
\[
 \boxed{\ll_\epsilon X^\epsilon
     Z^{17+d\max(0,h-7-6d)}.}                        \tag{10}
\]
This bound counts existence of a low-height curve without requiring that the curve cover the fibre or that a given row have many points. All slopes and signed e/u choices are actual primitive basis data; the auxiliary G is not randomly selected. No assumption of prime physical factors is needed.

For d=4, (7) holds for h<38. Then (10) is \(Z^{17+4\max(0,h-31)+\epsilon}\). With the C3-487 pointwise true-neighbour cap \(Z^\vartheta,\vartheta=335/109\), the total true ordered pair count over these exceptional rows is at most this population times \(Z^{2\vartheta+\epsilon}\), so all \(h\le h_*:=31+(34-17-2\vartheta)/4=31+1183/436=33.7133\ldots\) (with a fixed small spare margin if desired) are controlled at \(Z^{34+\epsilon}\). Thus outside a genuinely admissible exceptional population, every bounded-degree persistent d=4 curve on generic axes must have scaled height \(\gtrsim Z^{h_*-\eta}\). Its ordinary curve cap from §3 is then
\((48-h_*+\eta)/16=0.89293\ldots+O(\eta)\), rather than \(17/16\). For d=5 the same mechanism improves its height from 37 to \(37+(34-17-2\vartheta)/5\approx39.1706\), hence its point cap drops from 23/25 to about 0.834. For d=3 existing height 29 already exceeds the rare-population cutoff \(25+(34-17-2\vartheta)/3\approx28.6177\), so do not claim a new deletion there. Strict margins (7) hold in both d4 and d5 numerical applications.

This is a new averaged height mechanism that really uses second integrality and physical factor shape. It is not yet a new fibre cap because a bounded-cost auxiliary plane-curve cover of the primitive cubic point set is not established. It also does not close generic pair axes or the direct endpoint. Independent internal audit passed Sections 1–4, including sequential division, norm normalization, physical population recovery, and conditional ordinary curve determinant transfer. No uniform cover is asserted.
