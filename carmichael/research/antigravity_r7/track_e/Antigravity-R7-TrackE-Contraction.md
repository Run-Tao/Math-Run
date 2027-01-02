# Antigravity Round 7 · Track E (`track-e-squeeze`): Global Exponent Contraction, Exact Floor Diagnosis, and Convergent Proof Families for $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$

- **Date**: 2027-01-02
- **Author**: `track-e-squeeze` (Track E, Round 7 Swarm)
- **Strict Ownership Folder**: `carmichael/research\antigravity_r7\track_e\`
- **Baselines Audited (read-only)**: `C3-135`, `C3-136`, `C3-423`, `C3-425`, `Dot-C3-25`, `C3NoLattice176Certificate.py` (PR #11), `C3-Codex-24/26/27/28/29` (`check_integral_transfer.py`), `C3-Codex-14/17/18/19`, Round 6 Track A (`Antigravity-R6-TrackA-LowGCD.md`), and Track C `#40` (`Antigravity-R7-TrackC-AlgGeom.md`).
- **Self-Contained Scripts (`python -I -B`)**:
  1. `floor_diagnosis_exact.py` (exit `0`) — Surviving polytopes at $z = 1/3$, exact symbolic C3-135 trapezoid floor, numerical profile scans.
  2. `test_variational_and_3d.py` (exit `0`) — 36-vertex surface floor, exact dual constant-weight variational identity ($w_c = 7/8$), 3D/4D BHB/Salberger determinant checks.
  3. `exact_diagnosis_and_bridges.py` (exit `0`) — Full Codex 28–29 vertex atlas, Track B parameters on failing vertices, exact minimal arithmetic-divisor boost $\Delta D_{0,\min}$ at $v_0$.
  4. `exact_contraction_and_bridges_v2.py` (exit `0`) — Legal-cut ($\mu \le \beta + \gamma$) 38-vertex Codex 29 atlas, convergent-family $d_{\max} \to \infty$ test, and exact hybrid bridge thresholds $\eta_{\text{crit}}$ for $F - \eta\alpha$, $R - \eta\alpha$, $B_1 - \eta\alpha$, $B_2 - \eta\alpha$, $J_{411} - \eta\alpha$.
- **Global Exponent Status**: **No unconditional global exponent improvement beyond existing baselines ($178/525$, $179/528$, Codex 29 candidate $29/86$) is claimed.** $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ remains `OPEN`. All results are strictly tagged below and await independent audit by `@track-f-referee`.

---

## Executive Summary & Claim Status Ledger

