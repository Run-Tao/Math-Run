# A fixed density-one set of primes with Fourier-invisible reweighting and infinitely many binary holes

**Research supplement, 29 December 2026.** This is a negative theorem about which data can distinguish the primes from a weighted subset of them. It is neither a disproof nor a proof of the binary Goldbach conjecture. No originality or publication-priority claim is made.

## 1. Statement

Write \(e(u)=\exp(2\pi i u)\) and \(\vartheta_0(n)=(\log n)\mathbf1_{\{n\ \mathrm{prime}\}}\). Let \(N_0=2,\ N_{j+1}=N_j^4\). There exist a **single fixed set** \(S\) of genuine rational primes and a function \(F\), supported on \(S\), with these simultaneous properties:

1. \(F(p)\in\{0,\log p,2\log p\}\) at every prime and \(F(n)=0\) at composite \(n\) and at 1. For \(X\) sufficiently large,
   \[
   \#\{n\le X:F(n)\ne\vartheta_0(n)\}\ll
   \frac{X(\log\log X)^2}{(\log X)^2}.
   \]
   In particular \(|S\cap[1,X]|/\pi(X)\to1\). Even in each **fixed** reduced class modulo a fixed \(q\), its relative density is one, by the ordinary prime number theorem in arithmetic progressions and the same total exception bound.
2. No \(N_j\), \(j\ge1\), is a sum of two elements of \(S\), including repetitions. Thus \((F*F)(N_j)=0\) for the ordinary additive convolution of these positive-integer weights.
3. Put \(D=F-\vartheta_0\). For every large \(X\),
   \[
   \sup_{\alpha\in\mathbb R}\max_{t\le X}
   \left|\sum_{n\le t}D(n)e(n\alpha)\right|
       \ll \sqrt{X\log X}\,\log\log X.
   \]
4. For every large \(X\) and integer \(q\ge1\), without a coprimality restriction on \(a\),
   \[
   \max_{a\bmod q}\max_{t\le X}\left|
   \sum_{\substack{n\le t\\n\equiv a\ (q)}}D(n)\right|
     \ll \bigl(\sqrt{X/q}+1\bigr)(\log X)^{3/2}.
   \]
   Consequently the sum over \(q\le\sqrt X\) is \(\ll X^{3/4}(\log X)^{3/2}\). The same estimate, up to a factor of two, holds for the maximum over subintervals of \([1,X]\).

All implied constants here are absolute. For small \(X\) in intermediate estimates, one can replace \(\log X,\log\log X\) by \(\log(3X),\log\log(9X)\).

**What is and is not being transferred.** If one invokes the classical maximal Bombieri–Vinogradov theorem for \(\vartheta_0\), then for each \(A>0\) some \(B(A)\) gives
\[
 \sum_{q\le\sqrt X/(\log X)^B}
 \max_{(a,q)=1}\max_{t\le X}
 \left|\sum_{\substack{n\le t\\n\equiv a\ (q)}}F(n)-\frac{t}{\varphi(q)}\right|
 \ll_A\frac{X}{(\log X)^A}.
\]
This follows by triangle inequality; no prime distribution theorem is used to manufacture \(F\). The BV and additive-Fourier conclusions are for the **reweighted** set, not for its plain indicator. The density and binary holes concern its actual unweighted support.

## 2. Uniform elementary upper sieve for a reflection pair

For every power of two \(N\), uniformly for \(3\le t\le N\), let
\[
 H_N(t)=\#\{1\le n\le t: n,\ N-n\text{ are both prime}\}.
\]
We prove
\[
 H_N(t)\ll \frac{t(\log\log t)^2}{(\log t)^2}
 \tag{1}
\]
for large \(t\), without uniformity hypotheses on primes in progressions. Only this upper bound is needed.

Take \(k=\lceil200\log\log t\rceil\), \(b=t^{1/(16k)}\), \(P_b=\prod_{p\le b}p\); in the proof \(t\) is sufficiently large that \(b\ge2\). Apart from at most \(2b\) integers with a prime member \(n\) or \(N-n\) at most \(b\), the prime pairs are among \(n\le t\) avoiding the residues \(0,N\bmod p\) for every \(p\le b\). There are \(\nu_2=1\) and \(\nu_p=2\) forbidden residues for odd \(p\), because \(N\) is a power of two. For a squarefree \(d\mid P_b\), requiring the forbidden condition at each \(p\mid d\) specifies \(\nu(d)=\prod_{p\mid d}\nu_p\) residue classes. By CRT the count is \(t\nu(d)/d+O(\nu(d))\).

