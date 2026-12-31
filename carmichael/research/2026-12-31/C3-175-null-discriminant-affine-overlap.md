# Null-discriminant overlap and affine congruence sublattices

Research note, December 31, 2026. Independently AI-audited PASS by a mathematical reviewer and the root reviewer; external human review pending. This is an unconditional local sector when the primitive common row's null discriminant has a large common odd divisor with Q=ab+bc+ca. The generic coprime case is not controlled.

## 1. Setup

Use positive pairwise coprime a<b<c,m,k with k abc=mQ+S, Q=ab+bc+ca, S=a+b+c, and dyadic A≤B≤C,M, ABC M³≪X, k≪K=M/A. In the hard nonzero-row sector of C3-153/C3-155/C3-161, fix primitive common second coordinates (x,y,z) with a z=c x−b y and widths
    |x|≪X_1=H_0/C, |y|≪Y_1=H_0/B, |z|≪Z_1=H_0/A,
    H_0=√(ABC R/M), r≤R≪M.
Let L=x+y+z and H=L²−4yz>0 be the null discriminant of the row plane, as in the small-kernel note. Put Λ={A_vec∈Z³:z a+y b−x c=0}, a saturated plane lattice. Eliminating c gives the exact identities
    x Q=z a²+L ab+y b²,
    (2za+L b)²−H b²=4zx Q.
We use H for this row discriminant, not the earlier h=ak−m parameter.

## 2. Odd prime power overlap and affine indices

Suppose an odd prime power p^e divides both H and Q, e≥1, at an actual tuple. First all a,b,c are units mod p: if one coordinate vanishes, Q=0 forces another to vanish, contrary to pairwise coprimality. In fact all x,y,z are units mod p too. If z=0 mod p, H=0 gives L=0 and xQ=y b²=0 gives y=0, hence x=0, contradicting row primitivity. Similarly if y=0. If x=0, then H=(y−z)²=0 gives y=z≠0; the row relation gives a+b=0, so Q=ab≠0, contradiction.

Put ν=ceil(e/2). The last displayed identity implies p^ν |2za+L b. Since 2,z,b,x are units, the projective normal is fixed modulo p^ν: writing b=λ, we have
    (a,b,c)≡λ A_0 (mod p^ν),
    A_0=(a_0,1,c_0),
with a_0=−L/(2z) mod p^ν, c_0=(z a_0+y)/x mod p^ν. If any component of A_0 is nonunit there are no actual tuples in this overlap sector. Otherwise P_0=a_0 c_0 and S_0=a_0+1+c_0 are fixed residues, P_0 a unit.

Reducing the exact normalized equation modulo p^ν (since ν≤e) and dividing by λ gives
    k P_0 λ²≡S_0 (mod p^ν).
Let j=min(v_p(k),ν). If j<ν, solubility with λ a unit forces S_0 divisible by p^j and S_0/p^j a unit modulo p^(ν−j). Divide by p^j; the resulting square-root congruence modulo p^(ν−j) has at most two roots (p odd and unit right side, simple Hensel lifts). Therefore b=λ is constrained to at most two prescribed residues modulo p^(ν−j). If j=ν the scale congruence may be empty, and otherwise imposes no additional constraint; ignore it for the upper count.

For each allowed scale residue the constraints on Λ are affine:
    a−a_0 b≡0 (mod p^ν), b≡λ_0 (mod p^(ν−j)),
with the second constraint vacuous when j=ν. The map Λ→(Z/p^νZ)² given by (a,b) is surjective because x is a unit and Λ is saturated: a residue pair prescribed mod p^ν determines c uniquely to satisfy the row relation mod p^ν; lift that vector to Z³ and correct the integral dot product by a multiple of p^ν of an integer vector with row-dot-product one (exists by row primitivity). Thus these two independent congruences define a coset of an exact sublattice index p^(2ν−j). At most two cosets occur per prime.

Now choose any odd divisor g=∏p^e of gcd(H,Q), and write ν_p=ceil(e/2), j_p=min(v_p(k),ν_p). CRT over distinct primes gives at most 2^ω(g)≪_ε X^ε affine cosets of a rank-two sublattice Λ'⊂Λ of exact index
    D_idx=∏p^(2ν_p−j_p).
To justify independence, the row lattice reduces surjectively to its compatible plane modulo each prime power as just proved; CRT combines arbitrary preimages. The congruences on k require it to be a positive multiple of J=∏p^j_p. Define the effective overlap
    G_g=∏p^ν_p .
The two counting gains satisfy
    J √D_idx =∏p^(ν_p+j_p/2) ≥ G_g.
