# Arbitrarily large negative full-window leakage at the raw Farey endpoint
2026-12-29. Independent root derivation from the fixed-progression Fresnel formula in endpoint-major-arc-leakage.md and audit16. Independently confirmed by the unconditional agent; independently audited (19, 20A); all-b and strengthened density extension independently confirmed.

## Theorem
Let \(W_0\ge0\) be fixed real even smooth with \(\operatorname{supp}W_0\subset(-2\pi,2\pi)\) and \(\sum_kW_0(\alpha+2\pi k)=1\). Let \(b\) be fixed even smooth, \(0\le b\le1\), supported in \([-1,1]\), equal to one on \([-1/2,1/2]\). No small-mass restriction on \(b\) is needed; write \(B=\int b\le2\). Define the **full** raw mask \(W_N=W_0(1-P_{Q_N,\eta_N})\), with \(Q_N=\lfloor N^{1/4}\rfloor\), \(\eta_N=N^{-1/2}\). Let \(Z_m^{\rm true}(N)\) be the actual-real-beta same-sign double-zero sum. Then for every fixed \(C>0\) there are infinitely many positive even integers \(N\) with

\[
 \boxed{Z_m^{\rm true}(N)<-C N\mathfrak S(N).}
\]

Equivalently \(\liminf_{N\to\infty,\ 2\mid N}Z_m^{\rm true}(N)/(N\mathfrak S(N))=-\infty\).
The theorem is unconditional and discards no radial subband. It is a countertheorem for the *raw critical spectral statistic*, not to the conjecture, the original smaller \(Q=N^{1/6},\eta=N^{-5/12}\) setup, or inverse-curvature corrected windows.

## 1. Periodic Fresnel leakage has a strictly negative even coefficient

Write \(K(\theta)=\int_\mathbb R\check b(u)e^{i\theta u^2/2}du\).
Then \(K(0)=1\), \(K(-\theta)=\overline{K(\theta)}\), and \(|K(\theta)|\le\|b\|_1/\sqrt{2\pi|\theta|}\) for \(\theta\ne0\) by the Fresnel identity. Define

\[
 L(\alpha)=\sum_{k\in\mathbb Z}W_0(\alpha+2\pi k)[1-K(\alpha+2\pi k)].
\]

This is \(C^\infty\), \(2\pi\)-periodic (local finite sum, Schwartz integrable derivatives of the Fresnel integral). \(L(-\alpha)=\overline{L(\alpha)}\), and \(L(0)=0\) because only the 0-representative contributes and \(K(0)=1\). Write \(L(\alpha)=\sum_{j\in\mathbb Z}\ell_j e^{ij\alpha}\), real absolutely summable coefficients.

Let \(L_e(\alpha)=(L(\alpha)+L(\alpha+\pi))/2\). At \(\pi\), cardinality and evenness force \(W_0(\pi)=W_0(-\pi)=1/2\). The exact Fresnel identity for real \(\theta\ne0\) is
\[
 K(\theta)=\frac{e^{i\operatorname{sgn}(\theta)\pi/4}}{\sqrt{2\pi|\theta|}}\int b(z)e^{-iz^2/(2\theta)}dz.
\]
For \(\theta=\pi\) and \(|z|\le1\), the cosine of \(\pi/4-z^2/(2\pi)\) is at least \(1/\sqrt2\). Hence \(\operatorname{Re}K(\pi)\ge B/(2\pi)\). Cardinal nonnegative weights and the absolute bound on \(K\) give
\[
 L_e(0)=\frac{1-\operatorname{Re}K(\pi)}2\le \frac12-\frac{B}{4\pi},\qquad
 L_e(\pi/2)=\operatorname{Re} L(\pi/2)\ge1-\frac{B}{\pi}.
\]
All real aliases in the latter bound have magnitude at least \(\pi/2\). Since \(B\le2\), their gap is at least \(1/2-3/(2\pi)>0\). This removes the earlier unnecessary small-mass condition and proves the negativity for every admissible nonnegative plateau. 
And
\[
 L_e(\pi/2)-L_e(0)=-2\sum_{j\equiv2\, (4)}\ell_j.
\]
So some nonzero even \(j_0\equiv2\bmod4\) has \(\ell_{j_0}<0\).

## 2. Amplifying this coefficient by fixed congruences

For even squarefree \(D\), write
\[
 S_D(t)=\sum_{q\mid D}\frac{\mu(q)^2}{\varphi(q)^2}c_q(t)
       =\prod_{p\mid D}(1+c_p(t)/(p-1)^2),
\]
where \(c_q\) is the Ramanujan sum. Its nonnegative factors are \(p/(p-1)\) if \(p\mid t\), and \(p(p-2)/(p-1)^2\) otherwise; the latter is zero at 2. In particular \(S_D(t)\le S_D(0)\).