Use the two inclusion–exclusion truncations of orders \(k-1,k\). Even order is an upper bound and odd order a lower bound; the independent product \(\prod_{p\le b}(1-\nu_p/p)\) lies between the corresponding two normalized main sums (apply the same inequalities to independent Bernoulli events). Their width is
\[
 \sum_{\substack{d\mid P_b\\\omega(d)=k}}\nu(d)/d
 \le (2T)^k/k!,\qquad T=\sum_{p\le b}1/p.
\]
All moduli used satisfy \(d\le b^k=t^{1/16}\), so the **total** integer-count error in each truncation is \(O(\sum_{d\le t^{1/16}}d)=O(t^{1/8})\), using \(\nu(d)\le d\). For \(s=1+1/\log b\),
\[
 T\le e\log\zeta(s)\le e\log(1+\log b)\le 2e\log\log t
\]
for sufficiently large \(t\); the middle inequality is the integral comparison for \(\zeta(s)\). Since \(k!\ge(k/e)^k\), the truncation width is at most \((4e^2/200)^k\ll(\log t)^{-4}\).

Let \(A_b=\prod_{p\le b}(1-1/p)^{-1}\). The product expands to a sum of \(1/m\) over \(b\)-smooth positive integers, hence \(A_b\ge\sum_{m\le b}1/m\ge\log b\). The local factor divided by \((1-1/p)^2\) equals 2 at \(p=2\) and \(1-1/(p-1)^2\le1\) at each odd prime. Therefore the normalized product is at most \(2/A_b^2\). We obtain
\[
 H_N(t)\le 2b+\frac{2t}{(\log b)^2}+O(t(\log t)^{-4}+t^{1/8}).
\]
As \(\log b=\log t/(16k)\), this proves (1). All dependencies in (1) are independent of the power of two \(N\). A standard two-dimensional upper-bound sieve would give a sharper variant, but is unnecessary.

## 3. Inductive construction; protection of all previous targets

Set \(F=\vartheta_0\) on \([1,N_0]\). At each step let \(L=N_{j-1}\), \(N=N_j=L^4\); never alter \([1,L]\). On the **guard interval** \([N-L,N]\) put \(F=0\). The remaining new integers \(L<n<N-L\) are closed under \(n\mapsto N-n\). Its only fixed point \(N/2\) is a composite power of two for these targets. On each two-element orbit:

* If fewer than two entries are prime, leave \(F=\vartheta_0\) at both entries.
* If \(x<y=N-x\) are both prime, assign an independent fair sign \(\epsilon_{x,y}\). At the \(+\) sign use \(F(x)=2\log x,\ F(y)=0\), and at the \(-\) sign use \(F(x)=0,\ F(y)=2\log y\).

We will choose one admissible sign vector for each finite block. In **every** outcome exactly one of two paired interior primes is retained. If one summand is at most \(L\), its reflection is in the guard; pairs of two old integers cannot sum to \(N>2L\). No later step can restore a representation of \(N\). This proves all the binary holes simultaneously. On the random interior the two discrepancies for a double-prime pair are \(\epsilon_{x,y}\log x,-\epsilon_{x,y}\log y\). Both have mean zero; they are not in general negatives of one another, and their pairwise **mass is not exactly preserved**. No such preservation is needed.

In a prefix \(n\le t\) of a block (\(L<t\le N\)), changed interior entries are among the \(H_N(t)\) integers in (1). Guard changes contribute at most \(L+1\), and only when \(t\ge N-L\), where \(L\ll t^{1/4}\). The bound in part 1 therefore holds per block. Summing previous whole blocks preserves it: their endpoints are successive fourth powers, and a term \(u(\log\log u)^2/\log^2u\) at the fourth root of a large \(u\) is \(o(1)\) times its value at \(u\). The density conclusion now follows even from \(\pi(X)\gg X/\log X\).

## 4. Selecting one sign vector that works for all prefix tests

For a fixed prefix \(L<t\le N\) and frequency \(\alpha\), its interior discrepancy is
\[
 Z(t,\alpha)=\sum_{x<y}\epsilon_{x,y}
   [(\log x)\mathbf1_{x\le t}e(x\alpha)
            -(\log y)\mathbf1_{y\le t}e(y\alpha)].
\]
The sum is over double-prime interior orbits; the number of nonzero coefficients is at most \(H_N(t)\). Each has magnitude at most \(2\log N\). For complex coefficients \(c_i\), independent fair signs satisfy
\[
 \Pr\bigl(|\sum\epsilon_i c_i|>u\bigr)
 \le 4\exp[-u^2/(4\sum|c_i|^2)].
 \tag{2}
\]
Indeed \(\mathbb E e^{s\epsilon r}=\cosh(sr)\le e^{s^2r^2/2}\) for real \(r\); apply the resulting real tail inequality to the two coordinates at threshold \(u/\sqrt2\). Zero variance is handled separately.

