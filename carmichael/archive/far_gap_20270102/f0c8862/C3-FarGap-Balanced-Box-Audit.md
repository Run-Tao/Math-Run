# Far-Gap Balanced Box Audit (`U ≈ B`, `K^{5/2} ≪ G ≲ A`): Counterexamples, Barriers, Orthogonal Methods, and the Minimal Unproved Lemma

2 January 2027 · Independent Mathematical Study · Branch `research/far-gap-balanced-box-20270102` (not merged to `main`)

Dependencies read directly: PR #11 `C3-Codex-21`, `C3-Codex-22`, `C3-Codex-23`, Dot branch `022cefdb10` (`C3-394`, `C3-377`, `C3-368`), and `C3-316`.

---

## 0. Executive Summary & Strict Status Ledger

At the highest-product balanced box ($X = T^{21}$, $A = B = U = T^3$, $K = T$, $N = UK = T^4$, $y = N/A = T$, $\rho = C_0 = 1$) in the far-gap sector $K^{5/2} \ll G \lesssim A$ ($G = T^g$, $5/2 < g \le 3$, $L = KG = T^{1+g}$, $\Lambda = AL = NG = T^{4+g}$), achieving the $1/3$ upper bound requires bounding the signed mixed cross-term by
$$|I| \ll_\varepsilon T^\varepsilon N^2 = T^{8+\varepsilon} \qquad \text{uniformly on } 5/2 < g \le 3.$$
`C3-Codex-23` proves $|I| \ll_\varepsilon T^\varepsilon NL\sqrt{y} = T^{5.5+g+\varepsilon}$, leaving a residual factor of $T^{g-5/2}$ ($\sqrt{K} = T^{1/2}$ at $G = A$).

**Bottom-line verdict:** We do **not** obtain an unconditional proof of $|I| \ll_\varepsilon T^\varepsilon N^2$ on $5/2 < g \le 3$. Instead, we prove sharp counterexamples showing exactly why all arbitrary-weight / positive-majorant / single-CS / 4-variable dual-Poisson / determinant-method routes fail, resolve the paradox between `C3-394 §6` and `C3-Codex-23 (6)`, audit six orthogonal analytic/algebraic/automorphic methods, and isolate the **Minimal Unproved Lemma** (`Lemma A` and its $\mathrm{GL}_2$-Voronoi reformulation `Lemma A'`).

