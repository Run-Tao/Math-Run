# Direct signed mixed reciprocal transfer and exact near-Korselt return

Research conditional reduction, 31 December 2026. Independent AI-assisted mathematical audit and root verification: PASS; external human review pending. This replaces the four separate absolute fourth moments by a single signed B-process with only one rationally twisted frequency. It proves an exact transfer to a near-Korselt integer count, not that count itself. In particular no uniform curvature estimate with growing dilation k is asserted.

## 1. Starting signed integral

Use the already reviewed signed harmonic-cone linearization (C3 high-frequency note): set H=A sqrt(N), S_scale=N λ², n=jk∼N, r∼N, s,t∼S_scale, λ=A/B≈A/C, k∼K, j∼J0, N≈J0 K, J the full Fejér height. The symbol S_scale here is a frequency scale, not the sum of three dual integers below.

The leading contribution, after the radial substitution omega=2 sqrt(r) x, is a fixed constant times the real or imaginary part of a signed sum of integrals
 (A/(J N^(3/2) λ³)) ∫_{omega∼H}
  sum_{k∼K} sum_{n:k|n} sum_{r,s,t}
    U(omega/H,n/N,k/K,r/N,s/S_scale,t/S_scale)
    e(omega(sqrt(n)-sqrt(r)-sqrt(s)-sqrt(t)))
    e(-2 j sqrt(r) ψ*/omega) d omega.
Here U is a normalized compactly supported smooth amplitude of bounded normalized seminorms, apart from the original Fejér and j endpoint. Its stationary variables are
 u=sqrt(s/n)∼λ, v=sqrt(t/n)∼λ,
 φ*=1-u-v bounded away from zero on the support,
 ψ*=u+v+uv/φ*.
The smooth dyadic supports are positive fixed intervals. The prior radial integration by parts permits extending each root sum over its smooth dyadic box after linearization; no narrow cone cutoff is inserted into U. The already established linearization error and off-shell tails are unchanged.

Keep the signed product inside the omega integral. No Fourier series separation and no Hölder inequality are needed for this reduction.

## 2. Endpoint handling and joint stationary phase

Treat k as a discrete parameter and use exactly
 1_{k|n}=k^{-1} sum_{ell mod k} e(ell n/k).
For every k,ell let θ=ell/k∈[0,1). Make a smooth dyadic partition in j=n/k. Away from the upper endpoint j=J the normalized cutoff scale is b=1. Near it, use dyadic distance L_e=J-j∈[1,J] and smooth cutoffs in (J-j)/L_e, with b=L_e/J. On these blocks J0≈J, the n support has width comparable to bN=kL_e and the Fejér factor is O(b). Its normalized derivatives at the block scale bN are O(b). The dyadic partition can be chosen with fixed overlap; it equals the original weights at all positive integer j<J. The endpoint j=J contributes zero. There is no hypothetical layer of width less than one j-unit.

Apply Poisson summation in all four integer variables n,r,s,t. The four oscillatory phases (before including the correction in the amplitude) are
 omega sqrt(n)-(m1-θ)n,
 -omega sqrt(r)+m2 r,
 -omega sqrt(s)+m3 s,
 -omega sqrt(t)+m4 t
after the harmless change of sign of the Poisson labels for negative phases. Relevant positive frequencies satisfy
 w:=m1-θ∼A, a_d:=m2∼A, b_d:=m3∼A/λ, c_d:=m4∼A/λ.
The stationary points are exactly
 sqrt(n0)=omega/(2w), sqrt(r0)=omega/(2a_d),
 sqrt(s0)=omega/(2b_d), sqrt(t0)=omega/(2c_d).
The phase values sum to Ω Δ0, where Ω=omega²/4 and
 Δ0=1/w-1/a_d-1/b_d-1/c_d.

Here is the uniformity check for using the coupled correction as an amplitude. In a variable of original scale R, its univariate stationary parameter is Λ_R=H sqrt(R); with a narrower n-block of width bN, the effective n parameter after rescaling that block is Λ_N b²=A N b². The smallest such parameter is at L_e=1 with J0≈J, where
 A N/J²≈ A K/J.
At the balanced scales this is T, and on the adjacent ray displayed below it is T^(1-δ/6). The other stationary parameters are much larger. All correction-phase derivatives in the normalized block variables and omega/H are bounded by fixed powers of U0=1+j/B (the block rescaling of n can only decrease its derivatives). In the adjacent ray U0≪T^(δ/2), and the correction is not assumed bounded.

