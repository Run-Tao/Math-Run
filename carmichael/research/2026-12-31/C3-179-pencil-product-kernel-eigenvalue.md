# Common-row pencil discriminant: product-kernel and eigenvalue sectors

Research note, December 31, 2026. Independent AI-assisted mathematical audit: PASS; external human review pending. These are restricted high-minimum sectors. No assertion that the pencil discriminant usually has a small kernel or lies near its boundary.

## 1. Exact discriminant

Use the C3-155/C3-162 common triangle for actual positive pairwise coprime a<b<c,m,k with Q=ab+bc+ca, S=a+b+c, k abc=mQ+S. Fix primitive nonzero row x,y,z with az=cx−by; k≪K=M/A in ordered dyadic scales A≤B≤C, ABC M³≪X. Let r≤R≪M be the reduced minimum and
    H=(x+y+z)²−4yz>0,
    S_n=z−x+y,
    W=(x+z)²+(x+z)(y−z)+(y−z)²>0,
    P=xyz≠0.
Direct expansion gives 3H+S_n²=4W. Define D_short=c²x²+b²y²−bcxy. The exact C3-162 identity is
    r Q−k D_short=W.

Choose an oriented saturated integral basis e,f of the plane z a+y b−x c=0, so e×f=(z,y,−x) up to sign and all basis coordinates may be taken polynomial-height by the C3-161 lattice reduction construction. In its integer coordinates (s,t), the binary forms Q and D_short are integral. In rational coordinates (a,b) they are
    Q=[z a²+(x+y+z)ab+y b²]/x,
    D_short=z²a²+zy ab+y²b²
(the second formula uses c x=z a+y b). The coordinate change from (s,t) to (a,b) has determinant ±x, by the primitive cross product's third entry. Binary quadratic discriminants transform by the square of this determinant. Computing the coefficients of F=rQ−kD_short therefore gives its integral discriminant
    Δ_F=H r²+2 S_n P r k−3P² k².
The form F is indefinite nondegenerate: the row plane has a positive actual vector for Q and a strictly negative direction because the ambient Q has signature (1,2). D_short is positive definite on the plane (use coordinates b,c and x,y≠0). Thus F has a strictly negative direction, while the actual tuple gives value W>0. Hence Δ_F>0.

Its exact completion is
    H Δ_F=(H r+S_n P k)²−4W P² k².
This uses 3H+S_n²=4W and retains every sign of the row coordinates. The positive right-side norm constant in the equivalent Pell equation below is nonzero because W>0 and P,k≠0.

## 2. Small squarefree kernel of the product H Δ_F

Let D be the positive squarefree kernel of the positive integer H Δ_F, so H Δ_F=D t_0² with t_0>0. For fixed row, positive k and a prescribed D,
    (H r+S_n P k)²−D t_0²=4 W P² k².
All quantities have polynomial height in X. If D=1, factor the difference of squares. If squarefree D>1, the element H r+S_n P k+t_0√D is an algebraic integer in the maximal real quadratic order of fixed nonzero norm 4W P² k². Uniformly divisor-many ideals of that norm and O(log X) units per ideal give O_ε(X^ε) representations, as in the previous null-kernel note. In detail at most two prime ideals lie over any rational prime, and a real quadratic unit of absolute embedding >1 is at least the golden ratio by its integral trace and norm ±1. Polynomial-height nonzero norm bounds both embeddings above and below. Thus there are divisor-many possible r for fixed (row,k,D), with no fixed-field constant.

For each fixed row,k,r there are also O_ε(X^ε) actual tuples: the integral nondegenerate binary form F(s,t)=W has fixed nonzero represented value. If its leading coefficient is zero, choose an integral shear or swap to make it nonzero. Completing the square gives an ordinary nonzero norm equation of polynomial height, with divisor-many representations by the same real-quadratic or split-factor argument. This is exactly the simpler C3-162 fixed-row,k,r argument; all original coordinates and m are then determined.

