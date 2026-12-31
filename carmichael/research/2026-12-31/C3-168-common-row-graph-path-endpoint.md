# Canonical common-row graph and a conditional short-path endpoint lemma

Research note, December 31, 2026. Independent AI-assisted mathematical audit: PASS; external human review pending. All constructions and combinatorial implications below are exact. The short-path arithmetic hypothesis is OPEN; no unconditional endpoint is claimed.

## 1. Vertices and edge labels

Use the independently audited common reduced form and triangle of [C3-153](C3-153-unconditional-reduced-form-positive-norm.md) and [C3-155](C3-155-universal-common-lattice-triangle.md) for a normalized tuple of positive pairwise coprime integers a<b<c, m,k>0 satisfying
    k abc = m(ab+bc+ca)+a+b+c.
Fix a dyadic hard box a≈A,b≈B,c≈C,m≈M, ABC M³≪X, A≤B≤C. As usual k≪K=M/A. Assume the three pair norms U_ab≈MAB/C, U_ac≈MAC/B and U_bc≈MBC/A all exceed a constant multiple of M (in the hard neighborhoods they exceed M by a power). Fix k and a dyadic minimum shell R≤r<2R, where the reduced minimum r≪M.

For each tuple select exactly one oriented reduced-basis construction by any fixed deterministic rule: choose d modulo a in the elementary pair chart, choose a reduced oriented basis (with deterministic tie breaking), and obtain primitive column vectors u,w,v∈Z² with
    a v=c u−b w,
    det(u,w)=a, det(v,u)=b, det(w,v)=−c.
The row vectors
    n_1=(v_1,w_1,−u_1),   n_2=(v_2,w_2,−u_2)
satisfy n_1 × n_2=(a,b,c). Both rows are primitive: a common divisor of one row divides all three entries of its cross product with the other row, and gcd(a,b,c)=1. The same cross product shows that the two rows form a basis of the saturated integer lattice of relations perpendicular to (a,b,c).

Put H_1=√(ABC M/R), H_2=√(ABC R/M). Reduction gives Q_form(s,t)≥(r s²+C_form t²)/2, where C_form≈M²/r. Applying this to u,w,v and their norm widths gives
    |n_{i,1}|≪H_i/A, |n_{i,2}|≪H_i/B, |n_{i,3}|≪H_i/C (i=1,2).
The first-row widths are bounded below by a positive constant in the hard boxes, since AB/C, AC/B, BC/A grow. The second rows have all coordinates nonzero: if, for example, u_2=0 then primitive u implies u_1=±1 and Q_form(u)=r, contradicting U_ab≫M. Thus an occupied shell has all second-row widths bounded below by a positive constant as well.

Construct a bipartite simple graph G_k with left vertices the possible n_1 and right vertices the possible n_2 (optionally normalize each row sign consistently; use the sign of the cross product yielding positive a,b,c). Place one edge for each normalized tuple in the fixed shell. There are no multiple edges: the unordered sign-adjusted cross product of its rows uniquely determines (a,b,c), and m=[kabc−(a+b+c)]/(ab+bc+ca) is unique for fixed k. Each tuple contributes one edge by the deterministic choice, even if its form has multiple reduced representatives.

The vertex counts satisfy
    V_1 ≪ √(ABC)(M/R)^(3/2),
    V_2 ≪ √(ABC)(R/M)^(3/2),
and V_1 V_2 ≪ ABC. For the high-minimum region r≈M both are ≪√ABC. Counting actual tuples for fixed k is exactly counting edges. This graph is not assumed random.

## 2. Adjacent distinct edges and path determinants

Any length-two path with distinct edges has three linearly independent numerical row vectors. Indeed if n_0,n_1,n_2 were dependent, both independent pairs would span the same plane. Their primitive cross products would be equal up to sign to the same primitive normal. The positive normalized triples and then m,k would coincide, contrary to the canonical unique edge.

