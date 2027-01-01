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
