# Exact W-unit descent and a relaxed slope-occupancy obstruction

Research note, 31 December 2026. Independently AI-audited PASS by a mathematical reviewer and the root reviewer; external human review pending. This note concerns the common primitive row plane and does not prove or disprove the Carmichael endpoint. It identifies exactly what the W-adic congruence can and cannot provide on its own.

## 1. Unit descent

Use a primitive nonzero row (x,y,z), with az=cx−by and a,b,c positive, and the notation Q=ab+bc+ca, S=a+b+c, P=abc, C0=az²+by²+cx², C1=b²y²+c²x²−bcxy, W=(x+z)²+(x+z)(y−z)+(y−z)²>0. On the saturated plane lattice Lambda, C0 Q−S C1=W P. At actual integer solutions rQ−kC1=W, kP−mQ=S, we have Wm+Sr=kC0.

Let d be a divisor of W all of whose prime factors are good: for each p|d, p does not divide 6 disc(Q), and the linear form S does not vanish identically on the plane modulo p. Assume gcd(k,d)=1. In the plane lattice basis,
 det(S,C0)=−(x+y)(x+z)(y−z)
 up to orientation. This follows from (S_vector cross C0_vector) dot (z,y,−x), with S_vector=(1,1,1), C0_vector=(z²,y²,x²). Every factor of this determinant is a unit modulo each such p: put u=x+z,v=y−z, so W=u²+uv+v², and p|W; if any of u,v,u+v is zero modulo p, then both u,v are zero modulo p. But that would make the primitive plane normal proportional to (1,1,1) modulo p, and S would vanish on the plane. Thus (S,C0) is invertible as a pair of linear forms modulo d, including all prime powers.

Choose the canonical residue U in [0,d) with U≡r k^{-1} mod d. The actual point lies on
 Lambda_U={w in Lambda: C0(w)−U S(w)≡0 mod d},
 a sublattice of exact index d. From Q(−S_t,S_s)=−W in any oriented primitive plane basis, and S primitive at each good prime, we have Q≡S L and C1≡C0 L modulo d as polynomial identities, for a suitable linear form L modulo d (construct locally and combine by CRT). Indeed use coordinates sigma=S, tau independent over Z_p: the tau² coefficient of Q is −W times a unit, and cancel sigma from C0 Q−S C1=W P. Therefore the quadratic form
 C1'=(C1−U Q)/d
 is integral in any integral basis of Lambda_U. This is coefficientwise integrality: after substitution of a lattice basis, the linear form C0−U S has all coefficients divisible by d, and C1−UQ≡L(C0−US) modulo d.

Write r=kU+d j, with j an integer. The exact equation becomes
 j Q−k C1'=W/d.
The original pencil rQ−kC1 on Lambda and the new pencil jQ−kC1' on Lambda_U have exactly the same binary discriminant: change to a sublattice basis of determinant d multiplies the discriminant by d², division of the quadratic form by d cancels that factor.

In the generic special case d=W and gcd(k,W)=1, this is a primitive integer binary form representing 1:
 jQ−kC1'=1.
In particular gcd(j,k)=1, and when the form is indefinite it is properly equivalent to a form of leading coefficient 1 (extend the primitive representing vector to an oriented integral basis). In the balanced high-minimum scales W~A, k~M/A, r~M, we also have |j|≪k. This is an exact class/representation restriction, not an independent random congruence. There are W possible U labels, and no sufficient bound on their actual occupancy by this unit equation is established.

## 2. Why lattice minima and the W-congruence alone cannot bound slope occupancy

We give infinitely many primitive rows with W a good prime p for which all but o(p) of the p possible U labels contain pairwise coprime, comparable positive triples. Even the exact linear equation Wm+Sr=kC0 with positive r,m on the balanced scales can be imposed on those relaxed points, without imposing the unit equation. This is not a counterexample consisting of actual normal tuples.

Fix any sufficiently small eta with 0<eta<1/4. We first establish a uniform statement for a prime W=p row with all three row coordinates nonzero, comparable to sqrt(p) up to fixed bounding constants, and a Euclidean ball in its physical plane of radius c p and center O(p), contained in [p,2p]^3. Assume p is good. The lattice Lambda in physical R³ has covolume ||(z,y,−x)||~sqrt(p). For each U modulo p, Lambda_U has index p and covolume ~p^(3/2).

