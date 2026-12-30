# C3-97 — Composite low-class fourth moments and pruning

**Status.** Independently cross-checked extension of the same-low-class moment bound to composite \(a\), and to classes modulo sufficiently large divisors of \(a\). It controls restricted same-class fibres, not the full cross-class fourth moment or a new global exponent.

At the critical scale \(a\asymp A,\ b,c,s=b+c\asymp C=A^{5/4},\ h\asymp A^{3/2},\ k\ll K=A^{3/4}\), with \((a,bc)=1,(b,c)=1\), put
\[
Q=b(s-b)+as,\qquad hQ=(1+a^2k)s+a.
\]
Let \(t\) be the largest divisor of \(s\) coprime to \(a\). Define \(h_t=[-a\bar b^2]_t\) (zero if \(t=1\)), \(f=[(s+a)\bar Q]_{a^2}\) and \(z_s(b)=(f-h_t)\bar t\bmod a^2\). Brackets indicate canonical integer residues and inverses are modulo the indicated moduli.
Actual conditions imply \(h=h_t+tj\), \(j\equiv z_s(b)\bmod a^2\); since \(H<a^2\), at most one actual \(h\) per \((s,b)\) is possible, then unique \(k\). This uses \(t\mid hb^2+a\) as a relaxation of \(s\mid hb^2+a\) when \((a,s)>1\).

Let \(\mathcal R(q)=q/\operatorname{rad}(q)\). For any \(r\mid a\), \(L=C/r\) with \(L^2=o(r)\), define \(n_{s,z,b_0}(r)\) as the number of admissible \(b\equiv b_0\bmod r\) with \(z_s(b)=z\) in the box. Uniformly,
\[
\boxed{\sum_{s,z,b_0}n_{s,z,b_0}(r)^4
 \ll_\varepsilon X^\varepsilon C(C+\mathcal R(r)L^4)}
\tag{1}
\]
and the number of pairs \((s,b)\) in fibres of size at least \(Y>1\) is
\[
\boxed{\ll_\varepsilon X^\varepsilon C L^3\mathcal R(r)/Y^2.}
\tag{2}
\]

## Proof

Two points in the same fibre have \(b_2-b_1=rd\). Equality of \(z\) gives \(h_t(b_2)-h_t(b_1)\equiv f(b_2)-f(b_1)\bmod a^2\), hence modulo \(r^2\).
Taylor expansion of the rational function with unit denominator modulo \(r^2\), using \(a\equiv0\bmod r\), gives the difference \(rd A_s(b_0)\), where
\[
A_s(X)=-s(s-2X)/[X^2(s-X)^2].
\]
Thus \(h_t(b_2)-h_t(b_1)=re\), \(|d|,|e|\ll L\), and \(e\equiv A_s(b_0)d\bmod r\). The determinant of any two difference vectors from a common point is divisible by \(r\) and \(O(L^2)=o(r)\), hence zero.
Every nonsingleton fibre lies on an integer affine line with primitive direction \((d_*,e_*)\), \(d_*\ne0\), height \(D=\max(|d_*|,|e_*|)\).
Parameterize from a fixed point by integer multiples of that direction. Let \(G\) be the gcd of these integer parameters, \(g=(G,r)\). Bézout gives \(e_*\equiv A_s(b_0)d_*\bmod m\), where \(m=r/g\). Primitivity implies \(d_*\) is a unit modulo \(m\). All parameter differences are multiples of \(g\); a nonsingleton forces \(Dg\ll L\), so the multiplicity is \(O(L/(Dg))\).

