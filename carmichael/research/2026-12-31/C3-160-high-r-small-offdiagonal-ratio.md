# A high-minimum sector with small reduced offdiagonal ratio

Status: two restricted unconditional theorems independently AI-audited (PASS); external human review pending. It is complementary to small reduced minimum bounds. It does not prove any global exponent improvement or endpoint estimate.

## 1. Statement and hypotheses

Use the common integral lattice chart of C3-153 (or the more restricted ideal-class chart where applicable). Thus every tuple under consideration has integer vectors u,w in Z^2, a reduced integral positive definite symmetric form
    S=[[r,B0/2],[B0/2,C0]], |B0|<=r<=C0,
and integer pairing matrix H=S-(m/2)J, J=[[0,1],[-1,0]], such that
    u^T H w=1, det(u,w)=a,
    4r C0-B0^2=Delta=3m^2+4k,
    Q(u)=h b-am-1, Q(w)=h c-am-1, h=ak-m>0.
Here Q(z)=z^T S z. In particular u,w are primitive because H has integer entries and the pairing equals 1. Assume the normalization is valid for the tuples being counted. The recovery formulas below only need the displayed identities.

Assume dyadic balanced b,c (B comparable to C) and high reduced minimum r comparable to M, with m~M, a~A, k<<K=M/A and K<2m+1 (so m^2+k is not a square). Also assume sqrt(A)=o(M), as on the endpoint ray. Then C0~M from the discriminant and reduced inequalities, and Q(u),Q(w) << MA by the actual norm identities. Equivalently, for the proof one may assume the chart's width bounds ||u||,||w|| << sqrt(A); these follow from Q(u),Q(w) << MA and Q>= (r/2)||.||^2.

Consider the sector in which the reduced ratio B0/r has reduced denominator at most Q0:
    B0/r=p/q, gcd(p,q)=1, |p|<=q<=Q0, q>=1.
The ratio 0 is represented by p=0,q=1. The bound is
    N_ratio <<_epsilon X^epsilon (MK Q0^2+MA Q0^5).
It applies to the actual tuples admitting such a reduced chart; if several reduced charts exist, we may overcount all of them.

On the endpoint live ray X=T^21,
    A=T^(3-delta), B,C~T^3, M=T^(4+delta/3), K=T^(1+4delta/3),
take fixed sufficiently small delta>0, Q0=T^eta with eta<2delta/15. Then the exponents of these two terms are 5+5delta/3+2eta and 7-2delta/3+5eta respectively, both strictly below 7. This gives a restricted strict endpoint count on the high-minimum small-offdiagonal-ratio sector. B0=0 is the simplest subcase. It is not a claim that a generic ratio has small reduced denominator.

## 2. Fixing each reduced form

Fix m,k,p,q. Write r=gq, B0=gp. Then
    Delta=g(4q C0-g p^2).
Since Delta>0 is a polynomial-height integer, g has O_epsilon(X^epsilon) choices (positive divisors). For each g, r,B0,C0 are determined, subject to the required integrality/reduced conditions. In particular
    g~M/q, D0=Delta/g~Mq.
This is why the following plane has covolume at least order M, rather than merely M/q.

## 3. Projection to a plane and the rank-one cone

Use the injective integral coordinate change
    u'=(2q u1+p u2,u2), w'=(2q w1+p w2,w2).
Define
    X1=u1' w1', Y1=u2' w2', A1=det(u',w')=2q a,
    Z1=u1' w2'+u2' w1'.
The pair equation becomes, on multiplying by 4q,
    g X1+D0 Y1-m A1=4q.
This follows by completing the square in Q: its symmetric pairing is
    u^T S w = g X1/(4q)+(C0-gp^2/(4q))Y1.
The skew part is -ma/2. Also
    Z1^2=A1^2+4 X1 Y1,
which is the determinant-zero relation for the rank-one matrix
    R1=u' w'^T=[[X1,(Z1+A1)/2],[(Z1-A1)/2,Y1]].

The balanced high-r widths and |p|<=q give
    |X1|<<q^2 A, |Y1|<<A, |A1|<<q A.
