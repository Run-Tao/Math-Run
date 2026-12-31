# Signed comparable moderate-offset sector of the reciprocal fourth moment

This is a restricted signed estimate for the full rational-twist reciprocal fourth moment. It treats two pair offsets of magnitude H with H up to K^(2/3) at the balanced scales. It does not treat large separated offsets. Smooth weights are assumed throughout.

## 1. Statement

Use balanced scales A=K³ (up to fixed constants), N=A K, X0=A²N, with K growing by a fixed positive power of X. Let
 D_m(t)=sum_{theta} b_{m,theta}(t)e(X0 t/(m−theta)), P_h(t)=sum_m D_{m+h}(t) overline{D_m(t)},
 as in the equal-offset theorem. The theta labels are reduced rationals in [0,1), denominators at most C K. The coefficients are compactly supported in the normalized m/A variable and smooth in m/A,t on a fixed compact positive t interval, with any fixed finite list of normalized derivatives bounded by a constant times 1/denom(theta). These are the smooth reciprocal stationary weights, with original modulations included at their seminorm cost.

Let H≥2 and H≤C K^(2/3). For positive integer h,e in a fixed comparable H range, the signed contribution
 sum_{h,e~H} int W_0(t) P_h(t) overline{P_e(t)} dt
 has absolute value O_epsilon(X^epsilon A K H²). The same holds for both negative offsets by conjugation. Here W_0 is smooth compactly supported in the fixed positive interval. At H≤K^(2/3), the exponent bound is A K^(7/3)=A² K^(-2/3), strictly smaller than the full diagonal target A². Fixed bounded offsets may also be handled by the earlier equal-offset/Cauchy estimates. Hard endpoint smoothing is not supplied by this theorem.

## 2. Difference measures on rational labels

For each reduced theta=a/d put an absolute weight 1/d. The difference measure theta1−theta2 has support in rational numbers u in [-1,1] with reduced denominator b≤C K². Its mass at each such u is O_epsilon(X^epsilon/b).

Proof: for fixed source denominators d1,d2 and L=lcm(d1,d2), the congruence for a given numerator difference over L has at most d1 d2/L solutions by surjectivity of the linear map (a1,a2)↦a1 L/d1−a2 L/d2 modulo L. The source weights give O(1/L). If u has denominator b, only L multiples of b occur, and the number of denominator choices for given L is divisor-many. Summing 1/L over those multiples gives O_epsilon(X^epsilon/b). The endpoint and exact real (rather than mod one) restrictions only reduce the count, up to fixed endpoint factors.

Consequently the total squared atomic weights of the difference measure are O_epsilon(X^epsilon), by summing O(b) rationals of each denominator b times b^(-2). Distinct rational differences are spaced at least c K^(-4). Hence, for any real affine map u↦a u+b0 with |a| bounded above and below by positive constants, the weighted number of pairs of rational differences satisfying |a u+b0−v|≤W K^(-4) is O_epsilon(X^epsilon(1+W)): each u matches O(1+W) v, and conversely, and Cauchy (or 2ab≤a²+b²) with the squared atomic masses proves the bound.

## 3. Pair-centered B-process

For one offset h~H and theta labels theta1,theta3 in D_{m+h} overline{D_m}, define
 alpha=h−theta1+theta3,    x=m+h/2−(theta1+theta3)/2.
Then alpha~H is positive and the exact reciprocal difference equals
 f_alpha(x)=1/(x+alpha/2)−1/(x−alpha/2)=−alpha/(x²−alpha²/4).
The x variable lies on an integer translate; x,x±alpha/2~A. On the whole support f_alpha'~H/A³ is positive and f_alpha''~−H/A⁴ is negative with uniform normalized derivative bounds, since H≪A.

Apply Poisson in m (equivalently the translated integer x), at each positive normalized t. The large stationary parameter in x/A is Lambda=N H, and relevant integer dual labels p satisfy p~K H. The stationary point x_p(t) is the unique solution
 p=t X0 f_alpha'(x).
