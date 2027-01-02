# C3-412 — Native high-band reciprocal-carrier and radical double-sieve, with actual joint weight separation
January 2, 2027. Independently reviewed within the specified scope. This extends the independently audited direct native h,h′,t stationary chart from the direct native stationary chart reproduced in the appendix below. In contrast to C3-331's individual a-sum Weyl approach, use the exact rational carrier from C3-340's different far-m chart directly on this original determinant-native chart. Use **uncentered** double large sieve with two different unconditional pair energies, rather than claim the required centered radical variance. This saves a half power at balance beyond C3-339's direct positive four-root spacing scale. It is still not the endpoint.

## 1. Native chart and target statement
Retain exactly the preceding native stationary input: 0≤δ≤.1, A=Bρ=T^(3−δ), B=T³, K=T^(1+4δ/3), H=BKρ², 1≲C₀≲ρ^(−1/3), P≍C₀H; actual six positive labels, fixed smooth original weights with positive x-centers of size B, common fixed smooth t band V(tH/C₀) with compact positive support away from zero. The actual native h,h′,continuous t transform (audited in §§1–3 of the preceding note) applies all physical angles d=a−a′>0, d~G=σA, 1≤G≲A, with F=C₀ B, positive dual carrier integers j,l~F, and k,k′~K. Negative d,t follow conjugate/reversed versions. Put N=K F, N₁=k j, N₂=k′ l. The exact stationary action is
       Φ=(D j+D′ l−2√(DD′ j l))/d,
where D=1+ka² and D′=1+k′a′². Its normalized common scalar is √H/(C₀^(3/2) B √G). Every retained finite stationary coefficient has this scalar times a bounded normalized smooth weight and the same action (extra bounded powers included). All aggregate stationary errors are arbitrarily power-small by the already audited exact quadratic Gaussian expansions; no new stationary approximation is used here. On actual occupied support N_i~N and |√N₁−√N₂|~σ√N with fixed positive ratio/comparison constants (as proved in that note), even d=1.

We claim a uniform native-band estimate
       ≪_ε X^ε B² K^(5/2) ρ^(3/2) C₀^(5/2)
       ≤ X^ε T^(17/2+8δ/3)
for nonzero d, with d=0 as before O(X^ε AKH). Through C3-358 this bounds the common smoothly selected centered band contribution, not the full high- or low-frequency centered variance. In balance it is T^(17/2), still T^(1/2) above T⁸. It does not hold by this proof for arbitrary rapid rational arc bumps or sharp t masks.

## 2. Exact rational and radical carriers
Write R=√N₁, S=√N₂. The exact modular identity for the homogeneous action is
       (aR−a′S)²/d ≡ w y (mod 1),
       w=aa′/d >0,  y=(R−S)²>0.
Indeed the difference is a N₁−a′ N₂, an integer. The finite correction E=Φ−(aR−a′S)²/d remains in the amplitude with its exact exponential. Since a,a′~A and d~G, the two carrier scales are X₁=A/σ, Y₁=Nσ², so X₁Y₁=ANσ=NG≫1 even at d=1. We will separate only between the two groups (a,d) and (k,k′,j,l). Neither product list is replaced by independent random samples or a smoother aggregate divisor coefficient.

The established reciprocal Robert–Sargos four-monomial spacing, applied to integer variables of size A, shows
       E_w := #{(a,d,ã,ḓ): |w−w̃|≤c/Y₁}
              ≪_ε X^ε (A²+A³/N).
Indeed exactly 1/w=1/a′−1/a. On comparable w~A/σ, the carrier condition implies
       |1/a′−1/a−1/ã′+1/ã|≪ (σ²/A²)/Y₁=1/(N A²).
Relative to the reciprocal scale A^(-1), this is spacing parameter O(1/(N A)); the theorem gives A²+(1/(NA)) A⁴. Actual d restrictions only reduce the positive count; expanding to all comparable positive a,a′ is legitimate in this count. This is the same reciprocal spacing mechanism as C3-340, now uniform in σ.

Likewise
       E_y := #{(N₁,N₂,Ñ₁,Ñ₂): |y−ỹ|≤c/X₁}
              ≪_ε X^ε (N²+N³/A).
Choose the relevant signed order of N₁,N₂ by the actual positive angle condition (or a fixed two-way partition). The difference of the positive roots √y,√ỹ has absolute size ≲ (1/X₁)/(σ√N)=1/(A√N), hence a four-root near relation at relative spacing 1/(A N), precisely the established square-root Robert–Sargos specialization. This applies even if Y₁<1, since the comparable positive root scale is σ√N and Y₁ X₁≫1, so no enlargement across zero. The true product factor labels (k,j),(k′,l) reinsert with divisor-many multiplicities and weights separately bounded in absolute value; each energy uses two such pairs and the aggregate multiplicity loss is X^ε. The standard fixed comparable overlapping bins for different component scales follow from Cauchy–Schwarz on pair sums as in C3-339/340. These are uncentered pair-energy upper bounds, not a claim of diagonal centered root energy.

Since N≫A by a fixed power in every native box, E_w≪X^ε A², E_y≪X^ε N³/A. For *separated* bounded coefficients, the ordinary double large sieve gives
       |Σ_{w,y} α_w β_y e(wy)|≪ √(X₁Y₁ E_w E_y)
                   ≪_ε X^ε A N² √σ.
For completeness the sieve follows by convolving the two weighted point measures with smooth Schwartz kernels at widths 1/Y₁ and 1/X₁ respectively, whose Fourier multipliers are exactly 1 on fixed enlarged carrier ranges after rescaling. Replace either measure inside the bilinear pairing in succession; the first smoothing leaves its Fourier transform unchanged on the second's original support; the second leaves the first smoothing unchanged on the fixed enlarged first support. Far tails outside that enlargement have arbitrarily small total contribution, since X₁Y₁=NG grows polynomially and all label counts/scales are polynomial. The resulting full bilinear pairing is bounded by the product of the two L² norms by Plancherel; each squared norm is bounded by its inverse width times the corresponding pair energy with the same resolution (use dyadic distance shells and rapid decay, or count shells via interval bins and Cauchy among their integer translates). This proof also accommodates any bounded complex weights with the energy counting repeated indexed labels, not merely positive distinct carriers. Finite separated Fourier modulations have modulus one and do not change either energy.