For the affine integer plane P of the first equation, the gcd of the normal (g,D0,-m) divides 4q, since there is an integer solution. Its primitive normal has length at least D0/(4q)>>M. The lattice of integer points on the parallel plane through zero has Euclidean covolume exactly the length of this primitive normal: extend the primitive normal map Z^3 -> Z to one integer vector of height one; together with a basis of the kernel the resulting parallelepiped has determinant 1, and its perpendicular height is the reciprocal of the normal length. This proves the covolume formula.

If the viable projected points (X1,Y1,A1) have affine rank two, their convex hull area is O(q^3 A^2). Indeed the area is bounded by the sum of its three coordinate projection areas, and each projection lies in a corresponding rectangle with the displayed widths. Triangulate the hull including all viable lattice points as vertices (subdivide further for interior or collinear boundary points). Every nondegenerate lattice triangle has area at least half the lattice covolume; the number of triangles is at least N-2 if there are N distinct points. Hence there are O(1+q^3 A^2/M) projected points. For each, at most two Z1 lift. For a nonzero rank-one integral R1, choose any one nonzero entry. Its integer factor pairs are divisor-many; each chosen factor pair fixes the corresponding coordinates of u',w', and the other coordinates are determined by the same row/column. Thus there are O_epsilon(X^epsilon) possible original vector pairs, because the coordinate change is injective and every relevant integer has polynomial height.

## 4. Rank one and rank zero (no divisibility exception)

Rank zero gives O(1) projected points and the same divisor lifting.

In rank one, parameterize the affine line of projected points by an integer t along a primitive integral nonzero direction (x,y,a1). Such a parameter is integer for every integer point because the coordinates of the direction have gcd one. All parameters and line coefficients have polynomial height (choose a viable anchor and a primitive difference of two viable points). The leading coefficient in the quadratic constraint Z1^2 is
    L=a1^2+4xy.
It cannot vanish: the plane direction gives g x+D0 y=m a1, so L=0 would imply
    (g x+D0 y)^2+4m^2 xy=0.
If y=0 this forces x=a1=0, contradiction. Otherwise x/y would be a rational root of a binary quadratic whose discriminant is
    (2gD0+4m^2)^2-4g^2 D0^2
      =16m^2(Delta+m^2)=64m^2(m^2+k).
It is nonsquare since 0<k<2m+1. Thus L!=0.

Along the line the remaining constraint has form Z1^2=L t^2+P t+Q. If P^2-4LQ !=0, rewrite it as
    (2Lt+P)^2-4L Z1^2=P^2-4LQ.
Uniformly in the polynomial-height integer coefficients and parameter bounds, there are O_epsilon(X^epsilon) solutions. For positive square L this is a difference-of-squares factorization. Otherwise extract the squarefree part of L and use the norm equation in the associated real or imaginary quadratic field: a nonzero norm of polynomial height has divisor-many ideals (at most two prime ideals over a rational prime), and generators of a fixed principal ideal differ by units. In an imaginary quadratic field the number of units is bounded; in a real field the number fitting polynomial-height bounds in both embeddings is O(log X) uniformly since a real quadratic unit of absolute value >1 has value at least the golden ratio in one embedding. This handles arbitrary sign and nonsquare L, including square factors. The finite divisor lifting from Section 3 completes this case.

If P^2-4LQ=0, then Z1^2=L(t+P/(2L))^2. Apart from at most one zero-root point, rational/integer solutions require L a positive square, and split into the two affine branches Z1=+/-sqrt(L)(t+P/(2L)). On each branch the matrix R1 is affine-linear in t and has determinant identically zero. All its nonzero matrices have a fixed rational column or row direction. To prove this, take two nonzero matrices on the line, write them as c_1 r_1^T and c_2 r_2^T. The determinant of their affine combination has mixed term proportional to det(c_1,c_2)det(r_1,r_2), which must vanish identically. Thus they share one direction, and their entire affine line shares it. If the line consists of proportional matrices, both directions are fixed. This applies separately to either branch; actual matrices are nonzero because A1=2qa>0.

After the invertible rational coordinate change, the corresponding original u or w therefore has a fixed rational direction. Primitivity forces it to be a fixed primitive vector up to sign. For fixed u, the integer equation u^T H w=1 has primitive normal H^T u, so its integer solutions, if any, form an affine lattice line of step length ||H^T u||. Moreover
    ||H^T u|| >= Q(u)/||u|| >= (r/2)||u|| >> M.
