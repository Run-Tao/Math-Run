# Exact gcd-class union and independent a,d divisor averaging for all fixed q modes

January 1, 2027. The preceding zero-mode arithmetic average had a genuine obstacle for nonzero modes: their denominator was tied to \(d\) if one expanded the coprimality with \(pd\) separately. The exact physical nonunit-\(d\) completion now removes that obstacle **before** q-Poisson. Combining all gcd classes makes the only modulus mask \((p,q)=1\), so every q-Poisson frequency is fixed independently of \(d\). This permits a signed local affine divisor count and quadratic differencing averaged over the actual integer \(d\)-range for every fixed mode. It gives an independent arithmetic improvement in the selected smooth broad separated branch, with no new stationary exponent recursion and no full broad endpoint claim.

## 1. Exact union of all gcd classes before q-Poisson

Retain the actual reduced rational dyad, smooth weights and positive separated conormal patch of the reciprocal carrier theorem, now including the full nonunit-\(d\) extension. Keep \(d=a-a'\asymp A>0\), \(D=1+ka^2,\ D'=1+k'a'^2\), \(p\ge1,\ q\asymp H,\ (p,q)=1\), and \(m=pd>0\). Put \(g=(d,q)\), \(d_0=d/g,\ q_0=q/g,\ m_0=pd_0\). Then \((m_0,q_0)=1\).