## 3. Actual mixed weight separation at cost C₀², uniformly in σ
The previous a-BV proof is not enough for this step, so verify mixed derivatives and actual Fourier coefficient norms. Fix product-side labels k,k′,j,l fulfilling the (S/R−1)~σ angular support. Use normalized coordinates
        v=d/G,  z=a/(A v),    a=A v z, a′=A v(z−σ).
These are coordinates of the actual (a,d) pair alone. Their ranges may be enclosed in fixed positive compact boxes with z−σ bounded below. Smooth dyadic cutoffs on a,a′,d are retained. The exact shape requirement at the t stationary point in the preceding note (with q_a=√(1+1/(ka²)), q′_a analogous) is
        h_*/(ka)=[a q_a²−a′ q_a q′_a(S/R)]/d ∼ρ.
Its homogeneous expression is
        [z−(z−σ) S/R]/σ,
with z derivative (1−S/R)/σ of size comparable to 1. The normalized finite perturbation and all fixed derivatives in (z,v) are O(1/(K A G)), smaller than ρ by a power including G=1. Hence the occupied z-support lies in a single interval of width O(ρ), centered at a point depending on the product labels but *independent of v*, even after accounting for small finite corrections. Insert a smooth fixed-width enlargement of this interval if required when verifying extensions. It is identically one on the original stationary supports. We can retain some fixed bounded number of sign/patch choices without changing the scale.

On this enlarged support, the normalized physical h_*/H and h′_*/H and all their fixed derivatives in the compressed z coordinate (z−z_center)/ρ and the radial v coordinate are uniformly bounded. Indeed h_*/H=(ka/H)[(z−(z−σ)S/R)/σ + small], where ka/H≍1/ρ and the bracket and every positive-order compressed shape derivative are O(ρ); its leading part is independent v and finite derivatives smaller. The primed relation follows directly from its formula j/t_*−D′, with the same linear bracket up to fixed smooth ratio factors. The exact t_* H/C₀=√{j l/(DD′)} H/C₀ has all fixed compressed shape/radial derivatives bounded by fixed positive compactness of a/A,a′/A. The normalized k,k′ and j,l factors are constants in these derivative operations. For the earlier t Gaussian coefficients, let τ=(t−t*)/sqrt(t t*)/(ρσ). Then
        h_t/H = h_*/H + [l/(t_* d H)] [1−1/(t/t_*)],
where the bracket has positive-order τ derivatives O(ρσ) on the finite saddle neighborhood (at τ=0 sufficient for all retained correction terms), and l/(t_* d H)≍1/(ρσ) has uniformly bounded normalized derivatives after extracting that scalar. The same formula with j,t for h′_t proves all mixed compressed shape/radial/τ derivatives have the required uniform bounds. The scalar curvature ratios, Jacobians after extracting their stationary scales, and further h,h′ and t Gaussian coefficients are smooth compositions with these normalized arguments. Their additional inverse stationary powers are ≤O(1) and have bounded compressed-shape/radial derivatives. Thus each normalized coefficient from the already verified stationary expansion has fixed derivative bounds on the true compressed patch, uniformly over every σ including the smallest. All support extensions are the smooth extensions by zero of the original compact label weights and smooth fixed enlarged boxes.

The finite correction E is retained in these weights. To control all derivative orders, use the exact finite radical corrections
        e₁=√(D j)−aR = j/(√(D j)+aR),
        e₂=√(D′ l)−a′S = l/(√(D′ l)+a′S),
        H_hom=aR−a′S=A v R [z−(z−σ)S/R].
On the enlarged compressed patch, H_hom and all fixed compressed shape/radial derivatives are O(G ρ√N), since the bracket is O(ρσ) there, its z slope O(σ), and d=G v. The corrections e_i and all normalized derivatives are O(√F/(A√K)), by their explicit positive denominators. The exact identity
        E=[2H_hom(e₁−e₂)+(e₁−e₂)²]/d
therefore shows that E and all these mixed derivatives are bounded by
        O(ρ F/A+F/(K A² G)) = O(C₀).
Thus the factor e(E) has derivative bounds O_m(C₀^m) in these coordinates. This is the full finite-digit correction, not its replacement by an approximate smooth phase. It is crucial that the leading H_hom has size Gρ√N on the actual shape, rather than the unrestricted G√N. This gains a factor ρ in the correction, and radial variation is bounded in the shape/radial coordinates without losing ρ powers.

Choose fixed larger periodic rectangles in z,v and smooth enclosing cutoffs; the true normalized weight, including e(E), extends by zero to this rectangle. Fourier expand **only** (z,v), leaving the product-side labels arbitrary. For any fixed sufficiently large m and Fourier indices (s,r), its coefficients c_{s,r}(k,k′,j,l) satisfy
        |c_{s,r}|≪_m ρ (1+ρ|s|/C₀)^(-m)(1+|r|/C₀)^(-m).
Each bound follows by integrate-by-parts in z,v with the uniform mixed compressed derivative bounds, paying the compressed support volume O(ρ) because the entire z-support has width O(ρ) uniformly in v. Smooth enclosing cutoffs only cost bounded derivatives. The bound uses sup over the product labels, not an unjustified exchange of sup and Parseval. Summing over the two Fourier indices costs O(C₀²), since ρ·(C₀/ρ)·C₀=C₀². Each mode is the factor e(s z/c+r v/c′) depending only on a,d, times c_{s,r} depending only on k,k′,j,l. The precise z-center is allowed to vary with product labels and is not used as part of the modulation; the fixed unshifted normalized z ensures separation. Thus §2's double sieve applies to each weighted mode, and the coefficient envelope bounds their total.

