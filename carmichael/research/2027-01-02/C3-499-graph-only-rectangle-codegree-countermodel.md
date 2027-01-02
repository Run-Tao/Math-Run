# Graph-only diagnostic for the actual-factor rectangle and codegree architecture

January 2, cap \(X=Z^{99}\). This is a rigorously scoped combinatorial countermodel to deriving the direct pair budget from the currently proved degree bounds, shared-row codegrees and C4-free pair incidence ALONE. All physical label magnitudes and coprimalities, including \(q=bc,s=b+c\), can be retained. **No actual m,k or necessary difference congruence is imposed**, so this is not a counterexample to the physical full equations, nor to the desired endpoint theorem.

Choose disjoint sets of prime labels in fixed dyadic intervals with cardinalities
\[
 A_0\asymp Z^{13}/\log Z,\qquad
 B_0\asymp Z^{15}/\log Z,\qquad
 C_0\asymp Z^{17}/\log Z
\]
(using the prime number theorem, or fixed-width comparable prime dyads). All ordered labels \(a<b<c\) are therefore pairwise coprime and distinct a-pairs have r=1. Let \(L=\lfloor A_0/2\rfloor\), \(k=\lfloor c_0 Z^5\rfloor\) for a sufficiently small constant \(c_0>0\). The latter is below the actual pointwise K-scale.

Independently for each b choose uniformly L active columns c from all \(C_0\). For each active pair b,c independently choose a uniformly random k-element subset of all \(A_0\) a labels as its abstract neighbour set. Rows not activated have zero neighbours. Mark \(F(a,b,c)=1\) on the resulting triples. The total vertices and ordered distinct a-pair incidences are exactly
\[
 N=B_0 L k\asymp Z^{33}/(\log Z)^2,\qquad
 E=B_0 L k(k-1)\asymp Z^{38}/(\log Z)^2.
\]
Thus N satisfies the actual BM-size cap, while E exceeds the direct \(Z^{34+o(1)}\) budget by almost four powers. The pair graph at each fixed a pair has edges b,c where both selected.

The following simultaneous properties hold with probability \(1-o(1)\).

* For fixed a,b the degree is a binomial of mean \(L k/A_0\le k/2\). For fixed a,c it is a binomial of mean \(B_0(L/C_0)(k/A_0)\ll Z^3\), since choices for different b are independent. Chernoff's bound and polynomially many labels show all degrees are \(O(k)\). These reproduce the genuine fixed-(a,physical factor) divisor-scale upper bounds.
* For distinct physical rows, conditioned on both being active, their neighbour sets are independent uniform k-subsets. For any fixed integer \(j\ge1\), the probability that their intersection has at least j members is at most
\[
 \binom{A_0}{j}(k/A_0)^{2j}
 \ll_j (k^2/A_0)^j.
\]
The estimate follows by a union over j common labels (sampling without replacement has probability at most \((k/A_0)^j\) that a fixed j-subset is included). Here \(k^2/A_0\ll Z^{-3}\log Z\). A union bound over \(O((B_0 C_0)^2)\le Z^{64}\) ordered row pairs with, say, j=30 shows all these codegrees are bounded by an absolute constant. This is stronger than (17)'s \(X^\epsilon(1+M/(q,q'))\) in this abstract model, with actual physical q=bc.
* For a fixed distinct a-pair and b, its degree is binomial with mean \(L(k)_2/(A_0)_2=O(k^2/A_0)\). For a fixed pair and c its mean is \(B_0(L/C_0)(k)_2/(A_0)_2=O(Z^{-5}\log Z)\). The choices over c at fixed b are independent once the active columns are fixed; the choices over b at fixed c are independent. The elementary binomial factorial moment upper bound for probability ≥j is \(\mu^j/j!\) when mean is \(\mu\). Union over ≤\(O(A_0^2(B_0+C_0))\le Z^{43}\) with j=30 gives all these fixed-pair row/column degrees bounded by an absolute constant. In particular every pair graph has \(E_{a_1,a_2}\ll B_0\ll Z^{15}\), stronger than the current \(M=Z^{18}\) raw per-pair cap, and meets (5) and all size bounds at r=1.

