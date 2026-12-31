# C3-116: Nonlinear residue-root lifting removes the remaining first-power witness barrier

**Status:** independently AI-reviewed restricted theorem, 31 December 2026. Extends [C3-115](C3-115-opposite-coordinate-prime-prisms.md) from fixed linear primal forms to arbitrary bounded-degree polynomial-height primal tests. No new global \(C_3(X)\) exponent.

## Theorem and scope

Use the actual complete-equation critical box and notation of [C3-112](C3-112-nonlinear-mixed-first-power.md), with \(X=T^{35}\), \(a,b,c,h,k\asymp T^4,T^5,T^5,T^6,T^3\). Let \(F(B,C)\) be a nonzero integral polynomial of fixed bounded degree and height \(\le T^{C_0}\), fixed for the whole box, possibly varying with the box. Assume only these hypotheses for the first-power prime lemma.

Then the tuples for which some prime \(q\in[T^{.99},T^{1.01}]\) divides both \(U\) and \(F(b,c)\) are strictly power sparse. The same holds for \(V\) by exchanging \(b,c\). All \(a\), prime or composite, are covered; there is no factorization requirement on \(a\). In particular, imposing the additional hypotheses that \(F\) is squarefree over \(\mathbb Q[B,C]\) and \(F(B,B)\not\equiv0\), the following mixed result follows for every fixed \(\eta>0\):
\[
 \#\{ (P,F(b,c))\,g\,\prod_i D_i\,R_D \ge T^\eta\}
 \ll_\varepsilon T^{12-c_\eta+\varepsilon},\qquad c_\eta>0,
\]
where the fixed primitive gap and dual families are exactly as in C3-112. The saving is qualitative and persists in a sufficiently small fixed open neighborhood. The arbitrary prescribed \(F\) need not factor into linear forms. This statement only removes tuples with the indicated fixed witnesses; it does not control the remaining generic collision energy.

## 1. Reduction to a simple graph

Write \(s=b+c,\ Q=(a+b)c+ab,\ t=1+a^2k,\ U=(a+b)h-t,\ V=(a+c)h-t\). The actual relation is \(hQ=ts+a\), with \(UQ=R(b;k)=tb^2+ab+a^2\) and \(sU=hb^2+a\). If \(q\mid U\), the unit conditions imply \(q\nmid ab\), \(h=-ab^{-2}\bmod q\), and then \(k\bmod q\) is fixed by \(R(b;k)=0\bmod q\). These facts require no primality of \(a\).

First remove the following branches, with a uniform \(O_\varepsilon(T^{11.01+\varepsilon})\) count (up to dyadic factors):

* If \(F\equiv0\bmod q\) as a polynomial, \(q\) divides the nonzero integer content of \(F\), which has polynomial height. There are divisor-many such primes per fixed box. Fix \(a,b\); the one \(k\) class modulo \(q\) gives \(O(K/q)\) choices and each fixed \(a,b,k\) gives divisor-many completions by the positive identity. Total \(O_\varepsilon(T^{12}/q)\) as claimed, with polynomial-height divisor losses.
* Otherwise select a coefficient polynomial of \(F(B,C)\) in \(C\) which is nonzero modulo \(q\). The values of \(b\) for which \(F(b,C)\equiv0\bmod q\) occupy at most boundedly many classes modulo \(q\), by this coefficient. Enumerating \(a,q\) in a dyad \(q\asymp T^\alpha\), \(b,k\) each in \(O(C/q),O(K/q)\) lifts, then divisor-many completions, again costs \(O_\varepsilon(T^{12-\alpha+\varepsilon})\).
* In the remaining branch, for fixed \(a,b,q\), choose a root \(c_0\bmod q\) of \(F(b,C)\) in \([0,q)\); there are boundedly many choices even for nonsimple roots. Put \(B_0=ab+(a+b)c_0\), \(s_0=b+c_0\). If \(q\mid B_0\), then \(q\nmid a+b\) (otherwise \(B_0=ab\) nonzero), and \(c_0=-ab/(a+b)\bmod q\). The nonzero polynomial
\[
 J_q(a,b)=(a+b)^D F(b,-ab/(a+b)),\quad D\ge\deg_C F,
\]
has bounded degree and is nonzero over \(\mathbb F_q\) because the rational substitution is birational, with inverse \(a=-bc/(b+c)\). Since \(F\not\equiv0\bmod q\), this does not require fixed coefficients independent of \(T\). There are \(O_D(q)\) pairs \((a,b)\bmod q\) on its zero set (elementary polynomial root counting over the finite field). With \(a,b\) lifting these residue pairs and \(k\) fixed modulo \(q\), there are \(O_\varepsilon(A C K/q^2)\) completions per \(q\); summing \(q\asymp T^\alpha\) costs \(O_\varepsilon(T^{12-\alpha+\varepsilon})\). Here \(A\asymp T^4,C\asymp T^5,K\asymp T^3\) are physical lengths.

