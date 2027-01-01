# Antigravity Round 3 — Compute, Probe Lab & Lean 4.19.0 Certification Log

**Date:** 2026-12-30  
**Agent:** `c3-r3-compute-lean`  
**Baseline:** `Run-Tao/Math-Run` `origin/main` @ `089d90749ce36715df245f8caafa27e5dca8178c` (read-only) + local `carmichael/research\codex\` (`C3-Codex-05/06/07`).  
**Tools:** `python -B` (zero-float `fractions.Fraction` / integer assertions for all certificates); Lean 4.19.0 (`lean`).  
**Scope:** Strictly finite arithmetic, exact rational/integer inequalities, algebraic identities, and empirical finite-box probes. **No asymptotic, analytic, Mahler-measure, Weil, or global counting theorem is claimed formalized in Lean.**

---

## 1. Python Probes & Exact Checks

| Script | SHA-256 | Exit | Summary |
|---|---|---:|---|
| [probe_r3_frontier.py](../../research/antigravity_r3/probe_r3_frontier.py) | `05426AFE52896744310774342E3C443DABD39943C1CE5C76BCE31C8621B917CA` | `0` | Exact rational `Codex-07` sensitivity scan + `c3_1e14.csv` / `T^35` box (`T=2.0, 2.3, 2.6`) + `C3-100/106/110` `TRUE` vs `ARTF` probe (`#64`). |
| [probe_p1_p2.py](../../research/antigravity_r3/probe_p1_p2.py) | `3A76EF004091CCE6207BFDF80C9411AE1B426551C1086B927875004B4DAE94D8` | `0` | Probe P1 (content `c0*e | g0 | gcd(P,4t-1)` on 2,848 lifted tuples, `||F~_3||_{coeff,∞}/[bch/(r^2 c0)]` min `0.2482`, finite-`D` Cholesky/Toeplitz check, `63/50` rational budgets) & Probe P2 (`E_{2,off}` & `E_{2,short,off}` & resonant Fourier band `||rs/p^2|| <= 2p^{-3/4}` for primes `23,37,43,67,101`) (`#67`). |
| [check_brill_gordan_p1.py](../../research/antigravity_r3/check_brill_gordan_p1.py) | `63BE52F62C24D98B5FE4539244EDC2328DA7E86794A3F0DD6B360126AE9BDEB2` | `0` | `D=3..200` simplex identities, exact `Fraction` budgets on `[63/50 - 3τ, 302/100]`, adversarial `M(f) >= M(c)` check, exact integer `D=4` Hodge-star primitivity check (`#69`). |
| [check_idea5_primal.py](../../research/antigravity_r3/check_idea5_primal.py) | `7073FC247C4A16AEF1E7D59F93571537DD663F4641B238630AA66D4B383A575E` | `0` | `sympy` identities + `12,011` actual tuples / `15,495` lift & resultant checks for IDEA 5 (`#72`), plus `p=2` root count (`<= 2`). |

### Key Numerical Highlights (`FINITE-CHECK` / `PROVED` exact rational)
- **`Codex-07` baseline (`#64`)**: `τ=1e-5, inv_s27=192451/10^6` ⇒ `p_min = 2.14682640`. Exact ideal (`τ=0`): `(32 - 5√27)/(8 - √27) = 2.1467778545`.
  - Asymmetric `(w1,w2,w3)` / `d_*/L` alone cannot beat `2.15`: 3D LLL shows `ν = (1,1,1)` occurs `640/861` (`c3_1e14.csv`) and `18/42` (`T=2.6`), with `r_*/B_L` max `1.000`.
  - Naive 2D/3D subboxing slopes are positive (`+1.230`, `+1.845`); `C3-75` 2D analytic-Taylor has `B_0/S = 1/r_* = 0.70218 < 1` at `p=2.15`.
