# Persistent curves on the primitive common row: quartic basepoint orbit and conic reduction

Research structural result, 31 December 2026. Independent AI-assisted mathematical audit: PASS; external human peer review pending. This is an arithmetic lemma for fixed primitive row and k, not an unconditional endpoint count.

## 1. Setup

Let a,b,c>0 be pairwise coprime integers, k,m positive, Q=ab+bc+ca, S=a+b+c, P=abc, with kP-S=mQ. Fix a primitive integer row (x,y,z), all components nonzero, with az=cx-by. Let e,f be an oriented basis of the saturated plane lattice, e×f=(z,y,-x), and write (a,b,c)=s e+t f. Then (s,t) is primitive because (a,b,c) is primitive. The forms Q,S,P become integral binary forms of degrees 2,1,3.

Put
 C0=az²+by²+cx²,
 C1=b²y²+c²x²-bcxy,
 W=x²+y²+xy+z²+(x-y)z.
On the plane, C0 Q-S C1=W P and W=(x+z)²+(x+z)(y-z)+(y-z)²>0 whenever a positive triple exists. The common-form identity gives an integer r>0 with
 J:=k C1+W=r Q,
 S r-k C0=-W m.
The second identity follows by substituting the first into the displayed form identity and using kP-S=mQ.

Assume all data have polynomial height in ambient X. They do not need squarefree or prime moduli.

## 2. Four basepoints, one quartic orbit

The plane contains a positive triple, so the restriction of the indefinite ternary form Q has signature (1,1). In more detail, its ambient signature is (1,2), and the orthogonal complement of a vector of positive Q is negative definite. Thus the binary restriction has exactly two distinct real null lines. On a nonzero real Q-null vector, S is nonzero because Q=(S²-a²-b²-c²)/2. Also P is nonzero because P=Q=0 forces at least two of a,b,c zero, which would put a coordinate axis in the plane, contrary to x,y,z all nonzero. Two coordinates have the same sign; with them denoted b,c, the third is -bc/(b+c). Therefore P/S=-(bc)²/(b²+bc+c²)<0. The identity C1=-W P/S on Q=0 shows that C1 is positive on both real null lines.

Let Δ_Q=(x-y+z)²+4xy be the binary discriminant (the plane Gram determinant computation gives this formula). Choose an integral coordinate change so neither null line has t=0. If Δ_Q is nonsquare, the slopes θ=s/t define a real quadratic field. The simultaneous equations Q=J=0 have on each null direction
 t²=-W/(k C1(θ,1)).
This is a nonzero negative number in each real embedding. Hence adjoining t gives a quadratic extension of the real quadratic slope field, and the four distinct basepoints are one Galois orbit of degree four. No basepoint is real or at infinity. Equivalently they are the nonzero points where Q=0,kP-S=0; the sign is minus S.

In particular an auxiliary polynomial G(s,t) with rational coefficients either vanishes at all four basepoints or at none of them.

## 3. Nonpersistent curves

Let G be irreducible over Q of bounded degree and polynomial height, with no basepoint. The algebra Q[s,t]/(Q,J) is finite of dimension four and reduced. Multiplication by G on this algebra is invertible. Consequently there are rational polynomials U,V,L with
 UQ+VJ+LG=1.
The degrees are bounded in terms of deg G and, after clearing denominators, the resulting nonzero integer R on the right has polynomial height. This last fact can be seen directly by writing the multiplication matrix in a bounded-degree basis of the four-dimensional quotient and solving a fixed-size rational linear system; all operations have polynomial-height data.

For an actual point on G=0, Q|J, so Q|R. There are divisor-many possible Q. For each, Bezout with Q(s,t)-Q_actual gives at most 2 deg G points unless G is a common component. In the latter case count all representations of the positive Q_actual by the nondegenerate binary quadratic Q. This is divisor/Pell-many in the polynomial-height box: completing the square reduces to a nonzero integer norm in a quadratic field (or a difference of squares), ideals dividing a fixed nonzero integer are divisor-many, and the number of relevant units in a polynomial-height interval is logarithmic. Thus the number of actual points on a nonpersistent irreducible curve is O_epsilon(X^epsilon).

## 4. Persistent curves and conics

Suppose Δ_Q nonsquare and G of degree d vanishes at a basepoint, hence all four. Over the real quadratic splitting field choose coordinates u,v so Q is a nonzero multiple of uv. The restrictions of J to the two axes are k A u²+W and k C v²+W with nonzero A,C. Each has two distinct roots. Accordingly G|_{v=0} and G|_{u=0} are divisible by the respective quadratic. Their quotients B_u(u),B_v(v) have degree at most d-2 and share constant G(0,0)/W. Put B=B_u+B_v-B_u(0). Then G-JB vanishes identically on both axes, so is divisible by Q, with quotient A0 of degree at most d-2. A rational solution of the resulting finite linear coefficient system exists because it has a solution over the splitting field. Thus
 G=Q A0+J B,   deg A0,deg B≤d-2.
