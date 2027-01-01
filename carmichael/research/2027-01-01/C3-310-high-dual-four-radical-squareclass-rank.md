# C3-310: High-dual four-radical squareclass-rank deletion

January 1, 2027. Restricted leading stationary spectral estimate, not an aggregate count of all actual Carmichael tuples. The four-product-square sector and the remaining subset relations involving the nearest integer were independently reviewed by geometry; the arithmetic reviewer also passed the four-product-square estimate.

## 1. Setup and positive completed-a weight

Use the exact high-dual chart C3-307 in adjacent scales
    A=T^(3−δ), B=T³, M=AK=T^(4+δ/3), K=T^(1+4δ/3), ρ=A/B,
    L=Bρ^(−1/3), 0≤δ≤.1.
For a dyad B≲R≲L let n=rk≈N=RK, u,v≈P=Nρ². On the union of stationary supports, β=(√n−√u−√v)² has positive underlying root √n−√u−√v≈√N. The exact stationary phase modulo integers is
    −a β+C(a), C(a)=2(√(r(1+a²k))−a√n)(√u+√v).
This correction and the normalized smooth weight have total variation O(Q), Q=1+R/B≲ρ^(−1/3), across a≈A, as proved in C3-309. After extracting B/P, partial summation gives a positive majorant for the already completed a sum:
    (B/P) Q min(A, ||β||⁻¹).
The Fejér coefficient is O(1/L). All masks here depend only on n,u,v and on the nearest integer w to β, not on a. Choose the smaller integer in a tie; thus w is uniquely defined, w≈N and w>0 in the nontrivial scale boxes. Conditions on r,k are permitted before completing a, and their multiplicity for n is divisor-many when using the positive majorant. At a near window 0<η≤1/2, the identity (β−w)/(√β+√w) gives
    |√n−√u−√v−√w| ≲ η/√N.                         (1)
In particular √n−√w ≈√P>0. Let C(η) count selected near triples (n,u,v), with w the prescribed nearest integer. We may enlarge to a count of quadruples satisfying (1) and comparable ranges. The dyadic weighted bound is
    W=Σ min(A, ||β||⁻¹) ≲ Σ_{η≈2^j/A≤1} η⁻¹ C(η),
where the top window may be capped at 1/2 and the lowest bin captures exact integers. Logarithmic loss is absorbed by X^ε. The required weighted bound for a sector is
    W ≪ X^ε A N P ρ^(2/3).                         (2)
Indeed multiplication by Q (B/P)/L and N=RK with R≲L yields at most X^ε M Bρ^(1/3), the required high-dual signed spectral scale. This argument is a positive majorant after summing a, not a pointwise absolute majorant for the original Fourier kernel.

## 2. Four-product-square sector

Suppose n u v w is a square and u,v have different squarefree kernels (the identical class is already handled by C3-307). Then
    d=sf(nw)=sf(uv)>1,    nw=d t², uv=d s²
for positive integers t≈N/√d, s≈P/√d. Set j=t+s≈N/√d and z=n+w−u−v∈Z. Squaring (1) in the form √n−√w=(√u+√v)+O(η/√N), both sides of order √P, gives
    |z−2√d j| ≲ ηρ.                               (3)
In particular z>0, z≈N, up to harmless fixed small boxes. Once d,j,s are fixed, t=j−s, and the two products determine divisor-many possible (n,w) and (u,v). All variables and products have polynomial height.

Dyad d≈D≤N. For each fixed nonsquare d and nonzero integer J with |J|≲N/√D,
    ||2√d J|| ≳ (√d |J|)⁻¹ ≳ N⁻¹,
by taking the nearest integer q and using the nonzero integer 4dJ²−q². The circular fractional-part spacing for distinct j in their range is consequently ≳1/N. Condition (3) allows O(1+ηρ N) choices of j per d, even if the arc is a fixed positive width. There are O(P/√D) choices of s, with additive constants absorbed on every nonempty dyad. Summing O(D) choices of d gives
    C_D(η) ≪ X^ε P√D (1+ηρ N).                   (4)

Dyad D≥N. Put ℓ=z²−4dj². As d>1 is squarefree and j>0, ℓ is a nonzero integer. By (3), |ℓ|≲ηρ N. For fixed j, the necessary congruence
    z²≡ℓ (mod 4j²)
has at most X^ε √gcd(ℓ,4j²) roots modulo 4j², by the elementary prime-power square-root formula, including the absolute factor at 2. The z interval O(N) admits O(1+N/j²)=O(1+D/N) lifts per root, since j≈N/√D. For J₀=Cηρ N, the nonzero ℓ sum satisfies
    Σ_{0<|ℓ|≤J₀} √gcd(ℓ,4j²)
    ≤ Σ_{g|4j², g≤J₀} √g · O(J₀/g)
    ≪ X^ε J₀.
There is no additive 1, as a nonzero multiple of g of size ≤J₀ requires g≤J₀. Each j,z,ℓ determines d=(z²−ℓ)/(4j²) uniquely. There are O(N/√D) choices of j and O(P/√D) of s; all additive constants are absorbed since t,s≥1 on a nonempty dyad. Divisor completion yields
    C_D(η) ≪ X^ε ηρ NP (1+N/D).                  (5)
Dyads with d>P² up to fixed scale constants are empty.