For a length-three path n_0,n_1,n_2,n_3 with distinct edges let the oriented primitive cross normals be
    A=n_0×n_1, B=n_1×n_2, C=n_2×n_3,
with signs adjusted to positive actual triples when needed. Put d_1=det(n_0,n_1,n_2), d_2=det(n_1,n_2,n_3), both nonzero. The vector triple-product identities yield, up to orientation signs,
    A×B=d_1 n_1, B×C=d_2 n_2,
    det(A,B,C)=d_1 d_2.
Because the numerical rows are primitive, gcd(A×B)=|d_1| and gcd(B×C)=|d_2| (gcd of the three vector entries, absolute). In particular a path of distinct normalized triple labels must satisfy
    |det(A,B,C)|=gcd(A×B) gcd(B×C).
Conversely, if three independent positive primitive normals A,B,C have this equality, the primitive intersection rows n_1=(A×B)/gcd(A×B), n_2=(B×C)/gcd(B×C) have cross product ±B. This reconstructs the central pair of rows, but does not guarantee the existence of suitable short endpoint rows, let alone the arithmetic edge condition or canonical reduction. The determinant equality is therefore necessary, not sufficient for our graph paths.

More generally, a path gives a sequence of actual normal triples A_i and adjacent proportionality moduli d_i=gcd(A_{i−1}×A_i). The identities are exact, not just height bounds. In a generic high-minimum box, row-coordinate product is about √ABC, so |d_i|≪√ABC (at smaller R use the corresponding mixed row widths). Large d_i expresses strong modular proportionality of two distinct normalized triples, while small d_i expresses near-proportional geometry; neither has been controlled uniformly.

## 3. Exact arithmetic at a shared row

Let A=(a,b,c), A'=(a',b',c') be distinct actual normalized triples of two adjacent edges at fixed k, with their own m,m'. Put P=abc, Q=ab+bc+ca, S=a+b+c. If d=gcd(A×A'), primitivity implies A'≡λ A mod d for a unit λ mod d. To see this, choose an integral unimodular change sending A to (1,0,0); vanishing of all 2×2 minors modulo d implies the other vector has second and third coordinates zero modulo d; primitivity of A' forces its first coordinate to be a unit modulo d. Changing back proves the claim.

