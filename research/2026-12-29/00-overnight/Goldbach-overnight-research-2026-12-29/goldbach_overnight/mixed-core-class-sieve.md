# Uniform signed mixed-core class expansions at a subpower cutoff
2026-12-29, root derivation; independent check requested. Scope: prime-only and mixed interactions in the actual tail. This does not evaluate the prime–prime term or prove Goldbach.

Let N be even, ℓ=loglog N, B=⌊exp(ℓ³)⌋, P_B the hard truncated von Mangoldt sum, L=Λ−P_B. The preceding subpower-smooth-elimination theorem, together with the arbitrary-log precision P*P and P*Λ estimates, permits the following at any desired fixed log accuracy. Put

A0=exp(C_A ℓ^4),

with a sufficiently large constant; let M_a(n) be 1 when n=a b, b>1, P⁻(b)>B, and zero otherwise, where 1<a≤A0 and a is B-smooth. Then the remaining mixed weight is

M(n)=−Σ_{a}P_B(a)M_a(n).

The cores a are disjoint because a is the exact full B-smooth component, not any arbitrary divisor. With V(n)=log n for primes n>B and 0 otherwise,

(L*L)(N)=(V*V)(N)+2(V*M)(N)+(M*M)(N)+O_A(N/log^A N).

Here strict prime powers were removed using their sparse support and the uniform subpolynomial weight bound. All completely smooth n and mixed n with core>a0 have already been removed by Rankin and Cauchy. We now evaluate the last two terms on *arbitrary core subfamilies*, i.e. we can choose the subset after choosing N. This is a partial controlled classification, not a positivity result.

## Elementary small-prime sieve and uniform accuracy

We need no deep fundamental lemma for these subpower parameters. Let m=⌈ℓ⌉ (adjust parity as needed); Bonferroni truncations of inclusion–exclusion at m and m+1 bound the exact count of indices avoiding all bad residue classes at primes p≤B. Let g_p be their fractional density in the reference main term, with 0≤g_p≤2/p except at p=2 where g_p≤1/2 after excluding a fully forbidden local class. The weighted product ∏(1−g_p) is between the truncated finite main sums, whose difference is at most

e_(m+1)(g)≤(Σg_p)^(m+1)/(m+1)! ≤ (e Σg_p/(m+1))^(m+1).

Since Σg_p≪loglog B≪log ℓ, this difference is exp(−Ω(ℓ log ℓ)), smaller than every fixed power of log N. Every squarefree d occurring has ω(d)≤m+1 and d≤B^(m+1)=exp(O(ℓ^4))=N^o(1). Thus the combinatorial error and moduli remain extremely small. The argument is uniform over all choices of locally forbidden classes with the stated density bounds.

## 1. Mixed–mixed classes

Fix B-smooth cores a,c with 1<a,c≤A0. Set g=gcd(a,c). If g∤N, there are no solutions a b+c d=N. Otherwise parametrize the integer solutions with b,d>1 by t in an integer interval of length

T_ac = N g/(ac)+O(1)

(the endpoints b,d>1 shift the real length by O(1), as c/g,a/g≥1). More explicitly b=b0+(c/g)t, d=d0−(a/g)t. At each prime p≤B the bad event is p|b or p|d; call the number of bad t mod p ρ_p(a,c;N). If an affine form vanishes identically mod p, or the two bad events cover all residues, there are zero admissible solutions; define density 0 for that case. Otherwise ρ_p≤min(2,p−1), and the CRT count for any squarefree sieve modulus r is T_ac·ρ(r)/r+O(ρ(r)), where ρ(r)=∏_{p|r}ρ_p.

Define

S_ac(N)=∏_{p≤B}(1−ρ_p(a,c;N)/p)

in the nondegenerate compatible case and 0 otherwise. The Bonferroni error gives, uniformly in a,c,

(M_a*M_c)(N)= N·(g/(ac))·S_ac(N) + O_D((Ng/(ac))log^(−D)N+N^o(1)),

with both terms zero if g∤N. Indeed Σ_{r≤B^(m+1)}ρ(r)≤B^(m+1)2^(m+1)=N^o(1).

For *any* subset 𝒞 of the allowed ordered pairs (a,c), weighted summation yields

Σ_{(a,c)∈𝒞} P_B(a)P_B(c)(M_a*M_c)(N)
= N Σ_{(a,c)∈𝒞,g|N} P_B(a)P_B(c) g/(ac) S_ac(N) + O_D(N log^(−D)N).

To justify the claimed arbitrary log-power error despite many cores, use |P_B(a)|≤log B τ(a). The sum of absolute coefficients over all B-smooth a,c extended to infinity is

