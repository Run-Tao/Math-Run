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
