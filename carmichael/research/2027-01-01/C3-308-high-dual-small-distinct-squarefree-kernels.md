# C3-308: small distinct squarefree kernels in the high-dual chirp
January 1, 2027. Restricted signed spectral sector of the exact stationary dual expansion. Does not bound the all-distinct sector with arbitrary kernels, nor imply a global endpoint count.

## 1. Exact phase and sector
Use the smooth unfiltered positive Fejér majorant and stationary expansion of the reviewed high-dual chirp note (C3-307 chart). In adjacent boxes let
\[
 A=T^{3-\delta},\ B=T^3,\ K=T^{1+4\delta/3},\ M=AK,\ \rho=A/B,\ 
 L=B\rho^{-1/3},\quad 0\le\delta\le0.1.
\]
Fix a positive high-frequency dyad \(B\ll R\ll L\) (fixed comparable cutoffs harmless), \(r\asymp R\), \(k\asymp K\), \(a\asymp A\), and set \(N=RK\), \(P=N\rho^2\). For each \(a,r,k\) set \(D=1+a^2k\), \(P_r=rD/B^2\asymp P\). The leading stationary term has the exact phase
\[
 2\sqrt{rD}(\sqrt u+\sqrt v)-a(\sqrt u+\sqrt v)^2,\qquad u,v\asymp P_r,
\]
and coefficient \(i(B/P_r)W_{a,r,k}(u/P_r,v/P_r)\), where the normalized smooth compactly supported weight and all fixed-order derivatives are uniformly bounded. The Fejér coefficient has size \(O(1/L)\); the total stationary remainders were already accounted for. In particular the finite \(D\) correction is not discarded.

Write the squarefree-kernel decompositions
\[
 u=d p^2,\qquad v=e q^2,\qquad d,e\text{ positive squarefree},\quad d\ne e.
\]
They are unique. Our sector is
\[
 d,e\le D_0=P^{1/7}\rho^{4/21}.
\]
If \(D_0<2\) the sector is empty; dyadic and fixed scale constants may be absorbed. One may also require that \(d,e\) differ from the squarefree kernel of \(n=rk\), thus retaining only three mutually distinct squareclasses. That restriction is independent of \(p,q,a\) at fixed \(d,e,r,k\).

The integer terms \(-a d p^2,-a e q^2\) disappear modulo one. The resulting exact linear-bilinear phase in \(p,q\) is
\[
 \alpha p+\beta q-\vartheta pq,\quad
 \alpha=2\sqrt{rD d},\quad\beta=2\sqrt{rD e},\quad\vartheta=2a\sqrt{de}.
\]
The summation lengths are \(U=\sqrt{P/d}\), \(V=\sqrt{P/e}\) up to fixed factors. No approximation of \(\alpha,\beta\) is needed.

## 2. Weighted bilinear sum and norm spacing
For fixed \(a,r,k,d,e\), let \(S_a(d,e)\) denote the \(p,q\) leading inner sum in this sector, before multiplication by \(B/P_r\). Its weight in the normalized coordinates \(p/U,q/V\) is \(W_{a,r,k}(d p^2/P_r,e q^2/P_r)\), with uniformly bounded derivatives including first and mixed derivatives. Two-dimensional partial summation on a fixed enclosing rectangle therefore bounds the weighted sum by an absolute constant times the supremum of unweighted sums on subrectangles. Cauchy--Schwarz in the \(p\) summation, followed by the exact geometric progression bound, gives
\[
 |S_a(d,e)|^2\ll
 UV\left(U+\sum_{1\le h\ll V}
     \min(U,\|2a\sqrt{de}\,h\|^{-1})\right).
\]
Indeed, the \(q,q'\) difference eliminates the \(\alpha\) terms; the \(\beta(q-q')\) factor has modulus one. There are \(O(V)\) pairs for each difference \(h\), with the diagonal costing \(O(UV)\) before the Cauchy factor. This bound is uniform for the subrectangles, including translations, and no factorization or freezing of the smooth weight across \(a,r,k\) is assumed.

