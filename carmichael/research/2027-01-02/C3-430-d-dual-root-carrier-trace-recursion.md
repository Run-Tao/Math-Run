# Stationary d-dual root carrier and recursive far Gram trace contraction

January 2, 2027. Reviewed restricted theorem. This is a further exact transform and a selected actual signed far-Gram estimate after the reviewed rescaled mixed reciprocal arc and modular-real d contraction. It exposes a second reciprocal/trace problem with a rank-two Kloosterman pullback, rather than treating the modular factor as independent. It does not prove the full far Gram, an all-denominator endpoint or a global exponent.

## 1. Exact d B-process maps all denominator dyads to a common long root-frequency range

Use exact balance T≈K³,Q=TK,F≈K,Y≈TK. Work first on a high rescaled-denominator smooth arc family D≈Q (or D within an arbitrary small power of Q; retain such losses explicitly). Here the true detuning L=Qη₀/D is O(1) or subpower, and we use the actual exact q/eta integrals before stationary q or eta approximation, as in the reviewed high-D modular-real note. Fix signed a≈A_len=D/F, actual ordinary v,w coprime with u=σw+τv, |u|≈T, E=vw, ξ=E/u, product numerators |b_i|≈K, fixed true raw q-Poisson indices m,n with s_i=r_i/u=a ξ b_i−m_i, and exact continuous normalized q and detuning variables. Put c_i=ξ b_i/Q. On the enlarged central grid s_i≲X^ε, and sign of ξ fixed. The exact d phase after finite reciprocity is
    e_|a|(sgn(a) m n d_bar) e(−H/d),
    H=m n/a−Q[η(x₁x₂+c₂x₁+c₁x₂)+s₂x₁+s₁x₂].
As proved previously H is independent of d in this order, |H|≈|a| Q² and all residual/cutoff amplitude normalized d derivatives cost V. The original q/eta leading normalization here is K^-2 F L/D, with same smooth arc-summation scope as before. No physical q mask or overlap-normalized arbitrary partition is inserted.

Complete d modulo |a| exactly and use ordinary Poisson. If κ=sgn H, the relevant stationary duals ell have sign κ and size
    |ell|≈|H| |a|/D²≈Q²/F²=:N.
Crucially N≈T² is independent of the external denominator D. With sign conventions for the complete sum fixed consistently, the leading expression for the d sum is
    (D/(|a| sqrt Λ)) Σ_{|ell|≈N}
          S_|a|(sgn(a) m n,ell) W(ell/N)
          e(−2κ sqrt(|H ell|/|a|)),                    (1)
where Λ=|H|/D≈Q²/F, common prefactor D/(|a|sqrtΛ)≈F^(3/2)/Q, and S is the classical complete Kloosterman sum. The normalized leading smooth amplitude W retains the true original d weight evaluated at d_*=sqrt(|H||a|/|ell|), with normalized ell derivatives O_j(V^j). A fixed compact central extension and nonstationary tails are treated in the usual stationary-phase way. The exact action follows from the stationary derivative of −H/d−ell d/|a|. The normalized one-dimensional second derivative is comparable to Λ with constant sign. By the standard compact Morse/Fourier stationary expansion already used in the prior note, the error per central ell before the factor 1/|a| is O(D V^(5/2) Λ^(-3/2)); nonstationary ell tails can be made arbitrarily power-small. Even using the trivial |S|≤|a|, the total normalized arc error after summing a,b,u,v,m,n and ell is ≪X^ε D L T² Λ^(-3/2)≤K^(-1/2+o(1)) at balance (D L≤C Q). Thus this transform is valid also on the high-D natural center without requiring q/eta stationary asymptotic. It is a new exact signed order of summation, not an assumed independent dual weight.

There is a useful dominant-root separation with exact residual. Put C=|b₁b₂|≈K². Since m_i=a ξ b_i−s_i with bounded subpower s_i, one has
    H/a = b₁b₂ ξ² + O(X^ε Q/|a|),
and consequently
    sqrt(|H|/|a|)=|ξ|sqrt C + O(X^ε/|a|).
Keep the latter correction EXACTLY as a separate exponential weight in (1). Its normalized ell derivative scale is O(X^ε sqrt N/|a|)=O(X^ε Q/D), subpower on the high-D range. All q/eta continuous variables may then be integrated into the coefficient after Fourier expanding its smooth ell/N dependence on an enlarged period. The underlying dominant signed phase is exactly
    e(−2κ |ξ| sqrt(C |ell|)),
