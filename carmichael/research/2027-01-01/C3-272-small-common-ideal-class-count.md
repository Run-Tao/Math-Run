# C3-272 — Small common ideal-class representatives in the primitive norm field

1 January 2027. Unconditional restricted-sector estimate in the fundamental-discriminant case. It does not use a statistical class-group model or prove that a general tuple belongs to the counted sector. No global C3 improvement or external novelty claim.

## Setting
The actual normalized variables satisfy a<b<c, a~A, b,c~B with B comparable to C, and m~M, k~K, AK~M. Put ρ=A/B≤1, target H*=Bρ^(1/3), D=m²+k, Δ=m²−4D=−3m²−4k, α=(m+√Δ)/2. Assume Δ is a negative fundamental discriminant, Δ<-4. In particular the ring of integers is Z[α]; the non-fundamental conductor case is not included. All heights are polynomial in X and constants may depend on fixed dyadic bounds. Write U_x=1+xα for x=a,b,c and
    p_xy=kxy−m(x+y)−1=(mxy+x+y)/z>0,
where z is the remaining label. From the original k a b c = m(ab+ac+bc)+a+b+c, the known identities (cf. C3-69) are
    U_x U_y=−p_xy conjugate(U_z),
    Norm(U_x)=F(x)=D x²+m x+1=p_xy p_xz.
Hence U_a U_b U_c is a nonzero rational integer. The new theorem counts the actual solutions in which their common oriented edge-ideal class admits a small representative.

## 1. All-prime allocation in the fundamental field
For a prime ideal over an unramified rational prime p, U_x and conjugate(U_x) cannot both be divisible by that ideal. Their difference is x√Δ; √Δ is a unit there, and the alternative p|x makes U_x a unit. Inert primes cannot occur because the inert ideal is preserved by conjugation. At a split prime each vertex U_x is supported, if at all, in just one of the two orientations, and the total valuations across conjugates agree since U_a U_b U_c is rational. With only three vertices, all nonzero matched valuations can be allocated along pairs of oppositely oriented vertices; on each side at least one orientation group has at most one vertex, so the allocation is unique.

At odd ramified p, Δ being fundamental gives v_P(√Δ)=1. If x is a unit at p, the two terms of 2U_x=2+m x+x√Δ have one even valuation (or infinity) and the other valuation exactly 1; if x is not a unit, U_x is a unit. Thus v_P(U_x) is 0 or 1. At ramified p=2, Δ=4d with d squarefree and d≡2 or 3 mod 4, and m is even. Write U_x=v+x√d with integer v=1+x m/2. For even d the same odd-versus-even valuation argument works when x is odd (if x even, U_x is a unit). If d≡3 mod4 and x odd, then v even implies U_x is a unit since √d is a unit; v odd gives Norm(U_x)=v²−d x²≡2 mod4, hence valuation exactly 1 at the unique prime of norm 2. Thus also at p=2 each ramified valuation is 0 or 1. The sum over three vertices is even because the product is rational and ramification index two. If there is a contribution it pairs exactly two vertices; allocate the common prime ideal to their edge.

Consequently there are integral edge ideals E_ab,E_ac,E_bc (orientation at a for the first two, at b for the third) with
    (U_a)=E_ab E_ac,
    (U_b)=conjugate(E_ab) E_bc,
    (U_c)=conjugate(E_ac) conjugate(E_bc).
Their three norm products equal the products of positive p_xy above, so their individual norms equal p_xy (solve the three positive product equations). Orient E1=E_ab, E2=conjugate(E_ac), E3=E_bc. The three classes [E1],[E2],[E3] are then identical in the ideal class group. This part refines C3-69 by treating all primes in the f=1 case; the count below is the main new step.

## 2. Linear-bilinear representative count

Let J be any primitive integral representative of this common class with norm n, and write E_i=θ_i J. Since E_i is integral, θ_i∈J^(−1)=conjugate(J)/n. Put λ_i=n θ_i∈conjugate(J). Their norms are n p_i where p1=p_ab, p2=p_ac, p3=p_bc. The only units in this field are ±1. The ideal product equations give signs σ_j∈{−1,1} such that
    λ1 conjugate(λ2)=n σ1 U_a,
    conjugate(λ1) λ3=n σ2 U_b,
    λ2 conjugate(λ3)=n σ3 U_c.
All choices of signs can simply be counted.

