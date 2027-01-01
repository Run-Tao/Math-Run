# A conic/overlap normal-height count and a low-normal full-k aggregate

2027-01-01. This is a genuine all-label, all-row third-moment estimate in a specified noncollinear normal-height sector. It applies to overlapping denominator labels and retains actual q=bc,s=b+c. It is not a full ordinary third moment or proof of the endpoint.

## 1. Uniform count of denominator triples by primitive normal height

Let A≤a_1<a_2<a_3<2A. Put g=gcd(a_1,a_2,a_3), and write a_i=g x_i with gcd(x_1,x_2,x_3)=1, x_i≈U≈A/g. Define h'=gcd(x_2−x_1,x_3−x_2), x=(x_2−x_1)/h', y=(x_3−x_2)/h', gcd(x,y)=1, and J=max(x,y). The original primitive reciprocal normal is
    ν=(a_1 y,−a_2(x+y))/z, z=gcd(a_1 y,a_2(x+y)),
with coefficient height ||ν||≈V in a dyadic bin. This is unchanged by scaling the triple by g. Extend it to primitive (v_1,v_2,v_3)=(ν_1,ν_2,−ν_1−ν_2). All three components are nonzero (distinct ordered labels), sum to zero, and
    Σ v_i/a_i = Σ v_i/x_i =0.
In particular at least two component magnitudes are ≍V.

Let L'=lcm(x_1,x_2,x_3), and let
    c_1=L'/x_1−L'/x_3,   c_2=L'/x_2−L'/x_3.
Their gcd is h'. Indeed at a prime dividing any x_i, primitivity ensures a minimum valuation zero and a positive maximal valuation. Hence among L'/x_i there is both a p-unit and a nonunit, so p cannot divide both differences. The same prime cannot divide all x_i differences. At primes dividing none of the x_i, each difference c_i has exactly the p-valuation of x_3−x_i since the multiplying reciprocal numerator is a p-unit. This proves the identity. Consequently
    ||ν|| ≍ L' J/U².
Let P_pair=∏_{i<j} gcd(x_i,x_j)=x_1 x_2 x_3/L'. The pair gcds are pairwise coprime by primitivity (at most two labels share a given prime). Thus
    P_pair ≍ U J/V.                                   (1)

**Support count.** Fix normalized x,y with max≈J, giving O(J²) choices. All x_i are coprime to h', otherwise a common prime of h' and one label divides every label. Therefore G_12=gcd(x_1,x_2) divides x, G_23=gcd(x_2,x_3) divides y, and G_13=gcd(x_1,x_3) divides x+y. Choosing the three support factors costs O_ε(X^ε), since each is a divisor of a nonzero polynomial-height gap. There are O(U/J) h' choices. For a fixed h', the value x_3 lies in one congruence class modulo P_pair:
    x_3≡0 mod G_13 G_23,   x_3≡h'(x+y) mod G_12.
These are compatible CRT moduli because the pair supports are mutually coprime. There are O(1+U/P_pair) x_3 in the box, and the other labels are determined. By (1), summing J in dyadic bins gives
    # primitive label triples at (U,V) ≪X^ε (U²+U V). (2)
Indeed in each J-bin the bound is X^ε U J(1+V/J)=X^ε(U J+U V), and J≲U.

**Independent conic count.** For fixed (v_1,v_2,v_3) the primitive label relation is the nonsingular ternary quadratic form
    Q_v(X_1,X_2,X_3)=2(v_1 X_2 X_3+v_2 X_1 X_3+v_3 X_1 X_2)=0.
The symmetric integer matrix has zero diagonal, off-diagonal entries v_i, and determinant 2v_1v_2v_3≠0. The gcd of its 2×2 minors is 1: its principal minors include −v_i², and gcd(v_1,v_2,v_3)=1. Browning–Heath-Brown, “Counting rational points on hypersurfaces”, J. reine angew. Math. 584 (2005), 83–115, Corollary 2, author manuscript https://ora.ox.ac.uk/objects/uuid%3A3b42f877-6877-4048-bc0b-1dfadbf85b41/files/m35442d78952e134971b84fceaf36990d , states for a non-singular integral ternary quadratic form, matrix determinant Δ≠0 and gcd of its 2×2 minors Δ_0, in a box with widths B_i, the primitive zero count is bounded by a constant times
    τ(|Δ|)[1+(B_1 B_2 B_3 Δ_0^{3/2}/|Δ|)^{1/3}].