The full-window fixed-progression AP Fresnel theorem, for fixed \(D,r\) and nonnegative \(h\in C_c^\infty((1,2))\), \(h\not\equiv0\), gives
\[
 X^{-2}\sum_{N\equiv r(D)} h(N/X) Z_m^{\rm true}(N)
 \ \to\ \frac{I_h}{D}A_D(r),\qquad I_h=\int_0^\infty t h(t)\,dt>0,
\]
where
\[
 A_D(r)=\sum_{q\mid D}\frac{\mu(q)^2}{\varphi(q)^2}
      \sum_{(a,q)=1}L(2\pi a/q)e^{2\pi iar/q}
      =\sum_j\ell_j S_D(r+j).
\]
The equality follows by absolute Fourier convergence; for q=1 the single residue 0 gives \(L(0)=0\). The full-window physical transfer with the zero carrier is covered in audit16.

Let \(D_Y=2\prod_{3\le p\le Y}p\), \(r_Y\equiv-j_0\pmod{D_Y}\). For fixed \(j\ne j_0\), the ratio \(S_{D_Y}(j-j_0)/S_{D_Y}(0)\to0\): it is zero for odd difference, and for nonzero even difference all but finitely many odd primes contribute factors \((p-2)/(p-1)\) whose product tends to zero. It is always bounded by 1, while for \(j=j_0\) it equals 1. Dominated convergence gives
\[
 A_{D_Y}(r_Y)/S_{D_Y}(0)\longrightarrow\ell_{j_0}<0.
\]
Here \(S_{D_Y}(0)\to\infty\), whereas \(S_{D_Y}(r_Y)=S_{D_Y}(j_0)\) is positive and bounded above by a fixed constant (only finitely many p divide this nonzero even integer). Consequently
\[
 A_{D_Y}(r_Y)/S_{D_Y}(r_Y)\to-\infty.
 \tag{A}
\]
We choose one sufficiently large but **fixed** \(D,r\) for each desired constant C before letting X tend to infinity; no growing-modulus AP theorem is needed.

## 3. The genuine singular-series main term on the same progression
For fixed even squarefree \(D\), even \(r\),
\[
 X^{-2}\sum_{N\equiv r(D)} h(N/X)N\mathfrak S(N)
 \longrightarrow (I_h/D) S_D(r).                         \tag{B}
\]
Use the Ramanujan expansion \(\mathfrak S(N)=\sum_{q\ge1}\mu(q)^2c_q(N)/\varphi(q)^2\). For squarefree q, \(|c_q(N)|\le(q,N)\), and
\[
 X^{-1}\sum_{1\le N\le2X}(q,N)
 =X^{-1}\sum_{e\mid q}\varphi(e)\lfloor2X/e\rfloor
 \le 2\tau(q).
\]
Thus the absolute weighted AP averages have a summable dominating series \(\sum \mu(q)^2\tau(q)/\varphi(q)^2=\prod_p(1+2/(p-1)^2)<\infty\). The weight h(N/X)N/X is bounded, and restriction to a progression reduces absolute sums. For each fixed squarefree q, the average of \(c_q(N)\) on that progression is \(c_q(r)\) if \(q\mid D\), and zero otherwise by the mean-zero Ramanujan factor at any prime dividing q but not D. A weighted lattice Riemann sum gives \(I_h/D\). Dominated convergence proves (B).

Choose fixed \(D,r\) by (A) with \(A_D(r)<-C S_D(r)\). Adding C times (B) to the spectral progression formula gives
\[
 \lim_{X\to\infty} X^{-2}\sum_{N\equiv r(D)}h(N/X)
          [Z_m^{\rm true}(N)+C N\mathfrak S(N)]<0.
\]
Since \(h\ge0\), sufficiently large dyadic intervals contain an even N with a strictly negative bracket. This proves the theorem.

## Consequence and limit
It is not merely the unsigned mean-square estimate which fails at this exact critical scale: full-window negative tails can have arbitrarily large fixed multiple of the singular-series main term. The arithmetic amplification comes from a negative even Fourier coefficient of the Fresnel leakage profile. The geometric/raw-symbol comparison breaks at this endpoint, and one cannot apply the original Goldbach lower-tail reduction after changing the scale. A Gevrey logarithmic setback re-establishes the band mean-square estimate (separate proved theorem). Neither is a proof or refutation of Goldbach. The result is a candidate for the technical manuscript; do not assert publication priority.

