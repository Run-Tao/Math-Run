# Full-graph k-projection and joint thin-strip fiber pruning

Internally independently cross-checked note, Jan 2. Independent Geometry and Manuscript audits passed the k projection and joint strip lemma. No generic thin-cluster theorem or global exponent is inferred.

## 1. Upgrade the rough-Q prime pool cutoff

Use the low-height auxiliary P and off-basepoint factors F of the accompanying C3-rough-Q-tangent-pruning.md. In each fixed a,b,c-window the actual equation is
\[
Q(c)R=Dk+E,\quad L=a+b,\quad v=ab,\quad D=v^2,\quad E=L^2-v,\quad Q=Lc+v.
\]
Assume positive actual k in interval of diameter O(K), positive c in window of diameter O(U), pairwise coprimality, thus gcd(Q,LD)=gcd(R,D)=1. All coordinates and Dk+E have polynomial X-height, and Dk+E>0. Each k fixes divisor-many Q and hence c,R.

For F(P_*)≠0, the integer N_F≠0 constructed previously is divisible by Q on every actual root on F, and Σ_F log|N_F|=O(d₀ log X). Fix threshold T=X^τ with τ>0 fixed. Assign each row with some prime power p^e|Q, p^e≥T, one such prime p. For any such p use the least p-power g≥T. Then g|Q and g|Dk+E, so all assigned rows share one c-residue modulo g (since gcd(L,g)=1) and one k-residue modulo g (since gcd(D,g)=1). Actual c determine at most one k,R under the short k-support condition. Alternatively for each k there are divisor-many Q. Thus each p is assigned at most
\[
\ll_\epsilon X^\epsilon\min(1+U/T,1+K/T)
\]
rows. Number of usable primes per F≤log|N_F|/log T. Summing the prime pools gives
\[
\boxed{N_{\mathrm{off},\ge T}\ll_\epsilon X^\epsilon d_0(1+\min(U,K)/T).}
\]
The same argument applies to any common-root sector for which the nonzero constant or tangent resultant in C3-rough-Q-tangent-pruning.md supplies the fixed divisor of controlled logarithmic height. Without such a divisor, basepoint-passing factors are not covered. At balanced u=.11 the threshold is reduced from X^.11 to X^(1/21). The fully smooth complement remains open.

## 2. Fixed (c,k,R) difference labels

Fix t≠0, s,h integers of polynomial height for an ordered pair of actual points, c'=c+t, k'=k+s, R'=R+h. Let physical dyad sizes be A≤B≤C. Since Q≡v and E≡−v mod L, Q R=Dk+E gives R≡v k−1 mod L. Thus L|h+a²s. For fixed a, nonzero h+a²s allows divisor-many b; if zero and s≠0, then at most one positive a and O(B) b. The case s=h=0 is impossible for distinct c.

Also
\[
h Q(c)Q(c+t)\equiv -E L t\pmod D,\qquad g=\gcd(h,D)=\gcd(t,D).
\]
For |t|<D, h=0 impossible. Dividing by g gives a monic quadratic congruence in Q(c) modulo D/g, because h/g is a unit there. For a monic degree-m polynomial mod p^e, any m+1 roots in distinct classes mod p^ceil(e/m) violate Lagrange interpolation of its leading coefficient: each individual term has positive p-valuation. CRT gives X^ε classes of stride ≥(D/g)^(1/2), hence O(X^ε (1+C sqrt(g/D))) possible c in entire original dyad, since L is a unit modulo D. If D≳C²|t|, this is subpower. Thus fixed (t,s,h) has O(B X^ε) actual anchors.

More generally m=d+2 distinct offsets t_i and signed cofactor weights w_i from the Vandermonde matrix with columns 1,t,...,t^d. Put h_R=Σw_i R_i, h_k=Σw_i k_i. Then L|h_R+a²h_k. The numerator of Σ_i w_i/Q(c+t_i) on common denominator ∏ Q(c+t_i) is, up to sign, the nonzero constant
\[
L^{m-1}\prod_{i<j}(t_j-t_i).
\]
This follows by polynomial interpolation or direct Vandermonde determinant extension; the sign has no effect on divisibility. If offsets have diameter O(H), and H^[m(m−1)/2]≪D by fixed power margin, h_R≠0. Then gcd(h_R,D)=gcd(∏_{i<j}(t_j−t_i),D), and after dividing by this gcd the congruence is monic of degree m. If D≳C^m H^[m(m−1)/2], same CRT root-class bound gives O(X^ε) c. Thus any fixed tuple offsets and both residual labels cost O(B X^ε). The exception h_R+a²h_k=0 determines at most one a (h_R≠0). This is not a claim that all root points have small residual labels.

## 3. Offset-free counting of complete fibers via joint affine residuals

Take three distinct actual positions c1<c2<c3 spanning t=c3−c1≤H, H<D. Assume that R and k are both approximated on those three points by arbitrary real affine functions with errors V_R,V_k, respectively. Their slopes/intercepts are never enumerated. Set r=c2−c1 and
\[
e_R=t(R_2-R_1)-r(R_3-R_1),\qquad e_k=t(k_2-k_1)-r(k_3-k_1).
\]
These are integers with |e_i|≪H V_i. The residue identity R≡v k−1 modulo L yields
\[
L\mid e_R-v e_k\quad\Longleftrightarrow\quad L\mid e_R+a^2 e_k.
\]
Both cannot vanish: R and k would then lie on exact affine lines in c. The quadratic polynomial Q(c)R_aff(c)−Dk_aff(c)−E vanishes at three distinct positions, hence identically. Leading coefficient forces R_aff constant. Then D|L R(c3−c1), with gcd(LR,D)=1, contradicting 0<t<D.

