# Boundary-height exclusion for a one-factor short-gap curve incidence

January 2, 2027. Structural extension of the independently checked rational-line rigidity of the positive single-companion-factor k-gap projection. Fixed labels and t,u only, no actual determinant cover or aggregate count is supplied.

Let coprime ordered labels α=a1<β=a2~A, L=αβ,d=β−α,H=α+β. Take signed t≠0 with qt+d=Lδ on actual physical coprime b,c, q=bc, both units L, and integer κ in actual short k-gap window. Assume the exact modulo-gap condition t(b+α)(c+α)≡α²(t+ακ) mod d; it holds on true full rows, and may be retained on a positive projection. It implies e=(|t|,d)|κ, since α is a unit d. For c-only projection the further necessary relation is
 c|F(b),   F(X)=L t X²+(dH−L²κ)X+Ld.
Since gcd(dH,L)=1, the content of F is exactly e: gcd(Lt,Ld)=L e, and the middle coefficient is a unit modulo L and divisible by e. In particular e is a unit L. Write F0=F/e primitive in Z[X], degree 2 and with nonzero leading and constant coefficients.

Let G(X,Y) be any nonzero integer polynomial of bounded degree D0 and polynomial height in the ambient parameter X_total, vanishing on some actual projected points. Since actual c>0 one may first divide out any factors Y without changing vanishing, so its boundary G0(X)=G(X,0) is not identically zero. Each such point satisfies c|G0(b) and c|F(b). If the integer resultant Res_X(F,G0) is nonzero, then c divides it (by the Sylvester/Bezout identity in Z[X]), hence possible c are divisor-many. For each c, raw tbc≡−d mod L selects b in exactly one residue class modulo L if occupied, since t,c are units L; for B≪L its short interval has O(1) representatives. This proves divisor-many projected factor pairs on G in that nonpersistent case. The resultant is polynomial height for bounded degree. No inversion of a moving gcd in the c congruence is used.

## Primitive persistent factors have large scaled boundary height, even when rational

For P∈Z[X], define scaled Mahler M_B(P)=Mahler(P(BX)) for B≥1. Mahler is multiplicative, and M_B(Q)≥1 for every nonzero integer polynomial Q (leading coefficient already integer times B^degree). If F0 is irreducible over Q and has a common root with G0, it divides G0 in Z[X] by Gauss's lemma. Consequently M_B(G0)≥M_B(F0)≥|L t/e|B²≥L B², because t/e nonzero integer.

If F0 splits over Q, by primitive Gauss factorization write F0=±(ℓ₁ X+r₁)(ℓ₂ X+r₂) with coprime integer coefficients on each factor. Both ℓ_i,r_i are nonzero since degree and constant term of F0 are nonzero. For any prime power p^ν||L, the leading and constant coefficients of F0 are divisible by p^ν: e is a unit L. Its middle coefficient is a p-unit since dH−L²κ and e are. Therefore exactly one cross product ℓ₁ r₂,ℓ₂ r₁ is a p-unit. Both cannot be units as that would make the leading coefficient a unit, and neither would contradict unit middle. If ℓ₁ r₂ is unit, then p^ν|ℓ₂ from leading and p^ν|r₁ from constant; reverse when the other cross product is unit. Hence for EACH linear factor L|ℓ_i r_i. Its scaled Mahler is
 M_B(ℓ_i X+r_i)=max(B|ℓ_i|,|r_i|)≥sqrt(B|ℓ_i r_i|)≥sqrt(BL).
This uses no squarefreeness of L, no prime hypothesis on α,β, and no assumption that the roots have large real absolute value. (The same p-adic condition in fact rules out a rational repeated factor at nontrivial L, but this is not needed.)

Any common complex root implies a common primitive irreducible rational factor of F0 and G0, dividing the latter in Z[X]; thus in all persistent cases M_B(G0)≥sqrt(BL). On the other hand if max_j |[X^j]G0| B^j =H0, Jensen's inequality and Parseval give M_B(G0)≤sqrt(D0+1) H0. Therefore the strict quantitative boundary condition
 H0<sqrt(BL/(D0+1))
excludes the persistent resultant case and gives divisor-many actual projected factor pairs on G. In particular a sufficiently small weighted coefficient norm max_{i,j}|G_ij| B^i C^j implies this boundary condition (also after removing powers of Y with C≥1). Cap sqrt(BL)=Z20.5. Integer primitive normalization of G is allowed if desired; coefficient norm may only decrease.

This is a conditional-on-curve algebraic incidence lemma, not a method that constructs such low-height curves. One cannot infer a cover of the actual population or sum all t,κ,a labels from it. It extends the fixed-line zero-resultant argument to controlled boundary height in arbitrary fixed degree, independently of which curve construction might later be attempted.

Independent mathematical AI cross-check passed the stated scope.

Independent mathematical AI review passed the fixed-curve boundary height criterion, including rational factors and the exact true content. No determinant cover, aggregate bound or external peer review is claimed.
