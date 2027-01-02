# Actual high-rescaled-denominator hybrid d average via two modular differences

January 2, 2027. Reviewed restricted theorem. This concerns the actual rescaled mixed q-Poisson arc family with ordinary coprime v,w and |u|≈T, in the high denominator regime that is not covered by the earlier endpoint arc theorem and where detuning L can be too small for the q/eta stationary asymptotic. It retains the true finite inverse-a modular coefficient AND the rapidly varying real reciprocal phase. We exploit complete modular correlations only AFTER two genuine d differences reduce the real derivative scale. At exact balance the argument yields a fixed power contraction over all numerator dyads in the named high-denominator region (bad numerator/label sets are counted separately, not assumed absent). This is not a full outer diagonal bound or a global C3 exponent.

## 1. Exact d-compatible q completion before stationary expansions

Use the independently checked actual rescaled C3-380/C3-386 mixed main chart and the earlier low-denominator signed q theorem. We state the uniform aggregated application at exact balance
    T=A≈K³, Q=TK≈K⁴, Y≈TK, F=T K²/Y≈K,
with V=K^{o(1)} in the usual X^ε sense (arbitrarily small fixed seminorm-growth exponent). The individual d lemma below is valid more generally with the same explicit F,Q,V inequalities. Fix a high reduced α-denominator dyad
    K^(7/2)≲D≲Q,      |a|≈J:=D/F,
a nonzero signed approximant numerator, and d≈D with gcd(a,d)=1. Here a is the approximant numerator and T denotes the original Fourier scale; the notation J avoids confusing the two. Fix the true ordinary labels v,w≈T coprime, u=σw+τv with |u|≈T and E=vw, and the signed product numerators |b_i|≈K, exactly as in the reviewed rescaled chart. Its smooth physical phase has α=u t/R with R=E Q²/X0, R/|u|≈F. Introduce exact detuning
    η=dQ(α−a/d),    λ=Qη/d.
The full-width arcs have |η|≤2 with a fixed smooth cutoff. Decompose into smooth η dyads |η|≈η₀≲1 plus a natural center |η|≲D/Q, and put L=Q η₀/D. On the natural center one can take effective η₀≈D/Q and L≈1. The smooth d/dyad cutoff and these detuning cutoffs are independent of product q labels; no sharply masked physical q tuples are introduced. In the high D family expanded full-width arcs may overlap near D≈Q; all claims below are for sums of the stipulated individual smoothly cutoff arc contributions (or disjoint subfamilies), not arbitrary overlap-normalized partitions. The latter would require separate d-smoothness proof.

After exact finite bilinear Fourier expansion and the two ordinary q Poisson sums (as proved in previous rescaled note), fix their true raw integer indices m,n and residuals
    r₁=a E b₁−u n,   r₂=a E b₂−u m,
    s_i=r_i/u,       c_i=E b_i/(uQ).
The common central q-grid window for the entire fixed d and η dyad can be enlarged to |r_i|≲T K^ζ: the exact grid localization allows |s_i|≲(V+L)D/Q·X^ζ, which is subpower on the named balance scales because L D/Q≈η₀≤2, D≤Q and V=K^{o(1)}. The exact m,n are fixed along the d sum; no nearest-grid rounding condition depending on d survives. Noncentral q Fourier modes outside this common window have arbitrary fixed-order nonstationary decay, uniformly, since their normalized linear frequencies exceed both the phase derivative L and the amplitude derivative V by a small power. All parameters and label masses are polynomial, so enough derivatives discard their total errors. Each v,w,b_i has O(K^ζ) possible m,n (adjust arbitrarily small ζ). Both stationary and nonstationary central labels can be kept.

At fixed x₁,x₂ (the normalized real q integration variables) and η, the exact normalized continuous q phase is
    e( (Q/d)[η(x₁x₂+c₂x₁+c₁x₂)+s₂x₁+s₁x₂] ).