| Result / Mechanism | Status | Summary |
|---|---|---|
| Arbitrary bounded $|c(N_1, N_2)| \le 1$ on coprime pairs ($\gcd(N_1,N_2)=1$) | **PROVED / COUNTEREXAMPLE** | $\max_{|c|\le 1}|I_{\mathrm{arb}}| \asymp NL\sqrt{y}\,T^{-o(1)} = T^{5.5+g-o(1)}$ ($T^{17/2-o(1)}$ at $g=3$): `C3-Codex-23` is **sharp** up to $T^{o(1)}$ for arbitrary product-pair weights. |
| Arbitrary bounded 4-variable $|W(N_1, N_2, N_3, N_4)| \le 1$ | **PROVED / COUNTEREXAMPLE** | $|I_{\mathrm{arb},4}| \gg N^2 L/A = T^{6+g}$ ($T^9$ at $g=3$). |
| Resolution of `C3-394 §6` vs. `C3-Codex-23 (6)` paradox | **PROVED / VERIFIED** | Nonnegative Fejér/triangle majorants pick up the $\tau=0$ peak $N^2 L/A = T^{6+g}$; smooth compactly supported $w(\tau)$ on $[1,2]$ cancels this peak to $NL = T^{5+g}$ via oscillating/negative sidelobes of $\widehat{w}$. |
| True smooth product sum $P_{\mathrm{true}}(\tau)$ on $\tau \in [1,2]$ | **EMPIRICAL / VERIFIED** | Finite tests ($K \le 4, N \le 384, y \le 96$) show no hidden spike on $\tau \in [1,2]$ ($L^2/\mathrm{diag} \approx 1$), while the $\tau=0$ peak grows linearly in $y$. |
| Dual 4-variable Poisson ($\frac{1}{u_3}-\frac{1}{u_4}\approx\frac{k_1}{v_1}-\frac{k_2}{v_2}$) | **BARRIER / NO-GO** | Diagonal $K^2 A G = T^{5+g} \le T^8$ clears $1/3$, but unsigned off-diagonal collision count is $T^{6+g}$ ($T^9$ at $g=3$, $T^{1/2}$ worse than Codex 23). |
| Codex 21 stationary-phase dual sum ($u_3$-Gauss, 2D $(n_1,n_2)$, single CS, bilinear LS) | **PROVED / BARRIER / NO-GO** | $u_3$ B-process + $h$-sum inverts back to $(N_1,\dots,N_4)$; 2D Hessian $\det H_f \equiv 0$; bilinear LS reproduces Codex 23 ($T^{5.5+g}$) exactly; no single CS reaches $T^8$ at $g=3$. |
| Balanced $(T^{4+g}\times T^{4+g})$ split $X=(k_1,n_1,n_2), Y=(k_2,u_3,h)$ | **VERIFIED / OPEN** | Eliminates the $T^1$ imbalance of Codex 23; phase has tensor rank 3 mod $1$; operator norm $\ll \Lambda^{1/2} = T^{2+g/2}$ would close $1/3$. |
| $\mathrm{GL}_2$ Voronoi summation on $P_{\mathrm{true}}(\tau)$ via Mellin separation | **PROVED / BARRIER / OPEN** | Mellin separates $\tau_{K,U}$ into unitary Eisenstein $\tau_{-it}$ ($|t|\ll T^\varepsilon$); dual localizes to $m_0 = A^2 N\tau^2/4 \sim T^{10}$ of width $\Delta m = A = T^3 = m_0^{3/10}$ ($< 131/416$ Huxley record). |
| Algebraic geometry / 4-radical determinant method | **PROVED (exact) / NO-GO (approx)** | Exact $\delta=0$ with $\gcd(N_1,N_2)=1$ gives $NL + N^{3/2}$; approximate $|F|\le H \sim T^{6+g}$ splits into $H \ge T^{17/2}$ level sets, blocked by density $T^{6+g}$. |
| **Minimal Unproved Lemma A** ($\int_{\tau\asymp 1} w(\tau)|P_{\mathrm{true}}(\tau)|^2 d\tau \ll_\varepsilon T^\varepsilon N^3/L$) | **PROVED reduction / OPEN** | Strictly non-circular; implies $|I| \ll_\varepsilon T^\varepsilon N^2 = T^{8+\varepsilon}$ uniformly on $5/2 < g \le 3$ (and off-balance rays $0\le\delta\le 1/10$). |

---

## 1. Exact Real-Weight Setting & Scale Ledger (`VERIFIED`)

From `C3-377 §2`, `C3-394 §3–4`, and `C3-Codex-23 §2`, on the highest-product balanced box ($X = T^{21}$, $A = B = U = T^3$, $K = T$, $N = UK = T^4$, $y = N/A = T$, $b = G/A = T^{g-3}$, $L = Nb = KG = T^{1+g}$, $\Lambda = ANb = NG = T^{4+g}$), the signed mixed integral is
$$I = \int_{\tau \asymp 1} \sum_{\substack{N_1 = k_1 n_1,\, N_2 = k_2 n_2 \\ N_1, N_2 \asymp N,\, N_1 - N_2 \asymp L}} \sum_{\substack{N_3, N_4 \asymp N \\ N_3 - N_4 \asymp L}} W\!\left(\frac{N_2}{N}, \frac{N_1-N_2}{L}, \frac{N_4}{N}, \frac{N_3-N_4}{L}, \tau, \frac{k_1}{K}, \frac{k_2}{K}\right) e\!\left(A\sqrt{N}\,\tau\,(\sqrt{N_3}-\sqrt{N_4}-\sqrt{N_1}+\sqrt{N_2})\right) d\tau,$$
where $W$ is smooth and compactly supported with bounded normalized derivatives ($\rho = D = 1$ at balance), $N_3, N_4$ are unrestricted ordinary integers, and $N_1 = k_1 n_1, N_2 = k_2 n_2$ ($k_i \asymp K, n_i \asymp U$) are product integers with small $\gcd(N_1, N_2)$ (large $\gcd(N_1, N_2)$ is handled separately in `C3-316`).

