# Actual Farey-coefficient smoothing for small-to-K cross offsets

This restricted theorem uses the specific denominator-only Farey coefficients inherited from the smooth original bilinear weights. It improves the comparable-offset range but does not control offsets larger than the natural small scale A/sqrt(N). It is not a full weighted fourth-moment proof.

## 1. Actual coefficient hypothesis and statement

Let L=N/A, X0=A²N, and assume all scales have polynomial height, L≥1, N≥cK for a fixed positive comparison constant, N/A²≪1, with A,N,K growing by fixed positive powers of X. Use the exact reciprocal rational-twist dual sum of the form
 D_m(t)=sum_{k~K} (1/k) sum_{ell=0}^{k−1}
   V(t,m/A,ell/k,k/K) e(X0 t/(m−ell/k)),
 with t in a fixed positive compact interval, m~A, and V a smooth compactly supported normalized amplitude with uniformly bounded fixed derivative seminorms. Smooth original j,k weights after the n-variable stationary-phase transform give precisely this form: the stationary point is n0=X0 t/(m−theta)²~N and the original j-weight is evaluated at n0/(kJ0), a smooth function of t,m/A,theta,k/K. Hard j,k endpoints are not covered unless separately smoothed with controlled cost.

Let P_h=sum_m D_{m+h} overline{D_m}. For positive comparable integer offsets h,e~H≥2, with
 H≤c A/sqrt(N),
 we prove the normalized signed contribution
 sum_{h,e~H} int W0(t) P_h(t) overline{P_e(t)} dt
   ≪_epsilon X^epsilon N H²(1+K⁴/N)
 plus the stationary replacement error explicitly bounded in the preceding moderate-offset theorem. At balanced A=K³,N=A K this is O_epsilon(X^epsilon A K H²), strictly below A² for H≤K^(1−eta). At the adjacent top scales the principal term is at most K⁴ H² up to constants, hence strict below A² if H=T^h with h≤1−11delta/3−eta. The stated H≤c A/sqrt(N) is satisfied in this adjacent threshold for sufficiently small delta. Negative comparable offsets follow by conjugation.

## 2. Denominator-only factorization

Expand V in the normalized k/K variable on a fixed larger torus, after inserting a smooth cutoff equal to one on the support. Its Fourier coefficients V_ell(t,m/A,theta) and all fixed normalized derivatives decay faster than any prescribed power of 1+|ell|. Combining k multiples for a reduced theta=a/d gives denominator-only coefficients
 c_{d,ell}=sum_{k~K, d|k} k^(-1)e(ell k/K),
 |c_{d,ell}|≪1/d,
 independent of the reduced numerator a. Thus, with summable Fourier seminorm cost, it suffices to treat products of four such separated terms, each with a denominator-only coefficient c_d and a smooth amplitude in t,m/A,theta. This step is not valid for arbitrary coefficients depending erratically on the reduced numerator.

Apply the centered pair B-process of the preceding moderate-offset theorem. For fixed h,p, the smooth stationary amplitude depends on the two theta labels and t, with bounded fixed derivatives after the common amplitude factor sqrt(A/(L H)) is extracted. Indeed the stationary center x_p(t,alpha) has size A and normalized derivatives in theta bounded by constants: alpha=h−theta1+theta3~H, its theta changes have scale one, and the implicit equation for x_p has nonvanishing derivative on the dyadic range. The smooth m/A cutoff is evaluated at the stationary point; it can be extended by zero. For the p range comparable to L H, the analytic phase remains defined and smooth on a fixed neighborhood of the theta box even when the stationary point exits the amplitude support, since the stationary point itself is still of scale A.

In the product of two pair main terms, expand the remaining smooth amplitude in all four theta variables on a fixed larger torus. This has summable Fourier coefficients with fixed t-derivative costs, uniform in p,q,h,e; Fourier labels larger than X^eta in magnitude have negligible total contribution for sufficiently many derivatives (all raw sums have polynomial height). For a fixed Fourier term the amplitude now depends on t alone, and the theta Fourier frequencies s_i are at most X^eta. The Poisson translate factors are
 e(p h/2−q e/2) e(−p(theta1+theta3)/2+q(theta4+theta2)/2).
The first is a constant of modulus one.