The finite modular coefficient is e_d(−a_bar m n). Reciprocity in reduced a/d gives exactly
    e_|a|(sgn(a) d_bar m n) e(−m n/(a d)).
Combining, the phase is therefore
    e_|a|(sgn(a) d_bar m n) e(−H/d),
    H=m n/a−Q[η(x₁x₂+c₂x₁+c₁x₂)+s₂x₁+s₁x₂].        (1)
Crucially H is independent of d in this order of summation and integration. It is not a slowly varying real phase: |H|≈J Q², as m,n≈±a Q (the common |r_i|≤T K^ζ is power-smaller than |a E b_i|≈J T²K), and the correction is only O(Q K^ζ). The original actual raw smooth amplitudes, ordinary real modulation absorbed exactly, and normalized t=(R/u)(a+η/Q)/d have bounded size and fixed normalized d/D derivatives O_j(V^j), uniformly in fixed x₁,x₂,η and labels. The overall factor before q/η oscillatory integrations is K^-2 F L/D up to a smooth comparable d-dependent factor, since Q²/d from finite q Poisson, dt/dη≈F/(dQ), and the shell η length ≈η₀. This exact representation incurs no q or eta stationary approximation, important for D≈Q,L≈1. Previously separately controlled original comb replacement errors remain unchanged.

## 2. Modular two-difference estimate with the actual real reciprocal phase

We give a general d lemma used inside (1). Let q_a=|a|≈J, and let q_sf be the product of primes occurring to exponent exactly one in q_a (drop the prime 2 from this factor, absorbing it by a fixed constant if necessary). Write q_a=q_sf q_bad with disjoint prime supports, the remaining q_bad composed of the squares/powerful part and possibly 2. Let B=m n signed integer and g=gcd(q_sf,B). Keep the actual smooth bounded d amplitude W(d/D) supported in a fixed positive comparable box, derivatives O_j(V^j). Consider
    S=Σ_{d∈Z,(d,q_a)=1} W(d/D)
                e_{q_a}(sgn(a) B d_bar) e(−H/d),       (2)
where H is any fixed real polynomial-height number with |H|≈J Q², so the normalized reciprocal phase scale is Λ=|H|/D≈Q²/F. Below a linear real term L₁d and any d-independent phase may also be included in (2), since the two differences will remove them exactly.

Take H_s=floor(D F/(Q K^(1/20))). On D≥K^(7/2) the shift length grows at least K^(.45) up to constants, and H_s≪D. Apply the ordinary weighted-sequence van der Corput differencing inequality twice with shifts 1≤h₁,h₂≤H_s, treating nonunit d as zero terms. The normalized squared inequality at each step is O(1/H_s plus the average absolute normalized shifted correlations); Cauchy over first shifts before the second inequality yields
    |S/D|⁴ ≪ H_s^-1
          + H_s^-2 Σ_{1≤h₁,h₂≤H_s} |S_{h₁,h₂}|/D,    (3)
where S_{h₁,h₂} is the twice differenced signed d sum on the actual common four-shift unit mask. The amplitude is a product of four shifted/conjugated smooth weights, still normalized d derivative scale V and compact comparable support. This standard inequality has no boundary error issue because the weights are smoothly extended by zero and all shifts are much shorter than D. A constant or linear phase in d vanishes after two differences.

The genuinely real phase in S_{h₁,h₂} is Δ_{h₁}Δ_{h₂}(−H/d). For each fixed normalized derivative order j,
    |(D∂_d)^j Δ_{h₁}Δ_{h₂}(−H/d)|
       ≪_j Λ h₁h₂/D² ≤ C_j F K^(-1/10).
Indeed the double difference is the exact integral of the reciprocal second derivative over the two shift intervals. Thus its exponential can NOW be included in the smooth amplitude at derivative scale
    W₀=1+V+F K^(-1/10)≪ F
