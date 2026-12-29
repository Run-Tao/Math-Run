# D16b. Starting Buchstab subtraction earlier: simultaneous roughness .2644

This improves [D16](D16-adaptive-buchstab-beyond-one-quarter.md), not the prime–prime alternative alone. The arithmetic sample and normalization are identical. For every sufficiently large even sequence \(N\), the normalized count (true \(p+P\) prime–prime, or true \(p+rs\) with \(N^U\le r<s\) both prime) has the following liminf lower bounds.

| \(U\) | D15 cap \(1000/277\) | fallback using only the D8 cap 4 |
|---:|---:|---:|
| .2600 | .09495 | .05096 |
| .2620 | .05321 | .01166 |
| .2640 | .01070 | not positive by this subtraction |
| .2644 | .00211 | not positive by this subtraction |

The increased range does **not** extrapolate a complete unweighted distribution theorem for all moduli beyond the square root. The key is that the least-prime mark itself can be the *entire* required modulus prefix. The separate main sensitivity of the last row is worth noting: raw rough lower \(>.36054\), genuine three-factor upper \(<.35844\).

## Modified lower start and local exponents

Take \(z_0=N^{.139}\), initial large sieve level \(h_0=.554\) and \(H_0=.555\). The D14 lower/upper disjoint-sieve vector gluing applies, not just its upper-sieve version. For lower Rosser \(2(.139)<.554\), and \(B_*=\max(.139,4H_0-2)+.00015=.22015\) gives \((1+\epsilon)t+2H_0+3B_*<1.990,\ (2+2t)H_0+(3-4t)B_*<1.821\), \(t=7/32\). The short ordinary BV range and two-long HB estimates have the same margins (.555 total suffices for the latter). In particular the original continuum lower at this start is
\[
 R_0=(2/.554)\log(.554/.139-1)>3.9487530220216842623.
\]
Indeed \(2<h_0/.139<4\). The formula \(f(s)=2e^\gamma\log(s-1)/s\) remains correct up to 4: integrate \((sf(s))'=F(s-1)\) from 2 using \(F(t)=2e^\gamma/t\) up to 3. Obtain the raw count *before* any fixed bound on its number of factors. There can be seven factors at this initial stage, which is harmless: the least-prime identity for the subsequent subtraction has no rank restriction.

For each fixed cell \([a,b)\subset[.139,U)\) of width \(10^{-5}\) put
\[
 h=\begin{cases}
 \min(b+3a,\ .4994+a/2,\ .889-1.5b),& b\le .253,\\
 .499,&b>.253.
 \end{cases}
\]
Mark \(N^a\le r<N^b\), sieve only residual primes \(<N^{\kappa}\) where \(\kappa=(h-b)/3\). We have \(\kappa\le a\) on every cell, so all residual sieve primes are strictly smaller than any selected \(r\), including at the endpoint where \(\kappa=a\). The model coefficient is exactly the same \(2/(h-b)\) as in D16, but now by \(F(3)=2e^\gamma/3\); the earlier \(F(2)\) cutoff would not respect prime order on the newly added early cells. The same disjoint small-prime upper sieve handles primes \(<N^\eta\). Mark and all residual large and small factors are coprime to the shift \(N\). Bounds are for the cell average over the actual marked primes, not for each individual arithmetic progression.

For \(b>.253\) again use plain BV. Otherwise let \(H=h+.00035\), with D14a \(\delta=10^{-6}\) and \(\epsilon=\delta/100\). We have \(2b<h,\ 2H-1<a\) (in fact \(2H-1\le a-.0005\)); these are also tested for each cell in the integer certificate. All accepted combined tuples \((r,m_1,\ldots,m_j)\) satisfy the square-prefix support at level \(N^h\) as in D16. For the packing, throughout this entire marked range the **first** factor \(r\) exceeds \(T=x^{2H-1}\); thus the prefix reaching \(T\) is exactly \(r\) and its upper exponent bound can be taken as \(B_*=b+.00015\), with no \(4H-2\) overhead. This sharper step is the observation from the B-route independent audit. If there are at most two large primes in the combined tuple, then
\[
 rm_1\le N^{b+(h-b)/3}
\]
because \(m_1^3\le N^{h-b}\) at the first upper Rosser cut; adding the small sieve modulus still lies below \(N^{.46}\). Thus the short-tuple BV step remains legitimate even for large \(b\). In fact one could take the prefix \(r\) also there.

All cells obey the following size bounds with slack:
\[
 (1+\epsilon)t+2H+3B_*<1.999,\qquad
 (2+2t)H+(3-4t)B_*<1.920,\qquad H<.600 .
\]
For the first bound before the \(t\epsilon\) addendum the direct estimate \(t+2(.889-1.5b+.00035)+3(b+.00015)=1.99790\) suffices. For the second, the center of the piecewise linear cap is near \(b=.195\); the integer program checks every cell directly as well. For the HB two-long case replace the auxiliary ceiling in D14a by .601, still less than the applicable \( (x/M)^{2/3-3\epsilon}\) exponent for \(M\ll x^{8\delta}\). All other strict inequalities and rectangle factorization follow verbatim from the two cases of D14a. Each one of finitely many cells is held fixed for the subsequent \(N\to\infty\), \(\eta\downarrow0\) limits.

Now subtract the exact least-prime layers and then the triple upper as in D16; \(4U>1\), so no fourth-factor class remains at the final threshold. New finite costs are certified by [BigInt checker](verify_D16b_adaptive_buchstab.mjs), commit c42ded9ba1eff228d014a7b1294b935d69b5dc7f. For .2644 the rough initial lower is \(3.94875302202168426238\), total marked loss upper \(3.58820617531848403924\), triple angular measure upper \(.09928582723710727105\); final lower \(.00211425739956386555\). No floating-point inputs are used. Neither isolating an exponent \(>1/4\) nor forcing a close-to-balanced semiprime on the no-prime alternative is a proof that the latter alternative cannot occur.