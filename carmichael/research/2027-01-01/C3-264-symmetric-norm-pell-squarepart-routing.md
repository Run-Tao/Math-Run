# C3-264 — Symmetric norm: Pell and medium square-divisor deletion
1 January 2027. Actual arithmetic sectors only; no new asymptotic exponent. Internal coordinating check confirmed the norm and the positive squarefree Pell-bound argument. Independent review passed. No exact duplicate located by brief repository code search, which is not a literature/novelty certificate.

## Symmetric algebra

The exact full-k model is
    k a b c = m(ab+ac+bc)+a+b+c,
with a,b,c positive integers, a~A, b,c~B comparable, m~M, k~K=M/A. Restrict the actual application to the usual unit and positivity masks as necessary. Put
    p_ab=k a b−m(a+b)−1=(m a b+a+b)/c>0,
and similarly p_ac,p_bc. Define
    F(t)=(m²+k)t²+m t+1.
Then p_ab p_ac=F(a), and cyclically p_ab p_bc=F(b), p_ac p_bc=F(c). To see the first identity, write x=k a−m and T=a m+1. The full equation gives x b c=T(b+c)+a, hence
    (x b−T)(x c−T)=T²+a x=(m²+k)a²+m a+1.
The two factors are exactly p_ab,p_ac. Consequently F(a)F(b)F(c) is an integer square. For small ρ=A/B, a k>m and a k−m≈a m/B, so F(a) lies strictly between (ma+1)² and (ma+2)² in the usual hard boxes; no factorization approximation is used in the two counts below.

## Small squarefree kernel via Pell

Let d be the positive squarefree kernel of F(a), and write F(a)=d r² with r≥1. Then
    (2ma+1)²−d (2r)²=−(4k a²+3).
For fixed positive a,k,d, the right-hand side is a fixed nonzero integer of polynomial height. If d=1, this is an integer difference of squares and has divisor-many solutions. If d>1, d squarefree, use the full ring of integers of Q(√d). An algebraic integer α=(2ma+1)+2r√d has norm −(4k a²+3). Its principal integral ideal has absolute norm |4k a²+3|. The number of integral ideals of that norm is at most τ(|4k a²+3|)^2, uniformly in d: each rational prime has at most two prime ideal factors and their residue degrees are at least one. No principal ideal factorization algorithm or uniform class-number estimate is required. Two generators of the same principal ideal differ by a unit. Both real embedding magnitudes of α and their reciprocals are at most polynomial in X by the height bounds and the nonzero integer norm; consecutive absolute values of unit multiples are separated multiplicatively by the fundamental unit of the quadratic field, whose value is bounded below by an absolute constant >1 (e.g. via its integer trace and norm ±1). Thus at most O(log X) such generators per ideal lie in the allowed embedding-height window. This proves O(X^ε) possible m for fixed a,k,d. After fixing a,k,m, positivity and the identity (x b−T)(x c−T)=F(a)>0 recover only X^ε actual b,c by divisor count.

Summing over a,k,d gives
    # {actual incidences with sf(F(a))≤D} ≪ X^ε A K D ≈ X^ε M D.
Choosing D=Bρ^(1/3), ρ=A/B, makes this contribution endpoint-compatible. The analogous b or c kernel counts cost B K D, so their endpoint-compatible threshold is D≈Bρ^(4/3)=Aρ^(1/3).

## Medium square divisor via averaged discriminant compression

Suppose r² divides F(a) for a positive integer r in [R,U], all heights polynomial. Necessarily gcd(a,r)=1. For fixed a,k,r put D0=4k a²+3. For an odd prime p^e exactly dividing r, complete the square to obtain
    (2am+1)²≡−D0 mod p^(2e).
If v_p(D0)≥2e, the solutions have one residue class mod p^e. If v_p(D0)<2e, solutions require v_p(D0)=2j even, and there are at most two classes modulo p^(2e−j) (after factoring p^j and lifting the unit-root congruence). Thus for each odd prime choose local ℓ_p=p^min(e,j), where the all-vanishing case uses j=e. For p=2 dividing r, a is odd and the derivative of F(a) as a polynomial of m is a(2am+1), odd, so at most two simple residue classes lift; take ℓ_2=1. If any local class is absent there are no solutions. CRT gives at most 2^ω(r) classes modulo r²/ℓ for ℓ=prod ℓ_p, with ℓ odd, ℓ|r and ℓ²|D0. Consequently the number of m~M is
    ≪ X^ε (1+Mℓ/r²).