Reducing both exact normalized equations modulo d and dividing the second by λ gives
    Q(m' λ−m λ²)≡S(λ²−1) (mod d).
When gcd(Q,d)=1 this is
    m'≡λ m+(S/Q)(λ−λ^−1) (mod d).
Since a'≡λ a, replacing m=ka−h and m'=ka'−h' yields the analogous
    h'≡λ h−(S/Q)(λ−λ^−1) (mod d).
These express true shared-row arithmetic with varying m, but do not yet give a path-multiplicity estimate.

For a prime power q|gcd(d,Q), both Q and Q' vanish modulo q. Since gcd(P,Q)=1 by pairwise coprimality of a,b,c, the two normalized equations imply
    k(λ²−1)≡0 (mod q).
Thus λ²≡1 modulo q/gcd(q,k); for odd prime powers this splits into plus/minus factors dividing every coordinate of A'−A or A'+A. In particular no prime p>max(2C_box,k) can divide gcd(d,Q) for distinct positive triples, where C_box is an actual upper bound for all their coordinates: k and P are units and λ=±1 would force equality or an impossible positive sum below p. This is a genuine shared-modulus restriction, not control of the generic coprime-d,Q case.

For a fixed primitive row n,k and prime p>max(C_box,k), at most four actual triples can satisfy p|Q. Mod p the plane n·A=0 is a projective line (n primitive), and the nondegenerate conic Q=0 intersects it in at most two projective points when p is odd. Each projective point with nonzero coordinates has at most two scales satisfying k abc=S, since the scale squared is fixed and abc and k are units. Each residue vector has at most one positive lift in the box because all coordinates are <p. This does not bound neighbors with varying large prime divisors of Q.

If three numerical rows form a cross-plane triangle, their primitive cross normals A_1,A_2,A_3 are distinct actual triples. For p|det(rows), their row matrix has rank exactly two modulo p (each cross normal primitive excludes rank≤1); the three normals are proportional by units. If all three edges share both m and k, and p>max(C_box,k), the distinct proportionality factors solve the same quadratic
    k P_1 λ²−m Q_1 λ−S_1=0 (mod p).
There are at most two roots since kP_1≠0, impossible for three distinct normals with coordinates <p. Thus such a fixed-(m,k) triangle has no determinant prime factor >max(C_box,k). With m varying this only restricts equal-m residues, so it is NOT a girth theorem for our graph.

## 4. Combinatorial implication of a short-path bound (conditional)

For fixed ℓ≥3 consider the following arithmetic hypothesis:
    For all fixed k, boxes and shell, for any two prescribed endpoint row labels (including sides), the number of simple length-ℓ paths in G_k with no repeated numerical row label is O_ε(X^ε).
One may instead assume the same bound for all simple paths; that stronger form also suffices. This hypothesis has NOT been proved. In particular no generic estimate for paths with pairwise distinct d_i and gcd(d_i,Q)=1 is known.

Write E for the number of edges. If E≪_ℓ V_1+V_2, retain that bound. Otherwise remove every left vertex whose degree is below E/(4V_1), and every right vertex whose degree is below E/(4V_2), iterating until stable. At most E/4 edges are removed for each side, so at least E/2 edges remain. The minimum degrees on the two sides are at least d_L=E/(4V_1), d_R=E/(4V_2); assume they exceed 4ℓ (else the preceding additive vertex bound holds). At each step exclude vertices with numerical row labels already visited: at most 2(ℓ+1) vertices are excluded, since one numerical label appears at most once on each side. Thus every extension still has at least half the corresponding minimum degree, after harmless adjustment of constants.

For ℓ=2j+1 odd, start from every surviving edge oriented left-to-right. Extend by j steps from each side. There are ≫_ℓ E (d_L d_R)^j ≫_ℓ E^ℓ/(V_1 V_2)^j such paths. The hypothesis bounds this count by O_ε(X^ε V_1 V_2), whence
    E≪_ε X^ε (V_1 V_2)^((ℓ+1)/(2ℓ)).
For ℓ=2j even, paths started left-to-right and ending left give lower bound ≫ E^ℓ/(V_2^j V_1^(j−1)) and upper bound O_ε(X^ε V_1²). Reverse the sides for the analogous bound. Taking the geometric mean of the two resulting upper bounds yields the same E≪_ε X^ε (V_1 V_2)^((ℓ+1)/(2ℓ)).
Thus in all cases
    E≪_ε X^ε[(ABC)^((ℓ+1)/(2ℓ))+V_1+V_2].
The exponent ε is freely rescaled since ℓ is fixed. For r≈M the additive term is dominated by the first. Summing O(K) choices of k gives the conditional bound
    N_high ≪_ε X^ε (M/A)(ABC)^(1/2+1/(2ℓ)).
This is at most the desired M(ABC)^(1/3) exactly when
    A≥(ABC)^(1/6+1/(2ℓ)).
For near but not exact balance, ℓ=3 alone incurs the extra factor (ABC)^(1/3)/A; it reaches the endpoint only at the fully balanced scale. ℓ=4 needs A≥(ABC)^(7/24), and ℓ=5 needs A≥(ABC)^(4/15).

At the balanced T21 scales A=B=C=T³,M=T⁴,K=T, V_i≤T^(9/2): ℓ=3 would give T^7, exactly the endpoint. ℓ=4 would give strict power saving and tolerance to slight imbalance. At historical T35, A=T⁴,B=C=T⁵,M=T⁷,K=T³,V_i≤T^7: ℓ=4 gives T^(47/4)=T^11.75, slightly above 35/3; ℓ=5 gives T^(57/5)=T^11.4<35/3. For lower r shells the additive V_1+V_2 term must be checked separately; e.g. V_1 is below the endpoint per-k allowance only when R≥M[(ABC)^(1/6)/A]^(2/3). This note makes no assertion that all smaller shells are automatically covered.

## 5. What remains

The graph formulation gives an explicit structural endpoint target: prove sufficiently strong arithmetic short-path multiplicity, not merely a pair-codegree or link-forest statement. In particular a degree bound of size (ABC)^(1/4) only gives the known square-root-per-row scale. The exact determinant/gcd condition on three consecutive triples and the shared-row reciprocal congruence for varying m are candidate inputs. Current arguments do not control the generic sequence of distinct large coprime proportionality moduli.

A tiny CRT example with primitive cross normals and common k can produce cross-plane triangles for the normalized equation alone, but it does not enforce primality or hard scale; it is not a counterexample to the actual path hypothesis and is deliberately omitted from the theorem.

## 6. Labeled three-path reduction by affine-line resultants

Normalize each numerical row sign once and use this choice for both sides. The path hypothesis's no-repeated-numerical-label condition then ensures distinct endpoint labels are nonproportional: two primitive integral vectors proportional over Q differ only by sign. Fix independent endpoint rows n_0,n_3, the color k, and two nonzero signed integers d_1,d_2 (the determinants of consecutive three-row blocks, with orientation signs allowed).

The central actual normal B of a length-three path satisfies n_0·B=±d_1 and n_3·B=±d_2, with a bounded choice of signs. Thus B lies on one of finitely many affine rational lines, none through zero. Integer points on such a line, if nonempty, form an affine progression B_0+t e (t∈Z, e primitive integral). We can take B_0 an occupied box point and e the primitive cross product of the endpoints, so all polynomial heights are controlled.

Along this line let Q(t)=ab+bc+ca and G(t)=kabc−a−b−c. If it contains a positive actual point B_0, Q(B_0)>0. The nonzero direction e is not parallel to B_0 since the line does not contain zero. Decompose e into its component parallel to B_0 and its Q-bilinear orthogonal component; the latter is nonzero and strictly negative for Q because Q has signature (1,2). Consequently the discriminant of Q(B_0+t e) is strictly positive whenever it is quadratic. If the leading quadratic coefficient is zero, the parallel component is nonzero, making Q(t) nonconstant linear. All roots of Q are therefore real and represent nonzero null-cone vectors. At each such root, G≠0: if a coordinate vanishes the null condition forces another to vanish and the sum is nonzero; otherwise abc and a+b+c have opposite signs, as seen by writing c=−ab/(a+b) for two same-sign coordinates. Hence Res_t(Q,G) is a fixed nonzero integer of polynomial height. Every positive divisor value Q(t) at an actual point divides it, so there are X^ε choices, each with at most two t.

Given a central normal B, the fixed k determines its m, and the canonical graph construction determines its unique edge (the middle two row labels). The fixed endpoints then determine at most a bounded number of length-three paths. Thus the number of such paths is O_ε(X^ε) for fixed (n_0,n_3,k,d_1,d_2). In particular restricting both determinant magnitudes to ≤D gives at most O_ε(X^ε D²) paths per endpoint pair.

This is an exact divisor bound for determinant-labeled paths, not a bound after summing arbitrary labels: generic determinants can be of size √ABC and independent. The required uniform unlabeled path hypothesis remains open.


Independent mathematical AI audit: PASS. The unlabeled path hypothesis remains open.

## 7. Shear-expanded graph: conditional all-shell improvement

The additive first-row term in Section 4 can be reduced without any new arithmetic. For a fixed shell R≤r<2R, let L_0=max(1,floor(M/R)), so L_0≈M/R (the ratio is bounded below by an absolute positive constant because r≪M). Keep each tuple's canonical short row n_2, but include all edges between n_2 and n_1+t n_2 for integers 0≤t<L_0, where n_1 is its canonical long row. Normalize row signs at each graph vertex if desired. All L_0 long rows remain in the same enlarged-by-constant first-row box, since L_0 H_2≪H_1; they remain primitive and distinct even up to sign, since n_1,n_2 are independent. Their cross normals equal ±(a,b,c). Distinct tuples cannot share any edge, since the positive normal plus k fixes m. Color every edge by its tuple. Each color consists of exactly L_0 edges at one short vertex, and at most one at each long vertex. The expanded graph has E'=L_0 E edges and the same order of vertex bounds V_1,V_2.

Now posit the short-path hypothesis for this expanded graph, counting only paths with no repeated numerical label and no repeated tuple color. This is a stronger arithmetic hypothesis than the canonical-graph one; it has not been proved. Remove low degree vertices using the same thresholds E'/(4V_i). If either long-side degree threshold is O_ℓ(1) or short-side threshold is O_ℓ(L_0), retain E≪_ℓ V_1/L_0+V_2. Otherwise at a long vertex each previously used tuple color excludes at most one neighbor, and at a short vertex at most L_0 neighbors; excluding the O(ℓ) already used numerical labels costs at most O(ℓ) further neighbors. Minimum-degree pruning therefore gives the same lower counts of distinct-color simple paths as before, with E' replacing E. The arithmetic hypothesis yields
    E'≪_ε X^ε (V_1 V_2)^((ℓ+1)/(2ℓ)).
Combining both possibilities and dividing by L_0,
    E≪_ε X^ε[
      (R/M)(ABC)^(1/2+1/(2ℓ))
      + √(ABC)(M/R)^(1/2)
      + √(ABC)(R/M)^(3/2)
    ].
The second term is below the desired per-k allowance A(ABC)^(1/3) once R≥M(ABC)^(1/3)/A². The third term is harmless whenever A≥(ABC)^(1/6), as in the relevant hard boxes. The main term decreases with R. In particular at T35 the additive threshold is R≥T^(11/3), much below the already unconditional row-lattice small-minimum cutoff T^(83/15), and at T21 it is R≥T¹, below cutoff T^(17/5). Thus, combined with the existing small-minimum theorem, a suitable expanded-graph path estimate with ℓ=5 at T35 or ℓ=3 at exact T21 balance would cover the intermediate shells too. Slight imbalance needs the earlier exponent threshold or a longer path.

The determinant identities in Section 2 remain valid for paths in the expanded graph with distinct colors: adjacent distinct colors cannot have coplanar numerical rows, because then their primitive normals coincide. Also, a prescribed sequence of tuple colors fixes the canonical short rows. An interior long row belongs to two affine shear lines, one parallel to each adjacent short row; the two short labels are distinct primitive sign-normalized vectors and therefore independent, so the two lines have at most one common point. Thus expanding a tuple color does not add arbitrary multiplicity to a path once all its colors are known.

The determinant-labeled three-path bound of Section 6 also extends to this graph. Orient a length-three path from long endpoint n_0 to short endpoint n_3, with intermediate short n_1 and long n_2. Fixed nonzero signed determinant labels and endpoints still give divisor-many central normalized normals B by the same affine-line resultant. A central normal fixes its color and canonical short n_1, but leaves the long middle row n_2=N_B+t n_1. The terminal normal C=n_2×n_3 is affine linear in t with nonzero direction (n_1,n_3 are independent). Its line cannot contain zero, since that would make the determinant det(n_1,n_2,n_3) vanish identically, whereas the path's second label is nonzero. An occupied positive C gives the same Lorentzian nonzero resultant for its normalized equation, so divisor-many t. Therefore even in the expanded graph, fixed endpoints and (d_1,d_2) yield O_ε(X^ε) paths. The generic unlabeled count remains open.


The shear-expanded conditional implication passed independent mathematical AI audit; the stronger unlabeled path bound has not been proved.
