# Affine-generator torus descent forces a large discriminant squarepart, a sparse sector

Independently AI-cross-audited structural theorem, 31 December 2026. Independently audited by newmethod and review. It obstructs one natural reparameterization of the norm-one torus; it does not rule out all birational torus transformations or count the generic tuples.

## 1. Exact affine-generator reparameterization

For an actual normalized complete-equation tuple, let m,k>0,
D=m²+k, Delta=3m²+4k, omega=(m+i sqrt(Delta))/2. The complete equation is equivalent to
(1+a omega)(1+b omega)(1+c omega) being real (negative). This was independently audited in [C3-144](C3-144-symmetric-norm-one-torus-target.md).

Take rational lambda>0,nu, set omega'=lambda omega+nu. Its trace and norm yield

    m'=lambda m+2nu,
    k'=lambda² k−3lambda m nu−3nu²,
    Delta'=3m'²+4k'=lambda² Delta.

For each t=a,b,c define t'=t/(lambda−nu t), assuming lambda−nu t>0. Then

    1+t omega=(1−nu t/lambda)(1+t' omega').

The multiplying factors are positive real, so the product-real condition is unchanged. Thus if m',k',a',b',c' are positive integers and satisfy the remaining normalized constraints, this is an exact transformation of complete-equation points. The new prime-like factors obey

    m't'+1 = (lambda (mt+1)+nu t)/(lambda−nu t).

The difference from mt+1 is nu t(2+mt)/(lambda−nu t), with sign nu. Therefore a strict descent in these factors requires nu<0. If nu=0, factors do not change; writing lambda=p/q reduced, t'=q t/p integral and original pairwise coprimality force p=1, while new canonical pairwise coprimality would force q=1, hence the trivial map. If nu>0, all factors increase.

## 2. Necessary squarepart for a descending integral transformation

Write lambda=p/q with p,q>0 integers, gcd(p,q)=1. Integer Delta' forces q²|Delta. Integer m' gives r0=2q nu=q m'−p m in Z. Multiplying k' by 4q², the integer numerator is

    4p² k−6p m r0−3r0².

If r0 is odd this numerator is odd and cannot be divisible by 4q². Thus r0 is even and nu=n/q with integer n. In the descending case write n=−r, r≥1. Then

    t'=q t/(p+r t)

positive integral requires p+r t|q t and p+r t≤q t. Put g_t=gcd(p,t)=gcd(p+r t,t). Since (p+r t)/g_t is coprime to t/g_t, it divides q, giving g_t≥r t/q. The original a,b,c are pairwise coprime, so the three integers g_a,g_b,g_c are pairwise coprime divisors of p. Consequently

    p ≥ g_a g_b g_c ≥ r³ abc/q³,    p ≤ (q−r)a < q a.

Combine to get q^4>r³bc≥bc. Let f_Delta be the positive squarepart root, so Delta/f_Delta² squarefree. Since q²|Delta, q|f_Delta. Therefore every descending integral affine-generator reparameterization necessarily requires

    f_Delta > (bc)^(1/4).

In particular no such descent exists on the squarefree-discriminant sector. The following uniform pruning shows that the much larger squarepart required for descent is power-sparse in the relevant hard boxes.

## 3. Uniform squarepart pruning for Delta=3m²+4k

Work on a dyadic tuple box a~A,b~B,c~C,m~M and 1≤k≪K=M/A. For any fixed F0≥1, the number of actual normalized tuples for which f_Delta≥F0 is

    <<_epsilon X^epsilon (M²/F0 + M^(5/3)).

Proof. Since Delta=3m²+4k and K≪M/A≤M, the integer Delta has size O(M²), so 1≤f≤O(M) for any f²|Delta. Dyadically enumerate f~F≥F0, seeking m~M, 1≤k≪K with

    3m² ≡ −4k mod f².