The nonzero reduced second-coordinate row width product is
    X_1Y_1Z_1≈√(ABC)(R/M)^(3/2),
with X_1=H_0/C,Y_1=H_0/B,Z_1=H_0/A, H_0=√(ABC R/M), and empty sectors if a nonzero coordinate width is too small. Summing over D≤D_cut,k≪K and rows gives
    N(ker_sf(H Δ_F)≤D_cut,r≤R)
       ≪_ε X^ε (M/A) D_cut √(ABC)(R/M)^(3/2).
Thus at R≈M this is endpoint-sized M(ABC)^(1/3) whenever D_cut≤A/(ABC)^(1/6): historical T35 threshold T^(5/3), balanced T21 threshold T^(3/2). The theorem covers small kernel of the product even if H and Δ_F have large individual kernels that cancel. It does not assert typical cancellation. The same proof with D the squarefree kernel of Δ_F alone uses the positive integer coefficient H D in the Pell equation and then extracts its square part; the product-kernel form is more inclusive in that specific cancellation direction.

## 3. Generalized eigenvalue resonance

The two roots of the discriminant as a quadratic in r/k are
    λ_+=(-S_n P+2|P|√W)/H>0,
    λ_-=(-S_n P−2|P|√W)/H<0,
because 4W>S_n². Hence Δ_F=H(r−kλ_+)(r−kλ_-), and for actual r>0 and Δ_F>0, r>kλ_+. In a sector Δ_F≤H r U (U≥0),
    0<r−kλ_+ = Δ_F/[H(r−kλ_-)] ≤ U.
For fixed row,k, at most O(U+1) integral r are possible. The same fixed-r binary norm count gives
    N(Δ_F≤H r U,r≤R)≪_ε X^ε (M/A)(U+1)√(ABC)(R/M)^(3/2).
At high R≈M it is endpoint-sized when U+1≲A/(ABC)^(1/6). This is proximity to the positive generalized eigenvalue of the Q,D_short pencil, not the older linear resonances r−kxy etc.

In the very thin subregion 2K_max U<1, where K_max is the actual upper bound for k, the reduced rational r/k is a continued-fraction convergent of λ_+ by Legendre's criterion (the denominator after cancellation is at most k). Equality is impossible since Δ_F>0. Rational λ_+ also has only logarithmically many convergents, allowing either standard finite expansion. For fixed row there are therefore O(log X) possible reduced fractions with denominator≤K_max. Each lifting gcd(r,k) divides W by rQ=kD_short+W, so divisor-many scales occur. This gives O_ε(X^ε) (r,k) labels per row in this very thin sector and total O_ε(X^ε √(ABC)(R/M)^(3/2)). This refinement is not needed for the broader eigenvalue sector.

## 4. Related exact resultant identity (structural)

For the saturated binary row forms, Res(Q,D_short)=W (xyz)². One derivation chooses Q=A_0(s−θ_1 t)(s−θ_2 t), A_0≠0, with real null roots. For each physical coordinate linear form a,b,c evaluated at (θ,1), its product over the two roots equals respectively xy/A_0, xz/A_0, −yz/A_0. Indeed for a linear form ℓ=ℓ_e s+ℓ_f t the product is Q(ℓ_f,−ℓ_e)/A_0; in physical coordinates these primitive minors give vectors (0,x,y),(−x,0,−z),(−y,z,0) up to simultaneous signs, yielding the stated Q values. Likewise the sum form S has root product −W/A_0 (its corresponding zero-sum vector is (x+y,−x−z,z−y) up to sign). Since C_0 Q−S D_short=abc W, and at every nonzero real null vector S≠0, we get
    D_short(θ,1)=−W abc(θ,1)/S(θ,1).
Taking root products gives W(xyz)²/A_0², hence the claimed homogeneous resultant. In particular the two quadratics have no common root; the four cubics sQ,tQ,sD_short,tD_short form an invertible rational cubic pencil. This identity explains algebraically why the stationary scale is governed by √W. It supplies no independent generic congruence beyond the exact original row equation.
