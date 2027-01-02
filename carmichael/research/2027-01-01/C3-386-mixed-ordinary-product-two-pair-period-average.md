# Signed two-pair period average for the actual mixed ordinary/product comb

January 1, 2027. This transfers the disjoint-medium-pair period mechanism to the actual smooth mixed stationary chart with two product-root factors and two ordinary-root factors. It allows the exact ordinary real frequency shifts and the growing smooth seminorms. The new sector concerns the gcd of the two product moduli and the gcd of the two ordinary labels, not the reduced denominator of a mixed re-pairing. It may contain tuples outside the earlier low-denominator and low-raw-numerator masks.

## 1. Actual comb and hypotheses

Use the independently reviewed smooth mixed root transfer with parameters
    T=A, Y=N=RK, Q=TK, X_0=T²Y,
where R is the actual long product factor. The two product-root factors have the leading common amplitude sqrt(Y/T) times their frozen product combs, and the two ordinary-root factors have the same leading amplitude times ordinary reciprocal combs. Overall fourth power amplitude is Y²/T². All stationary replacement errors are treated in the existing growing-seminorm transfer and are separate from the following main-term sector.

The separated product weights have fixed-order normalized derivatives of size O_j(W^j), W≥1. In the refined smooth self-dual chart W=ρ^-1 X^ζ, with arbitrarily small ζ>0. The actual frozen product comb has the physical representation
    D_i(x)=sum_{q≈Q} sum_{l∈Z} P_{i,q,x}((ql−x)/T),
where P is the Fourier transform of the compact normalized product weight, with its argument scaled by a uniformly comparable factor. Equivalently it is the actual rational comb with numerator range b≈K and moduli q≈Q. For every fixed a,b,J,
    |(X_0 ∂_x)^a ∂_z^b P_{i,q,x}(z)|
           ≪_{a,b,J} W^a (1+|z|/W)^(-J)                  (1)
up to constants depending on fixed smooth supports. Here ∂_x is at fixed displayed z. To verify (1), in the already audited freeze formula the argument is (R/j_*)(ql−x) with j_*=x/q and R/j_*≈1/T. Fourier integration by parts in the normalized compact original coordinate supplies the decay on scale W, and derivatives in the remaining normalized variables cost W per derivative. Differentiating the comparable smooth factor T R/j_* in the argument inserts powers of z together with Fourier-argument derivatives; each power of z costs at most W against a slightly reduced decay exponent. The total x normalized derivative cost is still W^a. The product-kernel size is O(1), and the physical effective width is TW, not T. This explicitly pays the modulation-induced displacement.

The ordinary factors have the exact stationary form
    E_i(x)=sum_{v≈T} a_{i,v}(x) e(σ_i x/(v−θ_i)),
    |θ_i|≪W/Y,    σ_i=±1,
with bounded amplitudes and smooth normalized x derivatives of size at most O_j(W^j). The actual shift is θ_i=m_i/N from the preceding ordinary B-process. In the truly far separated chart |m_i|≲W, as in the reviewed mixed comb seminorm transfer. For this note we assume exactly this shift bound; a small-gap version with larger |m_i| would need to enlarge W accordingly, and is not silently inferred.

The smooth weight in x has fixed compact normalized support x≈X_0, with derivative costs at most W. Assume Y≫W K² by a fixed power and K≫W, as on the high adjacent far range.

Select the true four labels corresponding to the two product frequencies and the two ordinary frequencies, with
    (q_1,q_2)≍D,     (v_3,v_4)≍E,
    1≤D≲T, 1≤E≤cT,   E≳D/K²,                            (2)
where c is sufficiently small relative to the comparable positive supports. Other masks may depend on all four integer moduli/ordinary labels, but not on x or on arbitrary product numerator frequencies b_1,b_2. We expand both products physically, so such numerator masks are excluded. The two ordinary signs are arbitrary. The modulus masks in (2) are genuine masks on the stationary main expansion.

## 2. Signed progression with widened actual width

As before first fix x=x_0+theta, theta∈[0,1), and sum over integer x_0, integrating theta after. From (1), the two effective product shifts satisfy |r_i|≲TW X^zeta with negligible tails; the fixed normalized kernels have bounded amplitude. For fixed q_1,q_2 the compatible shifts obey r_1≡r_2 mod gcd(q_1,q_2), so their count is
    ≪_eps X^eps TW(1+TW/D).                               (3)
Each compatible pair fixes the true CRT progression x_0=x_*+L_0 u, where
    L_0=[q_1,q_2]≈L_*=Q²/D,    H=X_0/L_*≈YD/K².
