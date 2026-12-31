# High reduced minima and arbitrary small integral linear relations among form coefficients

Status: structural unification of the independently audited small diagonal and offdiagonal ratio sectors. Independent AI-assisted mathematical reviewer and root reviewer verified the deterministic proof; external human review pending. It does not assert that generic reduced forms possess a sufficiently small relation.

## 1. Theorem and exact hypotheses

Assume the common integral lattice chart gives a tuple with
    S=[[r,B0/2],[B0/2,C0]], |B0|<=r<=C0,
    H=S-(m/2)J, J=[[0,1],[-1,0]], H integral,
    u^T H w=1, det(u,w)=a,
    4r C0-B0^2=Delta=3m^2+4k, det H=D=m^2+k,
    Q(u)=h b-am-1, Q(w)=h c-am-1, h=ak-m>0.
We count actual tuples only. Assume high reduced minimum r~M, m~M, balanced B,C and chart widths ||u||,||w||<<sqrt A, with sqrt A=o(M), 0<k<<K=M/A and k<2m+1 (so D nonsquare). All parameters have polynomial height in X. These conditions hold on the indicated endpoint ray.

Put n=(r,C0,m,B0). Suppose there exists a primitive nonzero integral relation
    ell=(ell1,ell2,ell3,ell4), n dot ell=0, ||ell||<=L,
with two nonvanishing invariants
    d=ell1 ell2-ell4^2 !=0,
    e=d+ell3^2 !=0.
Assume L^2 K=o(M^2) (in particular, for all sufficiently large boxes 4|d|k<m^2). Then the count of such tuples is
    N_rel <<_epsilon X^epsilon (MK L^4+MA L^5).
The count may overcount multiple qualifying charts or relations. In the endpoint ray X=T^21 with
    A=T^(3-delta), B,C~T^3, M=T^(4+delta/3), K=T^(1+4delta/3),
take small fixed delta>0 and L=T^eta, eta<2delta/15. The exponents are 5+5delta/3+4eta and 7-2delta/3+5eta; both are strictly below 7 for small delta. This is only a restricted high-minimum sector. It includes B0/r=p/q, B0/m=p/q and reduced diagonal ratios with small numerator and denominator (in each case the stated two invariants must be nonzero); their specialized counts can be sharper.

The restrictions d,e!=0 are genuine in this proof; the degenerate relation sectors are not claimed here.

## 2. A uniform finite quadratic-norm tool

We repeatedly use the following elementary fact. An affine binary quadratic equation with integer/rational coefficients of polynomial height, a nondegenerate quadratic part, and nonzero centered constant has O_epsilon(X^epsilon) integral solutions in polynomial-height boxes. To prove it, complete the square over Q, clear polynomial-height denominators, and choose integer linear coordinates with nonzero first square coefficient (one of (1,0),(0,1),(1,1) suffices). For a homogeneous equation A x^2+Bxy+C y^2=N with A N!=0 and discriminant B^2-4AC!=0, rewrite
    (2A x+B y)^2-(B^2-4AC)y^2=4A N !=0.
If the discriminant is a positive square, factor; otherwise extract its squarefree part and use the quadratic number-field norm. For a fixed nonzero polynomial-height norm integer, there are divisor-many integral ideals of that norm in the maximal order (at most two prime ideals over each rational prime). Generators of a fixed principal ideal differ by units, finitely many in imaginary quadratic fields and O(log X) within polynomial-height bounds in both embeddings in real quadratic fields, uniformly because a real quadratic unit of absolute value >1 has an embedding at least the golden ratio. The coordinates after clearing denominators are integers, and the transformations used are injective, so this bounds all original integral solutions. If the centered constant is zero, a nondegenerate binary quadratic equation is either anisotropic (only the center) or splits into two rational lines; we treat the latter separately in every use below.

## 3. Fixing the reduced form: the nondegenerate affine conic

Fix m,k,ell. In variables x=(r,C0,B0) use the quadratic form
    q0(x)=4r C0-B0^2
and its polar form P(x,y)=(q0(x+y)-q0(x)-q0(y))/2. The linear relation reads ell1 r+ell2 C0+ell4 B0=-ell3 m. Its q0-dual vector is
    v0=(ell2/2,ell1/2,-ell4),
since P(x,v0)=ell1 r+ell2 C0+ell4 B0, and q0(v0)=d.
As d!=0, write
    x=(-ell3 m/d)v0+y, P(y,v0)=0.
The restriction of q0 to the rational two-dimensional space v0^perp is nondegenerate: orthogonal decomposition of a nondegenerate form along a nonisotropic vector gives a nondegenerate complement. Thus
    q0(y)=Delta-ell3^2 m^2/d.
The right side is nonzero. Otherwise (ell3^2-3d)m^2=4d k. The left is an integer multiple of m^2 and the right has absolute value <m^2 by the scale condition, so d k=0, contradiction.

