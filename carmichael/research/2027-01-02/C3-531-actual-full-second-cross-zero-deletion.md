# Actual full h=0 covariance: second-plane zero determinant deletion

January 2, 2027. Actual FULL off-factorial bound at maximal-G cap, on the remaining far-a region after the previously proved near-a pair deletion. This does not bound weak same-h collisions at nonzero residues. Uses inherited individual gcd(a,b+c)<X^(1/39) and elementary ST33 lattice divisor lemma, not PR14 quotient covering.

## 1. Common primitive physical u direction and exact full congruences

At fixed coprime distinct a1,a2~A, d=a2−a1, L=a1a2, consider two genuine full samples (q,s,t,m_i,k_i,u_i) and (q',s',t',m_i',k_i',u_i'), q=bc,s=b+c with positive coprime factors (similarly primed), each q or q' unit L; both full k integral in original K scale. Write n_i=a_i m_i+1, u_i=a_i k_i−m_i>0, and
  qt=L(m2−m1)−d, q't'=L(m2'−m1')−d,
  a1 u2−a2 u1=s t, a1 u2'−a2 u1'=s't'.
The t,t' are signed nonzero units L, |t|,|t'|≲T. All u_i,u_i'~U0=AM/B. Assume distinct physical q≠q' and the actual second cross-plane determinant D_c=u1u2'−u2u1'=0. (Equal q already controlled; no q,q' coprimality assumed.)

Set g=gcd(u1,u2)>0,g'=gcd(u1',u2')>0. The two positive integer u directions are collinear, so with gcd(v1,v2)=1 and positive v_i,
  u_i=g v_i, u_i'=g'v_i.
By symmetry orient g≥g', losing at most factor two. Let g~G. Since q u_i=s n_i+a_i, any common divisor of g and s divides both coprime labels, so gcd(g,s)=1. Hence g|t from s t=a1u2−a2u1. Similarly g'|t', gcd(g',s')=1. In particular g,g' units L (t,t' units), G≲T, and v_i≍U0/G. The nonzero integer
  D_v=a1 v2−a2 v1=s t/g=s't'/g'
is determined by the first full tuple. Thus possible s' are divisor-many positive divisors of |D_v|, retaining physical scales. This holds even if s=s'; no sign division of positive g or g' changes the statement.

Fix the first full tuple and any candidate s'. Let W'=q'g'. The exact full equation for the second tuple gives
  (q'+s'a_i)u_i' = s'a_i² k_i'+s'+a_i,
so
  v_i(W'+a_i s'g') ≡s'+a_i (mod s'a_i²).                        (1)
Put D_i=gcd(v_i,s'a_i²). If D_i does not divide s'+a_i discard this s'. Otherwise divide (1) by D_i and invert v_i/D_i modulo m_i^*=s'a_i²/D_i. This gives fixed residues r_i and integers l_i with
  W'+a_i s'g'=r_i+m_i^* l_i.                                   (2)
These l_i are affine labels, not the original m_i. The two equations determine the two variables W',g' uniquely because s' d≠0. For genuine positive g' and q'=W'/g', this gives at most divisor-many physical factors (indeed fixed sum/product gives ≤2), then the weak m' and k' uniquely. We retain all original full masks.

## 2. Small l rectangle and actual coupled lattice

Every prime dividing D_i must divide a_i: if p∤a_i and p|s'a_i², then p|s' so p∤s'+a_i, contrary to D_i|s'+a_i. Therefore D_i and d are coprime, since the original labels are coprime. Exactly, writing δ_i=gcd(a_i,s'), a_i=δ_i a0,s'=δ_i s0, the necessary divisibility implies
  D_i | gcd(s'a_i²,s'+a_i)
      =δ_i gcd(δ_i²,a0+s0) ≤δ_i³,
using gcd(a0+s0,s0 a0)=1. Also D_i≤v_i≲U0/G. Retain the inherited individual gcd mask δ_i < X^(1/39) on both actual physical rows. (Alternatively the equal valuations of s,s' at primes in L follow from D_v=s(t/g)=s'(t'/g') with the multipliers units L.)

Since 0<g'≤O(G), q'~Q, s'~C, and A≲B, (2) puts l_i into an interval of length
  O((Q+a_i s')G/m_i^*) ≪ B G D_i/A².
Its position may vary; only the interval length matters. Between ANY two genuine candidate l pairs, subtract (2), eliminate W', multiply by D1D2 and divide the actual integer factor s':
  a2² D1 Δl2−a1² D2 Δl1 = d D1D2 Δg'.                           (3)
Thus differences lie in the integer lattice defined by one linear congruence modulo |d|, whose two coefficients are units modulo |d|. It has determinant exactly |d| (surjection to Z/|d|Z). If any genuine candidate is present, all candidates lie in its translate of this lattice; no independent existence assertion.

For a translated rectangle with both side lengths O(U) and U≥1, an integer lattice of determinant |d| contains O(1+U+U²/|d|) points. For example use a Euclidean Gauss-reduced basis, lengths λ1≥1, λ2≍|d|/λ1, λ1≤λ2. Each coordinate count is O(1+U/λ_i), and expand their product. The same bound follows if only a rank-one line meets the rectangle; arbitrary translates do not alter coordinate width. At cap
 X=Z99,A=Z13,B=Z15,C=Z17,M=Z18,Q=Z32,T=Z12,U0=Z16,
put G=Z^γ with 0≤γ≤12 up to constant dyadic margins. The bounds on D_i give
  B G D_i/A² ≪ min(Z^5, Z^(γ−44/13)),
since X^(3/39)=Z^(99/13). In the far-a (|d| ≳ Z10) region, U=1+Z^min(5,γ−44/13) satisfies U²/|d|≪1, so the second physical samples per fixed first FULL pair are
  ≪ X^epsilon (1+Z^min(5,γ−44/13)).                             (4)
The divisor-many s' choices are included. This count does not use C=0; it closes D_c=0 independently of C. It does not require q and q' coprime.

## 3. Count first full pairs with common u content, actual ST33 transfer

Fix a genuine first vertex (a1,b,c,m1,k1,u1). There are divisor-many g~G dividing u1. A second actual label with common content g satisfies u2 divisible by g. Its exact weak equation becomes
  (qg) v2=s n2+a2, n2=a2 m2+1.
Here gcd(qg,s)=1, M≪qg, and g positive. Apply the elementary ST33 lattice-short-divisor lemma to the modulus qg, whether or not qg is a physical factor product. To recall the proof: on coordinates (n/(AM),a/A), the lattice qg|s n+a has determinant qg/(A²M). A Gauss shortest vector (n*,a*) has |n*|≲sqrt(M qg)<qg (strict cap), hence a*≠0 because gcd(s,qg)=1. Its transversal coordinate y has O(1+sqrt(A²M/(qg))) possible values. For y≠0 the exact determinant and n=a m+1 imply a|±(qg)y−a*, a fixed nonzero integer since |a*|≲sqrt(qg/M)<qg. Divisor-many a, then remaining coordinate fixed since a*≠0. For y=0 primitive gcd(n,a)=1 gives only ± shortest primitive vector. Hence at most X^epsilon(1+sqrt(T/G)) weak a labels. All first full constraints retained on the subset. The independent fixed-k bound gives O(X^epsilon K) labels per physical q,s (enumerate k then q+s a divides q² k+s²−q, nonzero). Thus first full pairs at g~G total
  ≪ X^epsilon BM min(K,1+sqrt(T/G)),
using inherited actual vertex count BM. No summation over every integer g is charged: g is a divisor of u1 for each fixed actual vertex.

## 4. Cap exponent and precise deletion

Multiply (4) and §3. At g~G=Z^γ, 0≤γ≤12, the cap exponent is at most
  33 + min(5,6−γ/2) + max(0,min(5,γ−44/13)).
For γ≤2 it is ≤38. For 2≤γ≤44/13 the second term is 6−γ/2 and the last zero. On 44/13≤γ≤109/13 it is increasing with slope 1/2; on 109/13≤γ≤12 decreasing with slope −1/2. The maximum is at γ=109/13 and equals
  44−109/26=1035/26≈39.8077 < 42.
All dyadic boundaries and fixed size factors absorbed in X^epsilon. The factorial target for true h=0 across distinct physical samples at fixed coprime a labels is Z42, so this entire D_c=0 branch on the far-a cap region is strictly within budget. Near-a |d|≲Z10 pairs were handled by their own direct pair count, so one can restrict the surviving label pairs to far-a before forming factorial covariance (do NOT assert a covariance bound for already directly deleted near-a pairs). The true h=0 off energy suffices by n≤1+sqrt(n(n−1)) and Cauchy over ordered a pairs.

This result is for actual full rows, not arbitrary equal nonzero h or prime assumptions. It closes the second cross-plane zero determinant, together with prior C=0 and same-q/same-w/high-q-gcd deletions. Generic C D_c≠0, distinct q, small common q-gcd remains open. Independent mathematical AI cross-check passed the stated scope.

## 5. Affine-line divisor refinement: all occupied primitive physical-u directions have subpower multiplicity

The preceding l-lattice has an additional true-product rigidity. Fix coprime distinct far-a labels and ANY occupied primitive positive direction v=(v1,v2), gcd(v1,v2)=1, of a genuine FULL sample (not necessarily chosen through a covariance). Write its u_i=g v_i, g>0. As in §1, gcd(g,s)=1, g|t, g unit L, and D_v=a1v2−a2v1=s t/g≠0. Thus s divisor-many, and g~G≤T with v_i≍U0/G. The full equations give at each fixed v,s exactly the same residue classes as (1),(2), with unknowns W=qg,g and m_i^*=s a_i²/D_i, D_i=gcd(v_i,s a_i²). Reject D_i∤s+a_i. Differences of admissible l pairs lie in the determinant-|d| lattice (3), and coordinates have widths O(U), U=1+min(Z^5,Z^(γ−44/13)) on the cap with inherited gcd masks. Thus U≲Z5 and |d|≳Z10.

Use a Euclidean Gauss-reduced integer basis of this lattice. The second length λ2 is at least c sqrt(|d|) (λ1≤λ2 and determinant≈λ1λ2, fixed constants). Hence the translated rectangle of width U lies in O(1+U/λ2)=O(1) parallel affine lines along the primitive shortest basis vector: the transverse coordinate has that bounded range. This is true even when the rectangle intersects rank-two independent points; no blanket rank-one assertion. The two equations (2) map each l-line to an affine line in (W,g) by an invertible rational affine map (determinant s d≠0). We count genuine integer points on each such line, preserving all physical masks.

If there are two points on this line with distinct g, choose any such actual pair with integer differences ΔW,Δg, and define the fixed integer
  I=Δg W−ΔW g
constant along the line. Its height is polynomial in X. The genuine identity W=qg gives
  I=g(Δg q−ΔW).
If I≠0, g is one of its divisor-many positive divisors and, since Δg≠0, each determines W and q uniquely. If I=0, q=ΔW/Δg is constant along the entire line. At fixed q,s,a labels genuine weak m_i are unique in their O(M)=o(q) intervals, hence u_i and g unique; physical factors at fixed sum/product also unique up to order. Thus this line gives divisor-many actual full samples in either case. The proof uses actual W divisible by g, not a generic lattice point count.

If all actual points on a line have the same g, then their W differences are multiples of lcm(m_1^*,m_2^*). Since gcd(a1,a2)=1, gcd(m_1^*,m_2^*)≤s (each m_i^* divides s a_i²). Therefore
  lcm(m_1^*,m_2^*) ≥ s L²/(D1 D2) ≳ C L² G²/U0²,
using D_i≤v_i≲U0/G. At cap this is Z^(37+2γ), whereas W=O(QG)=Z^(32+γ), with strict margin for all 0≤γ≤12. So at most one W occurs. The same conclusion if a line has 0 or 1 actual point. No arbitrary gcd of q,s' or cross q's involved.

Sum over divisor-many s and dyadic g; the result is O(X^epsilon) genuine full physical samples per fixed primitive direction v and fixed far-a label pair, uniformly across g (and always retain actual m/u/k intervals, coprime physical shape and individual gcd masks). This strengthens simple lattice occupancy §2, and on D_c=0 h0 covariance all off pairs at fixed labels share exactly the same primitive positive direction. Consequently E_off(D_c=0)≪X^epsilon S, where S is the actual surviving full pair count, a self-dependent bound with no reliance on the old BM/K scale or §3 lattice first-pair cap. It is still only the D_c=0 sector; generic nonzero directions need their OCCUPIED direction count or signed cross-direction mean. Counting the full box of primitive v is not an endpoint proof. Independent mathematical AI cross-check passed the stated scope.

### General-box form of the affine-line fiber theorem

The same proof gives a useful non-cap statement, without needing |d|≳Z10 or the cap identity T=Z12. Assume usual actual positive dyads A≤B≤C, Q=BC, M=o(Q), U0=AM/B (and actual u_i≍U0 on the chart), T=A²M/Q with actual signed nonzero t=O(T). Fix coprime distinct a1,a2~A, d=a2−a1≠0, fixed positive primitive v and g~G in original allowed g|t. As before s divisor-many of the fixed nonzero D_v. For each s retain only compatible D_i=gcd(v_i,s a_i²)|s+a_i. Put
  U=1+max_i(B G D_i/A²).
The exact l intervals have widths O(U) since (Q+a_i s)G D_i/(s a_i²)≪ B G D_i/A² (A≤B and s≍C). Different widths may be bounded by their maximum; no aspect ratio assumption on the actual rectangle. The same unit-coefficient lattice congruence has determinant |d|. For arbitrary translated rectangle, in a Gauss basis the transverse coordinate width is O(U/λ2)≪U/√|d| (basis angle bounded below), hence O(1+U/√|d|) affine lines. On each varying-g line the exact invariant I in §5 gives divisor-many actual q,g, including I=0 fixed physical q,s and unique full lifts. On a same-g line the W differences are multiples of lcm(m_i^*)≥s L²/(D1D2). Since D_i≤v_i≪U0/G, the interval |W|≲QG has at most
  O(1+QG D1D2/(s L²)) ≪ 1+M²/(A² B G)
representatives. Here the last simplification substitutes Q=BC, s≍C, L≍A², U0=AM/B, without a sign or strict inequality assumption. Thus per fixed primitive v and dyadic G, after divisor-many s choices (or bounding U uniformly over those actual s), the genuine full physical sample multiplicity is
  ≪ X^epsilon (1+U/√|d|)(1+M²/(A² B G)).                    (6)
One may take D_i≤min(U0/G,gcd(a_i,s)^3) or the existing individual gcd mask in U. If the branch is occupied, v_i and g positive; no false +1 elimination at small G or short widths. At cap the two factors are O(1) for far |d|≳Z10 and inherited gcd(a_i,s)<X^(1/39), reproducing §5. In other boxes use actual terms of (6); no claim they are always subpower. This is only fiber multiplicity per OCCUPIED primitive direction, not a bound on their number, and does not control generic unequal-direction covariance. Independent audit of general scale simplification and arbitrary rectangle requested.

## 6. Primitive-direction linear delta projection, including nonunit s, and physical discriminant

This is a separate exact necessary projection from the reviewed direct polynomial u_1 residue (C3-540), not a bound on occupied directions. Keep a coprime pair a1,a2, d=a2−a1, H=a1+a2, L=a1a2, primitive positive v=(v1,v2), g>0 with g|t, τ=t/g unit L, D_v=a1v2−a2v1=sτ, E_v=v2−v1. Set W=qg. Thus qt=Wτ and Lδ=Wτ+d. Every actual u1=g v1 satisfies the direct U_R congruence modulo a1L from that note:
  g v1≡−a1[t dbar_L+X dbar_L²(Hδ+X)]−Dbar X (mod a1L),
  t=gτ, X=s t=g D_v, Dbar=dbar_(a1L).
Because g is unit L, it is also unit a1L. Divide by g modulo a1L and use D_v+d v1=a1 E_v. Divide the actual integer factor a1 and multiply by d² modulo L. The result is the simple polynomial condition
  H D_v δ ≡ −g D_v²−d(E_v+τ) (mod L).                          (7)
No inverse of a moving s has been introduced in the derivation. Conversely (7) by reversing these exact unit/integer steps is equivalent to the direct partial U_R congruence for this primitive direction.

Let c_s=gcd(s,L). Since H and τ are units L, gcd(H D_v,L)=c_s. Thus compatibility is simply c_s|E_v+τ (d unit L, c_s|D_v). If compatible, divide the true factor c_s and solve (7) to determine δ modulo L/c_s. This includes nonunit s. The usual retained individual gcd mask gcd(a_i,s)<X_total^(1/39), together with coprime labels, gives c_s<X_total^(2/39). At cap X_total=Z99,L~Z26, so L/c_s≫Z^(272/13)=Z20.923...≫M=Z18. Consequently for fixed v,g,τ (τ divisor D_v, s=D_v/τ positive and actual), there is at most one δ in the required signed O(M) interval. Reconstruct W=(Lδ−d)/τ, q=W/g; require integral positive dyadic q, unit L, and physical square discriminant s²−4q with b,c positive coprime in their true dyads. Kappa congr Lκ≡gD_v+a1δ (mod d) is another necessary condition with its actual short gap. All remaining exact full congr and interval masks must be imposed unless using the reviewed joint partial equivalence. In particular the unique candidate need not exist. No division of τ modulo q is made. At fixed s,τ,g, admissible primitive directions are on a line v2=(sτ+a2v1)/a1 with steps (a1,a2); E_v varies in steps d. The compatibility c_s|E_v+τ therefore puts the line parameter in one residue class mod c_s, yielding at most O(1+U0/(A G c_s)) possible directions before other congruences. This is a bound for fixed s,τ,g, not summing all such physical parameters.

For clarity on the physical discriminant in the s-unit case only (not needed for the previous uniqueness), multiplying (7) by L and substituting Lδ=Wτ+d gives
  g H s τ² q + L d E_v ≡−H d sτ−L g s²τ²−L dτ (mod L²).
With s,g,H,τ all units L, the coefficient g H s τ² is unit L²; hence q is one affine residue modulo L² in E_v. Since q= b(s−b), this is a quadratic congruence with actual short b interval, not an independent root variable. In particular for two candidates at fixed s,τ,g and line-parameter difference Δj,
  q_2−q_1 ≡−L d² overline(g H s τ²)_(L²) Δj (mod L²).
The ordinary raw congruence q t+d≡0 mod L fixes the same q class mod L (t=gτ unit), so write q=q0+L k, k in a box of width O(Q/L). Then k and the primitive line coordinate j lie in an affine lattice with determinant L (one linear congruence modulo L, coefficient on k unit), with widths O(Q/L), O(U0/(A G)). At cap Q/L=Z6, U0/(A G)=Z^(3−γ); area≪Z9≪L. This can be covered by Gauss-shortest-vector lines as usual, but the trivial bound per s,τ,g is already the line width, and the actual b(s−b) square condition/summation over s,τ,g is not evaluated here. Do NOT invert the analogous coefficient modulo L² in nonunit s cases; the direct linear delta class modulo L/c_s above remains valid without that extra step. The missing estimate is an occupied-direction or actual summed physical-discriminant count, not another per-direction divisor recovery. Independent mathematical AI cross-check passed the stated scope.

### Genuine fixed-cell rank-one and quadratic root count (unit s)

At fixed s,τ,g with gcd(s,L)=1 on the cap, the (j,k) difference lattice from §6 has determinant L. All candidate differences lie in the doubled rectangle of widths O(J_v), O(K_q), with J_v=1+U0/(A G) and K_q=1+Q/L. Since J_v K_q≪L by strict exponents, any two independent difference vectors would have nonzero integer determinant a multiple of L yet absolute size O(J_v K_q)=o(L), impossible. Thus if multiple candidates occur they lie on ONE affine lattice line (not just O(1) lines here). Choose its primitive lattice step (j_*,k_*) (both coordinates integers, not necessarily both integers coprime in the ambient lattice because the step is primitive in the difference lattice). If k_*=0, q=q0+Lk is fixed, hence at most divisor-many (indeed a fixed ordered factorization and unique genuine weak/full lifts) actual samples. If k_*≠0, all q values on the line satisfy one residue modulo m=L|k_*|, so the true physical b satisfies
  b(s−b)≡q_base (mod m).
For arbitrary composite m there are O(X^epsilon (1+B/√m)) such b in the actual interval. Elementary proof: set x=2b−s; necessary x²≡s²−4q_base mod 4m. For each prime power p^e dividing 4m, if discriminant is 0 mod p^e, solutions lie in class 0 mod p^ceil(e/2). Otherwise valuation must be even 2h<e; after factoring p^h, a unit square root has at most 2 classes for odd p (at most 4 for p=2), giving x in at most 4 classes modulo p^(e−h)≥p^(e/2). CRT therefore gives ≤X^epsilon classes each of modulus at least √(4m); x interval length O(B) and parity restriction can only reduce. This bounds the physical b count uniformly in square discriminant singularity. For each actual b, c=s−b and all genuine m,u,k lifts unique. It gives fixed s,τ,g multiplicity
  ≪ X^epsilon min(1+J_v, 1+B/(A√|k_*|))
when k_*≠0 (the primitive v-line itself has at most O(J_v) possibilities). In particular ≤X^epsilon(1+B/A)=Z^{2+epsilon} at cap, or divisor-many if |k_*|≫(B/A)². The modulus is actual and not a free-period assumption. This proof is only the unit-s fixed-cell branch; for nonunit s retain earlier δ uniqueness/compatibility, not this L² affine congruence. No summed s,τ,g bound follows from it. Independent mathematical AI cross-check passed the stated scope.

### Fixed-cell rank-one count for nonunit s, without any L² inverse

The preceding unit-s physical discriminant conclusion in fact extends through the nonunit compatibility by a different, valid reduction. Set c_s=gcd(s,L), as in (7). At fixed s,τ,g, D_v=sτ is fixed and compatible primitive v directions lie on their integer line. Let E_v=E0+d c_s z, where E0 is any compatible member of that line and z integer; if none, no candidates. The width of z is O(1+U0/(A G c_s)). Divide (7) by the actual factor c_s, obtaining
  (H D_v/c_s) δ ≡ −[gD_v²+d(E0+τ)]/c_s−d² z (mod L/c_s).
The coefficient is a unit L/c_s, so this is affine in z. The usual raw q class q=q0+L k gives δ=δ0+gτ k (integer δ0 from q0, t=gτ); gτ unit L/c_s. Thus k is affine in z modulo L/c_s. The difference lattice in (z,k) has determinant L/c_s regardless of residual coefficient gcds. At cap its rectangle side lengths K_q=1+Q/L≈Z6 and J_z=1+U0/(A G c_s), product ≪L/c_s: after multiplying by c_s, the upper bound is O(Z6 c_s+Z9/G), with c_s≤Z^(66/13) and total ≪L. Hence again all differences are rank at most one. This strict area argument is valid even when the z width is O(1).

If multiple candidates, q varies in residue mod L|k_*| along a primitive lattice line (or q is constant). The exact same physical quadratic-root argument from the preceding paragraph applies to this true modulus, including composite factors and arbitrary d. Thus fixed-cell count is ≤X^epsilon min(J_z,1+B/√(L|k_*|)) when k_*≠0, or unique physical sample at fixed q. In particular generic upper Z2 cap for arbitrary s overlaps obeying the inherited individual gcd masks. This never inverts an invalid coefficient modulo L² in the nonunit s branch. It still does not count occupied singleton s,τ,g cells or solve generic off covariance. Independent mathematical AI cross-check passed the stated scope.

### Divisor-many fixed physical (s,τ,g) cells via the true weak equation and a primitive step

There is a further refinement of the preceding *actual full* fixed-cell count: the weak equation itself removes the remaining B/A factor, uniformly even for nonunit s. Keep the rank-one lattice from the previous subsection. If fewer than two candidates, nothing to prove. Otherwise choose its primitive integer lattice step (z_*,k_*) and index h∈Z along the line through one genuine actual reference ((h=0)). The direction and q then vary as
  v_i(h)=v_i(0)+a_i c_s z_* h, q(h)=q(0)+L k_* h.
The |h| range is O(1+U0/(A G c_s)) unless z_*=0; in the latter case q difference modulus L/c_s forces k-difference either 0 or ≥L/c_s, impossible in K_q≪L/c_s, so no multiple actual points (alternatively fixed direction already unique up to divisors). If k_*=0, q,s fixed, actual lifts unique as before.

Choose fixed integer Bezout coefficients r1,r2 with a1 r2−a2 r1=1, and put J(h)=r2 v1(h)−r1 v2(h)=J0+c_s z_*h. Since the genuine weak q g v_i=s n_i+a_i, the combined exact weak equation gives q(h)g J(h)≡1 modulo s. In particular q(0),g,J0 are all units modulo s. Expand and subtract the h=0 equality; cancel only the unit g modulo s. Every actual h then satisfies
  h(A_0 h+B_0)≡0 (mod s),
  A_0=L k_* c_s z_*,
  B_0=q(0)c_s z_*+L k_* J0.                                     (8)
The common content of this quadratic is controlled much more strongly than an arbitrary discriminant. For any prime p let ℓ=v_p(L), f=v_p(s), c=min(ℓ,f). A primitive step in the lattice k≡μ z mod L/c_s has min(v_p(k_*),v_p(z_*))≤ℓ−c: otherwise simultaneous division by p remains in the lattice (at p both divided coords remain multiples of p^(ℓ−c); at other primes p is a unit), contrary to primitivity. If f≤ℓ then any common p-content modulo s is at most p^f, which divides p^(2c). If f≥ℓ (incl ℓ=0), c=ℓ, so at least one of k_*,z_* is p-unit. If exactly one is a unit, the two terms of B_0 have distinct valuations and v_p(B_0)=ℓ because q(0),J0 are p-units. If both units, v_p(A_0)=2ℓ regardless of cancellation in B_0. (Zero coordinates are treated with infinite valuation, also covered.) Thus
  D_poly=gcd(A_0,B_0,s) divides c_s².
Divide (8) by D_poly to the modulus s/D_poly; composite quadratic is now primitive primewise: at any prime power either leading A_0/D_poly is a unit, or constant-in-parenthesis B_0/D_poly is a unit. In the latter case where A is nonunit the quadratic h(Ah+B) has only h≡0 mod the prime power. In the former case complete the square (with bounded extra 2-adic factors as in the quadratic-root argument above): solutions lie in divisor-many residue classes each of modulus ≥sqrt(prime power). CRT gives O(X^epsilon) classes modulo at least sqrt(s/D_poly)≥sqrt(s)/c_s. At cap inherited c_s≤Z^(66/13) implies this modulus is at least Z^(89/26)=Z^3.423..., while |h| width is O(1+U0/(A G c_s))≪Z3. Strict margin, hence divisor-many h, and each yields unique actual physical q,s,b,c and original m,k. The fixed (s,τ,g) cell therefore has O(X^epsilon) true full samples for ALL s (with inherited gcd pruning), not merely the Z2 bound for the enlarged discriminant projection. This refinement uses the genuine weak equations and primitive lattice step, so cannot be applied blindly to a polynomial-only enlargement. It remains a fixed-cell multiplicity theorem; no bound on the number of occupied singleton cells or generic direction count. Independent mathematical AI cross-check passed the stated scope.

Independent mathematical AI cross-check passed Sections 1–6, including true weak quadratic fixed-cell refinement for all s overlaps and prime-power root classes. No count of occupied physical cells/directions or generic pair sector is claimed, and no external peer review.
