# A13. 2026 research-input correction and post-GRH re-reduction

**2026-12-29.** This report preserves the earlier abstract theorems, changes their priority using the available verified external GRH input, and proves a concrete localization of a remaining one-sided spectral target. No proof of binary Goldbach is claimed. No new local Lean compilation of GRH or of the analytic results below is claimed.

## 1. What is already available, and what was missed

The archived overnight main report (00-overnight, §0) had **already** noted the November 2026 formal GRH announcement and the December Li–Liu/S and PC paper. The later A7–A12 research nevertheless kept developing finite near-one spectra using weaker classical zero-free assumptions. Their mathematical finite-model claims remain valid as such, but this was a research-priority mistake: one must first exploit the substantially stronger external input.

I independently consulted the following actual records.

* [Andrew V. Sutherland, MIT, November GRH verification page](https://math.mit.edu/~drew/grh/), status 27 November, documents the completed independent sandboxed build, statement match against the challenge, three standard axioms, and acceptance by multiple differently implemented proof checkers of Alpöge's announced Lean proof.
* [Sutherland, MIT, December ERH verification](https://math.mit.edu/~drew/erh/), status 24 December, concerns the independently developed OpenAI family 384 (source commit 0a7d702ba75d). It records successful replay, pristine Mathlib statement comparison, axioms analysis, and a repeat build/check using isolated machines. The exact GRH challenge is displayed: for any positive modulus and primitive complex Dirichlet character, any zero of the standard Mathlib Dirichlet-character L-function outside the specified trivial zeros has real part 1/2. In particular, all zeros in the open critical strip are covered. RH of zeta is also a separate checked statement. The page itself distinguishes statement interpretation from checking; this interpretation suffices for our use.
* [Clay Mathematics Institute, 23 December 2026](https://www.claymath.org/news/millennium-prize-problems-update-2/) acknowledges the RH announcement and its formal verification while emphasizing the continuing work towards human understanding. It is not a statement that every subsequent mathematical consequence has been verified, nor a prize award.
* The earlier September [7/8 uniform zero-free result](https://github.com/openai/math/blob/main/lean/OAI/NumberTheory/DirichletL/Nonvanishing.lean) uses the standard Mathlib L-function. The [October independent build record](https://github.com/tomoto0/quasi-riemann-hypothesis-7-8-verification) reports replay and the usual three axioms. This would already remove finite near-one packets; it has been superseded for our purposes by the verified standard Dirichlet GRH input. No claim to have rebuilt either external formalization is made here.

We use **Dirichlet GRH including RH as an external machine-verified theorem**, with the logical dependency explicitly labelled. The human-readable proofs and the correspondence of all subsequent analytic consequences have not been independently reconstructed in this project. The theorem that is needed is $\beta=1/2$ for genuine primitive Dirichlet nontrivial zeros, not a conjecture about the zeros of an arbitrary function constructed from an arithmetic operator.

In the old zero-density approach, Heath-Brown's 1992 Theorems 1–2 count actual roots in small near-one regions, whereas his Theorem 5's $N(\lambda)$ counts **characters having a root**, not root multiplicity. Neither that N nor a log-free density with an unspecified multiplicative constant may be used as an arbitrarily small upper bound. This older line is no longer needed to exclude a finite near-one block under GRH.

## 2. Elimination of the weak-input low-conductor quotient obstruction

Put $L=\log X$, $d=(1-\beta)L$. Under GRH every genuine nontrivial zero has $d=L/2$; in particular all fixed-$d$ windows are eventually empty. This immediately eliminates the near-one finite-packet saturation scenario of A6–A12, including the actual exceptional real root and the high scaled-height packets that were formerly not excluded. This does not invalidate the abstract inverse theorems on positive packets or the synthetic counterexamples, but those are no longer a bottleneck for genuine Dirichlet zeros.

For completeness here is a stronger low-conductor statement including all physical heights and all characters. Let $W\in C_c^\infty((0,\infty))$ be fixed, nonnegative, not identically zero, and $Y=X^t$ for $1/2\le t\le1$. Primitive Dirichlet local zero counting (with multiplicity) gives
\[
 \#\{\rho:|\gamma-v|\le1\}\ll\log(2r(|v|+2)).
\]
This follows, for instance, by the completed logarithmic derivative identity at $2+iv$ and the absolutely convergent Euler series there: each such zero contributes a positive real summand bounded below by an absolute constant, the real gamma derivative is $O(\log(2+|v|))$, and the conductor term is $O(\log(2r))$. The principal zeta case has bounded additional polar terms. Smooth compact support gives $|\widetilde W(\beta+i\gamma)|\ll_{W,B}(1+|\gamma|)^{-B}$ uniformly in the critical strip. Thus
\[
 \sum_\rho |Y^{\rho-1}\widetilde W(\rho)|\ll_W Y^{-1/2}\log(2r).
\]
There is no hidden cutoff in $\gamma$. At physical height $\le1$ the same estimate without Mellin weight is $O(Y^{-1/2}\log(2r))$. The standard smooth explicit formula then gives the uniform normalized twisted prime sum
\[
 \frac1Y\sum_n\Lambda(n)\chi(n)W(n/Y)
 ={\bf1}_{\chi=\chi_0}\int W(u)\,du+O_W(Y^{-1/2}\log(2q))       \tag{13.1}
\]
for characters modulo $q$ including imprimitive ones. The contribution of primitive trivial zeros is harmless by the fixed positive lower support endpoint of W. The difference between the induced and inducing character is supported on powers of primes dividing $q$: for each such $p$ only $O_W(1+1/\log p)$ powers can lie in the fixed relative interval, so the total loss is $O_W(\log(2q)/Y)$. No unproved derivative error is invoked.

Normalize the genuine nonnegative smoothed unit-group density $f_t$ to have Haar mean one. Its Fourier coefficients are the ratios of the twisted sums (13.1) to the principal sum. If $q\le2X^{1/4}$, Parseval on the unit group, or any quotient of it, gives
\[
 \|f_t-1\|_2^2\ll_W qX^{-t}\log^2(2q)
 \ll_W X^{-1/4}\log^2X=o(1),                                \tag{13.2}
\]
uniformly on $t\in[1/2,1]$. The norm uses normalized counting measure. For any measure-preserving reflection $J$ on this group, $J1=1$, and hence
\[
 |\langle f_t,J f_t\rangle-1|\le\|f_t-1\|_2^2=o(1).
\]
The same argument by Cauchy--Schwarz applies to two such smoothed densities at two scales when the reflection is defined on their common finite group. This resolves the smooth quotient-separation obstruction itself for these moduli. It does not convert a residue-class overlap into an exact integer equality $n+m=N$: many integers share each class, and smoothing in a fixed physical ratio is not an additive unit-length window.

This is exactly why the remaining modulus-$N$ projection below is different: if $q=N$ and $Y\asymp N$, the crude individual GRH bound summed by Parseval gives $O(\log^2N)$, not $o(1)$. The low-modulus argument stops at the conductor/physical-scale boundary. Historically, the weaker uniform half-plane $\beta\le7/8$ would make (13.2) critical already at $q\asymp X^{1/4},t=1$, not small.

## 3. First shell and the original Gamma phase

### 3.1 Exact impact on the archived first shell

Round 01's existing conditional estimate is for a **complete first-rational shell only**, $Q=X^{1/4}$, $3Q/2<q\le2Q$, and half-width $Y/X$ with its stated smooth tests:
\[
 |H_Y(N)|\ll_\varepsilon X^\varepsilon
 \left(X/Q+Q\sqrt{XY}+Q^2Y^2\right).
\]
See [Round 01 report](../../01-shell-and-Euler/Goldbach-Parallel-Research-Round1-zh.md); this report uses that archived implication, not an independent re-proof of its analytic estimates. With $Y=X^{1/6-\delta}$, $0<\delta<1/6$, the powers are
\[
 3/4,\quad 5/6-\delta/2,\quad 5/6-2\delta .
\]
Thus its $o(X^{5/6})$ clearance now uses the verified external GRH input. This covers a thick first shell, not the entire minor arcs. For fixed polylogarithmic $Y$ the same bound has exponent $3/4+\varepsilon$ (absorbing logs).

Round 02's broader zero-free input had bound $X^{\max(7/9,17/21,\theta_0)+\varepsilon}Y$; substituting $\theta_0=1/2$ gives $17/21+\varepsilon$ for logarithmic $Y$. See [Round 02 report](../../02-signed-cross-and-bad-spectrum/Goldbach-Signed-Cross-Bad-Spectrum-zh.md). This is smaller than $5/6$, but weaker than the Round 01 GRH bound on its overlapping domain. The Round 02 dangerous spectrum $\Re\rho>17/21$ is empty under GRH, so the high-common-conductor near-one analysis of Rounds 02–05 loses its intended actual obstruction. The remainder from other rational shells, more distant shifts, the full original mask, and unsmoothed exact-target errors is untouched by either estimate. The unconditional Fresnel curvature counterexamples and inverse-chirp repair from 00 are independent of GRH and remain relevant geometry.

### 3.2 All nontrivial zeros on the line, complete Beta kernel

For the user's continuous additive-convolution phase, take $\rho_j=1/2+i\gamma_j$. Set $u=\gamma_1+\gamma_2$. The complete Beta/Gamma contribution is $N^{iu}B(\rho_1,\rho_2)$; the factor $N^{\beta_1+\beta_2-1}$ has become exactly one, not a positive power of $N$. Reflection and recurrence of Gamma give the exact identity
\[
 |B(1/2+i\gamma_1,1/2+i\gamma_2)|^2
 =
 \pi\,\frac{\sinh(\pi u)}
 {u\cosh(\pi\gamma_1)\cosh(\pi\gamma_2)},                     \tag{13.3}
\]
with the continuous value at $u=0$. It follows, with absolute two-sided implicit constants, that
\[
 |B|\asymp (1+|u|)^{-1/2}
 \exp\left(-\frac\pi2(|\gamma_1|+|\gamma_2|-|u|)\right).
\]
For same positive (or same negative) signs the exponential is one. For opposite signs it is $\exp(-\pi\min(|\gamma_1|,|\gamma_2|))$. In the balanced positive quadrant Stirling's expansion of the argument still gives precisely the user's leading phase
\[
 (\gamma_1+\gamma_2)\log N+
 \gamma_1\log\frac{\gamma_1}{\gamma_1+\gamma_2}
 +\gamma_2\log\frac{\gamma_2}{\gamma_1+\gamma_2}-\frac\pi4
\]
with error $O(1/\gamma_1+1/\gamma_2)$ modulo $2\pi$. The Hessian in $(\gamma_1,\gamma_2)$ is unchanged and has one positive transverse direction and one zero homogeneous scaling direction.

Using the local root count above and summing unit bins, the complete same-sign absolute total for two primitive spectra at $|\gamma_1|,|\gamma_2|\le T$ is
\[
 \ll (1+T)^{3/2}\log(2r_1(T+2))\log(2r_2(T+2)).
\]
Indeed the sum of $(1+j+k)^{-1/2}$ over $0\le j,k\le T+O(1)$ is $O((1+T)^{3/2})$. For zeta paired with itself this order is sharp on positive comparable dyadic heights $[T,2T]$ by Riemann--von Mangoldt, since there are $\asymp T\log T$ roots and each Beta magnitude is $\asymp T^{-1/2}$. The analogous complete opposite-sign total is
\[
 \ll (1+T)^{1/2}\log(2r_1(T+2))\log(2r_2(T+2)).
\]
For this last bound, split into which absolute ordinate is smaller, sum its exponentially decaying weights by bins, then sum $(1+|j-k|)^{-1/2}$ over the larger ordinate. Integer-bin endpoints cost only absolute constants. Thus at a putative pointwise height $T=N$ times a fixed log power, the opposite-sign *complete* absolute sum is below the desired $N^{5/6}$, while same-sign absolute magnitude has scale $N^{3/2}$ up to logs. Absolute control of the latter up to $T=N^{5/9-\delta}$ would clear the exponent (since $(3/2)(5/9)=5/6$), but no such smaller cutoff has been justified for the unwindowed exact-target formula.

These bounds concern the complete Beta kernel. A truncated or inverse-chirped small-arc kernel can have different boundary terms, so its opposite-sign tail is not declared negligible from (13.3) alone. GRH does not make the infinite raw same-sign double sum absolutely convergent and does not justify exchanging it with integration. The earlier nonpositive-definiteness and curvature warnings are not fixed simply by moving all $\beta$ to $1/2$.

## 4. Li–Liu version audit; what S and PC actually say

Use [the authors' Shandong University announcement of 13 November](https://mrc.sdu.edu.cn/english/info/1018/1514.htm) for the early S/stronger spectral formulation, and [Jiamin Li and Jianya Liu, 10 December Hexagon version](https://hexagonmath.org/2612.01076v1), [PDF](https://hexagonmath.org/pdf/2612.01076v1), for the current S/PC results. **This is hexagon:2612.01076v1, not arXiv:2612.01076** (the latter is a different paper, in AI). The 59-page Hexagon record is contributed by the two authors. Do not mix its theorem numbers or hypotheses with the 63-page November text.

For a fixed nonzero smooth $0\le\phi\le1$, symmetric around $1/2$, with support in $[1/3,2/3]$, put
\[
 c_\phi=\int_0^1\phi^2,\qquad
 l_\phi=\int_0^1\phi(u)^2\log u\,du,\qquad
 \mathcal G(N)=N^{-1}\!\!\sum_{\substack{n+m=N\\(nm,N)=1}}
 \Lambda(n)\Lambda(m)\phi(n/N)\phi(m/N).
\]
Thus this is a normalized **central weighted** count, not the unweighted $R(N)=\sum_{n+m=N}\Lambda(n)\Lambda(m)$. The singular series is $\mathfrak S(N)=2C_2\prod_{p\mid N,p>2}(p-1)/(p-2)$, uniformly bounded below by $2C_2>0$ and $O(\log\log N)$.

The current paper's Theorems 6.1–6.2 and 7.1 express
\[
 r(N)=c_\phi\mathfrak S(N)-\mathcal G(N)=\langle T_N v_N,v_N\rangle ,
 \qquad \|v_N\|^2=O_\phi(1).
\]
Its operator $T_N$ is compact selfadjoint Hilbert--Schmidt under Dirichlet GRH, but its spectrum is not the zero set of a Dirichlet L-function. Define
\[
 \delta_N^2=\mathfrak S(N)(\log N)^3/N,\qquad
 \mathfrak X_N(q)=\det(I-4\delta_N^{-2}q(1-q)T_N^2)
\]
on a complex slice; the associated quaternionic slice extension encodes the same eigenvalue magnitudes. The absence of zeros in $\Re q>1-\eta$ is equivalent to the bound
$\|T_N\|\le\delta_N/(2\sqrt{\eta(1-\eta)})$ for $0<\eta<1/2$. This follows directly from the individual quadratic spectral factors. Hypothesis S uses a prescribed $h(N)\to\infty$ and $\eta_N=h(N)^2(\log N)^3/(N\mathfrak S(N))\le1/4$; it is exactly extra norm control at scale $O(\mathfrak S(N)/h(N))$, not another instance of standard GRH. GRH alone gives the published $O((\log N)^2)$ norm estimate, not the needed small norm.

The paper's Theorem 1.1 obtains relative error $r(N)=O_\phi(\mathfrak S(N)/h(N))=o_\phi(\mathfrak S(N))$ under S. Theorem 1.2 and §8.4 distinguish this from the additive $r(N)=o_\phi(1)$ equivalent to PC. To deduce PC from the S upper bound here one also needs $\mathfrak S(N)/h(N)\to0$. No converse follows: a bound on one vector is not a bound on the full operator norm.

The 10 December paper's alternate exact projection (1.9)–(1.12), §8.1–8.4, gives, putting $\Phi(u)=\sqrt u\,\phi(u)$ and its Mellin transform $\widetilde\Phi$,
\[
 Z_\chi(N)=\sum_{\rho_{\chi^*}=1/2+i\gamma}
   N^{i\gamma}\widetilde\Phi(i\gamma),\quad
 C_\phi(N)=\frac2{\varphi(N)}\sum_{\substack{\chi\bmod N\\\chi(-1)=-1}}
   |Z_\chi(N)|^2,
\]
\[
 C_\phi(N)=c_\phi\log N+l_\phi-\mathcal G(N)
     +O_\phi(N^{-1/2}(\log N)^3).                            \tag{13.4}
\]
Here $\chi^*$ is the primitive inducing character, including when $\chi$ is imprimitive. In the expanded square, both roots belong to that same primitive function and the relative phase is $(\gamma-\gamma')\log N$, not the two-positive-height Beta phase in §3. The two formulae concern different spectral transforms of additive correlation. The Beta model used in their operator also combines two positive difference families and a negative sum family; identifying just its negative addition Beta term with the user's complete phase would lose essential signed terms. 

The paper's exact finite projection is $\mathcal G=\mathcal D-\mathcal P$, where $\mathcal P=2\sum_{\rm odd}|N^{-1/2}\sum_n\Lambda(n)\chi(n)\phi(n/N)|^2/\varphi(N)$, and $\mathcal D=N^{-1}\sum_{(n,N)=1}\Lambda(n)^2\phi(n/N)^2$. It gives $0\le\mathcal P\le\mathcal D$. This makes a one-sided upper bound on zero energy possible in principle. Merely bounding $C_\phi(N)$ by $O(\log^2N)$ root counts, or even proving $C_\phi(N)\sim c_\phi\log N$, cannot yield the needed *additive constant* gap below the diagonal.

Other primary-source checks: [Gou--Wang--Xu, arXiv:2611.18825](https://arxiv.org/abs/2611.18825), is a further conditional Ratios-conjecture route, not GRH alone; its unconditional function-field analogues are not integer Goldbach. The author's [25 December interview](https://edu.people.com.cn/n1/2026/1225/c1006-40857558.html) still describes additional spectral work required after GRH. Our previous overnight report already references these directions; no claim that projecting onto odd characters, using the Beta model, or translating the exact error into a quadratic form is original here.

## 5. New quantitative localization of a one-sided spectral target

We can substantially restrict (13.4)'s unknown pointwise energy without claiming to bound it. Fix $A>0$, a fixed $c>0$, and put $L=\log N$, $L_2=\log L$. For a sufficiently large constant $K=K(A)$ define
\[
 D=\exp(K L_2^2),\qquad H=L^c,\qquad
 Z_{\chi,H}(N)=\sum_{\substack{\rho_{\chi^*}\\|\gamma|\le H}}
                    N^{i\gamma}\widetilde\Phi(i\gamma).
\]
Define the genuinely truncated energy at high inducing conductor
\[
 \mathcal C_{\rm high,H}(N)=\frac2{\varphi(N)}
 \sum_{\substack{\chi\bmod N,\ \chi(-1)=-1\\ d_\chi>N/D}}
 |Z_{\chi,H}(N)|^2 .
\]
Here $d_\chi$ means **conductor** of $\chi^*$, not scaled zero decay $d$ used earlier. Then, under GRH,
\[
 C_\phi(N)=\mathcal C_{\rm high,H}(N)+O_{\phi,A,c}(L^{-A}).      \tag{13.5}
\]
In particular the contributing conductor is in $N\exp(-K(\log\log N)^2)<d_\chi\le N$ and physical heights are only polylogarithmic. Constants may depend on the fixed smooth weight and the requested log-power precision, not on the particular even $N$.

**Proof (height tail).** The local zero-count bound used in §2 and rapid Mellin decay of $\Phi$ yield uniformly
\[
 |Z_\chi|+|Z_{\chi,H}|\ll_\phi\log(2d_\chi),\qquad
 |Z_\chi-Z_{\chi,H}|\ll_{\phi,B}\log(2d_\chi)(1+H)^{-B}
\]
for any fixed $B>0$. For the complex character use both signs of the actual ordinates; no conjugate symmetry within that one character is needed. Expanding the difference of squared moduli gives $O_{\phi,B}(L^2 H^{-B})$ for each character, including the absolute cross term. There are exactly $\varphi(N)/2$ odd characters for $N>2$, since $-1$ is not the unit identity. The odd average has unit total weight. Choose $cB>A+2$.

**Proof (small-conductor contribution).** A primitive character of conductor $r\mid N$ has exactly one induction to modulus $N$. Equivalently the number of all characters modulo $N$ whose conductor divides $N/k$ is exactly $\varphi(N/k)$, since reduction on the unit groups is surjective. Thus under uniform averaging over **all** characters, a union bound gives
\[
 \frac{\#\{\chi\bmod N:d_\chi\le N/D\}}{\varphi(N)}
 \le \sum_{\substack{k\mid N\\k\ge D}}\frac{\varphi(N/k)}{\varphi(N)}
 \le\frac{N}{\varphi(N)}\sum_{\substack{k\mid N\\k\ge D}}\frac1k.
\]
In the odd average the same upper bound has an extra factor 2; we need no assumption on the parity balance of the low conductors. Rankin's trick with $a=1/L_2$ (eventually $0<a\le1/2$) yields
\[
 \sum_{\substack{k\mid N\\k\ge D}}\frac1k
 \le D^{-a}\prod_{p\mid N}(1-p^{-1+a})^{-1}.
\]
The product is at most a fixed power of $L_2$: for $p\le L$ use $p^a\le e$ and the elementary Mertens upper bound $\sum_{p\le L}p^{-1}=O(1+\log\log L)$, whereas the number of prime divisors $p>L$ is at most $L/\log L$ and each $p^{-1+a}\le e/L$. Also $-\log(1-x)\ll x$ uniformly for $0\le x\le2^{-1/2}$. Therefore $\log$ of the product is $O(1+\log L_2)$, and $N/\varphi(N)\ll L_2$ (also from Mertens and the same splitting). Because $D^{-a}=L^{-K}$, the low-conductor odd probability is $O(L^{-K}L_2^{C})$ for an absolute $C$. Multiply by the uniform $O_\phi(L^2)$ energy per character and take $K>A+3$. This finishes (13.5). ∎

A simpler but weaker power-width version would restrict to $d_\chi>N^{1-\epsilon}$ via $\tau(N)=N^{o(1)}$. The above proves much finer conductor localization without assuming anything about the actual distribution of zeros beyond the standard local counts and GRH.

**Concrete unproved sufficient target.** Fix $\kappa>0$. It suffices to prove for every sufficiently large even $N$
\[
 \boxed{\quad
 \mathcal C_{\rm high,H}(N)\le c_\phi\log N+l_\phi-\kappa .
 \quad}                                                     \tag{13.6}
\]
Indeed (13.4)–(13.5) imply $\mathcal G(N)\ge\kappa-o(1)$. Terms involving proper prime powers contribute $O_\phi(N^{-1/2}\log^2 N)=o(1)$, since there are $O(\sqrt N)$ such powers. Since $\phi\le1$, the genuine unnormalized central ordered prime-pair logarithmic weight is at least $(\kappa-o(1))N$, which yields $\gg_\kappa N/\log^2 N$ actual ordered prime pairs. In particular $R(N)\ge(\kappa-o(1))N$. This avoids the need to establish a global minor-arc pointwise bound, by using the exact finite odd-character identity instead.

(13.6) is a one-sided statement significantly weaker than PC's additive asymptotic and does not require the operator norm in S. It is stronger than mere existence of any prime pair, and remains unproved. Its equivalence to a fixed positive lower scale for $\mathcal G$ up to negligible errors means it is not magical extra independent information. The new content here is the sharp reduction of the spectral coordinates required. It is a fixed-modulus-$N$ average with inducing conductors near $N$ and relative phase $\log N$; neither averaging over many moduli nor a traditional pair-correlation estimate for a different test class automatically supplies its pointwise constant gap. This is the boundary for future spectral work.

## 6. Relation to the independent arithmetic route and actual next target

B6's Huang--Li endpoint-corrected unweighted identity is
\[
 R(N)=\mathfrak S(N)(N-L_\mu(N))+\mathcal E_\alpha(N)
                    +O_A(N/\log^A N).
\]
There the sufficient one-sided target is $\mathcal E_\alpha(N)\ge-(e^\gamma-\eta)N/\log N$ for a fixed $\eta>0$, with $\alpha=\sqrt N/\log^D N$. Here $e^\gamma$ is the exponential of Euler's constant, not a zero ordinate. The archived bound on $L_\mu$ gives $R(N)\gg_\eta N/\log N$ under that target. See [B6 overview](../../06-physical-and-hyperbolic/overview.zh.md). Unlike (13.6), it concerns the full unweighted convolution and a different arithmetic residual, so neither target is inserted as a proven bound for the other. The scalar GRH estimates on individual Dirichlet twists do not bound the reflected product $\Lambda(n)\mu(N-n)$ in moving congruence classes or its signed bilinear remainder.

Thus the re-prioritized tasks are:
* **A:** genuinely pointwise, one-sided low-physical-height but near-full-conductor zero-energy (13.6), or a sufficient upper bound on the selected Hardy quadratic form; alternatively prove the missing global exact-target signed error for the corrected Gamma/Farey kernel, especially its same-sign part. No need to further exclude fixed-$d$ near-one configurations.
* **B:** actual nonperiodic Möbius--prime reflection correlations or the signed $\mathcal E_\alpha$ lower bound, exploiting GRH where it applies instead of mistaking a square-root cancellation of individual arithmetic progressions for a two-body statement.

Either approach must separately turn an asymptotic sufficient result into a finite all-range theorem by giving an **effective** threshold no greater than a verified finite interval, or completing the remaining finite range. An unspecified sufficiently large threshold and a finite verification do not automatically overlap.

**Reproduction:** companion verify.mjs runs exact integer/rational comparisons for the shell exponents and finite conductor-class count identities (5,742 comparisons executed). Its finite tests do not replace the analytic proof of (13.5), the standard smooth explicit formula, or the external verified GRH. We do not claim research priority for the elementary localization mechanisms without further specialist literature review. 
