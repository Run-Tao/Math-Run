# C3-303: Fourth-digit torus h-center additive energy, including all primes

January 1, 2027. This estimate complements the full torus pair energy. It bounds additive collisions of the actual short h-center list in the separated fourth-digit representation of C3-295. It is not an estimate of the intersection of the pair-output set with the h-center list, and does not prove an endpoint count.

## 1. A universal fixed-denominator reduction

Let a~A and k~K be positive integers; put D=1+a²k. Use h in a positive integer interval I of length O(H), all its magnitudes O(H), where H≈AM/B and J=H/A≈M/B. In the adjacent boxes H≈aJ up to constants, J≥1 and H²=o(a³) (equivalently J²=o(a)). All numbers have polynomial height in X. We can restrict to even h if a is even, but the energy upper bound below simply allows all h.

The center in the fourth-digit separation of C3-295 is

    v_k(h)=Λ(h/(D−a h))  mod a⁴.

The universal L_5 truncation there applies at every prime dividing a. In particular, with U_h=D−a h, both D and U_h are local units at such primes; v_k(h) is represented by L_5(h/U_h). Define the rational polynomial

    W(h)=h+a h²/2−a³h⁴/4,   C=60.

We claim that every additive collision of v_k modulo a⁴ implies the necessary congruence

    C[W(h1)+W(h2)−W(h3)−W(h4)]≡0 mod a⁴.                    (1)

This includes a divisible by 2, 3 or 5; the fixed denominator factor C is intentional. For proof, the explicit L_5 polynomial of C3-295 gives

    D L_5(h/U_h)
      =D h/U_h − a h²/(2 U_h²)
       +a²(1−D)h³/(3D U_h³)
       +a³(2D−1)h⁴/(4D² U_h⁴)
       +a⁴(D²−3D+1)h⁵/(5D³ U_h⁵).

Expand formally in the indeterminate a over Q[k,h]. Through degree 3, the first term equals h+a h²+a² h³+a³(h⁴−k h²); the second equals −a h²/2−a²h³+a³(−3h⁴/2+k h²); the third begins at degree 4; the fourth equals a³h⁴/4 through degree 3; the fifth begins at degree 4. Thus the sum through degree 3 is exactly W(h). The polynomial

    60 D⁴ U_h⁵ [D L_5(h/U_h)−W(h)]

has integer coefficients in a,k,h and is divisible by a⁴, as its coefficients of the first four a powers vanish over Q. All remaining denominators D and U_h are units at the primes in question. Therefore C D L_5(h/U_h)≡C W(h) mod a⁴ there, proving (1) primewise and then over the whole modulus. This is only a necessary congruence, so it is safe for an upper bound. For gcd(a,30)=1 the factor C is a unit and the simpler equality D v_k(h)≡W(h) mod a⁴ is indeed equivalent. No small-prime equivalence is claimed after removing C, and no new isometry is required.

## 2. Exact collision parameterization with the fixed denominator loss

Define pair sums and products

    S=h1+h2, S'=h3+h4, P=h1 h2, P'=h3 h4,
    ΔQ4=h1⁴+h2⁴−h3⁴−h4⁴.

