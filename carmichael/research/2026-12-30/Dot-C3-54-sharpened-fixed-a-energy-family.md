# C3-54 — Sharpened conditional fixed-a energy exponent family

**Status (2026-12-30):** exact conditional exponent transfer, independently AI cross-reviewed and coefficient comparisons independently checked. The fixed-a energy saving required below is **unproved**. This note extends C3-50 using existing C3-25/38/40 bounds and does not change the unconditional candidate \(12/35\).

## 1. Input and scope

Use C3-50's unit-filtered relaxed candidates containing every actual tuple and define \(E_{\rm same-a}=\sum_{a,\Delta}n_a(\Delta)^2\). Assume
\[
E_{\rm same-a}\ll_\varepsilon MC\,K^\kappa X^\varepsilon,\qquad 0\le\kappa\le1,\quad K=M/A,
\]
only in the **surviving difficult boxes** at the corresponding target. Do not require this in boxes already disposed of by established bounds, especially \(M\ge BC\), for which C3-50 exhibited explicit counterexamples to an all-box input. The \(\kappa=1\) estimate follows from the divisor bound, but none of the \(\kappa<1\) estimates is established.

From \(N_{\rm box}\ll\sqrt{AC E_{\rm same-a}}\), the hypothetical local exponent is
\[
J=F-\frac{1-\kappa}{2}(\mu-\alpha),
\]
where the notation below is exactly that of C3-40:
\[
\begin{gathered}
Y=\alpha+\beta+\gamma+3\mu\le1,\quad B_1=\beta+\mu,\quad B_2=\alpha-\beta+2\mu,\\
U=2\alpha+2\mu/3,\quad V=\alpha+(\beta+\gamma+2\mu)/3,\quad
F=\gamma+\mu,\\
R=\alpha/6-\beta/2+2\gamma/3+3\mu/2,\quad
N=(9\alpha+5F)/8,\quad Z_-=3\alpha-F .
\end{gathered}
\]
Only boxes with \(M<BC,\ B_1,B_2>\tau,\ \max(U,V)>\tau,\ R>\tau\) need be considered; boxes below the target in any other proved bound may also be removed. The original optimized sieve bound \(R\) is valid throughout this old-live domain by C3-25 §1 (raw divisor fallback when needed). For the dense U branch and \(\tau\ge302/881\), C3-40 checked the extension of C3-38 determinant subdivision and its exceptions/rank terms to this entire required range, with the old \(L_2\) bound disposing of boxes below target. No determinant extension to a lower target is asserted.

## 2. Exact transfer identities

All coefficients below are exact; every subtracted coefficient is nonnegative for \(0\le\kappa\le1\):
\[
\begin{aligned}
2J&=(135+9\kappa)Y-(186+12\kappa)B_1-(102+6\kappa)R-(104+8\kappa)N,\\
38J&=(69-21\kappa)Y-(102-36\kappa)B_1-(66-30\kappa)R-(13+\kappa)Z_-,\\
60J&=(124-32\kappa)Y-(172-56\kappa)B_1-(39+3\kappa)U-(96-48\kappa)R,\\
8J&=8Y-(12-2\kappa)B_1-3\kappa U-(4-2\kappa)B_2,\\
10J&=(51-3\kappa)Y-(59-7\kappa)B_1-(39+3\kappa)V-(42-6\kappa)R,\\
14J&=(14+4\kappa)Y-(21-\kappa)B_1-12\kappa V-(7-\kappa)B_2 .
\end{aligned}
\]
On the corresponding live boxes \(J\) and the displayed counting exponents must be at least the target. In the sparse branch only \(Z_-\ge0\) is required (not \(Z_-\ge\tau\)). With \(Y\le1\), the respective six bounds are
\[
\begin{aligned}
\tau_N&=(135+9\kappa)/(394+26\kappa),&
\tau_S&=(69-21\kappa)/(206-66\kappa),\\
U_1&=(124-32\kappa)/(367-101\kappa),&
U_2&=8/(24-\kappa),\\
V_1&=(51-3\kappa)/(150-10\kappa),&
V_2&=(7+2\kappa)/(21+5\kappa).
\end{aligned}
\]
The coordinating agent checked the constant and \(\kappa\)-linear coefficient vectors of all six identities independently in exact integer arithmetic (multiply all four-coordinate forms by 24 to clear denominators), and the cross-multiplied numerators below.