For fixed a,r, sum the possible compression lengths over k~K:
    Σ_k ℓ ≤ Σ_{odd l|r} l · #{k~K: l²|4ka²+3}
           ≪ Σ_{l|r} l(1+K/l²) ≪ X^ε(K+r).
Here l is odd and gcd(l,a)=1, so exactly one allowed residue class of k modulo l², and l=1 is harmless. This gives
    Σ_{a~A} Σ_{R≤r≤U} Σ_{k~K} #m
    ≪ X^ε A [K U + M K/R + M].
By the fixed-a,m,k divisor completion, it also bounds actual b,c with any square divisor in the specified range. All divisor and harmonic summation factors are subpower. No squarefree assumption on r is needed.

Take R=max(1,M/(Bρ^(1/3))) and U=Bρ^(1/3). Whenever R≤U, all three terms are ≪ X^ε M Bρ^(1/3), because AK≈M and A≤B up to constants. Thus actual points with some medium square divisor of F(a) at this threshold can be removed unconditionally at endpoint cost. On the historical T35 box, ρ=T^−1, M=T^7, B=T^5, these are R=T^(7/3), U=T^(14/3). On adjacent A=T^(3−δ), M=T^(4+δ/3), B=T³, ρ=T^−δ, they are R=T^(1+2δ/3), U=T^(3−δ/3).

## Scope

These two mechanisms constrain the norm kernel and interior square-divisor spectrum. They do not bound all F(a) whose square part has no divisor in [R,U], or whose squarefree kernel is above the small-kernel threshold. They do not establish a generic dual k triple incidence bound or a new global exponent. In particular the interval between medium-large square-divisor sizes and the very-large square part forced by a sufficiently small kernel can be nonempty; it must not be declared covered. The symmetric squarefree factors shared among F(a), F(b), F(c) may connect these two results to a separate large-sharing estimate only after verifying that that estimate uses this same norm and actual sector, with no missing ranges.
**Independent review:** Review14 and energy independently checked the symmetric norm identities, uniform quadratic ideal/unit count, prime-power compression and all endpoint scales; coordinating review passed. No human peer review or global proof.


## Improved symmetric discriminant average (extension)

For t in any dyadic label box of length L (t=a,b,c), keep the preceding m-root modulus compression. Define N_l=#{(t,k): t~L,k~K,gcd(t,l)=1,l²|4kt²+3} for odd l. Fix k instead of t. For p≠3 dividing l, k is a p-unit and the completed quadratic t²≡−3/(4k) has at most two simple roots modulo p^(2e). For p=3 dividing l, the unit condition on t and divisibility modulo 9 force v_3(k)=1; divide by 3 to obtain at most two simple unit roots modulo 3^(2e−1). This costs at most a factor three in residue count mod l². Therefore N_l≪X^ε K(1+L/l²). By switching the order of summation, the root-length part of the count is
    M Σ_{R≤r≤U} r^(−2) Σ_{l|r,l odd} l N_l
      ≪ X^ε(MK+MLK/R),
using ∑_{r≤U}σ(r)/r²≪1+log U and ∑_{r≥R}τ(r)/r²≪X^ε/R. The +1 term in the compressed root count costs LKU. Fixed t,k,m has divisor-many remaining labels by symmetry. Thus the improved symmetric medium-square divisor bound is
    ≪ X^ε(LKU+MLK/R+MK).
For L=A it improves the previous last term without changing the useful R,U thresholds. For L=B take R=max(1,Kρ^(−1/3)), U=Aρ^(1/3), and assume K≪Bρ^(1/3) and R≤U; all three costs are then within the actual endpoint budget M Bρ^(1/3). This handles the F(b),F(c) intermediate divisor sector as well. Independent review passed for this addendum.

**Addendum review:** Review14 independently checked the fixed-k discriminant average including p=3, its summation and b/c threshold; coordinating review passed. The global candidate remains unchanged.
