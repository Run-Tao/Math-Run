# Entire composite singular shifted-product sector via anisotropic Dirichlet and complementary resultant

January 2, 2027. Strengthening of the independently checked weighted-bootstrap/shifted-product note. All composite splits at the top a-gap dyad d≈A, including nonunit t modulo d, are controlled on the indicated singular branch at the hard cap. The proof also permits a small remaining nonsingular cofactor, retaining its own exact congruence. This is a direct positive deletion of ACTUAL full pairs. It does not bound the generic nonsingular signed mean.

## 1. Actual singular divisor and simultaneous shifted CRT, with nonzero offset retained

Keep coprime ordered α=a₁<β=a₂~A, d=β−α, L=αβ. Actual physical b≈B,c≈C, q=bc, s=b+c, q unit L with original coprime physical factors. Their genuine pair has 0≠t=(Lδ−d)/q of signed size O(T), δ=m₂−m₁, and signed κ=k₂−k₁ of size O(K), both full k. In particular t is a unit modulo L. The independently checked full selector is
  t(b+α)(c+α)≡α²(t+ακ) mod d.                       (1)
Assume T≪A, κ≠0 (already true in the strictly far-k complement; on d≈A and the fully singular branch it follows from t≠0 and T≪d), and the usual M≪Q short weak m windows. The signed integer t+ακ is never zero, since |ακ|≫T when κ≠0.

For any true row, e=gcd(|t|,d) divides κ by (1) and gcd(α,d)=1. This is a divisibility, not an asserted equality e=gcd(t,κ). Write
  t=e τ, κ=e κ₀, d=e d₀, gcd(τ,d₀)=1,
with τ,κ₀ nonzero signed integers. Let h=gcd(τ+ακ₀,d₀), ℓ=d₀/h, v=(τ+ακ₀)/h, so gcd(v,ℓ)=1. These divisors are positive and v is signed nonzero. Dividing (1) by the actual e gives
  τ(b+α)(c+α)≡α² h v mod hℓ.
Because α,τ are units d₀, h divides the shifted product. Choose f,g>0 with f g=h, f|(b+α), g|(c+α): such a split exists by the prime valuations of a product. The factors f,g need NOT be coprime. There are divisor-many splits. Set
  b=f x−α, c=g y−α, d=e ℓ f g.
Both x,y are positive integer, at scales P_x=B/f, P_y=C/g (as A≤B≤C and b,c actual positive dyads), with P_x P_y≈Q e ℓ/d. In the fully singular case d|t+ακ one has ℓ=1; no t-unit modulo d assumption. Dividing the above exact congruence by h RETAINS
  τ x y≡α² v mod ℓ.                                 (2a)
Here v and α,τ are units ℓ.

Use the original exact weak qt+d=Lδ, and note d,e,ℓ,f,g are units modulo L. Modulo α, q≡f g xy, so after cancelling e f g we get τ xy≡−ℓ mod α. Modulo β, α≡−eℓ f g, hence b≡f(x+eℓ g), c≡g(y+eℓ f), and cancellation gives
  τ xy≡−ℓ mod α,   τ(x+eℓ g)(y+eℓ f)≡−ℓ mod β.      (2b)
The inequalities and exact signs hold also for negative τ and κ₀. As τ is unit Lℓ, define U modulo P=Lℓ by its exact CRT components
  U≡−ℓ τbar_L mod L,   U≡α² v τbar_ℓ mod ℓ.
Both components are units; gcd(L,ℓ)=1 since ℓ|d, so U is unit P. For ℓ=1 the second congruence is vacuous. Choose fixed integer representatives
  λ_x≡0 mod αℓ, λ_x≡eℓ g mod β;
  λ_y≡0 mod αℓ, λ_y≡eℓ f mod β.
Write λ_x=αℓ l_x, λ_y=αℓ l_y. CRT, legitimate because gcd(αℓ,β)=1, combines all of (2a),(2b) to
  (x+λ_x)(y+λ_y)≡U mod P,   P=Lℓ.                   (3)
This congruence is a necessary condition for true rows, and retains the remaining nonsingular offset information instead of dropping it. All physical sizes, t-range and κ selections remain actual. It is not the assumption that the three congruences are independent probabilistic events.

## 2. General anisotropic shifted modular product bin lemma

Let P=M₀ M₁ where M₀,M₁ are positive coprime integers, with shifts λ_x=M₀ l_x, λ_y=M₀ l_y, and U a unit modulo P. In the application M₀=αℓ,M₁=β. Count positive x,y in the P_x,P_y dyads satisfying (3). All quantities are polynomially bounded in ambient X_total.