If H V_R=o(A²) with fixed power margin (or simply the actual residual bound is <a²), the divisibility is of a nonzero integer: e_k≠0 cannot be canceled by e_R, and e_k=0 implies e_R≠0. Enumerate only integer a,e_R,e_k; then b has divisor-many choices because L=a+b divides that nonzero polynomial-height integer. Count complete qualifying a,b fibers, not just witnesses. Each such fiber has ≪K X^ε actual rows, since each k fixes divisor-many Q. Therefore
\[
\boxed{N_{\rm qualifying\,fibers}\ll_\epsilon A K (1+H V_R)(1+H V_k)X^\epsilon.}
\]
All points of all qualifying fibers are counted, so no cluster-overlap issue. In any cluster of N≥3 distinct c of span T, with both affine error bounds on the whole cluster, at least one consecutive triple has span O(1+T/N), by grouping disjoint triples and averaging their spans. Thus H can be set to this value. If rows share common g|Q, then g|c_i−c_j and g|k_i−k_j, gcd(g,L)=1. Divide both residuals by g, preserving L divisibility and nonvanishing criterion. For selected clusters with g≥G, costs improve by replacing H V_i by H V_i/G (only lower bound G needed, do not enumerate g).

## 4. Remove small residual size condition in highly occupied clusters

Write h₀=ak−m=(R+a²k+1)/L, an actual integer. Then
\[
Q(c)h_0=(a^2k+1)(b+c)+a.
\]
Any exact affine line h₀(c)=(p c+q)/t through two actual points has polynomial-height integer p,q,t (t≠0). On this line the graph gives
\[
t a^2(b+c)k=Q(c)(pc+q)-t(L+c).
\]
Reduction at c=−b gives divisibility of the fixed integer −b²(q−pb)−ta by b+c. If nonzero, divisor-many c. If identically zero, polynomial division gives affine k, and hence affine R= Lh₀−a²k−1, impossible at three distinct actual c in diameter<D. Thus each exact h₀-line contains X^ε points in a short window. The bound is uniform over lines defined by actual anchor pairs.

For a cluster with N≥2 ceil(X^η), η>0 arbitrarily small fixed, group ceil(X^η) consecutive points. At least one group has span O(T X^η/N), with the standard additive floor constants. A divisor bound with ε'<η guarantees that sufficiently large such group is NOT all on one h₀-line. It supplies a triple of span H'=O(1+T X^η/N) with e_R+a²e_k=L e_{h₀}≠0. Thus the previous offset-free sieve applies without the restriction H V_R=o(A²), at an extra X^{O(η)} factor. This is useful only for clusters with actual joint affine errors. No claim that every nonpersistent cluster has this shape.

## 5. Exact linkage removes separate k-strip requirement

For any triple let t,r as above and ΔR=R3−R1. The affine interpolants through endpoints satisfy
\[
Q(c)R_{\rm lin}(c)-Dk_{\rm lin}(c)-E=(L\Delta R/t)(c-c_1)(c-c_3)
\]
identically by the two endpoint zeros and leading coefficient. Evaluating at c2 and using the actual equation proves the exact linkage
\[
\boxed{Q(c_2)e_R-D e_k=L\Delta R\, r(t-r).}
\]
So any actual triple with R-affine error V_R and vertical endpoint span |ΔR|≤W_R has
\[
|e_k|\ll (Q/D)H V_R+(L/D)W_R H^2
\]
and \(|e_R|\ll H V_R\). Plug these *two integer residual bounds* into §3. This requires no independent k interpolation. If e_k=0 from H V_k=o(1) and H V_R=o(B), then e_R≡0 mod L forces e_R=0, impossible; strict margins must not be treated as an equality-sized O(1) label.

## 6. Live scale check

At imbalance parameter 1/40 in X=T^21 units,
\[
\alpha=119/840,\ \beta=\gamma=1/7,\ \mu=481/2520,\quad u=11/100,\quad
R_s=1948421/147716100.
\]
If actual cluster population is X^(2R_s) (not asserted), its witness span exponent is h=u−2R_s=12351929/147716100≈.083619382. The AK fiber base is μ, leaving budget 1/3−μ=359/2520. Formula §3 is endpoint-admissible when
\[
\max(0,h+v_R)+\max(0,h+v_k)\le359/2520,
\]
where V_i=X^v_i. Equal error exponents v_R=v_k=−2440117/196954800≈−.012389223 suffice. If v_k≤−h, then v_R≤17383507/295432200≈.058840935 is sufficient (strictly smaller k-error is impossible on a triple if the R-residual is <L, as above). Using §5 and worst full vertical span J=419/1260, the nonzero contribution to e_k exponent is β−D₀+J+2h=301948/4103225≈.073587970. Thus R-only V_R exponent ≤−4356749/295432200≈−.014747035 suffices. Smaller actual ΔR improves that bound linearly while this term dominates.

These are exact conditional scale tests of the new transfer only. Low-height root polynomial existence does not establish actual affine errors of this size. In particular tangent-plane approximation of R=(Dk+E)/Q on physical spans H,W leaves error O((D/Q) H W/C+R(H/C)²), which is far larger in live boxes. The broad generic high-curvature/large-residual complement remains open.

