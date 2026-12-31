# Small product-kernel sector by two complementary squarepart/edge-Pell counts

Independently AI-audited refinement, December 31, 2026. This covers a genuinely power-large range of small squarefree kernels of U V in the rational matrix labels, including nonsquare products, with strict saving on the balanced and small adjacent corrected harmonic transfer. It uses the actual anisotropic chart and narrow Fejér blocks of the corrected quadratic stationary note. It is not a bound for generic large product kernels.

## 1. Setup and the two kernel decompositions

Use the notation of the forced-squarepart nearest-square note:
    d=p/q≈A/λ, gcd(p,q)=1, q≤O(K);
    u=d−y, v=d−z, w=d−x, all positive integers of size d;
    L_u=2p−qu, L_v=2p−qv, U=u L_u, V=v L_v.
The y,z ratios are compactly interior to (−1,1) in this choice of the two nondegenerate principal minors, so L_u,L_v≈q d and U,V≈q d². The corrected determinant shell is
    |det B−4 S_d/k|≪W d²/(bN),  S_d≈d,
where k≈K is a multiple of q and the original twist weight is 1/k. As before the total weight for a rational matrix label, summing all such k, is O(1/q). Let
    UV=D r², D positive squarefree, r positive integer, 1<D≤Dcut.
The D=1 case is already strictly treated by the forced-squarepart square-product theorem, and may be omitted here. Likewise u=v gives D=1 and cannot occur.

For fixed p,q,u,v, varying w changes x=d−w. On the separated one-vs-three rank-two branch,
    |∂_x det B|=|2 y z−2 d x|≈d².
The union of the corrected shells over all actual k therefore confines w to an interval of width O(W/(bN)+1/(Kd)): the uncorrected det tolerance is enlarged by O(d/K), and the graph root is separated on this compact patch. Thus there are only
    O(1+W/(bN)+1/(Kd))
integer w values, uniformly over k. On the relevant upper dyads N≥T^(19/5−η0), W≤X^η small, and b=1 except the top endpoint J0≈J where b≥1/J and bN≳K, this is O(1). This is why the later counts do not sum an extra k factor or pay a b loss.

Write
    D_a=sf(uv), D_b=sf(L_u L_v),
    g=gcd(D_a,D_b).
Since D=sf((uv)(L_u L_v)), there are coprime squarefree integers D_a'=D_a/g, D_b'=D_b/g with D_a'D_b'=D. In particular D_a≤g D. We split according to a threshold G≥1 for g.

## 2. Small common kernel: squarepart in uv

If g≤G then sf(uv)=D_a≤G Dcut. Hence uv=D_a σ² has square divisor σ² with
    σ≫ d/sqrt(G Dcut).
The elementary product-squarepart tail, counting uv≤O(d²) with divisor-many representations, bounds the number of u,v by
    O_ε(X^ε min(d², d sqrt(G Dcut))).
Indeed when the lower bound on σ is at least one, sum d²/σ² over integer σ beyond it; otherwise use d². Dropping the min only enlarges the bound.

For fixed q,u,v,D with u≠v, there are divisor-many p by the exact real-quadratic completion
    [uv(4p−q(u+v))]²−4uv D r²=(uv)² q²(u−v)²≠0.
After absorbing the squarepart of the coefficient into r, this is either a difference of squares or a real quadratic norm equation of fixed nonzero polynomial-height integer norm. The principal-ideal divisor argument and the real-quadratic unit logarithmic gap give O_ε(X^ε) possible solutions with polynomially bounded embeddings, uniformly in the quadratic field (details in the preceding nearest-square note). Each determines p; the diagonal u=v was excluded by D>1. The w count from Section 1 is O(1). Summing D≤Dcut and q≤O(K) with weight 1/q gives
    M_small ≪_ε X^ε d sqrt(G) Dcut^(3/2).

## 3. Large common kernel: one large edge with a uniform quadratic norm

Suppose g>G. Each prime dividing g divides one member of {u,v} and one member of {L_u,L_v}, since g is squarefree and divides both products. Assign each prime to one such pair in a fixed arbitrary way if there is a choice. This partitions g as a product of four pairwise coprime squarefree edge factors. At least one factor is ≥G^(1/4); discard its factor 2, if present, to obtain an odd squarefree integer e≫G^(1/4). It divides one of the four possible pairs. We overcount by allowing all such e up to O(d) with that divisibility, separately for the four types. In all types e²|UV, and e|r since D is squarefree (for each prime power this follows immediately from its valuation in D r²).

First take a diagonal edge e|u,L_u. The latter is 2p−q u, hence e|p (e odd). Write u=e U0, p=e P0, where U0≈d/e, P0≈q d/e; set
    C=U0(2P0−q U0)>0.
