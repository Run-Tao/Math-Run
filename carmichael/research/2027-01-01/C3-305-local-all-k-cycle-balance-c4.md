# C3-305: Local all-k cycle balance and prime-factor C4 exclusion

January 1, 2027. This is an exact geometric/arithmetic statement for the actual normalized full-equation graph, allowing k to vary. It is local in b,c and k; no claim that the global graph has high girth, or that partitioning these blocks improves the existing global count.

## 1. Graph, patch size and real h variation

Fix a~A, with b,c~B in comparable positive intervals, pairwise coprime labels, ρ=A/B≤1, k~K, H≈A²K/B. An edge between distinct bipartite vertices b and c is retained only for an actual normalized full equation

    hE=(1+a²k)s+a,   s=b+c, E=bc+a(b+c), h=ak−m>0.

Here m and h are in the usual positive hard boxes; in particular h~H, K=o(B), so H=o(a²). The congruence hE≡s+a mod a² has a unique residue because E is a unit modulo a². Hence the short h interval contains at most one possible h for fixed b,c, and the exact equation then determines k. Thus this is a simple graph, with one h and k label per edge. The bipartite copies remain distinct even if the b,c intervals overlap; no quotient by swaps is made.

Restrict b and c to intervals of diameters L_b,L_c≤L and k to an interval of diameter W. View the real function

    h(b,c,k)=k L_a(b,c)+η_a(b,c), 
    L_a=a² s/E≈a²/B,    η_a=(s+a)/E=O(1/B).

For real variables in the enclosing positive boxes,

    ∂_b(s/E)=−c²/E²,     ∂_c(s/E)=−b²/E²,
    |∂_b h|+|∂_c h| ≪ K ρ²,    |∂_k h| ≪ a²/B.

For example the extra η derivative is O(B^(-2)), harmless in the named hard scales. Thus the full h range across the patch has diameter at most

    ω=C_0 [Kρ²(L_b+L_c)+(a²/B)W]                              (1)

with C_0 a fixed box constant. A sufficiently small absolute c (or c depending on a fixed cycle length) and

    L≤c B/K,     W≤c/ρ                                       (2)

give ω arbitrarily smaller than a, since Kρ² L≪c Aρ and (a²/B)W≪c A.

## 2. Exact balance of all short cycles

The all-parity exact lower digit identity from C3-47/51 (or the elementary modulo-a² reconstruction) is as follows. Choose integer γ with 2γ≡a mod a², and write

    T(h)=h+γh²,    X(x)=x−γx².

Every actual edge satisfies T(h)≡X(inv_{a²} b)+X(inv_{a²} c) mod a². This is independent of k; k enters the full core only with coefficient a². For even a the labels b,c are odd and every actual h is even, so T(h)≡h mod a; the same reduction is immediate at odd a.

Consider a cycle of length 2r in the patch, alternating its edge labels with signs +,−. Every vertex occurs with opposite signs, hence

    Δh+γ Δ(h²) ≡0 mod a²,   in particular Δh≡0 mod a.

If r ω<a, the range estimate (1) gives |Δh|≤rω<a, so Δh=0 **as an integer**, not just as a modular relation.

Fix one real b,c point in the patch and let L_0=L_a at this point, so L_0≈a²/B. Throughout the patch

    h = k L_0 + ξ,    |ξ|≪K ρ²(L_b+L_c)+1/B.

If L≤c_r B/K with c_r sufficiently small for the prescribed r, then |ξ|<L_0/(4r) for sufficiently large boxes. Therefore the exact Δh=0 relation yields |L_0 Δk|≤2r max|ξ|<L_0. Since Δk is integral, Δk=0 as well. In particular under (2) with sufficiently small c_r, every cycle of length at most 2r satisfies exact alternating h and k balance. This is not a statement about longer cycles joining different patches; no additive vertex potentials on an entire global component are assumed.

## 3. C4 exclusion with a sufficiently large prime factor of a

Take a purported nontrivial rectangle b1≠b2, c1≠c2 in the patch, all four edges actual. Use the orientation

    Δh=h11+h22−h12−h21=0.

The exact mod-a² alternating separation above now gives γ Δ(h²)≡0 mod a². Multiplying by 2 gives a·Δ(h²)≡0 mod a², hence

    a | Δ(h²)=2(h11−h21)(h11−h12).

If a has an odd prime divisor p>ω, that prime divides the product of the two adjacent h differences. Since each magnitude is at most ω<p, one difference must be zero as an integer. Thus two distinct edges sharing a vertex have equal h. In particular this applies when a is prime and (2) has sufficiently small constant. Alternatively without a large prime factor, the stronger local width condition 2ω²<a also forces one difference to vanish directly; this usually permits fewer k values.

