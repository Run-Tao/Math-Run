# All rational-line rigidity for the single physical factor short-gap projection

Jan 2. Genuine uniform positive line incidence bound, including the apparent zero resultant. It is not a global curve cover or a count of the generic noncollinear points.

## Statement

Fix distinct coprime positive labels \(a_1,a_2\asymp A\), \(L=a_1a_2,d=a_2-a_1,H=a_1+a_2\), signed nonzero \(t\) with \(|t|\ll T\), and integer \(u\) with \(|u|\ll K\). Suppose \(B,C\ll L\) with strict power margins and all parameters have polynomial height in X (as at the cap). Consider actual positive coprime factor pairs \(b\asymp B,c\asymp C\), \(\gcd(bc,L)=1\), obeying the c-only necessary projection
\[
tbc\equiv-d\pmod L,\qquad
c\mid F(b):=L t b^2+(dH-L^2u)b+Ld.
\tag{1}
\]
These are the independently audited raw and c-local k-gap conditions. Then the points of this positive projected set on ANY fixed rational affine line in the (b,c) plane number \(O_\epsilon(X^\epsilon)\), uniformly in the line and physical parameters. No assumption on gcd(d,c), gcd(t,c), or gcd(u,c).

Horizontal/vertical lines have at most O(1) raw points: the fixed coordinate is a unit modulo L, t is a unit L by (1) and gcd(d,L)=1, and the other coordinate is in a single residue class modulo L in an interval o(L). A non-axis line with ≥2 integer points in the dyad can be written
\[
k c-v b=r,\quad k,v,r\in\mathbb Z,\quad k v\ne0,\quad \gcd(k,v)=1.
\]
The primitive coefficients are polynomially bounded uniformly because the line is determined by two integer points in polynomial-height boxes: k,v proportional to their coordinate differences and r determined by a point. Thus even if the line was supplied with arbitrary rational coefficients there is a polynomial-height primitive presentation. If fewer points, the bound is trivial.

## Nonzero resultant

Multiplying the second condition in (1) by \(v^2\) and using \(v b\equiv-r\pmod c\) gives
\[
c\mid N:=L t r^2+(L^2u-dH) v r+Ld v^2.       \tag{2}
\]
All quantities are integers, and no v inversion modulo c was used. If N≠0, its polynomial height gives divisor-many possible positive c. Each c determines at most one b on the non-axis line. Therefore the claimed bound follows for N≠0, including arbitrary shared v,c factors.

## Zero resultant is also rigid

Now suppose \(N=0\). Reduce (2) modulo L:
\[
dH v r\equiv0\pmod L.
\]
Since the a labels are mutually coprime, \(dH=a_2^2-a_1^2\) is a unit modulo L (unit at each prime dividing either a_i). Hence \(L\mid v r\). For a prime \(p\mid L\), it is impossible to have both p|v and p|r: the line equation would then give p|kc, and c is a unit p so p|k, contrary to gcd(k,v)=1. Therefore for each prime power \(p^e\Vert L\), precisely one of the cases \(p^e\mid v\), or \(p^e\mid r\) holds, with the other quantity a unit. Also k is a unit modulo every such prime: in the v-divisible case this is immediate from primitivity, and in the r-divisible case \(kc\equiv vb\pmod p\) is a unit.

Use the integer parameterization of lattice points on the primitive line
\[
b=b_0+k j,\qquad c=c_0+v j,\qquad j\in\mathbb Z
\]
with any one actual point as base. In a prime-power case \(p^e\mid v\), c is fixed modulo \(p^e\) and a unit. Then the raw condition \(tbc\equiv-d\pmod{p^e}\) determines b in one class, hence j in one class since k is a unit modulo \(p^e\).

In the other case \(p^e\mid r\), the line gives \(b\equiv k\bar v c\pmod{p^e}\), with k,v units. The raw congruence becomes
\[
t k\bar v c^2\equiv-d\pmod{p^e}.
\]
Here every coefficient and the right-hand side is a unit. The quadratic congruence has at most 2 roots for odd p (at most 4 for p=2, including the smaller e). Since c=c0+v j with v a unit, j has at most this many classes modulo \(p^e\).

Combine all primes by CRT, obtaining at most \(2^{\omega(L)+1}\ll_\epsilon X^\epsilon\) residue classes of j modulo L. The actual b interval bounds the total j span by \(O(B/|k|+1)=o(L)\) for sufficiently large X. Thus each class yields at most a bounded number of physical points. This proves line rigidity also in the exact N=0 case. The case r=0 cannot actually have N=0 because Ld v² is nonzero, but the argument above covers the logic of any N=0 case without requiring r nonzero.

If c and b are interchanged, the same proof treats the b-only projection by using the symmetric F(c) divisibility and swapping the line coordinates. No prime hypothesis is required anywhere.

## Scope

This lemma concerns genuine integer factor pairs in the positive one-factor projection, at FIXED a pair,t,u. A separate determinant/curvature argument that covers enough points by a controlled family of lines could now use divisor-many points per line without a zero-resultant exception. It gives neither such a line cover nor an aggregate over t,u by itself. In particular \(T K=Z^{17}\) at cap and is too large to sum even one point per (t,u) uniformly for the desired row target Z^8. The zero-resultant elimination is structural, not a new exponent bound.

Independent mathematical AI cross-check passed the fixed-line rigidity, including zero resultant and all prime-power classes. No bound on the count of occupied lines or global count is claimed; no external peer review.
