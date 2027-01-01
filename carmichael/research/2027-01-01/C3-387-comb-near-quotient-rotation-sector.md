# Reciprocal shift rotation averaging for near-quotient pair differences

January 1, 2027. This gives another actual near-unequal fourth-frequency sector in the high weighted root comb. It uses arithmetic of the small rational shifts and averages a quadratic-ratio rotation over the large base denominator, rather than taking a separate small raw numerator bound. It is not the unrestricted generic high-product moment.

## 1. Exact change of variables for close individual quotients

Use Q=AK, N=RK, X_*=A²N, high adjacent R≍B, A≫K, N≫K², N≪A². The true reduced signed comb frequencies p/d obey d≍A|p|, 1≤|p|≲K, weight O(A/d)=O(1/|p|). Work with opposite-sign pairs, writing them as differences of their two positive magnitudes. If the quotients d/|p| of the two inputs are within a fixed constant, each such difference has the exact representation
\[
 \beta=\frac1{n+\gamma_1}-\frac1{n+\gamma_2}
       =\frac{s}{(n+\gamma_1)(n+\gamma_2)},
 \quad s=\gamma_2-\gamma_1,
\]
where n is the integer part of the first quotient, n≍A, γ_1∈[0,1), and γ_2 lies in a fixed bounded real interval. Both γ_i are reduced rational shifts of positive denominators ≤CK. Indeed if d,p are coprime then the fractional shift obtained by subtracting an integer has exactly the denominator |p|. The input coefficient weight is bounded by a constant times the inverse denominator of the shift. The correspondence gives at most one original frequency per (n,γ) with the chosen orientation. Using finite integer-offset ranges for the second member only overcounts the selected pairs by bounded factors.

For two such differences write the second β′=t/((m+η_3)(m+η_4)), t=η_4−η_3, m≍A, and impose |β−β′|≤Y/X_* with Y≥1. If s,t are nonzero they have |s|,|t|≳1/K². For Y≪N/K² the restriction forces the same sign and |s|≍|t|; select dyads |s|≍S≍|t|, where S is between c/K² and a fixed constant. Equal-zero pairs can be covered by the earlier exact diagonal: their total pair mass is ≪X^ε A, and their cross with a nonzero pair decays rapidly because the nonzero reciprocal pair difference has magnitude ≳1/(A²K²).

## 2. Two rational-shift weight estimates

Let the (overcounting) shift list consist of reduced fractions γ with denominator d≤CK in a fixed bounded interval, each of weight O(1/d). Define R_s as the weighted representation mass of the shift difference s. We use
\[
 \sum_s R_s²\ll_\epsilon X^\epsilon,qquad
 \sum_{0<|s|\lesssim S}R_s\ll_\epsilon X^\epsilon S K².       \tag{1}
\]
The first is the exact additive energy theorem for the rational comb with scale parameter A=1 (previously independently reviewed). Negating a fraction merely changes its bounded numerator interval. The possible zero input fraction, of denominator 1 and bounded weight, can be added by the L4 triangle inequality on the finite rational list's common period. Enlarging to finitely many bounded integer translates does not change the estimate except a constant; equivalently regard all such fractions as the same bounded numerator range in the preceding proof.

For the second bound fix the first shift p/d and a dyadic bin d'≍D' for the second denominator. The difference numerator e=p d'−p'd is a nonzero integer of size O(S d D'). As (p,d)=1 (including p=0,d=1), each e determines one progression for d' modulo d and determines p' when d' is chosen. There are O(1+D'/d) possibilities, hence total weight O(S(d+D')) after multiplying by 1/D'. The nonzero e ensures this bound even when S d D'<1: then the set is empty for a sufficiently small fixed constant. Summing first denominators by dyads and total first-shift weight O(D) on d≍D yields O(X^ε S K²). This proves (1). Distinct rational shift differences have separation at least c/K⁴ since their reduced denominators are ≤C K².

## 3. Rotation and averaged near count

Fix the shift tuple in the nonzero dyad, and put α=√(t/s)≍1. Solving β=β′ for the real m gives exactly
\[
 m_*(n)+\bar\eta
 =\sqrt{(t/s)(n+\bar\gamma)^2+(t²-ts)/4},
 \quad
 \bar\eta=(\eta_3+\eta_4)/2,\quad \bar\gamma=(\gamma_1+\gamma_2)/2 .
\]
The near condition forces |m−m_*|≲Y A/(N S), by the monotone derivative of t/((m+η_3)(m+η_4)) of absolute size ≍S/A³. On n≍A the exact square-root expression is
\[
 m_*(n)=α n+β_1+O(S²/A),\qquad β_1=α\bar\gamma-\bar\eta.
\]
Since N≪A² and S is bounded, the error O(S²/A) is negligible relative to Y A/(NS). Thus for width d_*=Y A/(NS) sufficiently small, the number of possible integer n,m is at most the count of n∼A with ||α n+β_1||≲d_*. If the width is larger than a sufficiently small constant, use the trivial O(A d_*) count (absorbing fixed constants).

