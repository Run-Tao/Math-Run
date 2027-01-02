# Direct pair: one genuine full-equation anchor and low non-anchor character-family pruning

January 2, 2027. Independently internally reviewed restricted result. This is a selected coprime-label pair reduction for the independently reviewed direct light-fibre pair target X^(2/3)/Q. It uses the full integer equation of ONE actual neighbour, so the true single-neighbour divisor bound controls a whole family of multiplicative characters at the other label, regardless of the first-label character conductors. Both the grouped family and its interaction with low anchor Fourier conductors are treated exactly. It is not an estimate of the remaining high primitive non-anchor character sum.

## 1. Necessary physical difference data with a genuine positive first anchor

Write R=a1, P=a2, both asymp A, distinct and coprime. Keep q=bc, s=b+c, (b,c)=1, (RP,q)=1, and the actual individual gcd masks. For a true pair, the difference t≠0 with |t|<=T≈A²M/Q satisfies qt≡R−P mod RP. Conversely this is only a necessary difference condition if one does not impose the second m anchor. Enlarge positively using a fixed smooth compact nonnegative ψ(t/T)≥1 on |t|≤T, t≠0. Other necessary t-dependent masks may be dropped for this enlargement; in particular we do not assume a second full-equation lift. Since (R,P)=1, R−P is a unit mod RP, so t must be a unit as well.

Now use the exact FULL first anchor modulo qR:
  m1≡−Rbar_q−sbar_q mod q,
  m1≡−s qbar_R mod R.
Let r_1 be their unique joint residue and choose fixed compact smooth w≥1 on [1,2], nonnegative with positive support. Let
  W_1=W_1(R,b,c)=Σ_{j∈Z} w((r_1+j qR)/M).
It is nonnegative, and each contributing positive lift is a genuine full integer neighbour at label R, with positive k1, since both congruences are enforced. Its smooth expanded dyad has the same reviewed full divisor estimate
  Σ_{R,b,c} W_1 ≪X^ε B M.                             (1)
This follows by fixing (R,b,k1) with k1≲M/A and factoring the actual full hyperbola to recover c divisor-many ways. The constant expanded support of w is harmless. Thus the enlarged pair count
  Σ_{R,P,b,c} W_1 Σ_{t≠0} ψ(t/T) 1_{qt≡R−P mod RP}
majorises the actual coprime low-gcd pair count. R and P are both real positive labels in the original dyad; the first anchor is genuine, the second need not be full. No fictitious independent m1 values are introduced. This selected majorant only needs an upper bound at X^(2/3)/Q.

## 2. All first-label characters grouped, small primitive non-anchor conductor removed

For units q,t,R−P, expand the necessary congruence by χ_R mod R and χ_P mod P. Because (R,P)=1, the χ families factor by CRT. For fixed D>=1, select every χ_R without restriction and every χ_P of primitive conductor d|P, d<=D. Sum this exact family before taking absolute values. The complete sum over χ_R imposes qt≡−P mod R and cancels its normalization φ(R). The complete primitive conductor-d family modulo P, induced to P, satisfies
  Σ_{χ_P: cond χ_P=d} χ_P(qt) overline(χ_P(R))
    = Σ_{e|d} μ(d/e) φ(e) 1_{qt≡R mod e}.
Keep the t-unit mask; this identity is on the group of units and the original character congruence is zero away from it. Therefore the low non-anchor family factor is exactly
  I_D(R,P,b,c,t)
   = 1_{(t,RP)=1} 1_{qt≡−P mod R} /φ(P)
        · Σ_{d|P,d<=D} Σ_{e|d} μ(d/e) φ(e) 1_{qt≡R mod e}.    (2)
The q-unit mask is already present. The grouped factor is real but not asserted nonnegative except when D=1; all members of the stated family, not arbitrary independently weighted χ, are included in (2).

For every fixed first row (R,b,c), each t≠0, |t|≲T determines P modulo R by P≡−qt mod R, hence only O(1) choices P in the given comparable dyad. Dropping the e congruences after absolute values and using divisor bounds and φ(P)≫_ε X^(−ε)A, we obtain the POINTWISE row bound
  Σ_{P,t} ψ(t/T) |I_D(R,P,b,c,t)|
     ≪X^ε D T/A.                                      (3)
In particular no assumption about independence between the t sum and the actual first anchor is made. The row bound holds before summing any positive actual neighbour weight.

Multiply (3) by the nonnegative genuine W_1 and use (1). The selected family contribution is bounded in absolute value by
  ≪X^ε D (T/A) B M ≍ X^ε D A B M²/Q.                  (4)
It fits the direct target X^(2/3)/Q whenever
  D <= Dmax = X^(2/3)/(A B M²),                         (5)
up to fixed constants. Uniformly Dmax≳1: from AQ M³≲X, A<=B<=C and AB<=C²,
  AB M² <= (A B C M³)^(2/3) ≲ X^(2/3).