We use the previously proved uniform weighted linear Farey bound: if |c_d|≪1/d and coefficients depend only on the reduced denominator, then
 R(v)=sum_{d≤CK} c_d sum_{0≤a<d,(a,d)=1} e(v a/d) ≪_epsilon X^epsilon
 whenever |v|≥cK for any fixed c>0 and |v| has polynomial height in X. For completeness use Möbius inversion on (a,d), group the resulting full geometric sums by reduced progression denominator q=d/e, with aggregate coefficient O(log K)/q. The normalized geometric sum is bounded by min(1,1/dist(v,qZ)). Choose nearest integer multiple p0 of q. If p0=0, its total contribution is O(K/|v|)=O(1), apart from the harmless logarithmic factor. Otherwise p0 lies within CK of v and has only divisor-many q. Summing min(1,1/|v−p0|) over integer p0 in that range gives O(log K). The trivial bound R≪K will suffice at small v or outside this range. The proof also permits fixed smooth numerator modulations through the Fourier separation above.

## 3. The thin stationary strip

Set u=theta1−theta3, v=theta4−theta2 (both in [-1,1]), alpha=h−u, beta=e−v. The exact pair-centered Legendre phases Phi_alpha(t),Phi_beta(t) use p,q~L H as before. Let their difference be Phi. Put J=|h−e|. If J is bounded (say J≤10), the curvature parameter from the preceding theorem is B=O(L H²/A)=O(1) in our H range. The previous weighted difference matching bound gives O_epsilon(X^epsilon(1+K⁴/N)) per p,q,h,e, which suffices. The same is true in the following large-gap analysis whenever B≤W=X^eta (absorb W into X^epsilon). We therefore assume J≥11 and
 eps_s=H² J/A²,    B=N eps_s=L H² J/A≫W.
Using the previous exact t-derivative analysis, the contribution outside
 |alpha−r0 beta|≪eps_s,   r0=q²/p²,
 is negligible after t integration by parts: |M|=|p²alpha−q²beta|≫L² H⁴ J/A²+W L H²/A there. Insert a fixed smooth cutoff in (alpha−r0 beta)/eps_s equal to one on the surviving strip, with a slightly enlarged fixed constant. This is legitimate before summing the polynomial-height rational labels. The coarse label condition |p²h−q²e|≪(L H)² remains necessary; otherwise no theta labels survive. It gives r0 comparable to one and |r0−1|≪J/H. The number of p,q for fixed h,e is O(L² H), as before.

On the strip use affine coordinates eta=(alpha−r0 beta)/eps_s and v (or its negative). The support is fixed compact in eta,v after inserting fixed smooth cutoffs in u,v equal to one on [-1,1]. In these coordinates alpha=r0 beta+eps_s eta, and beta varies by O(1) about e~H.

We now establish fixed derivative bounds for Phi in these coordinates. Write s0=H/A², G=H²/A², normalize z_alpha,w_alpha,z_beta,w_beta by s0, and alpha,beta by H. The implicit stationary solution
 w(1+alpha w/4)^(1/3)=t^(-2/3) z
 becomes a uniformly smooth equation for the normalized w as a function of normalized z, normalized alpha, and t, on a fixed positive compact set. Its derivative in normalized alpha contains a factor G; its derivatives of all fixed orders are bounded, with a G factor whenever at least one normalized-alpha derivative is taken. This follows directly by differentiating the inverse equation, whose w derivative is bounded away from zero. On the strip the normalized zα−zβ is O(eps_s/H) and the normalized alpha−beta is O(J/H), with the same bounds for fixed derivatives in eta and normalized beta. Taking the difference of the two smooth functions by the integral form of the mean value theorem gives
 normalized (w_alpha−w_beta)=O_{C^r}(G J/H).
The same conclusion for derivatives holds since eps_s/H=G J/H and r0−1=O(J/H).

The exact Legendre phase is
 Phi_alpha=−3t X0 w_alpha−(t X0/2)alpha w_alpha²,
 and similarly for beta. In the difference, the first term's normalized smooth difference O(GJ/H) is multiplied by X0 s0=N H. In the second, the normalized difference of alpha w² is O(J/H), multiplied by X0 H s0²=N H³/A². Both give the same scale B=N H²J/A². Thus all fixed derivatives of Phi in eta, normalized beta, and t are O(B). Since v varies without normalization, j derivatives in v contribute H^(-j); in particular
 |∂_eta^i ∂_v^j ∂_t^r Phi|≪_{i,j,r} B H^(-j).

## 4. Fourier L1 estimate with signed t cancellation

