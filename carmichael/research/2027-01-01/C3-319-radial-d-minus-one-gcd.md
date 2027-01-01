# C3-319: Large common divisor of the stationary radial carrier and D-1

January 1, 2027. Restricted absolute estimate in the smooth C3-311 triple-transformed representation, not a generic signed-discrepancy estimate.

For the adjacent boxes use \(a\asymp A\), \(b,c\asymp B\), \(r\asymp R\), \(k\asymp K\), \(A=B\rho\), \(B\ll R\lesssim L=B\rho^{-1/3}\), \(P=RK\rho^2\), \(H=BK\rho^2\), \(U=HB/P\asymp B^2/R\), and \(D=1+a^2k\). Here all scales have polynomial height, \(P\ll B^2\), \(s=b+c\), \(E=bc+a s\), and central radial modes have \(h\asymp H>0\), \(t=hE-Ds\). C3-311 gives a smooth leading radial weight on each such mode whose absolute size is
\[
 O_J((R/L)(1+|t|/U)^{-J}).
\]
The following deletion is additional to its earlier condition involving \((E,s)\) and \((t/w,D s/w)\).

**Proposition.** The whole sector
\[
 \gcd(h,D-1)\ \gtrsim\ \sqrt P
\]
contributes \(O_\epsilon(X^\epsilon B\rho^{1/3})\) per fixed \(a,k\) to the smooth signed radial sum, by absolute estimation. Thus it has aggregate endpoint-compatible cost \(O_\epsilon(X^\epsilon MB\rho^{1/3})\) after summing \(a,k\).

Proof. Fix \(a,k\). For each admissible mode let \(d=\gcd(h,D-1)\) and \(h=d h_1\). There are divisor-many choices of \(d\mid D-1=a^2k\), a positive integer. Put
\[
 C=(D-1)/d,\qquad n=(t+s)/d.
\]
The latter is an integer, including when \(t=0\), because \(hE-Ds=t\) and \(D\equiv1\pmod d\). The exact identity becomes
\[
 h_1 E-C s=n,\qquad
 {\big(h_1 b-(C-a h_1)\big)}{\big(h_1 c-(C-a h_1)\big)}
 =(C-a h_1)^2+h_1 n.                         \tag{1}
\]
Given \(a,k,d,h_1,n\), the RHS is fixed. For central near modes with \(|t|\le X^\zeta U\) for a sufficiently small fixed positive \(\zeta\), both factors on the left of (1) are positive and comparable to \(h_1 B\). Indeed
\[
 C/h_1-a=(D-1)/h-a=bc/s-(t+s)/(h s).
\]
Since \(b-bc/s=b^2/s\asymp B\) and similarly for \(c\), the correction \((t+s)/(h s)=o(B)\) uniformly on the stated boxes. Thus (1) is a nonzero integer of polynomial height, and divisor factorization determines only \(O_\epsilon(X^\epsilon)\) ordered positive pairs \(b,c\) for each fixed parameter tuple.

For a height window \(|t|\le U_0\), with \(U\le U_0\le X^\zeta U\), there are
\[
 O(H/d)\quad\text{choices of }h_1,\qquad O(1+(B+U_0)/d)\quad\text{choices of }n .
\]
The first bound absorbs the usual additive 1 because an occupied dyad has \(h=d h_1\asymp H\), hence \(H/d\gg1\) up to a fixed constant. For \(d\gtrsim\sqrt P\), their product is bounded by
\[
 \ll H/\sqrt P + HB/P + H U_0/P \ll U_0.
\]
Specifically \(HB/P\asymp U\), \(H/P\asymp B/R\lesssim1\), and \(H/\sqrt P\asymp U\sqrt P/B\lesssim U\) since \(P\ll B^2\). Divisor-many choices of \(d\) therefore give at most \(O_\epsilon(X^\epsilon U_0)\) modes in this whole sector. No pairwise coprimality, primality or squarefree conditions have been used.

Use dyadic windows \(U_0=2^jU\) up to \(X^\zeta U\) and sum against the radial decay. The remaining central modes beyond this truncation are negligible by their polynomial total count and choosing \(J\) sufficiently large (uniformly fixed in the stated boxes). The absolute contribution is \(O_\epsilon(X^\epsilon (R/L)U)=O_\epsilon(X^\epsilon B^2/L)\), as claimed.

This criterion also covers the narrower \(\gcd(h,a^2)\gtrsim\sqrt P\), but retaining the entire \(D-1\) is stronger. It uses that \(t+s\) is divisible by \(d\), not that \(t/w\) is divisible by the common divisor from C3-311. No claim is made that the criteria are disjoint, exhaust generic modes, or apply directly to original radical-squareclass masks. Their overlap may be bounded by either absolute estimate. The smooth transform errors are already controlled as in C3-311 and are not duplicated.

**Generalized fixed-offset version.** For fixed nonzero integer \(e>0\) and fixed integer \(c_0\), if \(d\mid(h,eD-c_0)\) and \(eD-c_0\ne0\), put \(C=(eD-c_0)/d\), \(n=(e t+c_0 s)/d\), \(h_1=h/d\). Equation (1) remains valid with \(h_1\) in both factors and in the linear term on the right replaced by \(e h_1\). The absolute near-mode count for fixed \(a,k,e,c_0,d\) is then
\[
 \ll_\epsilon X^\epsilon (H/d)(1+(eU_0+|c_0|B)/d).
\]
The factor positivity follows from \(C/(e h_1)-a=bc/s-(t+(c_0/e)s)/(hs)\). This is uniform for bounded offsets \(e,|c_0|\), with constants permitted to depend on these bounds. For any finite fixed family of such offsets, \(d\gtrsim\sqrt P\) again gives the same endpoint-compatible deletion. This is not a blanket Dirichlet approximation argument with freely growing \(e,c_0\); summing a growing family entails a real additional cost. The exceptional \(eD=c_0\) is absent for fixed bounded offsets once the dyadic scales are large.



Independent mathematical cross-check: two independent reviewers and the coordinating reviewer checked the exact divisor factorization, positivity, count, bounded-offset extension, and endpoint scope. No generic or global estimate is inferred.
