# Primitive matrix saturation and the exact triangle pencil

Research structural proof, 31 December 2026. Independently AI-audited PASS by a mathematical reviewer and the root reviewer; external human review pending. This note applies to the universal common integral lattice triangle and also proves a converse for arbitrary primitive determinant triangles. It gives a precise arithmetic approximation target, not a new counting bound.

Let u,w,v∈Z² satisfy
    det(u,w)=a>0, det(v,u)=b>0, det(w,v)=−c<0,
where a,b,c are pairwise coprime. Then a v=c u−b w by the two-dimensional determinant identity. Each vector is primitive (a common divisor of its entries divides two pair determinants), and the three generate Z² (gcd all minors one). For an actual normalized tuple, the integral pairing matrix H has
    uᵀ H w=1, vᵀ H u=1, wᵀ H v=−1.
Let J=[[0,1],[-1,0]], T=[u,w], det T=a, and use the integer matrix space Z⁴ with its Frobenius pairing.

## 1. A saturated rank-three matrix lattice

Put R1=u wᵀ, R2=v uᵀ, R3=−w vᵀ. Under the invertible rational change R=T R' Tᵀ, their flattened coordinates are
    R1'=(0,1,0,0),
    R2'=(c/a,0,−b/a,0),
    R3'=(0,0,−c/a,b/a).
Their exterior product in degree three has dual normal matrix, up to overall sign,
    a^−2 K', K'=[[b²,0],[bc,c²]].
This follows by the four 3-by-3 minors; for example the minor complementary to entry 11 has absolute value b²/a². The linear transformation R↦T R Tᵀ on four-dimensional matrix space has determinant a⁴ and contragredient transformation X↦T^(−T) X T^−1. Consequently the original exterior product has dual normal
    ±K0,  K0=a² T^(−T) K' T^−1
      =b² (Jw)(Jw)ᵀ−bc (Ju)(Jw)ᵀ+c² (Ju)(Ju)ᵀ.
This is an integer matrix, and it is primitive. If p∤a, invertibility of T modulo p and gcd(b,c)=1 make K' nonzero modulo p, hence K0 nonzero. If p|a, the triangle relation gives c Ju≡b Jw mod p, so K0≡b²(Jw)(Jw)ᵀ mod p. This is nonzero because b is a unit and w primitive. Thus no prime divides all four entries.

The gcd of all rank-three minors of the three integer matrices R_i is therefore one. They generate a saturated rank-three lattice in Z⁴ (Smith normal form). Likewise D1=R2−R1 and D2=R3−R1 generate a saturated rank-two lattice: they extend by R1 to an integer basis of the saturated rank-three lattice. Their exact determinant values are
    det D1=−ab, det D2=−ac, det(D1−D2)=−bc,
as follows immediately in the T coordinates and multiplication by a².

For an actual H with all three pairings one, the integer orthogonal complement of the D-lattice has basis H,K0. In fact any integer F annihilating D1,D2 has equal pairings with R_i, an integer j; subtract j H to obtain a matrix orthogonal to all R_i. The latter matrices are exactly integer multiples of primitive K0. In particular all integer matrices with three pairings one form the affine line H+Z K0.

## 2. Exact pencil and its converse

Write S_total=a+b+c and Q_scalar=ab+bc+ca; use m for the skew difference H21−H12. Define the symmetric positive integral matrix
    K1=a(Jv)(Jv)ᵀ+b(Jw)(Jw)ᵀ+c(Ju)(Ju)ᵀ.
The columns span R², so positive definiteness holds.

In T coordinates, one checks
    Tᵀ K0 T = a² [[b²,0],[bc,c²]],
    Tᵀ K1 T = [[ab(a+b),abc],[abc,ac(a+c)]].
The latter also follows by expanding c u−b w=a v. These formulas give
    (K0)21−(K0)12=abc, det K0=(abc)²,
    det K1=abc S_total.
