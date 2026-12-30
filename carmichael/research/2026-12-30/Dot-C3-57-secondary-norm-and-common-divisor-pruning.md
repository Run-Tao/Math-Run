# C3-57 — Secondary norm square-part and common-divisor fibre pruning

**Status (2026-12-30):** unconditional restricted primality-free arithmetic estimates at the critical box, separately checked by AI mathematical reviewers. Section 1 applies to actual square discriminants; Section 2 also applies to the unit-filtered relaxed candidates. No bound for the remaining generic relaxed energy or a new global exponent follows.

## Setup

Use C3-50's normalized candidate equations \(t=1+a^2k,\ hQ=ts+a,\ q=Q-as>0,\ \Delta=s^2-4q>0\), with \((q,as)=1\). Define a secondary discriminant \(E_*=\Delta+4a^2\) and \(S=s+2a\). Then
\[
(Q,as)=1,\quad 4Q=S^2-E_*,\quad s\mid h\Delta+4a .
\]
In a dyadic box \((A,B,C,M,H,K)\), the raw weight \(W\ll_\varepsilon MC X^\varepsilon\) and fixed-\((a,k,\Delta)\) fibre is divisor-many by C3-50. At the critical box \(X=T^{35}\) our scales are \(A=T^4,C=T^5,M=T^7,K=T^3,H=T^6\); actual tuples require \(\Delta=v^2\) with \(0<v=c-b\ll C\). The estimates below are uniform when these scales vary by small fixed exponent neighborhoods with the indicated power margins.

## 1. Large square divisors of the secondary norm discriminant

For actual squares put \(E_*=v^2+4a^2\asymp O(C^2)\), since \(A\le C\). Suppose a square divisor \(d^2\mid E_*\) has \(d\asymp D\). For fixed \(a,d\), the number of residue roots \(v^2\equiv -4a^2\bmod d^2\) is
\[
\ll_\varepsilon X^\varepsilon (2a,d).
\]
Primewise, for \(p^e\parallel d\), if \(j=v_p(2a)<e\) then \(v\) has exactly valuation \(j\); the corresponding unit quadratic equation modulo \(p^{2(e-j)}\) has at most four roots, with at most \(p^j\) lifts. If \(j\ge e\), the roots are multiples of \(p^e\), giving \(p^e\) roots. CRT proves the bound; it is also valid at \(p=2\). By divisor expansion \(\sum_{a\asymp A}(2a,d)\ll_\varepsilon A X^\varepsilon\), counting positive multiples without an extra endpoint term. The number of triples \(a,v,d\) in a dyad is at most
\[
\ll_\varepsilon A(D+C/D)X^\varepsilon.
\]
Alternatively put \(n=E_*/d^2\ll C^2/D^2\). For fixed \(a,n\), the equation \(v^2-n d^2=-4a^2\) is a quadratic norm equation of nonzero norm. If \(n\) is square, factor into integer factors of the nonzero constant. If not, pass to its squarefree quadratic field; the principal ideals divide the ideal \((4a^2)\) (at most divisor-many by prime ideal factorization), and each principal ideal has \(O(\log X)\) generators in a polynomial-height box by the uniform lower bound for real quadratic fundamental units. Thus it has \(O_\varepsilon(X^\varepsilon)\) solutions uniformly, using the same norm argument as C3-53. This gives the alternative bound
\[
\ll_\varepsilon A(1+C^2/D^2)X^\varepsilon.
\]
Split at \(D=C^{2/3}\). Summing dyadically over \(D\ge L_0\) gives \(\ll_\varepsilon AC(1/L_0+C^{-1/3}) X^\varepsilon\) pairs \(a,v\) (overcounting by choosing \(d\) is harmless). Each fixed \(a,v\) has at most \(K X^\varepsilon\) candidates by C3-50. Hence this actual-square sector has count
\[
\ll_\varepsilon MC(1/L_0+C^{-1/3})X^\varepsilon.
\]
At the critical scale, \(L_0=T^\eta\) yields \(T^{12-\min(\eta,5/3)+\varepsilon}\). Outside this already power-saved sector, the full repeated-prime-power part of \(E_*\) is at most \(L_0^3\) as in C3-48. This does not establish a corresponding pruning for nonsquare relaxed \(\Delta\).

