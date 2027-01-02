# Far-Gap Balanced-Box Cross-Term ($U \approx B$, $K^{5/2} \ll G \lesssim A$): Exact Specification, Centered Oscillating Voronoi, Bilinear/Spectral Obstructions, and Minimal Missing Inputs

**Date:** January 2, 2027  
**Branch:** `research/far-gap-centered-voronoi-20270102` (independent branch from `main`; for review before merge)  
**Primary Grounding:** `C3-410` (independent audit of `f0c8862`), `C3-412` (proved native reciprocal–radical double large sieve, §§1–7), `C3-377` (§§1–5 global base-gap chart & refined weight budget), `C3-394` (§§1–4 global pair-gap spacing), and PR #11 `Codex-23`.

**Strict Compliance Notice (per `C3-410`):**
1. No $L^1$ lower bound is deduced from RMS / Plancherel.
2. No numerical fit is substituted for an asymptotic proof (all finite Python computations in §6 are explicitly marked as finite diagnostics only).
3. No balanced-case bound is transferred losslessly to skewed adjacent rays (off-balance requires $|I| \ll_\varepsilon X^\varepsilon N^2 \rho^{2/3} B C_0 / U$ in the radial-shell chart, distinct from the native variance target $A K H \rho^{-1/3} = T^8$).
4. The exact oscillating Voronoi dual kernel $g_{\mathrm{osc}}$ and far-gap centering $\tilde{\chi}_2(0) = 0$ are retained throughout; the $t = 0$ Eisenstein main term is explicitly isolated and annihilated.
5. Coprime / low-gcd product-label counting uses exact Möbius inclusion–exclusion on actual factorized short-factor labels $N_i = k_i n_i$ ($k_i \asymp K, n_i \asymp U$), never generic integer-pair densities.

---

## 1. Exact Specification of All Real Factors, Weights, Masks, and Modes (`PROVED`)

We record both active charts side by side so that every symbol, derivative budget, mask, and Fourier mode is unambiguous.

### 1.1 Parameterization (Exact Balance vs. Skewed Adjacent Rays)
On the adjacent scales ($0 \le \delta \le 0.1$):
$$A = B\rho = T^{3-\delta}, \qquad B = T^3, \qquad K = T^{1+4\delta/3}, \qquad \rho = \frac{A}{B} = T^{-\delta}, \qquad H_{\mathrm{orig}} = BK\rho^2 = T^{4-2\delta/3},$$
$$1 \lesssim C_0 \lesssim \rho^{-1/3} = T^{\delta/3}, \qquad P \asymp C_0 H_{\mathrm{orig}}, \qquad U \asymp B \text{ (highest-product box)}, \qquad N = UK, \qquad y = \frac{N}{A}.$$
For a positive gap dyad $d = a - a' \asymp G = \sigma A$ ($e := \sigma = G/A$), the product-difference scale is $L := Ne = NG/A$.

At **exact balance** ($\delta = 0, \rho = C_0 = 1$):
$$A = B = U = T^3, \quad K = T, \quad N = UK = T^4, \quad y = T, \quad G = T^g \;\left(\tfrac{5}{2} < g \le 3\right), \quad e = T^{g-3}, \quad L = T^{1+g}.$$
The balanced smooth mixed cross-term target is $|I| \ll_\varepsilon T^\varepsilon N^2 = T^{8+\varepsilon}$.

### 1.2 Global Base-Gap Radial Chart (`C3-377 §§2–3`, `C3-394 §3`, `Codex-23`)
1. **Seven normalized coordinates:**
   $$\nu_1 = \frac{N_2}{N}, \quad \eta_1 = \frac{N_1 - N_2}{L}, \quad \nu_2 = \frac{N_4}{N}, \quad \eta_2 = \frac{N_3 - N_4}{L}, \quad \tau \asymp 1, \quad \xi_1 = \frac{k_1}{K}, \quad \xi_2 = \frac{k_2}{K},$$
   where $N_1 = k_1 n_1$, $N_2 = k_2 n_2$ ($k_i \asymp K$, $n_i \asymp U$, $N_1 - N_2 \asymp L$) are **actual short-factor products** and $N_3, N_4 \asymp N$ ($N_3 - N_4 \asymp L$) are ordinary integers. Both $\eta_1, \eta_2$ are supported on a fixed compact positive interval $[c_1, c_2]$ bounded strictly away from $0$ ($0 < c_1 < c_2$).
2. **Exact radial linear phase (`C3-377 (3)`):**
   $$\Phi = A\sqrt{N}\,\tau\bigl(\sqrt{N_3} - \sqrt{N_4} - \sqrt{N_1} + \sqrt{N_2}\bigr) = AL\,\tau\bigl(f(\nu_2,\eta_2;e) - f(\nu_1,\eta_1;e)\bigr),$$
   where $f(\nu,\eta;e) := \eta/(\sqrt{\nu+e\eta}+\sqrt{\nu})$ has uniformly bounded derivatives in $(\nu,\eta)$ uniformly in $e \in (0, 1]$, and $AL = ANe = NG = T^{4+g}$.
