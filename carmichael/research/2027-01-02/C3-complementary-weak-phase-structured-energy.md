# Complementary weak phases for the largest-square two-coordinate energy

**Internally cross-checked mathematical research note, 2027-01-02.** Scope: local statements about the sufficient *positive energy* in C3-568. No global Carmichael counting exponent changes here. The square factor denoted by \(p\) is an integer, not necessarily a prime. Constants may depend on the fixed dyadic support and the decay exponent. An \(X^{o(1)}\) factor in the following divisor estimates means \(O_\epsilon(X^\epsilon)\). All scales and numerators have polynomial \(X\)-height.

## 1. One lift, two weak angles

Take \(a\asymp A,b\asymp B,p\asymp C,\ A\le B\le C\), with each single row pairwise coprime. No coprimality is required *between* rows. Put \(S=a+b+p,\ Q=ab+ap+bp\), and choose the integer representative \(r\equiv S/Q\bmod abp^2\); \(Q\) is a unit at every prime dividing \(abp\). In \(\mathbb R/\mathbb Z\), define
\[
 x_b=r/(bp),\qquad x_a=r/(ap),\qquad z=r/p^2 .
\]
Modulo \(bp\), \(Q\equiv a(b+p)\), a unit, so \(r\equiv\bar a+\overline{b+p}\); exchange \(a,b\) for the other weak residue. Expansion of \(S/Q\) modulo \(p^2\) gives \(\bar a+\bar b-p(\bar a^2+\bar b^2+\overline{ab})\) using the appropriate unit lifts. Thus \(x_b,z\) are exactly the original \(\Theta,\Omega\) of C3-568. All three have the **positive** rational numerator \(S/Q\); it is the full-equation variable \(m\) that is associated with a negative sign. Since \(ap+bp+ab=Q\),
\[
 \boxed{x_b+x_a+z=S/(abp^2)\pmod1.}
\]
This identity loses no high digits.

Let \(J=Bp/M,\ N=p/K\) (literal capacitary harmonic lengths in the range of C3-568) and \(K\asymp M/A\). The latter dyadic relation follows in the positive full equation from \(kabc=mQ+S\), with \(abc/Q\asymp A\) for sorted labels; use it only in boxes with those scale relations. Then \(N/J\ll1\) and \(N S/(abp^2)\ll1\). For differences of two rows at a common \(p\), write \(T=J\|\Delta x_b\|,\ U=N\|\Delta z\|,\ V=N\|\Delta x_a\|\). The circle triangle inequality gives \(1+V\ll(1+T)(1+U)\), and similarly with \(U,V\) exchanged. In particular, if \(K_D(T,U)=(1+T)^{-D}(1+U)^{-D}\), then
\[
 K_D(T,U)\ll_D K_{D/2}(T,V),\qquad K_D(T,V)\ll_D K_{D/2}(T,U).
\]
This permits replacing the old two-window test by two weak-window tests when the decay order is selectable. It does not permit multiplying their marginal densities. A single weak window in either coordinate is already enough for the next lemma.

## 2. Diagonal families by a one-line divisor argument

Fix unequal positive integers \(u_1,u_2\asymp U_0\). If \(q=vp\) is a unit modulo \(u_1u_2\) and the centered numerator \(\delta\) of \(\bar u_1-\bar u_2\bmod q\) has \(|\delta|\le H\), then
\[
 q\mid u_1u_2\delta-(u_2-u_1)\ne0 .
\]
Nonvanishing follows from \(0<|u_2-u_1|<u_1u_2\). For each \(\delta\), the integer on the right has only \(X^{o(1)}\) positive divisor factorizations \(q=vp\). Thus there are \(O((1+H)X^\epsilon)\) possibilities per fixed unequal \(u\)-pair, without any lower bound \(q\gg U_0^2\). For a decaying window, sum the hard bounds at widths \(2^jH\) against \(2^{-Dj}\), with \(D>1\). Beyond one period the centered representative suffices.

Let \(E^{=b},E^{=a}\) denote the **original** two-dimensional positive energies, summed over all squared factors \(p\asymp C\), restricted respectively to pairs with the same \(b\) or the same \(a\). For the former, dropping the \(z\)-window leaves the inverse difference for \(u_i=a_i\) modulo \(q=bp\), since the common shift \(\overline{b+p}\) cancels. Its numerator width is \(O(bp/J)=O(M)\). For the latter use \(K_D(T,U)\ll_D(1+V)^{-D}\); now \(u_i=b_i,\ q=ap\), width \(O(ap/N)=O(AK)\). Identical complete rows cost \(O(ABC)\). Thus, for \(M,AK\gg1\),
\[
 E^{=b}\ll_\epsilon X^\epsilon(ABC+A^2M),\qquad
 E^{=a}\ll_\epsilon X^\epsilon(ABC+B^2AK).
 \tag{1}
\]
These estimates are averaged over \(p\); they are not asserted separately at every \(p\).