## 2. Large shared divisors of Q with either discriminant

Define the full gcds
\[
D_1=(Q,\Delta),\qquad D_2=(Q,E_*),\quad
\Lambda=D_1\prod_{p^e\parallel D_2}p^{\lceil e/2\rceil}.
\]
They are both coprime to \(2a\): \(Q\) is a unit modulo \(a\); if \(2\mid Q\), then \(s\) is odd since \((Q,s)=1\), and both \(\Delta\) and \(E_*\) are odd. Moreover \(D_1,D_2\) are coprime since \(E_*-\Delta=4a^2\).

For \(p^e\mid D_1\), \(s(s+4a)=\Delta+4Q\equiv0\bmod p^e\); \(s\) is a unit, so \(s+4a\equiv0\). From \(hQ=ts+a\) one infers \(1-4t\equiv0\bmod p^e\), fixing \(k\) in a single class modulo \(p^e\) because \(t=1+a^2k\) and \(p\nmid2a\).

For \(p^e\mid D_2\), \(S^2=E_*+4Q\equiv0\bmod p^e\), so \(S\equiv0\bmod p^{\lceil e/2\rceil}\). Hence \(s\equiv-2a\) there, and \(hQ=ts+a\) gives \(1-2t\equiv0\) there, fixing \(k\) in a single class modulo \(p^{\lceil e/2\rceil}\). Combining these coprime moduli fixes \(k\) modulo \(\Lambda\ge D_1\sqrt{D_2}\).

For fixed \(a,\Delta\), there are at most \(X^\varepsilon\) possibilities for \(D_1\mid\Delta,D_2\mid E_*\). Thus, restricting to \(\Lambda\ge L_0\), the fixed-\((a,\Delta)\) multiplicity is at most
\[
n_{a,\mathrm{hi}}(\Delta)\ll_\varepsilon X^\varepsilon (1+K/L_0),
\]
by the congruence for \(k\) and the fixed-\((a,k,\Delta)\) divisor bound. This works uniformly for the unit-filtered relaxed candidates of C3-50, regardless of whether \(\Delta\) is a square. In particular their high-\(\Lambda\) collision energy obeys
\[
\sum_{a,\Delta} n_{a,\mathrm{hi}}(\Delta)^2
\ll_\varepsilon MC\,X^\varepsilon(1+K/L_0).
\]
For actual squares, there are \(O(AC)\) choices of \(a,v\), so the count on the same sector is at most
\[
\ll_\varepsilon AC\,X^\varepsilon(1+K/L_0).
\]
At the critical scales \(K=T^3\), \(L_0=T^\eta\) with \(0<\eta<3\) gives strict savings over the trivial \(T^{15+\varepsilon}\) energy and \(T^{12+\varepsilon}\) actual count, respectively. The power margins persist under a sufficiently small fixed variation of the logarithmic scales. In the remaining low-\(\Lambda\) sector, \((Q,\Delta E_*)=D_1D_2\le\Lambda^2<L_0^2\). This supplies a rigorous small-common-divisor reduction for fixed-modulus reciprocal and quadratic-norm charts.

Splitting an energy into this sector and its complement costs only a constant by \((n_{\rm hi}+n_{\rm lo})^2\le2n_{\rm hi}^2+2n_{\rm lo}^2\). The missing estimate is a true uniform saving for the **low**-\(\Lambda\) generic sector. Neither the restricted high-sector estimate nor the square-part result proves this; in particular no improved unconditional global exponent is asserted.
