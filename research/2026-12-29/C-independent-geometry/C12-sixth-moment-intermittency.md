# C12. A fixed even center sees a large actual sixth ramp moment near a specified short cutoff

Let \(N\) be any sufficiently large even integer, \(L=\log N,\ l=\log L,\ I=[N/3,2N/3]\). Put \(P=N-p\). There exists a divisor \(d\mid\operatorname{rad}N\) with \(\log d\le C l^2\) such that at
\[
                  t=L/16-\log d
\]
one has, **unconditionally**,
\[
 \frac1{|I|}\sum_{\substack{p\in I\ {\rm prime}\\(P,N)=1}}
    (\log p)\mu^2(P)\left|\frac{F_t(P)}{L}\right|^6
               \gg \frac{L^8}{l^{63}}. \tag{1}
\]
Consequently some true prime \(p\) in this range with squarefree \(P\) satisfies
\[
                    |F_t(P)|/L \gg L^{9/4}/l^{16}. \tag{2}
\]
The cutoff is \(L/16-O((\log L)^2)\), **not necessarily exactly \(L/16\)**; \(d\) may depend on \(N\). The sign of this extreme value is unspecified. Nothing here proves Goldbach. Compare [C11](./C11-both-large-tails-fixed-ramp.md), which gives opposite prescribed signs at exactly \(L/16\) for fixed amplitudes, by a different mechanism.

### 1. Which published theorem and which normalization?

