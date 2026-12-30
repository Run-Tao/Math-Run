# C3-50 — A simpler conditional 1/3+1/n family via fixed-a discriminant energy

**Status (2026-12-30):** the reduction and exponent transfer are unconditional algebraic implications, independently cross-checked by separate AI mathematical reviewers. The required energy estimates are **unproved**. Crucially an unrestricted all-box energy hypothesis is false; the domain is restricted below. No new global exponent is claimed.

## 1. The exact collision object

For the standard normalization, \(a<b<c\) are positive pairwise coprime, \(m\) and \(k\) positive,
\(m(ab+bc+ca)+a+b+c=abck\). Use
\[
h=ak-m,\quad t=1+ka^2,\quad s=b+c,\quad Q=bc+as,\quad hQ=ts+a.
\]
In a dyadic box \(a\asymp A,\ b\asymp B,\ c\asymp C,\ m\asymp M\), \(A\le B\le C,\ ABCM^3\ll X\), the necessary scales are \(k\ll K=M/A,\ h\asymp H=AM/B,\ s\asymp C\); in occupied boxes \(K\gg1\). Define a relaxed finite candidate set by choosing \(a,k,s,h\) at those scales with \(h\mid ts+a\), setting positive integral \(Q=(ts+a)/h\), \(q=Q-as\) and \(\Delta=s^2-4q>0\). Retain the necessary filters \(q\asymp BC,\ (q,as)=1\), and require the real roots \((s\pm\sqrt{\Delta})/2\) to belong to the constant dyadic dilates of the \(b,c\) intervals. No integrality of roots or primality of \(am+1,bm+1,cm+1\) is required. These necessary filters may reduce the energy without losing actual tuples.

For each \(a,\Delta\), let \(n_a(\Delta)\) count candidates with those two entries fixed and define
\[
W=\sum_{a,\Delta} n_a(\Delta),\qquad E=\sum_{a,\Delta}n_a(\Delta)^2 .
\]
By fixing \(a,k,s\) and allowing divisor-many \(h\mid ts+a\), \(W\ll_\varepsilon MC X^\varepsilon\). Also \(n_a(\Delta)\ll_\varepsilon K X^\varepsilon\): for fixed \(a,k,\Delta\),
\(P(s)=s^2+4as-\Delta=4Q\) and \(Q\mid ts+a\). Put \(L_*=ts+a\). The exact identity
\[
t^2P(s)=L_*^2+(4at-2a)L_*+a^2-4a^2t-t^2\Delta
\]
shows \(Q\mid a^2-4a^2t-t^2\Delta\), a nonzero integer (reduce modulo \(t>1\), since \((a,t)=1\)). A choice of its divisor \(Q\) leaves at most two \(s\)'s, and \(h\) is fixed. Thus the baseline is \(E\ll_\varepsilon MC K X^\varepsilon\).

Actual tuples require \(\Delta=(c-b)^2\) with \(1\le c-b\ll C\). For each \(a\) there are \(O(C)\) such discriminants; roots, \(m\), and \(k\) determine the original tuple. Hence the actual count in the box obeys
\[
N\le\sum_{a,d>0}n_a(d^2)\ll (AC E)^{1/2}.
\]
This inequality counts exact discriminant collisions within each fixed \(a\), not congruence collisions or an average over conjectural prime distributions.

## 2. Domain restriction and counterexamples

**Do not assert the following hypotheses uniformly over all dyadic boxes.** Repeated \(m\)'s cause a large energy in boxes with \(M\gg BC\). A concrete family: take \(a=1,b=2,c=3,\ s=5,Q=11,\Delta=1\). For \(k\equiv1\bmod11\), \(h=(5k+6)/11,\ m=(6k-6)/11\). All these candidates satisfy the normalization and the necessary filters, though primality is not asserted. For sufficiently large \(K\) a constant-dilate box admits \(\gg K\) candidates with the same \(a,\Delta\). Thus \(E\gg K^2\) while \(MC\asymp K\); at \(X\asymp K^3\), \(E\ll MC X^\eta\) is impossible for \(\eta<1/3\), and \(E\ll MC K^\kappa\) is impossible for \(\kappa<1\).

Even the test using only the two elementary Heath-Brown bounds does not remove every such example. For \(a=1,B=C=T,M=T^3\), choose \(\gg T^2\) coprime ordered \(b<c\asymp T\). Since \((Q,s)=1\), each pair admits \(\gg T\) choices of \(k\asymp T^3\) in the unique congruence class satisfying \(hQ=(1+k)s+1\), with \(h\asymp T^2,m\asymp T^3\). There are only \(O(T)\) possible positive square discriminants, so a suitable fixed-constant box has \(E\gg T^5\), compared to \(MC=T^4\). With \(X\asymp T^{11}\) both elementary box bound exponents are above \(1/3\) (namely \(4/11,5/11\)), but the box is easy for another reason.

