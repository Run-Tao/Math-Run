# Real conormal strips: exact signed quartic and double carrier-stationary averages

2027-01-01. This is an actual signed estimate for a selected separated real conormal branch, not an endpoint-compatible broad-arc estimate. It avoids identifying real square roots with finite-field ones. It is useful mainly as a scale diagnostic: one cubic difference followed by complete Weil reaches a balanced tie at full broad width, while direct use of quartic Weyl misses even that. The subsequent signed carrier averages in §§4–5 improve this tie by a positive power on the same restricted branch; the full broad-arc problem remains open.

## 1. From the smooth conic Fourier weight to a real strip

Use the cone coordinates and exact finite digit of the conic Fourier theorem and the independently audited angular conormal parabola. Restrict here to prime \(q\asymp H\), unit \(pkk'\), the restricted \(d\ne0\) modular trace
\[
 {\cal F}_q(u,\ell)=q^{-1}\sum_{a\bmod q,\ d\ne0}e_q(J(a,d)+ua+\ell d),\qquad
 J(a,d)=\frac{(v_h-p-pk'(a-d)^2)(1+w_h/p+ka^2)}d ,
\]
with fixed signed carrier dual \(v_h=-v,w_h=w\). The fractions in this display are modular. Take a fixed compact separated conormal patch, \(w,v>0\),
\(|g|\asymp v\asymp w\), \(g=\sqrt{vwk'/k}-v\), and the normalized carrier dyad \(Y\asymp H w/q\asymp H v/q\), \(Y\lesssim\Theta\), \(Y\) polynomially large. In raw angular modular variables the graph is exactly
\[
 \ell=P_{\rm real}(u)=\alpha u^2+\beta u,\qquad
 \alpha=-\frac{v}{4kg^2}\asymp_{\rm abs}\frac1{K Y},
 \quad\beta=-\frac{\sqrt{vwk'/k}}g=O(1).
\]
This is a real quadratic polynomial. Put
\[
 U_\theta=Yq/A,\qquad \Delta=q/A \asymp K\rho .
\]
No identification of \(\alpha\) or \(\beta\) with field elements is made.

Here is the needed smooth coefficient representation. Use the exact normal inversion as in the cone sharpness proof: choose a smooth residual arc bump, extract \(\Theta^{-1}\) by the normal coordinate Fourier integral, and absorb the finite \(+1\) perturbation (all derivatives \(O(\Theta/(BH))\)) in the smooth weight, not in the modular phase. Apply the ordinary uniform angular two-dimensional stationary phase at parameter \(|\xi_4|\asymp Y\), with nondegenerate Hessian on a finite partition of fixed separated angular patches. The leading angular coefficients, and each further expansion coefficient if desired, are smooth functions of the normalized angular dual ratios and the carrier ratios, times the radial Fourier transform at
\(\eta=\xi_3+\xi_1 x_*+\xi_2 y_*+\xi_4 f(x_*,y_*)\).
Thus the leading weight has the actual prefactor \((\Theta Y)^{-1}\), and the remaining symbol has rapid decay and derivatives in \(\eta\), by radial integration by parts after the stationary action is extracted. For arbitrary fixed derivative orders this follows from the standard stationary expansion for the compact angular integrals and subsequent differentiation in the fixed radial variables. Terms lacking an angular critical point on an enlarged patch are rapidly negligible; take enough fixed expansion terms and tail derivatives as \(Y\) grows by a power. This is the same upper stationary representation underlying the sharpness lower bound; no lower bound is used here.

At fixed carriers, the level relation \(\eta=0\) is the parabola above. On the separated patch the derivative of the critical action with respect to the raw angular \(\ell\), keeping u fixed, is \((A/q)(x_*-y_*)\). This follows by differentiating the critical value (the angular-gradient derivatives vanish), using the linear change from (a,a') to (a,d). Here \(|x_*-y_*|\asymp1\): \(g/v\asymp1\) means \(cS\) is a fixed positive distance from one in the normalized level formula, whereas
\[
 cxy-L=(y-x)(cx-\rho)
\]
with \(cx-\rho\) bounded away from zero on the positive compact patch. Thus the radial mismatch is a smooth variable transverse to this real parabola. In a sufficiently enlarged patch,
\[
 \eta(u,P_{\rm real}(u)+\Delta z)
 = z\int_0^1 \Delta\,\partial_\ell\eta
        (u,P_{\rm real}(u)+s\Delta z)\,ds.
\]
For \(|z|\) in the local angular range the factor is comparable to one; normalized \(u/U_\theta,z\) derivatives of the factor are bounded (the underlying normalized angular coordinates vary with derivative \(O(1)\) in \(u/U_\theta\) and \(O(1/Y)\) in z). Other farther residual frequencies have rapidly decaying radial Fourier weight. Smooth extension and a finite patch partition therefore give the form
\[
 \frac1{\Theta Y} W(u/U_\theta,(\ell-P_{\rm real}(u))/\Delta),
\]
where \(W\) is compactly supported in the first coordinate and Schwartz in the second, with fixed derivative norms uniformly bounded. The same description with extra stationary powers applies to further expansion terms. This selected branch has no \(g\to0\) singularity; no such derivative assertion is made in the nearly diagonal carrier region.

## 2. Exact completion in \(\ell\), then real quadratic Gaussian in u

We estimate the actual weighted trace strip sum before multiplying its outside \((\Theta Y)^{-1}\):
\[
 {\cal S}=\sum_{u,\ell\in\mathbb Z}
       W(u/U_\theta,(\ell-P_{\rm real}(u))/\Delta){\cal F}_q(u,\ell).
\]
Fix a nonzero representative \(d\pmod q\) with \(|d|\le q/2\). Poisson in \(\ell\) is exact:
\[
 \sum_{\ell\in\mathbb Z}
 W(u/U_\theta,(\ell-P_{\rm real}(u))/\Delta)e_q(d\ell)
 =\Delta\sum_{r\in\mathbb Z}
 \widehat W_2(u/U_\theta,\Delta(r-d/q))
 e((d/q-r)P_{\rm real}(u)).
\]
Since \(\Delta\) is polynomially large, \(r\ne0\) terms are arbitrarily power-small with all fixed first-coordinate derivatives (their arguments have magnitude \(\gg\Delta\)). The \(r=0\) term localizes \(|d|\lesssim A X^\epsilon\), up to Schwartz tails. **No rounding of the real parabola was performed.**

For each such d the remaining u sum has real phase
\[
 e((a+d\beta)u/q+d\alpha u^2/q).
\]
Poisson in u lifts \(a\) modulo q to \(\tilde a=a-rq\in\mathbb Z\). Its normalized phase is the exact quadratic in \(z=u/U_\theta\) with stationary point
\[
 z_*=-\frac{\tilde a+d\beta}{2d\alpha U_\theta},\qquad
 L_d=|d\alpha|U_\theta\asymp \rho |d|,\qquad
 \lambda_d=|d\alpha|U_\theta^2/q\asymp |d|Y/B .
\]
At a central mode \(\tilde a\) runs over a real interval of length \(O(1+L_d)\) centered within \(O(d)\). The periodic modular phase \(J(a,d)\) is unchanged by this lift.

For \(\lambda_d\ge X^{\epsilon'}\), the exact one-dimensional Gaussian stationary expansion yields terms with leading amplitude \(U_\theta/\sqrt{\lambda_d}\), action
\(-(\tilde a+d\beta)^2/(4d\alpha q)\), and smooth weights of \((\tilde a+d\beta)/L_d\), with all bounded normalized derivative norms and the Schwartz tail in \(|d|/A\). As usual enough Taylor terms ensure negligible errors uniformly in the polynomially many modes. The same holds across the smooth angular support edge; modes outside an enlarged stationary interval have summable nonstationary errors. The first pointwise leading sum over \(\tilde a\) is thus exactly a quartic modular polynomial exponential sum with an added real quadratic:
\[
 \sum_{\tilde a\in I_d} V_d(\tilde a)
       e_q\left(J(\tilde a,d)
           -\frac{(\tilde a+d\beta)^2}{4d\alpha}\right).\tag{D1}
\]
Here \(e_q(z)\) of a real value means \(e(z/q)\), while the modular polynomial J uses any fixed integer representative of its coefficients.

## 3. A uniform signed estimate of (D1), and the balanced tie

The degree-four coefficient of J is \(-pkk'\overline d\bmod q\), a unit. It does not matter that the added quadratic coefficient in (D1) is real. The usual quartic Weyl bound for an interval of length \(L\asymp1+L_d\) holds with the unit rational leading coefficient of denominator q, uniformly in all lower coefficients:
\[
 O_\epsilon\big(X^\epsilon L(1/q+1/L+q/L^4)^{1/8}\big).
\]
A stronger elementary bound here comes from just one van der Corput difference. Use partial summation first for \(V_d\), whose normalized sup and variation are bounded. Each nonzero shift less than the interval length (which is \(\ll q\) on the effective d range) makes the modular quartic a cubic with unit leading coefficient \(-4pkk'\bar d h\). The additional real quadratic becomes a real linear twist. On a subinterval of length at most q such a twist and interval cutoff has normalized discrete Fourier l1 \(O(\log q)\), by summing its geometric progression against the q Fourier modes. Completing the cubic modulo q and applying the one-variable Weil bound gives \(O(\sqrt q\log q)\) uniformly in the real linear coefficient. The standard differencing inequality with H comparable to the interval length proves
\[
 |(\mathrm{D1})|\ll_\epsilon X^\epsilon
         \min(1+L_d,(1+L_d)^{1/2}q^{1/4}).\tag{D2}
\]
This assertion applies to every Gaussian expansion coefficient with its same phase, not only the leading term.

For large enough d that \(L_d\gtrsim1\), multiplying (D2) by the actual u-stationary amplitude and the outside \(\Delta/q=1/A\) from the first completion gives per d at most
\[
 \frac1A\cdot \frac{U_\theta}{\sqrt{\lambda_d}}\cdot
       (\rho|d|)^{1/2}q^{1/4}
 \asymp \frac{K\rho^{3/2}}A \sqrt{BY}\,q^{1/4}.
\]
Summing over \(|d|\lesssim A\) with the Schwartz decay (and absorbing arbitrary small dyadic truncation losses) costs
\[
 \boxed{|{\cal S}_{\rm stationary,large\ d}|
          \ll_\epsilon X^\epsilon K^{5/4}\rho^2 B^{3/4}\sqrt{Y}.}\tag{D3}
\]
For \(L_d\lesssim1\), the at-most-constant central count and Gaussian amplitude give a smaller contribution on the broad \(Y\asymp B\) dyads. For \(\lambda_d\lesssim X^{\epsilon'}\), use the direct smooth u integral Fourier decay with effective lifted-a length \(O(1+L_d+A/Y)\), up to subpower widening. At broad \(Y\asymp B\), this means only \(|d|\lesssim X^{\epsilon'}\), and their contribution is subpower times \(U_\theta/A\), negligible compared with strip area. These exceptional ranges are not used to assert a better intermediate-Y bound; the diagnostic is for broad \(Y\asymp B\) as stated.

The raw strip area is \(U_\theta\Delta=Y K^2\rho^2\). Thus (D3) divided by the trivial strip area is
\[
 (B/K)^{3/4}/\sqrt Y .
\]
At the fully broad balanced scale \(Y\asymp\Theta\asymp B,\ K=B^{1/3}\), this is exactly of order one. At smaller Y the ratio is worse (one may revert to the pointwise complete bound); at the largest adjacent broad dyad a factor \(\rho\) is possible but is far smaller than the required total deficit. In particular the previous all-denominator absolute-cone aggregate for \(\Theta=B\) still has target ratio \(T^{5+4\delta/3}\); even granting this selected-branch \(\rho\) gain would not establish the endpoint. Multiplying the actual Fourier coefficient prefactor \((\Theta Y)^{-1}\), and summing the carrier modes, introduces the same factors as in the original cone l1 calculation; we have not silently replaced the trace sum by the full arc estimate.

This verifies a real-curve signed mechanism and its precise obstruction in a separated branch. It neither claims a saving at the balanced top dyad nor proves the broad-arc complement. Nearly diagonal carrier ratios, non-prime denominators, the explicit \(d=0\) modular branch, sharp residual arc weights, and cross-carrier averaging are not covered. The pointwise finite-field actual-parabola bounds are not substituted for this real graph. Additional cancellation across d or carrier variables, or a better estimate of the cubic-difference average, would be necessary.

Independent mathematical cross-check of §§1–3 passed.


## 4. Signed averaging over the actual two carrier frequencies (strict broad-branch saving)

The previous pointwise Weyl tie can be surpassed on the same separated smooth branch by retaining the two carrier dual frequencies jointly. This is a genuinely signed estimate for their sum, not a strengthened pointwise bound for each fixed carrier. We take \(Y\asymp B\) (broad carrier dyad) and \(q\asymp H\) prime with \(pkk'\) a unit, as above. All normalized conormal cutoffs and amplitudes may depend smoothly on \(v/Y,w/Y\) in the separated patch. The real conormal strip representation in §1 remains smooth in these additional normalized variables: \(\alpha U_\theta\asymp\rho,\ \beta\asymp1\), with \(\alpha U_\theta/\rho,\beta\) uniformly smooth while \(|g|/v\) stays separated from zero. The exact conormal identity \(\eta=0\) on \(P_{\rm real}\) gives the transverse factorization used in §1 also with those derivatives. Thus after Poisson in \(\ell\), the normal transform is smooth in carriers as well (its last argument \(-d/A\) is independent of them).

### Exact carrier phase and support

In the u-Gaussian main expansion, with \(a=\tilde a,\ a'=a-d\) now denoting the lifted primal angular variables (not the original shape labels), the finite real quadratic compensation simplifies exactly:
\[
 -\frac{(a+d\beta)^2}{4d\alpha}
   =\frac{(\sqrt{kv}\,a-\sqrt{k'w}\,a')^2}{d}.
\]
Indeed \(\alpha=-v/(4kg^2),\ \beta=-\sqrt{vwk'/k}/g,\ g=\sqrt{vwk'/k}-v\); expand both squares to verify the identity. The modular J phase in (D1) as a function of integer v,w has bilinear coefficient \(-\overline{p d}\bmod q\), all remaining terms being linear in v,w or constant:
\[
 J(a,d)=\frac{(-v-p-pk'a'^2)(1+w/p+ka^2)}{d}\pmod q .
\]
Consequently the exact combined phase after division by q, up to a constant and real linear terms, is
\[
 e\left(\frac{\gamma v w}{q}+\tau\sqrt{v w}\right),\qquad
 \gamma\equiv-\overline{p d}\pmod q,\quad
 \tau=-\frac{2\sqrt{kk'}\,a a'}{d q}.\tag{D4}
\]
Both the modular bilinear term and the real product-radical term are kept.

On the occupied stationary support \(u_*/U_\theta\) lies in the fixed conormal patch, and the stationary equation is \(a/d=-P'_{\rm real}(u_*)\). At the exact center parabola, differentiation of the critical angular action with respect to u and \(\ell\) in the \((a,d)\) Fourier variables gives \(\partial_u\eta=(A/q)x,\ \partial_\ell\eta=(A/q)(x-y)\); hence \(P'_{\rm real}(u)=-x/(x-y)\). In the separated positive patch this yields
\[
 a/d=x/(x-y),\qquad a'/d=y/(x-y).
\]
Both absolute ratios are bounded above and below by fixed positive constants. The same holds on a sufficiently enlarged patch covering the smooth stationary-coefficient supports; it is not imposed on unrelated primal lifts. Therefore each occupied d has \(O(1+|d|)\) possible lifted a, and
\[
 |\tau|\asymp K|d|/q\asymp |d|/(B\rho^2)>0.\tag{D5}
\]

For fixed d,a the smooth carrier weight in the Gaussian expansion has size \(O(1)\) after extracting the common factor \(\asymp U_\theta/\sqrt{\lambda_d}\) for that dyad. Its derivatives of first order in normalized v or w are \(O(\rho^{-1})\): only the normalized u stationary argument
\[
 u_*/U_\theta=-(a/d+\beta(v,w))/(2\alpha(v,w)U_\theta)
\]
has this possible loss (with \(|\alpha|U_\theta\asymp\rho\)); Gaussian curvature ratios and the other normalized amplitude dependence are smooth with bounded derivatives. Fixed further expansion coefficients obey the same first-derivative assertion and retain this support. For fixed w, the support condition \(|a/d+\beta(v,w)|\lesssim\rho\) places v in an interval of length \(O(\rho Y)\), because \(\beta=-R/(R-1)\), \(R=\sqrt{wk'/(vk)}\), and
\(|\partial_{v/Y}\beta|\asymp1\) on the separated patch. Similarly, simultaneous support at the same v for two w,w′ forces \(|w-w'|\lesssim\rho Y\). Separate the sign of \(R-1\) and use the original fixed compact carrier boxes, so the monotone inverse is uniform. Hence the carrier weight has bounded total variation in v at each w, uniformly: its derivative is \(O(1/(\rho Y))\) on a set contained in an interval of length \(O(\rho Y)\). This applies also to the product of weights at w,w′. Cutoffs vanish smoothly at the enlarged patch boundary, including the stationary u support; there is no nonsmooth restriction on \((v,w)\).

### Signed carrier average

For fixed p,q,k,k′,d,a, let
\[
 S_{d,a}=\sum_{v,w\asymp Y}B(v,w)
 e\left(\gamma v w/q+\beta_1 v+\beta_2 w+\tau\sqrt{v w}\right)
\]
with the actual normalized weight just described. Apply Cauchy in v, then expand the w-pair. The diagonal costs \(O(\rho Y^3)\) in \(|S_{d,a}|^2\), because each w is supported on \(O(1+\rho Y)=O(\rho Y)\) v's, and the outside Cauchy factor is \(O(Y)\). On an off-diagonal pair put \(h=|w-w'|\); only \(1\le h\lesssim\rho Y\) occurs. The modular bilinear and other linear parts now give arbitrary linear \(v\)-twists. The remaining phase in v is \(\tau(\sqrt w-\sqrt {w'})\sqrt v\), whose second derivative has constant sign and magnitude \(\asymp|\tau|h/Y^2\). On the occupied v interval of length \(O(\rho Y)\), the classical second derivative estimate and partial summation with the established BV give
\[
 \ll \rho\sqrt{|\tau|h}+Y/\sqrt{|\tau|h}.
\]
There are \(O(Y)\) choices of the pair for each h. Summing h and taking square roots gives
\[
 \boxed{\displaystyle
 |S_{d,a}|\ll \rho^{1/2}Y^{3/2}
   +Y^{7/4}(\rho^{5/4}|\tau|^{1/4}
                     +\rho^{1/4}|\tau|^{-1/4}).}\tag{D6}
\]
No equidistribution of \(\gamma\) or of the carrier pair was assumed; the linear modular term is simply harmless to the second derivative estimate.

### Restoring completion factors and the selected branch scale

The u-Gaussian leading amplitude is \(U_\theta/\sqrt{\lambda_d}\asymp K\rho\sqrt{BY/|d|}\) for \(q\asymp H,Y\asymp B\). Extract it (the remaining normalized carrier weight has the BV verified above). The prefactor from the first \(\ell\)-completion is \(\Delta/q=1/A\). Sum (D6) over the \(O(|d|)\) occupied a per d, insert (D5), and sum \(|d|\lesssim A\) with the rapid Fourier tail in \(|d|/A\). The three terms contribute respectively
\[
 O(K\rho^2 B Y^2),\qquad
 O(K\rho^{5/2}B Y^{9/4}),\qquad
 O(K\rho^2 B Y^{9/4}),
\]
up to \(X^\epsilon\). For example the first off-diagonal term sums \(|d|^{3/4}\) to \(O(A^{7/4})\), and the second sums \(|d|^{1/4}\) to \(O(A^{5/4})\), using \(|\tau|\asymp |d|/(B\rho^2)\) before summation. These are absolute estimates only after signed carrier cancellation. Thus the total trace on the selected broad carrier branch satisfies
\[
 \boxed{\displaystyle
  \left|\sum_{v,w\asymp Y}{\cal S}(v,w)\right|
   \ll_\epsilon X^\epsilon K\rho^2 B Y^{9/4}.}\tag{D7}
\]
All actual smooth conormal symbols remain inside the v,w sum, not replaced by arbitrary bounded masks.

For \(\lambda_d\le X^{\epsilon'}\) with \(Y\asymp B\), the small-d estimate of §3 gives subpower times K per carrier and thus \(O_\epsilon(X^\epsilon K Y^2)\) after summing the carriers; this is smaller than (D7). For the remaining d choose enough Gaussian expansion terms that all errors are arbitrarily power-small globally, as \(\lambda_d\ge X^{\epsilon'}\) and all integer ranges are polynomial. Apply (D6) to each retained higher coefficient; its extra factor \(\lambda_d^{-\nu}\) is bounded by one and smoothly dependent on carrier parameters with uniform normalized derivatives, so no larger estimate is introduced. Gaussian support-edge and noncentral errors have the same smooth treatment as in §2. The further angular Fourier stationary-expansion coefficients in §1 likewise obey the same carrier-symbol bounds, with extra \(Y^{-j}\). This is why it is important that the input residual arc is smoothly cut off.

The previous absolute carrier-strip area was \(Y^2\cdot YK^2\rho^2=K^2\rho^2Y^3\). Comparing (D7) gives the factor \(B/(K Y^{3/4})\), which for \(Y\asymp B\) is \(B^{1/4}/K=T^{-1/4-4\delta/3}\), a **genuine positive power saving** on this actual branch, including balance. The outside conormal Fourier factor \((\Theta Y)^{-1}\) and other completion/arc prefactors are the same as above; hence this is a true saving relative to that branch's earlier norm estimate. However the broad full-arc requirement has deficit \(T^{5+4\delta/3}\). Even this new signed carrier gain is far too small to fill it; other carrier ratios, modular branches, nonsquarefree moduli and sharp/wide arc issues remain as stated. In particular there is no new endpoint cutoff at the much smaller \(\Theta=T^{1/2-2\delta/3}\) from this broad \(Y\asymp B\) estimate, and no global C3 claim.

Independent mathematical cross-check of §4 passed.


## 5. Signed second carrier stationary transform — stronger broad separated saving

The bound (D6) used absolute values after taking the first carrier second derivative. Keeping its stationary action improves the broad carrier gain further. This is still a selected separated branch (\(q\asymp H\) prime, unit \(pkk'\), \(d\ne0\), smooth arc), with no full broad-arc conclusion.

Consider \(S_{d,a}\) of §4 with \(Y\asymp B\), phase (D4), and the same actual conormal Gaussian coefficient. Cauchy this time in w and expand v,v′. Write \(r=v-v'\); handle either sign by conjugation and notation, so \(r>0\). The v support at each w has length \(O(\rho Y)\), so only \(r\lesssim\rho Y\) contributes. The diagonal still costs \(O(\rho Y^3)\) in \(|S_{d,a}|^2\). For an off-diagonal gap the inner w phase including the arbitrary modular linear twist is exactly
\[
 \gamma r w/q+\tau(\sqrt v-\sqrt{v-r})\sqrt w .
\]
The remaining original linear phase \(\beta_1 r\) is independent of v for fixed r and has modulus one.

Put \(\lambda_r=|\tau|r\), and separate small \(r\) with \(\lambda_r\lesssim \rho^{-2}X^\epsilon\). The inner w support has length \(O(\rho Y)\) by the same monotonicity of the stationary argument at fixed v; its weight is bounded. The number of such r is \(O(1+X^\epsilon/(\rho^2|\tau|))\), capped by \(\rho Y\) if smaller. Summing absolute counts with the outside Cauchy factor Y and the \(O(Y)\) choices of v costs
\[
 O_\epsilon\big(X^\epsilon Y^3(\rho+1/(\rho|\tau|))\big).\tag{D8}
\]
This also covers any d for which no large-r range remains.

### Stationary w with an exact quadratic change

For the other r, Poisson in w with integer \(j\), and put \(z_j=j-\gamma r/q\). In the positive coordinate \(w=Y s^2\) the phase is exactly
\[
 \tau(\sqrt v-\sqrt{v-r})\sqrt Y\,s-z_j Y s^2 .
\]
The possible stationary frequencies have the sign of \(\tau(\sqrt v-\sqrt{v-r})\) and \(|z_j|\asymp|\tau|r/Y=\lambda_r/Y\) on the enlarged compact support. There are \(O(1+\lambda_r/Y)\ll X^\epsilon\) such integers j for fixed r (uniform over v), since \(|\tau|\asymp |d|/(B\rho^2)\), \(r\lesssim \rho Y\), and \(|d|\lesssim A X^\epsilon\). Noncentral j have normalized derivative separated by \(\gg\lambda_r\) and growing with remoteness; repeated integration by parts is summable using the weight derivative losses \(\rho^{-j}\) and \(\lambda_r\rho^2\gg X^\epsilon\).

The exact stationary point and action are
\[
 w_*=\left[\frac{\tau(\sqrt v-\sqrt{v-r})}{2z_j}\right]^2,\qquad
 \frac{\tau^2(\sqrt v-\sqrt{v-r})^2}{4z_j}.\tag{D9}
\]
The exact Gaussian Fourier formula in s gives leading coefficient size \(Y/\sqrt{\lambda_r}\), a constant signature for each sign of \(z_j\), times the smooth weight at the critical point. To control all correction terms, note that at each fixed v the amplitude is supported on an s-interval of length \(O(\rho)\), with its k-th derivative \(O_k(\rho^{-k})\). Indeed its antecedent w support has width \(O(\rho Y)\) by \(|a/d+\beta(v,w)|\lesssim\rho\), and s is bounded away from zero. Translate and rescale any interval containing this support by \(\rho\); the normalized smooth weight has fixed compact support and bounded derivatives. Its Fourier moment of order \(2L\) in the original s coordinate is therefore \(O_L(\rho^{-2L})\), by Fourier scaling and Schwartz decay. Expand the exact quadratic dual Gaussian to order L in \(1/\lambda_r\). The terms have the same action (D9), a factor \(Y/\sqrt{\lambda_r}\,(\lambda_r\rho^2)^{-\nu}\), and a normalized derivative of the amplitude of order \(2\nu\) at the stationary point, \(0\le\nu<L\). The remaining absolute error is
\[
 O_L((Y/\sqrt{\lambda_r})(\lambda_r\rho^2)^{-L}).
\]
This is arbitrarily power-small on the present r-range by choosing L sufficiently large. The formula is uniform at compact support edges; when the stationary point is outside the support the retained derivatives vanish. It does not require a sharp approximation to the moving carrier support.

### BV for the second stationary coefficients as functions of v

We justify uniform bounded variation in the remaining v sum for every normalized expansion coefficient. Before the w-Gaussian the carrier weight in §4 is a finite smooth symbolic expression in the normalized arguments \(v/Y,w/Y,u_*/U_\theta,\Delta d/q\), positive/separated ratio variables such as \(\alpha U_\theta/\rho,\beta\), and bounded normalized Gaussian curvature factors. The functions of these arguments (including the normal Fourier transforms and their finite-order derivatives) have fixed bounded derivatives on the indicated compact support, and the last argument has rapid decay. The arguments themselves are algebraic rational/radical expressions of fixed degree in \((v,w)\), with denominators bounded away from zero on that support after the stated normalizations. The original conormal symbol \(W\) has already absorbed its smooth stationary-angular and radial integrations, so no algebraic assumption on \(W\) itself is required.

After applying each derivative \(\rho\,\partial_s\), the chain rule introduces only bounded algebraic factors on the same enlarged support. In particular \(u_*/U_\theta=-(a/d+\beta)/(2\alpha U_\theta)\) has possible derivative \(O(1/\rho)\), canceled by this normalizing factor; the other normalized angular and carrier coefficients have bounded derivatives, and all higher fixed normalized derivative expressions remain bounded. Smooth compact cutoffs and their derivatives are functions of the same bounded arguments. For the product of coefficients at v,v-r, treat both sets of arguments separately. The bounded factors from the Hessian inverse in the Gaussian formula are likewise rational functions of the normalized nonzero stationary coefficients. Now substitute \(w=w_*(v)\) from (D9). Every underlying normalized algebraic argument is a one-variable algebraic function of fixed degree (possibly depending on the fixed integer labels and j), with bounded range on the common enlarged support. This support may be chosen inside a fixed number of intervals defined by algebraic inequalities enforcing positivity, compact coordinate ranges and denominators bounded away from zero. On such intervals each nonconstant algebraic argument has a uniformly bounded number of monotone pieces, by the elementary one-variable semialgebraic monotonicity property (fixed degree and number of inequalities). Therefore its total variation is \(O(1)\). The chain rule for composition with the fixed smooth symbols shows that the normalized expansion coefficient has total variation \(O(1)\) in v, including the differentiated w-amplitudes normalized by \(\rho^{2\nu}\). Smooth extension by zero preserves this conclusion; no arbitrary arithmetic cutoffs are introduced. The scalar \((\lambda_r\rho^2)^{-\nu}\le1\), and Hessian ratio constants already described, cannot enlarge this variation.

### The second signed stationary sum

For fixed r,j, the function \(G_r(v)=(\sqrt v-\sqrt{v-r})^2\) has exact second derivative
\[
 G_r''(v)=\frac{r^2}{2[v(v-r)]^{3/2}}\asymp r^2/Y^3 ,
\]
since both v and v-r are comparable to Y. Thus the phase (D9) has second derivative of magnitude \(\asymp|\tau|r/Y^2=\lambda_r/Y^2\), fixed sign. Partial summation with the above normalized BV and the ordinary second derivative estimate over the v interval gives \(O(\sqrt{\lambda_r}+Y/\sqrt{\lambda_r})\) for each stationary coefficient. Multiplying by \(Y/\sqrt{\lambda_r}\), the contribution per r,j (before the outside Cauchy factor) is
\[
 O_\epsilon(X^\epsilon(Y+Y^2/(|\tau|r))).
\]
The extra expansion powers are at most one, and their fixed finite number is harmless. Sum \(O(X^\epsilon)\) possible j and the gaps \(r\lesssim\rho Y\), then restore the outside factor \(O(Y)\). This costs
\[
 O_\epsilon(X^\epsilon Y^3(\rho+1/|\tau|))
\]
in \(|S_{d,a}|^2\). Together with (D8) and the diagonal this proves
\[
 \boxed{|S_{d,a}|\ll_\epsilon X^\epsilon Y^{3/2}
            \left(\sqrt\rho+(\rho|\tau|)^{-1/2}\right).}\tag{D10}
\]
This is a signed sum both in the stationary w variable and in the remaining v variable within the pair expansion. It does not follow merely from an absolute gradient count.

### Restoring factors

Using (D5), the two terms of (D10), summed in the exact u-Gaussian amplitudes over d,a as in §4 with the factor \(\Delta/q=1/A\), yield respectively
\[
 O_\epsilon(X^\epsilon K\rho^2 B Y^2),\qquad
 O_\epsilon(X^\epsilon K\rho^{3/2} B Y^2).
\]
For the second term \((\rho|\tau|)^{-1/2}\asymp (B\rho/|d|)^{1/2}\); this cancels the \(\sqrt{|d|}\) from the number of a and the u-stationary amplitude, leaving an O(A) d sum with the Schwartz tail. Small d and noncentral u modes retain the already checked negligible broad bounds. The actual signed separated carrier trace therefore satisfies the sharper bound
\[
 \boxed{\displaystyle
  |\sum_{v,w\asymp Y}{\cal S}(v,w)|
     \ll_\epsilon X^\epsilon K\rho^{3/2} B Y^2.}\tag{D11}
\]
Compared with raw carrier area \(K^2\rho^2Y^3\), the ratio is \(B/(K\sqrt\rho\,Y)\), which at \(Y\asymp B\) is \(1/(K\sqrt\rho)=T^{-1-5\delta/6}\). The actual Fourier prefactor \((\Theta Y)^{-1}\) and completion/arc factors are unchanged. This is a stronger signed saving than (D7), including balance, but remains much smaller than the necessary broad full-arc saving. The numerous complementary branches and generic minor arcs are unresolved. As before the statements concern only this smooth unmasked separated trace branch with \(d\ne0\), unit coefficient data and prime q; no new global exponent or full major/minor-arc result.

Independent mathematical cross-check of §5 passed, including the exact stationary compensation, actual symbol support and bounded variation, small-r partition, quadratic Gaussian formula, and second v derivative. Internal AI review, not human peer review.
