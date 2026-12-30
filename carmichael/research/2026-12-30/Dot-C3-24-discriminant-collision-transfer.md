# Dot-C3-24 — A discriminant collision criterion without auxiliary prime probes

2026-12-30. A proved reduction, independently cross-checked and algebraically reviewed. The proposed collision estimate is unproved. It gives an alternative to signed character sums, not a new global exponent.

## 1. Project the full congruence candidate set onto one integer

For the candidates of C3-17, define
\[
q=(ts+a)/h-as\in\mathbb Z,\qquad
\Delta=s^2-4q,\qquad
G=h^2\Delta,
\]
where \(h\mid ts+a,\ t=1+ka^2,\ s\asymp C\). Let \(w(D)\) count all candidates with \(\Delta=D>0\), including their multiplicities. On the relevant boxes \(|\Delta|\ll C^2\); for positive \(\Delta\) this also follows from
\[
Q_*(s)=s^2+4as-D=4(q+as)=4(ts+a)/h>0.
\]
No primality or square condition is imposed in \(w\).

Fix \(a,k,D\). The positive integer \(Q_*(s)\) divides \(4(ts+a)\). Eliminating \(s\) gives
\[
Q_*(s)\mid 16[a^2(1-4t)-Dt^2].
\]
Indeed \(4ts\equiv-4a\bmod Q_*(s)\); substitute this into \(16t^2Q_*(s)\). The constant on the right is nonzero for positive \(D\) and \(t\ge1\). There are therefore \(O_\varepsilon(X^\varepsilon)\) possible values of \(Q_*(s)\), each allowing at most two \(s\), and then \(h\) is fixed. This proves
\[
w(D)\ll_\varepsilon X^\varepsilon AK=X^\varepsilon M.
\tag{1}
\]
As in C3-17, \(\sum_D w(D)\ll_\varepsilon X^\varepsilon MC\) because each fixed \(a,k,s\) admits divisor-many \(h\).

Every actual solution contributes to a positive square value \(D=(c-b)^2\), and there are \(O(C)\) possible such values. For each candidate the ordered pair \(b<c\) is determined if it exists. By Cauchy–Schwarz,
\[
N\le\sum_{j>0}w(j^2)\ll
\left(C\sum_D w(D)^2\right)^{1/2}.
\tag{2}
\]

## 2. Conditional transfer of a collision saving

For \(0\le\nu\le1\), suppose the following uniform combinatorial estimate holds on the live dyadic boxes:
\[
\boxed{\sum_D w(D)^2\ll_\varepsilon X^\varepsilon M^2 C/A^\nu.}
\tag{3}
\]
By (2) this supplies the new dyadic exponent \(F-(\nu/2)\alpha\) in the notation of C3-18. The same exact two dual identities in that note give
\[
C_3(X)\ll_\varepsilon X^{\tau(\nu/2)+\varepsilon},
\quad
\tau(\eta)=\max\left\{\frac{16}{46+5\eta},\frac{9+3\eta}{26+11\eta}\right\}.
\]
No prime-probe estimate is used here. In particular \(\nu=1\) would yield the conjectured upper-bound exponent \(1/3\), and \(\nu>36/145\) would strictly improve the current \(58/169\) candidate. This is another exact conditional transfer, not a proof of (3).

## 3. The diagonal contribution of equal a is already controlled

Let \(w_a(D)\) count the candidates with a specified \(a\). The fixed-\((a,k,D)\) divisor estimate gives \(\sup_D w_a(D)\ll_\varepsilon X^\varepsilon K\); the raw candidate bound with \(a\) fixed gives \(\sum_D w_a(D)\ll_\varepsilon X^\varepsilon KC\). Thus
\[
\sum_a\sum_D w_a(D)^2\ll_\varepsilon X^\varepsilon AK^2 C
=X^\varepsilon M^2 C/A.
\tag{4}
\]
In fact each ordered pair \(a,a'\) has \(\sum_D w_a(D)w_{a'}(D)\ll_\varepsilon X^\varepsilon K^2C\); hence pairs \(|a-a'|\le R\) cost \(O_\varepsilon(X^\varepsilon (R+1)M^2C/A)\). The equal-\(a\) contribution alone already meets the full endpoint collision budget. It is the remaining cross-\(a\) intersections that must be controlled.

The trivial estimates (1) and \(\sum w\ll MCX^\varepsilon\) give only \(\sum w^2\ll M^2 C X^\varepsilon\). These two abstract constraints by themselves cannot yield any factor \(A^{-\nu}\): a nonnegative weight distribution concentrated at \(C\) distinct square values with weight \(M\) at each saturates both. Actual arithmetic structure, not solely this aggregate information, is essential.

## 4. Optional exact primitive restriction

The full equation implies \(hq\equiv a\bmod s\), so
\[
(s,\Delta)=(s,4q)\mid4(s,q)\mid4(s,a).
\]
An actual pairwise-coprime \(b,c\) has \((s,q)=1\), so its discriminant satisfies \((s,\Delta)\mid4\). We can impose this restriction on the counting weights without dropping any actual tuples. More generally the sector \((s,\Delta)>4R\) entails \((s,a)>R\); the divisor bound for \(h\) followed by counting multiples of a common divisor of \(a,s\) gives \(O_\varepsilon(X^\varepsilon MC/R)\) such candidates. Its contribution to cross-collisions with all candidates is at most \(O_\varepsilon(X^\varepsilon M^2C/R)\) by (1).

These observations are proved, but the needed distinct-\(a\) collision saving (3) remains open. The reduction and primitive pruning are independent of a conjectured correlation or model of prime randomness.
