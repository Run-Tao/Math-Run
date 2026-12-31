# C3-118: Reduced Gram diagonal ratios of small height

**Status:** independently AI-reviewed restricted critical-wing lemma, 31 December 2026. This extends the equal-diagonal case to all small reduced rational ratios. It does not cover the generic well-rounded sector.

## Statement and chart

Use the oriented reduced quotient Gram basis in [Antigravity R4 Track B, Theorem 3](https://github.com/Run-Tao/Math-Run/blob/2ef27839f1644de206d72cc9631b27a220706295/carmichael/research/antigravity_r4/Antigravity-R4-TrackB-OrderGram.md). In the critical \(X=T^{35}\) box, after the skew-lattice exclusions, write
\[
 S=\begin{pmatrix}2q_1&B\\B&2q_2\end{pmatrix},\quad
 M=\begin{pmatrix}q_2&(m-B)/2\\-(m+B)/2&q_1\end{pmatrix},
\]
\[
 D=\det M=m^2+k,\quad 4q_1q_2-B^2=3m^2+4k.
\]
The projected physical vectors \(x=u_b,\ y=u_c\) are primitive, \(a=\det(x,y)>0,\ x^\top My=-1,\ x^\top Mx=V,\ y^\top My=U\). For sufficiently small fixed \(\eta>0\) in the retained well-rounded region, \(\|x\|,\|y\|\ll T^{2+O(\eta)}\), eigenvalues of \(\operatorname{Sym}M\) are \(\gg T^{7-O(\eta)}\), entries of \(M\) are \(O(T^{7+O(\eta)})\). We use precisely these chart hypotheses.

Suppose \(q_1=gu,q_2=gv\) with positive coprime \(u,v\le T^\delta\), and \(\delta<1/3\) fixed. The corresponding actual tuples number
\[
 O_\varepsilon(T^{11+3\delta+O(\eta)+\varepsilon}+T^{7+2\delta+O(\eta)+\varepsilon}),
\]
hence strictly power sparse for \(\eta\) sufficiently small in terms of \(\delta\). The equal diagonal \(q_1=q_2\) is the case \(u=v=1\). This estimate is stable in a sufficiently small open logarithmic neighborhood of the critical scale.

## Proof

For a fixed \(M\), put
\[
 A_1=\det(x,y),\ Z=x_1y_2+x_2y_1,\ X_1=x_1y_1,\ Y_1=x_2y_2,
 \quad S'=vX_1+uY_1,\quad W'=vX_1-uY_1.
\]
The exact pairing equation gives the affine plane
\[
 2gS'+mA_1-BZ=-2,
\]
and rank one gives
\[
 (W')^2=(S')^2+uv A_1^2-uv Z^2.
\]
All projected \(A_1,Z\) have size \(O(T^{4+O(\eta)})\), \(S'\) size \(O(T^{4+\delta+O(\eta)})\). The occupied affine plane has lattice covolume \(\|(2g,m,-B)\|/\gcd(2g,m,B)\gg T^{7-O(\eta)}\), since the coefficient gcd divides 2. If the distinct projected integer points span the plane, triangulate their convex hull with all points as vertices; each nondegenerate triangle has area at least half the covolume. The diameter and area bounds give \(O(T^{1+\delta+O(\eta)})\) projections, each with at most two lifts \(W'\). Rank zero contributes at most a constant.

For projections on an affine line choose an actual anchor and primitive integer direction \((S'_1,A_{1,1},Z_1)\), with integral line parameter \(n\); all heights polynomial. A null direction for the quadratic form \(S'^2+uv A_1^2-uv Z^2\) in the homogeneous plane would, upon eliminating \(S'\), have discriminant \(64g^2uvD\) for the ratio \(A_{1,1}/Z_1\). If \(Z_1=0\) there is no nontrivial null direction because the coefficients of the remaining positive squares are positive. Thus if \(uvD\) is nonsquare, the line equation \((W')^2=\ell n^2+d n+e\) has \(\ell\ne0\).

For \(d^2-4\ell e\ne0\), complete the square:
\[
 (2\ell n+d)^2-4\ell (W')^2=d^2-4\ell e.
\]
The right side is a fixed nonzero integer of polynomial height. If \(\ell\) is a positive square, difference-of-squares divisor counting applies. Otherwise use the quadratic field \(\mathbb Q(\sqrt\ell)\) and the algebraic integer \(2\ell n+d+2W'\sqrt\ell\), of the prescribed nonzero norm. Its principal ideal divides the norm ideal, hence there are divisor-many possibilities uniformly (at most two primes above each rational prime). The imaginary-quadratic unit group has bounded size. In the real-quadratic case, the ratio of absolute values of successive distinct units is bounded below by the golden ratio, by the integral quadratic minimal polynomial of a nontrivial unit. Polynomial upper/lower heights of both conjugates then allow only \(O(\log T)\) generators per ideal. Consequently the line has \(O_\varepsilon(T^\varepsilon)\) solutions uniformly. The same norm argument will be used below.

For \(d^2-4\ell e=0\), either only the double-root value \(2\ell n+d=W'=0\) occurs or \(\ell\) is a positive integer square and \(W'\) lies on one of two affine rational lines. Recover \(X_1=(S'+W')/(2v),Y_1=(S'-W')/(2u),x_1y_2=(Z+A_1)/2,x_2y_1=(Z-A_1)/2\). Each resulting affine line is contained in the rank-one cone. Any such line has a common left or right projective factor: determinant of each linear combination of two outer products is proportional to the product of their two wedge determinants. Primitivity fixes the common factor up to sign. For fixed \(x\), \(\gcd(M^\top x)=1\) by pairing \(-1\); the integer \(y\)'s lie on a lattice line of step \(\|M^\top x\|\gg T^{7-O(\eta)}\|x\|\gg T^{2+O(\eta)}\), using positive definiteness of the symmetric part. At most one such \(y\) lies in its box. The other factor is symmetric. Each rank-one integer matrix determines primitive \(x,y\) up to simultaneous sign. With fixed \(M\), this determines \(a,h=ak-m,b=(U+am+1)/h,c=(V+am+1)/h\); hence the tuples counted per matrix are bounded. This proves the per-\(M\) bound when \(uvD\) is nonsquare.

For fixed \(u,v,m,k\), count \(g,B\) using
\[
 (2g)^2uv-B^2=3m^2+4k>0.
\]
If \(uv\) is square this is a difference of squares; otherwise the same uniform quadratic norm argument gives divisor-many \(g,B\) (polynomial heights). There are \(T^{2\delta}\) choices of \(u,v\), \(O(T^{10})\) of \(m,k\), so the non-null contribution is \(O_\varepsilon(T^{11+3\delta+O(\eta)+\varepsilon})\).

In the remaining case \(uvD\) is square. Let \(d_{\rm sf}\) be the squarefree part of \(uv\). Since \(m^2<D=m^2+k<(m+1)^2\) here, \(D\) is nonsquare, so \(d_{\rm sf}>1\); then \(D=d_{\rm sf}L^2\). For fixed \(u,v,k\), the equation
\[
 m^2-d_{\rm sf}L^2=-k\ne0
\]
has divisor-many \(m,L\) by exactly the same norm counting. Thus there are only \(O_\varepsilon(T^{3+2\delta+\varepsilon})\) choices of \(u,v,m,k\) in this branch, and divisor-many \(g,B\) per choice. A trivial \(O(T^{4+O(\eta)})\) per-\(M\) bound suffices: choose primitive \(x\) and use the large lattice step from the fixed-\(x\) pairing to fix \(y\). Total \(O_\varepsilon(T^{7+2\delta+O(\eta)+\varepsilon})\), giving the theorem.

## Limitations

The proof only treats reduced diagonal ratios of small numerator and denominator. It does not bound generic unequal-diagonal matrices or give a global \(C_3(X)\) exponent. The line degeneracy, possible null direction and varying quadratic fields have all been included in the independent checks; no full analytic Lean proof or external human review is claimed.
