# F6: A monotone finite permutation certificate for the unsigned budget; unconditional obstruction above four fifths

**Certified result.** On the actual dyadic even-$N$ arithmetic mean of B29's $Q_{\rm mid}+V$, in the normalization of [F4](F4-real-mean-obstruction-test.md),
\[
 \liminf_X\frac{\sum(Q_{\rm mid}+V)}{\sum N\mathfrak S(N)}
 \ge\frac{16018543996780043515110}{20000000000000000000000}
 =0.8009271998390021757555 >4/5 .
\]
Consequently a uniform pointwise budget with fixed $\eta\ge1/5$ is impossible for all sufficiently large even $N$. The original sufficient condition allows arbitrarily smaller positive margins. **We have not disproved that condition at $1$, and certainly have not proved or disproved Goldbach.** This is an integral/integer certificate, not simulation evidence.

### 1. Bernstein certificate and convergence
For ordered simplex measure $\mu_k$ and $R=R_{k,1/2}$ as in F4, write $c_k^\pm=\int(\pm R)_+\,d\mu_k$, $s_k=c_k^+-c_k^-$. Fix an integer $M$. Under the full simplex measure with factor $1/k!$, insert multinomial probabilities $w_m(x)=M!\prod x_i^{m_i}/m_i!$, $\sum m_i=M$. Dropping every label with a zero count is allowed for nonnegative quantities; do **not** normalize its possibly infinite raw mass. For $m_i\ge1$ the weighted mass is $M/(k!\prod m_i)$ and the posterior is Dirichlet$(m)$ by the simplex beta integral. If $a=m_J$, then $M\mathbb E(1/2-X_J)_+=\mathbb E(B-a)_+$ with $B\sim\operatorname{Bin}(M,1/2)$, from the integer beta CDF, also valid at $a=0,M$. Full details at general thresholds are in [F7](F7-angular-bridge-isometry.md).

For a partition $m_1\le\cdots\le m_k$ let $n_j$ be its multiplicities and put
\[
 A_m(b)=\sum_J(-1)^{|J|}(b-m_J)_+,\quad G_m=2^{-M}\sum_{b=0}^M\binom Mb A_m(b),\quad
 z_m=\prod_i m_i\prod_j n_j!.
\]
Then $\mathbb E_{\rm post} R=G_m/M$. The exact lower sums are
\[
 L^\pm_{k,M}=\sum_{m_1+\cdots+m_k=M,\ 1\le m_1\le\cdots\le m_k}
       \frac{(\pm G_m)_+}{z_m}\ \uparrow\ c_k^\pm .
\]
Jensen in each positive label gives the lower bound. Degree-elevation $w_{M,m}=\sum_i (m_i+1)w_{M+1,m+e_i}/(M+1)$, with incoming eligible mass $\le1$, gives monotonicity by convexity. For fixed interior $x$, $m/M\to x$ in probability, zero counts vanish in probability, and the Dirichlet posterior concentrates on $m/M$. Therefore if $R(x)\ne0$, the posterior mean has the correct sign with probability tending to one. The lower sum equals the integral of $\pm R$ times the conditional fraction of eligible labels with $\pm\mathbb E_{\rm post}R>0$. Dominated convergence is valid since $|R|$ is integrable for fixed $k$ (smallest-coordinate bound of F4); at $R=0$ the integrand vanishes. Exchange the nonnegative monotone sums in $M$ and $k$ if desired. It follows that the **simplex** strict threshold $\log2+\sum_{k\ge6,\text{ even}}c_k^+>1$ is equivalent to an inequality for **some finite** $M$ replacing the $c_k^+$ by the $L_{k,M}^+$. This is not asserted to be necessary for a violation by an individual actual $N$.