## 4. Aggregate and comparison
For every positive d dyad the scalar from the native h,h′,t stationary theorem times the separated-mode bound gives
        ≪_ε X^ε sqrt(H)/(C₀^(3/2) B sqrt(Aσ))
                       · C₀² · A N² sqrt(σ)
        = X^ε C₀^(1/2) sqrt(H A) N²/B
        = X^ε B² K^(5/2) ρ^(3/2) C₀^(5/2).
The algebra uses N=C₀ B K, H=B K ρ², A=Bρ. Sum the O(log X) dyads. On adjacent scales with C₀≤ρ^(−1/3), the exponent is 6+5/2+(10/3−3/2+5/6)δ=17/2+8δ/3. The exact d=0 proof of the preceding note O(X^ε A K H) remains smaller throughout; continuous terms are negligible under the same common t partition. The result covers all genuine matched angles of the native band by §1's already proved support classification.

At balance C₀=ρ=1 this gives T^(17/2), a half-power improvement beyond C3-339's direct all-gap post-transform bound T^9 at U~B and beyond the simple T^10 direct Weyl mean. It uses the rational reciprocal-carrier spacing theorem already known in C3-340's different transformed chart, not a newly asserted spacing theorem. The remaining shortfall is T^(1/2) at balance: E_y contains the positive density term N³/A rather than centered diagonal N². Removing it requires actual signed centered weighted root-difference control, not claiming that the uncentered spacing energies are square-root sharp for arithmetic. No full C3 exponent or broader arbitrary arc conclusion follows.
Independent internal review FULL PASS relative to the already audited native h,h′,t chart and Robert–Sargos specializations: checked exact modular identity, both spacing resolutions and divisor multiplicity, double-smoothing with Y₁ even below 1 and X₁Y₁=NG power-large, the compressed shape/radial offset and mixed derivative bounds, exact finite E including all derivatives, sup Fourier envelope without sup/Parseval exchange, all-scale scalar and d=0. Novelty comparison is scope-specific to the exact smooth common native band. No full covariance or human peer-review assertion.
## 5. Weighted coefficient-family sieve: sharpen the C₀ loss
An additional structural improvement to the separated weight treatment in §3: it is unnecessary to sum the sup uniform coefficient envelopes in absolute value before the pair energy. The ordinary double sieve holds with the genuinely **weighted** radical pair energy. For a product-side coefficient list b_λ (λ indexes k,k′,j,l), use
  E_y(b)=Σ_{λ,λ′}|b_λ b_λ′|(1+X₁|y_λ−y_λ′|)^(-M₀)
for a fixed sufficiently large M₀. This smooth nonnegative energy bounds the squared normalized convolution norm in the proof of §2 by direct kernel decay. The unweighted version E_y(1) obeys the same O(X^ε(N²+N³/A)) bound by dyadic shell summation of the square-root spacing (the spacing width enlarges by each shell factor, and its positive bound is affine in that factor). Product multiplicities cost X^ε. The sieve for each separated mode (s,r) consequently gives
  |B_{s,r}| ≪ √(X₁Y₁ E_w(1) E_y(c_{s,r})).
Rapid tails in the bilinear smoothing identity can be absorbed uniformly using the same smooth kernels and the polynomial label ranges; if tracking each mode individually, the errors also carry its sup coefficient norm from §3, which is summable.

Fix an integer M>2 and let ω_{s,r}=[1+(ρ s/C₀)²+(r/C₀)²]^(-M), where harmless fixed period length constants may be inserted. Then Σ_{s,r} ω_{s,r}≪C₀²/ρ. Crucially, for **each fixed actual product label** λ, weighted Parseval on the fixed enclosing periodic rectangle gives
  Σ_{s,r} ω_{s,r}^{-1} |c_{s,r}(λ)|² ≪_M ρ.
Indeed expanding the integer power of 1+(ρ s/C₀)²+(r/C₀)² yields finitely many derivative L² norms of the exact normalized weight W(z,v;λ), with factors ρ^{2i}C₀^{-2(i+j)} for its ∂_z^i∂_v^j derivative. The compact true z-support of width O(ρ), uniformly in v, and the compressed shape/radial derivative bounds from §3 imply each such weighted squared norm is O(ρ). Thus no interchange of sup over product λ and a sum of Fourier-modulus squares is used.

For each specific product-label pair λ,λ′, Cauchy in the coefficient-mode index gives
  Σ_{s,r} ω_{s,r}^{-1}|c_{s,r}(λ)c_{s,r}(λ′)| ≪ ρ.
Multiplying by the nonnegative distance kernel of E_y and summing the actual labels gives
  Σ_{s,r} ω_{s,r}^{-1} E_y(c_{s,r}) ≪ ρ E_y(1).
All exchanges can first be made in finite truncate sums and then taken to the limit by the derived absolute bounds. A further Cauchy in the mode sum now yields
  Σ_{s,r}|B_{s,r}| ≪ √(X₁Y₁ E_w(1)) · (Σ ω)^(1/2) · (Σ ω^{-1} E_y(c))^(1/2)
                  ≪ C₀ √(X₁Y₁ E_w(1)E_y(1)).
The a,d modulation remains of absolute size one, so its weighted energy costs no Fourier derivatives. We have replaced §3's C₀² cost by the single power C₀, preserving the exact weight, all true label pair spacings and all angles.

Restoring the native scalar and summing dyads therefore proves the sharper uniform statement
  O_ε(X^ε B² K^(5/2) ρ^(3/2) C₀^(3/2))
  ≤ O_ε(X^ε T^(17/2+7δ/3)),
with the scope of the independent audit below. This does not alter the T^(17/2) balanced exponent or the remaining centered radical density gap.
Independent internal review §5: PASS; confirmed the weighted double-smoothing energy kernel, fixed-label mixed-derivative Parseval, pairwise and outer mode Cauchy, uniform summable bilinear tails via the earlier coefficient envelope, and improved scale B²K^(5/2)ρ^(3/2)C₀^(3/2) ≤ T^(17/2+7δ/3). This sharper form supersedes the earlier C₀² weight loss, with no change at exact balance.
## 6. Whole smooth intermediate range and the stronger adjacent cutoff
The native proof above actually applies to every fixed normalized smooth nonzero determinant-frequency dyad
       t ≍ U/(BH),   c≲U≲C₀ B,