For small width use a positive Fejér majorant of bandwidth L comparable to 1/d_* with a sufficiently small fixed constant. Its coefficients are O(1/L). At each nonzero h≤L the linear progression bound is O(min(A,||hα||^(-1))), independent of the phase offset β_1. We now average this over the actual shift tuple weights; the following bound is what avoids an arbitrary rotation-discrepancy assumption.

For fixed h and small η>0, if ||h√(t/s)||≤η choose the nearest integer j. For η below a sufficiently small fixed constant the ratio j/h is positive comparable to one (otherwise this condition is empty), and
\[
 |t-(j/h)^2s|\ll S\eta/h .
\]
There are O(h) such j. For each j, relation of two rational lists within this interval width has row and column degree O(1+Sη K⁴/h): the unscaled distinct s,t values are spaced ≫K^(-4), and the multiplicative factor (j/h)² is bounded above and below. By Schur/Cauchy and the squared masses (1), its weighted count is at most X^ε(1+Sη K⁴/h). Summing j gives
\[
 \sum_{s,t\asymp S,\ \|h\sqrt{t/s}\|\le\eta}R_s R_t
        \ll_\epsilon X^\epsilon(h+S\eta K⁴).
\]
Here the notation s,t≍S allows the negative common sign by using their absolute values; scaling by positive factors works in either signed interval. For larger fixed η use the trivial mass O(X^ε S² K⁴), which also fits the eventual geometric reciprocal estimate (since S is bounded). Dyadic reciprocal-distance summation down to 1/A, including exact integer coincidences, consequently yields
\[
 \sum_{s,t\asymp S} R_s R_t
       \min(A,\|h\sqrt{t/s}\|^{-1})
       \ll_\epsilon X^\epsilon(Ah+ S K⁴).                 \tag{2}
\]
The zero Fejér mode costs at most A/L times the shift tuple mass O(X^ε S² K⁴), by (1). Averaging (2) over h≤L gives O(X^ε(A L+S K⁴)). With L≍NS/(YA), the total weighted near count over n,m and shift tuples in this dyad is therefore
\[
 \boxed{\quad
 X^\epsilon\left(\frac{Y A² S K⁴}{N}
                  + \frac{N S}{Y}+S K⁴\right).
 \quad}                                                    \tag{3}
\]
The trivial larger-width case fits the first term directly by (1). All signs, exact closest m coincidences, rational shifts and unequal bases n,m are included. No claim of square-root cancellation for individual irrational rotations was used: the dyadic comparison is a weighted rational-list Schur bound averaged over actual shifts.

For a selected maximum quotient difference S_0≤O(1), sum the dyads S≤S_0 and the smooth x frequency-decay shells Y. Shells with Y≳N/K² are negligible using arbitrary Schwartz decay since the total mass is polynomial. We obtain an integrated normalized fourth contribution
\[
 \ll X^\epsilon S_0( A² K⁴/N +N+ K⁴)
\]
plus the separately controlled zero-pair case. At balance N≈AK≈K⁴, S_0≈1, this meets the full diagonal target A². At skewed adjacent scales the actual K⁴/N loss is retained, or one may take S_0≲min(1,N/K⁴) to meet the same normalized target. In the genuine high-denominator dyads d_i≈Q, quotient difference ≈S corresponds to raw signed pair numerator ≈K² S, so at balance this extends the earlier √A raw-numerator sector to K² when both pairs have close quotients. It does not require the two bases n,m to be close or either reduced pair denominator to be small. It leaves generic widely separated individual quotients outside this estimate.

## 4. Mixed product/ordinary variant, allowing a wider quotient window