by a fixed power at balance. This does not claim the ORIGINAL real phase is bounded variation. The exact modular factor remaining after both differences is the rational inverse correlation with coefficient sgn(a) B:
    e_{q_a}(sgn(a) B [ 1/(d+h₁+h₂)−1/(d+h₁)
                               −1/(d+h₂)+1/d ]),
on all four actual unit denominators (inverses interpreted modulo q_a).

Complete this genuine modular weight in d modulo q_a using the smooth amplitude and ordinary Poisson. Spacing of normalized dual arguments is D/q_a≈F. By Fourier integration by parts, all nonzero duals are arbitrarily power-small against polynomial label counts, since W₀≪F by fixed power; their complete sums can be bounded trivially by q_a. On the zero dual, perform CRT. For any prime p|q_sf with p∤B h₁ h₂, the rational difference has a nonzero simple pole modulo p. If h₁,h₂ are distinct and not opposite, all four poles are distinct; if equal or opposite, the colliding coefficients are ±2 and at least one simple pole remains (p odd, nonzero shifts). Thus it is a nonconstant rational function not of Artin–Schreier form, and Weil gives O(sqrt p) for the complete additive sum on the four-unit mask (at most finitely many excluded points). Bad squarefree primes p|B h₁h₂ are bounded trivially. All prime-power components in q_bad are also bounded trivially; no prime-power square-root claim is needed. The complete zero-dual bound is
    ≪ X^ε q_a q_sf^(-1/2) sqrt(gcd(q_sf,B h₁ h₂)).
Consequently the true differenced d sum satisfies
    |S_{h₁,h₂}|/D ≪ X^ε q_sf^(-1/2)
                         sqrt(gcd(q_sf,B h₁ h₂)).
Average over the two nonzero shifts before taking roots. Since q_sf is squarefree, writing g=gcd(q_sf,B), the additional gcd factor concerns q_sf/g. For any squarefree divisor r of q_sf/g with r|h₁h₂, distribute its prime factors into r₁|h₁ and r₂|h₂ with r₁r₂=r. The count of such positive shift pairs is ≤τ(r) H_s²/r (there is no added 1 for counts of nonzero integer multiples). Divisor expansion therefore gives
    H_s^-2 Σ_{h₁,h₂≤H_s} sqrt(gcd(q_sf,B h₁h₂))
       ≪_ε X^ε sqrt(g) Σ_{r|q_sf/g} τ(r)/sqrt r
       ≪ X^ε sqrt(g).
Combining with (3) proves the genuine hybrid contraction
    |S| ≪ X^ε D [ H_s^-1 + sqrt(g/q_sf) ]^(1/4).       (4)
It uses the actual modular inverse coefficient and the exact real phase simultaneously. It is not a local isolated p² parameter argument and has no independent CRT-factor assumption. The only additional complete-sum input is classical fixed-degree finite-field additive rational Weil, applied at good primes after actual differences.

## 3. Exact Gaussian alternative: a linear d Fourier correction is harmless

For L≥1, retain the exact q Gaussian Fourier identity, rather than the leading approximation or direct trivial q integral. At fixed η≠0, write
    λ=Qη/d,    B_cont=(Q/d)(η c₂+s₂),    C_cont=(Q/d)(η c₁+s₁).
The exact compact q integral is
    |λ|^-1 ∫∫ fhat_d(ω₁,ω₂)
                   e(−(B_cont+ω₁)(C_cont+ω₂)/λ)
                   dω₁ dω₂.
As verified in the rescaled note, this is the exact continuous bilinear Gaussian Fourier transform. After multiplying by finite reciprocity e(−mn/(a d)) the phase splits into:
- reciprocal in d, from −mn/(a d) and −B_cont C_cont/λ;
- d-independent terms −(B_cont ω₂+C_cont ω₁)/λ;
- exactly LINEAR in d term −ω₁ω₂ d/(Q η).
The reciprocal coefficient remains ≍J Q²: on the central window |s_i|≤K^ζ, and |η|≈η₀≥D/Q for L≥1, its correction size O(Q K^O(ζ)/η₀) is power-smaller than J Q² on high D. The linear and constant phases disappear exactly in the two-difference lemma, regardless of their size. Thus (4) applies inside the exact Fourier integral, without any q-stationary approximation error. The normalized d derivatives of fhat_d have uniform envelopes
    |(D∂_d)^j fhat_d(ω₁,ω₂)|
       ≪_{j,M} V^j Π_i(1+|ω_i|/V)^(-M)
