# C3-407 — Signed rational arcs in an exact rescaled bilinear chart of the mixed reciprocal main

Independently reviewed, January 2, 2027. This concerns the actual four-factor rational main from C3-380/C3-386, with the ordinary labels coprime and macroscopically separated in their signed reciprocal sum. It changes the physical integration variable before completing two entire signed product denominator sums. No q-tuple mask is imposed. The complement of the rescaled natural-width rational arcs remains open.

## 1. Exact transformation and actual smooth coefficients

Use T=A, Q=TK, Y=N, X0=T²Y. Product frequencies have raw labels b_i/q_i, nonzero signed integers |b_i|≈K,q_i≈Q, coefficients O(1/K) each. Ordinary frequencies are σ/(v−θ₁), τ/(w−θ₂), fixed signs, v,w≈T, |θ_i|≲V/Y. As in C3-386 these exact shifts can be absorbed into the amplitude relative to σ/v,τ/w. The actual raw pre-grouping product coefficients in C3-380 are smooth in both q_i/Q and b_i/K and x/X0: frozen Poisson evaluates the compact smooth stationary weight at the normalized smoothly varying stationary arguments, not at an integer floor; each fixed normalized derivative costs O_j(V^j/K). The same chain-rule bounds apply to the exact shifted ordinary phase as part of the amplitude. The far chart has V≈ρ^-1 X^ζ. This lemma neither drops the actual factorization weights nor requires their aggregated reduced-fraction version to be divisor-only.

Restrict v,w to gcd(v,w)=1, and u=σ w+τ v satisfying |u|≈T; E=vw. Then (u,E)=1 and the unshifted signed reciprocal sum is u/E. Put F=T K²/Y and R=E Q²/X0; thus R/|u|≈F. Work in the high range F≥1, V fixed small power and K,T,Q polynomial. Consider the normalized signed integral over x≈X0, with all raw product denominators q₁,q₂ summed over their full smooth domains. For each fixed term make the exact positive change x=(q₁q₂/Q²)X0 t. The Jacobian multiplier is q₁q₂/Q²≈1, and normalized t has fixed compact support bounded away from zero. The phase becomes exactly
    e( (t/R)[u q₁q₂+E b₁q₂+E b₂q₁] ).                (1)
The normalized amplitude (after pulling out K^-2) is smooth compact in q_i/Q with each fixed normalized derivative ≪_j V^j uniformly in remaining labels and t. All previous stationary replacement errors remain separate. The exact variable change is not a sharp mask on fixed physical x; for each original label tuple we partition the t integral, and the chosen arcs below are independent of q₁,q₂ when evaluating the signed q sum.

## 2. Exact double completion of the two product denominator sums

Put α=u t/R. For a coprime signed a,d with d>0, d≈D, suppose |α−a/d|≤C Q^-2. In the positive t support, |α|≈1/F, so when such an arc exists |a|≈D/F, D≳F, and |a|≥1. Assume the natural arcs are supported in this range and D≪Q/(V X^ζ) by a fixed power, with ζ>0 arbitrarily small. Set Δ=α−a/d. Absorb e(Δ(q₁q₂+(E/u)b₁q₂+(E/u)b₂q₁)) into the smooth weight, whose normalized derivatives stay O_j(V^j) since |E b_i/u|≈Q and ΔQ²=O(1).

The remaining phase is the rational bilinear factor e_d(a q₁q₂), times linear factors with frequencies a E b₂/(u d), a E b₁/(u d). Exact finite Fourier expansion of the bilinear factor has coefficient d^-1 e_d(−a_bar i j) at (i,j) modulo d. After two ordinary Poisson sums on q₁,q₂ the absolute value of the *signed* q sum is bounded by
    C_J Q²/d ∑_{m,n∈Z}
        (1+Q|a E b₂/(u d)−m/d|/V)^(-J)
        (1+Q|a E b₁/(u d)−n/d|/V)^(-J).