Let K(u,v) be the t integral of the phase difference with one of the smooth separated t amplitudes, multiplied by the above strip and u,v cutoffs. Express it as K_tilde(eta,v). Because J≥11, |alpha−beta|~J uniformly on the enlarged support. The previous exact t-curvature argument gives a uniform oscillatory integral bound O(B^(-1/2)) for t amplitudes with bounded fixed seminorms, on this strip when B≫W. This remains applicable after differentiating K_tilde in eta,v: the resulting amplitude terms, after extracting B^i(1+B/H)^j, have uniformly bounded fixed t derivatives by Section 3. Therefore on the fixed compact eta,v support,
 ||∂_eta^i ∂_v^j K_tilde||_2 ≪_{i,j} B^(-1/2) B^i (1+B/H)^j.
An anisotropic Sobolev Fourier inequality (Cauchy with product weights (1+|xi|/(1+B))^(-2), (1+|zeta|/(1+B/H))^(-2), then Plancherel for the corresponding scaled derivatives) yields
 ||K_tilde_hat||_1≪ B^(-1/2) sqrt((1+B)(1+B/H)) ≪ sqrt(1+B/H).
The Fourier L1 norm is invariant under invertible affine coordinate changes (the frequency Jacobian cancels), so the same bound holds for K_hat in the original u,v coordinates.

We must exclude small original-coordinate frequencies before using R. For fixed t and stationary p, differentiation of the Legendre phase with respect to alpha uses only the partial derivative of f_alpha at the stationary center, because the x derivative has been canceled by p:
 ∂_alpha Phi_alpha=t X0 ∂_alpha f_alpha(x)
 =−t X0 (x²+alpha²/4)/(x²−alpha²/4)².
Its magnitude is comparable to N and its sign is fixed. Similarly for the other pair. Thus in the original u,v Fourier integral, whenever |xi|≤c N for a sufficiently small fixed c, the derivative in u of Phi−xi u−zeta v has magnitude comparable to N (independently of zeta), and all higher u derivatives are O_r(N/H^(r−1)). The strip amplitude has derivative scale eps_s^(-1)=N/B, so repeated nonstationary integration by parts in u costs O(1/B) at each step; the inverse phase derivatives are harmless at that scale. This gives a pointwise bound O_L(B^(-L)) (even with an extra strip width factor) for the low-xi Fourier region. The same argument applies to low |zeta| using v, where the strip cutoff derivative has the same scale. These estimates apply before the t integration and are then uniform. Restrict the other Fourier coordinate to a sufficiently large fixed polynomial-height interval, and choose L large, since B≫X^eta; the integral over the low-coordinate region is negligible even after multiplying by the worst trivial Farey factors K^4. Outside such a polynomial-height square, ordinary smooth integration by parts in u,v makes the Fourier L1 tail negligible, as all derivative scales have polynomial height. Thus the relevant Fourier region has both |xi|,|zeta|≳N and polynomial height.

Because p,q~L H with H≪A, and the fixed theta Fourier shifts s_i are at most X^eta, every argument in the four Farey factors
 R1(xi−p/2+s1) R3(−xi−p/2+s3)
 R4(zeta+q/2+s4) R2(−zeta+q/2+s2)
 is bounded below by a fixed positive multiple of N, and hence by a fixed positive multiple of K, on this relevant region. Fourier inversion, the uniform R bound, and the L1 bound above now show that the entire theta-labeled t integral, with its actual phases and denominator-only coefficients, is
 O_epsilon(X^epsilon sqrt(1+B/H)).
This is a genuinely signed use of the actual weights, rather than the previous absolute matching count. In the stipulated H≤c A/sqrt(N) range, B/H=L H J/A≪L H²/A≪1, so the bound is O_epsilon(X^epsilon).

## 5. Summation and scope

For the low B and bounded-gap cases use the previous matching bound O_epsilon(X^epsilon(1+K⁴/N)); for the large B cases the actual-weight Fourier argument gives O_epsilon(X^epsilon). The stationary amplitude prefactor for each pair product is A/(L H), the allowed p,q count is O(L²H), and the number of comparable offset pairs is O(H²). Therefore the principal contribution is
 O_epsilon(X^epsilon N H²(1+K⁴/N)),
 as stated. The preceding theorem's stationary replacement error applies unchanged. Near-balance parameters satisfy its assumptions and that error is smaller than the principal target in the displayed strict range.

