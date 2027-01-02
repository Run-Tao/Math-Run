# Primitive plane weighted-jet evaluation lattice and exact local q-content (diagnostic)

January 2, 2027. Independently reviewed structural calculation. This does not produce a better primitive plane auxiliary cover at the hard cap. It records a genuine row-dependent divisor and its dual q-saturation, with the safe overlap-aware factorial framework supplied by Energy. Scope fixed physical row, generic well-rounded cap basis only for numerical coefficient-height estimates. No signed pair gain inferred.

## 1. Saturated weighted jet subspace and row divisor

Use Energy's primitive lattice coordinates F=(x,y), linear forms L=e₁x+e₂y=a, W=w₁x+w₂y=am+1, U=u₁x+u₂y=ak−m, q₀=σq=det(L,W), p=(-e₂,e₁), R_v=(w₂,−w₁). Put Z=qW−q+sL, so actual full points satisfy a²|Z (indeed Z=a²R, R=(qm+s)/a), with a coprime q. Inverse affine chart
  (x,y)=[q p+(q R_v−s p)L+p Z]/(q q₀).
For integer n,r with 0<r≤n define V_{n,r} to be the rational polynomials total degree≤n whose expansion in L,Z has every nonzero monomial h+2m≥r. This has dimension N=N_tot−C, C=#{h,m≥0:h+2m<r}; the weighted constraint set lies within h+m≤n. If F is integer polynomial in this space, clear only q powers from its affine coefficients: each evaluation q^J F(x_i,y_i) divisible by a_i^r. Since a_i is a q-unit, the ORIGINAL integer value F(x_i,y_i) is divisible by a_i^r. The coefficient lattice Λ=V_{n,r}∩Z^{N_tot} is saturated.

For clarity about local basis and dual saturation, homogenize to total degree n in x,y,z₀, choose unimodular linear coordinates L,V,z₀ with det(L,V)=1, and choose V(p) accordingly (unit ±1; fix signs consistently). Rename q₀ with compatible orientation. W=c L+q₀ V for integer c; put T=z₀−q₀ V, so W−z₀=c L−T and homogeneous Z=(qc+s)L−qT. Let c_s=qc+s, a unit at every prime of q. The basepoint is the projective line coordinate (L,T,V)=(0,0,1). In the homogeneous expansion, for fixed total transverse degree d₀=h+m in L,Z, weighted order≥r amounts to divisibility by Z^{r−d₀} when d₀<r (or zero if this exponent>d₀); for d₀≥r all binary coefficients allowed. The same applies to the affine expansion at z₀=1: substituting V=(1−T)/q₀ multiplies and mixes lower-weight jets triangularly with nonzero diagonal. Thus the stated rank and weighted order are exact. At p∤q, L,Z affine change has unit determinant and saturated local basis is simply monomials L^h Z^m of allowed weight/degree.

## 2. Exact q-content of normalized dual constraint matrix

Let C_norm be the integer matrix of low weighted affine jet coefficient functionals, each row h,m normalized by q^{n+d₀}, d₀=h+m. Integrality: on x^i y^j of degree d, use the inverse formula in §1; the constant vector qp contributes q^{d−d₀} and denominator (q q₀)^d cancels after multiplying, leaving q^{n−d}. All rows have full rank C. At generic cap E_axis=Z^7,Y=Z^6,q=Z^32, |R_v|≲Z^25 and |q R_v−s p|≲Z^57. The coefficient of degree d≥d₀ after scaling the polynomial coefficient column by Y^{-d} is
  ≪ exp(O(n)) Z^{32(n−d)+57h+7(d−h)−6d}
    =exp(O(n)) Z^{32n−31d+50h}.
Thus each dual row has scaled norm at most exp(O(n)) Z^{32n+19h−31m} (the maximum d=d₀). Combinatorial constants contribute O(n³) to log of all row products.

At primes of q compute the row wedge valuation exactly. Convert affine jets to projective homogeneous coefficients in L,Z,V: the triangular diagonal factor of the normalized affine row at degree d₀ is q^{2d₀} times a unit, because the affine substitution V=(1−T)/q₀ contributes q₀^{−(n−d₀)}, followed by q^{n+d₀}. The weighted set is downward closed, so triangularity is preserved with no missing lower row. For fixed d₀ the included jet indices m=0,...,c_{d₀}−1 have c_{d₀}=min(d₀+1,r−d₀). Expand T=(c_s L−Z)/q in homogeneous binary coefficient functionals. After clearing q^{d₀} per row, its m-th row and ℓ-th column (monomial L^ℓ T^{d₀−ℓ}) is a unit sign times
  q^ℓ binom(d₀−ℓ,m)c_s^{d₀−ℓ−m}.
