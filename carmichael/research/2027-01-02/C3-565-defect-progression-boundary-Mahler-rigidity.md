# Boundary-height rigidity for the single-row defect divisor progression

Jan 2. Algebraic incidence lemma conditional on a fixed curve. No determinant cover or count uniform in the short defect variable is claimed.

Use the independently reviewed single-row c-square positive defect projection. Fix positive coprime \(a,b\) with \(ab>1\), \(k>0\), put \(L=a+b,\ Q_0=ab,\ F=a^2+ab+b^2\). Its actual projected \((c,z)\), \(c\asymp C,\ |z|\ll Z_0\) (take \(Z_0\ge1\)) satisfy
\[
D(c)\mid R(z),\quad D(c)=L c+Q_0,\quad
R(z)=L(F+Q_0^2 k)+bQ_0^2 z .
\tag{1}
\]
Here \(c\) positive and coprime to ab, so D is positive and coprime to \(Q_0\), thus coprime to the slope of R. Both coefficient heights and Z_0 are polynomial in X. Assume actual defect interval length \(o(BC)\), hence smaller than every D in the actual dyad (in cap Z_0=Z^1 and \(D\asymp BC=Z^{32}\)). Because \(Q_0\) coprime to LF, the two integer coefficients of R are coprime: their gcd is 1. Thus R is primitive linear and nonzero at every integer z, since \(R(z)\equiv LF\) modulo \(Q_0\).

## 1. Fixed low-boundary-height curve

Suppose the actual points also satisfy a fixed nonzero \(G(c,z)=0\), integer coefficients, fixed bounded degrees \(d_c,d_z\), polynomial height. If \(G(-Q_0/L,z)\) vanishes identically as a polynomial in z, the primitive integer linear polynomial D(c) divides G in \(\mathbb Z[c,z]\) by division over Q and Gauss's lemma. Since D(c)>0 at actual points, remove all such factors without changing the vanishing condition. We use the resulting G for the following statement, so \(G(-Q_0/L,z)\not\equiv0\).

Define the integer boundary polynomial
\[
G_0(z)=L^{d_c}G(-Q_0/L,z)\ne0 .
\]
Every actual point on G has \(D\mid G_0(z)\) by evaluating \(L c\equiv-Q_0\pmod D\), no unit assumption on L needed for that implication. If \(\operatorname{Res}_z(R,G_0)\ne0\), its integer Bezout combination of R,G0 gives \(D\mid \operatorname{Res}\), hence divisor-many choices D, and hence c. For each D, since slope of R is a unit modulo D, (1) fixes z in exactly one class modulo D. The true short defect interval has O(1) representatives (at most one if length<D). Thus \(O_\epsilon(X^\epsilon)\) actual projected \((c,z)\) lie on G in the nonpersistent case, uniformly for bounded degree and polynomial height.

If the resultant vanishes, R is primitive and divides nonzero G0 in \(\mathbb Z[z]\). For a polynomial P define scaled Mahler \(M_{Z_0}(P)=M(P(Z_0 X))\). Multiplicativity and \(M_{Z_0}(Q)\ge1\) for every nonzero integer Q give
\[
M_{Z_0}(G_0)\ge M_{Z_0}(R)=\max(L(F+Q_0^2 k),bQ_0^2 Z_0).
\tag{2}
\]
Define weighted coefficient norm \(H_G=\max_{i,j}|G_{ij}|C^i Z_0^j\). The coefficient formula for G0 gives
\[
\max_j |[z^j]G_0|Z_0^j
\le L^{d_c} H_G \sum_{i=0}^{d_c}(Q_0/(LC))^i.
\]
Here \(Q_0/L\ll A\le C\) in sorted boxes, with fixed dyadic constants, so the sum is bounded by a constant depending only on \(d_c\) and those constants. Jensen and Parseval give \(M_{Z_0}(G_0)\le\sqrt{d_z+1}\max_j |[z^j]G_0|Z_0^j\). Consequently the strict boundary-height inequality
\[
\sqrt{d_z+1}\, L^{d_c} H_G
\sum_{i=0}^{d_c}(Q_0/(LC))^i
<
\max(L(F+Q_0^2 k),bQ_0^2 Z_0)
\tag{3}
\]
excludes the persistent case and yields the divisor-many point bound. This is a quantitative criterion with actual constants, not an asymptotic claim for all curves. In cap \(A=Z^{13},B=Z^{15},C=Z^{17},K=Z^5,Z_0=Z^1\), the RHS is \(Z^{76+o(1)}\), L is \(Z^{15}\), and ratio Q_0/(LC) is \(Z^{-4}\); ignoring fixed constants the threshold for H_G has exponents \(76-15 d_c\), e.g. 61,46,31,16 for \(d_c=1,2,3,4\).

If one wants (3) in terms of the original G before removing factors D, polynomial division controls the weighted norm explicitly. If \(G=D G'\), then for each z coefficient the c-leading coefficient equation and descending recursion
\[
G_{i,j}=L G'_{i-1,j}+Q_0 G'_{i,j}
\]
give \(H_{G'}\le [\sum_{e=0}^{d_c}(Q_0/(LC))^e]H_G/(LC)\). Repeat a bounded number of times. Thus removing D factors costs at most fixed degree constants and reduces the norm by corresponding factors LC. There is no hidden unbounded coefficient division.

## 2. Uniform affine-line rigidity in the (D,E,z) divisor graph at physical cap

Write the same graph as \(D E=R(z)\), with positive integer D and signed integer E. Both D and E are coprime to the slope \(bQ_0^2\), since their product R(z) is. At cap the constant part \(L(F+Q_0^2 k)\asymp Z^{76}\) dominates \(bQ_0^2 z=O(Z^{72})\) uniformly, so \(|E|\asymp Z^{44}\gg Z_0\), and \(D\asymp Z^{32}\gg Z_0\). More generally this conclusion holds whenever the physical lower bounds for D,|E| exceed the defect interval length.

Any affine line in real (D,E,z) coordinates, parametrize by real t, has either its intersection with \(DE=R(z)\) of size at most two (nonzero quadratic in t), or is contained in the quadratic surface. In the latter case the t² coefficient is the product of the directions of D,E, so at least one is zero, i.e. D or E is constant on that line. For two distinct integral points with one constant factor, subtract the product equations: that constant divides the slope times the z difference, hence divides the z difference itself by the coprimality above. Since the short interval is smaller than both absolute factor sizes, the z differences must be zero, and then both factors coincide. Thus EVERY affine line has at most two actual integral projected points in these physical scale assumptions, including lines with rational slopes/parameter spacings. This is stronger than the elementary exclusion of a persistent integer-affine family in z, but still only a line rigidity statement.

## Scope

Both results condition on a given bounded-degree curve or line and actual fixed a,b,k. A determinant or incidence method would have to first cover enough defect points by curves satisfying (3), or by sufficiently few lines; that is not supplied. Generic sporadic defect occupancy may exceed these per-curve bounds. No global exponent, sparse defect progression count, or neighboring-box improvement follows from these rigidity statements alone.

Independent mathematical AI cross-check passed the stated identities and limited architecture scope; no actual global bound or external peer review is claimed.