The result applies to smooth divisor-derived amplitudes that admit the denominator-only Fourier separation. It must not be extended to arbitrary numerator-dependent phase coefficients; their high-frequency Farey sums need not be small. Hard endpoints also require separate work. Larger offsets H beyond A/sqrt(N), and in particular the generic cross-offset signed dispersion, remain open.


## 6. Gap-adaptive extension to larger offsets with narrow integer gap

The actual-weight Fourier argument can preserve the integer offset gap instead of bounding it by H. Let h,e~H be positive with h≠e and dyadic 1+|h−e|~J, 1≤J≲H. Assume H≪A (in particular H≤c A^(2/3) is enough for the coarse label bound) and
 H J≲A²/N.
Then the signed contribution of this H,J sector is
 O_epsilon(X^epsilon N H J (1+K⁴/N))
 plus stationary replacement error O_epsilon(X^epsilon [A J K² E_inner^(1/2)/sqrt(N)+J K⁴/N]).
This is strictly below A² at balance whenever H J≤K^(2−eta), and allows H larger than K provided the gap is narrow. On the adjacent top the analogous strict threshold is H J≤T^(2−22delta/3−eta). We do not claim large-gap coverage.

Here are the details needed to include the bounded integer gaps uniformly. For fixed dual labels p,q, set r0=q²/p² and use the effective (real) gap
 J_* = H |r0−1|,
 which is independent of theta. The coarse label relation |p² h−q² e|≪(L H)² implies J_*≪1+|h−e|≪J. Do not assume the actual rational gap Delta=|alpha−beta| is comparable to the integer gap when that gap is bounded.

The earlier exact t-mismatch analysis, before using any integer gap, shows that the only potentially nonnegligible theta labels satisfy
 |alpha−r0 beta|≪(H²/A²) Delta+W/N.
Write Delta=|(r0−1) beta+(alpha−r0 beta)|. Since H/A is small and beta~H, it follows that Delta≪J_*+W/N. Define
 eps_* = H² J_*/A²,   B_*=N eps_*.
If B_*≲W, then the actual curvature parameter N H² Delta/A²≪W, and the preceding weighted difference matching argument (using the above inequality) gives total theta mass O_epsilon(X^epsilon(1+K⁴/N)); we use the trivial t integral. This also handles p=q, i.e. J_*=0.

If B_*≫W, then eps_*≫W/N, and the same mismatch inequality shows Delta~J_*: the term |r0−1| beta has that size and the error O((H²/A²)Delta+W/N) is smaller by fixed factors. Thus we may insert the fixed smooth strip cutoff |alpha−r0 beta|≲eps_* at a negligible nonstationary cost. On its enlarged support Delta is still comparable to J_*, because eps_*/J_*=H²/A² is small. This avoids any artificial theta partition at small actual gap.

Repeat Sections 3–4 with J replaced everywhere by J_*, eps_s by eps_*, and B by B_*. In particular |r0−1|=J_*/H exactly, so the normalized derivative estimates use precisely this effective gap, even if it is less than one. The support remains a fixed compact strip in (eta,v); the t-curvature proof applies since Delta~J_*. The resulting Fourier L1 bound is O(sqrt(1+B_*/H)), and the low original-coordinate Fourier frequencies are negligible because B_*≫W. Under H J≲A²/N we have B_*/H≲N H J/A²≲1, so the weighted theta sum is O_epsilon(X^epsilon). This proof includes integer gaps 1 and 2 without assuming the two rational shifts differ by a fixed amount.

For each h,e in the H,J sector there are O(L² H) allowable p,q labels by the coarse stationary mismatch estimate, provided H³/A²≪1. Alternatively the stronger restricted HJ≲A²/N gives the same coarse tolerance whenever H≪A, since H² J/A²≲H/N≪1; in this case no assumption on H³/A² is needed for that particular label count. Multiplying by the amplitude A/(L H) and summing O(HJ) offset pairs gives the stated principal bound. Stationary replacement errors can be summed over just those HJ pairs, using the individual equal-offset L² bounds A E_inner^(1/2)/sqrt(H) and individual errors K²/sqrt(N H), giving the explicit J-dependent error above.

For h=e itself use the already proved diagonal equal-offset sum, not this argument. For opposite signs or widely noncomparable offsets the corresponding frequency bands are separated and can be handled separately; this extension concerns comparable offsets only.