by compact support and actual mixed derivative bounds, so divide by this envelope when using (4) and integrate it at cost O(V²)=K^{o(1)}. The exact Gaussian factor contributes 1/L. This alternative is useful even when L is not large enough to justify the signed η stationary expansion.

For sufficiently large L≥K^(1/10), the earlier q and η stationary expansions also apply uniformly in d as already proved. Their leading action is e_{|a|}(sgn(a) mn d_bar) e(−H_*/d), |H_*|≈JQ² with actual smooth d amplitude, so (4) can be applied there instead and preserves both previously obtained stationary factors (including the 1/sqrt L detuning gain). The first Gaussian approximation error relative to that prior signed scale is V³/sqrt L, the second V^(5/2)/L, both power-small by more than K^-1/30 after choosing the arbitrarily small seminorm exponent. Sum all such errors absolutely as previously; they do not get an unproved modular gain.

## 4. Uniform average over numerator a and actual central labels at balance

We now remove the restriction that q_sf or gcd(q_sf,B) individually be favorable, for the aggregated high-denominator arc family at exact balance. Here J≈D/F is between K^(5/2) and K³, and there are O(J) possible actual a. Raw actual central label mass per a is ≪X^ε T² K², since u and v contribute O(T) each with w fixed by u,v, the b_i ranges O(K), and the common raw residual window allows only subpower many m_i per ordinary/product tuple. This bound applies to the exact integrals of §§1,3, not just stationary label subsets.

First discard the numerators with powerful part q_bad (apart from a fixed 2) ≥J^(1/16). An integer all of whose prime exponents are at least two has count O(X^1/2) up to X (write uniquely as square times cube of a squarefree number). Hence the tail reciprocal sum of such powerful numbers q_bad≥J^(1/16) is O(J^-1/32) by dyadic summation. Counting their integer multiples a≈J (no added 1 needed for nonzero multiples) shows at most O(J^(1−1/32)) such bad numerators. Their full actual raw label mass costs only this proportion of the trivial sum. They are not assigned the signed contraction. For all remaining a we have q_sf≳J^(15/16).

Next for each a discard central labels with g=gcd(q_sf,m n)>J^(3/4). As gcd(a,m n)≤gcd(a,m)gcd(a,n), some divisor g₁ of a with g₁>J^(3/8) divides one of the actual m_i. Then g₁ divides the corresponding residual r_i by its defining equation, and writing a=g₁ a′, m_i=g₁ m′ gives
    r_i/g₁=a′ E b_i−u m′.
This integer cannot vanish on these bad labels: if it vanished, coprimality gcd(E,u)=1 would force u|a′ b_i, but |a′ b_i|≪J K/g₁≪T by a fixed power on J≤K³ and g₁>J^(3/8) (indeed K J^(5/8)≤K^(23/8)<K³). For each fixed a,u,b_i,g₁, denote h=gcd(a′ b_i,u). Its congruence in v is a′ E b_i≡r_i/g₁ mod u, where the nonzero integer r_i/g₁ has magnitude ≪T K^ζ/g₁ and must be a multiple of h. The number of such multiples is ≪T K^ζ/(g₁ h), with no added 1. After division by h, the unit quadratic congruence E≡±v² mod |u| has only X^ε roots modulo |u|/h, and there are O(X^ε h) possible lifts in the actual v-range O(T). Thus this label count is ≪X^ε T/g₁, even for arbitrary composite u and arbitrary gcd(a,u). The other b and residual coordinate cost their usual K times subpower choices. Sum both signed b ranges, O(T) possible u, the divisor g₁ of a and both m_i orientations, giving total bad raw mass per a
    ≪ X^ε T² K² J^(-3/8).