Here $1/z_m$ is exactly the probability of cycle type $m$ of a uniform permutation of $M$ elements. The normalization comes from an exact Bernstein identity, not random-prime modeling. The cycle analogy itself has precedents: [Granville–Koukoulopoulos–Maynard, §1.3](https://dms.umontreal.ca/~koukoulo/documents/publications/sieveweights.pdf) discuss permutation cycles as analogues of prime factors for signed divisor weights. The certificate and its specific threshold should be assessed on the proof here, not on a priority claim. At finite $M\ge1$ the signed mean over all cycle types is $1-2^{-M}$, since the mean of $\prod(1-z^{m_i})$ is $1-z$. The single-cycle contribution is $1/2$ and odd orders $\ge3$ vanish at the symmetric binomial midpoint. The even-order signed mean is thus exactly $1/2-2^{-M}$, compatible with F5.

### 2. Exact evaluation and the four-fifths bound
Set $D=10^{22}$. The verifier rounds **down each nonnegative partition contribution** to a multiple of $1/D$, so its output is always a valid lower bound; the missing part is less than the partition count divided by $D$. At $M=448,k=6$ it visits exactly 219492069 partitions and proves $c_6^-\ge406873731988418568686/D$. At $M=200,k=8$ it visits 87914929 partitions and proves $c_8^+\ge115285967901603188869/D$. Importantly, the first certificate is for the **negative part**; using the exact relation $c_6^+=s_6+c_6^-$ and F5's $s_6$ lower bound is stronger than using the direct finite $c_6^+$ bound.

With denominator $10^{10}$, F5 certifies $\log2\ge6931471791/10^{10}$, $s_6\ge516568027/10^{10}$, $2c_{10}^+\ge(52343314+6044931)/10^{10}$, $2c_{12}^+\ge(20139239-382523)/10^{10}$. Add the four positive orders 6,8,10,12 to $\log2$ to obtain the displayed exact total. The passage to actual even $N$ uses F4's proven positive compact-prime mean lower bound, not a conjectured pointwise asymptotic.

### 3. Executable, independent counts and arithmetic audit
Run `node check-F6-four-fifths.mjs` for the exact certificate (several minutes on one CPU); run `python3 check-F6-cycle-types.py` for the independent straightforward small-size backend. [Exact computation receipt](F6-four-fifths-receipt.txt).

The optimized verifier constructs $H[a]=\sum_b\binom Mb(b-a)_+$ by downward binomial suffix summation. For even $k\ge4$, pairing a subset excluding the last part with its complement gives
\[
 2^M G_m=2\sum_{J\subset[k-1]}(-1)^{|J|}H[m_J].
\]
Indeed $H[M-a]-H[a]=(a-M/2)2^M$ by symmetry of $B$; the affine discrepancy summed against signs on $k-1\ge2$ coordinates is zero. For a prefix, replace the current array by $F[a]-F[a+x]$ when appending $x$. When three parts $x,y,z$ remain, $z$ is forced by the total and the final numerator is $2(F[0]-F[x]-F[y]+F[x+y])$. At each appended part $x$ multiply $z_m$'s accumulating denominator by $x$ times its new multiplicity. Index loops enumerate all and only nondecreasing tuples. Independent dynamic programming checks both full partition counts using $p_k(M)=p_{k-1}(M-1)+p_k(M-k)$ with $p_0(0)=1$. The terms partition by existence/nonexistence of a part of size 1.

Arithmetic in $H$, differences, binomial recurrences, class weights, flooring, totals and threshold comparison is **BigInt**. Only loop indices, array indices, the small part times multiplicity ($\le448\cdot8$), and partition counters (below $2^{28}$ in the production runs) use JS Number, far below its exact integer limit $2^{53}$. Float conversions are for the optional display only. Work is one constant number of large-integer operations per complete partition plus the $O(M)$ difference arrays on prefixes through depth $k-3$. Space is $O(kM)$ large integers along the active recursion (excluding ordinary runtime heap management). The Python backend uses a direct signed polynomial by multiplying $1-z^{m_i}$, all cycle types, and exact $M!$ class sizes; it checks total class mass, odd-center annihilation, the full signed mean, and monotonicity at the tested sizes.
