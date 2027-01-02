# Prime-averaged natural fourth moment for the total-sum high-digit carrier

2 Jan 2027. Independently cross-checked proof of the stated complete moment, using the cited standard local Fourier and nondegenerate Laurent-sum theorems. This is a COMPLETE fourth moment of a prime-modulus signed carrier, averaged over primes p~C; it does not transfer to weighted H_p or to the physical C3 count. Builds on the independently reviewed notes prime-total-sum-carrier-second-fourth-moments §§1–5 and generic-three-variable-total-sum-root-count-completion §§1–5. All hypotheses and exceptional contributions retained.

## 1. Statement and scales

At cap X=Z^99, C~Z^17,H~Z^16,K~Z^5 (a~Z^13,b~Z^15), consider every prime p~C, p>10, and t∈F_p with Q(t)=1+t+t²≠0; let T_p be their number. Let smooth nonnegative weights W_H,W_K≤1 supported in fixed dyadic intervals of lengths O(H),O(K) inside (0,p), with W_H^(n)≪_n H^-n and arbitrary bounded W_K. Fixed scales uniform across p. Write
 L_t(h,k)=h/k+p[t²/Q²+k/(h²Q³)] mod p²,
 F_{p,t}(G)=Σ_{h,k} W_H(h)W_K(k)e_{p²}(G L_t(h,k)).
First fraction is modulo p², bracket modulo p. The theorem under the stated analytic inputs is
 Σ_{p~C prime} Σ_{t:Q≠0} Σ_{G unit mod p²}|F_{p,t}(G)|^4 ≪_ε X^ε C^4 H² K².
This is at natural complete diagonal scale averaged over p (using O(C) primes, no prime number theorem). Our proof gives strict cap margins on the off sum. More generally use all strict inequalities indicated below: H≫K², K,H≪p, H K³≪p², etc., and the off-scale comparisons in §7.

By the reviewed exact decomposition, for each p the fourth is
 T_p(p²−p) E_pers + p² off_p.
The persistent count is ≪_ε X^ε H²K² independently (reviewed). In off_p sum over signed quadruples with ε=(+,+,−,−), product of weights, and low relation p|N. Set ℓ=lcm(k_i), d_i=ℓ/k_i, N=Σ ε_i d_i h_i, j=N/p∈Z and C_0(r)=Σ ε_i/(k_i r_i²), r_i=h_i/k_i mod p. This ℓ version equivalent to product denominator version since ℓ unit modulo p and ratio ℓ/j unchanged. j=0,C_0≠0 gives negative centered term −T_p/p, and its total absolute ≪_ε H³ K² (reviewed). For j≠0 put L=−ℓ/j mod p, and the remaining signed summand is r_p(L C_0)−T_p/p, r_p(z)=#{t:Q³=z≠0}, r_p(0)=0. Size |j|≪ Hℓ/(pK)≤O(HK³/p)≪p; exact N size ensures no wrapping. We prove sum over p of remaining off_p bounded by O_ε(X^ε C²H²K²).

## 2. Generic joint carry completion, exact nine-to-ten-dimensional extension

Define for any k tuple, ξ_i∈F_p,
 R(ξ,L)=Σ_{r_i units, Σ ε_i r_i=0} e_p(Σ ξ_i r_i)[r_p(L C_0(r))−T_p/p].
The good-k condition and exceptional adjusted frequencies η_i=ξ_i/ε_i (mod simultaneous shift; set η4=0) are exactly those of reviewed generic-three-variable-total-sum-root-count-completion §§2–3. A good k has no subset signed cube-root cancellation Σ_{i∈I} ε_i v_i=0 with v_i³=1/k_i over geometric field. The excluded adjusted frequencies are: (i) equal η_i,η_j; (ii) signed subset cube-root relation with w_i³=η_i²/k_i all relevant η_i nonzero; (iii) η_i=c/(k_i r_i³)−θ on subset |I|≥3 with c,r_i nonzero and both Σ ε_i r_i=Σ ε_i/(k_i r_i²)=0. The union lies in a proper algebraic set of bounded degree in the adjusted three frequency coordinates, uniformly in k,p (proof in reviewed preceding note).