This discard also receives no signed d gain.

For the retained numerator/label set, g/q_sf≪J^(-3/16). In (4) its fourth-root term is ≪J^(-3/128)≤K^(-15/256), while H_s^-1/4≤K^(-9/80) up to constants. Both exceed a fixed positive saving K^-1/30. The discarded powerful numerator fraction is ≤J^-1/32≤K^-5/64, and the discarded gcd fraction is even smaller; they can be summed trivially and still fit K^-1/30. All X^ε/subpower losses can be chosen much smaller than these fixed margins. For exact Gaussian or actual stationary representations their uniform amplitude bounds are the same respective prefactors; the bad sets need not receive any oscillatory improvement.

Restoring the genuine prefactors and summing all a,b,u,v,m,n gives the following high-D normalized diagonal ratios, before the actual outer Bcal:
- natural/direct q center L≲1: ≪ X^ε D L K^-1/30 (on the natural center take L≈1);
- exact q Gaussian with L≳1: ≪ X^ε D K^-1/30, using the subpower V² Fourier envelope;
- sufficiently large L≥K^(1/10) actual q and eta stationary branch: ≪ X^ε (D/sqrt L) K^-1/30 plus the separately power-smaller total stationary errors.
For the last branch this is the same positive stationary label estimate as before at full-width scale, but now with a genuine stronger coupled modular-and-real d contraction. Smaller eta shells may have additional density savings which are not needed here. The first two bounds are meaningful even at D≈Q,L≈1 where the previous q+eta leading asymptotic is unavailable. They are not close to the full C3 diagonal target on their own: even D K^-1/30 is a large deficit. Most importantly the proof does not use isolated p² cancellation or suppress the complementary d-CRT factor; the exact whole modular phase and real reciprocal phase are retained until their two genuine differences.

This theorem is for the indicated summed smooth arc family (or any disjoint subfamily specified by the same smooth d-compatible cutoffs); near D≈Q an overlap-normalized complete Dirichlet partition may introduce nonsmooth d-dependent factors, and no such arbitrary partition or generic complementary x-dyad claim is made. No global exponent changes.




## 5. Stronger uniform numerator average and larger two-difference shifts

The previous discard thresholds are not necessary if the actual gcds are averaged before taking the small root in the hybrid estimate. We also can complete the differentiated real weight with its nonzero dual integrals retained, raising the shift length by sqrt F. This gives a stronger fixed-power actual contraction over the same high-D family.

First improve the shift choice to
    H_s=floor(D F^(3/2)/(Q K^(1/20))).
For fixed positive h₁,h₂≤H_s let P=(Q²/F) h₁h₂/D² be the true normalized real second-difference phase scale. Uniformly P≪F² K^(-1/10). On the normalized d/D interval, the twice-differenced reciprocal phase's second derivative has fixed sign and comparable magnitude P, and all higher fixed derivatives are O_j(P). This follows by the exact two-shift integral of the fourth derivative of −H/d, with d and its shifts comparable. This also holds for the exact Gaussian alternative, because its additional linear d term vanishes under both differences.

In the modulo-q_a Poisson completion, retain all central additive duals |ell|≲1+P/F, rather than requiring only ell=0. The same rational complete bound
    ≪ X^ε q_a q_sf^(-1/2) sqrt(gcd(q_sf,B h₁ h₂))
holds uniformly after any additive linear twist in the complete variable: a nonzero simple pole at each good prime is unaffected by a linear twist, so the finite-field Weil bound persists. Noncentral duals |ell|≫1+P/F give negligible total by ordinary nonstationary integration by parts: slope ell D/q_a dominates all normalized real differentiated phase derivatives, and amplitude derivative V≪F. If P is below a fixed small multiple of F, all nonzero duals are nonstationary and the central zero integral costs at most O(1). Otherwise P≳F, and the normalized real phase in each central dual has second derivative ≍P and monotone first derivative. The same elementary weighted integral estimate used in the earlier signed detuning proof is O(P^-1/2+V log(2P)/P)=O(P^-1/2), because V≪sqrt F by fixed power at balance. Hence summing all central absolute integrals costs
    O( (1+P/F)/sqrt P ) = O(1)
