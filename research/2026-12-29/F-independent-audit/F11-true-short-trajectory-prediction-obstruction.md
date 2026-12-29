# F11: What short-cutoff divisor-ramp data cannot predict about the true center

For squarefree $P$ define $F_t(P)=\sum_{d|P}\mu(d)(t-\log d)_+$ and $R(P)=F_{(\log P)/2}(P)$. Throughout the arithmetic sums use the actual prime weight $\Lambda(N-P)$, the B29 unit/unmarked condition, and even $\omega(P)\ge6$ unless another sector is stated. Write $L=\log N$, $S=\mathfrak S(N)$. The claims below concern **predicting individual ramp values**, not estimating their signed sum by some entirely different mechanism.

### A. Exact obstruction to linear extrapolation, and actual dyadic lower bound (F4 + F7)
For $s,t\le1/2$, the even nonprime angular kernel is $\frac12\min(s,t)$ and the odd nonprime kernel is $\frac12\min(s,t)-st$. Indeed the complete nonprime F7 kernel is $\min(s,t)-st$; replacing $t$ by $1-t$ multiplies its $k$-th term by $(-1)^k$ by affine cancellation and reflection. On this half interval the reflected kernel is $st$. Taking half-sum and half-difference gives the two identities. Therefore for $0\le s_j\le q<1/2$ and arbitrary fixed real $c_j$,
\[
 \sum_{k\ge2,\ {\rm even}}\!\int
 [R_{k,1/2}-\textstyle\sum c_jR_{k,s_j}]^2d\mu_k
 \ge (1/2-q)/2.
\]
The difference $R_{1/2}-R_q$ (regarded as the full vector of even strata) is orthogonal to every earlier feature; equality is attained with the feature at $q$. By F4's positive compact/exhaustion argument this gives an unconditional arithmetic liminf **lower bound** of $(1/2-q)/2$ for the dyadic even-$N$ mean sum of $\Lambda(N-P)[R(P)-\sum c_j F_{s_j\log P}(P)]^2$ over all unmarked even $\omega(P)\ge2$, divided by $\sum NSL$. Each fixed finite sector/compact region scales with one extra $L$ versus F4; divide by that factor, take the positive finite-piece liminf, then exhaust. This proof does not assume all arithmetic covariances converge to their continuum counterparts and does not allow arbitrary $N$-dependent coefficients in this particular fixed-fraction statement.