This affine conic has divisor-many integer forms by Section 2. Explicitly, eliminate any one coordinate with nonzero coefficient of the original linear relation, using the other two integer variables. Their quadratic part is the nondegenerate restriction above, and the centered constant is nonzero. Clearing denominators and the rational center uses only polynomial-height coefficients. Hence there are O_epsilon(X^epsilon) possible r,B0,C0 for fixed m,k,ell. The same argument covers signs of d and ell3=0.

## 4. Orthogonal quotient, plane covolume, and rank two

For this fixed form, encode the rank-one matrix R=u w^T by the integral vector
    V=(2u1 w1, 2u2 w2, -det(u,w), u1 w2+u2 w1).
The map from V to its rational matrix is the invertible linear map
    R(V)=(1/2)[[V1,V4-V3],[V4+V3,V2]].
It satisfies
    det R(V)=(V1 V2+V3^2-V4^2)/4,
    tr(H^T R(V))=(n dot V)/2.
Hence actual V have det R(V)=0, n dot V=2, and all coordinates O(A).

Let K0=Z^4 intersect n^perp. This primitive rank-three lattice has Euclidean covolume ||n_prim||, where n_prim=n/gcd(n) is the primitive normal. Indeed extend its kernel basis by a vector of height 1 under n_prim dot, forming a unimodular basis; the orthogonal height is 1/||n_prim||. Since actual V exist, gcd(n)|2, so covolume >>M. The primitive ell is in K0 and extends to a lattice basis of K0 (primitivity in Z^4 implies primitivity in K0).

Let pi be the orthogonal projection onto ell^perp. Restricted to n^perp, the lattice pi(K0) has rank two and covolume
    covol(pi(K0))=covol(K0)/||ell|| >> M/||ell||.
To see this, use a K0 basis starting with ell; the volume of its parallelepiped is ||ell|| times the area of the two projected remaining vectors. Projected actual vectors lie in one affine translate of pi(K0) in the plane n dot y=2 inside ell^perp, and have norm O(A). If their affine rank is two, their hull area is O(A^2). Triangulating with all projected lattice points as vertices and using the minimum triangle area of half the covolume gives
    O(1+A^2 ||ell||/M)
distinct projected points.

For each fixed projected point, its integral preimages are V0+t ell, t integer, because ell is primitive. The determinant constraint is a quadratic in t with nonzero leading term det R(ell)=e/4. Thus at most two viable V lift. For a nonzero rank-one integral R(V), choose a nonzero entry and use its divisor pairs to recover the corresponding coordinates of u,w; the other two coordinates are determined by the row/column, giving divisor-many lifts. This proves the rank-two bound. Rank zero is the same. Actual R is nonzero since a>0.

## 5. Rank one: nondegenerate restriction and the exceptional norm

Suppose the projected viable points have affine rank one. Along their rational affine line in pi(K0), choose a primitive lattice direction bar W, and choose W in K0 lifting it. The direction and a lift have polynomial height: differences of viable V are bounded, projection is rational with denominator ||ell||^2, and after choosing a preimage W one may add an integer multiple of ell to make its parallel component at most ||ell||/2. Thus all viable preimages have
    V=V0+t W+j ell, t,j integers of polynomial height.
Indeed projected integer points differ by an integer multiple of bar W, and kernel of pi on Z4 is Z ell; the parameter bounds follow from linear independence of W and ell and Cramer's rule. This is an affine rational two-plane.

Write R'(V)=H^T R(V). For directions in K0 it has trace zero, and det R'(V)=D det R(V). For a trace-zero two-by-two matrix T, det T=-tr(T^2)/2, and the polar determinant on a pair of trace-zero matrices T,U is -tr(TU)/2. We claim that the homogeneous determinant quadratic on span_Q{W,ell} is nondegenerate whenever -De is not a rational square. Suppose it were degenerate. Since the map R' is invertible, there would exist a nonzero rational matrix N in the radical of the restriction, of trace zero and determinant zero. N is rank-one nilpotent. In a rational basis (Nv,v), for any rational v with Nv!=0, N becomes [[0,1],[0,0]]. Orthogonality to R'(ell), using the polar formula, then says the lower-left entry of R'(ell) is zero. This trace-zero upper triangular rational matrix has eigenvalues lambda,-lambda in Q, implying
    -det R'(ell)=lambda^2.
But det R'(ell)=D e/4, contradicting the nonsquare hypothesis. This proves nondegeneracy. Multiplying by the square factor 4 does not affect whether a rational number is a square.

If the hypothesis fails, -De is an integer square. Since D>0, this requires e<0. Let s be the positive squarefree part of -e. If s=1, D would be a square, impossible. Otherwise D=s w0^2 with w0 integer, so
    m^2-s w0^2=-k.
For each fixed ell,k, Section 2 gives divisor-many m. By Section 3 there are divisor-many resulting forms. For each fixed form, the trivial O(A) choices of u and at most one w from its pairing equation suffice (the step length argument given below). Thus this entire exceptional sector is O_epsilon(X^epsilon A K L^4), absorbed in MK L^4 since AK<<M and K>=1 on these boxes.

## 6. Rank one when the restriction is nondegenerate: finite and split conics