since P≲F². This proves the previous differenced sum bound with the same constant and thus the hybrid (4) with the LARGER H_s, using actual stationary oscillation in the completed additive duals rather than assuming the differentiated real coefficient is slow.

Next improve the aggregate gcd and powerful estimates without any discard. For each signed a≈J and any positive divisor g|a, restrict central labels by g|one raw integer m_i. Then r_i/g=(a/g)E b_i−u m′ is an integer in |r_i/g|≲T K^ζ/g. For NONZERO such residues, the same argument from §4 gives fixed-a,u,b count of possible v,r_i/g ≪X^ε T/g: factor h=gcd((a/g)b_i,u), count nonzero multiples h without +1, and lift unit square roots with O(X^ε h) choices in the physical interval. This needs no lower threshold on g. The ZERO residue is handled separately instead of forbidding it: it forces u|(a/g)b_i since gcd(E,u)=1. At fixed a,g,b_i the right side is nonzero of polynomial height, so only X^ε choices of u (including signs), and then O(T) possible v, with w fixed by u,v and the other raw central residual coordinate costing subpower choices. Summing u, both b ranges and the other central labels gives the uniform fixed-a bound
    # {actual central labels with g|m_i}
      ≪ X^ε T² K² (1/g+1/T).                            (5)
The full-window central labels here are exactly those used in the earlier q completion, so no stationary pruning or small residue hypothesis is assumed.

Using gcd(a,m_i)=Σ_{g|a,m_i} φ(g), (5) implies
    Σ_{actual central labels} gcd(a,m_i)
        ≪ X^ε T² K² (1+|a|/T) ≪ X^ε T² K²
at exact balance |a|≲Q/F≈T. By Cauchy and gcd(q_sf,m n)≤gcd(a,m)gcd(a,n), it follows that
    Σ_{labels} sqrt(gcd(q_sf,m n)) ≪ X^ε T² K².       (6)
This is an arithmetic mean on the actual coupled raw labels, not an assumed generic coprimality of m,n.

Let N₀=T² K² be the base raw mass bound per numerator. Sum the fourth-root factor in (4) over the true central label set using concavity (Hölder with exponent four) and (6):
    Σ_{labels} [H_s^-1+sqrt(gcd(q_sf,m n)/q_sf)]^(1/4)
       ≪ X^ε N₀ (H_s^-1/4+q_sf^-1/8).                  (7)
No bad gcd labels are discarded or assigned an unproved generic bound here.

Finally average the squarefree component over all signed |a|≈J. Write |a|=q_sf q_bad as before; q_bad is powerful up to a possible fixed factor 2. Since q_sf^-1/8≲ J^-1/8 q_bad^(1/8), counting multiples of q_bad and using the standard O(X^1/2) count of powerful integers gives
    Σ_{|a|≈J} q_sf^-1/8
       ≪ J^(7/8) Σ_{q powerful, or twice powerful} q^(-7/8)
       ≪ J^(7/8).
The sum converges by dyadic powers (1/2−7/8<0). Thus (7) gives the aggregated signed contraction factor
    X^ε (H_s^-1/4+J^-1/8)                              (8)
relative to the trivial numerator-by-label-by-d mass. This includes all actual numerator factorizations and gcds, replacing both discards of §4 by exact arithmetic averages.

