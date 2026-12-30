# Dot-C3-27 — The global improvement problem localizes to one exponent box

2026-12-30. Independently audited exact localization, conditional on the existing internally reviewed \(58/169\) upper-bound argument. The arithmetic energy estimate in the last section remains unproved.

## 1. All noncritical branches have a strict gap

Use the notation of C3-14, C3-18 and C3-25:
\[
\begin{gathered}
V_0=\alpha+\beta+\gamma+3\mu\le1,\quad B_1=\beta+\mu,\quad B_2=\alpha-\beta+2\mu,\\
F=\gamma+\mu,\quad E=\alpha/2-3\beta/2+5\mu/2,\quad R=(E+2F)/3,\\
U=2\alpha+2\mu/3,\qquad V=\alpha+(\beta+\gamma)/3+2\mu/3,\\
L_1=3\alpha,\qquad L_2=\alpha+2F/3 .
\end{gathered}
\]
Here \(L_1,L_2\) are the exponents of the two lattice terms in C3-14 and \(R\) is the optimized square-sieve exponent. Put \(z_*=58/169\).

The exact identities
\[
\begin{aligned}
18R&=24V_0-45B_1-7L_1-12(\gamma-\beta),\\
18R&=24V_0-31B_1-21V-5(\gamma-\beta),\\
16F&=24V_0-33B_1-21L_2-6(E-F)
\end{aligned}
\]
show that if all relevant bound exponents are at least a target \(z\), the first identity gives \(z\le12/35\) in the \(L_1\) branch, and the second gives the same gap in the old \(V\) branch. The third gives it on the raw branch \(E\ge F\) with \(L_2\) live, where the raw divisor count has exponent \(F\) by C3-17. The difference \(z_*-12/35=2/5915>0\).

The use of the lattice bound is restricted to \(z\) sufficiently close below \(z_*\), not to the entire interval down to \(1/3\). This suffices here: the strict technical inequalities in C3-14 persist after a sufficiently small downward change of target. Indeed the normalized regions are bounded polytopes with continuously varying constraints and cutoffs. If a strict margin failed along a sequence \(z_j\uparrow z_*\), a convergent subsequence would violate the established strict margin at \(z_*\). Empty branches remain empty by the same compactness argument. The adaptive cutoffs keep their fixed positive safety margins after sufficiently small change. This argument makes no assertion about continuation to the endpoint.

Thus for a target \(z=z_*-\epsilon>12/35\) sufficiently near \(z_*\), only \(U+\text{optimized square sieve}+L_2\) can remain.

## 2. Quantitative concentration

In that remaining branch write the nonnegative slacks
\[
d=1-V_0,\quad x=B_1-z,\quad y=U-z,\quad u=L_2-z,\quad w=R-z .
\]
The exact dual identity \(58V_0=79B_1+3U+45L_2+42R\) implies
\[
58d+79x+3y+45u+42w=169\epsilon.
\tag{1}
\]
Solving the linear identities for the four logarithmic coordinates and bounding the nonnegative slack contributions by (1) gives
\[
\begin{aligned}
-8\epsilon/7 &\le\alpha-18/169\le23\epsilon,\\
-15\epsilon &\le\beta-25/169\le19\epsilon/10,\\
-50\epsilon &\le\gamma-27/169\le19\epsilon/3,\\
-29\epsilon/10 &\le\mu-33/169\le14\epsilon .
\end{aligned}
\tag{2}
\]
In particular every coordinate is within \(50\epsilon\) of the unique critical point \((18,25,27,33)/169\).

The linear identities and inequalities, including the three noncritical branch caps and the asymmetric derivative-free bounds (2), are checked in the companion Lean certificate \(\texttt{C3LocalizationEnergy.lean}\). Its scope is linear exponent algebra only, not the analytic lattice proof or the underlying counting theorem.

## 3. A sufficient *local* breakthrough

It is enough to establish on some fixed open neighborhood of that critical point a uniform cross-discriminant energy estimate of the C3-24 type
\[
\mathcal E^\times\ll_\varepsilon X^\varepsilon M^2C/A^\nu
\quad\text{for some fixed }\nu>2/9,
\tag{3}
\]
where the known removable diagonal sectors can be excluded, and one may cap \(\nu\) at 1. At the exact critical scale \(X=T^{169}\), the current raw energy benchmark is \(M^2C=T^{93}\), and the square-root counting estimate reaches \(T^{58}\) at energy \(T^{89}\); a strict power saving below \(T^{89}\) is enough provided it holds uniformly in a neighborhood.

Indeed (3), together with the proved diagonal bounds, gives \(N\ll X^\varepsilon MC/A^{\nu/2}\). At the critical point its exponent is \((60-9\nu)/169<58/169\). By continuity it remains strictly below \(z_*\) on a sufficiently small fixed neighborhood. Choose \(\epsilon>0\) sufficiently small that the lattice margins persist, \(z=z_*-\epsilon>12/35\), \(50\epsilon\) is inside that neighborhood, and the additional energy bound is smaller than \(z\) there. Every box outside that neighborhood was already handled by one of the existing estimates or (2); the remaining boxes are handled by (3). Thus dyadic summation would give a strict global exponent improvement.

This localization eliminates the need to prove a uniform new bound everywhere merely to make the first improvement. It does not prove (3), extend the original lattice theorem to \(1/3\), or establish any new unconditional global exponent.