Equal adjacent h is impossible in these small b,c intervals. For a fixed a,b,h rewrite the full equation exactly as

    s X=h b²+a,    X=h(a+b)−1−a²k.

This follows from E=(a+b)s−b². The right side is positive. If two adjacent edges with the same b had the same h, their s values s,s'~B would differ by at most L_c, and

    |X−X'|=(h b²+a)|s−s'|/(s s') ≪ H L_c.

With L_c≤c B/K and H≈A²K/B, this is <a² for sufficiently small fixed c. But X−X'=−a²(k−k') is a multiple of a². Hence k=k', X=X', and the positive numerator forces s=s', i.e. the other endpoint c=c'. This contradicts a nontrivial rectangle. The argument is symmetric for shared c. Thus the indicated local all-k graph is C4-free.

## 4. Limit

The short-cycle balance and local C4 statement are exact structural constraints on actual full-k edges, and include varying k rather than only the already sparse fixed-(a,k) graphs. They do not rule out inter-patch C4s, C6s even in the patch, or cycles at arbitrary a/k scales. The elementary partition into rectangles of side B/K and k bands of width 1/ρ has too many pieces for the local C4-free extremal estimate to beat the existing divisor count. On the other hand, a genuine global C4 and C6 exclusion (or a comparable controlled-cycle bound) for the fixed-a all-k bipartite graph would give the B^(4/3) extremal scale, meeting the adjacent target B K ρ^(1/3) at balance. That stronger transfer is open. No global exponent or novel literature claim is made here.

## Independent audit

The inspiration reviewer independently passed the exact lower-digit parity identity, local derivative scales, short-cycle h and k balance, prime-factor C4 exclusion and divisor completion. The coordinator independently checked these steps. This is a local graph constraint; neither global high girth nor an improved global exponent is claimed.

## 5. Larger C4 boxes from the mixed real derivative (follow-up)

There is a stronger rectangle condition when a has an odd prime factor p and all distinct b vertices and distinct c vertices in the patch remain distinct modulo p. This only requires b and c interval diameters less than p, not a bound on the total h range. The proof also avoids the adjacent same-h uniqueness argument.

For L_a=a²s/E, the exact first derivative is ∂_b L_a=−a²c²/E². Differentiating in c gives

    ∂_c∂_b L_a
      = 2a² c[c(b+a)−E]/E³
      = −2a³ b c/E³,

hence |∂_c∂_b L_a|≪a³/B⁴ on the comparable boxes. For a rectangle with side lengths at most L_b,L_c, the alternating mixed L_a difference is bounded by this supremum times L_b L_c, by integration over the real rectangle. Fix a central k_0 in the k band. For the actual four edge labels h_i=k_i L_a(b_i,c_i)+η_a(b_i,c_i), their alternating sum obeys

    |ΔS|=|Δh|
      ≪ K a³ L_b L_c/B⁴ + W a²/B +1/B.                      (4)

Here the k_0 part uses the mixed derivative, the four terms (k_i−k_0)L_a are bounded individually by O(W a²/B), and |η_a|≪1/B suffices for the last term. Thus if

    L_b L_c ≤ c B⁴/(K a²),    W≤c/ρ,                        (5)

with c a sufficiently small fixed constant, then |ΔS|<a. The exact mod-a² additive separation, as before, gives ΔS≡0 mod a (including even a and its required parity), so ΔS=0. It then gives a|Δ(h²)=2(h11−h21)(h11−h12).

Reduce modulo the odd prime divisor p. On actual edges h≡inv_p(b)+inv_p(c) mod p from the first lower digit. Therefore the adjacent h differences on a nontrivial rectangle are, modulo p,

    h11−h21 ≡ inv_p(b1)−inv_p(b2),
    h11−h12 ≡ inv_p(c1)−inv_p(c2),

both nonzero units because the respective vertex residues are distinct and the labels are coprime to a. This contradicts p dividing their product. So the larger patch (5) is C4-free, with the additional condition that distinct vertices in each part have distinct residues modulo p (sufficient: L_b,L_c<p). At balance and prime a this allows symmetric side length O(B^(5/6)), larger than B/K≈B^(2/3). The k band still has width O(1/ρ); the partition into these patches still does not give a new global count.

For a rectangle already known to have exact alternating k sum zero, one may replace the middle term of (4) by W ρ²(L_b+L_c): subtract a fixed L_a reference from the terms k_i−k_0, since their alternating sum vanishes, and use |∂_b L_a|+|∂_c L_a|≪ρ². This additional observation requires the prior k-balance; it does not infer k-balance in an arbitrary larger patch. No C6 exclusion or inter-patch cycle estimate is asserted.

Review: the original local proof §§1–4 independently PASSed inspiration and coordinator. Section 5 is the mixed-derivative sharpening; independently passed by the inspiration reviewer and the coordinator; this remains a patch theorem only.