| $g = \log_T G$ | $L$ | $\Lambda = AL$ | Diagonal $NL$ | `C3-394 §6` / Dual Off-Diag $N^2 L/A$ | `C3-Codex-23` $NL\sqrt{y}$ | Target $N^2$ | Lemma A Req. $N^3/L$ | Lemma A Save vs. $N^2L/A$ |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $2$ | $T^3$ | $T^6$ | $T^7$ | $T^8$ | $T^{15/2}$ | $T^8$ | $T^9$ | $T^{-1}$ (already proved) |
| $5/2$ | $T^{7/2}$ | $T^{13/2}$ | $T^{15/2}$ | $T^{17/2}$ | $T^8$ | $T^8$ | $T^{17/2}$ | $T^0$ (already proved) |
| $11/4$ | $T^{15/4}$ | $T^{27/4}$ | $T^{31/4}$ | $T^{35/4}$ | $T^{33/4}$ | $T^8$ | $T^{33/4}$ | $T^{1/2}$ |
| $3$ | $T^4$ | $T^7$ | $T^8$ | $T^9$ | $T^{17/2}$ | $T^8$ | $T^8$ | $T^1$ |

---

## 2. Sharp Counterexamples & Resolution of the `C3-394 §6` Paradox

### 2.1 Counterexample 1: Arbitrary Bounded Product-Pair Weights (`PROVED`, `COUNTEREXAMPLE`)
Let $S(\tau) = \sum_{N_3, N_4 \asymp N,\, N_3-N_4\asymp L} w_o(\dots)\, e(A\sqrt{N}\tau(\sqrt{N_3}-\sqrt{N_4}))$ and
$$P(\tau) = \sum_{\substack{N_1 = k_1 n_1,\, N_2 = k_2 n_2 \\ N_1 - N_2 \asymp L,\, \gcd(N_1, N_2) = 1}} c(N_1, N_2)\, e(-A\sqrt{N}\tau(\sqrt{N_1}-\sqrt{N_2})), \qquad |c(N_1, N_2)| \le 1.$$
1. **Rank-1 $L^2$ spike (`PROVED`)**: Taking $c(N_1, N_2) = e(+A\sqrt{N}\tau_0(\sqrt{N_1}-\sqrt{N_2})) = \alpha(N_1)\beta(N_2)$ for any fixed $\tau_0 \in (1, 2)$ makes $|P(\tau)| \gg \#\mathcal{P}$ on $|\tau - \tau_0| \le (10 AL)^{-1}$, whence
   $$\max_{|c|\le 1} \int_{\tau\asymp 1} |P(\tau)|^2\, d\tau \gg \frac{(\#\mathcal{P})^2}{AL} \gg \frac{N^2 L}{A} T^{-o(1)} = T^{6+g-o(1)}$$
   (using Ford's density for integers with a divisor in $[K, 2K)$ and coprimality density $6/\pi^2$).
2. **Exact dual maximum of $|I_{\mathrm{arb}}|$ (`PROVED`)**: By Fubini,
   $$\max_{|c|\le 1} \left|\int_{\tau\asymp 1} w(\tau) P(\tau) S(\tau)\, d\tau\right| = \sum_{(N_1, N_2) \in \mathcal{P}} \left|\widehat{wS}\!\left(A\sqrt{N}(\sqrt{N_1}-\sqrt{N_2})\right)\right|.$$
   By Plancherel, $\int_{\xi\asymp AL} |\widehat{wS}(\xi)|^2\, d\xi = \int_{\tau\asymp 1} |w(\tau)S(\tau)|^2\, d\tau \asymp NL$, so the RMS of $|\widehat{wS}(\xi)|$ across the band of width $AL$ is $\sqrt{NL/(AL)} = \sqrt{y} = T^{1/2}$, giving $\max_{|c|\le 1} |I_{\mathrm{arb}}| \asymp NL\sqrt{y}\,T^{-o(1)} = T^{5.5+g-o(1)}$.
   **Conclusion:** `C3-Codex-23`'s bound $NL\sqrt{y}$ is **sharp up to $T^{o(1)}$** for arbitrary bounded $|c(N_1, N_2)| \le 1$, even when restricted to $\gcd(N_1, N_2) = 1$. Any theorem reaching $T^8$ on $g > 5/2$ **must** exploit the smoothness/arithmetic structure of $c(N_1, N_2)$ (never taking $|c|$).

### 2.2 Counterexample 2: Arbitrary Bounded 4-Variable Weights (`PROVED`, `COUNTEREXAMPLE`)
For arbitrary $|W(N_1, N_2, N_3, N_4)| \le 1$, setting $W = e(-A\sqrt{N}\tau_0(\sqrt{N_3}-\sqrt{N_4}-\sqrt{N_1}+\sqrt{N_2}))$ yields $|I_{\mathrm{arb},4}| \gg \frac{(NL)^2}{AL} = \frac{N^2 L}{A} = T^{6+g}$ ($T^9$ at $g=3$).

### 2.3 Resolution of the `C3-394 §6` vs. `C3-Codex-23 (6)` Paradox (`PROVED`, `VERIFIED`)
For $S(\tau)$, $NL$ frequencies lie in a band of length $AL$, so the width-$1$ bin-count lower bound (`C3-394 §6`) is $\ge N^2 L / A = T^{6+g}$, yet `C3-Codex-23 (6)` proves $\int_1^2 |S(\tau)|^2\, d\tau \preceq NL = T^{5+g}$.
- **Why there is no contradiction:** A nonnegative Fejér kernel $K(\tau) \ge 0$ with $\operatorname{supp}(\widehat{K}) \subset [-1, 1]$ cannot be compactly supported away from $0$; its tail (or `C3-Codex-23 §4`'s triangle majorant centered at $\tau = 0$) captures the $\tau = 0$ peak $\frac{(NL)^2}{AL} = T^{6+g}$. In contrast, a smooth compactly supported $w(\tau)$ on $[1, 2]$ has $\widehat{w}(\xi) = e(-3\xi/2)\widehat{w_0}(\xi)$ whose oscillating phase and negative sidelobes for $|\xi| \ge 1$ cancel the $T^{6+g}$ peak down to $NL = T^{5+g}$ (reproduced directly in `verify_far_gap_balanced_box.py`).
- **Empirical check on $P_{\mathrm{true}}(\tau)$ (`EMPIRICAL`):** For smooth divisor-weighted product sums on $\tau \in [1, 2]$ vs. $\tau \in [-1/2, 1/2]$, $\int_1^2 |P_{\mathrm{true}}(\tau)|^2\, d\tau$ tracks the diagonal $NL$ with zero hidden spike, whereas the $\tau = 0$ integral grows linearly with $y$.

---

## 3. Exhaustive Audit of Orthogonal Methods (`BARRIER / NO-GO / OPEN`)

### 3.1 Dual 4-Variable Poisson & Arithmetic Reciprocity (`BARRIER / NO-GO` unsigned)
Applying 2D Poisson to $(N_3, N_4) \to (u_3, u_4 \asymp A, h = u_4 - u_3 \asymp G)$ and to $(n_1, n_2) \to (v_1, v_2 \asymp AK)$ at fixed $(k_1, k_2 \asymp K)$ produces combined amplitude $(N/A)(U/(AK)) = U^2/A^2 = 1$ and $\tau^2$-phase $\frac{A^2 N \tau^2}{4}[(u_3^{-1} - u_4^{-1}) - (k_1 v_1^{-1} - k_2 v_2^{-1})]$.
- Diagonal $k_1/v_1 = 1/u_3, k_2/v_2 = 1/u_4$: count $K^2 AG = T^{5+g} \le T^8$ (**clears $1/3$**).
- Off-diagonal collision count for $|(u_3^{-1}-u_4^{-1}) - (k_1 v_1^{-1}-k_2 v_2^{-1})| \le (A^2 N)^{-1}$: $(AG) K^2 (AK)(K/N) = A^2 K^4 G / N = T^{6+g}$ ($T^9$ at $g=3$, $T^{1/2}$ worse than Codex 23). Unsigned dual bounds cannot beat $T^{6+g}$.

### 3.2 Codex 21 Stationary-Phase Dual Sum & Balanced Rank-3 Split (`PROVED` barriers / `OPEN` split)
Poisson in $(N_3, N_4)$ + stationary phase in $\tau \asymp 1$ gives prefactor $T^{-1-g/2}$ times
$$\sum_{h \asymp G,\, u_3 \asymp A} \sum_{\substack{k_1, k_2 \asymp K,\, n_1, n_2 \asymp U \\ k_1 n_1 - k_2 n_2 \asymp L}} g(\dots)\, e\!\left(\frac{(\sqrt{k_1 n_1} - \sqrt{k_2 n_2})^2\, u_3(u_3+h)}{h}\right).$$
- **Summing $u_3 \asymp A$ first (`NO-GO`):** $\partial_{u_3}^2 \Phi \asymp T^{g-2} \gg 1$; even full $\sqrt{A}$ cancellation gives $T^{10}$ at $g=3$; B-process in $u_3$ + geometric sum in $h$ inverts back to $(N_1, N_2, N_3, N_4)$.
- **Summing $(n_1, n_2)$ first (`NO-GO`):** $f(x, y) = (\sqrt{x}-\sqrt{y})^2$ is homogeneous of degree $1$, so $\det H_f \equiv 0$ identically (**exact 2D Hessian degeneracy**); 1D van der Corput 3rd derivative in $n_1$ gives only $T^{67/6}$ at $g=3$.
- **Bilinear Large Sieve & Exhaustive CS (`BARRIER / NO-GO`):** On $\mathcal{R} = (k_1, n_1, k_2, n_2)$ ($|\mathcal{R}| = T^{5+g}$) vs. $\mathcal{Q} = (u_3, h)$ ($|\mathcal{Q}| = T^{3+g}$), $\Lambda = T^{4+g}$, bilinear LS yields $T^{-1-g/2}\Lambda^{1/2} E_{\mathcal{R}}^{1/2} E_{\mathcal{Q}}^{1/2} = T^{5.5+g}$ (**exact Codex 23**). Exhaustive check shows no single CS partition with pointwise off-diagonal cancellation reaches $T^8$ at $g=3$.
- **Balanced Rank-3 Split (`VERIFIED / OPEN`):** Moving $k_2$ across the split balances both sides to $|X| = |Y| = \Lambda = T^{4+g}$ ($T^7$ at $g=3$) with $X = (k_1, n_1, n_2)$, $Y = (k_2, u_3, h)$, and rank-3 phase
  $$\Phi(X, Y) \equiv (k_1 n_1)\frac{u_3^2}{h} + n_2 \frac{k_2 u_3^2}{h} - 2\sqrt{k_1 n_1 n_2}\sqrt{k_2}\frac{u_3(u_3+h)}{h} \pmod 1.$$
  Proving operator norm $\|M_{X,Y}\|_{2\to 2} \ll_\varepsilon T^\varepsilon \Lambda^{1/2} = T^{2+g/2+\varepsilon}$ would yield $|I| \ll_\varepsilon T^\varepsilon T^{5+g} \le T^{8+\varepsilon}$.

### 3.3 $\mathrm{GL}_2$ Voronoi Summation via Mellin Separation (`PROVED` reduction / `BARRIER / OPEN`)
Changing variables to $(N_1, r) = (k_1 n_1, k_1/n_1)$ and Mellin-inverting in $r/(K/U)$ expresses the restricted product sum as a rapid-decay integral over $|t| \ll T^\varepsilon$ of unitary Eisenstein Hecke eigenvalues $\tau_{-it}(N_1) = N_1^{it}\sigma_{-2it}(N_1)$ against $e(-A\sqrt{N}\tau\sqrt{N_1})$.
- Applying $\mathrm{GL}_2$ Voronoi summation localizes the dual sum to a **short interval of length $\Delta m = A = T^3 = m_0^{3/10}$** centered at $m_0(\tau) = A^2 N\tau^2 / 4 \sim T^{10}$, with amplitude $N^{3/4} m_0^{-1/4} = T^{1/2}$.
- **Barrier:** Pointwise short-interval divisor bounds cannot save over trivial $\Delta m = T^3$ since $3/10 = 0.3000 < 131/416 \approx 0.3149$ (Huxley). Reaching $\int_1^2 |P_1(\tau)|^4\, d\tau \ll T^8$ reduces to square-root cancellation in the short-interval twisted 4th moment of $\tau_{it}(m)$ at $H = M^{3/10}$.

### 3.4 Algebraic Geometry / 4-Radical Determinant Method (`PROVED` exact / `NO-GO` approx)
For exact equality ($\delta = 0$, $\gcd(N_1, N_2) = 1$), squaring $\sqrt{N_1}+\sqrt{N_4}=\sqrt{N_2}+\sqrt{N_3}$ forces either $N_1 = N_3, N_2 = N_4$ ($NL \le T^8$) or all four squares ($N^{3/2} = T^6$). However, clearing radicals on $|\sqrt{N_1}-\sqrt{N_2}-\sqrt{N_3}+\sqrt{N_4}| \le (A\sqrt{N})^{-1}$ yields $|F(N_1,N_2,N_3,N_4)| \le H \sim T^{6+g}$ (degree $4$), which splits into $H \ge T^{17/2}$ distinct level sets; single-level-set determinant bounds (`Heath-Brown`/`Salberger`) cannot beat the $T^{6+g}$ density barrier.

---

## 4. Minimal Unproved Lemma & Sufficiency Proof (`PROVED` reduction / `OPEN`)

### Minimal Unproved Lemma A (High-Frequency Product $L^2$ Cancellation on $\tau \asymp 1$)
Let $A = B = U = T^3$, $K = T$, $N = UK = T^4$, $K^{5/2} \ll G \lesssim A$ ($G = T^g, 5/2 < g \le 3$), $L = KG = T^{1+g}$. Let $w \in C_c^\infty((1, 2))$ be fixed smooth and supported strictly away from $0$, and let $P_{\mathrm{true}}(\tau)$ be the smooth product-pair exponential sum of `C3-377 §2` / `C3-Codex-23 §4` restricted to $\gcd(N_1, N_2) \le D_0$ (small gcd):
$$P_{\mathrm{true}}(\tau) = \sum_{\substack{k_1, k_2 \asymp K,\, n_1, n_2 \asymp U \\ k_1 n_1 - k_2 n_2 \asymp L,\, \gcd(k_1 n_1, k_2 n_2) \le D_0}} \Phi\!\left(\frac{k_2 n_2}{N}, \frac{k_1 n_1 - k_2 n_2}{L}, \frac{k_1}{K}, \frac{k_2}{K}\right) e\!\left(-A\sqrt{N}\,\tau\,(\sqrt{k_1 n_1} - \sqrt{k_2 n_2})\right).$$
**Conjectured bound (OPEN):**
$$\int_1^2 w(\tau)\, |P_{\mathrm{true}}(\tau)|^2 \, d\tau \ll_\varepsilon T^\varepsilon \frac{N^3}{L} = T^{11 - g + \varepsilon} \qquad (5/2 < g \le 3). \tag{A}$$

**Theorem (Sufficiency of Lemma A — `PROVED`):** Assume `(A)` holds uniformly for smooth compactly supported $\Phi$ with bounded normalized derivatives. Then in the smooth chart of `C3-Codex-23`, the far-gap cross-term satisfies
$$|I| \ll_\varepsilon T^\varepsilon N^2 = T^{8+\varepsilon} \qquad \text{uniformly on } K^{5/2} \ll G \lesssim A,$$
yielding $\mathcal{R} \ll_\varepsilon T^\varepsilon$ (the exact $1/3$ upper-bound threshold) across the entire highest-product balanced box.

**Proof:** In `C3-Codex-23 §5`, Fourier-separating the smooth amplitude in $(u, \xi_1, \xi_2)$ with rapid decay in $\mu \in \mathbb{Z}^3$ expresses $I$ as an absolutely convergent sum over $\mu$ of integrals $\int_1^2 w(\tau) P_{\mathrm{true},\mu}(\tau) S_\mu(\tau)\, d\tau$. By `C3-Codex-23 (6)`, $\int_1^2 |w(\tau)|^{1/2} |S_\mu(\tau)|^2\, d\tau \ll_\varepsilon T^\varepsilon NL$. Applying Cauchy–Schwarz in $\tau \in [1, 2]$ together with `(A)` gives
$$|I| \ll_\varepsilon T^\varepsilon \sqrt{NL \cdot \frac{N^3}{L}} = T^\varepsilon N^2 = T^{8+\varepsilon}.$$
At $g = 5/2$, $N^3/L = T^{17/2} = N^2 L/A$ is already proved unconditionally by `C3-Codex-23`; for $5/2 < g \le 3$, `(A)` requires saving $T^{2g-5} = L^2/(AN)$ inside $L^2$ below the $\tau = 0$ floor $N^2 L / A$ (reaching $T^1$ at $g = 3$). The exact same identity $\sqrt{NL \cdot (N^3/L)} = N^2$ holds on adjacent off-balance rays $0 \le \delta \le 1/10$. $\square$

### Voronoi-Equivalent Reformulation (`Lemma A'`, at $g = 3$)
By §3.3, at $g = 3$ ($L = N = T^4$), `(A)` is implied by the short-interval twisted 4th moment of unitary Eisenstein eigenvalues $\tau_{it}(m)$ ($|t| \ll T^\varepsilon$) at $M \sim T^{10}$, $H = M^{3/10} = T^3$:
$$\int_1^2 \left| \sum_{|h| \le H} \tau_{it}\!\left(\lfloor M\tau^2 \rfloor + h\right) g\!\left(\frac{h}{H}\right) \right|^4 d\tau \ll_\varepsilon M^\varepsilon H^2. \tag{A'}$$

---

## 5. Reproduction
From `carmichael/research/2027-01-02/`:
```bash
python -I -B verify_far_gap_balanced_box.py
```
Exact output is recorded in `verification-output.txt`. All checks are exact rational arithmetic or finite numerical verifications; no asymptotic theorem beyond the proved reductions and counterexamples is claimed.