3. **Smooth weight $W$ and 7D Fourier mode separation (`C3-377 §§1–3`):**
   The compactly supported smooth weight $W(\nu_1,\eta_1,\nu_2,\eta_2,\tau,\xi_1,\xi_2)$ satisfies anisotropic derivative bounds
   $$\partial_{\nu_1}^{j_1}\partial_{\eta_1}^{j_2}\partial_{\nu_2}^{j_3}\partial_{\eta_2}^{j_4}\partial_{\tau}^{j_5}\partial_{\xi_1}^{j_6}\partial_{\xi_2}^{j_7} W \ll_j D^{j_1+j_2+j_3+j_4+j_5}, \qquad D = \rho^{-1}$$
   (with $O(1)$ derivatives in $\xi_1, \xi_2$ at fixed products; at exact balance $D = 1$). Extending periodically to an enlarged fixed box and expanding in $\mu = (\mu_{\nu_1}, \mu_{\eta_1}, \mu_{\nu_2}, \mu_{\eta_2}, \mu_\tau, \mu_{k_1}, \mu_{k_2}) \in \mathbb{Z}^7$ gives
   $$W = \sum_{\mu \in \mathbb{Z}^7} \widehat{W}(\mu)\, e\!\left(\mu_{\nu_1}\nu_1 + \mu_{\eta_1}\eta_1 + \mu_{\nu_2}\nu_2 + \mu_{\eta_2}\eta_2 + \mu_\tau\tau + \mu_{k_1}\xi_1 + \mu_{k_2}\xi_2\right),$$
   with frequencies truncated to $|\mu_v| \le D X^\zeta$ ($v \in \{\nu_1,\eta_1,\nu_2,\eta_2,\tau\}$), $|\mu_{k_i}| \le X^\zeta$ up to arbitrarily power-small tails, and by Parseval + Cauchy–Schwarz (`C3-377 §3`), $\sum_\mu |\widehat{W}(\mu)| \ll_\varepsilon X^\varepsilon D^{5/2}$.