The \(U\)-pair comparison is \(4(5-8\kappa)(2-\kappa)\); the \(V\)-pair comparison is \((3-5\kappa)(7-\kappa)\). The numerator of \(U_2-V_2\) is \(\kappa(2\kappa-1)\). Moreover \(U_2-V_1\) has numerator \(-24+43\kappa-3\kappa^2\), positive and increasing on \([3/5,1]\); \(U_1-V_1\) has numerator \(-117+212\kappa+17\kappa^2\), positive and increasing on \([5/8,1]\). The dense identity has
\[
\operatorname{num}(\tau_N-U_1)=(53-77\kappa)(\kappa+13),\quad
\operatorname{num}(\tau_N-\tau_S)=48(1-\kappa)(\kappa+13),\quad
\operatorname{num}(\tau_N-V_1)=12(1-\kappa)(\kappa+13).
\]
Hence the envelope from the U/V pairs followed by the determinant branch is
\[
\boxed{\tau(\kappa)=
\begin{cases}
(7+2\kappa)/(21+5\kappa),&0\le\kappa\le1/2,\\
8/(24-\kappa),&1/2\le\kappa\le5/8,\\
(124-32\kappa)/(367-101\kappa),&5/8\le\kappa\le53/77,\\
(135+9\kappa)/(394+26\kappa),&53/77\le\kappa\le1.
\end{cases}}
\]
At \(\kappa=53/77\), the dense target is \(302/881\), exactly the lower edge of the verified C3-40 determinant range. The dense expression always exceeds or equals that edge on the interval where it is used; the sparse and V branches are accounted for by the inequalities above. All other pieces use only bounds already valid on the full old-live domain. Dyadic summation consequently gives the conditional global \(C_3(X)\ll_\varepsilon X^{\tau(\kappa)+\varepsilon}\).

## 3. The inverse family

This envelope is continuous and strictly increasing in \(\kappa\); its endpoint values are \(1/3\) and \(12/35\). In particular **any fixed \(\kappa<1\)** in the surviving-box energy hypothesis would give a strict improvement over \(12/35\). For a target \(1/3+1/n,\ n\ge105\), sufficient values are
\[
\kappa_n=\begin{cases}
(1182-11n)/(n-78),&105\le n\le2643/25,\\
(1101-5n)/(303+5n),&2643/25\le n\le561/5,\\
72/(n+3),&561/5\le n\le141,\\
63/(n-15),&141\le n .
\end{cases}
\]
These are exact inversions, not a guessed sequence. The endpoint \(n=105\) corresponds to the trivial \(\kappa=1\). To establish the endpoint upper bound \(1/3+\varepsilon\), one would need energy estimates for arbitrarily small fixed \(\kappa>0\) on the respective hard domains; no uniformity in \(\kappa\) is necessary for that logical implication, but **no such family has been proved**. The new conditional curve is not part of the 17-page \(12/35\) preprint proof.

For concrete integer targets, \(n=106\) requires \(\kappa\le571/833\approx0.68547\). An arbitrarily tiny fixed saving below \(\kappa=1\) is enough to improve the exponent continuously but is insufficient in general to reach that next integer target.

## Verification record

The [Lean certificate](C3SameAEnergy.lean) contains 12 finite integer coefficient identities, splitting each dual identity into its constant and parameter-linear parts. It has been independently compiled twice using Lean 4.19.0, exit 0; see the [build record](C3SameAEnergy-build.txt). This is not a formalization of the open analytic energy estimate or a formal proof of the complete counting theorem.
