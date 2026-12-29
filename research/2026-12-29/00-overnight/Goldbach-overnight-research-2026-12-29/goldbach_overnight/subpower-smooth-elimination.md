# Subpower cutoff removes all smooth-number tail interactions
2026-12-29: root derivation, based on alternative agent's independently audited subpower cutoff. This is a fixed-target absolute bound on one full arithmetic class under a different cutoff, not a bound on entire tail.

Set ℓ=loglog N, B=⌊exp(ℓ³)⌋, P_B(n)=−Σ_{d|n,d≤B}μ(d)log d, L=Λ−P_B. The alternative proof gives P_B*Λ=G+o(G), P_B*P_B=G+o(G), G=N𝔖(N), and

‖P_B‖²≪N(log B)^5=o(NlogN), ‖L‖²≪NlogN,

where ordinary ℓ² norms run over n≤N. The first two asymptotics and the crude P norm are proved separately in the subpower cutoff report; the L norm also uses ∑Λ²≪NlogN.

Write P⁺(n) for the largest prime factor, with P⁺(1)=1. For all fixed 0<c<1, put σ=1−c/ℓ²>3/4. The Rankin argument and multiplicativity yield

Σ_{n≤N,P⁺(n)≤B}τ(n)^2
≤ N^σ ∏_{p≤B}Σ_{k≥0}(k+1)^2 p^(−kσ).

The logarithm of this Euler product is at most CΣ_{p≤B}p^(−σ), since σ≥3/4. By Mertens' harmonic prime bound,

Σ_{p≤B}p^(−σ) ≤ B^(c/ℓ²) Σ_{p≤B}p^−1
≪ (log N)^c logℓ = o(log N/ℓ²).

Consequently the sum is ≪ N exp(−(c/2)log N/ℓ²). As |L(n)|≤log N + log B τ(n)≤2log N τ(n), its smooth contribution satisfies

Σ_{n≤N,P⁺(n)≤B}|L(n)|² ≪ N exp(−c'log N/ℓ²).

For any fixed A>0, Cauchy–Schwarz applied to the exact reflection n↦N−n now gives for ALL sufficiently large even N

Σ_{n+m=N,P⁺(n)≤B} |L(n)L(m)| ≪_A N(log N)^−A.

By symmetry, the same holds for pairs with either endpoint B-smooth. Thus the entire smooth-number class, which at finite square-root cutoffs dominated some observed negative tails, becomes negligibly small at an independently justified subpower cutoff. This is a genuine simplification, not extrapolation from the finite experiment at B≈√N.

## The remaining exact arithmetic structure

Numbers with no prime factor ≤B have P_B(n)=0, so L(n)=Λ(n); composite numbers of this rough class contribute zero unless they are prime powers. For a mixed n=ab, where a>1 consists of the full ≤B prime-power part of n and b>1 has all prime factors >B, Λ(n)=0 and P_B(n)=P_B(a) exactly, since any divisor ≤B must divide a. Hence L(n)=−P_B(a).

If a≤B, then the full divisor sum gives P_B(a)=Λ(a), so a mixed n contributes negative weight only when a is a prime power. If a>B, the sign is genuinely truncated and remains difficult. The supposed strategy of eliminating *all* negative contributions cannot work: the universal cutoff-sign theorem shows L⁻*L⁺≥(1−o(1))G still at this slow cutoff. The new reduction removes the completely smooth region, leaving mixed numbers (and true large-prime terms) as the principal arithmetic object. Quantitative signed correlations involving those mixed numbers, not the now-negligible smooth endpoints, remain missing.

## Removing arbitrarily large smooth parts, not only fully smooth n

For arbitrary fixed desired A>0, choose C_A sufficiently large and set

A0=B^(C_A loglog N)=exp(C_A ℓ^4+o(1)).

For mixed n with a=a(n)>A0 the energy is bounded by summing over the possible a and using at most N/a multiples:

Σ_{n≤N, mixed, a(n)>A0}|L(n)|²
≤ N(log B)^2 Σ_{a>A0, P⁺(a)≤B} τ(a)^2/a.

Apply Rankin at δ=1/log B. Since B^δ=e, the Euler factor bound above now gives
Σ_{a smooth} τ(a)^2/a^(1−δ) ≪ (log B)^C
with an absolute C. The tail acquires factor A0^(−δ)=exp(−C_A loglog N), i.e. (log N)^−C_A. Absorbing all powers of log B, this energy is smaller than N(log N)^−D for any desired fixed D by selecting C_A. Cauchy against the whole L energy ≪Nlog N then removes fixed-reflection partners at cost O_A(N(log N)^−A).

Strict prime-power endpoints likewise contribute only O(N^(1/2+o(1))) against sup |L|≤N^{o(1)}. The completely rough non-prime-power composite endpoints have L=0. Therefore, up to N(log N)^−A errors in the fixed-N signed tail convolution, it suffices to retain real large primes and mixed numbers a b, with 1<a≤exp(C_A ℓ^4), a B-smooth, b>1 B-rough, exact weight −P_B(a). This is an exact class simplification on the remaining subpower component, not a proof that its signed reflection correlations have the needed bound.

