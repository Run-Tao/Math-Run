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

Independent mathematical AI cross-check passed Sections 1–5. The uniform fixed primitive-u direction occupancy is divisor-bounded; no estimate for the number of occupied directions or generic nonzero second determinant is claimed. No external peer review.