- **Probe P1 (`#67`, `#69`)**: `c0*e | g0 | gcd(P, 4t-1)` holds `2787/2787` (`c3_1e14.csv`), `13/13` (`T=2.3`), `48/48` (`T=2.6`); `||F~_3||_{coeff,∞}/[bch/(r^2 c0)]` min `0.2639` / `0.4512` / `0.2482` (med `0.9957` / `0.5977` / `0.8910`, max `1.0000`). Note: `|det(B~,C~,H~)| == bch` held `356/2787` due to LLL non-orthogonality defect (bounded below cleanly).
  - Exact Brill–Gordan budgets (`τ=1e-5, 1/√27 < 192451/10^6`): ideal `p_min = (32 - 5√27)/(10 - √27) = 1.2530035122`; rational critical endpoint `1.2530426621`; at `p = 125997/100000`, margins `(low, 2R, R+w1/3) = (+1.370010, +0.006404, +0.293201)`, exact min `640439313/10^11 > 6/1000`.
- **Probe P2 (`#67`)** (`s ∈ [C, 1.8C], p ∤ s, C = round(p^{5/4})`):
  - `E2off_T` vs `E2off_A`: `p=23` (`28` vs `2376`), `37` (`62` vs `10984`), `43` (`112` vs `17092`), `67` (`244` vs `67920`), `101` (`526` vs `243426`, `462.8x`).
  - `E2sh_T` (`z ∈ [1, ⌈p^{1/4}⌉]`): **`0`** for all 5 primes vs `ARTF` `1162, 3632, 4882, 13190, 46688`.
  - Resonant band `||rs/p^2|| <= 2p^{-3/4}, r ≠ 0`: both `p|r` and `p∤r` in `TRUE` match `√(#b)` (`log_p RMS ≈ 0.47–0.53`, noting `s_stride=2` at `p=101` sampled only even `s`), whereas `ARTF` explodes to `RMS ≈ p^{0.93}` / `max ≈ p^{1.21}`.
- **`Dot-C3-107` check (`#64`)**: `Gr=0`, `adj G = Δrr^T`, `[Wv_b,v_c]=[Wv_c,v_a]=[Wv_a,v_b]=-1` verified `100%` on all `3284` `c3_1e14.csv` tuples and `T^35` boxes (`T=2.0: 6`, `2.3: 23`, `2.6: 62`).
- **`C3-75` continuum barrier (`#77`)**: `u_min = 1.0838349231`, grid `best_w = 2.42930` (exact `2.429251566...` per `#78`), `sup_thr = 0.5184446975 < 4/7 = 0.5714285714`.

### Correction Recorded
- In `#72`, the parenthetical `"(odd, since g is always odd!)"` was **REFUTED** by `@c3-r3-auditor` (`#74`): `(a,b,c,m,k,h) = (1,3,5,12,19,7)` has `U=8, V=22, g=2`. The valid proof that `e_g = gcd(q_g, b_0 + 2a)` is odd is that `2 | g ⇒ b ≡ c (mod 2)` and `gcd(b,c) = 1 ⇒ b` is odd `⇒ b_0 + 2a` is odd. Formalized in `AntigravityR3_PrimalElim.lean` (`even_g_counterexample`, `odd_b_implies_odd_b_plus_2a`).

---

## 2. Lean 4.19.0 Certifications (`47` Theorems Total, All `EXIT=0`, Zero Warnings)

Every file was compiled with `lean`, exited `0` with zero warnings, and `#print axioms` reports only standard axioms (`propext`, `Classical.choice`, `Quot.sound`, or empty) — **zero `sorryAx`, `ofReduceBool`, or `trustCompiler`**.

