# C3-416 — Exact stationary reciprocal-action spacing and partial hybrid Gram estimates

Independently reviewed, January 2, 2027. This concerns the actual smooth higher-denominator rescaled reciprocal comb after the two q and detuning stationary stages, not an arbitrary periodic kernel or original physical x arc mask. It gives a diagonal absolute energy theorem for the true stationary real H-action with its full residual correction, a selected large modular-gcd signed d mean, and a generic small/medium action-difference Gram bound. Very far H-action differences and the full generic quartic/periodic hybrid remain open. No global C3 exponent is claimed.

## 1. Exact H-action, with genuine stationary support

Retain the independently reviewed C3-407/415 rescaled signed arc notation (see the reviewed mixed-bilinear denominator-progression proof). On the high adjacent top scales let
    T=A≈Z^(3−δ), K≈Z^(1+4δ/3), Y≈Z³K,
    Q=TK, F=T K²/Y, V≲Z^(δ+ζ), 0≤δ≤.1.
Take a rescaled reduced rational a/d with d≈D≤Q, |a|≈D/F and D≳F; a nonzero signed integer, d>0. Restrict the two ordinary labels v,w to be coprime, comparable to T, with fixed signatures and u=σw+τv satisfying |u|≈T. Put E=vw and ξ=E/u, so ξ is signed comparable to T. Split finitely by sign of u, and keep two fixed signed product numerator bands |b_i|≈K.

The stationary leading terms from the previous q and detuning Gaussian chart are valid when the signed detuning shell η=dQ(α−a/d) has |η|≈η₀≤2 and L=Qη₀/D≫V⁶ by a fixed power. Here the strongest new signed ratio below is stated for the full-width outer shells η₀≈1. Keep the actual integer pre-grouping q-Poisson labels m_i (equivalent to m,n in earlier notes), with
    s_i=a ξ b_i−m_i=r_i/u,   c_i=ξ b_i/Q.
At a contributing joint stationary point η has the chosen sign and q coordinates x_i lie in fixed positive compact comparable intervals. The exact normalized stationary action before finite reciprocity is −C_*/d, obtained by making stationary in (x₁,x₂,η) the expression
    (Q/d)[η(x₁x₂+c₂x₁+c₁x₂)+s₂x₁+s₁x₂].                (1)
Its exact stationary equations include
    x_i=−c_i−s_i/η,    x₁x₂+c₂x₁+c₁x₂=0.
In particular η²=s₁s₂/(c₁c₂)>0. Hence |s_i|≪η₀≲1 on the actual leading support, by the first stationary equation. All other modes have already been separated as stationary/nonstationary errors as in the previous proof; do not infer a sharper estimate for them from this H spacing theorem.

With the signed finite q coefficient e_d(−a_bar m₁ m₂), exact reciprocity gives the remaining phase
    e_|a|(sgn(a) d_bar m₁m₂) e(−H_*/d),
    H_*=m₁m₂/a+C_*.                                      (2)
The stationary action and H_* depend on ξ,a,b_i,m_i and stationary branch, not independently on u,v,w when these give the same ξ. Since m_i=a ξ b_i+O(1) and the stationary expression C_* is O(|ξ|K)=O(Q), uniformly
    H_*=a b₁b₂ ξ²+O(Q),    |H_*|≈|a|Q².                  (3)
The full residual correction is kept in every phase below. Its derivative is NOT bounded by a small error term, and cannot be treated as a slow weight.

## 2. Exact envelope derivative and the stationary H-spacing theorem

Fix a and the two actual signed b_i, and consider the finite list of all contributing ordinary pairs (v,w), integer m_i and stationary choices above. We claim uniformly for all W>0
    E_H(W):=# {two such labels: |H_*−H_*′|≤W}
       ≪ X^ε [T²+(W/(|a|QK)) T³].                       (4)
In particular at W≈D this is X^ε T², since |a|QK≈ D Y exactly on the stated scales.

Proof. At fixed m_i and stationary branch, differentiate the envelope (1) with respect to ξ. The stationary coordinates themselves do not contribute derivatives, because the three phase derivatives vanish. Since s_i′=a b_i and c_i′=b_i/Q, and m₁m₂/a is fixed on this branch,
    H_*′=−Q(a+η/Q)(b₂x₁+b₁x₂)
         = Q²(a+η/Q) x₁x₂/ξ.                           (5)
The last equality uses the exact η-stationary equation from (1). All q coordinates are strictly positive comparable, |ξ|≈T, a≠0 and |η|≤2. Thus H_*′ has constant sign and magnitude comparable to |a|QK. This argument works even when b₁,b₂ have opposite signs, when naive differentiation of only a b₁b₂ ξ² would not justify monotonicity with residual correction.