For each L_0 there are divisor-many first-pair modulus choices. With fixed shifts the x dependence of the first-pair pulse amplitudes and the remaining smooth factors has O_j(W^j) derivative norm on the u/H scale: the displacement variable r_i−theta is constant throughout this progression. 

For each fixed ordinary pair, set
    β_sh=σ_3/(v_3−θ_3)+σ_4/(v_4−θ_4),
    β=σ_3/v_3+σ_4/v_4.
Ordinary smooth Poisson in integer u gives the following upper bound for the SIGNED progression:
    ≪_J H (1+(H/W)||L_0 β_sh||)^(-J).
Here H/W≫1, ensuring that the nonnearest integer dual terms sum into the same majorant. Since |β_sh−β|≲W/X_0 and L_0≈X_0/H, the triangle inequality for circular distance gives the uniform bound
    ≪_J H (1+(H/W)||L_0 β||)^(-J).                        (4)
This uses the unshifted rational only in a widened positive kernel; the ordinary shifted phase is retained in the signed Poisson step. The coefficient derivative cost is paid in W, not omitted.

The majorant (4) is nonnegative. We may now drop the actual L_0 restrictions and sum over all positive integers L≈L_*, and drop any additional ordinary-pair masks except (2) and the fixed support. Pay once the divisor multiplicity of first-pair periods and shift factor (3). Thus it remains to bound
    sum_{v_3,v_4≈T:(v_3,v_4)≈E}
         sum_{L≈L_*} H(1+(H/W)||L β||)^(-J).               (5)

## 3. Ordinary rational period averaging

The rational β cannot vanish: if its signs are opposite and zero, v_3=v_4, whose gcd is ≍T, excluded by E≤cT with c sufficiently small. Write β=P/e reduced, P≠0. Its denominator obeys
    e≳T,       e≤[v_3,v_4]≲T²/E≲Q²/D=L_*,
using the last condition in (2). Consequently every residue of LP mod e occurs O(L_*/e) times in L≈L_*. The complete residue kernel bound, now with width W/H and prefactor H, is
    sum_{a mod e} H(1+(H/W)||a/e||)^(-J)≪H+We.
It follows that
    sum_{L≈L_*} H(1+(H/W)||Lβ||)^(-J)
       ≪ L_* (W+H/e).                                     (6)

The raw ordinary pair mass with gcd dyad E is O(T²/E) simply by counting common divisors h≈E and v_i/h. The W term in (6) thus costs O(L_* W T²/E). For e≥H the extra H/e term is absorbed into this same bound (W≥1). For e<H, use the exact center factorization with fixed signed numerators σ_i=±1:
    (P v_3−e σ_3)(P v_4−e σ_4)=e²σ_3σ_4.
The right side is nonzero, so each fixed nonzero β has at most X^eps ordinary label pairs, even with all gcd masks removed. For each denominator e≥cT there are O(e/T) nonzero numerators P in our frequency range. Therefore
    sum_{e<H} sum_{β:den=e} (H/e) * (exact pair mass)
       ≪_eps X^eps H²/T.
Combining with (3), (5), (6), the selected signed contribution to the actual mixed comb integral on x≈X_0 is
    ≪_eps X^eps TW(1+TW/D) L_*
                           [ W T²/E + H²/T ].             (7)
Since D≲T and W≥1, the ratio of (7) to X_0T² is
    ≪_eps X^eps [ W³ T²K²/(Y D² E) + W² Y/(T K²) ].        (8)
This is a direct signed period estimate of a selected main-phase sector, not a restriction of an uncontrolled Hölder estimate.

## 4. Actual outer budget and new coverage