Since \(d,e\) are distinct squarefree integers, \(de\) is not a square. For any nonzero integer \(j\) with \(|j|\ll AV\), choose \(t\) nearest \(2\sqrt{de}\,j\). The integer \(4de\,j^2-t^2\) is nonzero, so
\[
 \|2\sqrt{de}\,j\|\ge
 \frac{1}{|2\sqrt{de}\,j|+|t|}\gg
 \frac{1}{\sqrt{de}\,AV}.
\]
In particular the fractional parts \(2\sqrt{de}\,m\) for distinct positive \(m\ll AV\) have mutual circular spacing at least this value. An interval of length \(O(\eta)\) contains at most \(O(1+\eta\sqrt{de}\,AV)\) such points. The product \(m=ah\) has at most divisor-many representations throughout these polynomial-height ranges. Splitting the truncated reciprocal distance into dyadic intervals (with the innermost radius \(U^{-1}\)) consequently gives
\[
 \sum_{a\asymp A}\sum_{1\le h\ll V}
       \min(U,\|2a\sqrt{de}\,h\|^{-1})
 \ll_\epsilon X^\epsilon(U+\sqrt{de}\,AV).
\]
Distances at a half-integer or near zero are included; nonzero irrationality prevents a zero denominator, though truncation also makes the expression finite. The estimate uses only the fixed quadratic norm above and a divisor bound, not an irrationality/distribution conjecture.

A second Cauchy--Schwarz, now in \(a\), yields for every fixed actual \(r,k,d,e\)
\[
 \sum_{a\asymp A}|S_a(d,e)|
 \ll_\epsilon X^\epsilon A\sqrt{UV(U+\sqrt{de}\,V)}.
\]
The \(U/A\) term from the preceding estimate is absorbed by \(U\). This is an estimate of absolute values of the already oscillatory inner sums; all dependence of \(\alpha,\beta,W\) on \(a,r,k\) was retained pointwise.

Summing over \(d,e\le D_0\) (and enlarging to all positive integers for the bound) gives
\[
 \sum_{d,e\le D_0}\sqrt{UV(U+\sqrt{de}\,V)}
 \ll P^{3/4}\bigl(D_0^{5/4}+D_0^{7/4}\bigr)
 \ll P^{3/4}D_0^{7/4}.
\]
The first term is from \(U\sqrt V=P^{3/4}d^{-1/2}e^{-1/4}\).
The second is from \((de)^{1/4}\sqrt U\,V=P^{3/4}e^{-1/4}\).
Thus after summing actual \(r,k\) (there are \(O(N)\) such pairs), using the leading amplitude \(B/P_r\asymp B/P\) and Fejér coefficient \(O(1/L)\), the whole sector costs
\[
 \ll_\epsilon X^\epsilon\frac{A N B}{L}P^{-1/4}D_0^{7/4}
 \ll_\epsilon X^\epsilon MB\rho^{1/3}.
\]
The last step uses \(R\ll L\) and the stated \(D_0\). This holds for all positive integer \(a,k\) in the boxes, without parity or squarefree assumptions on them.

## 3. Intersections with previously removed sectors
The \(u,v\) squareclass coincidence is excluded by \(d\ne e\); the \(n,u\) and \(n,v\) squareclass coincidences can be removed at fixed \(d,e,r,k\), or their previously bounded absolute contributions can be used. For the high-dual large-gcd sectors C3-307, write
\[
 G_1=\sqrt{BP}\,\rho^{-1/3},\qquad
 G_2=P^{3/4}B^{1/4}\rho^{-1/6}.
\]
We exhibit absolute bounds for intersections, so no signed union argument freezes a discontinuous coprimality or gcd mask. At most \(O(\sqrt{PD_0})\) labels \(u\) (and similarly \(v\)) have squarefree kernel at most \(D_0\).