Use the standard parameter-dependent stationary phase expansion to an arbitrarily large fixed order in the four variables (their principal phases are separated, so the Hessian is diagonal and nonsingular). On n-blocks near the endpoint use its block coordinate, and on the other variables their ordinary normalized coordinates. The effective phase parameters tend to infinity by a fixed power. If a stationary point is outside the support with a fixed enlarged-block separation, repeated integration by parts gives arbitrary decay; the same bounds cover all remote Poisson labels. Smooth zero extension handles stationary points leaving the support. In the relevant range, every expansion coefficient is the usual fixed polynomial in derivatives of U and of the correction phase, times stationary powers; after extracting the exponential of the correction at the saddle, no oscillatory correction remains in the coefficients. For any fixed derivative order h in omega at scale bH, the leading coefficient has O(b) seminorms and the higher expansion coefficients have O(b) times powers of (A K/J)^(-1) and fixed powers of U0. Choose the expansion order and the needed derivative orders first, then δ sufficiently small. The higher terms have bounded O(b) seminorms, and the final remainder is smaller than any prescribed fixed negative power of T after multiplication by the stationary amplitude. This follows from the ordinary stationary phase error estimate with fixed derivative orders: each pair of derivatives in the narrow n-block costs the inverse effective parameter A N b², and the remaining derivatives only cost fixed powers of U0. Since all summation ranges have polynomial height and polynomial cardinality, the total remainder and remote tails are negligible. The same argument applies on b=1 blocks, where no endpoint issue occurs.

The leading stationary amplitudes per root variable are R^(3/4) H^(-1/2). Thus their product is
 (N/A)² λ³.
The weighted n sum retains the factor 1/k for each ell. All high-order expansion terms may be retained with these same amplitude bounds; they have the same evaluated phase. This is a genuine joint stationary expansion, not a separation of the correction into Fourier modes with an L1 cost.

## 3. Exact correction and near-Korselt identity

At the four saddles the ratios become
 u0=w/b_d, v0=w/c_d, φ0=1-u0-v0,
 ψ0=u0+v0+u0 v0/φ0.
They are independent of omega. Since j0=n0/k=Ω/(k w²) and sqrt(r0)=omega/(2a_d), the exact evaluated correction phase is
 -2 j0 sqrt(r0) ψ0/omega = -Ω ψ0/(k w² a_d).
Consequently every retained stationary term has the exact carrier phase e(Ω Δ'), with
 Δ'=Δ0-ψ0/(k w² a_d).
The correction is linear in Ω, not a slowly varying weight costing powers of j/B.

For readability use P_d=a_d b_d c_d, Q_d=a_d b_d+b_d c_d+c_d a_d, S_d=a_d+b_d+c_d. Then φ0-w/a_d=w Δ0 and the following identity is exact:
 ψ0 = w S_d/(b_d c_d) - a_d u0 v0 Δ0/φ0.
Indeed subtract the expression with denominator w/a_d in the uv term. Therefore
 Δ'=(1+1/(k b_d c_d φ0)) Δ0 - S_d/(k w P_d).

On a relevant shell |Δ'|≤C W/(A² N), W≥1, it follows that
 |Δ0|≪ W/(A² N)+λ/(k A³).
The additional term Δ0/(k b_d c_d φ0) is consequently at most a negligible constant times W/(A² N), since its multiplier is ≪λ²/(k A²), and the correction of the second summand relative to (A² N)^(-1) is ≪λ³ N/(k² A³). This tends to zero by a fixed power on every relevant top dyadic range. Hence
 |Δ0-S_d/(k w P_d)|≪ W/(A² N).
Multiplying by k w P_d gives exactly
 |k P_d-S_d-n' Q_d|≪ W k Q_d/N,
 n'=k w=k m1-ell∈Z, n'∼k A.
Equivalently
 |w-(k P_d-S_d)/(k Q_d)|≪W/N.
The correction is thus a deterministic shift of the harmonic mean by -S_d/(k Q_d). Its size after multiplying by k is O(λ/A), with the same normalized smooth derivative bounds. It has been retained exactly to within a negligible shell-error factor, not paid for by enlarging the shell by j/B.

## 4. The exact sufficient counting bound and dyadic integration

Define the weighted near-Korselt quantity for W≥1
 M(W)= sum_{k∼K} (1/k) #{
    a_d∼A, b_d,c_d∼A/λ, n'∼k A:
    |k P_d-S_d-n' Q_d|≤C W k Q_d/N
 }.
