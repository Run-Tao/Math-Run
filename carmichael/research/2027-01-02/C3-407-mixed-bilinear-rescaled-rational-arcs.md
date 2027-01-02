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
