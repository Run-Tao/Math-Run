# Triangle row-lattice resultant: stronger universal small-minimum sector

Research note, 31 December 2026. Two independent AI mathematical reviewers and the root reviewer verified the proof; external human review is pending. This strengthens the triangle-coordinate divisor count by fixing a plane-lattice coordinate rather than the original smallest vertex. No generic high-minimum or global endpoint claim.

## 1. Setup and primitive row

Use the unconditional elementary common-form chart and universal triangle from [C3-153](C3-153-unconditional-reduced-form-positive-norm.md) and [C3-155](C3-155-universal-common-lattice-triangle.md). For actual normalized positive pairwise coprime a,b,c with
    k abc = m(ab+bc+ca)+a+b+c,
write a≈A,b≈B,c≈C,m≈M,k≪K=M/A, ABCM³≪X (dyadic constants are harmless). Let Q_form=[r,B0,C0] be its reduced common positive binary form with discriminant −(3m²+4k), and let u,w,v be primitive integer triangle vectors satisfying
    a v=c u−b w,
    det(u,w)=a, det(v,u)=b, det(w,v)=−c,
    Q_form(u)=U_ab≈MAB/C,
    Q_form(w)=U_ac≈MAC/B,
    Q_form(v)=U_bc≈MBC/A.
Assume M dominates sqrt(k), and all three norms≫M by a power on the hard boxes concerned. In particular no second coordinate of a primitive vector can vanish: its norm would then be the reduced leading coefficient r≪M.

Let x=u2,y=w2,z=v2 and n=(z,y,−x). The integer row n is primitive, because any common divisor of x,y,z divides each pair determinant a,b,c, whose common gcd is one. It gives the exact plane relation
    n·(a,b,c)=0.
For r≤R≪M, completing the square in the reduced binary form gives the coordinate bounds
    |x|≪sqrt(ABR/(MC)), |y|≪sqrt(ACR/(MB)), |z|≪sqrt(BCR/(MA)).
Let H0=sqrt(ABC R/M), so the respective widths are X1=H0/C, Y1=H0/B, Z1=H0/A. The three weighted widths C X1,B Y1,A Z1 all equal H0. All row coordinates are nonzero in this sector.

## 2. Fix the primitive plane row and k

For a fixed row n, let Λ_n={v∈Z³:n·v=0}, a saturated rank-two lattice. Its Euclidean covolume in its plane is ||n||, since n primitive and any integer vector with dot product one with n has perpendicular height 1/||n||; a basis of the kernel together with that vector is an integral unimodular basis.

Use the real diagonal scaling T=diag(1/A,1/B,1/C). The covolume of TΛ_n is
    D_n = ||(A z,B y,−C x)||/(ABC).
Indeed the cross product of a lattice basis equals ±n, and under T it transforms by det(T) T^(−T).

Choose a shortest nonzero vector e' of TΛ_n, which is primitive. Extend e' to a lattice basis (e',f'), then adjust f' by integer multiples of e' so its parallel projection onto e' has magnitude at most ||e'||/2. Its perpendicular component has length D_n/||e'||. Since ||f'||≥||e'||, this implies
    ||e'||² ≤ (2/sqrt(3)) D_n.
Thus both e',f' have polynomial height in the sense that their unscaled integer vectors e=T^−1e', f=T^−1f' have polynomially bounded coordinates: e' has the displayed upper bound and a lower bound ≫X^−O(1) from nonzero integer e, and ||f'||≤||e'||/2+D_n/||e'||. All scales and row coordinates have polynomial height.

Write each actual original triple (a,b,c)=s e+t f with integer s,t. The scaled original vector T(a,b,c) has bounded norm. By taking its area with e',
    |t| D_n ≤ ||e'||·||T(a,b,c)||,