## Postscript: quantitative divergence in every large dyadic interval (independently audited)

The fixed-modulus proof can be made quantitative by a slowly increasing primorial. This uses only ordinary Siegel--Walfisz, not prime distribution at power moduli. We prove that under the same hypotheses there is \(c_*>0\) such that for every sufficiently large \(X\) one can find an even \(N\in[X,2X]\) with

\[
 Z_m^{\rm true}(N)\le -c_*N\mathfrak S(N)\log\log\log X .
\]

### 4. Uniform logarithmic-modulus AP leakage

Fix any \(A_0>0\). The preceding full AP leakage theorem holds uniformly for moduli \(2\le d\le(\log X)^{A_0}\) and residue \(r\bmod d\), in the form

\[
 X^{-2}\sum_{N\equiv r(d)}h(N/X)Z_m^{\rm true}(N)
   =\frac{I_h}{d}A_d(r)+o(1/d),                              \tag{U}
\]
when \(d\) is even and squarefree. Indeed the steps in the proof of endpoint-major-arc-leakage.md have a power saving in the lattice approximation, uniformly for such d, as we spell out.

Let \(t=m-N\) and sum over \(t\equiv m-r\pmod d\). The differentiated amplitude envelope from that proof is
\[
 |\partial_t^j A_{m,\theta}(t)|\ll_{j,L}X^{-(j+1)/2}
     (1+|t|/\sqrt X)^{-L}.
\]
Nonresonant centers satisfy \(|1-e^{-id\theta}|\gg 1/q\) for reduced denominator q. A j-fold grid difference contributes \(O_j((dq/\sqrt X)^j)\) in total; indeed \(\sum_t|\Delta_d^j A(t)|\ll d^{j-1} X^{-j/2}+d^jX^{-(j+1)/2}\), which is even slightly smaller than the stated bound for d≥1. This follows by integrating the jth derivatives over j intervals of length d, summing decay envelopes over the d-spaced grid, and noting d≪√X. There are \(O(X^{1/2})\) holes, so taking fixed j large gives a power saving, uniform for logarithmic d.

Within \(|t|\le X^{1/2+\epsilon}\) (fixed sufficiently small ε) at most one \(q^4\) jump occurs; other truncations contribute arbitrary power-small error. For the one truncated denominator, a single Abel summation with boundary term bounds a center by \(O(X^{-1/2}/|1-e^{-id\theta}|)\). Writing \(g=(d,q)\), the map \(a\mapsto da\bmod q\) on the full q-grid takes each of the q/g attainable residues at most g times. After dropping exact coincidences, the reciprocal denominator sum over reduced a is at most
\(O(g(q/g)\log(2q))=O(q\log(2q))\).
Its cost \(O(X^{-1/4}\log X)\) is uniform even in d. Exact coincidences have reduced q dividing d and hence are always included for large X, never the large jumping denominator.

The resonant real representatives have θ=2πk/d in the bounded support, hence O(d) of them. The scaled grid spacing is d/√m. For each such θ, uniformly in θ and the shift of the grid, the Riemann sum error after retaining the 1/d factor is \(O(X^{-1/2})\) by the uniform integral of the first derivative of the scaled envelope (the ordinary bounded-variation Riemann error). The scaled amplitude convergence to its limiting Fresnel profile is itself \(O(X^{-c})\) in L¹, uniformly in θ: restrict |z|≤X^ε, use the Taylor expansions \(u=t-t²/(2m)+O(t³/m²)\), \(\eta_N\sim m^{-1/2}\) and smooth profile perturbations, and then absorb the remaining tails by Schwartz decay. Taking ε small and sufficiently many decay orders gives some fixed c>0. Thus the sum of all resonant approximation errors, at worst \(O(dX^{-c})\), is power-small uniformly for d≤log^{A0}X. The base profile is treated by the same fixed-scale Fourier Poisson argument and Taylor error \(O(X^{-1})\). This produces the inner-grid formula uniformly with o(1/d) error. The T1 arithmetic/real-beta error over all N is \(O(X^{1+77/130+\epsilon})=o(X^2/d)\) even without saving the number of terms.

Finally, for every real θ=2πk/d in the grid, its reduced denominator q≤d is logarithmic. Siegel--Walfisz and residue decomposition give
\[
 \sup_{0\le t\le3}\left|\sum_{n\le tX}\Lambda(n)e^{-i\theta n}
    -tX\,\mu(q)/\varphi(q)\right|\ll_{A} X(\log X)^{-A}
\]
for arbitrary fixed A: first use SW at endpoints ≥X/log^L X with large fixed L and larger requested saving (summing φ(q) residue errors), and handle smaller endpoints by Chebyshev and L. The normalized complex measures have uniformly bounded total variation, so two integrations by parts against the fixed smooth \(h(s+t)\) give the convolution average with error \(O_A(X^2\log^{-A}X)\), uniformly in q. There are O(d) aliases and a common 1/d prefactor; choosing A>A0+2 lets this error be absorbed into o(X²/d). These uniform bounds prove (U).

