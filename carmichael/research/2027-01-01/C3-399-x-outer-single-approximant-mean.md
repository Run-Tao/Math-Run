# Single rational approximant for the outer all-mode average

January 1, 2027. A structural addendum to the audited all-gcd union and fixed-mode outer a,d average. Replace the sum over all differencing frequencies by one Dirichlet approximant per denominator d; this proves a stronger and cleaner selected broad separated top-d bound, but no full covariance claim.

Retain all hypotheses and notation of the preceding all-mode note: \(C(d)\asymp pKB,\ |C'|\ll K|\nu|/B,\ |C''|\ll\kappa=K\nu^2/(pB^3),\ d C'=o(C)\); the exact q-mode denominators r0 divide p independently of d. The actual a-support length is O(ρA). Let L be a fixed integer comparable to ρA that bounds all such moving support intervals and every subinterval. Normalized symbols have Schwartz decay in |ν|/p.

## 1. Retain finite digits without the p-variation loss

The exact finite correction is
\[
 E(a,d)=\frac{U+V-2\sqrt{UV+pd\nu}\,[(ka^2+k'a'^2+1)/(\sqrt{DD'}+\sqrt{kk'}aa')]}d.
\]
The radical quotient has all bounded fixed derivatives in a/A on the compact positive shape patch, so |∂²_a E|≪p/(ρ A²) uniformly in effective ν. For each d choose a point a0 in the actual support interval and write E=E(a0)+E′(a0)(a−a0)+R(a). Incorporate the affine term exactly into the arbitrary real linear and constant terms of the quadratic a-phase. The remaining R has total variation O(p L²/(ρ A²))=O(pρ)=O(1), since p≲C0≲ρ^(-1/3). Retain e(R) in the partial-summation weight at bounded cost. The original smooth coefficient has bounded sup and variation on its actual a-interval as verified previously (radial ν dependence is independent of a up to a small smooth perturbation). Thus the new weight has sup plus total variation O_N((1+|ν|/p)^(-N)), including all retained Gaussian coefficients. No finite digit is dropped.

## 2. One approximant, uniform over the moving support

For each actual positive integer d~A choose a reduced rational b/r, 1≤r≤L, with
\[
 |2C(d)/d-b/r|\le (rL)^{-1}.
\]
Dirichlet approximation gives such a rational; if a tie occurs choose any one. For every interval I of length at most L and arbitrary location, and any real linear coefficient β, elementary differencing proves
\[
 |\sum_{a\in I}e(C(d)a²/d+βa)|²\ll L²/r+L\log(2L). \tag{1}
\]
Indeed bound its square by O(L+Σ_{h≤L}min(L,||2C(d)h/d||^{-1})). In each block of at most r successive h, the rational points are distinct on the 1/r grid. After removing a common real translation their perturbations have size ≤r/(rL)=1/L≤1/r. Therefore O(1) points per block lie in any interval of length 1/r on the circle. Summing by distance classes to 0 costs O(L+r log(2r)) per block. At most 1+L/r blocks occur, proving (1) since r≤L. This is uniform over every shorter partial interval and every β, with the same chosen r.

If r>√L, (1) gives O(X^ε L^(3/4)); all such d cost O(X^ε A L^(3/4)). If r≤√L, its approximation implies the actual product condition
\[
 |bd-2r C(d)|\le E_0,\qquad E_0\asymp A/L .
\]
Here E0≥1 (enlarge by a fixed constant if necessary). The preceding local affine divisor theorem counts all possible d for this r by
\[
 O_\epsilon(X^\epsilon[\sqrt{AE_0}+A(E_0\kappa r)^{1/4}]).
\]
The polynomial height of b is unchanged. Sum the L/√r term of (1) using these counts for r≤√L, allowing overlap if a d admits several approximants. The independent O(√(L log(2L))) term is summed once over the chosen d, not repeatedly over approximants. We obtain
\[
 O_\epsilon(X^\epsilon[A\sqrt L+
 L\sqrt{AE_0}(\sqrt L)^{1/2}
 +LA(E_0\kappa)^{1/4}(\sqrt L)^{3/4}]).
\]
Since E0≈A/L, the second term is A L^(3/4). Relative to A L^(3/4), the last term is
\[
 (E_0\kappa)^{1/4}L^{5/8}
 \ll (Kp)^{1/4} B^{-1/8}\rho(1+|\nu|/p)^{1/2}.
\]
On the live adjacent scales and p≲ρ^(-1/3), the first scale factor is at most T^(-1/8−7δ/12). The extra ν/p factor is harmless by using a higher Schwartz order. Hence one approximant removes the previous curvature-loss factor even for nonzero modes. Restoring the exact finite digit and smooth weight by §1 proves
\[
 \boxed{\sum_{d\sim A}|\sum_a w_d(a)e(\Phi_\nu(a,d))|
 \ll_{\epsilon,N}X^\epsilon(1+|\nu|/p)^{-N}A L^{3/4}.} \tag{2}
\]
Relative to A² the factor is ρ^(1/2)B^(-1/4). No Diophantine distribution assumption on C(d) was used.

## 3. Scale

The exact all-gcd union and mode grouping are unchanged. Per p,k,k',U,V the scalar for each mode is √(BK)ρ/(p^(3/2)r0). Mode summation with 1/r0 costs O(X^ε p), and O(p²B²) carrier pairs are present. The broad factor is √A/(C0ρ B²). Multiplying (2) and summing k,k' and p as before gives the selected contribution
\[
 \boxed{O_\epsilon(X^\epsilon B^{11/4}K^{5/2}\rho^3 C_0^{3/2}).}
\]
Its ratio to the raw broad-cone scale is B^(-1/4)K^(-3/2)ρ^(-1)C0^(3/2)≤T^(-9/4−δ/2). This is fully signed on the same smooth separated top-d sector, with all gcd classes and q-modes retained under the full reduced denominator dyad. It does not allow arbitrary q-masks, nor prove the generic broad covariance. The specialized zero-mode estimate remains stronger. Two independent mathematical cross-checks passed the finite-digit affine remainder, one-rational-approximant quadratic sum, local divisor counts, and outer scale. Internal AI review only.