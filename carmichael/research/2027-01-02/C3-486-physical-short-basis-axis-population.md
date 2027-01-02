# Physical short-basis-axis population after ST33

January 2. Independently audited complement to the reviewed independent-q,s obstruction in the Gemini R9 audit. Here the shape is strictly physical \(q=bc,s=b+c\), \(b,c\) coprime. We exploit the shortest actual lattice vector, rather than treating its basis and row shape as independent. Restricted sector counts only.

## Exact integer axis and population

Use the same normalized lattice \(\Phi(w,u)=(w/(AM),(uq-ws)/A)\) with determinant \(q/(A^2M)\). Choose one Gauss-reduced shortest primitive basis vector \((w_*,u_*)\), and put \(e=qu_*-s w_*\). On the large live scales where the ST33 nondegeneracy margins hold, \(e\neq0\), and
\[
 |e|\ll\sqrt{Q/M},\quad |w_*|\ll\sqrt{MQ},\quad
 |u_*|\ll |w_*|/B+|e|/Q\ll \sqrt{MQ}/B.
\]
The last comparison uses \(s\asymp C,q\asymp BC\). If \(|e|\ll \min(s,q,B^2)\) strictly (as at the cap), both \(u_*,w_*\) are nonzero: otherwise \(|e|\) is a positive multiple of s or q. Then \(|w_*|\asymp B|u_*|\) on these small-e scales, directly from \(s w_*=q u_*-e\).

Reduce the exact lattice relation modulo s:
\[
 s\mid b^2 u_*+e.
\]
For fixed positive b, signed u_*, signed e on such scales this integer is nonzero; \(|u_*|\ge1\) and \(|e|\ll B^2\) suffice. Its absolute value has polynomial X-height. An integer divisor s determines the unique c=s-b, and then w_* follows from the lattice relation. Thus dyadic populations with \(|e|\asymp E,\ |u_*|\asymp U\), \(E,U\ge1\), obey
\[
 \boxed{\#\{(b,c)\text{ with this chosen shortest-axis dyad}\}
   \ll_\epsilon X^\epsilon B E U.}                 \tag{A}
\]
The count may be capped by the trivial \(O(Q)\). No uniform distribution of inverses or reduced basis coefficients is used, and any other actual physical row masks reduce it. Equivalently, dyads \(|w_*|\asymp W_1\asymp B U\) cost \(X^\epsilon E W_1\). In particular \(e=\pm1,u_*=\pm1\) costs only \(X^\epsilon B\) physical rows: \(s\mid b^2\pm1\), rather than the artificial \(\asymp Q\) independent-q,s rows in the relaxed example.

## Retain the exact Cramer cutoff, not the enlarged \(\sqrt T\) bound

For any physical lattice point \(w=am+1\asymp AM\), \(a\asymp A\) and its second basis coordinate y, the determinant identity gives
\[
 |\sigma q y|=|e w-w_* a|
   \ll |e|AM+|w_*|A.
\]
Hence the number of nonzero y which can actually occur is
\[
 O\!\left(\frac{A( E M+B U)}{Q}\right)
   =O\!\left(\frac{A E M}{Q}+\frac{A U}{C}\right)
\]
with no added one for the integer nonzero count. A fixed nonzero y allows divisor-many a by ST33, and the y=0 branch requires \(a=|e|\) (since \(x\mid1\)). Thus, on strict small-e dyads \(E\ll A\), if the displayed upper bound for |y| is less than one with the actual fixed constants, the row has NO genuine neighbour at all. This is an exact exclusion, not a density heuristic.

Combining (A), the Cramer divisor cap, and the already-known independent fixed-k pointwise cap \(X^\epsilon(1+K)\), where \(K=M/A\), bounds the selected actual squared fibre count (and in particular all selected ordered low-gcd pairs) by
\[
 \boxed{\ll_\epsilon X^\epsilon
 \min(Q,BEU)
 \min\!\left\{(1+K)^2,\left(1+\frac{AEM}{Q}+\frac{AU}{C}\right)^2\right\}.} \tag{B}
\]
On strict \(E\ll A\) one may remove the 1 in the second square (if the Cramer upper bound <1, the count is zero); a safe proof counts only nonzero y with their exact polynomial height. All sufficiently small axis dyads are thereby controlled independently of the raw missing lemma.

## Cap consequences and honest gap

At \(X=Z^{99}\), \(A=Z^{13},B=Z^{15},C=Z^{17},M=Z^{18},Q=Z^{32},K=Z^5\), write \(E=Z^\alpha,U=Z^\upsilon\). Gauss gives \(\alpha\le7+o(1),\upsilon\le10+o(1)\), and both parameters \(\ge1\). The exponent of (B) is at most
\[
 \min(32,15+\alpha+\upsilon)
 +2\min\{5,\max(0,\alpha-1,\upsilon-4)\}.
\]
If \(\alpha<1,\upsilon<4\) by fixed margins, there are no actual neighbours: the second coordinate cannot be nonzero and \(a=|e|\) is far below A. Thus in particular \(e=\pm1,u_*=\pm1\) has no actual cap rows even though there may be divisor-many physical q,s axes of this kind.

For the whole \(e=\pm1\) sector (\(\alpha=0\)), every U dyad up to \(Z^9\) is controlled by the target \(Z^{34+\epsilon}\): for \(\upsilon\le4\) the safe exponent is \(15+\upsilon\) (strict subrange empty), for \(4\le\upsilon\le9\) it is \(7+3\upsilon\le34\). Equivalently the w_* range up to \(Z^{24}\) is controlled. At largest \(U\asymp Z^{10}\) (\(w_*\asymp Z^{25}\)), the safe bound is \(Z^{35+\epsilon}\), not the endpoint. The whole physical \(e=\pm1\) population is at most \(Z^{25+\epsilon}\) rows, compared with \(\asymp Z^{32}\) artificial relaxed rows in the countermodel. This is a useful physical rarity bound and a selected small-axis pruning, but does not prove a sharp bound for all \(e=\pm1\), let alone generic e. For arbitrary e dyads use the displayed exponent condition, without asserting closure beyond it.

Independent internal audit passed (A), nonzero exceptions, exact Cramer and empty rows, (B) and cap cutoff. No full endpoint is asserted.
