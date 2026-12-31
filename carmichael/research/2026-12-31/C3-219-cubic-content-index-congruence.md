# A content/index sector for the real determinant cubic

Independently AI-audited restricted counting note, 31 December 2026. This supplements the small cubic-field-discriminant theorem of the real determinant cubic by exploiting its exact exhibited order index. It does not assume the cubic field itself has small discriminant. The conclusion only concerns large generator content with the stated gcd condition, not the generic primitive generator.

## 1. Setup and the index congruence

Use the hard near-Korselt dyadic scales a~A, b~B, c~C, A≲B≈C, k~K, m~K A, with weight 1/k. Let S=a+b+c, P=abc, Q=ab+bc+ca, E=kP−mQ and e=E−S. The real determinant cubic
    F(r)=P_h−H_0 r²−2r³,
    H_0=h_a+h_b+h_c, P_h=h_a h_b h_c, h_u=ku−m
has h's positive on the relevant near shells and H_0≈kB. In the irreducible case the monic polynomial of α=2r, r the positive real root, is
    α³+H_0 α²−4P_h=0.
It is totally real, degree three. Geometry's exact order construction proves
    2k | [O_L : Z[α]].
Consequently k² divides the polynomial discriminant of α.

Let d be the positive coordinate content of α in any integral basis of O_L, and write α=d γ with γ a primitive algebraic integer. All embeddings of α have magnitude O(R), R=K B; take a dyadic height scale Z for γ. Then d≲R/Z. Its characteristic and minimal polynomial is
    T³+H T²−n_γ
with H,n_γ integers, |H|≪Z, positive n_γ≪Z³, since the pairwise product coefficient vanishes on dividing the embeddings by d. The cubic is irreducible and totally real.

In this note restrict to gcd(k,6 m d)=1. Since disc(polynomial α)=d⁶ disc(polynomial γ), the exhibited index implies k² divides disc(polynomial γ). Also n_γ d³=4P_h. Modulo k one has h_a≡h_b≡h_c≡−m, so 4P_h≡−4m³ mod k and n_γ is a unit modulo k. The exact cubic discriminant identity
    disc(T³+H T²−n_γ)=n_γ(4H³−27 n_γ)
therefore implies
    n_γ ≡ 4 H³ / 27 (mod k²).
The inverse of 27 exists by the gcd hypothesis. This is a new useful congruence on the primitive generator polynomial.

For each fixed k~K and H, the number of n_γ in its height range is O(1+Z³/K²). There are O(Z) possible H, and each such irreducible polynomial determines at most three conjugate roots (and its field up to isomorphism); count all choices of positive embedding if necessary. Thus, including the weight 1/k and summing k~K, the number of possible primitive generator polynomial/embedding labels is
    ≪ X^epsilon Z(1+Z³/K²).
This estimate does not enumerate cubic fields separately.

## 2. Content multiples and reconstruction

On every retained near shell of the jointly stationary transfer, with |e|≤E_*, let
    η0=(1+E_*/B)/A.
The uniform real determinant root estimate from the reviewed cubic-field note gives |α^+−2m|≪η0, where α^+ is the positive embedding. Hence ||d γ^+||≪η0. The same elementary norm/continued-fraction argument as there applies to each γ:
for integer q≥1 the nonzero norm of qγ−nearest integer gives ||qγ^+||≫(q Z)^−2, uniformly in its cubic field. Choosing the last convergent denominator q≤R/Z and using the spacing in blocks of q integers gives
    #{d≲R/Z : ||d γ^+||≪η0}
       ≪ min(R/Z, η0 R/Z+sqrt(R Z)+1).
If η0≥1 the trivial bound suffices. All constants are uniform and no actual field cutoff is used.

For each fixed k,γ,d, the polynomial of α determines H_0 and P_h. Enumerating positive factor triples of P_h gives divisor-many h_a,h_b,h_c candidates. The relevant m is in one class modulo k, and the exact residual expression
    e(m)=[P_h−(m²+k)H_0−2m³−3mk]/k²
has derivative of magnitude ≫mB/k. Successive eligible m therefore differ in residual by ≫mB. On the retained hard near shells E_*≲X^ν B² with ν sufficiently small, E_*≪mB by a fixed power, so O(1) m occur; a,b,c follow by dividing h_i+m by k. This is the same reconstruction as in the reviewed cubic-field count. No primality/pairwise coprimality of a,b,c is used.

Restrict now to Z≤R^(1/3) γ0 with 0<γ0≤1 a fixed-power parameter. (The symbol γ0 is the cutoff, distinct from the algebraic integer γ.) Multiply the polynomial count by the multiplier count, use the second bound in the min, and sum dyadic Z. On occupied height ranges Z≥c>0 we can absorb the additive one. Since
    sqrt(R) Z^(3/2) ≤ R γ0^(3/2),
    sqrt(R) Z^(9/2)/K² ≤ (R²/K²) γ0^(9/2)=B² γ0^(9/2),
    Z³≤R γ0³,
we obtain the weighted near-shell estimate
    X^epsilon [R γ0^(3/2)+ B² γ0^(9/2)
              +η0 (R+B² γ0³)].
This applies in particular to content d≳R^(2/3)/γ0, up to fixed dyadic constants. The gcd(k,6md)=1 condition must be retained throughout; there is no assertion about generic large content without it.

## 3. Endpoint summation

Use the previously reviewed near residual tolerance E_*≪W B²/(b0 J0), with N≈K J0, endpoint relative width b0=1 away from the endpoint and b0 J0≳1 throughout. Restrict W≤X^ν for sufficiently small fixed ν; the rapidly decaying radial tails are negligible to any desired fixed power. Then E_*≲X^ν B² and the reconstruction conditions above hold on every retained shell.

The stationary prefactor (N/J) b0² W^(-D), summed over b0,W,J0, multiplies the terms independent of η0 by O(X^epsilon K) and the factor η0 by O(X^epsilon K(1+B/J)/A). Thus the signed contribution from this sector is at most
    X^epsilon K [R γ0^(3/2)+B² γ0^(9/2)
                 +(1+B/J)(R+B² γ0³)/A].
At balanced A=B=T³,K=T,J=T³,R=T⁴, take γ0=X^(-η) for any fixed η>0 in range (if the resulting height interval is empty, the count is zero). The formerly limiting B² K=T^7 term has the strict factor γ0^(9/2). The other terms have a fixed power margin. On the small adjacent ray A=T^(3−δ), B≈C=T³,K=T^(1+4δ/3),J=T^(3+δ/2), the same assertion holds for sufficiently small fixed δ relative to η; specifically the main B² K γ0^(9/2) is below the sufficient target T^(7−δ/6) as soon as the gamma saving in T powers exceeds δ/3. The remaining terms have room.

This is a complementary large-generator-content, gcd-restricted sector, independent of the cubic FIELD discriminant cutoff. It does not establish an average for generic primitive generators, nor a full near-Korselt count.


Independent audit: PASS of the exact index congruence, primitive polynomial count, continued-fraction multiplier bound, reconstruction, gcd restrictions and endpoint summation. External human peer review pending.