Indeed a direct Fourier decay estimate in the two normalized variables uses any fixed mixed derivatives; the raw smooth q support and no arithmetic q-mask are essential. Since Q/(Vd) grows by a power, this is ≪Q²/d and arbitrarily power-small times Q²/d unless
    ||a E b_i/u|| ≲ V X^ζ d/Q  (i=1,2).             (2)
One may discard all such Fourier tails even against the polynomial total label mass by choosing fixed derivative orders sufficiently large. We do not assert decay when arbitrary sharp gcd masks on q_i are retained.

## 3. Exact arithmetic average over the two short numerators, at fixed ordinary signed numerator

Write S=V X^ζ and H=S D/K. For fixed signed u with |u|≈T, fixed d,a, we have w=σ(u−τ v) and therefore E≡−στ v² mod |u|. Since v,w are coprime, (v,u)=1. Conditions (2) select centered integer residues r_i≡a E b_i mod |u| with |r_i|≲H. Impose the two strict inequalities
    SD ≪ T,    D K/F ≪ T,
both by fixed powers (constants could also be chosen sufficiently small). The first implies that the congruence b₂r₁−b₁r₂≡0 mod |u| is an exact equality, since the left side is O(K H)=O(SD). Let g=gcd(|b₁|,|b₂|)>0. By integer Bézout, there is a signed integer r with r_i=(b_i/g) r and
    a E g≡r mod |u|,       |r|≲H g/K.
It is nonzero, since r=0 and gcd(E,u)=1 would force |u| dividing ag; but 0<|ag|≲D K/F≪|u|.

Let h=gcd(|ag|,|u|). Every possible nonzero r is divisible by h, so their number is O(Hg/(Kh)), with no added 1. For each r, divide the congruence by h and invert ag/h mod |u|/h. It is a quadratic congruence on the unit v modulo |u|/h, using E≡±v². A nonempty solution set requires the right side unit. There are at most X^ε unit roots modulo this modulus (at most two per odd prime power and at most four at powers of 2). With v≈T≈|u|, these can lift to O(X^ε h) choices of v on the actual interval. The value of w is then fixed. Consequently for each b₁,b₂ the count of possible v,w is
    ≪ X^ε H g/K.
Summing b_i over their fixed signed bands gives
    ∑_{b₁,b₂≈K} g ≪ K² log(2K),
so the total selected (v,w,b₁,b₂) count at fixed u,d,a is ≪X^ε H K = X^ε S D. This count depends critically on BOTH signed q-Poisson grid conditions and the common exact square residue. It covers gcd(E,u)=1 without imposing any q gcd or numerator mask.

## 4. Integrated selected rational arc budget

For fixed v,w,u,d,a, the set |u t/R−a/d|≤C Q^-2 has t length O(F/Q²); its center may depend on v,w, which does not affect the preceding uniform bound. The exact q completion costs at most Q²/d on each arc, so the contribution per surviving label tuple and (d,a) costs O(F/(d K²)), with the original two coefficients K^-2 restored. Summing the genuine v,w,b_i labels by §3, signed u≈T (O(T) choices), and all d≈D,a≈D/F (O(D²/F) choices, including signs) yields the normalized selected contribution
    ≪ X^ε T S D²/K².
The estimate also bounds the integral over a union of such arcs, even if overlapping, by the sum of the absolute signed q-integral bounds over arcs. We may sum lower denominator dyads by logarithmic losses, when their side conditions hold. The ratio to the normalized diagonal target T² is
    ≪ X^ε V D²/(T K²),                                 (3)
absorbing the arbitrarily small ζ margin.

