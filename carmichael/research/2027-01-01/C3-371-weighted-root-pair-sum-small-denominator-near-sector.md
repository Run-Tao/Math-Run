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
