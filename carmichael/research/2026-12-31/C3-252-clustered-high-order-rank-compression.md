# C3-252 — High-degree clustered resonance tuples force high-order rank compression

Exploratory lemma, 31 December 2026. This is an unconditional geometric restriction on potentially high-degree actual m-only fibers, for arbitrary fixed tuple order. It is NOT a sufficient aggregate estimate by itself; no limit exponent is established.

## 1. Exact clustered tuple count in a high-degree fiber

Use the actual neighbor setting and D-class representative selection of the low-lcm/rank-one note. Thus q=bc~Q=BC, s=b+c, a~A, m~M<<Q, B~C and A≲B, J=AM/Q>=1. Every neighbor has one m, and its resonance value is

    D_i=m_i/(1/a_i+1/s)=m_i a_i s/(a_i+s),

of size O(AM). Each fiber has R distinct representatives, all with different D values. Fix any integer p>=2 and a fixed positive eta. Consider high fibers R>=J X^eta. Set H=ceil(J X^(eta/2)). Divide the fixed interval of possible D values into O(H) equal cells of width O(AM/H). Because R/H grows as a power, for large X and fixed p there are at least c_p R^p/H^(p-1) ordered distinct p-tuples whose D's lie in the same cell.

For clarity, if r_j denotes the degree in cell j, Holder gives sum_j r_j^p >= R^p/(#cells)^(p-1). Cells with r_j<2p contribute at most (2p)^(p-1) R=O_p(R), negligible against that lower bound when R/H grows as a power. In each larger cell its number of ordered distinct p-tuples is r_j(r_j-1)...(r_j-p+1)>=c'_p r_j^p. This proves the assertion with no probabilistic assumption. The cell partition is common to all fibers, but the rank argument below does NOT require the occupied bin index to be the same at different q.

If T_p denotes the aggregate of such clustered ordered tuples in actual fibers, the high-fiber degree contribution obeys

    sum_high R <= O_p((H/R_min)^(p-1) T_p)
               <= X^{-(eta/2)(p-1)+o(1)} O_p(T_p),

where R_min=J X^eta. Thus a sufficiently strong aggregate clustered p-tuple bound could yield a genuine high-order tail mechanism. Merely bounding fixed p-label codegrees by subpower and summing A^p does not suffice for large p; the aggregate must be much sharper.

## 2. Fixed-label integer rank compression for all occupied clusters

Fix ordered p labels a_1,...,a_p and s; put

    L=lcm(a_1,...,a_p,s), c_i=L/a_i+L/s,
    d=gcd(c_1,...,c_p), C=c/d primitive.

For each actual q unit modulo L, use t=bar q modL, 1<=t<L, n=(qt-1)/L, and integer z_i satisfying

    m_i=n c_i-q z_i.

As before |c_i|~L/A, and |z|=O_p(L/A). The common-bin assumption implies the existence of a real scalar theta (depending on the tuple) with

    |m-theta c| <= O_p(M/H).

Indeed choose one D_i/L as theta, since m_i/c_i=D_i/L, and all D differences are O(AM/H). Thus every occupied z for these same fixed labels lies at perpendicular distance at most

    Delta_H=O_p(M/(Q H))=O_p(1/(A X^(eta/2)))

from the common line through C. This is independent of the location of its D bin, so it holds for the entire set of occupied clustered tuples for the fixed denominator labels.

Any r chosen integer vectors from {C,z^(1),z^(2),...} have r-dimensional wedge norm

    O_p((L/A) Delta_H^(r-1)).

To see this, decompose each vector into its longitudinal component of length O_p(L/A) and its transverse error of length O_p(Delta_H), with zero error for C. In the wedge expansion at most one longitudinal component can occur, because all are parallel. The all-transverse term is smaller under the displayed scales. A nonzero integer wedge has some integer coordinate minor of absolute value at least one.

In particular L<=a_1...a_p s<<_p A^p B. With H as in section 1, the bound for p vectors is

    O_p(B X^{-(eta/2)(p-1)}).

For any fixed eta>0, choose p sufficiently large relative to the fixed polynomial upper exponent for B, so this is <1 for large X. Then the common span of ALL occupied z and C is a proper rational subspace, even at the largest possible lcm. More generally any r for which

    A^(p-r) B X^{-(eta/2)(r-1)}=o(1)

is impossible as a number of independent such vectors. This yields a rank deficiency proportional to p if p is taken sufficiently large (with the fixed hard-scale exponents and eta). This is an exact integer determinant restriction, not a limit inferred from numerical exponents.

## 3. Fixed-label projection count and private divisibility (not a completed aggregate)

Let S be the saturated integer lattice in the common occupied span, of rank r. Let its covolume in that span be D_S. It contains the primitive C. Orthogonal projection along C induces a rank-(r-1) lattice in the transverse space of covolume D_S/|C|. The occupied projections span that lattice's real space by definition of r, and their norms are O(Delta_H); hence its (r-1)-st successive minimum is O(Delta_H). The standard fixed-dimensional lattice-point bound then gives at most

    O_p(Delta_H^(r-1) |C|/D_S)

projected lattice points in the occupied ball (integer-floor constants absorbed since all successive minima are within a fixed multiple of Delta_H). Above a fixed projection, z varies by integer multiples of C; the allowed longitudinal interval has length O(|c|), so there are O(d) such lifts. Hence the total occupied z count is

    O_p((L/A) Delta_H^(r-1)/D_S).

For each z, t is in an interval of length O(J) by w_i=t c_i-Lz_i=(L m_i+c_i)/q and the ordinary m-range; the stricter clustering does not fix the common longitudinal position. Each admitted t fixes q to its inverse residue modulo L, allowing O(1+Q/L) q. With q divisor-many actual factor labels, this proves the fixed-label clustered codegree bound

    <<_{p,epsilon} X^epsilon (L+Q)/Lambda · Delta_H^(r-1)/D_S,
    Lambda=Q/M.

When p=3, H=1, r=2, this is the previously used rank-two projection bound.

The annihilator lattice S^perp intersect Z^p has rank p-r and covolume D_S (the standard equality for primitive orthogonal sublattices). Every normal v obeys

    sum_i v_i/a_i + (sum_i v_i)/s=0,
    v dot m=0

for all occupied tuples. Including the s coefficient v_0=sum v_i gives an embedding in Z^(p+1) with a bounded p-dependent distortion. Each private prime-level excess factor of a_i over the lcm of the other a's and s divides v_i; the s-private factor divides v_0. This follows by multiplying the reciprocal relation by L and reducing at that private prime power. Wedge minors therefore give lower bounds on D_S from products of private factors. Conversely the determinant bound in section 2 supplies an upper bound on D_S, as a saturated covolume is no larger than that of independent occupied vectors.

These facts provide a genuine rank/entropy structure, but the needed aggregate across denominator labels and subspaces is not established. In particular there is no claim that high rank-deficiency alone gives a subpower common-neighbor count, that all normals have full support, or that every high-degree fiber lies in a single D cell. The actual high-L endpoint and a useful high-order moment estimate remain open.

**Internal review:** the tuple count, all-bin integer wedge rank compression and fixed-label projection count passed independent review and coordinating mathematical checks. No human peer review. The required global aggregate is still open; no exponent iteration is established.


## 4. Uniform bounded rank via support-minor divisibility (all denominator supports)

In fact the rank r of section 2 is bounded independently of p, on the clustered hard scales, even when the lcm is large and the a labels have overlapping prime factors. This uses full support factors, not only private singleton factors.

Write x_i=a_i for i=1,...,p, x_0=s. The prime-level support factors d_S (nonempty subsets of {0,...,p}) are defined by putting one prime at each exponent level into the factor whose index set records which x_i contain that level. Then L=prod_S d_S and x_i=prod_{S containing i} d_S.

Let N=S^perp intersect Z^p be the saturated annihilator lattice of rank h=p-r. Extend each normal v=(v_1,...,v_p) by v_0=sum_i v_i. The resulting integer lattice in Z^(p+1) has covolume within a fixed p-dependent factor of D_S, because the linear embedding v -> (v_0,v_1,...,v_p) has singular values between 1 and sqrt(p+1). Its rows satisfy

    sum_{i=0}^p (L/x_i) v_i=0.

Choose any nonzero h by h coordinate minor I of an integral basis of the extended normal lattice (if h=0 use the empty minor convention). Then this minor is divisible by

    D_I=prod_{nonempty S subset I} d_S.

Proof prime by prime: let E=max_i v_p(x_i) and E_out=max_{i outside I} v_p(x_i), with zero if there is no outside valuation. The terms outside I in the exact reciprocal relation are all divisible by p^(E-E_out). If this exponent is positive, some coordinate in I has exponent E and its coefficient L/x_i is a unit modulo p. Thus all restricted rows satisfy one linear congruence modulo p^(E-E_out) with a unit coefficient. Replace that coefficient's column in the h by h minor by the indicated linear combination of columns; this multiplies the determinant by a p-adic unit and makes an entire column divisible by p^(E-E_out). Hence the determinant is divisible by that prime power. The exponent of p in D_I is exactly E-E_out from the prime-level support definition. The statement is trivial if that exponent is zero.

The outside set has size r+1, and every support factor not contained in I occurs in at least one outside label. Hence

    D_I >= L / prod_{i outside I} x_i
        >>_p L/(A^r B)

using A≲B, since the outside labels are at most r of scale A and one of scale B (or r+1 of scale A). Since an integral coordinate minor has size at most the covolume of its basis lattice, the extended covolume and hence D_S are at least a p-dependent constant times L/(A^r B).

Combine this lower bound with the occupied wedge upper bound from section 2:

    L/(A^r B) <<_p D_S <<_p (L/A) Delta_H^(r-1),

where Delta_H<<_p 1/(A X^theta), theta=eta/2 in the single-D-bin version of section 1. Canceling L/A^r gives

    X^(theta(r-1)) <<_p B

with constants allowed to depend on fixed p. Consequently for fixed eta and polynomial upper exponent of B, the occupied rank r is at most 1+O(log_X B/eta) asymptotically, independently of the chosen p. This is stronger than merely r<p for sufficiently large p. The support-minor bound also improves the fixed-label codegree of section 3 to

    <<_{p,epsilon} X^epsilon (1+Q/L) B J X^(-theta(r-1)).

This uses the same Delta_H and Lambda=Q/M. It is still a fixed-label bound, not the desired aggregate.

## 5. A bounded-rank aggregate dichotomy: remove the c-in-span sector

Fix a denominator tuple of p labels and s and consider only clustered actual q fibers for these labels (bins may vary between q). Let S_R be their common real span of c and all m(q) row vectors; this is the same span as c and the occupied z vectors by m=n c-qz. Its dimension r has the uniform bound in section 4. There are two exact alternatives.

(A) If c is NOT in the real span of the occupied m rows, there is an integer vector lambda of polynomial height, orthogonal to all these rows and not to c. Indeed select a basis of at most r actual integer m rows and use rational nullspace elimination; p is fixed and every coordinate has polynomial height. For every occupied q, m=n c-q z and gcd(n,q)=1 (because Ln=qt-1) show that q divides the same nonzero integer lambda dot c. Therefore the fixed-label common-neighbor count in case (A) is subpower by the divisor bound, including actual factor labels. This by itself is not enough to bound the p-tuple aggregate.

(B) If c IS in the span of the occupied m rows, then one obtains a much stronger aggregate over all denominator labels, independent of p in its power exponent. Choose r actual occupied q_j whose m rows span S_R, and r pivot coordinates where their evaluation matrix is invertible. This case has r equal to the rank of the m rows. Fix s, the q_j, and the r pivot a labels. Actual m_{ij} for these data are unique in the short interval and have polynomial height. There are unique rational coefficients alpha_j expressing f=c/L in that row basis, recovered from the invertible pivot matrix. They too have polynomial height. Every remaining admissible a label in this p-tuple must satisfy

    1/a+1/s = sum_j alpha_j m_j(a),

where m_j(a) is its actual neighbor value at q_j. Clear denominators by one positive integer P of polynomial height divisible by s and all coefficient denominators. Then P/a is an integer, so a divides P. Hence, once the pivot data are fixed, each additional coordinate has only X^epsilon possible values by the divisor bound. This remains true for ordered distinct labels and all cluster restrictions.

There are O(B) choices of s. For fixed s, each q_j is an actual product b(s-b) with b in its comparable interval, so it has O(B) possibilities (including ordered factor labels if desired), NOT O(Q). There are O(A^r) ordered pivot label choices and only O_p(1) choices of pivot positions. Since the rank upper bound r_0 in section 4 is independent of p, the total number of denominator tuples of type (B) is at most

    X^epsilon sum_{r<=r_0} B^(r+1) A^r.

Each such tuple occurs in at most O(B) actual factor labels for its fixed s, so the aggregate clustered p-tuple mass from this entire case is

    <<_{p,epsilon} X^epsilon sum_{r<=r_0} B^(r+2) A^r.

Its power exponent is bounded independently of p (for fixed eta and hard scales). Choosing p sufficiently large, the high-tail transfer factor X^{-(eta/2)(p-1)} from section 1 makes this portion negligible. This is a genuine bounded-rank aggregate deletion, not merely a fixed-label count.

Case (A), in contrast, still only has a subpower fixed-label codegree; the number of unique denominator tuples in that case remains uncontrolled. In particular generic tuples occupied at a single q can fall in case (A), and summing A^p is insufficient. No overall high-degree or endpoint theorem follows from this dichotomy.

## 6. Short additive relations preserved inside clustered actual fibers

There is also a direct arithmetic consequence at the fiber level. For a neighbor put A_i'=a_i+s and B_i'=a_i m_i. The exact m-only congruence is

    s B_i'+A_i' congruent to 0 mod q.

Inside one D bin of width O(AM/H), the ratios B_i'/A_i'=D_i/s have spread O(AM/(BH)). Let u be any integer coefficient vector with sum_i u_i A_i'=0 and |u|_1<=c H/J for a sufficiently small fixed c. Then sum_i u_i B_i' is divisible by q. Subtract one common slope times the vanished A'-relation: its absolute value is O(|u|_1 AM/H)<q by the cutoff and J=AM/Q. Thus

    sum_i u_i B_i'=0.

This is an exact bounded-length additive-relation preservation statement on the actual clustered graph; no coprimality between distinct a labels is needed. It is not a random concentration assertion.

One can additionally partition a into H_a=ceil(X^theta) equal bins, and D into H_D=ceil(J X^theta), with theta=eta/4 in place of the single-bin choice. High fibers R>=J X^eta still contain >>_p R^p/(H_a H_D)^(p-1) ordered distinct tuples in a common double cell by the same argument as section 1. Their a spread is U_a=O(A X^-theta). For integer coefficients of norm |u|_1<=c min(H_D/J,B/U_a), a relation sum u_i A_i'=0 also forces sum u_i=0 (write A_i'=A_0'+small error, with A_0'~B), hence sum u_i a_i=0. Conversely an integer relation annihilating both 1 and a annihilates A', and by the preceding arithmetic argument it annihilates B' if short enough.