After dyadic η weighting, (4) and D≤N contribute at most X^ε P√N(A+ρ N). Equation (5) and D≥N contribute at most X^ε ρ NP. Summing dyadic D costs only X^ε. Thus
    W/(ANP) ≪ X^ε (N^(−1/2)+ρ√N/A+ρ/A).
All terms are power-smaller than ρ^(2/3) for 0≤δ≤.1 and BK≲N≲BKρ^(−1/3). This proves (2), hence deletes the four-product-square sector. Unlike the previously deleted n u v square sector, all three original kernels may be independent and large here.

## 3. Pair-square relations involving w

Suppose sf(w)=sf(n)=d. If u,v have the same kernel they are already handled, so assume uv nonsquare. Put n=d p²,w=d q² with h=p−q>0. Then (1) yields
    |d h²−(u+v+2√(uv))| ≲ ηρ.
For fixed u,v, the integer d h² lies in an interval of bounded constant length, so has O(1) possibilities, and its unique squarefree decomposition determines d,h. With these fixed, p has O(√(N/d)) choices, q=p−h. For J=uv≈P², the congruence-free near-square condition ||2√J||≲ηρ forces a nonzero integer ℓ=4J−z² of size ≲ηρ P, with z≈P. Nonzero ℓ is guaranteed by the nonsquare J. There are O(ηρ P) possible ℓ, even in tiny windows (if none exist the count is zero), O(P) choices of z, and divisor-many possible (u,v) for each J. Thus C(η)≪X^ε ηρ P²√N and
    W/(ANP)≪X^ε ρ³√N/A,
which is power-smaller than ρ^(2/3).

Suppose sf(w)=sf(u)=d. Assume nv nonsquare (otherwise C3-307). Write u=d p²,w=d q², h=p+q>0. Now (1) yields
    |d h²−(n+v−2√(nv))| ≲ η.
The integer d h² has O(1) possible values for fixed n,v; each determines d,h and there are O(√(P/d)) choices of p, then q=h−p. For J=nv≈NP, nonsquare, the same direct near-square count with z≈√(NP), nonzero |4J−z²|≲η√(NP) gives O(η NP) products, divisor-many (n,v) for each. Consequently C(η)≪X^ε η NP√P, and
    W/(ANP)≪X^ε √P/A,
again power-smaller than ρ^(2/3). The relation sf(w)=sf(v) is symmetric.

## 4. Three-product-square relations involving w

Suppose n u w is a square. Write their squarefree kernels as αβ, αγ, βγ with pairwise coprime squarefree α,β,γ: each prime occurs in exactly two or zero of the kernels. The number of such triples in the ranges n,w≈N,u≈P is at most
    Σ_{α,β,γ} √(N/(αβ)) √(P/(αγ)) √(N/(βγ))
      ≪ X^ε N√P
by the three harmonic sums (empty ranges omitted). For fixed n,u,w, (1) determines √v to an interval of width O(η/√N); squaring and using v≈P determines integer v up to O(1) possibilities. The crude a weight A gives W≪X^ε A N√P, satisfying (2). The case n v w is symmetric. For u v w square, count at most X^ε P√N triples; n is determined up to O(1) since √n is prescribed to width O(η/√N) and n≈N. Again W≪X^ε A P√N is adequate.

## 5. Nearest-integer small squarefree kernel

The C3-309 one-small-kernel proof includes w as well as n,u,v. For fixed σ=sf(w), write w=σ t²; (1) implies
    ||√(n/σ)−√(u/σ)−√(v/σ)|| ≲ η/√(Nσ).
For fixed n,u,v, the integer t is unique up to harmless O(1) small scales; a positive Fejér window with T₀≈√(Nσ)/η, sufficiently small absolute scale constant, bounds the near count by the product of three fractional-root exponential sums. Apply the two P-range L² estimates and the N-range supremum estimate in the proved small-n kernel argument, with the signs changed (which does not change their absolute sizes). This yields exactly the weighted bound for the small-n kernel. Thus the threshold independently reviewed in C3-309, including the strengthened cutoff D_*'=B^(1/6)K^(1/3)ρ^(4/3) and σ=1, applies to w without additional completion or arithmetic assumptions.

## 6. Scope and safe union

For each a-independent subset controlled by the positive completed-a majorant, their union also satisfies the sum of those majorants (even after excluding other subsets). In particular every nontrivial F₂ dependence among the four squarefree kernels sf(n),sf(u),sf(v),sf(w) is a square product of a nonempty subset of these four labels. The singleton and relations contained in n,u,v are covered by prior sectors; new subset relations involving w are §§2–5. For the previously signed (not positive-majorant) sectors, their intersections with the new ones are harmless because their contribution is bounded by the new positive-majorant estimate; inclusion-exclusion preserves all previous bounds. The generic complement has four multiplicatively independent squarefree kernels, all beyond the small-kernel threshold, and is still unbounded at the required signed mean. No global C3 exponent or conjecture proof follows.

## Independent audit

The independent geometry reviewer passed the product-four, pair, triple and small-kernel estimates; the arithmetic reviewer independently passed the product-four norm and dyadic count. The coordinator independently checked all subset relations, near-integer estimates including exact integer degeneracies, the scale and the fixed-mask union. This is a high-frequency spectral-sector result, not a new global bound.