The primitive ideal conjugate(J) has a standard Hermite basis (n,ω′), ω′=(-b0+√Δ)/2, where b0 is an integer chosen modulo 2n, and Norm(ω′)=n c0 for an integer c0, so 4 n c0=b0²−Δ. For completeness: a nonzero integral ideal in Z[α] has integer lattice Hermite generators n and r+sα, where closure under α implies s divides n,r. If s>1 it is a scalar multiple ideal, contradicting primitiveness. Thus s=1, so the second generator has the indicated form after an integral shift.
Write λ_i=n u_i+ω′ v_i. Imaginary parts and norms imply
    |v_i|≤2 sqrt(n p_i)/sqrt(|Δ|).
For i=1,2, p_i≍AM and |Δ|≍M², hence |v_i|≪sqrt(n/K).
In the basis 1,α, since ω′=α−(m+b0)/2, the constant coefficient of the first product equation divided by n is
    n u1 u2+c0 v1 v2+(m−b0)u1 v2/2−(m+b0)v1 u2/2=σ1.
Using the norm identity for ω′ yields the exact factorization
    (2 n u1−(m+b0)v1)(2 n u2+(m−b0)v2)
       =4(n σ1−D v1 v2).
The right side is a nonzero integer provided n<D: if v1 v2=0 it is ±4n; otherwise |D v1 v2|≥D>n. It is of polynomial height. Each signed divisor pair fixes u1,u2 uniquely when integral. There are therefore X^ε possible (u1,u2) for fixed v1,v2 and σ1. It follows that the total possibilities for λ1,λ2 are ≪X^ε(1+n/K), with no assumption about the orientation of reduced representatives.

Now show λ3 is uniquely determined once λ1,λ2 and σ2,σ3 are given. Write λ_j=x_j+y_j α and λ3=x+yα using rational coordinates (integer for actual integral elements). The constant coefficients in the second and third product identities give
    (x1+m y1)x+D y1 y=n σ2,
    x2 x+(m x2+D y2)y=n σ3.
Let C0,L0 be respectively the constant and α coefficients of λ1 conjugate(λ2); then C0=nσ1 and L0=nσ1 a. The determinant of this two-by-two linear system is exactly m C0−k L0=−nσ1(ka−m), which is nonzero. Indeed direct expansion uses α²=mα−D and D=m²+k. For an actual solution ka−m>0 because (ka−m)bc=(am+1)(b+c)+a. Hence λ3 is unique over Q; any nonintegral or otherwise inadmissible candidate is rejected. Finally the α coefficients of the three product identities recover a,b,c uniquely. For fixed m,k,J and signs, each candidate represents at most one actual tuple.

The resulting uniform bound is
    # actual tuples at fixed (m,k,J) ≪ε X^ε(1+n/K),  n<D.

## 3. Summation and endpoint region

Every integral quadratic ideal of norm n arises from prime ideals over the rational primes dividing n, with at most two choices of prime factors and all residue degrees at least one. Thus there are at most τ(n)^2 ideals of norm n. Any nonprimitive ideal can be divided by an integer scalar to a smaller primitive representative in the same class, so if the common class admits any ideal of norm ≤U it admits a primitive one. We may sum over all such primitive representatives; overcounting a tuple is harmless. Suppose U<D for all fixed m,k boxes under consideration (holds for the endpoint choices below). The number of actual tuples in the small common class sector is at most
    ≪ε X^ε M K Σ_{n≤U}(1+n/K)
    ≪ε X^ε M (K U+U²).
Here divisor powers are absorbed in X^ε with arbitrary slack. No class-number estimate, principal ideal algorithm or distributional hypothesis enters. The result is endpoint-compatible whenever U≤min(H*/K,√H*) up to fixed constants. At the adjacent scale A=T^(3−δ), B=T³, K=T^(1+4δ/3), H*=T^(3−δ/3), 0≤δ≤.1, this permits U=T^(3/2−δ/6). At the historical T35 scale A=T^4,B=T^5,K=T^3,H*=T^(14/3), it permits U=T^(5/3). This concerns any class admitting a genuinely small representative, not an assertion that such representatives exist with these bounds for every class. Standard full-class representatives have norm of order at most sqrt(|Δ|)≈M, much larger in the hard boxes. The complement and the conductor f>1 remain open.

