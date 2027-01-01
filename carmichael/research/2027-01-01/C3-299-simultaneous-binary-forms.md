# C3-299: Simultaneous positive binary forms from the two conjugate-base strips

2027-01-01. Exact structural chart, no aggregate estimate for the generic region.

Fix actual a,b,c,m,k, write s=b+c,E=bc+as,D=1+ka²,h=ak−m>0,u=D−ah=am+1. Then hE=Ds+a. In particular E+b²≡0 mod s and h b²+a≡0 mod s. Let
    Λ_s={(j,y)∈Z²:y≡b j (mod s)}.
It has index s. For any basis M (columns (j_i,y_i)), let j,y denote its two rows. Define integral positive definite symmetric matrices
    F=(a jᵀj+h yᵀy)/s,
    G=(E jᵀj+yᵀy)/s.
Their integrality follows componentwise from the two congruences. The determinants are ah,E and the exact rank-one update is
    hG−F=D jᵀj.
The shared row j is primitive because the projection Λ_s→Z on the first coordinate is surjective. Inverse matrix evaluation gives
    j adj(F) jᵀ=h s.
In fact given a,F,j from an actual tuple, h=det F/a and s=(j adj F jᵀ)/h. Then the rank-one matrix yᵀy=(sF−a jᵀj)/h recovers y up to sign. Since gcd(j_1,j_2)=1, a Bezout combination of the congruences y_i≡b j_i mod s recovers b modulo s, and 0<b<s fixes b; the sign of y interchanges b,c. Thus E=bc+as,D=(hE−a)/s,k=(D−1)/a²,m=ak−h are all recovered. No fixed k is needed for this injective recovery, and invalid candidates can be discarded. The same chart is valid without ideal properness, invertibility, or fundamental discriminant assumptions.

The natural basis M=[[1,1],[b,−c]] (det −s) gives
    G=[[a+b,a],[a,a+c]],
    F=[[h(a+b)−D,−u],[−u,h(a+c)−D]].
Thus G in this original basis is a reduced positive binary form in the sense |2 G12|≤G11≤G22 when a≤b≤c. F is a half-unit off-diagonal shift of the ideal norm matrix in basis (a+bθ,a+c−cθ) for θ²−θ+D=0: that norm matrix has off-diagonal 1/2−u and determinant D−1/4, whereas F has off-diagonal −u and determinant ah. The distinction is essential.

For one vector (j,y)∈Λ_s, put ℓ=(a j²+h y²)/s and r=(E j²+y²)/s. These are positive integers for nonzero (j,y), with
    h r=D j²+ℓ.
In particular, for fixed j,y,ℓ,a,k the number of actual positive shapes is divisor-many, since h divides the nonzero D j²+ℓ and s=(a j²+h y²)/ℓ. Indeed E=(Ds+a)/h, q=E−as, and the positive roots b,c of Z²−sZ+q determine the shape up to order. No gcd mask is needed.

A weighted Dirichlet or two-dimensional Minkowski rectangle produces nonzero (j,y) with |j|≲s^(1/2)(h/a)^(1/4) and |y|≲s^(1/2)(a/h)^(1/4), hence product of the coordinate range bounds O(B), and ℓ≲sqrt(ah). In adjacent boxes the j,y range product matches a natural B-sized parameter budget; the unresolved third parameter ℓ and actual occupancy prevent an endpoint cover. In particular one may not simply omit ℓ in using the divisor completion above.

Generic uniqueness for a balanced reduced F basis: if h is squarefree and F modulo each prime dividing h has rank one, then zᵀF z≡0 mod h is a single linear congruence at each prime (including p=2 only when the coefficient reduction is a nonzero square of a nonzero linear form). Consequently primitive z of length o(sqrt(h)) solving it occupy at most one unoriented rational direction: for any two such z,z', their determinant is divisible by h and has absolute value <h, hence zero. In the actual chart z=(j_2,−j_1)ᵀ is primitive and solves this congruence since F(z)=hG(z). If a balanced reduced F basis has both form diagonal entries O(sqrt(ah)), then from the expression of F in M one gets |j_i|≲sqrt(s) (h/a)^(1/4), so |z|²≲ B sqrt(M/B). This is ≪h in the adjacent boxes. Under the stated rank/squarefree and balanced-basis hypotheses the primitive j direction, and hence the actual shape given F, is unique up to sign/order. A balanced reduced F basis is not asserted universally, and squarefull/nonunit h require separate arguments. The form-parameter count itself still far exceeds the endpoint. No global saving is claimed.

## Audit and limitations

The independent fourth-digit reviewer passed the exact simultaneous form chart, rank-one identity, reconstruction and divisor completion, and the coordinator independently checked them. The bounded-basis/squarefree uniqueness argument retains its explicit prerequisites. This does not bound the number of occupied form classes, establish a global saving, or claim external human review.

## Strengthening: matrix kernel removes the squarefree hypothesis

For actual coprime b,c, define u=D−ah=am+1. Then hq−us=a and gcd(a,u)=1 imply gcd(h,u)=1. In the natural basis F has entries hb−u, hc−u, −u; its content therefore divides gcd(u,hb,hc)=1 because gcd(b,c)=1. Integral unimodular changes of basis preserve content and determinant, so the Smith normal form of F is diag(1,ah). For z=(j₂,−j₁)ᵀ, the determinant of the lattice basis gives y z=±s and j z=0, hence the exact matrix equation Fz=±h yᵀ. Thus every actual z is in the matrix kernel of F modulo h. The Smith decomposition shows that this kernel is an invertible linear transform modulo h of the single coordinate ray; for any two kernel vectors z,z′, h divides det(z,z′), without any squarefree condition. In a balanced reduced basis the earlier bound |z|²≪B sqrt(M/B)=o(h) makes this determinant strictly smaller than h in absolute value. By primitivity, all actual z have the same direction up to sign. Consequently the shape uniqueness for fixed a,F in a balanced reduced basis holds for every actual h, without the earlier squarefree or prime-rank mask. It remains conditional on the balanced-basis size, and does not itself count occupied forms.

Independent review: the fourth-digit reviewer derived the strengthening, the geometry reviewer independently passed all steps, and the coordinator independently checked the content/SNF, determinant and size arguments. No global exponent change.
