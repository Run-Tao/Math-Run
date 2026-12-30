# Dot-C3-45 — Quantitative localization of the new wing and a carry-energy criterion

30 December 2026. Independently reviewed algebraic localization and exact conditional local criterion. The new unrestricted proof candidate remains \(12/35\).

## 1. Quantitative concentration below 12/35

Use C3-38/40 notation \(Y=\alpha+\beta+\gamma+3\mu\le1\), \(B_1=\beta+\mu,\ F=\gamma+\mu,\ E=(\alpha-3\beta+5\mu)/2,\ R=(2F+E)/3,\ L_1=3\alpha,\ L_2=\alpha+2F/3,\ V=\alpha+(\beta+\gamma+2\mu)/3,\ N=(9\alpha+5F)/8\). Put \(z_0=12/35\), \(z=z_0-\epsilon\) with \(302/881\le z\le z_0\). C3-40 rechecks the necessary lattice margins throughout this range. The large-gcd term has a strict gap and the rank term is at most \(N\) on \(F\ge3\alpha\); on \(F\le3\alpha\) one uses the old lattice estimate \(L_2\le L_1\).

If a box is not already controlled at \(z\), then on the respective surviving branches its upper-bound exponents \(B_1,R,L_1\) or \(B_1,R,V\), or \(B_1,L_2,F\) in the raw branch \(E\ge F\), or \(B_1,R,N\) in the dense branch, are all at least \(z\). The unique critical point at equality is
\[
(\alpha_0,\beta_0,\gamma_0,\mu_0)=(4,5,5,7)/35.
\]
We show that each coordinate is within \(300\epsilon\) of its value there.

For the dense \(N\) branch put \(d=1-Y,\ x=B_1-z,\ r=R-z,\ n=N-z\). All are nonnegative. Exact inversion of the linear forms gives
\[
\begin{aligned}
\alpha&=-40Y+55B_1+30R+32N,\\
\beta&=31Y-42B_1-24R-24N,\\
\gamma&=103Y-142B_1-78R-80N,\\
\mu&=-31Y+43B_1+24R+24N .
\end{aligned}
\]
The order constraint \(\gamma-\beta\ge0\) implies \(72d+100x+54r+56n\le210\epsilon\). Substitution and the ratios of nonnegative slack coefficients give the intervals
\[
\alpha-\alpha_0\in[-117,3]\epsilon,\quad
\beta-\beta_0\in[-10/3,90]\epsilon,\quad
\gamma-\gamma_0\in[-10/3,300]\epsilon,\quad
\mu-\mu_0\in[-91,7/3]\epsilon .
\]

For the \(L_1\) branch let \(\ell_1=L_1-z,\ g=\gamma-\beta\). Its exact dual in C3-27 gives \(24d+45x+7\ell_1+18r+12g=70\epsilon\). Use the inverse formulas \(\alpha=L_1/3,\ \mu=Y-\alpha-2B_1-g,\ \beta=B_1-\mu,\ \gamma=\beta+g\). The coordinate deviations have absolute value at most \(25\epsilon/3\). For \(V\) instead use the slack identity \(24d+31x+21(V-z)+18r+5g=70\epsilon\), inversion \(\alpha=V-(2B_1+g)/3,\ \mu=Y-\alpha-2B_1-g\), and bound the coordinate deviations by \(20\epsilon\). In the raw branch write \(f=F-z,\ \ell=L_2-z,\ e=E-F\). The budget is \(24d+33x+21\ell+16f+6e=70\epsilon\), with \(g=f-x\), and \(\alpha=L_2-2F/3,\ \mu=Y-L_2-B_1-F/3,\ \beta=B_1-\mu,\ \gamma=F-\mu\). The maximum absolute coordinate deviation is at most \(10\epsilon/3\).

All these exact inequalities are independently verified in the [Lean localization certificate](C3WingLocalization.lean) and [build log](C3-Wing-Localization-Lean.txt), 16 finite declarations compiled twice with Lean 4.19.0. The analytic counting proof itself is not formalized.

Consequently a uniform actual counting bound \(N_{\rm box}\ll X^{z_0-\delta+\varepsilon}\) in any fixed neighborhood of the unique critical point, for some \(\delta>0\), implies a strict global improvement: take a sufficiently small \(\epsilon\) less than the neighborhood radius divided by 300, the local saving, and \(z_0-302/881\), leaving a margin for dyadic losses. This conclusion does not transfer an isolated-box estimate or prove the whole interval down to \(1/3\).

