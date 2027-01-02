# Generic complete three-variable centered-root transform by a nine-dimensional toric phase

2 Jan 2027. Continuation of prime total-sum carrier fourth moment. This proves a generic *complete* Fourier bound with explicit algebraic exceptional sets; does NOT bound the weighted incomplete sum, the exceptional frequency blocks, or the physical H_p correlation. The unconditional all-gcd off-average gain remains the curve completion of the preceding note.

## 1. Centered root count and complete transform

Let p>10 prime, k_i∈F_p* (four labels), ε=(1,1,−1,−1), L∈F_p*, Q(t)=1+t+t², T_p=#(Q≠0), r_p(z)=#{t:Q(t)^3=z≠0} with r_p(0)=0. On r_i∈F_p* with Σ ε_i r_i=0 define C(r)=Σ ε_i/(k_i r_i²). The centered trace is r_p(L C(r))−T_p/p. For ξ_i∈F_p, its complete Fourier transform is
 R(ξ)=Σ_{r_i units, Σ ε_i r_i=0} [r_p(L C(r))−T_p/p] e_p(Σ ξ_i r_i).
Adding the same scalar to the adjusted frequencies η_i=ξ_i/ε_i leaves this transform unchanged; take η_4=0, equivalently ξ_4=0.

Introduce y=Q(t)≠0 and z=t+1/2, so y=z²+c_0, c_0=3/4. Complete one additive delta for y³=L C(r), removing λ=0 exactly to center, one for Σ ε r=0, one for y=z²+c_0. Then
 R(ξ)=p^-3 Σ_{r_i,λ,y units; θ,μ,z∈F_p} e_p(F),
 F= λ y³−λ L Σ ε_i/(k_i r_i²)+θ Σ ε_i r_i+Σ ξ_i r_i
    +μ(y−z²−c_0).
This is exact, no estimation yet. It introduces 9 variables (four r_i, λ,y,θ,μ,z), targeting p^(9/2)/p³=p^(3/2).

## 2. Explicit genericity conditions

Work over the algebraic closure of F_p. Define a k-tuple to be good if, for every nonempty subset I⊆{1,2,3,4}, there is no choice of nonzero v_i with v_i³=1/k_i such that Σ_{i∈I} ε_i v_i=0. (Singletons automatically good.) Among integer k_i∈(0,p) in intervals of size O(K), number of bad tuples is O(K³), with absolute constant: for each subset of size≥2 and fixed other 3 k labels, choose ≤3³ roots for the other subset entries. The sum determines the remaining nonzero cube root, hence its k residue uniquely, giving at most one integer k in (0,p). Union over finitely many subsets.

Assume good k. Exclude the following adjusted frequency configurations η (with η_4=0):
 (i) η_i=η_j for some i≠j.
 (ii) For some subset I with |I|≥2 and all η_i≠0 on I, there are cube roots w_i³=η_i²/k_i with Σ ε_i w_i=0.
 (iii) For some subset I with |I|≥3, there exist nonzero r_i,c and some θ in the geometric field such that
 Σ_{i∈I} ε_i r_i=0, Σ_{i∈I} ε_i/(k_i r_i²)=0,
 η_i=c/(k_i r_i³)−θ  (i∈I).
These sets lie in a proper algebraic subset of bounded degree of the 3 adjusted frequency coordinates (uniform bounds independent of k,p,L), as follows.

