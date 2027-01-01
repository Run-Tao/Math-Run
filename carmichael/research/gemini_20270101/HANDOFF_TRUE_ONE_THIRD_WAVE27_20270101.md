# C3 True $1/3$ Research Handoff — Wave 27 (2027-01-01)

- **Scope**: Wave 27 (3 parallel tracks, total 84 completed tracks across Waves 1–27), attacking the three sharpest remaining $1/3$-barriers:
  1. `C3-382` all-coprime core ($D = E = 1$): full 4-variable Poisson decoupling & bilinear Kloosterman bounds at $N_1 = N_2 = Q = M^{1/2}$.
  2. `C3-400` $\nu \ne 0$ branch: primitive-ray hyperbola 1D $m$-sum bounds & 2-step iterated Cauchy–Schwarz matrix on $(U, V, a, d, k, k')$.
  3. `C3-383` true $\tau \asymp 1$ scale: non-4-comb attacks (asymmetric single-sided B-process + gap-split large sieve).
- **Global Unconditional Candidate**: Unchanged at `178/525` (`C3-136`, `PROVED-CANDIDATE`); true $1/3$ ($C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$) remains `OPEN`.

---

## Track 1: `C3-382` ($D = E = 1$) 4-Variable Poisson Decoupling & Bilinear Kloosterman

- **Exact Symmetric 4-Variable Poisson Phase (`PROVED-CANDIDATE`, SymPy verified)**:
  $$\sum_{j=1}^4 \frac{m_j b_j}{q_j} \equiv \frac{A \widetilde{M}_{12}\overline{q_3 q_4}}{q_1 q_2} + \frac{A \widetilde{M}_{34}\overline{q_1 q_2}}{q_3 q_4} \equiv \frac{A(\widetilde{M}_{12}-\widetilde{M}_{34})\overline{q_3 q_4}}{q_1 q_2} + \frac{A\widetilde{M}_{34}}{q_1 q_2 q_3 q_4} \pmod 1.$$
- **Zero-Frequency Slices (`PROVED-CANDIDATE`)**:
  - The slice $(m_3, m_4) = (0, 0)$ drops the baseline $Q^5/K = T^{19/3}$ to $T^{13/3}$ (beating the target $T^{16/3}$ by $T^1$).
  - Either single zero-frequency slice ($m_3 = 0$ or $m_4 = 0$ alone) already drops $T^{19/3}$ down to the target $T^{16/3}$.
- **Generic $(m_3, m_4) \ne (0, 0)$ & Fixed-$(q_1, q_2)$ Bilinear Kloosterman Wall (`BARRIER`)**:
  - Using the reduced lift $\widetilde{M}_{34}$ keeps the archimedean phase $\le K^{-2} \ll 1$ but re-couples $(q_3, q_4) \pmod{q_1 q_2}$; using the unreduced lift decouples $\pmod{q_1 q_2}$ at the cost of a $K$-oscillating reciprocity coupling $A m_3 \overline{q_4}_{q_3}/(q_1 q_2 q_3)$.
  - At fixed $(q_1, q_2)$ with modulus $M = q_1 q_2 = T^{8/3}$ and ranges $N_1 = N_2 = Q = M^{1/2}$:
    - Standard CS + completion + Weil hits the exact **Pólya–Vinogradov wall** ($0$ saving).
    - The CS diagonal cap saves at most $Q^{1/2} = T^{2/3} = M^{1/4}$, still short of the required $T^1 = M^{3/8}$ saving by $K = T^{1/3}$.
    - Literature bilinear $\mathrm{Kl}_2$ bounds (KMS 2017 $M^{-1/64}$ / $M^{-1/24}$, Shparlinski 2019 $M^{-1/16}$) fall short by $M^{5/16}$–$M^{23/64}$ (and face composite modulus + non-standard kernel obstructions).
  - **Takeaway (`OPEN`)**: Closing the $D = E = 1$ all-coprime core requires genuine **outer averaging over $(q_1, q_2)$** (4-variable reciprocity / Kuznetsov spectral methods / non-abelian amplification), not fixed-modulus bilinear Kloosterman.

---

## Track 2: `C3-400` ($\nu \ne 0$) Primitive-Ray Hyperbola & 2-Step Iterated CS Matrix

- **Exact Primitive-Ray Taylor Expansion (`PROVED-CANDIDATE`, SymPy verified)**:
  $$\Delta\Phi_\nu(m u_0, m v_0) = m\omega_0 - \frac{C_\nu}{m} + \frac{R_3}{m^3} - \cdots, \qquad C_\nu = \frac{d\gamma\nu p}{\sqrt{u_0 v_0}},$$
  with relative cubic ratio $|R_3 m^{-3} / (C_\nu m^{-1})| = \frac{p d\nu}{4 U V} \le \frac{\nu}{4 p T^{3+\delta}}$. For $F = C_\nu/M_0 \sim p H$, the cubic term itself has size $R_3/M_0^3 \sim \nu T^{2 - 7\delta/3} \gg 1$ for generic $\nu \ge 1$.
- **Global 1D $m$-Sum Over Primitive Rays (`BARRIER`)**:
  - Because $M_0 \sim 1$ captures $6/\pi^2 \approx 60.8\%$ of all $(U, V)$ pairs (length-1 $m$-sum with zero 1D oscillation), applying the triangle inequality across primitive rays $(u_0, v_0)$ caps the ratio at **`-3/2`** (`-2` at $M_0 = T^1$), failing to beat `C3-400`'s `-9/4` globally.
  - On the large-$M_0$ tail, Bourgain reaches `-7/2` at $M_0 = T^3$, and for $\mu \ge 3/2$ trivial ray density already achieves `-9/4`.
  - **Takeaway**: Beating `-9/4` at $\nu \ne 0$ requires cancellation **across** primitive rays $(u_0, v_0)$, not solely along radial $m$-rays.
- **2-Step Iterated Cauchy–Schwarz Matrix on $(U, V, a, d, k, k')$ (`BARRIER` / `CONDITIONAL`)**:
  - **Model I ($Y_1^2$ kept outside $\mathrm{CS}_2$, `BARRIER`)**: **0/62** splits clear `-5` (best `-15/4` at $\delta = 0$, `-157/40` at $\delta = 1/10$).
  - **Structural Square-Root Wall (`BARRIER`)**: Any 2-step CS with only square-root cancellation in the innermost off-diagonal $O_2$ is capped at `-15/4` discrete / `-23/6` continuous at $\delta = 0$ — never beating single-step CS!
  - **Model II (both copies of $Y_1$ placed inside $\mathrm{CS}_2$, `CONDITIONAL`)**: **79** splits at $\delta = 0$ (best `-8` on `CS1(k)/(U,V,a,d,k') -> CS2(k)/(Y_1^2,)`) and **163** splits at $\delta = 1/10$ (best `-49/6`) clear `-5` on both diagonals (`Diag1` & `Diag2`), **conditional** on stronger-than-square-root innermost saving $S_{\mathrm{in,req}} = 14$ ($\delta = 0$) / $66/5$ ($\delta = 1/10$).

---

## Track 3: True `C3-383` Scale ($\tau \asymp 1$) Non-4-Comb Attacks

- **Exact Off-Diagonal Gap Vanishing & Asymmetric $u_1$-Gauss Closure (`PROVED-CANDIDATE`)**:
  - At the true `C3-383` scale ($\tau \asymp 1$, $A = B = T^3$, $K = T$, $N = T^4$, $y = T$), **all** off-diagonal gaps $1 \le |n - n'| \ll y = T$ vanish to $O_B(T^{-B})$ unconditionally.
  - Applying an asymmetric B-process to $F_m$ only + exact $u_1$-quadratic Gauss/van der Corput evaluation ($\Psi(\tau_*) = -(r_{\mathrm{diff}}^2/h)\,U_1(U_1+h)$, $\beta = M/A$) yields $T^{6 + 2\alpha}$ for gap dyad $H_u = T^\alpha$:
    - Closes **all $\alpha \le 1$ ($|n - n'| \le T^2$)** at or below the diagonal $T^8$ unconditionally.
    - Closes **all $\alpha \le 5/4$ ($|n - n'| \le T^{9/4}$)** at or below `C3-383`'s Hölder baseline $T^{17/2}$ unconditionally (without needing `C3-394`).
    - Hits `BARRIER` for $\alpha > 5/4$ (reaching $T^{23/2}$ at the top dyad $\alpha = 3$).
- **Asymmetric $v_1$-B-Process & Gap-Split Large Sieve (`BARRIER` / `CONDITIONAL`)**:
  - Asymmetric $v_1$-B-process with ideal full-$A$ linear $v_1'$-saving yields $T^{6 + \alpha}$ (`CONDITIONAL` for $\alpha \le 5/2$), but still hits **`T^9`** (`+1/2` barrier over $T^{17/2}$) at the top dyad $\alpha = 3$ — independently recovering Wave 26's 4-comb barrier.
  - Direct $\mathrm{CS}_k$ reproduces `C3-383`'s $T^{17/2}$ at $\ell = 4$; Gallagher/Sobolev large sieve gives $T^{16 - \ell}$ ($T^{12}$ at $\ell = 4$, `BARRIER`).

---

## Strategic Takeaway After Wave 27

Wave 27 sharpens all three $1/3$ fronts to exact structural thresholds:
1. **`C3-382` ($D = E = 1$)**: Fixed-$(q_1, q_2)$ bilinear Kloosterman is dead (PV wall at $Q = M^{1/2}$); only **4-variable $(q_1, q_2, q_3, q_4)$ outer averaging / reciprocity / spectral Kuznetsov** can supply the missing $T^1$.
2. **`C3-400` ($\nu \ne 0$)**: Radial 1D $m$-sums ($M_0 \sim 1$) and square-root 2-step CS are dead (`-3/2` and `-15/4`); progress requires **cross-ray $(u_0, v_0)$ cancellation** or testing whether Model II's `CS1(k) -> CS2(k)` innermost sum actually has **non-square-root / structural rank-drop saving** ($S_{\mathrm{in}} \ge 14$).
3. **`C3-383` ($\tau \asymp 1$)**: Gaps $|n - n'| \le T^{9/4}$ are now closed unconditionally; the remaining obstruction is purely the **large-gap regime $\alpha \in (5/4, 3]$** ($|n - n'| \in (T^{9/4}, T^4]$), where neither 4-comb nor asymmetric B-process beats $T^9$.
