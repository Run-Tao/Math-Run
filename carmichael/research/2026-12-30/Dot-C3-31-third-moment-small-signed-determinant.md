# Dot-C3-31 — A small signed determinant sector of the third moment

2026-12-30. Independently audited elementary count on the determinant-third-moment relaxation used in the existing \(U\) branch. It gives a power saving on a particular sector of that bound, not a generic CRT density estimate.

Use the C3-14 critical scale \(X=T^{169}\), \((A,B,C,M)=(T^{18},T^{25},T^{27},T^{33})\), and write \(Q\asymp BC=T^{52}\). In a triple at common \(q=bc\asymp Q,\ s=b+c\), the variables \(a_i\asymp A,m_i\asymp M\) obey
\[
m_i\equiv-\overline{a_i}-\overline{s}\pmod q
\]
in the relaxation, with the required units. Take the \(a_i\) distinct, as in the nontrivial third factorial moment, and put
\[
t_{ij}=\frac{a_i a_j(m_j-m_i)+a_i-a_j}{q}\in\mathbb Z.
\]
Let \(T_0=A^2 M/Q\asymp T^{17}\); then \(|t_{ij}|\ll T_0\). Since \(q\gg A\), distinct \(a_i,a_j\) cannot have \(m_i=m_j\), as this would force a nonzero integer \(t_{ij}\) of magnitude less than 1. If \(t_{ij}=0\), the numerator equation forces \(|m_j-m_i|=|a_j-a_i|/(a_i a_j)<1\), likewise impossible for distinct \(a_i\).

Define
\[
U=a_2t_{13},\quad V=a_3t_{12},\quad D=m_2-m_1,\quad E=m_3-m_1,\quad
\ell=t_{12}+t_{23}-t_{13}.
\]
Direct expansion gives the exact two identities
\[
U-V=a_1t_{23},\qquad U D-V E=\ell.
\tag{1}
\]
The signed sum \(\ell\) may be zero; it is not an absolute sum.

Fix a value \(|\ell|\le L\) and the two nonzero integers \(U,D\). There are \(O(A T_0 M)\) possibilities for \((U,D)\) in their ranges. By (1), \(V\) is a signed divisor of \(UD-\ell=VE\ne0\). All factors are polynomially bounded in \(X\), so there are \(O_\varepsilon(X^\varepsilon)\) possibilities for \(V\). The factorizations \(U=a_2t_{13}\), \(V=a_3t_{12}\) recover these four parameters up to divisor-many choices (with positive \(a_i\) and signed \(t_{ij}\)). Then
\[
t_{23}=\ell-t_{12}+t_{13},\qquad
a_1=(U-V)/t_{23},\qquad
q=[a_1a_2D+a_1-a_2]/t_{12}
\]
are determined, since both denominators are nonzero. The divisor-many pairs \(b,c\) of \(q\) determine \(s\). In the relaxation the displayed unit congruence fixes \(m_1\bmod q\); since the \(m_1\)-interval has length \(O(M)<q\), there is at most one lift. Finally \(E=(UD-\ell)/V\) is determined and the other two \(m_i\) recovered. Invalid integrality or box constraints can simply be rejected.

Thus the same relaxed triple count in the small signed-determinant sector has the bound
\[
\boxed{
S_3(|t_{12}+t_{23}-t_{13}|\le L)
\ll_\varepsilon X^\varepsilon(1+L) A T_0 M.
}
\tag{2}
\]
At the critical box this is \(T^{68+\varepsilon}(1+L)\). For \(L\le T^{2-\delta}\), fixed \(\delta>0\), it gives a strict power saving relative to the existing \(T^{70}\) third-moment scale. The case \(\ell=0\) is included, and does not require any gcd-genericity assumption.

In the complementary, generic range the signed sum may be of order \(T^{17}\); (2) does not give a saving there. In particular it is not a substitute for controlling the coupled short CRT residue interval in the generic determinant count. No improvement of the global exponent \(58/169\) is asserted.
