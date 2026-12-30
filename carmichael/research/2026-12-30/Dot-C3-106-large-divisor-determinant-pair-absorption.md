# Large-divisor pair absorption by modular determinant and subdivision

**Status:** sectional fourth-energy reduction building on the audited composite E2 lemma and CRT relaxation. No generic cross-low fourth-energy estimate is asserted.

Retain the notation and hypotheses of [C3-100](Dot-C3-100-aggregate-moments-repeated-pair-absorption.md). In addition to deleting a with squarepart root at least A^η and s with gcd(a,s)>A^γ, delete actual s whose squarepart root is at least A^(ρ/2). Their count is O(C A^(-ρ/2)) by counting multiples of squares, and the raw actual cost per a is O(X^ε KC A^(-ρ/2)) by fixing a,k,s and taking divisors h. Thus outside strict actual savings,
R(a)=a/rad(a)≤A^(2η), R(s)≤A^ρ, (a,s)≤A^γ.
Writing t=s_perp, its excluded part s/t is ≤(a,s)R(s), so
t ≫ C A^(-γ-ρ), rad(t) ≫ C A^(-γ-2ρ).
The composite aggregate pair energy in the retained relaxed set is E2≪X^ε A^(3+2η).

Fix r|a with r≈A^β, β≥23/40+ξ for a fixed ξ>0 (a prime a allows r=a only). Let L=C/r, W=1+L²/r. We bound the maximum multiplicity n in a same-(s,z,b0 mod r) fibre.

## Lattice coordinates and row bound

As before, high difference coordinates of B=b and H=h_perp(s,b) lie in the lattice Λ={(d,e):e≡A_s(b0)d mod r}, determinant r. Choose shortest nonzero vector v1, primitive in Λ, and complete to a reduced integer basis v1,v2 of determinant ±r. Subtract integer multiples of v1 from v2 so its projection on v1 has absolute length ≤||v1||₂/2. If λ=||v1||∞, then λ≪sqrt r by Minkowski, and ||v2||₂≈r/λ up to absolute constants. Thus relative to one lattice origin the affine fibre coordinates (x,y) lie in intervals of lengths
U≪1+L/λ, V≪1+Lλ/r,
with U≥V up to absolute constants. The physical pair (B,H) is affine integer in (x,y) with linear matrix r[v1,v2], determinant ±r³.

For any ℓ|t, this matrix is invertible modulo ℓ since (a,t)=1. Along either basis row the polynomial H B²+a in the integer row parameter is nonzero modulo ℓ if it has a root: if both direction components are nonzero, its cubic coefficient is nonzero; if only B direction is nonzero, static H must be a unit at a root so quadratic coefficient is nonzero; if only H direction is nonzero, static B must be a unit so linear coefficient is nonzero. Thus ≤3 roots mod ℓ (or zero if the polynomial is a nonzero constant). CRT modulo rad(t) gives ≪X^ε possible residues. Parameter interval O(L+1) is shorter than rad(t) for β≥23/40+ξ and sufficiently small γ,ρ. Each row contains ≪X^ε points. In particular n≪X^ε min(U,V), and if Lλ/r≤1 then n≪X^ε immediately. Otherwise UV≪W. We treat this nontrivial case, taking U,V as integer-length bounds (at least 1).

## A full cubic congruence

All points in the fibre satisfy the one integer polynomial congruence
G(B,H)=(H+t z)[B(s−B)+as]−(s+a)≡0 mod a² t,
using any representative z of the shared residue class. Modulo a² this is the definition of z; modulo t, H B²≡−a and s≡0 imply the congruence. Let a0 be the largest divisor of a coprime to r. Then a0≥a/(r R(a)), since the leftover part of a/r supported on primes dividing r is at most R(a). Set M'=a0² t; it is coprime to r and
M' ≫ A^(13/4−2β−γ−ρ−4η).
In lattice coordinates the cubic leading part of G is a product of the linear H form and the square of the linear B form with a sign, and is nonzero modulo every prime ℓ|M' because the affine matrix is invertible modulo ℓ.

## Modular determinant in a rectangle

Let P be the full set of monomials x^i y^j of degree i+j≤D, of cardinality N(D)=(D+1)(D+2)/2, with D fixed sufficiently large. Translate coordinates by integers to bound them by O(U0), O(V0) in a given subrectangle; leading homogeneous degree stays unchanged. For any N(D) fibre points let Δ be the determinant of evaluations of all monomials. Fix a prime power ℓ^e||M' and choose the leading degree-three monomial of G in graded lexicographic order over F_ℓ. For each monomial column remove the largest power j of this leading monomial that divides it and replace the removed power by G^j. The transformation matrix of these degree≤D polynomials in the monomial basis is triangular modulo ℓ with unit diagonal: each replacement has its original monomial as leading term with nonzero coefficient mod ℓ. (Different primes may use different leading monomials and transformations.) Hence its determinant is an ℓ-unit. At our evaluation points each replaced column is divisible by ℓ^(ej), as G≡0 mod ℓ^e. Consequently
M'^S_D | Δ, with S_D=Σ_(j≥1) N(D−3j)~D³/18,
where negative arguments give zero. The exponent is independent of the choice of degree-three leading monomial, since its j-th power has degree 3j. Archimedean expansion gives
|Δ|≪_D (U0 V0)^B_D, B_D=D(D+1)(D+2)/6~D³/6.
If log_A M'−3 log_A(U0 V0) is uniformly positive, choose a fixed large D (depending only on the margin) to ensure M'^S_D exceeds the archimedean bound for all large A. This kills every full evaluation minor. If there are fewer than N(D) points the same rank deficit is automatic. Thus a nonzero integer polynomial of degree≤D vanishes on all points in this subrectangle, by rational linear algebra and clearing denominators.

