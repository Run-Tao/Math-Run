# A Pell-conic overlap bound for both top-sized other-vertex common edge factors

**Scope.** An unconditional, restricted deletion of actual normalized triples in the hard critical box. This combines the *simultaneous* congruences at the other two vertices into a nondegenerate norm equation, without Fourier estimates. It does not delete a single isolated top near-prime common factor and does not give a new global exponent.

## 1. Statement

Take X=T^35 and fixed dyadic dilations of
\[
(A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3).
\]
As before a<b<c are positive pairwise coprime, h=ak-m>0, t=1+a^2k, s=b+c, Q=ab+ac+bc, with hQ=ts+a. For the symmetric positive edge factors
\[
U_{xy}=kxy-m(x+y)-1
\]
define
\[
g_a=(U_{ab},U_{ac}),\qquad g_b=(U_{ab},U_{bc}),
\qquad g_c=(U_{ac},U_{bc}).
\]
Fix 0<delta<1/3. Outside the already power-sparse sector g_a>=T^{1+delta}, the number of actual tuples for which there are positive witnesses G_b|g_b and G_c|g_c satisfying both G_b,G_c>=T^{5-delta} is
\[
\boxed{O_\varepsilon(T^{10+6\delta+\varepsilon}).}
\tag{1}
\]
In particular this is a strict power saving in the top overlap. The earlier first-edge pruning has cost O_epsilon(T^{12-delta+epsilon}) for this chosen delta, so the union remains strictly smaller than T^12. All inequalities have fixed strict margins at any fixed 0<delta<1/3 and persist on a sufficiently small neighborhood of the hard exponent box.

## 2. Simultaneous congruences and a short quotient

Each incident edge pair at vertex x has common gcd coprime to h_x=kx-m, since its product equals (mx+1)^2+xh_x and (mx+1,h_x)=1. Consequently g_b|c-a and g_c|b-a, by the differences of the incident edge factors. Choose the positive integers ell_b,ell_c and eta,L by
\[
c=a+\ell_b G_b,\quad b=a+\ell_c G_c,
\qquad \eta=(G_b,G_c),\quad L=\operatorname{lcm}(G_b,G_c)=G_bG_c/\eta.
\]
Since G_b and G_c both divide U_bc, and also divide c-a and b-a respectively, L divides both U_bc and k(b-a)(c-a). Their exact difference is notably small:
\[
U_{bc}-k(b-a)(c-a)=h s-t.
\]
Hence there is a positive integer w with
\[
Lw=h s-t.
\tag{2}
\]
Indeed hQ=ts+a gives Q(hs-t)=t(s^2-Q)+a s>0, since s^2-Q=b(b-a)+c(c-a)+bc>0.

The common divisor eta divides both U_ab and U_ac, so eta|g_a. In the sector not already discarded, eta<T^{1+delta}. The two witnesses and the scales give
\[
\ell_b,\ell_c\ll T^\delta,\qquad
L\ge T^{10-2\delta}/\eta,
\qquad
1\le w\ll T^{1+2\delta}\eta.
\tag{3}
\]
The last estimate uses hs-t<=hs=O(T^{11}).

## 3. A fixed-parameter nondegenerate conic

Put S=s-a, J=eta ell_b ell_c. Expanding b=a+ell_c G_c,c=a+ell_b G_b gives
\[
Q=2aS+a^2+JL,\qquad s^2-Q=S^2-JL.
\]
Substitute (2) into hQ=ts+a, multiply by s, and rearrange:
\[
LwQ=t(s^2-Q)+a s.
\]
Consequently the variables S,L satisfy the exact conic
\[
t S^2-2awSL-Jw L^2+aS-(Jt+a^2w)L+a^2=0.
\tag{4}
\]
For fixed a,k,eta,ell_b,ell_c,w, all its coefficients are fixed integers of polynomial height. Here t,J,w are positive.

To count solutions uniformly, define
\[
\begin{split}
D&=4w(a^2w+Jt)>0,\\
Y&=2tS-2awL+a,\\
E&=4[Jt^2+a^2w(t-1)],\\
F&=a^2(1-4t)<0.
\end{split}
\]
Multiplying (4) by 4t and completing the square gives
\[
Y^2=D L^2+E L+F.
\]
A second completion yields
\[
(2D L+E)^2-4D Y^2=E^2-4DF>0.
\tag{5}
\]
The right hand side is nonzero because D>0 and F<0. All variables and coefficients in (5) have polynomial size in X, uniformly on the stated ranges. The original S,L are recovered uniquely from 2D L+E and Y.

## 4. Uniform norm-equation count