The standard smooth one-dimensional stationary phase formula gives
 P_h(t)=sqrt(A/(K H)) sum_{theta1,theta3} sum_{p~KH}
       c_{alpha,p,h,theta}(t) e(Phi_{alpha,p}(t)+constant_shift)
       + Err_h(t),
 where Phi_{alpha,p}=t X0 f_alpha(x_p)−p x_p, the constant shift is the harmless phase from the translated grid, and the coefficients have any fixed t derivatives bounded by O(1/(denom(theta1)denom(theta3))). The normalized amplitude is smooth in t because the stationary point varies smoothly with t and |d^r x_p/dt^r|≪_r A. The amplitude is extended by zero when the stationary point leaves its smooth compact support. All nonstationary labels outside a fixed comparable KH interval have negligible contribution by repeated integration by parts. The scale sqrt(A/(K H)) is A Lambda^(-1/2). The uniform leading stationary error per label and theta pair is O(A Lambda^(-3/2)) times the pair weight (standard parameter-dependent stationary expansion); summing O(KH) labels and total theta-pair weight O(K²) gives
 |Err_h(t)| ≪ K^(3/2)/(sqrt(A H)) + negligible = O(H^(-1/2))
 on balanced scales. One may use slightly larger smooth dyadic supports to keep the stationary and nonstationary regimes uniform.

The earlier equal-offset band-overlap theorem gives ||P_h||_2≪_epsilon X^epsilon A/sqrt(H) for h~H. Therefore replacing all these P_h by their leading forms within the H-block changes its squared integral by at most O_epsilon(X^epsilon A H) (and smaller O(H)), by the triangle inequality in L²:
 sum_h ||Err_h||_2≪sqrt(H), sum_h||P_h||_2≪X^epsilon A sqrt(H).
This is smaller than the claimed A K H² bound.

## 4. Signed t integral and its arithmetic restriction

For a second offset e~H with beta=e−theta4+theta2 and dual label q~K H, use the analogous stationary Legendre phase. Set at each t
 w_alpha=alpha/(x_p²−alpha²/4),    w_beta=beta/(y_q²−beta²/4),
 z_alpha=(p² alpha/(4 X0²))^(1/3),   z_beta=(q² beta/(4 X0²))^(1/3).
The stationary equation gives exactly
 p² alpha/(4 X0²)=t² w_alpha³(1+alpha w_alpha/4)
 and the analogous identity for beta,q. Since alpha,beta~H, w,z~H/A² and H/A is small, the implicit equation for w gives, with all fixed t derivatives uniform on the positive compact interval,
 w_alpha=t^(-2/3) z_alpha+O_{C^r}(H³/A⁴),
 and similarly for beta. This follows by applying the analytic inverse of w↦w(1+alpha w/4)^(1/3), whose first derivative is bounded away from zero; the error and its t derivatives are O(alpha z_alpha²).

By differentiating the stationary Legendre phase, its t derivative is X0 f_alpha(x_p)=−X0 w_alpha. Consequently the t derivative of the difference phase is
 X0 t^(-2/3)(z_beta−z_alpha)+O_{C^r}(K H³/A).
If M=p² alpha−q² beta, the mean value theorem for the cube shows
 X0 |z_beta−z_alpha| comparable to |M| A/(K H²).
Choose W=X^eta small power. If
 |M|>C [K² H⁵/A²+ W K H²/A]
 for sufficiently large fixed C, the leading phase derivative dominates its error and has magnitude at least a constant times W throughout the t support. All its higher derivatives are bounded by a constant times the leading magnitude, by the same expansion. Repeated integration by parts in t then gives O_L(W^(-L)) times the coefficient weights. Summing the polynomial-height label ranges makes these omitted terms negligible. This is the signed step; we do not replace the t integral by the unsigned absolute reciprocal count.

For the surviving labels divide the displayed bound for M by p²~K² H². Writing u=theta1−theta3 and v=theta4−theta2, the condition is
 |(h−u)−(q/p)²(e−v)| ≪ H³/A²+W/(A K).
Because H≤C K^(2/3) and A~K³, the right side is O(W K^(-4)). The difference-measure matching estimate of Section 2 therefore bounds the total theta-quartet weight for each fixed h,e,p,q by O_epsilon(X^epsilon W). Absorb W by taking eta sufficiently small in terms of epsilon.

There is also a necessary coarser integer-label condition, obtained from |u|,|v|≤1:
 |p² h−q² e| ≪ (K H)².