Choose integers J_x,J_y≥1. Pigeonhole the J_x J_y+1 successive points ν(l_x/M₁,l_y/M₁) on the two-dimensional circle into J_x by J_y boxes. There is a nonzero positive ν≤J_x J_y whose signed residues r'_x,r'_y of ν l_x,ν l_y modulo M₁ satisfy |r'_x|≲M₁/J_x and |r'_y|≲M₁/J_y. Put r_x=M₀ r'_x and r_y=M₀ r'_y, so νλ_i≡r_i mod P, |r_i|≲P/J_i. Multiplying the expanded (3) by ν gives exactly
  ν xy+r_x y+r_y x = ν(U−λ_xλ_y)+P j
for an integer j. Its range has length
  ≪ J_x J_y P_x P_y/P + P_y/J_x + P_x/J_y.
For each j,
  (ν x+r_x)(ν y+r_y)
   =ν²(U−λ_xλ_y)+ν P j+r_x r_y.                     (4)
The right side is fixed, has polynomial height, and reduces to ν² U modulo P. When (J_x J_y)²<P, therefore ν²<P and the unit U makes this right side nonzero even for composite P. Thus divisor-many signed factors recover x,y uniquely. This proves a bound with X_total^epsilon times 1 plus the displayed j-range. No vanishing zero-product branch is discarded.

Let V=(P²/(P_x P_y))^{1/3}. If P_x P_y≫P^{1/2} with a strict power margin and max(P_x/P_y,P_y/P_x)≲V, choose integer J_x≈max(1,sqrt(V P_y/P_x)), J_y≈max(1,sqrt(V P_x/P_y)). Rounding changes only constants; J_x J_y≪V≪sqrt P. The bound is
  ≪ X_total^epsilon [1+(P_x P_y)^{2/3}/P^{1/3}].      (5)
In the asymmetric corner P_y/P_x≫V, take J_x≈sqrt(P/P_x), J_y=1. The same proof, with the unused residue allowed full magnitude, gives
  ≪ X_total^epsilon [1+P_x+P_y sqrt(P_x/P)]
  ≪ X_total^epsilon [1+P_y sqrt(P_x/P)]               (6)
where P_y/P_x≫V is equivalent up to dyadic constants to P_y²≫P P_x. Here require P_x≫1 with a strict margin to guarantee J_x J_y≪sqrt P. Both inequalities are quantitative; constant overlaps in deciding between cases are harmless. There is a symmetric corner bound when P_x/P_y≫V.

## 3. Complementary actual resultant in one small shifted factor

Suppose g≈F is a small shifted divisor on the c side, with e,ℓ and τ fixed, d≈D. Instead of summing actual a labels or κ₀, fix the positive product P*=xy≈Q eℓ/D. By (2b), α divides the nonzero integer τ P*+ℓ. Nonvanishing holds for either sign of τ because P*≈Q eℓ/D≫ℓ on the cap (and actual boxes with Q/D≫1). Thus there are divisor-many α; for each P*, x,y themselves have divisor-many factorizations. Fix g≈F. In (2b) the primed modulus is β=α+eℓ f g. It divides τ(x+eℓ g)(y+eℓ f)+ℓ. Multiply this by g and subtract τ(x+eℓ g)β, eliminating f:
  R_g=gℓ+τ(x+eℓ g)(g y−α).                        (7)
Hence β|R_g. This integer is nonzero: g y−α=c is actual positive and ≫1, so |τ|(x+eℓ g)c≥eℓ g c>gℓ. For τ positive both terms are positive; for τ negative strict domination prevents zero. R_g has polynomial height, so β is divisor-many, then f=(β−α)/(eℓ g), b,c reconstructed uniquely when compatible. There is no need to count κ: once the recovered α,β and physical row are fixed, their weak m_i are unique up to O(1) in the prescribed M≪Q windows, then true k_i fixed. The positive enlargement may drop all reconstructed candidates without actual full lifts. A symmetric formula swaps f,x,b with g,y,c.

For e≈E, ℓ≈J, g≈F and d≈D, enumerate e,ℓ,τ,P*,g only. Their respective counts are O(E), O(J), O(T/E), O(Q E J/D), O(F); all fixed constants and divisors absorbed. Thus the entire actual sector is bounded by
  ≪ X_total^epsilon (T Q/D) E J² F.                  (8)
This exact recovery does not presume coprimality of f,g or any modulus not explicitly a unit.

## 4. Summed actual parameter population and full top-gap closure

Retain d≈A, the cap X_total=Z^99 with A=Z13,B=Z15,C=Z17,Q=Z32,T=Z12,K=Z5 and L≈Z26. Dyad E≈e, J≈ℓ, F≈g in the unbalanced corner. We prove the direct target Z34 for all true rows in the selected cofactor range
  J⁴ ≲ min(E,Z).                                    (9)