For p distinct a labels in the small a cell, the saturated lattice of relations orthogonal to 1 and a has rank p-2 and covolume <=O_p(U_a), by the wedge of 1 and the vector a after subtracting a common translate. Fixed-dimensional successive minima have product bounded by a p-dependent constant times this covolume and every nonzero integer vector has length at least one. Consequently all but O(log_X A/theta) independent relation vectors can be chosen with norm below a fixed constant times X^theta (use a smaller power slack if necessary to satisfy the |u|_1 cutoff). These vectors annihilate B'. Thus the vector B' lies in a real subspace of bounded dimension O(log_X A/theta), independently of p. This is another exact rank compression for clustered full or m-only neighbors. Bounding the number of actual large clusters from these additive relations and a divides B' is not established.

For actual full-k solutions one additionally has t_i=h_i/(a_i+s)=(D_i+1)/q in an interval of width O(J/H_D), and the exact quadratic reciprocal identity

    k_i=t_i [1+(s+q/s)/a_i+q/a_i^2] - 1/(a_i s)-1/a_i^2.

This follows from m_i=(q t_i-1)(1/a_i+1/s) and k_i=(m_i+h_i)/a_i. It supplies further integer values close to a fixed quadratic in 1/a on each t cluster, but no counting theorem for these values is asserted.