For a pair of one product frequency p/d and one ordinary reciprocal ±1/v, orient it as an opposite-sign difference and choose the base n=v (the integer ordinary quotient). The ordinary shift is then zero, and the sole product shift γ=d/|p|−v can now lie in an interval of length Z, with 1≤Z and |γ|≤CZ. Its weight is O(1/den γ) as before. For a nonzero dyad |s|≍S, the weighted shift difference list has mass
\[
 M_S\ll X^\epsilon K S,qquad
 \sum_{|s|\asymp S} R_s²\ll X^\epsilon(1+S).
\]
Indeed each pair has the one fixed zero shift and the other is simply a rational with denominator ≤CK (possibly equal to an integer). Counting signed nonzero numerators on this interval gives the first estimate, including S<1; summing squared weights gives O(S)+O(log K) for a bounded-size or smaller interval. Distinct such s have separation ≫1/K². Both statements include fixed comparable constant enlargements and the corresponding sign choices (the same shift can occur with bounded multiplicity).

The exact same rotation formula applies with γ1 or γ2 zero and η3 or η4 zero. Its correction O(S²/A) is negligible relative to d_*=YA/(NS) provided
\[
 S³\lesssim A²/N
\]
for Y≥1. Also require Z≪A so all denominators stay comparable; these inequalities hold for the range below. Nonzero s,t are at least c/K, so sign and magnitude comparison holds for all Y≪N/K (or use the earlier more conservative shell threshold). The Schur count now uses the squared masses O(X^ε(1+S)) and spacing K^(-2), giving weighted geometric estimate O(X^ε((1+S)Ah+(1+S) S K²)) in place of (2). The zero Fejér term from M_S² is O(Y A² S K²/N).

Summing primitive dyads |s|≍|t|≲Z and the smooth frequency shells gives the normalized mixed fourth bound
\[
 \boxed{
 M_{\rm mixed}\ll_\epsilon X^\epsilon
    (A² Z K²/N + N(1+Z)^2+K²(1+Z)^2).
 }                                                           \tag{4}
\]
This uses unshifted ordinary reciprocals for the selection; if the actual ordinary phases have small real shifts as in the preceding mixed comb transfer, a near shifted constraint implies the unshifted one with Y enlarged by W. Retaining this loss explicitly gives the same sum with W multiplying its first term, and it can only improve the NS/(YA) bandwidth term; the K² term is unchanged. Sign-comparison tails remain negligible since N≫WK.

At balance N≈AK, choose Z≈(A²/N)^(1/3)≈A^(2/9)=K^(2/3). The three main terms of (4) are at most O(A^(14/9)+A^(16/9)+A^(10/9)), a strict saving below the diagonal A². This covers both mixed pairs whose quotient differences from their integer ordinary bases are at most Z, even when each raw mixed pair numerator has size KZ≈A^(5/9), exceeding the previous individual raw cutoff √A. The two mixed ordinary bases n,m may be arbitrarily far from each other. On adjacent boxes the exact formula (4) and the true mode loss can be used directly. No generic pairs with quotient differences of order A are controlled.

Independent mathematical cross-check passed the weighted rotation and mixed-sector estimates including the adjacent seminorm budget. Internal AI review only. This result is a selected near-sector upper bound after the exact rational comb transfer; it uses arithmetic spacing and signed linear-progression averaging in the rotation parameter, not a bound on the entire high-weighted covariance.


## 5. Actual adjacent mixed-sector budget

In the previously reviewed smooth far-gap transfer, the normalized endpoint ratio for a selected mixed comb count M is at most X^ε 𝔅 M/A², with 𝔅=max(1,D^(5/2)ρ^(-2/3)P′/P)≲ρ^(-19/6), D=ρ^(-1). Its real-phase shift and normalized x derivatives broaden the near shell by at most W=D X^ζ, as stated above. Choose Z=(A²/N)^(1/3) up to fixed constants, which is power-large and ≪A. Formula (4) then fits the actual budget with a strict power margin uniformly on high adjacent R between constants times B and Bρ^(-1/3). To see every loss explicitly, write R=T^(3+rδ), 0≤r≤1/3 (fixed dyad constants harmless). The three normalized ratios are bounded, respectively up to subpowers, by

  𝔅 W Z K²/N,
  𝔅 (N/A²)^(1/3),
  𝔅 K² Z²/A².

Their T exponents are at most

  −4/3 + (79/18−4r/3)δ,
  −2/3 + (77/18+r/3)δ,
  −8/3 + (101/18−2r/3)δ,

all strictly negative for 0≤δ≤1/10. Thus the wider mixed near-quotient sector is genuinely negligible compared with the endpoint budget at the top adjacent product scales, not just in the idealized balance comb. The generic remainder is still not controlled. The zero/nonzero exact-pair convention is as in the earlier transfer, and no adjacent improvement is asserted for any separately exact zero-pair mass beyond its existing bound.