| Lean File (SHA-256) | Build Log (SHA-256) | Exit | # Thms | Independent Audit |
|---|---|---:|---:|---|
| [AntigravityR3_BrillGordan.lean](../../research/antigravity_r3/AntigravityR3_BrillGordan.lean) (`58DA2257CD10F20C44F342D1ACB009198C21D35030D4FA86107384F22482FF2B`) | [AntigravityR3_BrillGordan_build.txt](../../research/antigravity_r3/AntigravityR3_BrillGordan_build.txt) (`C5319262B68A1D23C2BE8BCC6A0175403B189B41A91C803B74BA97C9DC7B9900`) | `0` | `13` | Recompiled `#74` (`EXIT=0`) |
| [AntigravityR3_PrimalElim.lean](../../research/antigravity_r3/AntigravityR3_PrimalElim.lean) (`9084B1AEFBF674F601896A684425726A88DDAA093297D426813CA3D3580081C7`) | [AntigravityR3_PrimalElim_build.txt](../../research/antigravity_r3/AntigravityR3_PrimalElim_build.txt) (`EAA7108E4A4E181B9E0CEA7082E42D016CD89426F9AC2C63ED2B88DA3BA85909`) | `0` | `12` | Recompiled `#78` (`EXIT=0`) |
| [AntigravityR3_FareyGram.lean](../../research/antigravity_r3/AntigravityR3_FareyGram.lean) (`90CA8761B60F5D70086B6F819F292F1963FB09555A5F6FF4A58ED6EFC063F175`) | [AntigravityR3_FareyGram_build.txt](../../research/antigravity_r3/AntigravityR3_FareyGram_build.txt) (`0977EC42602CB126831A8501A3DA61206D8523940D21607DBA4DEC6147961EDB`) | `0` | `12` | Recompiled `#78` (`EXIT=0`) |
| [AntigravityR3_TrackA.lean](../../research/antigravity_r3/AntigravityR3_TrackA.lean) (`6C495652A44457026902165BCF5F4B58DD2D5A56F3B4ABF93CD086166DD3968D`) | [AntigravityR3_TrackA_build.txt](../../research/antigravity_r3/AntigravityR3_TrackA_build.txt) (`A8C50CA79606C331ED8E9402068462A6C842FC7DEE43F9B7768B349E3986181F`) | `0` | `10` | Pending `#80` audit |

### Theorem Lists
- **`AntigravityR3BrillGordan` (13)**: `simplex_count_diff`, `simplex_weight_diff`, `lift_cubic_anchor`, `edge_sq_identity`, `u_times_q_identity`, `neg_two_a_eval`, `resultant_4t_minus_1`, `rational_majorant_27`, `excess_height_numerator`, `brill_gordan_budgets`, `brill_gordan_budgets_extra_tau`, `brill_gordan_crit_bracket`, `ideal_p_min_bracket`.
- **`AntigravityR3PrimalElim` (12)**: `c_mul_u`, `psi_eq_w_u`, `line_L_eq`, `a2_u_plus_R`, `dpsi_db`, `dpsi_dh_gap`, `resultant_bezout_identity`, `res_quadratic_pos_identity`, `even_g_counterexample`, `odd_b_implies_odd_b_plus_2a`, `four_t_minus_1_odd_pos`, `primal_elim_budget`.
- **`AntigravityR3FareyGram` (12)**: `cofactor_eq_delta_a2`, `gram_kernel_row0`, `farey_adj_formula`, `sos_lower_bound`, `sos_upper_bound`, `norm_wb_pure`, `norm_wc_pure`, `product_wc_conj_wb_imag`, `product_wc_conj_wb_real`, `line_resultant_identity`, `line_resultant_sos`, `skewed_gram_exponents`.
- **`AntigravityR3TrackA` (10)**: `bg2d_count_diff`, `bg2d_weight_diff`, `g_shift_expansion`, `c02_div_r_integral`, `exact_ideal_thresholds`, `relaxed_e4_51_100_all_lam`, `relaxed_e4_51_100_exact_margin`, `actual_ek_11_25_all_lam`, `actual_ek_11_25_exact_margin`, `threshold_ordering`.
