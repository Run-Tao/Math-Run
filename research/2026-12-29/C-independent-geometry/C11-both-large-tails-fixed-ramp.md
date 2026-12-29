# C11. Both large-value tails at one fixed short ramp for every even center

Fix \(\theta_0=1/16\). For any **fixed** \(Z\ge2\), every sufficiently large prescribed even \(N\) (threshold may depend on \(Z\)) has, for **each** sign separately, at least
\[
 \exp\{-C\log(2Z)\log\log(3Z)\}
 \,\mathfrak S(N)\frac{N}{(\log N)^2}
\]
distinct primes \(N/3\le p\le2N/3\) with \(P=N-p\) squarefree and
\[
             \pm F_{\theta_0\log N}(P)\ \ge\ Z\log N.
\]
The constructed \(P\)'s have \(\Omega(P)\ll\log(2Z)\). This result is unconditional. The order of quantifiers matters; no effective growing \(Z(N)\) rate is asserted. The conclusion concerns both signs of the **observable** \(F\), not \(\mu(P)\).

### A single planted binomial spike

Let \(k\ge9\) be odd, \(j=(k-1)/2\), and \(a=\theta_0/(j+1/4)\). Take \(k\) distinct prime markers with normalized logs \(\alpha_i=\log r_i/\log N\) in the band
\[
 a(1-\eta/k)<\alpha_i\le a(1+\eta/k),\qquad \eta=1/32,
\]
and all remaining factors of \(P\) larger than \(N^{1/8}\). Exactly the subsets of at most \(j\) markers have exponent sum below \(\theta_0\): \(ja(1+\eta/k)<\theta_0<(j+1)a(1-\eta/k)\). The residual factors sum only to terms whose cutoffs were not reached. Hence
\[
 R:=F_{\theta_0L}(P)/L
   =(-1)^j {k-1\choose j}
        \left(\theta_0-\frac{j}{k-1}\sum_{i=1}^k\alpha_i\right),\qquad L=\log N.
\]
Indeed the alternating subset-count sum up to cardinal \(j\) is \((-1)^j{k-1\choose j}\), and for each fixed marker the same incidence-count with it present is \((-1)^j{k-2\choose j-1}\). Since \(j/(k-1)=1/2\), the bracket is \(-a/4\) plus error at most \(\eta a/2\); in particular its sign is negative and its magnitude exceeds \(a/5\). Since \(a\asymp1/k\) and the central binomial coefficient is \(\gg2^k/\sqrt k\), we have \(|R|\gg 2^k/k^{3/2}\). Choosing \(k=O(\log(2Z))\) sufficiently large in the class \(k\equiv1\pmod4\) gives negative sign, and \(k\equiv3\pmod4\) gives positive sign, with the displayed lower bound \(Z\). Near this cut the slope of \(R\) is separately \((-1)^j{k-1\choose j}\). The magnitude assertion is for the **value**, not just its derivative.

### A uniform main constant for each fixed \(k\)

Apply the actual lower-sieve construction in [C10 §II](./C10-actual-ramp-paths-and-endpoint.md). Subdivide the common marker band into \(k\) adjacent equal-width disjoint log bands and insist on one marker per band; this loses nothing needed for the lower bound and prevents overcounting. Each band has limiting prime reciprocal sum at least \(c/k^2\) for an absolute \(c>0\); primes dividing \(N\) remove \(o_k(1)\) uniformly. The product limit is at least \((c/k^2)^k\), so the set of selected tuples has that much harmonic mass as \(N\to\infty\) for fixed \(k\). Equivalently, using unordered \(k\)-tuples in the unsplit interval gives the same exponential order \(\gg(c/k)^k/k!\) for its limiting mass. The total upper exponent \(ka(1+\eta/k)\) is below .14 for all \(k\ge9\). Thus one may use \(\gamma=1/8,\ \nu=.31\) uniformly in the C10 lower sieve: \(\nu>2\gamma\), \(\nu+.14<1/2\). The lower sieve constant, after factoring out the harmonic mass of the tuples, is absolute: the dimension-one bound only improves when primes dividing \(N\) are omitted, and density factors at marker primes differ from the usual reduced-class factors by a bounded product. The weighted BV, squarefreeness and Mertens convergence errors are \(o_k(\mathfrak S(N)N/L^2)\), so for each fixed \(k\) they are eventually smaller than half its main term. This is **not** a remainder uniform in growing \(k\). The resulting count is at least \(\exp(-Ck\log(2k))\mathfrak S(N)N/L^2\). The residual quotient has at most seven or eight prime factors (eight is a safe bound); hence the total rank is \(O(k)\).

### Distributional meaning and limitations

Consider the sparse **intensity** measure putting mass \(L^2/(\mathfrak S(N)N)\) at \(F_{\theta_0L}(N-p)/L\) for each central true prime \(p\) with squarefree complement (one may also require \((p,N)=1\)). Its total mass is not asserted to be 1. At each fixed \(Z\) both tails satisfy the theorem above. In particular no bound \(C_1e^{-cZ^\beta}\) on the limiting tails for all \(Z\) can hold for any fixed \(c,\beta>0\). Indeed let \(N\to\infty\) first in the lower bound, then take \(Z\) large. Likewise the liminf of the sparse normalized integrals of \(e^{c|x|^\beta}-1\) is \(+\infty\). This does not contradict the [B42](../42-short-ramp-quadratic/B42/B42-unconditional-true-short-ramp-covariance-zh.md) second-moment result, nor is it a rejection of a specified probability limit law under *uniform sampling of primes*. Brownian-form covariances alone do not imply Gaussian tails for this arithmetic observable.

Related literature on high moments and the role of many prime factors in truncated Möbius divisor sums over **integers**: [Granville, Koukoulopoulos, Maynard, *Sieve weights and their smoothings*](https://arxiv.org/abs/1606.06781). We do not claim novel general heavy-tail behavior of sieve weights; this argument plants opposite **one-sided** large values at a prescribed reflected prime center. No priority claim. [Finite combinatorial test](./verify_C11.js), [receipt](./C11-receipt.json); these check binomial formulas and sign parameters, not the asymptotic.