Applying it here with all B_i≪U gives ≪X^ε(1+U/|v_1v_2v_3|^{1/3}). If the smallest component magnitude is in a dyadic shell L, the other two have magnitudes ≍V. There are O(V L) such ordered integer coefficient triples, since they sum to zero. Consequently the count summed over these normals is ≪X^ε[V L+U V^{1/3}L^{2/3}]. Summing dyadic L≤O(V) yields the independent primitive count
    ≪X^ε (V²+U V).                                    (3)
The constants are uniform in the polynomial-height integer input.

Taking the minimum of (2) and (3) bounds primitive triples at (U,V) by O_ε(X^ε U V), in both regimes U≤V and U≥V. Finally there are O(A/U) common scale values g in a dyadic U-bin. Summing U gives the all-overlap denominator-label theorem
    # {ordered dyadic label triples with primitive normal height ≈V}
        ≪_ε X^ε A V.                                  (4)
The proof does not assume pairwise coprime a_i.

## 2. An endpoint-compatible aggregate sector

Use distinct a labels, positive m_i≈M, k_i≈K=M/A, actual rows q=bc≈Q≈B², s=b+c≈B, unit masks as in the absolute surface note, and common a dyadic box. Write r=ν·(m_1−m_3,m_2−m_3)/q. Restrict to r≠0; the separate reciprocal-collinearity class is not part of this count. A nonzero r enforces V≳Q/M, and there are O(V M/Q) possible signed r values. Choose the two k differences E_1,E_2 in O(K²) ways; they determine W=ν·E. No uniqueness of E for W is needed when counting them directly.

The independently audited all-absolute-k surface bound in “Summing all absolute k-levels through an anisotropic surface cover” gives O_ε(X^ε B^γ) actual rows for each such fixed label triple and (r,W,E_1), uniformly for K=B^κ up to dyadic constants, 1/3≤κ≤2/3, with γ=2√(κ/6). It sums the absolute k_3 and does not count arbitrary relaxed q,s.

Combining with (4) gives the actual ordinary third-moment mass for fixed dyadic normal shell,
    T_{ν≈V,r≠0} ≪_ε X^ε A M K² B^γ V² / Q.          (5)
The target third-moment budget is A M³/Q. Dividing (5) by it gives B^γ V²/A². Therefore every shell with
    Q/M ≲ V ≤ A B^{−√(κ/6)}                         (6)
is endpoint-compatible up to X^ε, and summing the logarithmically many shells preserves it. This counts all actual incidences in the sector, not just fixed-label fibers or repeated colors, without needing generic P' gap conditions.

At the adjacent ray A=T^(3−δ), B=T³, M=T^(4+δ/3), K=T^(1+4δ/3), Q≈T⁶, set κ=1/3+4δ/9. Then the upper V in (6) is T^(3−δ−3√(κ/6)), while the lower noncollinearity height is T^(2−δ/3). At balance there is the genuine range B^(2/3)≤V≤B^(1−1/√18), the latter ≈B^0.764298. Their T-exponent gap 1−2δ/3−3√(κ/6) stays positive for 0≤δ≤1/10 (at δ=1/10 it is >0.18). A fixed power shrink of the upper bound yields strict saving if needed. On historical T35 this particular sector is empty, so no advance is claimed there. Generic large normals, which can have height of order A², are not controlled.

The sector contribution is a third moment, so via Hölder over O(Q) actual row labels it costs at most X^ε M(AQ)^(1/3) at the endpoint; one may charge bad-row sectors as in the earlier simultaneous tuple deletions. This is not a proof that all surviving high-degree fibers must have small normal height.

## 3. Exact support identity for the gap lift

The preceding primitive reciprocal numerator calculation gives in fact z=g P_pair exactly: dividing c_1,c_2 by h' gives x_2(x+y)/P_pair, x_1 y/P_pair, a primitive pair. Since P_pair divides x y(x+y), the pre-r effective gap modulus from the gap-lift note simplifies to
    P_0 = h' x y(x+y)/P_pair.
It is independent of the common scale g. In particular P_0≈V min(x,y)·[h' J/U]≪V U. The averaged fixed-r gap bound loses no power to g'=gcd(r,P_0):
    Σ_{1≤|r|≲R} (1+√(B³ gcd(r,P_0)/P_0))
      ≪X^ε R(1+√(B³/P_0)),
sum over d|P_0 by O(R/d) multiples of d, allowing only d≤R. One must restrict the individual gap estimate to levels with P'=P_0/g'≥B, as in its proof. The all-k surface remains unconditional at the other levels.

Independent mathematical review PASS: the reciprocal-normal gcd identity, support CRT count, primary Browning–Heath-Brown conic estimate, dyadic summation, all-k surface dependency, and scale arithmetic were checked. No human peer review. No global exponent change claimed.
