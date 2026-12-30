# Parametric upper-bound transfer below the \(12/35\) wing

**Conditional theorem (analytic input open).** Let \(0\le\eta\le1/2\) be fixed.
Use C3-25's hypothesis at a probe scale \(P\asymp A\): the full signed
off-diagonal square-sieve average is \(\preccurlyeq MC/P^\eta\), or alternatively
use C3-24's sufficient discriminant-collision hypothesis with saving
\(A^{-2\eta}\). More generally assume any uniform counting estimate furnishing
the same box upper-bound exponent \(J=F-\eta\alpha\) on the old live domain.
These hypotheses are not proved here. The old unconditional candidate
\(12/35\) requires none of them. The improved conditional exponent is
\[
\tau(\eta)=
\begin{cases}
 (72+40\eta)/(210+117\eta),&0\le\eta\le6/47,\\
 (46-8\eta)/(133-14\eta),&6/47\le\eta\le3/20,\\
 16/(46+5\eta),&3/20\le\eta\le1/5,\\
 (9+3\eta)/(26+11\eta),&1/5\le\eta\le1/2.
\end{cases}
\]
In particular any fixed positive \(\eta\) gives a strict conditional
improvement over \(12/35\). The endpoint \(\eta=1/2\) remains the desired
\(1/3+\varepsilon\) upper bound.

## 1. Definitions and exact transfer

Use the C3-25/C3-38 logarithmic coordinates \(0\le\alpha\le\beta\le\gamma\),
\(\mu\ge0\), \(Y=\alpha+\beta+\gamma+3\mu\le1\). Let
\[
B_1=\beta+\mu,\quad B_2=\alpha-\beta+2\mu,\quad
U=2\alpha+2\mu/3,\quad V=\alpha+(\beta+\gamma+2\mu)/3,\quad
F=\gamma+\mu,\quad E=(\alpha-3\beta+5\mu)/2,\quad R=(2F+E)/3,
\]
\[
L_1=3\alpha,\qquad L_2=\alpha+2F/3,\quad
Z_+=F-3\alpha,\quad Z_-=-Z_+,\quad N=(9\alpha+5F)/8.
\]
Here \(Z_+\) is a signed logarithmic exponent, not the multiplicative
quantity \(Z=X^{Z_+}\) in C3-38. The old divisor and moment branches remove
all boxes unless \(B_1,B_2,\max(U,V)\ge t\) for target \(t\ge1/3\).
C3-25 §1 ensures that \(R\) is a valid bound over this entire old-live
domain: if \(F\ge E\), the optimizing square-sieve scale is allowed; if
\(F\le E\), the raw \(MC\) divisor count gives exponent \(F\le R\).
Thus we may also require \(R,J\ge t\) (and \(F\ge t\)). Equality is harmless.
No extension of the lattice proof is used for the old V branch or the
sparse \(Z_-\ge0\) branch.

For \(Z_-\ge0\), a direct identity is
\[
19J=(24-8\eta)Y-(33-11\eta)B_1-(18-6\eta)R-(7+4\eta)Z_-.
\]
Hence \(t\le (24-8\eta)/(70-17\eta)\). The V branch is handled without
lattice counting by the C3-25 dual
\[
5J=(24+8\eta)Y-(26+7\eta)B_1-(21+12\eta)V-(18+6\eta)R,
\]
giving \(t\le(24+8\eta)/(70+25\eta)\).

It remains to consider the U branch and \(Z_+\ge0\). The C3-38 subdivision
gives \(N\) in the extended range checked below, alongside the old \(L_2\)
estimate and controlled exception/rank terms. If \(L_2<t\) the old lattice
bound already suffices. Otherwise the determinant proof is applicable,
and on the remaining boxes we may require \(N\ge t\).

The key exact identity is
\[
J=(72+40\eta)Y-(99+55\eta)B_1-(54+30\eta)R-(56+32\eta)N.
\]
All the subtracted coefficients are nonnegative throughout the parameter
range. On live boxes it yields \(t\le\tau_N=(72+40\eta)/(210+117\eta)\).
The cross-multiplied numerators comparing \(\tau_N\) to the sparse and
V bounds are respectively \(448\eta+256\eta^2\) and
\(112\eta+64\eta^2\), both nonnegative. Therefore \(\tau_N\) suffices in
all branches where the extended subdivision proof applies.

C3-25 already supplies the remaining three branches with no new
determinant range assumptions. The new dense curve crosses the old U
curve exactly at \(\eta=6/47\), because the cross-multiplied numerator is
\[
376\eta^2+610\eta-84=(47\eta-6)(8\eta+14).
\]
In particular for \(0\le\eta\le6/47\) the required target is at least
\[
t_*=\tau_N(6/47)=302/881.
\]
The other two crossovers remain \(3/20\) and \(1/5\), as in C3-25.

## 2. Rechecking the analytic method's numerical range

