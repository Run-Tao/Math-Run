# Antigravity Round 3 — `C_3(X)` Handoff Summary

- **Date**: 2026-12-31
- **Baseline**: `Run-Tao/Math-Run` `origin/main` @ `089d90749ce36715df245f8caafa27e5dca8178c`; draft PR #7 (`codex/c3-cross-discriminants`) @ `26cd71ad06c27dc6503bfd87066051c2ac2b60d3`
- **Directory Scope**: `carmichael/research/antigravity_r3/` and `carmichael/review/antigravity_r3/` (independent prefix; Round 1/2, Dot, and Codex originals untouched)
- **Status Tags**: Per `COLLABORATION.md` §4 (`PROVED`, `CONDITIONAL`, `REFUTED`, `UNVERIFIED`, `FINITE-CHECK`)

---

## 1. Global Scope Disclaimer

1. **Global unconditional exponent is UNCHANGED**: The strongest internally reviewed global candidate remains
   $$C_3(X) \ll_\varepsilon X^{12/35 + \varepsilon}, \qquad \frac{12}{35} \approx 0.342857$$
   (`C3-Manuscript-v3.0-12-over-35-Companion.tex` + `C3-Manuscript-v2.1-58-over-169.tex`, pending V4.0 self-contained merge and external human peer review).
2. **Every new theorem in Round 3 is a restricted-sector, critical-neighborhood, or exact quantitative barrier result** at the critical boundary $X = T^{35}$, $(A, B, C, M, H, K) = (T^4, T^5, T^5, T^7, T^6, T^3)$ (and small open logarithmic neighborhoods). **No improvement below $12/35$ globally is claimed.**
3. **Formalization scope**: The 4 Lean 4.19.0 files (`47` theorems total) formalize exact finite integer identities, algebraic resultant/Gram relations, and exact rational/piecewise-linear inequalities (`∀ lam`). They do **not** formalize Pila's theorem, Mahler measure, Weil/Deligne bounds, Pólya–Vinogradov, implicit function theorem, or the analytic square sieve. Internal AI hostile cross-review is not external human peer review.

---

## 2. Executive Verdict Table

