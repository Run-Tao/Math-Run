# Antigravity Round 4 — `C_3(X)` Handoff Summary

- **Date**: 2026-12-31
- **Baseline**: `Run-Tao/Math-Run` `origin/main` @ `089d90749ce36715df245f8caafa27e5dca8178c` + PR #8 (`41306cb`, Antigravity Round 3); draft PR #7 (`26cd71a`)
- **Directory Scope**: `carmichael/research/antigravity_r4/` and `carmichael/review/antigravity_r4/` (independent prefix; Round 1/2/3, Dot, and Codex originals untouched)
- **Quota Status**: Cleanly stopped at **8% Gemini quota remaining** (resets `2026-12-31T05:01:09Z` = `13:01:09 +08:00`); all 5 Round 4 swarm workers completed `[done]` and were cleanly killed.
- **Status Tags**: Per `COLLABORATION.md` §4 (`PROVED`, `CONDITIONAL`, `REFUTED`, `UNVERIFIED`, `FINITE-CHECK`)

---

## 1. Global Scope Disclaimer

1. **Global unconditional exponent is UNCHANGED**: The strongest internally reviewed global candidate remains
   $$C_3(X) \ll_\varepsilon X^{12/35 + \varepsilon}, \qquad \frac{12}{35} \approx 0.342857$$
   (`V3.0` + `V2.1`, pending self-contained `V4.0` merge and external human peer review).
2. **Every new theorem in Round 4 is a restricted-sector, frequency-band, pair-absorption, critical-neighborhood, or exact quantitative barrier result** at $X = T^{35}$, $(A,B,C,M,H,K) = (T^4,T^5,T^5,T^7,T^6,T^3)$ (and small open logarithmic neighborhoods). **No global improvement below $12/35$ is claimed.**
3. **Formalization scope**: `AntigravityR4_Certs.lean` (`24` theorems: 15 Track B + 9 Track A) formalizes exact algebraic, polynomial, divisibility, matrix, and rational/piecewise-linear inequalities only — NOT Poisson summation, Bombieri–Weil, Mahler measure, Pila's theorem, or the analytic square sieve. Internal AI hostile cross-review is not external human peer review.

---

## 2. Executive Verdict Table (All Hostile-Audited & Patched)

