# Divisor completion for near-unequal rational pair sums in the weighted root comb

January 1, 2027. This is an actual near-frequency estimate in the rational comb for the short rectangular product fourth moment, including interactions with arbitrary high-denominator pair sums. It is not just an exact additive diagonal. It does not bound the generic large-denominator pair sums.

## 1. Setup

Use the genuine comb from C3-338, with Q=AK and X_*=A²RK on the high adjacent dyad R≍B. Its nonzero reduced signed fractions p/d satisfy cA≤d≤CQ, 0<|p|≤Cd/A, with coefficient and each bounded normalized x derivative of size O(A/d). (The lower bound on d follows from nonzero numerators and frequency size O(1/A).) Denote the nonnegative coefficient majorant by w(p/d)=CA/d. Set
\[
 R_\beta=\sum_{\alpha_1+\alpha_2=\beta} w(\alpha_1)w(\alpha_2),\qquad
 R_{\mathfrak I}=\sum_{\beta\in\mathfrak I} R_\beta.
\]
The signs here are unrestricted; a difference is the same by negating an input frequency. The actual coefficients may be complex, vary smoothly with x, and have smaller support. These majorants therefore suffice for upper bounds on selected near-frequency contributions.

The normalized integral on x≍X_* against a fixed smooth weight has, for each fourth-frequency tuple, absolute size bounded by its coefficient majorants times (1+X_*|β−β′|)^(-L) for arbitrarily large fixed L, by ordinary integration by parts in x/X_*. We bound actual selected terms using this decay. No comparison of the whole signed fourth moment with a positive near count is asserted.

## 2. Local divisor completion for any rational center

For any nonzero reduced rational β₀=P/D of polynomial height and any Y≥1 with Y/X_*≤c'/Q (sufficiently small fixed c'), we claim
\[
 \boxed{\quad
 R_{\{|\beta-\beta_0|\le Y/X_*\}}
 \ll_\epsilon X^\epsilon\bigl(1+YD Q^2/X_*\bigr).
 \quad}                                                        \tag{1}
\]
For an exact rational value, with the interval collapsed to radius zero, the stronger bound R_{β₀}≪X^ε holds.

To prove this fix dyadic denominator sizes d_i≍L_i within [cA,CQ]. Enumerate the signed nonzero integers p_i with |p_i|≲L_i/A, which costs O(L_1L_2/A²). For any pair in the interval, its integer residual
\[
 s=P d_1d_2-D(p_1d_2+p_2d_1)
\]
satisfies |s|≲YD L_1L_2/X_*. There are O(1+YD L_1L_2/X_*) possible s, including zero. The exact factorization
\[
 (P d_1-Dp_1)(P d_2-Dp_2)=P s+D^2p_1p_2                         \tag{2}
\]
then recovers d_1,d_2 from divisor pairs of the integer on the right, because P≠0. That integer never vanishes for a pair in this small interval: zero would force one factor P d_i−Dp_i to vanish, so p_i/d_i=β₀ and the other nonzero reduced fraction has absolute size at least 1/(CQ). This contradicts the small interval hypothesis. This argument handles either sign of the center and both signs of each numerator. The exact-value case also has nonzero right side since s=0 and p_1p_2≠0.

All integers have polynomial height in X and the ordinary divisor bound gives X^ε possibilities per fixed p_1,p_2,s (signed divisors cost a constant). The coefficient weight O(A²/(L_1L_2)) cancels the numerator enumeration cost. Thus this dyad costs X^ε(1+YD L_1L_2/X_*). Sum the logarithmically many dyads to obtain (1), and use s=0 alone for the exact bound. Neither coprimality between d_1,d_2 nor any restriction to unit prime factors is needed.

Notice the gain over the plain Farey spacing estimate at a small rational center: it depends linearly on the center's denominator D, not on the square of the large pair denominator. For the generic largest pair denominators it does not remove the dense term.

## 3. Cross sectors with a low-denominator pair sum