Provenance: the norm chart and ideal allocation originate in C3-69; the new bilinear divisor factorization and unique third vector provide an actual count in a specified small ideal-class sector. Root coordinating algebra check passed; hostile review passed. No claimed novelty beyond this project’s current notes and no formal Lean proof of the algebraic-number-theoretic statements.
Independent review: both review14 and arithmetic independently PASS all-prime ideal allocation (including ramified 2), orientation, representative integrality, signed constant factorization, third-vector determinant, scale and summation. No human review. An equivalent shorter factorization uses λ_i=x_i+y_iα directly with integral x_i,y_i: x1(x2+m y2)=nσ1−D y1 y2. This gives the identical divisor bound for each y1,y2 and does not need to write the primitive ideal basis; the basis version above shows the same result explicitly. In fact one can use this simpler proof for any integral J of norm n≤U, primitive or not. The original theorem is unchanged.

**Coordinating review:** the all-prime fundamental field case, primitive Hermite basis, constant-coefficient factorization and third-vector linear determinant were independently checked in full. External peer review pending. No conductor f>1 or generic class-distribution claim.

## 4. General conductor: primitive coordinates in the maximal order

Let Δ=f² Δ_K with Δ_K the fundamental discriminant and f the order conductor. Work in O=Z[ω], where ω=(e+sqrt(Δ_K))/2 with e∈{0,1} chosen with the appropriate parity. Then α=A0+fω for integer A0=(m−f e)/2. Assume |Δ_K|>4 so the units are ±1.

For x=a,b,c write A_x=1+A0 x and define
    d_x=gcd(A_x,f),   β_x=(1+xα)/d_x.
Its two O-basis coefficients are A_x/d_x and f x/d_x. They are coprime: gcd(A_x,x)=1, so the complete rational common divisor of A_x and f x is exactly d_x. The product β_a β_b β_c is rational (divide the known product of the U_x by d_a d_b d_c), and it is an algebraic integer, so a rational integer.

The all-prime ideal orientation and valuation argument of Section 1 now applies to these primitive β_x, not necessarily to U_x themselves. Indeed a prime ideal dividing β_x and its conjugate at an unramified prime would divide both O coefficients since their difference is the second coefficient times sqrt(Δ_K), a unit multiple there; primitiveness rules that out. Inert primes are absent for the same reason. At odd ramified primes the second coefficient, if divisible by p, forces the first to be a unit; otherwise the odd/even valuation argument on twice β_x shows the valuation is at most one. For ramified 2 use the identical coefficient argument in O=Z[√d]: if d is even and the second coefficient odd, the terms have different valuations when the first is even; if d≡3 mod 4 and both coefficients odd the norm is 2 mod 4. All other primitive possibilities at that ramified prime are units. Thus at each ramified prime the contributions again pair at most two vertices, and at each split prime rationality of the product matches conjugate orientations between vertices. We obtain E_ab,E_ac,E_bc with the product descriptions of Section 1 for (β_a),(β_b),(β_c). Their norms are
    Norm(E_xy)=p_xy d_z/(d_x d_y),
by solving the three positive product equations for Norm(β_x)=F(x)/d_x².

A useful exact bound is that every ratio d_z/(d_x d_y)≤1. Here is the full conductor valuation justification valid even at 2. Put T0=Tr(ω), N0=Norm(ω). The vanishing coefficient of ω in the rational product U_a U_b U_c, divided by f, is
    a A_b A_c + b A_a A_c + c A_a A_b
    + f T0 (ab A_c+ac A_b+bc A_a) + f²(T0²−N0)abc =0.
Fix p^e exactly dividing f and write i_x=min(e,v_p(A_x)). If the largest of the three depths were unique, order them i_c>i_b≥i_a after relabeling. Then c is a p-unit, since A_c≡0 mod p implies A0 c≡−1 mod p. Also i_a,i_b<e are their actual valuations. The term c A_a A_b has valuation exactly i_a+i_b; both other first-order terms have greater valuation. Every term with a factor f has valuation at least e+i_a>i_a+i_b, and the terms with f² still larger. This contradicts the zero sum. Thus the largest two clipped depths are equal for each p|f, implying i_z≤i_x+i_y for any permutation. Hence d_z divides d_x d_y and each indicated ratio is at most one. In particular the two small oriented edge ideals have norms O(AM), even without a conductor or gcd equidistribution premise.

