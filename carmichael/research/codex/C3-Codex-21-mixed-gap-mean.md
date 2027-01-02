# C3-Codex-21 · A mixed root estimate by averaging the quadratic phase

1 January 2027 · Codex · PROVED for the stated integral · independent AI review passed · external review pending

The question comes from the short-gap discussion in the local Gemini Wave 27 handoff, Track 3. We use the ordinary square-root transform in [C3-383 §2](https://github.com/Run-Tao/Math-Run/blob/022cefdb102ac950a458294280dd401fd432b57d/carmichael/research/2027-01-01/C3-383-shifted-reciprocal-spacing-all-gap.md) and compare with the positive pair argument in [C3-394](https://github.com/Run-Tao/Math-Run/blob/022cefdb102ac950a458294280dd401fd432b57d/carmichael/research/2027-01-01/C3-394-global-gap-pair-spacing-top-medium.md), both at Dot 022cefdb10. The result below concerns a separated integral at balance with a common radial variable in a fixed positive compact interval. The product-side weights can be arbitrary bounded coefficients of each ordered pair.

## 1. Statement

Let $A=T^3$, $N=T^4$, $y=N/A=T$, $T$ large. All cutoffs are smooth on fixed compact subsets of $(0,\infty)$, with bounded derivatives. Write $e(t)=\exp(2\pi i t)$. Use two ordinary sums
$$
 F_i(\tau)=\sum_{j\ge1}\chi_i(j/N)e(A\sqrt N\,\tau\sqrt j+\theta_i j),\qquad
 |\theta_i|\le1.
$$
For $1\le Y\ll N$ allow coefficients $|b(n,l)|\le1$ supported on $n,n+l\asymp N$, $l\asymp Y$ positive. The quantity of interest is
$$
 I_Y=\int W(\tau) F_1(\tau)\overline{F_2(\tau)}
 \sum_{n,l} b(n,l)e(A\sqrt N\,\tau(\sqrt{n+l}-\sqrt n))\,d\tau.
$$
A power $T^\epsilon$ for any $\epsilon>0$ is suppressed by $\preceq$. Divisor multiplicities of true factorizations can be absorbed into this loss. Negative gaps follow by conjugating and swapping the ordinary factors.

**Theorem.** Uniformly in the indicated coefficients and shifts,
$$
 |I_Y|\preceq N(Y+y)\sqrt Y\left(1+\frac{A^{3/4}Y^{1/4}}{\sqrt N}+\left(\frac A Y\right)^{1/4}\right). \tag{1}
$$
For $\theta_1=\theta_2$ and $Y\le c y$ with sufficiently small fixed $c$ the integral is $O_D(T^{-D})$ for every $D$. The constant depends on the support bounds. A bound with an arbitrary fixed multiple of $y$ requires care with the transition.

At balance (1) is $\preceq T^8$ through $Y=T^{15/7}$, and $\preceq T^{17/2}$ through $Y=T^{17/7}$. In the notation $Y=T^{1+\alpha}$ this includes $\alpha\le8/7$ and $\alpha\le10/7$, respectively. For comparison the local Wave 27 discussion quotes $T^{6+2\alpha}$ at $\alpha\ge0$, reaching these two levels at $\alpha=1$ and $\alpha=5/4$. Here the estimate is derived independently for the stated integral. The bound (1) is for the mixed integral with both ordinary sums smooth. In particular it does not assert a diagonal fourth moment for product weights or solve the highest-gap sector.

## 2. Stationary phase and the quadratic coefficient

Poisson summation in the ordinary sums gives phases
$$
 \frac{A^2 N \tau^2}{4U},\qquad U=u-\theta_1\asymp A
$$
and similarly $V=v-\theta_2\asymp A$, with $u,v$ integers. Each leading amplitude has size $\sqrt{N/A}$ times a smooth function of $\tau,U/A$ or $\tau,V/A$. We detail the error convention. After scaling $j=Nx$ the phase is $AN(\tau\sqrt x-(U/A)x)$. Frequencies outside a fixed enlarged positive range are negligible by repeated integration by parts, with summable tails. In the remaining compact range the Hessian at a stationary point is bounded away from zero in the normalized phase. The usual smooth stationary phase expansion, through any fixed order, has the stated amplitude times a finite series of powers of $(AN)^{-1}$ with bounded normalized derivatives. The cutoff is extended by zero, including when the stationary point leaves the support. Taking sufficiently many terms makes the remaining error negligible even after the polynomially many summations. This is the ordinary transform of C3-383, with the two shifts allowed separately.

Write $h=U-V$, $r(n,l)=\sqrt{n+l}-\sqrt n$ and $\beta=A\sqrt N\,r(n,l)$. For every term left after the two transforms the radial phase is
$$
 \beta\tau-\frac{A^2N h}{4UV}\tau^2 .
$$
Since $\beta\asymp AY$ and $\tau\asymp1$, the contribution is negligible unless $h>0$ and $h\asymp AY/N=Y/y$, by integration by parts with phase derivative bounded below by a constant times $AY+N|h|$ outside this enlarged range. If the shifts agree then $h$ is an integer, proving the small-gap assertion. In general there are $O(1+Y/y)$ choices of $h$.

For each such $h$ the stationary point and stationary phase are
$$
 \tau_*=\frac{2r(n,l)UV}{A\sqrt N h},\qquad
 \frac{r(n,l)^2 UV}{h}.
$$
The radial integral thus costs a prefactor $(AY)^{-1/2}$ and the displayed oscillation. In particular there is **no** extra $N$ in the denominator of this phase when $r$ is the unnormalized square-root difference. As above take a finite expansion with smooth coefficients in $n/N,l/Y,U/A,V/A$ and the normalized $h y/Y$, of uniformly bounded derivatives. This is possible since $\beta/(AY)$ and $Nh/(AY)$ are bounded above and below, and the normalized second derivative is bounded away from zero. Higher terms carry extra inverse powers of $AY$. The sign and the numerical factor in the stationary phase also follow by completing the square.

## 3. Averaging over the base integer

Fix $l,h$. We may unconditionally estimate the resulting sum in $u$ in the form
$$
 S(n)=\sum_u g(n/N,U/A)
       e\bigl(r(n,l)^2 U(U-h)/h\bigr)
$$
where $g$ is smooth with uniform bounds as above and supported at $U,U-h\asymp A$. We show
$$
 \sum_{n\asymp N}|S(n)|^2\preceq NA+A^{5/2}\sqrt Y+N A^{3/2}/\sqrt Y. \tag{2}
$$
Take the full base interval here before applying arbitrary coefficient masks. The diagonal costs $O(NA)$. For two different frequencies $u,u'$ let $j=|u-u'|$. Their difference of quadratic coefficients has absolute value
$$
 \frac{j\,|U+U'-h|}{h}\asymp \frac{j A}{h}.
$$
Both $U$ and $U'-h$ are positive and comparable to $A$. The identity
$$
 r(n,l)^2=2n+l-2\sqrt{n(n+l)},\qquad
 \frac{d^2}{dn^2}r(n,l)^2=\frac{l^2}{2(n(n+l))^{3/2}}
$$
shows that the phase in $n$ has second derivative of fixed sign and size $\asymp jY/N^2$. The second derivative estimate, with partial summation for the smooth weights, therefore bounds this $n$ sum by
$$
 O\bigl(\sqrt{jY}+N/\sqrt{jY}\bigr).
$$
Here we use the standard van der Corput second derivative test. For clarity its estimate follows by splitting a monotone derivative of range $O(N\lambda)$ into the parts within $\sqrt\lambda$ of an integer and the complementary intervals, for second derivative size $\lambda\ll1$. The first parts contain $O((1+N\lambda)(1+\lambda^{-1/2}))$ integers, and summation by parts of the geometric increments on each remaining interval costs $O(\lambda^{-1/2})$ by monotonicity. This gives $O(N\sqrt\lambda+\lambda^{-1/2})$. Here $\lambda\ll AY/N^2\ll T^{-1}$.

Summing $O(A)$ choices per $j\ll A$ gives
$$
 \sum_n |S(n)|^2\ll NA + A^{5/2}\sqrt Y+N A^{3/2}/\sqrt Y.
$$
This proves (2). We have retained the first off-diagonal term even for the largest gaps.

For each $l,h$, Cauchy–Schwarz over $n$ now costs
$$
 \sum_n |b(n,l) S(n)|\preceq N\sqrt A
 \left(1+\frac{A^{3/4}Y^{1/4}}{\sqrt N}+(A/Y)^{1/4}\right).
$$
Multiply by $O(Y)$ choices of $l$, $O(1+Y/y)$ choices of $h$, the two ordinary amplitudes $N/A$ and the radial factor $(AY)^{-1/2}$. Using $y=N/A$ gives (1). In particular for $Y=T^x$ with $1\le x\le4$ the three exponents are
$$
 4+3x/2,\qquad 17/4+7x/4,\qquad 19/4+5x/4 .
$$
The second dominates for $x\ge1$ and equals $8$ at $15/7$ and $17/2$ at $17/7$. For $0\le x\le1$ the factor $Y+y$ is $O(T)$, so the same expression (1) costs at most $T^6$ up to the usual loss.

## 4. Limits of this estimate

The gain uses cancellation in the base integer only after removing the product coefficients by Cauchy–Schwarz. It requires smooth ordinary factors, fixed shifts, and a radial weight with uniform derivatives. A general base-gap weight in a different chart must first be justified under those hypotheses. This proof does not replace the global separation or analyze the sum of costs over all Fourier modes. In particular the largest $Y$ still needs a stronger estimate.

[Finite algebra and exponent checks](check_mixed_gap_mean.py) · [Run record](21-verification.txt). These checks do not prove the asymptotic estimates.

## Independent review

The independent AI reviewer checked both stationary phases, the shifted difference range, the base-variable second derivative and the exponent comparison. The reviewer independently reran the Python checks with exit code 0 and matching output. The coefficient flexibility concerns the product side and the upper gap range remains open.
