# Actual central-h autocorrelation, ALL mutual gcds: grouped multiplicative-conductor signed deletion

January 2, 2027. Independently internally audited working result synthesising the independently reviewed q-only distinct-pair autocorrelation repair (C3-469) with grouped character-family averaging (C3-455). Unlike the previous selected r=1 smooth positive t enlargement, here we keep the EXACT modulated autocorrelation weight on the weak q-only difference data for every mutual gcd. We do not prove the remaining high multiplicative-conductor signed mean or the endpoint.

## 1. Exact completed cross term and the zero-coordinate exceptions

Use the true q-only window W_a with fixed smooth nonnegative compact w>=1 on [1,2]. Let P_q denote its positive ordered DISTINCT pair sum over true b,c and enlarged a-labels (each a<q, coprime to q) with any further individual physical masks independent of the Fourier indices. By the reviewed direct light-fibre reduction, P_q≪X^ε X^(2/3)/Q would suffice for the direct pair target. Expand BOTH full smooth Fourier series with conjugation in the second. Put Δ=h1−h2 and complete the central harmonic h=h2 over ALL integers. As established in C3-469, the exact identity is

  P_q = Σ_{Δ∈Z} C_Δ,
  C_Δ = Σ_{b,c,a1≠a2} (M/q) e_q(Δ r_{a1})
                      Σ_{ℓ∈Z} F_ξ((r_{a1}−r_{a2}+ℓ q)/M),
  ξ=Δ M/q,   F_ξ=(w(x)e(−ξ x))*w_tilde(x),    w_tilde(x)=w(−x).     (1)

This is an identity including the Fourier coordinate cases h1=0 or h2=0. The fixed Δ bounds of C3-469 already give the low completed band |Δ|≲J, J=X^(2/3)/(A² M²), at the direct pair target, including Δ=0. Thus bounding the signed COMPLETED far mean Σ_{|Δ|>cJ} C_Δ at the endpoint is another exact sufficient formulation; it does not need the subtraction of zero-coordinate exceptions or self-absorption separately. It may be used instead of the both-h-nonzero residual, not added twice.

For clarity, if comparing to the C3-469 cross term with both h nonzero, the completed far term differs by the zero/nonzero-coordinate exception terms for these Δ. Their total over all Δ≠0 is exactly the previously specified P_{0*}, with lower bound P_{0*}>=−2 P_{00} because the q-only window is nonnegative. The exceptions on the small Δ band have total absolute value O(X^ε J A² M²/Q), as in its reviewed proof. Hence the original both-h-nonzero far signed sum is bounded ABOVE by the completed far sum plus an admissible O(X^ε X^(2/3)/Q). We make no unsupported claim that the absolute value of an arbitrary far zero-coordinate subseries itself is small. Working with (1) bypasses this correction entirely.

The modulated autocorrelation weight is genuinely smooth with uniform decay: for every fixed k,N,
  sup_x |∂_x^k F_ξ(x)| ≪_{k,N} (1+|ξ|)^(-N).
Indeed F_ξ(x)=∫ w(y) w_tilde(x−y) e(−ξ y)dy, whose y integrations by parts have fixed compact support and uniformly bounded mixed derivatives. The support in x is contained in the fixed compact support of F_0 for every ξ. This gives both exact compact difference support and rapid decay in Δ/H, H=Q/M, with H>1.

## 2. Weak q-only gcd normalization and the exact phase substitution

In (1) set d_m=−(r_{a1}−r_{a2}+ℓ q); then d_m≡a1bar_q−a2bar_q mod q and |d_m|≲M on support. Unlike the full-equation difference count, we use ONLY the weak q condition

  t=(a1a2 d_m+a1−a2)/q ≠0,     |t|≲T=A² M/Q,
  q t≡a1−a2 mod a1a2.

There is no artificial r|d_m or full a1a2r modulus. Distinct a_i<q ensure d_m≠0 and then t≠0. For fixed a1,a2,q, this is a bijection between the d_m progression in (1) and integer t satisfying the weak congruence, with the exact compact weight
  F_ξ(−(q t−a1+a2)/(a1 a2 M)).