independent of a. Fourier coefficient ℓ² norms of the residual weight are bounded (uniformly in labels by Parseval); only X^ε modes are needed in this high-D range by its true derivative costs, with negligible tails. Each Fourier mode has a separate harmless unit linear phase in ell; it cancels in the squared norm at fixed mode. One may use Cauchy/triangle over the subpower many modes when transferring bounds. We will state the next estimates for one such mode with actual bounded carrier coefficients, not assert a raw Gram decomposition across distinct modes.

For large detuning where the earlier q/eta stationary leading expression is independently justified, H_* even has the exact square
    sqrt(|H_*|/|a|)
       = |ξ| sqrt C + σ_* sqrt(|r₁r₂|)/(|a||u|),
with fixed stationary sign σ_* and positive leading term. This gives the same dual phase and a residual of scale Q/D. The older stationary errors remain separately accounted for; there is no need for this square identity to establish the high-D exact pre-stationary version above.

## 2. The actual joint norm and its Gram trace

At fixed a and b_i, let i index the true ordinary and residual labels after any fixed Fourier mode of §1; write ξ_i for the appropriately signed ordinary |ξ|, t_i=sgn(a) m_i n_i mod q, q=|a|, and α_i for the actual bounded coefficient (including the continuous residual integrations). The frequency ell can be taken positive after a fixed sign change in the finite Kloosterman argument. Define
    F_t(y)=Σ_{i:t_i=t} α_i e(−2 ξ_i y),     y_ell=sqrt(C ell).
The raw remaining Kloosterman moment is
    M = Σ_{ell≈N} w(ell/N)
             |Σ_{t mod q} S_q(t,ell) F_t(y_ell)|²,       (2)
with smooth fixed nonnegative weight. Any harmless smooth Fourier-mode factor linear in ell cancels before expansion of (2). The ordinary reciprocal spacing at width 1/Y (as in the earlier reviewed note) and compact spectral support ξ≈T give
    Σ_{ell,t}|F_t(y_ell)|² ≪ X^ε T⁴ K.
For example use bandlimited smoothing at width 1/T in y: the distinct y_ell at fixed b_i are spaced ≳K/T, so sampled squared values are bounded by T times the continuous L² integral on y≈Y=T K, with arbitrary rapidly decaying tails. Expanding that continuous integral yields weighted ξ near-spacing at width 1/Y, diagonal ≪T² across all t (the masks only decrease the positive energy). Thus the claimed factor T Y T². True raw m,n multiplicities are subpower, as before.

The useful still-missing joint norm is
    M ≪ X^ε q · Σ_{ell,t}|F_t(y_ell)|².                  (3)
It would remove a square-root q loss from the crude row Cauchy, since Σ_t |S_q(t,ell)|²≪q². This is NOT an abstract operator estimate for arbitrary arrays F_t(ell) (such an assertion is false by choosing conjugate Kloosterman rows), but a precise actual structured ξ-carrier norm. It would substantially extend the genuine signed bound, though additional gains would still be needed at high D≈Q. In particular (3) is not claimed proved below; the near/medium and very-far transformed estimates concern individual pieces of its actual signed Gram.

Expand the two complete Kloosterman factors in (2) and group their summation labels by r=h−h′ mod q. For every true pair i,i′, with δ=ξ_i−ξ_i′, the exact kernel is
    Σ_{r mod q} C_q(t_i,t_i′;r) K(δ,r/q),              (4)
where
    C_q(t,t′;r)=Σ_{h mod q, (h(h−r),q)=1}
                       e_q(t h_bar−t′(h−r)_bar),
    K(δ,r/q)=Σ_{ell≈N} w(ell/N)e(r ell/q−2δ sqrt(C ell)).
Both modular and real phases are kept. This is an actual mixed Gram correlation, not an independent trace model.

## 3. Near/medium action differences and exact local trace for the very far part

Poisson in the ordinary integer ell in K and group m=r−q n, n integer. For a fixed δ there is exactly the sum over all integer m of C_q(t,t′;m mod q) times the real integral
    I_m(δ)=∫ w(x/N)e(m x/q−2δ sqrt(C x)) dx.            (5)
The zero m term has rapidly decreasing bounds N(1+|δ| Q)^(-J), by real integration by parts. Also |C_q(t,t′;0)|≤q (Ramanujan). The actual ordinary ξ near-spacing at width 1/Q has diagonal ≪X^ε T², so the whole zero-frequency Gram contribution is ≪X^ε q T⁴.

