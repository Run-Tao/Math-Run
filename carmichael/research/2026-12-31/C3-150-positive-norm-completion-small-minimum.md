# C3-150: Positive norm completion strengthens the common-class minimum bound

**Independently AI-cross-audited restricted theorem, 31 December 2026.** Retain the precise hypotheses of [C3-148](C3-148-common-ideal-class-small-minimum.md): \(-\Delta=-(3m^2+4k)\) is a fundamental discriminant and \(\Delta\) is coprime to the product of the three norms. Let \(r\) denote the reduced minimum of the common ideal-class norm form. In the balanced critical neighborhoods where \(P=u_2w_2\ne0\), we improve the prior count to
\[
 \boxed{N(r\le R)\ll_\varepsilon X^\varepsilon A R^2.}
\]
The theorem is restricted to the indicated sector; it supplies a genuine quantitative saving there, not a new global exponent.

## 1. Norm completion

Use the lattice coordinates and notation of C3-148. The reduced form is \(Q=[r,B_0,C_0]\) of discriminant \(-\Delta\), \(D=m^2+k\),
\[
 H=\begin{pmatrix}r&(B_0-m)/2\\(B_0+m)/2&C_0\end{pmatrix},
 \qquad u^\top H w=1,\quad \det(u,w)=a.
\]
The norms are \(Q(u)=U_{ab}, Q(w)=U_{ac}\). Put \(P=u_2w_2\ne0\), \(Z=u_1w_2+u_2w_1\). Then \(Z^2-a^2=4u_1w_1P\). Multiplying the bilinear equation by \(4P\) gives
\[
 r(Z^2-a^2)+2B_0PZ+4C_0P^2-2maP=4P.
\]
Write \(Y=rZ+B_0P\). Since \(4rC_0-B_0^2=\Delta\),
\[
 Y^2=r^2a^2+2rmaP+4rP-\Delta P^2.
\]
Multiply by three and complete the remaining square using \(\Delta=3m^2+4k\). The exact positive norm equation is
\[
 \boxed{(3mP-ra)^2+3Y^2=4r^2a^2+12rP-12kP^2.}
\]

## 2. Counting and recovery

Fix \(a,r,k,P\). The right side is an integer of polynomial height. If negative there are no pairs, if zero there is only the zero pair, and if positive it has divisor-many representations as \(X_0^2+3Y^2\) in integers, by the norm in the imaginary quadratic field \(\mathbb Q(\sqrt{-3})\) (only finitely many units, at most two prime ideals over a rational prime). Thus there are \(O_\varepsilon(X^\varepsilon)\) possible pairs \((X_0,Y)\). The equation \(X_0=3mP-ra\) fixes \(m\) since \(P\ne0\). The congruence \(B_0P\equiv Y\bmod r\) and reduced range \(|B_0|\le r\) leave \(O(\gcd(P,r))\) choices of \(B_0\), after which \(Z\) and \(C_0\) are fixed. The integer factor pairs \(u_2w_2=P\) are divisor-many, and
\[
 u_1w_2=(Z+a)/2,\quad u_2w_1=(Z-a)/2
\]
determine \(u_1,w_1\) uniquely if integral. Recover the actual tuple using \(U_{ab}=Q(u)\), \(U_{ac}=Q(w)\), \(h=ak-m\), \(b=(U_{ab}+am+1)/h\), \(c=(U_{ac}+am+1)/h\). Only positive integral actual tuples are counted. Hence for fixed \(a,r,k,P\), the count is \(O_\varepsilon(X^\varepsilon\gcd(P,r))\).

The reduced-form width bounds of C3-148 give \(|P|\ll Ar/M\). For any positive real \(L\), the elementary divisor expansion gives
\[
 \sum_{1\le |P|\le L}\gcd(P,r)
 \le2L\sum_{d\mid r}\varphi(d)/d
 \ll_\varepsilon X^\varepsilon L.
\]
There is no extra additive one because \(P=0\) is excluded. Summing \(a\sim A,\ k\ll K=M/A,\ r\le R\) yields
\[
 N\ll_\varepsilon X^\varepsilon A K
       \sum_{r\le R}\frac{Ar}{M}
 \ll_\varepsilon X^\varepsilon A R^2.
\]
This argument no longer pays a separate factor \(M\) for all possible \(m\), since the norm equation determines \(m\).

## 3. Scope and actual critical consequences

In balanced hard neighborhoods with \(AB/C\) and \(AC/B\) growing by positive powers, both \(u_2,w_2\) must be nonzero. Indeed \(u_2=0\) forces \(u_1=\pm1\) by \(u^\top H w=1\) and hence \(U_{ab}=r\ll M\), contradicting \(U_{ab}\asymp MAB/C\gg M\). The same applies to \(w\). Outside these conditions the stated theorem applies to the \(P\ne0\) sector only; the zero-coordinate cases need separate treatment.

At the historical T35 scales \(A=T^4,B=C=T^5,M=T^7\), the feasible common-class range has \(r\gg T^3\). The theorem now gives strict power saving for \(r\le T^{4-\delta}\), a **nonvacuous** scale window (unlike the previous \(T^2\) cutoff). At balanced T21 endpoint scales \(A=B=C=T^3,M=T^4\), it gives strict endpoint count for \(r\le T^{2-\delta}\) above the necessary order-\(T\) threshold. The remaining large-minimum and other discriminant/norm sectors are not handled by this argument.

All algebra, representation counting, gcd summation, and recovery were independently cross-checked by the review and coordinating agents. No complete endpoint estimate is asserted.

The general endpoint cutoff from this contribution is \(R\ll M^{1/2}(BC/A^2)^{1/6}\), up to strict power margin, since \(AR^2\le M(ABC)^{1/3}\). Thus in the T35 historical box the stronger **endpoint-level** threshold is \(R\le T^{23/6-\delta}\), whereas \(T^{4-\delta}\) only ensures strict saving over the previous \(T^{12}\) box bound. Both are above the feasibility threshold \(T^3\). 

The [Lean symbolic verification](C3PositiveNormCompletion.lean) proves the determinant-square and positive norm completion algebra for universally quantified integer variables. Both declarations compiled successfully in Lean 4.19.0 (exit 0); the number-theoretic representation count and recovery argument are not formalized there.