**Addendum review:** Sections 4–6 passed independent review and coordinating checks. The uniform bounded rank is independent of p at fixed positive clustering margin; the c-in-span sector is aggregate-controlled, but the complementary nonspan incidence sector remains open. No global exponent change.


## 7. Optional full-k row-dependence dichotomy

This extension applies only if all retained clustered neighbors obey the additional integer k condition. For fixed denominator labels and any occupied actual product q_j, let m_j,k_j be its two integer row vectors and f=(1/a_i+1/s)_i. The exact full equation gives

    k_j = diag(1/a_i) m_j + (s/q_j) m_j + (s/q_j) f.

Indeed m_j Q_i+(a_i+s)=k_ij a_i q_j with Q_i=q_j+a_i s. Dividing by a_i q_j gives the displayed identity.

Let M_rows be the collection of occupied m rows (rank r_m<=r_0 from section 4), and let u_j=1/q_j on that row index set. There are two exact alternatives.

(A) Some rational row dependence sum_j beta_j m_j=0 has sum_j beta_j/q_j nonzero. This can be witnessed on at most r_m+1 occupied rows: choose a row basis of r_m, and an additional row whose coefficients relative to the basis do not give the corresponding combination of u_j. Equivalently if all such basis-augmentation dependencies annihilate u then every dependence does. The beta coefficients are recovered from r_m pivot a coordinates and have polynomial height.