For |δ|≈U with central nonzero m possible, put P=U K T, R₁=q U K/T, S=R₁/q=U K/T. Noncentral |m|≫R₁ are negligible; if R₁ below a sufficiently small fixed constant there is no nonzero central mode. Otherwise P≳T²/q≥T, and the phase's stationary second derivative on normalized x/N has magnitude ≍P. Thus each central integral is O(N/sqrt P)=O(T^(3/2)/sqrt(U K)), with the actual derivative norms paid (subpower). The exact stationary dual for m with sign δ is
    I_m(δ) = (N/sqrt P) W_δ(m/R₁) e(−q C δ²/m)
                    + O(N P^(-3/2)),                   (6)
with bounded smooth normalized amplitude (and negligible nonstationary tails). The exact stationary point is sqrt x=q δ sqrt C/m, and the action is −q C δ²/m. Hence the far Gram becomes a SECOND modular-real reciprocal phase, but its modular weight is now the complete inverse-difference correlation C_q, not the original simple inverse.

For any odd prime p and units t,t′, and r≠0 mod p, there is the following exact local identity:
    C_p(t,t′;r)+1 = e_p((t+t′)/r) Kl₂(t t′/r²),        (7)
where Kl₂(z)=Σ_{x mod p}^* e_p(x+z/x). Indeed put h=r z and x=z/(z−1); the allowed z≠0,1 map bijectively to x≠0,1, and
    t/z−t′/(z−1)=t+t′−t/x−t′x.
Completing the missing x=1 adds exactly 1 after the outside additive phase. Scaling the remaining two-numerator Kloosterman sum gives (7). This is the ACTUAL far-Gram trace at prime approximant numerator, not an arbitrary model. It yields a normalized rank-two local trace with inverse-square Kloosterman argument.

For context, a direct absolute estimate already controls a medium range of (4). At squarefree good-modulus component q_sf, ordinary complete rational Weil gives
    |C_q(t,t′;r)| ≪ X^ε (q/sqrt(q_sf)) sqrt(gcd(q_sf,r)) sqrt(gcd(q_sf,t,t′)),
with prime-power component bounded trivially. For p∤r and at least one t,t′ nonzero modulo p the two simple poles (or one surviving pole) give Weil; all other primes may be bounded trivially. Summing the sqrt gcd factor over the actual NONZERO m with |m|≲R₁ costs X^ε R₁ by divisor expansion (no added 1 for nonzero integer multiples), because gcd(q_sf,r)=gcd(q_sf,m). Therefore at fixed pair δ~U the sum of already completed absolute nonzero m modes is at most
    X^ε (q²/sqrt(q_sf)) sqrt(gcd(q_sf,t,t′)) sqrt(U K T).      (8)

To state a simple weighted ordinary-pair estimate, keep opposite ordinary signs, or same signs with the additional genuine macro separation |v−w|≈T. This ensures the derivative of ξ=σ v−σ τ v²/u, at fixed u, is bounded above/below in magnitude. On its finite monotone intervals each ξ-bin of width U contains O(T(1+U)) actual ordinary pairs after summing u. Actual q central residual multiplicities are subpower. The previously audited mean gcd argument (using nonzero residual multiples and separate zero-residual divisor count) applies at fixed a,b, and gives Σ_i sqrt(gcd(q,t_i))≪X^ε T² on balance. Cauchy within ξ bins and the pointwise occupancy bound consequently yield
    Σ_{|ξ_i−ξ_i′|≲U} sqrt(gcd(q_sf,t_i,t_i′))
       ≪ X^ε T³(1+U).
For U₀≥1, (8) summed over all nonzero-action dyads U≤U₀ is therefore at most
    X^ε (q²/sqrt(q_sf)) T^(7/2) sqrt K U₀^(3/2).
At squarefree q this fits the target q T⁴ K in (3) whenever U₀≲(Q/q)^(1/3), together with the zero m diagonal. Averaging q_bad^(1/2) over |a|≈A_len by the powerful count (borderline logarithmic moment) gives the corresponding aggregate numerator bound U₀≲(Q/A_len)^(1/3). This is a genuine selected medium ξ-difference Gram sector in the d-dual chart, with the named ordinary orientation/macro-gap condition and smooth residual Fourier-mode treatment. It leaves far U comparable to T outside by a large power; very far phase must not be inserted into absolute pair counts.

