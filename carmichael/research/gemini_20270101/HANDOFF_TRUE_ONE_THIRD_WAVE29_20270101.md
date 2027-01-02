# C3 True $1/3$ Research Handoff — Wave 29 (2027-01-01)

- **Scope**: Wave 29 (8 parallel tracks, total **97 completed tracks** across Waves 1–29), executing every killer test from Wave 28 plus a ruthless hostile referee audit of Wave 28 and Codex PR #11 (`C3-Codex-21..22`).
- **Global Unconditional Candidate**: `178/525` (`C3-136`, `PROVED-CANDIDATE`); Codex PR #11 (`2fef040ab4`) holds `179/528` (`C3-Codex-20`, pending external review) and `C3-Codex-21..23` (`VERIFIED` in Track 8). True $1/3$ ($C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$) remains `OPEN`.

---

## Summary Verdict Matrix (Wave 29 — 8 Tracks)

| Track | Target | Verdict | Headline Result |
| --- | --- | --- | --- |
| Track 1 | `C3-382` ($D=E=1$) Route B decoupling cost | **Form (1) `BARRIER` / Form (2) `CONDITIONAL`** | 1D Mellin / Fourier-in-$c$ separates Form (2)'s $K$-oscillating phase at cost **$K^{1/2} = T^{1/6}$** (not $K^1$!), leaving margins $+T^{3/32}$ ($A\tilde{M}_{12}$) and $+T^{47/192}$ ($A m_1$). **Trap caught:** exact Bézout from Form (1) leaves residual $\bmod\,c$ terms $-\frac{Ar_3\overline{q_3}}{c}+\frac{Ar_4\overline{q_4}}{c}$ ($0.419580$ error if dropped). |
| Track 2 | Pascadi (2026, `arXiv:2611.34917`) + $1_Q * 1_Q$ Kuznetsov | `BARRIER` (black-box) / `OPEN` ($d_Q$-specific) | Exact Thm 1.1 verified: saves $N^{1/12}=T^{2/9}$ uniformly for $|a|\ll N^{4/3}=T^{32/9}$ (4.5× short of $N^{3/8}=T^1$); no Motohashi/$d_Q$ upgrade in paper. Cross-coupling in $a = A(\tilde{M}_{12}-\tilde{M}_{34})$ violates Thm 1.1 hypotheses directly. |
| Track 3 | Guth–Maldague (2024) small-cap / $L^6$ decoupling on Codex 23 sliver | **NO-GO (`BARRIER`)** | 3 independent kills: (1) Gaussian bulk $\theta=1/2$ gets **0** saving; (2) short 2D dual box $R_{\mathrm{box}}\in[T^3,T^4]<G^2$ loses to $L^2$ at $\theta=7/12$; (3) 3D moment-curve vs. 2D planar parabola theorem mismatch. |
| Track 4 | Un-squared 6-var signed sum $(a,j,v_1,v_2,k_1,k_2)$ | `BARRIER` (BI/Poisson) / `OPEN` | $\det\mathrm{Hess}(Q)\equiv 0$. Exact 1D Poisson in $j$ or $a$ + geom sum gives $T^9$; Bombieri–Iwaniec double large sieve locks identically at **$T^{17/2}$** across all $G\in(T^{5/2},T^3]$. Breaking $T^{17/2}$ requires cancellation inside $(v_1,v_2,k_1,k_2)$ ($T^1$ saving in Diophantine $R^2$ sum). |
| Track 5 | Vaughan / Heath-Brown primality injection | **NO-GO standalone** | Effective modulus on $v$ stays locked at $m$ ($\sim T^{4.5}$ in `5/14`, $T^4$ in Codex 23; both $>p^{1/2}$). Swapping to $b\sim T^3$ clears Type I ($T^{5.5}$) and LS Type II ($T^{6.75}$), but small moduli/main term still need $D_0\ge T^{1/2}$ from an external twist. |
| Track 6 | Asymmetric `5/14` vertex & HB (2007) `7/20` vertex | **Major correction + `BARRIER`** | At Wave 28's `5/14` vertex $(T^{1.5},T^3,T^3,T^{4.5},T^3)$, HB (2007) Lemma (11) **already gives $T^{6.75}=X^{9/28} < T^7$!** True HB `7/20` tight vertex is **$(T^{2.1}, T^{3.15}, T^{3.15}, T^{4.2}, T^{2.1})$** ($p_i\sim T^{6.3},T^{7.35},T^{7.35}$). Single-$(h,a)$ Bykovskii ($\theta=1/2$) gives $T^{7.5}$ (`5/14`, 0 gain) and $T^{8.4}$ (`7/20`, loses $T^{1.05}$). Also caught sign typo in HB (2007) eq. (9) (`+ha`, not `-ha`). |
| Track 7 | `C3-400` upstream pre-completion pivot | **NO-GO on naive pivots** | Multiplicative inverse $\overline{m_0}\pmod{q_0}$ is **already destroyed at Step B** (reciprocity + $(v,w)$-completion mod $m_0$), before $q$-Poisson. Idealized CS diagonal on $(q,a,d)$ caps at **$-4.50$** ($\delta=0$) / **$-4.60$** ($\delta=0.1$) $< -5$. |
| Track 8 | Hostile Referee (Wave 28 + Codex PR #11) | **`VERIFIED` / `GAP` / `FLAW`** | **`C3-Codex-21` & `C3-Codex-22` fully `VERIFIED`** (scripts rerun, exit 0, exact match, induction constant-free, $b\to 0$ smooth). Wave 28 CRT sign `VERIFIED` (2,052/2,052); `121/96` arithmetic `VERIFIED` (but flags dropped $(1_Q*1_Q)(c)$ & $\mu(d)$ level-$d^2$ penalties); `271/192` flagged `GAP` (not reproduced); `C3-400` NO-GO `VERIFIED`. |

---

## Top Structural Insights from Wave 29

1. **Key Correction on the True Elementary Bottleneck (Track 6)**:
   - On strictly balanced $n_i \sim T^7$, $E_1 = BM = T^7$ already closes $1/3$.
   - On the `5/14` vertex $(T^{1.5}, T^3, T^3, T^{4.5}, T^3)$, Heath-Brown (2007) Lemma (11) ($A^{1/2}BC$) **already gives $T^{6.75} = X^{9/28} < T^7$**!
   - The **actual Heath-Brown `7/20` tight vertex** is $(A, B, C, M, K) = (T^{2.1}, T^{3.15}, T^{3.15}, T^{4.2}, T^{2.1})$, i.e. $(p_1, p_2, p_3) \sim (T^{6.3}, T^{7.35}, T^{7.35})$, where $E_1 = E_2 = A^{1/2}BC = A^2 B^{1/2}C^{1/2} = T^{7.35}$.
2. **`C3-382` ($D=E=1$) Route B Narrowed Precisely (Tracks 1, 2, 8)**:
   - 1D Mellin inversion separates the archimedean $K$-oscillating phase at cost $K^{1/2} = T^{1/6}$ (retaining $+T^{3/32}$ margin on $T^{121/96}$).
   - **Three exact open blockers remain** before Route B can be unconditional: (i) the residual $\bmod\,c$ terms $-\frac{Ar_3\overline{q_3}_{c}}{c}+\frac{Ar_4\overline{q_4}_{c}}{c}$ from exact Bézout, (ii) the binary-convolution weight $(1_Q * 1_Q)(c)$ and coprimality level-$d^2$ penalty flagged by Track 8, and (iii) absorbing the Mellin twist $c^{-it}$ ($|t| \ll K = T^{1/3}$) inside DI Kuznetsov at cost $< T^{3/32}$.
3. **All Downstream Shortcuts on `C3-Codex-23` & `C3-400` Closed (Tracks 3, 4, 5, 7)**:
   - `C3-Codex-21` & `C3-Codex-22` are completely rigorous (`VERIFIED` in Track 8).
   - Guth–Maldague $L^6$ decoupling, primality injection alone, BI double large sieve on $(a, j)$, and pre-$q$-Poisson pivots on `C3-400` all hit hard mathematical walls.
   - Any breakthrough on `C3-Codex-23`'s $T^{1/2}$ sliver must come from **joint $(v_1, v_2, k_1, k_2)$ Diophantine cancellation** in $R^2 = v_1 k_1 + v_2 k_2 - 2\sqrt{v_1 k_1 v_2 k_2}$; any breakthrough on `C3-400` must act **before Step B** and couple $(k, k')$ with $(a, d, v, w, q)$.