The sign is retained (F_ξ need not be even). No positive t enlargement is required for this argument.

Fix r=gcd(a1,a2), a1=r R,a2=r P with (R,P)=1, and put g=gcd(r,R−P). Then the exact gcd is gcd(t,a1a2)=r g, since q is a unit at a1a2. Define

  t=r g u,    Λ=a1a2/(r g),    d0=(R−P)/g.

The congruence is equivalent to q u≡d0 mod Λ with u a unit, d0 a unit modulo Λ, u≠0 and |u|≲T/(r g). Also a1/g divides Λ.

The outer phase in (1) reciprocates exactly:
  e_q(Δ r_{a1}) =
     e_{a1}(Δ qbar_{a1}) e_s(−Δ overline(b²)_s)
                           e(−Δ/(a1 q)−Δ/(s q)).
For Δ≠0 write Δ=σ(g j+δ), σ=±1, j>=0, 0<=δ<g, and (j,δ)≠(0,0). On the true weak congruence we have
  qbar_(a1/g) ≡ u d0bar_(a1/g).
Consequently the exact local phase factor becomes
  e_{a1}(Δ qbar_{a1})
    = e_{a1}(σ δ qbar_{a1}) · e_{a1/g}(σ j u d0bar_(a1/g)).   (2)
The first factor depends on the actual q,δ but NOT u. The second is a genuine linear signed u phase. The decomposition by g makes this exact even when a1 does not divide Λ; one cannot directly substitute qbar_{a1}=u d0bar_{a1} in that case.

Expand the exact weak congruence q u≡d0 by characters mod Λ, AFTER the on-support substitution (2). The multiplicative orthogonality identity keeps the unit mask on u. Group all characters of exact primitive conductor f|Λ with f<=D before absolute values; the family identity is

  Σ_{cond χ=f} χ(q u) overline(χ(d0))
     = Σ_{e|f} μ(f/e) φ(e) 1_{q u≡d0 mod e}                  (3)

on units. With Möbius inversion of the u-unit mask, each term restricts u to one progression, or is empty, with step λ=lcm(e,j0), j0|Λ; its starting point can depend on the actual q. The normalization is exactly 1/φ(Λ). There are divisor-many f,e,j0, and φ(e)<=D. The other true row factors and the real reciprocal corrections are retained before absolute values and never treated as independent random coefficients.

## 3. Exact weighted Δ average in each u progression

For any fixed a1,a2,q,Δ, the u amplitude is the exact F_ξ from §1 at an affine argument of slope O(r g/T). Its compact support length is O(S), S=T/(r g). On a progression of step λ it has length U≲1+S/λ, and total variation ≪_N (1+|Δ|/H)^(-N), including the endpoint or t=0 exclusions. This follows from the derivative estimate of §1 and the support length S, not an independent bounded-weight substitution. One-dimensional summation by parts therefore bounds the exact signed progression sum from (2) by

  ≪_N (1+|Δ|/H)^(-N) min(U, ||j ω/R_*||^(-1)),
  R_*=(a1/g)/gcd(λ,a1/g),      (ω,R_*)=1.                 (4)

At resonance the minimum is U. The initial phase from the starting point has unit modulus. The same holds for either sign σ.

For any prefix 0<|Δ|<=N0, N0>=1, treat j=0 and j>=1 separately. For j>=1 there are at most g possible δ and j<=N0/g. On nonzero j, exact resonances are nonzero multiples of R_* and occur O(N0/(g R_*)) times, without an added one. The nonresonant reciprocal-distance sum over a period is O(R_* log X). Counting repetitions and dividing by N0, the contribution of j>=1 (without the rapid Δ decay) is at most
  O((1+g R_*/N0+U/R_*) log X)
  ≪_ε X^ε(1+A/N0+T/(r A)).
Indeed g R_*<=a1≈A and λ R_*>=a1/g, so U/R_*≲1+S/(a1/g)=1+T/(r A). If N0<g there are no j>=1 at all, consistent with this estimate.

