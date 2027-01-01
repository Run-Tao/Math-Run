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

## Addendum: Rank-four radical geometry and an obstruction for absolute completion
January 1, 2027. Restricted observations in the already reviewed high-dual stationary expansion (C3-307). Nothing here bounds the generic signed mean.

At balance, choose \(A\asymp B\), \(R\asymp B\), \(K\asymp B^{1/3}\), \(N=RK\asymp P=N\rho^2\asymp BK\), \(L\asymp B\). Choose a sufficiently small fixed interior subbox for \(a,r,k\), and one fixed positive rectangle of normalized dual coordinates \(u/P,v/P\) so the exact stationary points \(b_*,c_*\) are in the interior of the chosen original smooth majorant's occupied comparable-label box for all parameters. This is possible by the smooth explicit stationary map and its strictly positive Jacobian. The normalized stationary amplitude there has magnitude comparable to one. Thus on that rectangle there are \(\gg NP^2\) actual ordered \((r,k,u,v)\) tuples, where \(n=rk\). Divisor multiplicity when passing to \(n\) is at most \(O_\epsilon(X^\epsilon)\).

The \(n,u,v\) membership masks of the reviewed sectors, such as a small kernel \(\le D_*=B^{5/18}\), two equal squareclasses, the threefold product square, and the large pair gcd thresholds \(G_1=\sqrt{BP}\), \(G_2=P^{3/4}B^{1/4}\), occupy \(o(NP^2)\) of these tuples. This follows directly from the positive counts: at most \(O(\sqrt{ND_*})\) possible small-kernel values of \(n\), \(O(\sqrt{PD_*})\) of \(u\) or \(v\); pair coincidence counts \(O_\epsilon(X^\epsilon \sqrt{NP}\,P)\) or \(O_\epsilon(X^\epsilon NP)\); product-square count \(O_\epsilon(X^\epsilon P\sqrt N)\); and large pair gcd counts \(O_\epsilon(X^\epsilon NP^2/G_i)\) after grouping \(n=rk\). Choose the divisor-loss exponent sufficiently small to preserve the power savings.

The positive geometric-series majorant for the \(a\)-sum is a multiple of \(\min(A,\|\beta\|^{-1})\), \(\beta=(\sqrt n-\sqrt u-\sqrt v)^2\), with finite-\(D\) variation factor \(Q=1+R/B\asymp1\). On every remaining tuple this majorant is \(\ge1\). Consequently its total normalized size is at least
\[
 \gg (B/(PL))NP^2 \asymp KBP,
\]
whereas the desired adjacent scale is \(MB=AKB\) and \(P/A\asymp K\to\infty\). Even an ideal near-integer counting estimate cannot overcome this elementary unweighted mass if used only to sum this particular all-term positive majorant. This is NOT a lower bound for the actual chirp sum. It highlights the need for signed average cancellation on the still generic region.

For a more exact reformulation, let \(w\) be a nearest integer to \(\beta\). On stationary support \(w\asymp N\), \(\sqrt n-\sqrt w=\sqrt u+\sqrt v+O(\eta/\sqrt N)\) when \(|\beta-w|\le\eta\). Set
\[
 x=n+w-u-v,\quad p=nw,\quad q=uv.
\]
Then \(x-2\sqrt p-2\sqrt q=O(\eta\rho)\). The exact symmetric quartic
\[
 F=(x^2-4(p+q))^2-64pq
 =\left(\sum_{i=1}^4 z_i^2-2\sum_{i<j}z_iz_j\right)^2-64\prod_{i=1}^4z_i,\quad
 (z_1,z_2,z_3,z_4)=(n,u,v,w)
\]
also factors as \(\prod_{\sigma,\tau=\pm1}(x+2\sigma\sqrt p+2\tau\sqrt q)\). The three factors other than the near-zero one have positive scales \(P,N,N\), so the sign of \(F\) equals the sign of \(x-2\sqrt p-2\sqrt q\), hence the sign of \(\beta-w\): since \(\sqrt n-\sqrt w-\sqrt u-\sqrt v\) has the same sign as \(\beta-w\), and \(x-2\sqrt p-2\sqrt q\) is this difference times a positive sum. We have
\[
 |F|\ll \eta \rho N^2P=\eta(NP)^{3/2}.
\]
If the four squarefree kernels are independent in the \(\mathbb F_2\) vector space of rational squareclasses, then \(F\ne0\). Indeed \(x=2\sqrt p+2\sqrt q\) or any three other sign choices would express a rational number as a sum/difference of two independent irrational quadratic radicals, impossible by the sign automorphisms. Thus the general problem after the independently reviewed dependent-squareclass strata can be viewed as a signed average over genuinely nonzero thin shells of this quartic. Its integrality bound is much too weak on its own. Mere absolute bounds on shell population would also not produce the needed cancellation, for the reason above. No signed shell estimate is claimed.

The same obstruction remains after excluding the additional \(w\)-dependent sectors of the independent four-radical audit. At balance, the positive weighted \(a\)-completed bound for these sectors before the common \(B/(PL)\) normalization is \(O_\epsilon(X^\epsilon ANP)\). Since its geometric kernel is at least one, this bounds their raw triple mass, after the divisor loss, by \(O_\epsilon(X^\epsilon ANP)=o(NP^2)\). More directly the new pair-overlap counts at \(\eta\asymp1\) are \(O_\epsilon(X^\epsilon P^2\sqrt P)\), the triple-product relations have harmonic count \(O_\epsilon(X^\epsilon P^{3/2})\), and the fourfold product relation costs at most \(O_\epsilon(X^\epsilon P^{5/2})\). The small \(w\)-kernel bound is the reviewed small-\(n\) estimate with signs reversed. This leaves a full positive-density stationary-support box of rank-four, all-large-kernel tuples for the barrier argument. In particular the restriction to independent squareclasses does not by itself reduce cardinality to the target.


Independent review: the harmonic reviewer and coordinator passed the stationary-support mass, normalized geometric-majorant obstruction and exact quartic sign calculation. This is a lower bound on the specified positive majorant only, not a lower bound on the actual signed chirp or Carmichael count.