Since Q2=S²−2P and Q4=S⁴−4S²P+2P², (1) first forces

    C(S−S')=a m, m∈Z, |m|≪J.                                  (2)

Implied constants may depend on the fixed C. The full congruence, after dividing by a and multiplying by 2, reads

    2m+a m(S+S')−2C(P−P')−(C a²/2)ΔQ4 ≡0 mod a³.

In particular

    j=[2C(P−P')−2m−a m(S+S')]/a² ∈ Z,   |j|≪J²,                (3)
    2C(P−P')≡2m mod a,
    j≡−C ΔQ4/2 mod a.                                          (4)

Every displayed half has integral meaning because C is divisible by 4, and (2) ensures the required cancellation in the preceding equality.

If m=0 then S=S'. Before multiplying by 2, the congruence is

    −C(P−P')−(C a²/4)ΔQ4≡0 mod a³.

It implies a²|C(P−P'). The exact identity with S=S' gives ΔQ4=(P−P')[-4S²+2(P+P')], so a²|C ΔQ4. Multiplying the preceding congruence by 4 now forces a³|4C(P−P'). Since H²=o(a³) and C is fixed, P=P' for sufficiently large hard boxes. The unordered h pairs coincide. These diagonal tuples cost O(H²), with bounded boxes absorbed into the constants.

Now take m≠0. From (2) and the quartic identity,

    C ΔQ4≡C(P−P')[-4S²+2(P+P')] mod a.

Use the two relations (4), multiplying the latter by 4 and then C. This gives the necessary linear congruence

    8 C m P ≡ 8 C m S²+4m²−4 C j mod a.                         (5)

For orientation, when C=1 and a is coprime to 30, this reduces to j≡2mS²−2mP+m² mod a; indeed ΔQ4≡−4mS²+4mP−2m². The scaled form (5) avoids inverting the small constants.

## 3. Weighted square-root count, all primes

Fix a,S,m≠0 in the indicated ranges, and put g=gcd(8 C m,a), a0=a/g. Here gcd(8 C m/g,a0)=1. Solvability of (5) requires g|4(Cj−m²), so allowed j lie in one progression modulo g/gcd(g,4C) (or there are none). In |j|≪J² this progression has O(1+J²/g) values, with C fixed. Since g≤8C|m|≪J, this is O(J²/g).

For each allowed j, the product P modulo a0 is determined by (5) after division by g. As j runs over its progression, P advances by a fixed residue whose gcd with a0 is bounded by 4C: its step is a unit times 4C/gcd(g,4C). Accordingly the discriminant S²−4P advances with gcd at most 16C relative to a0.

The coordinate h1 satisfies h1²−S h1+P≡0 mod a0. For any modulus, the number of its roots is at most

    X^ε sqrt(gcd(S²−4P,a0))

up to an absolute constant. To see this including 2, map each root x mod a0 to 2x−S modulo 4a0, using a canonical representative of x. It solves the square congruence modulo 4a0. The classical elementary prime-power square-root count gives at most 4·2^{ω(4a0)} sqrt(gcd(S²−4P,4a0)) roots, which is bounded by the displayed estimate since the additional gcd factor is at most 4. This applies also when the discriminant is zero and a0=1.

In the allowed j progression, let L=O(J²/g) denote its number of possible terms. For each d|a0 the number of terms with d dividing the discriminant is O_C(L/d+1), since its step has gcd with a0 bounded by the fixed constant 16C. Expanding sqrt(gcd(discriminant,a0)) by the positive divisor majorant Σ_{d|gcd} sqrt(d) gives

    Σ_{allowed j} sqrt(gcd(S²−4P,a0))
       ≪_ε X^ε (J²/g+sqrt(a/g)).                                (6)

The terms O_C(1) in the progression count are essential; they are absorbed by the second summand. Each residue h1 mod a0 has O(1+H/a0)=O(Jg) lifts in the h interval. The value h2=S−h1 is then fixed, hence so is the integer product P=h1h2. Equation (3) determines P' uniquely, and (2) determines S' uniquely if integral. There are at most two ordered integer pairs (h3,h4) with that sum and product. Thus the number of collision tuples for this fixed S,m is at most

    X^ε Jg (J²/g+sqrt(a/g)) = X^ε (J³+J sqrt(a g)).               (7)

There are O(H)=O(aJ) possible S. For the nonzero m range, g≤8C gcd(m,a), and the usual divisor expansion gives

    Σ_{0<|m|≪J} sqrt(gcd(m,a))
       ≤ Σ_{d|a,d≪J} sqrt(d) O(J/d) ≪ X^ε J.

The nonzero restriction on m ensures that the multiples count O(J/d) has no extra term when d>J. Summing (7), and adding the diagonal m=0 tuples, proves

    E_h(a,k) := #{h1,h2,h3,h4∈I: v_k(h1)+v_k(h2)=v_k(h3)+v_k(h4) mod a⁴}
       ≪_ε X^ε [H²+a J⁵+a^(3/2) J³].                           (8)

This is an upper bound even allowing all h at even a; imposing the true parity only decreases the positive collision count. In particular no conductor/gcd(a,30) mask is needed. All constants in the fixed-denominator loss are absolute; no growing coefficients are hidden in C.

## 4. Adjacent scales and exact limit

Let X=T²¹, A=T^(3−δ), B=T³, M=T^(4+δ/3), K=M/A, H=Mρ with ρ=A/B=T^(−δ), J=M/B, 0≤δ≤.1. Then H²=o(a³) uniformly. The second term in (8) is A J⁵=M² exactly in exponent; H²≤M²; and A^(3/2)J³=T^(7.5−δ/2)≪M². Thus

    E_h(a,k) ≪_ε X^ε M² = X^ε H² ρ^(−2),
    Σ_{a~A,k~K} E_h(a,k) ≪_ε X^ε M³.

At δ=0 this is diagonal-scale center additive energy; at positive δ the factor ρ^(−2) is explicit. It complements the independently derived full pair-output energy but does not transfer to the generic short-center intersection. In particular small energies of two sets alone do not exclude a large intersection of their pair-sum support with the actual h list. The additional mixed signed mean is not proved here.

This is modular additive energy of the torus coordinate, not the count of actual exact core solutions and not the ordinary real additive energy of h. No global C3 exponent or endpoint claim.

## Independent audit

The geometry reviewer independently passed the corrected all-prime proof, denominator clearing, scaled congruence, progression, quadratic roots (including at 2), gcd averaging, lifts, and adjacent scale. The coordinator independently checked the same proof. The all-prime bound is a center-set energy estimate only; no mixed intersection estimate, global bound, or external human review is claimed.