The expected number of genuine distinct-coordinate 2×2×2 cubes of marked triples (equivalently genuine C4 in any fixed a-pair graph, with fixed ordering up to constant) is at most
\[
 O(A_0^2 B_0^2 C_0^2)
     (L/C_0)^4 (k/A_0)^8
 \ll Z^{10}(\log Z)^{O(1)}.
\]
Indeed for two distinct b's the probabilities that each chooses both specified distinct c's multiply; each is \((L)_2/(C_0)_2\ll(L/C_0)^2\). Given activation, all four distinct row neighbour sets choose both prescribed a's independently with probability \((k)_2/(A_0)_2\ll(k/A_0)^2\) each. The exponent is \(2(13+15+17)+4(13-17)+8(5-13)=10\). Markov therefore gives at most \(Z^{11}\) genuine cubes with probability \(1-o(1)\). Intersect with the above events of probability \(1-o(1)\), and fix one realization satisfying all.

Delete one marked incidence in each remaining cube until no cube persists (at most the original \(Z^{11}\) deletions). Each deletion lowers E by at most \(2k\), since its row degree was at most k. Hence loss of E is \(O(Z^{16})\), negligible compared with \(Z^{38}/(\log Z)^2\). All degree and codegree upper bounds persist under deletions, and every fixed a-pair graph is now exactly C4-free, giving the precise diagonal-only weighted fourth trace (15) for any bounded edge masks/phases on these graphs. The size of each pair graph and its degrees in fact make aggregate trace bounds substantially smaller than the established allowances.

If desired, also delete every marked incidence with \(a\mid b+c\): since a is prime of size \(Z^{13}\) and \(s\asymp Z^{17}<a_{\min}^2\), at most one such prime label divides s on each physical row. This incurs at most \(B_0 L\) further deletions and \(O(B_0 L k)\ll Z^{33}\) additional pair loss, still negligible. Then all remaining incidences satisfy \((a,s)=1\), hence the actual low individual gcd mask as well.

Thus this construction simultaneously satisfies physical factor shapes and coprimalities, pointwise single fibre cap, N≤BM, all the current degree/codegree and C4-free combinatorial conclusions, but \(E=Z^{38-o(1)}\). It shows that these **graph-only consequences** of the arithmetic cannot, even jointly, imply a smaller count. The missing information is exactly the arithmetic congruence/difference/anchor coupling; the countermodel intentionally does not claim to satisfy it. No lower bound on the actual Carmichael count or on any genuine fully constrained residue model follows.

Independent internal audit passed the probabilistic estimates and restricted graph-only scope.


## Update with the new C3-487 pointwise cap

The construction above used the older elementary \(K=Z^5\) bound. After the independently audited transposed PR14 full-neighbour cap \(Z^\vartheta\), \(\vartheta=335/109<5\), the graph-only countermodel can be adapted without claiming a physical congruence model.

Keep the same physical prime sets, but choose
\[
 k=\lfloor c_0 Z^\vartheta\rfloor,\qquad
 L=\left\lfloor \frac{A_0 Z^5}{2k}\right\rfloor
   \asymp Z^{18-\vartheta}/\log Z<C_0.
\]
The random graph is generated exactly as above. Then \(N=B_0 L k\asymp Z^{33}/\operatorname{polylog}Z\) still meets BM, and
\[
 E=B_0 L k(k-1)\asymp Z^{33+\vartheta}/\operatorname{polylog}Z
   = Z^{3932/109-o(1)},
\]
still exceeding the direct \(Z^{34+o(1)}\) by more than two powers. All row degrees are at most k, so in particular the new pointwise fibre cap is met.

Fixed (a,b) degree mean is ≤\(Z^5/2\), (a,c) mean \(O(Z^3)\), still meeting the respective genuine fixed-(a,b), fixed-(a,c) bounds with Chernoff. The shared-row codegree mean is \(k^2/A_0\ll Z^{2\vartheta-13}\log Z\), and the analogous fixed-pair row and column means are \(O(Z^{\vartheta-8}\log Z)\), \(O(Z^{\vartheta-10}\log Z)\); all are tiny negative powers, so exactly the same polynomial union bounds with j=30 apply. The cube expectation exponent becomes
\[
 90+4[(18-\vartheta)-17]+8(\vartheta-13)
   =4\vartheta-10=250/109\approx 2.294<11.
\]
Delete at most \(Z^{11}\) incidences by the same Markov argument to make every pair graph exactly C4-free; this loses only \(O(Z^{11+\vartheta})\) pairs. The optional removals \(a\mid b+c\) cost at most one per active row and \(O(N)\) pairs, still negligible. The genuine degree/codegree/trace graph constraints now remain satisfied even with the newer pointwise cap, but the exact t/m congruences remain intentionally absent. This preserves the rigorously delimited graph-only diagnostic at the revised strongest cap, not an arithmetic or endpoint counterexample.

Independent internal review also checked the modified fibre-cap construction. The model intentionally omits arithmetic congruences and is not a Carmichael counterexample.