Since c_s is a q-unit, the first c columns ℓ=0,...,c−1 have binomial determinant a unit (evaluation of falling-factorial basis at consecutive integers; Vandermonde product cancels factorials). Any minor has q^{Σℓ} factor, minimal exactly q^{c(c−1)/2} at these first columns. Different homogeneous d₀ blocks live in independent coefficient supports in the original unimodular homogeneous coordinates. Thus the local row-wedge content over all primes of q is exactly
  q^{Σ_{d₀} [d₀ c_{d₀}+c_{d₀}(c_{d₀}−1)/2]},        (1)
accounting for the earlier diagonal q^{2d₀} and denominator q^{d₀}. No coprimality of q squarefree required. Lower-degree affine/projective row combinations were included before computing this wedge; treating rows independently would miss this substantial common content.

Let g be gcd of maximal C×C minors of C_norm. Then g is divisible by (1). For the saturated kernel Λ, an integral coefficient basis U has primitive exterior wedge complementary to C_norm/g (the elementary integer annihilator/Smith normal form identity). Under coefficient scaling T_deg=diag(Y^{degree}), the kernel exterior volume is exactly det(T_deg)/g times the dual constraint wedge volume of C_norm T_deg^{-1}. Thus Hadamard and §2 give an arch upper bound for any N-point evaluation determinant on an integer basis of Λ, using bounded scaled monomial evaluations and Cauchy–Binet. This argument needs no assumption that individual short coefficient basis vectors of Λ exist with a prescribed norm.

## 3. Leading cap cost, overlap-aware factorial and limitation

Take θ=r/n∈(0,1), n potentially growing polynomially. In the weighted low-jet triangle:
  C/n²→θ²/4, Σh/n³→θ³/12, Σm/n³→θ³/24.
The exponent in (1) divided by n³ tends θ³/6 (integrate d₀ c and c²/2 with c=min(d₀,r−d₀)). Full plane scaled coefficient determinant exponent at Y=Z6 is 2n³+O(n²). Combining dual norms and q-saturation, then extracting the actual row divisor ∏ a_i^r (a_i≈Z13) gives leading residual logarithmic arch coefficient
  E(θ)=2+8θ²+(7/24−32/6)θ³−13θ(1/2−θ²/4)
      =2−(13/2)θ+8θ²−(43/24)θ³.                    (2)
All errors O(n² log X+n³+n² log n) are lower-order in leading degree comparisons. This is an upper bound, not an exact arch volume/degrees obstruction.

Energy's independently reviewed overlap-aware Taylor lemma applies directly to these row factors: at p∤q, divide rows by a_i^r; rows with p∤a_i admit integral p-adic Taylor expansions as rational polynomials F/a^r in their ordinary (x,y) residue class. Laplace expand along classes (bad rows separate); each good class of m points supplies the universal exponent ν₂(m)≥(2√2/3)m^{3/2}−O(m), from distinct bivariate Taylor monomials. Jensen over ≤p² classes gives (2√2/3)(N−n_bad(p))^{3/2}/p−O(N). Summing p≤√N log p, the leading factorial-like term is (2√2/3)N^{3/2} log√N. The loss from bad points is O(√N Σ_p n_bad(p) log p/p), bounded by O(N^{3/2} log log X) using p≤(log X)² trivially and Σ_p n_bad log p≤Σ_i log a_i for larger primes. Exclude p|q likewise at lower order. This factorial term is n³ log n, not an X-power when n is bounded. For surface refinement choose a fixed pool of sufficiently many primes of each refinement size avoiding q; every actual a_i has only boundedly many prime divisors in such a fixed power dyad, so assign each point a subset of refinement primes avoiding a_i. Finitely many groups preserve same curve count exponents. Their residue-class step contributes ν₂(N) log M₀ simultaneously with row divisor and global harmonic, excluding the selected finite primes from the latter.

The resulting leading coefficient of log(n M₀) is
  F(θ)=(1−θ²/2)^{3/2}/3
times n³. Hence with this particular arch bound the root degree-times-modulus threshold is exponent E(θ)/F(θ). It does not beat half the verified transposed sup-row exponent 335/218. Indeed for θ≤1/2, E≥2−(13/2)θ+(341/48)θ²≥175/341 by completing the square; for θ≥1/2, E'≥E'(1/2)=5/32>0, giving E≥101/192. With F≤1/3, the ratio is ≥525/341>335/218 (actual numerical minimum approximately 1.872). Therefore the present weighted-jet ARCH BOUND is not enough for a better auxiliary cover root degree, even after solving factorial overlap. This is a limitation of this particular guaranteed estimate, not a lower bound on actual determinant or actual incidence. Stronger joint boundary subspaces or arithmetic coefficient covolume/aggregate are needed.

Independent internal audit passed the exact weighted local saturation/divisor and stated architecture limitation. No auxiliary cover or global cap follows.

Independent internal audit passed the exact weighted local saturation/divisor and stated architecture limitation. No auxiliary cover or global cap follows.
