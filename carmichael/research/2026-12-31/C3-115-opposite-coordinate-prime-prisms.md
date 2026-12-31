# C3-115: Opposite-coordinate quadric prisms remove first-power prime witnesses

**Status:** independently AI-reviewed restricted critical-wing estimate, 31 December 2026. This proves strict savings for fixed primal linear, common-gap, prescribed gap, and dual witnesses in a first-power prime band; not a new global \(C_3(X)\) bound.

## 1. Setup

Use actual primitive ordered positive solutions of the complete equation as in [Codex-10](https://github.com/Run-Tao/Math-Run/blob/946cc260c51ae12668a9b6e50d81cde94d8c8241/carmichael/research/codex/C3-Codex-10-nonlinear-mixed-threshold.md):
\[
 kabc=m(ab+bc+ac)+a+b+c,\quad X=T^{35},\quad
 (a,b,c,m,h,k)\asymp(T^4,T^5,T^5,T^7,T^6,T^3).
\]
Put \(h=ak-m,\ t=1+a^2k,\ s=b+c,\ Q=bc+as,\ U=h(a+b)-t,\ V=h(a+c)-t,\ P=UV,\ R(b)=tb^2+ab+a^2\). Then \(hQ=ts+a,\ UQ=R(b),\ sU=hb^2+a\). The usual actual unit conditions and positive polynomial-height divisor projections apply. All dyadic boxes and parameters below have polynomial height in \(T\). Let \(q\) denote a prime in \([T^{99/100},T^{101/100}]\).

We prove a uniform local saving for tuples having any of the following:
- \(q\mid U,\ q\mid L\), for a fixed primitive integral primal form \(L=\lambda b+\mu c\), or its \(V\) analogue. In particular this covers \(q\mid (P,L)\), and \(q\mid g=(U,V)\) via \(L=c-b\).
- \(q\mid D_{\lambda,\mu}=(c-b,\lambda mb+\mu)\), for a fixed primitive pair \(\lambda>0,\mu\), including the special gap \(G=(2mb+1,2mc+1)\) and the content exception \((1,2)\).
- \(q\mid (P,\lambda a+\mu h)\) with primitive fixed \(\lambda\mu\ne0\).

The first two cases use a new opposite-coordinate graph, not the saturated projected \((b,h)\) lattice. Arbitrary nonlinear \(F(B,C)\) is not covered by the primal prism.

## 2. Auxiliary quadric-prism lemma

For fixed base data suppose points inject into integer \((r,z,y)\), \(|r|\ll T^{w_r}, |z|\ll T^{w_z}, |y|\ll T^{w_y}\), on a primitive irreducible integer \(F\) of bidegree exactly \((1,1)\) in the groups \(r\), \((z,y)\), linear in \(z\), with rational graph \(z=J(r,y)/x(r)\), \((J,x)=1\) over \(\mathbb Q[r,y]\) and \(x(r)\ne0\) of polynomial height at points. Assume the scaled Mahler measure of \(F\) is \(\gg T^{\mathcal H}\). Write
\[
 c_0=2\sqrt2/3,\quad
 R_*=\frac{(5/9)w_r+(w_z+w_y)/2-\mathcal H/3}{c_0(7/6)^{3/2}}.
\]
For a fixed \(R_0>R_*\) there is a refinement whose nonpersistent point cost is \(O(T^{2R_0+\sigma})\) for arbitrarily small fixed \(\sigma>0\), and whose persistent points project onto \(O(T^{R_0})\) bounded-degree plane factors of polynomial height, with rational factors sufficient outside bounded conjugate intersections.

Proof of the determinant budget: set \(d=\lfloor 2D/3\rfloor\) and use monomials \(r^i z^j y^k\) with \(0\le i\le d,\ j+k\le D\). Multiplication by \(F\) from the smaller prism \(i\le d-1,\ j+k\le D-1\) gives an integer relation matrix \(B\) of rank \(K=dD(D+1)/2=(1/3)D^3+O(D^2)\). Its full rank persists mod every prime because primitive \(F\) remains nonzero and multiplication is injective in a domain. The quotient rank is \(n=(D+1)(d+(D+2)/2)=(7/6)D^2+O(D)\). For \(n\) independent evaluation rows \(E\), complementary maximal minors are \(\det E_I=\pm\lambda\det B_{I^c}\), with integral nonzero \(\lambda\) by primitivity of relation minors.

For a squarefree product \(M\) of boundedly many refinement primes, restrict to a class of \((r,y)\bmod M\) with denominator \(x\) coprime to \(M\). Taylor expansion in the two integral local coordinates gives divisibility by \(M^{c_0 n^{3/2}+O(n)}\); this follows by summing the least degrees of \(n\) distinct bivariate monomials. For primes \(p\le D,\ p\nmid M\), let \(e_p\) count rows at which \(p\mid x\). Distribute other rows among at most \(p^2\) residue classes and apply the same Taylor argument, obtaining valuation \(\ge c_0(n-e_p)^{3/2}/p-O(n)\). Polynomial height of denominators gives \(\sum_p e_p\log p\ll n\log T\). Splitting at \((\log T)^2\), \(\sum_{p\le D}e_p\log p/p\ll n\log\log(3T)\). The usual prime sums therefore yield
\[
 \log|\lambda|\ge c_0 n^{3/2}(\log M+\log D)
 -O(n^{3/2}\log\log(3T)+nD+n\log M).
\]
The valuation bound passes to \(\lambda\) since at each prime some complementary relation minor is a unit.

Scale the evaluation columns inversely by the appropriate box monomial weights, and relation columns by those weights. Cauchy–Binet with complementary minors bounds \(|\lambda|\) by the quotient of weight products divided by the Gram volume of multiplication by scaled \(F\), times \(\exp O(n\log D+nD)\). This volume is at least \(\operatorname{Mahler}(F_{\rm scaled})^K\): lexicographic Gram–Schmidt of multiplier monomials and torus Parseval/Jensen lower-bound the \(L^2\) norm of each monic Laurent multiplier by its Mahler measure, at least one. The leading differences of sums of monomial exponents in the two prisms are \((5/9)D^3\) for \(r\), \((1/2)D^3\) for each \(z,y\). Consequently
\[
 \log|\lambda|\le [(5/9)w_r+(w_z+w_y)/2-\mathcal H/3]D^3\log T
    +O(D^2\log T+D^3+n\log D).
\]
These inequalities contradict full rank for \(DM\ge T^{R_0}\) with \(D\ge D_0\) large enough and \(D\ll T^{R_0}\). Obtain a polynomial outside the multiplication image using evaluation dependency on a complement to the relation pivot columns. Its graph substitution is nonzero: the kernel of the primitive rational graph is \((F)\), and separate degree additivity in the two groups forces any multiplier inside the original prism into the smaller prism. Clearing \(x\) gives a plane polynomial of degree \(O(D)\).

Take \(J_0\) fixed large, \(\sigma=R_0/J_0\), and a fixed pool of distinct primes \(\asymp T^\sigma\) large enough that each point has \(J_0\) primes avoiding its denominator. Sum over finitely many prime sequences, with \(M_i\) their first \(i\) products; use degrees \(D_i=\max(D_0,\lceil T^{R_0}/M_i\rceil)\). For each point trace an absolutely irreducible leaf factor backwards: if absent from an ancestor, Bezout charges \(O(D_iD_{i-1})\) points to that child class. Summing at most \(M_i^2\) classes and all levels costs \(O(T^{2R_0+\sigma})\). Persistent factors are among \(O(T^{R_0})\) factors of the root polynomial, have bounded degree because they occur at a leaf, and polynomial height for rational factors by bounded-degree factor height. Nonrational conjugates give only bounded rational intersections. For degree at least three, Pila's uniform integer-point theorem ([Astérisque 228 (1995), Theorem A](https://www.numdam.org/article/AST_1995__228__183_0.pdf)) gives \(O_\varepsilon(T^{\max(w_r,w_y)/3+\varepsilon})\) points per factor.

This is the same complementary-minor, Mahler and successive-residue graph mechanism used in [Codex-05](https://github.com/Run-Tao/Math-Run/blob/946cc260c51ae12668a9b6e50d81cde94d8c8241/carmichael/research/codex/C3-Codex-05-global-graph-determinant.md) and the prior R3 determinant, now with the indicated prism weights.

## 3. Persistent lines and conics

In all applications \(x=Ar-C_*\ne0,\ v=\alpha y+\beta=xu\), with \(A,\alpha\ne0\) fixed and polynomial height, \(u\) an integer. A fixed \(x\) fixes \(c\), then actual \(h\) is unique from \(h\equiv(s+a)Q^{-1}\bmod a^2\) and \(H\ll a^2\); \(k\) is unique from the equation. A fixed \(u\) fixes \(U\), then \(h=(t+U)/(a+b)\) and \(a^2 k\equiv-1-U\pmod {a+b}\) determine at most one \(k\) since \(k\ll T^3<a+b\) and \((a^2,a+b)=1\).

Change a rational line or absolutely irreducible conic to coordinates \(x,v\) and clear denominators to an integral polynomial \(\widetilde G\). If \(\widetilde G(0,0)\ne0\), \(x\) divides that nonzero fixed value, giving divisor-many points. For a line through zero either \(x=0\) (excluded) or \(u\) is fixed. For a conic through zero, write \(\widetilde G(x,xu)=x[xP(u)+L_0(u)]\), \(\deg P\le2,\deg L_0\le1\), \(P\not\equiv0\). No common complex root of \(P,L_0\) exists because absolute irreducibility precludes the corresponding line. If \(\deg P\ge1\), \(P(u)\) divides \(L_0(u)\) and therefore the nonzero polynomial-height resultant. Divisor counting yields divisor-many \(u\). If \(P\) is a nonzero constant, the conic is a graph \(y=(c_2r^2+c_1r+c_0)/d_0\) with \(c_2\ne0\), primitive integer coefficients collectively with \(d_0>0\). Modulo \(p^e\Vert d_0\), the numerator roots occupy at most two classes modulo \(p^{\lceil e/2\rceil}\): three classes yield three interpolation denominators of valuations less than \(e\), forcing every coefficient divisible by \(p\). CRT gives divisor-many progressions of step at least \(\sqrt{d_0}\); the inverse image of an interval of length \(O(T^{w_y})\) under the parabola is at most two intervals of length \(O(T^{w_y/2}\sqrt{d_0})\). Thus the low-degree contribution per factor is \(O_\varepsilon(T^{w_y/2+\varepsilon})\), inclusive of divisor-many exceptional points.

## 4. Primal linear forms and common gap

Fix \(L=\lambda b+\mu c\), \(q\mid U,L\). If \(\mu=0\) no such large \(q\) occurs since \((b,U)=1\). Otherwise \(q\nmid\mu ab\) for large \(T\). Define
\[
 C_*=b[\lambda(a+b)-\mu a],\quad \Psi=C_*h+b(\mu-\lambda)t+\mu a=UL.
\]
The equality follows by expansion using \(hQ=ts+a\); hence \(q^2\mid\Psi\). The congruence \(hb^2=-a\bmod q\) fixes \(h\bmod q\), and \(U=0\bmod q\) fixes \(k\bmod q\).

If \(q\mid C_*\), necessarily \(\lambda\) is a unit and \(\mu-\lambda\not\equiv0\bmod q\). Then \(b\equiv a(\mu-\lambda)/\lambda\bmod q\) and \(R(b)=0\bmod q\) fixes \(k\bmod q\) from
\(t(\mu-\lambda)^2+\lambda(\mu-\lambda)+\lambda^2=0\bmod q\).
In dyadic \(q\asymp T^\alpha\), enumerating \(a,q\), the \(K/q\) choices of \(k\), \(C/q\) of \(b\), and divisor-many completions costs \(O_\varepsilon(T^{12-\alpha+\varepsilon})\), hence at most \(T^{11.01+\varepsilon}\). Remove this branch.

Fix \((a,b,q)\). Write \(k=k_0+qy,\ h=h_0+q\ell y+q^2z,\ L=qr\), \(k_0\in[0,q)\), \(h_0\in[0,q^2)\) satisfying \(\Psi(h_0,k_0)\equiv0\bmod q^2\), and choose \(\ell\bmod q\) so \(C_*\ell+b(\mu-\lambda)a^2\equiv0\bmod q\). With \(t_0=1+a^2k_0\) let \(u_0=((a+b)h_0-t_0)/q,\ u_y=(a+b)\ell-a^2,\ A=q(a+b), C_y=(C_*\ell+b(\mu-\lambda)a^2)/q,C_0=\Psi(h_0,k_0)/q^2\). The exact primitive quadric is
\[
 F=r(u_0+u_y y+A z)-C_* z-C_y y-C_0.
\]
Content one follows from \((A,u_y)\mid q,\ q\nmid C_*\). Its graph denominator \(x=Ar-C_*=\mu Q\), and \(xu=\mu R(b)/q\) with \(u=U/q\) and
\[
 \alpha=\mu a^2b^2,\qquad\beta=\mu R(b;k_0)/q.
\]
The graph numerator is nonzero at \(x=0\) as its \(y\)-coefficient is \(\alpha/A\ne0\); this proves the required coprimality and irreducibility. The sign of \(L,\mu\) is irrelevant.

Use \(w_r=4.01,w_z=4.02,w_y=2.01,\mathcal H=14\); the scaled \(u_yry\)-coefficient has size \(\gg T^{14}\) since \(|u_y|\asymp a^2\), and primitive fixed-degree coefficient–Mahler comparison gives the claimed lower height. Net excess \(1037/1800\) has ratio squared \((1037/1000)^2(75/343)<1/4\), hence \(R_0=1/2\). The per-base dominant persistent bound is \(T^{1/2+4.01/3+\varepsilon}\), and nonpersistent and low-degree bounds are smaller. There are at most \(T^{10.01}\) bases. Hence this entire sector costs \(O_\varepsilon(T^{11.846667+\varepsilon})\), including the exceptional branch. It covers \(g\) by \(c-b\) and the \(V\) analog by exchange.

## 5. Gap-prime branches

For \(q\mid D_{\lambda,\mu}=(c-b,\lambda mb+\mu)\) and \(q\nmid a\), coprimality forces \(b,\lambda\) units, \(m=-\mu/(\lambda b)\), \(h=2/b+a(1-2\mu/\lambda)/b^2\bmod q\). Thus \(k,h\) fixed mod \(q\). Set \(h=h_0+qz,\ k=k_0+qy,\ c=b+qr\), with canonical residues, and \(B_0=b(b+2a), A=q(a+b),t_0=1+a^2k_0,U_0=(a+b)h_0-t_0, C_0=(2bt_0+a-h_0B_0)/q\). Expanding \(hQ=ts+a\) gives
\[
 F=r(U_0+Az-a^2qy)+B_0 z-2a^2 b y-C_0=0.
\]
If \(q\mid B_0\), then \(b=-2a\bmod q\) and \(q\mid Q,N\) imply \(q\mid4t-1\). Fixing \(a,k\), divisor-many \(q\), one class of \(b\), and divisor-many completions gives \(T^{11.01+\varepsilon}\). Otherwise content one follows from \((A,a^2q)=q\), \(q\nmid B_0\). The graph denominator \(x=Q\), and \(x u=R(b;k_0)+a^2b^2q y\) with \(u=U\); irreducibility follows at \(x=0\) as above. Use weights \(4.01,5.01,2.01,\mathcal H=15\) from the \(Azr\) scaled coefficient. Net excess \(166/225\) gives \(R_*^2=(166/225)^2(243/343)<25/64\) (integer comparison \(428550912<434109375\)), so \(R_0=5/8\). Total \(T^{10.01+5/8+4.01/3+\varepsilon}=T^{12-17/600+\varepsilon}\).

If \(q\mid a\), the actual congruences imply \(hb=2,\ m=-h\bmod q\), so \(\mu=2\lambda\bmod q\); for large \(q\) this is possible only for the primitive pair \((1,2)\). Choose \(h=h_0+qz,\ k=y,\ c=b+qr\); \(h_0 b=2\bmod q\). Put \(U_0=(a+b)h_0-1,\ A=q(a+b), B_0=b(b+2a), C_0=(2b+a-h_0B_0)/q\). The exact quadric becomes
\[
 F=r(U_0+Az-a^2 y)+B_0 z-(2b a^2/q)y-C_0.
\]
Here \((A,a^2)=q\), \(q\nmid B_0\) since \(q\nmid b\), so it is primitive; graph denominator \(Q\), \(Qu=R(b;k)\) with \(u=U\) gives the same irreducibility and low-degree argument. Weights \(4.01,5.01,3,\mathcal H=15\) have excess \(11/9+(5/9+1/2)/100\); \(R_*<9/8\). There are \(O_\varepsilon(T^{9+\varepsilon})\) bases since \(q\mid a\). The persistent line/conic bound \(T^{9/8+3/2+\varepsilon}\), high-degree bound \(T^{9/8+4.01/3+\varepsilon}\), and nonpersistent \(T^{9/4+\sigma}\) yield total at most \(T^{11.625+\varepsilon}\) for sufficiently small \(\sigma\). This exceptional content branch is necessary to cover the whole fixed gap family.

## 6. Dual primes

For primitive fixed \(\lambda\mu\ne0,\ q\mid(P,\lambda a+\mu h)\), choose \(q\mid U\) or \(V\). In the first case \(hb^2=-a\bmod q\), so \(\lambda b^2=\mu\bmod q\), with at most two \(b\) residues for sufficiently large \(q\). The equation \(R(b)=0\bmod q\) fixes \(k\) modulo \(q\) since \(a^2b^2\) is a unit. Enumerate \(a,q,b,k\) as in §4 and complete by divisors. This costs \(T^{11.01+\varepsilon}\), and the other edge is symmetric.

## 7. Consequence for fixed linear mixed products

For a fixed finite primal family of distinct nonproportional primitive forms \(L_i\) with nonzero diagonal \(L_i(B,B)\), fixed gap tests \(D_i\) as above, and fixed dual forms \(M_j=\lambda_j a+\mu_j h\) with primitive nonzero coefficients, let
\[
 \mathcal L=\prod_i(P,L_i(b,c))\;g\;\prod_i D_i\;\prod_j(P,M_j).
\]
For every fixed \(\eta>0\) the sector \(\mathcal L\ge T^\eta\) is power sparse. Indeed C3-112 applies with squarefree \(F=\prod_iL_i\) (the bounded common factors of distinct forms on primitive \((b,c)\) can be absorbed). First remove \(\mathcal L\ge T^{1+\eta_0}\) with fixed \(\eta_0<.005\). Then use C3-112's medium-divisor deletion on each edge gcd, \(g\), each gap factor and C3-104 on the dual factors. Take \(\sigma<.005\) sufficiently small in terms of \(\eta\) and the number of factors. Any retained factor \(\ge T^\sigma\) would have a prime \(>T^{1-\sigma}\), otherwise either a medium prime or a product crossing \(T^\sigma\) yields a medium divisor in \([T^\sigma,T^{1-\sigma}]\). Such a prime divides \(\mathcal L<T^{1+\eta_0}\), hence lies in the band pruned in §§4–6. Contradiction. Finally \((UV,L_i)\le(U,L_i)(V,L_i)\); choosing \(\sigma\) small enough gives \(\mathcal L<T^\eta\). All deletions are finite unions with fixed positive savings, stable in a sufficiently small open neighborhood by strict exponent margins.

The result covers fixed linear tests and fixed gap lists, not arbitrary nonlinear \(F\) for composite \(a\). It does not prove smallness of the generic energy for tuples with small witnesses, nor a new global \(C_3(X)\) exponent. Analytic parts have received independent AI review; no full analytic Lean proof is claimed.
