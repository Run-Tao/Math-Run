# Antigravity Round 6 — Independent Hostile Mathematical Audit & Reproducibility Report

- **Auditor**: `referee` (Independent Hostile Mathematical Auditor & Reproducibility Officer)
- **Date**: 2027-01-02
- **Ownership**: `carmichael\review\antigravity_r6\` (zero edits inside `research\antigravity_r6\*`)
- **Tooling**: `python -I -B` (Python 3.13 / NumPy / pure-stdlib `fractions.Fraction`); `lean` (Lean 4.19.0).
- **Global Scope Verification**: Every Round 6 track explicitly respects the boundary that **no unconditional global exponent improvement on $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ is achieved**, keeps Codex 24's full-equation congruences strictly separate from Codex 25's relaxed majorant $\Sigma_D$, separates benchmark vertices (`HB 7/20`, `$v_{78}$`, `Ridge`) from global transfer, and does not infer asymptotic theorems from finite numerics. External journal peer review remains separate.

---

## 1. Executive Verdict Table (Per-Track & Per-Claim)

| Deliverable / Claim | Author | Initial Audit | Final Verdict | Key Audit Notes & Independent Scripts |
|---|---|---|---|---|
| **Baseline Codex 24–26 + `179/528` Certificate** | Codex (baseline) | `PASS` | **`PASS`** | All 5 baseline scripts exit `0` matching `24/25/26/20-verification.txt` verbatim. Independent [audit_codex24_26.py](../../review/antigravity_r6/audit_codex24_26.py) (`EXIT=0`) verified prime-power valuations (`5,018` + `10,013` triples), `a=1`/`u=0`/`G=1` boundaries, C3-25 §1 square-sieve domain (`min(3x-(F-E0))=3/14`), and exact polytope optima (`1/39`, `1/42`, `5/99`). See [Baseline-Codex24-26-Check.md](../../review/antigravity_r6/Baseline-Codex24-26-Check.md). |
| **Track A — Thm 1.1** (Full-eq identities, CRT reciprocity, $Y_{bc}^{\text{full}} \preceq K$, $S_r^{\text{full}} \preceq K^{r-1}N$) | `track-low-gcd` | `PASS` | **`PASS`** | All algebraic, $2\times 2$/$3\times 3$ determinant, Hensel mod $a_1 a_2^2$, and 3-modulus CRT identities verified analytically and on `8,765` synthetic triples (`4,580` coprime) + `299` CSV triples. |
| **Track A — Thm 2.1** (Unconditional $e=0$ collinear full-eq closure $S_{3,e=0}^{\text{full}} \preceq AM \le X/Q^2$) | `track-low-gcd` | `PASS` | **`PASS`** | Prime-by-prime audit of Step 2 (all 4 valuation cases), Step 3 ($v_p(u)=v_p(s_2)$ & full-eq $\ell_1 \mid k_0$), Step 4 (zero-`+1` counts & $4/M_0$ harmonic sum), and dual certificate `2V0+O1-B1-2B2` all airtight. Independently verified in [audit_track_a_r6.py](../../review/antigravity_r6/audit_track_a_r6.py) (`2,262` ordered triples incl. `1,419` neg `r0/k0`, `30` simultaneous `c_l>1 & l_1>1`, plus relaxed counterexample `(5,39,1,2,4)`). |
| **Track A — Thm 3.1(a)–(c)** (Global restricted-sector prunings: $(a,F(b,c))\ge G$, $(h,am)\ge X^{1/30}$, $(a^2k,a+s)\ge X^{1/21}$) | `track-low-gcd` | `PASS` | **`PASS`** | All 3 proofs verified analytically; independent 5D vertex enumeration confirms $\max\gamma = 1/30$ (Thm 3.1b) and $1/24, 1/21$ (Thm 3.1c) without square sieve $R$ (and $Q \le X^{1/3}$ on all surviving boxes). Minor cosmetic note: §5.1 item 1 has legacy labels `Thm 1, Thm 2(b), Thm 2(c)` (no mathematical impact). |
| **Track A — Barriers B1–B5** (Prime-Jensen, $S_r$ $r\ge 4$, Fejér double wall, $A^3>X/Q^2$ & $BMK$ rigidity, quadric rank-3 drop) | `track-low-gcd` | `PASS` | **`PASS`** | All 5 barriers proved cleanly; independent 4D vertex check confirms $\min U_4 = 1/3$ uniquely at $(2,3,4,4)/21$ and $\min U_5 = 12/35 > 1/3$; $\det(2M_Q) = q^4$ and mod-$p$ rank-3 drop exact. All 7 scripts in `track_a/` exit `0`. |
| **Track B — Thm 1.1** ($S_{3,\text{prime},g=1}^{\text{diff}}$ HB Jensen barrier) | `track-bilinear` | `PASS-WITH-FIXES` | **`PASS`** | Constant typo in Step 5 (`c_1^3/800` $\to$ `c_1^3/1600`) fixed and verified. Zero Codex 24 leakage. |
| **Track B — Thm 1.2 & Prop 1.3** (Dirichlet pointwise fiber bound $N(q,\theta;R)\ll_\varepsilon (Aq)^\varepsilon(1+A\sqrt{R/q})$ & Strategy `(b2)` collapse) | `track-bilinear` | `PASS` | **`PASS`** | 6-line Dirichlet proof (`1 <= r < q => kq+r != 0`), Ridge comparison `11/30 < 2/5`, $S_4^{\text{diff}}$ $X^{72/160}$ vs $X^{68/160}$, and `(b2)` syzygies all airtight. 6/6 Lean theorems in `TrackBIdentities.lean` verified (`lean.exe` exit `0`, axioms `[propext, Quot.sound]` only, zero `sorryAx`/`ofReduceBool`/`trustCompiler`). |
| **Track B — Thm 1.4** (Legal Fejér-anchored $S_3$ bridge to $M'_{b,c}(n)$) | `track-bilinear` | `PASS-WITH-FIXES` | **`PASS`** | Fixed $r$-dependence across the full gap window $r \in [63/2, 33]$ ($n=0$ term $X^{(2r-2)/160} \le S_{3,\text{tgt}}(r)\cdot X^{-1/160}$ everywhere, with $S_{3,\text{tgt}}(r)=X^{\max(63,3r-33)/160}$); Type 1 $(n,0,0)$ bound $X^{56/160}$ & $L^2$ $X^{80/160}$ barrier verified. |
| **Track B — Prop 2.1 & Thm 2.2(1)** (Quadruple $M'_{b,c}$ identity, $K_1(u;c)$ closed form, complete prime-power Weil bound) | `track-bilinear` | `PASS` | **`PASS`** | Prime-power proof ($p \ge 5, p=3, p=2$, $p\mid n$) gives universal $\sqrt{3}\cdot 3^{\omega(s)}\gcd(n,s)^{1/2}s^{1/2}$; independently checked up to $2^6, 3^5$ in [audit_track_b_r6.py](../../review/antigravity_r6/audit_track_b_r6.py). |
| **Track B — Thm 2.2(2)** (Exact $h=0$ quadratic Gauss-sum constant $c_1$) | `track-bilinear` | **`PASS-WITH-FIXES` (major proof defect caught)** | **`PASS`** | **Major proof catch**: Original proof had **two cancelling errors**—$a_2=2$ ($s=4m$) was overcounted by $2\times$ ($\frac{1}{\pi^2}$ instead of $\frac{1}{2\pi^2}$) while $a_2=3$ ($s=8m$) omitted $\left(\frac{\bar 8}{m}\right)=\left(\frac{2}{m}\right)$ and falsely claimed cancellation (all four classes $m\equiv 1,3,5,7\pmod 8$ cohere identically to $(1+i)\sqrt{s}$, contributing $\frac{1}{2\pi^2}(1+i)I_0$). Patched in both statement & proof and per-slice verified at $B=8000$ (`err < 0.0006`). |
| **Track B — Thm 2.3** (4-layer barrier on $M'_{b,c}(n)$ bilinear/operator-norm extraction) | `track-bilinear` | `PASS-WITH-FIXES` | **`PASS`** | Layer 2 upgraded to explicit spectral PSD Jensen proof $(A^k)_{b,b}\ge (\deg b)^k$; Layers 1, 3 ($\sqrt{A}$ decoupling landing identically on $\text{Weil}_{\text{std}}$), and 4 (`CS(b\|c)` $B=q^{1/4}$, Bettin–Chandee $B^{51/20}$, progression $B/A=s^{1/3}$) all verified. All 4 Python scripts + Lean exit `0`. |
| **Track C — Thms 2.1–2.4** (Weighted Poisson dual of $K_{c,t}$, twisted multiplicativity, odd-good Salié–Conic identity, complete bad prime-power classification) | `track-st-quad` | `PASS` | **`PASS`** | All signs, $p\mid A$ prime-power Salié cases, and bad-prime formulas verified. Independent $p$-adic stationary phase in [audit_track_c_r6.py](../../review/antigravity_r6/audit_track_c_r6.py) confirmed zero edge-case defects in Thm 2.4(3) (`r>5v`) at $(p,v,r)=(5,1,5\text{–}6),(3,2,9\text{–}11)$ plus brute force $s<2v$ at $(3,2,5),(5,1,3)$: exact $|F(p^r)|=p^{r+5v/2}$ iff $p^{3v}\mid(A\bar u_0^2+at)$. |
| **Track C — Thm 3.1** (Unconditional $\alpha=1$ BQF slice closure) | `track-st-quad` | `PASS-WITH-FIXES` | **`PASS`** | Fixed Step 4 typo ($p_0^{e/2}=p_0^{\min(k_0,e)/2}$ instead of $p_0^{k_0/2}$) and hypothesis ($D_1>1, D_1\gg AT, k\ge 1$); incorporated referee's bonus simplification ($a^2 k = -p(p\pm 1)-1 < 0$ rules out $qs=-1$ without needing $y\ge 1$, making Ridge $\alpha=1$ unconditional for all $k\ge 1$). Root bound independently verified on `391` high prime-power cases up to $2^6, 3^5, 5^4, 7^3$ (max ratio `1.0000`). |
| **Track C — §1, §4, §5, §6** (Fraction ledger, Wave 50 `t\|u` refutation, locks, $H_0 M X^\varepsilon$, barrier map) | `track-st-quad` | `PASS-WITH-FIXES` | **`PASS`** | Replaced unverified §6 range $\alpha\in[X^{19/240}, X^{1/8}]$ with $\alpha\in(1, X^{1/8}]$. All 7 scripts in `track_c/` exit `0`; every Fraction in §1 & §5 independently verified. |
| **Inspirer Synthesis & 5 Probe Scripts** (`Antigravity-R6-Inspirer-Synthesis.md`) | `inspirer` | `PASS` | **`PASS`** | All 5 probe scripts reproduced exit `0`; strict claim tags (`FINITE-CHECK`/`CONDITIONAL` on small-$\alpha$ extension; zero overclaims); Early-Kills 1–7 (`QK >= 1/3`, `A^3 > L_tgt`, sub-PV wall, $r=3$ unique HB minimum) independently corroborated. |

---

## 2. Reproducibility & Verification Log

Every author script, baseline script, Lean certificate, and independent adversarial audit script was executed cleanly from disk using `python -I -B` and `lean`:

| Suite | Files Executed | Exit Codes | Notes |
|---|---|---|---|
| **Baseline Codex** (`research/codex/`) | `check_mutual_gcd_period.py`, `check_wave54_tail.py`, `check_low_gcd_transfer.py`, `C3NoLattice176Certificate.py`, `check_176_transfer.py` | All `0` (5/5) | Bit-for-bit match with `24/25/26/20-verification.txt`. |
| **Track A** (`research/antigravity_r6/track_a/`) | `verify_track_a_r6.py`, `probe_5d_and_crt.py`, `probe_higher_moments.py`, `probe_lp_caps_and_barriers.py`, `probe_phase1_structure.py`, `probe_polytope_and_data.py`, `test_e0_theorem.py` | All `0` (7/7) | Zero warnings; matches report counts & `c3_1e14.csv`. |
| **Track B** (`research/antigravity_r6/track_b/`) | `verify_track_b.py` (re-run post-patch), `probe_phase1.py`, `probe_phase1b.py`, `probe_phase2.py`, `TrackBIdentities.lean` (re-run post-patch) | All `0` (5/5) | Lean: 6/6 theorems depend only on `[propext, Quot.sound]`; zero `sorryAx`/`ofReduceBool`/`trustCompiler`; covers algebraic integer identities only. |
| **Track C** (`research/antigravity_r6/track_c/`) | `verify_track_c_r6.py`, `probe1_salie_conic.py` .. `probe6_bqf_bilinear.py` | All `0` (7/7) | All `Fraction` ledgers, prime-power formulas, and `alpha=1` checks reproduced. |
| **Inspirer** (`research/antigravity_r6/inspirer/`) | `probe_r6_phase1.py`, `probe_r6_phase1b.py`, `probe_r6_dirichlet_max.py`, `probe_r6_small_alpha.py`, `probe_r6_track_a_lp.py` | All `0` (5/5) | All probes reproduced cleanly. |
| **Referee Adversarial Suite** (`review/antigravity_r6/`) | [audit_codex24_26.py](../../review/antigravity_r6/audit_codex24_26.py), [audit_track_a_r6.py](../../review/antigravity_r6/audit_track_a_r6.py), [audit_track_b_r6.py](../../review/antigravity_r6/audit_track_b_r6.py), [audit_track_c_r6.py](../../review/antigravity_r6/audit_track_c_r6.py) | All `0` (4/4) | Caught Track B's two cancelling errors in Thm 2.2(2), Track B's Thm 1.4 $r\in(32,33)$ & Thm 1.1 constant typo, and Track C's Thm 3.1 Step 4 typo & §6 `19/240` unverified range. |

**Total verified artifacts**: `33` executable checks (`32` Python scripts + `1` Lean 4.19 file), **33/33 exit `0`**.

---

## 3. Summary of Defects Caught and Resolved During Audit

1. **Track B Theorem 2.2(2) — Two Cancelling Errors in $h=0$ Constant $c_1$ (MAJOR, RESOLVED)**:
   - *Defect*: Statement and proof claimed $8\parallel s$ ($a_2=3$) cancelled while $4\parallel s$ ($a_2=2$) contributed $\frac{1}{\pi^2}(1+i)I_0$. In fact, $a_2=2$ has total odd-squarefree density $\frac{1}{4}\cdot\frac{4}{\pi^2}=\frac{1}{\pi^2}$ ($\frac{1}{2\pi^2}(1+i)I_0$), while $a_2=3$ carries the omitted Legendre twist $\left(\frac{\bar 8}{m}\right)=\left(\frac{2}{m}\right)$ making all four classes $m\equiv 1,3,5,7\pmod 8$ cohere identically to $(1+i)\sqrt{s}$ with density $\frac{1}{2\pi^2}$ ($\frac{1}{2\pi^2}(1+i)I_0$). Both errors cancelled in the sum $(\frac{2}{\pi^2} + \frac{1}{2\pi^2} + \frac{1}{2\pi^2}) = \frac{3}{\pi^2}$.
   - *Resolution*: Patched in report statement + proof and verified per $a_2$-slice at $B=8000$ in `verify_track_b.py` §3.
2. **Track B Theorem 1.4 ($r \in (32, 33)$), Theorem 1.1 (`800` $\to$ `1600`), Theorem 2.3 Layer 2 (PSD convexity), and Lean Header Comment (MINOR, RESOLVED)**:
   - *Resolution*: All four items patched in `Antigravity-R6-TrackB-BilinearHB.md`, `verify_track_b.py`, and `TrackBIdentities.lean`, and independently re-verified.
3. **Track C Theorem 3.1 Step 4 Typo, Hypothesis & §6 Unverified `19/240` (MINOR, RESOLVED)**:
   - *Defect*: Step 4 bounded $p_0^{\lfloor e/2\rfloor}$ by $p_0^{k_0/2}$ instead of $p_0^{e/2}=p_0^{\min(k_0,e)/2}$; §6 cited an unverified range $\alpha \in [X^{19/240}, X^{1/8}]$.
   - *Resolution*: All patched cleanly; Theorem 3.1 strengthened to unconditional Ridge $\alpha=1$ closure for all $k\ge 1$ using the referee's $a^2 k = -p(p\pm 1)-1 < 0$ observation, and Theorem 2.4(3) updated with the verified exact $r>5v$ $p$-adic expansion $\Phi(w)$.
4. **Track A §5.1 Cosmetic Cross-Reference Relic (NON-BLOCKING)**:
   - §5.1 item 1 refers to `Thm 1, Thm 2(b), Thm 2(c)` (corresponding to `Thm 2.1, Thm 3.1(b), Thm 3.1(c)` in the report body and `verify_track_a_r6.py` print labels). Zero mathematical error; does not affect `PASS`.

---

## 4. Audited State of the Problem Post-Round 6

- **Landed Proved Advances (all `PASS`)**:
  - Track A: Unconditional full-equation collinear closure $S_{3,e=0}^{\text{full}} \preceq AM \le X/Q^2$ (no $G$ cutoff); three global restricted-sector prunings ($(a, F(b,c))\ge G$, $(h,am)\ge X^{1/30}$, $(a^2 k, a+s)\ge X^{1/21}$); single-fiber bound $Y_{bc}^{\text{full}}\preceq K$.
  - Track B: Sharp prime-Jensen barrier closing $S_3^{\text{diff}}$ on HB; 6-line Dirichlet pointwise bound $N(q,\theta;R)\ll_\varepsilon (Aq)^\varepsilon(1+A\sqrt{R/q})$ (beating Codex 25 at Ridge $11/30 < 2/5$); legal Fejér-anchored $S_3$ bridge reducing HB's $1/480$ gap to saving $X^{1/160}$ on $\mathcal{S}(n)$ ($1\le |n|<X^{2/160}$); complete prime-power Weil proof of unweighted $|\sum M'_{b,c}(n)| \ll_\varepsilon (1+n/B^3)\tau(n)B^{3/2+\varepsilon}$ + exact $h=0$ $B^{3/2}$ Gauss-sum lock; 4-layer barrier closing decoupled bilinear/operator-norm extraction on $S_{\text{DR,primal}}$.
  - Track C: Complete weighted Poisson dual & odd-good Salié–Conic identity + complete odd bad-prime-power classification for $K_{c,t}(m,h)$; unconditional $\alpha=1$ BQF closure ($X^{1/4+\varepsilon}$ HB, $X^{25/102+\varepsilon}$ $v_{78}$, $X^{7/30+\varepsilon}$ Ridge for all $k\ge 1$); Wave 50 `t|u` refutation on $W_{\text{count}}$ + even-$a$/$p\mid(a,t)$ lock absorption in $H_0 M X^\varepsilon$.
- **Audited Open Core**:
  1. Codex 26 eq. (2) non-collinear ($e\neq 0$) pairwise-coprime $L(G) \preceq X/Q^2$ (requires global sparsity across $(a_1,a_2,a_3)$ beyond pointwise $A^3$).
  2. HB $1/480$ gap on relaxed $\Sigma_1$ via tiny-$|n|$ cancellation on Fejér-anchored $\mathcal{S}(n)$ ($X^{1/160}$ needed) or cofactor-coupled $S_4^{\text{diff}}$ ($X^{4/160}$ needed).
  3. Generic bulk of $S_{a,t}(h)$ / $K_{c,t}(m,h)$ ($\alpha \in (1, X^{1/8}]$ BQF bulk, or sub-PV saving at $L=c^{2/3}$ / non-CS $t$-decoupling in Farey LS).