### B. Actual nonlinear obstruction at sublogarithmic cutoffs (using D7)
Let $T(N)\ge0$ be any deterministic sequence $o(\log N)$. Allow any real-valued predictor $\Psi_N$ of **only** $(\omega(P),(F_t(P))_{0\le t\le T(N)})$, with $N$ given. It may depend arbitrarily on $N$, change with all the researcher's advance knowledge of that $N$, use the exact order, and be nonlinear. It may not additionally receive $P$, its prime factors or its residue labels; those are extra information. Define $W_{N,P}$ to be its output. Let
\[
 \mathcal L_2(N)=\sum_P\Lambda(N-P)(R(P)-W_{N,P})^2 .
\]
For every $\epsilon>0$ and fixed $A>0$, all but $O_{\epsilon,A}(X/(\log X)^A)$ even $N\in[X,2X]$, once $X$ is sufficiently large for the cutoff, satisfy, **simultaneously for all such predictors**,
\[
 \frac{\mathcal L_2(N)}{NSL}\ge
 \frac34-\log2-\frac{\pi^2}{3}(\log2-1/2)+\frac{\zeta(3)}2-\epsilon
 =0.02245251658237\ldots-\epsilon.
\]
The analytic input for the exceptional set is [D7's compact-box theorem, §1](../D-independent-sieve/D7-fixed-layers-and-favorable-four.zh.md), not the elementary dyadic F4 mean alone. The numerical constant is the exact total angular energy of all even $k\ge6$ from [F10](F10-DF-exact-centered-energy-spectrum.md).

**Proof.** Fix such a $k$, and let $D$ be a finite union of closed interior exponent boxes (boundary-null; shrink/separate adjoining boxes in the usual way) for the ordered $k$-simplex. Every represented $P$ has prime factors at least $X^\alpha$ for fixed $\alpha(D)>0$, hence is unmarked and has $F_t(P)=t$ **exactly** throughout the whole observed range, for large $X$. On all these $P$, at this $N,k$, the predictor thus returns the same arbitrary number $c_{N,k}$. This uses neither regularity nor a bound on the predictor.

D7 §1's constant-weight rectangle limit and step-function approximation give simultaneously, with the stated density-one/finite accuracy convention, the moments $S_j=\sum_{P\ {\rm in}\ D}\Lambda(N-P)R(P)^j$:
\[
 \frac{S_j}{NSL^{j-1}}\longrightarrow M_j(D)=\int_D R_{k,1/2}(x)^j\,d\mu_k,\qquad j=0,1,2 .
\]
For $j=0$ the integrand is 1. For $j=1$ take the difference of the two nonnegative parts; on a compact region all functions used are continuous and bounded. Differences between $\log(2X)$ and $\log N$ in the exponent coordinates are absorbed by boundary-null box approximation as in D7. The minimizing constant in any finite weighted squared error gives the exact lower $S_2-S_1^2/S_0$ (with $S_0>0$ on the good event). Thus its normalized lower tends to $M_2-M_1^2/M_0$. As boxes exhaust the interior, $M_0\to\infty$ for every $k\ge2$ (let the smallest coordinate tend to zero with the others in interior ranges), $M_1$ remains bounded by the integrability of $|R|$, and $M_2\to e_k$. Choose compact regions large enough for the desired precision, **before** $X\to\infty$. Apply a finite union bound to good sets for finitely many $k$, then use positivity and choose the finite set to approach the convergent F10 energy sum. This proves the claimed exceptional-set statement; there is no exchange of conditional arithmetic asymptotics for unbounded $k$.

For any single fixed $k$ this lower equals the asymptotic squared cost of predicting zero in its whole stratum: to extend the matching upper for zero outside the compact region one uses D7's fixed-$k$ first absolute small-factor deletion and $R^2\ll_k L|R|$. The all-orders claim above is only a floor; this argument alone does not declare equality for the all-orders zero predictor.

### C. Absolute error and weighted sign guessing
The same density-one lower holds for absolute error at scale $NS$, with constant $\sum_{k\ge6,\ {\rm even}}(c_k^++c_k^-)$ (or its finite partial sum without any tail convergence input). More precisely for each **fixed finite** set of orders $K$, all predictors have lower bound $\sum_{k\in K}\int |R|-\epsilon$ outside the corresponding D7 exceptional set. The finite bounds exhaust the nonnegative series. For proof, first select a compact $D_0$ capturing all but a prescribed error in $\int |R|$ at one order. Choose $\delta>0$ with $\delta\mu_k(D_0)$ small and with $\pm\delta$ having level sets of measure zero. Enlarge to a compact $D$ whose measure exceeds $2\int |R|/\delta$ by a fixed margin. By D7 compact count and first absolute moment, more than half the actual mass in $D$ has $|R(P)|/L<\delta$ on the good event (Markov suffices). Every minimizing weighted median for that compact sample then lies in $[-\delta L,\delta L]$. Restrict its absolute error to $D_0$ and use the triangle inequality to obtain $\int_{D_0}|R|-\delta\mu(D_0)$ minus an arbitrarily small error in normalized units. Any other constant fares no better on the full $D$. Again apply the finite union argument. This is a stronger-than-linear obstruction, **not** a failure of prime cancellation or of the conjecture.

If a predictor is asked only for the sign, weighting each classification error by $\Lambda(N-P)|R(P)|$, fixing $k$ and a compact similarly forces the mistake cost to be at least $\min(c_k^+,c_k^-)-\epsilon$ on the D7 good set. Because zero-error sign choices cannot do better on the common short trajectory, this lower is uniform over data-dependent sign rules using only the stated features. Equivalently, on fixed-order actual samples, normalized by their total absolute weight, the best achievable correct-sign fraction is at most $1/2+|s_k|/[2(c_k^++c_k^-)]+o(1)$ in density. The always-majority sign attains that limiting fraction at fixed $k$ by D7. By F9 the excess is $O(C^k/k!)$ as *even $k$ tends to infinity after the fixed-order density-one limit*. There is no simultaneous-order uniformity here.

**Implication for B47.** Sharp information about very short signed divisor ramps does not give the individual centered signs on the macroscopically rough sector: there is no transition to observe before the first divisor. The direct estimate of the sum over $P$ could still use cancellation, or genuinely extra arithmetic labels. This theorem puts a precise limit on one attempted use of B47; it is not a general impossibility statement about any analytic number-theory method.

**Finite example, not a substitute for D7.** For $N=3858874$ the two admissible six-prime products $3\cdot5\cdot7\cdot11\cdot13\cdot17=255255$ and $3\cdot5\cdot7\cdot11\cdot13\cdot257=3858855$ have prime complements $3603619$ and $19$, respectively. Their entire curves $F_t$ coincide through $t=\log17$, yet their exact midpoint signs are positive and negative, respectively. [Checker](check-F11-short-trajectory.py) verifies primality by exact trial division and the signs without logarithm rounding: for $P$ squarefree, $\exp(2R(P))$ is the rational product of $(P/d^2)^{\mu(d)}$ over $d^2<P$. [Receipt](F11-verification.txt).