## 4. Complete multi-shift correlations of the actual prime local trace

For prime p≥5 and fixed unit t,t′ define on F_p^× the normalized trace
    G(r)=p^(-1/2) e_p((t+t′)/r) Kl₂(t t′/r²),
extended by zero at r=0. It has size O(1) by Weil and is the exact C_p(r)+1 factor in (7). For any fixed number of pairwise distinct shifts h_i modulo p, each with one copy of G(r+h_i) or its complex conjugate, and any additive linear modulation e_p(k r), the corresponding complete r sum is O(sqrt p), uniformly in all parameters with fixed number of factors. The single-factor assertion also holds. In the four-factor application the shifts are 0,h₁,h₂,h₁+h₂; coinciding shifts must be kept separate.

Here are the standard sheaf details to justify nondegeneracy, since a generic trace correlation is not automatic. The rank-two Kloosterman sheaf on G_m has geometric monodromy SL₂, tame at 0 and Swan conductor one at infinity (Katz monodromy theorem, as used in the reviewed C3-389). Pullback by the connected degree-two finite étale map r↦t t′/r² on G_m retains SL₂ because the fundamental-group subgroup has finite index and connected monodromy. Twist by the rank-one additive factor (t+t′)/r. It preserves geometric irreducibility and projective monodromy PSL₂; all conductors remain uniformly bounded (degree two pullback, one simple additive pole). It is tame at r=∞. Crucially its projective local monodromy at r=0 is nontrivial: otherwise the projective representation would be lisse on affine line and tame at infinity, hence trivial because the geometric tame fundamental group of A¹ is trivial (finite tame covers branched only at infinity are trivial by Riemann–Hurwitz). This contradicts connected nontrivial projective monodromy. The scalar additive twist cannot change projective inertia.

On the common open curve the translated projective representations at pairwise distinct shifts have their nontrivial finite projective inertia at distinct locations −h_i. They cannot be projectively isomorphic even up to an automorphism of PSL₂, since a nontrivial inertia image cannot equal a trivial one at the distinguishing point. The standard algebraic Goursat argument for a subdirect product of connected simple adjoint groups now gives full product geometric projective monodromy: otherwise two factors would be linked by a diagonal automorphism. To see that a relation on the identity component suffices, its normalizer in the product is the same diagonal graph (the groups are centerless), so the projective relation would hold on the entire geometric image, already contradicted by inertia. Consequently the corresponding product linear monodromy has independent SL₂ factors up to scalar finite/central factors; in particular the tensor of one standard or dual copy from each distinct shift has no geometric invariant or coinvariant. Equivalently take the derived group, whose scalar twists vanish and which maps onto all independent simple projective factors. A further additive linear twist does not change this conclusion.

The tensor's rank and conductor are uniformly bounded for the fixed number of shifts, and all local trace factors are pure after normalization. The Grothendieck trace formula and Deligne weight bounds therefore give O(sqrt p) for the complete product sum with linear twist, as there is no invariant contribution to compactly supported H². Artificial zeroing at the finitely many shifted singular points is harmless. This argument uses primary standard Kloosterman monodromy/Deligne facts already used in the previous local review; no pointwise Weil-to-incomplete transfer is asserted. If t or t′ vanishes, the local trace degenerates and this theorem is not applied. If shifts coincide, the tensor can contain invariants and is not claimed to cancel.

## 5. A second, genuinely recursive modular-real contraction on very far dual pairs

Take the selected VERY FAR pair U≈T in (4), prime approximant numerator q=p≈T and t,t′ both units. Here S=U K/T≈K, R₁=p S and P=S T². The exact stationary dual (6) and (7) lead to the normalized incomplete trace sum
    J=Σ_{m≈R₁} W(m/R₁) G(m mod p) e(−p C δ²/m).
Parameter P is the actual real reciprocal scale, not a small weight. The weight derivative scale V is subpower, and the shifts and signs of m can be treated separately by fixed dyads.

Apply weighted van der Corput twice with positive shifts h_i≤H_s, where
    H_s=floor((p/T) S^(3/2) K^(−ζ₀))≈K^(3/2−ζ₀)
