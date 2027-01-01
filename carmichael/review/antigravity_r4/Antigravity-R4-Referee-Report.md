# Antigravity Round 4 — Independent Hostile Cross-Referee Report

- **Referee:** `c3-r4-auditor` (Hostile Independent Cross-Referee, Antigravity Round 4)
- **Date:** 2026-12-31
- **Baseline:** `Run-Tao/Math-Run` @ `089d90749ce36715df245f8caafa27e5dca8178c` + PR #8 (`41306cb`, Antigravity Round 3)
- **Critical Boundary:** $X = T^{35}$, $(A, B, C, M, H, K) = (T^4, T^5, T^5, T^7, T^6, T^3)$
- **Scope Disclaimer:** **Global unconditional exponent for $C_3(X)$ remains UNCHANGED at $12/35$** (pending V4.0 merge and external human peer review). Every new theorem audited below is a restricted-sector, frequency-band, pair-absorption, or quantitative barrier result at $X = T^{35}$ (and small open logarithmic neighborhoods). Internal AI hostile cross-review is not external human peer review.

---

## 1. Executive Verdict Table (`COLLABORATION.md` §4)

| Track / Target | Result | Referee Verdict | Bugs / Patches Required |
|---|---|---|---|
| **Track B — Thm 1** | Sub-first-power Poisson–Hensel–DFT ($d \in [T^\eta, T^{1-\eta}]$ dividing $P_U, P_V, G, s_\perp$) | **`PROVED` (with 1 proof-step patch)** | **Bug B-1 (real, 2-line fix):** Step 4 claims `d_0 = d / gcd(d, 3)` ensures `gcd(a, d_0) = 1` for $d \mid G$. **REFUTED** on **21 actual C3 tuples** in `c3_1e14.csv` (e.g. `(3,11,20,2,1)`, `(12,25,691,16,2)` with $3 \parallel a$, $G = 9 \implies d_0 = 3$, $\gcd(a, d_0) = 3 \neq 1$). Fix below restores `PROVED` unconditionally. Minor hygiene B-2: note $d' = \gcd(d, W_U) \gg d$ when starting from $d \mid P_U$. |
| **Track B — Cor 1A–1C** | Closure `[1+η, 63/50) → 1+η`, sub-first-power dichotomy down to $T^\eta$, $s_\perp$-roughness | **`PROVED`** (inherits Thm 1 patch) | Pigeonhole ($M_{\rm big} = 0, 1, \ge 2$), pairwise coprimality, R3 Thm 1 `63/50` essentiality, and Cor 1B cofactor bound $u < T^\eta$ (via greedy lemma on $W_*/q$) all independently verified. |
| **Track B — Thm 2** | Complete `Dot-C3-107` skewed-Gram closure ($\lambda_1 \le T^{2-\eta}$, $q_{\min} \le T^{7-\eta}$, all $a$ incl. prime $a$) | **`PROVED`** | All 5 cases (`ell=0`, Case 0 $T^{7+2\beta}$, Case 1, Case 2A $T^{9+\beta}$, Case 2B $T^{6+2\beta}$), exact fiber-lift `d*gcd(d,g0)*q0^2 = g0*a/a1'`, brute-force fiber count on squareful/even $a$, $q_0$-lift harmonic bound, skinny-rectangle 2D lattice lemma, and 16-corner open neighborhood vs perturbed $X^{12/35}$ independently verified. *(Note: Track B's Case 0 $T^{7+2\beta+\varepsilon}$ correctly fixes `#92`'s $T^{4+2\beta+\varepsilon}$, which missed the $T^3$ sum over $(g_0, d)$.)* |
| **Track B — Thm 3 & Barriers 1–3** | Exact 2-vector bilinear matrix $M$, well-rounded confinement, barriers B1–B3 | **`PROVED`** (`BARRIER`) | All matrix/char-poly/cyclic `-1` pairings and exact bi-degree `(2,1)` prism calculus $r_{\rm prism}(\theta) = \frac{3(6\theta^2+\theta+1)}{(4\theta+1)^{3/2}}$ independently re-derived & verified. |
| **Track A — Thm A1** | Resonant-band ($|u| \le A^{11/8-\delta}$) & composite-gcd closure of $E_2^{\rm TRUE}$, sawtooth-free $N_{\rm actual}(a)$, $E_{2,\rm cross}(a\mid u)$ on factorable $s$ | **`PROVED` (with 1 minor hygiene patch)** | Fourier identity, tri-chart reciprocity (archimedean $A^{-11/4}$ on both Chart B and Chart C), $a$-shifted $q$-vdC, and A1(4) $\sqrt{at/d_s} < a$ for all $\alpha \in (1/4, 1)$ verified. **Hygiene A-1:** in A1(3), take a single $s$-independent shifted Fejér degree $L = \lfloor a^2 t_{\min}/H \rfloor - 1 \asymp A^{7/4-\gamma-\rho}$ (dropping `C/t` inside $|\sum_s|$ so coefficients are $s$-independent; A1(3)'s proof takes $|\cdot|$ inside $\sum_s$ so all stated bounds hold verbatim). |
| **Track A — Thm A2** | Six exact quantitative Goal-1 bulk barriers B1–B6 | **`PROVED`** (`BARRIER`) | All 6 barrier floors (`+1/8`, `+1/4`, `+1/4`, `T^{12}`, `A^2/A^{5/2}/T^{15}`, rank-3 non-$\mathrm{GL}_2$) verified. |
| **Track A — Thm A3** | Trapezoid $\mathcal{T}(a, 1)$ Newton-polygon + $d=4$ quartic dichotomy (`49/100 < 1/2` Relaxed $E_4$; `39/100 < 11/28` Actual $E_k$) | **`PROVED`** | Lemma 4.1 unimodular $(r, M'')$-divisibility (incl. squareful even $r=12, M''=35$ Bareiss test), Lemma 4.2 uniform strip bound, universal scale cancellation, $G \bmod \ell$ absolute irreducibility over $\overline{\mathbb{F}_\ell}$ on $M_{\rm sf}' = M_{\rm sf}/\gcd(M_{\rm sf}, r)$ (preventing proper-factor escape in $d=4$ Subcase 4(b)!), and dense 101-point exact `Fraction` scans on `[49/100, 51/100]` and `[39/100, 11/25]` all independently verified. **Hygiene A-2:** explicitly note in Step 3 that $M_{\rm sf}$ strips $\gcd(\operatorname{rad}(a_0), r) \le \mathcal{R}(a) \le A^{2\eta}$ (already budgeted in `verify_track_a_r4.py`'s `-4*eta_v`) so $\ell \nmid r$. |
| **Track A — Thm A4** | Hensel + 1-var Bombieri–Weil on $E_{\rm same\text{-}a}^{\rm actual}$ ($d \ge T^{1+\delta}$ per $a$ & globally; fixed-$d$ $T^{1/2+\delta}$) | **`PROVED`** | `#100` global $d$-sum fix verified; exact Hensel shift, $a_{\rm pow} \le q^3 \le T^{3\eta}$, $(h_1, h_2)$ gcd sum verified directly across asymmetric $(H_1, H_2)$, and Pell conic discriminant $16a^2(1-4t_2) - 16v^2 t_2^2 < 0$ verified. **Hygiene A-3:** cite the negative-discriminant Pell conic in the preliminary squarepart deletion for the $O_\varepsilon(T^\varepsilon)$ count of tuple 2 given $(a, v, k_2)$. |
| **Track A — Thm A5** | Factorable / smooth $s = b + c$ pruning via mod-$a^2$ Poisson–Hensel–DFT (`κ = -1`) | **`PROVED` (with 1 exponent-statement patch)** | **Bug A-4 (real, 1-line fix):** Theorem A5 states saving $T^{8-\eta/2+\varepsilon}$ per $a$ ($T^{12-\eta/2+\varepsilon}$ globally), **contradicting its own proof**, which first deletes $(a,s) > T^{\eta/8}$ and $q_s > T^{\eta/8}$ at larger cost $T^{8-\eta/8+\varepsilon}$ per $a$ ($T^{12-\eta/8+\varepsilon}$ globally)! Fix below rebalances cleanly to exact optimal $T^{8-\eta/4+\varepsilon}$ per $a$ ($A^{2-\eta/16+\varepsilon}$) and $T^{12-\eta/4+\varepsilon}$ globally. |
| **Lean 4.19.0 Cert** | `research/antigravity_r4/AntigravityR4_Certs.lean` (`24` theorems) | **`PROVED` (`EXIT=0`)** | Independently compiled via `lean.exe`: `LEAN_EXIT=0`, `24` theorems, zero `sorry`/`axiom`/`native_decide`/`ofReduceBool`/`trustCompiler`, standard axioms only (`propext`, `Quot.sound`, `Classical.choice`). |