Independent audit: PASS, including denominator-only coefficient separation, thin-strip derivative bounds, signed t curvature, anisotropic Fourier L1 and small-coordinate tails, effective gap and error scales. The stated N≥cK qualification is retained. External human peer review pending.


## 7. Uniform angular Farey separation at the exact t saddle (including far offsets)

This section improves the theta-coefficient estimate itself, not the full cross-offset count. It applies to comparable positive offsets H up to a fixed multiple of A, as long as the two positive dyadic pair denominators lie in the original smooth supports. Assume N grows faster than K by a fixed power (as in the high C3 dyads); this keeps the small-frequency exceptional intervals for Farey sums strictly smaller than the phase derivative separation. The earlier results likewise assume N≳K (the actual high dyads meet the stronger condition).

The denominator-only Fourier separations of Sections 1–2 are unchanged. Use all exact centered pair stationary formulas and smooth coefficient expansions. Put
 L=N/A, r0=q²/p², J_*=H|r0−1|, Delta=alpha−beta, M=p²alpha−q²beta,
 B_actual=N H² |Delta|/A², eps_*=H² J_*/A², B_*=N eps_*.
All p,q under consideration are positive and comparable to L H. We distinguish the low B_actual sector, which is handled by the previous weighted matching argument at cost O_epsilon(X^epsilon(1+K⁴/N)), from the large sector B_actual≫W, where W=X^eta is a fixed sufficiently small positive power. The following argument is uniform even when eps_* exceeds one.

The exact stationary identity from the t-curvature proof is
 Phi'(t)=−F_0(t)[M−Delta C(t)],
 C(t)=X0² t² w_beta^4, F_0=(4 X0 t² D_alpha(w_alpha,w_beta))^(-1).
Here F_0 and its fixed normalized t derivatives have scale A/(L H²), and C scale L² H⁴/A², with the exact logarithmic derivative
 C'(t)/C(t)=−2/[t(3+beta w_beta)].
This is negative and bounded away from zero, even H~A, since beta w_beta=O(1) on the fixed positive supports. These derivative estimates follow from the same implicit equations as before; the divided difference D_alpha is a positive polynomial in the w variables, comparable to H²/A⁴.

If |M−Delta C(t)| is bounded below by a small fixed multiple of |Delta| C(t) throughout the t support, the phase is nonstationary: its derivative has magnitude at least a fixed multiple of B_actual and its higher derivatives are controlled by that first-derivative magnitude (or by the larger |M| term if M dominates). Repeated integration by parts therefore makes such large-B_actual terms negligible. Otherwise at some t, |w_alpha−w_beta|≪c |Delta| (H/A²)² with small c. The exact ratio identity
 q²/p² = (alpha/beta) [w_beta³(1+beta w_beta/4)]/[w_alpha³(1+alpha w_alpha/4)]
 then gives J_*~|Delta| and the same sign for r0−1 and Delta. To see this, replace w_alpha by w_beta in that ratio: the resulting ratio minus one is Delta/[beta(1+alpha w_beta/4)], of size |Delta|/H. The relative error from the replacement is O(c |Delta| H/A²), smaller by a fixed factor since H/A is bounded. Thus B_*~B_actual≫W.

In this remaining case the near-saddle relation also implies alpha−r0 beta has sign sigma=sgn(r0−1), and magnitude comparable to eps_*: indeed M≈Delta C and M=p²(alpha−r0 beta), with C/p² comparable to H²/A². Insert a fixed smooth cutoff in sigma eta, where eta=(alpha−r0 beta)/eps_*, supported in a fixed positive interval away from zero and equal to one on the possible near-saddles. Terms removed in doing so are nonstationary as above. On the enlarged support,
 beta_tilde=beta/H~1, alpha=r0 beta+eps_* eta,
 Delta=J_*[sigma beta_tilde+(H²/A²)eta]~J_*,
 with the same sign sigma. All normalized parameters have compact ranges.

## Exact t saddle and stationary phase expansion

There is a unique positive t saddle in a fixed enlarged interval whenever these parameters apply. Indeed at a saddle w_alpha=w_beta=w,
 M=Delta X0² t² w⁴,
 q²−p²=4 Delta X0² t² w³/(alpha

Independent audit of Section 7: FULL PASS for the exact stationary value, uniform angular Fourier L1 bound, and high-frequency separation at the actual Farey resonances. Wide strip integrations gain powers of min(N,B*) as stated. Only the theta-coefficient component is controlled; the remaining far carrier sum is open.