Here is a full justification of the subpower bound used for (5). More generally, suppose positive integer D', nonzero integer N and unknown integers u,v all have polynomial size in X, satisfying u^2-D' v^2=N. If D' is a square, the factorization (u-sqrt(D') v)(u+sqrt(D') v)=N gives divisor-many pairs, including signs. If D' is not a square, write D'=d^2 D_0 with D_0>1 squarefree. Pass to the real quadratic field K_0=Q(sqrt(D_0)). The algebraic integer
\[
\alpha=u+d v\sqrt{D_0}
\]
has rational norm N. Its principal integral ideal in the full ring of integers of K_0 has positive ideal norm |N|. For each rational prime power p^e||N there are at most e+1 ways to allocate the ideal norm among the at most two prime ideals over p (and fewer in the inert and ramified cases). Hence the number of possible integral ideals of norm |N| is O(tau(|N|)^2), a bound uniform in the field; no class number estimate or field discriminant estimate is needed.

For each principal ideal, any two generators differ by a unit. Both real absolute values of alpha are bounded above by a fixed power of X because u,v,D' have polynomial size. As their product in absolute value is |N|>=1, both are also bounded below by the inverse of a fixed power of X. The real quadratic unit group has logarithmically separated absolute values: the least positive nontrivial logarithmic step is at least log((1+sqrt(5))/2), since a unit with absolute value >1 has integer trace and norm +1 or -1. This also follows directly from the quadratic equation of a unit (for norm +1 the smallest possibility exceeds this value). Therefore each principal ideal contributes at most O(log X) generators within the indicated archimedean bounds, up to sign. Every generator alpha determines u,v uniquely. This proves the uniform O_epsilon(X^epsilon) count for the norm equation.

Apply this to D'=4D and N=E^2-4DF in (5). It follows that for each fixed parameter tuple (a,k,eta,ell_b,ell_c,w), there are only O_epsilon(X^epsilon) possible integer pairs (S,L).

## 5. Recovery and the final exponent

From such a pair S,L, the two positive integers
\[
x=\ell_b G_b,\quad y=\ell_c G_c
\]
satisfy x+y=S-a and xy=JL, so they are determined up to exchange (at most two choices). Then b,c are determined, h=(t+Lw)/s, and m=ak-h. Conditions of integrality, positivity, primality of the original factors, and coprimality can only remove solutions from this upper bound. There is no assumption that the witnesses are prime, squarefree, exact gcds, or unique.

There are O(AK)=O(T^7) choices for a,k. The two ell's cost O(T^{2delta}). From (3), summing the w-range across eta<T^{1+delta} gives
\[
\sum_{\eta<T^{1+\delta}} O(T^{1+2\delta}\eta)
=O(T^{3+4\delta}).
\]
Multiplying by the uniform norm-equation count proves (1).

The same argument, before specialization of the witness scales, bounds a dyadic pair G_b~G1,G_c~G2 with eta<=E0 by
\[
\ll_\varepsilon X^\varepsilon AK\left(1+\frac{C}{G_1}\right)
\left(1+\frac{B}{G_2}\right)
\left(E_0+\frac{HC E_0^2}{G_1G_2}\right).
\]
For the actual positive witnesses G1≲C,G2≲B, the endpoint terms are harmless. The top regime in (1) is the useful application.

**Consequence with the other-vertex lift-line lemma.** That lemma already sparsifies any medium divisor T^{1+delta}<=G<=T^{5-delta} of either g_b or g_c, and thus reduces each large surviving common factor to a near-prime one of top size. The present norm-equation argument additionally sparsifies the simultaneous top regime, even when each large witness is prime. Only an isolated top near-prime common factor at one of the other vertices may remain. Nothing here bounds that isolated case or the generic small-gcd energy.

## 6. Independently checked strengthening: triple-common edge divisor and improved Pell count

A common divisor \(\eta\) of all three symmetric edges \(U_{ab},U_{ac},U_{bc}\) is coprime to each vertex and to \(h_x=kx-m\) at every vertex \(x\), because the incident product is \(P(x)=(mx+1)^2+xh_x\) and \((mx+1,h_x)=1\). Subtracting incident factors shows \(a\equiv b\equiv c\bmod\eta\). Reducing \(U_{ab}=0\bmod\eta\) gives \(ka^2-2ma-1\equiv0\); reducing the full normalized equation and dividing by the unit \(a\) gives \(ka^2-3ma-3\equiv0\). Subtracting yields \(ma+2\equiv0\), and consequently
\[
t+2=1+a^2k+2\equiv0,\qquad s\equiv2a\pmod{\eta}.
\]
For each fixed \(a,k\), there are divisor-many positive \(\eta\mid t+2\), a nonzero polynomial-height integer. A witness \(\eta\ge T^{\varepsilon_0}\) gives \(O(1+C/\eta)\ll C/\eta\) choices of \(s\), since \(\eta\le O(C)\) in the actual box. Each fixed \(a,k,s\) leaves divisor-many \(h\mid ts+a\), hence \(b,c\) up to exchange. Thus the entire triple-common-edge sector \(\eta\ge T^{\varepsilon_0}\) costs \(O_\varepsilon(T^{12-\varepsilon_0+\varepsilon})\) for fixed \(\varepsilon_0>0\).

In the simultaneous other-vertex top problem, \(\eta=(G_b,G_c)\) is precisely a common divisor of all three edges. After this stronger deletion we may impose \(\eta<T^{\varepsilon_0}\) instead of the earlier threshold \(T^{1+\delta}\). The norm-equation argument above is unchanged, including its uniform count, but the short quotient sum is now
\[
\sum_{\eta<T^{\varepsilon_0}}O(T^{1+2\delta}\eta)
 =O(T^{1+2\delta+2\varepsilon_0}).
\]
Consequently for simultaneous \(G_b,G_c\ge T^{5-\delta}\) the retained count is
\[
\boxed{O_\varepsilon(T^{8+4\delta+2\varepsilon_0+\varepsilon}).}
\]
For every fixed \(0<\delta<1\) choose \(0<\varepsilon_0<2(1-\delta)\) and then sufficiently small divisor-bound exponent. Both the preliminary deletion and this estimate are then strictly below \(T^{12}\). This replaces the narrower \(\delta<1/3\) restriction in the original overlap bound; a single isolated top factor is still not controlled.