### 5. Uniform arithmetic mean of the singular series

Similarly
\[
 X^{-2}\sum_{N\equiv r(d)}h(N/X) N\mathfrak S(N)
       =\frac{I_h}{d}S_d(r)+o(1/d)
\]
uniformly for such d. To see this, split the Ramanujan expansion at \(Q_0=(\log X)^K\), with K a sufficiently large fixed number. The preceding absolute domination bounds the whole normalized tail by
\(\sum_{q>Q_0}\mu^2(q)\tau(q)/\varphi(q)^2\ll_\epsilon Q_0^{-1+\epsilon}=o(1/d)\).
For q≤Q0 and q∤d each reduced additive character has a nonintegral frequency on the d-step grid. A single Abel summation bounds the weighted \(Nh(N/X)\) sum by \(O_h(Xq)\), uniformly (carrier denominator ≥constant/q and total variation of the weight O(X)). After the μ²/φ² coefficients and summation over all a, q≤Q0 the normalized error is \(O(X^{-1}\sum_{q\le Q_0} q/\varphi(q))=o(1/d)\). For q|d the progression weight sum is \(I_hX^2/d+O(X)\), and the sum of coefficient absolute values is at most a logarithmic power. Taking K>A0 ensures all q|d are included. This proves the uniform formula.

### 6. Quantitative choice
Set Y=loglog X and choose d=D_Y, r=r_Y as above. By the elementary Chebyshev prime sum bound \(D_Y\ll \exp(CY)\), hence d is logarithmic. By Mertens, \(S_d(0)\asymp\log Y=\log\log\log X\); by (A), \(A_d(r)\le-c_2\log\log\log X\) for all sufficiently large X, whereas \(S_d(r)\) is uniformly bounded above. Taking \(c_*>0\) sufficiently small, the two uniform AP averages yield
\[
 X^{-2}\sum_{N\equiv r(d)}h(N/X)[Z_m^{\rm true}(N)+
      c_*\,\log\log\log X\ N\mathfrak S(N)]<0
\]
for all large X. Nonnegativity of h proves the quantitative statement. Its prime distribution input is the classical SW theorem only; all d grow logarithmically, so no unproved level-of-distribution extension is used.

## 7. All-b strengthening of Section 1, and near-linear quantitative count

The new proof in §1 uses the **sign of the exact Fresnel integral** at θ=π, rather than its absolute bound alone. It removes the small-mass assumption. This was independently checked by both the unconditional and audit agents.

The transfer T1 and uniform envelope of every exact physical hole apply at r=(Nη²)^{-1}=1; the sum of their periodized absolute envelopes over centers separated by ≳η is bounded uniformly. Hence the exact physical representation (4) in the manuscript and Parseval yield
\[
 |Z(N)|\ll X\log X,
\]
since Λ²≤log(4X)Λ and Chebyshev bounds ψ(4X). This is substantially stronger than the previous density-only zero estimate. Take Y=c_ε loglog X so d≤(log X)^ε, with c_ε sufficiently small. By the preceding uniform mean equation, the total weighted negative bracket Z+c N𝔖 logloglog X is ≳ X² logloglog X/d in absolute mass. Since every negative bracket has magnitude ≤|Z|, there are ≫_ε X logloglog X/(log X)^{1+ε} even N in each sufficiently large dyadic interval satisfying the quantitative lower-tail theorem.

For **any** corrected real sequence Z♯ with a power-saving mean square Σ|Z♯|²≪X^{3−δ}(log X)^C, its magnitude is <(c/2)N𝔖 logloglog X outside O(X^{1−δ}(log X)^C/(logloglog X)²) even N, since 𝔖(N) is bounded below there. Thus Z♯−Z ≥(c/2)N𝔖 logloglog X at ≫_ε X logloglog X/(log X)^{1+ε} N. And by Cauchy–Schwarz on the progression the corrected weighted mean is o(X² logloglog X/d); subtracting the raw negative weighted mean and applying Cauchy–Schwarz again yields Σ|Z♯−Z|²≫_ε X³(logloglog X)²/(log X)^ε. This is a necessary macroscopic correction for any candidate with power-saving mean square. The statement is about the raw critical spectrum, not Goldbach exceptions or its original noncritical parameters.
