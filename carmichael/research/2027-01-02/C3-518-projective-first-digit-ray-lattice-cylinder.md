# Projective first-digit ray lattice and exact rank-two high-digit cylinder

2 Jan 2027. Independent direct total-sum S² approach, prime unit stratum. Not a count theorem. It identifies the nonlinear high-digit relation in short lattice coordinates, including the exact coefficient divisibility and the actual primitive mask.

Let p=S=a+b+c prime, p>3, h=ka−m, k,h,a,b positive <p in chosen cap box, gcd(a,b)=1 actual. Put R=a²+ab+b². On unit R branch (necessary for actual p prime and k<p, since gcd(R,p)|k), the exact normalized equation implies
 F(a,b,h)=k a³−hR+p[h(a+b)−k a²−1]=0.
Positively relax to mod p². Its first digit is homogeneous cubic F1=k a³−hR≡0 mod p. For fixed k unit and t=b/a mod p set Q=1+t+t² unit, then h/a=k/Q mod p. Thus low triples (a,b,h) lie on modular ray
 vbar=(1,t,k/Q) in Fp³.
Define Λ_{p,t,k}={w∈Z³:w mod p belongs to span(vbar)}. It is rank 3 index p² by reduction mod p; includes pZ³. Pick any integer basis matrix T, |det T|=p². The coordinates x∈Z³ of a low triple satisfy w=T x; actual gcd(a,b)=1 implies gcd(x_1,x_2,x_3)=1 (if common divisor, all physical coordinates share it). Converse primitivity of x is weaker; to count physical points retain gcd(a,b)=gcd(a,c)=gcd(b,c)=1 and positivity/order as needed. No artificial multiplicative degeneracy removal counted as new gain.

If desired choose a positive orientation for T. Actual boxes a~A,b~B,h~H give an anisotropically normalized lattice region with volume scale ABH/p² at cap Z^(13+15+16−34)=Z^10; in a balanced reduced basis coordinate ranges roughly Z^(10/3), but skew cases not assumed balanced. Projection onto a mod p of the low box is injective for fixed p,t,k because each a residue uniquely fixes both b,h residues, and all three ranges lie in (0,p). Low masks here are actual interval weights and gcd conditions, not complete point list.

## Coefficient divisibility and exact nonlinear cylinder

Fix integer lift v=(1,t0,h0) of vbar. Because T columns reduce to multiples of vbar, write T=v c^T+p D for some integer column c (three coefficients) and integer matrix D. Put ℓ=c^T x. Mod p, w=T x≡ℓ vbar. The homogeneous cubic F1 has F1(v)≡0 mod p. In fact F1(Tx)≡F1(v)ℓ³=0 as a POLYNOMIAL modulo p, not merely finite-field function values. Therefore its full integer coefficient array divisible by p.

Taylor expansion of homogeneous cubic gives
 F1(vℓ+p D x)/p ≡ (F1(v)/p)ℓ³+ℓ² ∇F1(v)·D x mod p.
All terms with at least two p factors vanish after division. The quadratic part of E=h(a+b)−k a²−1 reduces on the ray to
 E(Tx)≡[k(1+t)/Q−k]ℓ²−1=−k t²/Q·ℓ²−1.
Define linear form
 ℓ′(x)=(F1(v)/p)ℓ(x)+∇F1(v)·D x mod p.
Then the exact second-digit congruence F(Tx)/p≡0 mod p is
 ℓ(x)² [ℓ′(x)−k t²/Q]≡1 mod p.
Thus although degree three, the high equation is a rank-two inverse-square cylinder, requiring ℓ unit. It is NOT a generic cubic surface in three independent coordinates.

The two linear forms ℓ,ℓ′ are independent over Fp. Explanation: reduction Λ/pΛ→span(vbar) induced by physical mod p has kernel pZ³/pΛ, dimension 2. Division by p identifies this kernel with Fp³/span(vbar) via p w↦w mod (Λ mod p). The gradient ∇F1(vbar) annihilates vbar by Euler's homogeneous identity (3 F1(vbar)=0) and is nonzero because derivative in h equals −R(vbar)=−Q≠0. Thus gradient descends to a nonzero linear functional on this 2D quotient. On a kernel class represented by coordinate x with ℓ(x)≡0 mod p, ℓ=p q and physical (T x)/p=q v+D x; gradient dot qv vanishes mod p, so ℓ′ evaluated on kernel is precisely this nonzero quotient functional. Therefore ℓ′ not proportional to ℓ. This also shows independence invariant under all choice of integer lifts and basis.

Complete finite Fourier transform of cylinder over all x∈Fp³ now exact. In linear coordinates (ℓ,ℓ′,z) invertible over Fp, for a dual additive phase (α,β,δ), the transform vanishes if δ≠0 (free z sum). If δ=0, it is
 p e_p(β k t²/Q) Σ_{u∈Fp*} e_p(α u+β/u²).
At α=β=0 this is p(p−1); β=0,α≠0 gives −p; otherwise O(p^1.5) by one-dimensional inverse-square Laurent Weil bound (Fu Corollary 0.2 as previously reviewed, or usual simple non-AS rational pole bound). Thus Fourier support is exactly restricted to dual span of ℓ and ℓ′, with stated sizes. This is a local complete transform, not a weighted incomplete count.

## Scaling and scope

On a fixed INTEGER ray (a,b,h)→ξ(a,b,h) with base low triple, the high equation becomes ξ³(F1/p)+ξ²[h(a+b)−k a²]−1=0 mod p, at most three ξ residues because nonzero constant. However actual gcd(a,b)=1 already precludes any nontrivial positive common integer scaling (and primitive x likewise), so this is only a diagnostic for enlarged point lists, NOT a physical rarity gain.

A crude norm transfer does not reach the count: even in balanced coordinate box of lengths X_i~(ABH/p²)^(1/3), dual plane support with bounded product interval weights gives at best a trivial weighted plane mass controlled by one max atom X_i/p, so complete error O(√p X_i) need not save over volume. An ideal plane-average density 1/p would still only give error √p per ray. Also there are O(pK) rays at fixed p, and at cap even hypothetical uniform O(1) count per ray gives Z22, above required prime-averaged per-p Z16. The real task is a signed occupancy average across physical t,k,p and actual short lattice boxes, preserving masks; no such inequality proved. This is another exact reformulation rather than an assumption of independence, and connects the singleton high carry to a genuine sparse rational curve on each lattice.

Independent internal Review passed coefficient divisibility, gradient independence, complete Fourier support and primitive mask. No actual weighted aggregate or endpoint is inferred.