In particular the full composite singular branch ℓ=1 is included for all actual nonunit e as well as unit t modulo d. For the full singular branch on d≈A, κ≠0 follows automatically. For the more general cofactor range we retain κ≠0 as assumed.

First count the actual parameter tuples (α,e,τ,κ₀,h,ℓ,f,g). For fixed α,e,τ,κ₀ with τ,κ₀ nonzero, the integer τ+ακ₀ is NONZERO as T≪A. There are divisor-many h since h|τ+ακ₀. For each h, O(J) choices of ℓ fixes d=e h ℓ and β=α+d; f,g factor h divisor-many. Sum over e≈E (e≤O(K)), τ≤O(T/E), κ₀≤O(K/E), both nonzero; no +1 issue even at the ends of occupied dyads. Thus the number of parameter tuples is at most
  ≪ X_total^epsilon A T K J/E.                      (10)
No independence of e,h,α or physical factors was invoked. Overcounting e divisors instead of enforcing e=gcd(t,d) only enlarges (10).

For each tuple, P_x P_y≈Z19 E J, P≈Z26 J, V≈Z11 (J/E)^{1/3}≪sqrt P, with all sizes having strict cap margins required by §2. Also E≤O(Z5), J⁴≲Z, so P_x,P_y≫1; indeed each ≥min(B,C)/h≫Z2 E J. The ratio
  P_x/P_y≈(B/C)(g/f) ≲ Z11/(EJ) ≲ V
since f≥1, g≤h≈Z13/(EJ). Thus the only possibly large imbalance is P_y/P_x≫V; fixed-factor overlaps are absorbed in the choices of J_x,J_y.

In the balanced case max(ratios)≲V, (5) gives per parameter tuple ≪X_total^epsilon (P_x P_y)^{2/3}/P^{1/3}≈Z4 E^{2/3} J^{1/3}. Multiplying (10) yields
  ≪ X_total^epsilon Z34 J^{4/3} E^{-1/3}
  ≪ X_total^epsilon Z34
by J⁴≲E.

In the asymmetric P_y-heavy corner, g≈F, f≈A/(EJF), hence P_x≈Z2 E J F, P_y≈Z17/F. Equation (6) gives per tuple ≪X_total^epsilon Z5 sqrt(E/F) and with (10) gives
  ≪ X_total^epsilon Z35 J/sqrt(EF).                 (11)
This is ≤X_total^epsilon Z34 if EF≳Z² J². Otherwise use (8):
  ≪ X_total^epsilon (TQ/A) E J² F
  ≪ X_total^epsilon Z31 · Z² J⁴
  ≪ X_total^epsilon Z34,
using J⁴≲Z. Both complementary cases cover the entire actual asymmetric corner, no summation over an unknown unbounded lift.

Summing O((log X_total)^3) occupied E,J,F dyads proves the direct positive pair bound X_total^epsilon Z34 for the entire selected branch (9). In particular all composite singular d≈A, d|t+ακ, including balanced split and nonunit t/d, may be deleted before the actual off-factorial covariance; no weighted bootstrap is even needed for this branch. Near-singular nonzero cofactor ℓ is allowed up to the stated range, retaining its exact congruence, not treated as an independent oscillation. Generic ℓ large, including nonsingular full-unit d case ℓ=d/e, is NOT covered.

For a neighbouring/general dyadic box use the exact scale-parametric bounds (5),(6),(8),(10), and check their own margins and target arithmetic; equality at the hard cap does not assert a uniform neighbouring-box endpoint. No assertion about the entire global conjecture follows from this positive deletion.

Independent mathematical AI cross-check passed Sections 1–4, including nonunit t, retained cofactor CRT, anisotropic Dirichlet and complementary resultant, and exact cap ranges. No generic nonsingular or global bound and no external peer review are claimed.

## 5. Coherent shifted CRT: simpler near-singular counting corollary

January 2, 2027. Exact one-denominator corollary of the independently reviewed composite singular/near-singular shifted-product theorem. This is an actual positive selected sector, not generic endpoint. Use the same genuine parameters α<β≈A coprime, d=β−α≈A, L=αβ, q=bc with physical b≈B,c≈C coprime, actual signed nonzero t and κ≠0 of sizes T=A²M/Q and K=M/A, T≪A. Put e=(|t|,d)|κ, τ=t/e, κ₀=κ/e, d₀=d/e, h=(τ+α κ₀,d₀), ℓ=d₀/h, v=(τ+ακ₀)/h, f g=h actual split with f|(b+α), g|(c+α). All earlier actual masks retained. Set x=(b+α)/f, y=(c+α)/g, P=Lℓ,
 U≡−ℓ τbar_L mod L, U≡α² v τbar_ℓ mod ℓ (unit P),
 λ_x=αℓ l_x≡eℓ g mod β,
 λ_y=αℓ l_y≡eℓ f mod β.
