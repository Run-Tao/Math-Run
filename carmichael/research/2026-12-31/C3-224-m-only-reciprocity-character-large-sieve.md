Independent AI cross-audit: passed (including induced characters, nonunit Fourier modes, conductor one and absolute summation). Root checked the reciprocity identity, divisor coefficient independence, character expansion and exponent balance. This is a partial upper estimate for a relaxation only.

# Reciprocity and multiplicative large sieve for the relaxed m-only count

Internal partial estimate, December 31, 2026. This gives a nontrivial generic upper bound for the relaxed m-only congruence, with no near-rational witness restriction, by reciprocity and a primitive-character large sieve. It is still larger than the desired endpoint count. It does not use k integrality or any primality of a,b,c,m.

Let a≈A, b,c≈B, m≈M be positive integers of polynomial height, pairwise coprime a,b,c, A≲B, M≪B². Write q=bc, s=b+c and suppose
    q | (am+1)s+a.
As in the m-only notes this is equivalent to m≡−a^(-1)−s^(-1) (mod q). For any fixed a,b,c, at most O(1) integers m in its short interval can meet that residue class (in the hard boxes at most one). We show
    N_m-only ≪_ε X^ε (AM + A^(1/2) B²).              (1)
At balance A=B=T³,M=T⁴ this gives T^(15/2+ε), as opposed to the required T^7. It improves the trivial T^9 relaxation and the simple absolute Dirichlet-witness scale T^8, but not the strongest global C3 estimate.

## 1. Exact reciprocity and Fourier reduction

Use the additive reciprocity identity
    a^(-1) mod q divided by q + q^(-1) mod a divided by a ≡1/(aq) (mod1),
and the analogous identity with s in place of a. There is no need for gcd(a,s)=1. Modulo s we have q=bc≡−b², so q^(-1)≡−b^(-2) (mod s). Consequently the congruence implies
    m/q ≡ q^(-1)/a − b^(-2)/s − 1/(a q) − 1/(s q) (mod1).
Thus every tuple lies in the fractional window
    || q^(-1)/a − b^(-2)/s || ≪ Δ,   Δ=M/B².
All inverses here are in their displayed denominator modulus. For modulus 1 use the usual convention of the zero residue; the hard ranges grow. The harmless reciprocal corrections are smaller than Δ.

Use a smooth nonnegative periodic majorant of this arc: periodize f(x/Δ) for fixed smooth compactly supported f≥1 on a sufficiently large fixed interval around zero. Its Fourier coefficients satisfy
    |c_λ|≪_D Δ(1+|λ|Δ)^(-D),   Σ_λ |c_λ|≪1.
The zero mode costs O(Δ A B²)=O(AM). Remote Fourier modes of superpolynomial index may be discarded at negligible cost by smooth decay. It suffices to bound uniformly, for nonzero polynomial-height integer λ,
    S_λ = Σ_{a≈A} Σ_{b,c≈B, pairwise gcd=1}
                 e(λ (bc)^(-1)/a − λ b^(-2)/(b+c)).
For this fixed λ define a sequence on n≈B²
    α_n=Σ_{bc=n, b,c≈B,(b,c)=1} e(−λ b^(-2)/(b+c)).
Then |α_n|≪τ(n)≪X^ε and the a-dependent coprimality is exactly (a,n)=1. In particular the sequence is independent of a. Consequently
    S_λ=Σ_{a≈A} Σ_{n≈B²,(a,n)=1} α_n e_a(λ n^(-1)).
The next estimate uses only this divisor-size bound; no false uniform assumption on the α phases is needed.

## 2. Gauss coefficients for induced characters, including nonunit λ

On the unit group modulo a, expand
    e_a(λ n^(-1))=(1/φ(a)) Σ_{χ mod a} G_a(χ,λ) χ(n),
where G_a(χ,λ)=Σ_{x mod a}^* χ(x)e_a(λ x). For a character χ induced from its primitive conductor d|a, write a=d r and χ^* for the primitive character mod d, extended by zero on nonunits. We claim
    |G_a(χ,λ)|/φ(a) ≪_ε X^ε gcd(r,|λ|)/(r sqrt(d)).
This also includes the principal conductor d=1 (primitive trivial character of modulus one).

