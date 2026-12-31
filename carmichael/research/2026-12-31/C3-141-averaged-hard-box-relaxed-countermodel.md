# Averaged square-omitted countermodels (easy prime/canonical, hard with all gcd masks)

Independently AI-cross-audited research, 31 December 2026. Both examples concern **relaxed** tuples. Neither proves any lower bound for genuine Carmichael triples. The second example has the full critical power scales of the original T35 box; both retain the true equation hq−Ns=a (N=am+1,h=ak−m), not an artificial CRT carry.

## 1. Prime canonical inverse, easy a=1 boxes

Let P→∞, p run through primes in [P,2P], a=1, m=p−1, N=p, J=⌊P^(11/20)⌋. For each integer j∈[J,2J], choose the unique t∈[1,j−1] such that pt+1≡0 mod j (p>j). Discard t<J^(9/10). For fixed p, the number of discarded j is at most ∑_{1≤t<J^(9/10)} τ(pt+1) ≪_η J^(9/10) P^η=o(J), for η<11/200. Hence ≫J surviving t,j for each p. Define h=j, k=m+j, s=t, q=(pt+1)/j. Then hq−Ns=1, gcd(h,N)=gcd(q,s)=1, gcd(a,q)=1, and 0<q<N because t<j. The canonical inverse congruence q(m²+k)≡1 mod p is exact (m²≡1 and k≡j−1 mod p). Distinct j give distinct k.

Furthermore q/s²≪P/(J·J^(9/10)) ≍P^(−9/200), so the two real roots of z²−sz+q are positive distinct, b≈q/s≈P/J and c≈s≈t, with b,c>1. No square condition is imposed. If imposed, integral solutions follow by parity modulo 4; b,c coprime follows from gcd(q,s)=1.

The prime number theorem and uniform divisor bound give ≫ P J/log P relaxed points. Dyadically partition t (O(log P) bins), select a largest bin. Then b≈B=P/J, c≈C=t in one bin, m≈M=P and a=A=1. Thus there are ≫P^(31/20)/(log P)^2 relaxed points with common box. Since BC=q up to absolute constants and q<p≤2P, AM(BC/A²)^(1/3)≪P^(4/3). Moreover X≈abc m³≪P⁴. The relaxed averaged defect-adaptive inequality fails for sufficiently small ε, despite prime N and canonical inverses. The pointwise inequality fails too (per p there are ≫J points before t-bin selection).

**Scope:** a=1 is an easy sector for the true problem; M≳BC (indeed q<p), where the old AM bound on genuine tuples applies. This is not a counterexample on hard boxes. It warns against any all-box use of inverse congruence and real-root positivity without square integrality. Primality of b m+1 and c m+1 is not imposed.

## 2. Hard-box average, h prime, all coprimality masks

Take large integer T and dyadic scales A=T⁴, K=T³, H=T⁶, S=T⁵(log T)^8. Let h run over primes in [H,2H]. Count a∈[A,2A], k∈[K,2K], s∈[S,2S] satisfying
    (a² k+1)s ≡ −a (mod h).
We first count no gcd condition, then impose gcd(a,s)=1 on average.

For any integer d≤2A, let L_d(h) count such triples with d|a,s. Write a=d a',s=d s'; d<h and h prime, so the congruence is
    (d² a'² k+1)s' ≡ −a' (mod h).
For fixed k, nonzero mod h, valid a' exclude at most two roots of denominator. For every nonzero additive frequency u modulo h, consider the rational function f(Z)=−Z/(d² k Z²+1). Over the algebraic closure it has two distinct simple poles (h odd, d,k units), neither canceled by numerator. For any v mod h, the rational additive phase u f(Z)+vZ has a simple pole, hence is not of Artin–Schreier form g^h−g+constant: any pole of a nonconstant g^h−g has order divisible by h. The classical [Bombieri–Weil bound for rational additive exponential sums](https://doi.org/10.2307/2373048) yields complete twisted sums O(√h), uniformly in d,k,u,v, excluding poles. Completing the a' interval therefore yields an incomplete bound O(√h log h), uniformly, with the factor from normalized Fourier coefficient L1 over an interval. Expand the s' interval indicator modulo h; its normalized Fourier L1 is O(log h), and its zero mode is length/h. Consequently
    L_d(h)= A K S/(d² h)+O(K √h (log h)²),
uniformly for d≤2A (endpoint and at most two excluded a' per k absorbed).

Let D=(log T)^3. Truncated Möbius inversion for d≤D gives
    ∑_{d≤D} μ(d)L_d(h)
    = (A K S/h)∑_{d≤D} μ(d)/d² + O(D K√h(log h)²).
The sum over μ/d² converges to 1/ζ(2)>0, with O(1/D) tail. The main per h is ≍T⁶(log T)^8; error O(T⁶(log T)^5). Summing prime h in [H,2H] gives main ≫A K S/log T.

Control all omitted Möbius terms in absolute value **after averaging over h**. For given d,a',k,s', h is a prime in [H,2H] dividing the positive integer
    (d² a'² k+1)s'+a' ≪T^16(log T)^8.
This integer has O(1) distinct prime divisors in the h-range (each ≥T⁶), uniformly. The number of choices is ≪(A/d)K(S/d), including endpoints since d≤2A≪S. Hence
    ∑_{h prime~H}∑_{d>D}L_d(h)≪∑_{d>D} A K S/d²≪A K S/D=o(A K S/log T).
Exact Möbius inversion proves ≫A K S/log T=≫T¹²(log T)^7 quadruples with gcd(a,s)=1.

Now put m=ak−h≈T⁷ (positive), N=am+1≈T¹¹, q=(Ns+a)/h integer by the congruence, h=ak−m. Since valid a excludes a²k+1≡0 mod h, h∤N and gcd(h,N)=1. Also h>a prime, hq≡s mod a, and gcd(a,s)=1, so gcd(a,q)=1. Any common divisor of s,q divides a by hq−Ns=a, so gcd(s,q)=1. q≈T¹⁰(log T)^8<N for T sufficiently large. The congruence q(m²+k)≡1 mod N holds (gcd(a,N)=1 and a⁻²≡m² mod N), and q is the canonical positive residue even if N composite.

Since q/s²≈(log T)^−8, the discriminant s²−4q is positive; the two real roots b,c have b≈q/s≈N/h≈T⁵, c≈s≈T⁵(log T)^8, both >a and distinct. If square, parity gives integral roots and the coprimality masks already established would give genuine relaxed normal tuples. We omit this square condition.

The quadruple (a,k,h,s) determines (a,m,k,s,q) bijectively on the constructed set, because h=ak−m. All a,m,b,c scales lie in fixed-ratio dyadic ranges (logs specified), so an O(1)-way dyadic pigeonhole preserves the lower bound. The volume scale is X≈abc m³≈T³⁵(log T)^8. The proposed relaxed averaged bound is
    X^ε A M (BC/A²)^(1/3) ≪ T^(35/3+35ε)(log T)^O(1),
whereas the construction gives ≫T¹²(log T)^7. Choose ε<1/105: contradiction.

**Scope:** this is a hard-power-scale, genuinely averaged countermodel to the exact congruence plus all coprimality masks and canonical inverse/real-root conditions **with the discriminant-square and N-primality conditions omitted**. It is not a counterexample once N=am+1 is required prime, nor a counterexample to any true Carmichael bound. In the true problem the square condition and prime structure may both be essential. The logarithmic enlargement of s leaves all limiting T35 exponents unchanged, so it rules out a uniform positive-power saving from these relaxed conditions in any fixed open logarithmic neighborhood of the T35 box.
