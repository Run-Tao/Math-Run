# Exact reciprocal-frequency weighted additive energy

Independent mathematical AI audit and root verification: PASS; external human peer review pending.

This controls the exact additive relations of the full dual rational-twist frequency set, at diagonal scale. It does not control the near relations at the high-frequency window, which remain the signed dispersion obstacle.

Let A,K≥2 be of polynomial height in X. Consider any set of reduced positive rational frequencies f=d/q with integers 1≤d≤C K, q comparable to A d (fixed comparison constants), gcd(d,q)=1. Attach coefficients of absolute value O(1/d). This contains the rational-twist frequencies 1/(m−theta)=d/(m d−a) with m~A and reduced theta=a/d in [0,1); the representation is unique in that half-open convention. A bounded endpoint multiplicity is harmless.

Then the weighted exact additive energy satisfies
 sum_{f1+f2=f3+f4} product_i (1/d_i) ≪_epsilon X^epsilon A².
The bound holds uniformly for subsets and for complex coefficients dominated by these absolute weights.

## Pair decomposition

Write a reduced pair sum as sigma=P/L>0, gcd(P,L)=1. Define its nonnegative representation mass R(sigma)=sum_{f1+f2=sigma} 1/(d1 d2). We may restrict to q1≤q2 and multiply by two. Put
 q1=g u, q2=g v, (u,v)=1, 1≤u≤v.
Then f1+f2=(d1 v+d2 u)/(g u v). Since gcd(d1,q1)=gcd(d2,q2)=1, the numerator d1 v+d2 u is coprime to u v. If c=gcd(g,d1 v+d2 u), then c is also coprime to u v. Put g'=g/c. The reduced pair-sum denominator is exactly
 L=g' u v,
 and the numerator relation is
 d1 v+d2 u=c P.
Thus, for a fixed sigma, the triple (g',u,v) ranges over divisor-many decompositions of L. By Cauchy it is enough, up to X^epsilon, to bound the sum of squares of the representation masses for each fixed decomposition (g',u,v), then sum over these triples.

For a fixed such decomposition, c varies, giving q1=c g' u and q2=c g' v. Define
 D1=c g' u/A, D2=c g' v/A.
The possible numerators d1,d2 lie in fixed constant multiples of D1,D2, and are positive integers. In particular c≳A/(g'u), and c≲AK/(g'v) from d2≤C K. The weight of each pair is O(A²/(c² g'² u v)).

## Two bounds for each decomposition

Denote by R_{g',u,v}(P) the mass for the fixed decomposition and a given reduced numerator P. We first bound its maximum. For fixed c,P, the equation d1 v+d2 u=c P has solutions along a progression of step (u,−v). In the allowed numerator ranges there are O(1+c g'/A) solutions. Thus
 R_{g',u,v}(P) ≪ [A²/(g'² u v)] sum_{c≥max(1,cst A/(g'u))}^{c≲AK/(g'v)} (1+c g'/A)/c²
 ≪_epsilon X^epsilon (F1+F2),
 where
 F1=[A²/(g'² u v)] min(1,g'u/A),   F2=A/(g' u v).
We need not impose the reduced numerator mask for this upper estimate.

Second bound the total mass over P for the decomposition. For each fixed c, require c | d1 v+d2 u. Here gcd(c,uv)=1, so for each d1 the allowed d2 are in one residue class modulo c. Since u≤v, the number is O(D1 D2/c+D1). Multiplying by the weight gives
 sum_P R_{g',u,v,c}(P) ≪ 1/c+A/(c g' v).
Summing c up to polynomial height yields
 sum_P R_{g',u,v}(P) ≪_epsilon X^epsilon (1+A/(g'v)).
This upper bound remains valid when the reduced P condition and exact denominator cancellation c are retained, since we only dropped restrictions.

It follows that
 sum_P R_{g',u,v}(P)^2 ≪_epsilon X^epsilon (F1+F2)(1+A/(g'v)).

## Summing decompositions

All g',u,v have polynomial height and 1≤u≤v. Summing F2's contribution gives
 A sum 1/(g'uv) + A² sum 1/(g'² u v²) ≪_epsilon X^epsilon A²,
 by harmonic sums and convergence of the g'^{-2} and v^{-2} factors.

For F1, separate g'u≤A and g'u>A, adjusting fixed comparison constants if required.

If g'u≤A then F1=A/(g'v). Its contribution is
 sum_{g'} sum_{u≤A/g'} sum_{v≥u, polynomial height} [A/(g'v)+A²/(g'²v²)].
The first sum for each g' is O_epsilon(X^epsilon A²/g'²) because the v sum is harmonic and there are O(A/g') choices of u. The second has v sum O(1/u), so contributes O_epsilon(X^epsilon A²/g'²). Summing g' gives O_epsilon(X^epsilon A²).

If g'u>A then A/(g'v)<1 and F1=A²/(g'²uv). The harmonic u,v sums and convergent g'^{-2} again give O_epsilon(X^epsilon A²).

Finally sum over pair-sum denominators and apply the earlier Cauchy over divisor-many decompositions. This proves the stated exact energy. No hypothesis on K compared with A was needed beyond polynomial height and the comparison q~A d.

## Scope

In the dual high-frequency fourth moment, the exact additive relations now have the diagonal weighted mass A². Fixed smooth coefficient modulations do not change this bound. But near-relation spacing at tolerance 1/(A²N) is not covered. Indeed the total positive frequency weight can be of order A K; the pair sums lie in an interval of length O(1/A), and grouping at that tolerance gives a weighted near-collision lower bound of order (A K)^4/(A N)=A³ K⁴/N by Cauchy. At balanced A=K³,N=K⁴ this is A³, larger than the desired A². Thus any full high-frequency fourth-moment proof necessarily uses the oscillatory, signed integration, or another way to remove smooth density; the exact energy result alone cannot replace it.