* With \(\gcd(n,u)\ge G_1\), fix such a label \(u\). The possible gcd's are divisor-many divisors of \(u\), and each contributes \(O(N/G_1)\) possible \(n\) (additive constants are absorbed since \(N\gg P\)). Thus the number of \((n,u,v)\) in the intersection is \(O_\epsilon(X^\epsilon NP D_0/G_1)\). The \(n,v\) case is symmetric.
* With \(\gcd(u,v)\ge G_2\), fix \(u\). Divisor-many gcd choices give \(O_\epsilon(X^\epsilon P/G_2)\) possible \(v\), even before the latter kernel restriction. The intersection has \(O_\epsilon(X^\epsilon NP\sqrt{PD_0}/G_2)\) triples.

Both are \(O_\epsilon(X^\epsilon NP\rho^{1/3})\): \(D_0/G_1\le\rho^{1/3}P^{-5/14}B^{-1/2}\); also \((\sqrt{PD_0}/G_2)/\rho^{1/3}\le P^{-5/28}B^{-1/4}\rho^{-1/14}\ll1\) in the high adjacent dyads. Grouping \(n=rk\) introduces divisor-many representations, and multiplying by \(A(B/P)/L\) proves endpoint-compatible absolute contributions for these intersections. Higher intersections cost no more. Therefore this additional small-kernel sector can be joined to the earlier signed squareclass and large-gcd deletion union by inclusion-exclusion. The proof never applies geometric progressions after imposing a discontinuous gcd mask on \(p,q\).

## 4. Limit
The genuinely generic high-dual region can now be restricted away from simultaneous small, distinct squarefree kernels \(d,e\le P^{1/7}\rho^{4/21}\), in addition to the previously treated squareclass coincidences and large-gcd sectors. The all-distinct region with one or both large kernels remains unbounded at the required signed mean. No complete conjecture proof, global exponent change, external novelty claim or full spectral estimate follows.


## Independent audit

The independent reviewer passed the exact linear-bilinear phase, quadratic norm spacing, dyadic truncated reciprocal sum, summations in a and squarefree kernels, and every intersection estimate. The coordinator independently verified the same steps. This is a restricted signed spectral estimate, not control of the generic all-distinct sector or a global exponent change.

## 5. Strengthened kernel threshold by continued-fraction block discrepancy
The spacing bound of section 2 can be upgraded uniformly in the same quadratic coefficient \(\xi=2\sqrt{de}\). For any integer \(q\ge1\), the elementary norm gives \(\|q\xi\|\gg1/(\sqrt{de}\,q)\). If \(q_i\) are the continued-fraction convergent denominators, the inequality \(\|q_i\xi\|<1/q_{i+1}\) therefore gives \(q_{i+1}\ll\sqrt{de}\,q_i\); all partial quotients are \(O(\sqrt{de})\). For any consecutive block of \(q_i\) integers, compare the fractional parts of their multiples of \(\xi\) to a translated grid with spacing \(1/q_i\) arising from the convergent \(p_i/q_i\). The circular errors relative to that translated grid are at most \(q_i|\xi-p_i/q_i|\le1/q_i\), since the common initial translation is kept exact. Hence the discrepancy of this block in any circular interval is \(O(1)\). Greedy decomposition of the first \(M_0\) integers into such consecutive blocks uses \(O(\sqrt{de})\) blocks per denominator level (by the next-denominator bound) and \(O(\log(2M_0))\) levels (by at least Fibonacci growth). Consequently the number of \(m\le M_0\) with \(\|\xi m\|\le\eta\) is
\[
 O\bigl(\eta M_0+\sqrt{de}\log(2M_0)\bigr).
\]
Taking \(M_0\asymp AV\) and using divisor multiplicity for \(m=ah\), the dyadic truncated reciprocal sum from section 2 is strengthened to
\[
 \sum_{a\asymp A}\sum_{1\le h\ll V}
 \min(U,\|2a\sqrt{de}\,h\|^{-1})
 \ll_\epsilon X^\epsilon(AV+U\sqrt{de}).
\]
The Cauchy bound is consequently
\[
 \sum_a |S_a(d,e)|\ll_\epsilon X^\epsilon A
   \sqrt{UV(U+V+U\sqrt{de}/A)}.
\]
For \(d,e\le D_1=P^{1/5}\rho^{4/15}\) we have \(\sqrt{de}\le D_1\ll A\) uniformly in the adjacent high dyads. Hence \(U\sqrt{de}/A\) is absorbed in \(U\). Summing \(U\sqrt V+\sqrt U\,V\) over these \(d,e\) gives \(O(P^{3/4}D_1^{5/4})\), so the same normalization leads to \(X^\epsilon MB P^{-1/4}D_1^{5/4}=X^\epsilon MB\rho^{1/3}\).