where c>0 is fixed, both signs by conjugation. Replace F=C₀B by U and N=KU. Retain the original same P≍C₀H and all weights; the t multiplier is now a fixed smooth function of tBH/U, supported on a compact positive interval. We verify the uniformity before restoring scale. This extension has passed separate independent review.

**Stationary and weight uniformity.** In the exact two-carrier chart the positive integer central modes are j,l~U, with O(1) possibilities if U is bounded, and none if their required positive intervals are empty. All noncentral tails as before. The true t saddle t*=√(j l/(DD′))~U/(BH) and exact action are unchanged. The two Gaussian parameters after the actual compressed t-window are both ≍ U d H/B = U d Kρ², polynomially large uniformly for U≳1 and d≥1. In particular no assertion of stationary asymptotics for a vanishing parameter is needed. The W argument t hh′/P≍U/(B C₀) is bounded; its normalized derivatives with respect to the selected dyad tBH/U are bounded. The two original fixed smooth carrier amplitudes and all other derivative estimates of §§2–3 are unchanged by making this replacement.

The actual positive-center angle proof gives |√N₁−√N₂|≍σ√N as before, independently of the new U. If a box has Nσ smaller than the fixed necessary constant for a nonzero integer product difference, it is simply empty; exact N₁=N₂ cannot be on the occupied nonzero d stationary support (the derived angle ratio differs from 1 by ≍σ even with finite correction O(1/(KAd))). The proof of fixed shape z-support length ρ, and all mixed compressed-shape/radial/τ derivative bounds, uses only j,l~F with normalized positive ratios and actual physical supports. It therefore holds uniformly with F=U even at bounded U. The exact finite correction now has compressed mixed derivatives bounded by O(U/B + U/(K A² G)), so all derivatives of its exponential cost at most C₁^m with
          C₁=1+U/B.
Thus the weighted coefficient-family §5 costs C₁ in place of C₀, by its same per-label derivative/Parseval and pairwise Cauchy proof. All exact finite digits and the original t-only partition remain present.

The common scalar from the h,h′ and t stationary steps is now
       √H/(C₀ √(B U G)).
Indeed H/C₀ ×1/(td) ×t*/√λ_t = H/(C₀ d) ×√{d/(BH U)}, where λ_t=√(DD′jl)/d. The uniform Gaussian tails and errors remain arbitrarily power-small by taking enough terms because both parameters are ≫Kρ². For d=0, the exact same two rational resonances constrain |jD−lD′|≪B X^ι and hence k j=k′ l, since U≤C₀B≪A². The number of pairs at fixed k,k′ is O(U gcd(k,k′)/K) when the positive n interval is occupied; if U gcd(k,k′)/K<some fixed constant there is no positive n or this bound still absorbs the O(1) integer count by comparability. The t interval length per pair remains O(X^ι/(B H²)). Thus d=0 contributes O(X^ε A K H U/(BC₀)), always within the centered target.

**Pair energies and all-U scale.** The exact bilinear variables have X₁=A/σ, Y₁=Nσ², X₁Y₁=NG≫1. Both pair energies in §2 retain their two-term forms even for N<A:
        E_w≪X^ε A²(1+A/N),   E_y≪X^ε N²(1+N/A).
They require no lower bound on N/A; the four-monomial spacings remain 1/(NA) in both cases, and actual product labels cost divisor multiplicities. Combining the scalar with the weighted mode-family bound yields the nonzero-d sum, uniformly over all d dyads,
 \[
   \boxed{\displaystyle
     O_\epsilon\left(X^\epsilon\frac{C₁}{C₀}
        A K² U ρ \sqrt{(1+A/(KU))(1+KU/A)}\right).
     }\tag{7}
 \]
The σ factors cancel exactly. Divide by the variance target A K H ρ^{-1/3}. Using H=B Kρ² gives normalized ratio
 \[
 \ll X^\epsilon\frac{C₁}{C₀}\frac{U}{B}\, ρ^{-2/3}
       \sqrt{(1+A/(KU))(1+KU/A)}.
       \tag{8}
 \]
At U≍C₀B, C₁≍C₀ and (7) is the previously sharpened native result. At A/K≤U≤B, C₁≍1 and (8) is
  O(X^ε C₀^{-1} (U/B)^{3/2} √K ρ^{-7/6}).
This is within the exact target whenever
       \boxed{U\lesssim B K^{-1/3} C₀^{2/3} ρ^{7/9}.} \tag{9}
For U≤A/K the expression in (8) is bounded by O(X^ε C₀^{-1}(√{UA/K}/B)ρ^{-2/3}), whose largest value at U=A/K is O(X^ε ρ^{1/3}/(K C₀)), strictly smaller than the target. Thus all smaller dyads down to the constant nonzero threshold are controlled too, without relying on a large product approximation. The previously reviewed exact centered zero arc covers smaller t. Terms involving continuous label blocks on these nonzero dyads are negligible via the same C3-358 integration in the continuous k coordinate, now normalized phase derivative ≍ U H (uniformly power-large for U≳1).

At exact balance (9) matches the previously obtained all-gap U≤T^{8/3} cutoff. On skew adjacent rays it is stronger than the C3-383 all-gap cutoff B K^{-1/3} C₀^{2/3} ρ^{22/9} by a factor ρ^{-5/3}, without any extra shape/gap condition. Uniformly over C₀≥1 it gives U≤T^{8/3−11δ/9}, while at C₀≍ρ^{-1/3} it reaches T^{8/3−δ}. This is a genuine extension of a controlled adjacent frequency region, but generic U near B and the true global covariance remain open. No claim for sharp t masks or arbitrary oscillatory rational-arc networks.
Independent internal review §6: PASS. Both true compressed stationary parameters U d H/B power-large down to bounded U; positive integer carriers may be empty, and occupied nonzero d requires actual nonzero product difference Nσ. All weight derivatives, scale (7)–(8), low U including d=0, continuous deletion and precise old C3-383 frequency parameter and cutoff comparison were checked. This controls the stronger adjacent smooth all-gap frequency sector (9).