Indeed express the condition (x,r)=1 by Möbius inversion, while χ^*(x) already enforces (x,d)=1. For k|r with gcd(k,d)=1 substitute x=k y; the corresponding complete sum has modulus a/k=d t, t=r/k. Split y into one class modulo d and its t lifts. The geometric sum over lifts vanishes unless t|λ; if nonzero, its factor is t times a primitive Gauss sum of modulus d, at additive frequency λ/t. Such a sum has magnitude at most sqrt(d), including nonunit additive frequency (where it is zero for a nontrivial primitive character) and d=1. If gcd(k,d)>1 the initial term is already zero. Thus
    |G_a(χ,λ)| ≤ sqrt(d) Σ_{t|r,t|λ} t
      ≪_ε X^ε sqrt(d) gcd(r,|λ|).
Using φ(a)^{-1}≪X^ε/a proves the claim. This is why λ is not required to be coprime to the modulus.

Similarly
    Σ_n α_n χ(n)
      =Σ_{l|r} μ(l) χ^*(l) Σ_{n'≈B²/l} α_{l n'} χ^*(n').
Terms with (l,d)>1 vanish automatically. The new sequence has squared L² norm O(X^ε B²/l); here l≤r≤O(A)≤O(B), so there is no short-empty interval issue.

## 3. Primitive-character large sieve

Fix r and l|r, and write D=A/r (up to fixed comparison constants) for the scale of d. Conductor d ranges over O(D) integers (with the occupied endpoint D bounded below by a positive constant). By Cauchy-Schwarz and the standard primitive multiplicative character large sieve,
    Σ_{d≈D} d^(-1/2) Σ_{χ^* primitive mod d}
          |Σ_{n'≈B²/l} α_{l n'} χ^*(n')|
      ≪_ε X^ε sqrt(D) (B/sqrt(l)) sqrt(D²+B²/l).
Indeed the first Cauchy factor has square at most Σ_{d≈D} φ(d)/d≪D. The second has square at most O((D²+B²/l) ||α_{l·}||₂²) from
    Σ_{d≤Q} (d/φ(d)) Σ_{χ^* primitive mod d}|Σ_{n≤N} a_n χ^*(n)|²
         ≪ (Q²+N) Σ|a_n|²,
since d/φ(d)≥1. The primitive d=1 sum is bounded directly by ordinary Cauchy if a convention of the large sieve omits it, giving the same expression.

Using the induced coefficient bound of Section 2, summing l|r, and expanding sqrt(D²+B²/l)≤D+B/sqrt(l), we obtain
    |S_λ| ≪_ε X^ε Σ_{r≤O(A)} [gcd(r,|λ|)/r]
                   [(A/r)^(3/2) B+(A/r)^(1/2) B²].
Divisor-many l and their factors are absorbable. Since λ≠0 has polynomial height,
    Σ_{r≥1} gcd(r,|λ|)/r^(3/2)
       ≤ Σ_{h|λ} h Σ_{h|r} r^(-3/2)
       ≪ Σ_{h|λ} h^(-1/2) ≪X^ε.
The r^(−5/2) variant is no larger. Hence
    |S_λ|≪_ε X^ε (A^(3/2) B + A^(1/2) B²)
            ≪_ε X^ε A^(1/2) B²
for A≲B. This treats actual composite moduli, nonprimitive characters, and every nonzero λ, not just prime or unit-frequency cases.

Summing λ with the absolutely summable majorant coefficients proves (1).

## 4. Missing cancellation

This method leaves only the B^(1/6) factor at the balanced m-only endpoint (A=B, M=B^(4/3)). The simple Cauchy bound for one primitive-character Fourier mode cannot improve its natural diagonal second-moment size B⁴: there are B² conductors/characters and B² product terms. Improving (1) therefore needs cancellation of the Gauss-character phase or an honest joint λ average. A sufficient joint target, at the balanced scales, would be to control the second moment of
    Σ_{1≤λ≲L} ν_λ χ(λ) Σ_{b,c≈B} χ̄(bc) e_{b+c}(−λ b^(-2)),
    L=B²/M=B^(2/3),
summed over primitive characters of modulus a≈B (with normalized smooth ν_λ), by O_ε(B^5 X^ε) for the main unit-frequency sector, with analogous treatment of the nonunit and induced sectors. The ordinary large sieve followed by absolute Cauchy in λ gives B⁴ L²=B^(16/3), larger by B^(1/3) in the second moment. Ordinary Pólya-Vinogradov on the λ sum at each b,c does not by itself improve this joint moment, since the coefficients of the remaining product character sum then depend on the character. No such mixed estimate is proved here.

Thus the m-only relaxation remains unproved at the endpoint; this note is a partial generic cancellation and a more focused analytic target, not an assertion of the desired AM bound.