The last inequality uses r~M and nonzero integer u. Since the w-width is O(sqrt(A))=o(M), only O(1) w occur. Fixed w is identical using H w. Thus the degenerate branches are harmless. This completes the rank-one case without assuming any generic distribution.

## 5. Sum and scope

For each fixed m,k,p,q and each possible g, the preceding arguments bound actual vector pairs by
    O_epsilon(X^epsilon (1+q^3 A^2/M)).
The positive tuple is recovered, if valid, by a=det(u,w), h=ak-m, b=(Q(u)+am+1)/h, c=(Q(w)+am+1)/h. Each is determined; discard any nonintegral or out-of-box values.

There are O(q) possible p at each q, O(Q0^2) pairs total. Summing the q^3 term costs O(Q0^5). With MK outer choices of m,k, the bound is
    O_epsilon(X^epsilon MK (Q0^2+Q0^5 A^2/M))
       <= O_epsilon(X^epsilon (MK Q0^2+MA Q0^5)).
This proves the stated restriction using the independently audited common integral lattice chart. The argument is a variant of the earlier exact reduced-diagonal-ratio projection, but the arithmetic sector here is small reduced B0/r, not small reduced C0/r. A small B0/r does not force C0/r to have bounded reduced numerator and denominator: even B0=0 permits arbitrary divisor ratios C0/r of Delta/4. It is complementary to small-minimum pruning when r~M. No claim of generic or global saving is made.


## 6. Independently audited stronger variant: small reduced B0/m

This variant and the B0/r theorem were independently hostile-audited with PASS. Assume additionally 0<k<m (true on the stated endpoint ray). Consider |B0|/m with reduced signed ratio B0/m=p/q, |p|<=q<=Q0. The reduced inequalities give 3r^2<=Delta=3m^2+4k<(3(m+1)^2), so integer r<=m. Thus |B0|<=m. Equality is impossible: it would force r=m and Delta=4mC0-m^2, hence m(C0-m)=k with 0<k<m. Therefore d0=q^2-p^2>0.

For fixed m,k,p,q, B0 is determined and 4r C0=Delta+B0^2, so divisor-many forms occur. Original coordinates give X1=u1w1,Y1=u2w2,A1=det(u,w),Z1=cross sum. Set A2=q A1-p Z1. Then
    2q r X1+2q C0 Y1-m A2=2q,
    (d0 Z1-p A2)^2=q^2(A2^2+4d0 X1Y1).
The second identity follows by substituting A1=(A2+p Z1)/q into Z1^2=A1^2+4X1Y1. The plane normal gcd divides 2q, hence covolume >>M. The widths are X1,Y1=O(A), A2=O(qA), giving convex-hull area O(q A^2), and rank-two projected count O(1+q A^2/M). For each projected point there are at most two Z1 from the second identity, then A1 is determined; lift by divisor pairs as above.

For rank one, the null condition along direction (x,y,a2) would give
    q^2(r x+C0 y)^2+d0 m^2 xy=0.
Its discriminant in x/y, after dropping an overall square factor, is d0 m^2(4q^2 r C0+d0 m^2)=4q^2 m^2 d0(m^2+k), using B0=m p/q. Thus it is nonsquare unless d0(m^2+k) is square. In the nonsquare case the same nondegenerate Pell and degenerate affine rank-one line argument applies: the left coordinate d0 Z1-p A2 is affine along a zero-discriminant branch, so Z1 and A1, and hence the original rank-one matrix, are affine-linear.

If d0(m^2+k) is square, the squarefree part s0 of d0 is greater than 1 because m^2+k is nonsquare. Then m^2-s0 w^2=-k for integer w. Fixing p,q,k gives divisor-many m by the uniform quadratic norm count. For every resulting form, trivial O(A) choices of u and at most one w along its pairing line suffice. The exceptional sector costs O_epsilon(X^epsilon AK Q0^2), absorbed in the first main term.

Summing over p,q in the nonexceptional sector gives
    N_(B/m) <<_epsilon X^epsilon (MK Q0^2+MA Q0^3).
On the same live ray this is strict below T^7 for eta<2delta/9. Both variants are restricted arithmetic sectors, neither a generic count. The B/m proof was independently checked including the exceptional squarefree norm case and zero-discriminant affine-lift case; the difference of discriminants under harmless square factors does not affect the conclusion.
