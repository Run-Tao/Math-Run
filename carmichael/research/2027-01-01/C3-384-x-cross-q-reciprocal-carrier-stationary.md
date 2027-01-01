# Signed averaging across rational centers by reciprocal carrier completion

January 1, 2027. A restricted broad-arc signed estimate which sums over the actual integer rational denominators before taking absolute values. The mechanism uses exact reciprocity to a new carrier modulus \(p d\), angular stationary phase on a homogeneous real square-root phase, and a second derivative in the original modulus \(q\) on the resulting short window. In contrast to a per-prime trace estimate, this theorem **requires the full smooth \(q\)-dyad with its true coprimality condition**, not an arbitrary selected set of primes. It leaves the full broad-arc covariance unresolved.

## 1. Actual sector and smooth weights

Retain the live adjacent scales \(H=A^2K/B,\ \rho=A/B,\ P_{\rm freq}\asymp H C_0,\ 1\lesssim C_0\lesssim\rho^{-1/3}\), with \(A=T^{3-\delta},B=T^3,K=T^{1+4\delta/3},\,0\le\delta\le1/10\).
We select:
- a fixed positive rational numerator \(1\le p\lesssim C_0\), integer denominator \(q\asymp H\) in a fixed smooth dyadic cutoff, and smooth disjoint residual arcs \(t=p/q+\beta_{\rm arc}\), \(|\beta_{\rm arc}|\le c/H^2\), selected by a fixed smooth bump of \(\beta_{\rm arc}H^2\). (The width constant \(c\) is sufficiently small for separation of these reduced fractions.) This is the broad width factor \(\Theta\asymp B\);
- positive \(k,k'\asymp K\);
- the broad smooth separated real conormal Fourier symbol of the preceding real-strip theorem, with signed carrier frequencies \(v_h=-v,w_h=w\), \(v,w\asymp B>0\), and the branch \(g=\sqrt{vwk'/k}-v>0\), separated from zero in normalized ratios;
- \(d\asymp A>0\) in the effective lifted primal \(d\)-range, and lifted primal \(a\asymp d,\ a'=a-d\asymp d>0\) on the actual positive conormal support. The \(d\ne0\) branch and its stationary \(u\)-expansion are used;
- **only** the arithmetic mask \((q,pd)=1\) in the denominator sum. In particular \(q\) is not assumed prime and no arbitrary arithmetic mask on \(q\) is permitted. Any additional \(q\)-cutoffs here are fixed smooth normalized functions.

The \(h'\)-orthogonality and unique \(h\)-residue needed for the normalized angular trace hold for every modulus coprime to \(pd\), even if composite. No finite-field result is invoked on this modulus. The positive branch and the top \(d\)-range are selected for clean scales; this theorem does not dispose of the other branches.

We record the relevant smooth coefficient dependence, using the exact Fourier symbol and Gaussian expansions of the preceding separated real conormal strip. Set \(D=1+ka^2,\ D'=1+k'a'^2\). After the angular conormal Fourier expansion, the normal \(\ell\)-Poisson step and \(u\)-Gaussian step yield, up to their explicit scalar factors and negligible tails, the carrier sum
\[
 \sum_{v,w\asymp B} W_q(v/B,w/B)
 e_q\left(J(a,d)-\frac{(a+d\beta_{\rm real})^2}{4d\alpha_{\rm real}}\right),
 \quad
 J=-\overline{pd}(v+pD')(w+pD)\pmod q,
\tag{1}
\]
where \(\alpha_{\rm real}=-v/(4kg^2)\), \(\beta_{\rm real}=-\sqrt{vwk'/k}/g\). The real quadratic compensation is kept as a real number in (1). Every retained finite-order Gaussian coefficient has the same phase, and the argument applies to all of them; enough orders make absolute truncation errors negligible.

The normalized symbol \(W_q\) depends smoothly on \(q/H\). Here and below its normalization means all extracted scalar amplitudes such as \(U_\theta/\sqrt{\lambda_d}\) and extra stationary powers are placed outside or normalized to bounded smooth functions. To see the relevant \(q\)-uniformity directly, the first conormal Fourier frequencies are normalized using \(Y\asymp B\) (one fixed broad dyad), \(U_\theta\asymp Bq/A\), and \(\Delta=q/A\). The real center parabola depends on \(v,w,k,k'\), not \(q\), so the transverse normal coordinate \((\ell-\psi_{\rm real}(u))/\Delta\) has the same smooth factorization after normalized \(q\)-derivatives. The normal Fourier argument after \(\ell\)-Poisson is \(d\Delta/q=d/A\), independent of \(q\). In \(u\)-stationary phase the lifted \(u_* =-(a+d\beta_{\rm real})/(2d\alpha_{\rm real})\) is also independent of \(q\) before normalization; \(u_*/U_\theta\) has bounded normalized \(q\)-derivatives on its occupied support, and its quadratic parameter \(\lambda_d\asymp dB q/(K A^2)\asymp A\) varies smoothly at the dyadic \(q\)-scale. The original smooth residual arc and frequency weight also have bounded \(q/H\)-derivatives, since \(p/q\) lies in the indicated high band and \(|\beta_{\rm arc}|=O(H^{-2})\).

In the positive carrier coordinates \(v=B r/t,\ w=B r t\), \(r,t\) range over fixed compact positive intervals. The symbol has \(t\)-derivative losses \(O(\rho^{-j})\) and \(t\)-support of width \(O(\rho)\), by the same separated stationary support condition
\[
 |a/d+\beta_{\rm real}(v,w)|\lesssim \rho .
\]
The ratio derivative of \(\beta_{\rm real}\) is bounded away from zero on this branch. In contrast its fixed radial and normalized \(q/H\) derivatives have bounded norms after the indicated angular derivative factors: under common dilation of \(v,w\), \(\beta_{\rm real}\) is fixed and \(\alpha_{\rm real}\) is homogeneous of degree \(-1\), so the normalized stationary \(u\) argument varies linearly in \(r\) and is bounded on its support. The other normalized arguments are smooth bounded ratio and scale functions, as in the preceding real-strip theorem. These facts extend to the fixed-order normalized Gaussian expansion coefficients by the chain rule. They justify the angular and radial expansion used below; no nonsmooth carrier cutoff or arbitrary \(q\)-mask is substituted for \(W_q\).

## 2. Exact reciprocal carrier completion, at modulus \(m=pd\)

The real compensation in (1) is exactly
\[
 -\frac{(a+d\beta_{\rm real})^2}{4d\alpha_{\rm real}}
    =\frac{(\sqrt{kv}\,a-\sqrt{k'w}\,a')^2}{d}.
\]
Put \(m=pd>0\), \(A_m=pD,\ B_m=pD'\). By the elementary additive inverse reciprocity
\(-\overline m/q\equiv \overline q/m-1/(mq)\pmod1\) for \((m,q)=1\), expand (1) and cancel the real \(ka^2v/(dq),k'a'^2w/(dq)\) terms against those in the square. The resulting exact carrier phase is
\[
 e_m\big(\overline q(v+B_m)(w+A_m)\big)
 e\!\left(-\frac{pDD'}{dq}
           +\tau(q)\sqrt{vw}-\frac{vw}{mq}-\frac{v+w}{dq}\right),
 \qquad
 \tau(q)=-\frac{2\sqrt{kk'}\,aa'}{dq}<0.
\tag{2}
\]
At \(d\asymp A,\ a,a'\asymp d,\ q\asymp H\), \(|\tau|\asymp \rho^{-1}\).

Absorb the last three variable real terms in the carrier weight \(\Omega_q\). Complete both integer carriers modulo \(m\). This is an exact bilinear Fourier identity over a possibly composite ring, requiring only \((q,m)=1\):
\[
 \sum_{r,s\bmod m} e_m\big(\overline q(r+B_m)(s+A_m)+u r+v_1 s\big)
       =m\,e_m(-q u v_1-B_m u-A_m v_1).
\]
Indeed shift \(r,s\) by \(B_m,A_m\) and sum either variable by orthogonality; its coefficient is a unit. In particular there is **no remaining inverse of \(q\)** in the modular dual phase. Therefore (1) equals
\[
 \frac{B^2}{m}\sum_{u,v_1\in\mathbb Z}
 \widehat\Omega_q(Bu/m,Bv_1/m)
 e_m(-q u v_1-B_m u-A_m v_1)
 e(-pDD'/(dq)).
\tag{3}
\]
The \(+1\) digits are retained in \(A_m,B_m,DD'\) and in the real part of \(\Omega_q\). The \(m=pd\) modulus is a new exact completion modulus, not an approximation to \(q\).

## 3. Angular Fourier transform and its actual \(q\)-window

Use \(x=v/B=r/t,\ y=w/B=rt\). In the Fourier transform in (3), set \(U=u+p/q,\ V=v_1+p/q\). Its continuous phase is
\[
 Br\left(\tau(q)-\frac{U/t+Vt}{m}\right)-\frac{B^2r^2}{mq}.
\tag{4}
\]
Stationary or near-stationary frequencies lie on \(u,v_1<0,\ |u|,|v_1|\asymp pB\), and in a bounded positive angular ratio. Frequencies outside enlarged such ranges are arbitrarily power-small in aggregate by nonstationary integration in the original \(x,y\) variables, with derivative scale \(\gg B|\tau|\) or growing with the remoteness and normalized weight losses \(\rho^{-j}\). We use an enlarged fixed box of \(O(p^2B^2)\) dual frequencies; discarding the rest has negligible total error.

On this negative branch put \(\sigma(q)=\sqrt{UV}>0,\ t_*=\sqrt{U/V}\). The exact identity
\[
 Ut^{-1}+Vt=-\sigma\left(t_*/t+t/t_*\right)
          =-2\sigma-\sigma\frac{(t-t_*)^2}{t t_*}
\]
shows that \(\eta=(t-t_*)/\sqrt{t t_*}\) is a smooth local change of angular variable to an exactly quadratic positive phase. The angular parameter is
\(\Lambda=B\sigma/m\asymp B/\rho\), with \(\Lambda\rho^2\asymp B\rho\gg X^c\). The angular weight has support of width \(O(\rho)\) and derivative losses \(\rho^{-j}\), as noted in section 1. Use the exact one-dimensional Gaussian Fourier expansion in \(\eta\). Its leading and all retained higher coefficients have the same radial phase, a factor \(\Lambda^{-1/2}\), normalized smooth amplitudes and the additional bounded powers \((\Lambda\rho^2)^{-j}\). Taking sufficiently many terms makes the errors arbitrarily power-small uniformly in the polynomially many \(q,u,v_1\) (rescale the angular bump by \(\rho\), whose Fourier moments are bounded; expand the exact dual Gaussian as in the existing real-strip stationary proof).

The radial phase of these coefficients is
\[
                   r z(q)-\varepsilon(q) r^2,\quad
 z(q)=B\left(\tau(q)+\frac{2\sigma(q)}{m}\right),\qquad
 \varepsilon(q)=B^2/(mq).
\]
Here \(\varepsilon(q)\asymp1/(pK\rho^3)\ll1\). Radial derivatives of the normalized amplitudes are bounded as explained above. Hence radial integration by parts gives rapid decay in \(z(q)\), with all fixed \(z\)-derivatives; for fixed \(z\), the amplitudes also have bounded normalized \(q/H\) derivatives. In particular the Fourier weight on each retained term can be written
\[
 \widehat\Omega_q(Bu/m,Bv_1/m)
       =O_{\mathrm{symbol}}\!\left(\sqrt{\rho/B}\right)\,\mathcal G_q(z(q)),
\]
where \(\mathcal G_q\) is a fixed-order uniform Schwartz symbol in \(z\), and smooth in \(q/H\). This notation describes the finite sum of stationary coefficients with those bounds; it is not merely a pointwise estimate used in a signed sum. Derivatives of \(t_*\) and \(\sigma\) from the finite \(p/q\) shifts are smaller than the allowed normalized derivatives since \(|u|,|v_1|\asymp pB\).

The key monotonicity is
\[
 z'(q)\asymp B|\tau|/H\asymp 1/L,\qquad L=K\rho^3 .
\tag{5}
\]
Indeed the derivative of the negative \(1/q\) term \(\tau(q)\) is positive and of the stated size. Since \(U,V\asymp-pB\) and \(U'=V'=-p/q^2\), we have \(\sigma'=O(p/q^2)\); its contribution \(2B\sigma'/m=O(1/(\rho q^2))\) is negligible. Thus \(z(q)\) is monotone throughout the selected dyad. For each fixed \((u,v_1)\), the central \(q\)-window has length \(O(L)\); its dyadic radial-frequency tails \(|z(q)|\asymp 2^j\) lie in intervals of length \(O(2^j L)\) and have rapidly decreasing amplitude and total variation. This last variation bound follows by differentiating the smooth symbol in \(z\) and \(q/H\), using (5), or directly by the change of variable to the monotone \(z\). No hard support in an unknown near-resonance is imposed.

## 4. The signed sum across \(q\)

The only remaining rapidly oscillatory \(q\)-phase in (3), after the explicitly kept real and modular constants, is
\[
                 f(q)=-\frac{q u v_1}{p d}
                       -\frac{p DD'}{d q}.
\tag{6}
\]
The dual linear terms \(-B_m u-A_m v_1\) over \(m\) are independent of \(q\). Although the derivative of the two terms in (6) nearly cancels on the central product window, its second derivative is nonzero:
\[
                   f''(q)=-\frac{2p DD'}{d q^3},
 \qquad |f''(q)|\asymp \frac{p}{K\rho^3}=\frac p L.
\tag{7}
\]
Here \(D,D'\asymp K A^2\asymp BH\), including their finite constants, so the uniform lower and upper derivative bounds hold throughout the actual \(q\)-dyad. The angular stationary action has remained in the radial Schwartz symbol in section 3; it has no additional rapidly varying phase in the \(q\)-average. Replacing the radial integral by a nonexistent full radial saddle would give a misleading conclusion, since the radial curvature scale is \(O(1/(pL))\).

We must retain the actual coprimality \((q,m)=1\). Expand this indicator as \(\sum_{r_0\mid m,\ r_0\mid q}\mu(r_0)\). On an interval of length \(O(2^j L)\) in the \(q\)-dyad, the progression \(q=r_0 n\) has length \(O(1+2^jL/r_0)\), and its phase has second derivative comparable to \(r_0^2p/L\). The elementary van der Corput second derivative bound gives
\[
 \left|\sum_{q\in I,\ r_0\mid q} e(f(q))\right|
       \ll 2^j\sqrt{pL}+\sqrt{L/p}/r_0
\]
when \(r_0\lesssim 2^j L\); the extra endpoint term is absorbed by the first bound. For larger \(r_0\) there are \(O(1)\) terms and the trivial bound suffices. Partial summation with the actual smooth \(q\) cutoffs and the stationary symbols of section 3, followed by summing the rapidly decreasing \(j\)-layers and the divisor-many \(r_0\), gives \(O_\epsilon(X^\epsilon\sqrt{pL})\) for the normalized oscillatory sum per dual pair. Slowly varying scalar prefactors such as \(H^2/P_{\rm freq}\), the precise \(q/H\) ratio in completion and Gaussian amplitudes, and the original smooth arc frequency weight can all be included in this partial summation. Their normalized derivatives were verified in section 1; on a short \(q\)-window they are harmless.

This is signed cancellation across original rational denominators. It would **not** follow for a prime-only choice of \(q\), an arbitrary subcollection of \(q\)'s, or additional unhandled arithmetic mask. The only mask used here is the coprimality to \(pd\) needed for both exact modular completions.

Restore the carrier completion factor \(B^2/m\asymp B/(p\rho)\), the angular stationary prefactor \(\sqrt{\rho/B}\), and the \(O(p^2B^2)\) dual frequencies in the union over the dyadic \(q\) range. Per fixed \(p,d,a,k,k'\) the signed carrier-stage contribution across \(q\) is at most
\[
 \boxed{\displaystyle
 O_\epsilon\big(X^\epsilon p^{3/2}B^{5/2}\sqrt{L/\rho}\big)
    =O_\epsilon\big(X^\epsilon p^{3/2}K^{1/2}\rho B^{5/2}\big).}
\tag{8}
\]
All fixed-order stationary coefficient corrections have smaller bounded powers of \(\Lambda\rho^2\) and the same \(q\)-window and variation bounds; the preceding argument applies to each, and the negligible angular, u-Gaussian and nonstationary tails may be summed absolutely. At balance \(p=O(1)\), this is a factor \(K^{-1/2}\) smaller than multiplying the earlier per-\(q\) separated signed carrier bound \(B^{3/2}\) by \(H\) possible denominators. More generally the ratio to that per-\(q\) triangle estimate is \(p^{3/2}/(\sqrt K\,\rho)\), still a strict power saving on the stated adjacent scales when \(p\lesssim C_0\).

## 5. Restoring the broad-arc scale

For the selected branch of the exact broad arc pairing, the residual width factor is \(O(1/H^2)\), the original Jacobian is \(H^2/P_{\rm freq}\asymp H/C_0\), and four-variable angular completion using the normalized trace gives \(A^2\) up to bounded \(q/H\) ratios. The conormal Fourier factor is \(1/(\Theta Y)\asymp1/B^2\). The \(\ell\)-Poisson factor is \(\Delta/q=1/A\), and the \(u\)-Gaussian amplitude on \(d\asymp A\) is \(\asymp H/(\rho\sqrt A)\). Multiplying these common factors gives \(\asymp\sqrt A/(C_0\rho B^2)\). Their smooth normalized variation in \(q\) has already been absorbed in the signed progression estimate.

Sum (8) over \(O(A^2)\) fixed pairs \(a,d\) on this enlarged stationary range, \(O(K^2)\) choices of \(k,k'\), and the bounded positive numerator range \(1\le p\lesssim C_0\) (so \(\sum p^{3/2}\ll C_0^{5/2}\)). This yields the selected signed broad-arc contribution
\[
 \boxed{\displaystyle
 O_\epsilon\big(X^\epsilon B^3 K^{5/2}\rho^{5/2} C_0^{3/2}\big).}
\tag{9}
\]
Compared to the previous raw absolute broad-cone area estimate \(B^3K^4\rho^4\), the ratio in (9) is \(C_0^{3/2}/(K^{3/2}\rho^{3/2})\le T^{-3/2}\) on the live adjacent scales. This is an additional signed cross-center gain beyond the earlier per-denominator separated carrier argument; at balance the overall selected gain is \(T^{-3/2}\). We emphasize that this comparison is to the scale of the raw broad-arc bound, not a claim to have bounded all its remaining branches. The endpoint target is smaller still by a large power (the selected bound has ratio \(T^{7/2}\) at balance even after this gain).

The theorem concerns the broad separated smooth conormal branch at \(d\asymp A\), positive corresponding lifted labels, and \(q\)-sums with \((q,pd)=1\). The nonunit \(d\) completion, nearly diagonal carrier ratios, different \(d\)-scales, sharp and overlapping arc partitions, low/intermediate bands and the generic residual covariance are not inferred. In particular arbitrary prime denominators cannot be substituted into (8). Independent mathematical cross-check passed the composite reciprocal completion, actual smooth q selection and amplitude, short-window monotonicity, Möbius progression estimate, and outer scale restoration. Internal AI review, not human peer review.

## Appendix: exact selection in the original arc pairing

For precision, the starting selected discrete contribution can be taken to be
\[
 \sum_{1\le p\lesssim C_0}\ \sum_{\substack{q\asymp H\\(p,q)=1}}
   \vartheta(q/H)
   \sum_{\substack{\text{original labels }a,a',k,k',h,h'\\
              d=a-a'\asymp A>0,\ (d,q)=1}}
 \alpha_{\rm lab}\overline{\alpha'_{\rm lab}}\frac{hh'}P
 \int \chi((t-p/q)H^2/c)\,W(t hh'/P)e(tz)\,dt ,
\]
with a fixed nonnegative smooth dyadic cutoff \(\vartheta\), fixed smooth compact residual bump \(\chi\), and the usual original smooth label weights. The positive \(p\) range suffices for the positive frequency band; the frequency weight, which is retained as smooth, supplies the actual support. Choose \(c\) small relative to the fixed \(q/H\) dyad bounds so that all indicated reduced fractions have disjoint bump supports. The hard \(p\)-range is external to each signed \(q\)-sum.

Completing the four label variables, the centered representative of a modular residue \(d\) is exactly the physical difference on the indicated range because that range has length and height \(O(A)\ll q\). Thus placing the dyadic \(d\)-indicator and \((d,q)=1\) on this modular \(d\)-branch is the exact original selection, by Fourier inversion in the complete sum expansion; it is not a deletion of unrelated signed terms. A fixed smooth dyadic \(d\)-cutoff may likewise be retained with the \(d\) sum, and this does not affect the \(q\) variation. The selected broad separated conormal dual branch in this note is a further smooth partition of the Fourier coefficients of this selected sum, not an unjustified positive domination assertion about its complement. Lifting the \(a\)-frequency in the \(u\)-Gaussian step is ordinary Poisson summation, and the occupied positive \(a,a'\asymp d\) support is the stationary support of that branch (the lifted heights are still \(O(A)\ll q\)).

For a fixed \(d,p\) the only denominator congruence conditions just listed are exactly \((q,pd)=1\). All subsequent smooth \(q\)-dependent conormal, stationary and radial support factors stay inside the amplitude of the progression sum; none becomes an additional arithmetic restriction on \(q\). In particular the \(q\)-window is a monotone real Schwartz cutoff in \(z(q)\) from (5), not a selection of primes or remainders violating the progression argument. The modulus may be any composite coprime to \(pd\): \(h'\)-orthogonality uses the unit \(pd\), reciprocity uses exactly \(\gcd(q,m)=1\), and the reciprocal complete bilinear sum uses the unit \(\bar q\bmod m\). These are the only modular inversions in the proof. The final signed cross-\(q\) estimate refers to this actual smooth dyad contribution without claiming that an arbitrary differently signed selection of rational arcs is bounded by it.
The arc centers here have \(|t|hh'\gtrsim H\) (positive nonzero p and q~H; residual width \(O(H^{-2})\) is negligible). As in the original high-frequency chart, the smooth continuous-reference terms are negligible collectively in their original Fourier variable or by continuous k integration on the common unmasked t partition. We do not impose the discrete \((d,q)=1\) selection on continuous density integrals, nor assert a termwise cancellation with them. The theorem is a bound on the selected discrete-discrete contribution that remains in this high-frequency regime.

## 6. Retain the q-Gaussian action: further signed dual-carrier cancellation

The previous \(q\)-average used absolute values after its second derivative bound. Its stationary dual action can instead be retained and summed in one of the two **dual** carriers. This gives a third derivative saving in the same selected broad smooth separated branch. As before, it requires the complete smooth \(q\)-dyad with the coprimality to \(pd\), not a prime-only subsequence.

Write the negative dual frequencies in (3) as \(u=-U,\ v_1=-V\), with \(U,V>0\), \(U,V\asymp pB\); thus \(n=UV\). Retain one angular stationary term of section 3; its normalized radial weight is a Schwartz function of
\[
 z(q)=\frac{2B}{m}
       \left(\sqrt{(U-p/q)(V-p/q)}
                    -\frac{p\sqrt{kk'}\,aa'}{q}\right).
\]
The other scalar factors and normalized derivatives have the bounds already proved there. We spell out their needed behavior through the new stationary transform.

### Exact q quadraticization

Insert the same Möbius expansion of \((q,m)=1\); for each \(r_0\mid m\) apply Poisson to the \(q=r_0\mathbb Z\) sum. For its mode \(j\in\mathbb Z\), write \(\nu=j/r_0\) and \(N=UV+m\nu\). Since \(m/r_0\) is an integer, \(N\) is an integer (though this is not needed for the derivative bound). The phase of the \(q\) integral is exactly
\[
 f(q)-\nu q=-\frac{Nq}{m}-\frac{pDD'}{dq}.
\]
On the support of the \(z\)-window we have
\[
 \left|UV-\frac{p^2kk'a^2a'^2}{q^2}\right|
       \ll p m(1+|z(q)|),
\qquad
 |f'(q)|\ll p(1+|z(q)|).
\]
The first follows by multiplying the difference of the two square roots in \(z(q)\) by their sum \(\asymp pB\), with the finite \(p/q\) shifts negligible. The second also uses \(DD'-kk'a^2a'^2=O(KA^2)\). Hence after the rapidly decaying radial window, potentially stationary modes have \(|\nu|\lesssim pX^\epsilon\), with rapid symbol tails as \(|\nu|/p\) increases. More explicitly one may truncate first to \(|z(q)|\le X^{\epsilon_1}\) with negligible total error, and integrate the noncentral \(|\nu|\gg p(1+X^{\epsilon_1})\) terms by parts arbitrarily often in the \(L\)-scaled \(q\) variable; its derivative is then \(\gg L|\nu|\), whereas amplitude derivatives at that scale are bounded. The count of retained modes is polynomial, and noncentral tails are summable. In the retained range \(N>0,\ N\asymp p^2 B^2\).

The positive stationary point and action are
\[
 q_* = p\sqrt{DD'/N},\qquad f(q_*)-\nu q_*=-2\sqrt{DD'N}/d .
\]
In fact the entire phase has an exact quadratic change:
\[
 f(q)-\nu q+\frac{2N q_*}{m}
         =-\frac N m \frac{(q-q_*)^2}{q}.
\]
Set \(y=(q-q_*)/\sqrt{q q_*}\) and scale \(s_q=(q_*/L)y\). On the relevant \(q\asymp H\) dyad, \(q_*\asymp H\) for all the retained parameters, and this is a smooth monotone change whose Jacobian is \(dq/ds_q\asymp L\), with uniformly bounded normalized derivatives. It makes the phase exactly
\[
           -\lambda_*s_q^2,\qquad
             \lambda_*=\frac{N L^2}{m q_*}\asymp pL .
\]
This exact change is used instead of treating the q phase as an approximately quadratic Taylor polynomial. The smooth amplitude in the new \(s_q\) coordinate (after extracting its factor \(L\)) is bounded, with integrable derivatives of every fixed order, uniformly in the location of the \(z(q)\) window. Indeed \(z'(q)\asymp1/L\) there, \(dq/ds_q\asymp L\), and \(z(q)\) is monotone, so a Schwartz profile in \(z\) has \(O(1)\) weighted support in \(s_q\) even when the window center differs from \(q_*\). The fixed smooth \(q\)-cutoff and the already established \(q/H\)-smooth factors preserve these derivative bounds. Its Fourier moments of each fixed order are therefore bounded uniformly (integrate by parts in \(s_q\); shifts of the support do not affect absolute Fourier decay).

The exact Gaussian Fourier expansion now gives, after the Poisson factor \(r_0^{-1}\), the amplitude
\[
 \frac{L}{r_0\sqrt{\lambda_*}}\asymp \frac{\sqrt{L/p}}{r_0}
\]
times a finite sum of smooth stationary coefficients with extra powers \(\lambda_*^{-j_0}\), all at the same action \(-2\sqrt{DD'N}/d\). Each coefficient involves only fixed derivatives of the normalized amplitude at \(s_q=0\). The remainder in the integral is \(O_J((L/(r_0\sqrt{\lambda_*}))\lambda_*^{-J})\). Since \(\lambda_*\asymp pL\) grows by a positive power, enough terms make these errors negligible uniformly after summing the polynomially many modes and all other labels. This is valid even for \(r_0>L\): the exact Poisson integral still has the same real stationary parameter \(pL\); the factor \(1/r_0\) and the number of modes, rather than a fictitious discrete saddle, handle that progression. A stationary point lying outside the compact \(q\)-cutoff has zero retained coefficients; the same expansion uniformity controls its nonstationary tails.

### Uniform variation after the q-stationary substitution

We require a real one-variable derivative estimate in \(U\) with the new coefficients, so we verify their bounded variation rather than merely use a pointwise amplitude bound.

Let \(c_0=\sqrt{kk'}aa'/\sqrt{DD'}=1+O((BH)^{-1})\), where the \(+1\) digits remain in \(D,D'\). Evaluating the radial frequency exactly at the new stationary point gives
\[
 z(q_*)=\frac{2B}{m}
       \left(\sqrt{(U-p/q_*)(V-p/q_*)}
                  -c_0\sqrt{UV+m\nu}\right).
 \tag{10}
\]
Use the difference-of-square-roots identity, rather than differentiating two separately large terms. The finite shifts \(p/q_*\) and \(1-c_0\) contribute only \(O((\rho H)^{-1})\), with equally small normalized \(U/(pB),V/(pB)\)-derivatives. The remaining \(\sqrt{UV+m\nu}-\sqrt{UV}\) term is
\(m\nu/(\sqrt{UV+m\nu}+\sqrt{UV})\); after multiplying \(2B/m\), its size and fixed normalized derivatives are \(O(1+|\nu|/p)\), and its magnitude is bounded below by a constant times \(|\nu|/p\) for large \(|\nu|/p\), aside from the just bounded finite shifts. This uses \(m\nu/(UV)=O(X^\epsilon/B)\). Thus the stationary symbol has arbitrary decay in \(|\nu|/p\), and its normalized derivatives are bounded with the same arbitrary decay by taking sufficiently many Schwartz derivatives.

The other normalized arguments are smooth bounded functions of \(q_*/H\), \(U/(pB),V/(pB)\), the small ratios \(m\nu/(UV)\) and \(p/(q_*U),p/(q_*V)\), and the carrier angle
\[
 t_*(q_*)=\sqrt{(U-p/q_*)/(V-p/q_*)}.
\]
The sign convention \(U=-u,V=-v_1\) from this section is used here. Common radial factors and all scalar Gaussian curvature ratios are bounded in the same normalized coordinates. Derivatives in the scaled \(s_q\)-coordinate at zero preserve these properties: \(q(s_q)=q_*g(Ls_q/q_*)\), so each normalized \(q/H\)-derivative costs \(O(L/H)\), and \(L z'(q_*)\asymp1\) with all fixed higher scaled \(z\)-derivatives bounded. It follows by the chain rule and the previous angular expansion that every retained stationary coefficient has bounded derivatives in normalized \(U/(pB)\), except for at most the same \(O(\rho^{-j})\) losses in order \(j\) from the carrier ratio support. In the first derivative these losses are cancelled in total variation: at fixed \(V\), the angular stationary coefficient remains supported on a \(t_*\)-interval of width \(O(\rho)\), and \(t_*\) is uniformly monotone with derivative \(\asymp (pB)^{-1}\) there. Its \(q_*(U,V)\)-dependence only changes that derivative by polynomially small errors through \(p/q_*\). Thus the occupied \(U\) interval has length \(O(\rho pB)\), and the integral of the first derivative bound \(O((\rho pB)^{-1})\) is \(O(1)\).

The same support and derivative statement holds for differentiated stationary amplitudes. One can equivalently see it by the fixed algebraic argument composition used in the preceding real carrier Gaussian proof: the underlying normalized algebraic functions have bounded range, a bounded number of monotonicity pieces on each compact positive support, and the fixed smooth symbols have bounded derivatives. Derivatives in \(s_q\) or in the earlier scaled angular variable introduce only bounded normalized algebraic factors on the same support. Arbitrarily decaying factors in \(|\nu|/p\) absorb any fixed polynomial growth in such factors. Smooth extension to zero at support boundaries preserves the variation bound. This proves the uniform \(O(1+|\nu|/p)^{-J}\) bounded-variation estimate in \(U\) required for the following partial summation; it is not an assumption of smoothness for an arbitrary arithmetic subset of \(U\)'s.

### The signed third derivative in a dual carrier

Combine the exact \(q\)-stationary action with the remaining modular linear factors in (3). In terms of positive \(U,V\), the resulting phase (up to harmless unit factors independent of \(U\)) is
\[
           \Phi(U)=\frac{D V+D' U-2\sqrt{DD'(UV+m\nu)}}{d}.
\tag{11}
\]
The finite \(D,D'\) are unchanged. Since \(U,V\asymp pB\), \(UV+m\nu\asymp p^2B^2\), \(d\asymp A\), \(\sqrt{DD'}\asymp BH\), its third derivative has constant sign and uniform size
\[
                |\Phi'''(U)|\asymp \frac{\sqrt{DD'} V^3}
                      {d(UV+m\nu)^{5/2}}
               \asymp\frac{K\rho}{p^2 B}=:\lambda_3 .
\]
The classical third derivative estimate on an interval of length \(O(pB)\) therefore gives
\[
 \left|\sum_{U}w_*(U)e(\Phi(U))\right|
 \ll_\epsilon X^\epsilon(1+|\nu|/p)^{-J}
   \left(pB\,\lambda_3^{1/6}+(pB)^{1/2}\lambda_3^{-1/6}\right)
 \ll_\epsilon X^\epsilon(1+|\nu|/p)^{-J}
                pB\,\lambda_3^{1/6}.
\tag{12}
\]
The bounded-variation weight \(w_*\) includes the actual stationary coefficients after extracting their common scalar factors, as just verified. For clarity the elementary third derivative estimate follows by one short van der Corput difference with shift range \(\lambda_3^{-1/3}\), then the ordinary second derivative bound on the differences. This shift range is smaller than \(pB\) in the stated scales. The secondary term in (12) is smaller because \((pB)^{-1/2}\lambda_3^{-1/3}\asymp p^{1/6}B^{-1/6}(K\rho)^{-1/3}\ll1\); if the actual support is shorter, apply the bound using the larger \(pB\) interval. There is no arithmetic mask in this summed dual variable.

Summing the other dual carrier \(V\) costs \(O(pB)\). The normalized \(q\)-mode weights with \(\nu=j/r_0\) have total \(O(p r_0)\) by their arbitrary Schwartz decay in \(|\nu|/p\); this cancels the \(1/r_0\) in their stationary amplitude and restores \(O(\sqrt{pL})\) before the dual carrier saving. The divisor-many \(r_0\mid m\) cost \(X^\epsilon\). Finally restore \(B^2/m\asymp B/(p\rho)\) and the first angular stationary amplitude \(\sqrt{\rho/B}\). Relative to (8) the result has gained the factor
\(\lambda_3^{1/6}=(K\rho/(p^2 B))^{1/6}\):
\[
 \boxed{\displaystyle
 O_\epsilon\big(X^\epsilon p^{7/6} K^{2/3}\rho^{7/6} B^{7/3}\big)}
\]
for the signed reciprocal carrier plus original \(q\) sum at fixed \(p,d,a,k,k'\) in this selected sector. The common powers in this expression follow from multiplying (8) by \(\lambda_3^{1/6}\).

As in section 5 restore the broad arc factors, sum over \(O(A^2)\) labels \(a,d\), \(O(K^2)\) choices \(k,k'\), and \(\sum_{p\lesssim C_0}p^{7/6}\ll C_0^{13/6}\). Compared to the previous raw absolute broad-cone area scale, the ratio is now
\[
 \boxed{\displaystyle
 \frac{C_0^{7/6} K^{-4/3}\rho^{-4/3}}{B^{1/6}}
 \ \le\ T^{-11/6-\delta/18}}
\]
to the stated powers, using \(C_0\le \rho^{-1/3}\). This is a further signed \(T^{-1/3}\) saving at balance beyond the first cross-\(q\) result, obtained by retaining the exact stationary q-action rather than its magnitude. The full endpoint still has a large residual deficit even on this selected smooth separated sector. The arithmetic masks, dyad and numerator ranges, sign and d selections, and absence of a prime-only q restriction remain those of the appendix. Independent mathematical cross-check passed the exact q-Gaussian action, normalized stationary coefficients, variation, mode weights, third derivative bound and outer exponents. Internal AI review; the generic broad complement is open.

## 7. Two-dimensional difference stationary mechanism in the final dual carriers

This further refines the signed sum of the dual carriers after the exact \(q\)-B-process of section 6. Instead of summing (11) in one dual variable by a third derivative directly, retain a **two-dimensional stationary difference** of its homogeneous square-root phase. This provides another restricted signed saving at balance. No additional arithmetic structure is assumed, and all scalar \(q\)-stationary coefficients remain in the smooth weights whose uniformity is checked below.

### Exact dual phase and weights

At each fixed \(q\)-Poisson mode \(\nu=j/r_0\), retain the notation of §6 and put
\[
 X_c=pB,\qquad C=\frac{2\sqrt{DD'}}{d}\asymp BK\rho,\qquad
 s_0=m\nu.
\]
Here \(X_c\) denotes a carrier length, not the global counting parameter \(X\). In the relevant range \(U,V\asymp X_c\), \(|\nu|\le p X^\epsilon\) with rapid tails, we have \(|s_0|/X_c^2\ll \rho X^\epsilon/B=o(1)\). The phase (11) is exactly
\[
 f(U,V)=D V/d+D' U/d-C\sqrt{UV+s_0}. \tag{17}
\]
The terms with \(U\)- or \(V\)-linear phase are not omitted; they will cancel or contribute constants in the difference phase.

Let \(w(U/X_c,V/X_c)\) stand for a fixed retained \(q\)-stationary coefficient after extracting its scalar amplitude \(\sqrt{L/p}/r_0\) and the preceding carrier angular factor. It has fixed compact positive support in normalized \(U,V\), and rapid decay in \(|\nu|/p\) with all fixed normalized derivatives. The only possible derivative losses in these variables are \(\rho^{-j}\) in order \(j\), coming from the angular carrier ratio support of width \(O(\rho)\). This is the higher-derivative version of the BV property in §6. To justify it directly, all the normalized arguments described there remain smooth with bounded fixed-order derivatives in \(U/X_c,V/X_c\): the \(q_*/H\) radical has denominator separated from zero on the positive compact set; \(z(q_*)\) has its difference-of-roots representation (10) and polynomially bounded derivatives in \(|\nu|/p\), absorbed by its arbitrary Schwartz decay; the normal \(\eta\)-quadraticization and \(q\)-quadraticization use smooth bounded changes with \(\Lambda\rho^2\gg X^c\) and \(pL\gg X^c\), respectively. The fixed differentiated stationary coefficients are sums of derivatives of the underlying smooth symbol, normalized by the already extracted powers of \(\rho\), composed with these bounded arguments and their smooth derivatives. Thus an additional normalized \(U,V\) derivative can cost at most another \(\rho^{-1}\) in the angular argument, while radial and other scale arguments have bounded derivatives. All cutoffs are the actual smooth carrier and \(q\) supports from the preceding sections; no nonsmooth selection in \(U,V\) is imposed.

The goal is to estimate the selected dual carrier sum \(\sum w(U/X_c,V/X_c)e(f(U,V))\). We prove
\[
 \boxed{\displaystyle
 \left|\sum_{U,V}w(U/X_c,V/X_c)e(f(U,V))\right|
 \ll_\epsilon X^\epsilon (1+|\nu|/p)^{-N}
                   X_c^{31/20} C^{1/5}.}\tag{18}
\]
The decay exponent \(N\) can be arbitrarily fixed. This uses a second signed stationary transform *after* the q transform, and supersedes (12) for the same selected smooth branch.

### Short difference and its nondegenerate two-dimensional phase

Apply Cauchy in \(U\), then the ordinary short-shift van der Corput inequality to the \(V\)-sum with positive shift range \(1\le h\le H_*\), to be chosen. This gives
\[
 |S|^2\ll X_c^4/H_*+
         \frac{X_c^2}{H_*}\sum_{1\le h\le H_*}
        \left|\sum_{U,V} w_h(U/X_c,V/X_c)
                e\big(f(U,V+h)-f(U,V)\big)\right|.
 \tag{19}
\]
Here \(w_h\) is the product of the two original smooth weights at \(V+h,V\) (one conjugated), and all fixed normalized derivatives and \(\nu\)-decay obey the same type of bounds. The diagonal term uses only the uniform weight bound, with the same rapid decay recoverable. Positive supports extend smoothly by zero, so this is the usual short-shift inequality for the finite \(V\)-range; no boundary terms have been ignored.

Put \(x=U/X_c,y=V/X_c,\ \epsilon_h=h/X_c,\ \omega=s_0/X_c^2\).
Up to the constant linear term \(Dh/d\), the difference phase is precisely \(\Lambda_h F_h(x,y)\), where
\[
 \Lambda_h=C h,\qquad
 F_h(x,y)=-\frac{\sqrt{x(y+\epsilon_h)+\omega}-\sqrt{xy+\omega}}
                     {\epsilon_h}.
\]
Uniformly on compact positive ranges, for \(1\le h\le H_*\ll X_c\),
\[
 F_h(x,y)=F_0(x,y)+O_{C^j}(\epsilon_h+|\omega|),\qquad
 F_0(x,y)=-\tfrac12\sqrt{x/y},
 \tag{20}
\]
for every fixed derivative order. This follows from the integral mean-value formula in the \(y\) variable and the square-root argument bounded away from zero. In particular all estimates remain uniform down to \(h=1\); there is no singularity from the displayed difference quotient.

The limiting two-dimensional phase has gradient
\[
 J=-1/(4\sqrt{xy}),\qquad L_1=\sqrt{x}/(4y^{3/2}),
\]
and Hessian determinant \(-1/(16xy^3)\), bounded away from zero on the fixed positive box. This follows by direct differentiation. Its gradient is locally invertible and has the explicit inverse determined by \(xy=(16J^2)^{-1}\) and \(x/y=-L_1/J\). The perturbation (20) therefore has uniformly nondegenerate Hessian and smoothly invertible gradient on a finite cover of fixed small patches, once \(\epsilon_h+|\omega|\) is small, as it will be for the chosen \(H_*\). Choose a fixed smooth partition on this cover; all patch cutoffs have bounded derivatives.

### Two-dimensional Poisson and stationary action

Put \(L_h=\Lambda_h/X_c=C h/X_c\), which grows polynomially even for \(h=1\) since \(C/X_c\asymp K\rho/p\gg1\). Complete the two integer variables \(U,V\) in (19) by ordinary real Poisson. The resulting integrals, with outside scalar \(X_c^2\), have normalized phase
\[
 \Lambda_h\big(F_h(x,y)-Jx-L_1y\big),\qquad
 J=j/L_h,\ L_1=l/L_h,\quad j,l\in\mathbb Z .
\]
Only frequencies \(J<0,L_1>0\) in fixed compact signed ranges have stationary points on the enlarged positive support. Outside enlarged such ranges the normalized phase derivatives are uniformly separated from zero and grow with frequency remoteness. Repeated integration by parts gives summable negligible tails, since \(\Lambda_h\) is polynomially large and the normalized derivative losses of the symbol are only powers of \(\rho^{-1}\).

On each fixed patch the stationary point \((x_*,y_*)\) is unique whenever it exists, with uniformly invertible Hessian. Ordinary local Morse coordinates for the smooth two-dimensional phase (uniform on these compact ranges) reduce it near the point to its exact nondegenerate quadratic form plus its critical value. The quadratic signature is zero by (20). Its Fourier Gaussian expansion gives the leading amplitude \(X_c^2/\Lambda_h=X_c/L_h\), the stationary action
\[
 \Lambda_h \mathcal A_h(J,L_1),\qquad
 \mathcal A_h=F_h(x_*,y_*)-Jx_*-L_1y_*,
\]
and finitely many correction terms with the same phase and extra powers of \((\Lambda_h \rho^2)^{-1}\). For explicit uniformity, in each Morse chart the transformed amplitude has fixed compact support and all derivatives of order \(r\) bounded by \(O_r(\rho^{-r})\) with the rapid \(\nu\)-decay, because the chart and its inverse have uniformly bounded derivatives. The exact Fourier transform of the quadratic gives an expansion with error controlled by \(\Lambda_h^{-J_0}\int|\xi|^{2J_0}|\hat w(\xi)|\,d\xi\) after its leading \(\Lambda_h^{-1}\) factor. Integrating by parts in two dimensions bounds this Fourier moment by \(O_{J_0}(\rho^{-2J_0-4})\), using derivatives through order \(2J_0+4\). Hence the normalized remainder costs at most \(\rho^{-4}(\Lambda_h\rho^2)^{-J_0}\), arbitrarily power-small for enough terms because \(\Lambda_h\rho^2\gtrsim C\rho^2\asymp BK\rho^3\gg X^c\). Away from a small Morse neighborhood ordinary nonstationary integration suffices. The stationary theorem is uniform at smooth support edges: coefficients vanish naturally when the stationary point is outside the amplitude's support. The finite patch partition, polynomially many dual modes, and their remote tails do not alter the negligible aggregate error.

For the leading limiting phase \(F_0\), Euler homogeneity of degree zero gives \(\mathcal A_0=F_0(x_*,y_*)=-\tfrac12\sqrt{-L_1/J}\). By (20) and uniform smooth gradient inversion, the stationary action for \(F_h\) is \(O_{C^j}(\epsilon_h+|\omega|)\)-close to this action (for every needed fixed derivative). In particular at fixed \(L_1\) its third derivative with respect to \(J\) is of fixed sign and magnitude comparable to one: the limiting derivative is that of the nonzero constant times \((-J)^{-1/2}\) on a compact signed interval separated from zero.

### Variation of the dual stationary coefficients and their signed third derivative

The stationary coefficient, after the scalar \(X_c/L_h\) and any additional powers have been extracted, is a smooth function of the normalized carrier coordinates \(x_*,y_*\), the bounded phase parameters, the previously verified q-stationary symbol, and the normalized derivatives at the critical point. Its angular support lies in an interval of width \(O(\rho)\) in \(x_*/y_*\), because \(w_h\) is a product of the two actual carrier symbols, each with this angular-ratio support. At fixed \(L_1\) the derivative of \(x_*/y_*\) in \(J\) is uniformly separated from zero on each compact stationary patch, by the explicit leading inverse \(x_*/y_*=-L_1/J\) and the small \(C^j\) perturbation (20). Thus the \(J\)-support has width \(O(\rho)\). The normalized derivative of each stationary coefficient in \(J\) is \(O(\rho^{-1})\), since inverse gradient and normalized Hessian factors have bounded derivatives; for the correction coefficients, their derivatives of the input weight normalized by the extracted \(\rho\)-powers have the same additional derivative loss. All such bounds retain rapid \(\nu/p\)-decay. Therefore total variation in \(J\) is \(O(1)\) with this decay, on each finite patch; the smooth support cutoffs and zero extension preserve this statement. This is the two-dimensional counterpart of the checked BV arguments in the previous transformations, not an assumption about arbitrary dual arithmetic masks.

It follows that the signed sum over \(j\) for each fixed \(l\) can be estimated by the real third derivative bound, with derivative magnitude
\[
                   \lambda_{\rm dual}\asymp\Lambda_h/L_h^3
                                           =X_c/L_h^2 .
\]
If \(\lambda_{\rm dual}\ge1\), simply use the trivial \(O(L_h)\) bound, which is bounded by \(O(L_h\lambda_{\rm dual}^{1/6})\). Otherwise the classical third derivative estimate gives
\[
 O\big(L_h\lambda_{\rm dual}^{1/6}
               +L_h^{1/2}\lambda_{\rm dual}^{-1/6}\big)
       \ll L_h\lambda_{\rm dual}^{1/6}
\]
because \(L_h\ll X_c^2\). Partial summation applies uniformly by the established coefficient variation. There are \(O(L_h)\) values of \(l\), so restoring \(X_c/L_h\), and using fixed stationary expansion powers \(\le1\), bounds the full difference sum in (19) by
\[
 \boxed{\displaystyle
  O_\epsilon\big(X^\epsilon(1+|\nu|/p)^{-N}
        X_c L_h (X_c/L_h^2)^{1/6}\big)
   =O_\epsilon\big(X^\epsilon(1+|\nu|/p)^{-N}
             X_c^{1/2} C^{2/3}h^{2/3}\big).}\tag{21}
\]
Small \(h\) with no nontrivial dual derivative gain are included by the trivial bound just stated. This step retains the actual signed two-dimensional stationary action: it is not the earlier one-variable stationary estimate followed by a triangle bound over the second variable.

Insert (21) into (19) and sum \(h\):
\[
 |S|^2\ll_\epsilon X^\epsilon (1+|\nu|/p)^{-2N}
       \left(X_c^4/H_*+X_c^{5/2}C^{2/3}H_*^{2/3}\right)
\]
(after choosing decay exponents in the inputs sufficiently large). Choose \(H_*=\lfloor X_c^{9/10} C^{-2/5}\rfloor\), up to fixed constants. This is polynomially large and \(H_*/X_c\ll\rho\) in the named adjacent regime, so every preceding derivative approximation and the short-difference length condition holds. Also \(L_h\ll X_c^2\) for the retained shifts. The result is (18).

### Final scale

Relative to the raw \(X_c^2\) dual carrier count, (18) saves the factor
\[
           C^{1/5}X_c^{-9/20}
            \asymp K^{1/5}\rho^{1/5} B^{-1/4}p^{-9/20}.
\]
The signed q-Poisson amplitude and mode sum from §6 are unchanged; rapid \(\nu\)-decay makes their total \(O(\sqrt{pL})\) as before, and all actual gcd progressions have the exact same stationary phase (the nonunit-d extension applies with their changed progression steps). Consequently relative to the first cross-q carrier estimate (8), we may multiply by this stronger factor instead of the third derivative's \((K\rho/(p^2B))^{1/6}\). Sum the positive numerators \(p\lesssim C_0\), for which \(\sum p^{3/2-9/20}\ll C_0^{41/20}\); the same outside \(C_0^{-1}\) and all other scale factors in §5 apply. The resulting selected contribution, relative to the previous raw broad-cone area scale, is
\[
 \boxed{\displaystyle
 \frac{C_0^{21/20}K^{-13/10}\rho^{-13/10}}{B^{1/4}}
   \le T^{-41/20-\delta/12}.}
\]
This is a genuine further \(T^{-13/60}\) saving at balance beyond §6, obtained by the two-dimensional stationary transform of a difference phase. The raw broad-cone deficit was \(T^5\) at balance, so even this selected gain leaves a large deficit. All original smooth broad separated branch, carrier and denominator restrictions remain; no generic broad-arc or \(C_3\) endpoint claim follows. Two independent mathematical cross-checks passed the difference phase, Hessian, uniform Morse expansion, stationary action derivatives, variation, short-shift optimization and outer scale. Internal AI review, not a full endpoint proof.