For fixed k,f the root count modulo f² is at most f^epsilon sqrt(gcd(f²,k)) up to a uniform constant. Here are the local details. At odd prime p≠3 with p^e||f, multiply by the inverse of 3. The standard roots of x²≡c mod p^(2e) number at most 2 p^min(e,floor(v_p(c)/2)) (zero if insufficient odd valuation); this is ≤2 sqrt(gcd(p^(2e),k)). At p=2 the coefficient 3 is a unit, and the square-root bound is at most 4 sqrt(gcd(2^(2e),4k)) ≤8 sqrt(gcd(2^(2e),k)). At p=3 with e≥1, necessarily 3|k. Divide the congruence by 3 to modulus 3^(2e−1), apply the odd-prime square-root bound to k/3, and lift back in at most three ways. This is bounded by a fixed constant times sqrt(gcd(3^(2e),k)). CRT absorbs the product of fixed per-prime factors into f^epsilon.

The average of the gcd factor is harmless:

    sum_{1≤k≪K} sqrt(gcd(f²,k))
       ≤ sum_{d|f²} sqrt(d) floor(O(K)/d)
       << K sum_{d|f²} d^(-1/2)
       <<_epsilon K f^epsilon.

For each root there are O(1+M/f²) choices of m. Summing f~F gives X^epsilon K(M/F+F) base pairs (m,k). For fixed (a,m,k), h=ak−m is determined, and the factor identity (hb−(am+1))(hc−(am+1))=(am+1)²+ah gives divisor-many positive b,c; nonpositive h are discarded. Thus multiplying A choices of a, using AK=M at the scale level, yields

    N_F <<_epsilon X^epsilon (M²/F+M F).

For large F use the complementary Pell-form count. Write d=Delta/f², so d is a positive integer ≤O(M²/F²). Fix k,d and solve

    (3m)²−3d f²=−12k.

If 3d is square, factor the difference of squares; there are divisor-many solutions for fixed nonzero k. Otherwise the algebraic integer 3m+f sqrt(3d) in the maximal order of the real quadratic field Q(sqrt(3d)) has fixed nonzero norm −12k. There are at most tau(12k)^O(1) integral ideals of norm 12k by prime ideal factorization (at most two prime ideals over a rational prime). For every principal such ideal, its generators differ by units. Both real embeddings of the allowed generators have magnitude polynomially bounded in X, and each is bounded below by a negative power of X because their product is the nonzero integer −12k. Every real quadratic nontrivial unit of absolute value >1 in the chosen embedding has absolute value at least the golden ratio: its integer trace is either u+1/u or u−1/u, up to sign, with norm ±1. Thus its powers in a polynomial-height embedding window number O(log X), uniformly in the field. There are X^epsilon allowed generators and hence pairs (m,f) per fixed k,d. Summing k,d and A divisor-many completions gives

    N_F <<_epsilon X^epsilon M³/F².

Combining the first bound for F≤M^(2/3) with the second for F≥M^(2/3), and absorbing the dyadic logarithm, proves the asserted M²/F0+M^(5/3) estimate. No squarefree, prime, or field-discriminant hypothesis was needed.

## 4. Consequence for affine-generator recurrences

In a dyadic box B,C, a successful decreasing affine-generator map requires f_Delta > (bc)^(1/4) ≳ (BC)^(1/4). Therefore the total actual tuples in that sector are

    <<_epsilon X^epsilon (M²/(BC)^(1/4) + M^(5/3)).

In the original power-critical T35 box A=T⁴,B=C=T⁵,M=T⁷ the exponents are 23/2=11.5 and 35/3≈11.666, strictly below 12. In the balanced endpoint T21 scales A=B=C=T³,M=T⁴ the exponents are 13/2=6.5 and 20/3≈6.666, strictly below 7, so the strict bound persists in a sufficiently small fixed logarithmic neighborhood, including the adjacent genuinely live near-balanced region.

Thus after deleting a power-sparse sector, the natural affine change of the quadratic generator (and the induced fractional-linear change t→t/(lambda−nu t)) cannot decrease height while retaining integral normalized points. This is an exact negative result about that family, not about arbitrary torus birational maps, nonintegral correspondences, or a proof of the remaining incidence estimate.
