# Direct pair q-only anchor: an actual signed t–n average clearing the principal and small multiplicative-conductor terms

January 2, 2027. Independently cross-audited working result. This concerns the selected pairwise-coprime-label branch r=(a1,a2)=1 of the direct light-fibre pair target C3-448, namely L₂(G)≪X^ε X^(2/3)/Q. It gives a genuine signed cancellation in difference t and anchor harmonic n, by retaining the exact b,c congruence through character orthogonality. The generic high multiplicative-conductor sum remains open. No new global exponent or all-sector endpoint bound is claimed.

## 1. Exact multiplicative split of the necessary difference congruence

Use a1=R,a2=P with (R,P)=1, L=RP, b,c coprime, q=bc,s=b+c, (q,L)=1. The actual full pair necessary difference condition is
  qt≡R−P mod L,     t≠0, |t|≤T,      T≈A²M/Q.
Here R−P is a unit mod L, hence t is also a unit on this support. We may select this coprime branch of actual pairs, enlarge to all these necessary physical difference tuples (drop other conditions involving t if needed), and majorise the positive count by a fixed smooth nonnegative compact weight ψ(t/T)≥1 on |t|≤T, t≠0, times the smooth positive q-only anchor window W_q for m1. This does not assume that an m1 lift exists, and the enlarged difference count is within the usual O(X^ε D₀) with D₀=T(A²+Q)≈A²M by the reviewed full pair congruence.

For a Fourier index n of W_q, reciprocity gives
  e(n r_q/q) = e_R(n qbar_R) e_s(−n overline(b²)_s)
                  e(−n/(R q)−n/(s q)),
where r_q≡−Rbar_q−sbar_q mod q. On the EXACT t-congruence support, qbar_R≡−t Pbar_R because qt≡−P mod R. Thus after making this substitution we can expand the congruence by multiplicative characters χ mod L:
  1_{qt≡R−P mod L}= φ(L)^(-1) Σ_{χ mod L} χ(qt) overline(χ(R−P)).
The identity is valid with χ extended by zero off units. In particular replacing the local phase before the expansion is exact, not an independent coefficient approximation. The t-dependence now separates into
  Z_χ(n)=Σ_{t∈Z\{0}} ψ(t/T) χ(t) e_R(−n t Pbar_R).          (1)
The remaining row factor is exactly χ(q) times the true s inverse-square phase and the real archimedean corrections, with the weight M/q·w_hat(nM/q); all b,c and unit masks independent of t can be retained. The earlier high q raw-conductor selector also depends just on n,q, not t, in this r=1 branch, and may be retained. We cannot retain arbitrary t-dependent selectors as if independent: the positive necessary difference enlargement just specified is the one used in this proof. No cancellation is assumed for the row factor below.

## 2. A weighted n-average for the exact signed t factor

Put H=Q/M>1, and let d|L be the primitive multiplicative conductor of χ. Then for any fixed sufficiently large decay exponent J,
  (1/H) Σ_{n≠0}(1+|n|/H)^(-J) |Z_χ(n)|
       ≪_ε X^ε d^(3/2) (1+R/H+T/R)
       ≪_ε X^ε d^(3/2) (1+AM/Q).                            (2)
The point is that this bound does not lose a factor T/H when H<R and T>R. The harmonic n=0 has already been removed by the reviewed q-only zero-mode deletion; it is expressly excluded in (2).

Proof. Let χ_d be the primitive character inducing χ, extended periodically modulo d and by zero off its units (d=1 means the constant character). Write χ(t)=χ_d(t)1_{(t,L)=1}. Use Möbius inversion over j|L to express the t sum as divisor-many subsums in t=ju; terms with (j,d)>1 vanish. Otherwise χ_d(ju)=χ_d(j)χ_d(u), and expand χ_d(u) into its normalized additive Fourier series modulo d. By Parseval its additive Fourier coefficients have total absolute mass at most sqrt(d), because the mean square of χ_d is ≤1.