Exclude β=0 for the moment. Every possible pair sum has magnitude O(1/A); hence a nonzero reduced β=P/D has D≫A. In a denominator dyad D≍D_0 the number of possible nonzero β is O(D_0²/A), simply by counting the integer numerator |P|≲D_0/A. By the exact bound in §2, its total coefficient mass is
\[
 \sum_{D\asymp D_0}R_\beta\ll_\epsilon X^\epsilon D_0^2/A.
\]
For all near pair interactions with this side of denominator ≍D_0, allowing the other side completely unrestricted, apply (1) to its exact center. The weighted near-pair count at tolerance Y/X_* is bounded by
\[
 X^\epsilon\frac{D_0^2}{A}
     \left(1+\frac{YD_0Q^2}{X_*}\right).                        \tag{3}
\]
This is an actual cross estimate, not only a low-low rational large sieve. It includes all four numerator signs, repeated denominators, exact diagonal and near unequal pairs.

Sum over the dyadic denominator sectors up to D_max and over near-distance shells Y=2^b, with the rapid normalized integration decay Y^(-L). For shells where Y/X_* is too large to apply (1), note that their starting width has Y≫X_*/Q, a fixed power of X. The total possible coefficient mass of fourth tuples is polynomial (each input has total weight O(Q)), so these far tails are arbitrarily power-small by large fixed L. Thus the integrated selected fourth contribution is bounded by
\[
 X^\epsilon\left(\frac{D_{\max}^2}{A}
            +\frac{D_{\max}^3Q^2}{A X_*}\right)
\]
in normalized x expectation. Since Q²/X_*=K/R, this meets the diagonal fourth target A² whenever
\[
 \boxed{D_{\max}\lesssim \min(A^{3/2},\ A(R/K)^{1/3}).}           \tag{4}
\]
At balance R≍A, K=A^(1/3), this reaches D_max≈A^(11/9), and in the adjacent high dyad R≍B it has the second cutoff T^(11/3−13δ/9). No assertion is made that typical pair sums have such low denominators; generic denominators near Q² lie far outside this range. This bound is at the high product scale in the short-product chart; it is not a new Fourier-product-range cutoff in the outer determinant variance.

For β=0, the mass R_0≤sum w(α)²≪X^ε A by the comb squared-coefficient bound (or direct dyadic summation). This exact pair-diagonal costs A². Any other nonzero pair sum has denominator O(Q²), so |β′|≫1/Q²; the zero/nonzero interaction decays rapidly since X_*/Q²=R/K grows by a fixed power. Thus including the zero pair sum costs no additional scale. If either side is low, use inclusion-exclusion, or simply bound the two possible directional selections absolutely.

## 4. An approximate-center version

The divisor argument may also count pairs that are not themselves small-denominator rationals but both lie within Y/X_* of some nonzero rational center β₀=P/D with cA≤D≤D_c and |P|≲D/A. For fixed dyadic D the number of such centers is O(D²/A). The local mass squared from (1) bounds all ordered pair interactions within each window, without any disjointness assumption:
\[
 X^\epsilon \frac{D^2}{A}(1+YD K/R)^2 .
\]
Consequently for bounded Y (or a sufficiently small subpower enlargement absorbed in X^ε) the diagonal target is met when D_c≲min(A^(3/2), A^(3/4)√(R/K)). At balance this is A^(13/12). This version includes unequal actual pair sums of high reduced denominator that happen to lie near a lower rational center. It is an upper bound for that selected union only; the windows need not cover most pair sums.

## 5. Mixed product/ordinary pair sums

There is a sharper variant if a signed pair consists of one product comb frequency p/d as above and one ordinary reciprocal ±1/v with v≍A and O(1) smooth coefficient. It is the same divisor proof with L_2≍A, p_2 fixed to ±1, and w_2=O(1). Thus in (1) the factor Q² is replaced by QA, while the exact mass remains ≪X^ε. For the interaction of two such mixed pairs the cross cutoff in (4) becomes
\[
 D_{\max}\lesssim \min(A^{3/2},\ A R^{1/3}),
\]
because QA/X_*=1/R. At balance this reaches A^(4/3). The approximate-center low rational threshold becomes min(A^(3/2), A^(3/4)√R), i.e. A^(5/4) at balance.