For a fixed direction and \(g\), the low residues obey \(A_s=e_*/d_*\bmod m\). At an odd prime \(\ell\mid m,\ell\nmid s\), clearing denominators gives a nonzero polynomial of degree at most four (nonzero slope gives a nonzero quartic term; zero slope gives a nonzero linear term). At \(\ell=2\), \(s\) odd leaves no admissible \(b_0\) since both \(b,c\) must be units. At primes dividing \(s\) use the trivial \(\ell\) roots. Trivial prime-power lifts and CRT give at most
\[
4^{\omega(m)}\mathcal R(m)\operatorname{rad}((m,s))
\]
roots modulo \(m\). Each lifts \(g\) times to modulo \(r\); there are therefore \(O_\varepsilon(X^\varepsilon g\mathcal R(r)(r,s))\) low classes.

For a fixed one of these classes, total possible \(b\) is \(O(L)\), and \(\sum_z n^4\) over fibres of the specified direction and \(g\) is \(O(L^4/(D^3g^3))\). Multiplying by the low-class count and summing \(O(D^2)\) directions per dyadic height shell gives
\[
\ll_\varepsilon X^\varepsilon\mathcal R(r)(r,s)L^4
          \sum_{D\ {\rm dyadic}}D^{-1}\sum_{g\mid r}g^{-2}.
\]
Singletons cost \(O(C)\). Summing over \(s\), use \(\sum_{s\asymp C}(r,s)\ll C\tau(r)\) since \(C\ge r\). This proves (1).
For fibres of size at least \(Y\), \(Dg\ll L/Y\). The number of directions for fixed \(g\) is \(O((L/(Yg))^2)\), and is zero when the permitted height is too small. Multiply the low-class count by \(O(L)\) points per class, then sum over \(s,g\) using \(\sum_{g\mid r}1/g\ll_\varepsilon X^\varepsilon\). This proves (2).

## Consequences and exact limits

Remove \(a\) whose largest squarepart root \(d=\prod_\ell\ell^{\lfloor v_\ell(a)/2\rfloor}\) is at least \(A^\eta\). Their number is \(O(A^{1-\eta})\) by summing multiples of \(d^2\); each actual \(a\)-fibre has at most \(O_\varepsilon(X^\varepsilon KC)\) tuples by fixing \(a,k,s\) and then counting divisor-many \(h\mid ts+a\) (with \(t\) here the original \(1+a^2k\)), and recovering \(b,c\) from sum and product. This gives a strict actual-sector saving. For the remaining \(a\), \(\mathcal R(a)\le d^2<A^{2\eta}\).

For \(r=a\), (1) gives \(O_\varepsilon(X^\varepsilon A^{5/2})\) when \(\eta\le1/8\). High fibres with \(Y=A^\delta,\ \delta>\eta\) cost at most \(X^\varepsilon A^{2+2\eta-2\delta}\) per \(a\), and globally \(T^{12-8(\delta-\eta)+\varepsilon}\), after relabeling \(\varepsilon\), at \(X=T^{35},A=T^4\).

For \(r\ge A^{5/6+\xi}\), fixed \(\xi>0\), (1) gives per \(a\)
\[
O_\varepsilon(X^\varepsilon(A^{5/2}+A^{35/12+2\eta-4\xi})),
\]
below \(A^{7/2}\) for fixed sufficiently small \(\eta\); summing over divisors is harmless. This controls quadruples **all four** of whose \(b\)'s are equal modulo such a divisor \(r\), including potentially different classes modulo \(a\); it does not bound a quadruple with only one pair congruent. The high-fibre mass at \(r\asymp A^{5/6+\xi}\) is bounded by \(X^\varepsilon A^{5/2-3\xi+2\eta}/Y^2\), requiring \(Y\ge A^{1/4-1.5\xi+\eta+\delta_0}\) for a fixed \(\delta_0>0\) to save a power relative to \(A^2\). Arbitrarily tiny positive thresholds suffice only at scales sufficiently close to \(r=a\), with the squarepart parameter chosen appropriately.

Generic independent-low collisions remain untreated. The stated moments refer to the relaxed prime-to-\(a\) CRT map, not an unproved identity with the full integer carry on all its fibres.
