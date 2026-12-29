# F7: An exact all-orders angular isometry for subset-divisor ramps

**Theorem (unconditional continuum identity).** For $k\ge1$ put $d\mu_k=dx_1\cdots dx_{k-1}/\prod_i x_i$ on the ordered simplex $0<x_1<\cdots<x_k$, $\sum x_i=1$, with the unit point mass at $x_1=1$ for $k=1$. For $0\le s\le1$ put $R_{k,s}(x)=\sum_{J\subset[k]}(-1)^{|J|}(s-x_J)_+$. Then for all $0\le s,t\le1$,
\[
 \boxed{\ \sum_{k\ge1}\int R_{k,s}(x)R_{k,t}(x)\,d\mu_k=\min(s,t).\ }
\]
Absolute convergence of the scalar cross-series follows from the diagonal identity and Cauchy–Schwarz. Equivalently the map sending $\mathbf1_{[0,s]}$ to $(R_{k,s})_{k\ge1}$ extends linearly to an isometric embedding of $L^2[0,1]$ in the Hilbert direct sum of the angular spaces. No surjectivity is asserted.

The prime stratum alone contributes $st$; removing it gives precisely the **Brownian bridge covariance kernel** $\min(s,t)-st$. This is an equality of Gram kernels of deterministic functions, not an assertion that prime factors, or even permutation ramps, are Brownian random variables. It holds at **all thresholds** and legitimately sums arbitrarily high $k$. In particular the squared Hilbert distance for a displacement $h=t-s$ is $|h|$, or $|h|-h^2$ with the prime stratum removed. Each individual finite-order ramp is piecewise linear, but the full feature path has metric exponent $1/2$.