In particular G_g=g for squarefree g. The prime 2 is deliberately excluded; no even-prime lifting is needed for this statement.

## 3. The C3-161 resultant count extends to translated sublattices

For completeness the affine issue does not cause a radial exceptional resultant. Fix one of the above cosets with an actual tuple; choose one actual box point A_* as its offset. All other actual points have differences in Λ'. Scale by diag(1/A,1/B,1/C). The sublattice covolume is
    D_idx ||(Az,By,−Cx)||/(ABC).
As in C3-161 choose a shortest nonzero lattice vector e, primitive in Λ', extend to a basis e,f and shear f so its component parallel to e has magnitude at most ||e||/2 in scaled Euclidean coordinates. Then ||e||²≪covolume, and all basis coordinates have polynomial height by the nonzero integer-coordinate lower bound and polynomial bounds on scales/indices. Express an actual point as A_*+s e+t f with integral s,t. Its scaled difference from A_* is bounded, so the area with e bounds the number of t by
    O(1+√(ABC/(D_idx ||(Az,By,−Cx)||))).
All s,t heights are polynomial too, by the corresponding area bounds and inverse-polynomial covolume.

For a fixed t we have an affine line of candidate triples as s varies. If the line passes through zero, primitive integral actual triples on that one-dimensional rational subspace number at most two (they equal plus/minus its primitive integer direction). Otherwise an occupied line contains a positive Q point and its nonzero direction is independent of that point. The ambient Q has signature (1,2); decompose the direction into its parallel component and nonzero negative-orthogonal component. Hence Q(s) is nonconstant with only real roots (strict discriminant if quadratic, nonconstant linear otherwise). No root vector is zero because the line avoids zero. At a nonzero real Q=0 vector the cubic G(s)=kabc−(a+b+c) is nonzero: if one coordinate is zero then a second is zero and the sum nonzero; otherwise take two same-sign coordinates a,b, write c=−ab/(a+b), and the product abc and sum have opposite signs. Thus Res_s(Q,G) is a nonzero integer of polynomial height. Every actual positive Q(s) divides it, giving divisor-many Q values and at most two s per value. This argument includes translated lines and does not assume the shortest vector is primitive in the ambient Z³.

Consequently for each fixed row,k and affine coset,
    # actual tuples ≪_ε X^ε [1+√(ABC/(D_idx ||(Az,By,−Cx)||))].

## 4. Sum over labels and rows

For each fixed row H has polynomial height. Its possible odd divisor labels g are divisor-many. For each g the possible j_p labels likewise divisor-many because 0≤j_p≤ν_p≤e. For any set of labels with G_g≥G_target, count positive k≪K divisible by J; at most O(K/J), and empty if the required divisor exceeds the upper bound. We impose the exact valuation cases when counting cosets with a given k (the multiple count is only an upper bound). Absorb the coset and label counts into X^ε. Per fixed row, the preceding estimate and J√D_idx≥G_target give
    ≪_ε X^ε K [1+√(ABC/||(Az,By,−Cx)||)/G_target].
Every actual tuple in the desired overlap sector supplies such labels by taking its odd gcd(H,Q), so no undercount.

Sum over the nonzero row widths using ||(Az,By,−Cx)||≥A|z| and Σ_{0<|z|≲Z_1}|z|^−1/2≪√Z_1, just as in C3-161. The global bound is
    N(G_g≥G_target,r≤R)
      ≪_ε X^ε (M/A) [
        √(ABC)(R/M)^(3/2)
        +(ABC)^(3/4)(R/M)^(5/4)/G_target
      ].
The first term is already endpoint-sized whenever A≥(ABC)^(1/6) and R≪M up to constants, as holds in the hard critical boxes. At high R≈M the second term is endpoint-sized if G_target≥(ABC)^(5/12)/A (T35: T^(11/6); balanced T21: T^(3/4)). Strict margins give power savings if the first term is itself strictly below target. For general R the stated formula retains the exact R dependence.

This is a genuine H-overlap sector including squarefull overlap through ceil(e/2), and is distinct from the W-divisor sublattices of C3-162. It neither asserts that H and Q often overlap nor proves any generic large-kernel count.

## Appendix: overlaps of Q with individual row coordinates

Independently AI-audited exact local sector, no generic count. Use the same notation, hard nonzero-row hypotheses, and affine translated resultant estimate as the null-discriminant overlap proof (C3-175). Thus (x,y,z) is primitive and az=cx−by; Q=ab+bc+ca, S=a+b+c, k abc=mQ+S, and a,b,c positive pairwise coprime. Let g be any divisor of gcd(Q,xyz).