The class orientations are as before, E1=E_ab,E2=conjugate(E_ac),E3=E_bc. Choose any common integral class representative J of norm n and λ_i=n θ_i in conjugate(J), so Norm(λ_i)=n Norm(E_i). The product identities now have right sides n σ_i β_label. Fix d_a,d_b,d_c in divisor-many ways (each divides f) and the three unit signs. In α-coordinates λ_i=x_i+y_i α, the rational coordinates X_i=f x_i,V_i=f y_i are integers because λ_i∈O and α=A0+fω. The imaginary part gives
    |V1|,|V2|≪ f sqrt(n/K).
For the first product, const in the α-basis is C0=nσ1/d_a and α coefficient L0=nσ1 a/d_a. Multiplying the constant equation by f² gives the integer factorization
    X1 (X2+m V2)=f² n σ1/d_a−D V1 V2.
The right side is nonzero whenever f² n<D, and integral since d_a|f. Its height is polynomial. This provides divisor-many X1,X2 per V1,V2. The two linear equations for λ3, now with right sides n σ2/d_b and n σ3/d_c, retain determinant m C0−k L0=−nσ1 h/d_a≠0. Thus recovery of λ3 and all three labels is unique once these data and signs are fixed. The α coefficient of each product supplies its label by multiplication by the corresponding d_x/(n σ_i). This proves a uniform count for a fixed m,k,J
    ≪ε X^ε(1+f² n/K)
under the stipulated field-units and nonzero-factor conditions. Sum over ideal norms n≤U to get ≪ X^ε(U+f² U²/K) for fixed m,k. In particular, for all f≤F0 this already gives the uniform aggregate ≪X^ε M(KU+F0² U²).

## 5. Averaging conductors, sharper aggregate

For every r≥1, first fix k and count m with r²|3m²+4k. The number of m residue classes modulo r² is ≪ X^ε sqrt(gcd(k,r²)). At odd primes other than 3 this is the elementary square-root count for an equivalent unit-leading square congruence. At 2 with e=v_2(r)≥1, m must be even; set m=2m′, divide by 4, count roots modulo 2^(2e−2) by the usual bound (at most four times the square-root gcd), and lift with a bounded factor. At 3 with e≥1, 3|k is necessary; divide the congruence by 3, count roots modulo 3^(2e−1), and lift by a factor 3. The prime-power bounds combine with CRT. Averaging the multiplicity over positive k~K costs ≪ X^ε K: expand sqrt(gcd(k,r²))≤Σ_{d|r²,d|k} sqrt(d) and use O(K/d) positive multiples of d, so the remaining divisor sum Σ_{d|r²}d^(−1/2) is X^ε. Therefore the number of pairs in the dyadic m,k boxes with r²|Δ is ≪ X^ε K(1+M/r²).

As the conductor itself satisfies f²|Δ, we get
    Σ_{m~M,k~K : f≤F0} f²
      ≤ Σ_{r≤F0} r² #{(m,k):r²|Δ}
      ≪ X^ε K(F0³+MF0)
      ≪ X^ε MKF0       if F0≤sqrt M.
The sum is over positive integers. Apply the fixed-(m,k) class bound weighted by f², rather than by F0². The new conductor-averaged sector estimate is
    # actual tuples with f≤F0 and common class admitting norm n≤U
        ≪ε X^ε M (K U+F0 U²),
provided F0² U<D on the relevant boxes and the quadratic field has units ±1. In the hard ranges H*≤B≪M, F0≤sqrt M and the endpoint condition
    U≤min(H*/K, sqrt(H*/F0))
imply both the nonzero condition and |Δ_K|>4 for sufficiently large X.

Comparison with the conductor tail already proved in C3-69. Actual m is even; since Δ=-4E with E=3(m/2)²+k, its conductor is the squarepart of E up to a factor 2. That note gives ≪X^ε K(M/F0+M^(2/3)) parameter pairs with f>F0. In the comparable hard boxes h≈AM/B, so for given m,k the possible a from h=ak−m have length O(AM/(BK))=O(Aρ), which grows by a power. Each (a,m,k) has divisor-many b,c from the positive norm factorization. Consequently the conductor-tail incidence cost is
    ≪ X^ε (M²ρ/F0+M^(5/3)ρ).
