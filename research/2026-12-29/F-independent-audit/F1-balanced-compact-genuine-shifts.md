# F1. A balanced compact radial weight: removing the dense principal background in A35

**Result (fixed even target, not an averaged-modulus statement).** At any prescribed additive accuracy \(O((\log N)^{-B})\), the actual A31 two-scale variance difference has a *finite* expression consisting of its ordinary diagonal plus **only pairs of distinct true primes satisfying an actual shifted congruence**. No all-pairs principal correction and no near-pair cutoff are needed in that expression. Both scales use dilates of a single compact smooth weight for each parity. The underlying dependence on Dirichlet GRH and the archived A31/A34 variance and diagonal formulas is retained. This is **not** a pointwise lower bound for the shifted sum, or a proof of Goldbach.

**Independent audit verdict.** At pin ce85e46878ae0e850b9f19c3bcc97df1bb61514c, A35 lines 51–56 correctly establish zero integral for the *full* cosine weight, lines 183–185 correctly warn that the *hard-truncated* weight no longer has that property, and lines 212–227 correctly retain the dense \(-2\,1_{e=0}\) projector. Simply erasing it with those very same weights is unjustified. The following changes the weights, before expanding or deleting any principal term. It strengthens, rather than corrects, (35.16). The repository's separate inverse parity difficulty remains.

## Construction and statement

Use A31/A34/A35 notation with \(L=\log N,\ell=\log L,T=N^2,\lambda>1\) fixed as in A31, retained \(r\mid N\), \(R=N/r\le R_*=\exp(A\ell^2)\), \(P=\prod_{p\mid N,\ p\nmid r}p\), \(R_0=R/P\), \(Y=T/R_0\), \(Y_1=Y,Y_0=Y/\lambda\), and \(F_0,F_1\) the real cosine and sine transforms. The smooth cutoff \(V_*\) on \(v\in\mathcal S_P\) and divisor floor \(D_*\) are as in A35 (35.6),(35.11) with sufficiently large fixed constants depending on \(B\). In particular \(2V_*<D_*\) eventually. Write \(a=L^{-K}, b=L^K\); take \(K\) large after \(A\).

Pick fixed smooth \(0\le\theta\le1\) with \(\theta(t)=0\) for \(t\le1\), \(\theta(t)=1\) for \(t\ge2\). Let \(\omega(t)=\theta(t/a)\theta(b/t)\) for \(t>0\); it is supported in \([a,b]\), one on \([2a,b/2]\). Fix \(\psi\in C^\infty_c((1,2))\) with integral one. On the positive half-line put
\[
m=\int_0^\infty\omega(t)F_0(t)\,dt,\qquad
H_e(t)=\omega(t)F_e(t)-1_{e=0}m\psi(t).
\tag{F1.1}
\]
They extend smoothly by zero to the line. As \(\int_0^\infty F_0=0\), \(|m|\ll_{f,J}a+b^{-J}\) and \(\int H_0=0\) *exactly*. The choice of a common dimensionless profile is important: in the upper-scale coordinate \(x=z/Y\), the lower weight is \(H_e(\lambda x)\), whose removed cosine mass is \(m/\lambda\), not \(m\). Both scales live on the common finite product-index set
\(\mathcal U_r=\{z=vp:\ v\in\mathcal S_P,\ v\le V_*,\ p\nmid N\text{ prime},\ a/\lambda\le z/Y\le b\}\).
Each weight independently vanishes where its own dilation is outside \([a,b]\).
Write \(W_e(x,y)=H_e(x)H_e(y)-\lambda H_e(\lambda x)H_e(\lambda y)\).