### 1. Exact finite permutation calculation
For a uniform permutation $\pi\in S_M$ let $m_1,\ldots,m_K$ be its cycle lengths and $D_\pi(z)=\prod_i(1-z^{m_i})$. If $0\le b\le M$ write
\[
 A_\pi(b)=\sum_J(-1)^{|J|}(b-m_J)_+
 =[z^{b-1}]\frac{D_\pi(z)}{(1-z)^2},\qquad A_\pi(0)=0.
\]
The probability of a cycle multiset is $1/(\prod_i m_i\prod_\ell n_\ell!)$ with multiplicities $n_\ell$. The ordinary cycle-index exponential formula is immediate by summing independent multiplicities in the formal generating series:
\[
 \sum_{M\ge0}u^M\mathbb E_M[D_\pi(z)D_\pi(w)]
 =\exp\sum_{j\ge1}\frac{u^j}{j}(1-z^j)(1-w^j)
 =\frac{(1-uz)(1-uw)}{(1-u)(1-uzw)}.
\]
For $M\ge1$ its $u^M$-coefficient is $(1-z)(1-w)\sum_{j=0}^{M-1}(zw)^j$. Dividing by $(1-z)^2(1-w)^2$ yields
\[
 \mathbb E_M[A_\pi(b)A_\pi(c)]=\min(b,c)\quad(0\le b,c\le M).
\]
The first raw moment for $b\ge1$ equals 1, not zero. For $G_\pi(s)=\mathbb E_{B_s}A_\pi(B_s)$, $B_s\sim\operatorname{Bin}(M,s)$, the exact mixed raw moment is $\mathbb E\min(B_s,B_t')$ with **independent binomial draws**, also when $s=t$. At $s=t=1/2$ this equals $M(1-\binom{2M}M/4^M)/2$. For example $B-B'$ equals in law $\operatorname{Bin}(2M,1/2)-M$, and summing its positive tail using $j\binom{2M}{M+j}=M[\binom{2M-1}{M+j-1}-\binom{2M-1}{M+j}]$ gives $\mathbb E|B-B'|=M\binom{2M}M/4^M$.

### 2. Bernstein labels and the exact Dirichlet posterior
Work now on the full simplex with measure $\nu_k=(1/k!)\,dx_1\cdots dx_{k-1}/\prod_i x_i$ (same integrals as $\mu_k$ for symmetric functions). Although this measure is infinite for $k\ge2$, its restriction by a Bernstein weight with all counts positive is finite. At $x$ label counts $m$ by the multinomial law
\[
 w_{M,m}(x)=\frac{M!}{\prod m_i!}\prod_i x_i^{m_i},\qquad \sum m_i=M .
\]
For $m_i\ge1$ the mass is $\int w_{M,m}\,d\nu_k=M/(k!\prod_i m_i)$, and the normalized posterior is exactly $\operatorname{Dir}(m_1,\ldots,m_k)$. Counts with some $m_i=0$ are **discarded**, not normalized. Under the posterior $X_J$ has $\operatorname{Beta}(a,M-a)$ distribution for $a=m_J$, with deterministic endpoint cases $a=0,M$. The identity
\[
 M\mathbb E(s-X_J)_+=\mathbb E(B_s-a)_+
\]
holds also at $s=0,1$. Indeed both sides vanish at zero; their derivatives on $(0,1)$ are $M\Pr(\operatorname{Bin}(M-1,s)\ge a)$, by the integer beta CDF on the left and direct binomial differentiation on the right (constant endpoint shapes separately). Hence $\mathbb E_{\rm post}R_{k,s}=G_\pi(s)/M$. Multiplicities give the same factor as the cycle multiset after symmetrization.

### 3. Positive-square limit; why no infinite-mass interchange is hidden
For arbitrary finitely many real coefficients $c_j$ and thresholds $s_j$, write $f_k=\sum_j c_jR_{k,s_j}$. For fixed $k$, $f_k$ is continuous and bounded on the closed simplex and belongs to $L^1(\nu_k)\cap L^2(\nu_k)$. For example $|R_{k,s}|\le 2^{k-1}\min_i x_i$ by pairing subsets containing the smallest coordinate with the corresponding subsets not containing it. The ratio-cube chart of F4 integrates this minimum finitely: with $a_k=1$, $a_i=\prod_{j=i}^{k-1}v_j$, $x_i=a_i/S$, its ordered integrand becomes $1/S\le1$.

Define the nonnegative finite lower sum $J_{M,k}(f)=\sum_{m_i\ge1}(\int w_{M,m}\,d\nu_k)\,(\mathbb E_{\rm post}f_k)^2$, zero for $k>M$. It increases with $M$: the degree-elevation identity $w_{M,m}=\sum_i (m_i+1)w_{M+1,m+e_i}/(M+1)$ refines every eligible cell only into eligible cells. Apply weighted Jensen on each such refinement; for each eligible child $n$ the total incoming coefficient from eligible parents is at most $\sum_i n_i/(M+1)=1$. Ignoring new eligible mass from previously ineligible parents cannot hurt a nonnegative square. Also $J_{M,k}\le\int f_k^2\,d\nu_k$ by Jensen and $\sum w\le1$.

For convergence at fixed $k$, set $B_M f_k(x)=\sum_{m_i\ge1}w_{M,m}(x)\mathbb E_{\rm post} f_k$. For each interior $x$, the probability of a zero count tends to zero, $m/M\to x$ in probability, and each posterior coordinate has mean $m_i/M$ and variance $\le1/[4(M+1)]$. Uniform continuity therefore gives $B_M f_k(x)\to f_k(x)$. Since $J_{M,k}=\int f_k B_M f_k\,d\nu_k$ and the integrand is bounded in modulus by $\|f_k\|_\infty |f_k|$, dominated convergence applies **without requiring finite total measure**. Thus $J_{M,k}\uparrow\int f_k^2\,d\nu_k$.

Now monotone convergence over counting measure on $k$ is legitimate:
\[
 \sum_k\int f_k^2\,d\mu_k
 =\lim_{M\to\infty}\sum_{k=1}^M J_{M,k}
 =\lim_{M\to\infty}\frac1M\mathbb E_\pi\left(\sum_j c_jG_\pi(s_j)\right)^2
 =\sum_{i,j}c_i c_j\min(s_i,s_j).
\]
The last equality follows from the exact finite calculation, since $B_s/M\to s$ in $L^1$ (including endpoints). Polarize to obtain the theorem. The density of finite linear combinations of interval indicators gives the isometric extension.

### 4. Center, true arithmetic implications and limits
At $s=t=1/2$ the total angular squared energy is $1/2$. The one-factor part is $1/4$. The two-factor part is $\int_0^{1/2}x/(1-x)\,dx=\log2-1/2$. Odd $k\ge3$ vanish by complement pairing, so even $k\ge4$ carry energy **$3/4-\log2$**. In F4's actual positive dyadic mean argument one may use $R_k^2$ on each compact exponent region, with an extra factor $\log N$ in the arithmetic denominator ($R(\log p)^2$ scales quadratically). Taking finite sectors first, followed by monotone exhaustion, gives this angular energy as an unconditional **lower bound** on the liminf normalized arithmetic mean of the corresponding unmarked, squarefree, $\Lambda(n)$-weighted central sectors. This does not supply a matching arithmetic upper bound, moment-law convergence for every $N$, or a transfer for $N$-dependent shrinking threshold displacements. Squared norm control is not a one-sided positive-part estimate and is not Goldbach.

Related literature, not claims of priority: cycle weights here are the classical uniform-permutation specialization of Ewens' distribution; see [Arratia–Barbour–Tavaré on cycle lengths and scale-invariant couplings](https://user.math.uzh.ch/barbour/pub/Barbour/ABT_ThreeCouplings.pdf). [Hambly–Keevash–O'Connell–Stark](https://people.maths.ox.ac.uk/keevash/papers/permutations-journal.pdf) study the random permutation characteristic polynomial. [Graham's Barban–Vehov estimate](https://www.sciencedirect.com/science/article/pii/0022314X78900100) concerns related classical arithmetic sieve squares. The proof above is self-contained for the particular continuous angular Gram identity; a new-to-this-project derivation is **not** proof of first publication.

[Exact integer/Fraction verifier](check-F7.py) and [receipt](F7-verification.txt) independently enumerate finite cycle types, test all cutoff pairs through $M=18$, test beta identities including endpoints, and check the midpoint second moment. Finite tests corroborate algebra; the limiting argument is the proof.