It remains to bound the n-average of each additive shift of the u-sum. Its length is U≍1+T/j, and only j≲T matter because t=0 is excluded. Smooth interval summation by parts gives
  |Σ_{u≠0} ψ(ju/T)e((α−n λ/R')u)|
      ≪ min(U, ||α−n λ/R'||^(-1)),
where α is a rational with reduced denominator dividing d, R'=R/(j,R), and λ=j/(j,R)·Pbar_R is a unit mod R'. At an exact resonance the convention is that the minimum is U. The analogous bound for positive and negative summation intervals separately follows from the usual geometric sum, so removing t=0 causes no difficulty.

For a prefix 0<|n|≤N, N≥1, the nonresonant residues modulo R' have reciprocal-distance sum ≪R' log(2R')+d R'. Indeed they form a shifted equally spaced grid of spacing 1/R', with each nonzero nearest distance at least 1/(d R'); all subsequent distances contribute a harmonic sum. Each residue repeats O(1+N/R') times. Therefore their average after division by N is ≪d(1+R'/N)log X.

At an exact resonance α≡nλ/R' mod 1, if α is integral then n is a nonzero multiple of R', with O(N/R') occurrences. If α has denominator d'>1, exact resonance requires d'|R' and every such nonzero n has |n|≥R'/d'. Thus if the prefix contains any such n, the number of occurrences is O(1+N/R')=O(d N/R'). In both cases their normalized contribution is ≪d U/R'. This is the necessary n≠0 saving; replacing the occurrence count by one plus N/R' without using the minimum absolute n would obscure it.

Since R'≤R and U/R'≪1+T/R (as jR'≥R and j≲T), the whole prefix average is
  ≪ d (1+R/N+T/R) log X.
Sum over dyadic prefixes N≈2^k H with the rapidly decreasing factor in (2), multiply the additive Fourier ℓ¹ mass sqrt(d), and sum the divisor-many Möbius terms. This proves (2) uniformly, including d=1, R'=1, composite labels, and all relative H,T sizes. The last estimate uses R≈A and T≈A²M/Q. No prime-modulus Weil estimate is needed.

## 3. Principal and small multiplicative-conductor pruning at the direct pair scale

On the q-only Fourier window, for q≈Q the actual smooth coefficient satisfies
  |M/q · w_hat(nM/q)| ≪ (1/H)(1+|n|/H)^(-J)
for any fixed J. Apply (2) after bounding the number of physical row pairs b,c by O(Q) for each a1,a2. All residual phase factors have magnitude at most one, and all allowed extra row masks can stay in place. Thus the absolute contribution of a fixed χ to the signed pair sum, after the multiplicative-character split, is at most
  ≪X^ε (Q/φ(L)) d^(3/2)(1+AM/Q).
This is an estimate of the actual signed t sum before taking absolute values; merely counting its t terms would instead give T.

For each d|L the number of characters induced from d is at most d. Hence over all χ of primitive conductor d<=D and all R,P≈A coprime, using φ(L)≫_ε X^(−ε)L and divisor-many d, the aggregate is
  ≪X^ε (Q+AM) D^(5/2).                                  (3)
The high q Fourier projection does not obstruct this step, because its selector depends only on q,n; any row cutoff is absorbed into the absolute row count. The smooth t enlargement is positive and admissible, as explained in §1.

The direct pair target admits every character sector in (3) with
  D <= [X^(2/3)/(Q(Q+AM))]^(2/5),                         (4)
up to fixed dyadic constants. In particular the principal character contribution always meets the direct pair target: Q²<=X^(2/3), and AMQ<=X^(2/3) on the surviving domain because x+y+z+w<=2/3, as proved in the direct pair transfer. Thus (Q+AM)≲X^(2/3)/Q uniformly. At the cap vertex X=Z^99, Q=Z^32, AM=Z^31, the cutoff in (4) has exponent 4/5. No claim that generic composite or prime local character conductors meet this cutoff is made.

This is a signed deletion with exact actual q=bc,s=b+c and true reciprocal centers. It uses the compatibility between the t-difference congruence and the local q inverse phase, rather than assuming independence between them. It applies only to the selected coprime pair-label branch r=1 and to the stated necessary q-only enlargement, not to arbitrary t-dependent weights or shared-gcd labels. The remaining character sum with higher conductor and the coupled true inverse-square s phase remains unproved. Independent audit requested.


Independent internal mathematical audit completed, full PASS within the stated scope. The current weaker direct target is C3-448. No generic coupled signed bound or endpoint proof; external human review pending.


## 4. Stronger grouping by exact primitive conductor before absolute values

The preceding per-character estimate can be strengthened by summing each complete family of characters of a given primitive conductor d before taking absolute values. This is legitimate for the projection onto primitive conductor d<=D: all members of such a family are present with their actual coefficients in the exact orthogonality expansion in §1. The row factors not involving χ are the same across this grouping. No bound for an arbitrary subfamily of characters is implied.

For x=qt·overline(R−P) unit modulo L, the exact induced primitive family identity is
  Σ_{χ mod L : cond(χ)=d} χ(x)
      = Σ_{e|d} μ(d/e) φ(e) · 1_{x≡1 mod e}.                 (5)
This follows by decomposing the complete character group modulo d according to its exact primitive conductor and applying ordinary Möbius inversion. The complete group sum is φ(e) exactly when x≡1 mod e and zero otherwise. If t is not a unit modulo L, the left side of the original expansion is zero; keep the unit mask on the right of (5).

Thus after summing a given low primitive conductor family, for fixed true q=bc the t-dependent factor is a divisor-weighted finite sum of
  Σ_{t≠0, (t,L)=1, qt≡R−P mod e}
       ψ(t/T) e_R(−n t Pbar_R),                              (6)
where e|d. Möbius inversion of the t-unit mask by j|L gives either an empty progression or one exact progression in t with step ℓ=lcm(e,j). (In a nonempty case j and e are in fact coprime, since the target t residue modulo e is a unit.) Its starting point can depend arbitrarily on q; the following bound is uniform in that starting point.

Write t=t₀+ℓ u, length U≲1+T/ℓ, R'=R/gcd(ℓ,R). Apart from a phase of unit magnitude, (6)'s subsum is a smooth sum with geometric harmonic n times a unit modulo R'. Splitting at t=0 if needed, its magnitude is at most
  O(min(U, ||n λ/R'||^(-1))),    (λ,R')=1.
For n≠0 the exact resonances are exactly the nonzero multiples of R'; a prefix 0<|n|≤N has O(N/R') such multiples, without an added one. The nonresonant residues in one period have inverse-distance sum O(R' log(2R')), and each repeats O(1+N/R') times. Consequently the prefix average of the geometric bound is
  ≪ [1+R'/N+U/R'] log X
  ≪ [1+R/N+T/R] log X,
because ℓ R'≥R and U≲1+T/ℓ. This also covers R'=1, progression length less than one, and the exclusion of t=0. Dyadic weighted summation as in §2 proves that the normalized smooth n≠0 average of each such subsum is
  ≪X^ε (1+AM/Q),
uniform in q,e,j and in their progression starting point. The high q raw-mode selector and the actual row phase can still be retained: we take absolute values only after this signed t sum and then bound those other factors by one. The coefficient decay is the same as in §3.

Now weight by φ(e) in (5). There are divisor-many d|L with d<=D, e|d and j|L, and φ(e)<=D. For a fixed actual pair (R,P), counting the O(Q) physical rows and dividing by φ(L) gives at most
  ≪X^ε [Q/φ(L)] D (1+AM/Q).
Summing the actual coprime a labels therefore improves (3) to
  ≪X^ε (Q+AM) D.                                           (7)
In particular (4) may be replaced by the stronger uniform cutoff
  D <= X^(2/3)/[Q(Q+AM)],                                   (8)
up to fixed constants (the principal family d=1 fits even at equality of scales). At the cap X=Z^99, this reaches Z^2, instead of Z^(4/5) in the per-character proof.

This is still a selected conductor-family reduction. It requires the exact complete low-conductor collection in (5), the coprime-label branch, and the previously specified positive t enlargement; it does not permit independent artificial χ weights or cancellation between unrelated conductor families. The generic high primitive conductors remain unestimated. In particular for large prime R,P the fully primitive family modulo RP remains; the small-conductor calculation does not establish a signed bound for it. Independent audit of this strengthening requested.


Independent review §4 FULL PASS; grouped conductor cutoff is stronger than the earlier per-character estimate, no generic high-conductor signed mean.