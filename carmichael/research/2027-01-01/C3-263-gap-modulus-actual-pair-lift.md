# C3-263 — A gap modulus for ordinary three-label repetitions with the complete integer digit

Research restricted estimate, 1 January 2027. This uses the true pair q=bc, s=b+c. It bounds the number of actual edges for **fixed** denominator triple and **fixed** projected integers r and W. It does not bound the average over those integers or the global exponent.

## 1. Exact gap relations

Sort A≤a₁<a₂<a₃<2A and put a₂−a₁=hx, a₃−a₂=hy with h the positive gcd of the two gaps and gcd(x,y)=1. Put z=gcd(a₁y,a₂(x+y)), ν=(a₁y,−a₂(x+y))/z. In each actual edge set D=(m₁−m₃,m₂−m₃), E=(k₁−k₃,k₂−k₃), W=ν·E and r=ν·D/q; the latter is an integer because ν annihilates F=(1/a₁−1/a₃,1/a₂−1/a₃) and q divides a common denominator times D+F, with that denominator a unit modulo q. The r=0 sector is within-fiber reciprocal collinearity and is not part of the generic repeated-triple residual.

The secant identity kᵢ−mᵢ/aᵢ=(s/q)(mᵢ+1/aᵢ)+1/q gives
    z(W−sr)=y D₁−(x+y)D₂,      zrq=a₁ y D₁−a₂(x+y)D₂.
Eliminating D₂ and D₁, respectively, yields
    −hxy D₁=z[r(q+a₂s)−a₂ W],
    −hx(x+y) D₂=z[r(q+a₁s)−a₁ W].
Set P=hxy(x+y). The simultaneous congruences β≡a₂ mod hxy and β≡a₁ mod hx(x+y) are compatible modulo hx, so they define β modulo P. The exact lifts imply
    P | z [r(q+βs)−βW].
Write P₀=P/gcd(P,z), g'=gcd(r,P₀), P'=P₀/g'. If a solution exists then g' divides βW. Dividing and inverting r/g' modulo P' fixes a residue V such that
    bc+β(b+c)≡V (mod P').
There is no assumption that β is a unit. The modulus does not involve s. In the special case of pairwise-coprime labels one has z=1 and β is a unit modulo P; then gcd(r,P)|W. Reducing W modulo x, y, x+y respectively gives gcd(r,x)|k₁−k₂, gcd(r,y)|k₂−k₃, gcd(r,x+y)|k₁−k₃. These are restrictions on shared gap factors, not independent probabilistic gains.

A complementary exact necessary divisibility is useful. The original difference congruence gives q|a₁a₃ D₁+(a₃−a₁). Multiplication by −hxy and substitution of the first exact lift gives
    q | C[r s−W]−hP,         C=a₁a₂a₃ z.
In particular for a fixed b, every actual c divides the integer C r b−C W−hP, and symmetrically with b,c interchanged. This integer cannot vanish for a common twofold dyadic box: 0<hP=|(a₂−a₁)(a₃−a₂)(a₃−a₁)|/h<a₁a₂a₃≤C. The complementary condition shares information with the original reciprocal-difference lattice. It should not be multiplied as an independent density factor.

## 2. Fixed projected level count

For r≠0, a fixed sorted denominator triple and fixed integers r,W, and P'≥B, the number of actual edges with b,c≈B with these data is
    ≪_ε X^ε (1+√(B³/P')).
No pairwise-coprimality condition on the aᵢ or extra shifted-gcd deletion is needed.

Indeed Dirichlet approximation gives 1≤n≪√(P'/B) and z₀≡nβ mod P' with |z₀|≪√(P'B): partition residues using ceiling or floor of √(P'/B), with absolute constants handling scales close to one. Multiplying the congruence by n bounds the lift nbc+z₀(b+c) to O(1+√(B³/P')) distinct integers U in the residue class nV modulo P'. For each such U,
    (nb+z₀)(nc+z₀)=z₀²+nU.
If the right side is nonzero, it has divisor-many signed factorizations, each giving at most one ordered (b,c). If zero, either b or c is fixed at −z₀/n (or no positive integral solution). The complementary exact divisibility above then gives divisor-many choices for the other variable; its nonvanishing was checked in the common twofold dyadic range. All heights are polynomial and hence the divisor bound is uniform up to X^ε.

For generic large, relatively prime gaps with P' of order A³, the bound is of order (B/A)^{3/2} up to X^ε. Large common gaps, factors of z, and gcd(r,P₀) can substantially lower P'; the estimate does not assert P'≈A³ for all labels. Even a divisor bound per projected pair (r,W) would not itself prove the required ordinary codegree, because many different r and W can arise.

Finite sanity check only: enumerating 4≤b≤35, b<c≤60, gcd(b,c)=1, 2≤a<b, gcd(a,bc)=1, 1≤k<min(1000,q+as), and positive integral m=(aqk−a−s)/(q+as)<q, produced 253 ordered-by-size triples, 233 noncollinear. All 233 satisfied the two gap lifts and complementary q-divisibility, including 150 with z>1. Four had P'>q. This checks identities on genuine normalized integer incidences, not primality of reconstructed factors, asymptotic saving, or the C₃ theorem.
**Independent review:** Review15 and coordinating mathematical checks passed the exact gap lift, selected modulus, complementary nonzero divisor, and true factor-pair reconstruction. Finite checks are not a proof of the asymptotic aggregate. No human peer review.
