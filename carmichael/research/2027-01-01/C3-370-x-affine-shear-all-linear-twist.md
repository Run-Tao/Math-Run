# Shear correlation of the modular angular trace with arbitrary linear twists

January 1, 2027. This strengthens the affine shear correlation lemma in the exact modular parabola note. It allows arbitrary real-interval or residue-progression masks on the angular coordinate after ordinary finite Fourier completion. It does not by itself transfer the full modular parabola estimate to a real parabola.

Let q≥7 be prime, p,k,k' nonzero modulo q. Fix the signed carrier frequencies, and use the same
\[
 J(a,d)=\frac{(A_0-pk'(a-d)^2)(F_0+k a^2)}d,\quad
 F(u,\ell)=q^{-1}\sum_{a\bmod q,\,d\ne0}e_q(J(a,d)+ua+\ell d)
\]
as in the parabolic shear note. The following bound is uniform in j,t,b_0,v,w and the new linear twist λ:
\[
 \boxed{
 \left|\sum_{u,\ell\bmod q} F(u,\ell)\,
       \overline{F(u+j,\ell+t u+b_0)}\,e_q(-\lambda u)\right|
       \ll q\quad\text{if }\lambda\ne0.
 }                                                          \tag{1}
\]
For λ=0, the earlier bound is \(O(q)\) when \(t\notin\{0,\pm1\}\), \(O(q^{3/2})\) when \(t=\pm1\), and the explicit translation formula when t=0. In particular (1) also treats the formerly exceptional shears \(t=0,\pm1\) whenever the new twist is nonzero.

## 1. Orthogonality and a centered cubic Laurent phase

Expanding and summing the full u,ell torus enforces the second d to equal d and the second a to be \(a-td-\lambda\). Thus the correlation in (1) is exactly
\[
 \sum_{a,\,d\ne0}e_q\big(J(a,d)-J(a-td-\lambda,d)
                    -j(a-td-\lambda)-b_0d\big).
 \tag{2}
\]
Put \(A=pkk'\ne0\), \(L=A_0k-pk'F_0\), \(T_1=(A_0k+pk'F_0)/2\). Writing \(B_1=2a-d\) and \(r=a(a-d)=(B_1^2-d^2)/4\), the even polynomial structure of J gives
\[
 J(a,d)=\frac{-A r^2+Lr+A_0F_0}d+T_1 B_1+(L/2)d.
\]
In particular its \(B_1^4\) coefficient is \(-A/(16d)\) and its \(B_1^2\) coefficient is \(Ad/8+L/(4d)\).
Let \(c=td+\lambda\) and take the midpoint coordinate \(B=B_1-c\); the two \(B_1\) values in the difference are \(B+c\) and \(B-c\). Expanding fourth and second differences gives exactly
\[
 J(a,d)-J(a-c,d)
   =-\frac{Ac}{2d}B^3+
       \frac{c}{d}\left(\frac A2(d^2-c^2)+L\right)B
       +2T_1c .
\]
The remaining term \(-j(a-c)-b_0d\) equals
\(-j(B+d-c)/2-b_0d\). Therefore (2) is a complete sum over \(B\bmod q,d\ne0\) with Laurent phase
\[
 -\frac A2(t+\lambda/d)B^3+
 \left((t+\lambda/d)
  \left(\frac A2(1-t^2)d^2-At\lambda d+L-A\lambda^2/2\right)
            -j/2\right)B
 + (2T_1+j/2)(td+\lambda)-(b_0+j/2)d .
 \tag{3}
\]
No finite coefficient has been removed; the final constant term only gives a harmless global phase.

## 2. Newton faces for every nonzero twist

The terms with B=0 in (3) cost at most q, so restrict to the two-dimensional torus B,d≠0. The exponent vectors below are in the order (B,d). For λ≠0 the exponent \((3,-1)\) is always present with coefficient \(-A\lambda/2\ne0\). If \(t\notin\{0,\pm1\}\), the exponents \((3,0),(1,2)\) are also present with nonzero coefficients. The only additional possible exponents, besides 0, are
\[
 (1,1),\ (1,0),\ (1,-1),\ (0,1).
\]
Take the Newton polytope at infinity, including the origin. All faces not containing the origin are nonzero vertices or the following possible binomial edges:
\[
 (3,0)\!-\!(1,2),\quad (3,0)\!-\!(3,-1),\quad
 (3,-1)\!-\!(1,-1),\quad (1,2)\!-\!(0,1).
\]
The last two require their optional endpoint to be present; otherwise the corresponding boundary connects to the origin. The respective determinants of the exponent pairs are, up to sign, 6,3,2,1, all units modulo q. There are no intermediate exponent points on these non-origin edges. Thus simultaneous vanishing of both logarithmic derivatives of any edge Laurent polynomial is impossible on the torus, by the invertible 2×2 exponent matrix. The same statement for vertices is immediate.

If \(t=\pm1\), the exponent \((1,2)\) vanishes, but \((1,1)\) is present with coefficient \(A\lambda(1-3t^2)/2=-A\lambda\ne0\). The non-origin upper edge is now \((3,0)-(1,1)\), with determinant 3, and its possible left edge \((1,1)-(0,1)\) has determinant 1; the other two edges remain the same. If t=0, the exponent \((3,0)\) also vanishes, while \((1,1)\) is present with coefficient \(A\lambda/2\ne0\). The new upper edge \((3,-1)-(1,1)\) has determinant 4, and the possible edges to \((0,1)\) or \((1,-1)\) have the same determinants 1,2. Again all other edges contain the origin. Every exponent pair tested has determinant prime to q≥7. In each case the fixed present vertices together with the origin give full dimension two.

Thus (3) is nondegenerate with respect to its full-dimensional Newton polytope at infinity, in every λ≠0 case. Apply Fu, *Twisted Exponential Sums*, Corollary 0.2 (arXiv:math/0607164v2): the two-dimensional ordinary toric additive sum has magnitude at most \(2!\operatorname{Vol}(\Delta_{\rm Newton})q\). Its volume is absolutely bounded by the displayed finite exponent set. Including B=0 proves (1). For λ=0 the previously proved shear/translation identity applies, avoiding any false claim of Newton nondegeneracy in the exceptional cases.

## 3. Consequence for masked shear correlations

An indicator of an arithmetic progression of distinct residues contained in one representative interval of length q has normalized finite Fourier absolute sum \(O(\log q)\): after multiplying the variable by the inverse step this is the usual interval Dirichlet-kernel bound. A bounded smooth interval cutoff has the same bound (or better). Thus for any such angular mask, any j,b_0 and any \(t\notin\{0,\pm1\}\), the restricted shear correlation with ℓ still summed over the full field is \(O(q\log q)\). At \(t=0,\pm1\), separate the untwisted Fourier coefficient of the mask and its explicit/larger correlation, while all nonzero twists cost \(O(q\log q)\) by (1).

The conclusion does not apply to an arbitrary strip mask on both u and ell: such a mask would require additional Fourier costs or correlations. In particular partitioning a rational real shear of denominator r into r residue classes still incurs a factor r if they are summed absolutely. This note makes no assertion of saving for the generic real conormal strip, but supplies the previously missing rigorous linear-twist estimate needed for any masked affine averaging method.

Two independent internal mathematical cross-checks passed exact orthogonality, all Newton polygon cases including t=0,±1, and Fourier mask scope. This does not prove a real strip transfer.