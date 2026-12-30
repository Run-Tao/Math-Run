# C3-47 — Separating the modulo a^3 phase and removing its lower-conductor axes

**Status (2026-12-30):** unconditional local algebraic identity and restricted Fourier estimates; independently cross-checked by separate AI mathematical reviewers and the coordinating agent. External human review is pending. This does not improve the global 12/35 exponent or prove 1/3.

## Setup and exact reduction

Use the normalized three-prime-factor equation of the project:
\(m(ab+bc+ca)+a+b+c=abck\) with pairwise coprime \(a,b,c\), set \(h=ak-m,\ t=1+a^2k,\ s=b+c,\ q=bc\). Then \(h(q+as)=ts+a\).
Fix an odd integer \(a\ge3\). Let \(b,c,h,k\) range over contiguous integer intervals of cardinalities \(O(B),O(C),O(H),O(K)\), respectively, all parameters of polynomial size in \(X\). The inverses below are of units modulo \(a^3\).

Put \(x=\bar b,y=\bar c,w=x+y\). Dividing by \(bc\) gives \(h(1+aw)=tw+axy\), whence
\[
h\equiv w+a(xy-w^2)+a^2(w^3-xyw+kw)\pmod{a^3}.
\]
As 2 is invertible, this implies the exact separable congruence
\[
\phi_a(h,k):=h+(a/2)h^2-a^2kh
\equiv \psi_a(b)+\psi_a(c),\qquad
\psi_a(u):=\bar u-(a/2)\bar u^2\pmod{a^3}.
\]

Write \(e_q(z)=e^{2\pi iz/q}\). Put
\[
U_B(\nu)=\sum_{b,\ (b,a)=1}e_{a^3}(\nu\psi_a(b)),\quad
U_C(\nu)=\sum_{c,\ (c,a)=1}e_{a^3}(\nu\psi_a(c)),\quad
V(\nu)=\sum_{h,k}e_{a^3}(\nu\phi_a(h,k)).
\]
The relaxed count of all quadruples satisfying the congruence equals
\(a^{-3}\sum_{\nu\bmod a^3}U_B(\nu)U_C(\nu)\overline{V(\nu)}\).
It is an upper bound for actual tuples at fixed \(a\), not an equivalence with the full equation. Define \(I=1+B/a,\ J=1+C/a\).

## Axis 1: a divides ν but a² does not