For j=0 (central Δ residues) there are at most min(g−1,N0) possible nonzero δ, no signed u oscillation from (2). Their contribution after division by N0 is at most
  min(1,g/N0) U ≲ 1+g S/N0 <= 1+T/(r N0).
This central term is accounted for explicitly; we do NOT assume Δ≠0 implies j≠0. Notice it costs T/(rH), not an uncontrolled loss gT/H.

Use the scalar M/q≈1/H in (1), and sum dyadic prefixes N0≈2^k H with rapid decay (1+|Δ|/H)^(-N) from (4). The resulting normalized absolute Δ average of each exact signed u progression sum is

  ≪_ε X^ε (1+A/H+T/(r A)+T/(r H))
  ≪_ε X^ε (1+β+β²/r),   β=AM/Q.                         (5)

All prefixes with Δ of either sign and any additional scalar mask |Δ|>J are covered because absolute values are taken only after the u progression sum. The q-dependent smooth weight and the actual s-phase stay inside per-row expressions until this point. This is not an arbitrary two-frequency Fourier mask; it is the exact central-h-completed formula (1).

## 4. Average the missing-period gcd and count all low conductor families

For each fixed a1,a2 and physical row b,c, group all primitive characters of modulus Λ with conductor f<=D. By (3),(5), the divisor-many f,e,j0 sum costs at most D times (5), with exact normalization 1/φ(Λ). Count O(Q) possible true physical rows (arbitrary further individual masks only reduce this), not an artificial independent q,s rectangle. Thus the aggregate absolute contribution for fixed a1,a2 is
  ≪_ε X^ε [Q/Λ] D (1+β+β²/r)
  ≍ X^ε (Q r g/A²) D (1+β+β²/r).

The factor g=(r,R−P) is essential; we must average it rather than cancel it by a false unit assumption. For fixed exact r, both R,P lie in [A/r,2A/r), are distinct, and satisfy
  Σ_{R≠P} gcd(r,R−P)
   = Σ_{d|r} φ(d) # {R≠P : R≡P mod d}
   ≪ (A/r)² Σ_{d|r} φ(d)/d
   ≪_ε X^ε A²/r².                                    (6)
There is no +1 per residue count: for each fixed R, the other distinct P with d|(P−R) number O(A/(r d)); if d exceeds the interval length there are none. Dropping (R,P)=1 only enlarges the sum in (6).

Apply (6) to the weighted a-pair count and sum r. The total of ALL these low multiplicative-conductor families in the exact completed cross mean (1), Δ≠0, is

  ≪_ε X^ε Q D Σ_r [1/r + β/r + β²/r²]
  ≪_ε X^ε Q D (1+β+β²).                              (7)

No summand has been treated as a product of independent t and q samples; the q unit mask, weak full difference period, modulated support and true row phase were retained. The only grouping is the exact complete conductor family (3).

Consequently this selected low conductor collection is admissible at the uniformly sufficient direct pair target whenever

  D ≲ X^(2/3) / [ Q(Q+AM+A² M²/Q) ].                    (8)

The principal family d=1 fits on every surviving box, because separately Q²≲X^(2/3), AMQ≲X^(2/3) and A²M²≲X^(2/3). At the cap X=Z^99, Q=Z^32, AM=Z^31, β=Z^−1; cutoff (8) has exponent 2, as in the earlier r=1 grouped estimate. Unlike that result, this handles all mutual gcds, the EXACT central-h autocorrelation weight and the true weak q-only period, without inserting the stronger full pair modulus. It can be used on the far band |Δ|>cJ after the low harmonic-difference deletion (1).

The remaining signed mean is the exact completed far-Δ sum, with only higher primitive character families of the varying weak modulus Λ (after substitution (2)), together with the true shared inverse-square phase and physical row data. Neither (7) nor the earlier low harmonic band estimates bound that high residue. This is a synthesis of two reviewed local/sector reductions, not the direct endpoint. Independent internal mathematical audit completed: §§1–4 FULL PASS.


This proof uses exact central-h weight and weak q-only period; for subsequent combined raw pruning with all mutual gcds use the weak r-dependent difference count, not the stronger full-equation period. No human peer review or complete endpoint proof.