---

## 2. Detailed Findings & Exact Patches for Coordinator

### Bug B-1 (`FIX-REQUIRED` in Track B Theorem 1, Step 4 — `d | G` 3-adic CRT failure)
- **Location:** `Antigravity-R4-TrackB-OrderGram.md` §1.2 Step 4, bullet 3: *"For $d \mid G$: replace $d$ by $d_0 := d / \gcd(d, 3) \in [d/3, d]$; by Lemma 1.1(3), $\gcd(a, d_0) = 1$..."*
- **Why it fails:** Lemma 1.1(3) proves $\gcd(a, G) \mid 3$, i.e. $\min(v_3(a), v_3(G)) \le 1$. It does **not** rule out $v_3(a) = 1$ with $v_3(G) \ge 2$ (which satisfies $2akb \equiv 3 \pmod{3^e}$ cleanly for arbitrarily large $e$). Whenever $3 \parallel a$ and $9 \mid d \mid G$, $d_0 = d/\gcd(d, 3) = d/3$ is still divisible by $3$, so $\gcd(a, d_0) = 3 \neq 1$, breaking CRT mod $a^2 d_0$.
- **Explicit actual counterexamples (`test_track_b_r4_adversarial.py`, 21 hits in `c3_1e14.csv`):**
  - `(a, b, c, m, k) = (3, 11, 20, 2, 1)`: $G = 9$, $\gcd(a, G) = 3 \mid 3$, $d_0 = 9/3 = 3 \implies \gcd(a, d_0) = 3 \neq 1$.
  - `(a, b, c, m, k) = (12, 25, 691, 16, 2)`: $3 \parallel a$, $G = 9$, $d_0 = 3 \implies \gcd(12, 3) = 3 \neq 1$.
  - `(a, b, c, m, k) = (3, 316, 361, 112, 38)`: $G = 45$, $d_0 = 15 \implies \gcd(3, 15) = 3 \neq 1$.
