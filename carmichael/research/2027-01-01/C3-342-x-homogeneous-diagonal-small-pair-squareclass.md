# C3-342: Homogeneous exact center coincidences and small pair-squareclass sectors

January 1, 2027. Two absolute restricted x-center pair estimates, separate from the C3-323 centered variance target. Both are for actual integer center labels and preserve the distinction between exact and homogeneous centers.

Use \(a\asymp A,\ k\asymp K,\ h\asymp H=A^2K/B,\ P\asymp RH/B,\ H\lesssim P\), with adjacent scales and \(0<\rho=A/B\le1\). The actual x centers are \(x=(1+a^2k)/h-a\asymp B>0\), their homogeneous versions are \(x_0=a^2k/h-a=x-1/h\asymp B>0\). Write \(\mathcal L=AKH\). All heights are polynomial in \(X\). The \(1/P\)-near pair bounds below allow fixed enlarged intervals, and count actual integer triples with multiplicity, not independently chosen rational targets.

## 1. Exact homogeneous center multiplicity

Let \(M_0(p/q)\) be the number of triples with \(x_0=p/q>0\) reduced. Then
\[
 M_0(p/q)\ll_\epsilon X^\epsilon H/q,\qquad
 \sum_{p/q}M_0(p/q)^2\ll_\epsilon X^\epsilon AKH .
\]
To prove the first bound, fix \(a\) and set \(g=(p+qa,a^2)\). Since \((p+qa,q)=1\), the homogeneous relation forces
\[
 k\ \text{a multiple of }(p+qa)/g,\qquad
 h\ \text{the corresponding multiple of }qa^2/g .
\]
Admissible positive \(h\asymp H\) count \(O(Hg/(qA^2))\), with an empty cell if the interval is too short. Let \(d=(a,p)\), \(a=d r,p=d p_1\). Since \((p_1,r)=1\),
\[
 g=d(p_1+qr,d r^2)=d(p_1+qr,d)\le d^2.
\]
Consequently
\[
 \sum_{a\asymp A}g\le\sum_{\substack{d\mid p\\d\ll A}}
 d^2 O(A/d)\ll_\epsilon X^\epsilon A^2.
\]
This proves the first estimate. For a triple yielding \(p/q\), one has \(q=h/(a^2 k,h)\). Thus
\[
 \sum M_0(p/q)^2
 \ll_\epsilon X^\epsilon\sum_{a,k,h}(a^2k,h)
 \ll_\epsilon X^\epsilon AKH ,
\]
since for fixed \(a,k\) the last gcd sum over positive \(h\asymp H\) is at most divisor-many terms \(d\cdot O(H/d)\), \(d\mid a^2k\).

Any actual near pair whose homogeneous centers agree belongs to this diagonal-order sector, regardless of its \(1/h-1/h'\) correction. In particular at balance, where that correction has scale at most a fixed multiple of \(1/P\), possible near clusters produced by the finite \(+1/h\) term along an exact homogeneous class are controlled. This does not identify exact homogeneous equality with all actual near pairs.

## 2. Small squarefree kernel of the two coefficient products

Fix \(Q\ge1\) of polynomial height. The number of actual near pairs \(|x-x'|\ll1/P\) with
\[
 \operatorname{sf}(h k h' k')\le Q
\]
is \(O_\epsilon(X^\epsilon AKH\sqrt Q)\). Here \(\operatorname{sf}\) denotes squarefree kernel; \(Q=1\) is the rational square-discriminant sector.

Indeed write \(h k=d_1 u_1^2,\ h'k'=d_2 u_2^2\), with \(d_1=r u,\ d_2=r v\) squarefree, \(r,u,v\) pairwise coprime and \(uv\le Q\). The product choices for each fixed \(r,u,v\) cost \(O(HK/(r\sqrt{uv}))\) on occupied ranges. Each product has divisor-many factorizations into admissible \(h,k\) and \(h',k'\). Thus their total number, dropping all coprimality in the upper bound, is
\[
 \ll_\epsilon X^\epsilon HK
 \sum_{r\ll HK}\frac1r
 \sum_{\substack{u,v\ge1\\uv\le Q}}\frac1{\sqrt{uv}}
 \ll_\epsilon X^\epsilon HK\sqrt Q .
\]
For each such choice and each integer \(a\asymp A\), the near condition determines at most \(O(1)\) integers \(a'\). To see this, \(x'(a')=(1+a'^2k')/h'-a'\) has positive derivative
\[
 x'{}'(a')=2a'k'/h'-1=1+2x'/a'-2/(a'h')\asymp B/A
\]
on positive stationary support \(x'\asymp B\). The admissible range lies on the increasing branch of this convex quadratic, so the interval covering a \(1/P\)-neighborhood has length \(O(A/(BP))\ll1\). Multiplying by \(O(A)\) proves the pair estimate. In particular \(Q\lesssim\rho^{-2/3}\) gives the allowed \(O_\epsilon(X^\epsilon AKH\rho^{-1/3})\) positive near-pair scale for this sector. It includes equal squareclasses of \(hk,h'k'\), which can appear in the indefinite Pell norm obtained by completing squares in two distinct labels.

The argument imposes no primality or gcd restrictions beyond the indicated squarefree kernel condition. Both statements independently passed the hostile mathematical review. They are counts of special near-pair subfamilies, not a signed subtraction of a continuous mean and not a proof of the C3-323 variance. Generic separated labels with unequal homogeneous centers and large pair squarefree kernel remain uncontrolled. No global exponent change is claimed.

Independent review and coordinating review checked the exact multiplicities and derivative argument. No general centered variance estimate.
