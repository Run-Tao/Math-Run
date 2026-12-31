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