[Granville, Koukoulopoulos and Maynard, *Sieve weights and their smoothings*, Ann. Sci. Éc. Norm. Supér. 54 (2021), equation (1.9) and Theorem 1.3](https://arxiv.org/pdf/1606.06781) use \(M_f(n;R)=\sum_{d\mid n}\mu(d) f(\log d/\log R)\). Their finite moment \(M_{f,m}(R)\) has denominator \([d_1,\ldots,d_m]\) after expansion; this is **exactly** expectation in the independent model where each prime \(\ell\le R\), **including 2**, is present with probability \(1/\ell\). In their Theorem 1.3 take \(f=f_1=(1-x)_+\) on \(x\ge0\), \(m=2k=6\). Their exponent is \(\max\{\binom63-6(1+1),-1\}=8\), with **positive** leading coefficient. Hence for \(R=e^{L/16}\) and model subset \(X\),
\[
 \mathbb E\left|\mathcal F_{L/16}(X)\right|^6\gg L^8,\qquad
 \mathcal F_t(X)=L^{-1}\sum_{e\mid \prod_{\ell\in X}\ell}\mu(e)(t-\log e)_+ .
\]
Here their random variable has normalization \(1/\log R\), whereas ours has \(1/L\); the ratio is exactly \(1/16\) before taking the sixth power. No transference to the actual prime sample is contained in their theorem.

### 2. Omit the prime factors of \(N\), with a controlled time translation

Divide \(X\) into the independently sampled good-prime set \(Y\) on \(\ell\nmid N\) and an omitted random set on \(\ell\mid N\). Write \(D\) for the product of **present** omitted primes, all \(\le R\). Then exactly
\[
 \mathcal F_{T}(X)=\sum_{e\mid D}\mu(e)\mathcal F_{T-\log e}(Y),\qquad T=L/16.
\]
This includes negative times, for which the ramp vanishes. For fixed \(D\),
\[
 \mathbb E_Y|\mathcal F_T(X)|^6
 \le 2^{5\omega(D)}\sum_{e\mid D}\mathbb E_Y|\mathcal F_{T-\log e}(Y)|^6.
\]
Uniformly in \(t\le T\), \(|\mathcal F_t(Y)|\le2^{|Y|}\), whence \(\mathbb E_Y|\mathcal F_t|^6\le\prod_{\ell\le R}(1+63/\ell)\ll L^{63}\). Also \(\mathbb E\,64^{\omega(D)}=\prod_{\ell\mid N,\ell\le R}(1+63/\ell)\ll l^{63}\): for \(\ell\le L\) use Mertens and for larger prime divisors \(\sum1/\ell\ll1\). We cannot discard large shifts just by this expectation with no tail control.

For \(\sigma=1/l\),
\[
 \mathbb E[64^{\omega(D)}D^\sigma]
   =\prod_{\ell\mid N,\ \ell\le R}(1+(64\ell^\sigma-1)/\ell)
   \ll l^{C_0}.
\]
Indeed \(\ell^\sigma\le e^2\) for \(\ell\le L^2\); and for \(\ell>L^2\), \(\sum_{\ell\mid N}\ell^{-1+\sigma}\ll L(L^2)^{-1+1/l}\ll1/L\). Rankin gives \(\mathbb E[64^{\omega(D)}1_{\log D>K l^2}]\ll L^{-K}l^{C_0}\). With \(K=100\), all such \(D\) contribute at most \(O(L^{63-K}l^{C_0})=o(1)\) to the Hölder bound, by the crude moment just proved. On the rest **every** \(e\mid D\) has \(\log e\le Kl^2\), and their combined coefficient is \(\le64^{\omega(D)}\). It follows that
\[
 \max_{\substack{e\mid\operatorname{rad}N\\\log e\le Kl^2}}
 \mathbb E_Y|\mathcal F_{T-\log e}(Y)|^6
           \gg L^8/l^{63}. \tag{3}
\]
This is a maximum over finitely many cuts, **not** an assertion that the expectation at the original cut is preserved.

### 3. The true prime/squarefree sample has an Euler moment, via ordinary BV

For \(0\le t\le T\) expand the six normalized ramps with \(\lambda_r=\mu(r)(t-\log r)_+/L\). All nonzero terms have \(r\le N^{1/16}\) and \(|\lambda_r|\le1\). The squarefree weight \(\mu^2(P)=\sum_{j^2\mid P}\mu(j)\) is truncated at \(J=L^{B}\). Since \(|\mathcal F_t(P)|^6\le\tau(P)^6\), the absolute error in the \(\Lambda(p)\)-weighted sum is
\[
 \ll NL^{O(1)}\sum_{j>J}\tau(j^2)^6/j^2\ll NL^{O(1)}J^{-1/2}
\]
by writing \(P=j^2m\) and the elementary fixed divisor moment bound for \(\sum_{m\le x}\tau(m)^6\). Choose \(B\) according to the desired log saving. Under the unit condition \((P,N)=1\), all divisors \(j,r_i\) are coprime to \(N\). On dropping that explicit unit condition **after** imposing coprimality of the divisors in the expansion, the extra \(p\) with \(\Lambda(p)\ne0\) are powers of primes dividing \(N\); their contribution is \(N^{o(1)}\) by the divisor bound.

The modulus \(q=[j^2,r_1,\ldots,r_6]\le J^2N^{6/16}\) has a fixed power gap below \(N^{1/2}\), and \(p\equiv N\bmod q\) is a reduced class. Multiplicity per modulus is \(\le\tau(q)^7\), since \(j\) and each \(r_i\) divide \(q\). Ordinary maximal Bombieri–Vinogradov therefore replaces the prime sums by \(|I|/\varphi(q)\) with total error \(O_A(NL^{-A})\), uniformly in the cutoff. As usual for the fixed divisor weight, split at \(\tau(q)^7\le L^M\) and bound the complement by the trivial \(E(q)\ll NL\tau(q)/q\) and the higher fixed divisor harmonic moments. The replacement of \(\Lambda(p)\) by genuine \((\log p)1_{\mathbb P}(p)\) costs \(O(N^{1/2+o(1)})\).

Extend \(j\) in the main term to infinity. If \(b=[r_1,\ldots,r_6]\), both \(b,j\) squarefree, then \(1/\varphi([j^2,b])=\varphi((j,b))/[\varphi(j^2)\varphi(b)]\). The number of local nonempty assignments of a prime in \(b\) to six squarefree divisors is 63. Dropping the size conditions except for prime factors \(\le R\), their absolute Euler budget is thus
\[
 \frac{64^{\omega(j)}}{\varphi(j^2)}
        \prod_{\substack{\ell\le R\\\ell\nmid j,\ \ell\nmid N}}(1+63/(\ell-1))
 \ll \frac{64^{\omega(j)}}{\varphi(j^2)}L^{63}.
\]
The \(j>J\) tail is \(O(L^{63}J^{-1/2})\). Euler summation over \(j\) now gives exactly \(A_0(N)a(b)\), where
\[
 A_0(N)=\prod_{\ell\nmid N}(1-1/[\ell(\ell-1)])\asymp1,\qquad
 a(\ell)=\frac{\ell-1}{\ell^2-\ell-1}\quad(\ell\nmid N)
\]
and \(a\) multiplies on squarefree products. Indeed, if \(\ell\mid b\) the raw factor is \(1/(\ell-1)-1/[\ell(\ell-1)]=1/\ell\); if not, it is \(1-1/[\ell(\ell-1)]\). The normalized true moment on the left of (1) therefore equals
\[
          A_0(N)\,\mathbb E_{Y_a}|\mathcal F_t(Y_a)|^6+O_A(L^{-A}), \tag{4}
\]
where \(Y_a\) has independent \(\ell\nmid N,\ \ell\le R\) with inclusion probability \(a(\ell)\). The errors involve absolute divisor moments; no guessing cancellation in the six-fold expansion is necessary for this **transfer identity**.

Compare \(Y_a\) to \(Y\) from (3) using pointwise likelihood ratios, not by comparing a signed divisor expansion term by term. For every present odd prime the ratio is \(\ell a(\ell)=1+O(\ell^{-2})\ge1\); for every absent prime it is \((1-a(\ell))/(1-1/\ell)=1-O(\ell^{-3})>0\). Their products are bounded above and below by positive absolute constants. Prime 2 is absent from both because \(N\) is even; its GKM contribution was handled in §2, not silently dropped. Hence the expectation of any **nonnegative** observable, including this sixth power, is comparable in both models. Equations (3)–(4) prove (1).

### 4. Intermittency, scope and a generalization

[B42 (1)](../42-short-ramp-quadratic/B42/B42-unconditional-true-short-ramp-covariance-zh.md) at \(t/L=1/16+o(1)\) gives for the same actual normalized square statistic the upper bound \(O(S(N)/L)\); uniformity holds on a fixed compact interior of the short-cut range. Using \(X^6\le (\max|X|)^4 X^2\) and \(S(N)\ll l\) gives (2). Because \(|F_t(P)|/L\le2^{\omega(P)}\), some contributing \(P\) must have \(\omega(P)\ge(9\log L/4-O(\log l))/\log2\). Thus an endpoint detector limited to bounded factor rank does not see all extreme values that actually drive these high moments.

For each fixed even \(m=2k\ge6\), the same argument with \(T=L/(4m)\) uses GKM power \(E_m=\binom{m}{m/2}-2m\), divisor modulus \(e^{mT}=N^{1/4}\), and omission weight \(2^{m\omega(D)}\). The resulting true \(m\)-th moment has lower bound \(\gg_m L^{E_m}/l^{2^m-1}\) at some \(t=T-O_m(l^2)\); compared with the second moment this yields actual amplitude \(\gg_m L^{(E_m+1)/(m-2)}/l^{2^m/(m-2)}\). In particular any **fixed** power of \(L\) can be exceeded at a sufficiently short fixed relative cutoff plus \(o(1)\) translation, for every sufficiently large even \(N\). The baseline relative cutoff depends on \(m\); this does not give all those powers at \(1/16\). No sign separation, no effective computational bound, no parity theorem and no priority claim.

[Exact finite local-model checks](./verify_C12.js) and [receipt](./C12-receipt.json), using small integer log weights for exact subset computations. They test structural identities, not the theorem of GKM or BV.