At balance D≥K^(7/2), the enlarged shift length is ≳K^(1−1/20), while J≈D/F≥K^(5/2). Therefore (8) gives uniformly at least K^-1/5 saving up to the usual arbitrarily small exponent margins. At D≈Q=K⁴, H_s≈K^(3/2−1/20) and J≈K³ yield contraction K^(-3/8+1/80), and by using any arbitrarily small fixed margin in the shift choice this can be stated K^(-3/8+epsilon). The q/η exact representations from §§1,3 can use this stronger contraction unchanged. For large L, if the previous stationary approximation errors are not smaller than this stronger power, keep their explicit absolute terms rather than claim they acquire (8); the exact q-Gaussian alternative has no such approximation error.

This remains a genuine all-numerator hybrid coupled modular/real d mean on the smooth high-D arc family. It is stronger than the earlier d residue-progression and bad-mask cuts, and works in the actual near-Q complement with L≈1, but its remaining raw D factor is still much too large for the full outer target. The overlap-normalized arbitrary high-denominator partition and stronger signed correlation across other labels remain open.



Independent Arithmetic and Review14 both FULL PASS on §§1–4: exact high-D q/eta d-compatible phase, two modular differences, real differentiated derivative cost, exact Gaussian linear correction, CRT good-prime rational poles, discard count and K^-1/30 uniform balance exponent. Scope smooth arc components rather than arbitrary overlap-normalized partition. 


## 6. Fixed-order modular differencing family, extending into lower denominators

The coupled d argument has a general fixed-order form; it is not limited to the two-shift choice optimal near D≈Q. Keep exact balance. Fix an integer r≥2 independent of all scales. Assume D≳F and that the shift length
    H_s=floor( D (F³/Q²)^(1/r) K^(-ζ₀) )
grows by a fixed power, for a sufficiently small fixed margin ζ₀>0. All amplitudes and summation masks are the same smooth d-compatible arc components as before.

Apply the weighted finite-sequence van der Corput inequality r times instead of twice. Repeated Cauchy on the shift averages gives the normalized 2^r power bound H_s^-1 plus the average absolute normalized r-fold correlation over positive h_i≤H_s. Real reciprocal r-fold differences have normalized fixed-order derivative costs P, with
    P≈ (Q²/F) ∏ h_i/D^r ≤ F² K^(-r ζ₀),
and second derivative comparable to P with constant sign; this is again the exact r-dimensional shift integral of the appropriate derivative of the reciprocal. The d-independent and linear d-phase terms in the exact Gaussian alternative vanish for every r≥2. The additive Poisson duals therefore have total absolute central integral bound O(1), by exactly the proof in §5 (if P≲F no nonzero central dual; if F≲P≲F² use second derivative and O(1+P/F) central duals). This does not require a small ORIGINAL real phase.

The modular r-fold inverse correlation at a good squarefree prime p|q_sf is nonconstant even if many subset-sum shifts coincide, as long as p>r and p∤B∏h_i. Here is an elementary exact pole argument. Its additive rational function is a signed sum of reciprocals at the subset-sum poles x+Σ_{i∈I}h_i. Grouping coincident poles modulo p, the vector of pole residues (up to overall sign and reversal) is the coefficient vector of
    ∏_{i=1}^r (T^{h_i}−1)
in the group algebra F_p[T]/(T^p−1)=F_p[T]/((T−1)^p). Because each h_i is a nonzero residue, each factor has order exactly one in T−1 with nonzero initial coefficient h_i. Their product has order exactly r<p, so is nonzero in this group algebra. Thus at least one simple pole has nonzero residue. A linear additive twist cannot remove it, and ordinary finite-field Weil gives O_r(sqrt p) on the actual common-unit mask (at most 2^r poles/masked points). The finitely many primes p≤r can be treated trivially along with q_bad, multiplying its allowed powerful factors by a divisor of a fixed integer depending only on r; their reciprocal moment sums remain finite. Prime-power components are still treated trivially, with no unproved higher-power correlation.