## Appendix: independently reviewed direct continuous native stationary chart and constant-coefficient mean
### Native smooth high determinant band by exact h,h′,t stationary phase and the constant-coefficient d mean
January 2, 2027. Independently reviewed. In the fully unmasked high determinant band there is a genuine continuous t saddle, not an integer q-Poisson mode. It produces the same fixed-real-quadratic mechanism as C3-390's selected zero q-mode, without discarding any nonzero q modes. This is a different decomposition of the original expression. It improves on the direct thin-strip benchmark and does not extend to arbitrary rational-arc filters.

## 1. Statement and exact common input
Work on the established adjacent scales A=T^(3−δ), B=T³, K=T^(1+4δ/3), ρ=A/B, H=A²K/B, P≍HC₀, 1≲C₀≲ρ^{-1/3}, 0≤δ≤.1. The original smooth positive label box has a,a′~A, k,k′~K, h,h′~H and physical centers x=D/h−a, x′=D′/h′−a′ positive comparable to B, D=1+ka², D′=1+k′a′². Let V(tH/C₀) be any fixed compact smooth bump of the native t band, supported on a fixed positive interval bounded away from zero. All smooth weights may be complex, with fixed normalized derivative bounds. The theorem is for the discrete–discrete expression
 Σ α(a,k,h) conjugate(α′(a′,k′,h′)) (hh′/P) ∫ V(tH/C₀) W(t hh′/P) e(t z) dt,
 z=D h′−D′h−d h h′, d=a−a′,
with all six integer labels summed and no extra arithmetic or oscillating t mask. We claim nonzero d contribution
            ≪_ε X^ε B^(5/2) K^(5/2) ρ^(5/2) C₀^(1/2) ≤ X^ε T^(10+δ),
and d=0 contribution ≪_ε X^ε AKH.
The exact common partition of C3-358 then applies to this fixed smooth band: terms with any continuous label block are negligible individually by smooth integration in that block's continuous k, whose normalized phase derivative is ≍C₀ B H (growing by a power). The same conclusion therefore bounds the centered *band contribution*, not the full centered variance. At balance it is still T² above the T⁸ target.

For negative d use conjugated exchanged labels and sign t; the estimates depend only on absolute t and denominators. It suffices to give the positive d,t chart. All arguments use the original weights, including exact +1 digits. Negative native t is conjugation with conjugated input. Put F=C₀ B for the size of the dual h,h′ carriers, and fix a positive d dyad D_s=σ A (1≤D_s≲A); σ is not assumed bounded away from zero.

## 2. Exact h,h′ Poisson, then the true continuous t stationary phase.
Use C3-366's exact two-dimensional quadratic Poisson. The original factor hh′/P extracts H/C₀; compose the remaining normalized smooth amplitudes with the carrier variables. For each fixed a,d,k,k′ and t~C₀/H, the actual lattice has no masks in h,h′. Its central dual pair (j,l) consists of positive integers ~F. In the original variables the critical positions and action are exactly
    h_t=(D−l/t)/d, h′_t=(j/t−D′)/d,
    F_t=(D j+D′ l−t D D′−l j/t)/d.
Indeed e(tz+jh−lh′) yields the stated stationary equations and action. The normalized bilinear quadratic parameter t d H² ≍ C₀ d H is polynomially large even at d=1. Exact Gaussian Fourier expansion after translating to the stationary point, as in C3-366, provides each finite term with scalar 1/(t d), times a bounded inverse-parameter power and a normalized smooth coefficient evaluated at h_t/H,h′_t/H. The remainder is power-small uniformly in t with absolute polynomial summation, including if the stationary point is not on physical support. Remote dual modes are negligible by repeated integration by parts in the original carrier variables; the gradients on physical support are O(F) and any main stationary pair is positive by l=t(D−dh_t)=t h_t(x+a′)>0 and j=t(D′+d h′_t)=t h′_t(x′+a)>0.

Now for each (j,l) integrate over the original *continuous* t. Let
             t_* = sqrt(jl/(DD′)),    λ_t = sqrt(DD′jl)/d ≍ C₀ B² H/d.
The action satisfies the exact identity
 F_t−F_{t_*} = −(DD′/d) (t−t_*)²/t;
and
 F_{t_*}=(D j+D′ l−2sqrt(DD′ j l))/d.
On every relevant t~C₀/H support the true stationary t_* is comparable to that dyad's scale. Choose a fixed enlarged dyad accordingly. The normalized h_t/H or h′_t/H derivative with respect to t/t_* is ≍B/d; hence the occupied interval in t/t_* has length O(d/B)=O(ρσ) and its normalized amplitudes have fixed derivative losses at most (ρσ)^(-m). This remains true for each finite h,h′ Gaussian coefficient and bounded powers, with smooth compact supports. The change u=(t−t_*)/sqrt(t t_*) and then u/(ρσ) makes the phase *exactly quadratic* with parameter \lambda_t (ρσ)² ≍ C₀ d H, again power-large. The transformed amplitude has support of uniformly O(1) length, which can move off zero, and bounded derivatives there. Its Fourier transform has uniformly bounded absolute moments (shifts of the interval affect only a unit phase); Jacobian scaled by t_*ρσ is smooth with bounded derivatives. The exact Gaussian multiplier expansion therefore gives every retained t coefficient with t-Stokes signature constant, scalar t_*/sqrt(λ_t), bounded inverse powers, and the same action F_{t_*}, with arbitrary-power small aggregate error. If the saddle is outside the physical support the coefficients are zero, since they are derivatives evaluated at zero. This treatment needs smooth t cutoff; it does not estimate arbitrary sharp or fast oscillating arc weights. After including the original H/C₀ and 1/(t d), the common scalar magnitude for each retained term is
             ≍ sqrt(H)/(C₀^(3/2) B sqrt(D_s)).
