# Dot-C3-09 — All-denominator Fourier discrepancy, pointwise occupancy and regional moment estimates

2026-12-30, Round 2. Independent Dot analytic/empirical derivation. This rigorously improves control of the *relaxed* reciprocal count outside the sparse critical scale. It is distinct from the new full-count lattice proof in C3-08.

Let A≤B≤C, Q=BC, M<Q and t=M/Q. For (b,c)=1 in the dyadic intervals, q=bc and s=b+c. Define X_bc as in C3-06 (a∈[A,2A), gcd(a,q)=1, m≡−bar(a)−bar(s) mod q in [M,2M)), U_q=# admissible unit a, and S3*=Σ(X_bc)_3. Write \(\Delta_{bc}\) for the unnormalized circular interval discrepancy of the U_q reciprocal points −bar(a)_q/q.

### 1. An all-a elementary additive large sieve

For nonzero integer \(|h|\le A\), set \(f_a(q)=1_{(q,a)=1} e_a(h\bar q)\), periodically modulo a, and \(F_h(q)=\sum_{a\sim A}f_a(q)\). We claim
\[
\sum_{Q\le q<4Q}|F_h(q)|^2\ll_\varepsilon Q A X^\varepsilon,\qquad Q\ge A^2.
\tag{1}
\]
To control overlaps of frequencies from composite denominators, for d|a, write a=dt and project f_a onto additive Fourier frequencies of reduced denominator dividing d. This projection is the average over lifts q≡u mod d (a period d function). If (u,d)>1 it is zero. Otherwise on the units inverse q runs bijectively through v≡bar(u) mod d, (v,a)=1. Expand the unit condition by Möbius inversion. Each divisor ℓ|a with (ℓ,d)=1 gives a geometric sum on progressions of length t/ℓ, zero unless t/ℓ|h, else absolute value t/ℓ. Other divisors give zero. After dividing by t the projection amplitude and thus its normalized L² norm are at most
\[
t^{-1}\sum_{j\mid(t,h)}j\ll_\varepsilon X^\varepsilon (t,h)/t .
\]
For exact reduced denominator d, collect coefficient vectors over a=dt∼A. Triangle inequality bounds the \(\ell^2\) norm of their sum by \(X^\varepsilon\sum_{t\sim A/d}(t,h)/t\ll X^\varepsilon\). Indeed expand gcd via Euler phi, then over t multiples of v|h; \(\sum_{s\sim A/(dv)}1/s\ll1\) even when the interval has few entries, and Σ_{v|h}φ(v)/v≤τ(h). Parseval identifies those normalized norms with Fourier coefficient norms. Sum squared norms over d≤2A, obtaining \(\sum_\xi |c_\xi|^2\ll X^\varepsilon A\), with ξ distinct reduced fractions.

These frequencies are separated on the circle by at least 1/(4A²). Expansion of the square over q in the length O(Q) interval gives kernel bounded by min(O(Q),O(1/||ξ−η||)). Its absolute row sum is O(Q+A² log(2A)), by separation, so the elementary Schur/Cauchy estimate yields (1), using Q≥A². No Weil or conjectural correlation enters.

The multiplicity of q=bc is ≤τ(q)≪X^ε; consequently the same upper bound holds summed over (b,c). Inversion reciprocity transfers from F_h to Fourier sums for −bar(a)_q/q with error O(|h|/Q), uniformly, since each arc-point perturbation is at most 1/(aq). Erdős–Turán with cutoff A, Cauchy/Minkowski and (1) give
\[
\sum_{b,c}\Delta_{bc}^2\ll_\varepsilon X^\varepsilon QA.
\tag{2}
\]
The arc defining X_bc may vary with bc, including the actual shift −bar(s)_q/q; discrepancy is already uniform over arcs. Half-open intervals eliminate endpoint issues, and distinct inverse points imply at most O(1) count changes from endpoint conventions.

### 2. Uniform divisor pointwise bound

For an arc of length M/q of reciprocals, the wrapped interval can be lifted to a contiguous integer interval \(y\in[v,v+M)\), with ay≡1 mod q (reflection and shift do not affect the argument). Choose integer 1≤r≤K≈sqrt(q/M) by Dirichlet approximation to v/q, and integer n with |rv/q−n|≤1/K. For each y let z=ry−nq. Then \(|z|\ll\sqrt{qM}\), and \(az=r+jq\) for integer j with \(|j|\ll1+A\sqrt{M/q}\). Because 0<r<q in the nontrivial regime, r+jq cannot vanish. For each possible j, a must be a positive divisor of the nonzero polynomial-size integer r+jq. For a fixed such a, the original inverse is unique. Thus
\[
X_{bc}\ll_\varepsilon X^\varepsilon(1+A\sqrt t).
\tag{3}
\]
Small fixed q/A cases are covered by a constant.

### 3. Centered third moment: unconditional regional result

Let the baseline be \(\mu_{bc}=U_qM/q\le At\), and \(d_{bc}=(X_{bc}-\mu_{bc})_+\). Then d_bc≤Δ_bc, d_bc≤X_bc. By (2),(3), and (x+y)^3≤4(x³+y³),
\[
\boxed{S_3^*\ll_\varepsilon X^\varepsilon
 [Q A^3t^3+ QA(1+A\sqrt t)].}
\tag{4}
\]
In C3-05 notation \(R=A^3/Q\ge1,\ M^2R=QA^3t^2\). For \(t\ge A^{-2/3}\) the first term is ≤M²R, and \(QA^2\sqrt t\le M^2R\), the remaining QA term is also absorbed. Thus **H₂ is unconditionally established in the region \(M/Q\ge A^{-2/3}\)**. At t=A^{-1}, the error falls short by A^{1/2}; no full relaxed H₂ is proved.

In the repaired C3-07 K_k, write v=max(R,1), J=QA³t³, W=v/t, p=3/(k+2). Bound (4) establishes K_k on the dense-side region
\[
t\ge\max\left(A^{-2},\,A^{-2(k+2)/(5k+4)}v^{-6/(5k+4)}\right).
\]
Indeed QA≤QA²sqrt(t), and the other term is ≤JW^p. Independently the existing crude third moment \(S_3^*\ll X^\varepsilon JW\) establishes K_k whenever \(t\le A^{-3/2}v^{-1/2}\), by the additive Q allowance. If 5A²t<1 there are no distinct triple configurations at all. The intermediate t window is the genuine remaining problem for this particular moment family. At the balanced e_k scale, t=A^{-1}, v=A^{k/(k+4)}; neither range covers it.

Status: unconditional pointwise and average estimates, regional relaxed H₂ and K_k; not the global relaxed estimate or a proof of another exponent. The actual 9/26 count in C3-08 uses a different full-Korselt affine-lattice argument.
