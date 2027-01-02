# C3-409 — Square-sieve bound on physical unit-modulus zero-stars
Independently reviewed, 2 Jan 2027. The first proof treats prime t and the final extension treats all t coprime to a. Unlike previous cover arguments this holds on all actual triples in the stated prime t sector and USES the exact square-discriminant requirement. It does not reach the endpoint at HB or handle nonunit t.

Fix positive a,t with t an odd prime, t∤a. Let k run over an interval of length O(K) and s=b+c over one of length O(S). Assume 1≤K≤Ct, S≍t, all variables polynomial in X. Define x=a²k+1, z=x−at. Original equation is t bc=z s+a, hence all actual (k,s) satisfy x s+a≡0 mod t, and the integer polynomial
 D(k,s)=t²s²−4t(z s+a)=t²(c−b)²
 is a nonzero square (b<c). Conversely we only use these necessary conditions. Counting (k,s) upper bounds the true triples since bc is fixed by (k,s). Define G(k,s)=1_{x s+a≡0 mod t}. For prime t and a unit, fixed k yields either no solution or exactly one residue class for s; the graph has O(K+1) labels in the stated box. Write e_q(y)=exp(2π i y/q).

Local transform of square-character. For odd ℓ∤at let χ be the Legendre symbol. Consider Cℓ(h,j)=∑_{k,s mod ℓ} χ(D(k,s)) eℓ(h k+j s). At s=0, D=−4at, so the contribution is ℓ χ(−at) when h=0, otherwise zero. At s≠0, D=−4t a² s (k−κ(s)), κ(s)=t s/(4a²)−(1−at)/a²−1/(a s), all expressions modulo ℓ. If h=0, each k-character sum vanishes. If h≠0, translation and the quadratic Gauss sum give
 Cℓ(h,j)= χ(−4t a² h) τ(χ) eℓ(−h(1−at)/a²) ∑_{s≠0} χ(s) eℓ((j+h t/(4a²))s−h/(a s)).
The Salié sum has modulus ≤2√ℓ (its inverse-frequency coefficient −h/a nonzero); the quadratic Gauss modulus √ℓ then gives |Cℓ(h,j)|≤2ℓ at every pair of frequencies, including h=0. This classical Salié formula follows also by completing a quadratic Gauss identity and detecting the two square roots of its argument; no conjectural input. For distinct odd primes ℓ₁,ℓ₂∤at, put R=ℓ₁ℓ₂ and χ_R the product; CRT gives |C_R(h,j)|≤4R.

The reciprocal graph transform mod t: because setting x=a²k+1 is a bijection modulo t and s=−a/x on the nonzero x, its complete additive transform is a phase times a classical Kloosterman sum. For frequencies not both zero mod t, bound ≤2√t (including one zero by Ramanujan), and at (0,0) value t−1. This is the standard prime Kloosterman Weil bound. CRT with R transforms G χ_R(D) mod M=tR into product of the local transforms (frequency all-zero condition mod t unchanged), giving bound O(√t R) unless both dual frequencies divisible by t, when the bound is O(t R).

Completion. For an integer interval of length O(L), ∑_{h mod M} |Fourier_sum(h)|≪M log(2M)+L, via the geometric series bound. Here K,S≪M; the product normalized ℓ¹ is O(log²M). Thus all t-nonzero modes together cost Oε(X^ε √t R). For modes h_i=t h_i′, h_i′ mod R, the interval Fourier sums are evaluated exactly modulo R; their total absolute masses are ≪K+R log(2R) and ≪S+R log(2R). After division by M² and multiplication by at most tR from the transform, this gives
 O((K+R log(2R))(S+R log(2R))/(t R)).
In particular for R≲K, S≍t, K≤Ct, absorb log losses to get Oε(X^ε K/R). Hence on our full reciprocal graph:
 |∑_{k,s} G(k,s) χ_R(D(k,s))|≪ε X^ε (√t R+K/R),
