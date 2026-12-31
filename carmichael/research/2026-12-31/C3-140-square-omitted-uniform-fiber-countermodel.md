# Exact countermodel to omitting the square-discriminant condition from a uniform cluster fiber bound

Independently AI-cross-audited research note, 31 December 2026. This construction concerns a relaxation only. It is neither a counterexample to actual Carmichael triples nor to an average over all (a,m).

In the fixed-(a,m) chart set N=am+1, h=ak−m, q=bc, s=b+c. Genuine tuples satisfy hq−Ns=a, h≡−m mod a, gcd(a,q)=gcd(s,q)=gcd(N,h)=1 and s²−4q a nonnegative integer square. Conversely these conditions (with positive distinct integer roots b,c>a) yield the relaxed normal Korselt equation. If q<N, the congruence is equivalently q=(m²+k)^{-1} mod N with q the canonical positive residue. We prove that discarding the square condition, even while retaining the inequalities and all listed coprime masks, can yield more than the proposed scale-adaptive uniform fiber bound.

## Construction

Let T be a sufficiently large integer, choose a prime a in [T⁴,2T⁴] (Bertrand). Integers
  ℓ∈[T³,2T³], j∈[T²,2T²], t∈[10T,20T]
will be chosen subject to gcd(j,t)=1 and
  (a²ℓ+1)t+1 ≡0 mod j.
For each such j,t, gcd(a²t,j)=1 since a is prime and j<a, so this congruence has one class of ℓ modulo j, containing ≫T³/j≫T integers in the stated ℓ interval.

Set
  m=aℓ, N=a²ℓ+1, h=a j, k=ℓ+j, s=a t,
  q=(N t+1)/j.
All are positive integers, and directly
  hq−Ns=a,  h=ak−m,  h≡−m (mod a).
Their sizes are
  a≈T⁴, m≈T⁷, N≈T¹¹, k≈T³, h≈T⁶, s≈T⁵, q≈T¹⁰,
with absolute constants independent of T.

The coprimality conditions hold: j q=N t+1 gives gcd(j,N)=1 and gcd(q,t)=1. Since a is prime, N≡1 mod a and j is a unit, q≡(t+1)j^{-1} mod a, nonzero because t+1<a. Hence gcd(a,q)=1, gcd(q,s)=1, gcd(h,N)=1. Also q<N for large T, and the exact modular inverse equation q(m²+k)≡1 mod N follows from hq≡a mod N and a^{-1}≡−m mod N. No additional CRT condition in this chart was omitted except the square condition and the original primality test.

The inequality s²−4q>0 is retained:
q/s² = ℓ/(j t)+(t+1)/(j a² t²)≤1/5+o(1)<1/4,
and also q/s²≥1/40. Thus the two real roots of z²−s z+q are positive distinct, each ≈T⁵ and >a; if and only if the discriminant is an integer square they are positive integers (parity follows modulo 4). In that event they satisfy gcd(b,c)=gcd(a,b c)=1 and recover the actual relaxed normal tuple. We impose no such square test in the present countermodel.

## Counting

For every t≈T, the number of integers j∈[T²,2T²] coprime to t is
  T² φ(t)/t + O(τ(t)).
By the elementary divisor bound, φ(t)/t≥2^{-ω(t)}≥1/τ(t)≫_ε T^{-ε}, while τ(t)≪_ε T^ε. Consequently each t gives ≫_ε T^{2−ε} choices of j and the total coprime pairs is ≫_ε T^{3−ε}. Each pair allows ≫T admissible ℓ as above. There are therefore ≫_ε T^{4−ε} triples (ℓ,j,t). For fixed ℓ the parameters j,t determine distinct relaxed points (h,s,q,k); indeed h and s recover j and t. They even give distinct k, because fixing ℓ,j gives Nt≡−1 mod j, with t interval shorter than j.

There are O(T³) possible ℓ. Pigeonhole implies some ℓ (thus some fixed pair a,m) has ≫_ε T^{1−ε} relaxed points. The real root scales B,C are ≈T⁵, and the defect BC/a²≈q/a²≈T². The scale-adaptive uniform fiber bound X^ε (BC/a²)^(1/3) would predict T^{2/3+35ε} in X=T³⁵ scaling. Taking ε sufficiently small, this is incompatible with the relaxed lower bound T^{1−o(1)}.

## Scope and conclusion

This establishes a lower bound for the short inverse chart with the square-discriminant condition omitted. Even imposing positivity, real roots of the correct relative size, the complete exact determinant/congruence, canonical inverse residue, and the coprime masks does not force the uniform defect-adaptive estimate. The arithmetic condition s²−4q being a square is essential.

There is no conclusion about genuine triples: we have not asserted that any positive proportion of these discriminants are squares. Further, m divisible by a is a sparse subfamily, so the construction provides no counterexample to the global average over all (a,m), nor to C3(X)≪X^(1/3+ε). It does not prove that every alternative method must test squares explicitly; only that this relaxed condition set by itself cannot give the proposed pointwise fiber bound.

The [symbolic Lean file](C3SquareOmittedCountermodel.lean) proves the determinant identity, parameter identity and exact modular inversion multiple for universally quantified integer construction parameters, with Lean 4.19.0 exit 0. The divisor and pigeonhole estimates above are separate mathematical arguments.