Write \(\nu=a(n_0+a\ell)\) with \(1\le n_0<a,\ \ell\bmod a,\ g=(n_0,a),\ a'=a/g\). For \(b=b_0+ai\) with \(b_0\) a unit mod \(a\),
\[
\psi_a(b)\equiv \psi_a(b_0)-a\bar b_0^2 i\pmod{a^2}.
\]
Orthogonality in \(\ell\) (since \(\psi_a(b_0)\equiv\bar b_0\bmod a\) is injective) gives
\[
\sum_{\ell\bmod a}|U_B(a(n_0+a\ell))|^2
=a\sum_{b_0\bmod a}^{*}\left|\sum_i e_a(-n_0\bar b_0^2 i)\right|^2
\ll_\varepsilon X^\varepsilon a^2 I(1+I/a').
\]
Indeed the intervals in \(i\) for different \(b_0\) have at most a bounded number of endpoint patterns. Reduction of units modulo \(a'\) has at most \(g\) lifts; an invertible square has at most \(2^{\omega(a')}\) roots for odd \(a'\). The geometric-sum second moment over residues modulo \(a'\) is \(O(a'I+I^2)\) by orthogonality. Analogously replace \(I\) by \(J\) for \(U_C\).

In this frequency sector the \(k\)-dependent term vanishes modulo \(a^3\). Decompose \(h=h_0+av\); then modulo \(a^2\) the phase is \(h_0+(a/2)h_0^2+av\).
On complete high-digit blocks the \(h_0\)-sum is a composite-modulus quadratic Gauss sum with a real linear twist. Completing that twist by the geometric-series \(\ell^1\) bound gives \(O_\varepsilon(X^\varepsilon\sqrt{ag})\), also for the at most two partial blocks. If \(S(n_0)\) denotes the geometric sum over the complete high digits \(v\), of length \(O(1+H/a)\), then
\[
|V(a(n_0+a\ell))|\ll_\varepsilon X^\varepsilon K\sqrt{ag} (|S(n_0)|+1).
\]
Here \(\ell\) changes only the low-digit linear twist; \(S(n_0)\) is independent of \(\ell\). Summing \(|S(n_0)|+1\) over \(n_0\) of fixed gcd \(g\) gives \(O(a'\log(2a'))\): for the nonzero frequencies modulo \(a'\), full periods of \(S\) vanish and the geometric kernel is bounded by reciprocal distance to an integer.

Apply Cauchy–Schwarz in \(\ell\) to the two \(U\) sums and include the normalization \(a^{-3}\). Summing over \(g\mid a,g<a\) bounds the total absolute contribution by
\[
\ll_\varepsilon X^\varepsilon K\sqrt{aIJ}
\sum_{g\mid a,g<a}g^{-1/2}
\sqrt{(1+Ig/a)(1+Jg/a)}
\ll_\varepsilon X^\varepsilon K\sqrt{aIJ}\left(1+\frac{I+J}{\sqrt a}\right).
\]
The last estimate follows by expanding the product under the square root and absorbing the divisor count; \(g\le a\).

## Axis 2: nonzero ν divisible by a²

Write \(\nu=a^2j,\ 1\le j<a,\ g=(j,a)\). Now both quadratic and \(k\) terms vanish, so \(V=O(K)|\sum_h e_a(jh)|\) in absolute value. For the units in the \(b\)-interval, the summand is \(e_a(j\bar b)\); complete blocks contribute the Ramanujan sum of magnitude at most \(g\), and an incomplete block is bounded by \(\ll_\varepsilon X^\varepsilon\sqrt{ag}\) by completion and the classical Kloosterman bound for composite modulus (including the divisor factor). Thus
\[
|U_B|\ll_\varepsilon X^\varepsilon(Ig+\sqrt{ag}),\qquad
|U_C|\ll_\varepsilon X^\varepsilon(Jg+\sqrt{ag}).
\]
For any fixed \(u\ge1\), the geometric-sum estimate grouped by gcd gives
\[
\sum_{1\le j<a}(j,a)^u\,|\sum_h e_a(jh)|
\ll_\varepsilon X^\varepsilon a^u,
\]
since the inner sum over \(j\) with gcd \(g<a\) is \(O((a/g)\log(2a/g))\). Expanding the two \(U\) estimates and using \(u=1,3/2,2\) shows that the total absolute normalized second-axis contribution is
\[
\ll_\varepsilon X^\varepsilon (K/a)(IJ+I+J+1).
\]

## Scale check and precise remaining problem

At the unique remaining boundary of C3-38, write \(X=T^{35}\) and
\[
(A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3).
\]
For odd \(a\asymp A\), \(I,J\asymp T\); the zero mode is at most \(BCHK/a^3\asymp T^7\), the first-axis contribution is \(\ll_\varepsilon T^{6+\varepsilon}\), and the second is \(\ll_\varepsilon T^{1+\varepsilon}\). Summing over \(a\) yields respectively \(T^{11+\varepsilon},T^{10+\varepsilon},T^{5+\varepsilon}\), all strictly below the target \(T^{12}\). Exponents absorb \(X^\varepsilon\) by rescaling \(\varepsilon\).

The hard sector \(a\nmid\nu\) (including partially imprimitive frequencies) remains completely unresolved by these arguments. This note restricts to odd \(a\); even \(a\) requires its own analysis. The estimates isolate exact lower-conductor obstructions in a new separable modulo-\(a^3\) chart and provide no bound for the generic signed correlation. No new global counting exponent follows.