## 2. A carry-energy criterion including composite moduli

Fix \(h\asymp H\), and count raw triples \((a,k,s)\) with \(h\mid ts+a\), \(t=1+a^2k\), restricted to the required dyadic intervals; one may impose all actual necessary coprimalities. Define \(Q=(ts+a)/h\) and \(\Delta=s^2+4as-4Q\), an integer. Every actual tuple has \(q=bc=Q-as\) and \(\Delta=(c-b)^2\) with a uniquely determined positive \(d=c-b\le4C\). Once the candidate and \(d\) are fixed, \(b,c,m\) are determined, if valid.

Let \(n_h(r)\) count candidates with \(\Delta\equiv r\bmod h\) and \(E_h=\sum_{r\bmod h}n_h(r)^2\). Let \(m_h(r)\) count integers \(1\le d\le4C\) with \(d^2\equiv r\bmod h\). Then Cauchy gives
\[
N_{\rm actual}\le\sum_{h,r} n_h(r)m_h(r)
\le\left(\sum_h E_h\cdot\sum_{h,r}m_h(r)^2\right)^{1/2}.
\]
The last quadratic-residue energy has a uniform composite-modulus estimate
\[
\sum_{h,r}m_h(r)^2
=\sum_{d_1,d_2\le4C}\#\{h\asymp H: h\mid(d_1-d_2)(d_1+d_2)\}
\ll_\varepsilon HC+X^\varepsilon C^2.
\]
The diagonal contributes \(O(HC)\); off the diagonal the product is a nonzero polynomial-size integer and has divisor-many \(h\). No unit square-root multiplicity or assumption on the factors of \(h\) is needed.

In the hard \(X=T^{35}\) box, \(H=T^6,C=T^5\), the latter energy costs \(T^{11+\varepsilon}\). Thus a sufficient **unproved** condition for the local \(1/3+1/n\) target is
\[
\boxed{\sum_h E_h\ll_\varepsilon X^\varepsilon T^{37/3+70/n}.}
\]
At \(n=105\) the target is \(T^{13}\); as \(n\to\infty\) it is \(T^{37/3}\). A strict uniform improvement below \(T^{13}\) locally would imply a strict global gain by Section 1, not necessarily the exact global exponent \(1/3+1/n\).

The hard energy can be expressed as an exact higher-digit congruence. For each raw candidate put \(F_h=4(ts+a)-h(s^2+4as)=-h\Delta\). Two candidates for the same \(h\) collide precisely when \(F_{h,1}\equiv F_{h,2}\pmod{h^2}\), retaining both original divisibility conditions \(h\mid ts+a\). This formula needs no division by 4 modulo even \(h\). Generic joint control of these collisions is unproved.

## 3. A conditional higher-moment family

A separate exact family arises from positive integer discriminant weights \(w(D)\). Suppose for every fixed \(r\ge2\) one can prove the uniform estimate
\[
\sum_D w(D)^r\ll_{r,\varepsilon} X^\varepsilon MC(M/\sqrt A)^{r-1}
\]
on the full old live domain. Since there are \(O(C)\) positive squares, Hölder would give \(N\ll X^\varepsilon MC/A^{(r-1)/(2r)}\). The final branch of C3-25/C3-40 then gives the conditional exponent
\[
\frac13+\frac{2}{189r-33}.
\]
For odd \(r=2j+1\), this is \(1/3+1/(189j+78)\). No such family of moment estimates has been proved. Indeed, deriving higher moments from an \(E_2\) bound by the trivial maximum \(w\ll M X^\varepsilon\) loses the saving (a second-moment factor \(A^{-\nu}\) gives only \(\eta=\nu/r\)). The entire asserted family for all fixed \(r\) is, up to the arbitrarily small exponent factors, equivalent to the strong uniform maximum \(w\ll_\varepsilon X^\varepsilon M/\sqrt A\): use the moment inequality for a large fixed \(r\) in one direction, and the raw mass bound \(MCX^\varepsilon\) in the other. It is a mathematically valid parameterized goal, not a free recursive argument.

**Status:** all local reductions and linear identities independently checked. No new smaller unrestricted exponent or external peer review asserted.