Normalized ratios d/D_s,t_*H/C₀ and curvature factors remain in smooth weights. In particular no count of q-Poisson modes appears or was dropped; these are integrals in t instead.

## 3. Actual angle, a-support and finite digits.
Fix k,k′,j,l, d, and let R=sqrt(k j), S=sqrt(k′ l), q_a=sqrt(1+1/(ka²)), q′_a=sqrt(1+1/(k′a′²)), a′=a−d. At the exact t saddle one has
 h_*/(k a) = [a q_a²−a′ q_a q′_a (S/R)]/d.
The physical h support and x>0 give h_*/(ka)∼ρ and h_*/(ka)≤1−c with a fixed c>0 on slightly enlarged supports. The latter follows from h_*/(ka)=q_a² a/(x+a) and fixed positive x~B, a~A≤B. The finite q_a² and q′_a corrections in the numerator are O(1/(KA)); this is ≪d even at d=1. Thus
        (S/R−1) a′/d=1−h_*/(ka)+O(1/(K A d)),
with signs fixed and magnitude bounded above and below. In particular S/R−1 ≍σ, and C=(R−S)² ≍ KC₀B σ². For each l~F the j interval for this angle dyad has length O(Fσ) and Fσ=C₀ B D_s/A≳1; at most O(F²σ) pairs (j,l). We retain the true labels, with no supposition of independence. The exact expression above also shows (at fixed d,k,k′,j,l)
        |a−a′(S/R)|≲ρd + O(1/(KA)).
Its slope 1−S/R ≍−σ is nonzero, so the occupied a interval has length O(ρ A)=:L, including the finite term. On this interval the normalized h_*/H and h′_*/H and their fixed a derivatives after scaling a by A cost at most ρ^{-1} in first order: write h_*/H=(ka/H) [a−a′S/R+O(1/(KA))]/d, and differentiate using σ/d≍1/A. On the same support the bracket divided by d is O(ρ); the finite derivatives are smaller. Similarly h′ via its explicit t_* formula. The normalized t_*H/C₀ has bounded a/A derivatives. Further derivatives with respect to the t saddle coordinate u/(ρσ) preserve these bounds: every such normalized derivative introduces a factor ρσ and the h_t/H derivatives in t/t_* cost at most 1/(ρσ) at each order (in fact a single power for every positive order), and the normalized a-derivatives of these explicit ratios are bounded before this cancellation. Composition with any fixed smooth original coefficient, the bounded Gaussian expansion powers and smooth scaled Jacobian therefore yields bounded sup and first derivative O(1/(ρ A)) in a for each resulting coefficient. Its support lies in the same interval of length O(L); derivatives evaluated at a support boundary extend smoothly. Hence total variation O(1) for any partial interval.

Expanding the exact final phase using D=1+ka²,D′=1+k′a′² gives
 F_{t_*}=C a²/d + 2(sqrt(kk′jl)−k′l)a + k′l d + E(a,d),
 E(a,d)=[j+l−2(sqrt(DD′)−sqrt(kk′)aa′)sqrt(jl)]/d .
The leading C is a *constant real coefficient independent of d*, not a function C(d); the linear term may be left arbitrary. The radical difference has the exact quotient
 sqrt(DD′)−sqrt(kk′)aa′ =
 [sqrt(k/k′) a/a′+sqrt(k′/k) a′/a+1/(sqrt(kk′)aa′)] /
 [sqrt((1+1/(ka²))(1+1/(k′a′²)))+1].
Its positive-order a/A derivatives are O(σ), because the derivatives of a/a′ and a′/a at fixed d have the factor d/A≍σ, and the finite residual factors are O(1/(K A²))≪σ. Thus |∂_a² E|≲C₀/(ρ A²) on the actual interval. Taylor-expand at a point of the interval, keep the constant and linear part exactly in the exponential, and keep the exact Taylor remainder in the weight. Its total phase variation is O(C₀ L²/(ρ A²))=O(C₀ρ)=O(1), since C₀≤ρ^{-1/3}. This preserves bounded sup and total variation independent of all labels and small σ, with all finite digits present. Every shorter a interval inherits the same variation estimate.

## 4. Constant-coefficient signed d mean for large σ.
Choose a sufficiently large fixed c_* and suppose σ≥c_* ρ/(K C₀). For the given fixed k,k′,j,l, on its compatible dyad C≍KC₀Bσ² satisfies C/D_s≳1, with as large constant as needed by enlarging c_* according to fixed support comparisons. The C3-390 real-target divisor device therefore applies in the following slightly unequal-scale form. For each shift 1≤r≲L, the near-integer condition ||2 C r/d||≤2^j/L (distance capped at a fixed constant) forces |b d−2 C r|≲D_s 2^j/L. All the eligible integer products are nonzero, because their center 2 C r overwhelms the largest tolerance when c_* is chosen sufficiently large. Their heights are polynomial in X. There are O(1+D_s 2^j/L) such integer products, each with X^ε possible positive integer divisors. Consequently
           Σ_{d∼D_s} min(L,||2 C r/d||^{-1}) ≪_ε X^ε (D_s+L).
The ordinary quadratic-differencing envelope, uniform over all shorter a intervals and arbitrary real linear terms, now bounds the summed squared magnitude by O_ε(X^ε D_s L + X^ε L(D_s+L)). Apply Cauchy over d and actual bounded-variation partial summation from §3 to obtain
 Σ_{d∼D_s}|Σ_a w_d(a)e(F_{t_*})|
       ≪_ε X^ε D_s sqrt(L) max(1,sqrt(L/D_s)).
All the finite stationary coefficients and their smooth normalized factors are included in w. No arbitrary arithmetic a restriction and no false uniform square-root bound for an individual d was introduced.

Restoring the common scalar from §2, F²σ carrier pairs, and O(K²) choices k,k′ gives
 ≪_ε X^ε [B^(5/2) K^(5/2) ρ^(5/2) C₀^(1/2)]
              σ^{3/2} max(1,sqrt(ρ/σ)).
