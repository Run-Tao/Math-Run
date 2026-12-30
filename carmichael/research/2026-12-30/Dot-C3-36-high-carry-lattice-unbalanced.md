# Dot-C3-36 — High-carry lattice cells: the unbalanced branch

30 December 2026. Independent review completed. This refines the local lattice part of manuscript V2.1; the balanced full-rank branch is not resolved in this note.

At the critical box \(X=T^{169}\), use
\[
(A,B,C,M,H,K)=(T^{18},T^{25},T^{27},T^{33},T^{26},T^{15}).
\]
Write \(s=b+c,\ Q=(a+b)s-b^2,\ h=ak-m\); actual pairwise-coprime factors satisfy \(hQ=(1+ka^2)s+a\) and \((Q,a^2s)=1\). Use high-coordinate widths \(J=B/A,\ Z=C/A,\ V=H/A\) and \(P=JZV\), \(r_0=(A/P)^{1/3}\asymp T^{-2}\).

## 1. The cell lattice and its second-minimum average

Fix \(a\), and residues \(b_0,s_0\bmod a\) for which \(b_0,c_0=s_0-b_0\) are units. The residue \(h_0\equiv b_0^{-1}+c_0^{-1}\bmod a\) is determined. In the lifts \(b=b_0+aj,\ s=s_0+az,\ h=h_0+av\), the necessary congruence \(hQ\equiv s+a\bmod a^2\) becomes one affine linear congruence,
\[
v+Uj+Wz\equiv c_*\pmod a,\quad U=x^2-y^2,\ W=y^2,\quad x=\overline{b_0},\ y=\overline{c_0}.
\]
Indeed \(Q_0=(a+b_0)s_0-b_0^2\) is a unit modulo \(a\), and the two coefficients are \(h_0(s_0-2b_0)/Q_0\) and \((h_0b_0-1)/Q_0\). In particular \(W\) is a unit, including when \(s_0\) is not a unit.

The homogeneous lattice has determinant \(a\); after scaling the three axes by \(J,Z,V\) its covolume is \(a/P\). The affine boxes have uniformly bounded scaled diameter. Write \(\lambda_i\) for the successive minima. The exact Smith-normal-form argument in [manuscript V2.1](../../paper/C3-Manuscript-v2.1-58-over-169.tex), section on the second minimum, applies here: the coefficient map \((U,W)\leftrightarrow(x^2,y^2)\) is invertible modulo \(a\); both unit square-root sets have divisor-many elements. For clarity:

* At \(r\le r_0\), any two independent candidate directions of scaled length at most \(r\) have all integer minors \(o(A)\), since the largest product of two scaled widths is \(O(r_0^2 ZV)=O(T^{13})\). Their horizontal minor is nonzero: otherwise the lattice equations force the other two minors to be multiples of \(a\), hence zero. If either horizontal column vanishes this is impossible; if the third column vanishes, the nonzero horizontal minor must be divisible by \(a\), since \(W\) is a unit.
* With horizontal Smith invariants \(e_1,e_2\), the two linear equations on \((U,W)\bmod a\) have at most \((e_1,a)(e_2,a)\) solutions. Summing over \(a\asymp A\) gives \(O_\varepsilon(X^\varepsilon A e_1)\) by divisor expansion, using \(e_1e_2<A\).
* The sum of \(e_1\) over the four horizontal coordinates is \(O(r^4 J^2Z^2)\): expand the gcd with the Euler totient and sum \(d^{-3}\). The other two coordinates cost \(O(r^2V^2)\). Hence the number of cells with \(\lambda_2\le r\) is \(O_\varepsilon(X^\varepsilon A r^6 P^2)\).
* Dyadic summation below \(r_0\), and the trivial \(O(A^3)\) cells above it, give \(\sum_{\rm cells}\lambda_2^{-1}\ll_\varepsilon X^\varepsilon A^3/r_0\).

The shortest direction may be chosen primitive in the homogeneous lattice. Projecting perpendicular to it gives a discrete rank-two lattice with minima at least \(\sqrt3\lambda_2/2,\sqrt3\lambda_3/2\), by lifting and subtracting the nearest multiple of the shortest vector. Thus the number of parallel lines meeting the box is
\[
\ll (1+\lambda_2^{-1})(1+\lambda_3^{-1})\ll1+\lambda_2^{-1}+\lambda_1 P/a
\]
by the successive-minima volume bounds. If \(\lambda_3\) exceeds the absolute scaled diameter of the box, the affine span of occupied points has rank at most two and the bound \(O(1+\lambda_2^{-1})\) suffices.

## 2. Counting actual points on lines

