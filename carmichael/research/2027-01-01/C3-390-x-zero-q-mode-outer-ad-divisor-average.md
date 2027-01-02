# Independent a,d divisor average in the zero q-stationary mode

January 1, 2027. This is a new signed arithmetic average in the exact \(q\)-B-process decomposition of the reciprocal carrier theorem. It does not use another stationary iteration in the two dual carriers. It controls the explicit \(j=0\) mode on every denominator progression, where the leading phase is a real quadratic in the lifted angular label \(a\) with a coefficient independent of the outer denominator \(d\) except for its reciprocal. This gives a substantially stronger selected saving. The nonzero \(q\)-Poisson modes are not assumed to vanish; they remain with the earlier bounds or independent estimates. A general local divisor approximation is included at the end, but no unrestricted nonzero-mode aggregate is claimed.

## 1. Actual mode and weights

Retain the smooth broad separated branch of the cross-q theorem, \(q\asymp H\), \(d,a,a'=a-d\asymp A>0\), \(k,k'\asymp K\), positive numerator \(p\lesssim C_0\), and negative dual carrier frequencies written \(U,V\asymp pB>0\). Here \(H=A^2K/B,\rho=A/B\), \(L_q=K\rho^3\) is the \(q\)-stationary window scale, and the real separated patch has a fixed gap of \(\sqrt{k' U/(kV)}\) from one. Keep the actual conditional smooth Fourier symbols and the finite digit \(D=1+ka^2,D'=1+k'a'^2\).

In the \(q\)-B-process, the original denominator sum is expanded into progressions: in the unit \(d\) theorem the step is \(r_0\mid pd\); in the exact nonunit extension the step is \(g r_0\mid pd\). Poisson gives frequencies \(\nu=j/r_0\) or \(j/(g r_0)\). Here we select **only \(j=0\) on each progression**, so that \(\nu=0\) exactly. This is a linear decomposition of the exact signed Poisson expansion, not a positivity argument and not a choice of a subset of \(q\)'s. Other frequencies are distinct terms and must still be estimated. Even when a central \(q\)-window makes \(\nu=0\) especially natural, no claim that every \(\nu\ne0\) is absent is used.

Write \(m=pd\). The exact q-stationary point and action in this zero mode are
\[
 q_*=p\sqrt{\frac{DD'}{UV}},\qquad
 \Phi(a,d)=\frac{D V+D' U-2\sqrt{DD'UV}}{d}.
 \tag{1}
\]
All retained coefficients of the exact q-Gaussian expansion have the same action (1), and the scalar amplitude is \(O(\sqrt{L_q/p}/r_0)\) or \(O(\sqrt{L_q/p}/(g r_0))\) respectively. There is **no** \(p r_0\)-mode count in this selected contribution. The exceptional cases when the stationary point is outside the smooth q support simply give zero retained coefficients and small nonstationary tails, as in the proved cross-q theorem.

For fixed \(d\), these scalar progression factors can be summed in absolute value at divisor cost \(X^\epsilon\), with the same phase and carriers: the zero-mode stationary coefficients and all continuous normalized weights are independent of the progression step. This last fact follows from the exact q-change of variables, whose stationary point, action and curvature depend on \(N=UV+m\nu=UV\), not the step. Consequently the arithmetic divisor factors are weights in the outer \(d\)-sum only; they do not make the function of \(a\) irregular. The unit and nonunit \(d\) versions have the same resulting physical carrier formula.

### Smooth \(a\)-variation of the actual normalized stationary amplitude

Here are the relevant dependencies for the \(a\)-sum in (1). The normalized \(q_*/H\) and all its fixed \(a/A,d/A\) derivatives are bounded on \(a,a'\asymp A\), because \(D,D'\asymp KA^2=BH\) with uniform normalized derivatives and \(U,V\asymp pB\). The angular critical ratio from carrier completion is
\[
 t_*=\sqrt{\frac{U-p/q_*}{V-p/q_*}},
\]
whose dependence on normalized \(a/A\) is only through \(p/q_*\), a relative perturbation \(O((BH)^{-1})\). The actual angular support from the preceding \(u\)-Gaussian has
\[
                  |a/d+\beta_{\rm real}(t_*)|\lesssim\rho .
\]
Here \(\beta_{\rm real}\) is a smooth separated carrier-ratio function with bounded derivatives. The derivative in \(a\) of \(a/d+\beta_{\rm real}(t_*)\) is \(1/d+o(1/A)\), since the \(t_*\) correction is polynomially small. Thus for fixed \(d,U,V,k,k',p\) all occupied stationary coefficients in \(a\) lie in an interval of length
\[
                       L_a\asymp \rho A
\]
(up to fixed support constants). The derivative of the normalized smooth \(u_*/U_\theta\) argument can cost \(O(\rho^{-1})\) in \(a/A\), which is the known angular localization loss. Every other normalized smooth scale and ratio argument has bounded derivatives.

In particular the q-stationary radial frequency is, exactly,
\[
 z(q_*)=\frac{2B}{pd}\left(
      \sqrt{(U-p/q_*)(V-p/q_*)}
           - c_0\sqrt{UV}\right),\qquad
           c_0=\frac{\sqrt{kk'}aa'}{\sqrt{DD'}} .
\]
We have \(1-c_0=O((BH)^{-1})\) with the same small normalized derivatives by the difference-of-square-roots formula and the positive normalized shape bounds. The finite \(p/q_*\) shifts also have size \(O(p/H)\) and normalized derivatives of that size. Therefore \(z(q_*)=O((\rho H)^{-1})\) with equally small normalized \(a/A\)-derivatives. The radial cutoff symbol and its fixed stationary derivatives are uniformly bounded. The scaled q-coordinate derivatives at the stationary point introduce only bounded smooth factors (\(L_q z'(q_*)\asymp1\), and \(L_q/H\) is small). Thus the fixed-order normalized angular and q-Gaussian stationary coefficients, including all retained correction terms with their extra bounded powers, have first derivative in \(a/A\) bounded by \(O(\rho^{-1})\) on the enlarged positive separated support. The previous exact stationary expansions justify these derivative statements; all amplitude arguments are smooth bounded normalized shape and scale arguments, with just the explicit \(u_*/U_\theta\) loss.

Combined with \(L_a\asymp\rho A\), this proves uniform \(O(1)\) total variation and bounded sup in \(a\) for the normalized coefficients, before extracting the finite-digit phase perturbation. Smooth cutoffs in \(a,a'\) and \(q_*/H\) preserve the bound. The support statement applies to their fixed derivatives as well, by smooth extension at the enlarged support boundary. No arbitrary arithmetic mask in \(a\) is introduced.

## 2. The real quadratic part, with the finite digit retained in BV

Define
\[
              C_*=(\sqrt{kV}-\sqrt{k'U})^2 .
\]
The fixed separated angular ratio gives \(C_*\asymp pKB>0\) uniformly (the fine \(p/q_*\) shifts cannot remove a fixed separation). In particular \(C_*\gg A\) by a power. Expanding \(D,D'\) in (1) gives
\[
 \Phi(a,d)=\frac{C_*}{d}a^2
       +2(\sqrt{kk'UV}-k'U)a+k'U d+E(a,d),
\quad
 E(a,d)=\frac{U+V-2(\sqrt{DD'}-\sqrt{kk'}aa')\sqrt{UV}}d .
 \tag{2}
\]
For the finite-digit radical difference, use the exact identity
\[
 \sqrt{DD'}-\sqrt{kk'}aa'
 =\frac{ka^2+k'a'^2+1}{\sqrt{DD'}+\sqrt{kk'}aa'} .
\]
The numerator and denominator are comparable to \(KA^2\), and all fixed normalized \(a/A\)-derivatives of their quotient are \(O(1)\) on the positive compact support. Therefore \(E(a,d)\), apart from its \(a\)-independent term \((U+V)/d\), has size and first normalized derivative \(O(pB/A)=O(p/\rho)\). We keep its **exact exponential** in the amplitude. Over the occupied \(a\)-interval of length \(O(\rho A)\), its total phase variation is \(O(p)\), by integrating the derivative. Thus the resulting weight multiplying the quadratic in (2) has sup plus total variation \(O(1+p)\), uniformly in \(d,U,V,k,k'\) and every retained normalized stationary coefficient. This is a paid finite-digit error in variation, not a discarded part of the arithmetic phase.

## 3. Signed independent a,d average by an elementary real-target divisor count

For an interval \(I_d\) of length \(O(L_a)\), any real linear coefficient \(\lambda_d\) and any \(d\asymp A\), the exact quadratic differencing bound gives
\[
 \left|\sum_{a\in I_d}e(C_* a^2/d+\lambda_d a)\right|^2
  \ll L_a+\sum_{1\le h\lesssim L_a}
     \min\big\{L_a,\|2 C_*h/d\|^{-1}\big\}.
 \tag{3}
\]
If the distance is zero use the capped value \(L_a\). This follows by expanding the square in the shift \(h\) and summing the resulting geometric progression in \(a\). It is uniform in the location of the interval, in the real linear coefficient (which may depend on \(d\)), and in shorter partial intervals. The only shared quantity is the leading real coefficient \(C_*\), **independent of \(d\)** for the zero mode.

For fixed positive \(h\) and \(0\le j\lesssim\log X\) such that \(2^j/L_a\lesssim1\), the condition
\(\|2 C_* h/d\|\le 2^j/L_a\) implies that some integer \(b\) satisfies
\[
                       |bd-2C_*h|\ll A 2^j/L_a.
\]
There are \(O(1+A2^j/L_a)=O(A2^j/L_a)\) integer products in this real interval. Each is nonzero: its center is \(\gg pKB h\), while the largest tolerance here is \(O(A)\), and \(KB/A\) grows by a power. All have polynomial height in the global \(X\). Each nonzero integer admits only \(X^\epsilon\) possible positive divisors \(d\asymp A\), regardless of whether the real center \(2C_*h\) is rational. It follows that
\[
 \#\{d\asymp A:\|2 C_*h/d\|\le 2^j/L_a\}
      \ll_\epsilon X^\epsilon A2^j/L_a.
\]
This counts the actual integer denominator \(d\) by integer products in a prescribed real interval. It is not an equidistribution assumption or an application of the divisor bound to real numbers. Summing the dyadic capped inverse distances gives
\[
 \sum_{d\asymp A}\min\{L_a,\|2 C_*h/d\|^{-1}\}\ll_\epsilon X^\epsilon A.
\]
Inserting in (3) proves a uniform second-moment envelope \(\sum_d|S_d|^2\ll_\epsilon X^\epsilon A L_a\), including when the intervals vary with \(d\). By partial summation the actual bounded-variation weights from §2 cost at most \(O(1+p)\) for each \(d\), since (3)'s envelope is uniform over all shorter intervals. Cauchy in \(d\) yields the signed average, with actual weights,
\[
 \boxed{\displaystyle
 \sum_{d\asymp A}
       \left|\sum_a w_d(a)e(\Phi(a,d))\right|
       \ll_\epsilon X^\epsilon (1+p)\, A\sqrt{L_a}
       \asymp X^\epsilon(1+p)\sqrt\rho\,A^{3/2}.}
 \tag{4}
\]
The harmless actual arithmetic factors depending only on \(d\), coming from the zero-mode denominator progression decomposition, cost at most another \(X^\epsilon\). The key is genuine cancellation in \(a\) averaged over the actual \(d\)'s. A generic real quadratic sum for a fixed individual \(d\) is not assumed small.

## 4. Restore the zero-mode normalization and scale

From the first reciprocal carrier completion, the angular Fourier scalar is
\((B^2/(pd))\sqrt{\rho/B}\asymp\sqrt B/(p\sqrt\rho)\). Multiply by the **zero** q-Poisson mode amplitude \(\sqrt{L_q/p}\), with the divisor-step reciprocals already handled. Since \(L_q=K\rho^3\), the scalar becomes
\[
                       \sqrt{BK}\,\rho\,p^{-3/2}.
\]
There is no extra factor \(p\) from counting q-Poisson modes: exactly one mode per progression is used. Summing the \(O(p^2B^2)\) dual \(U,V\) and using (4) at fixed \(p,k,k',U,V\) gives a pre-extracted-scale bound
\[
 O_\epsilon\big(
 X^\epsilon p^{1/2}(1+p)K^{1/2}B^{5/2}\rho^{3/2} A^{3/2}\big).
\]
All normalized stationary factors are included in the weights audited above. Extra stationary expansion powers reduce the bound, and sufficiently many expansion terms control errors by absolute polynomial-range estimates.

Now restore the common broad-arc factors \(\sqrt A/(C_0\rho B^2)\) from §5 of the cross-q theorem (their normalized label dependence was kept in the weights). Sum \(O(K^2)\) outer \(k,k'\) and the positive numerators \(p\lesssim C_0\), using \(\sum p^{1/2}(1+p)\ll C_0^{5/2}\). This proves
\[
 \boxed{\displaystyle
   O_\epsilon\big(X^\epsilon B^{5/2} K^{5/2}\rho^{5/2} C_0^{3/2}\big)
   \quad\text{for the explicit zero q-Poisson mode.}}
 \tag{5}
\]
Compared with the previous raw absolute broad-cone scale \(B^3K^4\rho^4\), its ratio is \(B^{-1/2}C_0^{3/2}/(K^{3/2}\rho^{3/2})\le T^{-3}\) on the live adjacent scales. The extra \(B^{-1/2}\) beyond the first cross-q estimate comes from the independent arithmetic average, with the finite digits and exact zero-mode normalization paid. At balance this selected zero-mode contribution has residual factor \(T^2\) relative to the endpoint rather than the raw broad \(T^5\). It does not dispose of the other q modes or other broad branches, so the whole separated broad sector is still governed by the previously established all-mode estimates.

## 5. Local diagnostic for nonzero modes (no aggregate conclusion)

For a fixed real \(\nu\ne0\), the corresponding quadratic leading coefficient becomes
\[
 C(d)=kV+k'U-2\sqrt{kk'}\sqrt{UV+pd\nu}.
\]
On the separated size regime \(d\asymp A,\ U,V\asymp pB,\ |\nu|\lesssim p X^\epsilon\), it obeys \(C(d)\asymp pKB\), \(|C'(d)|\ll K|\nu|/B\), \(|C''(d)|\ll \kappa=K\nu^2/(pB^3)\). The following real-target divisor estimate extends the counting idea locally. For fixed \(h\ge1\) and \(1\le E\lesssim A\), count \(d\asymp A\) for which an integer \(b\) satisfies \(|bd-2h C(d)|\le E\). Partition the dyad into intervals of width
\(W=\min(A,\sqrt{E/(h\kappa)})\) (if \(\kappa=0\) take \(W=A\); if \(W<1\), the trivial bound suffices). On a block centered at \(d_0\), the real function \(2h C(d)\) is its affine Taylor polynomial with slope \(\theta=2hC'(d_0)\), up to \(O(E)\). If \(W<E\), use the trivial \(O(1+W)\) count, covered by \(O(1+\sqrt{WE})\). Otherwise choose a Dirichlet rational approximation \(r/s\) to \(\theta\) with \(1\le s\le R\asymp\max(1,\sqrt{W/E})\) and \(|s\theta-r|\ll1/R\). Multiplication by \(s\), and absorption of the center value into the target, imply
\[
        |(s b-r)d-(2s h C(d_0)-r d_0)|
                      \ll s E+W/R\ll\sqrt{WE}.
\]
The center is nonzero and much larger in absolute value than this width in the regime in question: \(C(d_0)\asymp pKB\), whereas \(|d_0 C'(d_0)|\ll K|\nu|A/B=o(pKB)\); for the intended \(E\lesssim A\) the approximation errors are also much smaller than the center. Thus ordinary divisor counting in this real interval gives \(O_\epsilon(X^\epsilon\sqrt{WE})\) actual integer \(d\)'s in each block. Adding blocks,
\[
 \#\{d\asymp A:\ \exists b\in\mathbb Z,\ 
                           |bd-2h C(d)|\le E\}
 \ll_\epsilon X^\epsilon
   \left(\sqrt{AE}+A E^{1/4}(h\kappa)^{1/4}\right).
\]
This is a fixed-\(\nu\) count; weighted quadratic differencing can use it at \(E\asymp A 2^j/L_a\) as in §3. But in the actual q-Poisson decomposition nonzero \(\nu=j/(g r_0)\) depends on progression divisors of \(p d\) as \(d\) varies. One may **not** simply fix \(\nu\), apply this full-\(d\) estimate, then assert that summing the nonzero modes costs only a divisor factor: grouping a reduced denominator imposes divisibility on \(d\) and creates many mode groups. This unresolved aggregation issue is precisely why (5) is stated only for \(\nu=0\), identical across all progression steps. No stronger nonzero-mode or whole-broad-arc estimate is claimed from this local approximation lemma.

Independent mathematical cross-check passed the actual zero-mode normalization, bounded variation of the finite digit correction, real-target divisor count and scale; the fixed-nonzero-mode lemma has no aggregate application as stated. Internal AI review.