provided R≲K. This is a signed estimate on the exact relaxed graph, not an assumption of independently randomized inverse residues.

Square sieve. Let odd primes ℓ∼P coprime to a t with P a positive power of X (or simply above a sufficient power of log X), with #ℙ≫P/log P. For nonzero integer-square D on a true label, χℓ(D)=1 except when ℓ|D, which occurs for at most O(log X/log P) such primes by polynomial height. Thus |∑ℓ χℓ(D)|²≫#ℙ². By nonnegativity enlarge the sum of this squared quantity to all G labels, expand, and bound the diagonal by O(K/#ℙ), the other terms by the completed character estimate with R≈P² and P²≲K. Therefore
 N_phys(a,t)≪ε X^ε (K/P+√t P²+K/P²).
If K/√t grows by a fixed power, optimize P∼(K/√t)^(1/3); this satisfies P²≤K and yields
 N_phys(a,t)≪ε X^ε K^(2/3) t^(1/6).
If K≤√t or no power margin, merely keep the original divisor/graph estimate Oε(K X^ε). No contribution from true b=c because the actual factors are distinct.

At HB K∼a∼X^(1/10), t∼S∼X^(3/20)=K^(3/2); bound per fixed (a,t) is K^(11/12)+ε, aggregate over all a and prime t in these dyads X^(41/120)+ε=0.341666... versus direct X^(7/20)=0.35. This closes a power-saving local sector but not 1/3. It is also weaker than the current global candidate exponent if crudely applied as an all-box estimate, which is not claimed. The new mechanism is an actual square-selection saving (not just a count of relaxed carriers); improving to K^(5/6) requires a stronger average of the signed CRT-completed cross-prime sums or a different choice of test family. The prime-t proof here is extended to every unit t in the next section; nonunit t and arbitrary mixed masks remain outside scope. Leading sieve primes dividing 2at can be omitted: O(log X/log P) exceptions.

## Composite unit t (prime case restriction removed)
Assume now any integer t≥2 coprime to a; inverse graph over x∈(Z/t)^× as before, since xs≡−a. The complete transform is bounded by τ(t)√(t·gcd(h,j,t)) by the classical all-modulus Kloosterman Weil bound (the coefficient scalars in h and j are units). Over M=tR the CRT transform is thus ≪ε X^ε √t R·∑_{d|t, d|h, d|j}√d, since gcd(h,j,t)^(1/2) is at most that divisor sum. For each d|t, normalized interval masses on the sublattice of frequencies divisible by d are at most O(X^ε (1/d+K/M)) and O(X^ε (1/d+S/M)): indeed geometric series sums modulo M/d give total ℓ¹ ≪(M/d)log(2M)+L for interval length O(L), valid even when L exceeds M/d, by splitting complete periods plus remainder. Therefore completion over all frequencies is bounded by X^ε√t R times
 ∑_{d|t}√d(1/d+K/M)(1/d+S/M)
 =∑_{d|t}(d^-3/2+((K+S)/M)d^-1/2+(KS/M²)d^1/2)
 ≪ε X^ε [1+(K+S)/(tR)+KS√t/(t²R²)].
When K≲t, S≍t, R≥1 this yields Oε(X^ε(√t R+K/R)). The local Legendre transforms, square-sieve analysis, choice of P, and one-residue-per-k size bound are unchanged. Hence the displayed actual count bound holds pointwise in every composite t coprime to a on these scales, without any squarefree restriction. Nonunit (a,t) is not yet included. No smoothness is assumed for physical selections, since we enlarge squared character sums to the entire positive rectangular inverse graph.


Independent mathematical cross-check and root review: PASS for the prime and all-composite-unit-modulus cases. Checked the actual square requirement, local affine Gauss/Salié transform, reciprocal-graph Kloosterman transform, gcd-weighted completion, omission of bad sieve primes and positive square sieve optimization. The HB selected aggregate X^(41/120+ε) is above the current global candidate and does not prove the 1/3 endpoint. Internal AI review only.
