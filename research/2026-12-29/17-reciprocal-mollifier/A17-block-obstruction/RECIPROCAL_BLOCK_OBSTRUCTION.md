# A17: An actual short reciprocal-mollifier obstruction at the critical scale

**Status:** proved conditional on Dirichlet GRH, adopted as the project's externally verified input. No assertion of Goldbach, a new result about individual zero locations, or the needed averaged ratios estimate. The argument below is an independent quantitative obstruction to one natural route for the ratios condition of A16, irrespective of how coefficients of the short reciprocal polynomial are optimized. Novelty relative to all prior literature is not asserted. The appendix finite checks do not formalize the analytic argument in Lean.

## 1. The exact obstruction

Let $q\to\infty$ through odd primes, $L=\log q$, $\sigma=1/2+1/L$. Fix
$$0<a<a'<b<1,\qquad 0<\delta<\tfrac12\min(a'-a,1-b).$$
Fix $K_0\ge0$. For each nonprincipal character $\chi\bmod q$ (all such characters are primitive) allow an arbitrary polynomial
$$ M_\chi(t)=\sum_{n\le q^a} A_{q,\chi,n}\chi(n)n^{-\sigma-it},
\qquad |A_{q,\chi,n}|\le q^{K_0}.$$
Its coefficients are independent of $t$ but need not be independent of $q$ or $\chi$. Put $F_\chi(t)=L(\sigma+it,\chi)^{-1}$. Average either over all primitive characters $\mathbb E_*$ or all odd characters $\mathbb E_-$; both are genuine probability averages.