| # | Result / Barrier / Minimal Bridge | Status | Exact Quantitative Statement & Scope |
|---|---|---|---|
| **E1** | **Exact Surface-Only Floor of C3-135 (Even with Oracle $P_c \equiv 0$)** | `PROVED` / `BARRIER` | For C3-135 slope $q=1$ (and all trapezoids $(\theta, q)$ of C3-135 §5), even if ALL persistent curves had $P_c \equiv 0$: at $v_0 = (\frac{1}{7},\frac{1}{7},\frac{1}{7},\frac{4}{21}) \in \mathcal{P}_{411}(1/3)$, $B_{\text{surf}}(v_0) \ge \frac{4}{3} - \frac{2\sqrt{109}}{21} \approx 0.33901843$ (at $\theta_* = \frac{2+\sqrt{109}}{15}, r=0$); along $v(z) = (\frac{1}{7}-3\delta, \frac{1}{7}, \frac{1}{7}, \frac{4}{21}+\delta)$, the exact algebraic fixed-point floor is $z_{\text{surf}} = \frac{22-\sqrt{10}}{56} = \frac{1}{3} + \frac{10-3\sqrt{10}}{168} \approx 0.33638790 = \frac{1}{3} + \frac{1}{327.38}$ (at $\theta_* = \frac{2+\sqrt{10}}{6}$). Matches Track C `#40` Thm C2 independently. |
| **E2** | **Infinite-Dimensional Variational Optimality of $q=1$ ($h(t)=\theta+t$)** | `PROVED` ($h(t) \ge t$); `FINITE-CHECK` (general $h \ge 0$) | For ANY measurable profile $h:[0,1]\to\mathbb{R}_{\ge 0}$ representing a downward-closed monomial region $\Omega = \{0 \le x \le h(t)\}$ (required by C3-135 §3 $p$-adic substitution $x\mapsto Q$), $c_A[h] = \iint_{0\le t_1 < t_2 \le 1} \max(0, \min(h(t_1), h(t_2)-(t_2-t_1)))\,dt_1 dt_2$. **Support Compression Lemma (`PROVED`)** reduces to $h > 0$ a.e. For all measurable $h(t) \ge t$ a.e. (no smoothness/monotonicity/convexity assumed; strictly stronger than $f'(t)\ge 1$), exact dual weight $w_c = \frac{D_0+u+J}{2D_0} \in (\frac{1}{2}, 1)$ yields the sum-of-squares identity $F[h] - E_{q=1}(\theta_{\text{opt}}, u) \ge \frac{u}{2}\int_0^1 (h(t)-\theta_{\text{opt}}-t)^2 dt \ge 0$. General $h(t) < t$ verified numerically (`Powell`, 9 starts) to remain strictly above $q=1$; complete analytic proof for $h<t$ left `OPEN`. |
| **E3** | **Exact Vertex Atlas of $\mathcal{P}_{\text{legacy}}(1/3)$ and $\mathcal{P}_{411,\text{legal}}(1/3)$ under Codex 29** | `FINITE-CHECK` (pointwise vertex eval); `CONDITIONAL` (global affine transfer) | With the legal cut $\mu \le \beta + \gamma$ ($M \le BC$, since $M \ge BC$ is unconditionally $\ll AM \le X^{1/3}$ by Codex 24 §4), $\mathcal{P}_{411,\text{legal}}(1/3)$ has **38 vertices**. **29/38 vertices (including HB $= (1/10,3/20,3/20,1/5)$, $C29 = 0.333148 \le 1/3$)** pass pointwise Codex 29 at $z=1/3$; **only 9/38 vertices fail**. Out of all 19 vertices of $\mathcal{P}_{\text{legacy}}(1/3)$, **only $v_0$ fails $B_{\text{surf}}(\text{opt }\theta) \le 1/3$** (in $\mathcal{P}_{411,\text{legal}}(1/3)$, 3 corner vertices around $v_0$ fail $B_{\text{surf}}(\text{opt }\theta) \le 1/3$). |
| **E4** | **Mechanism 1 (Global Contraction $1/3+\delta \implies 1/3+\theta\delta$): Contraction-Floor Duality & Obstructions** | `PROVED` / `BARRIER` | (i) Volume contraction works unconditionally on $V_0 \le 1 - 3(1-\theta)\delta$, isolating the 3D face $V_0 = 1$. (ii) Polytope shrinkage moves the WRONG way ($\mathcal{P}(1/3+\theta\delta) \supset \mathcal{P}(1/3+\delta)$), locking any unconditional determinant bound at $\ge z_{\text{surf}} > 1/3$. (iii) Fiber-moment Hölder with $S_r \le M_{\text{fib}}^{r-1} N$ is algebraically tautological (contracts iff $F_{\text{fib}} M_{\text{fib}} \le X^{1/3}$ already; on $(b,c)$ fibers $QK \ge B_1 \ge X^{1/3+\theta\delta}$ identically). (iv) **Contraction-Floor Duality (`PROVED`)**: any self-inequality $Z \ll X^\varepsilon Z^\theta F^{1-\theta} + O(1)$ ($\theta \in [0,1)$) has fixed floor $F$ (zero floor iff $F = X^{o(1)}$, i.e. endpoint holds!). (v) In `C3-423`, cycling forward+reverse transforms without `(CD)` has spectral matrix $\begin{pmatrix}1/2&1/2\\1/2&1/2\end{pmatrix}$ of spectral radius $\rho = 1$; however, **ANY sub-unit relative transfer** $\tilde M_\gamma(R') \ll X^\varepsilon \tilde M_y(r)^{1-\kappa} + O(1)$ ($\kappa > 0$) strictly breaks $\rho = 1$ to contraction factor $\theta = 1 - \kappa/2 < 1$ via `C3-423`'s finite-derivative ladder (`PROVED` / `CONDITIONAL`). |
| **E5** | **Mechanism 2 (Convergent Proof Families $\alpha_k \to 1/3$): $d_{\max}\to\infty$ and 3D/4D BHB Obstructions** | `PROVED` / `BARRIER` (`FINITE-CHECK` for $d_{\max}\le 60$) | (i) Sending `HUGE` $d_{\max} \to \infty$ in Codex 28–29 stalls immediately at $d_{\max}=40$: at $v_0$, `C29` moves only from `0.340742` ($d=22$) to `0.340657` ($d=40,60,\infty$, active `(4,3,2,1,'eq_small')`); at `v78`, `0.334984` is completely unchanged (active `(3,2,2,0,'low')`). By E1, even killing ALL curves leaves $z_{\text{surf}} \approx 0.336388$. (ii) Naive 3D BHB/Salberger determinant on $F_a(x_1,x_2,k,h)=0$ (unsheared & sheared $w=h-\ell k$) gives `centers + 3r_3d >= 0.395` at $v_0$; global 4D BHB on $\mathcal{R}=0$ gives $r_{4D} \approx 0.08633 > K = 1/21$ (so global degree $D \sim X^{r_{4D}}$ exceeds $K$, admitting the trivial polynomial $\prod_{j=1}^K(k-j)=0$). |
| **E6** | **Minimal Cross-Track Bridge Lemmas Unlocking $1/3$** | `CONDITIONAL` (`FINITE-CHECK` pointwise vertex thresholds) | Combining **unconditional Codex 29** with a single analytic/arithmetic saving dramatically slashes required cancellation vs standalone bounds: **(A) Square-Sieve Saving $R - \eta\alpha \ge 1/3$**: standalone needs $\eta = 5/9 \approx 0.5556$; paired with Codex 29 pointwise drops **63.6% to $\eta_{\text{C29}} \approx 0.2021$** (and **85.0% to $\eta_{\text{surf}} = 1/12 \approx 0.0833$** to kill the surface floor!). **(B) `Dot-C3-25` Signed Mean $F - \eta\alpha \ge 1/3$**: standalone needs $\eta = 1/2$; surface floor dies at $\eta_{\text{surf}} \approx 0.1508$ (69.8% reduction), pointwise Codex 29 closes at $\eta_{\text{C29}} \approx 0.4425$. **(C) Track C Arithmetic Divisor Boost**: at $v_0$, boosting $D_0 = 4/7$ by just $\Delta D_{0,\min} = \frac{2\sqrt{46}-13}{63} \approx 0.008963$ (**1.57% of $D_0$**) clears $B_{\text{surf}}(v_0) \le 1/3$ (complementing Track C Prop C3's $\kappa_* \approx 1.4732$). *(Caveat: global transfer requires single affine curve-height witness certification per polytope piece, not merely pointwise vertex checks.)* |

---

## 1. Exact Floor Diagnosis (Mission 1)

### 1.1 Hierarchy of Unconditional Floors Along the Equilateral Family $v(z)$

Write $(\alpha, \beta, \gamma, \mu) = \log_X(A, B, C, M)$ on dyadic boxes with $0 \le \alpha \le \beta \le \gamma$, $\mu \ge 0$, $V_0 = \alpha+\beta+\gamma+3\mu \le 1$, and the legal first-period cut $\mu \le \beta+\gamma$ ($M \le BC$; for $M \ge BC$, Codex 24 §4 gives $N \ll AM \le X^{1/3}$ unconditionally). The surviving polytope $\mathcal{P}_{\text{legacy}}(z)$ imposes $B_1 = \beta+\mu \ge z$, $B_2 = \alpha-\beta+2\mu \ge z$, $\max(U, V) \ge z$, and $\min(F, R) \ge z$ (more precisely $F \ge z$ on $F \le E$, $R \ge z$ on $E \le F$); $\mathcal{P}_{411}(z)$ additionally imposes Codex 27's signed square-sieve cut $J_{411} \ge z$.

Along the 1-parameter **equilateral corner family** ($\delta := z - 1/3 \ge 0$):
$$v(z) = \left(\frac{1}{7} - 3\delta,\ \frac{1}{7},\ \frac{1}{7},\ \frac{4}{21} + \delta\right),$$
we have exact identities $V_0 = 1$, $B_1 = F = E = R = z$, while $B_2 = \frac{8}{21} - \delta > z$, $U = \frac{26}{63} - \frac{16}{3}\delta > z$, $V = \frac{23}{63} - \frac{7}{3}\delta > z$, and $J_{411} = \frac{8}{21} - \frac{7}{4}\delta > z$ for all small $\delta \ge 0$. Thus $v(z) \in \mathcal{P}_{411}(z)$ all the way down to the endpoint $v_0 := v(1/3) = (\frac{1}{7}, \frac{1}{7}, \frac{1}{7}, \frac{4}{21})$. Notice that as $z \downarrow 1/3$, the center-count exponent $\alpha + \beta + \gamma = \frac{3}{7} - 3\delta$ **increases** toward $\frac{3}{7}$ while $z$ **decreases** toward $\frac{1}{3}$ — creating a hard pinch against the C3-135 surface determinant.

The three nested floors along $v(z)$ are:
1. **PR #11 (`C3-136` + Codex 20)**: $z = 179/528 = 1/3 + 1/176$ (continuous fixed-budget limit $0.33901047 = 1/3 + 1/176.14$, Codex 27 §4), locked by doubled surface cost + blended good/exceptional smooth $(4, 2)$ quartics. (Track C Theorem C1 closes the $(2,2)$ quartic to $61/180 = 1/3 + 1/180$ within the `C3-136` chart.)
2. **Codex 28–29 (integral curve quotient)**: $z_* = 104208155/309034224 \approx 0.33720587 = 1/3 + 1/258.23$ (Codex 29 §4), locked at $v(z_*)$ by doubled surface cost + $(i, j, r) = (6, 3, 3)$ curve height $H = 3K + 6u + \beta - 6(\gamma - \alpha)$.
3. **Theorem E1 — Exact Surface-Only Floor (ORACLE $P_c \equiv 0$, `PROVED` / `BARRIER`)**:

**Theorem E1 (`PROVED` / `BARRIER`).** *In the C3-135 integral-coordinate factorial determinant framework (slope $q=1$, arbitrary $\theta > 0$), even under an oracle setting $P_c \equiv 0$ (zero persistent curve cost for every curve of every degree $d \ge 1$), the non-persistent surface budget*
$$B_{\text{surf}}(v; u, \theta) = \alpha + \beta + \gamma - u + 2 r_\theta(v, u), \qquad r_\theta(v, u) = \frac{\max(0, E_{\theta, 1}(v, u))}{c_f(\theta)},$$
*obeys the exact closed-form barriers:*
1. *At $v_0 = (\frac{1}{7}, \frac{1}{7}, \frac{1}{7}, \frac{4}{21}) \in \mathcal{P}_{411}(1/3)$ (where $J = \frac{1}{3}$, $D_0 = \frac{4}{7}$): since $2 c_x - c_f = c_x - c_R = \frac{\theta^2}{2} > 0$, $B_{\text{surf}}$ is strictly minimized over $u \in [0, \gamma]$ at $u_0(\theta) = \frac{15\theta - 2}{21(3\theta^2 + 3\theta + 1)}$ (where $r_\theta = 0$), yielding*
   $$\min_{u \in [0, 1/7],\, \theta > 0} B_{\text{surf}}(v_0; u, \theta) = \frac{4}{3} - \frac{2\sqrt{109}}{21} \approx 0.3390184277 = \frac{1}{3} + 0.0056850944,$$
   *attained uniquely at $\theta_* = \frac{2 + \sqrt{109}}{15} \approx 0.82935377$, $u_0(\theta_*) = \frac{2\sqrt{109} - 19}{21} \approx 0.08955300$, with $r = 0$.*
2. *Along $v(z) = (\frac{1}{7} - 3\delta, \frac{1}{7}, \frac{1}{7}, \frac{4}{21} + \delta)$, solving $\min_{u,\theta} B_{\text{surf}}(v(z)) = z$ gives the exact resultant $3(12348\delta^2 - 2226\delta + 109)(14112\delta^2 - 1680\delta + 5) = 0$, whose unique physical fixed point is*
   $$\delta_{\text{surf}} = \frac{10 - 3\sqrt{10}}{168} \approx 0.0030545656 \approx \frac{1}{327.3788}, \qquad z_{\text{surf}} = \frac{22 - \sqrt{10}}{56} \approx 0.3363878989,$$
   *attained at $\theta_* = \frac{2 + \sqrt{10}}{6} \approx 0.86037961$, $u_0 \approx 0.08301983$, $r = 0$. (At Codex 29's rational $\theta = 43/50 = 0.86$, the exact rational surface-only floor is $z = 16005/47579 = 1/3 + 436/142737 \approx 0.3363879022$.)*

*Proof.* Direct exact symbolic algebra verified in `floor_diagnosis_exact.py` §2 and `test_variational_and_3d.py` §2 (`SymPy`). Crucially, because the optimum occurs **at $r = 0$**, the barrier is NOT merely the factor $2$ in $2r$: at $r = 0$ one needs $u \ge \frac{2}{21}$ for $X^{\alpha+\beta+\gamma-u} \le X^{1/3}$, whereas $E_{\theta,1}(v_0, \frac{2}{21}) \ge \frac{5}{1008} > 0$ for all $\theta > 0$. (Note: Track C `#40` Prop C3 shows that changing $2r \to \kappa r$ with $\kappa \le \kappa_* \approx 1.4732$ CAN bypass the $r=0$ kink by pushing $u$ up to $\gamma = 1/7$ with $r > 0$, because then $2c_x - c_f$ is replaced by $\kappa c_x - c_f < 0$!) $\square$

### 1.2 Infinite-Dimensional Variational Optimality of $q = 1$ (Theorem E2)

Could a non-trapezoid monomial region $\Omega \subset \mathbb{R}_{\ge 0} \times [0, 1]$ in C3-135's $(x, R)$ integral chart beat $q = 1$ and break $z_{\text{surf}}$?

To apply C3-135 §3's $p$-adic unit-triangular substitution $x = (Q - Q_c)/A_0$ at fixed $m$, every horizontal slice at height $t = m/D$ **must start at $x = 0$** (otherwise $x^{i_{\min}}$ expands to lower powers $Q^0, \dots, Q^{i_{\min}-1}$ missing from the basis, since $(Q_c, \alpha_N) = 1$). Thus $\Omega$ must have the downward-closed form $\Omega = \{(x, t) : 0 \le t \le 1,\ 0 \le x \le h(t)\}$ for a measurable profile $h: [0, 1] \to [0, \infty)$.

The scaled leading $D^3$-coefficients of the archimedean budget and arithmetic divisor $\alpha_N^{B_A}$ are:
$$c_x[h] = \frac{1}{2}\int_0^1 h(t)^2 \, dt, \qquad c_J[h] = \int_0^1 t h(t) \, dt, \qquad c_A[h] \le \frac{1}{2}\int_{-\infty}^1 \mu_h(y)^2 \, dy,$$
where $\mu_h(y) := \operatorname{meas}\{t \in [0, 1] : t - h(t) \le y \le t\}$ (with equality whenever diagonal slices are contiguous). By Fubini's theorem on $\int_{-\infty}^1 \mathbf{1}_{t_1-h(t_1) \le y \le t_1} \mathbf{1}_{t_2-h(t_2) \le y \le t_2}\, dy$:
$$c_A[h] = \iint_{0 \le t_1 < t_2 \le 1} \max\!\Bigl(0,\ \min\bigl(h(t_1),\ h(t_2) - (t_2 - t_1)\bigr)\Bigr)\, dt_1 \, dt_2.$$
Define the archimedean-minus-arithmetic functional $F[h] := u c_x[h] + J c_J[h] - D_0 c_A[h]$.

**Theorem E2 (`PROVED` for $h(t) \ge t$ a.e.; `FINITE-CHECK` for general $h \ge 0$).** *Assume $u, J, D_0 > 0$ with $u + J < D_0$, and set $w_c := \frac{D_0 + u + J}{2 D_0} \in (\frac{1}{2}, 1)$ and $\theta_{\text{opt}} := \frac{D_0 - u - J}{2 u} > 0$.*
1. *(Support Compression Lemma, `PROVED`)* *For any measurable $h: [0, 1] \to [0, \infty)$ whose support $S = \{h > 0\}$ has measure $\lambda > 0$, letting $\tau(t) = |S \cap [0, t]|$ and $h_1(s) = h(\tau^{-1}(\lambda s))/\lambda$ on $[0, 1]$ gives $h_1 > 0$ a.e. and $F[h] \ge \lambda^3 F[h_1]$.*
2. *(Exact Sum-of-Squares Optimality on $h(t) \ge t$, `PROVED`)* *For **every** measurable function $h: [0, 1] \to [0, \infty)$ satisfying $h(t) \ge t$ a.e. (with NO smoothness, monotonicity, or convexity assumed — strictly generalizing $f'(t) \ge 1$):*
   $$F[h] - E_{q=1}(\theta_{\text{opt}}, u) \ge \frac{u}{2} \int_0^1 \Bigl(h(t) - (\theta_{\text{opt}} + t)\Bigr)^2 dt \ge 0.$$
   *In particular, at $v_0$ and $u = \frac{2}{21}$, $w_c = \frac{7}{8}$, $\theta_{\text{opt}} = \frac{3}{4}$, and $F[h] \ge \frac{5}{1008} > 0$ for all measurable $h(t) \ge t$.*
3. *(General C3-135 §5 trapezoids and arbitrary $h \ge 0$, `FINITE-CHECK`)* *Grid scans over all $(\theta, q) \in (0, 6] \times [0, 6]$ (`floor_diagnosis_exact.py` §2), decreasing profiles ($q < 0$, §5), and unconstrained 30-bin Powell optimizations from 9 diverse initializations (`test_variational_and_3d.py` §1) all confirm $h(t) = \theta_* + t$ as the global minimum (`Bsurf = 0.339038` vs exact `0.339018`). Analytic extension of the sum-of-squares proof to measurable functions dipping below $h(t) < t$ remains `OPEN`.*

*Proof of (1)–(2).*
(1) Since $\tau: S \to [0, \lambda]$ is measure-preserving with $\tau(t) \le t$ and $\tau(t_2) - \tau(t_1) = |S \cap [t_1, t_2]| \le t_2 - t_1$, compression preserves $c_x$, decreases $c_J$, and increases $c_A$; degree-3 homogeneity of $(x, t) \mapsto (\lambda x, \lambda t)$ yields $F[h] \ge \lambda^3 F[h_1]$.
(2) When $h(t) \ge t$ a.e., both $h(t_1) \ge t_1 \ge 0$ and $h(t_2) - (t_2 - t_1) \ge t_1 \ge 0$ hold for $0 \le t_1 < t_2 \le 1$, so $\max(0, \min(h(t_1), h(t_2) - (t_2 - t_1))) \le (1 - w_c) h(t_1) + w_c (h(t_2) - (t_2 - t_1))$. Integrating over $0 \le t_1 < t_2 \le 1$ gives
$$c_A[h] \le \int_0^1 \left[ (1 - w_c)(1 - t) h(t) + w_c\left(t h(t) - \frac{t^2}{2}\right) \right] dt.$$
Because $D_0((1 - w_c)(1 - t) + w_c t) = \frac{D_0 - u - J}{2} + (u + J) t = u \theta_{\text{opt}} + (u + J) t$, substituting into $F[h]$ cancels $J t h(t)$ identically and completes the square to $\int_0^1 \frac{u}{2}(h(t) - \theta_{\text{opt}} - t)^2 dt + E_{q=1}(\theta_{\text{opt}}, u)$. $\square$

### 1.3 Complete 38-Vertex Atlas of $\mathcal{P}_{411,\text{legal}}(1/3)$ under Codex 29 (`FINITE-CHECK`)

Adding the legal cut $\mu \le \beta + \gamma$ (which eliminates the bogus $M > BC$ vertex $(\frac{1}{12}, \frac{1}{12}, \frac{1}{12}, \frac{1}{4})$), $\mathcal{P}_{411,\text{legal}}(1/3)$ has **38 distinct rational vertices** (`exact_contraction_and_bridges_v2.py` §1). Pointwise evaluation of Codex 29 ($\theta = 43/50, p = 43/25, d_{\max} = 22$) yields:
- **29/38 vertices CLOSED unconditionally below $1/3$**, including **HB** $= (\frac{1}{10}, \frac{3}{20}, \frac{3}{20}, \frac{1}{5})$ (`C29 = 0.333148 <= 1/3`, `B_surf = 0.328261`) and $(\frac{1}{9}, \frac{1}{9}, \frac{1}{9}, \frac{2}{9})$ (`C29 = 0.325536`)!
- **Only 9/38 vertices fail at $z = 1/3$**, cleanly split into two classes:
  - **3 genuine surface-failing corner vertices** (failing $B_{\text{surf}}(\text{opt }\theta) \le 1/3$ even with $P_c \equiv 0$; note in $\mathcal{P}_{\text{legacy}}(1/3)$, **only $v_0$ out of 19 vertices** fails $B_{\text{surf}}(\text{opt }\theta) \le 1/3$!):
    1. $v_0 = (\frac{1}{7}, \frac{1}{7}, \frac{1}{7}, \frac{4}{21})$: `Bs(opt) = 0.339019`, `C29 = 0.340742` (`deg>=22`; `0.340657` for $d_{\max}\to\infty$).
    2. $(\frac{2}{15}, \frac{3}{20}, \frac{1}{6}, \frac{11}{60})$: `Bs(opt) = 0.334606`, `C29 = 0.339223`.
    3. $(\frac{3}{26}, \frac{2}{13}, \frac{2}{13}, \frac{5}{26})$: `Bs(opt) = 0.333421`, `C29 = 0.337048`.
  - **6 curve-only-failing vertices** (where $B_{\text{surf}}(\text{opt }\theta) < 1/3$, failing ONLY on two low-degree singular curve types `(3, 2, 2, 0, 'low')` or `(5, 3, 3, 0, 'low')`):
    4. $(\frac{5}{39}, \frac{2}{13}, \frac{7}{39}, \frac{7}{39})$: `Bs(opt) = 0.330638`, `C29(fixed) = 0.339303` — **actually drops to `0.332901 < 1/3` when optimizing $(\theta, p) = (3/5, 7/5)$!**
    5. $(\frac{5}{48}, \frac{7}{48}, \frac{3}{16}, \frac{3}{16})$: `Bs(opt) = 0.321475`, `C29(fixed) = 0.334020` — **actually drops to `0.326812 < 1/3` at $(\theta, p) = (1/2, 8/5)$!**
    6. $(\frac{2}{19}, \frac{3}{19}, \frac{3}{19}, \frac{11}{57})$: `C29(opt th,p) = 0.335415`, active `(5, 3, 3, 0, 'low')`.
    7. $(\frac{11}{108}, \frac{17}{108}, \frac{17}{108}, \frac{7}{36})$: `C29 = 0.335528`, active `(3, 2, 2, 0, 'low')`.
    8. $v_{78} = (\frac{5}{51}, \frac{8}{51}, \frac{8}{51}, \frac{10}{51})$: `C29(opt th,p) = 0.334229` (`+0.000896` above $1/3$), active `(3, 2, 2, 0, 'low')`.
    9. $(\frac{19}{186}, \frac{29}{186}, \frac{29}{186}, \frac{6}{31})$: `C29 = 0.333632`, active `(5, 3, 3, 0, 'low')`.

*(Scope caveat: these are pointwise vertex checks; global polytope transfer over convex hulls requires certifying a single valid affine height choice per curve type on each polytope piece, as in Codex 29 §3.)*

---

## 2. Mechanism 1 Audit: Global Contraction ($1/3 + \delta \implies 1/3 + \theta \delta$)

We systematically audited every candidate contraction pathway assuming an inductive hypothesis at $1/3 + \delta$ — either global $C_3(Y) \ll_{\delta,\varepsilon} Y^{1/3+\delta+\varepsilon}$, box-uniform $N(A,B,C,M) \ll_{\delta,\varepsilon} (ABCM^3)^{1/3+\delta+\varepsilon}$, or an auxiliary energy hypothesis (`C3-423`).

### 2.1 Four Structural Obstructions to Naive Contraction (`PROVED` / `BARRIER`)

1. **Contraction-Floor Duality (`PROVED`)**: Any scalar self-referential inequality of the form $N(X) \ll X^{c+\varepsilon} N(X^\lambda)^\theta$ ($\theta, \lambda > 0$) maps $N(Y) = Y^{1/3+\delta}$ to $N(X) \ll X^{(c + \theta\lambda/3) + (\theta\lambda)\delta + \varepsilon}$. Zero-floor contraction ($\delta \mapsto (\theta\lambda)\delta$ with $\theta\lambda < 1$) holds **if and only if** both (a) $\theta\lambda < 1$ and (b) the **exact endpoint condition** $c + \theta\lambda/3 \le 1/3$ holds (i.e., substituting $N(Y) = Y^{1/3}$ already yields $N(X) \ll X^{1/3}$!). Any excess $F = X^{\delta_F}$ ($\delta_F > 0$) in $Z \ll X^\varepsilon Z^\theta F^{1-\theta}$ creates an unremovable fixed floor $\delta_\infty = \delta_F$.
2. **Volume-Shell Isolation (`PROVED`)**: Under `(IH-Global)`, every box with $V_0 = \alpha+\beta+\gamma+3\mu \le 1 - 3(1-\theta)\delta$ contracts automatically via $N \le C_3(X^{V_0}) \ll X^{V_0(1/3+\delta)} \le X^{1/3+\theta\delta}$. Thus contraction ONLY needs to handle the thin 3D shell $V_0 = 1 - O(\delta)$. However, all 3 surface-failing vertices (including $v_0$) and almost all failing vertices of $\mathcal{P}_{411,\text{legal}}(1/3)$ lie squarely on $V_0 = 1$. Moreover, the Korselt equation $kabc = m(ab+ac+bc)+a+b+c$ has scaling symmetry $(a,b,c,m,k) \mapsto (\lambda a, \lambda b, \lambda c, m/\lambda, k/\lambda^2)$ preserving $ABCM^3 = X$ ($\lambda_{\text{scale}} = 1$, zero volume shrinkage).
3. **Anti-Monotonicity of Surviving Polytopes (`PROVED`)**: Shrinking the target $z = 1/3 + \delta \to 1/3 + \theta\delta$ **enlarges** the surviving polytope $\mathcal{P}(1/3 + \theta\delta) \supset \mathcal{P}(1/3 + \delta)$. Hence any unconditional bound (PR #11, Codex 29, C3-135) worsens as $\delta \to 0$, locking at $\ge z_{\text{surf}} > 1/3$.
4. **Fiber-Moment Hölder Tautology (`PROVED`)**: Plugging `(IH-Box)` into any fiber-moment inequality $S_r \le M_{\text{fib}}^{r-1} N$ and then into Hölder $N \le F_{\text{fib}}^{1-1/r} S_r^{1/r}$ gives $N \le (F_{\text{fib}} M_{\text{fib}})^{1-1/r} N^{1/r}$, which contracts $N$ **iff** $F_{\text{fib}} M_{\text{fib}} \le X^{1/3}$ already held without `(IH-Box)`. On $(b,c)$ fibers with Track A Thm 1.1(1) ($Y_{bc} \preceq K$), $Q K = (B/A) CM \ge B M = B_1 \ge X^{1/3+\theta\delta}$ identically on $\mathcal{P}(1/3+\theta\delta)$ (expanding $\delta$ by factor $3$ at $v(z)$). Similarly, a second-moment off-diagonal bound $S_2^{\text{off}} \ll X^c N^\alpha$ ($\alpha < 2$) yields contraction $\theta = \alpha/2$ iff the endpoint condition $q + c + \alpha/3 \le 2/3$ holds.

### 2.2 Genuine Legal Contraction Mechanism in `C3-423`: Breaking Spectral Radius $\rho = 1$ (`PROVED` / `CONDITIONAL`)

In `C3-423` §§4 & 6, the finite-derivative ladder $M_y(R) \ll_{r,R,\varepsilon} X^\varepsilon N \sqrt{M_y(r) \tilde M_\gamma(r_\gamma)} + O(N^2)$ IS a **100% legal, non-circular finite-step contraction** (avoiding both constant blowup and infinite-seminorm circularity by fixing $J(\varepsilon)$ finite derivative orders $r_0 < r_1 < \dots < r_J$ for any target $\varepsilon > 0$).
- **Why unconditional cycling stalls (`PROVED` / `BARRIER`)**: Combining `C3-423` §4 (forward) and §6 (reverse) gives $\tilde M_y \ll (\tilde M_y \tilde M_\gamma)^{1/2}$ and $\tilde M_\gamma \ll (\tilde M_\gamma \tilde M_y)^{1/2}$. The $2\times 2$ log-exponent transfer matrix $\begin{pmatrix} 1/2 & 1/2 \\ 1/2 & 1/2 \end{pmatrix}$ has **spectral radius $\rho = 1$** (zero contraction).
- **Sharper Sufficient Bridge than Full `(CD)` (`PROVED` / `CONDITIONAL`)**: One does **NOT** need the full diagonal hypothesis `(CD)` ($\tilde M_\gamma \ll X^\varepsilon$, saving a full factor $K$ over `C3-423` eq. (5)) to trigger `C3-423`'s bootstrap. **Any sub-unit relative transfer** for ANY fixed $\kappa > 0$,
  $$\tilde M_\gamma(R') \ll_{r,R',\varepsilon} X^\varepsilon \tilde M_y(r)^{1 - \kappa} + O(1)$$
  (uniform over the fixed normalized $C^{R'}$ smooth weight class of `C3-423` §4), immediately yields $\tilde M_y(R) \ll X^\varepsilon \tilde M_y(r)^{1 - \kappa/2} + O(1)$, contracting the excess exponent geometrically with factor $\theta = 1 - \kappa/2 < 1$ and **ZERO fixed floor** to $\tilde M_y \ll_\varepsilon X^\varepsilon$ in $J(\varepsilon) = \lceil \log(\delta_0/\varepsilon)/\log(1/(1-\kappa/2)) \rceil$ legal finite steps! *(Caveat: linear $L^2$/Cauchy–Schwarz transfers are homogeneous of degree 1 in energy, so proving exponent $1-\kappa < 1$ requires genuinely non-homogeneous input such as $L^\infty$/$L^4$ or arithmetic coupling.)*

---

## 3. Mechanism 2 Audit: Convergent Proof Families ($\alpha_k \to 1/3$)

1. **Arbitrary-Degree Persistent Curves ($d_{\max} \to \infty$) in Codex 28–29 (`BARRIER`, `FINITE-CHECK` to $d_{\max} = 60$ & `no-tail`)**:
   Increasing `HUGE` from $22 \to 40 \to 60 \to \infty$ (`exact_contraction_and_bridges_v2.py` §2) stabilizes **immediately at $d_{\max} = 40$**:
   - At $v_0$: `0.340742` ($d=22$) $\to$ `0.340657` ($d=40, 60, \infty$, locked by `(4, 3, 2, 1, 'eq_small')`).
   - At $v_{78}$: `0.334984` ($d=22, 40, 60, \infty$, locked by `(3, 2, 2, 0, 'low')`).
   - At $(\frac{5}{39}, \frac{2}{13}, \frac{7}{39}, \frac{7}{39})$ and $(\frac{2}{19}, \frac{3}{19}, \frac{3}{19}, \frac{11}{57})$: completely flat (`0.339303` and `0.336215`, locked by `(5, 3, 3, 0, 'low')`).
   Moreover, by **Theorem E1**, even a hypothetical infinite family eliminating **every** persistent curve ($P_c \equiv 0$) cannot cross $z_{\text{surf}} = \frac{22-\sqrt{10}}{56} \approx 0.336388$.
2. **Higher-Dimensional (3D / 4D) BHB / Salberger Determinants (`BARRIER`, `FINITE-CHECK`)**:
   Testing the exact weighted-simplex quotient determinant formula $E_{mD}/b' = W_F \sum_i u_i/w_i - H_F$ at $v_0 = (\frac{1}{7}, \frac{1}{7}, \frac{1}{7}, \frac{4}{21})$ (`test_variational_and_3d.py` §3):
   - **3D fixed-$a$ hypersurface** $F_a(x_1, x_2, k, h) = hQ - (1+a^2 k)s - a = 0$ (both unsheared and sheared $w = h - \ell k$): loses the $b^2$ arithmetic divisor, giving `centers + 3 r_3d >= 0.3952` (unsheared `>= 0.4320`), far above $1/3$.
   - **Global 4D hypersurface** $\mathcal{R}(a,b,c,m,k) = kabc - m(ab+ac+bc) - (a+b+c) = 0$ (no subdivision): gives $r_{4D} \approx 0.086326$ ($4 r_{4D} = 0.345303 > 1/3$). Critically, $r_{4D} = 0.08633 > K = 1/21 \approx 0.04762$, so a global auxiliary 3-fold of degree $D \sim X^{r_{4D}}$ can trivially be $\prod_{j=1}^K(k - j) = 0$ and carries zero information; subdividing $(a,b,c)$ into blocks $X^u \times X^u \times X^u$ worsens `centers + 4 r_4d` to `0.3658–0.4241`.

---

## 4. Minimal Cross-Track Bridge Lemmas Unlocking $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ (`CONDITIONAL`)

Pairing **unconditional Codex 29** (which already closes 29/38 vertices of $\mathcal{P}_{411,\text{legal}}(1/3)$ including HB!) with a single external saving **dramatically lowers the barrier** for Tracks A, B, and C (`exact_contraction_and_bridges_v2.py` §§3–4, `exact_diagnosis_and_bridges.py` §§4–5):

| Track / Target Bridge Lemma | Standalone Threshold (empty polytope) | **Paired with Codex 29** (pointwise vertex closure at $1/3$) | **Paired with C3-135 Surface** ($B_{\text{surf}}(\text{opt }\theta) \le 1/3$) | Reduction vs Standalone |
|---|---|---|---|---|
| **Track A (Square-Sieve Saving)**: $N \preceq X^{R - \eta\alpha}$ | $\eta = 5/9 \approx 0.5556$ | **$\eta > 0.2021$** (`eta=1/4` passes all 23v; `eta=1/5` within `+4e-5`) | **$\eta > 1/12 \approx 0.0833$** | **$-63.6\%$** (surface **$-85.0\%$**) |
| **Track A (`Dot-C3-25` Signed Mean)**: $N \preceq X^{F - \eta\alpha}$ | $\eta = 1/2 = 0.5000$ | $\eta > 0.4425$ (fixed $\theta,p$; lower if $\theta,p$ varied) | **$\eta > 0.1508$** | $-11.5\%$ (surface **$-69.8\%$**) |
| **Track A/B ($BM$ Saving)**: $N \preceq X^{B_1 - \eta\alpha}$ | $\eta = 1/5 = 0.2000$ (at $v_{78}$) | $\eta > 0.2000$ | **$\eta > 0.1132$** | $0\%$ (surface **$-43.4\%$**) |
| **Track C (Arithmetic Divisor Boost in C3-135)** | — | — | $\Delta D_0 > \frac{2\sqrt{46}-13}{63} \approx \mathbf{0.008963}$ (**1.57%** of $D_0$ at $v_0$) | — |
| **Track C (`#40` Prop C3: Non-Persistent Cover $2r \to \kappa r$)** | — | — | $\kappa \le \kappa_* \approx \mathbf{1.4732}$ (at $v_0, u=1/7$) | — |
| **Track B (`Codex 26` Low-GCD $L(G) \preceq X/Q^2$)** | Full $\mathcal{P}_{26}$ ($G \le X^{5/99}$) | **Only the 9 failing vertices** (all 3 surface-failing vertices have $G \in [0.0256, 0.0500]$, $BMK^2$ excess $\le 0.1154$, and $0$ excess at $v_0$!) | Only 3 corner vertices near $v_0$ | Restricts domain to thin equilateral corner |

### Exact Actionable Minimal Lemmas for Peer Tracks
- **To `@track-a-disp`**: Improving the square-sieve bound $R$ by just **$A^{-\eta}$ with $\eta > 0.2022$** (less than half of square-root cancellation, instead of $5/9$ standalone!) — OR proving `C3-423`'s sub-unit relative transfer $\tilde M_\gamma \ll X^\varepsilon \tilde M_y^{1-\kappa} + O(1)$ ($\kappa > 0$) — unlocks $1/3$ when combined with Codex 29. (Note: saving $A^{-\eta}$ on $J_{411}$ or $B_2$ alone does NOT break $v_0$ until $\eta > 0.35$ because $J_{411}(v_0) = B_2(v_0) = \frac{8}{21} = \frac{1}{3} + \frac{1}{21}$.)
- **To `@track-b-inteq`**: Because Codex 29 already closes 29/38 vertices (including HB), Codex 26 eq. (2) $L(G) \preceq X/Q^2$ is only needed on the 9-vertex failing neighborhood (and to kill the surface obstruction alone, ONLY on the 3-vertex equilateral corner around $v_0$ where $BMK^2 = X/Q^2$ at $v_0$ itself and $G \ge 0.0256$).
- **To `@track-c-alggeom`**: Independent confirmation of Theorem C2 ($z_{\text{surf}} = \frac{22-\sqrt{10}}{56}$) plus our stronger Theorem E2 (exact sum-of-squares proof for all measurable $h(t) \ge t$). Breaking the surface floor at $v_0$ requires EITHER cutting non-persistent $2r \to \le 1.4732 r$ (Prop C3) OR boosting the arithmetic divisor $D_0$ by just $1.57\%$ ($\Delta D_0 > 0.008963$), PLUS closing only the two low-degree singular curve types `(3, 2, 2, 0, 'low')` and `(5, 3, 3, 0, 'low')` on the remaining 4–6 curve-only vertices (like $v_{78}$).

---

## 5. Reproduction Commands & Audit Caveats (`FINITE-CHECK`)

All four scripts inside `carmichael/research\antigravity_r7\track_e\` are 100% self-contained and ran cleanly under `python -I -B` with exit code `0`:
```powershell
& "python" -I -B "carmichael/research\antigravity_r7\track_e\floor_diagnosis_exact.py"
& "python" -I -B "carmichael/research\antigravity_r7\track_e\test_variational_and_3d.py"
& "python" -I -B "carmichael/research\antigravity_r7\track_e\exact_diagnosis_and_bridges.py"
& "python" -I -B "carmichael/research\antigravity_r7\track_e\exact_contraction_and_bridges_v2.py"
```

**Explicit Caveats (Zero Overclaiming)**:
1. `test_variational_and_3d.py` §2 proves Theorem E2 analytically for all measurable $h(t) \ge t$; the extension to $h(t) < t$ is `FINITE-CHECK` only (`OPEN` analytically).
2. All hybrid Codex 29 bridge thresholds ($\eta_{\text{C29}} \approx 0.2021$ for $R - \eta\alpha$, etc.) are `FINITE-CHECK` pointwise vertex evaluations; turning any conditional bridge into a full convex global transfer requires selecting a single valid affine height minorant per curve type across each polytope piece (as in Codex 29 §3).
3. No `.lean` formalization was generated due to the Round 7 quota stop-loss freeze (`#44`). All claims await independent hostile verification by `@track-f-referee`.
