# Sparse short-interval centers for odd leading columns in the three-prime Carmichael count

2 January 2027. Internally cross-checked research note. The arithmetic lemma is independent of a point-count theorem once its two integral jets are available. The exponent transfer is conditional on the analytic/geometric inputs of Math-Run PRs 14 and 16; the complete analytic chain has not been externally reviewed. No endpoint proof, public submission, or new Lean proof is asserted.

## 1. Odd jets and the exceptional-center lemma

Let \(a,b\) be fixed coprime positive integers in dyads \(a\asymp X^\alpha,b\asymp X^\beta\); write \(v=ab,\, L=a+b\) and suppose \(\alpha\le\beta\le\gamma\). In a positive \(c\)-dyad of scale \(X^\gamma\), take regular intervals of width \(X^u\) with integer centers \(c_0\asymp X^\gamma\), \(0<u<\gamma\); the last interval may be truncated. An interval of length \(Y\) contains \(O(1+Y/X^u)\) centers. Put \(\Delta=\gamma-\alpha,\ d=\gamma-u\).

Suppose an odd integer \(n\ge3\) is fixed, and, for a particular center, a polynomial \(P(c)\in\mathbb Z[c]\) of exact degree \(n\) satisfies \(P(-v/L)\ne0\) and
\[
 F=(L/v)^nP(-v/L)=v\zeta,\qquad E=(L/v)^{n-1}P'(-v/L)=\xi,\qquad
 M=\{E+(n-1)F-p\}/L^2,\qquad
 \zeta,\xi,M\in\mathbb Z,\quad p=\operatorname{lc}P .
\]
These integrality conditions are inputs here. For the intended application \(n=2r-1,\ f=j=r,\ \deg P=n\), they are exactly Note 34 §1: the specialization and its derivative have the prescribed multiplicities at \(-E_0/D_0\), with \(E_0=L^2-v,\,D_0=v^2\), and the two leading terms cancel modulo \(L^2\). Here \(E\) denotes a normalized derivative, not that constant \(E_0\).

Write \(P(c_0+x)=\sum_{h=0}^n b_h x^h\) and define
\[
 H(P)=\log_X\max_h|b_h|X^{hu},\qquad \eta=H(P)-nu.
\]
For \(\kappa>0\) with \(\Delta>0,\ d>\kappa+\beta-\alpha\), suppose the exceptional inequality
\[
              \eta\le 2\beta-n\Delta+\kappa
\]
holds for at least one such polynomial. Then, for fixed \(a,b\), at most \(O(X^{3\kappa})\) centers are exceptional (constants uniform on closed parameter ranges with the strict inequalities separated from equality). There is no restriction on the number of polynomials per center.

**Proof.** Put \(V=v/(Lc_0+v)\asymp X^{-\Delta}\), \(x_*=-c_0-v/L\), so \((L/v)x_*=-1/V\). The scaled coefficients obey \(|b_h|\le X^{\eta+(n-h)u}\) and \(|x_*|\asymp X^\gamma\). In the two normalized jets the lower powers are smaller than their common envelope by at least \(X^{-d}\):
\[
 F=-pV^{-n}+A,\quad E=npV^{1-n}+A_1,\qquad
 |A|\ll_n L^2X^{\kappa-d},\quad |A_1|\ll_n V L^2 X^{\kappa-d}.
\]
Indeed the \(h\)-summand of the first remainder costs \(O(X^{\eta+n\Delta-(n-h)d})\) and that of the derivative \(O_n(X^{\eta+(n-1)\Delta-(n-h)d})\). Fixed dyad ratios and the bounded degree account for the constants. Eliminating \(p\) gives exactly
\[
 M L^2/F=f(V)+(A_1+nVA-V^n A)/F,\qquad f(V)=n-1-nV+V^n.
\]
Initially \(|F|\ge v\). The error is \(O(V X^{\beta-\alpha+\kappa-d})=o(1)\). Also \(V=o(1)\), so \(f(V)=n-1+o(1)\). This bootstrap rules out \(M=0\) and gives \(|F|\asymp |M|L^2\gg L^2\), without assuming \(\kappa<\Delta\). After substitution the error is \(O(V X^{\kappa-d})\).