Indeed \(M\ge BC\) is already settled: the normalization yields \(m\equiv-\bar a-\bar s\bmod bc\); both inverses exist. For each \(a,b,c\) there are \(O(1+M/BC)\) possible \(m\)'s, so \(N\ll AM\ll X^{1/3}\). This sector must be excluded. Furthermore any box already controlled by a proved bound at the target exponent need not satisfy the energy hypothesis. In the following implications require the hypothesis only in boxes with \(M<BC\) and both elementary bounds still exceeding the target on logarithmic scale, and one may further exclude boxes controlled by the existing unconditional moment, sieve, and lattice bounds of C3-38 and its predecessors. This is a genuinely open estimate on the **surviving** boxes, not a verified uniform distribution statement.

## 3. First transfer

Write \((A,B,C,M)=(X^\alpha,X^\beta,X^\gamma,X^\mu)\), with the usual \(X^{o(1)}\) endpoint adjustments, \(Y=\alpha+\beta+\gamma+3\mu\le1\). The two elementary full-equation divisor bounds are
\[
N\ll_\varepsilon X^\varepsilon\min(BM,AM^2/B),\quad B_1=\beta+\mu,\quad B_2=\alpha-\beta+2\mu.
\]
For completeness the first comes from fixing \(a,b,k\) and factoring the elementary linear-bilinear identity in the normalization; the second fixes \(a,k,h\), hence \(m=ak-h\), and uses the positive integer identity \((hb-p)(hc-p)=p^2+ah,\ p=am+1\). Divisors determine \(b,c\) and the number of initial choices is \(O(MH)\).

Suppose the surviving boxes satisfy, for a fixed \(\eta\ge0\),
\[
E\ll_\varepsilon MC X^{\eta+\varepsilon}.
\]
Cauchy gives the local exponent
\[
n_0+\eta/2,\qquad
n_0=(\alpha+2\gamma+\mu)/2=Y-\tfrac32 B_1-\tfrac12 B_2.
\]
Set \(\tau=(1+\eta/2)/3=1/3+\eta/6\). If either \(B_1\) or \(B_2\) is at most \(\tau\), the corresponding elementary bound settles the box. Otherwise \(n_0+\eta/2\le1-2\tau+\eta/2=\tau\). The \(M\ge BC\) branch was already handled. Dyadic summation then gives the **conditional implication**
\[
C_3(X)\ll_\varepsilon X^{1/3+\eta/6+\varepsilon}.
\]
In particular, for a chosen integer \(n>105\), the sufficient input is \(E\ll_\varepsilon MC X^{6/n+\varepsilon}\) on the surviving boxes for that target.

## 4. A scale-sensitive version

A more natural hypothetical energy estimate is
\[
E\ll_\varepsilon MC\,K^\kappa X^\varepsilon,\qquad 0\le\kappa\le1
\]
on the same specified hard domain for the corresponding target. The baseline divisor argument gives \(\kappa=1\); no smaller \(\kappa\) has been proved here. The Cauchy exponent is
\[
n_\kappa=n_0+\frac\kappa2(\mu-\alpha)
=Y-\left(\frac32-\frac\kappa6\right)B_1
-\left(\frac12-\frac\kappa6\right)B_2-\frac{2\kappa}3\alpha .
\]
The displayed coefficients are nonnegative. Set \(\tau=3/(9-\kappa)\). If both \(B_i>\tau\), the identity gives \(n_\kappa\le1-(2-\kappa/3)\tau=\tau\); all the other boxes are already settled as above. Therefore
\[
\boxed{\ E\ll_\varepsilon MC K^\kappa X^\varepsilon
\ \text{on surviving boxes}\quad\Longrightarrow\quad
C_3(X)\ll_\varepsilon X^{3/(9-\kappa)+\varepsilon}.\ }
\]
For \(n\ge24\), select \(\kappa=27/(n+3)\); the resulting exponent is exactly \(1/3+1/n\). The threshold \(n=105\) corresponds to \(\kappa=1/4\); any uniform \(\kappa<1/4\) on the corresponding hard boxes yields a strict improvement over \(12/35\). This is a deliberately simple sufficient transfer using only the elementary bounds; the sharper prior moment, lattice and localization results can reduce the amount of uniformity or saving required. At the present localized boundary \(X=T^{35}\), \(AC=T^9,MC=T^{12},K=T^3\), so even a uniform strict power saving over the baseline \(E\ll T^{15+\varepsilon}\) in a neighborhood of that boundary would give a strict global gain by C3-45.

The arithmetic question is now explicit: obtain a genuine saving in the multiplicities of fixed \(a,\Delta\), from the information in the full normalization and necessary filters. Neither varying \(n\), a rational identity between exponents, a numerical fit, nor finite observed sparsity supplies this estimate. In particular no sequence of unconditional exponents tending to \(1/3\) has been constructed.