The σ factor is bounded and dyad-summable; the bracket is the stated native estimate.

## 5. Smaller nonzero σ and d=0.
On σ<c_* ρ/(K C₀) the same true stationary chart and finite-digit amplitude hold even at d=1, since its stationary parameters C₀ d H are uniform and power-large. It is enough to use the actual a window L and D_s choices d trivially, with the same F²σ and scalar factors. The result is O_ε(X^ε B³ K^(5/2) ρ^(7/2) C₀^(1/2) σ^{3/2}). At the upper σ limit this is O_ε(X^ε B³K ρ^5/C₀). Compared with the bracket in §4 its ratio is B^(1/2)K^(-3/2) ρ^(5/2) C₀^(-3/2)≤O(1) on every live adjacent ray. Smaller dyads decrease, so the entire smaller-d branch is covered without an unjustified nonzero integer product.

For d=0, necessarily a′=a. Poisson jointly in the two linear carrier variables gives rapid decay outside |tD−l|≲X^ι/H and |tD′−j|≲X^ι/H (any sufficiently small fixed ι>0); amplitudes bounded by O(H²), with Schwartz tails allowing arbitrary powers after expansion to the small subpower range. The two inequalities imply |j D−l D′|≪B X^ι. Here j,l~F>0. Since a²≍A²≫F+B X^ι on the actual ray, the exact relation a²(k j−k′ l)+(j−l) has to have k j=k′ l. Write g=(k,k′), so j=(k′/g)n, l=(k/g)n with n≍Fg/K. For each such j,l the length of possible t satisfying the first approximation is O(X^ι/(B H²)). Restoring H² and H/C₀ yields O(X^ι H/(B C₀)) per pair, with rapidly decaying discarded tails. Sum over actual a∼A, k,k′∼K and n; since Σ_{k,k′∼K}g≪K² log(2K), this gives O_ε(X^ε A K H). Choose ι sufficiently small relative to ε. All exact digits were used to force the resonance; treating the terms as ka² only would give the same necessary resonance but would not justify the retained t overlap.

## 6. Scope
The native high smooth t contribution (both signs of d and t, including zero d) satisfies the asserted upper bound, in the stated scope. The gain comes from a structural choice of transform: integrating the continuous native t only *after* the exact h,h′ stationary transform gives the constant coefficient C, so a real-target divisor mean operates without the nonzero q-mode curvature loss. This is not a proof that such q-modes individually vanish in another rational-arc decomposition. The result does not apply to arbitrary masks varying at scale H^{-2}, sharp native t windows, the other low/intermediate t bands, or the full weighted centered variance. At balance the gap is still T²; further cancellation in the actual k,k′,j,l averages would be needed, and independent savings on separately bounded variables cannot simply be multiplied. No literature priority or external validation asserted.
Independent AI reviewer PASS: checked actual C3-366/358 determinant setup, all exact phases, compressed saddle in t with parameter C₀dH, actual mixed a derivatives, full sigma range including smallest d, constant-coefficient near-product divisor arithmetic and variation, aggregate and zero-d exact resonance. This applies only to the common fixed smooth native t band with all labels retained. Comparison: C3-331’s older signed a-gap bound in the centered x chart already yields the same T^10 normalized scale at balance when its explicit gap budget is evaluated at G~A; the present direct native t transform and improved skew support/BV are the distinct claims, not balance-exponent priority. Double Poisson in (a,d) also appears already in C3-339, so no novelty there.

Root review and independent mathematical cross-check: PASS for §§1–6, including weighted coefficient-family and the full common smooth intermediate range. The separately reviewed gap-retained reciprocal companion is included below. Native smooth high band at balance is T^(17/2), still above T^8 by half a power; the skew all-gap cutoff controls only the stated U range. No sharp rational mask, full centered covariance, or global endpoint claim.


## 7. Gap-retained reciprocal energy, paired with C3-394: stronger adjacent native endpoint gap
A further independently auditable refinement of the reciprocal side, not just tuning a cutoff. The previous E_w used the global reciprocal RS energy and therefore lost the actual gap scale G. The exact reciprocal equality has a curved quadratic center just as the C3-394 root-difference pair relation does, but with the two roles of the sizes interchanged.

### 7.1 Reciprocal pair-spacing lemma
Let a,b range over arbitrary fixed comparable positive A intervals, with a-d,b-e also in such positive A intervals; let d,e be positive integers of comparable size G≤c A with c sufficiently small fixed (the application has G/A power-small). N≳A and all parameters of polynomial height. Define w(a,d)=a(a-d)/d, and retain pairs within c'/Y₁, Y₁=N G²/A². Uniformly
 \[
  E_{w,G}\ll_\epsilon X^\epsilon
    \left( A G+\frac{A² G}{N}+\frac{\sqrt N\,G^{7/2}}{A}
                     +A²\sqrt{G/N}\right).               \tag{10}
 \]
This pairs two *retained* comparable d,e gaps across the whole a,b intervals, not intra-short-box spacing. It may be combined with the earlier global reciprocal bound by taking the minimum.

Proof. On comparable w~A²/G, the given inequality implies
          |d/[a(a-d)]−e/[b(b-e)]| ≪ 1/(N A²).
For fixed d,e, the unique positive real equality-center at fixed a is
 b_*(a)=(e+sqrt(e²+4(e/d)a(a-d)))/2.
It obeys b_*(b_*-e)=(e/d)a(a-d)>0 and the relevant root b_*>e; its size is comparable to A. The reciprocal function e/[b(b-e)] has fixed derivative magnitude ≍G/A³ on the positive comparable enlarged intervals. Hence the spacing relation forces
       |b−b_*(a)|≪η:=A/(N G).
This uses the exact positive root, not any Taylor approximation to b_*. If the fixed constants give η bounded below, the trivial O(A(1+η)) per gap pair is ≪Aη and is covered by the second term of (10) after summation. Otherwise only O(1) integer b is possible per a, and one must have ||b_*(a)||≲η. For e=d, b_*=a exactly, so its aggregate costs O(A G+A²/N) (in the small η case simply AG).