All dual integers are arbitrary positive integers; no pairwise-coprime or primality condition is imposed. Hard dyadic constants can be enlarged finitely. The map (m1,ell)↔n'=k m1-ell is injective for ell∈{0,...,k-1}; extending its image to all n' in the interval only enlarges the count. This M(W) bounds the mixed reciprocal frequencies after the exact correction.

On a b-block, for any fixed stationary labels, the support in omega is an interval of length O(bH), because the condition n0=Ω/w² in the n-block imposes this (enlarged) interval. Every retained coefficient has O(b) derivative bounds at scale bH after factoring out its stationary phase and stationary amplitude. Repeated integration by parts with e(Ω Δ') therefore gives
 ≪_D b² H (1+b H² |Δ'|)^(-D).
There is no correction-derivative loss, since Δ' is independent of omega. For the b=1 blocks the same formula holds. Sum over shells b H² |Δ'|∼W, W dyadic ≥1, and over labels with weight 1/k. The resulting signed leading bound is
 ≪ X^ε (A/(J N^(3/2) λ³)) (N/A)² λ³ H
       Σ_b b² Σ_W W^(-D) M(C W/b)
 = X^ε (N/J) Σ_b b² Σ_W W^(-D) M(C W/b).
The sum over b is dyadic with b∈[1/J,1]. Any fixed finite smooth-mode seminorms inherited from the original smooth support can be absorbed in X^ε, but no T^(Cδ) correction-phase Fourier cost occurs.

In particular the concrete sufficient theorem is
 M(W) ≪_ε X^ε W A³ K/(λ² N),
uniformly for W≥1 in the relevant polynomial-height range. For W≥N/K this follows trivially by counting each possible n' (O(1+W k/N)), so only 1≤W≤N/K is genuinely needed. Under this theorem, the dyadic sum Σ_b b² M(W/b) is bounded by the same expression with W times Σ_b b, and the W shells are summable. The signed contribution would then be
 ≪ X^ε A³ K/(J λ²).

Balanced scales A=T³,K=T,J=T³,λ∼1,N∼JK give T^7. On the adjacent ray A=T^(3-δ),K=T^(1+4δ/3),J=T^(3+δ/2),λ∼T^(-δ),N∼JK, the predicted bound is T^(7-δ/6+ε), a strict gap-adaptive saving after choosing ε≪δ. A supplementary boundary term in M(W) of size O(X^ε W A² λ^(-2/3)) would still be at the T^7 scale on that ray. The displayed sufficient theorem is stronger than necessary but clean.

## 5. Relation to nearby-hypersurface estimates and open status

For balanced λ∼1, fix a_d,b_d,c_d and write f=(1/a_d+1/b_d+1/c_d)^(-1). The count is essentially weighted k∼K points with ||k f - S_d/Q_d||≪W k/N. Project by c_d∼A:
 f/c_d=φ(a_d/c_d,b_d/c_d),
 φ(x,y)=(1+1/x+1/y)^(-1).
This fixed positive-domain graph has a nondegenerate Hessian; in fact the harmonic mean is strictly concave on the transverse coordinates. Thus fixed-k nearby-hypersurface theory is highly relevant. [Huang, The density of rational points near hypersurfaces (Duke Math. J. 169 (2020); arXiv:1711.01390)](https://arxiv.org/abs/1711.01390), gives for a fixed nonvanishing-curvature surface a bound of main density plus Q² exp(O(sqrt(log Q))) in ambient dimension 3. However its constants depend on the surface, and our vertical dilation k grows as A^(1/3); moreover the adjacent ray is anisotropic.

One cannot remove this issue by taking denominator k c_d and applying the fixed-surface theorem to all rational points: the first two numerators and denominator are then all multiples of k, and dropping that restriction loses powers of K. Likewise summing fixed-shift Huang bounds over the k residue classes loses k in the boundary term. In Huang's stationary-phase derivation the Fourier mode j is replaced by l=jk; the dual denominator l ranges up to K/δ_frac rather than 1/δ_frac, with a restriction to multiples of k. Even the natural dual main-density term, if bounded absolutely, gives an extra factor K at δ_frac∼1/A; enlarging the test width balances to a sqrt(K) loss, not the desired uniform estimate. A signed discrepancy treatment or a genuinely uniform restricted-denominator/anisotropic theorem is needed.

The exact near-Korselt return above gives a structural arithmetic interpretation of this missing estimate: it is the original normalized equation with a residual of order A in the dual endpoint box, not a new independent random congruence. No bound of the required strength is asserted. In particular this conditional mixed transfer does not prove the endpoint.
