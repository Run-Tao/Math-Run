# Reduced-order k-frequency deletion after exact fourth-digit reduction

January 1, 2027. This is a restricted spectral estimate, not a whole-count or new global exponent. It starts from the lower mod-a² relaxation of C3-47/51 (all parity reconstruction independently reviewed in the preceding low-s-frequency note) and the exact fourth-digit integer-core equivalence of C3-295. The zero mode and old lower axes are not claimed as new. The point is to bound nonzero frequencies by their **reduced order**, even when their signed representatives are large, upon recombining the true high-k congruence.

## 1. Integer core and exact Fourier recombination

Use positive, pairwise-coprime normalized labels a,b,c, with a~A, b,c~B, A≤B; put s=b+c, q=bc, E=q+as, ρ=A/B. Write m~M, k~K=M/A and h=ak−m>0, so actual tuples satisfy h~H_h=AM/B and

    hE=(1+a²k)s+a.

All heights are polynomial in X. Enclose h and k in integer intervals of respective lengths O(H_h) and O(K), independent of the labels; allowing the extra points is an upper relaxation. Use the earlier endpoint-compatible C3-279 deletion to restrict actual labels to d_s=gcd(a,s)≤G, with G≈ρ^(−1/3). We retain this restriction on the whole relaxed Fourier sample, not just on its exact solutions. In particular gcd(a^j,s)≤d_s^j≤G^j for each fixed positive integer j.

Let R_a be the sample of b,c,h in these boxes with

    hE−s−a ≡ 0 mod a².

For even a the necessary even h parity is included (it also follows from the congruence). Then the integer z=(hE−s−a)/a² is defined on every R_a label. The mod-a^(2+j) core is precisely z≡k s mod a^j. With I_K the chosen integer k interval, D_K(x)=Σ_{k∈I_K} e(k x), the exact completed count at fixed a is

    N_a^(2+j) = a^(−j) Σ_{ℓ mod a^j} Σ_{(b,c,h)∈R_a} e_{a^j}(ℓ z) D_K(−ℓ s/a^j).       (1)

This is a regrouped finite sum with genuine modulus a^j, not independent lower and high-digit densities. At j=1 it is the mod-a³ relaxation; at j=2 it is the exact full core on the adjacent hard boxes, since

    |hE−(1+a²k)s−a| ≪ AMB = T^(10−2δ/3) = o(a⁴)

there, for 0≤δ≤.1. This uses only the integer numerator and does not need rational denominators. Its exact-equation scope is the enlarged boxes and retained labels; requiring m in the original box or primality can only reduce the nonnegative full count. The signed subseries below is not independently a count of original tuples.

The earlier all-parity mod-a² additive transform and Fourier estimate give, uniformly,

    |R_a| ≪ X^ε [B² H_h/a²+B sqrt(a)+B²/a+1],
    R_tot := Σ_{a~A}|R_a| ≪ X^ε (MB+A^(3/2)B+B²).                                  (2)

This is the same relaxed estimate recoverable from C3-47/51 lower axes; the restriction d_s≤G and pairwise coprimality only decrease its positive count.

## 2. Complete estimate for the subseries of nonzero small reduced orders

