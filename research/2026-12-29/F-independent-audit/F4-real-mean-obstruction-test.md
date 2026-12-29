# F4: A genuine mean-value obstruction test for the unsigned B29 budget

**Status.** The mean-value inequality below is unconditional and concerns the actual integer functions in B29 §5, not a Hardy–Littlewood model. Its finite-dimensional right-hand side is explicit. The pilot suggests it exceeds one already for finitely many orders, but **this note does not certify that numerical inequality and hence does not claim to have refuted the budget**. Nothing here resolves Goldbach. Refuting a sufficient estimate would not refute the conjecture.

For sorted positive $a_1,\dots,a_k$ set $A=\sum a_i$ and
\[
R_k(a)=\sum_{J\subset[k]}(-1)^{|J|}(A/2-a_J)_+,\qquad
c_k^+=\int_{0<x_1<\cdots<x_k,\ \sum x_i=1}
 \frac{R_k(x)_+}{x_1\cdots x_k}\,dx_1\cdots dx_{k-1}.
\]
Here $x_k=1-\sum_{1}^{k-1}x_i$; the measure is in the displayed coordinates, not the Euclidean surface measure. Ordered chamber: no $k!$. In the full simplex divide by $k!$.

**Theorem.** For every finite set $K$ of distinct even integers $\ge6$, writing $Q=Q_{\rm mid}$ and $V$ as defined in B29 §5, and $\mathfrak S$ in the normalization $2C_2\prod_{p|N,p>2}(p-1)/(p-2)$ for even $N$,
\[
 \liminf_{X\to\infty}
 \frac{\sum_{X<N\le2X,\ 2|N}(Q(N)+V(N))}
 {\sum_{X<N\le2X,\ 2|N}N\mathfrak S(N)}
 \ \ge\ \log2+\sum_{k\in K}c_k^+ .
\]
In particular if any finite right side exceeds 1 then the ratio $(Q+V)/(N\mathfrak S(N))$ exceeds 1 for infinitely many even $N$. A right-hand side at least 1 (also as a supremum over finite $K$) would rule out a fixed margin $1-\eta$. This is a stress test of the *sufficient* budget after throwing away favorable signed terms, not a challenge to identity (8) or inequality (9) of B29.

### Proof: prime exponents and the two real magnitudes
Fix $k=2$ or $k\in K$. On compact products of intervals $D$ in the first $k-1$ exponent coordinates whose closures lie in the open ordered simplex, all $x_i\ge\epsilon>0$ and $x_k-x_{k-1}\ge\epsilon$ after decreasing $\epsilon$. Put $L=\log X$. Choose primes $p_1<\cdots<p_{k-1}$ with $x_i=(\log p_i)/L$ in $D$, $u=\prod_{i<k}p_i$. For $0<\alpha<\beta\le2$ fixed, sum over primes $p_k\in(\alpha X/u,\beta X/u]$: these are all strictly greater than $p_{k-1}$ for large $X$. Uniformly $\log p_k = Lx_k+O_{\alpha,\beta}(1)$; ordinary PNT, uniform for $X/u\ge X^\epsilon$, gives
\[
 \#\{p_k\}=(\beta-\alpha+o(1))X/(u L x_k).
\]
The function $R_k(\cdot)_+$ is homogeneous and Lipschitz with constant depending on fixed $k$. Its value on logarithms is therefore $L R_k(x)_++O_{k,\alpha,\beta}(1)$. Summation and convergence of each reciprocal-prime measure $\sum p^{-1}\delta_{\log p/L}$ to $dt/t$ on compact subsets of $(0,1)$ yield
\[
 X^{-1}\sum_{P=\prod_{1}^k p_i\in(\alpha X,\beta X],\ D} R_k(\log p_i)_+
 \longrightarrow (\beta-\alpha)\int_D R_k(x)_+\frac{dx_1\cdots dx_{k-1}}{\prod_{i=1}^{k}x_i}.
\]
The $O(1)$ Lipschitz error is $O_D(1/L)$ after normalization. The same formula holds for finite unions of disjoint boxes. Ordering ensures that every positive summand represents a distinct squarefree integer without overcounting.