For clarity we recheck the exact common expression rather than assert that different coprime masks can be dropped. The \(h'\)-complete sum imposes
\(pd h=pD+w\bmod q\). There are \(g\) solutions exactly when \(g\mid w+pD\); their \(h\)-sum adds the condition \(g\mid v+pD'\). With \(\tilde v=(v+pD')/g,\ \tilde w=(w+pD)/g\) the normalized angular trace has factor \(g/q\) and phase
\(e_{q_0}(-\bar m_0\tilde v\tilde w)\), before the \(a,d\) angular factors. Relative to the unit-\(d\) factor \(1/q\) this is the extra \(g\). The angular stationary \(a\)-lift replaces \(a\) by an integer congruent modulo \(q\), and therefore changes \(D,D'\) by multiples of \(q\); both divided congruences and their \(q_0\)-phases are unchanged. The continuous conormal Fourier, \(\ell\)-Poisson and \(u\)-Gaussian weights are the original smooth coefficients, not functions of \(g\).

Reciprocity yields
\[
 e_{q_0}(-\bar m_0\tilde v\tilde w)
   =e_{m_0}(\bar q_0\tilde v\tilde w)
      e\!\left(-\frac{(v+pD')(w+pD)}{pdq}\right).
\]
The real Gaussian compensation is unchanged and leaves the same physical real phase just as in the unit case. The actual \(v,w\) progressions are \(v=g\tilde v-pD',\ w=g\tilde w-pD\). Complete these two variables modulo \(m_0\) with the same physical smooth weight \(\Omega_q(v/B,w/B)\). Orthogonality gives the exact bilinear complete sum \(m_0 e_{m_0}(-q_0 u v_1)\). The affine physical Fourier transform incurs scale \(B^2/g^2\) and the translations
\(-pD'u/(g m_0),-pD v_1/(g m_0)\). Thus its physical completed expression, including the unchanged constant real phase, is
\[
 \frac{B^2}{g^2m_0}\sum_{u,v_1}
 \widehat\Omega_q(Bu/(g m_0),Bv_1/(g m_0))
 e\!\left(-\frac{q_0 u v_1}{m_0}
     -\frac{pD'u+pD v_1}{g m_0}-\frac{pDD'}{dq}\right).
\]
Since \(g m_0=m,\ q_0/m_0=q/m\), this is **exactly \(1/g\)** times the unit physical expression, with identical Fourier coordinates, phases and smooth weights. The factor \(1/g\) cancels the angular \(g\) from the exact \(h\)-lifts. The trivial modulus \(m_0=1\) satisfies the same identity with ordinary orthogonality interpreted on its single residue. No stationary approximation is used in this equality. It is the algebraic content of the audited nonunit extension.

Therefore for **each original reduced denominator \(q\)** the resulting physical completed carrier contribution is identical, regardless of its gcd \(g=(q,d)\). In particular the disjoint union of all exact gcd classes is simply the full smooth dyad with \((p,q)=1\). Combining this union *before* q-Poisson leaves solely
\[
              1_{(p,q)=1}=\sum_{r_0\mid p,\ r_0\mid q}\mu(r_0).
\tag{1}
\]
There is no residual arithmetic mask in \(a,d,q\) from the solved \(h\)-residue or carrier congruences. All actual continuous and stationary cutoffs are the same functions of the same physical variables. The old \(\gcd(q,pd)=1\) restriction arose only from describing the unit \(d\)-branch separately; it cannot be retained as an extra mask after this exact union.

Consequently q-Poisson in (1) has only the progression steps \(r_0\mid p\), and modes \(\nu=j/r_0\), **fixed independently of \(d\)**. Its amplitude has \(1/r_0\), and its mode tail is Schwartz in \(|\nu|/p\), as in the already audited q-stationary theorem. This is the decisive distinction from the earlier fixed-\(\nu\) diagnostic with a denominator \(r_0\mid pd\). We still require the full actual reduced smooth \(q\)-dyad, not primes or some arbitrary subset. No cancellation between differently chosen approximate sectors is used; the physical identity holds pointwise before stationary truncations, so those can be common.

## 2. General fixed-mode quadratic in a, actual weights and finite perturbation

After the exact q-B-process on the full dyad (1), fix \(p,k,k',U,V,r_0,j\) with \(U,V\asymp pB>0\) on the broad separated negative-dual-frequency patch, \(\nu=j/r_0\). Keep \(d,a,a'=a-d\asymp A>0\). As before
\[
  N(d)=UV+pd\nu,\quad q_*=p\sqrt{DD'/N(d)},\quad
  \Phi_\nu(a,d)=\frac{D V+D'U-2\sqrt{DD' N(d)}}{d}.
 \tag{2}
\]
We may restrict \(|\nu|\le p X^{\epsilon_1}\) with negligible tails, and the retained symbols have arbitrary decay in \(|\nu|/p\). In particular \(pd\nu/(UV)\ll X^{\epsilon_1}/B\) on this branch, so all square roots are positive and uniformly comparable to their zero-shift scales.

Define
\[
 C(d)=kV+k'U-2\sqrt{kk'}\sqrt{UV+pd\nu},\quad
 \kappa=\frac{K\nu^2}{p B^3}.
\]
The fixed separated angular ratio gives \(C(d)\asymp pKB\) throughout the enlarged \(d\)-range, because at \(m\nu=0\) it is \((\sqrt{kV}-\sqrt{k'U})^2\) with these two positive numbers separated in ratio by a fixed margin, and the nonzero-mode perturbation is polynomially small in relative size. Direct differentiation yields
\[
 |C'(d)|\ll K|\nu|/B,\qquad
 |C''(d)|\ll\kappa
\tag{3}
\]
uniformly in that range. In particular \(d|C'(d)|\ll K\rho|\nu|\ll C(d)\) by a power. This last fact will exclude zero integer products in the local affine count.

Expanding \(D,D'\) in (2) as in the zero-mode theorem gives an exact quadratic part \(C(d)a^2/d+\lambda_d a+\mathrm{const}_d\) with arbitrary real linear coefficient \(\lambda_d\), and finite-digit correction
\[
 E_\nu(a,d)=\frac{U+V-2(\sqrt{DD'}-\sqrt{kk'}aa')\sqrt{N(d)}}{d}.
\]
The radical quotient identity
\[
 \sqrt{DD'}-\sqrt{kk'}aa'
   =\frac{ka^2+k'a'^2+1}{\sqrt{DD'}+\sqrt{kk'}aa'}
\]
has all fixed normalized \(a/A\)-derivatives \(O(1)\) on the positive shape support; \(N(d)\asymp p^2B^2\) is independent of \(a\). Hence \(E_\nu\) and its first normalized \(a/A\)-derivative cost \(O(p/\rho)\), just as for the zero mode.

The actual amplitude has \(a\)-support in an interval of length
\(L_a\asymp\rho A\), not the full \(A\) unless \(\rho\) is bounded below. Indeed the angular ratio at the q-stationary point is \(t_*=\sqrt{(U-p/q_*)/(V-p/q_*)}\), and the u-Gaussian support still requires \(|a/d+\beta_{\rm real}(t_*)|\lesssim\rho\) with bounded separated \(\beta_{\rm real}\)-derivative. For fixed \(d,\nu\), \(q_*/H\) has bounded normalized \(a/A\)-derivatives on the compact positive range, so \(t_*\)'s \(a/A\) variation is only \(O((BH)^{-1})\). Consequently the derivative in \(a\) of \(a/d+\beta_{\rm real}(t_*)\) is \(1/d+o(1/A)\); the support has the claimed interval length, including the fixed enlarged angular patches.

For completeness, the new radial argument at q* is the exact difference
\[
 z(q_*)=\frac{2B}{pd}\left(
 \sqrt{(U-p/q_*)(V-p/q_*)}
       -c_0(a,d)\sqrt{UV+pd\nu}\right),\qquad
 c_0=\frac{\sqrt{kk'}aa'}{\sqrt{DD'}} .
\]
The finite \(p/q_*\) and \(1-c_0\) terms have size and normalized \(a/A\)-derivatives \(O((\rho H)^{-1})\) after this factor. The remaining difference
\(\sqrt{UV+pd\nu}-\sqrt{UV}\) is **independent of \(a\)**, and after the scaling \(2B/(pd)\) has magnitude \(O(|\nu|/p)\), comparable below for large \(|\nu|/p\). Thus the stationary radial symbol is Schwartz in \(|\nu|/p\), with uniformly bounded normalized \(a/A\)-derivatives of the small perturbations. Other normalized arguments, q-stationary curvature and its scaled derivatives, and finite derivative coefficients in the angular stationary expansion are bounded smooth expressions in these variables. The only possible first-derivative loss is the familiar \(O(1/\rho)\) from the normalized \(u_*/U_\theta\) argument and the angular support; it is paid by the support length \(\rho A\). Higher fixed stationary coefficients have their extracted bounded powers and the same first-derivative statement by the chain rule. Smooth extension at support boundaries preserves it. These are the same derivative controls checked for the zero-mode coefficients; the only new square-root argument involving \(\nu\) is independent of \(a\) apart from the tiny finite factors just displayed.

Consequently the normalized actual weight in the \(a\)-sum, after retaining the exact factor \(e(E_\nu(a,d))\), has bounded sup plus total variation
\[
 O_N\big((1+p)(1+|\nu|/p)^{-N}\big).
\tag{4}
\]
The variation from \(E_\nu\) is \(O(p)\) because its derivative is \(O(p/(\rho A))\) on length \(O(\rho A)\). This explicitly pays the finite-digit perturbation and does not discard it. All cutoffs remain smooth; the integer \(a\) interval can vary with \(d\) and other labels. The linear coefficient \(\lambda_d\) is arbitrary for the quadratic estimate below.

## 3. Fixed-mode local affine divisor bound and signed a,d average

Let \(1\le h\lesssim L_a\). We first count actual integers \(d\asymp A\) for which an integer \(b\) satisfies
\[
                  |bd-2h C(d)|\le E,\qquad 1\le E\lesssim A.
\tag{5}
\]
The real function \(2h C(d)\) has second derivative bounded by \(O(h\kappa)\). If \(\kappa=0\), use block width \(W=A\); otherwise put
\[
                   W=\min(A,\sqrt{E/(h\kappa)})
\]
with fixed harmless constants from (3). In the present size regime \(W\ge1\): \(h\kappa\ll L_a K p X^{2\epsilon_1}/B^3\ll1\). Partition the \(d\)-dyad into intervals of length \(O(W)\), with centers \(d_0\) in the dyad. On such a block Taylor's theorem gives
\[
 2h C(d)=2h C(d_0)+\theta(d-d_0)+O(E),\qquad \theta=2h C'(d_0).
\]
If \(W<E\), use the trivial \(O(1+W)\) choices on the block, which are \(O(\sqrt{WE})\) since both \(W,E\ge1\). Otherwise, choose an integer radius \(R\asymp\max(1,\sqrt{W/E})\) and a Dirichlet rational approximation \(r/s\) to \(\theta\) with
\(1\le s\le R,\ |s\theta-r|\ll1/R\).
Multiplying (5) by \(s\), and absorbing the approximation at the center \(d_0\), gives
\[
 \left|(s b-r)d-\big(2s h C(d_0)-r d_0\big)\right|
          \ll sE+W/R\ll\sqrt{WE}. \tag{6}
\]
The expression \((s b-r)d\) is an **actual integer product**. Its real target is
\[
 2s h(C(d_0)-d_0 C'(d_0))+(s\theta-r)d_0 .
\]
It has magnitude \(\gg s h\, pKB\) by (3) and the strict separation \(d_0|C'(d_0)|=o(C(d_0))\); the approximation shift is \(O(A/R)\), far smaller. The tolerance in (6) is \(O(A)\), so zero is excluded. All products have polynomial height (the numerator \(b\) in (5) and the approximation integers are polynomially bounded). The interval (6) contains \(O(1+\sqrt{WE})=O(\sqrt{WE})\) integers, each admitting only \(X^\epsilon\) actual positive divisors \(d\). Thus, including the \(W<E\) case, the number of possible **denominators \(d\)** per block is \(\ll_\epsilon X^\epsilon\sqrt{WE}\), uniformly in the arbitrary real coefficients. There is no assumption on \(\theta\)'s fractional parts or on prime \(d\).

Summing \(O(1+A/W)\) blocks and substituting their width gives
\[
 \boxed{\displaystyle
 \#\{d\asymp A:\ \exists b\in\mathbb Z,\ |bd-2h C(d)|\le E\}
 \ll_\epsilon X^\epsilon
       \left(\sqrt{AE}+A E^{1/4}(h\kappa)^{1/4}\right).
 }\tag{7}
\]
If \(W=A\) the first term applies; otherwise the second is \(A\sqrt{E/W}\). This is precisely where the local approximation interval width \(W\), not the original whole dyad width \(A\), is used in (6).

For each \(d\), the quadratic differencing envelope for any subinterval of length \(O(L_a)\) is
\[
 \left|\sum_{a\in I_d}e(C(d)a^2/d+\lambda_d a)\right|^2
 \ll L_a+\sum_{1\le h\lesssim L_a}
               \min\{L_a,\|2h C(d)/d\|^{-1}\}.
\tag{8}
\]
It is independent of the arbitrary real linear coefficient \(\lambda_d\) and of the interval location. Set \(E_j\asymp A 2^j/L_a,\ E_0\asymp A/L_a\). Insert (7) for the dyadic near-integer conditions on the distances in (8); the geometric weights \(L_a/2^j\) show
\[
 \sum_{d\asymp A}\min\{L_a,\|2h C(d)/d\|^{-1}\}
   \ll_\epsilon X^\epsilon L_a
          \big(\sqrt{A E_0}+A(E_0 h\kappa)^{1/4}\big).
\]
Now sum \(h\lesssim L_a\), using \(E_0\asymp A/L_a\), to obtain
\[
 \sum_{d\asymp A}|S_d|^2
 \ll_\epsilon X^\epsilon
    \big(A L_a^{3/2}+A L_a^2 (A\kappa)^{1/4}\big),
\]
where the envelope is valid uniformly over shorter partial intervals. Partial summation with the actual BV weights (4), then Cauchy over the \(O(A)\) denominators, proves the actual signed average
\[
 \boxed{\displaystyle
   \sum_{d\asymp A}\left|\sum_a w_d(a)e(\Phi_\nu(a,d))\right|
   \ll_{\epsilon,N}
      X^\epsilon (1+p)(1+|\nu|/p)^{-N}
      \big(A L_a^{3/4}+A L_a(A\kappa)^{1/8}\big).}
\tag{9}
\]
We can absorb the extra harmless factor \((|\nu|/p)^{1/4}\) from \(\kappa^{1/8}\) into the Schwartz decay by taking \(N\) larger in the input. This is an actual independent arithmetic average over the outer \(a,d\) variables, not another dual-carrier stationary step.

For \(\nu=0\) use the stronger elementary constant-product estimate of the zero-mode theorem; it replaces (9) by \(O_\epsilon(X^\epsilon(1+p)A\sqrt{L_a})\) and will be treated separately if desired. For all modes the uniform estimate (9) suffices.

## 4. Aggregation and scale with the exact gcd-class union

Recall \(L_a\asymp\rho A,\ A=B\rho\), so relative to the raw \(A^2\) pair count, (9) has factors (before the bounded-variation \(1+p\))
\[
 \rho^{1/2}B^{-1/4}
 \quad\text{and}\quad
 K^{1/8}\rho^{9/8}p^{1/8}B^{-1/4}
        (|\nu|/p)^{1/4}.
\]
On the live adjacent scales the second displayed scale without its \(\nu\)-factor is larger than the first, since their ratio is \(K^{1/8}\rho^{5/8}p^{1/8}=T^{1/8-11\delta/24}p^{1/8}\), growing by a fixed power. Take this larger bound uniformly, with the BV factor \(1+p\ll p\) and the \(\nu\)-decay absorbed as described. Thus for all fixed \(p,k,k',U,V,\nu\), the \(a,d\)-average has gain-factor at most
\[
                 p^{9/8}K^{1/8}\rho^{9/8}B^{-1/4}
                         (1+|\nu|/p)^{-N}.
\tag{10}
\]

The scalar factors after reciprocal carrier completion and q-stationary phase are, exactly as before,
\(\sqrt B/(p\sqrt\rho)\) from the carrier angular transform and \(\sqrt{L_q/p}/r_0\) from the q-mode. Their product is
\(\sqrt{BK}\rho/(p^{3/2}r_0)\).
There are \(O(p^2B^2)\) dual carrier pairs \(U,V\) in the enlarged ranges. By the exact union lemma (1), the mode denominators now satisfy \(r_0\mid p\), independent of \(d\), so the just-proved fixed-\(\nu=j/r_0\) estimate can be applied to the whole actual \(d\)-range first. Then
\[
 \sum_{r_0\mid p}\frac1{r_0}
       \sum_{j\in\mathbb Z}(1+|j|/(p r_0))^{-N}
             \ll_\epsilon X^\epsilon p.
\]
This is a genuine divisor-many outer sum in the *fixed numerator* \(p\), not the invalid divisor-dependent grouping in \(d\) warned about in the earlier diagnostic. All q-Gaussian higher coefficients have the same fixed-\(\nu\) phase and BV, and their bounded correction powers do not increase the estimate.

The remaining scalar broad-arc factors are \(\sqrt A/(C_0\rho B^2)\), the same as in §5 of the cross-q note, with their normalized variation already inside the smooth symbols. Sum \(O(K^2)\) outer \(k,k'\), and the positive numerator range \(p\lesssim C_0\). Multiplying (10) by the scalar factors above gives
\[
 \boxed{\displaystyle
 O_\epsilon\!\left(X^\epsilon
       B^{11/4} K^{21/8}\rho^{29/8} C_0^{21/8}\right)}
\tag{11}
\]
for the selected smooth broad separated contribution over the entire reduced \(q\)-dyad, with all its gcd classes and all its q-Poisson modes retained. For example the power \(C_0^{21/8}\) comes from \(\sum_{p\lesssim C_0} p^{21/8}\ll C_0^{29/8}\), followed by the common \(1/C_0\). Comparing (11) to the raw absolute broad-cone scale \(B^3K^4\rho^4\) gives
\[
 \boxed{\displaystyle
 B^{-1/4}K^{-11/8}\rho^{-3/8} C_0^{21/8}
      \ \le\ T^{-17/8-7\delta/12}.}
\]
It is a signed outer arithmetic improvement beyond the previous two-dimensional stationary gain \(T^{-41/20-\delta/12}\) on this same selected branch. The stronger zero-mode-only estimate remains available separately. The proof does not rely on estimating primes in the denominator range and must not be reinterpreted with a prime-only \(q\) mask. It retains a large gap to the full broad covariance target and does not prove the generic endpoint, nearly diagonal carriers or other dyad sectors. Independent mathematical cross-check passed the exact gcd-class union, fixed q-mode decomposition, actual a-weight variation, local affine real-target divisor bound, quadratic differencing and scale restoration. Internal AI review only; the generic endpoint remains open.