For fixed h,e~H and p~K H, the q values lie in intervals of total length O(K), since the derivative of q² e on the allowed positive q range has size comparable to K H². Thus the number of p,q pairs that can survive is O(K² H).

## 5. Summation

For each h,e~H the product stationary amplitude has prefactor A/(K H). The surviving p,q labels number O(K² H), and their theta weights total O_epsilon(X^epsilon) per pair; the remaining t integral is bounded trivially by those weights. The number of integer h,e pairs is O(H²). Their total contribution is therefore
 O_epsilon(X^epsilon [A/(K H)] (K² H) H²)=O_epsilon(X^epsilon A K H²).
The stationary replacement errors and all nonstationary parts were already below this scale. Negative comparable offsets follow by conjugation. This proves the restricted estimate.

The range H≤K^(2/3) is specifically used to make the matching tolerance no larger than a small power times the spacing K^(-4) of the rational difference labels. At larger H this argument loses a factor H³ K⁴/A² and does not resolve the generic cross-offset sum. We make no claim about the full weighted moment or the global Carmichael exponent.


Independent mathematical audit: FULL PASS, including the smooth stationary errors, exact Legendre derivative, Farey-difference L² matching, and label count. This covers comparable moderate same-sign offsets only. External human peer review pending.


## 6. General range and the additional signed t-curvature gain

The preceding proof, even with its trivial t integral on the surviving labels, gives
 O_epsilon(X^epsilon A K H²(1+H³/K²))
 on balanced scales for H≪A with H³/A²≪1: simply use the general Farey-difference matching degree O(1+K⁴H³/A²+W K⁴/N) in Section 4 instead of imposing H≤K^(2/3). This is strictly below A² for H≤K^(4/5−eta), with fixed eta>0.

There is a further improvement by using the curvature of the t Legendre-phase difference. We give the full argument with explicit parameters. Write L=N/A; assume A,N,K,L grow by fixed positive powers, H≥2 and H≤c A^(2/3) for a fixed small constant, and retain all previous smooth derivative assumptions. Define
 E_inner=1+K⁴/A²+K⁴/(AN)+K⁴/N,
 F=K⁴/N.
The stationary B-process in Section 3 now has dual p~L H, amplitude sqrt(A/(L H)), and uniform total error per offset O(K²/sqrt(N H)). In the H block the L² replacement error in the squared integral is
 O_epsilon(X^epsilon [A H K² E_inner^(1/2)/sqrt(N)+H K⁴/N]),
 by the equal-offset L² estimate and triangle inequality, exactly as before. We keep this explicit term in a fully general parameter statement.

For one pair of stationary labels p,q, put Delta_alpha=alpha−beta, w1=w_alpha(t), w2=w_beta(t), M=p² alpha−q² beta. Define
 C(t)=X0² t² w2^4,
 D_alpha(w1,w2)=[w1³(1+alpha w1/4)−w2³(1+alpha w2/4)]/(w1−w2),
 with the continuous derivative value when w1=w2. Subtracting the exact two stationary equations in Section 4 gives
 M=4X0² t² D_alpha(w1,w2)(w1−w2)+Delta_alpha C(t).
Therefore the exact t derivative of the Legendre-phase difference is
 Phi'(t)=−F_0(t)[M−Delta_alpha C(t)],
 F_0(t)=1/[4 X0 t² D_alpha(w1,w2)].
All these identities hold before any Taylor truncation.

On the common support, w1,w2~H/A², and their fixed t derivatives are O(H/A²) by the implicit stationary equations. The positive divided difference D_alpha is comparable to H²/A⁴, has uniform normalized t derivatives on that scale (it is a polynomial in w1,w2,alpha), and hence
 F_0~A/(L H²),  |F_0^(r)|≪_r F_0,
 C~L² H⁴/A²,  |C^(r)|≪_r C.
More importantly differentiating the equation for w2 gives
 w2'/w2=−2/[t(3+(beta w2/4)/(1+beta w2/4))],
 so
 C'/C=2/t+4w2'/w2=−2/(3t)+O(H²/A²),
 uniformly on the positive fixed t support. In particular C' is negative and comparable in magnitude to C for H≪A.

