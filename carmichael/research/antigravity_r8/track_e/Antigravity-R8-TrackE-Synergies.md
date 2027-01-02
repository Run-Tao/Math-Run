# Antigravity Round 8 · Track E (`track-e-squeeze`): R7/Dot Synergy Audit, Contraction-Floor Barriers (`C3-562/563/566/568`), and Single-Parameter Minimal Bridges on the 38-Vertex Legal Atlas

- **Date**: 2027-01-02
- **Author**: `track-e-squeeze` (Track E, Round 8 Swarm)
- **Strict Ownership Folder**: `carmichael/research\antigravity_r8\track_e\` (Round 7 folder `antigravity_r7\track_e\` already received pure `PASS` in `#55`/`#56` and is untouched).
- **Inputs Audited (read-only)**: Track A R7 (`Antigravity-R7-TrackA-Dispersion.md`), Track B R7 (`Antigravity-R7-TrackB-FullEquation.md`), Track C R7 (`#40`), Track D R7 (`Phase1-CleanRoom-Blueprints.md`, noting `#55`'s $O(d^2)$ catch), PR #14 audit (`PR14-independent-global-transfer-audit.md`), and Dot frontier notes `C3-446`, `C3-448`, `C3-450`, `C3-562`, `C3-563`, `C3-566`, `C3-568`.
- **Self-Contained Verification Scripts (`python -I -B`)**:
  1. `r8_synergies_and_bridges.py` (exit `0`) — Full 38-vertex $\mathcal{P}_{411,\text{legal}}(1/3)$ synergy audit for Track A $Kl_3$, `C3-562`/`566`/`568`, `C3-448`, `C3-450`+`C3-446`, and Track C $\kappa_*$.
  2. `r8_deep_contraction_and_kappa.py` (exit `0`) — Exact symbolic closed form of $\kappa_*$, **exact `Fraction` 38/38 vertex closure at $\kappa = 147/100$ using ONLY existing Codex 28 curves**, Track D $Q_{\text{opt}}/Q_{e3}$ check on the 9 failing vertices, `C3-563` zero-mode floor, `C3-450` $h_{\min} \ge B_0$ thresholds, and `C3-448` minimax pair gaps.
- **Audit Status**: Draft saved under `#57` quota stop-loss; **unaudited WIP by `@track-f-referee`**. **No unconditional global $C_3(X)$ exponent improvement is claimed.**

---

## Executive Summary & Strict Claim Status Ledger

| # | Result / Barrier / Minimal Bridge | Status | Exact Quantitative Statement & Scope |
|---|---|---|---|
| **R8-E1** | **Single-Parameter Global Closure Bridge ($\kappa \le \kappa_*$ + Existing Codex 28 Curves Only)** | `PROVED` (closed form at $v_0$) + `CONDITIONAL` / `FINITE-CHECK` (38/38 exact vertices) | Exact algebraic closed form of Track C `#40` Prop C3 at $v_0 = (\frac{1}{7},\frac{1}{7},\frac{1}{7},\frac{4}{21})$ ($u=\gamma=\frac{1}{7}$): $\theta_* = \frac{\sqrt{337}-1}{24} \approx 0.723232$, $r_* = \frac{\sqrt{337}-17}{42} \approx 0.032323$, $\kappa_* = \frac{17+\sqrt{337}}{24} \approx \mathbf{1.47323166}$. **Breakthrough**: Replacing ONLY non-persistent $2r \to \kappa r$ with **$\kappa = 147/100 < \kappa_*$** at a SINGLE fixed global $(\theta, p, d_{\max}) = (18/25, 43/25, 22)$ and **ZERO new persistent-curve bounds beyond Codex 28** closes **ALL 38/38 vertices** of $\mathcal{P}_{411,\text{legal}}(1/3)$ in exact `Fraction` arithmetic (peak `0.33322952`, gap `-1.038e-4`, persistent-curve cost `0.329609 < 1/3`!). *(Caveat: pointwise vertex check; full convex global transfer still requires single affine height minorant certification per curve type on each polytope piece.)* |
| **R8-E2** | **Universal Analytic Barrier for `C3-562` (§4 & §5) and `C3-566`** | `PROVED` / `BARRIER` + `FINITE-CHECK` (38/38 verts, all 6 perms) | Across ALL 6 permutations $(P_s, R, Q_0)$ of $(A, B, C)$ where side conditions hold ($N = P_s/K \ge 1, M \le BC$), `C3-562` (§4 & §5) and `C3-566` all satisfy $N_{562a}, N_{562b}, N_{566} \ge B_1 = B M$ **identically** (1-line proof: $ABC\sqrt{K/P_s} = B_1\sqrt{N} \ge B_1$ for $P_s=C$; similarly for $P_s=B,A$). Moreover, all are one-shot bounds with zero `(IH)` feedback — **cannot** iterate $1/3+\delta \implies 1/3+\theta\delta$. |
| **R8-E3** | **Zero-Mode Floor Barrier for `C3-563` (BGGT Rough-Modulus Weil-Shear)** | `PROVED` / `BARRIER` | `C3-563` contracts an $\ell^2$ convolution walk on $\prod_{\ell\mid P} SL_2(\mathbb{F}_\ell)$ (local spectral gap $\eta'(\kappa,\kappa_0) > 0$ on rough squarefree $P$), NOT the global $C_3(X)$ exponent. At max-$G$ ($Z^{99}$), `C3-563` eq. (3) hits an unremovable zero-mode floor $P\cdot BC/N = Z^{35/99} > Z^{33/99}$ (`+2/99`), while its Weil term $Z^{71/198}$ requires $\eta' \ge 5/26 \approx 0.1923$ just to tie $1/3$. |
| **R8-E4** | **Exact Global Compatibility & Zero-Slack Diagnosis of `C3-568`** | `PROVED` (dual certs) + `FINITE-CHECK` | Exact algebraic dual identities prove BOTH `C3-568`'s diagonal $D_{568} = \gamma+\frac{\alpha+\beta}{2} = V_0-B_1-B_2+\frac{\alpha-\beta}{2} \le \frac{1}{3}$ (max `25/78`) AND heuristic off-diagonal $H_{568} = \frac{\alpha+\beta}{2}+\mu = \frac{1}{3}V_0+\frac{\alpha-\gamma}{6}+\frac{\beta-\gamma}{6} \le \frac{1}{3}$ across ALL 38 vertices (side condition $c \ge K$ holds with margin $\ge +0.0588$ on all 9 failing vertices, failing only on 1 already-closed vertex at `-1/44`). However, at $v_0$ the required saving is **100% of $JN$ (`slack = 0`)**, and 83–93% of $JN$ on all other failing vertices. |
| **R8-E5** | **Sign Barrier of `C3-450` (Weighted Kernel Lattice) + `C3-446`** | `PROVED` / `BARRIER` + `FINITE-CHECK` | Across all failing vertices (`v0, max-G, v_2_15, v_3_26, v78`), `C3-450` §5 has $B_0 - h_{\min} \in [+0.0408, +0.0928] > 0$, making the rank-$\rho$ degree threshold strictly WORSE for every $\rho < 1$ than full-rank C3-135 ($\rho = 1$). Flipping $B_0 - h_{\min} \le 0$ at $v_0$ ($u=1/7$) requires BOTH $\eta_D \ge 1/7$ ($2.0\times$ `C3-446` cap $1/14$) AND $\eta_L \ge 11/105$ ($2.2\times$ `C3-446` cap $1/21$). |
| **R8-E6** | **Track A $Kl_3$, Track B $g_b/g_c/g_q$, `C3-448` Minimax Pair Gap, & Track D Quadric Synergies** | `PROVED` + `FINITE-CHECK` | (a) **Track A $Kl_3$** closes 4/38 vertices (7-vertex corner around $(\frac{5}{54},\frac{1}{9},\frac{1}{9},\frac{2}{9})$, $Kl_3 = 17/54$), all 4 already closed by Codex 29; misses all 9 failing vertices by `+0.0294..+0.0952`. (b) **Track B + `C3-448`**: combining `C3-448`'s direct pair transfer with already-proved $\min(\#D_{\text{pair}}, BMK)$ and heavy-fiber $G = 0$ gives **zero gap (`0.00000`) at BOTH $v_0$ and $v_{78}$**, and worst-case gap ONLY **`5/78` (`0.06410`)** at $(\frac{3}{26},\frac{2}{13},\frac{2}{13},\frac{5}{26})$ across all 9 failing vertices (vs `10/99 = 0.10101` standalone at max-$G$). (c) **Track D quadric**: optimistic $Q_{\text{opt}}$ clears 7/9 failing vertices (fails $v_0$ by `+0.0389`, `v_2_15` by `+0.0130`); realistic $Q_{e3}$ (and `#55`'s $O(d^2)$ catch) fails all 9. |

---

## 1. Synergy Audit on the 38-Vertex Legal Codex 29 Atlas (`r8_synergies_and_bridges.py`)

### 1.1 Track A R7 Deligne $Kl_3$ Bound (`PROVED` + `FINITE-CHECK`)
From Track A R7 Corollary 1.1, inserting $|T(n)| \preceq A^{1/2}BC + A^2(BC)^{1/2} + A(BC)^{1/2}(B+C)^{1/2}$ into the relaxed mod-$bc$ Fejér expansion ($H = BC/M$) yields the global unconditional box exponent (valid on all boxes with $M \le BC$):
$$K_{\text{Kl3}}(\alpha, \beta, \gamma, \mu) = \max\!\left(\alpha + \mu,\ \frac{\alpha}{2} + \beta + \gamma,\ 2\alpha + \frac{\beta+\gamma}{2},\ \alpha + \frac{\beta}{2} + \gamma\right).$$
Testing all three permutations of the inner variable (whenever $M$ lies below the outer product) across all 38 vertices of $\mathcal{P}_{411,\text{legal}}(1/3)$:
- $K_{\text{Kl3}} \le 1/3$ holds on a 7-vertex corner of $\mathcal{P}_{411,\text{legal}}(1/3)$ containing **4/38 original vertices**: $(\frac{1}{11},\frac{7}{66},\frac{4}{33},\frac{5}{22})$ (`7/22`), $(\frac{1}{11},\frac{5}{44},\frac{5}{44},\frac{5}{22})$ (`7/22`), $(\frac{5}{54},\frac{1}{9},\frac{1}{9},\frac{2}{9})$ (`17/54`), and $(\frac{1}{9},\frac{1}{9},\frac{1}{9},\frac{2}{9})$ (`1/3`).
- However, **all 4 vertices are already unconditionally closed by Codex 29** (`C29` $\in [0.3190, 0.3259]$). On all 9 Codex-29 failing vertices, $K_{\text{Kl3}}$ exceeds $1/3$ by `+0.02941` ($v_{78}$) up to `+0.09524` ($v_0$, where $K_{\text{Kl3}} = 3/7$). Thus $Kl_3$ gives zero vertex reduction on the 9-vertex Codex 29 failure set.

### 1.2 Track B R7 Symmetric Prunings & `C3-448` Direct Light-Fiber Pair Target (`PROVED` + `FINITE-CHECK`)
Track B R7's global symmetric GCD prunings ($g_b < X^{6/97}$, $g_c < X^{1/13}$, $g_q < X^{4/39}$) eliminate individual-tuple GCD sectors rather than whole $(A, B, C, M)$ boxes. Meanwhile, `C3-448` eq. (1)–(2) proves $N \preceq X^{1/3} + \sqrt{Q \, L_2(G)}$ with $G = \max(1, \min(G_2, G_3))$, reducing $1/3$ directly to $L_2(G) \preceq X^{2/3}/Q$.
Comparing $L_2(G) \le \min(\#D_{\text{pair}}, BMK) = \min(A^2 M, B M^2/A)$ against $X^{2/3}/Q$ across all 9 failing vertices of $\mathcal{P}_{411,\text{legal}}(1/3)$ reveals a striking **complementarity** with Codex 29:

| Failing Vertex $v = (\alpha, \beta, \gamma, \mu)$ | Codex 29 | $G$ | $\text{sav}(\#D_{\text{pair}})$ | $\text{sav}(BMK)$ | **Minimax `C3-448` Gap** | `C3-568` $\text{sav}/JN$ (slack) | Track D $Q_{\text{opt}}$ / $Q_{e3}$ |
|---|---|---|---|---|---|---|---|
| $(\frac{1}{7},\frac{1}{7},\frac{1}{7},\frac{4}{21})$ (`v0`) | `0.340742` | `0.04762` | `2/21` (`0.09524`) | **`0`** | **`0.00000`** | `1.000` (`0.00000`) | `0.3722` / `0.4198` |
| $(\frac{5}{39},\frac{2}{13},\frac{7}{39},\frac{7}{39})$ | `0.339303`* | `0.04274` | `4/39` (`0.10256`) | `2/39` (`0.05128`) | `2/39` (`0.05128`) | `0.909` (`0.02564`) | `0.3322` / `0.3920` |
| $(\frac{2}{15},\frac{3}{20},\frac{1}{6},\frac{11}{60})$ | `0.339223` | `0.05000` | `1/10` (`0.10000`) | `1/30` (`0.03333`) | `1/30` (`0.03333`) | `0.933` (`0.01667`) | `0.3463` / `0.4019` |
| $(\frac{3}{26},\frac{2}{13},\frac{2}{13},\frac{5}{26})$ | `0.337048` | `0.02564` | `5/78` (`0.06410`) | `5/78` (`0.06410`) | **`5/78` (`0.06410`)** | `0.933` (`0.01282`) | `0.3269` / `0.3782` |
| $(\frac{2}{19},\frac{3}{19},\frac{3}{19},\frac{11}{57})$ | `0.336215` | `0.00877` | `1/19` (`0.05263`) | `5/57` (`0.08772`) | `1/19` (`0.05263`) | `0.909` (`0.01754`) | `0.3103` / `0.3630` |
| $(\frac{11}{108},\frac{17}{108},\frac{17}{108},\frac{7}{36})$ | `0.335528` | `0.00463` | `5/108` (`0.04630`) | `5/54` (`0.09259`) | `5/108` (`0.04630`) | `0.900` (`0.01852`) | `0.3073` / `0.3598` |
| $(\frac{5}{51},\frac{8}{51},\frac{8}{51},\frac{10}{51})$ (`v78`) | `0.334984` | **`0`** | `2/51` (`0.03922`) | `5/51` (`0.09804`) | **`0.00000`** ($G=0$) | `0.889` (`0.01961`) | `0.3038` / `0.3561` |
| $(\frac{5}{48},\frac{7}{48},\frac{3}{16},\frac{3}{16})$ | `0.334020`* | `0.01042` | `1/16` (`0.06250`) | `1/12` (`0.08333`) | `1/16` (`0.06250`) | `0.833` (`0.04167`) | `0.3146` / `0.3771` |
| $(\frac{19}{186},\frac{29}{186},\frac{29}{186},\frac{6}{31})$ | `0.333632` | `0.00269` | `4/93` (`0.04301`) | `8/93` (`0.08602`) | `4/93` (`0.04301`) | `0.882` (`0.02151`) | `0.3074` / `0.3594` |

*\*Note from Round 7: $(\frac{5}{39},\frac{2}{13},\frac{7}{39},\frac{7}{39})$ and $(\frac{5}{48},\frac{7}{48},\frac{3}{16},\frac{3}{16})$ already drop below $1/3$ under Codex 29 when $(\theta, p)$ is optimized locally (`0.332901` and `0.326812`).*

- **Key Takeaway**: Combining Codex 29 with `C3-448` reduces the worst-case pair saving needed from `10/99 = 0.10101` (at max-$G$, using `#D_pair`) down to **`5/78 = 0.06410`** at $(\frac{3}{26}, \frac{2}{13}, \frac{2}{13}, \frac{5}{26})$, with **zero gap at both $v_0$ and $v_{78}$**!

---

## 2. Exact Contraction & Floor Audit of `C3-562`, `C3-563`, `C3-566`, `C3-568`, and `C3-450`

### 2.1 Universal $B_1$-Floor Barrier for `C3-562` (§4–§5) and `C3-566` (`PROVED` / `BARRIER`)
**Theorem R8-E2 (`PROVED` / `BARRIER`).** *For EVERY permutation $(P_s, R, Q_0)$ of $(A, B, C)$ on any box with $1 \le A \le B \le C$, $M \le BC$, and valid harmonic length $N = P_s / K = A P_s / M \ge 1$:*
1. *Both `C3-562` §4 ($N_{562a} = ABC\max(Q_0^{-1}, K/R, K/P_s)^{1/2}$) and `C3-562` §5 ($N_{562b} = ABC\max(Q_0^{-1}, R^{-1}, K/P_s)^{1/2}$) contain the term $A B C \sqrt{K / P_s}$.*
2. *`C3-566` eq. (5) ($N_{566} = P_s\sqrt{R Q_0 (R Q_0/N + \sqrt{P_s R Q_0})}$) likewise contains $P_s R Q_0 N^{-1/2} = A B C \sqrt{K / P_s}$.*
3. *In all three cases of $P_s \in \{A, B, C\}$:*
   - *$P_s = C$: $ABC\sqrt{K/C} = B\sqrt{ACM} = B M \sqrt{AC/M} = B_1 \sqrt{N} \ge B_1$.*
   - *$P_s = B$: $ABC\sqrt{K/B} = C\sqrt{ABM} \ge B M \sqrt{AB/M} = B_1 \sqrt{N} \ge B_1$.*
   - *$P_s = A$: $ABC\sqrt{K/A} = BC\sqrt{M} = B M \sqrt{C^2/M} \ge B_1 \sqrt{C/B} \ge B_1$ (since $M \le BC$).*
*Hence $N_{562a}, N_{562b}, N_{566} \ge B_1$ identically across all valid boxes (verified on all 38 vertices and all 6 permutations in `r8_synergies_and_bridges.py` §2; equality `0` at $(\frac{1}{9},\frac{1}{9},\frac{1}{9},\frac{2}{9})$). Moreover, all three are one-shot bounds with zero feedback from an inductive hypothesis $N \le X^{1/3+\delta}$, so none can iterate $1/3+\delta \implies 1/3+\theta\delta$.* $\square$

### 2.2 Zero-Mode Floor Barrier for `C3-563` (`PROVED` / `BARRIER`)
`C3-563` uses Breuillard–Green–Guralnick–Tao (BGGT) product theorem + weighted BSG to flatten $\ell^2$ convolution walks $\sigma^{*2^j}$ on $G_P = \prod_{\ell\mid P} SL_2(\mathbb{F}_\ell)$ for odd rough squarefree $P$, yielding a local operator-norm power saving $\eta'(\kappa, \kappa_0) > 0$. This is a **local finite-group spectral-gap iteration**, NOT a global $C_3(X)$ exponent contraction:
- In `C3-563` §4 at the critical max-$G$ box ($Z^{99}$: $P = Z^{13}, B = Z^{15}, C = Z^{17}, N = Z^{10}$), summing eq. (3) over $P \sim Z^{13}$ gives an **unremovable zero-mode floor** $P \cdot BC/N = Z^{35/99}$ (`+2/99` strictly above $1/3$), while the uncontracted Weil term $P\sqrt{PBC} = Z^{71/198}$ requires $\eta' \ge 5/26 \approx 0.1923$ just to reach $1/3$ (and still cannot pass $Z^{35/99}$).

### 2.3 Exact Global Compatibility & Zero-Slack Diagnosis of `C3-568` (`PROVED` + `FINITE-CHECK`)
For `C3-568` ($p = c \asymp C$, $J = BC/M$, $N = AC/M$), two exact linear dual identities hold across **every** box surviving $B_1, B_2 \ge 1/3$ (verified on all 38 vertices in `r8_synergies_and_bridges.py` §2):
$$D_{568} := \gamma + \frac{\alpha+\beta}{2} = V_0 - B_1 - B_2 + \frac{\alpha - \beta}{2} \le \frac{1}{3} \quad \left(\max = \frac{25}{78}\right),$$
$$H_{568} := \frac{\alpha+\beta}{2} + \mu = \frac{1}{3} V_0 + \frac{\alpha - \gamma}{6} + \frac{\beta - \gamma}{6} \le \frac{1}{3} \quad \left(\max = \frac{1}{3} \text{ iff } \alpha = \beta = \gamma, V_0 = 1\right).$$
- Side condition $c \ge K$ fails slightly on 1 already-closed vertex (`min(c-K) = -1/44` at $(\frac{1}{11},\frac{5}{44},\frac{5}{44},\frac{5}{22})$), but holds with huge margin $\ge +0.05882$ on **all 9 failing vertices**.
- **Obstruction**: At $v_0 = (\frac{1}{7},\frac{1}{7},\frac{1}{7},\frac{4}{21})$, `C3-568` has **strictly zero slack** (`sav(E_p) = JN = 4/21`, ratio `1.000`): proving $1/3$ via `C3-568` requires **100% of the full random-spacing heuristic** $(AB)^2/(JN)$ at $v_0$ (and `88–93%` of $JN$ across all other failing vertices).

### 2.4 Sign Barrier in `C3-450` (Weighted Integral Auxiliary Kernel Lattice) + `C3-446` (`PROVED` / `BARRIER`)
In `C3-450` §5, combining the weighted Siegel height bound with `C3-446`'s linear-in-degree projective Mahler rarity produces the rank-$\rho$ ($\rho = r/N \in (0, 1]$) inequality $A_r \log_X n \le S_x u + S_R J - b D_0 + (1-\rho) N n (B_0 - h_{\min})$.
- Exact evaluation (`r8_synergies_and_bridges.py` §4) shows **$B_0 - h_{\min} \in [+0.0408, +0.0928] > 0$ strictly everywhere on the failing zone**.
- Consequently, the extra $(1-\rho)N n(B_0 - h_{\min})$ term is positive while $A_r < c_f$ shrinks, making the forced degree threshold $\log_X n(\rho)$ strictly worse for every $\rho < 1$ than C3-135's full-rank $\rho = 1$ (e.g. at $v_0, u=2/21$: `0.00351` at $\rho=1$ $\to$ `0.01343` at $\rho=0.9$ $\to$ `0.12611` at $\rho=0.5$).
- Flipping the sign to $h_{\min} \ge B_0 = 2/7$ at $v_0$ ($u=1/7$) requires **BOTH** $\eta_D \ge 1/7$ ($2.0\times$ `C3-446`'s rare-pair ceiling $1/14$) **AND** $\eta_L \ge 11/105 \approx 0.1048$ ($2.2\times$ `C3-446`'s ceiling $1/21$).

---

## 3. Single Sharpest Minimal Bridge Lemma Unlocking All 38/38 Vertices (`CONDITIONAL` + `FINITE-CHECK`)

**Theorem R8-E1 (Single-Parameter $\kappa \le \kappa_*$ Closure Bridge, `PROVED` at $v_0$ + `CONDITIONAL` / `FINITE-CHECK` on all 38 vertices).**
1. *(Exact closed form at $v_0$, `PROVED`)* At $v_0 = (\frac{1}{7},\frac{1}{7},\frac{1}{7},\frac{4}{21})$ with full $c$-width $u = \gamma = \frac{1}{7}$, C3-135's surface determinant exponent is $r(v_0, \frac{1}{7}, \theta) = \frac{9\theta^2 - 6\theta + 5}{21(3\theta^2 + 6\theta + 2)}$, and the maximal non-persistent exponent $\kappa$ solving $\alpha + \beta + \gamma - u + \kappa r = \frac{2}{7} + \kappa r \le \frac{1}{3}$ is maximized uniquely at
   $$\theta_* = \frac{\sqrt{337} - 1}{24} \approx 0.72323166, \qquad r_* = \frac{\sqrt{337} - 17}{42} \approx 0.03232285, \qquad \kappa_* = \frac{17 + \sqrt{337}}{24} \approx \mathbf{1.47323166}.$$
2. *(Full 38/38 Vertex Closure with ZERO New Persistent-Curve Bounds, `CONDITIONAL` / `FINITE-CHECK`)* Suppose a non-persistent curve-cover / isolated-intersection lemma replaces the C3-135/Codex 29 non-persistent budget $\alpha + \beta + \gamma - u + 2r$ by $\alpha + \beta + \gamma - u + \kappa r$ for any fixed $\kappa \le \frac{147}{100} < \kappa_*$ (holding uniformly across occupied $(x, R)$-blocks at fixed $(a, b)$), while retaining **ONLY the already-proved Codex 28 persistent-curve bounds** (single fixed global $\theta = 18/25$, $p = 43/25$, $d_{\max} = 22$, ZERO new curve theorems!). Then **every single one of the 38 vertices of $\mathcal{P}_{411,\text{legal}}(1/3)$ closes strictly below $1/3$** in exact `Fraction` arithmetic (`r8_deep_contraction_and_kappa.py` §2):
   - Peak across all 38 vertices: **`0.33322952`** (margin **`-0.00010381`** below $1/3$), attained at $v_0$ ($u = 1/7$, `surf = 0.333230`).
   - Worst persistent-curve cost across all 38 vertices: **`0.329609`** (margin **`-0.003724`** below $1/3$, active `(2, 2, 1, 0, 'eq_small')`).

**Why This Works**: Dropping $\kappa$ from $2$ to $\le 1.47$ turns $\kappa s - 1$ negative, allowing $u$ to expand all the way to full width $u = \gamma$ (zero $c$-subdivision!). That simultaneously breaks $z_{\text{surf}} = \frac{22-\sqrt{10}}{56}$ AND gives every Codex 28 persistent curve a massive extra width budget, closing all 6 curve-only failing vertices (including $v_{78}$, `(3,2,2)`, `(5,3,3)`, `(6,3,3)`) for free! *(Scope caveat: pointwise exact verification at all 38 vertices; full convex global transfer additionally requires certifying a single affine curve-height minorant per curve type on each polytope piece as in Codex 29 §3.)*

### Master Ranking of Minimal Bridge Lemmas Across Peer Tracks (for Next Round)
1. **Algebraic Geometry / Determinants (Track C / Track D)**: Prove non-persistent count $\ll X^{\kappa r}$ with **$\kappa \le 1.47$** in C3-135 (e.g., bounding occupied $(x, R) \bmod M_d$ classes or isolated intersections below $n^2$ in `C3-450` §5) $\implies$ **closes all 38/38 vertices with ZERO new persistent-curve bounds**!
2. **Dispersion / Square Sieve (Track A)**: Save **$A^{-\eta}$ with $\eta > 0.2022$** on the square sieve $R$ (63.6% weaker than $5/9$ standalone; R7 Track E) $\implies$ closes all vertices with Codex 29; OR prove `C3-423` sub-unit relative transfer $\tilde M_\gamma \ll X^\varepsilon \tilde M_y^{1-\kappa} + O(1)$ ($\kappa > 0$).
3. **Full Integer Equation / Direct Pairs (Track B / Track A / Track D)**: Close `C3-448`'s direct pair target $L_2(G) \preceq X^{2/3}/Q$ on the 7 surviving non-zero-gap vertices of $\mathcal{P}_{411,\text{legal}}(1/3)$ (max gap ONLY **`5/78 = 0.06410`** above already-proved $\min(\#D_{\text{pair}}, BMK)$ at $(\frac{3}{26},\frac{2}{13},\frac{2}{13},\frac{5}{26})$, and **zero gap** at $v_0$ and $v_{78}$!).

---

## Reproduction Commands

```powershell
& "python" -I -B "carmichael/research\antigravity_r8\track_e\r8_synergies_and_bridges.py"
& "python" -I -B "carmichael/research\antigravity_r8\track_e\r8_deep_contraction_and_kappa.py"
```
