# Joint four-variable quadratic Poisson at intermediate determinant frequencies

2027-01-01. A new unconditional signed sector in the intermediate range where no nonzero reduced rational with denominator \(\le O(H)\) is available. This completes h,h',k,k' together at fixed a,a', rather than completing h' alone and returning to the original M\"obius chart. The resulting dual near-collision uses **homogeneous rational centers without the finite +1 terms in their center**, but the exact finite contributions to the phase are retained. Only a lower part of the intermediate range is controlled; generic t remains open.

## 1. Setup and scales

Keep the centered-x determinant representation and actual smooth unfiltered label weights from the all-denominator widened-arc theorem. Write
\[
 A=T^{3-\delta},\quad B=T^3,\quad K=T^{1+4\delta/3},
 \quad \rho=A/B,\quad H=A^2K/B,\quad P\asymp C_0 H,
 \quad 1\lesssim C_0\lesssim \rho^{-1/3},\quad 0\le\delta\le1/10.
\]
For t>0 in an intermediate dyad put
\[
 U\asymp tBH,\quad V=A^2U/B,\quad \Lambda=UH,
\]
where \(U\ge c>0\), \(U\lesssim B\), and \(V\gg1\). We will use \(U\ll B^{1/7}\rho^{-4/7}C_0^{3/7}\), so \(\Lambda\) is polynomially large. The dyad can be cut off smoothly or sharply in t on a compact subinterval of \([cU/(BH),CU/(BH)]\), with constants fixed. Negative t is conjugate after reversing phases and labels.

The contribution of interest sums the exact expression
\[
\sum_{a,a',k,k',h,h'} \alpha\overline{\alpha'}
 {hh'\over P}\int W(t hh'/P)e(tz)\,dt,\qquad
 z=(1+ka^2)h'-(1+k'a'^2)h-(a-a')hh'.
