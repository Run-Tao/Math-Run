# C3-251 — Improved arbitrary-lcm rank-two aggregate via complementary-support matrices

Research proof, 31 December 2026. This strengthens the rank-two part of the unconditional actual m-only lcm deletion in the triple-moment route. It uses the existing removal of equal rational resonance, collinear triples, and pair cancellation. It does not control all higher-lcm triples, nor prove the C3 endpoint. No primality or full \(k\)-integrality is imposed.

## 1. Prior reduction

Use the hypotheses and notation of [C3-248](C3-248-m-only-complete-medium-rank-two-aggregate.md): \(a_i\asymp A\), \(s\asymp B\), \(A\lesssim B\asymp C\), actual \(q=bc\asymp Q=BC\), \(M\ll Q\), \(\Lambda=Q/M\), \(J=A/\Lambda\gtrsim1\). The positive m-only fiber has undergone the previously justified finite list of fiberwise triple removals. In particular the remaining triples have distinct rational resonance classes, noncollinear reciprocal points, and do not satisfy any pair-cancellation identity (8) in that note.

For fixed ordered denominator labels \((a_1,a_2,a_3,s)\), assume occupied rank two (the span of the primitive \(c\) direction and all occupied \(z\)-vectors has dimension exactly two). Then its primitive normal \(v=(v_1,v_2,v_3)\) is unique up to sign for these fixed labels, and obeys
\[
\sum_{i=1}^3 v_i/a_i+v_0/s=0,\qquad v_0=v_1+v_2+v_3.
\]
All four coefficients are nonzero: a zero \(v_i\) implies equality of two resonance classes, while \(v_0=0\) implies forbidden collinearity. There is no pair cancellation in this reciprocal relation. The prior proof gives the fixed-label codegree
\[
\ll_\varepsilon X^\varepsilon (L+Q)/(\Lambda^2 Y),
\quad L=\operatorname{lcm}(a_1,a_2,a_3,s),\quad Y=\|v\|_\infty\ge1,
\tag{1}
\]
for all such rank-two labels, without an additional upper bound on \(L\). It is crucial that the normal depends only on the whole set of occupied vectors for those labels, not an independently chosen direction for each candidate. We improve their number for a fixed normal.

## 2. Support factors and a primitive four-coefficient equation

For this section define \(x_i=a_i\) for \(i=1,2,3\), \(x_4=s\), \(v_i^*=v_i\) for \(i\le3\), \(v_4^*=v_0\). Use the prime-level supports \(d_S\), as in the prior proof. Thus \(x_i=\prod_{S\ni i}d_S\), \(L=\prod_S d_S\), and factors corresponding to incomparable supports are coprime, because prime support sets are nested chains.

Denote the singleton factors by \(d_i=d_{\{i\}}\), the size-three factors omitting \(i\) by \(f_i=d_{\{1,2,3,4\}\setminus\{i\}}\), the six size-two factors by \(e_{ij}\), and the size-four factor by \(F_4\). Put
\[
P=\prod_i d_i,\quad F_2=\prod_{i<j} e_{ij},\quad F_3=\prod_i f_i,\quad
W=\prod_i x_i\asymp A^3B.
\]
The identities are \(L=P F_2F_3F_4\) and \(W/L=F_2F_3^2F_4^3\). Each \(d_i\mid v_i^*\) by the private-prime valuation argument from the prior note. Hence for fixed normal the singleton factors have only divisor-many choices.

Fix these singleton factors and all size-three and size-four factors. After multiplying the reciprocal relation by \(L\) and canceling the common factor \(P\), the four terms become
\[
T_i=A_i\prod_{\substack{j<k\\j,k\ne i}}e_{jk},\qquad
A_i=(v_i^*/d_i) f_i\in\mathbf Z\setminus\{0\},\quad \sum_i T_i=0.
\tag{2}
\]
All their heights are polynomial in \(X\). The coefficients \(A_i\) have gcd one. Indeed a prime divides at most one of the four incomparable \(f_i\)'s. If it divides all \(A_i\), it divides \(v_j^*\) for at least three indices, and then the signed sum relation \(v_4^*=v_1+v_2+v_3\) forces the fourth too. This contradicts primitivity of \(v\). The argument also covers a prime dividing none of the \(f_i\)'s.

The absence of pair cancellation means every pair sum \(T_i+T_j\) is nonzero. Among the three independent pair sums \(T_1+T_2,T_1+T_3,T_1+T_4\), at least one has magnitude \(\gg\max_i|T_i|\): twice any \(T_i\) is a signed combination of these three sums. Since some \(v_i\), \(i\le3\), has magnitude \(Y\) and \(a_i\asymp A\), (2) has \(\max_i|T_i|\gg Y L/(A P)\).

## 3. A primitive lattice bound for two complementary pairs