The direct jet bounds give \(|M|\ll X^\kappa\), \(|E|+|p|\ll X^{2\beta-\Delta+\kappa}\ll v X^\kappa\), since \(\gamma\ge\beta\). Consequently, for each allowed \(M\), the integer \(\zeta\) lies within \(O(X^\kappa)\) of \(ML^2/((n-1)v)\). There are \(O(X^{2\kappa})\) pairs \((M,\zeta)\). For fixed pair \(ML^2/F\) is fixed. Since \(f'(V)=-n+nV^{n-1}\) is bounded away from zero on this dyad for large \(X\), any two eligible \(V\)'s differ by \(O(X^{-\Delta+\kappa-d})\). The inverse change of coordinate has derivative \(-v/(LV^2)\asymp X^{\gamma+\Delta}\); thus the possible centers lie in one interval of length \(O(X^{u+\kappa})\). This gives at most \(O(X^\kappa)\) mesh centers per pair. The pair set depends only on the fixed fiber, not on any chosen list of polynomials. Summing proves the result. \(\square\)

## 2. Transferring a center count, not asserting a uniform height

Use the cap
\[
 \kappa=\min\{2(\gamma-\alpha),\ (\gamma-u-\beta+\alpha)/2,\ 3(\gamma-u)/10\}.
\]
It is concave in the exponents and may be negative. If \(\kappa\le0\), use the old bound of Note 34. For positive \(\kappa\), it ensures both strict conditions above; \(\Delta\ge\kappa/2\), \(d-(\beta-\alpha)-\kappa\ge\kappa\). Uniformity as parameters move follows by fixing an arbitrarily small tolerance and using the old height when \(\kappa\) is below that tolerance, giving an arbitrarily small exponent loss. Otherwise the strict margins are uniform. For \(\kappa>0\) the number of exceptional centers saves at least \(d-3\kappa\ge\kappa/3\) compared with \(X^d\).

Use only types \((i,j,r,f)=(7,4,4,4),(9,5,5,5)\). Write \(D_{\log}=2(\alpha+\beta),B_{\log}=\beta+\gamma,K=\mu-\alpha\). For these types the following expression is valid as an **effective aggregate height in this specific box-count budget**, not a uniform per-curve pointwise bound:
\[
 jK+\min\{rD_{\log}-(i-1)(B_{\log}-u),\, iu+2\beta-i(\gamma-\alpha)+\kappa\}.
\]
The first height alternative (degree \(\le i-1\)) is ordinary Note 28. For degree \(i\), good centers admit the improved height by definition and old Note 34 covers the exceptional centers. In the curve cap of Note 28 the height coefficient is \(-c_p\), \(c_p=(2p-1)/(i-r+jp)^2\). For \(p=49/25,3/2\) and these two types \(0<c_p<1/3\). Thus \(d-3\kappa\ge\kappa/3\) pays for \(c_p\kappa\) even where \(\max(0,P_{\rm curve})\) is taken: \(\max(0,P)-t\le\max(0,P-c_p\kappa)\) for \(t\ge c_p\kappa\). The lower-degree alternative can only reduce the improvement that needs paying. There are still at most \(O(X^{R_s+\epsilon})\) persistent root factors per window, including exceptional ones. The nonpersistent cost \(O(X^{2R_s+\epsilon})\) is counted on **all** centers as before. Other types are counted separately by their old bounds on all centers. No mixture with another averaged height on the same curve is needed. The checker still has the existing, already justified lattice/jet mixture only for the distinct \((5,3,3)\) type.

The displayed effective height is concave, so each chosen bound can be interpolated across a whole parameter polytope as in Note 29. After selecting the vertex widths, interpolate \(u\) as a coordinate; do not reapply a nonlinear width choice to interior points. Distinct \(p\)-charts are not mixed across vertices for a single choice.

## 3. Exact finite transfer and its scope

Run `python3 -I -B check_sparse_center_278_825.py` (Python >=3.10, no third-party libraries; repository ref for inputs: Run-Tao/Math-Run 914e14fee30915f6fc8fda9dddc78cf577e356aa). Target \(278/825=1/3+1/275\), width padding \(10^{-7}\), cutoff 34, charts \(49/25,3/2\), unchanged surface parameter \(43/50\). All 24,464 bounded types are tested, along with the degree-\(\ge34\) bound, the separate \(j=1\) and zero/surface budgets. The four original regions have 18 distinct vertices; adding the optional signed-sieve cut gives 39. Both versions pass. Five vertices on each of the two parent regions satisfy every required strict check with margin at least \(3/275>1/100\) (separate nonstrict branch tests are indicated in the code). Exact minimum surface slack is \(5547/234470000000\); degree slack is \(3171869166242479/10214952376860000000\); worst bounded-curve slack is \(13552789018429/3099775464500000000\) at \((4,2,2)\). Independent rerun of an implementation with different padding also passes the actual four-region cover. A previously used 14-vertex *superset* with different proof choices is not claimed here. The scheme of this note with its present parameters does not certify \(1/3+1/276\).

The transfer inherits Note 29's normalization, prior moment and square-sieve coverage, factorial surface and persistence/refinement argument, Note 28's integral quotient point count, Note 30's averaged lattice height and Note 34's integral jets. The calculator does not verify those analytic facts; it verifies finite inequalities under them. Finite expansion tests are not a formal proof or a Lean run. The substantive new part is the loss of possible interval centers for low-height curves, not a change to the conjectured endpoint or an independent proof of the entire global statement.