All absolute intersection arguments of section 3 continue to apply with \(D_1\): \(D_1/G_1\ll\rho^{1/3}\) and \(\sqrt{PD_1}/(G_2\rho^{1/3})=P^{-3/20}B^{-1/4}\rho^{-1/30}\ll1\). Thus the strengthened endpoint-compatible restriction is **both distinct squarefree kernels at most \(P^{1/5}\rho^{4/15}\)**. This is still a restricted sector and supplies no generic large-kernel estimate.

Independent review: the continued-fraction block strengthening was derived by the harmonic reviewer, written by the arithmetic reviewer, and independently passed by the inspiration reviewer and coordinator. The preceding restricted scope is retained.

### 5a. Asymmetric dyadic kernel budget
One may retain the asymmetry in the strengthened summation. Suppose \(d\asymp D_s\), \(e\asymp E_s\), with \(1\le D_s\le E_s\); the reverse ordering is symmetric. If
\[
 D_s^2 E_s^3\le P\rho^{4/3},
 \tag{A}
\]
then \(D_s\le D_1=P^{1/5}\rho^{4/15}\), and
\((D_s E_s)^{5/2}\le D_s^2E_s^3\) gives \(\sqrt{D_sE_s}\le D_1\ll A\). Thus the term \(U\sqrt{de}/A\) is still absorbed in \(U\) in the continued-fraction Cauchy estimate. The two sums \(U\sqrt V\) and \(\sqrt U V\) over the asymmetric dyadic boxes are at most
\[
 O(P^{3/4}[D_s^{1/2}E_s^{3/4}+D_s^{3/4}E_s^{1/2}])
   \ll P^{3/4}D_s^{1/2}E_s^{3/4}
   \le P\rho^{1/3}
\]
by (A). The same normalization therefore gives the endpoint contribution in each such dyad.

The absolute intersections remain controlled: the \(n,u\) or \(n,v\) large-gcd intersections now have mass \(O_\epsilon(X^\epsilon N P\sqrt{D_sE_s}/G_1)\), which is no larger than the preceding symmetric bound up to constants. For the \(u,v\) large-gcd intersection fix the label on the smaller-kernel side (at most \(O(\sqrt{P D_s})\) possibilities), giving \(O_\epsilon(X^\epsilon NP\sqrt{P D_s}/G_2)\), again no larger. Thus one may sum the asymmetric dyadic union, with condition (A) or its symmetric version, with logarithmic losses absorbed into \(X^\epsilon\). Every condition here concerns the squarefree kernel labels, not a discontinuous restriction on their scale variables \(p,q\), so the rectangular oscillatory argument is unaffected. The distinct-squareclass and high-dual restrictions remain the same.

Independent geometry reviewer and coordinator passed the asymmetric thresholds and intersection counts. No broader signed estimate is claimed.

## 6. A complementary two-small-kernel sector involving \(n=rk\)
The preceding argument kept \(n\) arbitrary and bounded two squarefree kernels of \(u,v\). A distinct alternative handles the squarefree kernels of \(n,u\) (or \(n,v\)) simultaneously, without treating the divisor weights of \(n=rk\) as smooth.

In the same high dyad write
\[
 n=f t^2=rk,\qquad u=d p^2,
\]
where \(f,d\) are distinct squarefree kernels in dyadic ranges \(F_s,D_s\) respectively. Keep the original label \(v\) fixed for the inner argument, and assume its squarefree kernel differs from both \(f,d\). The respective scale-variable lengths are
\[
 T_f=\sqrt{N/f},\qquad U=\sqrt{P/d}.
\]
The overlapping squareclass sectors were already treated, and this exclusion concerns only the fixed kernel labels.