with fixed small margin. These shifts are ≪p. The four trace shifts 0,h₁,h₂,h₁+h₂ are pairwise distinct modulo p except h₁=h₂; the bad shift pairs cost O(H_s^-1) in the normalized average and are bounded trivially. On all other pairs §4 gives complete four-shift correlation O(sqrt p), with any additive twist. The exact r=2 real reciprocal differences have normalized second derivative of comparable magnitude P h₁h₂/R₁² and all higher derivatives appropriately bounded. This scale is at most S² K^(-2ζ₀), by the choice of H_s. Complete m modulo p after the two genuine differences. Its normalized additive dual spacing is R₁/p=S. The central additive dual integrals sum in absolute value O(1): when the differentiated real scale is below a sufficiently small multiple of S only the zero dual matters; otherwise use weighted second derivative integral bound on O(1+P_diff/S) central duals, obtaining O((1+P_diff/S)/sqrt P_diff)≪1 as P_diff≤S². The normalized amplitude V≪sqrt S by fixed power, and all noncentral tails are summable by integration by parts. This is exactly the signed modular-real Poisson mechanism of the earlier high-D d proof, now on the ACTUAL far-Gram trace after the d and ell transforms, not on a fictitiously independent local coefficient.

Hence each good twice-differenced m sum has size ≪X^ε R₁/sqrt p. Two van der Corput iterations give the true signed contraction
    |J| ≪ X^ε R₁ [H_s^-1+p^-1/2]^(1/4)
         ≪ X^ε R₁ K^(-3/8+ζ₀/4).                     (9)
No endpoint-scale assertion is made for this isolated actual far-pair kernel.

In restoring C_p from G, its constant −1 term in (7) costs at most O(R₁); the r=0 residue uses the exact Ramanujan sum C_p(t,t′;0) and occurs O(R₁/p) times, also costing O(R₁). Both are power-smaller than the uncontracted √p R₁ main scale. Thus after multiplying N/sqrt P from (6) the actual complete modular/real far-pair kernel gains K^(-3/8+ζ₀/4) compared to its preceding absolute central estimate √p R₁ N/sqrt P. Stationary approximation errors in (6) are much smaller at U≈T (P≈K T²) by their extra P^-1 factor and the subpower derivative costs, even when summing complete sums absolutely.

This is a genuine recursive signed mechanism: the first d transformation exposed the Kloosterman trace at the shifted Gram level, and a second real stationary transform exposes another reciprocal phase with a true higher-order complete correlation. It DOES NOT license multiplying prior d contraction factors by (9) on the same sum; each is a separate valid estimate in its own expansion. In particular the very-far ordinary label pairs still have large positive density T⁴ and the local gain in (9) is much too small alone to meet the full joint norm (3). Composite numerator trace degeneracies, other δ scales, and strong signed average across those actual pair labels remain to be solved.



Independent Arithmetic FULL PASS §§1–5: exact d B-process/root residual and total error, actual Gram substitution and medium weighted scope, projective monodromy product argument (distinct finite inertia, tame A¹ trivial, Goursat and scalar twists), bounded conductor and complete Deligne correlation, and selected prime very-far m hybrid contraction. No full joint norm or multiplying independent contraction factors.


