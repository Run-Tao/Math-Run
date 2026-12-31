# Symmetric norm-one torus, ideal pairings, and positive binary forms

Independently AI-cross-audited mathematical record, 31 December 2026. Exact recasting of the complete equation, not a separate counting theorem. Several of the norm identities are equivalent to those already used in C3-60 and C3-104. No originality or priority of the algebra is claimed.

## 1. Product-real / triangle-angle form

Fix positive m,k, put D=m²+k, Delta=3m²+4k>0, and let
omega=(m+i sqrt(Delta))/2. Then omega is an algebraic integer with trace m, norm D and relations

    omega²=m omega−D,
    omega³=−k omega−mD.

Write A_t=1+t omega for positive integer t. If e_1=a+b+c, e_2=ab+bc+ca, e_3=abc, direct expansion gives

    A_a A_b A_c
      =1−D(e_2+m e_3)+(e_1+m e_2−k e_3)omega.

Thus the complete normalized equation k e_3=m e_2+e_1 is equivalent to the product A_a A_b A_c being real; it is then the negative integer 1−D(e_2+m e_3). Equivalently the three norm-one elements A_t/conjugate(A_t), t=a,b,c, have product one. Since each argument of A_t lies strictly between 0 and pi/2, the real negative product gives the exact angle equation

    arg(A_a)+arg(A_b)+arg(A_c)=pi.

Conversely this angle equation is equivalent to the complete equation with positive a,b,c. Pairwise coprimality, ordering, and prime factors remain additional constraints. The triangle angles, rather than a formal periodic mutation, give a geometrically clear fixed-(m,k) incidence target.

## 2. Edge factors and positive forms

Define U_ab=abk−m(a+b)−1, and similarly U_ac,U_bc. The complete equation rearranges to c U_ab=L_ab where L_ab=mab+a+b>0. Also U_ab(1+mc)=Dab−1. Hence

    A_a A_b=−U_ab conjugate(A_c).

Applying the cyclic identities yields

    Norm(A_a)=D a²+ma+1=U_ab U_ac,

and similarly at b,c. The same norm is (am+1)²+a(ak−m), and U_ab=(ak−m)b−(am+1). Thus it is exactly the first norm P and its factorization in C3-104, merely viewed with (m,k) fixed instead of (a,k). C3-60 uses the corresponding positive Gram matrix with determinant ah; the form and discriminant interlock with the symmetric cubic chart. The explicit torus product is a useful unifying representation but is not asserted to be new relative to all earlier literature.

Completing the square gives

    (2D a+m)²−4D U_ab U_ac=−Delta.

Thus [U_ab,2Da+m,D U_ac] is a positive definite integral binary quadratic form of discriminant −Delta (not necessarily primitive). Moreover U_ab and U_ac are congruent to −(am+1) modulo h=ak−m, and because their product is (am+1)²+ah with gcd(am+1,h)=1, either congruence and product imply the other. This is a class-group/form representation with additional strong congruence conditions and the short coordinate ranges of the original problem. Classical class number or form-reduction bounds alone do not give the requisite average saving.

## 3. Prime-ideal incidence and its scope

Work in the maximal order of K=Q(sqrt(−Delta)); omega is integral. An ideal divisor common to A_t and its conjugate divides t(omega−conjugate(omega)), and any ideal divisor of A_t is coprime to the rational integer t because A_t=1+t omega. Thus common prime ideals are supported on rational primes dividing Delta. For a rational prime p not dividing Delta, a prime factor of Norm(A_t) must split: an inert prime ideal equals its conjugate and would violate this coprimality. At split p, A_t has at most one of the two conjugate prime ideals. The rational product condition forces the sum of the three valuations in one orientation to equal the sum in the other.

The factor identity A_a A_b=−U_ab conjugate(A_c) makes the pairing exact. Away from Delta, at a split prime there can be one nonzero orientation on one vertex and the opposite orientation on the other one or two; the associated edge valuations are precisely the transferred amounts. In particular such a prime cannot divide all three U_ab,U_ac,U_bc. These ideal supports are not fixed in advance, so a standard fixed-S unit finiteness theorem is inapplicable.

Some useful gcd constraints are even elementary and include the primes dividing Delta. Since U_ab divides Dab−1, any common divisor g of U_ab and U_ac is coprime to Da and divides b−c (subtract Dab−1 and Dac−1). Similarly for the other edge pairs. If g divides all three edges, then a,b,c≡r mod g with r a unit, Dr²≡1, and mr²+2r≡0 since g|L_ab. Thus mr≡−2, and multiplying Delta=4D−m² by r² shows g|Delta. Also a common ideal divisor of A_a and conjugate(A_b) divides b A_a+a conjugate(A_b)=L_ab. These are exact manifestations of the norm-gcd incidence already studied in prior C3 analyses; no sparse-sector theorem follows without quantitative counting.

## 4. Endpoint target, not a solution

For fixed m,k, a solution is a multiplicative triple of Möbius images A_t/conjugate(A_t), t in the three short positive integer intervals, with product one. Each a currently allows divisor-many b,c from Norm(A_a)=U_ab U_ac. Summing this trivial bound over m~M,k≪K=M/A gives the old scale AMK=M², which is insufficient on the hard boxes. An actual new theorem would need to save on the eligibility of a's (or on the average over m,k), not merely re-factor the same norm.

One sufficient averaged statement for this chart is that the sum of actual multiplicative-triple incidences over m~M and k≪K is O_epsilon(M(ABC)^(1/3) X^epsilon). Equivalently the average per fixed (m,k) would be O_epsilon((ABC)^(1/3)/K · X^epsilon) in the regime where such a per-pair formulation is useful. This matches the imbalance-sensitive divisor target by the exact volume bound. Neither the torus identity, its prime-ideal pairing, nor positive binary-form reduction establishes this estimate.

Potential approaches must address the sparse congruence coupling or a new average estimate for these torus points, rather than interpreting them as fixed-S units, assuming random prime splitting, or claiming formal angle addition alone contracts heights.

The [symbolic Lean verification](C3NormTorus.lean) proves the cubic expansion in the quadratic-algebra pair representation and the two edge-factor coefficient identities for universally quantified integers; Lean 4.19.0 compiled both declarations successfully. It does not formalize the ideal-theoretic estimate or any unproved average bound.