Normalize the original amplitude for each \(a,r,k\) as \(B/P\) times a uniformly bounded factor \(P/P_r\); similarly normalize the original signed Fejér coefficient as \(1/L\) times a bounded factor. Keep both bounded factors, and all constant phases, as arbitrary weights in the following inner sum. For fixed \(a,v,f,d\), group all actual \((r,k)\) with \(rk=f t^2\); each \(t\) has divisor-many representations, but the weights need not vary smoothly with \(t\). Up to a constant phase depending on the actual \(r,k,a,v\), the exact \(p\)-dependent phase from the stationary action is
\[
 \gamma_{r,k}p,\qquad
 \gamma_{r,k}=2\sqrt d\,(\sqrt{r(1+a^2k)}-a\sqrt v).
\]
The integer term \(-ad p^2\) has disappeared. Crucially,
\[
 \sqrt{r(1+a^2k)}
 =a\sqrt f\,t+O\!\left(\frac{r}{a\sqrt n}\right),
 \qquad
 |\gamma_{r,k}-2a\sqrt d\,(\sqrt f\,t-\sqrt v)|\ll Q_0/U,
 \quad Q_0=\max(1,R/B)\ll\rho^{-1/3}.
\]
Indeed the square-root difference multiplied by \(\sqrt d\,U\) is \(O(R\sqrt P/(A\sqrt N))=O(R/B)\). We retain the error through enlarged near-integer windows below, rather than replace the phase.