We use (5) on an enlarged simple stationary support: fixed comparable signed interval for ξ; fixed η-sign dyad with η/η₀ in a compact positive or negative interval away from zero; and x₁,x₂ in fixed positive compact intervals. We do NOT assume that the actual arbitrary smooth cutoff has finitely many connected components. For each fixed m_i and η sign the enlarged support is a union of O(1) intervals, uniformly in all parameters. Indeed η is the fixed-sign square root of s₁s₂/(c₁c₂), with s_i affine and c_i nonzero linear in ξ. The boundary inequalities for η,x_i reduce, after sign splits and squaring, to a fixed finite list of polynomial inequalities of bounded degree with ξ the sole variable; nonzero boundary polynomials have boundedly many roots, and identically zero constraints add none. Thus a uniformly bounded number of intervals suffices. On each interval the exact derivative (5) is valid with the stated upper/lower bounds and sign.

First assume W≤Q. Partition H into bins of width W, and ξ into bins of width Δ=W/(|a|QK). The leading approximation (3), for a fixed sign ξ, forces all ξ that reach a given H bin into an interval of length O(1/(|a|K)). The integer m_i satisfy m_i=a b_i ξ+O(1), so only O(1) choices occur over that interval, independently of W. For each m_i choice and stationary sign the monotone derivative on the O(1) valid intervals forces preimages of that H bin into O(1) ξ intervals of length O(Δ). Hence every H bin has only O(1) possible ξ bins. Conversely any ξ bin has width Δ≤1/(|a|K), so only O(1) m_i choices; on each valid stationary branch interval the upper derivative bounds its H image by O(W), and consequently only O(1) H bins are possible. This yields a finite bipartite graph of uniformly bounded row and column degree. If A_j denotes the number of true ordinary pairs in a ξ bin, each ordinary pair has only O(1) m_i choices and signs, so the H-bin population is at most a constant times the sum of A_j over its neighbors. Cauchy and bounded degree give sum of squared H-bin populations ≪sum A_j². Near H pairs across adjacent bins cost only another fixed factor by Cauchy.

If W≥Q the stationary correction need not be tracked through branches: (3) directly implies |ξ−ξ′|≪ W/(|a|QK) for any such H pairs, because ξ has fixed comparable sign and derivative of a b₁b₂ ξ² has comparable magnitude. Each ordinary pair still has only O(1) stationary index choices, so the same ordinary pair energy majorant applies.

For ordinary ξ=1/(σ/v+τ/w) on the stated nonzero signed comparable support, the already audited reciprocal specialization of Robert–Sargos used in C3-340 yields
    # {|ξ−ξ′|≤Δ} ≪ X^ε(T²+Δ T³).
Indeed taking reciprocal converts the near condition to a four-reciprocal sum within O(Δ/T²), with only fixed signs and comparable original v,w scales. The coprime and signed-separation restrictions only decrease this positive count. Different comparable subintervals are handled by the same previously verified spacing estimate. This proves (4), including actual integer multiplicities, without any assumption of uniform distribution of fractional ξ or slowly varying residual phase.

## 3. Signed mixed modular-gcd sector via a double large sieve

At fixed a,b_i and η₀≈1, put H₀=|a|Q², Λ=H₀/D≈Q²/F. The d-leading amplitude in (2), after factoring the common K^-2 F/(D sqrt L), has size O(1) and fixed normalized d/D derivatives O_j(V^j), by the exact d-compatible stationary construction in the preceding note. Choose a fixed enlarged smooth Fourier period in d/D, with a separated outer d cutoff. Its Fourier coefficients c_j(label) satisfy Σ_j |c_j(label)|²≪1 uniformly by Parseval and bounded support/size. Restrict |j|≲V X^ζ, paying negligible far tails by sufficiently high derivatives, with Fourier modes count O(V X^ζ).

Let G≥1 and select the actual transformed stationary label branch with gcd(m₁m₂,|a|)≥G (this is independent of d, because the fixed-a raw residual/m_i labels are fixed throughout the d dyad). Group t=m₁m₂ mod |a|. The selected residue set has at most X^ε |a|/G elements, by summing divisors g|a with g≥G. For each residue t and d Fourier mode j, the remaining finite modular phase e_|a|(sgn(a) d_bar t) is a bounded coefficient of d, independent of the H-label. We apply the ordinary uncentered double large sieve to the two lists x=H_*/H₀, y=D/d, with parameter Λ. Equivalently use bandlimited smoothing at H-width D and reciprocal-d width 1/H₀ and Cauchy–Plancherel, exactly the uncentered version of the reviewed smoothing proof C3-323(4). Absolute pair energies at these widths suffice to bound the respective squared smoothed norms by dyadic/Schur summation of the Schwartz kernel. The H width energy is diagonal ≪X^ε T² by (4). The reciprocal-d width energy is O(D), since distinct 1/d in this dyad are spaced ≫D^-2 and H₀≫D² (Q²/(DF)≫1 uniformly for D≤Q). The coprimality mask gcd(a,d)=1 only reduces this energy, and bounded modular/d Fourier coefficients do not change it.