Every prime dividing Q is odd: by pairwise coprimality, either all a,b,c are odd or exactly one is even, and in either case Q is odd. For p|Q, all three a,b,c are p-adic units, since one zero coordinate mod p would force a second.

Suppose p^e|g and p|x. Then p divides neither y nor z: if either vanished mod p, the row relation and the units a,b,c force the other to vanish, contradicting row primitivity. The same argument shows, for any p|Q, at most one of x,y,z vanishes modulo p. Thus in this case p^e|x itself, rather than merely xyz. Also z−y is a unit modulo p: if z≡y, the row relation forces a+b≡0 and then Q≡ab≠0. Consequently modulo p^e the plane and Q=0 give the exact fixed projective ratios
    a/b ≡ −y/z,    c/b ≡ y/(z−y).
All divisions are by units. The same assertion with permuted physical coordinates holds for p^e|y or p^e|z: the plane fixes the ratio of the two physical coordinates whose normal coefficients are units; their sum is a unit after division by either coordinate, since otherwise Q reduces to their nonzero product; Q then fixes the third ratio. This is the same elementary calculation with permuted coordinates. The choice of which row coordinate is divisible by p is already determined by the fixed row.

Write the projective vector as A_vec≡λ A_0 mod p^e with one fixed component of A_0 equal to 1, λ a unit, and all components of A_0 units. Put P_0=product A_0, S_0=sum A_0. Because Q vanishes modulo p^e, the exact complete equation gives
    k P_0 λ²≡S_0 mod p^e.
Let j_p=min(v_p(k),e). If j_p<e the congruence either has no solutions or reduces to a unit square-root congruence modulo p^(e−j_p), hence at most two residue classes for λ modulo that modulus (odd prime). If j_p=e, ignore the second constraint. The fixed projective ratios and prescribed scale impose affine sublattice index exactly p^(2e−j_p) in the saturated row plane: use the two physical coordinates with the remaining plane coefficient a unit; their reduction map onto (Z/p^e)^2 is surjective by the same primitive-row correction proof of C3-175. The first projective ratio is one independent linear constraint modulo p^e, and the scale is a second independent constraint modulo p^(e−j_p).

CRT across p^e||g yields at most 2^ω(g) affine cosets of exact index D=∏p^(2e−j_p); also k is a positive multiple of J=∏p^j_p. Thus
    J sqrt(D)=∏p^(e+j_p/2) ≥ g.
Labels g|xyz, j_p≤e, and cosets are divisor-many for each fixed row, with polynomial height. The affine C3-175 resultant bound is unchanged: for each row,k,coset the count is O_eps(X^eps [1+sqrt(ABC/(D ||(Az,By,−Cx)||))]). Sum k multiples of J, the divisor labels, and row widths as in C3-175 to obtain
    N(gcd(Q,xyz)≥G,r≤R)
       ≪_eps X^eps (M/A)[
          sqrt(ABC)(R/M)^(3/2)
          +(ABC)^(3/4)(R/M)^(5/4)/G
       ].
Use the full actual gcd as g to cover every tuple in this sector. No assumption that individual p exponents are one is used. At high R≈M, the sector reaches the endpoint M(ABC)^(1/3) if G≥(ABC)^(5/12)/A and A≥(ABC)^(1/6); strict power margins give strict saving. Historical T35 threshold G≥T^(11/6), balanced T21 threshold G≥T^(3/4). Generic small gcd and other high-minimum sectors remain entirely open.

## Unified prescribed-row denominator overlap

Independent mathematical AI audit: PASS. This consolidates the preceding sectors and does not assert a generic overlap.

Use the notation and hypotheses of the null-discriminant affine overlap note: actual normalized positive pairwise coprime a<b<c, m,k, Q=ab+bc+ca, S=a+b+c, k abc=mQ+S; ordered scales A≤B≤C,M, K=M/A; primitive nonzero common row n=(z,y,−x), relation az+by−cx=0, H=(x+y+z)²−4yz>0. Reduced r≤R≪M, coordinate widths X_1,Y_1,Z_1 defined there. In particular Q is odd, since at most one of a,b,c is even, and for every p|Q all three physical coordinates are units modulo p.

Let F(n) be any nonzero integer assigned to the fixed primitive row, uniformly of polynomial height X^{O(1)}. It may be a fixed polynomial, a finite product of such labels, or a deterministic row-basis coefficient/resultant with polynomial height. It must be fixed before counting k and original tuples for that row; this theorem does not silently allow dependence on actual m,k,a,b,c.