(i) finite union hyperplanes. For (ii), index4 cannot participate because η4=0. Fix all other frequencies in the subset and their cube root choices. The equation determines the last root, so the final η_i² is prescribed with ≤2 choices. Equivalently eliminate cube roots from fixed-degree polynomial equations; the closure is proper and bounded degree (also by dimension of this finite-to-one projection). For (iii), write m=|I|. Consider the projective torus V_I given by Σ ε r=0 and Σ ε/(k_i r_i²)=0. It has dimension ≤m−3: clear denominators in the second polynomial, then on the linear hyperplane take a point with the i-th coordinate zero and every other coordinate nonzero (possible for m≥3 over algebraic closure). The cleared polynomial there equals (ε_i/k_i)∏_{j≠i}r_j²≠0, so it does not vanish identically on the hyperplane. The map in (iii) is rational of bounded degree on finitely many affine charts of V_I with parameters c,θ (scale of r absorbed in c); its image closure has dimension ≤(m−3)+2=m−1<m. If 4∈I and η4=0, θ is forced by c,r4, so image dimension ≤m−2 in the m−1 free subset frequencies, still proper. If 4∉I no restriction needed. Its bounded degree follows, for instance, by taking the graph with fixed-degree equations in fixed ambient dimension, applying Bézout degree bound and linear projection degree bound. Union over subsets stays proper and bounded degree. These exclusions are sufficient, not necessary and not a statement that actual Fourier frequencies avoid them.

## 3. Newton face verification

Split θ,μ,z into zero and nonzero strata, treating μ=0 separately so z then contributes p free choices. On each remaining toric phase, all included coefficients and supports are as above with absent terms dropped. Let the exponent-support convex hull include origin. For any face not containing origin, choose exposing linear weights normalized so maximal weight is 1. Denote weights of r_i,λ,y,θ,μ,z by x_i,l,d,w,s,v. The monomials and weights are
 A=λ y³ : l+3d,
 B_i=−λ L ε_i/(k_i r_i²): l−2x_i,
 C_i=θ ε_i r_i: w+x_i (if θ present),
 D_i=ξ_i r_i: x_i (if ξ_i≠0),
 E=μ y: s+d,
 F_z=−μ z²: s+2v,
 G=−c_0 μ: s.
A monomial is on the face iff its weight is 1. We show face polynomial has no common zero of logarithmic derivatives on its torus.

If F_z is on face, derivative in z is −2 μ z²≠0. Thus exclude it for any putative critical face. If E or G appears, μ-derivative requires both, so s=1,d=0. y-derivative then requires A, hence l=1. Any included B_i then has x_i=0; D_i cannot be on face at that index. A B_i can be balanced in the r_i derivative only by C_i, since D_i absent. This forces w=1 and C_i=2 B_i (using monomial values). At w=1 every C_i on face must likewise be paired with B_i: D_i cannot tie since x_i=0, and a lone C_i cannot have vanishing derivative. Then θ-derivative ΣC_i=0 gives ΣB_i=0, contradicting λ-derivative A+ΣB_i=0 since A nonzero. If no B_i, the λ-derivative A alone is nonzero. This disposes of critical faces containing μ terms even on z=0 stratum. If no μ term appears but A does, y-derivative 3A is nonzero. Thus any putative critical face consists only of B_i,C_i,D_i.

For each index i appearing on this face at least two of B_i,C_i,D_i must occur, since a single monomial gives a nonzero r_i derivative. If θ absent only B,D pair is possible. When θ present, the weight ties are:
 B,C: x_i=1−w and l=3−2w;
 B,D: x_i=1,l=3;
 C,D: x_i=1,w=0.
Different pair types can coexist only if l=3,w=0, where every index with x_i=1 has B_i,C_i and also D_i if ξ_i≠0. (All B and C coefficients are nonzero when those variables are present.) Otherwise all active indices have one common pair type. Analyze:

