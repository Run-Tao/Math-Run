# Nearest-square sectors of the rational equal-diagonal matrix labels

Independently AI-audited research, 31 December 2026. This gives two restricted weighted counts for the actual rational twist in the balanced compact one-versus-three quadratic reduction. It does not bound generic nonsquare discriminant products, and it is not an anisotropic or hard-endpoint extension. The matrix variables here are the dual labels in the shifted-square transformation, not the original Carmichael factors or the Hermitian relative-discriminant chart.

## 1. Exact discriminant product

Use the matrix
    B=[[d,x,y],[x,d,z],[y,z,d]]
from the common shifted-square stationary reduction, with d≈A and x,y,z differing from d by integers. Restrict to the compact small-gradient one-versus-three strict triangle branch. Thus |x/d|,|y/d|,|z/d|<1 with fixed margins, and the relevant root of det B=0 is
    z/d=(x/d)(y/d)−sqrt(1−(x/d)^2)sqrt(1−(y/d)^2).
On the near shell |det B|≤W A²/N, with W≪AN by a fixed power, this separation persists: d z−x y is negative of size A², while each of d²−x² and d²−y² is positive of size A². Here A≲N, A,N,K and the label ranges are polynomial-height in X, and the reduced twist denominator is at most O(K). The main application is balanced N≈AK with K≪A by a fixed power.

Write the reduced rational diagonal as d=p/q, p,q positive integers, gcd(p,q)=1, q≤O(K), p≈qA. Set positive integers
    u=d−x, v=d−y, w=d−z,
all of size A, and define
    U=u(2p−qu)=q(d²−x²)>0,
    V=v(2p−qv)=q(d²−y²)>0,
    M=p(u+v−w)−q uv=q(d z−x y).
Thus U,V≈qA² and M≈−qA². The determinant is linear in d after substituting x=d−u, y=d−v, z=d−w, since B is the sum of d times a rank-one all-ones matrix and a fixed integral matrix. In particular
    ell=q det B
is an integer. The exact identities are
    (d z−x y)²−(d²−x²)(d²−y²)=−d det B,
    M²−U V=−p ell,
    M≡−q uv (mod p).
Equivalently expansion gives the Heron-type formula
    ell=p[4uv−(u+v−w)²]−2q uvw.
The determinant shell gives |ell|≤W q A²/N.

For a fixed reduced rational d=p/q, all original twists ell_k/k contributing that fractional diagonal have k≈K a multiple of q. The sum of their weights 1/k is O(1/q), with no endpoint additive term (an occupied dyadic interval has K/q bounded below by a positive absolute constant). The integer shifts recover the Poisson numerator labels up to fixed parity restrictions; dropping those restrictions only overcounts. Consequently it suffices to count (p,q,u,v,w) with weight O(1/q).

## 2. Perfect-square discriminant product, including nonzero determinant

Suppose UV is an integer square, and put r=sqrt(UV)>0, an integer of size qA². Since M<0, the signed integer
    delta=M+r
has magnitude
    |delta|=|p ell|/(r−M)≪W q A/N.
If delta=0, then ell=0 and we are on the exact Cayley surface. Its weighted count O(A X^epsilon) was established separately using Heath-Brown's theorem and the reduced-denominator congruences.

Suppose delta is nonzero. The exact factorization
    p ell=r²−M²=delta(2r−delta)
and the congruence M≡−q uv mod p imply
    r≡delta+q uv (mod p),
    p | delta(delta+2q uv).
There is no cancellation of delta here, so no coprimality between delta and p is required. The right side is a fixed nonzero integer after fixing q,u,v,delta. It is nonzero because delta≠0 and
    |delta|≪W q A/N=o(q A²)
for W≪AN by a fixed power, whereas uv≈A². It has polynomial height. Hence p has divisor-many possibilities. For each such p, U,V and r are fixed (discard nonsquare cases), M=delta−r, and w is uniquely recovered from the linear formula for M. All integer, sign and scale constraints may be imposed afterward.

For fixed q, the number of nonzero signed delta in its allowed interval is O(W q A/N); this bound has no +1 term, since if the interval is too small it contains no nonzero integer. There are O(A²) choices of u,v. Using the twist weight O(1/q), summing over q≤O(K) gives
    weighted nonzero-det mass with UV square
    ≪_epsilon X^epsilon W K A³/N.
This reaches the target O(W A² X^epsilon) at N≈AK. It also yields a strict extra saving on a reduced denominator subrange q≤K X^-eta if that is useful. The whole exact square-product sector, including ell=0, has mass
    ≪_epsilon X^epsilon (A+W K A³/N).
No primality or pairwise-coprimality of u,v,w is used.

The shifted-square stationary transfer supplies a common-n amplitude O(sqrt N) and quadratic integral bound O_D((N²/A)(1+N|det B|/A²)^−D), plus polynomial-height-summable tails. Dyadic W≥1 therefore gives for the entire square-product sector, at balanced N≈AK,
    O_epsilon(X^epsilon A N^(5/2)) = O_epsilon(X^epsilon H N²), H=A sqrt N.
For W beyond a sufficiently small positive power of X, the rapid decay absorbs the polynomial-height label cardinality; thus the preceding W≪AN and compact sign assumptions are sufficient. This is a restricted sector of the smooth balanced transfer.

