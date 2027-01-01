# C3-268 — Joint norm/overlap Pell product deletion and distinct squareclasses

January 1, 2027. Actual full-k arithmetic only. Independent arithmetic and energy workers converged on the proof independently; reviewer 14 and the coordinator independently checked it. This is a restricted aggregate theorem, not a global C3(X) exponent, and no external novelty or human peer review is claimed.

## Algebra and positive edge variables

Let x,y,z be the three distinct positive labels a,b,c, in an arbitrary order, with x<y. Let m,k be the actual positive symmetric parameters satisfying
    k x y z = m(xy+xz+yz)+x+y+z.
Define p_xy=kxy−m(x+y)−1=(mxy+x+y)/z>0, with cyclic analogues, and F(t)=(m²+k)t²+mt+1. As proved in the symmetric norm note, F(z)=p_xz p_yz and cyclically, so F(a)F(b)F(c) is a square.

Set g=gcd(p_xz,p_yz). The identities
    p_xz=(kz−m)x−(mz+1),
    p_yz=(kz−m)y−(mz+1),
    (kz−m)xy=(mz+1)(x+y)+z
give gcd(kz−m,mz+1)=1 (any common divisor divides z, but gcd(z,mz+1)=1). Therefore gcd(g,kz−m)=1 and g divides y−x. Define the positive integer ℓ=(y−x)/g.

## Joint Pell cutoff, with no outer choice of g

A direct identity is
    y² p_xz − x² p_yz = z(y−x),
since y p_xz=mxz+x+z and x p_yz=myz+y+z. Let u0,v0 be positive coprime squarefree integers and r,s positive integers such that
    p_xz/g=u0 r²,     p_yz/g=v0 s².
Then d=u0 v0 is exactly sf(F(z)). Dividing the identity by g and multiplying by u0 gives
    (u0 y r)²−d (x s)² = u0 z ℓ.
The right side is positive, nonzero and of polynomial height. Fix z,d,ℓ. Choose u0|d in divisor-many ways; v0 then fixed. For d>1 use the full real quadratic ring of integers of Q(√d): an algebraic integer with norm u0 z ℓ generates an integral principal ideal of that norm, there are divisor-many such ideals, and each has O(log X) generators in the polynomial embedding-height window by unit separation and nonzero integer norm. For d=1 use integer factorization of the difference of squares. Thus there are X^ε possible integer pairs (u0 y r,x s) for fixed z,d,ℓ,u0.

Both coordinates are positive. The first gives y as a divisor after dividing by u0; the second gives x as a divisor. This determines r,s, g=(y−x)/ℓ, both edge factors, m=(y p_xz−x−z)/(xz), and k from p_xz=kxz−m(x+z)−1. Retaining original positivity, dyadic, unit, squarefree and primality masks can only reduce this count. Hence the number of actual solutions for fixed z,d,ℓ is O(X^ε), with no need to enumerate g separately.

If z~L (where L=A for the smallest label or L comparable to B for the other labels), and V is polynomial height, enumerate n=dℓ≤V then divisor labels d and ℓ. We obtain the unconditional aggregate
    # {actual samples: sf(F(z)) · [|x−y|/gcd(p_xz,p_yz)] ≤ V}
      ≪_ε X^ε L V.
This meets hard-box endpoint cost M Bρ^(1/3), ρ=A/B, whenever V≲M Bρ^(1/3)/L. In particular a rectangular version with kernel d≤H and overlap gcd g≥G has ℓ≲B/G and count ≪X^ε L H (1+B/G). In power scales G≤O(B) one may take H≲M Gρ^(1/3)/L for endpoint cost. For the third label z=a (so L=A), this is H≲K Gρ^(1/3). The old independent Pell kernel bound used ≲Bρ^(1/3) there; the new criterion is stronger at G≫B/K, equivalently small reduced gap ℓ≪K. In particular the large-overlap surviving g>U_z sector from medium-square deletion can have a substantially larger kernel threshold, but the full complement is not controlled. The product version is preferable to a rectangular split, because it accounts for the two parameter sizes jointly.

## Exact distinct-squareclass obstruction

For x<y, F(x)/F(y)=p_xz/p_yz. Suppose sf(F(x))=sf(F(y)), so the square root F(x)/F(y) is rational r/s in reduced positive form. Then s² divides p_yz. Since t↦F(t)/t²=(m²+k)+m/t+1/t² is strictly decreasing,
    r/s > x/y,
and rationalizing their difference using
    y²F(x)−x²F(y)=(y−x)(mxy+x+y)
gives 0<r/s−x/y≪(y−x)/(M y²), uniformly when m~M≫1 and x,y≥1. Rational spacing implies 1/(sy)≤r/s−x/y, hence s≫M y/(y−x)≫M. But all p factors satisfy p≤C M B²/A on the comparable hard boxes (use p_xy=(mxy+x+y)/z). Thus s≪M/√J, where J=AM/B². For J larger than a sufficient fixed constant, and in particular J→∞ by a positive power, this is a contradiction. Therefore no two squarefree kernels among F(a),F(b),F(c) coincide in that range. Since their product is a square, none can equal 1 either (if one equals 1, the other two squarefree kernels must coincide). This is an exact structural obstruction with the stated scale condition, not a consequence of randomness.

## Limitation

Neither distinct kernels nor the joint overlap theorem proves that every tuple has small dℓ. The generic cases with large kernels and small overlaps, as well as sufficiently large kernels even when a reduced gap is small, remain to be controlled by genuinely averaged arithmetic. The Pell argument is a counting proof only and does not compute any unknown factors or solve arbitrary norm instances. No global exponent is changed.
**Independent review:** Review14, arithmetic/energy cross-check and coordinating review verified the symmetric identity, joint kernel/reduced-gap product cutoff, and distinct squareclasses in the power-large J hard ranges. No human peer review or complete generic norm bound.