Summing the exact k equation with the beta coefficients cancels the diag(1/a_i) term. With gamma=s sum_j beta_j/q_j nonzero one obtains

    f = gamma^(-1) [sum_j beta_j k_j - s sum_j (beta_j/q_j) m_j].

Thus f is a rational linear combination of integer k and m rows, with coefficients determined by the at most r_m+1 actual q_j, their s and the r_m pivot denominator labels. After these data are fixed, every additional a label must divide a fixed polynomial-height common denominator P (take it also divisible by s), just as in section 5. Consequently the total clustered p-label aggregates of this full-k sector are at most X^epsilon times a polynomial whose exponent depends on r_0 but not on p: one can use the coarse bound

    X^epsilon sum_{r_m<=r_0} B^(r_m+3) A^r_m,

by counting s, the basis and extra actual q_j (at most O(B) choices each at fixed s), r_m pivot labels, divisor-many choices of each additional label, and O(B) total actual q for each final tuple. The high-tail factor of section 1 can therefore make this sector negligible by choosing p large. All basis data may depend on the occupied tuple; the bound is a union count.

(B) Every rational row dependence annihilates the vector u_j=1/q_j. Equivalently u belongs to the column space of the m-row matrix. Choose a basis of r_m rows and r_m pivot columns and solve the square linear system expressing u on these pivot columns. The resulting rational coefficients alpha_i have polynomial height and, by the dependence condition, extend to all occupied rows:

    sum_{i on pivots} alpha_i m_i(q)=1/q.

A fixed positive common denominator P of these coefficients is divisible by every occupied q (multiply the identity by P). Thus the fixed-label common-neighbor count is subpower by divisor enumeration. This still includes a generic tuple occupied at a single q, so no aggregate high-degree bound follows merely from this alternative.

In particular this dichotomy further enlarges the bounded-rank aggregate sector after the extra integer k condition, but it does NOT decide the generic nonspan, few-q tuples and does not prove the original endpoint.

**Section 7 review:** independently reviewed and coordinating proof checked. The nonspan / few-q sector remains open.