Put Delta=|Delta_alpha|. Unless
 |M|≪L² H⁴ Delta/A²+W L H²/A,
 the phase derivative dominates and has magnitude at least a constant times W throughout the support, while all its higher derivatives are of the same order. Repeated t integration by parts makes this part negligible, as before. For the surviving part, the pair-difference matching tolerance after dividing by p²~L² H² is
 O(H² Delta/A²+W/N).
By Section 2 its total theta weight for each p,q,h,e is at most
 O_epsilon(X^epsilon [1+K⁴ H² Delta/A²+W F]),
 with Delta replaced by an upper endpoint if we restrict to a Delta dyadic sector.

Now set B=L H² Delta/A, which is comparable to |Delta_alpha| F_0 C. If B≤W, use a trivial t integral bound and absorb a factor W^(1/2) when writing the result as O_epsilon(X^epsilon(1+B)^(-1/2)) times the coefficient weights. If B>W, surviving |M| is O(|Delta_alpha| C) on the support. There are uniform derivative bounds |Phi'|,|Phi''|, and the other fixed derivatives, O(B). On the sublevel region
 |M−Delta_alpha C(t)|≤c0 |Delta_alpha| C(t)
 with a sufficiently small constant c0, differentiation of Phi' shows that the term F_0 Delta_alpha C' dominates the derivative of F_0 times the small sublevel expression. Hence |Phi''|~B with fixed sign. This sublevel is one interval or empty, because C is strictly monotone and the inequality restricts it to one fixed interval (Delta_alpha has fixed nonzero sign). The second-derivative oscillatory integral bound on that interval gives O(B^(-1/2)) times the smooth coefficient weights. On the at most two complementary intervals |Phi'|≫B and |Phi''|≪B; one integration by parts, including boundary terms, gives O(1/B). This proves the uniform signed t integral saving O_epsilon(X^epsilon(1+B)^(-1/2)) for the surviving pair. If Delta=0, take B=0 and the trivial bound.

Group integer offset pairs by gap J=1+|h−e|. For J≥4, Delta~J, so the matching-count factor multiplied by the signed t saving is bounded by
 O_epsilon(X^epsilon [1+F] sqrt(1+L H² J/A)),
 since K⁴ H² J/A² = F (L H² J/A). For bounded integer gaps, Delta≤O(1) and may be much smaller; partition the actual Delta into dyadic intervals from its minimum nonzero rational spacing ≫K^(-4) to O(1), plus Delta=0. The same bound holds with J replaced by each actual Delta scale, and the logarithmic number of sectors is absorbed. In particular the bound with J=O(1) is valid for bounded integer gaps too.

The coarse necessary p,q label condition remains
 |p² h−q² e|≪(L H)².
Indeed the M tolerance divided by p² is O(H³/A²+W/N)=O(1) under H≤c A^(2/3), and replacing alpha,beta by their integer offsets costs O(p²+q²). For fixed p,h,e the allowable q interval has length O(L); hence there are O(L² H) p,q choices. Multiplying by the stationary amplitude A/(L H) gives A L=N per offset pair before the matching/t factor. Sum the O(H²) offset pairs (or dyadic gaps J≤O(H)). We obtain the general normalized signed bound
 O_epsilon(X^epsilon N H² (1+K⁴/N)(1+sqrt(L H³/A)))
 plus the explicit stationary replacement error above.

At balance A=K³,N=A K,L=K, the principal bound is O_epsilon(X^epsilon [A K H²+A H^(7/2)]). This is strictly smaller than A² for H≤K^(6/7−eta) with fixed eta>0. The replacement errors are much smaller in this range.

At the adjacent top scales A=T^(3−delta), K=T^(1+4delta/3), N=T^(4+11delta/6), we have L=T^(1+17delta/6), F=T^(7delta/2), E_inner≪1+F for small fixed delta. The principal terms have T-exponents, writing H=T^h,
 4+16delta/3+2h,    3+29delta/4+7h/2.
Thus both are strictly smaller than the normalized diagonal size A²=T^(6−2delta) if, for sufficiently small delta,
 h≤6/7−37delta/14−eta.
The replacement error O_epsilon(X^epsilon A H T^(7delta/2)) is smaller here as well. This is only a restricted fourth-moment sector, not an adjacent full transfer or global endpoint claim.


Independent audit of Section 6: FULL PASS, including the exact Legendre derivative, bounded support conditions, signed curvature, Farey matching and adjacent parameter exponents. External human peer review pending.