A nonzero physical lattice vector of length at most R=p^(1/2+eta)<p belongs to at most one of the sublattices Lambda_U. Indeed (S,C0) is invertible modulo p on Lambda/p Lambda. If S(w)≠0 modulo p, there is exactly one U; if S(w)=0 and C0(w)≠0 there is none; if both vanish then w belongs to p Lambda, which is impossible for a nonzero vector of Euclidean length <p. The total number of such vectors is O(1+R+R²/sqrt(p))=O(p^(1/2+2eta)). To see this, apply the elementary rank-two lattice box bound in terms of successive minima lambda_1,lambda_2: the count in radius R is O((1+R/lambda_1)(1+R/lambda_2)), with lambda_1≥1 and lambda_1 lambda_2 comparable to covolume. Thus all but O(p^(1/2+2eta)) of the U labels have lambda_1(Lambda_U)>R. For them Minkowski's second theorem gives
 lambda_2(Lambda_U)≪p^(3/2)/R=p^(1−eta).
A reduced integral basis of a two-dimensional Euclidean lattice has both vector lengths O(lambda_2). Choose such a physical basis g1,g2 of Lambda_U. Every ball of radius c p in the plane contains the image under b1 g1+b2 g2 of a translated coordinate square with side length H≫p^eta: take the real coefficient coordinates of the ball center, and perturb each by at most c p/(10 max(||g1||,||g2||)). Those coefficient coordinates and H can be restricted to polynomial height in p, for example by the adjugate estimate for the inverse of a two-dimensional basis of determinant ~p^(3/2).

We now find a pair of integer coefficients (b1,b2) in this square whose physical triple (a,b,c) is pairwise coprime. This addresses all primes, rather than just primitivity of the coefficient pair.

First impose gcd(b1,b2)=1. Then the physical gcd of a,b,c divides p, since Lambda_U has index p in the saturated plane lattice: in any primitive Lambda basis, the change-of-basis matrix has integer determinant ±p, and its adjugate shows an original coefficient common divisor must divide p times gcd(b1,b2). Because the plane is saturated, physical gcd equals original coefficient gcd. Exclude physical points in p Lambda; only O(1) such points lie in a bounded p-scale box, upon dividing by p.

If a prime q divides any two physical coordinates, the determinant of those two coordinate linear forms in the Lambda_U basis is, up to sign, p times one of x,y,z. Coprimality of b1,b2 forces q to divide this determinant. Since p>|x|,|y|,|z| and these are all nonzero, the original physical row coordinates are units modulo p; therefore if p divides two physical coordinates the plane relation forces all three divisible by p, already excluded. It remains only to check primes q dividing xyz, all distinct from p.

Modulo each such q, the Lambda_U basis maps the coefficient plane invertibly onto the primitive physical plane, since its index p is a unit modulo q. That physical plane has the relation z a+y b−x c=0 and not all three coefficients vanish modulo q (the row is primitive). Requiring two of a,b,c to vanish gives a line (a coordinate axis) in this plane precisely when the corresponding remaining coefficient of the normal vanishes, otherwise gives only the origin. At most two of the three normal coefficients can vanish. Hence the forbidden coefficient residues are a union of at most two distinct lines through the origin. The origin itself will be excluded by gcd(b1,b2)=1.

Here is a uniform elementary sieve in the coordinate square. Choose b1 in its interval of length H, nonzero, avoiding b1=0 modulo every q whose forbidden lines include the vertical line b1=0. At q=2, if the forbidden union consists of two distinct nonvertical lines instead, require b1=0 mod 2; then that union forbids only b2=0 in this section. These parity requirements are never conflicting. For q>2 no extra restriction on b1 is needed. Inclusion-exclusion, in the ordinary interval or its required parity progression, gives many choices: the density is at least (1/2) times 2^(-omega(|xyz|)), and the total floor error is O(2^omega(|xyz|)), which are p^(-o(1)) and p^o(1), respectively. With H≫p^eta there are nonzero choices.

For one such b1, the forbidden set of b2 residues at each q|xyz has at most two residue classes and strictly fewer than q (by the parity choice at 2). Also forbid b2=0 at all primes dividing b1 to ensure gcd(b1,b2)=1. If a prime already in the first set divides b1, there is no vertical forbidden line by construction, and all its nonvertical forbidden lines specialize to b2=0, so this adds no residue. At any other prime dividing b1 it adds just one. Therefore the number of forbidden b2 residues nu_q satisfies nu_q≤2 and nu_q<q at every prime; their product modulus is supported on the polynomial-height integer xyz b1. Inclusion-exclusion now has main density product(1−nu_q/q)≥3^(-omega(|xyz b1|))=p^(-o(1)), and total floor error ≤product(1+nu_q)≤3^omega(|xyz b1|)=p^o(1). This gives ≫p^(eta-o(1)) admissible choices for b2 in its H-long interval. Delete the O(1) points in p Lambda; at least one remains. Thus the selected physical triple is pairwise coprime and lies in the required balanced positive ball.

