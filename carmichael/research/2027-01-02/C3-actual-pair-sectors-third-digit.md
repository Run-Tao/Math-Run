# Direct arithmetic restrictions for fixed-largest-factor actual pair energy and a fully separable third digit

Internally cross-checked research note: actual pair arithmetic. No new global bound or proof of whole weak energy. Use the C3-568 logarithmic cap X=Z^99, A=Z^13, B=Z^15, C=Z^17 (write p=c for largest physical factor, not assumed prime), M=Z^18, K=Z^5. Comparability constants and subpower factors do not change exponents. Actual rows are pairwise coprime positive (a,b,p) with a~A,b~B,p~C and m~M,k~K satisfying
k a b p = m (ab+ap+bp)+a+b+p.
The desired actual count is Z^{33+epsilon}; a sufficient actual pair bound is sum_p n_p² << Z^{49+epsilon} by Cauchy. This is also the scale of the weak positive energy in C3-568, but the two quantities must not be identified: the weak energy starts with arbitrary projected candidate labels, not necessarily full rows.

## 1. Actual central bins and sector deletions

Let E=ab+ap+bp,e=a+b+p. The actual full equation determines m modulo ap,bp and pk-m modulo p². All masks hold since gcd(E,abp)=1 by coprimality. For actual rows, weak angles Theta_a,Theta_b,Omega are congruent to -m/(ap), -m/(bp), (pk-m)/p² modulo 1. Hence at fixed p every actual row lies in O(1) central joint bins of widths 1/J=Z^-14 and 1/N=Z^-12 (the phase-b and phase-a/ Omega scales). Replacing the enlarged label weights by the true-row indicator is legitimate if the analytic calculation admits arbitrary fixed bounded weights, but the resulting energy is order the actual second moment, not an automatic bound. The full-row mask cannot be inferred from the weak angles alone.

For fixed p,a,k, symmetry of the full equation (take a as first fixed label, p as second) gives E | a² p² k+(a+p)²-ap. This positive integer of polynomial height permits divisor-many E and hence b; m recovered uniquely. Therefore N_total << Z^{35+epsilon}. The analogous statement holds fixed p,b,k. Fixed a,b,p, k and m are unique within the cap: k is determined modulo E (E~Z32>>K) since abp k≡e mod E and coprimality holds.

Delete the following actual ordered distinct pair sectors at total << Z^{49+epsilon} each, always keeping p common in the two rows:
- same a, or same b: enumerate first row, then k' (Z5) and the remaining label by the same divisor bound, cost Z40.
- |k-k'|<=Z: first row, then k' (Z) and a' (Z13), b' by divisors, cost Z49.
- |m-m'|<=Z9: first row then m' (Z9) and k' (Z5). For fixed p,m',k' let H'=pk'-m'>0, V'=pm'+1. The exact equation H' a'b' = V'(a'+b')+p gives (H'a'-V')(H'b'-V')=V'^2+pH'>0, both factors positive and determining the two labels. Thus divisor-many second labels, cost Z49. Same m mod p separately gives only O(1+M/p)=Z choices m' and hence Z41 cost (not contained in the |m-m'| deletion).
- |a b'−a'b|<=Z: fix first row, a' (Z13) and determinant integer (Z), then b' unique from linear equation. k',m' unique for actual second labels. Cost Z49.
- Near signed shifts r0=a'−a, s0=b'−b of sizes |r0|<=La, |s0|<=Lb, La,Lb>=1, not both zero. Set r=s0, s=−r0, l=ar+bs. The fixed-p rational relation completion from the short-vector note does *not* require smallest-label status or any small-form premise: for fixed p,k,r,s,l, the positive nonzero integer
W=D² l²+pD l(r+s)+p²(D(r−s)²+rs), D=1+p²k,
satisfies E|W. This follows by the exact relation hE=D(a+b)+p, h=pk−m, and clearing denominators in the polynomial identity ((r−s)²E) for the relation l=ar+bs. If r=s, a+b=l/r fixed; otherwise recover at most 2 sums by the nonconstant quadratic, then a,b from sum and product; all signs handled in that note. The first row has divisor multiplicity, the second a',b' fixed by shifts. Count <= X^epsilon C K La Lb(1+A Lb+B La), since l is an integer |l|<<A Lb+B La. If a determinant bound |l|<=P0 is also imposed replace the last factor by 1+P0. In particular La,Lb<=Z^4 gives exponent 17+5+8+19=49.