## 3. Label-graph version

The circle kernel \(f_L(t)=(1+L\|t\|)^{-D}\) is positive definite. On \(0\le t\le1/2\), its negative derivative is nonnegative decreasing. By parts, \(\widehat f_L(n)=(\pi n)^{-1}\int_0^{1/2}[-f'_L(t)]\sin(2\pi nt)\,dt\ge0\) for \(n\ge1\): pair successive half-waves, leaving a nonnegative unmatched last term when needed. The zeroth coefficient is positive and coefficients are absolutely summable (piecewise smooth with derivative of bounded variation). Hence the product kernel in the two original coordinates is positive definite as well.

At fixed \(p\), form feature vectors for each row and add the vectors for rows in a common \(b\)-class. The inner product of two class sums is the cross-class energy. If the prospective subset is contained in the \(b\)-pairs dominated by a nonnegative matrix \(W_p\) (unit weights allowed), its energy is at most \(\sum_{bb'}W_{p,bb'}\langle v_b,v_{b'}\rangle\). This is at most \(\|W_p\|_{2\to2}\sum_b\|v_b\|^2\), also for nonsymmetric matrices, by Cauchy-Schwarz on the vector of component norms. Therefore the sum over \(p\) is bounded by \(\sup_p\|W_p\|_{2\to2}\,E^{=b}\); the same holds for \(a\). A graph may depend on \(p\). Degree at most \(\Delta\) suffices for symmetric adjacency; the directed bound is \(\sqrt{\Delta_{\rm out}\Delta_{\rm in}}\). No degree reduction is available for a general dense graph.

At the cap \(X=Z^{99},\ (A,B,C,M,K)\asymp(Z^{13},Z^{15},Z^{17},Z^{18},Z^5)\) the required aggregate target is \(Z^{49+o(1)}\). The two bounds (1) are \(Z^{45+o(1)},Z^{48+o(1)}\). Thus \(b\)-graphs of norm \(\le Z^4\) and \(a\)-graphs of norm \(\le Z\) are controlled. Examples for \(b\): \(|b-b'|\ll Z^4\), or \(\gcd(b,b')\gg B/Z^4\) (sum over large divisors of each \(b\)). Equal-degree correlation cannot in general be discarded from the Hilbert-space bound: identical abstract point clouds on a regular graph saturate its degree factor. This is not an example of true physical rows.

## 4. Uniform bounds on the endpoint's legal domain

For this paragraph lower-case \(a,b,c,m\) denote exponents of \(A,B,C,M\) to base \(X\), not individual row coordinates. Use the four-region domain \(\mathcal P(1/3)\) of the inherited ledger, intersected with the C3-568 scale domain. In particular, \(a\le b\), \(V_0=a+b+c+3m\le1\), \(B_1=b+m\ge1/3\), \(B_2=a-b+2m\ge1/3\). With \(F=c+m,\ E=a/2-3b/2+5m/2,\ R=(E+2F)/3\), one has \(R\ge1/3\) on both types of subdomain: the \(F\)-type has \(E\ge F\ge1/3\) and the \(R\)-type imposes it. Direct identities give
\[
\begin{aligned}
13(a+b+2c)&=34V_0-46B_1-19B_2-12R\le25/3,\\
7(2a+c+m)&=a-b+15V_0-20B_1-12R\le13/3,\\
2b+c+m&=V_0-B_2\le2/3 .
\end{aligned}
\]
Thus against the energy goal \(X^{2/3+\epsilon}/C\), all same-\(a\) pairs are within budget, and any \(b\)-relation matrix of operator norm \(\le X^{1/39}\) is within budget throughout this legal domain. The relaxed \(Z^4,Z\) operator norms in §3 are specific to the benchmark. These are estimates for structured subsets, not statements for the complementary complete graph.

## 5. Actual high joint-divisor sectors

Use the original (not minimally reduced) exact common-denominator residues
\[
 t\equiv pbb'(x_b-x'_b)\pmod{pbb'},\quad d\equiv p^2(z-z')\pmod{p^2}.
\]
Here \(x_b,x'_b\) are the first weak angles in their own row. Set \(R_1=\bar a+\bar b\bmod p,\ R_2=\bar a'+\bar b'\bmod p\); then \(t\equiv b'R_1-bR_2,\ d\equiv R_1-R_2\bmod p\). These formulas require no cross-row unit assumption.

For \(u,v\mid p,\ g=(u,v),\ L=[u,v]\), prescribe \(t\equiv t_0\bmod u,\ d\equiv d_0\bmod v\), possibly depending on the anchor row. The two candidate values for \(R_2\) modulo \(v,u\), namely \(R_1-d_0,\ \bar b(b'R_1-t_0)\), must coincide modulo \(g\). This fixes \(b'\) to at most one class modulo \(g/(g,R_1)\), hence \(O(1+B(g,R_1)/g)\) choices. Each compatible \(b'\) determines \(R_2\bmod L\); then \(1/a'\equiv R_2-1/b'\bmod L\) gives at most one class for \(a'\bmod L\), possibly none, including composite \(L\). Now \((g,R_1)=(g,a+b)\), and \(\sum_{a,b}(g,a+b)\ll AB\,\tau(g)\): dominate by \(A\sum_{n\le O(B)}(g,n)\) and expand by divisors. The number of pairs at this fixed \(p,u,v\), hence also their energy, is at most
\[
 X^\epsilon AB(1+B/g)(1+A/L).
\]
There are only \(X^{o(1)}\) choices of \(u,v\) per \(p\). At the cap, all pairs with some \(u\mid(p,t),v\mid(p,d)\) satisfying \((1+B/g)(1+A/L)\ll Z^4\) fit the target. Examples include \(g=L\ge Z^{12}\), or \(g\ge Z^{11},L\ge Z^{13}\). This is not a claim that generic offsets obey these divisibilities.

Scale check: for zero residues the two class labels are \(R_1/b\bmod u,\ R_1\bmod v\). Hence the number of congruence-compatible pairs before imposing real windows is at least \((\#\mathrm{rows})^2/(uv)\) by Cauchy. For \(u=v=h\le A,B\) the rough counting bound is on the right scale; this lower bound does **not** apply to the weighted near-energy.

## 6. Two small high-digit offsets: reduction, not bound

Fix the first row with weak representatives \(x,y\in[0,1)\), and retain second-row pairwise coprimality. Take \(0\le R_2<p\) as above. Write the second weak angles exactly as \((R_2+p k_b)/(p b')\), \((R_2+p k_a)/(p a')\) modulo one. Here \(k_b\bmod b'\), \(k_a\bmod a'\) are characterized by
\[
 a'[pR_2+p^2k_b-1]\equiv p\pmod{b'},\qquad
 b'[pR_2+p^2k_a-1]\equiv p\pmod{a'},\qquad
 R_2 a'b'\equiv a'+b'\pmod p .
\]
Indeed these are the \(b',a',p\) components of the two weak inverses, multiplied only by units. In a joint rectangle \(\|\Delta x_b\|\le h_b/J,\ \|\Delta x_a\|\le h_a/N\), choose representatives
\[
 k_b=\lfloor b'x\rfloor+s_b,\quad k_a=\lfloor a'y\rfloor+s_a,\quad
 |s_b|\ll 1+h_bB/J,\quad |s_a|\ll1+h_a A/N .
\]
The *exact* reverse test is
\[
 |R_2/p+s_b-\{b'x\}|\le h_b b'/J,\quad
 |R_2/p+s_a-\{a'y\}|\le h_a a'/N.
\]
Thus endpoint wrap is harmless. At the cap \(B/J=A/N\asymp Z\), so the central enlarged rectangle uses \(O(Z^2)\) integer offset pairs per anchor. The central occupied-row target averaged over anchors \(p,a,b\) and these offsets is \(Z^{2+o(1)}\) per offset: anchor mass \(O(Z^{45})\), offsets \(O(Z^2)\), budget \(Z^{49}\). This is **sufficient**, not necessary. To make the statement fully sufficient for the decaying kernel one must bound enlargements too: for example if the total for all offsets at rectangle factors \(h_b,h_a\ge1\) is \(\ll X^\epsilon Z^{49}(h_bh_a)^k\) for fixed \(k\), dyadic summation works with sufficiently large selectable decay order. No bound of this kind for generic offsets is proved here. Outside the cap retain both exact reverse inequalities when numerator widths can be below one.

## Audit and limits

The supplementary review agent independently checked the complement identity/sign; same-label divisor counts including \(\delta=0\); graph positivity and norm bound; all three legal-domain dual identities; and §5's combined-gcd/CRT proof. This is internal AI cross-checking, not external peer review. The same reviewer independently checked the floor-offset CRT equivalence, the need for exact reverse windows in narrow boxes, and the dyadic-tail qualification; the generic occupancy assertion is open regardless of audit. Exact finite tests and simple polynomial identities are provided separately; they do not certify the analytic asymptotic or a global \(1/3\) claim. No Lean certificate is claimed.