**Independent mathematical review §§1–5: FULL PASS in the selected stated scope.** Checked the d stationary action, all dual ranges and aggregate errors, fixed residual Fourier-mode treatment, weighted medium ordinary-difference Gram bound, prime trace identity, projective monodromy and Goursat independence using standard Katz Kloosterman monodromy and [Fouvry–Kowalski–Michel, A study in sums of products](https://arxiv.org/abs/1405.2293), multi-shift Deligne bound, and second signed reciprocal contraction K^(-3/8+ε) for prime a≈T and unit t,t′ in the very-far kernel. This is not the full joint norm; neither scalar trace separation nor multiplication of earlier contraction factors is justified. Root checked the proof scope. Internal AI audit, not human peer review.


## 6. Squarefree composite numerators and the actual averaged far modular residues

The very-far hybrid m-step can be extended beyond a prime numerator and unit t,t′. We state this on the same balance high-D and U=|δξ|≈T family, so the approximant modulus q=|a|≈T and S=U K/T≈K, R₁=qS, P=S T². As before the ell Poisson stationary leading phase is −q C δξ²/m with m≈R₁, and its uniformly bounded smooth amplitude derivative scale V is subpower. Its errors have already been separated. We first prove a shift-collision mean that replaces the prime h₁=h₂ exception.

Let q′ squarefree with all primes ≥5, and H_s≥1. For positive distinct h₁,h₂≤H_s,
    H_s^-2 Σ sqrt(gcd(q′, h₁h₂(h₁−h₂)(h₁+h₂)))
        ≪ X^ε(1+sqrt(q′)/H_s).                         (10)
To prove this, write h₁=z x,h₂=z y with gcd(x,y)=1, x,y positive distinct and max(x,y)≤H_s/z. For every squarefree divisor f|q′, conditions f|x y(x−y)(x+y) can be assigned prime by prime to one of four linear forms. Each assignment defines a lattice of index f in Z², since the primes are distinct and every imposed linear form is nonzero modulo its prime. There are at most 4^ω(f) assignments. A determinant-f lattice has O(1+B²/f) AMBIENT primitive integer points in a centered square of sidelength O(B): if its second successive minimum exceeds a fixed multiple of B all points in the box are collinear and only two ambient primitive vectors can lie on that line; otherwise the ordinary successive-minima lattice count is ≪B²/f (the product of minima is comparable to f). This is a statement about primitive in Z², as needed here. Thus divisor expansion gives uniformly
    Σ_{primitive x,y≤B, x≠y} sqrt(gcd(q′, x y(x−y)(x+y)))
          ≪ X^ε (sqrt(q′)+B²).
Because q′ is squarefree, the extra common factor z⁴ contributes at most sqrt(gcd(q′,z)). Elementary divisor expansion yields
    Σ_{z≤H_s} sqrt(gcd(q′,z))≪X^ε H_s,
    Σ_{z≤H_s} sqrt(gcd(q′,z))/z²≪X^ε.
For the first use floors counting positive multiples, for the second write z=g k and sum g^-3/2. Combining with B=H_s/z gives (10). Bad global shifts h₁=h₂ form fraction O(H_s^-1) and are handled trivially.

Now suppose first q is squarefree (ignore fixed primes 2,3 by placing them in a bounded bad factor). More generally the argument below permits a powerful bad component, but its size is recorded explicitly. Split q=b q_g into coprime factors, with q_g the product of exponent-one primes p≥5 of q for which both t,t′ are units; put every other prime power in b. CRT factors C_q into its complete local inverse-difference correlations with parameters scaled by the CRT units; the unit restrictions and bounds are unchanged. For all bad local moduli in b use only trivial magnitude at most the modulus; no prime-power correlation is assumed. 

Partition actual m by g=gcd(m,q_g), and set m=g n, q′=q_g/g. On local good primes dividing g the exact zero-residue value C_p(t,t′;0) is a Ramanujan sum of size at most p; treat its product trivially by g. On good primes in q′, n is a unit in the actual mask, and the local weight is
    C_p(t_p,t′_p;g n) / sqrt p
       = G_p(g n) − p^(-1/2),
with G_p as in §4; extend this expression by zero at n=0 mod p to impose the actual n unit mask. Its pointwise magnitude is O(1) uniformly. At bad primes in b normalize their C local factors trivially by the corresponding modulus, giving size≤1. Hence the raw amplitude prefactor for this fixed-g residue family is at most
    b g sqrt(q′)=sqrt(q) sqrt(b g).
The remaining normalized trace sequence is periodic modulo q/g=b q′. Its n length is R₁/g, real action −q C δ²/(g n) has the same normalized phase parameter P, and complete additive dual spacing remains (R₁/g)/(q/g)=S. All smooth normalized n weights retain the prior V derivative bounds.

Take two positive shifts in n of length H_s≈H₀/g when this grows at least one by the integer margin, where H₀≈(q/T) S^(3/2) K^(-ζ₀)≈sqrt q K^(-ζ₀). As before the real double-difference scale is P H_s²/(R₁/g)²≲S², so the sum of absolute central real Fourier integrals after completion is O(1). At each good prime p|q′ with all four shifted residues 0,h₁,h₂,h₁+h₂ distinct modulo p, the complete normalized four-factor correlation with any additive linear twist is O(sqrt p). Indeed expand the bounded clipped local trace G_p−p^(-1/2) on the unit mask. Each nonempty subset of distinct G_p shifted factors has the sheaf correlation proved in §4 (a missing conjugate is simply absent); unit-mask deletions change only finitely many points of bounded size. The all-constant term has extra factor p^-2, hence also harmless. Unit scaling n→g n does not alter the nontrivial projective singularity separation. At primes dividing h₁h₂(h₁−h₂)(h₁+h₂) use the trivial complete p bound. At all bad moduli b use their normalized trivial bounds. CRT and additive twists therefore give complete normalized correlation
    ≪ X^ε b sqrt(q′) sqrt(gcd(q′,h₁h₂(h₁−h₂)(h₁+h₂))).
Divide by the period b q′ and use (10), handling equal integer shifts trivially as O(1/H_s) in the averaged vdc inequality. Two differencing steps yield for the normalized n sum the contraction
    ≪ X^ε [1/H_s + 1/sqrt(q′)]^(1/4).                 (11)
All genuine real stationary integrations and the CRT factors have been kept coupled in this estimate. In particular no prime-square isolated local factor was used to infer it.

Restoring raw amplitude and n count, relative to the generic uncontracted √q R₁ scale, the fixed-g contribution is at most
    X^ε sqrt(b/g) · [(g/H₀) + sqrt(b g/q)]^(1/4)
      ≪ X^ε q^(-1/8) [ b^(1/2) g^(-1/4) + b^(5/8) g^(-3/8) ],
absorbing the fixed small margin as an arbitrarily small loss, since H₀≈sqrt q. If H_s<1 (so g large ≳H₀), use trivial normalized sum instead; its raw factor sqrt(b/g) is already within the same conservative bound. Summing over all g|q_g by divisor bounds proves
    signed stationary m sum ≪ X^ε sqrt(q) R₁ · q^(-1/8) b^(5/8).   (12)
Thus at squarefree q with all t,t′ units, b is bounded and this is the same K^(-3/8) far contraction as the prime case, now including all m residue classes and all composite shift collisions. For arbitrary t,t′ it isolates the exact bad-prime loss.

We can remove the unit modular t,t′ restriction in the AVERAGE over actual ordinary pairs at fixed a,b_i. Recall from the earlier actual mean-gcd lemma that for the true central residual labels
    Σ_i sqrt(gcd(q,t_i)) ≪ X^ε T²,
with the same bound for the actual selected leading stationary subset. Put g_i=gcd(q,t_i). For squarefree q, apart from bounded small primes b≤C g_i g_i′. Select initially g_i,g_i′≤G=q^(1/12). Then (12) gives gain at least q^(-1/8)G^(5/4)=q^(-1/48) over the generic √q R₁ kernel scale. For the complementary pairs use the prior ABSOLUTE completed central estimate: the raw uncontracted very-far m weight is bounded by
    X^ε sqrt(q) R₁ sqrt(gcd(q,t_i,t_i′)),
after summing nonzero m gcd factors by divisor expansion (all central m nonzero). This is the previous (8) before the real stationary prefactor; it requires no unit residue assumption. Its pair-dependent gcd factor is at most (g_i g_i′)^(1/4). For indices with g_i>G,
    Σ g_i^(1/4) ≤ G^(-1/4) Σ sqrt(g_i) ≪ X^ε T² G^(-1/4),
while the unrestricted partner sum is O(X^ε T²). Therefore all complementary pairs combined get the same q^-1/48 saving on their positive weighted far mass. The very-far restriction only reduces these positive pair bounds. The separate real ell-Poisson stationary prefactor N/sqrt P and its prior tiny errors remain unchanged.

This proves a genuine averaged far Gram CONTRACTION by q^(-1/48) on all actual very-far ordinary/residual pairs, at each large squarefree q≈T (without imposing units on t or t′). For small powerful component B₀ of q one can also retain the group of numerators with B₀≤q^θ for any fixed θ<1/25: good b≤B₀ G², and the previous absolute raw bad-pair bound incurs at worst sqrt(B₀). Balance the two by G=q^((1−θ)/12); the resulting signed factor is q^(-(1−25θ)/48), up to subpowers. This treats the specified small powerful subset only; no power-saving average of large powerful parts in this transformed far Gram is claimed.

These extra contractions are still much smaller than the far U≈T density deficit relative to the desired full joint norm. They extend the actual trace recursion beyond prime unit residues, but do not prove (3), a full far Gram bound, or a global outer cutoff. No independent d contraction on the same original sum is multiplied into these estimates. The named balance scales, exact Fourier-mode treatment and smooth component scope remain unchanged.



Independent Review14 second FULL PASS on §§1–5, including primary-standard projective monodromy independence and bounded conductor, exact signed d and ell stationary transforms/error scales, generic medium Gram selected orientation, and prime unit very-far second hybrid contraction. Independent Arithmetic FULL PASS on §6 composite far extension, primitive lattice collision mean, CRT clipped trace and m residue split, q^-1/8 b^5/8 raw factor and averaged bad modular residue q^-1/48 / small powerful threshold. No full joint norm.


## 7. Recursive trace contraction at intermediate ξ separations

The second hybrid signed contraction of §5 need not be confined to very far U≈T. Keep the selected PRIME approximant q=p≈T and unit t,t′, with high-D original chart and subpower normalized weights. For any fixed-frequency mode and signed ξ-pair dyad U=|δ|, the actual nonzero ell-Poisson stationary dual has
    S=U K/T,   R₁=p S,   P=S T²,
and phase −p C δ²/m as in (6). We seek cancellation of its normalized trace sum G(m) with real reciprocal phase. When p is prime the m≡0 term and C_p−sqrt p G are still bounded separately as before (central m interval length R₁; if R₁<p there may be no nonzero multiples of p, otherwise O(R₁/p) exact count). The following statements concern growing central ranges and the stated prime unit trace only.

For K^(1/2+eta₁)≤U≤K² with any fixed eta₁>0, take THREE van der Corput differences in m, with positive shifts ≤H_s, where
    H_s≈(p³ S²/T²)^(1/3) K^(−ζ₀)
        ≈ K^(-1/3) U^(2/3) K^(−ζ₀)
for small fixed ζ₀>0 depending on eta₁. Here S≤1, R₁=pS and H_s grows by a fixed power. The real normalized three-difference phase and all its fixed derivatives are bounded by
    P H_s³/R₁³≲K^(−3ζ₀),
so after these actual differences the derivative scale is only subpower. Complete modulo p. The normalized additive dual spacing is R₁/p=S, possibly <1; ordinary Fourier derivative bounds give total absolute completed real integrals O(X^ε/S). Indeed the smooth amplitude normalized derivatives are subpower, and summing their Fourier transform at spacing S costs at most that factor, with far tails by enough derivatives. The completion factor is R₁/p=S.

For the eight shifted trace factors, all subset shifts are distinct modulo p except O(H_s^-1) fraction: all 3 shifts are positive and their total <p, and any integer equality between two different subset sums is a nontrivial signed linear relation in the three shifts, with at most O(H_s²) solutions when two are fixed. Good shifts have complete correlation O(sqrt p) with every additive twist by §4's fixed-number projective monodromy argument. Bad shifts are bounded trivially. Thus each good completed triple-difference sum is O(X^ε sqrt p), normalized by R₁; three van der Corput recursions yield
    |J| ≪ X^ε R₁ [ H_s^-1 + sqrt p/R₁ ]^(1/8)
         ≈ X^ε R₁ [ K^(1/3+ζ₀)/U^(2/3) + K^(1/2)/U ]^(1/8). (15)
This is a genuine signed contraction throughout U>K^(1/2) by a fixed-power margin. Stationary ell errors remain tiny since P=U K T is still large. The threshold U≈K^(1/2) is exactly R₁≈sqrt p; complete sqrt-p correlation and absolute dual completion cannot by themselves give saving when the physical m summation is shorter than that length.

For S≥1 bounded or subpower, the same triple-difference choice still works (dual Fourier mass O(X^ε(1+1/S)), normalized bound O(X^ε /sqrt p) after completion), so there is no missing transition at S≈1. For growing S≤K, one may combine with the two-difference version H_s≈(p/T) S^(3/2) K^(−ζ₀) and arbitrary S² real derivative completion as in §5. Taking the better valid bounds yields scale-dependent contractions up to the macro far regime U≈T. The positive near/medium Gram result in §3 reaches U≈K^(1/3) at q≈T; the intermediate interval between that and the new complete-correlation threshold is NOT thereby closed. More importantly the new local contractions in (15) do not compensate the entire actual far pair density. No full joint norm follows.




**Independent mathematical audit §§6–7: FULL PASS** for the explicit squarefree composite extension and intermediate prime-unit gap contraction. The primitive homogeneous index-f lattice bound and divisor collision mean, CRT clipped/zero residues and averaged gcd/powerful terms give q^(-1/48) at all squarefree residues in the selected very-far kernel, with the stated small-powerful scope. For intermediate U>K^(1/2+η), three genuine differences and completion of spacing S≤1 give (15). Separate stationary errors and overall pair density remain; no full joint norm or endpoint. Root checked scope and arithmetic. Internal AI review.
