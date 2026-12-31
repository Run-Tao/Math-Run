# Small squarefree kernel of the common-row null discriminant

Research note, 31 December 2026. Independently AI-audited PASS by a mathematical reviewer and the root reviewer; external human review pending. A local high-minimum arithmetic sector, not a generic endpoint theorem.

Use the exact common triangle and reduced-form coordinate widths from [C3-153](C3-153-unconditional-reduced-form-positive-norm.md), [C3-155](C3-155-universal-common-lattice-triangle.md) and [C3-161](C3-161-triangle-row-lattice-resultant.md). For an actual normalized tuple with
    k abc=m(ab+bc+ca)+a+b+c,
a<b<c positive pairwise coprime, fix the ordered dyadic scales A≤B≤C,M, ABC M³≪X, k≪K=M/A, reduced minimum r≤R≪M. In the hard boxes where all three pair norms exceed M by a power, the second-coordinate labels x,y,z are nonzero and primitive, satisfy a z=c x−b y, and have widths
    |x|≪X_1=H_0/C, |y|≪Y_1=H_0/B, |z|≪Z_1=H_0/A,
    H_0=√(ABC R/M).
The row lattice Λ={(a,b,c)∈Z³:z a+y b−x c=0} is primitive. Its scaled covolume under diag(1/A,1/B,1/C) is ||(Az,By,−Cx)||/(ABC). The C3-161 shortest-basis and nonzero resultant argument gives, for each fixed primitive row and positive k,
    # actual tuples ≪_ε X^ε [1+√(ABC/||(Az,By,−Cx)||)].
We use precisely this audited estimate, with no assertion about generic row distribution.

## Null discriminant and uniform norm count

On the plane eliminate c=(za+yb)/x (x≠0):
    x (ab+bc+ca)=z a²+(x+y+z)ab+y b².
The real ambient ternary Q=ab+bc+ca has signature (1,2). Its restriction to a plane containing an actual positive triple is indefinite nondegenerate (the Q-orthogonal complement of one positive vector is negative definite). Hence the displayed binary quadratic has strictly positive discriminant
    H=(x+y+z)²−4yz
     =(z+x−y)²+4xy.
Write H=D t² with positive squarefree integer D≥1,t≥1. Fix nonzero x,y and a candidate D. Then
    (z+x−y)²−D t²=−4xy≠0.
All heights are polynomial in X. For D=1 factor the two signed differences of squares; the fixed nonzero right side gives divisor-many representations. For squarefree D>1, interpret z+x−y+t√D as an algebraic integer in the maximal order of the real quadratic field. Its nonzero signed norm is −4xy. The number of integral ideals of the corresponding absolute norm is divisor-bounded uniformly in D, since at most two prime ideals lie over any rational prime. Generators of a principal ideal of that norm differ by units. A nontrivial real quadratic unit with absolute embedding >1 has embedding at least (1+√5)/2, by its integral trace and norm ±1; both embeddings of our algebraic integer are bounded by polynomial heights and below by inverse-polynomial heights because the signed norm is nonzero. Thus at most O(log X) units per ideal occur, uniformly in D. This proves O_ε(X^ε) choices of z for fixed (x,y,D), including both signs of z; imposing t≥1, row width and primitivity can only decrease the count. No fixed-field implied constant or class number estimate is used.

One could instead fix y,z and use the first discriminant expression, or fix x,z using H=(x+y−z)²+4xz. Eliminating z is strongest because Z_1≥Y_1≥X_1.

## Weighted sum and endpoint-sized sector

Let D_*≥1 be a squarefree-kernel cutoff. There are at most D_* possible D. For each x,y,D, the preceding divisor count removes the entire z interval; there is no additional z-summation. Sum the row-lattice estimate over |x|≪X_1,0<|y|≪Y_1 using
    ||(Az,By,−Cx)||≥B|y|,
    Σ_{0<|y|≲Y_1}|y|^(−1/2)≪√Y_1.
As in the earlier row theorem, the nonzero coordinate restrictions permit the width factors X_1,Y_1 without additive endpoints (if a width is below an absolute positive constant, there are no admissible labels). The resulting count is
    N(D≤D_*,r≤R)
      ≪_ε X^ε K D_* X_1 Y_1 [1+√(ABC/H_0)]
      = X^ε D_* R [1+(ABC)^(1/4)(M/R)^(1/4)].
Here X_1Y_1=H_0²/(BC)=AR/M and K=M/A. The term in brackets is dominated by its second term up to constants since R≪M and ABC≫1. Therefore
    N(D≤D_*,r≤R)≪_ε X^ε D_* (ABC)^(1/4) M^(1/4) R^(3/4).
In particular at generic high R≈M this is endpoint-sized M(ABC)^(1/3) when
    D_*≤(ABC)^(1/12).
At the historical T35 scales ABC=T¹⁴,M=T⁷ this reads N≪X^ε D_* T^(21/2), hence reaches the endpoint for D_*≤T^(7/6). At balanced T21, ABC=T⁹,M=T⁴, the bound is D_* T^(25/4), reaching endpoint for D_*≤T^(3/4). A lower cutoff by a fixed power gives strict saving. The rationally split null cone (D=1) is included.

The estimate is completely unconditional in the stated nonzero-label hard boxes, using only the exact normalized equation, common-lattice construction, and audited row-lattice resultant. It does not imply that generic H has small squarefree kernel. The large-kernel sector remains open.

## Finite actual example outside the simple small-kernel pattern

Take (a,b,c,m,k)=(207,266,317,596,7). The three prime factors 123373,158537,188933 pass trial division through their square roots, and their product satisfies all three Korselt divisibilities (also verified by the exact normalized equation). The reduced form [r,B,C]=[484,−218,575] and u=(11,−7), w=(17,8), v=(−5,−21) give determinants a,b,−c and the common triangle. The second row (−7,8,−21) yields H=1072=16·67, hence D=67, while W=813 and gcd(H,W)=1. This finite genuine Carmichael example warns against asserting a universal exact small-kernel or shared-W divisibility condition; it does not disprove an asymptotic weighted estimate.
