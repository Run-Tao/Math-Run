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

## All-gcd composite extension to reduced S1² (local transform only)

Combine the reviewed positive relaxation in physical-high-digit-affine-line-discrepancy: S=a+b+c, R=a²+ab+b², g=(R,S)=(P,S)|k, S1=S/g, k1=k/g, R1=R/g unit mod S1. Actual gcd(a,g)=1. For each of divisor-many roots t_g mod g with t_g²+t_g+1≡0 (take t_g=0 for g=1), write b=t_g a+g y. Then
 Q_g(a,y)=R/g=((1+t_g+t_g²)/g)a²+(1+2t_g)ay+g y²
is an INTEGER homogeneous quadratic polynomial. Actual divided equation implies modulo S1²
 F′=F1′+S1 E, F1′=k1 a³−h Q_g(a,y), E=h(a+t_g a+g y)−g k1 a²−1.
This is precisely the relaxed reduced modulus, not equivalence with stronger g S1² or exact equality. Q_g(a,y) unit mod S1 as above.

For every local p^e||S1 the pair (a,y) is unimodular mod p (if both divisible p then also b; gcd(a,b)=1). Choose local chart a unit if so, otherwise y unit. In chart a unit put local v=(1,t,k1/Q_g(1,t)), t=y/a; in y unit put v=(t,1,k1 t³/Q_g(t,1)), t=a/y. The denominator is unit because actual Q_g(a,y) is unit and scale coordinate unit. Mod p^e low relation F1′=0 then forces (a,y,h)=(unit scalar)·v. No inverse of k1 or of a in the nonunit chart. CRT combine these projective masks, at most 2^ω(S1) charts, into v unimodular over Z/S1 and scalar ℓ unit. Lattice
 Λ={w∈Z³: w mod S1 in (Z/S1)·v}
has index S1² (ray injection since locally one of coords unit). Actual gcd(a,b)=1 implies gcd(a,y,h)=1 since common factor of a,y divides a,b, hence lattice coordinate x primitive; not converse.

Choose integer lift and basis T with T=v c^T+S1 D. As before homogeneous substitution modulo S1 proves all polynomial coefficients of F1′(Tx) divisible by S1. Put ℓ=c^T x,
 ℓ′=(F1′(v)/S1)ℓ+∇F1′(v)·D x mod S1,
 E2=h(a+t_g a+g y)−g k1 a² homogeneous quadratic.
Exact Taylor over Z divided by S1 then reduced gives
 F′(Tx)/S1 ≡ℓ²[ℓ′+E2(v)]−1 mod S1.
This holds over all composite moduli and even p=2,3 since coefficient identity integral. Independence over each local ring: choose Z_p basis of this lattice (v,p^e w2,p^e w3), where (v,w2,w3) unimodular (v has unit coordinate); locally any other lattice basis differs by GL3(Z_p). In adapted basis ℓ first coordinate, and coefficients of ℓ′ on the other two reduce to gradient dot w2,w3. Gradient annihilates v mod p by Euler and its h derivative is −Q_g(v) unit; at least one transverse coefficient unit. Thus pair (ℓ,ℓ′) extends to invertible linear coordinates over Z/p^e and CRT over Z/S1. Free axis z. Neither primitivity nor exact masks assumed in the complete transform.

Complete unnormalized Fourier transform of high cylinder vanishes outside module span(ℓ,ℓ′). On phase αℓ+βℓ′+δz with δ=0 it is
 S1 e_{S1}(−β E2(v)) Σ_{u unit mod S1} e_{S1}(αu+β/u²).
For zero α,β it is S1 φ(S1), β=0 gives Ramanujan sum S1 c_{S1}(α) exactly. Uniform local composite estimate
 |Σ_{u units mod M} e_M(αu+β/u²)|≪ C^ω(M) √(M gcd(α,β,M)), M=S1,
with absolute C. Here is complete prime-power justification:

For p^e set d=min(v_p(α),v_p(β),e). If d=e trivial φ(p^e)≤p^e. Otherwise pull out p^d and sum primitive pair α′,β′ modulo p^f, f=e−d. For f=1,p>3 usual inverse-square Laurent Weil (or Ramanujan if β′=0), bound ≤3√p; p≤3 trivial constant. For f≥2, derivative of phase α′u+β′u^-2 is α′−2β′u^-3. At even f=2m split u=u0+p^m v, sum v=p^m iff derivative zero mod p^m, else zero. If p>3 primitive pair either both units or derivative unit; both units give at most 3 simple roots of α′ u³≡2β′ mod p^m. At odd f=2m+1, split u=u0+p^m v with v=v0+p w (u0 modp^m unit, v0 modp,w modp^m). Taylor through quadratic mod p^f valid for m≥1 (third term divisible p^(3m)≥p^f). w sum p^m forces derivative zero modp^m; then v0 sum quadratic Gauss √p because 6β′u^-4/2 unit p>3. Thus ≤3 p^(f/2). For p=3 primitive pair either both units or no roots; unit cube equation modulo 3^m has ≤3 roots (unit group cube kernel ≤3), so even bound same. For odd split instead u=u0+p^(m+1)v, u0 modp^(m+1), v modp^m, derivative test modp^m; at most p times the previous root number, bound ≤3√p p^(f/2) constant since p=3. For p=2 derivative congruence α′u³≡2β′ mod2^m: if α′ odd impossible for m≥1; primitive otherwise β′ odd, for m≥2 divide by2; if α′/2 odd cube map on odd units modulo 2^(m−1) bijective (3 coprime to 2-group order), giving at most2 lifts modulo2^m, else impossible. m=1 has ≤1 odd residue. Same even split and odd trivial-last-digit bound constant. All Taylor expansions on units are valid p-adically with integer binomial coefficients for u^-2. Multiplying p^d gives O(p^((e+d)/2)) and CRT tensor proves claim (unit CRT frequency scaling doesn't change gcd). Hence full cylinder transform ≤C^ω(S1) S1^(3/2) sqrt(gcd(α,β,S1)) away from exact axis if desired, all exceptional primes included. This is local complete estimate only.

The physical region a~A,b~B,h~H becomes a skew parallelepiped in (a,y,h) of volume ABH/g (integer map b=t_g a+g y det g), so normalized volume per low lattice is ABH g/S². Each p^e chart has first-digit ray label t as above, total O(S1 2^ω(S1)) rays per g,k1 before physical masks. No complete transform bound alone controls weighted support across these varying lattices; no composite high-order aggregate theorem asserted.

Independent mathematical AI cross-check passed the prime and composite all-gcd local cylinder statements, including the exceptional prime-power cases. The weighted global mean remains open; this is not external peer review.
