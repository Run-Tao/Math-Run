# Low-rational pruning for the m-only congruence

Independently AI-audited restricted counting note, 31 December 2026. The relaxation keeps actual products b c and actual inverse-square residues, but drops k integrality and all primality conditions. It is not the generic m-only count.

Let a~A, b~B, c~B and m~M be positive integers of polynomial height in X, with pairwise coprime a,b,c and A≲B. Write q=bc, s=b+c, and suppose q divides (am+1)s+a. This divisibility holds for every actual normalized Korselt tuple, since hq=(am+1)s+a. We assume B²≫M and J=AM/B²≥1 in the stated hard boxes; fixed dyadic constants are harmless.

The congruence is equivalent to
 m≡−a^(-1)−s^(-1) (mod q),
since (as,q)=1. Put B_s=[b^(-2)]_s in the interval [1,s−1] and β=B_s/s. Since q≡−b² mod s, the exact reciprocity formula between reduced inverses is
 [s^(-1)]_q/q = β+1/(q s).
Indeed [s^(-1)]_q/q+[q^(-1)]_s/s=1+1/(q s) and [q^(-1)]_s=s−B_s. Set the integer y=m+[s^(-1)]_q. Then a y≡−1 mod q and
 y/q=β+m/q+1/(q s).

## 1. A low-rational witness

Let 1≤V<min s over the box and 0<E≤1/2. Count only tuples for which some integers 1≤t≤V and u satisfy |tβ−u|≤E. For a fixed b,c and any one witnessing t,u, put
 n=t y−u q.
The exact fraction identity implies
 |n|≪ V M+E q+V/s.
Also a n≡−t mod q, so a n+t=q l for some integer l and
 |l|≪1+J V+A E.
For fixed b,c,t,u,l, the integer ql−t is nonzero, because 1≤t<s<q in the growing balanced boxes. The identity a n=ql−t allows only divisor-many positive a. Its height is polynomial in X. Once a is chosen, n is fixed, and m=(n+u q)/t−[s^(-1)]_q is uniquely determined, if integral and in the required interval.

Thus each witnessing label (b,c,t,u) contributes at most
 ≪_ε X^ε (1+J V+A E)
 relaxed tuples.

## 2. Count witnesses, including the nonzero residue restriction

Fix s~B and t<s. The numerator B_s is a unit modulo s. Consequently t B_s is never zero modulo s, even when t and s are not coprime. If g=gcd(t,s), each nonzero residue r in the interval of least absolute residues |r|≤Es that is a multiple of g has at most g preimages under B_s↦t B_s mod s. There are at most O(Es/g) such nonzero multiples (if Es<g there are none), so the total number of possible numerator residues is O(Es), without an additive g term.

For each admissible unit numerator B_s, b must solve b²≡B_s^(-1) mod s. By CRT and the elementary root bound for a unit square modulo a prime power, there are at most 4·2^ω(s)≪_ε X^ε residue classes. The interval b~B has boundedly many lifts per residue, since s~B. The integer c=s−b is then fixed. For E≤1/2 there are boundedly many u for given t and B_s.

Summing over s~B and 1≤t≤V yields O_ε(X^ε B² V E) witness labels. Union over witnesses only enlarges the original count.

## 3. Restricted estimate and scales

Combine the preceding bounds:
 N_low(V,E) ≪_ε X^ε B² V E (1+J V+A E).

Set V=R and E=R M/B², with 1≤R<min s and E≤1/2. Then
 N_low ≪_ε X^ε M R²(1+J R)
        ≪_ε X^ε AM · (M R³/B²),
where we used J≥1 and R≥1. In particular R≤(B²/M)^(1/3) X^(−η) gives a power-saving sector below AM. Since AM is no larger than the desired C3 box target M(ABC)^(1/3) when A≤B≤C, this sector is harmless for the endpoint.

At the balanced endpoint with A=B=T³ and M=T⁴, J=T and this deletes the near-rational witness range R≤T^(2/3−η) with a fixed positive margin. Generic Dirichlet approximation instead takes R~B/√M=T, so the argument does not cover all β. The unproved missing short-fiber average is real.

## 4. Remaining simultaneous carry restriction

The divisibility proof above dropped the requirement t|n+u q. If gcd(t,q)=1, combining this with a n=ql−t yields
 l≡−a u mod t.
For fixed b,c,t,u,l this constrains a to one congruence class modulo t if gcd(t,u)=1, but the divisor bound for ql−t does not itself supply a factor 1/t uniformly.

Writing w=t B_s−us gives |w|≤Es, w b²≡t mod s, and u s≡−w mod t. Consequently the extra congruence implies l s≡a w mod t. Combining these congruences with the definitions simply reconstructs the original hq=(am+1)s+a identity: they are not independent random conditions. A genuine average counting divisors ql−t in the residue class a≡−l/u mod t, using the inverse-square dependence of w,u on b,s, remains open.

No result for arbitrary β, full k integrality, or the generic hard box follows from this restricted estimate.

## 5. Independent signed rational-gap sector

Retain the same m-only divisibility, let p=am+1 (not required prime), and take positive coprime integers u,v with max(u,v) comparable to U, 1≤U≲B. Put d=u c−v b, and restrict to 0<|d|≤D, D≥1.

Because gcd(b,c)=1, the divisibility q|(p s+a) implies
 p c≡−a (mod b),    p b≡−a (mod c).
Modulo b we have d≡u c, so p d²≡−a u² c; modulo c we have d≡−v b, so p d²≡−a v² b. Therefore
 p d²+a(u² c+v² b)=l q
for a positive integer l. Substituting p=am+1 gives
 l q−d²=a(m d²+u² c+v² b)>0.
For fixed b,c,u,v,l, the right-hand identity requires a to be a positive divisor of the fixed nonzero integer lq−d². Once a is chosen, m is uniquely recovered because d≠0. All integers have polynomial height, so there are divisor-many completions.

For each reduced u,v and integer d with |d|≤D, the solutions of u c−v b=d, if nonempty, lie on one affine integer progression of step (u,v) in (b,c). Their count in the b,c~B box is O(1+B/U)=O(B/U). Summing over O(U²) possible u,v and O(D+1) possible d gives O(U B(D+1)) witnesses. Since p~AM, q~B² and a≤O(A), the positive integer l is at most
 ≪ 1+J D²+(A/B) U².

Thus the relaxed sector with at least one such signed rational-gap witness has the rigorous bound
 N_gap(U,D) ≪_ε X^ε U B(D+1)[1+J D²+(A/B)U²].
For D≥1 and J≥1 its ratio to AM is
 ≪_ε X^ε [U D³/B+U³ D/M].
In particular fixed U and 1≤D≤B^(1/3) X^(−η) gives a strict saving on the balanced endpoint (A=B=T³,M=T⁴,J=T). More generally a power saving follows when both displayed ratio terms are power-small. Near the historical T35 box the same expressions transparently determine the restricted margin.

The excluded d=0 case forces u=b and v=c: indeed uc=vb with gcd(b,c)=gcd(u,v)=1. Thus it is absent for genuinely small U≪B, and no recoverability claim is made for d=0. Ordinary Dirichlet approximation only supplies U D≈B, which does not make U D³/B power-small. The identity therefore prunes selected rational-ratio sectors only, not all pairs.


Independent audit: FULL PASS of exact inverse reciprocity, nonzero unit-residue witness count, divisor resultants, and signed rational-gap estimate. External human peer review pending. The generic m-only congruence average remains unproved.