## 3. Small product of individual squarefree kernels

A different restricted sector does not require UV square. For a positive integer n write sf(n) for its positive squarefree kernel. Suppose
    sf(U) sf(V)≤Dcut.
For fixed p,q and D1=sf(U), write U=D1 s² with s>0. Then
    (q u−p)²+q D1 s²=p².
This follows by expanding U=u(2p−qu). For fixed p,q,D1, there are X^epsilon possibilities for the integer first coordinate and s. Indeed replace q D1 by its squarefree kernel D times a square, absorbing that square factor into s, and consider the algebraic integer (q u−p)+s' sqrt(−D) in the maximal order of the imaginary quadratic field. Its norm is p². There are divisor-many possible integral ideals of this norm, uniformly in the field, since each rational prime has at most two prime ideals above it; each principal ideal has at most six generators of the specified norm, by the bound on roots of unity in a quadratic field. This proves a uniform polynomial-height divisor estimate, including D=1. Recover u uniquely from its first coordinate. The same reasoning bounds v for fixed D2=sf(V).

There are O(Dcut log(2Dcut)) ordered positive pairs D1,D2 with product at most Dcut, even before the squarefree restrictions. For fixed p,q,u,v, the near determinant shell on the compact branch determines w in an interval of length O(W/N), since |partial det B/partial z|≈A² on the separated root. Thus only O(1+W/N) integer w are possible. Summing p≈qA and then q≤O(K) with weight O(1/q) yields
    weighted mass with sf(U)sf(V)≤Dcut
    ≪_epsilon X^epsilon A K Dcut (1+W/N).
At balanced N≈AK this reaches the required weighted A² bound for Dcut≤A/K, and a strict power saving for Dcut≤(A/K)X^-eta. The same stationary shell decay handles W tails as above.

Sections 2 and 3 overlap on some candidates but neither contains the other. In particular Section 2 permits arbitrarily large equal squarefree kernels sf(U)=sf(V) and gives a better count there. Section 3 permits nonsquare UV provided both individual kernels jointly small.

## 4. Exact remaining issue

In general write UV=D r² with squarefree D>1. The nearest-square interval for M has length O(W q A/N), which is O(W q/K) at balance, but M is constrained to the residue class −q uv modulo p≈qA. The corresponding needed density is of order 1/(AK) in the original graph numerator, not just closeness to any integer square root. One can reformulate the condition as the Pell-type equation
    M²−D r²=−p ell,
but both D and the nonzero right side vary, and fixing p,q,ell and D separately introduces ranges too large for the endpoint. The factorization by the small integer delta in Section 2 is unavailable because sqrt(UV) is irrational. No generic estimate is proved by these identities.


Independent audit: PASS of the nonzero nearest-square factorization, weighted twist multiplicity, compact stationary transfer, and small individual-kernel imaginary norm estimate. External human peer review pending.


## 5. Small squarefree kernel of the product itself

One can control a subpower squarefree kernel of UV without any bound on the individual kernels. This is different from Section 3. Write UV=D r² with D>0 squarefree and r>0. Fix q,u,v,D. The exact quadratic completion is
    [uv(4p−q(u+v))]²−4uv D r²=(uv)² q²(u−v)².
To check it, use
    4(2p−qu)(2p−qv)=(4p−q(u+v))²−q²(u−v)²
and UV=uv(2p−qu)(2p−qv).

When u≠v the right side is a fixed nonzero polynomial-height integer. Replace uvD by its positive squarefree kernel, absorbing twice its square factor into r. If this kernel is one, factor the difference of squares. Otherwise the resulting real quadratic norm equation has divisor-many principal ideals of that norm in the maximal order, uniformly in the quadratic field, because each rational prime has at most two prime ideals above it. The polynomial-height bounds on both embeddings, together with the nonzero integer norm, bound their logarithms by O(log X). Generators of a fixed ideal differ by units, whose infinite-order absolute log-step is at least log((1+sqrt(5))/2), uniformly in real quadratic fields by the integral trace and norm. Thus there are only X^epsilon possible integer solutions to this completion. In particular p,r have divisor-many choices for fixed q,u,v,D. On the compact near determinant branch the number of possible w is again O(1+W/N).

Sum q≤O(K) with weight O(1/q), u,v of scale A, and squarefree D≤Dcut to obtain
    weighted mass with u≠v and sf(UV)≤Dcut
    ≪_epsilon X^epsilon A² Dcut (1+W/N).
If u=v then UV=U² is a square, so the degenerate zero norm is covered by Section 2. Consequently the full small-product-kernel mass, allowing u=v, is
    ≪_epsilon X^epsilon [A² Dcut (1+W/N)+A+W K A³/N].
At balanced N≈AK this controls sf(UV)≤X^epsilon (absorbing a subpower loss), even when both individual squarefree kernels are large due to a large common squarefree part. It does not control a genuinely power-large kernel D. The same dyadic stationary-shell integration applies, with tails harmless as stated before.


Independent audit of Section 5: PASS, including the exact product-kernel Pell identity and nonzero norm for u≠v. Generic power-large product kernel remains open.