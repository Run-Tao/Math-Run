# C3-122: Strict global improvement via the recentered critical-box count

**Unconditional upper-bound proof candidate, 31 December 2026.** Combining the prior internally reviewed analytic estimates and the new independently cross-audited [C3-121](C3-121-recentered-generic-critical-prism.md) uniform actual count gives
\[
 \boxed{C_3(X)\ll_\varepsilon X^{12/35-10^{-9}+\varepsilon}.}
\]
The exponent is deliberately conservative and explicit. No RH, GRH, or unproved square-sieve/energy hypothesis is used. The proof relies on the previously internally reviewed C3-14/25/37/38/40 analytic chain and C3-45 localization, as well as C3-121; external human review of the entire chain remains pending. It is not the \(1/3\) endpoint.

## 1. Live boxes and transferred range

Use \(X\)-log coordinates \((\alpha,\beta,\gamma,\mu)\) for the normalized parameters, \(0\le\alpha\le\beta\le\gamma,\ \mu\ge0,\ Y=\alpha+\beta+\gamma+3\mu\le1\). Put
\[
 B_1=\beta+\mu,\quad B_2=\alpha-\beta+2\mu,\quad
 F=\gamma+\mu,\quad E=(\alpha-3\beta+5\mu)/2,\quad R=(2F+E)/3,
\]
\[
 U=2\alpha+2\mu/3,\quad
 V=\alpha+(\beta+\gamma+2\mu)/3,\quad
 L_1=3\alpha,\quad L_2=\alpha+2F/3,\quad N=(9\alpha+5F)/8.
\]
The extended analytic numerical range was already proved and independently checked in [C3-40 §2](../2026-12-30/Dot-C3-40-wing-parametric-extended-transfer.md), at every target \(z\ge t_*=302/881\). Its positive width, minor, horizontal, vertical, and zero-resultant margins and adaptive exception budgets are obtained by exact vertex inequalities; the dense subdivision's determinant margins are also strictly positive, the large-gcd term is below \(t_*\), and the rank term is absorbed in \(N\) on \(F\ge3\alpha\). The new local proof is not being used to extend those old analytic arguments beyond that checked range.

Set \(z_0=12/35,\ \epsilon_0=10^{-9},\ z=z_0-\epsilon_0\). Then \(z>t_*\). The old divisor, moment, sieve and lattice/subdivision estimates of C3-25/37/38/40 apply as stated. By [C3-45 §1](../2026-12-30/Dot-C3-45-wing-localization-and-carry-energy.md), every remaining box lies in at least one of the branches with the following live exponents (each \(\ge z\)):
\[
 (B_1,R,L_1),\quad (B_1,R,V),\quad
 (B_1,L_2,F)\quad(E\ge F),\quad (B_1,R,N).
\]
This is the existing quantitative localization at the lower target, not an inference from equality in the former five-vertex dense region alone.

## 2. Exact concentration, including old discarded branches

Writing \(d=1-Y,\ x=B_1-z,\ r=R-z\), let \(g=\gamma-\beta\ge0\). In the dense branch with \(n=N-z\ge0\), exact inversion gives
\[
\begin{aligned}
 \alpha&=-40Y+55B_1+30R+32N,&\beta&=31Y-42B_1-24R-24N,\\
 \gamma&=103Y-142B_1-78R-80N,&\mu&=-31Y+43B_1+24R+24N.
\end{aligned}
\]
The order constraint yields \(72d+100x+54r+56n\le210\epsilon_0\). C3-45 then bounds the normalized coordinate deviations from \((4,5,5,7)/35\) respectively by \([-117,3]\epsilon_0,[-10/3,90]\epsilon_0,[-10/3,300]\epsilon_0,[-91,7/3]\epsilon_0\).

For the old \(L_1\) branch the slack identity is
\[
 24d+45x+7(L_1-z)+18r+12g=70\epsilon_0;
\]
for the \(V\) branch it is \(24d+31x+21(V-z)+18r+5g=70\epsilon_0\). With the inverse coordinates of C3-45 these give absolute deviations at most \(25\epsilon_0/3\) and \(20\epsilon_0\). In the raw branch \(F\le E\),
\[
 24d+33x+21(L_2-z)+16(F-z)+6(E-F)=70\epsilon_0,
\]
giving deviations at most \(10\epsilon_0/3\). Each exact branch inequality is in the previous 16-declaration Std-only [C3WingLocalization.lean](../2026-12-30/C3WingLocalization.lean); the analytic technical range is separately checked by [C3WingParametric.lean](../2026-12-30/C3WingParametric.lean).

Thus any box not already bounded at \(z\) lies within \(300\epsilon_0\) in each of the normalized logarithmic coordinates from \((4,5,5,7)/35\).

## 3. Apply the new actual count

Set \(T=X^{1/35}\). Multiplying the coordinate deviations by 35 gives at most \(35\cdot300\epsilon_0=0.0000105<10^{-4}\) in each physical \(T\)-log exponent. Therefore every such box lies in the uniform neighborhood established by C3-121. It gives
\[
 N_{\rm box}\ll_\varepsilon T^{11.975+\varepsilon}
 = X^{(479/40)/35+\varepsilon}
 < X^{z+\varepsilon}.
\]
The other boxes are already bounded at \(z\) by the older estimates. Summing logarithmically many dyadic boxes absorbs the logarithmic losses into arbitrary positive exponent loss. This proves the displayed unconditional global upper-bound candidate on the same reviewed baseline chain.

## 4. Finite certificate and significance

The new [C3RecenteredCertificate.lean](C3RecenteredCertificate.lean) (16 declarations, compiled with Lean 4.19.0, [build log](C3-Recentered-Lean-build.txt); C3-40 and C3-45 sources also rerun successfully) checks the strict local determinant parameter comparisons (including perturbation to the chosen neighborhood), the dominant nonpersistent and persistent budgets, the precise localization-radius inequality, the checked analytic target range, and the strict final exponent comparisons. The existing C3-40 and C3-45 finite Lean sources concern the analytic-range arithmetic and linear localization; none of these certificates is a formalization of the full analytic proof.

This is the first explicit strict global improvement in this research series after the earlier \(12/35\) candidate. Its numerical decrement is intentionally small because the transfer is conservative; the new mechanism itself gives a much larger strict saving in the entire central box (C3-121). Obtaining a larger explicit global decrement requires a wider adaptive prism/technical-range certificate, not merely extrapolating the central exponent. The goal \(1/3\) remains open, as does human peer review and novelty certification.