Dyadically bin every support factor, including the three products of complementary size-two factors. Bin constants and choices incur \(X^\varepsilon\) or fixed factors. At an occupied label select a pair sum of magnitude \(\gg Y L/(A P)\), and regard the corresponding complementary matching as one of two variable matchings. Of the other two matchings, fix the one with smaller product (up to the dyadic comparison constants), leaving the third matching also variable. There are only finitely many such choices, which can be counted by a union.

Relabel the four term indices for a chosen split so that the variable complementary pairs are \((x,y)=(e_{12},e_{34})\) and \((u,w)=(e_{13},e_{24})\), while the fixed pair is \((r,s')=(e_{14},e_{23})\). Here \(s'\) is only a support-factor variable, not the denominator \(s=b+c\). All six factors are pairwise coprime. The relabeling preserves (2), the gcd-one assertion and the nonzero pair sums. Write the three pair products as \(P_1=xy\), \(P_2=uw\), \(P_3=rs'\), with \(P_1P_2P_3=F_2\). Our split ensures \(P_3\ll\sqrt{F_2}\) and
\[
\max(|T_1+T_2|,|T_1+T_3|)\gg Y L/(A P).
\tag{3}
\]

For fixed \(r,s'\), equation (2) is
\[
y(A_1 s' w+A_2 r u)+x(A_3 r w+A_4 s' u)=0.
\]
Define the integer matrix
\[
\mathcal M=\begin{pmatrix}A_2r&A_1s'\\ A_4s'&A_3r\end{pmatrix}.
\]
As \((x,y)=1\), the displayed relation gives
\[
\mathcal M\binom{u}{w}=g_1\binom{x}{-y},\qquad T_1+T_2= P_1 g_1,
\]
with a nonzero integer \(g_1\). Transposing the grouping and using \((u,w)=1\) gives exactly
\[
\operatorname{adj}(\mathcal M)\binom{x}{-y}=g_2\binom{u}{w},\qquad T_1+T_3=P_2 g_2,
\]
where \(g_2\ne0\) is an integer. (The first adjugate component is \(A_3rx+A_1s'y\), and the second is \(-A_4s'x-A_2ry\).) Consequently \(\det\mathcal M=g_1g_2\ne0\); degeneracy of this matrix would itself imply a forbidden zero pair sum.

Let \(g_0\) be the positive gcd of the four matrix entries. It divides \(rs'\), and its part supported on \(r\) divides \(\gcd(A_1,A_4)\), its part supported on \(s'\) divides \(\gcd(A_2,A_3)\). To see this primewise: if \(p\nmid rs'\), a common prime of the entries would divide every \(A_i\); if \(p\mid r\), then \(s'\) is a unit and a positive valuation of \(g_0\) forces \(p\mid A_1,A_4\). Thus at least one of \(A_2,A_3\) is a unit, by gcd-one, and \(v_p(g_0)\le v_p(r)\). The claim is symmetric for \(p\mid s'\). Hence for the fixed coefficients there are divisor-many possible \(g_0\)'s and splits \(g_0=g_{0,r}g_{0,s'}\) into these coprime parts. The number of dyadically bounded \(r,s'\) for any prescribed split is \(O(P_3/g_0)\), since \(g_{0,r}\mid r\), \(g_{0,s'}\mid s'\), including small factor sizes.

Both \(g_1\) and \(g_2\) are divisible by \(g_0\): use the two displayed matrix identities and primitivity of their output vectors. Put \(\mathcal M'=\mathcal M/g_0\), \(g_1'=g_1/g_0\), \(g_2'=g_2/g_0\). The matrix is primitive, its determinant is \(g_1'g_2'\ne0\), and for fixed \(r,s',g_0\) the signed choices \((g_1',g_2')\) are divisor-many.

The integer lattice of \((u,w)\) satisfying \(\mathcal M'(u,w)^T=0\bmod |g_1'|\) has index \(|g_1'|\) in \(\mathbf Z^2\). Indeed the Smith invariant factors of the primitive two-by-two matrix are \(1,\det\mathcal M'\) up to sign, and \(g_1'\mid\det\mathcal M'\). Similarly the primitive adjugate lattice for \((x,-y)\) has index \(|g_2'|\). The number of primitive integer vectors in a centered rectangular box of side scales \(H_1,H_2\) in an index-\(I\) lattice is \(O(1+H_1H_2/I)\): if no two such vectors are independent, there are at most two primitive vectors on the line through the origin; otherwise choose two independent box vectors, tile with their parallelogram in the generated sublattice, and sum cosets in the parent lattice. The parallelogram is contained in twice the centered rectangle, so this packing bounds the count by a fixed multiple of the area divided by the parent lattice index. This is the same coset-volume argument as in the prior rank-three count, in dimension two.

For fixed \(r,s',g_0,g_1',g_2'\), the maps between the two variable pairs are injective (nonzero determinant and nonzero multipliers). Both pairs are primitive, so their number is at most
\[
O\left(1+\min(P_2/|g_1'|,P_1/|g_2'|)\right)
=O\left(1+\frac{g_0 P_1P_2}{\max(|T_1+T_2|,|T_1+T_3|)}\right).
\]
On the selected dyadic bin, (3) bounds this by \(O(1+g_0 P_1P_2 A P/(Y L))\), using only a fixed enlargement for the dyadic widths. After summing divisor-many multiplier choices and the \(O(P_3/g_0)\) choices of fixed pair, the total for fixed singleton/triple/quadruple labels is
\[
\ll_\varepsilon X^\varepsilon\left(P_3+\frac{F_2 A P}{Y L}\right).
\tag{4}
\]
In particular gcd content in the complementary matrix does not create an unaccounted multiplicative loss: it is saved in the count of fixed pair factors.

## 4. Fixed normal and weighted aggregate

Fix \(L\asymp U\) and norm \(Y\asymp\|v\|_\infty\). Sum (4) over the size-three and size-four factors, whose number per dyadic bin is \(O(F_3F_4)\), and over the divisor-many singleton possibilities. Since \(P_3\ll\sqrt{F_2}\) and \(L=P F_2F_3F_4\), the fixed-normal label count is at most
\[
\ll_\varepsilon X^\varepsilon\left(F_3F_4\sqrt{F_2}+\frac{A}{Y}\right)
\ll_\varepsilon X^\varepsilon\left((W/U)^{1/2}+\frac{A}{Y}\right).
\tag{5}
\]
Here \(F_3F_4\sqrt{F_2}=(W/L)^{1/2}F_4^{-1/2}\), using the exact support identity, and the finitely many dyadic bins at each of the 15 fixed supports contribute only \(X^\varepsilon\). All divisor estimates are for polynomial-height nonzero integers. Note that the small pair residuals have been allowed throughout; no assumption of generic non-cancellation magnitude beyond (3) was needed.

There are \(O(Y^3)\) normal candidates. Also there are only \(O_\varepsilon(X^\varepsilon U)\) possible denominator quadruples in the dyadic lcm range, by choosing divisors of \(L\), and an occupied rank-two label has its unique normal. Multiplying (1) by the minimum of these label bounds gives, within each norm dyad,
\[
\ll_\varepsilon \frac{X^\varepsilon (U+Q)}{\Lambda^2}
\min\left(U/Y,\ (W/U)^{1/2}Y^2+A Y\right).
\]
Use \(\min(a,b+c)\le\min(a,b)+\min(a,c)\), and optimize the elementary min functions in positive \(Y\). The first term is at most \(U^{2/3}(W/U)^{1/6}=U^{1/2}W^{1/6}\), the second at most \(\sqrt{AU}\). Since \(W\asymp A^3B\) and \(B\) grows, the first dominates. Summing the logarithmically many norm dyads proves
\[
\boxed{T_{\rm rank\,2}(L\asymp U)\ll_\varepsilon
X^\varepsilon\frac{(U+Q)\,U^{1/2}(A^3B)^{1/6}}{\Lambda^2}.}
\tag{6}
\]
This is an unconditional aggregate over actual retained m-only triples of occupied rank two, for arbitrary lcm \(U\), not a uniform fixed-triple codegree.

Together with the independently reviewed rank-three bound \(T_{\rm rank\,3}(U)\ll_\varepsilon X^\varepsilon U(U+Q)/\Lambda^3\), the two monotone bounds may be summed over all lcm dyads up to the enlarged common cutoff. No distributional assumption is used.

## 5. Scale transfer and limits

At balance \(A\asymp B\), \(Q\asymp B^2\), \(M\asymp B^{4/3}\), for \(U=B^\ell\ge Q\), (6) has exponent \(3\ell/2-2/3\). Thus it covers \(\ell\le22/9\), while rank three covers \(\ell\le5/2\). The common endpoint-compatible cutoff improves from \(31/13\) to \(22/9\). Smaller dyads are controlled by the monotone forms including \(U+Q\).

On the adjacent T21 ray with \(A=T^{3-\delta}\), \(B=T^3\), \(Q=T^6\), \(M=T^{4+\delta/3}\), (6) at \(U=T^\ell\ge Q\) has exponent \(3\ell/2-2+\delta/6\). Rank three has exponent \(2\ell-6+\delta\). The common cutoff for triple mass at most \(T^9\) is therefore
\[
\ell\le\min(22/3-\delta/9,\ 15/2-\delta/2)
\]
(the first governs for \(0\le\delta\le3/7\)). At historical T35 the exponent of (6) is \(3\ell/2-19/6\) for \(U\ge Q\); it covers \(\ell\le109/9\), while rank three permits \(\ell\le12\). Thus the common historical cutoff is \(L\ll T^{12}\). All claims concern separately controlled contributions to the positive triple sum, via the prior Hölder transfer, not the stronger all-sector \(A^3\) target.

The high-lcm labels beyond these cutoffs remain open. In particular no determinant argument here controls arbitrary higher rank or removes the need for a generic actual-sampled counting theorem.

**Internal review:** all sections passed independent geometry audit and coordinating mathematical review. No external human peer review. The matrix theorem concerns occupied rank-two m-only labels and is not a global endpoint proof.