giving |t|≪D_n^−1/2. The other coordinate s is polynomially bounded as well (area with f' gives a bound, and D_n has inverse-polynomial lower bound). There are O(1+D_n^−1/2) possible t.

For t=0, the primitive original triple lies along primitive e, so s=±1 and there are at most two original triples. This uses pairwise coprimality of a,b,c, hence gcd(a,b,c)=1.

## 3. Fixed nonzero t: a resultant without exceptional parameter

Fix n,k,t≠0, and the chosen lattice basis. As s varies, define integer linear polynomials a(s),b(s),c(s) from s e+t f. Put
    Q(s)=a(s)b(s)+b(s)c(s)+c(s)a(s),
    G(s)=k a(s)b(s)c(s)−a(s)−b(s)−c(s).
Actual tuples give Q(s)>0 and Q(s)|G(s).

Consider the real quadratic form q_3(a,b,c)=ab+bc+ca. It has signature (1,2), and the plane n⊥ contains an actual positive triple with q_3>0. Its restriction to this plane is nondegenerate of signature (1,1): the orthogonal complement of a positive vector for q_3 is negative definite; choose the other independent plane direction in this complement. Consequently Q(s) is nonconstant with all its roots real. Specifically, if q_3(e)≠0, its discriminant is strictly positive for t≠0 (binary restriction indefinite). If q_3(e)=0, the mixed term q_3(e,f) is nonzero by nondegeneracy, so Q(s) is a nonconstant linear polynomial with one real root.

At any such root, the real vector (a(s),b(s),c(s)) is nonzero since e,f independent and t≠0. If one coordinate is zero, q_3=0 implies a second coordinate zero, so the product abc vanishes and the sum S=a+b+c is nonzero. Otherwise the coordinates cannot all have the same sign. Relabel two of the same sign as a,b, so c=−ab/(a+b). Then
    abc=−a²b²/(a+b),   S=(a²+ab+b²)/(a+b).
These have strictly opposite sign. Since k>0, G=kabc−S is nonzero in either case.

Thus Q,G have no common complex root (all Q roots are real), so their univariate resultant Res_s(Q,G) is a nonzero integer. Its height is polynomial in X, since fixed degrees and integer coefficients from e,f,t,k are all of polynomial height. By the standard Sylvester-adjugate Bezout identity, this resultant is an integer-polynomial combination of Q,G. Hence every actual positive Q(s) divides its fixed nonzero value. There are O_eps(X^eps) possible Q(s), each permitting at most two integer s because Q is nonconstant of degree≤2.

For every s, a,b,c are determined, and m=G(s)/Q(s) determined. No primality or sign filtering is required in the upper count besides the positivity that ensures the plane contains a positive vector. There is no exceptional t to remove: the real-null-cone sign argument rules out all common roots uniformly. If a fixed row has no actual tuple, it contributes nothing.

Therefore for each fixed (n,k) we have
    # actual tuples ≪_eps X^eps (1+sqrt(ABC/||(Az,By,−Cx)||)).

## 4. Sum over row widths

The number of signed integer rows with nonzero coordinates in the width boxes is O(X1Y1Z1); if a width is too small there are no such rows, and otherwise the constants absorb floors. For these rows
    ||(Az,By,−Cx)|| ≥ A |z| .
Summing first over z,
    Σ_{rows} ||(Az,By,−Cx)||^−1/2
       ≪ X1 Y1 A^−1/2 sqrt(Z1)
       = X1 Y1 Z1 / sqrt(H0).
This proof needs no full-width-row approximation and includes all smaller rows. The bound holds over all nonzero-coordinate rows, and dropping the primal row gcd constraint only enlarges it.

With O(K) choices of k (or O(1+K), with K≳1 on occupied boxes), the total for r≤R is
    N ≪_eps X^eps K X1 Y1 Z1 (1+sqrt(ABC/H0)).
Here X1Y1Z1=H0³/(ABC)=sqrt(ABC)(R/M)^(3/2). As R≪M and ABC grows, the second term dominates up to constants. Equivalently
    N ≪_eps X^eps (M/A)(ABC)^(3/4)(R/M)^(5/4).
The new prefactor and power of R/M improve the earlier [C3-157](C3-157-triangle-reduced-minimum-gap-count.md) bound M sqrt(ABC)(R/M)^(3/2) near the relevant upper cutoff for the reduced-minimum regime. Both bounds may be minimized; no need to claim domination on every box.

The endpoint size M(ABC)^(1/3) follows when
    R ≤ M A^(4/5)(ABC)^−1/3.
In the T35 critical scales A=T^4,B=C=T^5,M=T^7, ABC=T^14, the reduced-minimum exponent cutoff is 7+16/5−14/3=83/15, versus 49/9 for the former triangle bound. In the balanced T21 scales A=B=C=T^3,M=T^4, it is 4+12/5−3=17/5, versus 3. Shrinking the cutoff by a fixed power gives a strict endpoint power margin; equality gives endpoint plus epsilon.

## 5. Exact scope

The result is unconditional for all actual tuples admitting the stated hard-box norm widths and nonzero row coordinates. It uses no fundamental discriminant, common ideal class, conductor, bounded-prime-factor, or auxiliary random distribution assumptions. It is a local reduced-minimum sector theorem, not a claim that generic r≈M falls in the cutoff. The generic high-minimum sector remains open.

## Formal algebra verification

[C3TriangleAlgebra.lean](C3TriangleAlgebra.lean) contains eight universal integer polynomial identities for the triangle inertia, null-cone identities, plane discriminant, and rational-line resultant, kernel-checked using Lean 4.19.0 with Std, exit code 0 and no `sorry`. The real sign arguments, geometric lattice count and analytic divisor bounds are proved in the mathematical text; they are not asserted to be formally verified by this file.