## 3. Existence of infinitely many rows for this obstruction

There are infinitely many primes p≡1 mod 3, and each has an Eisenstein norm representation p=u²+uv+v² (the Eisenstein integer ring is Euclidean, and these primes split). Such a representation has gcd(u,v)=1, norm size sqrt(p), and none of u,v,u+v is zero. Choose z in a small fixed interval of radius c0 sqrt(p) around (u−v)/3, excluding neighborhoods of radius c0 sqrt(p)/10 around the three values 0,u,−v, and excluding the possible exact value with A0=3z+v−u=0. For sufficiently large p there is an integer choice, and x=u−z,y=v+z,z are all bounded above and below in absolute value by fixed positive constants times sqrt(p). The row is primitive since gcd(x,y,z)=gcd(u,v,z)=1. It has W=p. Moreover 0<|A0|≤3c0 sqrt(p)<p, so p does not divide disc(Q) by 3 disc(Q)+A0²=4p. The form S does not vanish identically on the plane modulo p, since u,v are not both zero modulo p. Thus p is good. The normal has scalar product A0 with (1,1,1) and norm comparable to sqrt(p); projecting (3p/2,3p/2,3p/2) orthogonally onto the plane moves it by at most O(c0 p). Taking c0 a sufficiently small fixed positive constant leaves a ball of radius c p in the plane within [p,2p]^3. This establishes all uniform hypotheses above.

Consequently, for infinitely many rows with prime W=p, at least p−O(p^(1/2+2eta)) distinct slope residues U admit a pairwise coprime comparable positive triple. This already exceeds the desired actual balanced per-row,k order p^(1/2) by a large power. It concerns only congruence/minima occupancy.

## 4. Even the exact linear equation and balanced r,m scales can be retained

For each such row fix an integer k comparable to p^(1/3), so gcd(k,p)=1. For each occupied residue U, select a triple as above, and use the exact identity on the plane
 C0/S−C1/Q=p P/(S Q)~p.
Both C0/S and C1/Q are comparable to p on these boxes: for C0 this follows from the positive row norms and comparable physical coordinates; for C1 it follows from b²y²+c²x²−bcxy being a positive definite quadratic expression and the row-size lower bounds. Choose r in the middle portion of the interval with endpoints k C1/Q and k C0/S, staying a fixed fraction of the interval length away from either endpoint, and satisfying r≡kU mod p. That interval has length comparable to k p, so there are comparable to k choices. Define j=(r−kU)/p; by inclusion-exclusion in this interval of length comparable to k (or the elementary totient divisor bound), we may also require gcd(j,k)=1. Then
 m=(kC0−S r)/p
 is a positive integer comparable to k p~p^(4/3), and r has that scale as well, with gcd(r,k)=1. Thus all these relaxed points satisfy Wm+Sr=kC0 exactly and rQ−kC1≡0 mod p, with the balanced exponents and pairwise coprime physical triple.

But their positive integer q=(rQ−kC1)/p is comparable to k p², not 1, because the r choice is separated by a fixed fraction of k p from k C1/Q. Equivalently they satisfy the generalized equation kP−mQ=q S, not the normal equation kP−mQ=S. This distinction is essential. The example supplies no actual tuples, and no claim about primality of am+1,bm+1,cm+1 is made. It only proves that W-congruence slope occupancy plus short primitive minima, even with the exact linear identity, scale and pairwise coprimality, cannot establish the desired bound without using the exact unit equation.


### Ordered-box interpretation

The occupancy statement above allows all six coordinate orderings. Pairwise-coprime triples in the p-scale box have distinct coordinates. For each p choose one coordinate ordering containing at least one sixth of the selected slope labels, and apply the same permutation to the triple and plane normal. The quantities Q, S, P and C0 are unchanged under this simultaneous permutation, as is W=−Q(n×(1,1,1)); C1 is then unchanged by the exact syzygy C0Q−SC1=WP. Thus the reordered fixed-row model has ≫p slope labels in ordered comparable positive boxes, sufficient for the stated obstruction. The claim of p−o(p) labels applies to the unrestricted-order construction only.
