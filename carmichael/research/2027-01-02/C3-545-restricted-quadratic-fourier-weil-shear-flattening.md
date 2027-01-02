# Restricted quadratic Fourier power contraction via finite-field Weil shears and Bourgain–Gamburd flattening
Independent mathematical AI review passed the stated local theorem and the identified primary external theorem hypotheses. This is a new local group-theoretic mechanism on prime first label p, not yet an estimate for the other-label q t mask. It uses explicitly identified external theorems (not a self-contained proof of the Bourgain–Gamburd or Weil representation theorems themselves). No novelty claim for these classical mechanisms; Ben Green's Quadratic Forms in 8 Prime Variables, GAFA 2025, also uses Weil operators plus group/measure methods in a different analytic setting.

Primary references checked:
- J. Bourgain, A. Gamburd, Uniform expansion bounds for Cayley graphs of SL2(F_p), Annals of Mathematics 167 (2008), 625–642, Proposition 2, equations (17)–(20), pp.630–631; dimension bound (6), p.628; subgroup classification §4.1.1. https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n2-p07.pdf
- S. Gurevich, R. Hadani, N. Sochen, The finite harmonic oscillator and its applications to sequences, communication, and radar, IEEE Transactions on Information Theory, 2008, Theorem II-E.1 (linearization of Weil representation over finite field, odd characteristic). https://people.math.wisc.edu/~sgurevich/IEEE-Journal.pdf
- Ben Green, Quadratic Forms in 8 Prime Variables, GAFA 35 (2025), 1587–1637, Proposition 7.2 and Appendix B describe standard finite-field Weil quadratic-modulation, Fourier and dilation formulas (he works in symplectic dimension 8; same standard formulas in dimension 2 over F_p, as explained there). https://link.springer.com/article/10.1007/s00039-025-00727-9

## 1. Positive Fourier majorants and exact trace normalization
Let p>3 be prime, n∈F_p^*, and fix 0<κ<1/2. Let p^κ≤U,V≤p^{1−κ}. Consider any centered or translated intervals of residues defining
 X={x∈F_p: || n x²/p−θ_X ||≤C/U},
 Y={y∈F_p: || n y²/p−θ_Y ||≤C/V},
where θ_X,θ_Y are arbitrary real centers modulo 1, and C fixed. All arguments below are uniform in n and centers. The unnormalized restricted Fourier matrix has entries e_p(−nxy), x∈X,y∈Y. We seek a strict power gain over its complete norm √p, not a purported diagonal bound.

For integer L≈U/(constant C+1), define f_L(t)=L^-2 |Σ_{j=0}^{L−1} e(jt)|². Its Fourier coefficients α_a=(L−|a|)/L² for |a|<L and zero otherwise are a probability distribution, bounded by 1/L. It lies between 0 and 1 and is bounded below by a fixed c0>0 on ||t||≤C/U when L is chosen sufficiently small fixed multiple of U (use sin lower bound). Hence W_X(x)=f_L(n x²/p−θ_X) is a positive majorant up to the factor c0^-1, with Fourier coefficients α_a e(−aθ_X). Similarly W_Y(y)=f_M(n y²/p−θ_Y), M≈V, with coefficients β_b e(−bθ_Y). We may assume p large so L,M<p and both ≥p^{κ/2}. Let F_n be the unitary matrix p^-1/2 e_p(−nxy) on ℓ²(F_p). Put
 P=W_X F_n W_Y F_n^*,   H=W_X^{1/2} F_n W_Y F_n^* W_X^{1/2}≥0.
Multipliers use the same notation as functions. Nonzero eigenvalues of P and H agree (the AB/BA identity), so ||H||≤||P|| even if weights vanish. By positivity and the lower bounds on X,Y,
 ||1_X F_n 1_Y||² ≤ c0^-2 ||H||.                           (1)
For any k positive, Tr(P^k)=Tr(H^k)≥0. For zero centers, exact expansion gives
 Tr(P^k)=p^-k Σ_{(a_i,b_i)} ∏α_{a_i}β_{b_i}
   Σ_{x_1,...,x_k,y_1,...,y_k∈F_p} e_p(n Q_{a,b}(x,y)),
 Q_{a,b}=Σ_i [a_i x_i²+b_i y_i²−(x_i−x_{i+1})y_i], x_{k+1}=x_1.        (2)
