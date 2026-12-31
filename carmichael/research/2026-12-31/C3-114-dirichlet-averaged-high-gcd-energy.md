# C3-114: Dirichlet averaging of generic high-gcd CRT carry correlations

**Status:** independently AI-reviewed restricted energy estimate, 31 December 2026. No factorability hypothesis, no change to the global \(C_3\) candidate exponent.

## Setup and theorem

Let \(a\asymp A\) range over positive integers, \(C=A^{5/4}\), and physical \(b,c,s=b+c\asymp C\), with pairwise coprimality. Retain \((a,s)\le A^\gamma\) and \(R(s)=s/\operatorname{rad}(s)\le A^\rho\), for fixed small \(\gamma,\rho>0\), \(\gamma+\rho<2\). Let \(t=s_\perp\) be the largest divisor of \(s\) coprime to \(a\) and \(w=s/t\), so \(w\le (a,s)R(s)\le W=A^{\gamma+\rho}\). The exact CRT chart used in Antigravity R4 is
\[
 D=bc,\quad B_s(b)=[b^{-2}]_t,\quad H=[-a b^{-2}]_t,\quad Q=D+as,\quad
 F=[(s+a)Q^{-1}]_{a^2t}=H+t z_s(b),
\]
where brackets indicate canonical nonnegative residues (take \(H=B_s=0\) at \(t=1\)). These inverses exist by pairwise coprimality. Define
\[
 S_s(u)=\sum_b^* e_{a^2}(u z_s(b)),\qquad N_1(a)=\sum_s\#\{\text{admissible }b\},
\]
for any retained physical sets at these scales. Let \(P_{\rm low}(a)\) count ordered pairs of retained entries \((s,b),(s',b')\), across all \(s,s'\) at fixed \(a\), with \(z_s(b)=z_{s'}(b')\pmod a\). Then
\[
 \sum_{a\asymp A}P_{\rm low}(a)\ll_\varepsilon A^{11/2+\varepsilon}+A^{7/2+\gamma+\rho+\varepsilon}. \tag{1}
\]
In particular
\[
 \sum_{a\asymp A} E_{\rm slice}(a)
 \ll_\varepsilon A^{9/2+\varepsilon}+A^{5/2+\gamma+\rho+\varepsilon},\quad
 E_{\rm slice}(a)=a^{-2}\sum_{\substack{u_1\bmod a\\u_1\ne0}}\left|\sum_s S_s(au_1)\right|^2. \tag{2}
\]
This is a strict power saving for the globally averaged nonzero \(a\)-divisible frequency slice of the cross-\(s\) relaxed energy, including arbitrary composite or rough \(a,t\).

## Proof

Set \(z_1=[z_s(b)]_a\). The canonical projection of \(F\) modulo \(at\) is exactly \(H+t z_1\) with \(0\le H<t\), \(0\le z_1<a\). CRT gives
\[
 \frac{H+t z_1}{at}\equiv \frac{[wD^{-1}]_a}{a}-\frac{B_s(b)}t\pmod1.
\]
Indeed \(F\bmod a=sD^{-1}\) and \(F\bmod t=-ab^{-2}\); the CRT components divide by \(a\) and \(t\), multiplying by the corresponding reciprocal of the other modulus.

For an ordered pair with \(z_1=z_1'\) the two canonical fractions differ by less than \(1/a\). If \(D'=b'c'\), this implies existence of an integer \(r\) (residue-numerator difference adjusted by a multiple of \(a\)) with
\[
 |r-a\zeta|<1,\quad a\mid rDD'-\Delta,\quad
 \zeta=\frac{B_s(b)}t-\frac{B_{s'}(b')}{t'},\quad \Delta=wD'-w'D. \tag{3}
\]
All modular inverses used here exist, also for composite \(a\). The circle wrap is absorbed into the integer \(r\).

Fix \((b,c,b',c')\) in the containing intervals. Group potential \(a\)'s according to the divisors \(w\mid s,w'\mid s'\) that they induce, divisor-many groups; \(t,t',\zeta,\Delta\) are fixed within a group, although \(s_\perp\) originally depends on \(a\). Dirichlet approximation supplies integers \(v,u\) with \(1\le v\le\lceil\sqrt A\rceil\), \(|v\zeta-u|\le1/\lceil\sqrt A\rceil\). For each colliding \(a\), put \(n=vr-au\). Then \(n\) is integral, \(|n|\ll\sqrt A\), and
\[
 a\mid J_n=nDD'-v\Delta. \tag{4}
\]
If \(\Delta\ne0\), \(J_n\ne0\): otherwise \(|n|=v|w/D-w'/D'|\ll A^{-2+\gamma+\rho}<1\), forcing \(n=0\) and \(\Delta=0\). Every nonzero \(J_n\) has polynomial height in \(A\) (at most \(O(A^{11/2}+A^{3+\gamma+\rho})\)), hence has \(O_\varepsilon(A^\varepsilon)\) positive divisors. Thus the \(O(\sqrt A)\) possible integers \(n\) permit only \(O_\varepsilon(A^{1/2+\varepsilon})\) choices of \(a\) per nonexceptional group. There are \(O_\varepsilon(C^4A^\varepsilon)=O_\varepsilon(A^{5+\varepsilon})\) groups including the divisor choices \(w,w'\). Their contribution is the first term of (1).

For \(\Delta=0\), choose \(b,c\) in \(O(C^2)\) ways, \(w\mid s\) in divisor-many ways, and \(w'\le W\) in at most \(W\) ways. Then \(D'=Dw'/w\) is fixed, and if integral permits only divisor-many \(b',c'\). Thus there are \(O_\varepsilon(A^{5/2+\gamma+\rho+\varepsilon})\) exceptional groups. Allowing all \(O(A)\) choices of \(a\) gives the second term of (1). No count was lost by grouping; the actual \(w,w'\) are uniquely determined by \(a,s,s'\).

Finally exact orthogonality gives
\[
 E_{\rm slice}(a)=a^{-1}P_{\rm low}(a)-a^{-2}N_1(a)^2\le a^{-1}P_{\rm low}(a).
\]
Summing over \(a\asymp A\) proves (2).

## High conductor gcd corollary

For a divisor \(d\mid a\), orthogonality on the subgroup of frequencies \(d\mid u\) gives
\[
 a^{-2}\sum_{\substack{u\bmod a^2\\d\mid u}}\left|\sum_s S_s(u)\right|^2
 = d^{-1}\#\{z_s(b)\equiv z_{s'}(b')\pmod {a^2/d}\}\le d^{-1}P_{\rm low}(a).
\]
The last inequality holds since \(a\mid a^2/d\). For any fixed \(\theta>3/4\), sum this over divisor-many \(d\mid a,\ d\ge A^\theta\); it covers all nonzero frequencies with \((u,a)\ge A^\theta\) (including zero in intermediate estimates is harmless). Equations (1)–(2) give the bound
\[
 \sum_{a\asymp A} E_{\rm cross}((u,a)\ge A^\theta;\ a)
 \ll_\varepsilon A^{11/2-\theta+\varepsilon}
       +A^{7/2+\gamma+\rho-\theta+\varepsilon}.
\]
For fixed sufficiently small losses this is strictly below the \(A^{19/4}\) averaged energy target, e.g. \(\theta=3/4+\xi\) gives \(A^{19/4-\xi+\varepsilon}\). The stronger target with additional small parameter losses requires a margin larger than those losses.

## Scope

The argument uses exact CRT arithmetic and elementary Dirichlet approximation, not a probabilistic phase assumption. It supersedes the need to assume factorability of \(s_\perp\) for this averaged high-gcd slice, but is not a uniform bound for separate \(a\)'s. Coprime-frequency and other lower-gcd components of the full energy remain open. No global improvement of \(C_3(X)\) or full analytic Lean formalization is claimed.