The remaining *actual* pair sector may therefore require simultaneously large delta-k, large delta-m, distinct m mod p, large oriented slope determinant, and failure of both horizontal-shift cutoffs. No claim about this complementary sector follows. Arbitrary enlarged weak rows cannot inherit the divisor completions used above.

There is a quantitative obstruction to a naive occupancy argument: at a target-scale heavy fixed p fiber n_p~Z16, the (a,b) rectangle has area Z28, average area per true row Z12. Taking cells of area LaLb~Z12 to force close pairs gives the best balance La=Z5,Lb=Z7 in the near-shift bound (ALb= BLa=Z20). Its cost is Z^(22+12+20)=Z54, not Z49. The near-pair lemma by itself is not a generic contraction. Same-a and same-b divisibility deletion is also not a proof of sparse total true fibers.

## 2. New exact third-digit additive criterion at the largest physical label

This is a direct specialization of the earlier torus separability idea in C3-295; no assertion of priority is made. Unlike the weak two-modulus relaxation, it retains enough p-adic digits on the Z99 cap to encode the full equation. Define x,y any integer inverse representatives of a,b modulo p³ (canonical representatives suffice), T=m+x+y, P'=xy+m(x+y), G=T-pk+p P'. Dividing the normal numerator by the unit ab in Z/p³Z gives G; indeed E/(ab) ≡1+p(x+y), e/(ab)≡x+y+p x y. Thus the integer full equation implies G≡0 mod p³. Conversely, our cap gives |mE+e-abp k| << Z50 = o(p³) because p³~Z51. The congruence G≡0 mod p³ is therefore equivalent to the true integer equation for all sufficiently large cap tuples with the specified dyadic sizes. This step uses actual size bounds, not an unbounded formal expansion.

Set Phi(t)=2 t-p t² and F=Phi(x)+Phi(y)+Phi(m)-2pk. The exact identity
F=2G-p T²
follows by expanding T². There are two cases:
- Odd p: G≡0 mod p³ implies p|T, hence F≡0 mod p³. Conversely F≡0 mod p³ implies T≡0 mod p by reduction mod p (2 is a unit), so G≡0 mod p³. Completely separable congruence Phi(x)+Phi(y)+Phi(m) ≡ 2pk mod p³.
- Even p: a,b and their inverse representatives x,y are odd. Actual G≡0 mod p³ implies p|T hence m even. Impose only the m even mask and the separable congruence
Phi(x)+Phi(y)+Phi(m) ≡ (2p-p³)k+p³ mod 2p³.
For necessity write T=p t. Then G/p=t-k+P', with P' odd since m even and x,y odd. If G≡0 mod p³, this forces t≡k-1 mod2. Therefore F+p³(k-1)=2G+p³(k-1-t²)≡0 mod 2p³. Conversely the separable congruence and m even imply p|T: the sum of squares x²+y²+m² is even, and the correction is divisible by 2p, so reducing mod 2p yields 2T≡0 mod2p. Using T=p t, we get 2G ≡p³(t²-k+1) mod2p³. Since p is even, p³ is divisible by 2p², giving p²|G. Thus G/p even, which gives t≡k-1 mod2 and finally p³|G. This proves exact equivalence. Changing x or y by a multiple of p³ changes Phi by a multiple of 2p³ when p is even (both 2 p³ and p^4 times the relevant integer term are divisible by 2p³); odd case only needs invariance mod p³.

This criterion is usable for all composite p, including 2-adic degeneracy, with no modular division by 2. It yields a direct Fourier sum of four individually separable physical weights (reciprocal a, reciprocal b, integer m, integer k) with modulus p³ or 2p³ and simple affine k phase. It does not provide either a nontrivial bound on the high-frequency product sum or a third factorial moment by itself. At cap the literal zero Fourier mode costs A B M K / p³ per p up to constants, hence Z^{0+epsilon} per p and Z^{17+epsilon} in total. This says nothing by itself about the additional axes or nonzero frequencies. Their control requires simultaneous phase estimates (not independently applying masks for an enlarged energy). This is the next shared analytic task for the three agents.

