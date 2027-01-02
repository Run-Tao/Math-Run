# C3 True $1/3$ Research Handoff — Wave 30 (2027-01-01)

- **Scope**: Wave 30 (6 parallel tracks, total **103 completed tracks** across Waves 1–30), executing complete cost audits, exact `z = 1/3` polytope diagnosis on `C3NoLattice176Certificate.py`, and upstream attacks on the HB `7/20` tight vertex.
- **Global Unconditional Candidate**: `178/525` (`C3-136`); Codex PR #11 (`2fef040ab4`) holds `179/528` (`C3-Codex-20`). True $1/3$ ($C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$) remains `OPEN`.

---

## Summary Verdict Matrix (Wave 30 — 6 Tracks)

| Track | Target | Verdict | Key Threshold / Discovery |
| --- | --- | --- | --- |
| Track 1 | HB (2007) Lemma (11) upgrade at `7/20` vertex | **`PROVED-CANDIDATE` + `BARRIER` + `OPEN`** | 1D PV + Weil crushes $HB_3$ from $T^{7.35}$ to **$A^{3/2}B^{1/2}C^{1/2}=T^{6.30}$**. Proved **Double-Pinch Barrier**: keeping $\|{\cdot}\|$ outside $\sum_a e_{bc}(n\bar a)$ pins exponent at $7/20$. Putting $(a,n)$ inside CS on $(b,c)$ drops diag to $T^{6.30}$, sub-diag to $T^{5.25}$, leaving 2D bilinear sum $G$ needing saving $S > T^{2.10}$ ($T^{2.80}$ for $1/3$) out of $(BC)^{1/2}=T^{3.15}$. |
| Track 2 | `C3-382` ($D=E=1$) Route B complete cost audit | **NO-GO (`BARRIER`)** | All 3 costs independently fail $T^1$: Bézout mod-$c$ residual is non-eliminable; $\mu(d)$ level-$d^2$ caps at $T^{35/64}$–$T^{35/48}$; $(\mathbf{1}_Q*\mathbf{1}_Q)(c)$ hyperbola caps at $T^{41/96}$; Mellin twist $c^{-it}$ inflates $T_{\rm sp}\sim K=T^{1/3}$ (net $T^{73/96}$–$T^{89/96} < T^1$). **Close Route B.** |
| Track 3 | `C3-400` pre-Step-B 7-variable CS enumeration | **`BARRIER`** | 45/126 splits clear diag `-5` ($\delta=0$; 29/126 at $\delta=0.1$), but outer-only sqrt caps at **`-2.50`** and even a 100%-cancellation oracle in `OUT` caps at **`-4.00`** (`-4.0417` at $\delta=0.1$) $< -5$. |
| Track 4 | `C3-Codex-23` $R^2$ Diophantine 5-var sum $S_5$ | `PROVED-CANDIDATE` id / `CIRCULAR` / `BARRIER` | Exact shift $m=m'-S$ & rationalization $R^{-2}=(S+2\sqrt P)/\Delta^2$ verified (`diff=0`), $\det H_{(m',S)}\equiv 0$. Fourier expansion of $\mathbf{1}_{\|\Phi\|\ll 1/G}$ is `CIRCULAR`; Poisson($m$)+Poisson($v_1$)+Geom($v_2$) gives 0 saving beyond expected $T^7$; even EPC `(0,1/2)` gives $T^8$ ($T^1$ short). |
| Track 5 | Exact `z = 1/3` polytope bottleneck diagnosis (`C3NoLattice176Certificate.py`) | **`PROVED-CANDIDATE` diagnosis** | At `z = 1/3`, **23/49** unique `(v, near)` vertices fail (42/78 with mult.). **#1 worst vertex is `(A,B,C,M,K) = (3,3,3,4,1)`** (`val = 0.3475154`, excess `+0.0141821`; `0.347222` after tuning), NOT HB's `7/20` vertex (`0.3351346`). Minimal single target: lower `r(Ealt)` by `0.014182` (`0.2978` in $T^{21}$-exp; `cfact >= 4.0960` vs `1.5261`). |
| Track 6 | Upstream Inspirer on `7/20` tight vertex | **3 fresh leads (Idea 1 HIGH)** | **Idea 1 (2,828/2,828 verified to `<1e-12`)**: Double-reciprocity CRT separation with $s=b+c$: $\frac{m}{bc} \equiv \frac{\overline{b(s-b)}}{a} - \frac{\overline{b^2}}{s} - \frac{1}{ab(s-b)} - \frac{1}{sb(s-b)} \pmod 1$. Poisson($b\bmod as$) + CS($s,l,b^*$) gives **diag $= T^{6.825} \ll T^7$** and off-diag needs only $T^{1.750}$ ($23.8\%$ of sqrt) to beat $1/3$! |

---

## Top Actionable Leads After Wave 30

1. **HIGHEST PRIORITY — Double-Reciprocity CRT Separation (Track 6 Idea 1)**:
   - Run the 1-wave killer test on the off-diagonal sum $\sum_{a_1 \ne a_2} \sum_{s, l, b^*} S_{a_1}(l, s, b^*) \overline{S_{a_2}(l, s, b^*)}$ at **both** the HB `7/20` vertex `(2.1, 3.15, 3.15, 4.2, 2.1)` **and** the #1 worst `z = 1/3` polytope vertex **`(3, 3, 3, 4, 1)`** (where `A = B = C = 3, M = 4, K = 1`, `L = BC - M = 2`, `S = 3`, `B* = A + S - B = 3`!).
2. **Track 1 Bilinear Sum $G$**: Test 2D/bilinear bounds on $G = \sum_{b\sim B, c\sim C} e_b(d\bar c^2)e_c(d\bar b^2)e_q(-r\overline{bc}) W(b,c)$ (needing $S \ge T^{2.80}$ at `7/20`, and also check at `(3,3,3,4,1)`).
3. **Track 6 Idea 2**: Fixed-`(a, k)` sparse congruence $uv = (R-ah)^2 + ah$, $u \equiv -R \pmod h$ (needs only $H^{-0.111}$ saving).
4. **Formally Closed Routes (do NOT revisit)**: `C3-382` Route B composite-modulus DI Kuznetsov (`NO-GO`), post-completion `C3-400` (`NO-GO`), single-step pre-Step-B CS on `C3-400` (`BARRIER`), `C3-Codex-23` $L^6$ decoupling & $S_5$ Fourier/Poisson (`NO-GO`/`CIRCULAR`).