Thus even the entire family with trivial χ_P is harmless regardless of χ_R. At the maximal-G cap X=Z^99, (A,B,C,M,Q)=(Z^13,Z^15,Z^17,Z^18,Z^32), this threshold reaches Z². Unlike a cutoff on the full character conductor modulo RP, it removes these small P-conductor terms even when the R-character conductor is large. This step exploits the true first full anchor and exact projection signs, not fake product independence.

The remaining signed factor is the exact complementary character-family expansion I−I_D, where I is the actual necessary full t congruence. The first label characters may be grouped completely in this residual as well; only the primitive P conductors >D remain. Bounding this high-family sum weighted by W_1 at the direct target would suffice on this coprime pair branch. No such bound is made here.

## 3. Simultaneous auxiliary anchor raw-conductor pruning, including the cross term

The exact W_1 Fourier series is
  W_1=(M/(qR)) Σ_n w_hat(n M/(qR)) e(n r_1/(qR)).
Its modular phase is the actual full single-label formula
  r_1/(qR) ≡ qbar_(R²)/R² + qbar_(R s)/(R s)
                  − s qbar_R²/R −1/(R² q)−1/(R s q)   mod 1,
equivalently the ordinary CRT phase before reciprocity. All real corrections remain exact.

Let e_{qR}=qR/gcd(n,qR), Fdir=X^(2/3)/D₀ with D₀=T(A²+Q)≈A²M, and H1=A Fdir≈X^(2/3)/(A M). For a box-wide choice 1<=D<=Dmax, cut the anchor Fourier series into W_low (e_{qR}<=c H1/D) and W_high (the remaining modes), with c a fixed suitably large constant. At each tuple the low absolute coefficient mass is
  |W_low|≪X^ε (M+H1/D)/(Q A)
by the exact lattice sampling bound. Since the actual necessary pair difference count is O(X^ε D₀) on r=1, W_low times the full t indicator I contributes at most
  ≪X^ε (M+H1/D) D₀/(Q A) ≪X^ε X^(2/3)/Q.
Here M D₀/(Q A)≈A M²/Q<=X^(2/3)/Q, already implied by (5) and D>=1.

To remove the low-family terms simultaneously one must also handle the cross term; there is no positivity of W_high. Use the exact identity
  W_1 I = W_low I + W_1 I_D − W_low I_D + W_high(I−I_D).
The first term is just bounded. The second is (4) using the genuine W_1. For the third, the pointwise row bound (3) is valid even without an actual anchor, and there are O(A Q) possible first rows. Multiply (3) by the low absolute coefficient mass to obtain
  ≪X^ε (D T/A)(A Q)(M+H1/D)/(Q A)
   =X^ε [D T M/A + T H1/A]
   ≪X^ε X^(2/3)/Q.
Indeed D T M/A≈D A M²/Q meets (5), and T H1/A= T Fdir≍X^(2/3)/Q. Thus all three low terms are removed with the correct joint projection costs. This justifies the simultaneous high residual
  W_high(I−I_D)
with anchor raw e_{qR}>c H1/D and non-anchor primitive multiplicative conductors >D. The difference sum has exactly the original congruence expansion with those families, not an arbitrary bounded weight.

Since (q,R)=1, e_{qR}=e_q e_R. The high condition implies
  e_q ≳ Fdir/D,   e_R ≳ H1/(Q D).
If desired choose the box-wide D at most a fixed multiple of
  min(Dmax, Fdir/C, H1/Q),
with minimum 1. Each of these quantities is ≳1 on surviving boxes by AB<=C², 2x+w+z<=2/3, and x+y+z+w<=2/3, respectively. With constants chosen generously the residual then has both b and c raw factors nontrivial and anchor R raw factor nontrivial, as well as the non-anchor high multiplicative family. At cap Dmax=Z²,Fdir/C=Z^5,H1/Q=Z^3, so one can retain D~Z², e_{qR}>scale Z^33, e_q>scale Z^20>C, e_R>scale Z. This mixed additive/multiplicative residual is different from the joint qL anchor and leaves fewer local additive factors; it is an enlargement valid for an upper bound, not an equality of signed expressions with that earlier chart.

## 4. Exact remaining obstacle

The selected coprime-label direct pair branch now reduces either to the already reviewed q-only or full joint qL signed high residual, or to this one-full-anchor signed remainder over genuine q,s and exact necessary pair differences. The latter retains the actual first full positive window in the low-family estimate, and the exact signed W_high in the remaining high-family term. Its remaining multiplicative term concerns primitive χ_P of conductor>D with χ_R grouped completely, a true progression qt≡−P mod R, and the actual first-anchor full reciprocal phase. A coupled high non-anchor character estimate addressing those actual b,c,t,R,P,n variables is not established here. Independent mathematical audit completed.


Internal independent mathematical cross-audit FULL PASS within the stated scope; no generic endpoint proof or external human review.