Let E_{H,t,j} be the positive weighted H local energy using the absolute c_j coefficients on labels in residue class t. The double large sieve bounds the corresponding sum by X^ε sqrt(Λ D E_{H,t,j}). For each pair of H labels, summing |c_j(label)c_j(label′)| over j costs O(1) by Cauchy and the true coefficient ℓ² norm. Summing t only discards cross-residue pairs. Thus Σ_{t,j} E_{H,t,j}≪X^ε T², and one more Cauchy over t,j proves, before restoring the stationary prefactor, the signed fixed-a,b bound
    ≪ X^ε sqrt( Λ D · T² · (|a|/G) V )
       ≪ X^ε T² D (K/F) sqrt(V/G).                      (6)
This is a genuinely joint modular/archimedean bound for a SELECTED large residue-gcd sector, not a universal assertion about an arbitrary mixed weight. No large real phase was dropped, and the Fourier-mode cost is sqrt V via weighted pair energy, not free sparsity of the ζ kernel.

Restore K^-2 F/(D sqrt L), sum O(D/F) values of a and O(K²) actual b-pairs, and divide by normalized diagonal T². On η₀≈1, L≈Q/D, this gives
    ≪ X^ε (D^(3/2)/sqrt Q) (K/F) sqrt(V/G)              (7)
before the outer Bcal. Gaussian q and detuning stationary replacement errors are treated absolutely as before: the corresponding normalized errors are bounded conservatively by
    X^ε [V³ D²/Q + V^(5/2) D^(5/2)/Q^(3/2)].
These errors should be multiplied by the actual Bcal too; no gcd or signed gain is assigned to them. At balance V,Bcal subpower, G≳D³/Q suffices from (7), and the maximum possible G≤|a|≈D/F allows selected near-full-width higher-denominator branches out to D≤sqrt(Q/F)=K^(3/2), where both displayed errors are power-small. On adjacent top scales retain the exact inequalities with Bcal,V,F,Q. This is a transformed stationary sector, not deletion of every sharply masked physical q tuple. For generic G=1, splitting modular residues costs sqrt |a|: it cancels the nonmodular double-sieve gain K/sqrt(FD) exactly at balance, leaving no generic improvement from this norm-only separation.

## 4. Generic signed d Gram: all near and medium action differences

There is a stronger unconditional result for the generic modular t labels at the squared/Gram level, without any gcd mask on m₁m₂. At fixed a,b_i and η₀≈1, work with the actual leading normalized weights W_H(d/D), derivative scale V, and consider
    Σ_{d≈D,(d,a)=1} | Σ_H W_H(d/D)
          e_|a|(sgn(a) d_bar t_H) e(−H_*/d) |²,
    t_H=m₁m₂ mod |a|. 
After expansion each H,H′ term contains the exact signed d kernel
    K(ΔH,Δt)=Σ_{d≈D,(d,a)=1} w(d/D)
                 e_|a|(sgn(a) d_bar Δt) e(−ΔH/d),        (8)
where ΔH=H_*−H_*′ and the true pair weight w=W_H conjugate(W_H′) has the same bounded normalized derivative scale V. Its modulus and support are uniformly controlled even if the two stationary mode labels differ. There is no fixed-t restriction, and the d gcd mask is intrinsic to the reduced rational arc family.

Complete d modulo |a| and use ordinary Poisson. With the sign absorbed into Δt, this is
    (D/|a|) Σ_{ℓ∈Z} S(Δt,ℓ;|a|)
             ∫ w(x)e(−ΔH/(D x)−ℓ D x/|a|) dx,          (9)
where S is the classical complete Kloosterman sum; |a|=1 interpreted by its trivial one-residue sum. The normalized x support is fixed positive comparable.

For |ΔH|≤c D F (fixed sufficiently small c), every nonzero ℓ is uniformly nonstationary: the normalized derivative contribution ℓ D/|a|≈ℓ F dominates that of ΔH/(D x). Since F≫V by fixed power, summing these nonzero modes gives negligible error against the polynomial label mass. The zero ℓ Kloosterman sum is exactly the Ramanujan sum in Δt, bounded by |a|. Its real integral by ordinary integration by parts yields
    |K(ΔH,Δt)|≪_J D (1+|ΔH|/(D V))^(-J)
