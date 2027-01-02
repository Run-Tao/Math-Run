# Actual R7 high anchor: reanchoring and exact prime-power lifted hyperbola Fourier trace

January 2, 2027. Independently cross-audited working result. Builds on the independently reviewed R7 anchor low raw conductor and two-excess reduction at the internal proof record All local CRT masks here are precisely those of the actual enlarged R7 difference set. The main new assertion is a sharp flat local Fourier spectrum at odd primes even with shared lower prime powers and arbitrary nonunit anchor frequency n, provided the prime contributes genuine excess. The full coupled incomplete sum across distinct local labels remains unproved.

## 1. Reanchor without changing the actual signed sum

For a fixed difference tuple a_i,t_ij and the common q=bc, write oriented d_ij=(q t_ij−a_i+a_j)/(a_i a_j), and d_ji=−d_ij. The relation d_ij+d_jk=d_ik holds. For any chosen anchor j the generalized CRT residue δ_j≡d_ji mod a_i defines m_j^*=−s qbar_L−δ_j mod L, s=b+c. This is well-defined on the exact same enlarged R7 difference set. The identity δ_j≡δ_1−d_1j mod L gives
    e(n m_1^*/L)= e(n m_j^*/L) e(−n d_1j/L).        (1)
This is valid for any nonzero Fejér mode n; changing the anchor for a mode does not change its Fejér coefficient or center M0. The second factor in (1) is an explicitly retained real smooth phase in b/B,c/C at fixed a_i,t_ij,n, because
    d_1j = (bc t_1j−a_1+a_j)/(a_1 a_j),  |t_1j|≪T=A²M/Q, 
    |n|≲L/M.
Thus its normalized b,c derivatives of all fixed orders are O_j(1): the bilinear phase's normalized first/mixed derivatives cost O((|n|/L) Q T/A²)=O(1), higher phase derivatives vanish. This is an algebraic smooth factor, not a model of the other rapidly varying modular factors.

The previously reviewed raw anchor frequency cutoff guarantees at least two distinct labels with nontrivial excess P_i=e_i/gcd(e_i,J). Choose anchor j among the remaining label (if three have excess, any anchor) for each fixed n,a_i. Then at least two distinct NON-ANCHOR labels have excess. The signed sum is merely partitioned by finitely many anchor choices based on n,a_i, with all masks and actual weights unchanged via (1).

## 2. Exact localization at one excess prime

Fix a prime p contributing excess in a non-anchor label a_i. Set
    α=v_p(a_i), γ=max_{l≠i}v_p(a_l), β=v_p(a_j) for anchor j,
    ν=v_p(n),   β≤γ<α,  ν<α−γ.
These inequalities are precisely the excess condition (J has the second-largest valuation γ and e_i exponent α−ν). Write a_j=p^β u, a_i=p^α v, with u,v units at p. Fix all three a labels and all t labels. The pairwise q t congruences at p are simultaneously either impossible or equivalent to a single congruence
    q≡q₀ mod d₀,     d₀=p^(α+γ),    q₀ a p-unit.       (2)
Indeed for the pair (i,l) whose other valuation is γ, the difference a_i−a_l has valuation γ, the prescribed modulus a_i a_l gcd(a_i,a_l) has valuation α+2γ, so t_il has exact valuation γ on any solution and division yields a unit determination of q mod p^(α+γ). Every other pair condition has q-modulus no larger: if its valuations are unequal, division by the smaller valuation gives their sum; if equal, a potential higher cancellation in the difference can only decrease the resulting q-modulus, or leave no q constraint if the difference and t are both zero modulo the specified power. Hence any consistent other conditions follow from the maximal congruence (2). Unit q is already required in R7. This retains all p-local difference masks, not just one necessary congruence.

In particular t_ji=p^β τ with τ a p-unit. Since i is the unique largest label, δ_j mod p^α equals d_ji. In this local modulus
    d_ji≡ (u v)^(-1) (q τ−u+p^(α−β)v)/p^α   mod p^α. (3)
The integer quotient by p^α exists on (2); the inverse in (3) is only of a p-unit. This is reduction of the actual rational formula for d_ji, not a division by a nonunit.

Let A_p=n overline(L/p^α) mod p^α be the actual CRT multiplier. Write A_p=p^ν A' with A' a unit mod p^(α−ν). Define
    E=p^(α−γ−ν)>1,     D=d₀ E=p^(2α−ν),    R₀=τ/(u v) mod p^α.