* B,C pairs only: r_i-derivative C_i=2 B_i, giving θ r_i³=−2λ L/k_i; θ-derivative Σ ε_i r_i=0. Divide all r_i by a common cube root to violate good-k condition.
* B,D pairs only: D_i=2 B_i gives η_i r_i³=−2λ L/k_i with η_i units; λ derivative ΣB_i=0 implies Σ ε_i η_i r_i=0. Cubing the scaled η_i r_i yields an excluded configuration (ii).
* C,D pairs only: θ ε_i+ξ_i=0 for all active indices, so η_i=−θ. The θ derivative requires at least two active indices, giving excluded (i).
* All B,C,D ties (l=3,w=0, θ present): each active index has B_i,C_i and optional D_i if ξ_i=0. The equations are (θ+η_i)r_i³=c/k_i where c=−2λ L≠0. λ and θ derivatives give Σ ε_i/(k_i r_i²)=0 and Σ ε_i r_i=0. Summing r_i derivative equations also gives Σ ξ_i r_i=0. If one active index impossible by Σ ε r=0; if two active, Σ ε r=Σ ξ r=0 forces equal η values, excluded (i). Otherwise these are precisely excluded configuration (iii).
All cases exhausted by weight ties. Thus nondegeneracy holds for every face excluding origin, on every zero stratum.

## 4. Full dimension and local complete bound

For μ≠0, E,G force independent μ,y exponent directions; A then λ, B_i the four r_i, C_i the θ direction if present; F_z provides z direction when z present. Equivalently the only linear functional annihilating them is zero. Thus support plus origin has full dimension on each μ≠0 torus stratum. For μ=0, z is free, and A,B_i alone impose l+3d=0,l−2x_i=0 on an annihilating functional. At least one ξ_i nonzero by exclusion (i), so some D_i imposes x_i=0, hence l=d=x_1=…=x_4=0. If θ present, C_i adds w=0. Full dimension likewise.

Apply primary Fu, *Twisted exponential sums*, arXiv:math/0607164v2 (2007), Corollary 0.2: a Laurent polynomial nondegenerate with respect to convex hull of support plus origin of full dimension n has torus additive exponential sum bounded by n! vol Δ·p^(n/2) (trivial multiplicative twists permitted). The verified support exponents are in a fixed finite set, hence volumes and constants bounded absolutely, and p>10 avoids all small derivative issues. On μ≠0, dimensions ≤9, hence normalized p^-3 bound O(p^1.5). On μ=0, sum free z gives p, dimension≤7, still p^-3·p·p^3.5=O(p^1.5). Summing finitely many strata proves
 |R(ξ)|≪p^(3/2)
for good k and adjusted frequencies outside the stated proper exceptional sets, uniformly in L∈F_p*.

## 5. Scope of bound, and why it does not yield incomplete average yet

In pairwise coprime denominator sector with nonzero carry j, each h_i is in one class mod k_i, h_i=r_i0+k_i x_i and exact rational low relation links x4 affinely with signs ±1. Thus an incomplete centered off-root sum is a 3-variable completion of R with interval Fourier frequencies and weights (after substituting the affine constraint; fourth interval can be retained by a one-dimensional Fourier factor). For the generic Fourier strata, normalized l1 costs only logs and the complete p^1.5 bound is the desired root cost. At cap a crude idealized sum over k tuple (K^4), j range (H K³/p), and p^1.5 gives H K^7 p^0.5=Z^59.5 per p, still half Z above p H²K²=Z^59 even before exceptional handling.

The proof excludes bad k tuples (≤O(K³) per p) and nontrivial exceptional Fourier strata. A proper bounded-degree set of adjusted frequencies is not by itself enough: for interval length U=H/K<p, normalized coefficient mass on a codimension-one exceptional set may be O(U/p) up to logs, while the available uniform one-dimensional curve-based complete bound on a bad 3D frequency is only O(p^2.5). This can exceed the generic gain. One might average modular-only exceptional relations across varying primes p if their defining resultants over Q are nonzero; in that case a fixed integer resultant of polynomial height has divisor-many exceptional p. Exact rational exceptional frequency configurations and noncoprime denominator progressions still need treatment. No aggregate completion, natural fourth bound or weighted H_p estimate is asserted here.

Independent internal review passed Sections 1–5 under the stated Fu full-dimensional nondegenerate Laurent sum theorem. This controls only good tuples and nonexceptional complete frequencies. Exceptional Fourier weights and the physical incomplete transfer remain open.