- **Exact 2-line patch (verified symbolically in `sympy` and on all 21 counterexamples):**
  Since $9 \nmid \gcd(a, G)$, at most one of $a, d$ is divisible by $9$.
  - If $9 \nmid d$ (including all cases with $9 \mid a$): set $a_0 := a$, $d_0 := d / \gcd(d, 3)$ ($\gcd(a_0, d_0) = 1$).
  - If $9 \mid d$ and $3 \mid a$: necessarily $3 \parallel a$, so set $a_0 := a / 3$ and keep $d_0 := d$ untouched ($\gcd(a_0, d_0) = 1$). Work mod $M = a_0^2 d$ using $h \equiv f(b, c) \pmod{a_0^2}$: substituting $a = 3 a_0$ gives $f(b, c) \equiv (b^{-1} - 3 a_0 b^{-2}) + (c^{-1} - 3 a_0 c^{-2}) - 3 a_0 b^{-1} c^{-1} \pmod{a_0^2}$ and exact Hensel shift $f(b_0 + a_0 m, c_0 + a_0 r) \equiv f(b_0, c_0) - a_0 b_0^{-2} m - a_0 c_0^{-2} r \pmod{a_0^2}$, with DFT kernel $e_{a_0}(-3 \ell_1 b_{a_0}^{-1} c_{a_0}^{-1})$ ($\gcd(3\ell_1, a_0) = \gcd(\ell_1, a_0)$ since $3 \nmid a_0$). All bounds are unchanged up to $O(1)$.

### Bug A-4 (`FIX-REQUIRED` in Track A Theorem A5 — deletion cost dominates stated saving)
- **Location:** `Antigravity-R4-TrackA-Bilinear.md` §6, Theorem A5(1)–(2) vs Proof line 1.
- **Why it fails:** The theorem claims $O_\varepsilon(T^{8-\eta/2+\varepsilon})$ per $a$ ($A^{2-\eta/8+\varepsilon}$) and $O_\varepsilon(T^{12-\eta/2+\varepsilon})$ globally, whereas its own preliminary deletion of $(a, s) > T^{\eta/8}$ and $q_s > T^{\eta/8}$ costs $O_\varepsilon(T^{8-\eta/8+\varepsilon})$ per $a$ and $O_\varepsilon(T^{12-\eta/8+\varepsilon})$ globally, strictly larger than $T^{8-\eta/2}$ / $T^{12-\eta/2}$.
- **Exact 1-line optimal patch (verified in `test_track_a_r4_adversarial.py`):**
  Raise both preliminary deletion cutoffs from $T^{\eta/8}$ to $T^{\eta/4}$ (cost $O_\varepsilon(T^{8-\eta/4+\varepsilon})$ per $a$, $O_\varepsilon(T^{12-\eta/4+\varepsilon})$ globally). Then surviving tuples satisfy $s_{\rm bad} = \gcd(s, a^\infty) \le \gcd(a, s) \cdot q_s^2 \le T^{3\eta/4}$, so $d' = d / \gcd(d, a^\infty) \in [T^{\eta/4}, T^{1-\eta}]$ and Theorem 1 gives $O_\varepsilon(T^{8-\eta/4+\varepsilon})$ per $a$ ($A^{2-\eta/16+\varepsilon}$) and $O_\varepsilon(T^{12-\eta/4+\varepsilon})$ globally — matching both halves identically!