Choose $n$ independently among odd primes in $[\sigma X,2X]$ and restrict $P\ge\sigma X$, for fixed $0<\sigma<1/2$. PNT gives $X^{-1}\sum_n(\log n)\delta_{n/X}\to dt$ on this interval. Now $N=n+P$ is automatically even, $\gcd(P,N)=\gcd(P,n)=1$ since all factors of $P$ are $\ll X^{1-\epsilon'}=o(X)$, and every such $P$ is unmarked since its primes are $\gg X^{\epsilon'}$ while the upper edge of the prescribed B20 bands is $\exp((\log N)^\vartheta)=N^{o(1)}$ (decrease $\epsilon'$ if needed). $n,P$ are central on this compact restriction. At $k=2$ the weight is exactly $\log p_1$ and is in $Q$; for $k\in K$ it is in $V$. The product of the two positive measures may be integrated over $1<t+s\le2$ by rectangular approximation, since its boundary has Lebesgue measure zero. Its planar area with $t,s\ge\sigma$ tends to $3/2$ as $\sigma\downarrow0$. Exhaust the open ordered simplex by finite unions $D$ from inside; all discarded terms are nonnegative. Thus the numerator divided by $X^2$ has liminf $\ge(3/2)(c_2^++\sum c_k^+)$. No individual-$N$ prime-pair conjecture enters.

For completeness, set $g(d)=\mu^2(d)\prod_{p|d}(p-2)^{-1}$ on odd integers. Expanding the Euler factors,
\[
 \sum_{X<N\le2X,\ 2|N}N\mathfrak S(N)=
 2C_2\sum_{d\le2X,\ 2\nmid d}g(d)
 \left(\frac{3X^2}{4d}+O(X)\right).
\]
The inner error is uniform by summing multiples of $2d$. The Euler product bound $\sum_{d\le2X}g(d)\ll\log(2X)$ gives $o(X^2)$ aggregate error. The absolutely convergent series $\sum g(d)/d=\prod_{p>2}(1+1/[p(p-2)])=1/C_2$. Hence the denominator is $\sim(3/2)X^2$. The same normalization gives mean $\mathfrak S$ equal to 2 on the even integers, not 1. This proves the claim.

### Nonsingular cubical integral, exact normalization and reproducible tests
For $a_k=1$, use $x_i=a_i/S$, $S=\sum a_i$; the projective Jacobian is $S^{-k}$. Thus $dx_1\cdots dx_{k-1}/\prod x_i=\prod da_i/a_i$. Write $a_i=\prod_{j=i}^{k-1}v_j$, $0<v_j<1$. The log-coordinate triangular transformation has unit determinant and $\prod_{j=1}^{k-1}v_j=a_1$, so
\[
 c_k^+=\int_{(0,1)^{k-1}}\frac{R_k(a)_+}{a_1 S}\,dv_1\cdots dv_{k-1}.
\]
The first-difference Lipschitz bound gives $|R_k|\le2^{k-1}a_1$. In particular every fixed-$k$ integral is finite. At $k=2$, $R_2(a_1,1)=a_1$; hence $c_2^+=\log2$. The pyramid or full-simplex normalizations do not produce another factor two.

**Certified lower-bound protocol.** For disjoint dyadic ratio boxes, enclose every $a_i$ by products of rational endpoints. Enclose each positive part of $(S/2-a_J)$ by its natural interval (use coefficients $\pm1/2$ directly), accumulate its lower endpoint for even $|J|$ and minus its upper endpoint for odd $|J|$, and take the positive part of this sum. Divide this lower value by the upper endpoint of $a_1 S$; give boundary boxes contribution zero if desired. Multiply by volume and sum. All operations use rationals. At each interior point the intervals converge to the integrand under dyadic refinement, and thin exterior layers cost at most $2^{k-1}$ times their volume. Therefore the supremum of such certified lower sums is the integral. An actual finite certificate exceeding 1 would be decisive. No such certificate is supplied here; the checker accompanying this note verifies small test cases, not that target.

A deterministic floating-point pilot, using separate 200,000 pseudo-uniform samples per order and a two-smallest tent to reduce cancellation, gave the estimates below. These are **not** interval bounds, certified error bars, true random samples, or proof, regardless of apparent agreement:
|k|2 exact|6|8|10|12|14|16|18|20|
|---|---|---|---|---|---|---|---|---|---|
|$c_k^+$ (pilot except 2)|$\log2$|.10978|.06151|.05282|.04388|.03569|.02959|.02595|.02145|

Using the exact $\log2$ plus those floating estimates gives about 1.0264 through order 16 and 1.0738 through order 20. Arithmetic at extremely small $a_1$ and undersampling rare spikes at large $k$ are genuine hazards. The evidence is for a **specific competing mathematical prediction**, not a verified violation. If a violation is certified, a viable sufficient condition must recover signed favorable terms (for example the full favorable $k=4$ sector) or otherwise change the majorant; this alone would not solve the pointwise problem.