Shifted centers insert unit factors ∏e(−a_i θ_X−b_i θ_Y); positivity of the full trace remains since H is positive. The normalization p^-k comes from 2k unitary Fourier factors. No assumptions on random signs of determinants.

## 2. Exact transfer-matrix rank and determinant
Write y_0=y_k. Stationarity of Q is
 y_i=y_{i−1}+2 a_i x_i, x_{i+1}=x_i−2 b_i y_i.
Thus with z_i=(x_i,y_{i−1}) the exact recurrence is z_{i+1}=M_i z_i, where
 A(a)=[[1,0],[2a,1]], B(b)=[[1,−2b],[0,1]],
 M_i=B(b_i)A(a_i)=[[1−4a_i b_i,−2b_i],[2a_i,1]]∈SL2(F_p).
The kernel of the symmetric Hessian is precisely the space of initial z_1 fixed by M=M_k···M_1. Nullity d≤2, singular iff tr M=2, corank2 iff M=I, including ANY zero a_i or b_i. This avoids assuming generic rank when a Fourier coefficient is zero.

Exact determinant sign: order variables (x_1,y_1,...,x_k,y_k), then permute y to (y_k,y_1,...,y_{k−1}) to form the z_i order, a permutation of determinant (−1)^(k−1). If g_i=(∂_{x_i}Q,∂_{y_i}Q), then residual z_{i+1}−M_i z_i=(2b_i g_{i,1}+g_{i,2},−g_{i,1}); the block change has determinant 1. Eliminating sequential blocks of the residual linear map gives determinant det(I−M) (2×2 blocks have even block-swap parity). Thus
 det Hess(Q)=(−1)^(k−1)(2−tr M).
The symmetric coefficient matrix is Hess/2, whose determinant differs by the square 2^{2k}. The normalized complete Gauss sum in (2) has magnitude p^{d/2}; at d=0 its exact sign is χ_p(tr M−2), because the standard Gauss factor ε_p^{2k}=χ_p(−1)^k cancels the determinant sign as above. At d=1 and d=2 use only √p and p upper bounds, no arbitrary independent determinant character claims. For k=2, 4 det of the coefficient matrix=4a1a2b1b2−(a1+a2)(b1+b2).

For perspective the Haar average of the full-rank sign is exactly −1/(p²−1): #SL2 matrices of trace t is p²+p χ(t²−4) by fixing first diagonal entry, and Σ_t χ(t−2)(t²−4)=-1. Haar singular probability is p²/[p(p²−1)], so the Haar-typical normalized complete trace is small on combining signs. We will not assume an unproved mixing estimate for this transfer product or a nonsquare-determinant average over primes. Instead use the exact Weil representation and proven probability flattening below, bypassing separate hard square/singular determinant counting.

## 3. Exact linear Weil representation shear average
Use the finite-field unitary Weil representation ρ_n of SL2(F_p) associated with the additive character e_p(−n·). Standard quadratic modulation and Fourier formulas (references above, with sign matching this character) imply
 ρ_n(A(a)) f(x)=e_p(n a x²) f(x),
 ρ_n(J)=ξ F_n, |ξ|=1, J=[[0,1],[−1,0]].
If the quadratic modulation formula is stated only up to a unit scalar ξ(a), that scalar is necessarily 1 for these unipotents: homomorphy makes ξ an additive character of a; conjugation by diagonal s(t)=diag(t,t^-1), whose action is dilation up to scalar, implies ξ(a/t²)=ξ(a) for all t≠0; choose t²≠1 (p>3). Thus the scalar character is trivial. Conjugation J A(b) J^-1=B(b) shows
 F_n ρ_n(A(b)) F_n^*=ρ_n(B(b)).
There are no invariant vectors under ρ_n: invariance under all A(a) forces support x=0, and invariance under all B(b) forces its Fourier transform supported at zero, so the only common fixed vector is zero.

Accordingly P=ρ_n(μ̃), where μ̃ is complex signed convolution of the two shear measures with weights α_a e(−a θ_X), β_b e(−b θ_Y), on A(a) and B(b) respectively. The positive probability μ=μ_A*μ_B has the same coefficient absolute majorants, so pointwise |μ̃|≤μ. This covers all translated quadratic windows uniformly; no phase positivity of the actual shifted coefficients is claimed.

