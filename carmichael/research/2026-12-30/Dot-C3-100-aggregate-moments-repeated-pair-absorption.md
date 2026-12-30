# C3-100 — Aggregate pair moment and absorption of repeated low classes

**Status.** Independently reconstructed and cross-audited by AI reviewers. This strengthens the restricted fourth-moment analysis in C3-94 and C3-97: genuinely distinct low classes, even after allowing large divisor congruences, are the remaining problem. It does not prove the full fourth moment or a new global exponent.

Use the prime-to-\(a\) CRT chart of [C3-97](Dot-C3-97-composite-CRT-low-class-moments.md). Thus \(a\asymp A\), \(b,c,s=b+c\asymp C=A^{5/4}\), \((a,bc)=1,(b,c)=1\), \(Q=b(s-b)+as\), and \(t_s\) is the maximal divisor of \(s\) coprime to \(a\). Let
\[
h_{t_s}(b)=[-a\bar b^2]_{t_s},\quad
f(s,b)=[(s+a)\bar Q]_{a^2},\quad
z_s(b)=(f(s,b)-h_{t_s}(b))\bar t_s\bmod a^2
\]
with the convention \(h_1=0\), canonical residues throughout. Denote by \(r_s(z)\) the full multiplicity of \(z_s(b)=z\) in the physical \(b\)-box and by \(E_j=\sum_{s,z}r_s(z)^j\) its moments, at fixed \(a\). These are moments of the relaxed CRT map, not a new assertion that every such \(b\) is actual. At most one actual \(h\) and then \(k\) can occur per \((s,b)\).

## 1. Aggregate second moment

Let \(\mathcal R(a)=a/\operatorname{rad}(a)\), and write \(L=C/a\asymp A^{1/4}\).
We prove
\[
\boxed{E_2\ll_\varepsilon X^\varepsilon a^3\mathcal R(a).}
\tag{1}
\]
In particular when \(a=p\) is prime, \(E_2\ll p^3\).