**Theorem F1.** For \(\mathcal V_N\) as in A31 (31.4)–(31.5),
\[
\begin{split}
\mathcal V_N(N;f)-\mathcal V_N(N/\lambda;f)
=&(\log\lambda)\int_0^\infty f(t)^2dt\\
&+\sum_{\substack{r\mid N\\R\le R_*}}\sum_{e=0}^1
 {2\over P Y\varphi(N)}
 \sum_{\substack{d\mid r\\d>D_*}}\mu(r/d)\varphi(d)\\
&\ \ \sum_{\substack{z=vp,\ z'=wq\in\mathcal U_r\\p\ne q}}
 c_P(v)c_P(w)(\log p)(\log q)W_e(z/Y,z'/Y)
 \big[1_{d\mid z-z'}+(-1)^e1_{d\mid z+z'}\big]
 +O_{f,\lambda,B}(L^{-B}).
\end{split}\tag{F1.2}
\]
Both \(z,z'\) must belong to the displayed common set. The sum is ordered. There is no constant subtractive term, hence no contribution for any pair satisfying neither congruence. The outer Möbius signs and both parities are unaltered.

## Quantitative proof

1. **Uniform Abel estimates.** For a nonprincipal \(\chi\bmod d,\ d\mid r\), the prime sum \(A_\chi(t)=\sum_{p\le t,p\nmid N}(\log p)\chi(p)\) is \(O(\sqrt t\log^2(2N(2+t)))\) for \(t\ge2\), and zero below 2, by Dirichlet GRH with prime-power and excluded-prime corrections. In the principal case \(A_0(t)=t+O(\sqrt t\log^2(2N(2+t)))\) holds also for \(0<t<2\) (there it just bounds \(t\)). This includes imprimitive moduli since all primes of \(N\) are removed. For \(x=Y_j/v\le N^2\), Stieltjes partial summation against \(H_e(t/x)\) produces error
\[
 \ll_f \sqrt x\int t^{1/2}(L+\log(2+t))^2 |H_e'(t)|\,dt\ll_f \sqrt x L^2 .
\]
This uniformity does not rely on a uniform bound for every derivative of the moving weight. The low shoulder derivative \(O(1/a)\) lives on \([a,2a]\) and costs \(O(\sqrt a)\) in the weighted variation; the high shoulder derivative \(O(1/b)\) lives on \([b/2,b]\) and costs \(O_J(b^{-J})\) by Schwartz decay. The bump costs \(O(|m|)\). The analogous variation for \(H_e-F_e\) is \(O_{f,J}(L^2(\sqrt a+b^{-J}+|m|))\), with zero boundary at \(t=0\) from the \(\sqrt t\) factor. No restriction \(x\ge1\) is required. For the principal even coefficient the continuous main term is \(x\int H_0=0\) for **each** multiplier \(v\), not a cancellation after summing \(v\). Odd character projection contains no principal character.

2. **Error on the actual primitive Gram.** A35 (35.5)–(35.6) give
\(\sum_v |c_P(v)|/\sqrt v\ll\sqrt P L^{C_A}\) and tail \(v>V_*\ll\sqrt P L^{-M}\) in this same weighted sum, for any fixed desired \(M\). Applied with step 1, the difference between full \(F_e\) and restricted \(v\le V_*,H_e\), on *any nonprincipal character*, is \(O(\sqrt{P Y_j} L^{-M'})\) for any prescribed \(M'\), by choosing \(K,V_*\) accordingly. All retained primitive characters are nonprincipal. The full norm of a coordinate is \(O(\sqrt{P Y_j}L^C)\); the disjoint primitive strata contain at most \(\varphi(N)\) characters. Multiply by \(2/\sqrt{P Y_j\varphi(N)}\), then apply Cauchy to the difference of the two squared vector norms. At both scales this gives \(O(L^{-B})\) on the actual primitive-family variance. The small-conductor deletion is precisely the full primitive-energy deletion of A34/A35 (choose \(A>B+10\)); no new unproved variance bound or substitution of an independent prime model is used.

3. **Delete dense background on full components, before dividing into regions.** Every coefficient is on a unit modulo \(r\), hence modulo each \(d\mid r\). Therefore the centered primitive inversion A35 (35.10) is exact, even for the new weight. With the bound of step 1 and the smooth Euler moment, the whole normalized contribution of \(d\le D_*\) is \(O(D_*\tau(N)^2 L^{2C}/\varphi(N))=O(L^{-B})\), exactly as in (35.12) with the exponent chosen large. For \(d>D_*\) we may now restore each even principal character and pay, in **absolute value** over all retained \(r,d\), at most
\[
 \sum_{r,d}\frac{4}{P Y_j\varphi(N)}
 \left|\sum_{v\le V_*} c_P(v)\sum_{p\nmid N}(\log p) H_0(vp/Y_j)\right|^2
 \ll \frac{\tau(N)^2 L^{2C}}{\varphi(N)}=N^{-1+o(1)} .
\]
This follows directly from step 1 because the main term is exactly zero; it does not require any cancellation among \(\mu(r/d)\). After undoing the centering, the ordinary parity projector gives precisely \(\varphi(d)(1_{d\mid z-z'}+(-1)^e1_{d\mid z+z'})/2\), including its factor \(1/2\).

4. **Same external prime and restored diagonal.** If \(p=q,\ z=vp,\ z'=wp\), then \(p\) is a unit mod \(d\). The negative congruence requires \(d\mid v+w\), impossible as \(0<v+w\le2V_*<d\). The positive one requires \(d\mid v-w\), hence \(v=w\). Conversely \(z=z'\) forces the same prime by uniqueness of the \(\mathcal S_P\)-part. Thus every same-prime pair is either an ordinary positive diagonal or gives zero, even without a near/far separation. This is why (F1.2) needs **no** \(|z-z'|>H\) cutoff. If one wants that additional restriction, the near bound in A35 (35.14) with \(|H_e(t)|\ll_{f,J}(1+t)^{-J}\) uniformly gives the earlier negligible error; it is not an assumption for (F1.2).

For a single \(x=Y_j/v\), the discarded low shoulder costs \(O(xL^2 a)\) in the \(\sum_p(\log p)^2|F_e(p/x)|^2\) diagonal norm, by integer counting (zero when \(2ax<2\)); the upper tail is \(O_J(xL^2 b^{-J})\) by dyadic decay. On the fixed bump support the difference of the squares is \(O(|m|+m^2)\) times a bounded indicator and therefore costs \(O(xL^2 (|m|+m^2))\). For \(x<1\) the same dyadic argument applies, or there are no primes on the bump support. Sum with \(c_P(v)^2\) using \(\sum c_P(v)^2/v=P\); the \(v>V_*\) square tail is bounded by the square of the absolute weighted tail from step 2. The omitted-divisor diagonal coefficient costs \(O(D_*\tau(N)^2 L^2/\varphi(N))\) over the strata. Choose all constants for error \(O(L^{-B})\). The diagonal is consequently the very same ordinary baseline as in A34 and its two-scale difference is \((\log\lambda)\int f^2+O(L^{-B})\). Converting \(1/Y_0=\lambda/Y\) gives exactly the displayed product difference and the factor \(2/(PY\varphi(N))\). This completes the proof.

## An extra radial stress test

For the zero-extended \(H_e\), let \(C_e(h)=\int_{\mathbb R}H_e(x)H_e(x+h)\,dx\). Translation in \(L^2\) gives \(C_e(0)-C_e(h)=\frac12\|\tau_h H_e-H_e\|_2^2\); hence
\[
 |C_e(h)-C_e(\lambda h)|\le (1+\lambda^2)h^2\|H'_e\|_2^2/2.
\]
Here \(\|H'_0\|_2^2\ll_f 1/a\), but \(\|H'_1\|_2^2\ll_f1\) since \(F_1(t)=O(t)\) at zero. The finite balanced cosine profile no longer has the linear cusp of A35's positive-half-line *untruncated* weight; the curvature need not be uniform as \(a\to0\). In particular this only improves the bound near \(h=o(a)\). Also \(\int_{\mathbb R} C_0(h)\,dh=(\int H_0)^2=0\). These are **continuous weight facts**, not estimates on shifted prime pairs. In both parities the same-sign convolution \((H_e*H_e)(h)\) vanishes at \(0<h<2a\), with the corresponding second dilation vanishing at \(h<2a/\lambda\).

## Scope and verification

The remaining unaveraged signed distinct-prime congruence sum in (F1.2) has not been bounded at the required additive scale. The inverse-multiplier/alias problem is separate. This note neither verifies the whole A31-to-A34 chain nor treats conditional inputs as proved here. For the precise scope of the formal Dirichlet GRH inputs compare [the independent MIT verification, including the theorem signatures and scope caveat](https://math.mit.edu/~drew/erh/); [Clay's announcement](https://www.claymath.org/news/millennium-prize-problems-update-2/) is not an independent certificate for this manuscript.

The companion `verify-F1.mjs` executes exact integer finite identities, including both signs, multiple composite moduli, nonzero off-diagonal tests, and checks showing the discrete principal sum need not vanish even after balancing its **continuous** integral. The companion `AuditF1.lean` is a small Lean 4.19 **compiled** check of unit cancellation and the ordered same-prime slope exclusion, plus the algebraic mass-repair identity. Neither code artifact verifies an asymptotic estimate or the conjecture; the actual execution receipts are in `verification.json`.