Σ τ(a)τ(c) gcd(a,c)/(ac)
=∏_{p≤B} Σ_{j,k≥0}(j+1)(k+1)p^(−max(j,k))
≪ (log B)^C.

Indeed each local factor is 1+O(1/p), since the kth shell has polynomial multiplicity and p≥2; Mertens bounds the Euler product. Thus the weighted main errors are log-poly factors times N log^(-D′)N for arbitrarily large D′. The additive N^o(1) errors summed over ≤A0²=N^o(1) pairs, each of subpolynomial weight, give N^o(1), negligible vs N log^(-D)N. Uniformity does not require 𝒞 itself to be fixed or smooth.

## 2. Mixed–prime classes

For fixed core a, requiring m prime>B, b=(N−m)/a>1, b B-rough, the weight V(m)=log m. If gcd(a,N)>1 then m prime must divide gcd(a,N), hence is ≤B and excluded. Otherwise, bad events p|b impose m≡N (mod ap). For squarefree d the simultaneous event imposes m≡N(mod ad). If gcd(ad,N)>1, there are again no admissible true primes m>B, since all prime divisors of ad are ≤B. Define the per-prime local density

g_a(p)=0 if p|N; otherwise φ(a)/φ(ap),

valid because gcd(a,N)=1. Thus g_a(p)=1/p when p|a and p∤N, 1/(p−1) otherwise (p∤N). In particular g_a(2)=0 for even N and g_a≤2/p elsewhere. The reference measure of all primes in m≡N mod a is N/φ(a); the main term for all squarefree bad events is multiplicative in the additional sieve prime product. Put

T_a(N)=∏_{p≤B}(1−g_a(p)).

For any family 𝒜 of cores, the mixed–prime weighted sum satisfies

Σ_{a∈𝒜} P_B(a)(M_a*V)(N)
= N Σ_{a∈𝒜,(a,N)=1} P_B(a)/φ(a) · T_a(N) + O_D(N log^(−D)N)

for each arbitrarily fixed D, uniformly even N. Here is the justification of the uniform error with many cores.

First, Bonferroni as above brackets the positive prime count per core. Since P_B(a) may be negative, bound its approximation error with |P_B(a)|. The excluded endpoints m≤B or b≤1, and the replacement of prime-only weighted count by ψ(N;ad,N mod ad) on reduced classes, cost at most N^(1/2+o(1)) total across all a,d≤N^o(1): strict prime powers O(√N log N) per class, each weight O(log N), and endpoint cost ≤(B+a)log N. Nonreduced events are exactly zero for m>B and must be excluded before invoking any AP main term.

Second, all q=ad=N^o(1) lie below √N/log^K N for large N. Let E(q)=max_{(r,q)=1}|ψ(N;q,r)−N/φ(q)|. Each sieve coefficient has absolute value 1; summing multiplicities through a|q gives total absolute coefficient ≤(log B) Σ_{a|q}τ(a)≤(log B)τ(q)^2. Consequently all AP errors are bounded by

(log B) Σ_{q≤N^o(1)}τ(q)^2 E(q).

Use Cauchy–Schwarz with the ordinary Bombieri–Vinogradov theorem, which gives Σ E(q)≪_J N/log^J N for any fixed J, and the elementary bound E(q)≪N log N τ(q)/q for this range. Then

Σ τ(q)^4 E(q)≪N log N Σ τ(q)^5/q≪N(log N)^C.

The last sum is bounded by an Euler product with local factors 1+O(1/p); this is enough for some absolute C. Choosing J large relative to D and C gives the desired total AP error.

Finally Σ_{a B-smooth}|P_B(a)|/φ(a)≪(log B)^C by another positive Euler product (the p^k factors contribute O(1/p)), so summing the Bonferroni main errors with either sign preserves arbitrary log accuracy. Thus the displayed formula holds even for N-dependent subsets. This argument uses only ordinary BV in a subpower modulus range, not a stronger level of distribution.

## 3. Interpretation, and what is still missing

These formulas allow an actual arithmetic partition of the composite portions of L*L, with signed coefficients retained. For the whole core families their main contributions sum to the previously proved V*U=−G+o(G), U*U=G+o(G). In contrast to treating mixed terms as uncontrolled or absolutely small, this gives a local-product model with uniform error *for arbitrary core subfamilies*. It also identifies explicit exceptional degenerate local classes.

The remaining V*V is exactly the actual weighted large-prime Goldbach count. No argument given here produces a strictly positive lower bound for it. In particular, evaluating all composite mixed-class terms cannot make up for the missing prime–prime term: the known mixed and self main terms cancel the original G. The advance is a uniform resolution of the remaining composite-block structure at a very slowly growing cutoff, not a solution of the strong conjecture. Any claim about novelty in sieve theory must be checked separately against established (very small sieve-level) Bonferroni and BV methods.