The joint complete transform is
 R*(ξ,β)=Σ_{j∈F_p*} e_p(β j) R(ξ,−ℓ/j).
Claim: for good k and nonexceptional adjusted ξ, |R*|≪p² uniformly in β∈F_p.

Use exact delta expansion of preceding note with y=Q(t) unit, z=t+1/2, c_0=3/4. In its λ≠0 sum change variable ν=λL=−λℓ/j. The new phase with normalization p^-3 is
 F=−ν j y³/ℓ−ν C_0(r)+θ Σ ε_i r_i+Σ ξ_i r_i
      +μ(y−z²−c_0)+β j,
 over r_i,ν,j,y units, θ,μ,z∈F_p. This gives 10 variables. The λ=0 subtraction centers exactly, including C_0=0; all three delta normalizations retained. ξ and β are additive frequency parameters, β=0 permitted.

Newton-face verification: monomials A=−ν j y³/ℓ, B_i=−ν ε_i/(k_i r_i²), C_i=θ ε_i r_i, D_i=ξ_i r_i, E=μ y, F_z=−μ z², G=−c_0 μ, J_β=β j (when β≠0). Split θ,μ,z into zero/nonzero strata; μ=0 allows summing z freely, factor p. For face excluding origin choose exposing weights max 1; write l,u,d,s,v,w,x_i for ν,j,y,μ,z,θ,r_i weights. If F_z present its z derivative nonzero. If E or G appears, μ derivative requires both, hence s=1,d=0. To cancel y derivative must include A. To cancel j derivative of A must include J_β, so β≠0,u=1,l=0. Any B_i on face then x_i=−1/2, D_i absent there; critical derivative requires C_i, w=3/2. All C_i on face have x_i=−1/2 and must pair with B_i. θ derivative gives Σ C_i=2Σ B_i=0, contradict ν derivative A+Σ B_i=0. If no B_i the ν derivative is already nonzero. Thus no critical face involving μ. If no μ term present and A present, y derivative is nonzero. If J_β alone appears without A, j derivative nonzero. Remaining possible critical faces contain only B_i,C_i,D_i. Their weights and equations are EXACTLY the previously reviewed B,C,D classification with l now ν weight: r_i derivative requires at least two terms; distinct pair types cannot coexist except l=3,w=0, where all active indices have B,C and optional D. BC pairs contradict good k, BD pairs contradict exclusion (ii), CD equality contradicts (i), triples force (iii) or equal η on two indices. No other critical face.

Full dimension of support plus origin: if μ≠0, μ constant term and E fix μ,y in annihilator; if z present F_z fixes z; A fixes l+u; any D nonzero (guaranteed by exclusion (i)) fixes one x_i and B_i then fixes l, hence u and all x_i; C_i fixes w if θ present. Thus all strata with μ≠0 have full dimension at most 10. If μ=0, z free factor p; if β≠0, J_β fixes u, B,D fix l,x_i, A then d, C fixes w if present, so full dim ≤8. If μ=0,β=0, substitute q=j y³ (both units) and sum q≠0 e_p(−ν q/ℓ)=−1, y free factor p; z free factor p. Remaining phase only B,C,D with dimensions ≤6, nondegenerate by same classification, full dim by B,D,C annihilator. Apply Fu nondegenerate Laurent theorem arXiv:math/0607164v2 Corollary 0.2 to each torus, coefficients and exponents as verified, constants uniform; raw p^5 /p³ in first case, p·p^4/p³ in second, p²·p³/p³ in last. All give O(p²), proving claim generically.

## 3. Uniform joint bound for good k, including every exceptional ξ, from one-variable local Fourier monodromy

We prove |R*(ξ,β)|≪p^(5/2) for EVERY ξ,β when k good. This is needed for weighted exceptional-frequency mass. No independence of trace functions assumed.

For c∈F_p* define
 T_c(ξ)=Σ_{r_i units,Σ ε_i r_i=0} e_p(c C_0(r)+Σ ξ_i r_i)
        =p^-1 Σ_{θ∈Fp} ∏_{i=1}^4 S_{c ε_i/k_i}(ε_i θ+ξ_i),
 S_d(ω)=Σ_{x∈Fp*} e_p(d/x²+ω x).