In the genuinely far smooth self-dual separated chart from the reviewed seminorm transfer, the common outer multiplier relative to a normalized diagonal mixed fourth is
    Bcal = max(1, D_0^(5/2) ρ^(-2/3) P'/P),  D_0=ρ^-1.
Thus the actual selected mixed stationary contribution meets the endpoint when the right side of (8), without X^eps, is ≲1/Bcal. Equivalently the sufficient conditions are
    D² E ≳ Bcal W³ T² K²/Y,
    Bcal W² Y ≲ T K²,
in addition to (2) and the high-dyad hypotheses. The already separately reviewed stationary replacement errors and normalized change of x to the τ integral remain valid; they are not masked or assumed to acquire a new saving.

At the highest balance dyad T=A≈R≈K³, Y=R K≈K⁴, W and Bcal subpower, these conditions reduce, up to subpower margins, to D² E≳K⁴ and E≳D/K². Equal shares D≈E≳K^(4/3)=T^(4/9) suffice; this is smaller than the pure-product two-disjoint-share threshold T^(2/3).

For the adjacent top outer dyad, use original scale Z with
    T=A=Z^(3−δ), R≈B=Z³, K=Z^(1+4δ/3),
    ρ=Z^(-δ), Y=R K, W≲Z^(δ+ζ), Bcal≲ρ^(-19/6),
and 0≤δ≤0.1. The equal-share threshold in (8) is
    D≈E ≳ Z^(4/3+11δ/6+O(ζ)),
still much below T. The second normalized outer-budget term satisfies
    Bcal W² Y/(T K²) ≲ Z^(-1+29δ/6+O(ζ)),
which is power-small uniformly in this range. The same explicit formula (8) can be used on lower product dyads with the actual Bcal, Y; no outer bound is silently extended to larger real shifts.

The earlier mixed denominator/raw numerator masks use a pair comprising one product reciprocal and one ordinary reciprocal. The present mask is different: two product moduli share D and the two ordinary integer labels share E, while cross-pair gcds can all be small. In such a class the mixed re-pair reduced denominators can be of order T Q, and the mixed raw numerators need not be small, so the earlier masks do not force coverage. This genuinely adds a previously unchecked structured main-term sector at the top balance and adjacent scales. It still leaves generic moduli with little common divisibility in either pair; no full mixed fourth or global C3 exponent follows.

Independent mathematical cross-check passed the stated hypotheses and scale.


## 5. Stronger arithmetic denominator mean and reversed pairing

The reciprocal-denominator average from §5 of the reviewed two-disjoint-medium-pair note applies to the ordinary remaining pair in §§2–3: take v_i=h n_i, h≈E, primitive n_i and signed numerators σ_i=±1. With s=σ_3 n_4+σ_4 n_3 nonzero, the fraction denominator e obeys
    1/e≤gcd(s,h)/(h n_3 n_4).
Summing h≈E first by divisor expansion, then n_3,n_4≈T/E with their reciprocal weights, gives
    sum_{remaining ordinary pair} 1/e ≪_eps X^eps.
Thus in (6) the whole H/e contribution after summation is O_eps(X^eps H), without a small-denominator loss. Formula (7) improves to
    ≪_eps X^eps TW(1+TW/D) L_* [ W T²/E + H ],              (9)
and its normalized ratio to X_0T² improves to
    ≪_eps X^eps [ W³ T²K²/(Y D²E) + W²/D ].                (10)
The actual outer budget Bcal from §4 multiplies (10). In particular the sufficient conditions now are D²E≳Bcal W³T²K²/Y and D≳Bcal W². At the equal-share adjacent top threshold Z^(4/3+11δ/6+Oζ) the latter is automatically met, since Bcal W²≲Z^(31δ/6+Oζ) and δ≤0.1. The old second ratio in §4 is no longer needed.

There is also a genuine reversed-pair application: expand the two ORDINARY factors physically first, and retain the two product rational combs on the progression. Keep the exact ordinary shifts as smooth amplitudes:
    a_{i,v}(x) e(σ_i x/(v−θ_i))
      = a^*_{i,v}(x) e(σ_i x/v),
    a^*=a e(σ_i x(1/(v−θ_i)−1/v)).
Because |θ_i|≲W/Y, the extra phase has normalized derivative O(W), and fixed-order derivatives of a^* have O_j(W^j) bounds. This is an EXACT identity, not an error expansion. For each fixed integer v≈T, choose one fixed compactly supported smooth frequency bump f supported in a sufficiently small interval around σ_i=±1, equal to one at σ_i and zero at every other integer. Define the Schwartz kernel p(z)=∫f(t)e(-tz)dt, so its standard Fourier transform is f(-ν). Ordinary Poisson gives the exact identity
    sum_{l∈Z} p((vl−x)/v) = e(σ_i x/v),
since Poisson gives sum_{ν∈Z} f(−ν)e(−νx/v)=sum_{b∈Z} f(b)e(bx/v), with only b=σ_i present. Thus the first ordinary factor can be represented by genuine integer-period physical pulses of width v≈T, with amplitude a^*_{i,v}(x), which varies smoothly at normalized scale W. Unlike the product kernel, this artificial but exact single-frequency kernel has fixed derivative norms and effective displacement width T, not TW. No ordinary real shift is lost.

Now put D=(v_1,v_2) dyadic for the two ordinary labels, E=(q_3,q_4) dyadic for the two remaining product moduli. Assume
    1≤D≲T,    1≤E≤cT,    E≳D K².                          (11)
Both product and ordinary pairs remain the genuine stationary comb labels; masks on the remaining product numerators are permitted only after the signed progression estimate, exactly as before. The first compatible physical shifts now cost X^eps T(1+T/D). Their integer period has scale L_*=T²/D, and H=X_0/L_*≈YD. A fixed L permits divisor-many ordinary pairs. For fixed remaining product labels the actual rational β=b_3/q_3±b_4/q_4 is nonzero by E<cT. There is no shift on β; its smoothly varying coefficient and the retained first ordinary amplitudes have normalized derivative scale W. Signed progression Poisson thus gives H K^-2 (1+(H/W)||L_0β||)^(-J). Enlarge positive L as in §2. The reduced pair denom obeys e≤Q²/E≲T²/D=L_* by (11), so (6) applies. The raw remaining product mass is Q²/E, and the fully proved reciprocal-denominator estimate (10) of the disjoint-pair note gives weighted sum 1/e≪X^eps.

It follows that the reversed-pair selected main-term integral is bounded by
    ≪_eps X^eps T(1+T/D) L_* [ W Q²/E + H ],              (12)
with the same meaning of X_0 and same smooth outer normalization. Its ratio to X_0T² is
    ≪_eps X^eps [ W T²K²/(Y D²E) + 1/D ].                 (13)
The actual outer coefficient multiplier is Bcal, so it suffices that D²E≳Bcal W T²K²/Y and D≳Bcal. At balance T≈K³,Y≈K⁴, with subpower W,Bcal, this permits D²E≳K⁴ and E≳D K² while both shares can be weak. For example E of size a fixed small constant times K³ and D of size K^(1/2) up to constants meet the exponent thresholds and (11). At the adjacent top scales, one must retain Bcal and W exactly as in (13); no all-gap shift extrapolation is made.

Together (10) and (13) allow choosing the first physical pair whose nominal lcm scale is larger. They still require a genuine sufficiently large product of two internal gcds; if both are small their bounds do not address the generic high mixed fourth. The centered original product-y and mixed far x covariance blockers remain open there.

Independent mathematical cross-check passed both actual reciprocal-denominator and reversed-pair upgrades.


## 6. Weighted compatible derivative mass saves a full W in the forward estimate

The forward argument expanded the two product kernels and paid their maximal support count TW(1+TW/D). We may instead use their actual squared masses, retaining the same signed Poisson kernel width W/H. This avoids bounding every pulse amplitude by one uniformly over the growing width.

At each fixed x and q, and for each fixed j, the function of z
    p_j(z)= W^(-j)(X_0∂_x)^j P_{q,x}(z)
(with derivative at fixed z) is the Fourier transform of a compactly supported function of uniformly bounded L² norm, with Fourier support in a fixed bounded interval. This follows directly from the frozen kernel formula and the known normalized derivative bounds of the original compact weight. A derivative of a comparable x-dependent scale c(x) in the Fourier argument inserts powers of z times Fourier derivatives; integration by parts in the compact original coordinate turns a factor z∂_z into a linear combination of derivatives of that compact weight multiplied by bounded powers of its coordinate. Arbitrarily fixed repeated x derivatives preserve support and have L² norm O_j(W^j) before normalization. The comparable scaling c(x) also preserves all these uniform conclusions.

Consequently discrete sampling Parseval gives, for every fixed x,q and fractional offset theta,
    sum_{r∈Z} |p_j((r−theta)/T)|² ≪_j T.                  (14)
For completeness, apply Poisson to the Schwartz function |p_j(z)|² sampled at spacing 1/T. Its Fourier support is in a fixed bounded interval (difference of the support of the compact original weight), and T grows by a power, so all nonzero dual terms vanish. The zero term is T times its integral, bounded by Plancherel. The fractional offset has no effect. This proves (14) without a supremum-in-x bound on a variable displacement envelope.

For each compatible first-pair shift vector (r_1,r_2), write the complete scalar amplitude after fixing all four moduli as a_r(x), including the two product kernel factors and every other smooth bounded multiplier. Normalize its Fourier derivative norm for Poisson by
    M_r = sum_{j≤J} W^(-j) integral |(X_0∂_x)^j a_r(x)| dx/X_0.
All ordinary amplitude and smooth outer derivatives have the same allowed normalized W bounds. On the actual progression x=x_*+L_0u, smooth Poisson therefore gives a bound
    ≪_J H M_r (1+(H/W)||L_0 β||)^(-J),                    (15)
where the exact shifted frequency has again been converted to the unshifted rational only in the widened positive majorant. Indeed changing variables to normalized x converts each derivative integral into the corresponding derivative norm in the u/H variable; Fourier integration by parts proves (15) termwise, and H/W≫1 absorbs nonnearest dual terms. This use of an integrated derivative norm is essential.

Now sum M_r over compatible principal shifts. By Leibniz, at each fixed x each integrand is bounded by a fixed finite sum of products of the sequences in (14) for the two pulses, times uniformly bounded normalized derivatives of other factors. All these shifts have effective width O(TW X^zeta), with rapid tails negligible. For the coset compatibility r_1≡r_2 mod d, every shift on one side has O(1+TW X^zeta/D) partners from the other side. Cauchy on the bipartite compatibility index set gives
    sum_{r_1,r_2 compatible} A_1(r_1) A_2(r_2)
          ≪ (1+TW X^zeta/D) ||A_1||_2 ||A_2||_2
          ≪_eps X^eps T(1+TW/D),
where A_i are any of the absolute normalized derivative sequences from (14). Integrate the normalized x variable on its fixed compact range and sum the finite Leibniz terms. It follows that
    sum_{compatible shifts} M_r ≪_eps X^eps T(1+TW/D).      (16)
All steps occur after each actual signed Poisson sum in (15); no modulus or shift cancellation is assumed. In particular additional allowed label masks can still be discarded in the subsequent positive majorant, and arbitrary first-product numerator masks remain excluded.

Replace (3) by (16), keeping the reciprocal-denominator mean and the period calculation unchanged. The resulting forward integral bound is
    ≪_eps X^eps T(1+TW/D) L_* [ W T²/E + H ],              (17)
so for D≲T its normalized ratio is
    ≪_eps X^eps [ W² T²K²/(Y D²E) + W/D ].                 (18)
The genuine outer multiplier Bcal remains as before. On the adjacent top dyad, equal shares D≈E at least Z^(4/3+3δ/2+Oζ) now suffice, and the second condition D≳Bcal W is automatically satisfied there for δ≤0.1. The earlier W³ and W²/D forward terms are superseded by (18). The reversed application already had fixed-width first ordinary pulses and needs no analogous W-width improvement.

Independent mathematical cross-check passed the sampled Parseval and integrated derivative-mass estimates. Internal AI review only. It does not change the generic small-internal-gcd obstruction.



## 7. Separate actual pulse/shift scales: conditional theorem and moderate-gap application

The forward/reverse proofs do not require the physical product modulation scale to equal the ordinary real shift scale. Let W_p≥1 be an ACTUAL bound on the product pulse derivatives and width TW_p, as in (1),(14), and let V≥W_p bound the normalized derivatives of all other smooth multipliers and the ordinary shifts by |θ_i|≲V/Y. Assume H/V≫1 by a fixed power in the chosen orientation and that the stationary comb representation with these seminorms, including its total replacement error, has separately been justified. These are hypotheses on the actual separated factors; no automatic global bound W_p=D_0 is assumed.

In the weighted derivative-mass proof of §6, use V^(-j) in the integrated scalar derivative norm M_r and discrete sampled derivatives. Since V≥W_p, (14) still holds; the physical product shift degree is O(1+TW_p/D), not O(1+TV/D). Other amplitudes have the assumed V derivative bounds. Thus (15) has width V/H, and β_sh−β=O(V/X_0), paid in that widened positive kernel after the SIGNED Poisson step. The positive rational period averaging is (6) with V replacing W. The arithmetic reciprocal-denominator mean is unchanged. In the forward orientation (first product gcd D, remaining ordinary gcd E, same E≳D/K² and E<cT), the normalized ratio is consequently
    ≪_eps X^eps [ W_p V T²K²/(Y D²E) + W_p/D ].           (19)
Here D≲T and H≈YD/K² must satisfy H/V≫1. In the reversed orientation, the ordinary real shift is exactly absorbed in its smooth amplitude with derivative scale V, and its one-harmonic physical width remains T. The remaining product coefficients also meet the V derivative bounds. The same argument yields
    ≪_eps X^eps [ V T²K²/(Y D²E) + 1/D ],                 (20)
with first ordinary gcd D, remaining product gcd E≳D K² and E<cT, H≈YD, again H/V≫1. No arbitrary first-product numerator mask is allowed. This separate-scale statement is conditional only on the actual stationary representation/seminorm hypotheses just spelled out.

IMPORTANT correction for the actual global smooth gap separation: its Fourier modulation scale |m|≲D_0 X^ζ/e_0 can occur on BOTH product labels and ordinary labels. A product modulation e(m r k/N) cannot generically be transported to a harmless ordinary shift of the physical comb. In the exact first Poisson in k, it replaces j by j−m r/N, with stationary action x r/(j−m r/N). Its expansion begins
    x r/j + x m r²/(N j²) + higher terms.
Since x≈A²N, r≈R, j≈AR, the second term is a genuine quadratic r modulation of size |m|, not a constant phase and not necessarily of size D_0. Thus W_p=D_0 independently of e_0 has NOT been justified. The earlier proposed worst-all-gap application with that width is withdrawn; (19)–(20) themselves remain valid conditional statements.

A corrected ACTUAL moderate-gap application does follow. Assume
    W_p=V=W≈max(1,D_0 X^ζ/e_0) ≤ K^(1/3)
(with an arbitrarily small power margin where needed). Then all product and ordinary smooth modulation derivatives are bounded by W. The independently reviewed growing-seminorm comb transfer applies with this actual W: its product replacement errors are
    E_1 ≪ W^(5/2) sqrt(R/(AK)),   E_2 ≪ W²/R sqrt(N/A),
and the ordinary replacement error is O((AN)^(-1/2)). The product stationary Fourier L1 and freezing proofs there require W≪K,R and a power-large AN/W; these all hold here. The separated product physical pulse representation and (1),(14) are therefore valid with actual width TW. The ordinary shift is |m|/N≲W/Y and its exact phase is retained. We explicitly verify also that the prior TOTAL replacement error remains below the outer target with this larger derivative bound.

At the highest adjacent dyad T=A=Z^(3−δ), R≈B=Z³, K=Z^(1+4δ/3), Y=N=RK, ρ=Z^(−δ), 0≤δ≤0.1, the true normalized outer multiplier is
    Bcal=max(1,D_0^(5/2)ρ^(-2/3)P'/P)≲ρ^(-19/6).
The fourth-integral replacement bound from the reviewed seminorm transfer, using the conservative actual root fourth norm N^(1/2)(1+N/A)^(1/4), incurs relative error
    X^eps Bcal (E_1+E_2+(AN)^(-1/2))/sqrt(N) · (1+N/A)^(3/4)
plus smaller multi-error terms by the same L4 triangle bound. At the maximum W=K^(1/3), E_1 has Z exponent 1/3+17δ/18; the displayed E_1 relative-error exponent is
    -11/12 + (187/36)δ < 0
uniformly for δ≤0.1. E_2 has exponent -11/6+(37/18)δ and is power-smaller; the ordinary error is smaller again. Thus the previously separate full stationary replacement stays negligible, not merely the selected fraction of it.

For this actual moderate-gap range, the forward normalized selected main-term condition is
    Bcal [ W² T²K²/(Y D²E) + W/D ] ≲1,
with the same genuine mask conditions and H/W≫1. At the maximal W=K^(1/3) on the top adjacent dyad, equal shares
    D≈E ≳ Z^(14/9+61δ/54+O(ζ))
suffice. Indeed T²K²/Y has exponent 4−2δ/3, W² exponent 2/3+8δ/9, and Bcal exponent at most 19δ/6; their sum divided by three gives the stated threshold. The second relative ratio Bcal W/D is at most Z^(−11/9+67δ/27+O(ζ)), power-small, while H/W≥Z^(29/9−35δ/54−O(ζ)) is power-large. The equal-share threshold is strictly below T uniformly for δ≤0.1, so E<cT is possible. In terms of the gap separation parameter, this actual extension requires e_0≳D_0 X^ζ/K^(1/3); it does NOT cover arbitrarily small e_0 or the worst global modulation. The genuinely far case W≈D_0 already proved in §§1–6 is unchanged. The reversed-pair theorem (20) may also be used in this moderate-gap range when its explicit E≳D K² and budget conditions hold.

Independent mathematical cross-check passed the corrected moderate-gap derivative bounds, total stationary replacement and all stated exponent comparisons. The hypothesized all-gap transport is expressly excluded. The separate-scale theorem is mathematically valid under actual derivative/representation hypotheses, but there is no unconditional worst-all-gap realization with W_p=D_0. No generic small-share or full fourth moment follows.