For a nonzero ℓ modulo a^j put d=a^j/gcd(ℓ,a^j)>1, so ℓ/a^j=p/d for a unit p modulo d. Fix one retained label (b,c,h). Set e0=gcd(d,s), d'=d/e0. If d'>1, the phase −p s/d ranges over nonzero unit residues divided by d', each with at most e0 preimages, because s/e0 is a unit modulo d'. The ordinary geometric-series bound therefore gives

    Σ_{ord(ℓ)=d} |D_K(−ℓs/a^j)|
       ≤ e0 Σ_{1≤r<d'} min(O(K), O(d'/min(r,d'−r)))
       ≪ d log(2d).

This is independent of the location of the k interval. If d'=1 instead, every phase is integral, and the sum is O(d K). In that case d|s, so d≤gcd(a^j,s)≤G^j and this is O(G^j K).

Now restrict (1) to 1<d≤V. Its absolute value is bounded by summing the preceding absolute k weights per retained label; the remaining e_{a^j}(ℓ z) has modulus 1. There are at most τ(a^j)=X^{o(1)} possible d, and all logarithms cost X^ε for fixed j. Hence the entire nonzero small-order aggregate is

    |Σ_{a~A} N_a^(2+j)[1<ord(ℓ)≤V]|
      ≪_ε X^ε ((V+K G^j)/A^j) R_tot_without_Xeps
      ≪_ε X^ε ((V+K G^j)/A^j)(MB+A^(3/2)B+B²).                                (3)

One can take the sum of the absolute subseries per a, or the absolute aggregate; (3) bounds both. The zero mode is separate and has size O(K Σ_a |R_a|/A^j); it is not included in (3).

## 3. Endpoint scale and exact complement

In adjacent hard boxes

    X=T²¹, A=T^(3−δ), B=T³, M=T^(4+δ/3),
    K=T^(1+4δ/3), ρ=T^(−δ), G≈ρ^(−1/3), 0≤δ≤.1.

The dominant term in (2) is A^(3/2)B=T^(7.5−1.5δ): it dominates MB=T^(7+δ/3) and B²=T⁶ throughout this δ range. For j=1 or 2 one can consequently choose

    V ≤ T^(3j−.5 + (1.5−j)δ), i.e.
    V_1 = T^(2.5+δ/2),    V_2 = T^(5.5−δ/2)

up to harmless constants. The KG^j term is much smaller at these choices. Both give (3) ≪_ε X^ε T⁷, the endpoint local count budget. They are strictly below a^j, with common ratio T^(−.5+1.5δ). The fourth-digit estimate thus deletes all such nonzero reduced-order terms in an exact Fourier representation, including composite-order modes that need not be small signed frequencies. Some of the j=1 and j=2 lower-order terms coincide with old C3-47/51 axes; in particular j=2 orders d|a are the mod-a³ sector, and for prime a the order-a² modes are all outside this cut. The generic d≫V_2, including full order a², is unproved. No cancellation or partition coverage for that complement is asserted.

## 4. Optional algebraic simplification of the torus phase

For gcd(a,30)=1, the C3-295 fifth-digit expansion at precision a⁴ gives, with t=inv_{a⁴}(b), v=inv_{a⁴}(c), the exact congruence

    H0 + k a²[h+a(t²+v²+h²)/2] ≡ 0 mod a⁴,
    H0=t+v−h−a(t²+v²+h²)/2+a³(t⁴+v⁴+h⁴)/4.

Its necessary mod-a² part gives h+a(t²+v²+h²)/2≡t+v mod a². Consequently the full congruence is exactly equivalent to

    H0 + k a²(t+v) ≡ 0 mod a⁴.

The converse uses the same mod-a² consequence of the simplified congruence. Thus k acts as a common frequency dilation on the two inverse phases, not as an independent rotating bilinear kernel. Summing k there yields a Dirichlet kernel in ν(t+v)/a²; bounding its absolute mean by harmonic sums does not solve the signed generic high-order correlation. Formula (3) used the original integer core instead, and is valid also at the small primes. No all-parity claim is made for this optional simplified expansion.

Provenance: C3-47/51 provide the earlier separability and lower-axis relaxed count; C3-295 supplies the exact fourth-digit core reformulation. The new limited use is regrouping the high-k integer congruence after the mod-a² conditioning, and its reduced-order Dirichlet bound (3) at j=2. This does not claim a new global bound or external literature novelty.

Independent arithmetic and review14 PASS, with coordinating check, for the exact conditional Fourier expansion, retained overlap, reduced-order geometric sum and both adjacent cutoffs. No full-order bound or global exponent improvement.