For same-\(z\) points \(b,b'\), write \(s=s_0+a t\), \(b=b_0+a i\), \(b'=b_0'+a i'\). Write \(h_{t_s}(b')-h_{t_s}(b)=e_0+a e_1\), using the centered residue \(e_0\) of \(f(s_0,b_0')-f(s_0,b_0)\bmod a\).
All four high integers \(t,i,i',e_1\) lie in intervals of length \(O(L)\), since \(0\le h_{t_s}<t_s\le s\). The root denominators are units for the admissible low residues. Reducing \(f\) modulo \(a\) gives \(f_0=1/b+1/(s-b)\), with derivatives
\[
A(s,b)=-b^{-2}+(s-b)^{-2},\qquad S(s,b)=-(s-b)^{-2}.
\]
The exact Taylor expansion modulo \(a^2\) and equality of the two \(z\)'s give an affine congruence modulo \(a\)
\[
e_1\equiv A(s_0,b_0')i'-A(s_0,b_0)i+
 [S(s_0,b_0')-S(s_0,b_0)]t+C(s_0,b_0,b_0').
\]
The offset is fixed by the three canonical low residues; no equidistribution is assumed. Actual pairs inject into the high quadruples satisfying this congruence.

For each low triple with at least one high solution, choose one base solution. Subtract it from the others. A nonzero difference vector \(d=(d_i,d_i',d_t,d_e)\) has height \(O(L)\) and satisfies
\[
-\frac{d_i'}{b'^2}+\frac{d_i'-d_t}{(s-b')^2}
+\frac{d_i}{b^2}+\frac{-d_i+d_t}{(s-b)^2}-d_e=0\pmod a .
\tag{2}
\]
Here \(s,b,b'\) in (2) denote the low residues. Put \(g_*=(a,d_i,d_i',d_t,d_e)\), \(m=a/g_*\), divide the coefficient vector by \(g_*\), and count solutions modulo \(m\) first. At each prime \(\ell\mid m\) this vector is not identically zero. On a slice \(s\ne0\bmod\ell\) the two poles in \(b'\) are distinct; if one of \(d_i',d_t\) is nonzero, clearing denominators gives a nonconstant rational equation of bounded degree in \(b'\), with \(O(1)\) roots per fixed \(s,b\). If both vanish, the same argument in \(b\) applies unless \(d_i=0\), in which case \(d_e\ne0\) and there are no solutions. The slice \(s=0\) contributes at most \(\ell^2\) triples. The prime 2 is harmless by the trivial constant-size count. Thus there are \(O(\ell^2)\) admissible triples modulo each prime, even when \(s\) is nonunit. Trivial prime-power lifts and CRT give \(O_\varepsilon(X^\varepsilon m^2\mathcal R(m))\) residues modulo \(m\); lifting to \(a\) multiplies by at most \(g_*^3\). This is \(O_\varepsilon(X^\varepsilon a^2 g_*\mathcal R(a))\) triples.

For given \(g_*\mid a\), the nonzero differences divisible by \(g_*\) number \(O((L/g_*)^4)\), as \(g_*\ll L\). Adding one base solution for each low triple gives
\[
E_2\ll_\varepsilon X^\varepsilon\left(a^3+
 a^2\mathcal R(a)L^4\sum_{g_*\mid a}g_*^{-3}\right)
 \ll_\varepsilon X^\varepsilon a^3\mathcal R(a).
\]

## 2. Repeated-pair absorption at a large divisor

We first recall two elementary sparsity deletions on actual tuples, and then use relaxed moments only for the retained \(a,s\).
Delete \(a\) whose squarepart root \(d=\prod_{\ell}\ell^{\lfloor v_\ell(a)/2\rfloor}\) is at least \(A^\eta\); they cost \(O_\varepsilon(X^\varepsilon A^{1-\eta}KC)\), a strict saving, by counting multiples of \(d^2\) and then fixing \(a,k,s,h\mid(1+a^2k)s+a\). Thus \(\mathcal R(a)\le A^{2\eta}\).
Also delete actual \(s\) with \((a,s)>A^\gamma\) for a fixed \(\gamma>0\). For each \(a\), the number of such sums is \(O_\varepsilon(X^\varepsilon C/A^\gamma)\) by counting multiples of divisors of \(a\) larger than this threshold. The same fixed-\(a,k,s\) divisor count gives strict actual saving.
In what follows moments are computed for the retained \(a\), with \((a,s)\le G_*=A^\gamma\); inclusion of spurious CRT candidates remains harmless.

Let \(r\mid a\), \(L_r=C/r\), and \(V=1+L_r^2/r\).
For fixed \(s,z,b_0\bmod r\), all high bivariate coordinates \((b,h_{t_s})\) of the candidates, relative to an anchor and divided by \(r\), lie in a coset of
\[
\Lambda_{s,b_0,r}=\{(d,e):e\equiv A_s(b_0)d\bmod r\}
\]
of determinant \(r\), in a box of side \(O(L_r)\). Unlike the collinearity argument in C3-97, we need not assume \(L_r^2=o(r)\).
Choose a shortest vector in sup norm of length \(\lambda\ll\sqrt r\). For large \(r\) its first coordinate cannot be zero, since the least such nonzero vector has length \(r\).
Write it as \(g(d_*,e_*)\) with primitive \((d_*,e_*)\). Minimality forces \(g\mid r\): if \(g_1=(g,r)<g\), then \(g_1(d_*,e_*)\) is a smaller nonzero lattice vector. Thus \(\lambda=g D\), \(D=\max(|d_*|,|e_*|)\), and \(d_*\) is a unit modulo \(r/g\).
The root argument of C3-97 gives, for fixed direction and \(g\),
\[
\# b_0\ll_\varepsilon X^\varepsilon g\mathcal R(r)(r,s).
\]
The ordinary two-dimensional lattice count gives at most \(O(V+L_r/\lambda)\) points in each high coset, by the successive minima or by counting parallel rows with spacing comparable to \(r/\lambda\).

Write \(n_{s,z,b_0}\) for the same-class multiplicity. Define \(R_s^{(r)}(z)=\sum_{b_0} n_{s,z,b_0}(n_{s,z,b_0}-1)\), the number of ordered distinct pairs in the same class modulo \(r\).
If \(\lambda\ge L_r/V\), then \(n=O(V)\), so its contribution to \(R_s^{(r)}\) is \(O(Vn)\). For the shorter-vector cells put
\[
D_s(z)=\sum_{\lambda<L_r/V}(L_r/\lambda)n_{s,z,b_0}.
\]
Thus \(R_s^{(r)}(z)\ll V r_s(z)+D_s(z)\).
In the short case \(n\ll L_r/\lambda\). For fixed \(s,b_0\), \(\sum_z n\ll L_r\) because each \(b\) has one \(z\). Count dyadic primitive directions of height \(D\) in \(O(D^2)\) ways and sum \(g\mid r\) with \(gD\ll L_r/V\). The preceding root bound gives respectively
\[
\sum_z D_s(z)\ll_\varepsilon X^\varepsilon
    \mathcal R(r)(r,s)L_r^3/V,\qquad
\max_z D_s(z)\ll_\varepsilon X^\varepsilon
    \mathcal R(r)(r,s)L_r^2.
\]
Indeed the first sum per direction and class is \(O(L_r^2/(gD))\); after multiplication by the low-class count and by \(O(D^2)\), sum the dyadic \(D\)'s up to \(L_r/(gV)\). The second sum uses \(O(L_r^2/(gD)^2)\) per class. Divisor and dyadic sums cost \(X^\varepsilon\). Hence, using \(\sum_{s\asymp C}(r,s)^2\le G_*\sum_s(r,s)\ll_\varepsilon X^\varepsilon G_*C\),
\[
\sum_{s,z} D_s(z)^2\ll_\varepsilon
 X^\varepsilon C G_*\mathcal R(r)^2 L_r^5/V.
\tag{3}
\]

## 3. Absorption in the fourth moment

Ordered quadruples with a repeated actual \(b\) contribute at most \(6\sum_{s,z}r_s(z)^3\), by selecting positions of a repetition. Quadruples containing a distinct pair in the same class modulo \(r\) contribute at most \(6\sum_{s,z}R_s^{(r)}(z)r_s(z)^2\). Cauchy–Schwarz gives respectively the bounds \(6\sqrt{E_2 E_4}\) and
\[
O\!\left(V\sqrt{E_2 E_4}+\sqrt{\big(\sum_{s,z}D_s(z)^2\big)E_4}\right).
\]
The same reasoning covers a mirror pair \(b_i+b_j\equiv s\bmod r\), because the exchange \(b\mapsto s-b\) preserves \(z_s,h_{t_s}\). Use a symmetrically enlarged box of fixed comparable size; exact repeated or mirror points are covered by the \(O(r_s(z)^3)\) count. The distinct-pair count after reflection injects into the same-class count.

For \(r=A^\beta\) with \(\beta\ge3/4+\xi\), \(\xi>0\), choose \(\eta,\gamma>0\) sufficiently small. When \(\beta\le5/6\), \(V\asymp A^{5/2-3\beta}\). From (1),(3) the two squared-error exponents are at most \(8-6\beta+2\eta\) and \(5-2\beta+4\eta+\gamma\). Both are strictly below \(7/2\) when \(2\eta<6\xi\), \(4\eta+\gamma<2\xi\). For \(\beta\ge5/6\), \(V\asymp1\); the bounds have exponents at most \(3+2\eta\), \(10/3+4\eta+\gamma\), strictly below \(7/2\) if parameters are chosen sufficiently small (also require \(4\eta+\gamma<1/6\)).
Sum over the divisor-many \(r\mid a\) in these ranges. Cauchy's inequality with a small constant, absorbing the terms proportional to \(\sqrt{E_4}\), proves
\[
E_4\ \ll_\varepsilon\
E_{4,\mathrm{separated}}+O_\varepsilon(X^\varepsilon A^{7/2-\delta_*})
\]
for some fixed \(\delta_*>0\) depending on the chosen strict margins.
Here the separated moment counts quadruples with no identical or exact mirror pair and with no pair congruent or mirror-congruent modulo any divisor \(r\mid a\) of size \(r\ge A^{3/4+\xi}\). One may define all these moments using the symmetrically enlarged box.

For the prime case \(a=p\), take \(r=p,\ V\asymp1\), no composite exceptional parameters needed. The same-low estimates specialize to \(\sum R_s(z)\ll p^2\), \(\max R_s(z)\ll p^{1/2+\varepsilon}\), \(\sum R_s(z)^2\ll p^{5/2+\varepsilon}\), while \(E_2\ll p^3\). Thus \(E_4\ll E_{4,\mathrm{distinct\ low}}+O_\varepsilon(p^{3+\varepsilon})\), including mirror equivalence and all repeated-class patterns, not merely quadruples with all four in one class.

The sharper moment separation removes **any** pair having a sufficiently large common low divisor, even if the high cell admits rank two. It does not bound the separated moment itself. The generic low-divisor/independent-class problem remains open; no inference from finite frequencies or random occupancy has been used.

## 4. Independently checked stronger cutoff using the inverse-square congruence on lattice rows

The preceding absorption can be improved from \(r\ge A^{3/4+\xi}\) to \(r\ge A^{2/3+\xi}\) by retaining the actual inverse-square relation already present in the prime-to-\(a\) CRT map. This is a restricted-pair improvement only.

In addition to the squarepart and common-gcd deletions above, delete actual sums \(s\) whose squarepart root is at least \(A^{\rho/2}\). There are \(O(CA^{-\rho/2})\) of them, by counting multiples of large squares. Fixed \(a,k,s\) allows divisor-many actual \(h\), so this deletion costs a strict power smaller than the critical count. On the retained sums \(\mathcal R(s)\le A^\rho\), and the prime-to-\(a\) part \(t_s\) of \(s\) satisfies
\[
t_s\ge s/((a,s)\mathcal R(s))\gg C/(A^{\gamma+\rho}).
\]

In a same-\(z,b_0\bmod r\) high cell, choose a shortest nonzero vector \(\mathbf v_1\) of its lattice \(\Lambda\) from Section 2 and extend it to an integer basis of determinant \(\pm r\). It is primitive in this lattice; as \((r,t_s)=1\), the two components of \(\mathbf v_1\) cannot both vanish modulo any prime \(\ell\mid t_s\). Its length satisfies \(\lambda_1\ll\sqrt r\). Counting the parallel rows in the high-coordinate square gives
\[
O(1+L_r\lambda_1/r)\ll 1+L_r/\sqrt r\ll\sqrt V,\qquad V=1+L_r^2/r.
\]
Along each such row, parameterized by an integer \(j\), the physical variables have the form \(b=b_*+r v_d j\), \(h_{t_s}=H_*+r v_e j\). The parameter interval has length \(O(1+L_r/\lambda_1)=O(L_r+1)\), less than \(t_s\) for \(r\ge A^\beta\) with fixed \(\beta>\gamma+\rho\) and large \(A\), by the lower bound on \(t_s\).

The canonical inverse-square condition \(h_{t_s}b^2\equiv-a\bmod t_s\) imposes
\[
(H_*+rv_e j)(b_*+rv_d j)^2+a\equiv0\bmod t_s.
\]
For every prime \(\ell\mid t_s\), this degree-at-most-three polynomial is nonzero: if both direction coordinates are units there is a cubic leading term; if only one is nonzero the polynomial is linear or quadratic unless the static coefficient vanishes, in which case the constant unit \(a\) rules out a root. Hence there are at most three roots modulo each such prime. Trivial prime-power lifts and CRT give \(O_\varepsilon(X^\varepsilon\mathcal R(t_s))\le O_\varepsilon(X^\varepsilon\mathcal R(s))\) classes modulo \(t_s\), and each occurs at most once in the short row interval, up to fixed endpoint factors. Thus **uniformly over the first minimum**, each high cell has at most \(O_\varepsilon(X^\varepsilon\mathcal R(s)\sqrt V)\) points.

In particular \(R_s^{(r)}(z)\ll_\varepsilon X^\varepsilon A^\rho\sqrt V\,r_s(z)\). The Cauchy absorption of Section 3 now has squared error at most \(X^\varepsilon A^{2\rho} V E_2\). If \(r\asymp A^\beta\) with \(2/3+\xi\le\beta\le5/6\), its exponent is at most \(11/2-3\beta+2\eta+2\rho\), strictly less than \(7/2\) when \(2\eta+2\rho<3\xi\). For larger \(\beta\), \(V=O(1)\) and the exponent is at most \(3+2\eta+2\rho<7/2\) with small parameters. The same reflection argument handles mirror pairs.

This establishes absorption of any pair coincident or mirror-coincident modulo any \(r\mid a\) at least \(A^{2/3+\xi}\), after the stated actual deletions. The genuinely separated quartic moment is still not bounded.