For a smooth ordinary-root Fourier modulation m/N in the preceding mixed radial theorem, the exact ordinary B-process uses the shifted reciprocal 1/(v−m/N) rather than 1/v. Its difference from 1/v is O(|m|/(A²N))=O(|m|/X_*). If pair sectors are defined using **unshifted** rational denominators in the resulting actual expansion, any near shifted pair constraint implies the corresponding unshifted condition with radius (Y+O(|m_1|+|m_2|))/X_*. The same argument then applies as an upper count with this explicitly enlarged tolerance; it is not a silent replacement of the shifted phase. In particular at balance the retained smooth modulation sizes are subpower, and the enlargement is absorbed in X^ε. Away from balance one must retain that factor in the second term of (3) and in the approximate-center bound, or reduce the cutoff accordingly. This statement is conditional on the product comb representation with smooth coefficient derivatives; the root/short-product chart proves it for fixed uniform smooth weights. Any use with growing modulation seminorms must preserve their actual losses. No improved bound for the unrestricted mixed covariance follows from this selected denominator estimate alone.

Independent internal mathematical cross-check passed the exact signed divisor factorization, local coefficient mass, low-to-arbitrary cross bound, approximate-center and mixed cutoffs. The generic large-denominator correlation is still open. The main remaining obstruction in this rational chart is the signed correlation of pairs with large reduced denominators not captured near a small rational center, rather than the exact additive diagonal or the cross low-denominator interactions controlled here.


## 6. Small raw signed pair numerators, even at large reduced denominator

There is another distinct actual cross sector, not contained in the low-denominator estimate. It uses the numerator *before reducing the pair sum*, which can be very small even when its reduced denominator is of order Q². The true comb frequencies satisfy not only the previous upper bound but also |p|/d ≍ 1/A: this follows from the exact support |ell|≍K and q≍Q prior to reduction, and reduction preserves that ratio. We use this lower bound in this section. The same is true for an ordinary reciprocal with v≍A and fixed signed numerator ±1.

Fix four denominator dyads d_1≍L_1,d_2≍L_2,d_3≍M_1,d_4≍M_2, where every denominator is ≥cA and ≤CQ. Put C=L_1L_2 and C′=M_1M_2 (thus C,C′ are products of dyadic scales, not reduced denominators). Write the two signed pair sums as

  β=(p_1 d_2+p_2 d_1)/(d_1d_2)=s/(d_1d_2),
  β′=(p_3 d_4+p_4 d_3)/(d_3d_4)=s′/(d_3d_4).

Consider a nonzero dyad |s|≍S≥1 with S≪C/A. Its two input signs must be opposite: if they were equal, the lower bound |p_i|/d_i ≍1/A would force |s|≫C/A. For each fixed p_1,p_2 and s, the equation p_2d_1+p_1d_2=s has solutions only if g=gcd(p_1,p_2) divides s. The solutions lie in one arithmetic progression in (d_1,d_2) with component step sizes |p_1|/g≍L_1/(Ag) and |p_2|/g≍L_2/(Ag). There are O(Ag) possible points in the denominator box, and O(S/g) nonzero s-values in the dyad when it is occupied (g≲S, so the additive constant is harmless). The O(L_1L_2/A²) possible numerator pairs cancel the weight O(A²/(L_1L_2)). Therefore the total weighted mass of the first-pair dyad is

  O(A S).                                                        (5)

Now fix such a realized β and allow the second pair to be completely unrestricted within its denominator dyads. Impose |β−β′|≤Y/X_* with Y/X_* sufficiently smaller than 1/Q², for instance Y≤c X_*/Q² with small fixed c. Then the radius is smaller than a small constant times |β|, since β≠0 and its denominator is at most O(Q²). Hence β′≠0, with the same sign and comparable magnitude. Necessarily |s′|≍S′:=S C′/C, so the second pair has opposite signs too, and no points exist if this dyad is inconsistent with |s′|≥1. For fixed p_3,p_4 and such an s′, put g′=gcd(p_3,p_4). One must have g′|s′, and since the signs are opposite we may orient the integer progression parameter so both d_3,d_4 strictly increase. Their component steps have sizes ≍M_1/(Ag′), ≍M_2/(Ag′), respectively; the derivative of their product, throughout the real portion of this denominator box, is therefore ≍C′/(Ag′), positive.