plus a negligible error, uniformly in the actual Δt. Sum this majorant over near H pairs by (4) and dyadic shells. The total is ≪X^ε D[T²+ V T³/Y] ≪X^ε D T² since V T≪Y. This is the generic near-H Gram deletion; no assertion of cancellation in Δt is needed in this narrow range.

For W≈|ΔH|≥c D F, put R₁=max(1,W/(D F)). Noncentral ℓ with |ℓ|≫R₁ are rapidly negligible by the same nonstationary argument. The zero ℓ is also negligible since W/D≈F R₁≫V. On every remaining central nonzero ℓ, the phase's second derivative in x has fixed sign and size ≍W/D≈F R₁. Applying the same weighted stationary derivative bound as in §8 of the earlier note gives the uniform integral bound O((F R₁)^(-1/2)); its amplitude first derivative V is harmless since V≪sqrt F by fixed power (sublevel |phase′|≤sqrt(FR₁), then integration by parts outside it). Both signs of ΔH and ℓ are included. The standard full composite Kloosterman bound
    |S(Δt,ℓ;|a|)|≪_ε X^ε sqrt(|a| gcd(Δt,ℓ,|a|))
holds without primitivity of Δt or ℓ. Crucially we sum its gcd factor over the NONZERO central duals:
    Σ_{0<|ℓ|≲R₁} gcd(Δt,ℓ,|a|)^(1/2)
      ≪ R₁ Σ_{g||a|} g^(-1/2) ≪ X^ε R₁,
by divisor expansion and counting nonzero multiples of g in the symmetric integer range with no added 1. Thus (9) yields uniformly over all actual Δt
    |K(ΔH,Δt)| ≪ X^ε sqrt(D R₁).                        (10)
This is a signed arithmetic/archimedean modulus-completed d correlation, not an absolute H-near count or assumed independent modular weights.

On such a dyadic W-shell the actual H-pair count (4) is at most
    X^ε T²(1+W T/(D Y))
       ≪ X^ε T²(1+ρ² R₁),    ρ=T/B≤1,
because F T/Y≈ρ². The absolute sum of the already signed d kernels (10) over this entire medium shell is therefore
    ≪ X^ε T² sqrt D R₁^(3/2).
It is at the diagonal Gram budget D T² uniformly for R₁≲D^(1/3). Together with the narrow range this controls the complete union of all actual H differences
    |H_*−H_*′|≲ F D^(4/3)                                (11)
in the expanded generic Gram, up to logarithmic dyadic factors. No artificial restriction on Δt, arithmetic q denominators, or real physical arc variables is imposed.

A full signed fourth mean by Cauchy over d would follow from a bound D T² for this entire Gram (or another adequate weighted alternative). We have bounded the near and medium differences in (11), not the remaining very far differences. The latter range extends to H₀≈|a|Q², equivalently ΔH/(DF)≈Q²/F², which at balance is T² and far exceeds D^(1/3) on these arcs. The local complete Kloosterman bound and diagonal H energy inserted with absolute values do not supply the missing far signed Gram estimate. This is a precise new hybrid-correlation target, not a global proof.

Independent hostile mathematical review requested of (4)–(11), including envelope/combinatorial spacing, actual smooth Fourier coefficient budget, complete Kloosterman/real stationary kernel and far-scope distinction.
Independent Arithmetic FULL PASS on §§1–4 with actual stationary leading support: exact envelope derivative, both directions of bounded-degree bin graph on enlarged fixed algebraic intervals, ℓ² smooth d-mode coefficient budget per label, signed large sieve and error normalization, modulo-a Poisson from all signed Δt, nonzero-ℓ gcd summation, and medium H Gram shell exponents. Fixed comparable sign ξ retained; no very-far action conclusion.

Independent Review14 second FULL PASS on §§1–4, confirming exact envelope, fixed-complexity enlarged support intervals, both directions of bin graph, true ξ reciprocal spacing, smooth Fourier ℓ² and selected gcd budget, and generic d-completion near/medium Gram. Both reviews emphasize no very-far H difference bound or arbitrary physical q mask.

Root review: PASS for the exact stationary envelope derivative and bounded-degree bin graph, weighted modular-gcd sector and generic near/medium signed Gram under the specified smooth full-width leading support. The absolute H energy, short modular completion, and real stationary bound do not imply the very-far Gram estimate; no arbitrary primal mask or global inference.
