# C3-94 — Full-s CRT: same-low fibre pruning at the prime-a boundary

**Status.** Independently cross-checked restricted-sector result. Bounds tuple mass in fibres with many points in the same low class, not cross-low energy. No global exponent improvement.

Let \(a=p>3\) be prime, \(b,c,s=b+c\asymp p^{5/4}\), \(p\nmid bcs\), \((b,s)=1\). Write
\[
Q=b(s-b)+ps,\quad
h_s(b)=[-p\bar b^2]_s,\quad
f_{p^2}(b)=[(s+p)\bar Q]_{p^2},
\]
where brackets denote canonical residues and inverses are taken modulo the indicated modulus. Since \(s,Q\) are units modulo \(p^2\), set
\(z_s(b)=(f_{p^2}(b)-h_s(b))\bar s\bmod p^2\).

The two conditions \(hQ\equiv s+p\bmod p^2\) and \(s\mid hb^2+p\) are equivalent to
\[
h=h_s(b)+sj,\qquad j\equiv z_s(b)\pmod{p^2}.
\]
In the hard scale \(h\asymp p^{3/2}\), \(j\) lies in an interval of length \(O(p^{1/4})<p^2\), so there is at most one actual \(h\) per \(s,b\); then \(k=(hQ-s-p)/(p^2s)\) is determined, with positivity and size further restricting it.

Define \(r_{s,z,b_0}\) as the number of \(b\) in the box with \(b\equiv b_0\bmod p\) and \(z_s(b)=z\). Set \(L=p^{1/4}\). For a fixed \(p\), we have
\[
\boxed{\sum_{s,z,b_0}r_{s,z,b_0}^4\ll p^{5/2},}
\]
and for \(Q_*>1\), the number of pairs \((s,b)\) in a same-low fibre of multiplicity at least \(Q_*\) is \(O(p^2/Q_*^2)\). (If the threshold exceeds the maximum multiplicity, there are no such points.) Taking \(Q_*=p^\delta\) gives strict restricted-sector saving for actual tuples.

## Proof

Take two points in the same \(s,z,b_0\) fibre. Write \(b_2-b_1=pd\), \(|d|\ll L\). Equality of \(z\) gives
\[
h_s(b_2)-h_s(b_1)\equiv f_{p^2}(b_2)-f_{p^2}(b_1)\pmod{p^2}.
\]
Taylor expansion of the unit-denominator rational function modulo \(p^2\) makes the latter difference \(pd A_s(b_0)\), where
\[
A_s(X)=-s(s-2X)/[X^2(s-X)^2]\pmod p.
\]
Since \(0\le h_s<s\), the difference on the left is exactly \(pe\), where \(|e|\ll L\) and \(e\equiv A_s(b_0)d\bmod p\).

For any two difference vectors relative to a common point, their determinant is divisible by \(p\) and \(O(L^2)=o(p)\), hence vanishes over the integers. Every nonsingleton fibre therefore lies on an integer affine line in the high coordinates, with primitive direction \((d_*,e_*)\), \(d_*\ne0\), and height \(D=\max(|d_*|,|e_*|)\ll L\). The box sides are \(O(L)\), so its cardinality is \(O(L/D)\).

For fixed \(s\) and direction of height \(O(L)\), \(A_s(b_0)=e_*/d_*\bmod p\), with \(d_*\) a unit. The rational function \(A_s\) is nonconstant (genuine poles at \(0,s\bmod p\)); equality to any constant has at most four roots among the admissible residues. This leaves at most four possible low residues \(b_0\), each with \(O(L)\) possible \(b\). For each fixed direction and \(b_0\), counting just the fibres with that primitive direction gives
\[
\sum_z r^4\ll (L/D)^3\sum_z r\ll L^4/D^3.
\]
The dyadic shell contains \(O(D^2)\) directions. Singleton contributions per \(s\) are bounded by \(O(pL)\). Hence
\[
\sum_{z,b_0}r^4\ll pL+\sum_{D\ {\rm dyadic}}D^2L^4/D^3
\ll pL+L^4.
\]
There are \(O(p^{5/4})\) sums \(s\), giving the asserted bound.

A fibre of multiplicity at least \(Q_*>1\) has \(D\ll L/Q_*\).
For each \(s\), there are at most \(O((L/Q_*)^2)\) directions (or none for overly large \(Q_*\)), at most \(O(1)\) low classes per direction, and \(O(L)\) points per class. Thus the total point mass is \(O(p^{5/4}L(L/Q_*)^2)=O(p^2/Q_*^2)\). At most one actual \(h\), and then \(k\), corresponds to such a point.

## Limitation

The exchange \(b\mapsto s-b\) preserves \(h_s,f_{p^2},z_s\). Distinct low residues in the same fibre can share \(h_s\bmod p\) only if \(f_{p^2}(b_1)=f_{p^2}(b_2)\bmod p\), which forces \(b_2\equiv b_1\) or \(s-b_1\bmod p\). One can group the low classes into exchange pairs at a fixed constant cost, after enlarging the boxes symmetrically by a fixed constant.

The full fourth moment \(\sum_{s,z}r_s(z)^4\ll p^{7/2-\delta}\), with \(r_s(z)=\sum_{b_0}r_{s,z,b_0}\), would require genuinely different low classes. The same-low bound does not establish it.
