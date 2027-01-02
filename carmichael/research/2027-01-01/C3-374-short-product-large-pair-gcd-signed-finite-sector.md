# Signed finite-progression estimate for a large pair gcd

January 1, 2027. A new actual finite-interval sector of the high mixed short-product fourth expansion. It controls every selected modulus tuple containing a fixed large pair gcd, even if the remaining two moduli are coupled by arbitrary modulus-only conditions. It uses signed summation on the true CRT progression followed by a divisor-averaged ordinary rational mean square. It is not a complete-period approximation and not a generic fourth bound.

## 1. Statement and scale

Use the actual centered pulse combs on the high dyad, Q=TK, X_0=T²Y, Y≫K² by a fixed power, and fixed positive normalized supports. Let q_i~Q be the four integer moduli in the mixed or self fourth expansion, with either sign of each factor. Select a fixed ordered pair, say q_1,q_2, with
    gcd(q_1,q_2) >= d_0 >= 1.
The remaining selection may impose ANY additional mask depending on the true modulus tuple, or on the two remaining numerator labels b_3,b_4 after the first pair is expanded in physical Schwartz pulses. It must not depend on the summed progression variable x. Arbitrary masks on the first pair's numerator frequencies b_1,b_2 are NOT included, because those could destroy the actual physical pulse localization; the intended large-pair gcd and weak-singleton applications use modulus-only masks. Then the selected signed contribution is bounded by
    O_eps( X^eps T(1+T/d_0) [ X_0 T+Q⁴/d_0 ] ).             (1)
In particular, if d_0≳T and Y≳K⁴, this meets the mixed fourth target X_0 T². At the top balance dyad Y~K⁴ the sector of all tuples having ANY pair gcd≫T is covered by selecting the first such pair in a fixed ordering. The other-pair exclusions in this disjoint partition are legitimate because the proof of (1) permits an arbitrary fixed modulus mask. No claim is made for generic tuples with all pair gcds small.

This applies to the separated actual smooth kernels after the previously justified factor expansion. Any fixed smooth mode norm losses are retained. We give the proof in the notation of x-integer sampling x=x_0+theta, 0≤theta<1, and then integrate theta. Uniformity in theta is immediate from the same translated kernels.

## 2. First pair and true progression

Hold q_1,q_2 and their effective physical shifts r_1,r_2 (|r_i|≲T X^zeta, small fixed zeta) fixed. The principal shifts have bounded kernel amplitudes, and all omitted tails are arbitrarily power-small. If the shifts are incompatible they contribute zero. Otherwise they determine one class of sample integers
    x_0=x_*+L_0 u,   L_0=lcm(q_1,q_2)≤C Q²/d_0.
Put H=X_0/L_0. Since Y≫K² and d_0≥1, H≫1 uniformly. The number of compatible ordered shifts for each such pair is
    O_eps(X^eps T(1+T/d_0)),
because after the first shift the second lies in a single residue class modulo gcd(q_1,q_2). The dyad restriction in x becomes a fixed smooth compact weight in the normalized variable u/H (with an arbitrary translation). Any original smooth x-dependence and complementary factor weight has the same fixed-order normalized derivative bounds; alternatively separate the x modes before the argument.

## 3. Signed progression average of the two remaining pulse factors

Use the exact centered rational comb for each of the other two factors, with numerators b_i~K (signed bands allowed), moduli q_i~Q and coefficient O(1/K) times bounded smooth norms. Their product on the true progression contains phases
    e((x_*+L_0 u) beta),  beta=b_3/q_3 ± b_4/q_4,
where the sign depends on the conjugations. Ordinary smooth Poisson in the integer u variable yields, for each fixed actual pair of labels, the bound
    O_J( H K^(-2) (1+H ||L_0 beta||)^(-J) ).                (2)
For clarity this is a bound on the SIGNED sum in u; only now will we take absolute values and drop any remaining modulus/numerator mask. The smooth coefficient derivatives on the u/H scale are uniformly O_j(K^-2), so the same Poisson bound holds with those coefficients retained. H≫1 ensures the other integer dual terms are summed uniformly.

Majorize the normalized near-distance factors in (2) by positive Fejér kernels on dyadic scales:
    H(1+H||theta||)^(-J) <= C_J sum_{h≥0} 2^(-(J-1)h)
                              sum_{|t|<M_h}(1-|t|/M_h)e(t theta),
where M_h is a sufficiently small fixed multiple of max(1,H/2^h), rounded to a positive integer, and the shells stop at constant distance (the remaining tail is bounded by the trivial M_h=1 kernel). This follows from the elementary normalized Fejér lower bound on an inverse-length near interval. Each displayed inner kernel is pointwise nonnegative. All real frequency differences below may be grouped with their usual circular distance.