There exist positive normalized time weights $w_q$, fixed independently of the coefficients, and $H=C\log\log q$ with a sufficiently large absolute constant $C$ depending on $\delta$, such that
$$
\int_{-H}^{H}w_q(t)\mathbb E_\bullet|F_\chi(t)-M_\chi(t)|^2\,dt
 \ \ge\ \frac{3}{\pi^2}(e^{-2a'}-e^{-2b})\log q +o(1). \tag{17.1}
$$
Here $\bullet=*$ or $-$ and the error is uniform over the allowed coefficients with fixed $K_0$. This lower bound concerns **mean square**, not its square root. In particular it excludes a small unweighted reciprocal substitution even locally at double-logarithmic heights in these positive weighted means. It does not exclude a long mollifier, one with $t$-dependent coefficients, or cancellation involving numerator factors of ratios. It does not identify the exact constant 100 used in one earlier A16 height cutoff; $C$ here may be larger.

### 1.1 Weight with finite logarithmic Fourier support

For large $q$, define
$$ \alpha=2/H,\quad m=\lfloor\delta LH/8\rfloor,\quad
   w_q(t)=c_q\left(\frac{\sin\alpha t}{\alpha t}\right)^{2m},
\qquad \int_{\mathbb R}w_q(t)dt=1.$$
All singularities of this expression at zero are removable; $w_q\ge0$ on the real axis and it extends to an entire function. Use convention $\widehat w_q(\xi)=\int_\mathbb R e^{it\xi}w_q(t)\,dt$, so $\widehat w_q(0)=1$ and $|\widehat w_q|\le1$. The sinc factor is the integral $(2\alpha)^{-1}\int_{-\alpha}^{\alpha}e^{itv}dv$. Consequently $\widehat w_q$ is supported in $[-2m\alpha,2m\alpha]\subset [-\delta L,\delta L]$: convolution of $2m$ copies of the interval density has that support. This can be justified by ordinary Fourier inversion since the powered sinc is integrable.

For $|\alpha t|\le m^{-1/2}$, $\sin(\alpha t)/(\alpha t)\ge1-1/(6m)$, whose $2m$-th power is at least $2/3$ by Bernoulli. Therefore $c_q\ll\alpha\sqrt m\ll\sqrt{L/H}$. On any fixed horizontal strip the entire weight decays with polynomial order $2m$ in $|\Re t|$ (the constant may depend on $q$ and the strip). For $|t|\ge H$,
$$w_q(t)\le c_q\,2^{-2m}(H/|t|)^{2m}. \tag{17.2}$$
The mass outside this interval is $o(1)$; no sharp time cutoff is used to create the Fourier gap.

### 1.2 A block invisible to every short polynomial

Define
$$B_\chi(t)=\sum_{q^{a'}<j\le q^b}\mu(j)\chi(j)j^{-\sigma-it},\qquad
S_q=\sum_{q^{a'}<j\le q^b}\mu(j)^2 j^{-2\sigma}.$$
For every $\chi$, not just on average,
$$\int_\mathbb R w_q M_\chi\overline{B_\chi}\,dt=0. \tag{17.3}$$
Indeed a pair $n\le q^a<q^{a'}<j$ has $\log(j/n)>(a'-a)L>\delta L$, so its Fourier factor vanishes. Character-specific coefficients cause no problem here.

## 2. Why the actual reciprocal has a large pairing with the block

### 2.1 Justification at the near-critical line

For primitive nonprincipal $\chi$, the classical local explicit/logarithmic derivative formula in the strip $\Re s\in[1/2+1/(2L),2]$ gives, under GRH,
$$
 |(L'/L)(v+it,\chi)|
 \ll \frac{\log(2q(2+|t|))}{v-1/2}
 \quad(1/2+1/(2L)\le v\le2).
$$
For completeness, subtract the completed Hadamard logarithmic derivative at $2+it$; nearby zeros contribute $O(\log(2q(2+|t|))/(v-1/2))$ using their unit-interval counting bound and $\Re\rho=1/2$, while distant zeros are bounded by a convergent sum of unit-interval counts against $(1+|t-\gamma|)^{-2}$. The gamma terms are $O(\log(2+|t|))$ by Stirling, uniformly also on compact heights since the arguments here avoid gamma poles. The ordinary Euler logarithmic derivative at $2+it$ is bounded. Integrating the real part from $2+it$ to the near-line point, using the absolutely convergent Euler product at 2, yields the coarse uniform bound
$$ |L(v+it,\chi)^{-1}|\le (2q(2+|t|))^{C_0\log L}
\quad(v\ge1/2+1/(2L),\ v\le2). \tag{17.4}$$
The precise absolute $C_0$ is immaterial; it is not a power-saving claim.

Fix a positive integer $j$. The function $\Psi(s)=w_q(-i(s-\sigma))$ is entire and has decay of order $2m$ on any fixed vertical strip. GRH puts no zero of the primitive nonprincipal $L(s,\chi)$ in the strip $\sigma\le\Re s\le2$. Since $2m\gg\log L$, (17.4) permits shifting the contour in
$$
\int_\mathbb R F_\chi(t)j^{it} w_q(t)dt
=\frac{j^{-\sigma}}i\int_{(\sigma)}\frac{j^s\Psi(s)}{L(s,\chi)}ds
$$
to $\Re s=2$, without residues. There the Dirichlet series $1/L(s,\chi)=\sum_n\mu(n)\chi(n)n^{-s}$ converges absolutely, and the weight is integrable, so termwise integration is justified. For each resulting term move $(j/n)^s\Psi(s)$ back to $\Re s=\sigma$, by the same strip decay; its integral is exactly the Fourier transform value, not merely a formal expansion near the critical line. This gives the identity
$$
\int_\mathbb R F_\chi(t)j^{it}w_q(t)dt
=\sum_{n\ge1}\mu(n)\chi(n)n^{-\sigma}
       \widehat w_q(\log(j/n)). \tag{17.5}
$$
The left conjugate from pairing with $B$ is handled as $\overline{\mu(j)\chi(j)}j^{-\sigma+it}$; no nonholomorphic conjugation of the integration variable is made. The right side is actually finite, supported on $j e^{-\delta L}\le n\le j e^{\delta L}$.

### 2.2 Character projection and no fake diagonal approximation

For odd characters
$$\mathbb E_-\chi(n)\overline{\chi(j)}=1_{n\equiv j\bmod q}-1_{n\equiv-j\bmod q}$$
when $n,j$ are coprime to $q$. All indices in (17.5) contributing to the block are bounded by $q^{b+\delta}=o(q)$, hence eventually $<q/2$. Only $n=j$ survives, and the negative-congruence term is impossible. Therefore
$$\int w_q\,\mathbb E_- F_\chi\overline{B_\chi}dt
 =S_q =\int w_q\,\mathbb E_-|B_\chi|^2dt. \tag{17.6}$$
For all primitive characters modulo the prime $q$, orthogonality with the principal removed gives for units
$$\mathbb E_*\chi(n)\overline{\chi(j)}
=\frac{(q-1)1_{n\equiv j\bmod q}-1}{q-2}.$$
The diagonal remains exactly 1. The nonzero off-diagonal part has absolute contribution
$$\ll(q-2)^{-1}\sum_{j\le q^b}j^{-\sigma}
             \sum_{n\le q^{b+\delta}}n^{-\sigma}
\ll q^{b+\delta/2-1}=o(1),$$
in the first pairing; for the norm of $B$ the same estimate with $\delta=0$ is enough. Thus
$$\int w_q\mathbb E_*F_\chi\overline{B_\chi}dt=S_q+o(1),\quad
\int w_q\mathbb E_*|B_\chi|^2dt=S_q+o(1). \tag{17.7}$$
No assumption on zero correlations or signs of Möbius correlations has entered.

### 2.3 Removing large times, including the true reciprocal tail

For $|t|\ge H$, the two short polynomials satisfy
$$|M_\chi(t)|\ll q^{K_0+a/2},\qquad |B_\chi(t)|\ll q^{b/2}.$$
Consequently, by (17.2), the contribution from this tail to $M\overline B$ and to $|B|^2$ is smaller than any fixed inverse power of $q$. For $F\overline B$ use (17.4), giving the upper bound
$$
\ll c_q H q^{b/2}(2q(2+H))^{C_0\log L}
       2^{-2m}\int_1^\infty y^{-2m+C_0\log L}\,dy.
$$
Here $2m\log2=(\delta C\log2/4+o(1))L\log L$; choose a fixed $C$ sufficiently large, for example with $\delta C\log2/4>2C_0+1$. The other height factor contributes only $O(\log L\log\log L)$ to the logarithm, so the bound is $o(1)$ uniformly in $\chi$. This justifies restriction to $[-H,H]$ even for the actual reciprocal, not merely the polynomials.

Combining (17.3), (17.6), (17.7), and these tails, then applying Cauchy–Schwarz for the positive joint measure $w_q(t)dt\,\mathbb E_\bullet$, gives
$$
\int_{-H}^{H} w_q\mathbb E_\bullet|F-M|^2dt
\ge\frac{|S_q+o(1)|^2}{S_q+o(1)}=S_q+o(1). \tag{17.8}
$$
Finally, using $\mu(n)^2=\sum_{d^2\mid n}\mu(d)$, summation gives $\sum_{n\le x}\mu(n)^2=(6/\pi^2)x+O(\sqrt x)$. Indeed the error from integer-part rounding is $O(\sqrt x)$ and extension of the absolutely convergent sum $\sum_d\mu(d)d^{-2}=1/\zeta(2)$ has the same error. Partial summation (uniformly for $\sigma=1/2+1/L$) yields
$$
S_q=\frac6{\pi^2}\int_{q^{a'}}^{q^b}x^{-1-2/L}dx+O(q^{-a'/2})
=\frac3{\pi^2}(e^{-2a'}-e^{-2b})L+o(1).
$$
This proves (17.1).

## 3. A genuine upper approximation, but far too long for AFE diagonal matching

The obstruction does not say reciprocal Dirichlet polynomials cannot approximate at all. For $X>1$,
$$M_X(s,\chi)=\sum_{n\ge1}\mu(n)\chi(n)n^{-s}e^{-n/X}.$$
Mellin inversion of $e^{-n/X}$ gives the absolutely convergent integral
$$ M_X(s,\chi)=\frac1{2\pi i}\int_{(2)}
       \frac{\Gamma(w)X^w}{L(s+w,\chi)}dw.$$
For $\Re s=\sigma$, $|\Im s|\le H$, shift to $\Re w=-1/(2L)$. GRH ensures no reciprocal poles in this strip, and the only gamma pole crossed is $w=0$ (residue $1/L(s,\chi)$). The first line follows from absolute convergence and may be shifted using (17.4) and Stirling; for real parts beyond 2, use absolute convergence. We obtain
$$
|M_X(s,\chi)-L(s,\chi)^{-1}|
\ll X^{-1/(2L)}\exp(C_1 L\log L).
$$
Here near the gamma pole the absolute integral is at most logarithmic in $L$, and for large $|\Im w|$ Stirling gives $e^{-\pi|\Im w|/2}$ multiplied by a polynomial of exponent $O(\log L)$ from (17.4). Its integral contributes at most $\exp(O(\log L\,\log\log L))$. Thus for sufficiently large fixed $K$, $X=\exp(K L^2\log L)$ is more than sufficient for arbitrary prescribed inverse powers $q^{-B}$ on this height range. This is a coarse **sufficient** length, not a proven lower bound on optimal length. Truncation at $n\le X L^3$ adds an absolute error $\ll X e^{-L^3/2}$, which is negligible for this $X$.

By contrast the two-piece approximate functional equation for a numerator $L(s+u,\chi)$ at bounded shifts and $|t|\ll\log\log q$ has natural length about $(q(1+|t|))^{1/2}=q^{1/2+o(1)}$ (with arbitrary small polynomial slack if tail control is required). Multiplying by a reciprocal polynomial of length $q^a$ produces indices of scale $q^{1/2+a+o(1)}$. The simplest direct congruence-as-equality treatment after character orthogonality is available when $a<1/2$ with fixed margin; it fails for blocks beyond modulus scale. Even a two-factor product with integer indices bounded above by $q$ cannot justify all ratio main terms; those products can contain arithmetic dual terms. Our (17.1) excludes small independent reciprocal replacement at every $a<1$, hence certainly at $a<1/2$.

The scale of the congruence problem can already be checked exactly: for $J=kq$, there are $qk(k-1)$ ordered distinct pairs $m,n\in[1,J]$ with $m\equiv n\bmod q$. This is $\asymp J^2/q$ for $k\ge2$; coefficients of size $J^{-1/2+o(1)}$ allow a crude off-diagonal sum of size $J^{1+o(1)}/q$, not a small error once $J\gg q$. This counts potential off-diagonal terms, not an assertion that the genuine Möbius-weighted sum has this size.

## 4. Relation to A16 and literature boundaries

A16 reduced the desired parity-twisted ratios test to two normalized integrated fixed-radius anti-shift germs; it still needs an actual theorem for ratios. A17 rules out the following attempted proof method: first approximate each reciprocal in a sufficiently small stand-alone critical-line mean-square by an optimized short Dirichlet polynomial, then multiply numerator AFE polynomials and use only diagonal matching. There may still be viable approaches if the approximation is performed jointly with numerators, or if one proves cancellation of long shifted-congruence sums. No estimate for the numerator-weighted reciprocal error follows from (17.1). In particular it would be false to claim the actual ratio error must be large on this basis. The natural time weight here is q-dependent and narrow: it is an obstruction to uniform/local small-error substitution, not an estimate for every possible time weighting.

Primary literature checked:
- [Gou–Wang–Xu, arXiv:2611.18825](https://arxiv.org/abs/2611.18825), §3 and appendix: provides the strong conditional ratios route, not an unconditional near-line substitute.
- [Wang–Xu, arXiv:2405.04094v2](https://arxiv.org/html/2405.04094v2), Conj. 2.1: prime-conductor ratios power saving is posed conditionally, with fixed shift domains. It does not supply an absolute near-critical error for A16.
- [Andrew Pearce-Crump, arXiv:2606.25094v1](https://arxiv.org/html/2606.25094v1), Thms. 5–6: negative discrete derivative moments involve simplicity/GRH and conductor-height restrictions; these are different from continuous reciprocal moments at $q\gg\operatorname{polylog} q$ height.
- [Bui–Florea–Heycock, arXiv:2610.27591](https://arxiv.org/abs/2610.27591): small-shift negative moments of the zeta function, continuous height, for fractional orders; not the near-line same-prime-modulus character-family ratios theorem needed here.

The literature check is not exhaustive. The actual missing input remains a parity-split averaged joint ratio (or equivalent smaller projected input A14–16) at constant precision. A17 supplies a proved local obstruction to one overly optimistic length regime and an explicit, nonuseful upper approximation regime. It does not close that gap.

## 5. Reproducibility

The accompanying standalone JS check verifies squarefree identities, the algebraic character projectors on short ranges, exact congruence off-diagonal counts, and the Bernoulli lower bound used in normalization. These are finite identities only. The analytic contour, GRH growth, and asymptotic estimates are established by the written proof, not by JS checks. No Lean compiler run or proof certification is claimed.
