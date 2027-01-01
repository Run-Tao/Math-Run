# Reversed rational homogeneous sum: actual-factor radial resonance and transfer limitation

January 1, 2027. A proposed reversal of the rational extension of C3-336 attempts to give new actual large-a-gap coverage. The rational extension holds for an unweighted smooth product-label sum. The full transfer with actual product factorizations does not follow from that statement. The exact radial zero mode can be justified separately, as below. The nonzero modes remain open at the stated cutoff.

Canonical source: https://github.com/Run-Tao/Math-Run/blob/dot/c3-reviewed-20270101/carmichael/research/2027-01-01/C3-336-centered-x-signed-joint-denominator-average.md .

## 1. The smooth unweighted rational lemma passes

Use N_i≍N′, d=N_2−N_1≍L₀=N′G/A, U=(√N_1−√N_2)^2. For w=u/v>0 reduced and a uniformly smooth compact weight W(N/N′,d/L₀), the proof of C3-336, section 2 applies with real w throughout the low-parameter, nonstationary and exact Morse angular estimates. In the central regime the radial coefficient is κ=w+b−p−w²/(w−b), with integer p,b, and w−b≍w. Put D_1=u−vb,D_2=u+vb−vp. Then
\[
 D_1D_2-u²=vE'_v,\qquad
 E'_v=-up+vb(p-b),\qquad
 \kappa=E'_v/D_1.
\]
This checks all signs and the integer modulus saving. For fixed integer E′ the equation D_1D_2=u²+vE′ has divisor-many pairs and determines p,b. Each height is polynomial. The zero right side cannot occur on the occupied support D_1≍u>0 and D_2 may be zero only when κ has magnitude ≍w; this is nonstationary radial decay and contributes negligible error after arbitrarily many integrations by parts. With radial derivative estimates as in the source, the weighted count of central modes is
\[
 X^\epsilon\sum_{E'}(1+N'|E'|/u)^{-C}
   \ll X^\epsilon(1+u/N').
\]
The common per-mode amplitude is N′^(3/2)/√w. This proves exactly
\[
 S(u/v)\ll X^\epsilon\{N'^{3/2}/\sqrt w+v\sqrt{N'w}\}
\]
for uniformly smooth unweighted W. Low-parameter branches were already bounded by the first term without using integrality in the source. No numerical experiments are needed.

The proposed budget arithmetic also passes **for such a smooth unweighted model**. In the a-gap covariance w=a(a+Δ)/Δ≍A²/G, P′=N′ρ². Sum over O(AG) a,Δ and multiply by the stationary prefactor (H²/B)/√(P′G), divide by the target P A K Hρ^(−1/3), use H/B=Kρ². The two ratios are
\[
 G P'\rho^{-2/3}/(P A),\qquad
 A v\rho^{4/3}/P .
\]
With P′≲P this gives G≤Aρ^(2/3) for the first term. Allowing bounded-variation factor C₀ in the second term gives the formal cutoff v≤Kρ^(−1/3)=T^(1+5δ/3) after P≍C₀BKρ². At balance v∼G=A, the unweighted second term indeed gives T^14 versus target T^12.

## 2. The missing actual-factor transfer

The actual C3-336 pair sums have N_i=k_i |ell_i| with true factorization weights and stationary weights depending on those choices. C3-336 avoids assuming those weights smooth: it performs cancellation in a first, and only then enlarges a positive count in (N_1,N_2) and inserts X^ε divisor multiplicities. Reversing the sum and taking a signed Poisson estimate in N_1,N_2 does not permit the same argument: a bounded divisor weight cannot be dropped from a signed exponential sum. Consequently the unweighted statement does not justify this change of order.

One valid way to start the reversed-order proof is to fix actual k_1,k_2≍K and Poisson the long factors ell_1,ell_2, continuing to use N=N_1=k_1 ell_1,d=N_2−N_1. The Jacobian relative to the unweighted sum is (k_1k_2)^(-1). Its dual linear term pN+bd has p=r_1/k_1+r_2/k_2,b=r_2/k_2 with r_1,r_2 integral. Thus
\[
 w-b=\frac{u k_2-v r_2}{v k_2},\quad
 w+b-p=\frac{u k_1-v r_1}{v k_1},\quad
 (u k_1-vr_1)(u k_2-vr_2)-u²k_1k_2=vE',
\]
where E′=−u(k_1r_2+k_2r_1)+v r_1r_2 is integral. Now the radial coefficient is
\[
 \kappa=\frac{E'}{k_1(u k_2-v r_2)},
\]
and the denominator has scale u k_1k_2, not u. The same divisor enumeration for fixed factors and E′ still holds. It yields the upper count 1+u k_1k_2/N′, and the common integral factor is N′^(3/2)/(k_1k_2√w). Therefore the fixed-pair bound with uniform smooth weights is
\[
 X^\epsilon\left\{
      \frac{N'^{3/2}}{k_1k_2\sqrt w}+v\sqrt{N'w}
     \right\}.
\]
Summing over the O(K²) actual k pairs leaves the first term of the unweighted bound intact but gives K² times the second term. The unweighted bound cannot be inferred for this actual weighted sum. This calculation is not a lower bound or a no-go theorem for more sophisticated averaging over the actual k pairs: it identifies the specific lost factor in the ordinary fixed-k completion.

## 3. Exact radial zero mode is a valid separately scoped result

For the actual stationary weights, the verified local derivative bounds in the later self-dual/localized mixed proof also apply in the present order: at fixed a,Δ,k_1,k_2, use normalized N/N′ and d/L₀ coordinates. Homogeneous root differences divided by G√N′ have bounded derivatives in these coordinates; the exact critical denominator there has size ρ on the support. Consequently x_*/B and the smooth physical cutoffs have normalized derivatives O_j(ρ^(-j)), using a smooth cutoff of the nonvanishing denominator divided by ρ. The finite +1 correction retained as a phase factor is O(C₀) with derivatives O_j(C₀ρ^(-j)). Direct normalized long-factor weights are smooth at fixed short factors. Thus the weight has derivative scale D₀=C₀/ρ, not uniform O1 in all adjacent boxes. This is the same verified quotient computation as in C3-339 and the later localized derivative transfer, with d/L₀ a local product-difference variable.

The homogeneous angular parameter is Λ=w L₀²/N′≍N′G, which exceeds D₀² by a fixed power when L₀≫1 on the high dyad. Therefore the exact angular Morse/shell integration in C3-336 gives size O(Λ^(-1/2)) without extra D₀ loss, and y derivatives O_j(Λ^(-1/2)D₀^j). Indeed on the central |xi|≤Λ^(-1/2) region bounded amplitudes suffice; on dyadic shells each derivative of the amplitude costs D₀|xi|≤O(2^k) because D₀≪√Λ, while the oscillatory shell parameter is 2^(2k). The phase-derivative factors are absorbed by enough integrations. Nonstationary dual modes are similarly negligible since the indices have polynomial cardinality and derivative scale is small relative to the separated parameter. This is applicable with the 1/(k_1k_2) Jacobian.

In particular the exact transformed E′=0 branch has only divisor-many dual modes per k_1,k_2. Its contribution is bounded by N′^(3/2)/(k_1k_2√w) with X^ε loss and no radial derivative factor D₀. Sum actual k choices and then a,Δ as above. This proves the claimed first-term budget G≤Aρ^(2/3) for that **exact radial resonance branch of the actual transformed sum**. It does not remove all original tuples in these gap dyads, since the nonzero radial branches also contribute. No assertion about near-nonzero modes follows from this isolated resonance.

For nonzero E′, the radial derivative scale D₀ broadens the count. The bound from this completion alone is
\[
 \sum_{E'\ne0}(1+N'|E'|/(D_0 u k_1k_2))^{-C}
     \ll D_0 u k_1k_2/N',
\]
where the sum of nonzero integers permits this expression without a separate +1. Thus the nonzero term after summing actual k choices is at most X^ε D₀ K² v√(N′w). The corresponding endpoint condition would be
\[
 v\lesssim P/(A\rho^{4/3} D_0 K²),
\]
which is below one at balance and on the named adjacent scales. Hence this valid direct weighted proof does not establish the advertised composite-gap deletion. A signed joint average across the actual factorization lattice, or another argument exploiting those weights, is still necessary.

## 4. Audit classification

- Reversed rational formula and the unweighted smooth S(u/v) estimate: PASS.
- Unweighted algebraic scale conversion: PASS.
- Exact radial-zero branch with actual factorization weights: PASS by the separately checked argument in §3, a scoped transformed-mode deletion, not a whole-gap result.
- Claimed actual nonzero-residual composite-gap deletion at v≤T^(1+5δ/3): NOT ESTABLISHED by this reversal; missing factorization-weight cancellation and derivative bookkeeping. The unweighted auxiliary bound alone cannot be advertised as an actual C3 consequence.
- Numerical identity checks cannot establish the missing signed weighted transfer.

Independent mathematical cross-check passed the exact fixed-factor normalization, divisor count, derivative budget, Morse shell treatment and the zero-mode endpoint scope. Internal AI review, not human peer review. The global candidate and endpoint status are unchanged.


## 5. A genuine repair of part of the nonzero branch by actual local divisor completion

This section supplies a separate proof of a restricted nonzero sector using actual factor weights. It uses the independently reviewed local pair-sum divisor completion (section 2 of C3-371, `C3-371-weighted-root-pair-sum-small-denominator-near-sector.md`) to keep the true k-factor weights rather than losing K². It recovers the claimed balance-scale composite-denominator cutoff, with an explicitly different adjacent cutoff. No generic near-resonance estimate follows.

Retain the actual fixed-k Poisson from §2 above, and put X_*=A²N′, Q=AK, N′=RK (R here denotes the actual comparable long Fourier-factor dyad, not the outer scale if smaller). As before w=u/v=a(a+Δ)/Δ≍A²/G. The central angular stationary equation in the positive orientation gives r_2/k_2=b=w(1−1/r), r=√(1+d/N) with d/N≍G/A. Thus b≍A>0. Also

  r_1/k_1 = p−b = w−w²/(w−b)−κ = −w(r−1)−κ.

The radial modes with |κ| larger than a sufficiently small constant times A are negligible by the exact radial derivative decay proved in §3 (N′A/D₀ grows by a fixed power and the total label/mode count is polynomial). On the remaining modes r_1/k_1≍−A. Both dual indices are therefore nonzero, |r_i|≍A k_i≍Q, and the signed reduced frequencies α_i=k_i/r_i satisfy the genuine comb size |α_i|≍1/A. Grouping all k_i,r_i into a reduced signed α_i=p_i/d_i preserves a coefficient majorant O(A/d_i): the multiplicity is O(Q/d_i), and each input weight 1/k_i is O(1/K). These are actual dual factor labels, not an unweighted replacement of the original product factors.

The exact residual numerator now has the simple reciprocal meaning

  E′=v r_1 r_2−u(k_1r_2+k_2r_1),
  β₀=v/u=Δ/[a(a+Δ)]=1/a−1/(a+Δ),
  β=α_1+α_2=k_1/r_1+k_2/r_2,
  β₀−β=E′/(u r_1 r_2).

Since κ=E′/[k_1(u k_2−v r_2)] and u k_2−v r_2≍u k_2, it follows uniformly on the relevant central support that

  N′|κ| ≍ X_* |β−β₀|.

Hence the exact radial decay is at most a constant times (1+X_*|β−β₀|/D₀)^(-C), after adjusting fixed comparability constants. The same statement holds for both orientations/conjugates. We now apply the actual near-pair divisor bound directly, not a smooth unweighted Poisson sum after this step. For a fixed reduced nonzero β₀=v/u with u≍D, the weighted product-pair mass within distance YD₀/X_* is at most X^ε(1+YD₀ D K/R), by that theorem since Q²/X_*=K/R. This includes all exact and near unequal rational pairs; the exact diagonal may instead be treated by §3 separately. Tails beyond its small interval condition are negligible by the exact rapid radial decay. Indeed X_*/(D₀ Q) grows by a fixed power, and all labels and moduli have polynomial height.

We also have a sharper ordinary-center count than a generic rational numerator bound. Fix a gap dyad Δ≍G and reduced center denominator u≍D. Write a=g x,a+Δ=g y with (x,y)=1, and j=gcd(g,y−x)|g. Then gcd(Δ,a²)=g j, and u=aa′/(g j)≍A²/(g j). For fixed g,j the condition y−x is a nonzero multiple of j, of size ≍G/g, leaves at most O(G/(g j)) choices, since a nonempty range has G≳g j. There are O(A/g) choices of x. Thus the number of ordinary label pairs for this (g,j) is O(AG/(g² j)). Sum over g j≍A²/D, j|g, using ∑_{g≲A} τ(g)/g≪X^ε, to obtain

  #actual (a,Δ≍G) with u≍D ≪ X^ε G D/A.              (10)

In particular this count handles gcd(Δ,a²) that exceeds gcd(a,a′); no coprimality of the actual two a labels is required. Combining with the local divisor mass, summing the radial distance shells, gives the total weighted near count on an actual reduced denominator dyad D:

  M_D ≪ X^ε (G D/A)(1+D₀ D K/R).                   (11)

The stationary prefactor from the original x integration is (H²/B)/√(P′G), while the exact angular integral and fixed-k Jacobian give N′^(3/2)/(k_1k_2√w). Their common factor after extracting the two weights 1/k_i into the counted comb is precisely comparable to

  (H²/B) N′/(Aρ),

since w≍A²/G and P′=N′ρ². After dividing by the target PA K Hρ^(−1/3), the ratio for M_D is at most X^ε ℒ M_D/A², with ℒ=ρ^(−2/3)P′/P. This calculation uses the actual leading weights and fixed-k exact angular integral; no separate product-frequency coefficient loss is assumed. The Bounded derivatives of §3 already account for D₀ in (11).

Now put u=D≍v A²/G. The two terms from (11) meet the target whenever

  **v ≲ min(A/ℒ, √(G R/(A D₀ K ℒ))).**           (12)

Summing the dyadic v sectors or equivalent D sectors costs only logarithms. This is a genuine endpoint-compatible deletion for the actual composite reduced denominator sector of the reversed sum, since the mask is on the original a,Δ labels only. At balance and top genuinely far G≍A,R≍A,K=A^(1/3), ℒ,D₀≍1, (12) gives v≲√(A/K)=K=T, matching the Gemini claimed balance cutoff but by an additional true-factor divisor averaging mechanism that their handoff did not contain. Away balance at the top dyad R≍B C₀, P′≍P, G≍A, the second threshold is √(Bρ^(5/3)/K), i.e. T^(1−3δ/2), not their claimed T^(1+5δ/3). At smaller G,R use the exact formula (12). The first term is harmless in this top far regime. For a lower product dyad retain ℒ and the actual R in (12) rather than treating them as top values.

The earlier exact zero radial branch is already controlled by §3; no need to remove it again to apply this positive near-pair upper bound on the selected gap mask. The unconditional unweighted claim of the handoff remains distinct and valid as proved in §1, while this new weighted repair has its own precise cutoff. Generic v≈G≈A remains far outside (12) and requires genuinely signed arithmetic averages rather than the local positive mass bound. Independent mathematical cross-check passed the actual factor-weight repair, exact reciprocal residual, ordinary label count, local divisor mass, and endpoint normalization. Internal AI review.