For e≠d, r=|e-d|≥1, write Q(a)=(e/d)(2a-d)²+e(e-d). The exact second derivative of b_* is
       b_*''(a)=2(e/d) e(e-d)/Q(a)^{3/2},
of fixed sign and absolute size ≍G r/A³ throughout the original comparable a interval. The positive Q(a) compares with A² for the chosen fixed gap margin. Majorize the near-integer condition by the ordinary positive Fejér kernel of integer order M≈η^{-1}=N G/A (small enough fixed coefficient so it majorizes the required expanded interval); if it is below the constant threshold use the just described trivial case. Then
       #{a: ||b_*(a)||≲η}
       ≪ A/M + (1/M) Σ_{1≤m<M}|Σ_a e(m b_*(a))|.
On an enlarged fixed comparable interval in a, the elementary second derivative bound gives
       |Σ_a e(m b_*(a))|≪ √(m G r/A)+√(A³/(m G r)).
Thus the per-gap-pair bound is at most
       A²/(NG) + G√(Nr)/A + A²/(G√(N r)).
There are O(G) choices of d and O(1) choices of e for each d,r; sum r≤CG, using Σ√r≪G^{3/2} and Σr^{-1/2}≪√G. Add the d=e terms and obtain (10). This uses no assumed equidistribution of rational carriers. It remains valid when the spacing tolerance is multiplied by 2^j with the same modification N→N/2^j in the bound, until the parameters enter a bounded bandwidth regime where the displayed trivial argument applies. Each term increases by at most 2^j; enough smooth convolution decay makes all farther polynomial tails negligible. This allows the same positive weighted-energy shell usage in §5.

### 7.2 Native endpoint-compatible skew gap
Return to the native U≍C₀ B, N=C₀ B K. Use (10) for E_w at resolution 1/Y₁. For E_y at resolution 1/X₁=G/A², apply the actual C3-394 §2 root-pair spacing with L=NG/A, R=A; its positive gap ranges are retained by the actual conormal angle |√N₁−√N₂|~G√N/A, so both integer differences |N₁−N₂| are comparable to L. Their signs can be handled by label order, and actual product factor multiplicities remain divisor-bounded. Thus
 \[
  E_{y,G}\ll_\epsilon X^\epsilon
       (N L+N²L/A+\sqrt A\,L^{7/2}/N+N²\sqrt{L/A}).
                                                               \tag{11}
 \]
This is the same C3-394 lemma, not a newly asserted root-spacing theorem. Both small fixed gap margins G≪A and L≪N are automatically obeyed below the stated cutoff. All bounds increase polynomially in the enlarged shell tolerances, as required by the §5 weighted pair-energy proof.

Using the same compressed-shape/radial coefficient-family estimate (cost C₀), exact native stationary scalar and uncentered double sieve, the ratio to the exact centered target A K H ρ^{-1/3} is
 \[
  \ll X^\epsilon C₀ ρ^{-2/3}
        \sqrt{\frac{E_{w,G}}{A²}\frac{E_{y,G}}{N²}}.          \tag{12}
 \]
Here E_* may be replaced by their positive gap-retained upper bounds (10)–(11). All terms in those upper bounds increase with G. Let
       z=L/A=NG/A²,
       z_*=(C₀ K³/(B ρ^{8/3}))^{2/9}.
On the live adjacent scales z_*≳1 since K³/B=T^(4δ), ρ≤1, C₀≳1. At the boundary G_*=(A²/N)z_*, the normalized E_w terms other than its curvature term are bounded above by O(G_*/A)=O(A z_*/N), using N≥A and z_*≥const. Its normalized curvature term is
       E_w/A² (curvature) = A⁴ z_*^{7/2}/N³.
This dominates A z_*/N because A³/N² grows by a fixed power on every native adjacent ray (A³/N²=T^[1−(17/3)δ]/C₀²≥T^[1−(19/3)δ]). The normalized E_y terms of (11) other than its curvature term are bounded by O(z_*), since L/N≤z_* and √z_*≲z_*. Its curvature term is the same A⁴ z_*^{7/2}/N³. This is ≤O(z_*) because the definition of z_* is exactly
          (A⁴/N³) z_*^{9/2}=ρ^{4/3}/C₀²≲1.
Consequently the normalized product of the two energies at the boundary is O(ρ^{4/3}/C₀²), and (12) is endpoint-compatible. Monotonicity of each positive upper-bound expression extends this to all smaller G≥1. In the very small actual windows with L bounded the same upper bounds cover them or the physical product-angle condition is empty; on all native rays N/A grows polynomially, so L=NG/A≫1 for G≥1. The d=0 sector remains separately at the already proved O(X^ε A K H). Continuous terms are again negligible by the common smooth t partition. No approximation to the finite digits or product masks was used.

In explicit scales this yields the uniform native high-band endpoint cutoff
 \[
       \boxed{\displaystyle G\lesssim G_*=
       B^{7/9}K^{-1/3}ρ^{38/27}C₀^{-7/9}.}                  \tag{13}
 \]
At exact balance it is G≲K²=T² as C3-394. On adjacent rays 0≤δ≤.1 with C₀≤ρ^{-1/3}, the uniform power is G≲T^(2−19δ/9), improving the earlier direct native-scale uniform G≲T^(2−17δ/3) from the C3-394 shell on skew rays. This is a new reciprocal-gap companion and weighted two-energy transfer, not a claimed breakthrough on the larger-gap complement. Entire native band still exceeds endpoint by the bound of §5; larger gaps remain unconstrained at endpoint. No full centered variance or global exponent is inferred. This section has passed independent mathematical cross-check and root review.

Final §7 review: PASS for the exact curved equality center, Fejér and van der Corput estimate, reciprocal and radical resolution and dyadic tails, and the skew algebra at the boundary. The comparison with C3-394 is made on their common native-scale range (in particular C0 comparable to one for the prior highest outer U). Larger gaps and the whole covariance remain open.
