# Shared-k gcd signed carrier average via the exact shifted conormal chirp

January 1, 2027. Restricted signed average for the broad separated real conormal strip at prime \(q\asymp H\). The mechanism is an exact cancellation of one carrier combination under an integer shift of the angular dual variable, followed by a genuinely nonstationary family of real quadratic chirps. It is effective for large shared gcd of the two \(k\)-labels; the generic coprime case still ties at balance. This is not the broad-arc covariance theorem.

## 1. Hypotheses and actual smooth conormal weight

Use the broad smooth separated conormal Fourier symbol already established in the real-strip Weyl diagnostic. Fix prime \(q\asymp H\), numerator \(p\) and positive \(k,k'\asymp K\) with \(q\nmid pkk'\). Retain the \(d\ne0\) complete trace and signed carrier dual labels \(v_h=-v,w_h=w\), where \(v,w>0\) are of size \(B\) in the broad dyad. Put
\[
 g_0=(k,k'),\quad P=kv,\quad Q=k'w,\quad M=P+Q,\quad s=P-Q,\quad
 R=\sqrt Q-\sqrt P .
\]
The separated carrier patch means \(|R|\asymp\sqrt M\), equivalently \(|\sqrt{vwk'/k}-v|\asymp v\); as \(P,Q\asymp KB\) we have \(|s|\asymp M\) and \(|s|\le(1-c)M\) for a fixed \(c>0\). Split into the two signs of \(s\), preserving the angular patch. Here
\[
 M\asymp KB\asymp q/\rho^2.
\]
The relevant real conormal graph in the \((u,\ell)\) dual coordinates is
\[
 \ell=\psi_s(u)=\alpha_s u^2+\beta_su,\quad
 \alpha_s=-\frac1{4R^2}
       =-\frac1{4(M-\sqrt{M^2-s^2})},\qquad
 \beta_s=-\frac{\sqrt Q}{R}.
\]
Both identities follow from the raw conormal parabola in the preceding diagnostic. Since \(s=P-Q=R^2-2R\sqrt Q\),
\[
 \boxed{\beta_s=-\tfrac12-2s\alpha_s,\qquad
       \psi_s(u)=\alpha_s(u-s)^2-\alpha_s s^2-u/2.}\tag{1}
\]
The finite digit \(+1\) is still contained in the exact modular phase; only the real cone geometry concerns its leading homogeneous part.

For each such actual pair \(v,w\), omit the common normal and angular stationary Fourier prefactor \(1/(\Theta Y)\) (where \(Y\asymp\Theta\asymp B\)) and denote its trace strip sum by
\[
 \mathcal S_s
 =\sum_{u,\ell\in\mathbb Z}
 W_s(u/U_\theta,(\ell-\psi_s(u))/\Delta) F_s(u,\ell),
\quad U_\theta\asymp Bq/A\asymp q/\rho,\quad
 \Delta=q/A\asymp K\rho.
\tag{2}
\]
Here
\[
 F_s(u,\ell)=q^{-1}\sum_{a\bmod q,d\ne0}e_q(J_s(a,d)+ua+\ell d),
\quad
 J_s(a,d)=\frac{(-v-p-pk'(a-d)^2)(1+w/p+ka^2)}d .
\]
The family of smooth compact angular / Schwartz normal symbols \(W_s\) and their normalized derivatives are uniformly bounded on the separated patch, exactly as in section 1 of the stationary real-strip diagnostic. The proof below permits arbitrary such symbols individually, without requiring additional smoothness in the carrier split \(s\).

## 2. Exact simultaneous real and modular removal of the split

Let \(J_0(a,d)\) mean the modular rational phase obtained by setting \(v=w=0\) in \(J_s\). Expand the carrier-dependent terms:
\[
 J_s(a,d)
  = J_0(a,d)+\frac{-P a^2-Q(a-d)^2}{d}
                  +C_s^{(0)}(d),
\]
where \(C_s^{(0)}(d)\) comprises the terms independent of \(a\), including the product \((-v-p)(1+w/p)\) relative to its zero-carrier value. This is an exact equality over \(\mathbb F_q\). Since \(M=P+Q,\ s=P-Q\), it follows that
\[
 \boxed{J_s(a,d)+sa
       =J_0(a,d)+M(a-a^2/d)+C_s(d).}\tag{3}
\]
In particular the \(a\)-dependent part after the integer shift \(u-s\) depends only on the **sum** \(M\), not the split \(s\). Define
\[
 S_{d,M}(U)=\sum_{a\bmod q}
       e_q(J_0(a,d)+M(a-a^2/d)+Ua),
 \qquad U\in\mathbb Z .
\]
It is periodic of period \(q\), and exact Parseval gives
\[
                    \sum_{U\bmod q}|S_{d,M}(U)|^2=q^2.\tag{4}
\]
This uses only that the original \(a\)-phase has modulus one, not a pointwise trace estimate.

Poisson in \(\ell\) in (2); choose centered representatives \(|d|\le q/2\) for the modular \(d\)-sum. The \(r=0\) Poisson term yields the scalar \(\Delta/q\) and angular weights
\[
 w_{d,s}(U)=\widehat{W_s}_2((U+s)/U_\theta,-d\Delta/q).
\]
All other Poisson terms are arbitrarily power-small, by the polynomially growing \(\Delta\) and the uniform Schwartz bounds, exactly as in the separated real-strip diagnostic. Apply the integer substitution \(U=u-s\) (over all \(u\in\mathbb Z\), not a cyclic approximation). By (1),(3), the remaining sum becomes
\[
 \mathcal S_s=\frac{\Delta}{q}\sum_{0<|d|\le q/2}
      c_{d,s}\, Z_{d,s}+O(X^{-N_0}),\quad |c_{d,s}|=1,
\quad
 Z_{d,s}=\sum_{U\in\mathbb Z}
    S_{d,M}(U) w_{d,s}(U)e_q(d(\alpha_s U^2-U/2)).
\tag{5}
\]
The constant \(c_{d,s}\) collects the \(a,U\)-independent modular and real terms. Equation (5) is exact at the retained Poisson term. Neither the irrational \(\alpha_s\) nor its square root has been treated as a field element.

## 3. Uniform chirp Gram bound (including moving support)

Two geometric facts about the actual angular support are essential. First \(|u|\ll U_\theta\), so each \(U\)-window has length \(O(q/\rho)\), centered within \(O(M)\), and the union for all \(s\) at fixed \(M\) has length \(O(M)=O(q/\rho^2)\). Second the \(U\) values are bounded away from zero by a fixed multiple of \(M\), on a slightly enlarged separated patch. To verify the second fact rather than assume it, use the exact raw conormal parameterization
\[
 u=-2(\sqrt{vwk'/k}-v)X,\quad
 \ell=2\sqrt{vwk'/k}\,X-vX^2/k,\qquad X=h/a>0.
\]
It gives
\(\psi_s'(u)=-(\Lambda-vX/k)/(\Lambda-v)\), \(\Lambda=\sqrt{vwk'/k}\).
The positive center support implies \(X/k<1\), and also \(X/k<\Lambda/v\): from the angular level formula with \(S=xy/L\) we have
\(Y_0(1-X/k)=X/(kS)-X^2/k\) where \(Y_0=1/y>0\) and \(1/(kS)=\Lambda/v\). Therefore if \(\Lambda>v\), \(\psi_s'(u)<-1\); if \(\Lambda<v\), \(\psi_s'(u)>0\). Since by (1) this derivative is \(2\alpha_s U-1/2\), we obtain
\[
                 |U|\ge 1/(4|\alpha_s|)=R^2\asymp M.
\tag{6}
\]
Take the angular patches small enough that this uniform lower bound persists on the slightly enlarged supports employed in Fourier stationary phase. If an absolute-value tail outside the enlarged patch is kept rather than discarded by rapid bounds, split it off separately as negligible. The two signs of \(s\) can be treated separately, and on either such branch \(U\) has fixed sign. All these assertions use actual positive interior conormal patches, not an arbitrary test centered at \(U=0\).

For fixed \(M,k,k'\), the actual integer pairs \(v,w\) lie in one progression; the corresponding \(s=kv-k'w\) lies in an arithmetic progression of spacing
\[
                  h_s=2\operatorname{lcm}(k,k')\asymp K^2/g_0 .
\]
On one sign of the separated branch,
\[
 |\alpha'_s|=\frac{|s|}{4(M-\sqrt{M^2-s^2})^2\sqrt{M^2-s^2}}
                \asymp M^{-2}
\]
with fixed sign. Thus two distinct split parameters whose progression indices differ by \(r_1\) satisfy
\[
              |\alpha_s-\alpha_{s'}|\asymp h_s |r_1|/M^2.
\tag{7}
\]
Even if the occupied subset of the progression has gaps, use the actual progression index difference in (7).

For \(d\ne0\) put \(\mu_d=|d|h_s/M\). Consider the inner product of any two vectors
\[
 U\longmapsto w_{d,s}(U)e_q(d(\alpha_sU^2-U/2)).
\]
When \(s=s'\) it is \(O((q/\rho)V_d^2)\), where \(V_d=O_N((1+|d|/A)^{-N})\) bounds the uniform normalized sup and variation of their weights. When they differ and their supports overlap, the difference phase is the real quadratic \(d(\alpha_s-\alpha_{s'})U^2/q\). By (6),(7) its consecutive derivative magnitude is bounded below by a constant times \(\mu_d |r_1|/q\). Its derivative is monotone on each support sign and has absolute upper bound \(O(|d|/q)\), since \(|\alpha_s-\alpha_{s'}|\ll1/M\) and \(|U|\ll M\). On the effective range \(|d|\le AX^\epsilon\) this is \(<1/2\), upon taking a sufficiently small truncation exponent (all discarded tails arbitrary power-small). Hence there is no integer stationary crossing. The elementary first derivative bound for exponential sums, followed by partial summation with the smooth weight product of variation \(O(V_d^2)\), gives
\[
 \left|\sum_U w_{d,s}(U)\overline{w_{d,s'}(U)}
       e_q(d(\alpha_s-\alpha_{s'})U^2)\right|
       \ll \frac{q V_d^2}{\mu_d |r_1|}.
\tag{8}
\]
If their supports are disjoint the inner product is zero. The same bound applies to unions of a bounded number of support intervals by smooth partition; even without this, intersect with the fixed positive or negative \(U\)-range in (6) and use partial summation on that encompassing interval. The derivative estimate depends on actual \(U\) location, not its residue modulo \(q\).

The Gram matrix row sum is \(O(V_d^2(q/\rho+q\log X/\mu_d))\), by the harmonic sum over nonzero progression differences. Its operator norm is at most this row bound. The common vector \(S_{d,M}(U)\), restricted to the union of the supports of length \(O(q/\rho^2)\), has squared norm \(O(q^2/\rho^2)\) by periodic Parseval (4). Bessel's inequality in this Gram form therefore gives
\[
 \boxed{\sum_s |Z_{d,s}|^2
   \ll_\epsilon X^\epsilon V_d^2 \frac{q^3}{\rho^3}
                      (1+\rho/\mu_d).}\tag{9}
\]
The sum is over one sign and fixed \(M,k,k'\). This proves a genuinely signed carrier-split estimate with no assumptions about phase independence. It automatically permits moving angular supports and arbitrary normalized smooth symbols on each split.

## 4. Actual gcd saving and small-d treatment

From the sizes \(M\asymp KB\) and \(h_s\asymp K^2/g_0\),
\[
             \rho/\mu_d\ll \frac{A g_0}{K|d|}
                                \ll \frac A{|d|}.
\]
Thus small \(d\)'s in (9) are harmless after the square root and the weight decay:
\[
 \sum_{d\ne0} V_d(1+\rho/\mu_d)^{1/2}
     \ll \sum_{d\ne0}(1+|d|/A)^{-N}(1+\sqrt{A/|d|})\ll A .
\]
No assumption \(|d|\asymp A\) is needed. If a fixed carrier group has \(N_M\) actual split parameters, (5),(9) and Cauchy in \(s\) therefore yield
\[
 \sum_{s\text{ in group}}|\mathcal S_s|
      \ll_\epsilon X^\epsilon
      \frac{\Delta A}{q}\sqrt{N_M}\frac{q^{3/2}}{\rho^{3/2}}
      =X^\epsilon \sqrt{N_M}\frac{q^{3/2}}{\rho^{3/2}} .
 \tag{10}
\]
Summing signs only costs a fixed constant. The actual integers \(v,w\asymp B\) give \(\sum_M N_M\ll B^2\), and \(M=kv+k'w\) lies in a range of size \(O(KB)\) with all values multiples of \(g_0\), so at most \(O(KB/g_0)\) possible \(M\)'s. A further Cauchy over these group sizes gives
\[
 \boxed{\sum_{v,w\text{ in broad separated patch}}|\mathcal S_s|
      \ll_\epsilon X^\epsilon \frac{q^{3/2}}{\rho^{3/2}}
                                   B\sqrt{KB/g_0}.}\tag{11}
\]
The raw strip area per carrier is \(U_\theta\Delta\asymp(q/\rho)\Delta\); for the \(O(B^2)\) carriers its bounded-trace estimate is of this size times \(B^2\). The ratio of (11) to that raw area-budget is exactly, to fixed comparability factors,
\[
              \frac1{\sqrt{g_0\rho}},
 \qquad q\asymp H=BK\rho^2,\quad\Delta=q/A\asymp K\rho.
 \tag{12}
\]
This is a strict signed power gain on the balance scale whenever \(g_0\) grows by a fixed power, and on adjacent scales when \(g_0\gg\rho^{-1}X^\eta\). In particular the same-\(k\) sector gives \((K\rho)^{-1/2}\). For generic coprime \(k,k'\), (12) ties at exact balance and is slightly worse on adjacent scales than the already available independent real-strip Weyl bound. No saving for that generic sector is claimed from this carrier grouping.

The estimate applies to the actual smooth broad separated conormal symbol: multiply both sides by its common stationary prefactor \(1/(\Theta Y)\) when re-inserting it in the Fourier pairing. It concerns fixed \(k,k'\), the actual sum over carrier dual labels, prime denominator and the \(d\ne0\) trace. Nearly diagonal carrier directions, continuum wide-arc coverage, unmasked \(d=0\), generic small shared gcd, and the complete broad covariance are separate problems. Independent mathematical cross-check passed the exact shifted trace, conormal support, noncrossing quadratic Gram estimate, small-d treatment and scale comparison. Internal AI review; no generic coprime saving.