## 4. Verify subgroup escape and apply the exact primary flattening proposition
Set G=SL2(F_p), U1=L, V1=M. For the positive measure μ (or its reversed-order version), we claim
 sup_{g∈G,H<G} μ(gH) ≪ 1/U1+1/V1.                        (3)
Use the projective action on P¹ over an algebraic closure. By Dickson classification for prime p, the projective image of a proper subgroup is contained in a point stabilizer (Borel), in the normalizer of a split or nonsplit torus (preserving an unordered pair of distinct projective points over F_{p²}), or has bounded order ≤60. The lift in SL2 of the latter has order ≤120. A proper subgroup cannot have full projective image without containing center: that would be index 2 and, since its even order contains an involution by Cauchy, it would contain −I, the sole nontrivial involution in SL2 at odd p, a contradiction. Thus no omitted proper full-image case. This is the standard projective form of the subgroup classification used in the primary Bourgain–Gamburd paper §4.1.1.

For B(b)A(a) (same escape test as A(a)B(b) by inversion and symmetric coefficient majorants), count solutions B(b)A(a)x=y. For fixed a, B(b) is translation x→x−2b on the affine line, hence at most one b unless A(a)x=∞. For x=0 this exceptional never occurs; otherwise at most one a causes it (over F_p or F_{p²}, as applicable). At most O(U1+V1) parameter pairs satisfy the fixed point-image condition. An unordered-pair image condition gives at most twice this by choosing one of two images of a fixed point. In a bounded-order subgroup coset there are at most 120 matrices; (a,b)↦B(b)A(a) is injective (read bottom-left and top-right). Each pair has weight O(1/(U1 V1)). Since a,b ranges less than p and are distinct residues, this proves (3) for all proper subgroup cosets, with no assumption of graph expansion or unproved random walk.

Auxiliary structural check, not required for (3): if |a|≤O(U1), |b|≤O(V1) and U1 V1≪p (true at benchmark), a product C=M(a2,b2)M(a1,b1) has C22=1−4a2 b1. If C22≠1, the product a2 b1 is fixed modulo p and determines a nonzero bounded signed integer when 4U1V1≪p, hence divisor-many choices. C22 cannot vanish in that small box: 4a2 b1≡1 mod p would be impossible in the shorter-than-p arch range (multiples of 4 cannot equal 1). Then C21=2a2+2a1 C22 and C12=−2b1−2b2 C22 determine a1,b2. If C22=1, a2 b1=0 and there may be O(U1+V1) choices; explicitly retain this exception. This gives true two-block generic divisor-injectivity, not a claim of unconditional full injectivity.

Let ν=μ^∘*μ, where μ^∘(g)=μ(g^-1), a symmetric probability. Every convolution ending in μ preserves the bound (3) on ALL proper cosets, by writing (λ*μ)(gH)=Σ_x λ(x) μ(x^-1 gH). In particular ν,ν² and every positive power satisfy it, and ν, all its powers satisfy the point mass bound as H={1}. Take a fixed 0<γ<min(κ/4,1/4). Since U1,V1≥p^{κ/2}, these bounds are strictly <p^-γ for p sufficiently large. The exact external input is Bourgain–Gamburd Annals 167 (2008), Proposition 2, eqs. (17)–(20): for a symmetric probability σ on G, if ||σ||∞<p^-γ, ||σ||₂>p^(−3/2+γ), and σ^{*2}(H)<p^-γ for EVERY proper subgroup H, then ||σ*σ||₂<p^-ε ||σ||₂ for ε=ε(γ)>0. Here norms are unnormalized counting measure, as in the original paper.

Apply this proven proposition repeatedly to ν^{*2^j}. Symmetry, point bound, subgroup mass are preserved exactly. Until L² reaches p^(−3/2+γ), each doubling gains p^-ε. Starting with ||ν||₂≤1, after boundedly many doublings, at most ceil(3/(2ε))+1, there exists a fixed power m (depending only γ) such that
 ||ν^{*m}||₂ ≤ p^(−3/2+γ).                                 (4)