The complete modular bound is consequently the previous q_a q_sf^-1/2 X^ε factor times sqrt(gcd(q_sf,B∏h_i)). Because q_sf is squarefree, distribute any divisor's primes among r shift factors to bound the averaged additional gcd factor by Σ_{g|q_sf} r^{ω(g)}/sqrt g ≪_{r,ε} X^ε, just as in the two-shift proof; each shift is nonzero and counts of multiples require no added 1. Thus at fixed labels the signed r-difference d bound is
    ≪ X^ε D [H_s^-1+sqrt(gcd(q_sf,B)/q_sf)]^(1/2^r).
The true central-label gcd mean (5)–(6) and powerful numerator average from §5 apply with no changes. Concavity over actual labels and numerator dyads now yields aggregate signed contraction
    X^ε [ H_s^(-1/2^r) + J^(-1/2^(r+1)) ].             (9)
This proves a fixed-order family of genuine modular-real coupled contractions. The two-shift form is quantitatively best near D≈Q; higher fixed r is useful when D is smaller. At balance H_s≈D K^(-5/r−ζ₀), so r=3 works for D≥K^(5/3+margin), r=4 for D≥K^(5/4+margin), and r=5 for any D≥K^(1+margin), provided the same raw central residual counts apply. In fact those counts hold for all D≥F at balance: (V+L)D/Q≤V+η₀ is subpower, |a|≈D/F≤T, and neither (5) nor the q_sf averaging needs D≥K^(7/2). The exact (1) reciprocal coefficient remains dominated by mn/a≈JQ² on all such ranges; for the exact Gaussian alternative its reciprocal correction is ≪Q K^ζ/η₀ with η₀≥D/Q, still power-smaller because J≈D/F and D≥F=K. At the natural center use the direct q continuous representation. All actual central amplitudes retain the same normalized d derivatives, and the stationary large-L errors remain separate.

For example on the previous full-width balance endpoint D≈K^(4/3), take r=4 and small fixed ζ₀: H_s≈K^(1/12−ζ₀), so (9) gives a genuine signed modular-real gain close to K^-1/192, much stronger than the purely reciprocal progression's tiny fixed contraction. Here L≈Q/D is large, so q/eta stationary errors are negligible. Combined with the prior signed ratio D^(3/2)/sqrt Q, this allows a small additional smooth full-width low-denominator extension (for instance D≤K^(4/3+1/500) with small margins). In the substantially higher denominator complement the same contraction mechanism gives a real gain but does not supply the much larger missing power. As before, disjoint low-denominator smooth arc components are valid; arbitrary overlap-normalized high-D partition weights have not been justified.

No full endpoint claim.

For a genuine jointly disjoint high-D subfamily if desired, choose a fixed cutoff supported |η|≤c with c<1/4 for all d≤Q, equal to one within c/2. The expanded widths c/(dQ)+c/(d'Q)<1/(dd') ensure disjoint reduced-rational supports even at D≈Q; these are valid exact selected arc pieces with a smooth complementary partition. They need not cover the full high-denominator Dirichlet-width set. This observation does not justify arbitrary overlap renormalization.

Independent Arithmetic FULL PASS on §5 stronger averaging/shift lemma: real normalized second derivative and additive dual sum O(1), all good-prime linear twists, nonzero residue and zero residue divisor cases, exact mean sqrt gcd and convergent powerful moment, balance high D scale. No stationary-error or overlap extrapolation.


**Independent mathematical cross-audit of §§5–6: PASS within the stated smooth arc-family scope.** Checked the larger-shift normalized real curvature and additive dual mass, exact mean gcd including zero residuals, powerful moment, higher-order pole grouping even with coincident shifts, squarefree divisor averages, central grid and final exponents. At balance the useful gain is at least K^−1/5 for D≥K^(7/2), and K^(−3/8+ε) near D≈Q. The small full-width extension D≤K^(4/3+1/500) follows under the existing stationary input. Stationary approximation errors remain separately controlled; no arbitrary overlap-normalized high-D partition or full global C3 bound. Root cross-check agrees. Internal AI cross-audit only, no human peer review.
