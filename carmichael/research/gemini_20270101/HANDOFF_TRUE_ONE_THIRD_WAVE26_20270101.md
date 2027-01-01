# Carmichael $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ — Wave 26 Handoff (`2027-01-01 20:07`)

## 1. Remote Status
- `dot/c3-reviewed-20270101` remains at `022cefdb10` (`C3-400`); global unconditional candidate remains `178/525` (`C3-136`).

## 2. Wave 26 Track 3 — Hostile Referee Audits of Wave 25 Claims
- **Audit 1 — Wave 25 Track 2's 4-Comb Reduction vs. True `C3-383` Scaling: `TRAP` (Fatal Scale Mismatch — RETRACTED)**:
  - `C3-383` (`9fe529b656`, lines 112–114) defines $F_m(\tau)$ on **$\tau \asymp 1$**, **NOT** $\tau_0 = y/A$ ($T^{-2}$ at balance).
  - At the **true `C3-383` scale ($\tau \asymp 1$)**: $U_{\rm len} = A = T^3$, $R_{\rm len} = N = T^4$, $\delta_{\rm norm} = (AN)^{-1} = T^{-7}$, and the 4-comb off-diagonal heuristic is **$T^9 = N^2 y$**, exceeding the diagonal $T^8$ by $y$ and **worse** than `C3-383`'s proven Hölder $T^{17/2}$ by $\sqrt{y}$. Wave 25 Track 2's apparent $T^5 < T^6$ off-diagonal saving was purely an artifact of $\tau_0 = y/A$.
- **Audit 2 — Wave 25 Track 1's $\nu = 0$ Divisor-Weyl Bound: `CONFIRMED` (Strengthened to $T^{-3 - \delta/3}$)**:
  - Completely rigorous on the large-$\sigma$ branch ($\sigma \ge T^\eta/L_0$, fixed mode $\nu = 0$): $\alpha/D_s \asymp pK\sigma/\rho \gg T^\eta > 1$ strictly forces $n = b d_* > 0$, and the real-interval divisor count $O_\varepsilon(X^\varepsilon L(1+2D_s/M))$ has zero hidden loss.
  - Including the single-mode factor $p^{-1}$ ($C_0^{-1} = \rho^{1/3}$ at $p \sim C_0$), the combined $\nu=0$ ratio to raw broad scale is **$B^{-1/2} K^{-3/2} \rho^{-3/2} C_0^{1/2} = T^{-3 - \delta/3}$** at $C_0 = \rho^{-1/3}$ (saving $T^{-3/4}$ at $\delta=0$ and $T^{-11/15}$ at $\delta=1/10$ over `C3-399`/`C3-400`; small-$\sigma$ branch gives $T^{-3/2}$ at $\delta=0$ and $T^{-5/4}$ at $\delta=1/10$).

## 3. Wave 26 Track 1 — Standalone Farey Bound on Toy-Scale $E_\delta(\mathcal{U}, \mathcal{R})$ (`PROVED-CANDIDATE` standalone / `TRAP` for `C3-383`)
- Proved unconditionally for the $\tau_0 = y/A$ box ($u_i, v_i \sim y, r_i \sim y^2, |\theta|\le 1$): exact multiplicity $M(P, Q) \ll_\varepsilon y^\varepsilon \min(y^2, y^4/Q)$ + Farey spacing $1 + 8 Q_0^2 \delta$ yields $E_\delta(\mathcal{U}, \mathcal{R}) \ll_\varepsilon y^{4+\varepsilon} + y^{10+\varepsilon}\delta$ (sharp up to $y^\varepsilon$ at $\theta = 0$; brute-force checked to $y = 8$, $M(1, Q)$ to $y = 20$).
- **Scope**: Because Track 3 proved `C3-383` operates at $\tau \asymp 1$ (not $\tau_0 = y/A$), this bound does **not** close `C3-383`'s $T^{1/3}$ window. Fourier exponent-pair attack (`sup|U|^2 L^2(R)`) also hits a `BARRIER` at $\alpha \in [355/64, 6]$.

## 4. Wave 26 Track 2 — Joint Dual-Carrier `(U, V)` Analysis on `C3-399`/`C3-400`
- **Exhaustive 64-Split CS Matrix including `(U, V)` (`PROVED-CANDIDATE` ceiling / `BARRIER` to `-5`)**:
  - **44 / 64** partitions strictly beat Wave 25's `-5/2` single-CS ceiling; discrete optimum is **`-15/4`** (4 tied splits: `CS(U,a,d)/(V,k,k')`, `CS(V,a,d)/(U,k,k')`, `CS(U,V,a)/(d,k,k')`, `CS(U,V,d)/(a,k,k')`; continuous optimum `-23/6`).
  - **0 / 64 reach `-5`** (`BARRIER`: hard deficit `5/4` discrete / `7/6` continuous — iterated CS or non-CS/spectral methods are required to reach `-5`).
- **Concrete Non-Circular Tests**:
  - Single-tuple $U$-Poisson confirmed `CIRCULAR` (returns identically to `C3-384` (6) $V(D/d - DD'/(ds))$).
  - On `CS(U,a,d)/(V,k,k')`, 1D-$U$ vdC3 gives only `-5/3` under CS square root (`BARRIER`); beating `C3-400` (`-9/4`) requires $> T^{3/2}$ from joint $(U,a,d)$.
  - On `CS(U,V)/(a,d,k,k')` (ceiling `-3`), SymPy proves $\det\operatorname{Hess}(\Delta\Phi_0(U,V)) \equiv 0$ and **exact primitive-ray linearity** $\Delta\Phi_0(m u_0, m v_0) = m(\alpha u_0 + \beta v_0 - 2\gamma\sqrt{u_0 v_0})$ (`PROVED-CANDIDATE` identity, non-circular; conditionally reaches `-3` at $\nu=0$; at $\nu\ne 0$ acquires hyperbola $-C_\nu/m$ of phase size $pH \gg 1$, `OPEN`).
