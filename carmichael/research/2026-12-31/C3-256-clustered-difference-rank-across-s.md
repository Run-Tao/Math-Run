# C3-256 — Clustered difference rank compression across all sums s

This is an exact extension of the clustered higher-order rank dichotomy, now with arbitrary actual sums \(s=b+c\) across occupied products for one prescribed \(a\)-tuple. It controls one bounded-rank aggregate sector, and strengthens the complementary fixed-label divisor bound; the complementary aggregate of mostly unique-fiber tuples is still open. It is not a proof of the endpoint.

## 1. Difference projection eliminates s

Use the same actual m-only neighbors and common \(D\)-cells as in the clustered p-tuple notes. Fix \(p\ge2\) distinct ordered \(a_i\asymp A\), but **do not fix \(s\)**. Occupied actual factor labels \((b,c)\), \(q=bc\asymp Q\), \(s=b+c\asymp B\), have each \(a_i\) a unit modulo \(q\), and one positive \(m_i\asymp M\ll Q\) with \(m_i+\bar a_i\equiv-\bar s\pmod q\). The \(p\) rational \(D_i=m_i/(1/a_i+1/s)\) are in a common \(D\)-cell of width \(O(AM/H)\) where \(H=\lceil J X^\theta\rceil\), \(J=AM/Q\gtrsim1\), and \(\theta>0\) is fixed. The cell index is allowed to vary among the occupied actual labels.