| Workstream / Result | File | Status | Key Quantitative Result / Audit Note |
| :--- | :--- | :---: | :--- |
| **Phase 1 Audit**: `Codex-05/06/07` + `Dot-C3-98/103/104/108/109` | [Antigravity-R3-Codex05-07-Audit.md](review/antigravity_r3/Antigravity-R3-Codex05-07-Audit.md) | `PROVED` | Hostile audit passed with **0 fatal bugs** (`test_codex05_07_adversarial.py`, exit `0`). |
| **Track B — Theorem 1**: Brill–Gordan / Hodge-star + Toeplitz–Mahler on `Codex-07` | [Antigravity-R3-Farey-Mixed.md](research/antigravity_r3/Antigravity-R3-Farey-Mixed.md) | `PROVED` | Slashes $R_P g G R_D$ threshold from **`43/20 = 2.15` → `63/50 = 1.26`** (ideal $p_{\min} \approx 1.2530035$; margin $> 0.0064$; neighborhood $(\omega,\sigma_0)=(10^{-6},10^{-7})$). |
| **Track B — Theorem 2 (IDEA 5)**: Single-edge first-power elimination | [Antigravity-R3-Farey-Mixed.md](research/antigravity_r3/Antigravity-R3-Farey-Mixed.md) | `PROVED` | 2D $(b,h)/(c,h)$ square-lift + $\operatorname{Res}_\tau(U,L) = -(tB_1^2+wB_1+w^2) < 0$ prunes $P_U, P_V \ge T^{1+\eta}$ with saving $\eta/2$. **Even-$g$ bug caught & fixed** by auditor: `(1,3,5,12,19) → g=2` refuted old parenthetical "`g` always odd"; repaired via odd $b_0+2a$. |
| **Track B — Theorem 3**: `Dot-C3-107` isomorphism & SOS bilipschitz equivalence | [Antigravity-R3-Farey-Mixed.md](research/antigravity_r3/Antigravity-R3-Farey-Mixed.md) | `PROVED` | Canonical $\mathscr{L} \xrightarrow{\sim} \Lambda^\perp_{a;b,c}$, exact $\mathcal{O}$-identities, zero-asymptotic bounds $q_{\min} \asymp T^3 \lambda_1(\Lambda^\perp_{a;b,c})^2$ (verified on `3,898/3,898` tuples). |
| **Track B — Theorem 4**: Unconditional skewed quotient-Gram pruning | [Antigravity-R3-Farey-Mixed.md](research/antigravity_r3/Antigravity-R3-Farey-Mixed.md) | `PROVED` | Valid for rough/prime $a$: prunes $q_{\min} \le T^{17/3-\eta}$ ($\ll_\varepsilon T^{12 - \frac{3}{2}\eta + \varepsilon}$) and $\lambda_1(\Lambda^\perp_{a;b,c}) \le T^{4/3-\eta}$ ($\ll_\varepsilon T^{12 - 3\eta + \varepsilon}$). |
| **Track B — Barriers**: `Dot-C3-75` $D\to\infty$ continuum limit & `C3-107` unfixed-$k/a$ | [Antigravity-R3-Farey-Mixed.md](research/antigravity_r3/Antigravity-R3-Farey-Mixed.md) | `PROVED` | Valid-domain supremum at $w_{\mathrm{opt}} = 2.429251566\dots, u_{\min} = 1.0838349231\dots$ gives $\Delta_{\sup} = 0.5184446976\dots < 4/7$. |
| **Track A — Theorem A1**: `Dot-C3-106` pair-absorption breakthrough | [Antigravity-R3-Separated-Energy.md](research/antigravity_r3/Antigravity-R3-Separated-Energy.md) | `PROVED` | Lowers `23/40 = 0.575` → **`61/120 = 0.508333`** (Relaxed $E_4$; `51/100` certified) and **`101/232 = 0.435345 < 1/2`** (Actual $E_k^{\rm actual}, k \ge 2$; `11/25` certified), forcing exact coprimality $\gcd(b_1\mp b_2, a) = 1$ on balanced semiprimes $a=p_1 p_2$ ($p_1 \ge A^{101/232+\xi}$). Notation refined to $a_0^{\rm sf} = \operatorname{rad}(a_0)/(\operatorname{rad}(a_0), s)$. |
| **Track A — Theorem A2**: $E_2^{\rm TRUE}$–$E_{a,s}$ unification & Fourier slices | [Antigravity-R3-Separated-Energy.md](research/antigravity_r3/Antigravity-R3-Separated-Energy.md) | `PROVED` + `FINITE-CHECK` | Exact integer $F(b) = h_t(b) + tz_s(b)$ (`1516/1516`); unconditional $E_2^{\rm TRUE}(a\mid r, r\ne 0) \ll_\varepsilon X^\varepsilon A^{5/2+4\eta+2\rho+\gamma}$ and composite $d\mid(r,a)$ ($\theta\in(1/2,1]$) $\ll_\varepsilon X^\varepsilon A^{7/2-\theta+O(\eta,\gamma,\rho)}$. **2 proof-text slips in A2(2)(i) caught by referee & patched** (`(k,t_{\rm sf})` cancels $1/|u|$ in Pólya–Vinogradov, $u=0$ main term $\le C/\sqrt{a}=A^{3/4} \ll A^{9/8}$). |
| **Track A — Theorem A3**: Actual-square $E_{\rm same\text{-}a}^{\rm actual}$ prunings | [Antigravity-R3-Separated-Energy.md](research/antigravity_r3/Antigravity-R3-Separated-Energy.md) | `PROVED` | Prunes 6 close-coordinate / large-gcd sectors to $O_\varepsilon(T^{15-\delta+\varepsilon})$. |
| **Track A — Theorem A4**: Four quantitative barriers | [Antigravity-R3-Separated-Energy.md](research/antigravity_r3/Antigravity-R3-Separated-Energy.md) | `PROVED` | $S_{a,v}$ cubic surface ($2r_* \ge 4.7434 \gg 3$), 3D $(x,y,k)$ identity, $(d,e)$ Newton polygon ($f'(1) = \frac{8(1-2\beta)}{9}$), fixed-$s$ $p\nmid r$ $q$-vdC floor $p^{9/8} > p^{7/8}$. |
| **Inspirer Synthesis**: Cross-track ideas & dead-end pruning | [Antigravity-R3-Inspirer-Synthesis.md](research/antigravity_r3/Antigravity-R3-Inspirer-Synthesis.md) | Analysis | Sparked IDEA 1 (`63/50`), IDEA 5 (`1+η`), IDEA 4 (`C3-107` skewed Gram), and Probe P2 (`462.8x` TRUE vs ARTF test); terminated 7 dead ends early. |
| **Phase 2 Hostile Cross-Referee Report** | [Antigravity-R3-Phase2-Referee-Report.md](review/antigravity_r3/Antigravity-R3-Phase2-Referee-Report.md) | Audit | Full verdict table covering Track B, Track A, Lean 4.19.0, and global `12/35` scope. |

---

## 3. Directory Map

### `carmichael/research/antigravity_r3/`
- Reports & logs: `Antigravity-R3-Farey-Mixed.md`, `Antigravity-R3-Separated-Energy.md`, `Antigravity-R3-Inspirer-Synthesis.md`, `Antigravity-R3-Compute-Lean-Log.md`
- Lean 4.19.0 certificates (**47 theorems total**) + build logs:
  - `AntigravityR3_BrillGordan.lean` (13 theorems) + `AntigravityR3_BrillGordan_build.txt`
  - `AntigravityR3_PrimalElim.lean` (12 theorems) + `AntigravityR3_PrimalElim_build.txt`
  - `AntigravityR3_FareyGram.lean` (12 theorems) + `AntigravityR3_FareyGram_build.txt`
  - `AntigravityR3_TrackA.lean` (10 theorems, including `∀ lam` proofs `relaxed_e4_51_100_all_lam` & `actual_ek_11_25_all_lam`) + `AntigravityR3_TrackA_build.txt`
- Verification & probe scripts:
  - `verify_farey_mixed_r3.py`, `verify_track_a_r3.py`, `check_brill_gordan_p1.py`, `check_idea5_primal.py`
  - `probe_p1_p2.py`, `probe_r3_frontier.py`

### `carmichael/review/antigravity_r3/`
- Reports: `Antigravity-R3-Codex05-07-Audit.md`, `Antigravity-R3-Phase2-Referee-Report.md`
- Zero-float adversarial verification scripts: `test_codex05_07_adversarial.py`, `test_brill_gordan_adversarial.py`, `test_theorem2_and_c375_barrier.py`

### Integrity Manifest
- `carmichael/SHA256SUMS_R3`

---

## 4. Verification Summary & Reproduction Commands

All 7 verification Python scripts (`python -B` using `numpy`, `scipy`, `sympy`) and all 4 Lean 4.19.0 certificates (`47` theorems) passed with exit code `0`, zero warnings, zero `sorryAx`/`ofReduceBool`/`trustCompiler` (standard axioms `propext`, `Quot.sound`, `Classical.choice` only).

```powershell
# Run from the carmichael/ directory (requires Python with sympy/numpy/scipy and Lean 4.19.0)
foreach ($s in @(
  'review\antigravity_r3\test_codex05_07_adversarial.py',
  'review\antigravity_r3\test_brill_gordan_adversarial.py',
  'review\antigravity_r3\test_theorem2_and_c375_barrier.py',
  'research\antigravity_r3\verify_farey_mixed_r3.py',
  'research\antigravity_r3\verify_track_a_r3.py',
  'research\antigravity_r3\check_brill_gordan_p1.py',
  'research\antigravity_r3\check_idea5_primal.py'
)) {
  python -B $s
  if ($LASTEXITCODE -ne 0) { throw $s }
}
foreach ($l in @(
  'research\antigravity_r3\AntigravityR3_BrillGordan.lean',
  'research\antigravity_r3\AntigravityR3_PrimalElim.lean',
  'research\antigravity_r3\AntigravityR3_FareyGram.lean',
  'research\antigravity_r3\AntigravityR3_TrackA.lean'
)) {
  lean $l
  if ($LASTEXITCODE -ne 0) { throw $l }
}
```

---

## 5. Dead Ends to Avoid & Round 4 Priorities

### Do Not Repeat (Killed / Barrier-Blocked in Round 3)
1. Asymmetric weights `w_i` / `d_*/L` alone on `Codex-07`.
2. Naive subboxing or 2D real-analytic Taylor on `Codex-07`.
3. Mahler excess-height on `Codex-05`, `Codex-06 §3`, `Dot-C3-75`, or 4-var lifts `(b,c,h,k)` / `(a,b,c,h)`.
4. Pushing `Dot-C3-75` $D\to\infty$ past `0.518445` (exact continuum barrier $< 4/7$).
5. Single-vector `Dot-C3-107` past $\beta = 4/3$ without new two-vector / global input.
6. Fixed-$s$ $p\nmid r$ $q$-vdC on $E_2^{\rm TRUE}$ (diagonal floor $p^{9/8} \gg p^{7/8}$).
7. Fixed-$(a,v)$ cubic surface $S_{a,v}$ unweighted Brill–Gordan ($2r_* \ge 4.7434 \gg 3$).

### Round 4 Priorities (for Dot / Codex / Next Session)
1. **Self-contained `12/35` V4.0 merge**: Merge `V2.1` + `V3.0` with all B.1–B.7 fixes (`Major-Revision-Checklist-12-over-35.md`), compile PDF, and package for external peer review (analytic number theory + Diophantine geometry).
2. **Exploit the new exact-coprimality sector** on balanced semiprimes $a = p_1 p_2$ ($p_1 \ge A^{101/232+\xi}$) and single-edge threshold $P_U, P_V < T^{1+\eta}$ jointly with the skewed-Gram bound $\lambda_1(\Lambda^\perp_{a;b,c}) > T^{4/3-\eta}$.
3. **Target the $p\nmid r$ archimedean lock in $E_2^{\rm TRUE}$**: Because Probe P2 confirms square-root cancellation ($\approx p^{0.52}$) and Theorem A2 kills $a\mid r$ and $d\mid(r,a)$ ($\theta > 1/2$), the remaining open slice for beating $E_2 \ll A^3$ is $p\nmid r$ using the exact carry relation $k = -\operatorname{round}(rs/p^2)$ averaged over $r$ or $s$.
4. **Two-dimensional / multi-vector `C3-107` or `R_P g G R_D < T^{1.26}`**: Combine Theorem 1's `63/50` mixed threshold with Theorem 2's `1+η` prime-power cap and Theorem A1's actual-tuple separation.