The condition on β′=s′/(d_3d_4), with β′ comparable in magnitude to β, restricts the positive product d_3d_4 to an interval of length O((Y/X_*) C′²/S′), by the mean-value theorem applied to s′/β′. The number of progression points in this interval is at most

  O(1+Y A g′ C′/(X_*S′))=O(1+Y A g′ C/(X_*S)).

For fixed numerator pair there are O(S′/g′) permitted nonzero signed s′ in the relevant comparable range; as before this includes the integer +1 on all nonempty ranges. Multiply by the dyadic coefficient bound A²/C′, then sum over O(C′/A²) possible signed numerator pairs. The resulting local second-pair coefficient mass is

  O(S′+Y A C′/X_*).

No square-root spacing, randomness, or uniform distribution of fractions in the short progression is used. Multiply by (5): the weighted near interaction of the full two denominator dyads, with the restricted first numerator, is at most

  **O(A S² C′/C + Y A² S C′/X_*).**                       (6)

Let S_*≥1 and select the actual original frequency tuples for which one nonzero pair obeys the homogeneous small-raw-numerator constraint

  |p_1d_2+p_2d_1| ≲ S_*√(d_1d_2)/Q .                    (7)

Here the numerator is computed using the two actual reduced input frequencies, not a freely rescaled representation. In each denominator-product dyad this restricts S≲S_*√C/Q. Since C,C′≲Q², the first term of (6) is O(A S_*²). The second is O(Y A² S_* Q²/X_*). Provided S_*≤√A, the smallness assumption S≪C/A used above holds automatically for sufficiently large X: the ratio (S_*√C/Q)/(C/A) ≤S_*/Q≪1 because √C≳A. The near-distance shells with Y/X_* larger than the stipulated small multiple of 1/Q² start at Y≫X_*/Q²=R/K, and are negligible with arbitrary smooth integration decay since all mass is polynomial. Thus summing all dyads and smooth x near-distance shells gives a diagonal-scale contribution whenever

  **S_* ≲ min(√A, R/K).**                                      (8)

On the high adjacent dyads R/K exceeds √A by a fixed power, so the √A threshold is available uniformly. In particular at balance, for all four denominators genuinely of size Q, this removes the cross sector in which at least one raw signed numerator has magnitude between 1 and O(√A), permitting the other pair's labels to be unrestricted. The reduced pair denominator may still be as large as Q², as is already possible when s=1 and the two input denominators are coprime. Thus this mechanism is not a subcase of the low reduced denominator cutoff (4). It is a genuine near-unequal bound in that high-denominator sector, not merely an exact diagonal condition.

The same proof works for any re-pairing of the four frequencies that represents the fourth-frequency difference as β−β′, by negating the appropriate input signs. A finite union of such explicitly selected sectors is still removable absolutely; there is no assumption that the unrestricted tuples satisfy one of these constraints. If either pair sum is exactly zero, use the separate zero/zero and zero/nonzero argument of §3, which also holds for any such re-pairing.

For two mixed product/ordinary pairs the maximum denominator product can be taken as O(AQ) rather than O(Q²). Replace Q by √(AQ) in the right side of (7) and Q² by AQ in the final ratio; the corresponding cutoff is S_*≲min(√A,R)=√A. This is for unshifted mixed reciprocal frequencies. With the actual ordinary-root modulation shifts from §5 the near condition on unshifted pair sums holds after replacing Y by Y+O(|m_1|+|m_2|); if this enlargement is still small relative to X_*/Q² (or X_*/(AQ) for two mixed pairs), use the same proof and retain the enlargement in (6). In the high adjacent regime these small-shift conditions hold for the previously bounded modulation sizes with a sufficiently small subpower margin. The conclusions remain scoped counts with the exact phases retained; any Fourier-mode seminorm loss must be separately accounted for in a transfer.

This is a second complementary local sector in the high-product fourth problem. The generic large raw numerators with large reduced denominators are not controlled. Independent mathematical cross-check passed after correction of the second pair product C′ in the local mass and near interaction; the cutoff is unchanged. Internal AI review only.