### Minor Proof-Text Hygiene Patches (Truth & Bounds Unaffected)
1. **Hygiene B-2 (Track B Thm 1 Step 4):** When starting from $d \mid P_U$, first replace $d$ by $d' = \gcd(d, W_U) \mid W_U$ ($d/C_{\rm ov} \le d' \le d$ since $P_U/W_U \le C_{\rm ov} = O(1)$).
2. **Hygiene A-1 (Track A Thm A1(3)):** Use a single $s$-independent shifted Fejér majorant of degree $L = \lfloor a^2 t_{\min}/H \rfloor - 1 \asymp A^{7/4-\gamma-\rho}$ on $[0, H/(a^2 t_{\min})]$ so the displayed inequality reads $A^{-7/4+\gamma+\rho} \sum_{1 \le |\ell| \le L} |\sum_{s\text{ ret}} T(s; \ell)|$ with strictly $s$-independent coefficients.
3. **Hygiene A-2 (Track A Thm A3 Step 3):** State explicitly that $M_{\rm sf}$ strips $\gcd(\operatorname{rad}(a_0), r) \le \mathcal{R}(a) \le A^{2\eta}$ (already accounted for in `verify_track_a_r4.py`'s `M_sf = 9/4 - beta - 2*gam - 2*rho - 4*eta`), ensuring $\ell \nmid r$ and hence absolute irreducibility of $G(d, e) \bmod \ell$ over $\overline{\mathbb{F}_\ell}$ (excluding proper-factor escape in $d = 4$ Subcase 4(b)).
4. **Hygiene A-3 (Track A Thm A4 preliminary deletion):** Cite the exact nondegenerate Pell conic $(2A_2 h_2 + B_2)^2 - 4A_2 Y^2 = 16a^2(1-4t_2) - 16v^2 t_2^2 < 0$ ($A_2 = v^2+4a^2$) to justify $O_\varepsilon(T^\varepsilon)$ choices of tuple 2 per fixed $(a, v, k_2)$.

---

## 3. Reproducible Adversarial Verification Receipts & Integrity Manifest

All verification and adversarial scripts below are **strictly zero-float** (`int`/`Fraction`/`sympy`), executed via `python -B`, and exited with code **`0`**; Lean 4.19.0 file independently compiled via `lean.exe` with **`EXIT=0`** and standard axioms only.

| File | Role / Result | SHA-256 |
|---|---|---|
| `review/antigravity_r4/test_track_b_r4_adversarial.py` | Independent Track B hostile audit (`EXIT=0`: exposes 21 `c3_1e14.csv` Bug B-1 hits + verifies `a_0=a/3` fix, root mult $\le\tau$ on $a'\le 200$, exact Gram $FF^*$, brute-force fiber 1435 cases, $q_0$-lift 1248 cases, skinny 2D lattice 270 cases, 224 open-nbhd corners vs perturbed $X^{12/35}$, bi-degree `(2,1)` prism) | `BCBD4511706A0ACB0131532F3225F3ABF5A880249D42F432B2288BB6D12EBA95` |
| `review/antigravity_r4/test_track_a_r4_adversarial.py` | Independent Track A hostile audit (`EXIT=0`: Fourier & Chart B/C $A^{-11/4}$, $G \bmod \ell$ abs-irreducibility, 101-pt dense exact `Fraction` scans on `[49/100, 51/100]` & `[39/100, 11/25]`, squareful Bareiss $r=12, M''=35$, Pell conic disc $< 0$, $(h_1,h_2)$ gcd sum 30 cases, exposes Bug A-4 & verifies $\eta/4$ fix) | `08F30BFB1D4F33B5EC0996EADF229373CF6E2B74702D3B3AF5C17E27D5BEC771` |
| `research/antigravity_r4/Antigravity-R4-TrackB-OrderGram.md` | Track B report (audited; needs Bug B-1 + Hygiene B-2 patch) | `204FF261907F9F027C565330526A0FBC35E3C7F05E6A54789A8633497B15FA48` |
| `research/antigravity_r4/verify_track_b_r4.py` | Track B zero-float script (independently run, `EXIT=0`) | `3B422584011EA14F62A567681885A2CA5B5EBE461A5C783D732D088C314D17B8` |
| `research/antigravity_r4/Antigravity-R4-TrackA-Bilinear.md` | Track A report (audited; needs Bug A-4 + Hygiene A-1/A-2/A-3 patches) | `42E6698D6DAF957BB277014A2D60022781BDF66AF26E593AD23CE98AAC52E65D` |
| `research/antigravity_r4/verify_track_a_r4.py` | Track A zero-float script (independently run, `EXIT=0`) | `04B9632F9A54FE5488C7C71B3CCAB36E6EC31031E8101A50D7DFD0EE71939B5D` |
| `research/antigravity_r4/AntigravityR4_Certs.lean` | Lean 4.19.0 certificate (`24` theorems, independently compiled `EXIT=0`, standard axioms only) | `ABD79D967205D2F8593A28C046C897D7B038F02EAB41D1DBBCE2CB97F8A4BFC0` |
