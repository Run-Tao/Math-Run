# C3-60 — Positive binary Gram-form reduction and a stronger small-minimum sector

**Status (2026-12-30):** unconditional restricted geometric/arithmetic counting gain, independently reviewed by the coordinating agent and several AI mathematical reviewers. It is valid without any factorization requirement on \(h\) or \(t\), but does not handle the generic large reduced-form minimum or establish a new global exponent.

Use the full normalized equation for positive pairwise coprime \(a,b,c\):
\(hbc=p_0(b+c)+a,\ p_0=am+1,\ t=p_0+ah=1+a^2k\).
Define \(s=b+c\), \(x=hb-p_0=(p_0b+a)/c>0\), \(y=hc-p_0=(p_0c+a)/b>0\).
Then the integral symmetric matrix
\[
Q=\begin{pmatrix}x&p_0\\p_0&y\end{pmatrix}
\]
is positive definite, with determinant \(D=ah\), and primitive (gcd of its entries is 1). Indeed \(\gcd(x,y,p_0)\mid \gcd(hb,hc,p_0)=\gcd(h,p_0)=\gcd(h,t)=1\), using \((b,c)=1,\ (a,t)=1,\ h\mid ts+a\).

Choose a Gauss-reduced representative \(Q_0=\begin{pmatrix}r&b_0\\b_0&c_0\end{pmatrix}\) equivalent to \(Q\) via \(Q=U^\top Q_0 U,\ U\in{\rm GL}_2(\mathbb Z)\). Thus \(|2b_0|\le r\le c_0\), \(rc_0-b_0^2=ah\), \(r\ll\sqrt{ah}\), and \(Q_0[z]\asymp r z_1^2+c_0 z_2^2\). Let \(u,v\) be the columns of \(U\) and \(w=u+v\), primitive in the ambient \(\mathbb Z^2\). Then
\[
Q_0 w\equiv0\bmod h,\qquad Q_0[w]=h s,\qquad \det(u,w)=\pm1 .
\]
The first follows from \(U^\top Q_0 w=Q(1,1)^\top=h(b,c)^\top\). The columns \(u,v\) and \(w\) have coordinate bounds
\[
|u_i|,|v_i|,|w_i|\ll L_i,\quad L_1=\sqrt{HC/r},\quad L_2=\sqrt{HC/c_0}.
\]
The form, \(u,v\), and \(a,h\) determine \(b=(x+p_0)/h,\ c=(y+p_0)/h,\ m=(p_0-1)/a,\ k=(m+h)/a\).

## 1. First small-minimum bound

For fixed \(a,h\), when \(r\le R\), the congruence \(b_0^2\equiv-ah\bmod r\) and \(|2b_0|\le r\) give \(O_\varepsilon(X^\varepsilon\sqrt{(r,ah)})\) choices of \(b_0\) by the prime-power square-root bound; \(c_0\) is determined. The sum over \(r\le R\) is \(O_\varepsilon(RX^\varepsilon)\), from the divisor expansion in \((r,ah)\) and the count of multiples. Truncate \(r\) at the reduction bound if necessary. The kernel lattice \(\{w:Q_0w\equiv0\bmod h\}\) has index \(h\), because the Smith invariants of primitive \(Q_0\) are \(1,ah\).

In the box with lengths \(L_1,L_2\), at most \(O(1+C/\sqrt{ah})\) ambient primitive \(w\) occur: after scaling the lattice covolume is \(\asymp h/(L_1L_2)\asymp\sqrt{ah}/C\). If the occupied nonzero lattice points are all collinear, there are at most two ambient primitive points. Otherwise the second successive minimum in the scaled lattice is bounded above by a constant; Minkowski's product and the rank-two lattice count give \(O(1+L_1L_2/h)\). For fixed \(w\), the determinant constraint implies all \(u\)'s of a prescribed determinant sign differ by integer multiples of \(w\). Since \(Q_0[w]=hs\asymp HC\), at least one coordinate of \(w\) has magnitude \(\gg L_i\), so at most \(O(1)\) such \(u\)'s fit in the box. Sum \(a,h\):
\[
N_{\min\le R}\ll_\varepsilon X^\varepsilon A H R(1+C/\sqrt{AH}).
\]
At \(A=T^4,H=T^6,C=T^5\), this saves a fixed power when \(R\le T^{2-\delta}\).

## 2. Stronger arithmetic count using one reduced coordinate

At the critical box and a sufficiently small fixed logarithmic neighborhood, \(w_2\ne0\). Otherwise ambient primitivity implies \(w_1=\pm1\), giving \(r=Q_0[w]=hs\asymp HC\), contrary to \(r\ll\sqrt{ah}\).