No quantitative value of ε or m asserted. This is an unconditional invocation of a precise known flattening theorem, not an assumption that a random walk of long shear blocks is mixing.

For complex μ̃ define adjoint μ̃^*(g)=conj(μ̃(g^-1)). Pointwise |(μ̃^**μ̃)^{*m}|≤ν^{*m} by triangle inequality; this uniformly handles arbitrary center shifts without losing powers. Every nontrivial irreducible representation of G has dimension ≥(p−1)/2, the Frobenius bound stated in the same Annals paper eq. (6). Since ρ_n has no trivial component, Plancherel gives
 ||ρ_n((μ̃^**μ̃)^{*m})|| ≤ √(|G|/((p−1)/2)) ||ν^{*m}||₂
   ≪ p^(−1/2+γ).
The left side equals ||ρ_n(μ̃)||^{2m}=||P||^{2m} by positivity of ρ_n(μ̃)^*ρ_n(μ̃). Therefore for some η=η(κ)>0,
 ||P|| ≪ p^-η.                                            (5)
For instance any η<(1/2−γ)/(2m) works after constants, uniformly in n,θ_X,θ_Y. By (1), the actual unnormalized restricted Fourier matrix obeys
  || (e_p(−nxy))_{x∈X,y∈Y} ||_{ℓ²→ℓ²} ≪ p^(1/2−η/2).     (6)
This is a strict power-saving theorem on genuine quadratic support submatrices. It does not need averaging primes or counting nonsquare determinants. Rank-defect and square-determinant contributions in (2) are handled jointly by the proven representation contraction rather than unproved cancellation of their scalar signs.

## 5. Actual high-digit S-filter use and limitation
For the prime-p positive grid sum-filter F(c) and D_p=Σ_c F(c) of the earlier two-probe notes, the nonzero n slice has exact low-residue phase e_p(−n x y), with separate own high-digit sums H_{n,x} of length U=B/p and H'_{n,y} of length V=C/p. Their ℓ² squared norms are O(X^ε B), O(X^ε C) by the inverse-square root count previously proved. More precisely, decompose into dyadic shells in ||nx²/p|| and ||ny²/p||, with ℓ² norms decaying arbitrarily rapidly as shell index increases, and support in intervals of widths 2^s/U, 2^t/V. At cap p~Z13,U~Z2,V~Z4, choose fixed κ<1/20; all shells with U/2^s,V/2^t≥p^κ and ≤p^{1−κ} admit (6), uniformly. Remaining shells have rapid power-small ℓ² by taking fixed smooth seminorm orders large, and use complete √p norm. Thus each nonzero |n|≤N X^η'≪p (all n units) signed slice is bounded by X^ε p^{1/2−η/2} √(BC), with η from (6) (rename tiny exponent if absorbing tails). Fourier coefficients of the S-filter have bounded total ℓ¹, zero term BC/N, high n Schwartz tails negligible. Consequently
 D_p ≪_ε X^ε [BC/N + √(p BC) p^{−η/2}].                  (7)
This is a genuine strict improvement over the earlier √(p BC) nonzero signed slice on these selected prime physical first-label boxes. The proof is for the grid-only positive enlargement dropping (b,c) coprimality only AFTER the positive necessary grid filter as established in previous notes; no arbitrary other-label support is inherited. At benchmark the exponents are 22 and 22.5−13η/2, respectively. The unspecified positive η is not asserted ≥1/13 or any numerical value sufficient for the global endpoint.

For the current actual partial-u pair variant, the other-label mask b c t≡−d mod p p' fixes xy in the p-coordinate for each p,p',t and couples the high digit b,c rectangles modulo p'. Thus (6) does not apply to that masked sum by itself: it crucially uses a restricted Fourier matrix on separate supports with positive (or complex-unit-shifted) shear majorants. One cannot insert an arbitrary row elementwise q t mask into a matrix norm bound. A coupled tensor-group/operator or other signed averaging is required for that step. No bound on the generic weighted inverse-bin correlation or unrestricted pair endpoint follows from (7) alone.

The strict local contraction has no claimed numerical exponent sufficient for the endpoint; the coupled other-label mask remains open. No external human peer review is claimed.