\]
All six integer labels remain unmasked on their smooth positive dyadic supports. In particular \((a,a')\) are not required to be distinct. The actual occupied x coordinates
\(x=(1+ka^2)/h-a,\ x'=(1+k'a'^2)/h'-a'\)
lie in a fixed compact positive interval \(\asymp B\) on the smooth weights' supports. Extract \(H^2/P\), folding \(hh'/H^2\) into the normalized smooth weight. The dependence in \(h/H,h'/H,k/K,k'/K\) and in the normalized dyad parameter \(t BH/U\) has uniformly bounded fixed-order derivatives: \(t hh'/P\ll U/(B C_0)\lesssim1\), and all original weights are smooth on the stated compact dyads. The target is \(AKH\rho^{-1/3}\).

## 2. Exact quadratic Poisson in four variables

Fix the integers \(a,a'\), and set \(d=a-a'\). Poisson in \(h,h',k,k'\) introduces dual signs \((-n,n',m,-m')\). On critical support these are positive integers in the ranges \(n,n'\asymp U,\ m,m'\asymp V\), since the four gradient equations are exactly
\[
 n=t(D'+dh')=t h'(x'+a),\qquad
 n'=t(D-dh)=t h(x+a'),
\]
\[
 m=t a^2h',\qquad m'=t a'^2h .
\]
In the normalized four coordinates the phase \(tz\) is a quadratic polynomial. Its Hessian divided by \(\Lambda\) has bounded entries and determinant comparable to one independently of \(d\): its two off-diagonal k-h' and k'-h pairs have nonzero sizes \(t a^2 K H\asymp\Lambda\), \(t a'^2 K H\asymp\Lambda\), and the h-h' cross entry is \(O(\Lambda)\). The determinant is the square of the product of these cross pairs. Consequently the Hessian is uniformly nondegenerate, with signature (2,2), including \(d=0\). The critical point is explicit:
\[
 h'={m\over t a^2},\quad h={m'\over t a'^2},\quad
 k={n'+d m'/a'^2-t\over t a^2},\quad
 k'={n-d m/a^2-t\over t a'^2}.
\]
The stationary action including the finite terms, after subtracting the dual linear form, is exactly
\[
 {m\over a^2}-{m'\over a'^2}
  +{J\over t a^2 a'^2},\qquad
 J=n m' a^2-n'm a'^2-d m m'.\tag{1}
\]
For verification, the k-dependent linear expressions cancel \(m k-m'k'\) by the last two gradient equations. The remainder is
\(t(h'-h-dhh')-n'h'+nh\), giving (1).

The per-dual leading amplitude before restoring the outside prefactor is \(O(H^2K^2\Lambda^{-2})=O(K^2/U^2)\) times a smooth normalized weight. The first remainder is \(O(H^2K^2\Lambda^{-3})=O(K^2/(U^3 H))\). These statements hold uniformly if the critical point is outside the original support, with the leading weight evaluated as zero there. Here one may use the exact Gaussian Fourier formula for a nondegenerate quadratic: after translation to its critical point, the integral is the stationary scalar factor times integration of the test function's Fourier transform against the quadratic dual phase of size \(O(\Lambda^{-1}|\xi|^2)\). Replacing that factor by one costs \(O(\Lambda^{-1})\) times a bounded Schwartz seminorm. The eigenvalues of the normalized Hessian are bounded away from zero, ensuring all constants. This proves the stated remainder without relying on a moving support-boundary expansion. The leading normalized amplitude and its fixed-order t-dyad derivatives are bounded uniformly: the critical coordinates above and the determinant factor are smooth rational functions of \(t BH/U\), bounded with bounded derivatives in the enlarged central dual ranges. The smooth original weight is composed with these coordinates.

For noncentral dual modes (beyond sufficiently enlarged fixed ranges \(|n|,|n'|\lesssim U, |m|,|m'|\lesssim V\)), repeated normalized integration by parts applies: the largest normalized linear frequency dominates all corresponding phase derivatives (which are \(O(\Lambda)\)). A sufficiently high power yields \(O_N(H^2K^2(\Lambda+\max(H|n|,H|n'|,K|m|,K|m'|))^{-N})\), summable over all four indices. Central modes with wrong signs/ranges have zero leading support and the stated remainder. If \(U\) is bounded, positive occupied critical frequencies remain positive integers; empty ranges disappear, and the central cardinality estimate \(O(U^2V^2)\) still holds after changing absolute constants for \(U\ge c\).

## 3. Integrating t and counting the dual centers

Restore the outside prefactor \(H^2/P\asymp H/C_0\) and t-interval width \(O(U/(BH))\). A single main dual term therefore contributes at most
\[
 O\big(K^2/(B C_0 U)\big)(1+|J|H/((U/B)A^4))^{-1}.
\]
Indeed the finite part \(m/a^2-m'/a'^2\) is independent of t; in (1) the reciprocal-t phase has scaled derivative comparable to \(|J|/(t A^4)\). One integration by parts gives the displayed decay, including the boundary terms for sharp intervals (for a smooth dyad arbitrarily rapid decay is available). All t derivative norms of the leading normalized weight are bounded as above.

Define the dual label center
\[
 \mathfrak x(a,n,m)={n a^2\over m}-a .
\]
By the exact stationary equations these centers are \(x'\), \(x\) for the corresponding first and second labels and are thus in a common fixed compact positive B-sized interval. The t near-action restriction \(|J|\lesssim (U/B)A^4/H\) is precisely
\[
 |\mathfrak x(a,n,m)-\mathfrak x(a',n',m')|
 \lesssim \Delta_x:= {B\over H U},\tag{2}
\]
because \(J/(mm')=\mathfrak x-\mathfrak x'\) and \(m,m'\asymp V\). The total possible dual labels number \(O(AUV)=O(A^3U^2/B)\).

We establish a uniform deterministic bin occupancy bound in (2). For any fixed real \(x_0\asymp B\), if \(|\mathfrak x-x_0|\le C\Delta_x\), then
\[
 \left|m-{n a^2\over x_0+a}\right|
 \ll {V\Delta_x\over B}={A^2\over BH}={1\over K}.
\]
For sufficiently large X this determines at most one positive integer m for each \(a,n\). For fixed \(n\asymp U\), set \(F_n(a)=n a^2/(x_0+a)\). Uniformly on \(a\asymp A\),
\[
 F_n''(a)={2n x_0^2\over(x_0+a)^3}\asymp U/B.
\]
Count \(a\) with \(\|F_n(a)\|\ll1/K\) by a positive Fejér majorant of bandwidth \(L_0\asymp (B/U)^{1/3}\), choosing a sufficiently small fixed constant to ensure \(L_0\ll K\) and to majorize the required narrow interval. This is possible since \(K\gtrsim B^{1/3}\) and \(U\ge c\). On the proposed U-range the bandwidth grows polynomially. The standard second derivative bound for each \(1\le\ell\le L_0\) gives
\[
 \left|\sum_{a\asymp A}e(\ell F_n(a))\right|
 \ll A(\ell U/B)^{1/2}+(\ell U/B)^{-1/2}.
\]
Averaging over the Fejér coefficients gives at most
\[
 O(A/L_0+A\sqrt{L_0 U/B}+\sqrt{B/U})
 \ll A(U/B)^{1/3}.
\]
The last inequality uses \(A\gg B^{5/6}\) by a fixed power throughout the adjacent scales. Summing over the \(O(U)\) choices of n, the occupancy of every such dual interval is
\[
 \ll A U^{4/3}/B^{1/3}.\tag{3}
\]
This uses no arithmetic or distribution conjecture. The near-pair count in (2), including diagonal labels, is at most total label mass times this occupancy, namely \(O(A^4 U^{10/3}/B^{4/3})\). For near windows \(2^b\Delta_x\), partition the wider x interval into \(O(1+2^b)\) intervals of length \(\Delta_x\); those that meet the original compact positive support satisfy the same bound (3). Thus the one-step t decay sums this count over dyadic b with only \(O(\log X)\) loss, since all dual labels, J and scales have polynomial size. This is sufficient even for sharp t endpoints, without a positivity assertion.

## 4. Budget and scope

Multiply (3)'s pair count by the integrated dyad amplitude in §3. The total main term on this intermediate dyad is
\[
 \ll_\epsilon X^\epsilon{A^4 K^2 U^{7/3}\over B^{7/3} C_0}.
\]
Relative to the centered target \(AKH\rho^{-1/3}=A^3 K^2 B^{-1}\rho^{-1/3}\), the ratio is
\[
 \ll_\epsilon X^\epsilon B^{-1/3}\rho^{4/3} U^{7/3}/C_0 .
\]
Consequently all such dyads are within the target for
\[
 \boxed{U=tBH\lesssim B^{1/7}\rho^{-4/7}C_0^{3/7} .}\tag{4}
\]
At balance this is \(T^{3/7}\) growing by a genuine power beyond bounded U. For a uniform threshold over all outer dyads, \(C_0\gtrsim1\) permits \(T^{3/7+4\delta/7}\). A sufficiently small fixed power margin in (4) gives strict saving in the main-term ratio.

The total stationary remainder from the \(O(A^2 U^2V^2)\) central dual choices, with outside factors restored, is
\[
 O(A^2V^2K^2/(B C_0 H)).
\]
Its ratio to the target is \(O(\rho^{4/3}U^2/(C_0K))\), which on (4) is \(\ll B^{2/7} \rho^{4/21} C_0^{-1/7}/K\ll B^{-1/21}\). Noncentral tails are smaller by choosing enough integrations by parts. Logarithmically many t dyads remain subpower.

All statements concern only the unmasked signed discrete-discrete contribution of these exact intermediate t intervals. The continuous reference at the corresponding original frequencies and its subtraction are separate; no termwise transfer of labels or minor-arc claim. In particular (4) falls far below the full intermediate range \(U\asymp B\). This is not a global covariance or C3 bound.

Independent mathematical cross-check passed §§1–6 including the full stationary expansion, curvature count, nonzero frequency completion and sharp-endpoint bounded variation. The final signed cutoff in §6 supersedes the earlier estimates, without controlling general intermediate frequencies.


## 5. Sharper aggregate dual count by curvature in the denominator — replaces §3's max-bin bound

The near-pair estimate can be improved to its natural leading density scale without an arithmetic conjecture. Fix \(a,a',n,n'\) with nonzero gap \(|d|=|a-a'|\asymp G\), \(1\le G\lesssim A\), and \(n,n'\asymp U\). For a dual pair in (2), the second denominator satisfies
\[
 |m'-F(m)|\ll1/K,\qquad
 F(m)={n'a'^2m\over n a^2-dm}.
\]
Indeed \(n a^2/m-a=\mathfrak x\asymp B\), so the denominator equals \(m(\mathfrak x+a')\asymp U A^2>0\); solving for \(m'\) at the common x center and perturbing x by \(O(B/(HU))\) changes \(m'\) by \(O(V/(HU))=O(1/K)\) as before. Restrict m to its dyad and the interval where its positive x center has the requisite fixed B-size; the denominator remains comparable throughout that interval.

Put \(c=n'a'^2,\ q=n a^2\), both \(\asymp U A^2\). The exact second derivative of \(F(m)=c m/(q-dm)\) is
\[
 F''(m)={2c q d\over(q-dm)^3}\asymp_{\rm sign} G/(U A^2).
\]
The sign is fixed (equal to that of d); absolute magnitudes have uniform comparison constants. A positive Fejér majorant of bandwidth \(\asymp K\), with a sufficiently small fixed width constant, and the usual second derivative estimate yield, for each fixed four-tuple,
\[
 \#\{m,m'\hbox{ satisfying (2)}\}
 \ll {V\over K}+V\sqrt{\frac{KG}{U A^2}}+\sqrt{\frac{UA^2}{GK}}
 ={V\over K}+\rho\sqrt{K G U}+A\sqrt{U/(GK)}.\tag{5}
\]
The last term uses the averaged sum of \(\ell^{-1/2}\) over the Fejér bandwidth, so includes the factor \(K^{-1/2}\). For the small dyadic gap d no approximation of d by G in the phase is used. At large X the narrow window supplies at most one \(m'\) per m. If the near-action window is enlarged by \(Y\ge1\), \(m'\) is within \(O(Y/K)\) of the same F(m), since the compared dual centers stay in the fixed positive B-sized support. For \(Y\le c K\) use bandwidth \(\asymp K/Y\); the three terms in (5) grow by factors at most \(Y,1,\sqrt Y\), respectively, and O(1) choices of \(m'\) suffice. For \(Y\gtrsim K\), the trivial \(O(V(1+Y/K))\) bound is at most \(Y\) times the first term. Thus the enlarged near count is bounded by \(O(Y)\) times (5). This justifies sharp t endpoints and the same logarithmic shell sum.

There are \(O(AG)\) ordered a,a' in the nonzero dyadic gap, and \(O(U^2)\) choices of \(n,n'\); summing the geometric gap dyads up to \(A\), (5) gives the total near count
\[
 \ll_\epsilon X^\epsilon\left(
 {A^4U^3\over BK}
 + A^{5/2}\rho\sqrt K\, U^{5/2}
 + A^{5/2}U^{5/2}/\sqrt K\right).
\]
For \(d=0\) assign merely one \(m'\) per fixed \(a,n,n',m\), giving \(O(AU^2V)=O(A^3 U^3/B)\); enlarged windows cost the same \(O(Y)\) factor. These estimates include recurrent and diagonal cases and require no masks.

Multiply by \(K^2/(B C_0 U)\) and divide by the centered target \(A K H\rho^{-1/3}\). The resulting four ratios are
\[
 {\rho^{4/3}U^2\over K C_0},\qquad
 {\rho^{4/3}\sqrt{K/A}\,U^{3/2}\over C_0},\qquad
 {\rho^{1/3}U^{3/2}\over C_0\sqrt{AK}},\qquad
 {\rho^{1/3}U^2\over B C_0}.\tag{6}
\]
Use the larger uniform cutoff
\[
 \boxed{U\lesssim \sqrt K\,\rho^{-2/3} C_0^{1/2}.}\tag{7}
\]
The first ratio in (6) is now at most a fixed constant. At the limiting U, the second reduces to \(\rho^{1/3}K^{5/4}A^{-1/2}C_0^{-1/4}\), whose T-exponent is at most \(-1/4+11\delta/6<0\); the third is \(K^{1/4}\rho^{-2/3}A^{-1/2}C_0^{-1/4}\), with exponent at most \(-5/4+3\delta/2<0\); the fourth is \(K/(B\rho)\ll T^{-2+7\delta/3}\). This verifies every inequality uniformly for \(0\le\delta\le1/10\). The exact stationary remainder ratio from §4 equals the first ratio in (6), so it remains endpoint-compatible as well (take a small fixed power margin if strict saving is desired). This stronger curvature bound replaces (4), not an additional restriction. In particular the dyad range reaches \(U=tBH\lesssim T^{1/2+(4/3)\delta} C_0^{1/2}\) (at balance \(T^{1/2}\)). It still leaves most of the intermediate range open.

Independent review passed this stronger §5. The earlier §§1–4 received full independent arithmetic PASS. Arithmetic further notes that the unmasked common t-partition for continuous terms was independently verified: for these \(U\ge c\) dyads the continuous-k integral is negligible by nonstationary normalized derivative \(tBH^2\asymp UH\gg1\); this transfer may be combined with the existing separate centered-reference proof, without imposing label-dependent masks.


## 6. Signed removal of the near-pair density term by a second denominator Poisson

The leading term \(V/K\) of (5) is a *positive near-count* density term. It need not be paid in the signed determinant integral. We can remove it by Poisson in the fourth dual denominator \(m'\) and a reciprocal change of the t integration variable, retaining the exact phases. This genuinely uses a nonzero dual frequency, unlike dropping a positive density term by fiat. The following supersedes (7) on the same intermediate sector.

Put \(t_0=U/(BH)\), \(\Lambda=UH\), and \(V=A^2U/B\). Before applying the near-count bound, expand the exact Gaussian integral of §2 one order farther. Its stationary action is unchanged and the normalized integral is a finite sum of differential operators of orders \(0,2,\ldots,2(L-1)\) on the original scaled weight at the critical point, multiplied by \(\Lambda^{-2-\nu}\) for \(0\le\nu<L\), with uniform remainder \(O(\Lambda^{-2-L})\). This follows by Taylor expanding the exact Gaussian dual phase inside the absolutely convergent Schwartz Fourier integral used in §2. Its coefficients depend smoothly on the normalized Hessian, whose inverse is uniformly bounded. Thus every expansion weight \(W_\nu\), after restoring \(H^2K^2\), has all fixed-order derivatives bounded uniformly in the normalized \(t/t_0,n/U,n'/U,m/V,m'/V\) coordinates (at fixed \(a,a'\)); it is supported in an enlarged fixed central region and vanishes unless the critical point is in the smooth label support. Enlarge the normalized dual cutoffs smoothly if needed. Choose \(L=2\), or any larger fixed integer. The individual terms in the exact integration-sum problem have prefactor \(K^2/U^2\cdot H^2/P\cdot\Lambda^{-\nu}\) and phase (1). We bound the two main expansion terms by the same signed argument; any extra \(\Lambda^{-\nu}\le1\) is harmless.

For fixed \(a,a',n,n'\) and \(m\sim V\) on its occupied positive x support, put
\[
 L_m={n a^2-dm\over a^2a'^2}\asymp U/A^2>0,\qquad
 F(m)={n'm\over a^2 L_m}={n'a'^2m\over n a^2-dm}.
\]
The exact action (1) is
\[
 e(m/a^2)\,e\big(m'(L_m/t-1/a'^2)\big)\,e(-n'm/(a^2t)).
\]
Poisson in \(m'\), for each fixed t and other labels, yields
\[
 V\sum_{j\in\mathbb Z}
 \widehat W_\nu\big(t/t_0,n/U,n'/U,m/V,\,V(j+1/a'^2-L_m/t)\big),
\]
where the transform is in \(m'/V\) only and is uniformly Schwartz in its last argument, including any fixed derivatives of the other normalized parameters. This is an exact smooth completion, not an arithmetic mask substitution. On the positive t dyad \(L_m/t\asymp BH/A^2=K\). All j outside a fixed enlarged positive interval \(j\asymp K\) contribute arbitrarily power-small tails by Schwartz decay, since the last argument then has magnitude \(\gg V(K+|j|)\). In particular there is **no zero Fourier frequency** in the main completion.

For central j make the exact substitution
\[
 y=V(j+1/a'^2-L_m/t),\qquad
 t={L_m\over j+1/a'^2-y/V}.
\]
On the actual t interval this is monotone and \(V\,dt/dy=t^2/L_m\asymp t_0/K\). The remaining exponential becomes
\[
 e(-jF(m))\,e\big(m/a^2-F(m)/a'^2+(F(m)/V)y\big).\tag{8}
\]
The latter factor is part of the smooth weight. Explicitly, factor \(t_0/K\) from the integration and define
\[
 B_\nu(m,j)=\int_{y_-(m)}^{y_+(m)}
 {K t(m,y)^2\over t_0 L_m}\,
 \widehat W_\nu(t/t_0,n/U,n'/U,m/V,y)
 e\big(m/a^2-F(m)/a'^2+F(m)y/V\big)\,dy ,
\]
where \(y_\pm(m)=V(j+1/a'^2-L_m/t_\pm)\) for the two t endpoints \(t_\pm\asymp t_0\). For smooth t cutoffs include them in \(W_\nu\); sharp endpoints are allowed as written. Restrict to a fixed enlarged interval in \(m/V\) where \(L_m\asymp U/A^2>0\), using a smooth cutoff of the positive dual x center that is one on the original support. Such a cutoff has uniformly bounded normalized derivatives, since \(\mathfrak x=n a^2/m-a\) is smooth and monotone there. Thus it introduces no extra label restriction on a nonzero leading weight.

The weight \(B_\nu(m,j)\) is bounded and has total variation \(O(1)\) on the fixed enlarged m interval, uniformly in all other labels. Here are the details, also for sharp t:
- \(V|L_m'|/L_m\ll |d|/B\ll1\), hence \(V|\partial_m t|/t_0=O(1)\) at fixed y on the actual integration domain. The smooth Jacobian factor \(K t^2/(t_0 L_m)\) is \(O(1)\) with derivative \(O(1/V)\).
- \(F(m)\asymp V\) and \(F'(m)=O(1)\) on this support; \(V/A^2\asymp U/B\lesssim1\). Thus the derivative in m of the finite-phase factor in (8) is \(O((1+|y|)/V)\).
- The Schwartz integrand consequently has absolute size \(O_N((1+|y|)^{-N})\), and its m derivative at fixed y is \(O_N(V^{-1}(1+|y|)^{-N})\) for arbitrarily large fixed N. Integrate this over y and an m interval of length \(O(V)\).
- The moving boundary contributions to total variation have size bounded by \(\int |y_\pm'(m)|(1+|y_\pm(m)|)^{-N}dm\). Each \(y_\pm\) is affine in m and either monotone or constant, since \(L_m\) is affine. This integral is bounded by the full integrable Schwartz majorant on the line, or zero in the constant case. The original smooth cutoff in m has bounded variation as well.

This proves uniform BV without introducing sharp m-frequency masks. In particular it also handles the cases where a Poisson frequency enters or exits the actual t interval.

For \(d\ne0\), the second derivative of \(F\) is exactly the one computed in §5, \(|F''|\asymp G/(UA^2)\) with fixed sign. Apply ordinary partial summation in the m interval to \(B_\nu(m,j)e(-jF(m))\). For each \(j\asymp K\), the second derivative estimate is uniform on its subintervals and gives
\[
 \left|\sum_{m\sim V} B_\nu(m,j)e(-jF(m))\right|
 \ll_\epsilon X^\epsilon\left(\rho\sqrt{K G U}
                         + A\sqrt{U/(GK)}\right).\tag{9}
\]
Summing over \(O(K)\) such j cancels the prefactor \(1/K\) in \(t_0/K\). Restoring all outside factors gives precisely \(K^2/(B C_0 U)\) times the right side of (9), summed over \(a,a',n,n'\). **The \(V/K\) term of (5) is absent.** This follows from the exact nonzero j-frequency and the signed sum in m, not a comparison of signed integrals to Fejér counts. For \(d=0\) continue to use the actual near-count bound in §5, including enlarged t shells; no false curved estimate is needed.

The aggregate normalized ratios are now only the second, third and fourth terms of (6):
\[
 {\rho^{4/3}\sqrt{K/A}\,U^{3/2}\over C_0},\qquad
 {\rho^{1/3}U^{3/2}\over C_0\sqrt{AK}},\qquad
 {\rho^{1/3}U^2\over B C_0}.\tag{10}
\]
At the new cutoff
\[
 \boxed{ U=tBH \lesssim C_0^{2/3}(A/K)^{1/3}\rho^{-8/9}
       =T^{2/3+\delta/9} C_0^{2/3} , }\tag{11}
\]
the first of (10) is at most a fixed constant. The second becomes \(1/(K\rho)\ll T^{-1}\). The third is \(C_0^{1/3}(A/K)^{2/3}\rho^{-13/9}/B\ll T^{-5/3}\), using \(C_0\lesssim\rho^{-1/3}\). These hold uniformly on all adjacent boxes. The dyad remains far below \(U\asymp B\). After the order-two stationary expansion the remaining absolute error ratio is the earlier \(\rho^{4/3}U^2/(C_0K)\) divided by an extra \(\Lambda=UH\), namely \(O(\rho^{4/3}U/(C_0 K H))\), power-small even for all \(U\lesssim B\). Higher expansion terms proved by the same signed argument are smaller by powers \(\Lambda^{-\nu}\). All original noncentral tails, and the new \(m'\)-Poisson tails in j, are negligible by high smooth decay.

Thus (11) genuinely enlarges the intermediate signed sector to \(T^{2/3}\) at balance, with small fixed power margin for strict saving. It is available for sharp t intervals by the BV argument. As with the preceding sections, no nonzero rational neighborhood needs to be assumed in this intermediate t range, and the exact unmasked common t partition is compatible with the previously audited nonstationary continuous-reference deletion. Still no estimate for the broad remaining intermediate t range or the global C3 endpoint.

Independent mathematical cross-check passed §§1–6 including the full stationary expansion, curvature count, nonzero frequency completion and sharp-endpoint bounded variation. The final signed cutoff in §6 supersedes the earlier estimates, without controlling general intermediate frequencies.