For any divisor g=∏p^e of the actual gcd(Q,F(n)) (all primes odd), define ν_p=v_p(H) and
    η_p=e−floor(min(e,ν_p)/2),
    G_eff(g)=∏p^η_p.
We prove exactly the previous local count with G_eff(g) as the effective saving parameter.

## Projective roots modulo the effective prime power

Choose any saturated plane basis so Q is integral binary quadratic with discriminant H (as follows from the coordinate change ±x and xQ=z a²+(x+y+z)ab+y b²). Actual coefficient pair s,t is primitive because the physical triple is primitive and the basis saturated.

If ν_p=0, Q modulo p is a nondegenerate binary quadratic. At most two projective roots occur, each simple. In a chart with one coefficient s or t a unit (including the root at infinity via the other chart), simple Hensel lifting gives at most one projective lift per root modulo p^e. Thus at most two projective ratios modulo p^η with η=e. This does not require all original row coordinates to be units.

If ν_p>0, from p|Q,H the H-adic proof gives x,y,z units modulo p: if z or y vanished, H=0 and xQ=z a²+L ab+y b² force all row entries zero (physical coordinates units); if x vanished, y=z and the row equation force a+b=0, Q=ab≠0. With L=x+y+z, the exact identity
    (2za+L b)²−H b²=4zx Q
and b unit give T²≡H mod p^e for T=2za/b+L.
If e≤ν_p, then T≡0 mod p^ceil(e/2), which is p^η. If e>ν_p, solubility forces ν_p even: the valuation of T² must equal ν_p. Write T=p^(ν_p/2)u, divide p^ν_p, and solve the unit square-root congruence modulo p^(e−ν_p). There are at most two simple roots, determining T modulo p^(e−ν_p/2)=p^η. Thus in every case at most two possible a/b modulo p^η, and c/b follows by the row relation since x is a unit. This proves at most two projective ratios modulo p^η, including all higher powers.

For each permitted projective root, discard it if a physical component is a nonunit mod p (impossible for an actual point). Normalize one physical component to 1, obtaining a fixed projective vector A_0 with unit product P_0, and write the actual vector as λ A_0 modulo p^η, λ unit. Then
    k P_0 λ²≡S_0 mod p^η
by k abc=mQ+S. As before j=min(v_p(k),η); if j<η, divide by p^j (or discard the impossible case), and the unit square-root congruence fixes λ in at most two residues modulo p^(η−j). If j=η ignore the scale condition. For each projective root and scale residue, the constraints define an affine coset in the saturated plane lattice of index exactly p^(2η−j): in the plane basis, fix one independent projective linear relation modulo p^η and one independent scale coordinate modulo p^(η−j). The physical-coordinate normalization is permissible because one component is a unit; equivalently choose a basis coordinate unit in the projective chart, in which scale differs by a fixed unit. The reduction of the saturated row lattice onto its compatible plane is surjective, by correcting a lift by a multiple of p^η of an integral row-dot-product-one vector. Thus indices are exact, not just upper bounds.

## CRT and count

For each fixed row enumerate divisor-many g|F(n) and j_p labels; F(n) has polynomial height. The number of projective/scale cosets is at most 4^ω(g)≪X^ε. CRT yields affine translated sublattice index D_idx=∏p^(2η_p−j_p), and k a positive multiple of J=∏p^j_p. Therefore
    J √D_idx=∏p^(η_p+j_p/2)≥G_eff(g).
For each row,k,coset use the already audited affine shortest-basis/resultant bound
    ≪ X^ε[1+√(ABC/(D_idx ||(Az,By,−Cx)||))],
whose radial through-zero line is handled by primitive physical triples and all other lines have nonzero real-null-cone resultant. Sum the O(K/J) positive multiple labels k, divisor-many g,j and cosets, then sum row widths exactly as before. For effective overlap ≥G_target the result is
    N≪_ε X^ε (M/A)[
       √(ABC)(R/M)^(3/2)
       +(ABC)^(3/4)(R/M)^(5/4)/G_target
    ].
The additive first term is retained and endpoint-harmless in the hard A≥(ABC)^(1/6) region. At high R≈M, G_target≥(ABC)^(5/12)/A yields endpoint size. No claim is made that such an overlap typically occurs.

Taking F=H recovers the earlier powered H-overlap because e≤ν_p and η=ceil(e/2). Taking F=xyz recovers the full-power coordinate overlap, since p|Q,xyz excludes p|H by the H-adic unit proof. Taking F as a product of all prescribed nonzero row denominators combines the gains at distinct primes, and gives full exponent e whenever p∤H. Thus this single theorem handles any finite fixed-row denominator exceptional gcd sector without repeating separate affine arguments. Generic small effective overlap remains open.