At an actual point Q>0 and J=rQ, so the auxiliary relation reduces exactly to A0+rB=0.

For d=2, A0,B are constants. If B=0, no actual point exists unless G=0 identically. Otherwise r is fixed. The equation (rQ-k C1)(s,t)=W then has a nondegenerate binary quadratic left side: C1 is positive definite because projection of the row plane onto b,c is invertible (z≠0) and x,y nonzero; Q has a negative direction, so rQ-kC1 has a negative direction. A positive value W forces a positive direction too. Hence it is indefinite and nondegenerate. The same uniform binary norm argument gives O_epsilon(X^epsilon) actual points. Persistent lines are impossible because their degree is below two. Together with Section 3, every bounded-height line or conic contains only subpower-many actual tuples on a nonsplit row.

For d=3 the reduction gives affine-linear A0,B. There is a useful but incomplete arithmetic further split. Because J has constant W and quadratic part k C1 while Q is homogeneous, B_int=W B is exactly the constant plus linear part of G, hence is integral. The restricted binary Q is primitive on every saturated primitive plane. For odd p the ambient ternary Gram is nondegenerate modulo p, so a two-dimensional plane cannot be totally isotropic (its orthogonal complement is one-dimensional). Modulo 2 the only nonzero null vectors of ab+bc+ca are the three coordinate axes; their pairwise sums are not null, again excluding a two-dimensional totally null plane. Since a saturated primitive plane has two independent basis vectors modulo every prime, no prime divides all the binary coefficients. Consequently A_int=W A0 is integral by Gauss's lemma from W G-J B_int=Q A_int.

At a prime power p^e|W where S is primitive and the plane discriminant is a p-adic unit, linear coordinates give Q≡S τ and C1≡C0 τ mod p^e. If moreover p∤k and S,C0 are independent mod p, reduction gives
 S A_int+k C0 B_int≡0 (mod p^e).
Thus B_int is a scalar multiple of S mod p^e (its constant term vanishes), by taking S=0 and cancelling the unit-coefficient linear polynomial C0. In particular this restricts the coefficient determinant between the linear parts of B_int and S.

If B_int=λ S exactly, λ≠0, then A_int+λ S r=0 gives
 W λ m=A_int+λ k C0.
This is an affine-linear m relation, not yet a general subpower count. The subcase with zero affine constant does have a direct count. Write m=L(s,t), a homogeneous rational linear form. Then F_h=LQ-kP is a homogeneous cubic and actual F_h=-S. Clear denominators polynomially. If S does not divide F_h over Q, choose a primitive linear coordinate S0=S/content(S) and an integral unimodular complementary coordinate T; modulo S0 the numerator of F_h is a fixed nonzero coefficient times T³. Since gcd(S0,T)=1 on a primitive point, S0 divides that fixed integer, giving divisor-many S0. For every nonzero S0 the polynomial in T is nonconstant (otherwise homogeneity would make F_h a multiple of S0³), so at most three T.

If S divides F_h, actual F_h/S=-1 is a homogeneous quadratic equation. On the two real Q-null directions F_h/S=-kP/S>0. The actual negative value excludes rank-one negative semidefinite forms, and rank-one positive semidefinite forms are also impossible. Thus if actual points exist the quadratic is nondegenerate, and the uniform norm count applies. The nonzero affine constant case and general persistent cubics/higher degrees are not resolved here.

## 5. Square-discriminant rows

In balanced high-minimum boxes A~B~C, the reduced-coordinate bounds give |x|,|y|,|z|≪√A. The rows with Δ_Q a square are sparse: for fixed nonzero x,y, writing Δ_Q=d² gives
 (d-(x-y+z))(d+(x-y+z))=4xy,
 so there are divisor-many z. Thus O_epsilon(A X^epsilon) such rows. The high-minimum identity rQ=kC1+W and r≈M forces ||row||≫√A in these balanced boxes, as C1≪A²||row||² and W≪||row||². The prior row-lattice bound per (k,row) is O_epsilon(A^{3/4} X^epsilon), and K~M/A. Summing the square-discriminant rows costs O_epsilon(M A^{3/4} X^epsilon), below the balanced endpoint M A. This justifies restricting to nonsquare Δ_Q for the generic high-row analysis.

No bound for the number of low-degree curves needed to cover all rows is asserted here. In particular the mixed determinant closure remains obstructed by the W-adic relation torsion, and the persistent nonzero-affine-constant cubic case remains open.
