# Exact dual Sylvester lattice, primitive row-gcd reconstruction, and obstruction to free descent

2 Jan 2027. Structural continuation of the reviewed universal Eisenstein lattice duality. No generic count from this matrix chart. A special extreme gcd sector is cheap, and an explicit family disproves using Sylvester integrality alone as an actual-label criterion.

Let a,b,c positive pairwise coprime, J=abc,S=a+b+c,P=ab+ac+bc, r=P/J, ν=S/J, with actual Jk=mP+S. Work with Z_E=[[0,−1],[1,1]], barZ=I−Z_E (so Z_E barZ=I). Canonical Λ={(x,y):a|x,c|y,b|x+y}, index J, and B=[[-1/b,−1/b−1/c],[1/a+1/b,1/b]], BΛ=Λ0={(p,q):S|a q−c p}, index S. These were fully independently audited. Actual A=m Z_E+B preserves Λ, trace m, det m²+k.

For oriented integer basis matrix T of Λ put M=T^-1 A T integral, U=B T oriented integer basis of Λ0. Thus
 U=T M−m Z_E T,   k T=m barZ U−U M.
The second identity follows by substituting U, then Z_E+barZ=I, barZ Z_E=I, and M²−m M+(m²+k)I=0. It also agrees with previous conjugate A'=m barZ−k B^-1. For fixed integer M of trace m and determinant m²+k (k>0), the Sylvester map on M₂(Q)
 L:T↦T M−m Z_E T
is invertible with determinant k². Indeed after complex triangularization its eigenvalue product is the resultant of x²−mx+m² and x²−mx+m²+k, equal k² because the second polynomial evaluates to k at each root of the first. Hence image of M₂(Z) is an index-k² sublattice; equivalently U integral belongs iff m barZ U−U M≡0 mod k (entrywise). In that case T=(m barZ U−U M)/k is its unique preimage. Thus no extra independent arithmetic beyond this exact index when one tests Sylvester integrality alone.

For ANY positive-determinant integer T let a_T,c_T be gcds of its first and second row entries, b_T gcd of row-sum entries (positive unless zero row, which positive det forbids). If these are pairwise coprime, columns lie in canonical Λ(a_T,b_T,c_T) index a_T b_T c_T, and they form its basis exactly iff det T=a_T b_T c_T. In actual T these gcds recover a,c,b precisely because coordinate projections of Λ are aZ,cZ and sum projection bZ (CRT). The test is essential; even if it passes, one must also check U=B(a_T,b_T,c_T)T for the actual pairing and det U=S. Sylvester integrality + characteristic polynomial alone do not impose these conditions.

Concrete explicit counterexample (to that naive implication only): take v≥2 integer, n=3v²−v+1,m=2n,k=1,
 M=[[n,−(3n+1−3v)],[n+v,n]], U=I.
Then trace M=m, det M=n²+(3n+1−3v)(n+v)=4n²+1=m²+k. k=1 makes Sylvester image all M₂(Z). Recovered
 T=[[n,5n+1−3v], [−3n−v,−n]].
It has positive det ≍ n² (leading ≈14n²), first row gcd=gcd(n,1−3v)=1 from n=v(3v−1)+1, second gcd=gcd(n,v)=1. Row-sum gcd≪n (each entry O(n)), so product of the three gcds ≪n<det T for sufficiently large v; not canonical. U primitive index1, M entries O(m). Replacing n=3v²−v+k gives trace/det identity for arbitrary positive small k as well, though the explicit integral U=I converse was only asserted when k=1. This example is not a physical point or bound, but shows small U and Sylvester integrality cannot be freely promoted to normalized triples.

One finite divisor bound: for fixed U,m,k and x=M_11, write M=[[x,y],[z,m−x]]. Then y z=−(x²−mx+m²+k)≠0, giving divisor-many y,z of polynomial height in a bounded dyadic setting, hence divisor-many reconstructed T and actual tuples. This is only a fixed-U,m,k,x fiber lemma; generic ranges (#U~C² possible lattices, m,k, x) far exceed endpoint. No new count from it.

## Dual compositeness and why no automatic smaller integer triple

The reverse perturbation is explicitly −B^-1=B(a',b',c') with
 a'=S/(bc)=ν a, b'=S/(ac)=ν b, c'=S/(ab)=ν c.
This is a common rational rescaling of original labels, not a new smaller primitive integer triple. In fact r'=r/ν and ν'=1/ν, so dual determinant condition kν'−mr'=1 is exactly k−mr=ν. Thus iteration of the formal dual expression does not give a descent of normalized integer triples.

One can also read normalized pair products u=k ab/S,v=k ac/S,w=k bc/S from entries of W=k B^-1=m barZ−U M U^-1. They obey
 det W=uv+uw+vw=m(u+v+w)+k,
 (uv+uw+vw)^2=k S u v w.
First follows det(m barZ−W)=m²+k and tr(Z_E W)=u+v+w; second by direct product and sum. These are reformulations of original equality and S=a+b+c, not independent constraints.

The row gcds of ANY U basis of Λ0 are exactly gcd(a,S), gcd(c,S), gcd(b,S). For first coordinate p, equation a q≡c p mod S solvable iff gcd(a,S)|p because gcd(a,c)=1; hence projection. Second similar. For sum s=p+q, condition a s≡(a+c)p mod S solvable iff gcd(a+c,S)=gcd(b,S) divides s since gcd(a,c)=1. Thus product of row gcds is G=gcd(J,S)=gcd(m,J), pairwise coprime, whereas det U=S. U is itself canonical normalized of these row gcds iff G=S; this fails generically. Hence duality doesn't preserve the canonical primitive integer lattice family in general.

## Extreme gcd sector (not generic gain)

If G=S, then S|m by known gcd equality. For fixed m, divisor-many S. Allocate g_a=gcd(a,S),g_b=gcd(b,S),g_c=gcd(c,S) pairwise coprime with product S, divisor-many allocations. For fixed a multiple g_a, b multiple g_b and c=S−a−b multiple g_c gives b in a unique residue modulo g_b g_c, so O((A/g_a)(1+B/(g_b g_c)))=O(A/g_a+AB/S)≪A (since S~C≥B) choices (a,b). Thus O_ε(X^ε M A)=Z31 at cap. More generally for dyadic lower G0≤gcd(J,S)~G0, fix m and divisor G~G0, S multiples G length C, same factor allocation and integer congruence yields O_ε X^ε M (C/G0)(A+AB/G0), at cap within Z33 when G0≥Z15. This only covers extreme stage; generic small G is exactly where no canonical dual iteration exists.

Independent internal hostile audit passed the exact determinant, inverse, explicit noncanonical family and actual extreme gcd sector. No generic matrix count or descent.