4. **Exact Möbius gcd mask and short-factor interval inclusion–exclusion (`C3-410 §§2–3`):**
   For the low-gcd mask $\gcd(N_1, N_2) \le D_0$ (with $D_0 = 1$ for coprime pairs):
   $$\mathbf{1}_{\gcd(N_1, N_2) \le D_0} = \sum_{d \ge 1} \alpha_{D_0}(d)\,\mathbf{1}_{d \mid (N_1, N_2)}, \qquad \alpha_{D_0}(d) := \sum_{\substack{m \mid d \\ m \le D_0}} \mu(d/m), \quad |\alpha_{D_0}(d)| \le \tau(d).$$
   For fixed $d$, $d \mid k_i n_i$ partitions uniquely by $g_i = \gcd(d, k_i)$, $d_i = d/g_i$, $k_i = g_i k_i'$, $n_i = d_i n_i'$ with $\gcd(k_i', d_i) = 1$. Any sharp box cutoffs $k_i \in (K_1, K_2]$, $n_i \in (U_1, U_2]$ are handled by exact elementary interval inclusion–exclusion (never by multiplying unrelated densities or substituting $6/\pi^2$).
5. **Real product vector $P_{\mathrm{true}}(\tau)$ (for each separated mode $\mu$):**
   Writing $\tilde{\chi}_1(\nu) = \chi_1(\nu)e(\mu_{\nu_1}\nu)$, $\tilde{\chi}_2(\eta) = \chi_2(\eta)e(\mu_{\eta_1}\eta)$ ($\mathrm{supp}(\chi_2) \subset [c_1, c_2]$, $c_1 > 0$), and $\widetilde{w}_i(\xi) = w_i(\xi)e(\mu_{k_i}\xi)$:
   $$P_{\mathrm{true}}(\tau) = \sum_{d \ge 1} \alpha_{D_0}(d) \sum_{g_1, g_2 \mid d} \sum_{\substack{N_1, N_2 \ge 1 \\ d \mid (N_1, N_2)}} a_{d,g_1}(N_1)\, b_{d,g_2}(N_2)\, \tilde{\chi}_1\!\left(\frac{N_2}{N}\right) \tilde{\chi}_2\!\left(\frac{N_1 - N_2}{L}\right) e\!\left(A\sqrt{N}\,\tau(\sqrt{N_1} - \sqrt{N_2})\right),$$
   $$a_{d,g_1}(N_1) := \sum_{\substack{k_1' n_1' = N_1/d \\ \gcd(k_1', d/g_1)=1}} \widetilde{w}_1\!\left(\frac{g_1 k_1'}{K}\right)\mathbf{1}_{n_1' \in (U/d_1)\mathcal{I}_1}, \qquad b_{d,g_2}(N_2) := \sum_{\substack{k_2' n_2' = N_2/d \\ \gcd(k_2', d/g_2)=1}} \widetilde{w}_2\!\left(\frac{g_2 k_2'}{K}\right)\mathbf{1}_{n_2' \in (U/d_2)\mathcal{I}_2}.$$
   With nonnegative smooth $w(\tau)$ supported on $\tau \asymp 1$, the mixed cross-term is $I_\mu = \int w(\tau)e(\mu_\tau \tau) P_{\mathrm{true}}(\tau)\overline{O_{\mathrm{true}}(\tau)}\,d\tau$, and at **exact balance** ($\delta = 0$), `Codex-23` gives $\langle |O_{\mathrm{true}}|^2 \rangle \ll_\varepsilon T^\varepsilon NL$, so $\langle |P_{\mathrm{true}}|^2 \rangle \ll_\varepsilon T^\varepsilon N^3/L$ implies $|I| \ll_\varepsilon T^\varepsilon \sqrt{(NL)(N^3/L)} = T^\varepsilon N^2 = T^{8+\varepsilon}$ (`C3-410 §1`, `OPEN`).

### 1.3 Native Stationary Chart (`C3-412 §§1–7`)
In the native $h, h', t$ stationary chart (`C3-412 §§1–3, §6`), with $D = 1 + ka^2$, $D' = 1 + k'a'^2$, $d = a - a' \asymp G = \sigma A$, $j, l \asymp U$, $k, k' \asymp K$, $R = \sqrt{kj}$, $S = \sqrt{k'l}$:
- **Exact stationary action & modular identity:**
  $$\Phi_{\mathrm{nat}} = \frac{Dj + D'l - 2\sqrt{DD'jl}}{d} \equiv w y + E \pmod{1}, \qquad w = \frac{aa'}{d} \asymp X_1 = \frac{A}{\sigma}, \quad y = (R - S)^2 \asymp Y_1 = N\sigma^2,$$
  with $X_1 Y_1 = NG \gg 1$ and finite-digit correction $E = \Phi_{\mathrm{nat}} - (aR - a'S)^2/d$ having compressed mixed $(z,v)$-derivatives $O(C_1^m)$, where $v = d/G$, $z = a/(Av)$, and $C_1 = 1 + U/B$ (`C3-412 §6`).
- **Common stationary scalar:** $\frac{\sqrt{H_{\mathrm{orig}}}}{C_0\sqrt{BUG}}$ (at exact balance: $T^{-1 - g/2}$, which is $T^{-5/2}$ at $g=3$).
- **Weighted mode separation (`C3-412 §5`):** Expanding only in $(z,v)$ with weight $\omega_{s,r} = [1 + (\rho s/C_1)^2 + (r/C_1)^2]^{-M}$ obeys per-label weighted Parseval $\sum_{s,r} \omega_{s,r}^{-1}|c_{s,r}(\lambda)|^2 \ll_M \rho$ without sup/Parseval interchange, costing $C_1$ instead of $C_0^2$.

---

## 2. Exact Rational Exponent Ledger: Balance vs. Skew Rays (`PROVED`)

Verified via `fractions.Fraction` in `verify_far_gap_centered_voronoi.py` (§1):

| $\delta$ | $C_0$ | `C3-412 §5` NatDS | Native Target $AKH\rho^{-1/3}$ | Native Excess | `C3-412 §6` All-$U$ | `C3-412 §7` $G_*$ | `C3-410 §1` Skew Prefactor $\rho^{-2/3} U/(BC_0)$ at $U=B$ |
|---:|:---|---:|---:|---:|---:|---:|---:|
| $0$ | $1$ | $17/2$ | $8$ | $+1/2$ | $8/3$ | $2$ | $0$ |
| $1/20$ | $1$ | $1031/120$ | $8$ | $+71/120$ | $469/180$ | $103/54$ | $+1/30$ |
| $1/20$ | $\rho^{-1/3}$ | $517/60$ | $8$ | $+37/60$ | $157/60$ | $341/180$ | $+1/60$ |
| $1/10$ | $1$ | $521/60$ | $8$ | $+41/60$ | $229/90$ | $49/27$ | $+1/15$ |
| $1/10$ | $\rho^{-1/3}$ | $131/15$ | $8$ | $+11/15$ | $77/30$ | $161/90$ | $+1/30$ |

**Critical Skew-Ray Separation (`C3-410 §1`):**
- In `C3-412 §6`, the native variance target $A K H_{\mathrm{orig}} \rho^{-1/3}$ is identically $T^{8 + 0\delta}$ across all $0 \le \delta \le 0.1$.
- In the `C3-394 §4` / `C3-410 §1` radial-shell chart, a four-label count $N^2$ produces normalized ratio $\rho^{-2/3} U/(B C_0) = T^{(2/3)\delta - c_0} > 1$ at $U = B$ whenever $\delta > 0$. Thus $|I| \ll_\varepsilon X^\varepsilon N^2$ **does not suffice** on skew rays; off-balance requires $|I| \ll_\varepsilon X^\varepsilon N^2 \rho^{2/3} B C_0 / U$ with true derivative costs.

**Balanced-Box Gap Landscape ($A=B=U=T^3, K=T, N=T^4, \rho=C_0=1$):**

| $g$ | $L = NG/A$ | Target $\langle |P_{\mathrm{true}}|^2 \rangle = N^3/L$ | Positive Benchmark $N^2 L/A$ | Required Saving $K e^2$ | Voronoi Dual Length $H_{\mathrm{vor}} = A/e$ | $H_{\mathrm{vor}} / X_0^{1/3}$ | `C3-412` |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $5/2$ | $T^{7/2}$ | $T^{17/2}$ | $T^{17/2}$ | $T^0$ | $T^{7/2}$ | $T^{+1/6}$ | $T^{17/2}$ |
| $8/3$ | $T^{11/3}$ | $T^{25/3}$ | $T^{26/3}$ | $T^{1/3}$ | $T^{10/3}$ | $T^{0}$ | $T^{17/2}$ |
| $11/4$ | $T^{15/4}$ | $T^{33/4}$ | $T^{35/4}$ | $T^{1/2}$ | $T^{13/4}$ | $T^{-1/12}$ | $T^{17/2}$ |
| $3$ | $T^4$ | $T^8$ | $T^9$ | $T^1$ ($=K$) | $T^3$ | $T^{-1/3}$ | $T^{17/2}$ |

---

## 3. Centered Oscillating Voronoi Short-Interval Correlation

### 3.1 Exact Mellin–Voronoi Dual (`PROVED` as exact identity)
Separating the short-factor weight $\widetilde{w}_1(g_1 k_1'/K) = \int_{\mathbb{R}} \mathcal{M}_1(it)(g_1 k_1'/K)^{-it}\frac{dt}{2\pi}$ ($\mathcal{M}_1(it) \ll_C (1+|t|/(1+|\mu_{k_1}|))^{-C}$) and removing $\gcd(k_1', d_1) = 1$ via $\sum_{r_1 \mid (k_1', d_1)} \mu(r_1)$ sets $c_1^\star := d r_1$, $N_1 = c_1^\star m_1$, and produces the Eisenstein Hecke eigenvalue $\tau_{t/2}(m_1) = \sum_{ab = m_1} (a/b)^{it/2}$.

Applying Voronoi summation to $\sum_{m_1 \ge 1} \tau_{t/2}(m_1) F(m_1)$ with $F(x) = x^{-it/2} \tilde{\chi}_2((c_1^\star x - N_2)/L)\, e(A\sqrt{N}\tau(\sqrt{c_1^\star x}-\sqrt{N_2}))$:
$$\sum_{m_1 \ge 1} \tau_{t/2}(m_1) F(m_1) = \mathrm{MT}_t(N_2, \tau; c_1^\star) + \sum_{h \ge 1} \tau_{t/2}(h)\bigl[\mathcal{H}_+(h) + \mathcal{H}_-(h)\bigr].$$
- **Exponentially small terms:** $\mathcal{H}_-(h)$ ($K_0$-Bessel) is $O_C(T^{-C})$; the Voronoi pole term $\mathrm{MT}_t(N_2, \tau; c_1^\star) \ll_C (AL)^{-C} = T^{-C(4+g)}$ for all $|t| \ll (AL)^{1-\delta}$ by repeated integration by parts in $x$ (phase oscillation $AL = T^{4+g} \gg 1$).
- **Stationary phase of $\mathcal{H}_+(h)$ ($-2\pi Y_0$):** The unique stationary center is
  $$h_0(c_1^\star, \tau) = \frac{1}{4} c_1^\star A^2 N \tau^2 \asymp c_1^\star X_0, \qquad X_0 := A^2 N = T^{10}.$$
  Setting $c_1^\star x = N_2 + L v$ yields the exact dual length $H := c_1^\star A\tau\sqrt{N_2/N}/e \asymp c_1^\star A/e = c_1^\star T^{6-g}$, exact amplitude $\asymp (L/c_1^\star)(AN)^{-1/2}$ (matching Parseval RMS $(L/c_1^\star)^{1/2}$), and centered oscillating kernel
  $$g_{\mathrm{osc}}(u; N_2, \tau, t, c_1^\star) := \int_{-\infty}^{\infty} \tilde{\chi}_2(v)\left(\frac{N_2 + Lv}{c_1^\star}\right)^{-it/2} \Phi_-\!\left(4\pi\sqrt{\frac{(N_2+Lv)h}{c_1^\star}}\right) e(-uv + \mathcal{R})\,dv.$$
  Changing variable to $x = h_0(1, \tau) \asymp X_0$ converts $\langle |P_{\mathrm{true}}|^2 \rangle$ into an $x$-mean of the squared $(d, g_1, g_2, r_1, N_2, t)$-sum of
  $$\mathcal{S}_t(c_1^\star x; c_1^\star H, N_2) := \sum_{h \ge 1} \tau_{t/2}(h)\, e\!\left(-2\sqrt{h N_2/c_1^\star}\right) g_{\mathrm{osc}}\!\left(\frac{h - c_1^\star x}{c_1^\star H}; N_2, \tau(x), t, c_1^\star\right).$$

### 3.2 Exact $t = 0$ Centering Mechanism (`PROVED` — Fixing `C3-410 §2`)
At $t = 0$, $\tau_0(h) = \tau(h) > 0$. Notice that the residual phase $e(-2\sqrt{h N_2 / c_1^\star})$ has $h$-derivative $\asymp (c_1^\star A)^{-1}$, so across the window $H \asymp c_1^\star A/e$ it oscillates by only $O(1/e)$ — at $g = 3$ ($e = 1$), **it does NOT oscillate across the window**.

What genuinely centers and annihilates the $t = 0$ Eisenstein main term $\log h + 2\gamma$ is **the far-gap support condition $\tilde{\chi}_2(0) = 0$** inside $g_{\mathrm{osc}}$:
$$\int_{-\infty}^{\infty} g_{\mathrm{osc}}(u; N_2, \tau, 0, c_1^\star)\,du = \widehat{g_{\mathrm{osc}}}(0) = \tilde{\chi}_2(0)\,\Phi_-\!\left(4\pi\sqrt{N_2 h_0/c_1^\star}\right) = 0,$$
because $\mathrm{supp}(\chi_2) \subset [c_1, c_2]$ with $c_1 > 0$ strictly excludes $v = 0$. Consequently,
$$\sum_{h \ge 1} (\log h + 2\gamma)\, g_{\mathrm{osc}}\!\left(\frac{h - c_1^\star x}{c_1^\star H}\right) = O\!\left(\frac{c_1^\star H^2}{x}\right) + O_C(H^{-C}) = O\!\left(\frac{c_1^\star}{Ne^2}\right) = O(c_1^\star T^{2-2g}) \ll 1.$$
Replacing $g_{\mathrm{osc}}$ by a nonnegative bump $\phi \ge 0$ destroys $\widehat{\phi}(0) = 0$, reviving $\sum \tau(h)\phi \sim \widehat{\phi}(0) H \log X_0$ and blowing up the 4th moment to $\gg H^4(\log X_0)^4 \gg H^2$, which explains `C3-410 §2` completely.

### 3.3 Why Centered Voronoi Does Not Unconditionally Close $T^8$ (`BARRIER / OPEN`)
1. **Sub-$X_0^{1/3}$ short-interval length:** At $c_1^\star = 1$, $X_0 = T^{10}$ and $H = T^{6-g}$, so for $8/3 < g \le 3$ we have $H < X_0^{1/3}$ (at $g = 3$, $H = T^3 = X_0^{3/10}$). Unconditional 4th-moment bounds $\frac{1}{X_0}\int_{X_0}^{2X_0} |\mathcal{S}_t|^4\,dx \ll_\varepsilon X_0^\varepsilon H^2$ are open in this short-interval regime (especially uniformly over the cuspidal/continuous spectral decomposition under Kuznetsov/Motohashi reciprocity).
2. **Bilinear $N_2$-correlation barrier:** Even assuming the sharp single-sum 4th moment $H^2$, $\langle |P_{\mathrm{true}}|^2 \rangle$ averages $|\sum_{N_2} b_{d,g_2}(N_2)\tilde{\chi}_1(N_2/N)\mathcal{S}_t(c_1^\star x; c_1^\star H, N_2)|^2$ over $x \asymp X_0$. Closing $N^3/L = T^{11-g}$ (saving $K = T$ over $N^2 L/A = T^9$ at $g=3$) requires **off-diagonal** cancellation between $(N_2, h)$ and $(N_2', h')$ with $|h - h'| \ll H$, coupled with the $\gcd(N_1, N_2) \le D_0$ Möbius sum.

---

## 4. Bilinear Arithmetic Cancellation & Cross-Cell Spectral Correlation

### 4.1 Dual Anatomy of `C3-412`'s Exact $T^{1/2}$ Gap (`PROVED`)
In `C3-412`, the unnormalized bilinear sum $\mathcal{S} = \sum_{a\sim A, d\sim G}\sum_{k,k'\sim K, j,l\sim U} c_{a,d}(k,k',j,l)\, e(wy)$ has $W = AG = T^{3+g}$ pairs $(a,d)$ and $N^2 = T^8$ tuples $(k,k',j,l)$, with $X_1 = A/\sigma$, $Y_1 = N\sigma^2$, $X_1 Y_1 = NG = T^{4+g}$, and stationary scalar $T^{-1-g/2}$ at balance.

The Bombieri–Iwaniec double large sieve gives $|\mathcal{S}|_{\mathrm{DLS}} \ll_\varepsilon (X_1 Y_1 E_w E_y)^{1/2} = (NG \cdot A^2 \cdot N^3/A)^{1/2} = T^{19/2 + g/2}$; multiplying by the scalar $T^{-1-g/2}$ yields $T^{17/2}$ uniformly in $g$. The remaining $T^{1/2}$ gap at $g = 3$ has **two algebraically equivalent readings**:
$$\frac{\mathrm{C3\text{-}412}^2}{\mathrm{Target}^2} = \frac{(NG)(AG)(N^3/A)}{(NG)(AG)(N^2)} = \frac{(NG)(AG)(N^3/A)}{(AG)(AG)(N^3/A)} = \frac{N}{A} = K = T.$$
1. **Energy reading:** Replacing $E_y \sim N^3/A$ by diagonal $N^2$ saves $\sqrt{A/N} = K^{-1/2} = T^{-1/2}$.
2. **Discrete-to-continuous $w$-transfer reading:** If the discrete $w$-average $\sum_{a\sim A, d\sim G} |\mathcal{S}(w_{a,d})|^2$ matched $(AG) \cdot \frac{1}{X_1}\int_{w\sim X_1} |\mathcal{S}(w)|^2\,dw \ll (AG) E_{y,G} \sim (AG)(N^2 L/A) = G N^2 L$, then Cauchy–Schwarz in $(a,d)$ would give $|\mathcal{S}| \ll (AG)^{1/2}(G N^2 L)^{1/2} = T^{6 + 3g/2}$, and multiplying by the scalar $T^{-1-g/2}$ would give $T^{5+g}$ — **hitting $T^8$ at $g=3$ and beating $T^8$ for all $g < 3$!** Thus the exact $T^{1/2}$ excess in `C3-412` is precisely the discrete-vs-continuous oversampling penalty $\frac{X_1 Y_1}{AG} = \frac{NG}{AG} = \frac{N}{A} = K = T$ (independent of $g$).

### 4.2 Bilinear Cancellation Audit on $e(w(\sqrt{kj}-\sqrt{k'l})^2)$ (`BARRIER`)
Using $(\sqrt{kj}-\sqrt{k'l})^2 = kj + k'l - 2\sqrt{kk'jl}$ at exact balance ($g=3$, unnormalized C3-412 $= T^{11}$, Target $= T^{21/2}$):

| Bilinear / Analytic Split | Diagonal Floor | Off-Diagonal Best Case | Status |
|---|---|---|---|
| **1A.** CS in $(a,d,k,k')$, open $(j,l)$ | $W K^2 U = T^{11}$ | $(WK^2)^{3/4} U^2 = T^{12}$ | **`BARRIER`** (diagonal already $= T^{11}$) |
| **1B.** CS in $(j,l)$, open $(a,d,k,k')$ | $U^2 (WK^2)^{1/2} = T^{10}$ | $(WK^2) U^{3/2} = T^{25/2}$ | **`BARRIER`** (off-diagonal too wide) |
| **1C.** CS in $(a,d,j,l)$, open $(k,k')$ | $W U^2 K = T^{13}$ | — | **`BARRIER`** ($T^{13} \gg T^{11}$) |
| **1D.** CS in $(a,d)$, Poisson in $a$ + geom. series in $d$ | $WN = T^{10}$ | $D \le 1$: hits target $T^{15}$ for $|\mathcal{S}|^2/W$; **$1 < D \le T^4$**: $N^4 \sqrt{W} = T^{19} \gg T^{16}$ | **`BARRIER`** for triangle inequality in $\Delta$ on $D > 1$ |
| **1E.** Fixed $(a,d,k,k')$, exponent pair $(1/6, 2/3)$ in $j, l$ | — | $T^{40/3} \gg T^{11}$ | **`BARRIER`** |
| **1F.** Fixed $w$, bilinear LS in $N_1$ vs $N_2$ on $e(-2w\sqrt{N_1 N_2})$ | $N = T^4$ | $|\mathcal{S}(w)| \ll (w N^3)^{1/2} = T^{15/2}$ (vs RMS target $T^{9/2}$) | **`BARRIER`** |
| **1G.** Mellin separation of $e(-2w\sqrt{kk'jl})$ (conductor $T^7$) | — | Hits $T^{21/2}$ *only* if linear phase $e(w(kj+k'l))$ does not multiply conductor | **`OPEN`** (coupled linear+radical conductor) |

**Notable positive structural observation in 1D (`PROVED`):** Opening $|\mathcal{S}|^2 \le W\sum_{N_1,N_2,N_3,N_4} b_{N_1,N_2}\overline{b_{N_3,N_4}} T(\Delta)$ ($\Delta = y_1 - y_2$) and applying Poisson in $a \sim A$ produces a phase $-\frac{d(\Delta+m)^2}{4\Delta}$ that is **linear in $d$**. Summing the geometric series in $d \sim G$ completely controls **all** $|\Delta| \le 1$ at the exact target $T^{15}$ for $|\mathcal{S}|^2/W$ (with $T^{-3} < D \le 1$ giving $N^3 G^{1/2} D^{-1/2} \le T^{15}$, decaying to $T^{27/2}$ at $D=1$). The sole obstruction is $1 < |\Delta| \le N$, where triangle inequality over $N^4$ tuples hits a $T^3$ wall ($T^{19} \gg T^{16}$), proving that signed cancellation across $(N_1,N_2,N_3,N_4)$ is unavoidable for $|\Delta| > 1$.

### 4.3 Cross-Cell Spectral Correlation & $\tau$-First Integration (`PROVED BARRIER` for unsigned bounds)
1. **Cross-mode $(s, r)$ correlation in `C3-412 §5`:** At exact balance ($\rho = 1$, $U = B$), $C_1 = 1 + U/B = 2 = O(1)$ and $C_0 = 1$, so there are only $O_\varepsilon(T^\varepsilon)$ effective $(s,r)$ Fourier modes. Thus **cross-mode correlation across $(s,r)$ cannot save any power $T^\eta$ ($\eta > 0$) at exact balance** (on skew rays it can save at most $C_0^{3/2} \le T^{\delta/2} \le T^{0.05}$, far short of $T^{1/2}$).
2. **Integrating $\tau$ first in $I = \int w(\tau) P_{\mathrm{true}}(\tau)\overline{O_{\mathrm{true}}(\tau)}\,d\tau$:** The localization $|\sqrt{N_1}-\sqrt{N_2}-\sqrt{N_3}+\sqrt{N_4}| \le (A\sqrt{N})^{-1}$ is identical to $|y_1 - y_2| \le X_1^{-1}$. Partitioning $[-2\sqrt{N}, 2\sqrt{N}]$ into $M = O(AN)$ bins of width $(A\sqrt{N})^{-1}$ gives by Cauchy–Schwarz (pigeonhole):
   $$E_y = \sum_{m=1}^{M} r_m^2 \ge \frac{(N^2)^2}{M} \gg \frac{N^3}{A} = T^9.$$
   Hence **no unsigned upper bound** on the 4-tuple sum after $\tau$-integration can beat $T^{17/2}$; genuine signed arithmetic cancellation across $(N_1,N_2,N_3,N_4)$ is necessary.

---

## 5. Precise Intermediate Lemmas & Minimal Missing Inputs (`CONDITIONAL`)

Because neither centered Voronoi nor bilinear/cross-cell methods unconditionally close $T^8$ today, we isolate two clean, `C3-410`-compliant conditional reductions with minimal missing inputs.

### Lemma A — Centered Oscillating Voronoi Short-Interval Correlation (Balance-Only Scope)
> **Scope:** Strictly exact balance $A = B = U = T^3$, $K = T$, $N = T^4$, $G = T^g$ ($5/2 < g \le 3$), $e = T^{g-3}$, $L = T^{1+g}$, $X_0 = A^2 N = T^{10}$, $H = c_1^\star A/e = c_1^\star T^{6-g}$. **Does NOT transfer losslessly to skewed scales $\delta > 0$.**
>
> **Setup:** Let $P_{\mathrm{true}}(\tau)$ be the exact product vector of §1.2 (with smooth weights $\widetilde{w}_i$, far-gap cutoff $\tilde{\chi}_2$ satisfying $\tilde{\chi}_2(0) = 0$, and exact Möbius mask $\alpha_{D_0}(d)$), and let $\mathcal{S}_t(c_1^\star x; H, N_2)$ be its exact centered oscillating Voronoi dual of §3.1 (whose $t = 0$ Eisenstein main term is unconditionally annihilated to $O(c_1^\star T^{2-2g})$ by $\int g_{\mathrm{osc}}(u)\,du = \tilde{\chi}_2(0) = 0$).
>
> **Minimal Missing Input (Hypothesis H-Voronoi, `OPEN`):** Uniformly in $c_1^\star \ll T^\varepsilon D_0$ and $|t| \ll T^\varepsilon(1+|\mu_{k_1}|)$, the coupled bilinear average of $\mathcal{S}_t$ satisfies
> $$\sum_{d, d' \le D_0} |\alpha_{D_0}(d)\alpha_{D_0}(d')| \cdot \frac{1}{X_0} \int_{X_0}^{2X_0} \left|\sum_{N_2 \asymp N} b_{d,g_2}(N_2)\,\tilde{\chi}_1\!\left(\frac{N_2}{N}\right) \mathcal{S}_t(c_1^\star x; H, N_2)\right|^2 dx \ll_\varepsilon T^\varepsilon \frac{N^3}{L}\cdot \frac{A}{e}.$$
>
> **Conclusion (`PROVED` conditional on H-Voronoi):** $\langle |P_{\mathrm{true}}|^2 \rangle \ll_\varepsilon T^\varepsilon N^3/L = T^{11-g+\varepsilon}$, and hence by Cauchy–Schwarz against `Codex-23`'s $\langle |O_{\mathrm{true}}|^2 \rangle \ll_\varepsilon T^\varepsilon NL$, $|I| \ll_\varepsilon T^\varepsilon N^2 = T^{8+\varepsilon}$.

### Lemma B — Native Discrete-to-Continuous $w$-Transfer / Centered Spectral Dispersion (Balance + Explicit Skew-Ray Scope)
> **Scope:** Both exact balance ($\delta = 0, C_0 = 1$) and skewed adjacent rays ($0 \le \delta \le 0.1$, $1 \le C_0 \le \rho^{-1/3}$, $U \asymp B$, $G = \sigma A$ with $5/2 < g \le 3$) in the native `C3-412 §§1–6` chart, retaining exact finite digits $E(a,d)$ and weighted $(s,r)$ modes $c_{s,r}(\lambda)$.
>
> **Minimal Missing Input (Hypothesis H-Dispersion, `OPEN`):** For the native weighted bilinear sum $\mathcal{S}_{s,r}(w) := \sum_{\lambda = (k,k',j,l)} c_{s,r}(\lambda)\, e(w y_\lambda)$ on the physical angle support $|\sqrt{N_1}-\sqrt{N_2}| \asymp \sigma\sqrt{N}$, there exists $\eta \in (0, 1/2]$ such that
> $$\sum_{s,r} \omega_{s,r}^{-1} \sum_{\substack{a \sim A \\ d \sim G}} \left|\mathcal{S}_{s,r}\!\left(\frac{a(a-d)}{d}\right)\right|^2 \ll_\varepsilon X^\varepsilon \rho \cdot (AG)\left(\frac{N}{A}\right)^{1 - 2\eta} E_{y,G}$$
> (saving $(N/A)^{2\eta}$ over the Bombieri–Iwaniec oversampling factor $X_1 Y_1 / (AG) = N/A$).
>
> **Conclusion (`PROVED` conditional on H-Dispersion):**
> 1. **Any $\eta > 0$** strictly breaks `C3-412`'s $T^{17/2}$ barrier at exact balance, yielding $O_\varepsilon(T^{17/2 - \eta + \varepsilon})$.
> 2. **Full discrete-to-continuous transfer ($\eta = 1/2$)** gives $O_\varepsilon(T^{5+g+\varepsilon}) \le O_\varepsilon(T^{8+\varepsilon})$ at exact balance for all $5/2 < g \le 3$, and on skewed rays replaces $\sqrt{N/A} = T^{1/2 + 7\delta/6}$ in `C3-412 §5`, closing the off-balance radial-shell target $N^2 \rho^{2/3} B C_0 / U$ (where the `C3-412` excess is $\le T^{1/2}$) with $T^{7\delta/6}$ spare room (while the native $AKH\rho^{-1/3} = T^8$ target still requires controlling the separate $C_0^{3/2}$ / skew-ray factor $\rho^{7\delta/3}$ vs $\sqrt{N/A}$).

---

## 6. Reproducible Verification & `C3-410` Audit Compliance

All exact rational exponent tables (§2), exact Möbius inclusion–exclusion identities on actual short-factor product labels $N_i = k_i n_i$ (0 discrepancy across all 6 test boxes, replacing the generic `cop_freqs` density bug noted in `C3-410 §3`), and finite $t = 0$ Voronoi diagnostics (confirming $g_+$ blows up as $H^4$ while far-gap zero-mean $g_{\mathrm{fg}}$ suppresses the $t = 0$ main term by $> 10^{10}$ at $H = 160$ — **finite diagnostic only, NOT an asymptotic proof**) are reproduced by:
- Script: `carmichael/research/2027-01-02/verify_far_gap_centered_voronoi.py` (stdlib only)
- Captured output: `carmichael/research/2027-01-02/verification-output-centered-voronoi.txt`