The checked exact necessary product congruence is
 (x+λ_x)(y+λ_y)≡U mod P.
Here x≈B/f, y≈C/g, α,β unit d and its divisors. No coprimality between f,g is needed; U is a unit because τ unit d₀,L and v unit ℓ.

## 1. Exact coherent residues and fixed integer product

The two shifts are not arbitrary: cancel actual ℓ modulo β (unit), to find α l_x≡e g mod β. Since α≡−d≡−eℓ f g mod β and e,g are units β, this implies ℓ f l_x≡−1 mod β. Similarly ℓ g l_y≡−1 mod β. Therefore choose the SAME integer
 ν=ℓ f g=d/e>0,
 r_x=−αℓ g, r_y=−αℓ f.
One has ν λ_x≡r_x mod P and ν λ_y≡r_y mod P, since the asserted equality after dividing actual αℓ is exactly the congruence modulo β above. This does not use simultaneous Dirichlet approximation, small ratio of x,y or small ℓ.

Multiplying the expanded product congruence by ν yields a fixed integer j:
 νxy+r_x y+r_y x=ν(U−λ_x λ_y)+P j.
For each j,
 (ν x+r_x)(ν y+r_y)
   =ν²(U−λ_x λ_y)+ν P j+r_x r_y.             (1)
The fixed right side is congruent to ν² U mod P. Since ν|d is a UNIT modulo L and U is unit P, its reduction modulo L is nonzero. Hence (1) has nonzero right side even if ν is NOT a unit ℓ; no requirement ν²<P is necessary. All coefficients and variables are polynomial height, and divisor-many signed factorizations give divisor-many x,y at each j. In fact on genuine physical rows νx+r_x=ℓ g(b+α−α)=ℓ g b and νy+r_y=ℓ f c, so both are positive. The argument does not assume any independent physical factor spacing.

The range length of j is at most a constant times
 ν(B/f)(C/g)/P + |r_x|(C/g)/P + |r_y|(B/f)/P
 ≪ Q/L+C/β+B/β ≪ Q/A²
since A≤B≤C, L≈A². This range length uses the actual bounded x,y boxes, irrespective of their centers or widths ratio. With O(1) boundary terms, the uniform per-parameter number of physical pairs is therefore
 ≪ X^ε(1+Q/A²) ≪ X^ε Q/A².                   (2)
The proof merely fixes j and uses (1), then reconstructs b,c from x,y. Every actual m,k is unique up to O(1) once physical row and a labels fixed, because short M≪Q and exact full equations. Static actual masks are kept only on their appropriate positive subset.

## 2. Actual population and cap consequence

On e~E, ℓ~J dyads, independently checked parameter population is X^ε A T K J/E: enumerate α,e, nonzero τ≲T/E and κ₀≲K/E, with e≤K; the integer τ+ακ₀ never vanishes by T≪A. Then divisor-many h|τ+ακ₀, divisor-many f,g splitting h, and O(J) possibilities ℓ; these fix d=e h ℓ, β=α+d. The nonzero τ,κ₀ ranges need no spurious +1 when their nominal lengths are smaller than one (the occupied branch then is empty). This counting retains units on actual tuples; missing full lifts after reconstruction only decrease count. Multiplying by (2), using T=A²M/Q and K=M/A, gives the unconditional selected actual full-pair bound
 X^ε M² J/E.                                (3)

At cap X_total=Z99, M=Z18, direct pair target Z34. Thus all actual top-gap rows in dyads E≳Z² J (up to fixed constants) are absorbed directly, without any self-dependent bootstrap or anisotropic ratio split. For example E≈Z5,J≤Z3 lies here and is not included by the earlier condition J⁴≤min(E,Z). The prior ℓ=1 and small remaining cofactor theorem remains stronger when E is small, so these are complementary, NOT replacements. More generally (3) can be used in actual boxes where the hypothesis and target scale hold, by direct comparison M²J/E with X^(2/3)/Q. For E small and J large the bound is insufficient. No generic nonsingular, doubly nonzero off, or global C3 bound follows. The useful general mechanism is that the actual d-parameter dictates a coherent simultaneous numerator, making the shifted product a nonzero divisor identity independent of the split anisotropy.

Independent mathematical AI cross-check passed. The per-fixed-tuple Q/L bound also follows directly from the raw congruence qt≡−d mod L and divisor recovery of q; the coherent identity is not an independent improvement of that per-tuple bound. The selected E≥Z²J deletion follows from summing actual tuple counts. No external peer review is claimed.