## Counting auxiliary factors

Factor the auxiliary polynomial over Q and take primitive integer representatives. For degree d≤2, reduction of a factor is a nonzero polynomial modulo every prime ℓ|t. The reduced original curve there is −HB²−a=0 (as s,t divisible by ℓ), absolutely irreducible of degree three because it is primitive linear in H with coprime B² and constant a unit, over every field extension. The affine lattice map is invertible over F_ℓ, preserving absolute irreducibility and degree. Thus the original and degree≤2 factor have no common component, and Bézout bounds the common points by 3d≤6 per prime. CRT modulo rad(t) and the two high sides O(L+1)<rad(t) imply ≪X^ε integral pairs in our subrectangle on each such factor. No prime-power lifting loss is incurred.

For Q-irreducible but not absolutely irreducible factors, rational points lie on at least two distinct conjugate components and are O_D(1) by Bézout. For absolutely irreducible degree d≥3 use the uniform integer-point bound
O_(d,ε)(Z^(1/d+ε))
in a square of side Z. This is Bombieri–Pila, *The Number of Integral Points on Arcs and Ovals*, Duke Math J 59 (1989), Thm 5, https://people.maths.ox.ac.uk/pila/Ovals.pdf. An all-Z≥2 uniform version is Pila, *Density of integer points on plane algebraic curves*, theorem, https://people.maths.ox.ac.uk/pila/alcurves.pdf, bound (3d)^(4d+8) Z^(1/d)(log Z)^(2d+3). Fixed D absorbs logarithms in X^ε.

Hence in the subrectangle the total number is ≪X^ε (1+max(U0,V0)^(1/3)). Combining with the independent row bound ≪X^ε min(U0,V0) (both basis directions admissible), with U0,V0≥1 gives
n_sub≪X^ε (U0 V0)^(1/4):
if the smaller side ≤(product)^(1/4) use rows, else the larger side ≤(product)^(3/4) and use the cubic bound.

## Subdivision and exact exponents

Set w=max(0,5/2−3β), m=13/4−2β−γ−ρ−4η, so W≈A^w and M'≫A^m. Choose κ=max(0,w−m/3+δ0) for fixed tiny positive δ0. If κ=0, no subdivision; otherwise use J=ceil(A^κ) strips of the longer lattice side. The high rectangle product is ≪W, and the longer side is ≫sqrt W whenever subdivision is needed. For β≥23/40+ξ and κ>0, we are in β<5/6, indeed β<17/28+small loss. At β=23/40 the defect-free κ=3/40=.075; with small losses κ is still far less than w/2. Thus J fits within the longer side; integer ceilings make only constant-factor changes. Each strip has product ≪W/J and both sides ≥1, and the modulus has the fixed logarithmic margin m−3(w−κ)≥3δ0. The modular determinant applies separately to every strip, even if its longer-side designation changes. Therefore
n≪X^ε W^(1/4) J^(3/4)
(including the one-row case).

For each such r, the ordered distinct same-class pair count is at most n_max w_s(z). Cauchy bounds its fourth-energy bad contribution by n_max sqrt(E2 E4). Mirrors b′≡s−b mod r reduce by reflection in a symmetric relaxed comparable box, with exact mirrors costing O(w³) as before. Sum over divisors r (X^ε choices) and absorb E4/2. Error exponent in A is
3+2η+(1/2)w+(3/2)κ.
When κ>0, excluding tiny parameters, this equals
51/8−5β.
It is strictly smaller than 7/2 at every β≥23/40+ξ. With losses added the exponent is at most 51/8−5β+4η+(γ+ρ)/2+(3/2)δ0; choose fixed tiny η,γ,ρ,δ0 relative to ξ (if β drift within fixed constants in dyadic scales absorb X^ε). In κ=0 branch exponent 3+2η+w/2 is strictly below 7/2 throughout the relevant domain (at β≥23/40, w≤31/40=.775, giving at most 3.3875+tiny). This verifies a uniform margin.

Consequently after explicit actual exceptional deletions the relaxed fourth energy satisfies
E4 ≤ 2 E4_good + O(X^ε A^(7/2−δ))
for some δ>0, where E4_good retains only four-tuples of distinct b_i with gcd(b_i−b_j,a)<A^(23/40+ξ) and gcd(b_i+b_j−s,a)<A^(23/40+ξ) for every i≠j.

**Remaining gap:** the resulting generic low-class fourth energy is still not estimated strictly below A^(7/2). This is a structural restricted-pair reduction, not a global exponent improvement.