Since K0's symmetric part is positive and its skew difference is abc, that symmetric form has discriminant −3(abc)².

For any real m, the unique real matrix with the three indicated pairings and skew difference m is
    H(m)=(m K0+K1)/(abc).
Indeed in T coordinates this is
    Tᵀ H(m) T =
      [[(mab+a+b)/c,1],
       [am+1,(mac+a+c)/b]].
Direct substitution in the three R_i proves the pairings. Alternatively they are the three linear equations cH'11−bH'21=a, bH'22−cH'21=a, H'12=1, together with H'21−H'12=am. Their solution is unique. For m>0 the symmetric form is positive.

Taking the determinant of the displayed matrix and dividing by a² gives
    det H(m)=m²+(m Q_scalar+S_total)/(abc).
Consequently, for integer m, if H(m) is integral then k=(m Q_scalar+S_total)/(abc) is an integer. This is exactly the original normalized complete equation.

Conversely, suppose integer m>0 satisfies the original divisibility by abc and define integer k accordingly. Extend primitive u to an oriented integer basis, so in it u=(1,0), w=(d,a). The relation a v=c u−b w makes c≡bd mod a with b a unit. Put U=(mab+a+b)/c, V=(mac+a+c)/b; both integers from the CRT normal equation, U≡b c^-1 mod a and dU≡1 mod a. Also UV=(m²+k)a²+ma+1 (elementary original identity). The elementary form construction gives
    B0=m+2(1−dU)/a,
    C0=(V+d²U−d(ma+2))/a².
These are integers: multiplying the numerator for C0 by U gives a²(m²+k+j²−mj) with j=(dU−1)/a, and gcd(a,U)=1. The pairing matrix [[U,(B0−m)/2],[(B0+m)/2,C0]] is integral and has the three pair constraints and skew m. By uniqueness it is H(m) in this basis. Transforming back preserves integrality. This proves exact equivalence of integer H(m) and original CRT divisibility, not an additional constraint.

In particular, the matrix congruence m K0≡−K1 (mod abc) specifies exactly one residue m modulo abc when it holds, since K0 primitive. It is the same residue supplied by the normalized Korselt congruences; no independent density test may be inferred.

## 3. Balanced high-minimum approximation target

In a balanced hard box a,b,c≈A and reduced minimum r≈M, the chart gives ||u||,||w||,||v||≪sqrt(A). Since det T=a≈A, both singular values of T are ≍sqrt(A). The two rational coordinate differences D1',D2' have area ≍1 (e.g. their 11/22 minor has absolute value bc/a²≈1); applying T on both sides scales their area by ≍A². Consequently
    covol(ZD1+ZD2)≈A².
The complementary saturated integer lattice has the same covolume (dual exterior vectors for primitive complementary lattices). Its basis H,K0 thus satisfies
    ||H∧K0||≈A².
Here ||K0||≈A³ by its expression a² T^(−T) K' T^−1 and ||K1||≈A². Since reduced H has norm ≈M, we get the exact scale relationships
    distance(H, R K0)≈1/A,
    distance(K0, R H)≈A²/M.
The second distance is generally not small in absolute size; the first cannot be used to claim that all small H-orthogonal integer relations lie in the D-lattice. The exact pencil also shows H−(m/(abc))K0=K1/(abc), a small positive symmetric perturbation of scale 1/A.

The affine line of integer H with pairings one has primitive step K0 of size ≈A³. If M=o(A³), there is at most one H in a fixed norm-O(M) box for each triple of vectors. This establishes uniqueness only. The raw upper count still permits O(A³) integer triangle-vector triples in the coordinate box, whereas the balanced endpoint target has size MA. Counting which special primitive K0 pencil lines contain an H of size M is exactly the remaining normal CRT rarity problem. Neither saturation nor the positive perturbation imposes an additional independent arithmetic filter. No global saving, uniform descent, or forced-small-minimum assertion follows.