Work on a dyad \(r\asymp R\) with \(R\ge1\), writing \(w_*:=w_2=u_2+v_2\ne0\). Since \(U^{-1}(1,0)^\top=\pm(v_2,-u_2)^\top\),
\[
r=Q[(v_2,-u_2)^\top]=h(bv_2^2+cu_2^2)-p_0w_*^2,
\qquad h\mid r+t w_*^2.
\]
Thus for fixed \(a,k,r,w_*\), there are only divisor-many \(h\), as \(r+t w_*^2>0\) and has polynomial size. Also
\[
|w_*|\ll W:=\sqrt{CR/A}
\]
because \(c_0\gg ah/r\) and \(L_2=\sqrt{HC/c_0}\).

Tag \(d=(r,h)\), \(e=(r,a)\). These are divisors of \(r\). Since \(d\mid t w_*^2\) and \((t,h)=1\), \(d\mid w_*^2\); hence \(w_*\) is a nonzero multiple of \(\prod_{p^j\parallel d}p^{\lceil j/2\rceil}\ge\sqrt d\). For fixed \(r,d,e\), at most \(O(A/e)\) positive multiples \(a\) are possible and \(O(W/\sqrt d)\) signed nonzero multiples \(w_*\) fit. These bounds need no additive one, and the range is empty if no nonzero multiple exists. For each such pair, \(k\ll K\), and the divisor bound chooses \(h\) as above. Now the reduced-form congruence \(b_0^2\equiv-ah\bmod r\) has at most \(X^\varepsilon\sqrt{(r,ah)}\le X^\varepsilon\sqrt{de}\) roots. Thus the factor \(\sqrt d\) is canceled by the \(w_*\) divisibility, and the factor \(\sqrt e\) is absorbed by \(A/e\). The divisor-many choices of \(d,e\mid r\) cost only \(X^\varepsilon\).

For fixed \(a,h,r,b_0,c_0,w_*\), the two kernel equations for \(w_1\) are
\[
r w_1+b_0w_*\equiv0,\qquad b_0w_1+c_0w_*\equiv0\pmod h.
\]
Differences of solutions are multiples of \(h/f\), where \(f=(r,b_0,h)\), because the simultaneous zero conditions have this least common period. Primitivity of \(Q_0\) implies \((f,c_0)=1\); the second kernel equation therefore gives \(f\mid w_*\). Since \(w_*\ne0\), \(f\le |w_*|\ll W\). The number of \(w_1\) of width \(L_1\) is consequently at most
\[
O(1+L_1 f/h)\ll1+L_1W/H\ll1+C/\sqrt{AH}.
\]
Finally each \(w\) allows \(O(1)\) choices of \(u\) and subsequent reconstruction as above. Summing all the parameters gives
\[
\boxed{\displaystyle N_{r\asymp R}\ll_\varepsilon X^\varepsilon A K R\sqrt{CR/A}\,(1+C/\sqrt{AH}) .}
\]
The same estimate holds for \(r\le R\) after dyadic summation. At the critical \(X=T^{35}\) box and \(R=T^\varrho\), its exponent of \(T\) is \(15/2+3\varrho/2\). Thus any sector \(r\le T^{3-\delta}\) is power-saved, improving the earlier \(r\le T^{2-\delta}\) restriction. Since the power margins are strict and the displayed bound is explicit in \(A,C,H,K,R\), it remains strict in a sufficiently small fixed logarithmic neighborhood of the critical box. No prime or squarefree assumptions on the moduli or \(r\) have been used.

## 3. Generic dual chart

Let \(z=Q_0w/h\in\mathbb Z^2\); it is primitive because \(U^\top z=(b,c)^\top\). We have \(\operatorname{adj}(Q_0)z=a w,\ s=w\cdot z\). If \(J\) is rotation by \(90^\circ\), the exact formula is
\[
Q_0=\frac{hzz^\top+a(Jw)(Jw)^\top}{s}.
\]
Indeed both sides have the same action on \(w\) and \(Jz\) (which form a real basis as \(s>0\)); the second relation also follows from the adjugate identity. In coordinates,
\[
sr=h z_1^2+a w_2^2,\quad sb_0=h z_1z_2-a w_1w_2,\quad sc_0=h z_2^2+a w_1^2.
\]
At a generic balanced reduced form \(r,c_0\asymp T^5\), the coordinates of \(w,z\) have widths \(T^3,T^2\), respectively. The original arithmetic also requires the off-diagonal coefficient of \(U^\top Q_0 U\) to satisfy \(p_0+ah\equiv1\bmod a^2\). Exploiting this in the generic large-\(r\) region is an open target. The new small-minimum deletion is independent of the factorability pruning of C3-46/48, but does not establish the bound for all reduced forms or any new global exponent.