Let \(Z_{a,v,f,d}\) denote the inner sum over all these \(t,(r,k),p\) with the normalized weights and constant phases. The \(p\)-weight of each summand is smooth in \(p/U\), supported in a fixed positive normalized interval and of uniformly bounded variation, as follows from the stationary amplitude \(W_{a,r,k}(dp^2/P_r,v/P_r)\). Extend them all to a common \(p\)-interval with length \(O(U)\). Cauchy--Schwarz first in \(p\), then expansion, and one-dimensional partial summation for each product of two actual weights give
\[
 |Z_{a,v,f,d}|^2
 \ll_\epsilon X^\epsilon U T_f
 \left[U+\sum_{1\le h\ll T_f} {\cal M}(a,h)\right],
\]
where the diagonal \(t=t'\) uses the trivial \(O(U)\) geometric bound, the pairs with \(h=|t-t'|\) number \(O(T_f)\), and divisor-many representations of each \(t\) are absorbed in \(X^\epsilon\). Here one may take the following nonnegative majorant, independent of the individual \(t,t',r,k\) once \(h\) is fixed:
\[
 {\cal M}(a,h)\ll
 U \sum_{0\le j\ll\log(2U)}
   2^{-j}\mathbf1_{\{\|2a\sqrt{df}\,h\|
                      \ \ll (2^j+Q_0)/U\}} .
\]
If the indicated window has fixed positive width or greater, interpret that indicator as \(1\). This is the usual dyadic majorant of \(\min(U,\|\gamma-\gamma'\|^{-1})\), widened by the uniform correction. Products of weights belonging to different \(r,k\) have bounded variation in \(p/U\), so this geometric estimate does not assume smoothness of any \(t\)- or \(n\)-weight.

Now \(df\) is nonsquare. The continued-fraction block-discrepancy proof of section 5 applies to the irrational \(2\sqrt{df}\). Group the product \(a h\ll A T_f\) by its divisor-many representations. The number of products in a window of width \(O(\eta)\) is at most
\[
 O_\epsilon\!\left(X^\epsilon(\eta A T_f+\sqrt{df})\right)
\]
(the logarithmic discrepancy is absorbed). The trivial bound is used for windows of fixed positive width. Applying this to the preceding dyadic majorant yields
\[
 \sum_{a\asymp A}\sum_{1\le h\ll T_f}{\cal M}(a,h)
 \ll_\epsilon X^\epsilon(A T_f Q_0+U\sqrt{df}),
\]
where a possible \(A T_f\log(2U)\) is absorbed by \(X^\epsilon Q_0\), as \(Q_0\ge1\). Another Cauchy--Schwarz in \(a\) now gives
\[
 \sum_{a\asymp A}|Z_{a,v,f,d}|
 \ll_\epsilon X^\epsilon A
 \sqrt{U T_f\bigl(U+Q_0 T_f+U\sqrt{df}/A\bigr)}.
\]

Suppose the kernel dyads satisfy
\[
 D_s^2 F_s^3\le N\rho^{-8/3},\qquad D_s^3 F_s^2\le N.
 \tag{B}
\]
They imply \((D_sF_s)^5\le N^2\rho^{-8/3}\) and hence
\(\sqrt{df}\ll N^{1/5}\rho^{-4/15}\ll A\) on the adjacent high dyads. Absorb the last term into \(U\). Summing the two square-root terms over the fixed squarefree kernels in these dyads gives
\[
 \begin{split}
 \sum_{d\asymp D_s,f\asymp F_s}
  \left(U\sqrt{T_f}+\sqrt{Q_0}T_f\sqrt U\right)
 &\ll N^{3/4}
 \left(\rho D_s^{1/2}F_s^{3/4}
      +\sqrt{Q_0}\rho^{1/2}D_s^{3/4}F_s^{1/2}\right)\\
 &\ll N\rho^{1/3}.
 \end{split}
\]
The first term uses the first inequality of (B); the second uses \(Q_0\ll\rho^{-1/3}\) and its second inequality. Summing over \(v\asymp P\) and multiplying the normalization \(B/(P L)\) therefore gives \(X^\epsilon MB\rho^{1/3}\), because \(AN/L\ll M\). Thus this sector is endpoint-compatible. In particular the symmetric subcase \(f,d\ll N^{1/5}\) satisfies (B) up to fixed dyadic constants. The proof also applies with the roles of \(u,v\) reversed.

There is no extra absolute summation in \(n\) outside this calculation: the actual \(r,k\) pairs were already included in each \(Z_{a,v,f,d}\). The finite \(D\) correction was carried through the enlarged windows. This is a different argument from freezing the divisor weights in a smooth second Poisson transform.

### Intersections and combination
At most \(O(\sqrt{NF_s})\) possible \(n\) and \(O(\sqrt{PD_s})\) possible \(u\) belong to these dyads. For the high-dual gcd thresholds \(G_1,G_2\) of section 3, the intersection with \(\gcd(n,u)\ge G_1\) has mass
\[
 O_\epsilon(X^\epsilon NP\sqrt{PD_s}/G_1)
\]
by fixing the restricted \(u\) and counting \(n\) in divisor-many multiple progressions. The intersections with \(\gcd(n,v)\ge G_1\) and \(\gcd(u,v)\ge G_2\) respectively have masses
\[
 O_\epsilon(X^\epsilon P\sqrt{NPF_sD_s}/G_1),
 \qquad O_\epsilon(X^\epsilon P\sqrt{NPF_sD_s}/G_2).
\]
For example in the first of these fix both restricted labels \(n,u\) and sum the divisor-many multiple classes for \(v\). All are \(O_\epsilon(X^\epsilon NP\rho^{1/3})\) under (B): \(D_s\ll B\) follows from \(D_s^3F_s^2\le N\); also
\(\sqrt{D_sF_s}\ll N^{1/5}\rho^{-4/15}\), while \(G_1=\sqrt{BP}\rho^{-1/3}\) and \(G_2\ge G_1\). Grouped multiplicities are divisor-many as before.

The previous sectors specified solely by squarefree kernels (including the \(u,v\) two-small-kernel sector of section 5a and any earlier one-small-kernel sectors) can be made disjoint from this one by excluding the corresponding fixed triples of kernel labels \(f,d,\operatorname{sf}(v)\) before the \(t,p\) sums. The analogous \(n,v\) sector can likewise be made disjoint. No such exclusion changes the oscillation in \(t,p\); the large-gcd exclusions are instead justified by the absolute intersection bounds just given. The remaining all-distinct region with large kernels continues to lack a signed mean estimate.

Independent review: both the analytic and the mixed-energy reviewers passed the exact weighted Cauchy proof, finite correction, widened windows, scale transfer and overlap estimates. The coordinator independently checked the proof. The all-large high-frequency complement remains open.