The square-kernel equation becomes
    C v(2p−qv)=D(r/e)².
For fixed q,e,U0,P0,D, all quantities except v,r/e are fixed. Complete to the nonzero imaginary quadratic norm
    [C(qv−p)]²+q D C(r/e)²=(Cp)².
As in the earlier imaginary norm count, absorbing square factors in the positive coefficient yields divisor-many algebraic integers of this fixed norm, uniformly: at most two prime ideals above a rational prime and at most six generators of given principal ideal and norm by the finite unit group. Thus v has O_ε(X^ε) possibilities; w is then O(1). The other diagonal edge e|v,L_v is symmetric.

For a cross edge e|u,L_v, write u=e U0, L_v=e V0. Their ranges are U0≈d/e, V0≈q d/e, and p=(qv+e V0)/2. Substitution gives the exact equation
    U0 V0 v [qv+e(V0−q U0)]=D(r/e)².
Set C=U0 V0>0 and B_0=e(V0−q U0). Fixing q,e,U0,V0,D yields the real-quadratic completion
    [C(2qv+B_0)]²−4q C D(r/e)²=C² B_0².
If B_0=0, then V0=q U0 and the original UV=(q u v)², contradicting D>1. Thus the right-hand side is nonzero, and the uniform real quadratic or difference-of-squares divisor bound again gives X^ε choices of v. Recover p from the linear relation, retaining only positive integral reduced cases; w is O(1). The opposite cross is symmetric.

For clarity, all these quadratic-norm constants have polynomial height, and the integer variables and both real embeddings of any solution under consideration do as well. In a real field, nonzero integer norm makes the lower embedding-size bound inverse-polynomial, so the logarithmic interval of allowed real absolute values has length O(log X); the integral trace/norm give a uniform positive unit log-step. There is no unproved uniformity in a varying field.

For any fixed q,e,D the two fixed free variables in each edge type consequently have at most O(q d²/e²) choices, with no additive endpoint issue: if the dyadic intervals are occupied, d/e and qd/e are bounded below by positive absolute constants. Sum e≫G^(1/4), e≤O(d) and D≤Dcut, using weight 1/q. We obtain
    M_large ≪_ε X^ε K d² Dcut / G^(1/4).
The factor K here is the sum over reduced denominators q; the e tail gives a genuine inverse threshold power. No cardinality estimate for arbitrary large product kernels is inferred.

## 4. Optimization and corrected harmonic scales

Equate the two estimates by choosing
    G=(K d)^(4/3) Dcut^(−2/3).
In the stated small-kernel ranges this is ≥1; if G exceeds possible g the large sector is empty and the same upper estimate by the small-sector bound is valid. The result for 1<D≤Dcut is
    M_kernel(b,W) ≪_ε X^ε d^(5/3) K^(2/3) Dcut^(7/6)
on every significant corrected shell, uniformly for the narrow b blocks. Adding the independently bounded D=1 square-product sector gives its stated additional contribution. No growing power of Dcut has been suppressed into X^ε.

Multiplying by N/J times b² and summing b and W against the arbitrarily rapid stationary decay costs at most
    X^ε (N/J) d^(5/3) K^(2/3) Dcut^(7/6).
Remote W tails are negligible in the underlying corrected stationary reduction. Since N≤O(JK), this is largest at the top dyad; the lower dyads already covered by the all-class root-moment estimate need not be subjected to this argument.

At the balanced hard scale d=A=T³, K=T, the weighted label mass is
    T^(17/3+ε) Dcut^(7/6),
compared with the required T^6 mass. Thus Dcut≤T^(2/7−η1) for a fixed η1>0 gives strict power saving even for power-large small nonsquare kernels. On the small adjacent ray
    A=T^(3−ρ), K=T^(1+4ρ/3), J=T^(3+ρ/2), λ≈T^(−ρ), d≈A/λ≈T³,
the maximal harmonic contribution relative to the sufficient target A³K/(Jλ²) is
    X^ε T^(−1/3+43ρ/18) Dcut^(7/6).
For fixed positive η1 choose sufficiently small adjacent ρ and then ε; the same Dcut≤T^(2/7−η1) sector has a strict gap. This includes the actual corrected harmonic carrier and Fejér endpoints, not merely an unshifted balanced count.

The remaining upper-frequency matrix labels have product squarefree kernel D larger than this power threshold in general. Neither this edge-Pell argument nor the forced squarepart for D=1 estimates that generic sector.


Independent audit: FULL PASS of the two complementary squarepart/edge-Pell counts, allocation of primes to the four edges, uniform real and imaginary norm bounds, weight and corrected endpoint handling, and balanced/adjacent scale checks. External human peer review pending. Generic large product kernel remains open.