In the actual outer far-gap transfer use Bcal=max(1,ρ^(-19/6)P'/P). Then (3) is sufficient for the endpoint on these natural rescaled arcs if D²≲T K²/(Bcal V) with strict small margins for the side conditions. At exact balance T=K³, V,Bcal subpower, this reaches denominators D≤K^(5/2) up to arbitrary small power margins. At adjacent top scales T=Z^(3−δ), K=Z^(1+4δ/3), Y≈Z³K, V≈Z^δ, Bcal≤Z^(19δ/6), 0≤δ≤.1, the uniform sufficient scale is D≤Z^(5/2−5δ/4). The auxiliary requirements SD≪T and DK/F≪T have exponent threshold near 3−2δ, safely higher; D≪Q/S is also automatic. Arcs with D<cF are empty. No assumption of sufficiently many occupied arcs is used.

This is a signed two-q completion and arithmetic average of a genuine smooth main integral, not a count of near-frequency four-label tuples. It works with no mask on the product moduli, allowing generic coprime labels among all the canceled terms. It does NOT estimate a sharply isolated J=1 product-conductor component (a q-dependent Möbius mask would change the Fourier computation), and does not control the complement of these arcs or the case |u| much smaller than T. The arc parameter α=u t/R is specific to the new x rescaling; it must not be identified with previously deleted arcs in a different physical chart without an exact transfer. Scope checked by independent mathematical review and root audit.
Independent arithmetic review FULL PASS on the stated natural-width arcs, including signed raw-q Poisson, exact ordinary coprimality/square-residue relation, zero-residual exclusion, prime-power root lifts, gcd sum, outer adjacent exponents and support. Explicitly retain a≠0 from |a|≈D/F in the occupied small-width arcs and variable t-arc centers with length O(F/Q²). Smoothness at fixed raw numerator follows from the frozen explicit W1(−ℓ j*/(R_long q),j*/(A R_long),…) j*/(R_long q) expression in the prior C3-380 proof; this is not an arbitrary reduced-fraction coefficient.


Root review: PASS for the exact q-rescaled natural-width rational-arc component under the inherited C3-380/386 smooth stationary main-term hypotheses. Verified the rational bilinear Fourier coefficient, two ordinary Poisson grids, exact integer residue cross-equality, quadratic root multiplicities and denominator/arc budgets. The unmasked full product denominators are essential: no sharply isolated conductor-one assertion and no generic complement or endpoint estimate. Internal AI review only; no external novelty claim.


## 5. Signed broadened arcs via exact bilinear stationary Fourier integral

Keep all hypotheses of §1. Let the detuning obey |Δ|=|α−a/d|≈L/Q² with L≥1; use dyadic shells. Require |Δ|≪1/F, so occupied (a,d) still have a≠0 and |a|≈D/F, D≳F. Let S=(V+L)X^ζ. Assume SD≪Q by a fixed power, and DK/F≪T by a fixed power as before. In this and the next section the narrower SD≪T condition will be removed.

Perform the exact finite bilinear Fourier expansion as in §2, but retain the detuning in its continuous oscillatory integral rather than absorbing it into the derivative norm. Write q_i=Q s_i. For each pair of q-Poisson integers m,n the normalized integral takes the form
    I(B,C,λ)=∫∫ f(s₁,s₂) e(λ s₁s₂+B s₁+C s₂) ds₁ds₂,
    λ=Δ Q²≈±L,
with f smooth compact, size O(1), each fixed normalized derivative scale V. The linear coefficients B,C include the detuned linear terms O(L) and the exact grid differences Q(a E b_j/(u d)−m/d). Thus integration by parts in a variable having maximal |B|,|C| shows decay of arbitrary fixed power beyond a fixed large multiple of V+L. More precisely, on |B|≫V+L the s₁ phase derivative λ s₂+B has magnitude ≍|B| throughout the fixed compact s₂ support, is constant in s₁, and integration by parts yields O_j((V/|B|)^j). The analogous assertion holds for C. This maximum-norm decay suffices to sum the two-dimensional frequency grid. Since SD≪Q by a fixed power, its spacing Q/d substantially exceeds S, so there is at most one central point per coordinate and the discarded sum of far tails is arbitrarily power-small. The necessary widened grid conditions are
    ||a E b_i/u|| ≲ S d/Q.                              (4)
No count of all integer moduli in a broad physical resonance is substituted here.

There is a sharper bound for each central integral than the trivial 1. By ordinary Fourier inversion in the two variables and the elementary exact bilinear Gaussian integral, for real λ≠0,
    I(B,C,λ)=|λ|^-1 ∫∫ fhat(ξ,η) e(−(B+ξ)(C+η)/λ) dξ dη.
This identity follows, for instance, by Gaussian regularization and the distributional Fourier transform of e(λ s₁s₂); it also follows by integrating one variable first and applying Fourier inversion in the other. The compact smooth amplitude and rapidly decaying transform justify the formula. Expand the cross term e(−ξη/λ) once around 1. The main integral is exactly f(−C/λ,−B/λ) times the unit phase e(−BC/λ). By Cauchy and Plancherel on |(ξ,η)|≲V, and on dyadic derivative tails beyond V,
    ‖fhat‖₁≪V,   ∫∫|ξη| |fhat(ξ,η)| dξ dη≪V³.
For example the L² norm of f is O(1), 2D ball volume O(V²) gives L1 O(V), and weighting by degree 2 gives O(V³); on outer dyads use any fixed sufficiently high derivative and sum the geometric decay. Therefore uniformly in B,C,
    |I(B,C,λ)|≪ min(1,V/L,1/L+V³/L²).                  (5)
Both signs of the detuning are included. If L≥V³, this is O(1/L) even with the growing smooth derivative norms. The preceding integration-by-parts tails ensure that the full q-Poisson sum obeys Q²/d times (5) for the cases in (4), with negligible errors against polynomial label counts. This is genuine signed stationary cancellation from the retained full q sums.

## 6. Nonzero exact cross determinants in the widened square-residue average

Conditions (4) give integer r_i≡a E b_i mod |u| of magnitude O(H), H=SD/K, with |u|≈T. SD≪Q=TK ensures the small centered residues are unambiguous. Set g=gcd(|b₁|,|b₂|), g_u=gcd(g,|u|), h=gcd(|ag|,|u|). We retain the integer cross determinant
    m=(b₂r₁−b₁r₂)/u
rather than forcing it to vanish. In the zero branch the argument of §3 still gives O(X^ε H g/K) possible v,w for fixed b₁,b₂, because 0<|ag|≪T by the DK/F condition.

If m≠0 then |m|≲H K/T and g|m u, so m is a nonzero multiple of g/g_u. Its number of choices is O(H K g_u/(T g)), with no added 1. For each such m, integer solutions of b₂r₁−b₁r₂=m u, when nonempty, form a line with primitive step (b₁/g,b₂/g) in the (r₁,r₂) lattice. Choose signed integer Bézout coefficients c₁,c₂ with c₁ b₁+c₂ b₂=g. The parameter r′=c₁r₁+c₂r₂ increases by 1 on this line; the centered windows constrain it to an interval of length O(Hg/K), whose center may be arbitrary. Its congruence is exactly r′≡a E g mod |u|. Hence it is divisible by h and has at most O(1+Hg/(K h)) permitted values. For each such value the same unit quadratic congruence in v as §3 gives O(X^ε h) possible v in its T-interval. The total count over v,w for each nonzero m is O(X^ε(h+Hg/K)). Thus, over all m and for fixed b pair, the total count is at most
    X^ε [ H g/K + (H K g_u/(T g))(h+H g/K) ].

To sum the b pair, note h≤g_u gcd(a,u) prime by prime, g_u²/g≤g_u, and
    Σ_{b₁,b₂≈K} g_u ≪ X^ε K².
The last follows by writing gcd(b₁,b₂,u)=Σ_{ℓ|b₁,b₂,u} φ(ℓ) and counting signed multiples of ℓ in their bands. We also have Σ g≪K² log(2K) as before. Therefore the count for each fixed u,d,a, allowing nonzero m, is
    ≪ X^ε [ SD (1+K² gcd(a,u)/T) + S² D²/T ].         (6)
This retains the signed-grid correlation through an exact lattice determinant and is valid even when SD exceeds T by a power. Summing signed u≈T at fixed a, use Σ gcd(a,u)≪X^ε T (since |a|≈D/F≪T) and T≫K² on the named high adjacent scales. The total v,w,b_i count after summing u is
    ≪ X^ε T [ SD + S² D²/T ].
No particular congruence condition on q₁,q₂ has been imposed.

## 7. Broad-arc integrated bound

For each d≈D,a≈D/F, its t shell has length O(F L/Q²). Multiply by the signed q sum size Q²/d times (5) and restore K^-2. There are O(D²/F) pairs d,a. Summing the label count of §6, the ratio to normalized diagonal T² is
    ≪ X^ε min(L,V,1+V³/L)
        [ (V+L) D²/(T K²) + (V+L)² D³/(T² K²) ].      (7)
The extra second term is the price of all nonzero cross determinants, not an assumption that they cancel. The arbitrarily small ζ exponents in S are absorbed conservatively. The same argument bounds a union of the selected dyadic shells/rational arcs by their absolute signed q bounds, with at most logarithmic dyadic factors, because the arc selection depends only on (u,E,t), not the individual q or b labels. All directions of b signs and both signs of detuning are included.

For L≥V³ the displayed budget simplifies to
    ≪ X^ε [ L D²/(T K²) + L² D³/(T² K²) ].             (8)
The omitted natural L≲1 case was already proved separately; where SD≪T its stronger estimate is applicable. Multiply by the genuine outer Bcal. Thus for large-detuning shells a sufficient highest-product endpoint-compatible range is
    L ≲ min( T K²/(Bcal D²), T K/(sqrt(Bcal) D^(3/2)) ),
provided all explicit hypotheses persist. At exact balance this becomes
    L ≲ min(K⁵/D², K⁴/D^(3/2)).
For example D≈K (the first possible denominators α≈1/K), the shell width |α−a/d| can extend to L≈K^(5/2) times the natural Q^-2 width, up to subpower margins. The usual Dirichlet width there is 1/(dQ)≈K^-5, equivalently L≈K³, so the new covered shell is only a factor K^(1/2) short in detuning width. At D≈K² the permitted L≈K, and at D≈K^(5/2) the natural L≈1 endpoint is recovered. These are statements on the rescaled bilinear α arcs, not a claim of covering a positive proportion of the original unprocessed stationary fields or the full physical x interval.

The remaining generic detuning band is not controlled by this proof. In particular at the full Dirichlet width L≈Q/D, (8) would be of ratio D/K+D (up to constants); simply asserting the wider residue count has a zero main term would be invalid. Here genuine stationary cancellation has already been used; the leftover signed average would have to exploit the phase of the surviving bilinear Fourier coefficient and the m≠0 lattice classes, or another independent mechanism. No global bound follows.

Independent mathematical cross-check and root review of §§5–7: PASS.

Independent arithmetic review FULL PASS on broadened §§5–7: exact Gaussian Fourier symbol, V³ error norm, widened central-grid tails, nonzero determinant m line and its step-one parameter (including endpoint +1 for arbitrary interval), product gcd bounds, averaged gcd(a,u), and explicit side/outer scale checks. Overlap handling is by integrating absolute signed q sum before majorizing by the sum of arc bounds, not by summing overlapping signed terms without a partition.


## 8. A second signed stationary integration: full Dirichlet width for small rescaled denominators

This refinement uses the smooth λ-integral itself, rather than taking absolute values of the completed q sum pointwise in t. It therefore concerns smoothly selected arc pieces, not arbitrary sharp t masks. Keep the hypotheses of §§1,5 including |Δ|≪1/F and DK/F≪T and T≫K². Let the chosen smooth arc or shell cutoff have compact support |λ|=|Δ Q²|≈L, L≥1, with each fixed derivative in λ/L O(1), independent of q,b (it may depend on u,E,d,a). Assume L≫V⁶ by a fixed power, and L F/Q²≲1. The latter holds in particular through the full Dirichlet width L≤C Q/D.

First remove the previous auxiliary restriction SD≪Q on central q-Poisson grid multiplicity, as follows. After finite bilinear expansion and integer Poisson, every pair of dual grid integers m,n has exact integer residuals
    r₁=a E b₁−u n,     r₂=a E b₂−u m.
These need NOT be centered residues, and for large S d/Q they need NOT be unique per label. On the whole λ-shell all potentially central modes satisfy |r_i|≲SD/K with S=(V+L) X^ζ, just as from (4); modes outside this enlarged grid have arbitrary nonstationary decay. To see that the tail sum remains negligible without grid uniqueness, use the maximum-norm integration-by-parts bound of §5 with spacing Q/d at least an inverse polynomial. The total sum of tails beyond (V+L)X^ζ is bounded by the corresponding polynomial-sized grid density times X^(−ζ times an arbitrarily large fixed derivative order). All parameters and label mass are polynomial, so the tail can be discarded. The enlarged central grid is independent of λ within its shell. Each allowed residue uniquely determines its integer Poisson index; hence §6 counts central grid *multiplicity* itself. Its proof of the nonzero integer determinant line, the line's step-one parameter r′, congruence modulo |u|, and quadratic roots did not need |r_i|<|u|. Arbitrary larger integer residues in the stated window satisfy the same argument, including r_i=0 or congruent to each other modulo |u| where allowed. Thus (6) and its average over u are unchanged when counting the actual central modes, even if SD exceeds Q. The zero determinant branch's exclusion of r=0 still uses DK/F≪T and gcd(u,E)=1.

For the central q integral of §5, use the more precise action of its Gaussian:
    B=λ c₂+(Q/d) r₂/u,   C=λ c₁+(Q/d) r₁/u,
    c_i=E b_i/(u Q)≈±1.
Exactly
    −BC/λ=−c₁c₂λ−constant−γ/λ,
    γ=(Q/d)² r₁r₂/u².
Each finite q-Poisson coefficient e_d(−a_bar mn) is a unit phase independent of λ. For the leading Gaussian formula, the integral amplitude f evaluated at (−C/λ,−B/λ) has bounded size, and its first derivative in λ/L costs O(V) uniformly whenever it or its derivative is supported. Indeed if these stationary arguments enter the fixed comparable compact q-domain at any λ≈L, the ratios (Q/d) r_i/(u L) are O(1); then all fixed normalized derivatives of these arguments are bounded on the shell. Otherwise the leading amplitude vanishes throughout the shell. The change t=t(λ) has normalized derivative of order L F/Q²=O(1), and its old normalized t derivatives cost V by the verified raw smooth amplitude bounds. The smooth arc cutoff itself and the factor L/|λ| have derivative cost O(1).

Now write λ=L y on a fixed positive or negative compact y-shell away from 0. The phase, apart from its λ-independent constant, is
    ψ(y)=−c₁c₂ L y−γ/(L y).
If |γ| is sufficiently small or large compared to L² (with fixed constants), |ψ′|≫L on the shell and it is monotone, giving O(V/L) normalized integration by parts with the leading amplitude. Otherwise |γ|≈L² and |ψ″|≈L with constant sign. The sublevel |ψ′|≤√L has interval length O(L^-1/2). Its integral is bounded by size alone. On the complement, integration by parts gives O(L^-1/2+V log(2L)/L): use monotonicity to bound the boundary and inverse-derivative-variation terms by O(L^-1/2), while integrating the first amplitude derivative uses ∫_{|ψ′|≥√L}1/|ψ′|≪(log L)/L. This covers both signs of γ and y, and shows O(L^-1/2) under the stated V≪L^(1/6) power-margin hypothesis. No assumption on the presence of a stationary point is needed.

The Gaussian approximation error from §5 costs uniformly V³/λ² per q integral, compared to the extracted 1/|λ|. Integrating its absolute value over the λ-shell loses only the factor V³/L relative to the unrefined 1/L main integral. Since L≫V⁶, this is O(L^-1/2), the same as the new signed saving. Thus integrating the actual smooth λ-shell yields the prefactor of §7 multiplied by O(L^-1/2), rather than taking the absolute q bound pointwise in λ. For each central label tuple and d,a, perform this integration BEFORE taking its absolute value. Summing the §6 count of central grid multiplicities gives the normalized diagonal ratio
    ≪ X^ε [ √L D²/(T K²) + L^(3/2) D³/(T² K²) ].       (9)
The derivative V and the broader S were paid in the error and central grid window; when L≫V⁶ one has V+L≈L, and the arbitrary X^ζ losses are absorbed. This is a third signed average in addition to two-q Gaussian completion; in particular the large cross determinants m≠0 have not been assumed to cancel individually.

At full Dirichlet detuning L≈Q/D, the second term dominates and (9) is simply O(X^ε D^(3/2)/sqrt(Q)). Hence the actual high mixed endpoint budget holds on full-width smoothly selected rescaled rational arcs as soon as
    D ≲ Q^(1/3) Bcal^(-2/3).
At balance this is D≤K^(4/3) up to subpower margins, with complete width 1/(d Q), not merely a narrower fraction of that width. At adjacent top S=Z scale, D≤Z^(4/3−2δ) uniformly. The first occupied denominators have F≈Z^(1+δ/3), so these bounds give a nonempty power range for 0≤δ≤.1. The side DK/F≪T and L F/Q²≲1 hold uniformly. The smaller detuning shells L≤V⁶ X^ζ up to the same endpoint D cutoff are covered by the earlier pointwise-in-λ estimate (7) and natural estimate (3); for example (7) is conservatively bounded by V⁷ D²/(T K²)+V¹³ D³/(T² K²) before Bcal, subpower harmless at balance and power-small on the stated adjacent scales (including δ=.1). The intermediate margin can be included in arbitrary X^ε loss.

All arc selections here can be realized jointly as a sum of smooth cutoff components: reduced rationals a/d with d≤D_max have spacing at least 1/(dd′); expanded widths C/(dQ)+C/(d′Q) are smaller than this spacing by a fixed power since D_max≪Q. Thus their modestly enlarged supports are disjoint for large scales. Take a fixed smooth bump equal to one on |α−a/d|≤1/(dQ), supported in twice that width, and decompose its detuning dyadically by uniformly smooth λ/L shell cutoffs plus the natural center. The signed estimates apply to the sum of these smooth pieces without overlap or unsupported cancellation claims. There is an exact complementary smooth partition by subtraction from 1. This controls genuine full-width low-denominator rescaled arcs of the unmasked actual mixed q sum; it does NOT bound an arbitrarily sharply restricted arc union, or the complement (higher Dirichlet denominators). Nor does it estimate the same physical x arc mask as other previously reviewed carrier methods.

Independent mathematical cross-check and root review of the signed λ-integration and central grid multiplicity extension: PASS.

Independent Arithmetic and Review14 both FULL PASS on §8: exact multiplicity counting of actual integer noncentered residuals, signed λ integration including its sublevel and derivative variation, Gaussian V³/L error, smooth disjoint partition of full-width arcs, smaller-detuning handling, and adjacent D exponent. Scope remains actual selected smooth low-denominator rescaled arcs only. No sharp physical x mask or generic high-denominator result.


Root cross-check checked the exact two-dimensional Fourier action, non-centered grid multiplicities, determinant line step, BV/stationary detuning integration and both signs; the stated smooth selected full-width arcs are not a sharp physical mask or the higher denominator complement.