For remaining tuples \(q\nmid B_0\). The exact identity
\[
 (c-c_0)U=s_0t+a-B_0h
\]
shows that its right side is divisible by \(q^2\). This is the crucial new lift: prescribing just a root of the nonlinear test modulo \(q\) gives the same quadratic structure as a fixed linear condition.

Fix \(a,b,q,c_0\). Write \(k=k_0+qy,\ c=c_0+qr,\ h=h_0+q\ell y+q^2z\), where \(k_0\) is the fixed class mod \(q\), \(t_0=1+a^2k_0\), choose \(h_0\in[0,q^2)\) with \(s_0 t_0+a-B_0h_0=0\bmod q^2\), and \(\ell\in[0,q)\) with \(B_0\ell=a^2s_0\bmod q\). These are possible because \(B_0\) is a unit. The reduction of this chosen \(h_0\bmod q\) agrees with the known class of \(h\) by the exact identity on any actual tuple.

Let
\[
 A_0=q(a+b),\quad u_0=((a+b)h_0-t_0)/q,\quad u_y=(a+b)\ell-a^2,
\]
\[
 C_0'=(s_0t_0+a-B_0h_0)/q^2,\quad C_y=(a^2s_0-B_0\ell)/q.
\]
Then \(u=U/q=u_0+u_y y+A_0 z\) and the exact quadric is
\[
 F_*=r(u_0+u_y y+A_0z)+B_0z-C_y y-C_0'=0.
\]
It is primitive because \((A_0,u_y)\mid q\) and \(q\nmid B_0\). Its graph denominator \(x=A_0r+B_0=Q\) is nonzero. The quadratic identity becomes \(xu=R(b;k)/q\), an affine linear function of \(y\) with nonzero coefficient \(a^2b^2\). Thus at \(x=0\) the graph numerator is not identically zero, yielding coprimality with \(x\) and irreducibility. All lift coefficients have polynomial height regardless of the coefficients of the original polynomial \(F\).

## 2. Apply the reviewed prism and low-curve estimates

The weights and height are exactly C3-115 §4: \((w_r,w_z,w_y)=(4.01,4.02,2.01)\), scaled Mahler height exponent \(14\), since \(|u_y|\asymp a^2\). The graph lemma and low-degree analysis apply with \(x=Q,\ u=U/q,\ xu=\alpha y+\beta\); fixed \(x\) fixes \(c\), fixed \(u\) fixes \(U\), and the same complete equations yield at most one actual lift as in C3-115 §3. Taking \(R_0=1/2\) is valid by the strict squared-ratio certificate there. The per-base bound is dominated by \(T^{1/2+4.01/3+\varepsilon}\). There are \(O(T^{10.01})\) bases \(a,b,q\) and boundedly many \(c_0\) per base. Total \(O_\varepsilon(T^{11.846667+\varepsilon})\), including the exceptional deletions. This proves the first-power prime lemma for arbitrary fixed-box \(F\). The symmetric statement follows by swapping \(b,c\).

## 3. Mixed product now subpower for nonlinear F

Assume the additional C3-112 conditions: \(F\) squarefree and its diagonal nonzero, with fixed finite primitive gap and dual test families. Put
\[
 \mathcal L=(P,F(b,c))g\prod_iD_i R_D.
\]
Delete \(\mathcal L\ge T^{1+\eta_0}\) by C3-112, \(\eta_0<.005\). Then remove every medium divisor in \([T^\sigma,T^{1-\sigma}]\) from the factors \((U,F),(V,F),g,D_i\) by C3-112, with \(\sigma>0\) sufficiently small. Use C3-104 to delete each large fixed dual gcd, as in C3-112/C3-115. Every retained factor of size at least \(T^\sigma\) must have a prime \(q>T^{1-\sigma}\): otherwise a prime or the first product of small primes crossing \(T^\sigma\) would be a medium divisor. Since the factor divides \(\mathcal L<T^{1+\eta_0}\), choosing \(\sigma<.005\) forces \(q\in[T^{.99},T^{1.01}]\). The new nonlinear lemma deletes such primes for the two edge gcds, and C3-115 deletes them for \(g,D_i\), including the exceptional \((1,2)\) branch. Contradiction. Primewise \((P,F)\le(U,F)(V,F)\); thus the entire mixed product is \(<T^\eta\) by choosing \(\sigma\) small enough in terms of the finite family cardinalities and \(\eta\). All deleted sets are finite unions of previously reviewed strict-power sectors.

The remaining tuples have small prescribed witnesses; no statement about their generic energy or the global endpoint follows. This improves C3-112's nonlinear first-power mixed threshold to an arbitrary fixed positive power. No external human review or full analytic Lean formalization is claimed.