Here E is exactly the p-primary factor of the excess P_i. The local anchor mask and factor modulo p^α is
    F(b,c)=1_{bc≡q₀ mod d₀} e_{p^α}(A_p[−(b+c) overline(bc)−d_ji]).
All inverses in this expression exist on its mask. Use (3) for the congruence quotient.

This is periodic in each of b,c modulo D, including its mask. In fact changing q by a multiple of D changes the quotient in (3) by a multiple of p^(α−ν), killed after multiplication by A_p; the other modular terms have denominator dividing p^α. Write b=b₀+d₀ x, c=c₀+d₀ y, where b₀,c₀ run modulo d₀ on b₀ c₀≡q₀ and x,y mod E. The exact lift phase is
    F(b,c)=F(b₀,c₀) e_E(− A' R [overline(b₀) x+overline(c₀) y]),
    R=R₀ q₀ mod E.                                   (4)
Indeed q changes by d₀(c₀ x+b₀ y)+d₀² xy; after division by p^α in (3), the second term vanishes mod p^α and the first has factor p^γ. The first modular term (b+c) qbar is unchanged because d₀ is divisible by p^α. Use c₀=q₀ b₀bar mod E and conversely to obtain (4). All coefficients A',R are units.

## 3. Exact normalized Fourier transform: hyperbola-supported flat trace

Use the normalized two-dimensional transform
    Fhat(k,l)=D^(-2) Σ_{b,c mod D} F(b,c) e_D(−k b−l c).
The x,y sums in (4) vanish unless
    k≡−A'R b₀bar mod E,     l≡−A'R c₀bar mod E.
Thus the support is contained in both k,l p-units and
    k l≡ (A'R₀)² q₀ mod E.                           (5)
The preliminary absolute coefficient bound is 1/D, since the congruences determine b₀ mod E, and the number of lifts to mod d₀ is d₀/E; the corresponding c₀ mod d₀ is then unique. We now sharpen this substantially.

Parameterize every mask point mod D instead by b unit mod D and z mod E,
    q=q₀+d₀ z mod D,    c=(q₀+d₀ z) bbar_D mod D.
Let d_*=(u v)^(-1)(q₀ τ−u+p^(α−β)v)/p^α mod p^α, an integer modular quotient. Then (3) gives d_ji=d_*+p^γ R₀ z mod p^α, and −(b+c) qbar≡−q₀bar b−bbar mod p^α (since q≡q₀ mod d₀). Summation in z is now exact:
    Fhat(k,l)= C_* E/D²
        Σ_{b mod D, p∤b, b≡−l/(A'R₀) mod E}
                   e_D(−K b−W bbar),                  (6)
where |C_*|=1 is the constant e_{p^α}(−A_p d_*),
    K=k+p^α A' q₀bar_D,    W=l q₀+p^α A'.
Indeed the z phase is e_E(−z[l bbar + A'R₀]); its sum is E on the indicated residue. Changing unit representatives of q₀bar or A' by their natural periods does not affect (6). The lift argument already shows both k,l are units; hence K,W are units.

Put d=log_p D=2α−ν, h=floor(d/2). We have E≤p^h, because α−γ−ν≤α−ceil(ν/2). The residue mask in (6) is therefore constant on classes mod p^h. The complete restricted inverse sum is at most C√D for every prime, and has absolute value EXACTLY √D for odd p on the support condition (5).

To see this directly, decompose b=b₁+p^h y with b₁ a unit modulo p^h, b₁ in the indicated residue mod E.
* For d=2h, Taylor expansion of the inverse modulo p^(2h) gives a linear lift phase. The y sum vanishes unless K b₁²≡W mod p^h, and then equals p^h times a unit phase.
* For d=2h+1, expand through the quadratic term (3h≥2h+1 since h≥1 here). Split y=y₀+p r, y₀ mod p,r mod p^h. The r sum vanishes unless the same quadratic root condition holds. On a root, the remaining sum in y₀ is a quadratic Gauss sum modulo p with unit quadratic coefficient −W b₁^(-3), thus has magnitude sqrt(p) for odd p and at most 2 for p=2. The r sum supplies p^h.
For odd p there is precisely one root in the required class mod E if (5) holds: mod E, the imposed b class satisfies K b²≡W exactly when (5) holds, and this unit root lifts uniquely by Hensel to p^h, the other sign being excluded already mod p. For p=2 at most four unit quadratic roots can occur mod p^h. These arguments give the stated bounds, with an absolute constant at p=2. No non-elementary character-sum theorem is required.

Consequently
    |Fhat(k,l)| ≤ C E D^(−3/2) = C/(d₀ sqrt D),
and for odd p equality with C=1 holds on all of (5), zero off (5). The support count is φ(E) d₀². In particular
    Σ_{k,l mod D}|Fhat(k,l)| ≍ sqrt D,                 (7)
uniformly (upper bound for all p, exact φ(E)/E ·sqrt D for odd p). For the lower bound at p=2, Parseval gives Σ|Fhat|²=φ(d₀)/d₀² ≥1/(2d₀), because F has unit modulus on its hyperbola mask, and dividing by the maximum coefficient proves ≫sqrt D. This establishes sharp L¹, not an assumed cancellation of the full incomplete CRT expansion. Compared to the preliminary d₀ bound on L¹, the gain is p^(−γ−ν/2). The result is valid for all shared lower valuations γ and nonunit n with genuine excess E>1, and includes all p-local difference congruences.

## 4. Isolated incomplete local bound, with exact limits on insertion of other weights

For raw unmodulated intervals b∼B,c∼C (or separated weights with uniformly bounded variation), let U=1+B/d₀, V=1+C/d₀. In the lift chart (4), the sums over x and y, for each fixed base b₀,c₀, are geometric sums in their interval and have magnitude bounded by
    min(U,1/||k/E||),    min(V,1/||l/E||),
where the residues k,l are units and satisfy (5). Each hyperbola residue pair mod E has exactly d₀/E base lifts. Summing the absolute product of these two one-dimensional inner sums gives
    |Σ_{b∼B,c∼C} F(b,c)| ≪X^ε [d₀+(d₀/E) U V].      (8)
Proof of the finite hyperbola sum: in signed least-residue dyads |k|≤K₀,|l|≤L₀, both nonzero, kl≡constant unit mod E has ≪X^ε(1+K₀ L₀/E) solutions, by writing kl=C+Em (nonzero integer of polynomial X-height) and using the divisor bound. Multiplying by min(U,E/K₀) min(V,E/L₀) gives ≪X^ε(UV+E) per dyad, and there are only logarithmically many. In an unmodulated sum one can also replace U,V by min(U,E),min(V,E) since full periods in each nonzero lift frequency cancel. Separated smooth weights follow from one-dimensional partial summation.

For arbitrary external additive modulation e(ξ b+η c), the residues in the two geometric bounds are shifted by arbitrary real constants. The special unmoved hyperbola divisor bound no longer applies. A uniform Cauchy bound is
    ≪ d₀ sqrt[U V (1+U/E)(1+V/E)]                   (9)
since each coordinate of the hyperbola residue relation is a permutation of the E unit residues, and Σ_{r mod E}min(U,||r/E+t||^(-1))²≪EU+U² for arbitrary real t. In particular if U,V≤E this is ≪d₀ sqrt(UV). These elementary isolated bounds keep their specified weights and masks exactly.

At the maximal-G vertex, on a pairwise-coprime prime non-anchor label p~A and p∤n, d₀=E=p,D=p². Then U~B/p=Z²,V~C/p=Z⁴. The isolated bound (8) is of order Z^13 rather than the positive mask mass of order Z^19. This arithmetic saving is not yet a bound on the coupled two-label product: the OTHER local congruences and periodic phases genuinely vary across these lift x,y intervals. No arbitrary bounded-weight extension of (8) or multiplied independent local contractions is asserted.

## 5. Exact scope of the resulting global residual

After §1, at least two distinct non-anchor labels in every remaining high raw anchor term contribute prime-power excess. Each corresponding prime gives the exact local hyperbola-supported lifted Fourier trace from §§2–3, simultaneously incorporating every p-local difference congruence. The smooth real reanchor phase, actual Fejér coefficients, remaining modular factors (including anchor and lower-overlap primes), q=bc, b,c intervals and coprimality masks all still have to be carried. The periodic factor for each excess p has conductor D=p^(2α−ν), which may be larger than either physical interval; the product of two such moduli is larger still near the hard box. The exact flat L¹ in (7) shows that improved absolute completion by local norm alone cannot give a further saving. One must estimate genuine signed cross-label incomplete correlations of these hyperbola-supported traces or use additional actual arithmetic. This note proves that those traces really are present, not such a coupled cancellation or a global exponent.


Audit status (January 2, 2027): independent internal mathematical cross-checks completed; no external human peer review. The stated conditional or generic residual bounds remain unproved. This local reduction is not a global endpoint proof.