Let \(L_a=\operatorname{lcm}(a_1,\ldots,a_p)\) and use coordinate differences to the last label:
\[
d_i=m_i-m_p,\qquad c'_i=L_a(1/a_i-1/a_p),\quad 1\le i<p.
\]
The fixed integer vector \(c'\) is nonzero since the \(a_i\) are distinct. It depends on no \(s\). For each occupied \(q\), use its inverse \(t=\bar q\bmod L_a\), \(1\le t<L_a\), and \(n=(qt-1)/L_a\). Subtracting the two actual inverse congruences gives
\[
d_i\equiv-(\overline{a_i}-\overline{a_p})\pmod q,
\qquad d=n c'-q z'
\]
for some integer vector \(z'\in\mathbf Z^{p-1}\). The second identity follows since \(L_a n\equiv-1\pmod q\).

With any center \(D_*\) of the occupied cell,
\[
d_i=D_*(1/a_i-1/a_p)
+(D_i-D_*)(1/a_i+1/s)-(D_p-D_*)(1/a_p+1/s).
\]
Therefore \(d\) has transverse distance \(O_p(M/H)\) from the fixed line through \(c'\), uniformly in the actual \(s\) and cell index. It follows from the exact difference representation that every occupied \(z'\) across all actual \(s\)'s has transverse distance
\[
O_p(\Delta),\qquad \Delta=M/(QH)\ll 1/(A X^\theta)
\]
from this same line, and norm \(O_p(L_a/A)\). Indeed \(n/q=t/L_a-1/(qL_a)\), and \(\|d/q\|\ll M/Q\ll1\), while \(L_a/A\gg1\).

Let \(C'\) be the primitive integer direction of \(c'\), and let \(S'\) be the saturated integer lattice in the common real span of \(C'\) and **all** such \(z'\) across the occupied actual labels. Its rank \(r\ge1\) and covolume \(D_{S'}\) obey the usual integer wedge upper bound
\[
D_{S'}\ll_p (L_a/A)\Delta^{r-1},
\tag{1}
\]
by choosing independent actual vectors from \(C'\) and the occupied \(z'\)'s and expanding their wedge into longitudinal and transverse components. At most one longitudinal component can occur; the span lattice is saturated, so its covolume is no larger than that of the chosen vectors.

## 2. Support-minor lower bound, uniformly in s

The annihilator lattice in \(\mathbf Z^{p-1}\) has rank \(h=p-1-r\) and the same covolume \(D_{S'}\) as the saturated lattice \(S'\). Extend each annihilator vector \(v\) by one coordinate \(v_p=-\sum_{i<p}v_i\), an integer embedding into \(\mathbf Z^p\) of fixed \(p\)-dependent covolume distortion. Its reciprocal relation is
\[
\sum_{i=1}^p (L_a/a_i)v_i=0
\]
because \(v\cdot c'=0\). This uses only the prescribed \(a_i\).

For completeness, adopt the prime-level support factors \(d_S\) for these \(p\) labels. If \(I\) is any nonzero \(h\times h\) coordinate minor of an integral basis for the extended annihilator, then the minor is divisible by \(\prod_{\varnothing\ne S\subseteq I}d_S\). Primewise, let \(e\) be the maximum valuation of the \(a_i\), and \(e_{\mathrm{out}}\) the maximum outside \(I\). The row reciprocal relation restricts to one congruence modulo \(p_0^{e-e_{\mathrm{out}}}\) for the prime \(p_0\), with a unit coefficient inside \(I\) when the exponent is positive. Replace that minor column by the indicated combination: its determinant is multiplied by a \(p_0\)-unit, and the column is divisible by \(p_0^{e-e_{\mathrm{out}}}\). This is exactly the valuation of the indicated support product. If \(h=0\), the empty-minor convention makes this assertion trivial.

The outside set has size \(r+1\); each support not contained in \(I\) occurs in at least one outside label. Consequently the nonzero minor, and hence the extended annihilator covolume, is at least a fixed \(p\)-dependent multiple of \(L_a/A^{r+1}\). It follows that
\[
D_{S'}\gg_p L_a/A^{r+1}.
\tag{2}
\]
Combining (1) and (2) yields \(X^{\theta(r-1)}\ll_p A\). In particular the common occupied difference rank \(r\) is bounded independently of the fixed tuple order \(p\), in any hard region of fixed polynomial upper exponent for \(A\).

The difference rows \(d(q,s)\) span together with \(c'\) precisely the same real space as \(C'\) and the occupied \(z'\)'s, by the exact representation above.

## 3. Aggregate dichotomy (including varying s)

For each prescribed \(a\)-tuple, consider the complete set of all occupied actual \((q,s)\) which make a common clustered tuple, allowing the bin to vary as above.

**Difference-span case.** Suppose \(c'\) belongs to the real span of these difference rows. Then the difference-row rank equals \(r\). Select \(r\) actual basis factor labels and \(r\) pivot coordinates in a nonsingular minor of their difference matrix. Fix the reference \(a_p\) and the \(r\) pivot \(a_i\)'s. The m values at the basis factor labels are determined uniquely by these actual labels and the short interval. The rational coefficients expressing \((1/a_i-1/a_p)_{i<p}\) in that row basis are recovered from the pivot matrix, so have polynomial height and depend only on the fixed data, not the remaining labels. For every additional eligible \(a_i\),
\[
1/a_i-1/a_p=\sum_{j=1}^r \alpha_j(m_j(a_i)-m_j(a_p)).
\]
Multiply by a positive common denominator \(P\) of the \(\alpha_j\)'s, also divisible by \(a_p\). Then \(P/a_i\) is an integer; each additional coordinate has only divisor-many possible values. The reference and pivot choices number \(O(A^{r+1})\) and \(O_p(1)\) choices of positions. Each actual basis factor label has \(O(Q)\) possibilities; these may have differing sums \(s\). Once a tuple is fixed there are at most \(O(Q)\) actual factor labels containing it. Thus the aggregate clustered p-tuple count in this entire case is
\[
\ll_{p,\varepsilon} X^\varepsilon \sum_{r\le r_0} Q^{r+1} A^{r+1},
\]
whose power exponent is bounded independently of \(p\) for fixed \(\theta\) and fixed hard scales. The choice of basis and pivots is allowed to depend on the tuple; this is a union count. As in the earlier fixed-s case, the high-degree clustered tuple transfer factor can make this entire contribution negligible by taking \(p\) sufficiently large.

**Outside-span case.** If \(c'\) is not in the span of the occupied difference rows, choose an integer vector \(\lambda\) orthogonal to every difference row and not to \(c'\). Rational nullspace elimination gives one of polynomial height from a basis of at most \(r\) rows (the tuple order is fixed). For every occupied actual product \(q\), the exact difference tuple gives \(0=\lambda\cdot d=n\lambda\cdot c'-q\lambda\cdot z'\); as \(n\) is a unit modulo \(q\), it follows that \(q\mid\lambda\cdot c'\ne0\). This is one fixed integer for the prescribed \(a\)-tuple and chosen common annihilator, simultaneously across every \(s\). Thus there are divisor-many occupied products and, for each, divisor-many actual factor labels. No additional factor \(B\) for choices of \(s\) is needed here.

One may even select a witness annihilator supported on a row-basis pivot set plus one extra coordinate: solve on the pivots for the extra coordinate's linear dependence across the occupied rows, and choose an extra coordinate where the same linear relation fails on \(c'\). The resulting nonzero numerator of the corresponding reciprocal combination depends only on those fixed pivot/reference labels and the chosen basis rows, and is independent of other coordinates.

This strengthened fixed-label conclusion still leaves the number of outside-span \(a\)-tuples uncontrolled. In particular a tuple occupied at only one actual factor label will normally be outside-span (distinct \(D_i\) do not generally force the difference row proportional to \(c'\)); a uniform subpower common-neighbor count for such tuples is not enough to estimate the total high-degree pth moment. No generic high-degree or endpoint bound is asserted.

**Internal review:** the s-independent difference projection, support-minor rank, pivot aggregate and outside-span divisor reduction passed independent inspiration/energy and coordinating mathematical checks. No external peer review. The unique-fiber aggregate and endpoint remain open.