This is not an extrapolation of C3-38. We explicitly enlarge its live
domain only to \(t_*\), which is enough for the new branch. Define the
base compact polytope by order/nonnegativity, \(Y\le1\), and
\(\min(B_1,B_2,U,R)\ge t_*\). The five vertices are
\[
(88,113,113,189)/881,\quad(706,881,881,1233)/6167,\quad
(1013,1423,1423,1944)/9691,
\]
\[
(2114,2869,2869,4077)/20263,\qquad(94,131,143,171)/881.
\]
For all targets \(t\ge t_*\) on their corresponding smaller live regions,
the original Codex-04/V2.1 range criteria remain satisfied. With
\(r=\alpha-F/3\), \(u=(\beta-\alpha,\gamma-\alpha,\mu-\beta)\), the exact
minima at \(t_*\) of the width, minor, horizontal CRT before padding,
vertical uniqueness, and zero resultant forms are
\[
\begin{array}{lll}
\min_i u_i&=&25/881,\\
\min_{i<j}(\alpha-2r-u_i-u_j)&=&37/2643,\\
\min_{i\le2}(\gamma-B_2-3F+4t_*-u_i)&=&37/881,\\
\alpha+\beta-\mu&=&12/881,\\
t_*-\max(\mu,\mu+2r+2u_2)&=&163/2643.
\end{array}
\]
All are positive. The adaptive cutoffs
\(G_0=X^{B_2-t+1/1000}\), \(S_0=X^{2(F-t)+1/1000}\) have the same
two exception budgets bounded by \(X^{t-1/1000+\varepsilon}\),
\(X^{t-1/2000+\varepsilon}\). The CRT pad \(5/2000\) is smaller
than its certified margin \(37/881\). The forms with explicit \(t\)
improve when \(t\) increases; all other tests hold on the larger base
polytope.

For the actual subdivision add \(L_2\ge t_*, Z_+\ge0\); the dense region
has the nine vertices
\[
\begin{gathered}
(302,377,377,529)/2643,\ (3118,3905,3905,5461)/27311,\\
(1309,1637,1637,2290)/11453,\ (604,755,755,1057)/5286,\\
(94,131,143,171)/881,\ (654,905,981,1209)/6167,\\
(1914,2393,2397,3345)/16739,\ (7398,10325,11097,13593)/69599,\\
(2718,3775,4077,4983)/25549.
\end{gathered}
\]
Use the same \(g\)-cutoff \(X^{1/500}\), hence
\(\theta=\alpha-1/500\), \(\lambda=Z_+/4\), \(\kappa=\mu-\alpha+1/500\),
and \(s_*^{\log}\ge\gamma-B_2-3F+4t-5/2000\).
The exact minima of the C3-37/C3-38 determinant margins at \(t_*\) are:
\[
\begin{aligned}
\theta&\ge 320833/3083500>0,\\
38715994\theta-258845870\lambda-10933840\kappa
&\ge971345808361/1541750>0,\\
92\theta-486\lambda-33\kappa&\ge50437/24668>0,\\
54(\gamma-B_2-3F+4t_*-5/2000)-440\lambda
&\ge2377491/1233400>0 .
\end{aligned}
\]
The large-gcd cost \(L_2-1/500\) is strictly below \(t_*\), since
\(\max L_2=910/2643\) and
\(t_*-(910/2643-1/500)=643/1321500>0\).
The rank budget \(2\alpha+F/3\) is absorbed in \(N\) because \(Z_+\ge0\).
Consequently all assumptions and other counting terms of C3-38's
subdivision can be reused for the dense U region at every needed target
\(t\ge t_*\). The sparse region has been separately treated in §1, so no
claim \(Z_+\ge0\) on the enlarged base domain is made.

The companion [exact-rational Python certificate](C3-Wing-Parametric-Certificate.py) checks the polytope by
enumerating four independent active constraints, all finite determinant
monomial sums, all quoted inequalities and polynomial comparisons. Its
[generated Std-only Lean source](C3WingParametric.lean) verifies nonnegative rational duals after
integer scaling and the constant/parameter coefficients of the transfer
identities separately. These are finite arithmetic certificates, not a
formalization of any analytic counting arguments.

## 3. A mathematically meaningful \(1/3+1/n\) family

Since \(\tau(\eta)\) is decreasing and \(\tau(0)=1/3+1/105\), inversion
gives the following exact sufficient required saving exponent:
\[
\eta_n=\begin{cases}
2(n-105)/(117-n),&105\le n\le2643/25,\\
(5n-399)/(10n-42),&2643/25\le n\le561/5,\\
(2n-138)/(5n+15),&561/5\le n\le141,\\
(n-78)/(2n+33),&n\ge141.
\end{cases}
\]
The formulas match at the boundaries. They are not a fitted sequence.
They give an explicit target for each still-unproved uniform signed-mean
(or collision) estimate. For each fixed \(n\), proving the input at
\(\eta_n\) leads to \(C_3(X)\ll_\varepsilon X^{1/3+1/n+\varepsilon}\).
If such inputs are proved for arbitrarily large fixed \(n\), then for
any given \(\epsilon>0\) choose \(n>2/\epsilon\) and use the bound with
internal exponent loss \(\epsilon/2\); this gives
\(C_3(X)\ll_\epsilon X^{1/3+\epsilon}\).
No uniformity in \(n\) is required for this implication. Conversely,
the explicit displayed \(\eta_n\) merely tends to \(1/2\); this does
not establish any positive \(\eta\) or an infinite family of estimates.

The unconditional status is unchanged from C3-38. The value \(n=105\)
is the currently internally cross-reviewed candidate. None of the positive
saving hypotheses in this note is claimed proved, and no conclusion
about infinitude follows from any of these upper bounds.


## Verification record

The Python certificate and Lean 4.19.0 source (29 theorem declarations) were independently rerun by the coordinating reviewer; exit status 0 in each case. See [Python results](C3-Wing-Parametric-Python.txt) and [Lean build log](C3-Wing-Parametric-Lean.txt) (unused-variable linter warnings only). For the signed-mean version the adaptive probe scale of C3-25 is also valid: for fixed positive eta and F>tau, choose P comparable to max(log^3 X, X^{(F-tau)/eta}) within O(A) when the transfer has forced F−eta alpha≤tau. This conditional scale selection is not an estimate of the signed sum.