We claim T_c≪p^(3/2) uniformly for good k. Here is the local-monodromy proof, with exact primary local Fourier hypotheses.

Take the rank-one Artin–Schreier sheaf L_ψ(d/x²) on G_m, extended by zero at x=0. It is geometrically irreducible and has Swan 2 at 0 (pole order 2 prime to p) and is lisse at infinity. Its extension is middle extension since no inertia invariants at 0. It is not a linear additive sheaf. The nonnormalized global Fourier transform (with shift [1] in the perverse normalization) has trace −S_d(ω) on fibers; only H_c^1 of x fiber contributes, since H_c^0 and H_c² vanish by nontrivial wild ramification at 0. On G_m in ω it is rank 3 lisse: Euler–Poincaré gives 3 for each nonzero ω (input Swan 2+1), and rank 2 at zero; standard Fourier exactness and simplicity makes it a middle extension (Laumon, *Transformation de Fourier, constantes d’équations fonctionnelles et conjecture de Weil*, Publ. Math. IHES 65 (1987), https://numdam.org/item/PMIHES_1987__65__131_0/; also the global-to-local argument cited in Fu §2). Equivalently lissity on G_m for tame input at infinity follows from Laumon's rank formula. All fiber weights ≤1 by Deligne.

For its infinity inertia, stationary phase has only the (0,∞) local Fourier contribution: source has only finite singularity 0 and is tame at infinity. This explicit special case is also used in Fu, *Calculation of ℓ-adic Local Fourier Transformations*, arXiv:math/0702436v5 (2010), proof of Theorem 0.1(i), using Laumon 2.3.3.1(iii) and 2.4.3(iii)b. Fu Theorem 0.1(i) assumes α Laurent pole order s<p, p coprime to 2,r,s,r+s, tame rank-one K; local pushforward γ(t)=t^r with δ=−α′/(r t^(r−1)), β(t)=α(t)+γ(t)δ(t). Apply with r=1,s=2, α=d/t², K trivial, p>3. Then δ=2d/t³ and phase β=3d/t², with the stated tame Kummer and constant factors of Fu. On the common tame cube cover ω=w³, the wild part therefore splits into three rank-one characters of phase 3·2^(−2/3) d^(1/3) ζ w² with ζ ranging over cube roots unity. More explicitly for ω=ε_i θ+ξ_i, θ=w³, solve δ(t)=ε_i w³+ξ_i:
 t=ζ(2d/ε_i)^(1/3) w^-1 (1+ξ_i/(ε_i w³))^(-1/3).
Then β=3·2^(-2/3) d^(1/3) ε_i^(2/3) ζ^-2 w²+O(w^-1); lower term is regular at infinity and has no wild contribution. Set d=c ε_i/k_i, choose a common cube root of c and compatible ε roots (ε_i^3=ε_i). The leading wild coefficients are a common nonzero scalar times ε_i ζ_i/k_i^(1/3). Tensor product of four pullbacks therefore has, on the common tame cube cover, all wild rank-one constituents with phase coefficient proportional to Σ_i ε_i ζ_i/k_i^(1/3), nonzero by GOOD k. Pole order 2 prime to p ensures each such wild character nontrivial; thus no trivial constituent, in particular no geometric constant quotient of the product sheaf, regardless of ξ shifts (including coincident shifts).

For completeness conductor bounds are uniform: rank 3, Swan infinity 2 by explicit local formula. Finite Swan at 0 is zero: compact cohomology of the Fourier sheaf on A¹ is zero by integration over ω (for each x≠0 nontrivial additive linear character gives zero derived compact cohomology); GOS on G_m plus stalk dimension 2 at zero then gives 0=2−Swan_0−2. Or use the standard tame source at infinity local Fourier statement. Affine translates/scales preserve these data. Product rank≤81 is lisse off at most 4 finite shifted singularities, all tame, with infinity breaks ≤2/3 (each factor trivial above that break), hence bounded Swan and Euler characteristic. Product weights ≤4, H_c²=0 since no geometric constant quotient, H_c^0=0 on open affine curve. GOS bounds dim H_c¹ absolutely; Deligne weights ≤5 gives θ sum O(p^2.5). At excluded at most 4 finite θ points, individual rational Weil bound S_d(ω)≪√p gives O(p²) product, harmless. Divide by p to prove T_c≪p^1.5. These are standard trace formula and weight deductions with the explicit local theorem ensuring the needed absence of invariant constituents; no generic monodromy assumption.

Let T_0 denote same sum without C_0 phase and Z(ξ)=Σ_{r relation,C_0=0}e_p(ξr). Then Z−T_0/p=(1/p)Σ_{c≠0}T_c=O(p^1.5) uniformly. Now sum j first in R*: if C_0≠0, for each t unit Q the unique j solving Q³=−ℓ C_0/j is j=−ℓ C_0/Q³. If C_0=0 no root. For β≠0, Σ_{j≠0} e_p(βj)=−1, so
 R*(ξ,β)=Σ_{t:Q≠0} T_{−βℓ/Q³}(ξ)−T_p[Z(ξ)−T_0(ξ)/p].
For β=0, centered result is exactly −T_p[Z−T_0/p]. Hence |R*|≪p^2.5 in both cases. In particular the possibly large c=0 term cancels explicitly; no bounding it separately.

## 4. Exact weighted completion for arbitrary denominator gcds

Fix k tuple of positive dyadic labels <p. For each nonzero j in interval |j|≤J0 with J0≪Hℓ/(pK) capture all actual carries j. Choose the constant sufficiently large; at cap J0≪p/2. To count the signed off expression for this j, impose N≡p j mod ℓ along with low relation Σ ε r=0 mod p. Because gcd(p,ℓ)=1 these give N−pj divisible by pℓ, while |N−pj|≪Hℓ/K≪pℓ, so exact equality N=pj follows. Conversely actual equality implies both congruences. This step holds with ALL denominator gcds; no distinctness or pairwise coprimality among k's needed.

Expand N≡pj mod ℓ by ℓ^-1 Σ_{v mod ℓ} e_ℓ(−v p j)∏ e_{k_i}(v ε_i h_i). The resulting ratio weight for r_i=h_i/k_i mod p is the sum of W_H(h_i)e_{k_i}(vε_i h_i) over the h values with that ratio. Its exact normalized Fourier coefficient at ξ_i is
 (1/p)Σ_h W_H(h)e_{k_i}(vε_i h)e_p(−ξ_i h bar{k_i})
 =(1/p) Σ_{n≡−v ε_i−ξ_i bar p mod k_i} Ŵ_H((n+ξ_i/p)/k_i),
 where Ŵ_H(t)=∫W_H(x)e(−t x)dx. This uses e_p(−ξ h bar k)=e(−ξ h/(p k)) e_k(ξ h bar p) and ordinary Poisson. In this paragraph m_i below are frequency integers, NOT the normalized Carmichael parameter m. Set m_i=p n+ξ_i with ξ_i the chosen residue rep mod p. Then congruence becomes m_i≡−v ε_i p mod k_i, and Fourier argument m_i/(p k_i). Conversely every integer m_i has one ξ_i residue and n. Once all four m_i are fixed, these congruences on v either are inconsistent or specify a unique v mod ℓ by the noncoprime CRT. Thus we get exact coefficients
 (1/(ℓ p⁴))∏ Ŵ_H(m_i/(p k_i))
 multiplied by the complete-in-r transform R(ξ,−ℓ/j), j weight e_ℓ(−v p j), and the k weights. No AP-weight independence assumption and no j-dependent interval shift omitted.

Now complete the j interval inside mod p (excluding 0), with its arbitrary additive real modulation e_ℓ(−v p j). Its normalized Fourier l1 is O(log p), uniformly in v, by the geometric series bound for a modulated interval (use two intervals for signs, each length <p). Thus the j sum uses R*(ξ,β) and costs the stated log only. If J0<1 there are no nonzero j and we may skip.

Define nonnegative envelope E_i(m)=|Ŵ_H(m/(p k_i))|/(p k_i). Smoothness gives for any fixed N large,
 E_i(m)≪_N H/(p k_i)·(1+H |m|/(p k_i))^-N.
Consequently Σ_{m∈Z} E_i(m)≪1, and for each ξ mod p its mass Σ_{m≡ξ mod p} E_i(m)≪H/(p k_i) since H≫K (choose least absolute rep). Let D_ov=∏ k_i/ℓ. Absolute normalized weight is D_ov∏ E_i(m_i). We may drop compatibility positively when bounding Fourier absolute masses. Generic frequency mass O(D_ov). Exceptional mass ≪D_ov H/(p K): for fixed ξ4, the exceptional set is contained in zero set of nonzero bounded-degree polynomial in adjusted ξ1,ξ2,ξ3; shifting/sign changes preserve nonzeroness. Weighted Schwartz–Zippel for three product measures with bounded total mass and max atom M≪H/(pK) gives O(M) mass: induct in variable count by separating vanishing leading coefficient and then at most degree roots in last variable. Sum remaining ξ4 bounded mass. Polynomial coefficients may be geometric, and this argument still applies to Fp evaluations.

For good k use generic |R*|≪p² and uniform |R*|≪p^2.5 on exceptional frequencies. Thus entire signed nonzero-j off sum for this tuple is
 ≪ X^ε D_ov [p²+p^(3/2)H/K].
Over all dyadic k tuples
 Σ D_ov ≤ O(K⁴) Σ_{ℓ≤O(K⁴)} τ(ℓ)^4/ℓ ≪_ε X^ε K⁴
by grouping lcm and divisor bound. This accounts for arbitrary gcds without assuming independence of compatibility and exceptional set. Hence all good-k off contribution per p is
 ≪_ε X^ε [p² K⁴ + p^(3/2) H K³].
This is a genuine weighted incomplete estimate (smooth h weights); no omitted frequency blocks for good k.

## 5. Bad k over Fp versus over characteristic zero: prime averaging

For every subset I of size≥2 form integer polynomial P_I(k_i) by multiplying the expressions Σ_{i∈I} ε_i∏_{l∈I,l≠i} t_l over all cube-root choices t_i³=k_i (equivalently iterated resultants). Product invariant under all root permutations, algebraic integral coefficients rational, hence integer polynomial in the k_i of fixed degree. It is zero at a specialized tuple iff signed cube-root cancellation exists over geometric field, since all k_i nonzero; valid also mod p>3 by direct root product. Its value has height polynomial in K. If k tuple is NOT bad in characteristic zero but bad mod p, some nonzero integer P_I(k) is divisible by p. Thus for that fixed tuple only divisor-many p~C, O_ε(X^ε), are bad mod p. We may use previous one-variable curve bound per tuple per such prime:
 nonzero-j off contribution ≪ H³ K/√p.
Indeed §5 preceding moment note gives for nonexceptional h1,h2 H³ℓ/(p K e)√p≪H³K/√p since ℓ/e=lcm34≪K². s≠0 exceptional k3=k4 has ℓ≪K³, h1,h2 O(H), inner ≤H, contribution H³K²/p ≤H³K/√p because K<√p; s=0 exceptional O(1) h1,h2, j≪HK³/p, h3≤H, gives H²K³/p, also ≤H³K/√p. j=0 off handled globally separately. Hence total over all modular-only bad primes/tuples is ≪_ε X^ε H³K⁵/√C.

Now characterize exact characteristic-zero bad tuples. Over F=Q(ζ_3), the radical r_i=k_i^-1/3 in a finite Kummer extension is an eigenvector for a character of the abelian Galois group. Distinct cube classes of k_i give distinct characters (ratio fixed iff in F); a rational ratio is a cube in F iff already rational cube, since irreducible cubic over Q has no root in degree-2 field. Eigenvectors with distinct characters are linearly independent across character spaces (character projection). Thus a signed sum with root-of-unity coefficients can vanish only in groups sharing the same rational cube class, each nonempty participating group summing to zero. A group of size 2 forces k_i=k_j by complex absolute values, and ε_i opposite ε_j because ratio of cube roots unity cannot be −1. If no such repeated opposite-sign denominator exists, at least 3 k's share a cube class. Every positive k=d u³ uniquely with d cube-free; number dyadic k per d is O((K/d)^(1/3)) for d≤O(K). Number tuples with ≥3 in one class ≪K Σ_{d≤2K}(K/d) ≪K² log(2K) (finite index subset factors). For these tuples the per-tuple bound above gives total per p ≪_ε X^ε H³K³/√p.

## 6. Repeated opposite-sign denominator tuples

Suppose k_i=k_j=k with opposite signs; cover by finitely many designated pairs. There are O(K³) such tuples. Integrate this pair (instead of fixed negative pair in preceding note), fixing the other two h's. Exact low relation is still one integer relation with carry j and coefficients d_i=ℓ/k_i. Gcd of the two integrated coefficients is e=ℓ/k, dividing the RHS, so O(H²/e) fixed other h's by gcd surjectivity as before. Let r_i=x and r_j=x−s, where s is fixed by low relation in Fp. Their inverse contributions are B/x²−B/(x−s)^2 with B=1/k (change overall sign if necessary). If s≠0, powers have two distinct poles order2, opposite coefficients. The curve Q(t)^3=L C(x) is geometrically irreducible: same Kummer and quadratic test of reviewed §5, with denominator coefficients B_1=−B,B_2=B (or swapped). Quartic-square comparison for s≠0 required B_1=B_2, impossible p>2; A′=0 discriminant −4B_1B_2 s² nonzero as well. Hence centered AP sum over integrated h pair is O(√p log p) exactly as prior. Sum j≪Hℓ/(pK), h-other choices H²/e, and ℓ/e=k≪K over K³ tuples: ≪_ε H³K³/√p.

If s=0, r_i=r_j and equal denominators with h_i,h_j<p force h_i=h_j. Both ratio terms and inverse-square terms cancel. The two remaining signs opposite require same ratio mod p. For fixed remaining denominators and first remaining h, at most one second h in interval. Number all such paired configurations ≤K (common repeated k)·H (common h)·K² (remaining denominators)·H (one remaining h)=O(H²K³). The carry j is uniquely determined by all h,k, so no extra j multiplicity. Centered root count bounded by 7; total absolute O(H²K³). This covers s=0 even if other pair coincides (j=0 would be excluded from current nonzero-j analysis anyway).

Thus exact characteristic-zero bad tuples cost per p ≪_ε X^ε(H³K³/√p+H²K³), including all gcd overlaps. No pairwise-coprime denominator mask retained anywhere.

## 7. Prime-averaged bound and limits

Summing nonzero-j off estimates §§4–6 over primes p~C, including preceding absolute j=0 off bound, gives
 Σ_{p~C} |off_p| ≪_ε X^ε [
 C³K⁴ + C^(5/2) H K³
 + H³K⁵/√C
 + √C H³K³ + C H²K³ + C H³K² ].
Here absolute bars are supported by per-tuple signed bounds and triangle over p; modular-only exceptional prime count used across fixed tuple. At cap compare each term to C² H² K²=Z^76, the required off scale (before p² factor):
 first Z^71, second Z^73.5, modular-only Z^64.5, exact bad √C term Z^71.5, repeated s0 Z^64, j0 Z^75. All ≤target with strict margins. Thus the actual primitive fourth sum follows after multiplying by O(C²) and adding persistent C^4 H² K². This is a near-diagonal complete fourth moment averaged over prime total sums, with all denominator gcds and Fourier exceptional strata controlled under the stated analytic inputs.

Limit: this is still a complete moment for F_{p,t}(G), not the weighted signed H_p count or the full S-composite branch. The high expression H_p=p Σ_{t,G} K_t(G) F_{p,t}(G) has signed Fourier carrier K_t; no estimate on its signed covariance at endpoint follows from this fourth moment alone. Do not promote to global bound or to 1/3 proof.

Independent internal hostile review passed Sections 1–7, including the local Fourier hypotheses, ten-dimensional Newton faces, conductor and c=0 cancellation, all-gcd weighted completion and exceptional tuple/prime estimates. The primary Fu Theorem 0.1(i) and Corollary 0.2 were checked independently. The physical weighted H_p covariance and composite S branch remain unresolved; no endpoint or global exponent is inferred.