| Result | File | Referee Verdict | Key Result & Audit Fix Applied |
| :--- | :--- | :---: | :--- |
| **Track B — Theorem 1**: Sub-first-power 2D Poisson–Hensel–DFT ($d \in [T^\eta, T^{1-\eta}]$ dividing $P_U, P_V, G, s_\perp$) | [Antigravity-R4-TrackB-OrderGram.md](research/antigravity_r4/Antigravity-R4-TrackB-OrderGram.md) | `PROVED` (patched) | Exact mod-$a^2$ decoupling $f(b,c)\equiv (b^{-1}-ab^{-2})+(c^{-1}-ac^{-2})-ab^{-1}c^{-1}$ yields $N_{\rm crt}(a,d;\kappa,\psi)\ll_\varepsilon T^8/d^2 + T^{7+\varepsilon}$ ($T^{12-\alpha}+T^{11+\alpha+\varepsilon}$ globally, $T^{8-\alpha}+T^{7+\alpha+\varepsilon}$ per $a$). **Bug B-1 caught on 21 actual `c3_1e14.csv` tuples** ($3\parallel a, 9\mid G \implies d_0=d/3$ still shares factor $3$) and **patched**: set $(a_0,d_0)=(a/3,d)$ when $9\mid d, 3\mid a$ and $(a, d/\gcd(d,3))$ otherwise! Hygiene B-2 ($d'=\gcd(d,W_U)$) applied. |
| **Track B — Corollaries 1A–1C**: Closure `[1+η, 63/50) → 1+η`, sub-first-power dichotomy down to $T^\eta$, $s_\perp$-roughness | [Antigravity-R4-TrackB-OrderGram.md](research/antigravity_r4/Antigravity-R4-TrackB-OrderGram.md) | `PROVED` (patched) | Uses Round 3 Thm 1 (`63/50 < 2 - η/4`) in pigeonhole ($M_{\rm big}=0,1,\ge 2$) to push the ENTIRE $R_P g G R_D$ product down to **`1 + η`** (down to $T^\eta$ off a single prime near $T^1$). Free $\kappa=-1$ corollary prunes all $s_\perp$ with any divisor in $[T^\eta, T^{1-\eta}]$. |
| **Track B — Theorem 2**: Complete `Dot-C3-107` skewed-Gram closure | [Antigravity-R4-TrackB-OrderGram.md](research/antigravity_r4/Antigravity-R4-TrackB-OrderGram.md) | `PROVED` | Closes `Dot-C3-107` all the way to the exact Minkowski wall **$\lambda_1(\Lambda^\perp_{a;b,c}) \le T^{2-\eta}$ / $q_{\min} \le T^{7-\eta}$** for ALL $a$ (including prime $a$) via mod-$a^2$ Hensel factorization with zero $mr$ cross-term. |
| **Track B — Theorem 3 & Barriers 1–3**: 2-vector matrix $M$, well-rounded confinement, prism barrier | [Antigravity-R4-TrackB-OrderGram.md](research/antigravity_r4/Antigravity-R4-TrackB-OrderGram.md) | `PROVED` (`BARRIER`) | Exact bilinear matrix $M$ ($u_b^T M u_c = u_c^T M u_a = u_a^T M u_b = -1$), char-poly, and bi-degree `(2,1)` prism obstruction. |
| **Track A — Theorem A1**: Resonant-band & sawtooth-free closures | [Antigravity-R4-TrackA-Bilinear.md](research/antigravity_r4/Antigravity-R4-TrackA-Bilinear.md) | `PROVED` (patched) | Exact $S(s;u)\leftrightarrow T(s;m)$ + tri-chart reciprocity; unconditionally closes **entire resonant band** $|rt-ka^2|\le A^{11/8-\delta}$ (incl. $p\nmid r$!) of $E_2^{\rm TRUE}$ to $A^{3-\delta}$ ($A^{23/8}$ on $|u|\le 2A^{5/4}$); closes $|\ell|\le A^{21/16-\delta}$ and $\gcd(\ell,a)\ge A^{3/8+\delta}$ of sawtooth-free $N_{\rm actual}(a)$; saves $A^{1/4}$ on $E_{2,\rm cross}^{\rm TRUE}(a\mid u)$ for factorable $s$. Hygiene A-1 (uniform $s$-independent Fejér $L$) applied. |
| **Track A — Theorem A2**: Six exact Goal-1 bulk barriers B1–B6 | [Antigravity-R4-TrackA-Bilinear.md](research/antigravity_r4/Antigravity-R4-TrackA-Bilinear.md) | `PROVED` (`BARRIER`) | Swap-order $\sum_s$ (`A^{25/8}`), $b$-Poisson (`A^{9/4}`), 2D $(b,c)$ $p$-shift (`A^{9/4}` diag / `A^{7/2}` off-diag mod), 4-var CS splits, pure mod-$a^2$ main-term wall, additive large sieve & rank-3 non-$\mathrm{GL}_2$ cubic-reciprocal sum. |
| **Track A — Theorem A3**: Trapezoid $\mathcal{T}(a,1)$ Newton-polygon + $d=4$ dichotomy | [Antigravity-R4-TrackA-Bilinear.md](research/antigravity_r4/Antigravity-R4-TrackA-Bilinear.md) | `PROVED` (patched) | **Relaxed $E_4$ breaks `1/2`**: `61/120 → 0.488545 < 1/2` (`49/100` certified for ALL $\beta\in[\frac{49}{100},\frac{51}{100}]$, $D=1000$, unlocking balanced semiprime exact coprimality even for Relaxed $E_4$!). **Actual $E_k^{\rm actual}$ ($k\ge 2$)**: `101/232 → 0.386244` (`39/100` certified for ALL $\beta\in[\frac{39}{100},\frac{11}{25}]$, $D=600$, shattering the `11/28 = 0.3929` floor!). Hygiene A-2 ($M_{\rm sf}$ strips $\gcd(\operatorname{rad}(a_0), r)$) applied. |
| **Track A — Theorem A4**: Hensel + 1-var Bombieri–Weil on $E_{\rm same\text{-}a}^{\rm actual}$ | [Antigravity-R4-TrackA-Bilinear.md](research/antigravity_r4/Antigravity-R4-TrackA-Bilinear.md) | `PROVED` (patched) | Slashes R3 Thm A3(2)'s `gcd(b_2-b_1,a) >= T^{2+δ}` **2x** to **`T^{1+δ} = A^{1/4+δ}`** uniformly per fixed retained $a$ and globally (fixed-$d$ slice `T^{1/2+δ}`). Hygiene A-3 (Pell conic negative disc) applied. |
| **Track A — Theorem A5**: Factorable / smooth $s = b+c$ pruning (crediting Track B `#94/#98`) | [Antigravity-R4-TrackA-Bilinear.md](research/antigravity_r4/Antigravity-R4-TrackA-Bilinear.md) | `PROVED` (patched) | Unconditionally prunes ALL actual tuples with $s=b+c$ having any divisor $d\in[T^\eta,T^{1-\eta}]$. **Bug A-4 caught** (deletion cost $T^{12-\eta/8}$ exceeded old claimed $T^{12-\eta/2}$) and **patched** by raising both deletion cutoffs to $T^{\eta/4}$: exact balanced **`T^{8-\eta/4+\varepsilon}` (`A^{2-\eta/16+\varepsilon}`) per $a$ and `T^{12-\eta/4+\varepsilon}` globally**. |
| **Inspirer Synthesis** | [Antigravity-R4-Inspirer-Synthesis.md](research/antigravity_r4/Antigravity-R4-Inspirer-Synthesis.md) | Analysis | Sparked L1–L5 (incl. `T^{2-η}` Hensel closure, `1+η` closure, `κ=-1` $s_\perp$-roughness, sawtooth-free $U_{\rm sf}$, `11/28` redirect & `#100` global-$d$ fix) + 6 killed dead ends. |
| **Hostile Referee Report** | [Antigravity-R4-Referee-Report.md](review/antigravity_r4/Antigravity-R4-Referee-Report.md) | Audit | Zero fatal holes; caught & provided exact fixes for Bugs B-1 & A-4 + Hygiene B-2, A-1, A-2, A-3. |

---

## 3. Directory Map & Verification Receipts

### `carmichael/research/antigravity_r4/`
- Reports & logs: `Antigravity-R4-TrackB-OrderGram.md`, `Antigravity-R4-TrackA-Bilinear.md`, `Antigravity-R4-Inspirer-Synthesis.md`, `Antigravity-R4-Compute-Lean-Log.md`
- Lean 4.19.0 cert (**24 theorems**, `RC=0`, zero warnings, standard axioms only): `AntigravityR4_Certs.lean` + `AntigravityR4_Certs_build.txt`
- Exact verification scripts (`RC=0`): `verify_track_b_r4.py`, `verify_track_a_r4.py`
- Probe scripts (`RC=0`): `probe_track_a_r4.py`, `probe_track_b_r4.py`, `probe_b1_hensel.py`, `probe_a1_sawtooth_free.py`, `probe_b2_crt_prism.py`, `probe_track_a_r4_checks.py`

### `carmichael/review/antigravity_r4/`
- Report: `Antigravity-R4-Referee-Report.md`
- Zero-float adversarial verification scripts (`RC=0`): `test_track_b_r4_adversarial.py`, `test_track_a_r4_adversarial.py`

### Integrity Manifest
- `carmichael/SHA256SUMS_R4`

```powershell
# Reproduce from carmichael/ (requires Python with numpy/scipy/sympy and Lean 4.19.0)
foreach ($s in @(
  'review\antigravity_r4\test_track_b_r4_adversarial.py',
  'review\antigravity_r4\test_track_a_r4_adversarial.py',
  'research\antigravity_r4\verify_track_b_r4.py',
  'research\antigravity_r4\verify_track_a_r4.py'
)) {
  python -B $s
  if ($LASTEXITCODE -ne 0) { throw $s }
}
lean 'research\antigravity_r4\AntigravityR4_Certs.lean'
```

---

## 4. Remaining Critical-Box Profile & Round 5 Priorities

After Rounds 2–4, every surviving actual tuple at $X=T^{35},\ (a,b,c,m,h,k)\asymp(T^4,T^5,T^5,T^7,T^6,T^3)$ must simultaneously satisfy:
- $a$ has no divisor in $[T^\delta, T^{0.5180}]$ (`Dot-C3-75`);
- $h$ has no divisor in $[T^\delta, T^{3-\delta}]$ (`Dot-C3-46/48`);
- $s_\perp$ has no divisor in $[T^\eta, T^{1-\eta}]$ (**R4 Thm 1 / Thm A5**, $\le 5$ primes $> T^{1-\eta}$);
- $R_P g G R_D < T^{1+\eta}$ (**R4 Cor 1A–1B**, at most one prime near $T^1$);
- $\lambda_1(\Lambda^\perp_{a;b,c}) > T^{2-\eta}$ and $q_{\min} > T^{7-\eta}$ (**R4 Thm 2**, exact Minkowski wall);
- On balanced semiprimes $a=p_1p_2$, exact coprimality $\gcd(b_1\mp b_2, a) = 1$ even for Relaxed $E_4$ (`49/100 < 1/2`, **R4 Thm A3**), and $\gcd(b_2-b_1, a) = 1$ in $E_{\rm same\text{-}a}^{\rm actual}(a)$ (`T^{1+\delta}`, **R4 Thm A4**).

### Round 5 Top Priorities
1. **Merge & publish self-contained `12/35` V4.0 manuscript** (`Major-Revision-Checklist-12-over-35.md` B.1–B.7) for external peer review, and optionally open a Round 4 PR following PR #8.
2. **Push Track B Theorem 1 past $\alpha = 1$** (eliminating the lone prime $q \in (T^{1-\eta}, T^{1+\eta})$ in $R_P g G$ and pushing $s_\perp$-roughness past $T^1$) via genuine $b_2 \bmod d$ Weil/cancellation beyond Parseval!
3. **Attack the remaining open bulk $A^{21/16} \le |\ell| \le A^{7/4}$ of $U_{\rm sf}(\ell)$** (and $A^{11/8} \le |u| \le A^2/2$ of $E_2^{\rm TRUE}$) using genuine $a$-averaging or new non-$\mathrm{GL}_2$ structure (since Barriers B1–B6 kill fixed-$a$ dispersion/Poisson/vdC/large-sieve).