Take any actual point as anchor on an occupied line, and parameterize
\[
(b,s,h)=(b_*,s_*,h_*)+a\ell(u,w,v).
\]
If \(w\ne0\), the integer
\[
R_0=(wh-vs)(wb-us)^2+aw^3
\]
is constant on the line, and the congruence \(s\mid hb^2+a\) implies \(s\mid R_0\). If \(R_0\ne0\), its divisors give \(O_\varepsilon(X^\varepsilon)\) possible \(s\) and hence parameters \(\ell\).

If \(R_0=0\), then \(D_b=wb-us\ne0,\ D_b^2\mid aw^3\). Fix \(a,u,w,D_b\) (divisor-many \(D_b\)). The integer equation \(wb-us=D_b\) gives \(O(1+C(u,w)/|w|)\) pairs \(b,s\). For each pair the full residue \(h\equiv(s+a)\overline Q\bmod a^2s\) gives at most one relevant \(h\), since \(H\ll a^2 C\). The case \(u=0\) is impossible here: \(b^2\mid a w\) whereas \(B^2\gg AZ=C\). Sum over \(0<|u|\ll J,\ 0<|w|\ll Z\), using \(\sum_{|u|\le J}(u,w)\ll J\tau(|w|)\). The total number of such degenerate-line tuples is \(O_\varepsilon(X^\varepsilon A J(C+Z))\ll_\varepsilon X^\varepsilon BC=T^{52+\varepsilon}\).

For \(w=0\), the congruence is \(F(\ell)\equiv0\bmod s\), where \(F(\ell)=(h_*+av\ell)(b_*+au\ell)^2+a\). First remove \(s_{\rm bad}=\prod_{p\mid a} p^{v_p(s)}>D\), with \(D=T^{2+\delta}\), \(0<\delta<1/2\). For each fixed \(a\), the possible values of \(s_{\rm bad}\) are divisor-subpower many: Rankin's bound for integers supported on a fixed polynomial-size integer \(a\) gives \(O_\varepsilon(X^\varepsilon)\) possibilities. Summing multiples \(s\), then \(k\) and divisor-many \(h\), costs \(O_\varepsilon(X^\varepsilon MC/D)=T^{58-\delta+\varepsilon}\).

On the remaining set \(s_{\rm good}=s/s_{\rm bad}\gg C/D\). For \(p\mid s_{\rm good}\), \(p\nmid a\) and \(u,v\) cannot both be divisible by \(p\), because dividing the direction by \(p\) would keep it in the homogeneous lattice, contrary to primitivity. The polynomial \(F\) is primitive modulo \(p\): if \(u\) is a unit, evaluate at the root of \(b_*+au\ell\) to obtain \(a\ne0\bmod p\); otherwise \(v\) is a unit and \(b_*\) is a unit modulo \(p\), so the linear term is nonzero.

An integer polynomial of degree at most 3 primitive modulo \(p\) has roots modulo \(p^e\) in at most three classes modulo \(p^{\lceil e/3\rceil}\). Otherwise interpolating at four roots from distinct classes produces denominators of valuation at most \(3(\lceil e/3\rceil-1)<e\), showing every coefficient divisible by \(p\), a contradiction. CRT therefore bounds the roots by \(O_\varepsilon(X^\varepsilon)\) classes modulo a modulus at least \(s_{\rm good}^{1/3}\gg T^{(25-\delta)/3}\). This exceeds the line-parameter length \(O(\max(J,V))=O(T^8)\), including all powers of 2. Thus there are divisor-many actual points on every such constant-\(s\) line.

## 3. Strictly saved branches

For cells with \(\lambda_1\le r_0T^{-\delta}\), the line count summed over cells costs
\[
O_\varepsilon(X^\varepsilon[A^3+A^3/r_0+A^3 r_0(P/A)T^{-\delta}])
=T^{54+\varepsilon}+T^{56+\varepsilon}+T^{58-\delta+\varepsilon}.
\]
Together with the exceptional-line and bad-support deletions, this is a strict saving. The rank-at-most-two occupied branch, as above, costs \(T^{56+\varepsilon}\), with the same exceptions. Also, for any fixed \(G=T^\eta\), the cells with \((a,s_0)\ge G\) number at most \(O_\varepsilon(X^\varepsilon A^3/G)\) by counting multiples of divisors of \(a\); summing the line term using \(\lambda_1\ll r_0\) gives \(T^{58-\eta+\varepsilon}\) plus the universal \(T^{56+\varepsilon}\) and the same exceptions. Thus one can assume the common gcd is smaller than any selected fixed power.

All the strict size margins persist uniformly in a sufficiently small fixed neighborhood of the critical vertex. The only unresolved branch of this lattice approach is a full-rank cell with \(\lambda_1>r_0T^{-\delta}\), small gcd and no deleted support; this note alone does not give a better bound on that branch.

**Status:** independently checked lattice average, line bounds, and the additional nonprimitive/support and unbalanced pruning. No new global exponent asserted.