With F*=Kρ^(5/3), this is endpoint-compatible whenever F*≥1 and M^(2/3)ρ^(2/3)≪B (both named hard scales). Also F*≤sqrt M there. Thus, after this separately established conductor deletion, the uniform small-class cut permits U≤min(H*/K,sqrt(H*/F*)). This gives U=T^1 on the adjacent ray A=T^(3−δ), B=T³, K=T^(1+4δ/3), 0≤δ≤.1; U=T^(5/3) on historical T35 A=T^4,B=T^5,K=T^3. For a bounded conductor one retains the stronger threshold of Section 3. These are bounds for tuples with a small representative in the actual edge-ideal class. They do not claim that generic ideal classes have small representatives, and they do not dispose of the large-representative sector or the full endpoint.

Independent review of Sections 4–5: arithmetic and review15 both PASS the maximal-order primitive coordinate allocation, all-prime clipped-depth ratio (including p=2), constant factorization and determinant, weighted conductor mass, conductor-tail use and both scale cutoffs. Root also checked these points. Working proof note only; no external review and no global class-distribution conclusion.

## 6. Exact connection to the original relation lattice, and why class reduction alone does not finish the problem

The common-class minimum can itself be described as a two-dimensional arithmetic lattice minimum, without a class-group algorithm. Keep the notation of Section 4 and put P=Norm(E_ab)=p_ab d_c/(d_a d_b). The primitive O-coordinate vector β_a=A'_a+(fa/d_a)ω, A'_a=(1+A0 a)/d_a, belongs to the ideal E_ab. Extend this primitive integer vector to a unimodular integral basis of O. In these coordinates the kernel of taking the determinant with β_a is its integral span. Because E_ab contains β_a and has index P as an integral lattice, membership of λ=X+Vω in E_ab is exactly
    A'_a V−(fa/d_a) X=t P,   t∈Z.
Thus the pairs (t,V) form the lattice
    Λ={ (t,V)∈Z² : A'_a V≡t P mod fa/d_a }.
Its determinant is fa/d_a, since gcd(A'_a,fa/d_a)=1 from gcd(1+A0 a,fa)=d_a. The displayed equation is bijective with λ∈E_ab by solving for the integer X.

The two embedding coordinates of λ are exactly
    Re λ=(m/(2f)+1/(fa))V−d_a P t/(fa),
    Im λ=sqrt(|Δ_K|) V/2.
Since |Δ_K|≈M²/f², the norm is uniformly comparable to (M/f)²V²+(d_a P/(fa))² t². The mixed term in the real coordinate cannot defeat the imaginary coordinate: the two expressions define a uniformly controlled linear shear after scaling. Divide by P≈AM d_c/(d_a d_b). This gives
    Norm(λ)/P ≍ (K/f²) [(d_a d_c/d_b) t²+(d_a d_b/d_c) V²].
For any nonzero λ∈E_ab, the integral ideal (λ) E_ab^(−1) represents the inverse class and has norm Norm(λ)/P. Conversely every integral representative I in the inverse class has product I E_ab=(λ) with integral λ∈E_ab and this norm ratio. Conjugation preserves norms and inverts classes, so the minimum integral representative norm in the original common class equals the minimum of Norm(λ)/P over nonzero λ∈E_ab. Therefore, up to the uniform constants for the dyadic box, the exact class-norm minimum is the minimum of the displayed quadratic form on nonzero (t,V)∈Λ.

For f=1, all d_x=1, P=p_ab and A'_a≡1 mod a, P c≡b mod a. Hence Λ precisely becomes
    Λ_{a;b,c}={ (t,V)∈Z² : cV−bt≡0 mod a },
with determinant a. The smallest common class norm is comparable to K times the squared Euclidean shortest nonzero vector length in this ordinary relation lattice. This identifies the small-class sector with a very short integer linear relation among the three labels. It also quantifies the remaining obstruction: generic well-rounded relation lattices have squared shortest length of order a, for which the class norm is of order M, not sqrt(H*). Minkowski gives only the bound of order M (or M/f in the general weighted form, since the weighted lattice area is exactly of that order). None of these facts establishes that actual high-degree fibers have anomalously short relations. The class ideal count is valuable precisely on that restricted geometric sector, and cannot be silently promoted to a large-class average.

Independent review: arithmetic independently PASSed the primitive-vector determinant criterion, norm comparability, ideal inverse-class correspondence, fundamental simplification and weighted Minkowski scaling. No further count is asserted in this section.
