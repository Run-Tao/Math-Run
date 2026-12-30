# Dot-C3-18 — A parametric exponent-improvement theorem

2026-12-30. **Proved conditional transfer theorem, not a proved new global exponent.** Independently derived and then audited by a separate mathematical referee; the algebraic identities were also expanded and checked by the coordinating agent.

This sharpens the uniform target in [C3-17](Dot-C3-17-uniform-signed-mean-reduction.md). It provides a continuous, exact relationship between a possible signed character-sum saving and the resulting Carmichael counting exponent. It does not fit a preselected sequence, and it does not assert the needed cancellation.

## Theorem (conditional exponent transfer)

Fix \(0\le\eta\le1/2\). Suppose that the joint signed-probe average \(S(P)\), defined precisely in C3-17, uniformly satisfies
\[
S(P)\ll_\varepsilon X^\varepsilon MC/P^\eta
\tag{1}
\]
in every live dyadic box of the previously established divisor/third-moment localization, at a scale \(P\asymp A\) (with a sufficiently large common pool of odd primes). Then
\[
C_3(X)\ll_\varepsilon X^{\tau(\eta)+\varepsilon},
\qquad
\tau(\eta)=\max\left\{\frac{16}{46+5\eta},\frac{9+3\eta}{26+11\eta}\right\}.
\tag{2}
\]
Equivalently,
\[
\tau(\eta)=
\begin{cases}
16/(46+5\eta),&0\le\eta\le1/5,\\
(9+3\eta)/(26+11\eta),&1/5\le\eta\le1/2.
\end{cases}
\]

The assumption must hold at the stated scale, with constants uniform in the boxes. Its validity at merely some unspecified scale \(P\le A\) does not imply (2). The proof below also yields a weaker, explicit adaptive-scale assumption, which at the endpoint agrees with C3-17.

## Proof

Use the notation of C3-17:
\[
\begin{gathered}
V_0=\alpha+\beta+\gamma+3\mu\le1,\quad
0\le\alpha\le\beta\le\gamma,\quad \mu\ge0,\\
B_1=\beta+\mu,\quad B_2=\alpha-\beta+2\mu,\quad
F=\gamma+\mu,\\
U=2\alpha+2\mu/3,\qquad
V=\alpha+(\beta+\gamma)/3+2\mu/3.
\end{gathered}
\]
At any target exponent \(z\ge1/3\), after disposing of the other old branches there remain boxes with \(B_1,B_2\ge z\) and either \(U\ge z\) or \(V\ge z\).

The raw congruence candidate count is \(O_\varepsilon(X^\varepsilon MC)\), and the shared-pool square sieve gives
\[
N\ll_\varepsilon X^\varepsilon MC/P+S(P).
\]
Under (1), choosing \(P\asymp A\) gives the new exponent
\[
J_\eta=F-\eta\alpha.
\]
The diagonal exponent \(F-\alpha\) is no larger, as \(\eta\le1\). On any remaining box with \(z\ge1/3\), the lower bounds \(\alpha\ge1/12\) (U branch) or \(\alpha\ge2/21\) (V branch) from C3-17 guarantee \(P\gg\log^3 X\), so the prime-pool and excision arguments apply, including repeated polynomial values. Constant-factor choice at \(P\asymp A\) is harmless.

The following identities are exact:
\[
\begin{aligned}
16J_\eta
&=16V_0-(20-2\eta)B_1-(4-2\eta)B_2-(6+9\eta)U,\\
7J_\eta
&=(9+3\eta)V_0-(10+\eta)B_1-(3+\eta)B_2-(6+9\eta)V.
\end{aligned}
\tag{3}
\]
All subtracted coefficients are nonnegative for the specified \(\eta\)-range. In the U branch, if all four relevant upper-bound exponents \(B_1,B_2,U,J_\eta\) are at least \(z\), (3) yields
\[
(46+5\eta)z\le16.
\]
Similarly the V branch gives
\[
(26+11\eta)z\le9+3\eta.
\]
Thus in every live box at least one of the applicable upper-bound exponents is at most the right-hand side of (2). The other old branches are already controlled at \(1/3\). Summing over dyadic boxes proves the conditional assertion. Finally
\[
16(26+11\eta)-(9+3\eta)(46+5\eta)
=(1-5\eta)(2+3\eta),
\]
which proves the piecewise formula.

The two dominant branch bounds are sharp within their **linear exponent relaxation**: the U branch has equality point
\[
(\alpha,\beta,\gamma,\mu)=\frac{(5,7,7+5\eta,9)}{46+5\eta},
\]
and with \(z=(9+3\eta)/(26+11\eta)\), the V branch has equality point
\[
(\alpha,\beta,\gamma,\mu)=\frac{(11z-3,6z-1,8-20z,1+z)}7.
\]
In their respective dominant parameter ranges these satisfy the ordered, nonnegative constraints, \(V_0=1\), and \(B_1=B_2=U=J_\eta=z\) or \(B_1=B_2=V=J_\eta=z\). Their existence is not a lower bound for actual Carmichael tuples.

## Adaptive-scale refinement (independently audited)

For a fixed \(\eta>0\), put \(z=\tau(\eta)\). On every old-live box, (3) already gives \(F-\eta\alpha\le z\) without using the signed-mean hypothesis. If \(F\le z\), the raw count suffices. Otherwise (1) need only be available at the box-dependent scale
\[
P\asymp\max\{(\log X)^3,(MC/X^z)^{1/\eta}\}.
\]
Indeed \((F-z)/\eta\le\alpha\); the previously proved lower bounds on \(A\) permit a constant-factor choice \(P\le A\), with sufficient probes. Then \(MC/P^\eta\ll X^z\), and since \(\eta\le1\), the diagonal \(MC/P\) has the same upper bound. The full transfer theorem follows under this weaker hypothesis. At \(\eta=1/2\) the scale is exactly the endpoint scale in C3-17. For \(\eta=0\), (3) and the raw count give the old \(8/23\) bound directly. This refinement is not a proof of (1).

## Quantitative targets and status

The curve decreases from \(8/23\) at \(\eta=0\) to \(1/3\) at \(\eta=1/2\). Compared with the current audited proof candidate \(58/169\), the U and V branch thresholds are
\[
\frac{16}{46+5\eta}<\frac{58}{169}\iff\eta>\frac{18}{145},
\qquad
\frac{9+3\eta}{26+11\eta}<\frac{58}{169}\iff\eta>\frac{13}{131}.
\]
Therefore a uniform saving \(\eta>18/145\) at \(P\asymp A\) would strictly improve the current candidate. The stronger endpoint \(\eta=1/2\) would imply \(1/3\). This yields a precise quantitative target without requiring a conjectured integer recurrence.

| Hypothetical uniform saving \(\eta\) | Conditional counting exponent |
|---:|---:|
| \(0\) | \(8/23\approx0.347826\) |
| \(1/5\) | \(16/47\approx0.340426\) |
| \(3/10\) | \(99/293\approx0.337884\) |
| \(2/5\) | \(51/152\approx0.335526\) |
| \(1/2\) | \(1/3\) |

**No nontrivial uniform estimate (1) sufficient to improve the existing bound is proved here.** This is a verified transfer mechanism: obtaining the analytic signed saving is the remaining mathematical problem. There is no claim of publication priority or external peer review.