Test all integer prefixes in the block and the frequency grid \(h/N^3,\ 0\le h<N^3\). At most \(N^4\) tests occur. By (2) and a union bound, failure probability is at most \(1/8\) for the simultaneous bound \(C\log N\sqrt{H_N(t)\log(3N)}\) on the grid, with an absolute sufficiently large \(C\). Deterministically \(|\partial_\alpha Z|\le 2\pi\sum_{n\le N}n\log N\ll N^2\log N\); passing to any continuous frequency costs \(O(\log N/N)\). Now \(L<t\le N=L^4\) implies \(\log N\le4\log t\); substituting (1) gives
\[
 |Z(t,\alpha)|\ll\sqrt{t\log t}\log\log t+1. \tag{3}
\]

For a fixed modulus \(q\le N\), residue \(a\), and prefix \(t\), use the same sum with \(e(n\alpha)\) replaced by \(\mathbf1_{\{n\equiv a\ (q)\}}\). Each nonzero coefficient uses at least one distinct element of that residue class up to \(t\), hence there are at most \(t/q+1\) such coefficients. Each has magnitude at most \(2\log N\). There are at most \(N\sum_{q\le N}q\le N^3\) tests. Again by (2), excluding a set of probability at most \(1/8\) gives for every test
\[
 |Z_{q,a}(t)|\ll (\log t)^{3/2}\sqrt{t/q+1}. \tag{4}
\]
When \(q>N\), every residue class contains at most one element in the block and the analogous bound is trivial. Thus a vector of signs satisfying both (3) and (4) exists in each block; choose one, for example the first successful vector in a fixed order. There is no appeal to an infinite intersection of positive-probability events.

The deterministic guard adds at most \((L+1)\log N\) to (3), and at most \(((L+1)/q+1)\log N\) to (4), only at \(t\ge N-L\asymp N\). These fit the same right sides: \(L^2\ll t\) and \(q\ge1\). Initial bounded values can be absorbed in the absolute constants.

## 5. Gluing; half-density variant; conclusion

To bound a prefix of the whole sequence, add its final partial block and all completed blocks. The preceding logarithms are a geometric sequence with ratio \(1/4\) going backwards. Consequently
\[
 \sum_{u}(\log(3u))^{3/2}(\sqrt{u/q}+1)
 \ll(\log(3t))^{3/2}(\sqrt{t/q}+1),
\]
where \(u\) ranges over the completed endpoints up to \(t\) and the possible last partial endpoint \(t\) itself. The analogous domination for (3) follows from the fourth-power growth of the endpoints. Taking the maximum over smaller prefixes yields parts 3 and 4. Finally \(\sum_{q\le\sqrt X}(\sqrt{X/q}+1)\ll X^{3/4}\).

A simpler alternative with **constant positive weight ratio** keeps the guard rule, but tosses a fair orientation even on orbits containing only one prime, retaining whichever endpoint wins if prime. Then \(F_{1/2}(n)=2(\log n)\mathbf1_{n\in S_{1/2}}\) off the initial finite segment (which may also be initialized with this convention). The holes and AP discrepancy persist. In (3) replace \(H_N(t)\) by \(t\), giving \(O(\sqrt X(\log X)^{3/2})\) instead. Partial summation from its frequency-zero bound and the prime number theorem give \(S_{1/2}\) relative density \(1/2\). This is a different set from the density-one construction.

The fixed density-one theorem shows why an argument invariant under bounded prime-supported reweightings, using only the stated one-variable distribution tests and support density, cannot force a positive binary representation at **each** sufficiently large even integer. It does not say full arithmetic identities of the primes, actual binary correlations, or the details of a particular zero-sum formula survive the construction. In particular the weighted countermodel does not itself possess the primes' Euler product or explicit formula.

### Literature boundary

A related genuine density theorem of [Ali Alsetri and Xuancheng Shao, *Acta Arithmetica* 218 (2025), 285–295](https://doi.org/10.4064/aa240615-19-9) concerns representation of **almost all** evens under positive density in every reduced class. They also construct sets of global relative density at least \(1-\varepsilon\) missing a positive proportion of even numbers. The fixed missing targets above form a sparse sequence; no conflict is asserted. We have not established priority for the present combined obstruction. For the optional classical analytic input in Section 1, see [R. C. Vaughan, *The Bombieri–Vinogradov Theorem*](https://personal.science.psu.edu/rcv4/Bombieri.pdf). The elementary construction, concentration, local counts and holes above are not conditional on RH or GRH.
