# C3-65 — Quantitative neighborhood margins for the restricted sectors

**Status:** unconditional extensions of the C3-58/60/61 local estimates, independently reconstructed and reviewed by AI mathematical reviewers. The finite exponent inequalities are separately certified with Lean 4.19. No new global exponent or bound for the unpruned sectors is asserted.

Use \(X=T^{35}\) and \((A,B,C,M)=(T^\alpha,T^\beta,T^\gamma,T^\mu)\), with \((\alpha,\beta,\gamma,\mu)\) within \(\rho\) of \((4,5,5,7)\) coordinatewise, and \(A\le B\le C\). As before \(K\asymp M/A,\ H\asymp AM/B\). For sufficiently small fixed \(\rho\), the middle-variable lengths are \(R\asymp C/A,\ V\asymp H/A\), \(V\ge R\), and \(RV\ll a\) for \(a\asymp A\). Use fixed absolute enlargements of \(R,V\) to include all differences. Put \(P=R^2V\).

## 1. Cubic tail away from exact constant volume

The homogeneous lattice in the normalized C3-58 cell is
\[
\Lambda=\{(I,J,N)\in\mathbb Z^3:x^2I+y^2J+N\equiv0\bmod a\}
\]
and has determinant \(a\). After scaling by \(\operatorname{diag}(R^{-1},R^{-1},V^{-1})\), its determinant is \(a/P\). Subtract an occupied anchor in every nonempty affine cell. The occupancy \(n\) is bounded by the number of homogeneous lattice points in a fixed-size cube (use the chosen enlargements so the cube has side lengths 2). With the successive minima \(\lambda_i\) for the cube this count is \(O(\prod_i(1+\lambda_i^{-1}))\), and Minkowski's second theorem gives \(\lambda_1\lambda_2\lambda_3\asymp a/P\). If \(\lambda_3\le1\), the occupancy is \(O(P/a)\); thus \(n\ge L\) for \(L>C_0\max(1,P/a)\) forces \(\lambda_3>1\). If \(\lambda_2>1\), it forces \(\lambda_1\ll1/L\); otherwise \(\lambda_1\lambda_2\ll1/L\).

The C3-58 all-composite direction estimates, with the volume factor left explicit, are
\[
\#\{\text{cells with one nonzero vector of scale }\le u\}
 \ll_\varepsilon X^\varepsilon a P u^3
\]
and
\[
\#\{\text{cells with two independent vectors of scales }\le u,\le v\}
 \ll_\varepsilon X^\varepsilon P^2(uv)^3,\quad u\le v\le O(1).
\]
For completeness, a direction \(g\mathbf d\) with primitive \(\mathbf d\) and nonzero horizontal projection has \(g\ll uR\); compatibility gives at most \(a(g,a)\) solutions in \(x^2,y^2\bmod a\), with \(X^\varepsilon\) unit-root lifts. Counting primitive vectors by \(O(u^3P/g^3)\) and summing \(g\) proves the first bound. For an independent pair, the horizontal determinant is nonzero: otherwise the other minors vanish modulo \(a\), and their absolute values are \(<a\) by the small-minor hypothesis. With horizontal bounds \(R_1=uR,R_2=vR\) and fixed nonzero determinant \(D\), the count of horizontal matrices is \(O(R_1R_2\tau(|D|))\) by counting primitive first-row directions and the second row in an arithmetic line. Smith normal form bounds the compatible residue pairs by \((a^2,D)\), up to the unit-square lift factor. The sum of these gcds over nonzero \(D\) is \(O_\varepsilon(X^\varepsilon R_1R_2)\) by divisor expansion. The vertical entries contribute \(O(uv V^2)\). This gives the second estimate.

Dyadic summation of minima (only polynomially sized nonzero vectors are involved) now yields
\[
\#\{(x,y):n(x,y)\ge L\}\ll_\varepsilon
 X^\varepsilon(aP+P^2)L^{-3},\qquad
\sum_{n(x,y)\ge L}n(x,y)\ll_\varepsilon
 X^\varepsilon(aP+P^2)L^{-2}.
\]
The latter follows by summing \(2^jL\) times the corresponding tail bound.

Since \(\log_T(P/a)=2\gamma-3\alpha+\mu-\beta\le7\rho\), the choice \(L=T^\ell\) with \(\ell>7\rho\) is valid. Summing over \(a\asymp A\), the exponent of \(A(aP+P^2)\) is bounded by
\[
\max(2\gamma+\mu-\beta,-3\alpha+4\gamma+2\mu-2\beta)\le12+11\rho.
\]
Thus the total occupancy above this threshold is \(O_\varepsilon(T^{12+11\rho-2\ell+\varepsilon})\), strictly below \(T^{12}\) when \(\ell>7\rho\). This is a deletion of crowded actual cells, not a cross-cell energy estimate.

## 2. Common-frequency gcd

Keep explicit terms in C3-61: the first moment is \(N_d\ll X^\varepsilon(a^2/d+aP/d+aR)\). Its projection bound is
\[
\mathcal P_l\ll_\varepsilon X^\varepsilon\left(\frac{a(a+P)+aKR}{l}+K(a+P)\right).
\]
Indeed the initial term is \(N_1/l\); the extra weighted term is \(K/a\sum_{d\mid a/l}\varphi(d)N_d\), and \(aR\le aP\). Using Möbius inclusion-exclusion and summing all \(a\asymp A\), all exact common gcd sectors \(g\ge G=T^\delta\) have total absolute contribution
\[
\ll_\varepsilon T^\varepsilon\left(T^{12+4\rho-\delta}+T^{11+7\rho}\right).
\]
The three numerator exponents in the first term are \(3\alpha, 2\gamma+\mu-\beta,\mu+\gamma\); the two in the remainder are \(\alpha+\mu, 2\gamma+2\mu-2\alpha-\beta\). The coordinate bounds give the displayed maxima. A strict margin holds when \(\rho<\min(\delta/4,1/7)\). The small-common-gcd sector remains unknown.

## 3. Reduced Gram form

C3-60 gives \(N_{r\asymp R_0}\ll X^\varepsilon AKR_0\sqrt{CR_0/A}(1+C/\sqrt{AH})\). Write \(R_0=T^\xi\) (this is a reduced-form coefficient cutoff, not the lift length \(R\)). The doubled exponents of the two terms are
\[
2\mu+3\xi+\gamma-\alpha,\quad
\mu+3\xi+3\gamma+\beta-3\alpha.
\]
Both are at most \(15+3\xi+8\rho\). Hence when \(\xi\le3-\delta\), a strict margin below \(T^{12}\) remains if \(8\rho<3\delta\).

These statements quantitatively justify using the three already proved restricted-sector gains in a sufficiently small fixed logarithmic neighborhood. They do not provide a cover of the generic complementary critical boxes. The accompanying Lean certificate formalizes only the finite exponent comparisons.