Choose a single common nonnegative smooth coefficient majorant of the form
    w(q,b)=(C/K) chi_1(q/Q) chi_2(b/K)
on all the comparable signed numerator ranges, with reflected frequencies included. It dominates the absolute bounds in (2). Because the Fejér kernel is nonnegative, every remaining modulus/numerator mask may safely be discarded here, NOT before the signed u summation. Reflecting the sign of the second numerator if necessary, the enlarged pair count is converted exactly into squared moduli of the full rational comb
    D_env(z)=sum_{q,b} w(q,b)e(z b/q).
Indeed the Fejér t term factors as D_env(t L_0) overline(D_env(t L_0)), with all selected signs included by the enlarged symmetric envelope. Sum the convergent h weights to obtain for this fixed first pair and compatible shifts the bound
    <<_eps X^eps sum_{|t|≤C H} |D_env(t L_0)|².              (3)
The offset x_* disappeared only after an actual signed progression bound; no independent phase assumption is made.

## 4. Averaging the period and using the rational mean square

For nonzero integer z, the number of representations z=t L_0 with L_0>0 is divisor-bounded. For a fixed L_0 the number of ordered q_1,q_2 having this lcm is again divisor-bounded, since each divides L_0. The maximal compatible-shift factor from §2 is uniform. Thus the nonzero t terms in the sum of (3) over q_1,q_2, shifts are bounded by
    X^eps T(1+T/d_0) sum_{0<|z|≤C X_0}|D_env(z)|².           (4)

The discrete rational large sieve gives
    sum_{|z|≤C X_0}|D_env(z)|² <<_eps X^eps X_0 T.
Here is the coefficient/spacing verification. Group each reduced nonzero fraction p/d=b/q, for cT≤d≤CQ, |p|≲d/T. Its total coefficient is O(Q/(K d))=O(T/d) by counting common multipliers. The sum of squared grouped weights is
    ≪ sum_{cT≤d≤CQ}(1+d/T)(T/d)² ≪ T log(2Q).
Distinct reduced signed frequencies have circular spacing ≫Q^-2 on their small frequency intervals (T grows by a fixed power). The discrete large sieve on an interval of length O(X_0) has cost O(X_0+Q²)~X_0 because Y≫K². For example a discrete Gaussian majorant and Poisson give bounded absolute Schur row sum after dividing by X_0. No fourth-moment bound or near-root spacing assumption is used in this step. This proves the asserted sum in (4).

The t=0 term in (3) must be distinguished: |D_env(0)|≪Q, and it occurs separately for every L_0≤C Q²/d_0. Its total before the maximal shift factor is O(Q⁴/d_0), with the usual divisor/log losses. Combining with (4) proves (1).

Finally if d_0≳T, (1) is O_eps(X^eps(X_0 T²+Q⁴)). Since Q⁴=T⁴K⁴ and X_0T²=T⁴Y, the latter fits when Y≳K⁴, as claimed. This is an actual finite-progression estimate and does not require lcm of all four moduli to be at most X_0.

## 5. Application to two bounded weak singletons

Suppose q_1,q_2 have strong singleton shared moduli g_i=gcd(q_i,lcm others)≳T, while the other two weak shared moduli m_3,m_4 are bounded. Let d=gcd(q_1,q_2). For each prime, at most the unique higher exponent among q_1,q_2 can gain from q_3 or q_4 beyond the exponent of d. Hence g_1/d and g_2/d are pairwise coprime, and their product divides lcm(m_3,m_4) (prime-by-prime their exponent is bounded by the larger valuation of m_3,m_4). Thus
    d² >= g_1 g_2/lcm(m_3,m_4) ≳ T²/(m_3 m_4).
For bounded m_3,m_4 this is a pair gcd ≳T. Therefore (1) covers this entire modulus class on the top balance dyad, even if the other two labels are regarded jointly by their weak-singleton conditions. More generally the explicit (1) applies with d_0≍T/sqrt(m_3m_4), giving the stated deterioration when those weak shared moduli grow. No generic multiple-weak estimate is inferred.

## Scope

This is a new restricted finite-interval fourth estimate obtained by a signed progression average followed by a divisor-averaged SECOND moment; it does not assert a generic fourth-moment large sieve. A selected mask is discarded only in the positive Fejér majorant after the actual progression sum. All common-period, strong-shared, and one-weak sectors from earlier notes remain separate supported cases. Generic tuples with all pair gcds small need another argument.

Independent mathematical cross-check passed the signed progression, Fejér majorization, divisor averaging, rational large sieve and endpoint comparison, with the mask restriction in §1 explicit. Internal AI review, not human peer review.