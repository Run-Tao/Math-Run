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