The determinant equation on the affine two-plane of Section 5 is a binary quadratic equation in t,j with polynomial-height coefficients and nondegenerate quadratic part. If its centered constant is nonzero, Section 2 gives divisor-many (t,j). Recover actual R(V) and then divisor-many u,w as before. If the centered constant is zero, the equation is anisotropic (only its center) or splits into two rational affine lines.

On each such line the matrix R(V) is affine-linear and determinant is identically zero. All its nonzero matrices have a shared rational row or column direction. Proof: take two nonzero matrices on the line, write them as c1 r1^T,c2 r2^T. The mixed determinant of their affine combination is proportional to det(c1,c2) det(r1,r2), and must vanish. Thus they share one direction, and so do all their affine combinations; if all are proportional, both directions are fixed. For actual u,w, a shared column/row direction forces one original integer vector to be fixed up to sign, because both u and w are primitive (pair=1 and H integral).

For fixed u, the remaining equation (H^T u) dot w=1 has primitive integer normal H^T u. Its integer affine line has step length ||H^T u||. The reduced positive form satisfies Q(z)>=(r/2)||z||^2, so
    ||H^T u|| >= Q(u)/||u|| >= (r/2)||u|| >> M.
As w-width is O(sqrt A)=o(M), only O(1) w occur. For fixed w use H w identically. This proves that a split conic contributes only O(1) viable vector pairs, not a potentially large line of matrices. The possible zero matrix is not an actual tuple. All projected rank-one possibilities therefore have O_epsilon(X^epsilon) viable pairs outside the already counted exceptional norm sector.

## 7. Recovery, summation, and scope

For fixed form, actual pairs recover
    a=det(u,w), h=ak-m,
    b=(Q(u)+am+1)/h, c=(Q(w)+am+1)/h.
Only positive integral valid tuples in the prescribed boxes are kept. The preceding bounds give at most
    O_epsilon(X^epsilon (1+A^2 L/M))
tuples per form outside the exceptional norm sector. There are O(L^4) primitive ell of norm <=L; no equidistribution of ratios is assumed. Sum over m,k and the divisor-many forms of Section 3, adding the Pell exceptional sector:
    N_rel <<_epsilon X^epsilon (MK L^4+K A^2 L^5+AK L^4)
           <<_epsilon X^epsilon (MK L^4+MA L^5).
This gives the claimed endpoint restricted saving. It does not constrain the complementary high-r region where every nondegenerate primitive integer relation has large coefficients, nor the d=0 or e=0 relation sectors. A generic Dirichlet/Siegel relation may have coefficients of order M^(1/3), far beyond L=T^eta with eta<2delta/15; hence no global cover follows.

## 8. Independent audits and dyadic reduced-minimum extension

The theorem in Sections 1–7 was independently hostile-audited with full PASS by two mathematical review lanes and the coordinating reviewer. Both reviewers checked the nonzero centered constant, quotient covolume, trace-zero nilpotent criterion, exceptional Pell count, split-line recovery, and restricted scope.

The same theorem and bound hold without the assumption r~M, for a dyadic viable reduced minimum r~R<=O(M), provided the original balanced hard-box norm estimates Q(u),Q(w)~MA hold. This extension was independently audited with PASS. Indeed reduced positivity gives
    Q(z) >= (r/2) z1^2 +(C0/2) z2^2,
    C0~M^2/R
by the discriminant and reduced inequalities. Hence
    |u1|,|w1| << sqrt(MA/R), |u2|,|w2| << sqrt(AR/M).
The V widths in Section 4 are O(MA/R, AR/M, A, A). The two-dimensional orthogonal projection of the box to the plane n^perp intersect ell^perp has area O(MA^2/R): project the largest coordinate axis (length O(MA/R)), and the perpendicular width supplied by the other three axes is O(A); if that largest axis projects to zero, the area is just O(A^2). The kernel covolume is now ||n_prim||~M^2/R, since C0~M^2/R dominates up to constants. Quotient covolume is therefore ~M^2/(R ||ell||), and their ratio remains O(A^2 ||ell||/M). Thus the rank-two bound is unchanged.

For fixed primitive u, use the actual norm lower bound Q(u)>>MA and the anisotropic vector bound to obtain
    ||H^T u|| >= Q(u)/||u|| >> sqrt(M A R).
The companion diameter is O(sqrt(MA/R)), so their ratio is bounded below by a constant times R>=1, and there are O(1) companion vectors on the affine lattice line (the corresponding fixed-w argument is the same). The trivial number of primitive u choices for the exceptional Pell sector is O(A): if the second-coordinate width is at least a constant of order one, the product of the two widths is O(A); otherwise u2=0 and primitivity leaves only u1=+/-1. Floors and boundary constants are harmless. The affine form norm count, rank-one determinant restriction, Pell exceptional case, and split-line geometry remain exactly as above.

Consequently the same uniform bound MK L^4+MA L^5 holds throughout viable dyadic R under these balanced norm assumptions; summing a dyadic logarithm is absorbed in X^epsilon. This does not alter the lack of a generic small-relation covering theorem.
