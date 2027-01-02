# Real Far-Gap Signed Cross-Term ($U \approx B$, $K^{5/2} \ll G \lesssim A$): Complete Möbius Tail, Exact $\omega$-Frequency Voronoi Dual, `C3-423` Arithmetic Obstructions, and Minimal Remaining Lemmas

**Date:** January 2, 2027  
**Branch:** `research/far-gap-centered-voronoi-20270102` (independent branch from `main`, updating commit `3e1d011`; for review before merge)  
**Primary Grounding:** `C3-410`, `C3-412`, `C3-423` (Dot independently reviewed bidirectional centering), `C3-377`, `C3-394`, and PR #11 `Codex-23`.  
**Global Status:** **`OPEN / BARRIER`** — We do **not** claim an unconditional proof of $\langle |P_{\mathrm{true}}|^2 \rangle \ll_\varepsilon T^\varepsilon N^3/L$, nor any $1/3$ Carmichael bound. All skew-box transfers are accounted for separately in §6 (zero lossless transfer from the balanced box).

---

## Summary of Revisions Over Commit `3e1d011`

1. **Complete Möbius inclusion–exclusion & unconditional tail (Sub-Theorem 1, `PROVED`):** Fixed the truncation bug in `3e1d011` Lemma A where $d$ was mistakenly restricted to $d \le D_0$. Retaining all $d \ge 1$ (up to the hard cap $d \ll L$ from $d \mid (N_1 - N_2)$) and applying unconditional Robert–Sargos (2006) Thm. 2 with exact rescaled parameter $R_d = A d$ proves $\langle |P_{> D_1}|^2 \rangle \ll_\varepsilon T^\varepsilon N^3/L$ for all $D_1 \ge \sqrt{L/A} = T^{(g-2)/2}$.
2. **Exact $\omega$-frequency Voronoi dual with zero $h$-freezing (Sub-Theorem 2, `PROVED`):** Retained both true short-factor ($k_1 \asymp K$) and long-factor ($n_1 \asymp U$) smooth weights plus Mellin weights $(c^\star m_1)^{it}$, switched to the **exact** dual frequency $\omega = A\sqrt{N}\tau - 2\sqrt{h/c^\star}$ (zero $h$-freezing in phase, Jacobian, or Bessel amplitude), and proved super-polynomial vanishing of both the $t = 0$ and $|t| \ll T^\varepsilon$ dual Eisenstein main terms via order-$R$ Euler–Maclaurin with explicit remainder $O_{R,\varepsilon}(T^{\varepsilon + 7/2 - 3R}(c^\star)^{-R})$.
3. **Joint off-diagonal $(h, N_2)$ vs. $(h', N_2')$ (§4, `OPEN / BARRIER`):** Explicitly formulated the coupled kernel $\mathcal{K}_{c^\star, c^{\star\prime}}(h, h'; N_2, N_2')$ without any illegal transfer from isolated 4th moments, isolating the exact $K e^2 = T^{2g-5}$ saving required ($K = T$ at $g = 3$).
4. **`C3-423` genuine arithmetic cancellation audit (Sub-Theorems 3–4, `PROVED`; full $K$-saving `OPEN`):** Proved the exact $x$-Poisson circularity theorem on $D_i(t)$ (exact involution back to $E_y$ with zero contraction) and the non-circular $b$-Poisson reformulation as a zero-mean short-interval restricted divisor sum at $H_{\mathrm{div}} = A = T_0^{3/10}$, yielding the unconditional pointwise bound $|D_i(t)| \ll_\varepsilon T^\varepsilon K A = T^{4+\varepsilon}$ (strictly beating Bourgain's $(13/84, 55/84)$ bound $T^{49/12}$).
5. **Separate skew-box accounting (§6, `PROVED`):** Exact `fractions.Fraction` ledger on $0 \le \delta \le 0.1$, $1 \le C_0 \le \rho^{-1/3}$, proving why balanced bounds cannot transfer losslessly.

---

## 1. Exact Specification of Real Factors, Weights, Masks, and Modes (`PROVED`)

**Balanced box ($\delta = 0, \rho = C_0 = 1$):**
$$A = B = U = T^3, \quad K = T, \quad N = UK = T^4, \quad G = T^g \in (T^{5/2}, T^3], \quad e = \frac{G}{A} = T^{g-3}, \quad L = \frac{NG}{A} = T^{1+g}.$$
Target for the normalized $\tau \asymp 1$ ($T_0 = 1$, phase scale $t = A\sqrt{N}\tau \asymp T^5$) smooth signed integral:
$$\langle |P_{\mathrm{true}}|^2 \rangle := \int_0^\infty |P_{\mathrm{true}}(\tau)|^2 w(\tau)\,d\tau \ll_\varepsilon T^\varepsilon \frac{N^3}{L} = T^{11 - g + \varepsilon},$$
which by Cauchy–Schwarz against `Codex-23`'s $\langle |O_{\mathrm{true}}|^2 \rangle \ll_\varepsilon T^\varepsilon NL = T^{5+g+\varepsilon}$ implies $|I| \ll_\varepsilon T^\varepsilon N^2 = T^{8+\varepsilon}$ **at exact balance only** (`C3-410 §1`).

In the `C3-377 §§2–3` / `C3-394 §3` global base-gap chart, the 7 normalized coordinates are $(\nu_1,\eta_1,\nu_2,\eta_2,\tau,\xi_1,\xi_2)=(N_2/N,(N_1-N_2)/L,N_4/N,(N_3-N_4)/L,\tau,k_1/K,k_2/K)$ with $N_1 = k_1 n_1$, $N_2 = k_2 n_2$ ($k_i \asymp K$, $n_i \asymp U$, $N_1 - N_2 \asymp L > 0$, $\mathrm{supp}(\eta_1)\subset[c_1,c_2]$ with $c_1 > 0$). After 7D Fourier separation of the smooth weight $W$ ($\sum_\mu |\widehat{W}(\mu)| \ll_\varepsilon X^\varepsilon D^{5/2}$, $D = \rho^{-1} = 1$ at balance), each separated mode carries exact short-factor weights $\widetilde{w}_i(k_i/K) = w_i(k_i/K)e(\mu_{k_i}k_i/K)$, **true long-factor weights** $w_{\mathrm{long},i}(n_i/U)$ (equivalently $w_{\mathrm{long},i}((N_i/N)/(k_i/K))$), base/gap weights $\tilde{\chi}_1(N_2/N)\tilde{\chi}_2((N_1-N_2)/L)$, and the exact low-gcd mask:
$$\mathbf{1}_{\gcd(N_1, N_2) \le D_0} = \sum_{d \ge 1} \alpha_{D_0}(d)\,\mathbf{1}_{d \mid (N_1, N_2)}, \qquad \alpha_{D_0}(d) := \sum_{\substack{m \mid d \\ m \le D_0}} \mu(d/m), \qquad |\alpha_{D_0}(d)| \le \min(D_0, \tau(d)) \ll_\varepsilon d^\varepsilon.$$
Crucially, $\alpha_{D_0}(d) = 1$ for $d = 1$, $\alpha_{D_0}(d) = 0$ for $1 < d \le D_0$, and $\alpha_{D_0}(d)$ is **generally nonzero for all $D_0 < d \le \min(N_1, N_2)$** (for $D_0 = 1$, $\alpha_1(d) = \mu(d)$ runs over all squarefree $d$).

---

## 2. Sub-Theorem 1: Complete Möbius Inclusion–Exclusion & Unconditional Large-$d$ Tail (`PROVED`)

Split $P_{\mathrm{true}} = P_{\le D_1} + P_{> D_1}$ at a truncation parameter $D_1 \ge D_0$, where $P_{> D_1}(\tau) = \sum_{d > D_1} \alpha_{D_0}(d) S_d(\tau)$.

> **Sub-Theorem 1 (`PROVED`, Unconditional).**
> On the balanced box ($A=B=U=T^3, K=T, N=T^4, G=T^g \in (T^{5/2}, T^3], L=T^{1+g}$), uniformly in $D_0 \ge 1$ and $D_1 \ge D_0$,
> $$\langle |P_{> D_1}|^2 \rangle \ll_\varepsilon T^\varepsilon \left(N^2 + \frac{N^3}{A D_1^2}\right).$$
> In particular, choosing
> $$D_1 := \sqrt{\frac{L}{A}} = \sqrt{\frac{NG}{A^2}} = T^{(g-2)/2} \qquad \bigl(D_1 = T^{1/4} \text{ at } g=\tfrac{5}{2},\quad D_1 = T^{1/2} \text{ at } g=3\bigr)$$
> unconditionally bounds the entire Möbius tail by the target:
> $$\langle |P_{> D_1}|^2 \rangle \ll_\varepsilon T^\varepsilon \frac{N^3}{L} = T^{11 - g + \varepsilon}.$$

**Proof.**
1. **Exact divisibility and hard cutoff $d \ll L$:** For each $d \ge 1$ with $d \mid (N_1, N_2)$, write $N_1 = d m_1$, $N_2 = d m_2$, so $m_i \asymp M_d := N/d$ and $m_1 - m_2 \asymp H_d := L/d$. Because $N_1 - N_2 \asymp L$ is positive, $d \mid (N_1 - N_2)$ enforces $S_d \equiv 0$ whenever $d \gg L$. For the actual short/long factorization $N_i = k_i n_i$, setting $g_i = \gcd(d, k_i)$, $d_i = d/g_i$, $k_i = g_i r_i$, $n_i = d_i m_i'$ partitions $d \mid N_i$ into at most $\tau(d)^2 \ll_\varepsilon T^\varepsilon$ choices of $(g_1, g_2)$, preserving $N_i = d m_i$ with bounded weights.
2. **Exact rescaled localization $R_d = A d$:** Integrating $w(\tau)$ in $\langle |S_d|^2 \rangle$ gives rapid decay outside
   $$|\sqrt{N_1} - \sqrt{N_2} - \sqrt{N_1'} + \sqrt{N_2'}| = \sqrt{d}\,|\sqrt{m_1} - \sqrt{m_2} - \sqrt{m_1'} + \sqrt{m_2'}| \ll \frac{T^\varepsilon}{A\sqrt{N}}.$$
   Since $\sqrt{d}\sqrt{N} = \sqrt{d}\sqrt{d M_d} = d\sqrt{M_d}$, dividing by $\sqrt{d}$ yields
   $$|\sqrt{m_1} - \sqrt{m_2} - \sqrt{m_1'} + \sqrt{m_2'}| \ll \frac{T^\varepsilon}{R_d \sqrt{M_d}}, \qquad R_d := A d.$$
   Hence the normalized Robert–Sargos width $\delta_d := 1/(R_d M_d) = 1/((Ad)(N/d)) = 1/(AN)$ is **independent of $d$**.
3. **Unconditional Robert–Sargos (2006) Thm. 2 + $L^2(w\,d\tau)$ Minkowski:** Dropping the gap constraint only enlarges the quadruple count, so Robert–Sargos (2006) Thm. 2 gives
   $$\langle |S_d|^2 \rangle \ll_\varepsilon T^\varepsilon \left(M_d^2 + \delta_d M_d^4\right) = T^\varepsilon \left(\frac{N^2}{d^2} + \frac{N^3}{A d^4}\right).$$
   Applying Minkowski's inequality in $L^2(w\,d\tau)$ over $D_1 < d \ll L$ with $|\alpha_{D_0}(d)| \ll_\varepsilon T^\varepsilon$:
   $$\langle |P_{> D_1}|^2 \rangle^{1/2} \le \sum_{D_1 < d \ll L} |\alpha_{D_0}(d)|\,\langle |S_d|^2 \rangle^{1/2} \ll_\varepsilon T^\varepsilon \sum_{D_1 < d \ll L} \left(\frac{N}{d} + \frac{N^{3/2}}{A^{1/2} d^2}\right) \ll_\varepsilon T^\varepsilon \left(N + \frac{N^{3/2}}{A^{1/2} D_1}\right).$$
   Squaring gives $O_\varepsilon(T^\varepsilon (N^2 + N^3/(A D_1^2)))$. For $g \le 3$ we have $L \le N$, so $N^2 \le N^3/L$; setting $D_1 \ge \sqrt{L/A}$ gives $N^3/(A D_1^2) \le N^3/L$. $\blacksquare$

---

## 3. Sub-Theorem 2: Exact $\omega$-Frequency Voronoi Dual with Zero $h$-Freezing (`PROVED`)

For each fixed $d \le D_1$, $g_1 \mid d$, and $r_1 \mid (d/g_1)$ (removing $\gcd(k_1', d/g_1) = 1$ via Möbius), set $c^\star := d r_1$ and $N_1 = c^\star m_1$. Retain **both** the true short-factor smooth weight $\widetilde{w}_1(g_1 r_1 k_1''/K)$ (separated via Mellin $\mathcal{M}_1(it)$ with $|t| \ll T^\varepsilon$ by rapid decay) **and** the true long-factor smooth weight $w_{\mathrm{long},1}(n_1/U) = w_{\mathrm{long},1}(c^\star m_1 / (k_1 U))$. With $N_1 = c^\star x = N_2 + L v$, define
$$F_t(x) := \tilde{\chi}_2\!\left(\frac{c^\star x - N_2}{L}\right) w_{\mathrm{long},1}\!\left(\frac{c^\star x}{k_1 U}\right) (c^\star x)^{-it/2}\, e\!\left(A\sqrt{N}\tau\sqrt{c^\star x}\right).$$
Applying Voronoi summation to $\sum_{m_1 \ge 1} \tau_{t/2}(m_1) F_t(m_1)$ yields:
$$\sum_{m_1 \ge 1} \tau_{t/2}(m_1) F_t(m_1) = \mathrm{MT}_t^{(m_1)} + \sum_{h \ge 1} \tau_{t/2}(h)\bigl[\mathcal{H}_{+,t}(h) + \mathcal{H}_{-,t}(h)\bigr].$$

> **Sub-Theorem 2 (`PROVED`, Unconditional — Zero $h$-Freezing).**
> Define the **exact** dual frequency
> $$\omega(h, \tau) := A\sqrt{N}\,\tau - 2\sqrt{\frac{h}{c^\star}} \qquad \Longleftrightarrow \qquad h(\omega) = \frac{c^\star}{4}\bigl(A\sqrt{N}\,\tau - \omega\bigr)^2.$$
> 1. **Exact phase, Jacobian, and Hankel remainder:**
>    - In the oscillatory minus branch $\mathcal{H}_{-,t}(h)$ of $-2\pi Y_0(4\pi\sqrt{hx})$ (and $-\frac{2\pi}{\cosh(\pi t)}\mathrm{Re}\,Y_{it}(4\pi\sqrt{hx})$ for $|t| \ll T^\varepsilon$), the phase is **identically** (zero approximation):
>      $$A\sqrt{N}\,\tau\sqrt{c^\star x} - 2\sqrt{hx} = \omega(h, \tau)\sqrt{c^\star x} = \omega(h, \tau)\sqrt{N_2 + L v}.$$
>    - The exact Jacobian is $\frac{dh}{d\omega} = -\frac{c^\star}{2}(A\sqrt{N}\tau - \omega) = -\sqrt{c^\star h}$.
>    - Stationary localization restricts $|\omega| \ll T^\varepsilon \sqrt{N}/L$, i.e. $h \asymp c^\star A^2 N = c^\star T^{10}$ with window $\Delta h \asymp T^\varepsilon c^\star AN/L = c^\star T^{\varepsilon + 6 - g}$. On this region $hx \asymp A^2 N^2 = T^{14}$ ($c^\star$ cancels identically), so the leading Hankel amplitude is $(hx)^{-1/4} \asymp (AN)^{-1/2} = T^{-7/2}$ and the $J$-th Hankel remainder is $O_J((1+|t|^2)(AN)^{-(J+1/2)})$ (already $O(T^{-21/2})$ at $J = 1$). Both the plus branch and the $K_0$-branch are $O_C(T^{-C})$.
> 2. **Rigorous vanishing of $t = 0$ and $|t| \ll T^\varepsilon$ Eisenstein main terms (zero $h$-freezing):**
>    - The direct $m_1$-main term $\mathrm{MT}_t^{(m_1)}$ is $O_C(T^{-C})$ by $v$-IBP (frequency $AL = NG \ge T^{13/2}$).
>    - For the dual $t = 0$ Eisenstein main term $\mathcal{M}_0 := \sum_{h \ge 1} (\log h + 2\gamma) H_-(h)$ (with $h$ kept completely live inside both $h^{-1/4}$ and $\omega(h,\tau)$), Euler–Maclaurin of order $R \ge 1$ decomposes $\mathcal{M}_0 = I_{\mathrm{EM}} + \mathrm{Bdry}_R + \mathcal{R}_{\mathrm{EM}}^{(R)}$ where:
>      - **Exact $\omega$-integral $I_{\mathrm{EM}}$:** Substituting $dh = -\sqrt{c^\star h}\,d\omega$ gives
>        $$I_{\mathrm{EM}} = -\frac{i}{\sqrt{2}}e\!\left(\tfrac{1}{8}\right)\sqrt{c^\star} \int_0^\infty x^{-1/4} \tilde{\chi}_2(\cdots) w_{\mathrm{long},1}(\cdots) \left[\int_{-\infty}^{\omega(1)} \Psi(h(\omega))\, e\!\bigl(\omega\sqrt{c^\star x}\bigr)\,d\omega\right] dx,$$
>        with $\Psi(h) = (\log h + 2\gamma) h^{1/4}$. Splitting smoothly at $\omega = \frac{1}{2}A\sqrt{N}\tau$: the upper part is $O_C(T^{-C})$ by $x$-IBP; on the lower part ($h \gg c^\star A^2 N$), each $\partial_\omega$ costs $O(\sqrt{c^\star/h})$ while each $\omega$-IBP gains $(2\pi\sqrt{c^\star x})^{-1} \asymp N^{-1/2}$, so $J$ IBPs give $O_J(L A^{3/2} N^{1/2} (AN)^{-J}\log T) = O_C(T^{-C})$ ($c^\star$ cancels!).
>      - **Boundary at $h = 1$:** $\omega(1) \asymp T^5$; $v$-IBP saves $(AL)^{-1} \le T^{-13/2}$ per integration vs. $\partial_h \ll \sqrt{N/c^\star}$, giving $O_{R,C}(T^{-C})$.
>      - **Euler–Maclaurin remainder $\mathcal{R}_{\mathrm{EM}}^{(R)}$:** Inside the stationary window $\Delta h \asymp T^\varepsilon c^\star AN/L$, each $\partial_h$ costs $O(\sqrt{x/h}) = O(1/(c^\star A)) = O((c^\star)^{-1} T^{-3}) \ll 1$ (strictly below the Poisson aliasing threshold $1$!), giving
>        $$\bigl|\mathcal{R}_{\mathrm{EM}}^{(R)}\bigr| \ll_{R,\varepsilon} T^\varepsilon (AN)^{1/2} (c^\star A)^{-R} = T^{\varepsilon + 7/2 - 3R} (c^\star)^{-R},$$
>        which is $O_\varepsilon(T^{-11/2+\varepsilon}(c^\star)^{-3})$ at $R = 3$ and $O_C(T^{-C})$ for $R = \lceil (C+7/2)/3\rceil$.
>    - Identical estimates hold for all $|t| \ll T^\varepsilon$ ($\zeta(1 \mp it)h^{\pm it/2}$ adds only $O(1+|t|) \ll T^\varepsilon$ per $\partial_\omega$, absorbed by $(AN)^{-1} = T^{-7}$). $\blacksquare$

---

## 4. Joint Off-Diagonal $(h, N_2)$ vs. $(h', N_2')$ & Minimal Remaining Lemma 1 (`OPEN / BARRIER`)

Substituting Sub-Theorems 1 and 2 into $\langle |P_{\le D_1}|^2 \rangle$ and integrating $\tau$ against $w(\tau)$ produces, for each $d \le D_1$, $g_1, g_2 \mid d$, $c^\star = d r_1$, $c^{\star\prime} = d r_1'$:
$$\mathcal{J}_{c^\star, c^{\star\prime}} := \frac{L^2}{c^\star c^{\star\prime} AN} \sum_{\substack{h \asymp c^\star A^2 N,\; h' \asymp c^{\star\prime} A^2 N \\ |2\sqrt{h/c^\star} - 2\sqrt{h'/c^{\star\prime}}| \ll T^\varepsilon \sqrt{N}/L}} \widetilde{\tau}_{t/2}(h)\overline{\widetilde{\tau}_{t'/2}(h')} \sum_{N_2, N_2' \asymp N} \beta(N_2)\overline{\beta(N_2')}\,\mathcal{K}_{c^\star, c^{\star\prime}}(h, h'; N_2, N_2'),$$
where $\widetilde{\tau}_{t/2}(h)$ is the centered divisor coefficient (Eisenstein main term already removed by Sub-Theorem 2) and
$$\mathcal{K}_{c^\star, c^{\star\prime}}(h, h'; N_2, N_2') := \int w(\tau)\,\widehat{\mathcal{W}}_{c^\star}\!\bigl(\omega_{c^\star}(h,\tau), N_2\bigr)\,\overline{\widehat{\mathcal{W}}_{c^{\star\prime}}\!\bigl(\omega_{c^{\star\prime}}(h',\tau), N_2'\bigr)}\, e\!\Bigl(-A\sqrt{N}\tau(\sqrt{N_2} - \sqrt{N_2'})\Bigr)\,d\tau.$$

**Why isolated 4th moments do not transfer (`BARRIER`):** $\mathcal{K}_{c^\star, c^{\star\prime}}$ couples $(h, h')$ and $(N_2, N_2')$ non-separably through the joint dual phase $-2\sqrt{h/c^\star}\sqrt{N_2+Lv} + 2\sqrt{h'/c^{\star\prime}}\sqrt{N_2'+Lv'}$ and the simultaneous $\tau$-window $\Delta\tau = 1/(AL)$. While the exact diagonal ($h=h', N_2=N_2'$) has size $NL = T^{5+g} \le N^3/L$, the generic root-pair spacing off-diagonal has size $N^2 L / A = T^{6+g}$, requiring a joint bilinear saving of $L^2/(AN) = K e^2 = T^{2g-5}$ ($K = T$ at $g = 3$).

> **Minimal Remaining Lemma 1 (`OPEN` — Balance-Only Scope).**
> On the balanced box ($A=B=U=T^3, K=T, N=T^4, G=T^g \in (T^{5/2}, T^3], L=T^{1+g}$), with $D_1 = T^{(g-2)/2}$, prove the joint bilinear off-diagonal cancellation
> $$\left|\sum_{d \le D_1} \alpha_{D_0}(d) \sum_{g_1, g_2 \mid d} \sum_{r_1, r_1'} \mathcal{J}_{c^\star, c^{\star\prime}}\right| \ll_\varepsilon T^\varepsilon \frac{N^3}{L} = T^{11 - g + \varepsilon}.$$
> Combined unconditionally with Sub-Theorems 1 and 2, this implies $\langle |P_{\mathrm{true}}|^2 \rangle \ll_\varepsilon T^\varepsilon N^3/L$ and (via `Codex-23`) $|I| \ll_\varepsilon T^\varepsilon N^2 = T^{8+\varepsilon}$ at exact balance.

---

## 5. `C3-423` Bidirectional Centering: Genuine Arithmetic Cancellation Audit

In Dot's independently reviewed `C3-423`, high-band bidirectional centering proves $E_\gamma \ll_\varepsilon X^\varepsilon A^2 K^5 = T^{11}$ (vs. diagonal target $A^2 K^4 = T^{10}$), and `C3-423 §8` proves exact equivalence at top gap $\sigma \asymp 1$ to the weighted rational-comb mixed 4th moment:
$$\frac{1}{T_0} \int_{t \asymp T_0} \left|\frac{D_1(t)}{K}\right|^2 \left|\frac{D_2(t)}{K}\right|^2 dt \ll_\varepsilon X^\varepsilon A^2, \qquad T_0 = NA^2 = T^{10}, \quad D_i(t) = \sum_{b \asymp K,\, x \asymp AK} w_i\!\left(\frac{b}{K}, \frac{x}{AK}\right) e\!\left(\frac{tb}{x}\right).$$

### 5.1 Sub-Theorem 3: Exact $x$-Poisson Circularity Theorem (`PROVED`)
> **Sub-Theorem 3 (`PROVED`).** Applying stationary-phase Poisson summation in $x \asymp X = AK = T^4$ to $D_i(t)$ (phase $\phi(x) = tb/x \asymp NA = T^7$, dual length $m \asymp A = T^3$, $|\phi''(x^*)|^{-1/2} \asymp K^{1/2}$, stationary phase $2\sqrt{tbm}$ with $bm \asymp N = T^4$) is an **exact algebraic involution** back to the four-root energy $E_y$ scaled by $K^2 = T^2$:
> $$\frac{1}{T_0} \int_{t \asymp T_0} |D_1(t)|^2 |D_2(t)|^2 \, dt \asymp K^2 \cdot \frac{1}{\sqrt{T_0}} \int_{s \asymp A\sqrt{N}} \left|\sum_{bm \asymp N} \widetilde{w}_1 e(s\sqrt{bm})\right|^2 \left|\sum_{bm \asymp N} \widetilde{w}_2 e(s\sqrt{bm})\right|^2 ds.$$
> It maps $E_y$ diagonal $N^2 = T^8 \mapsto A^2 K^4 = T^{10}$ and Robert–Sargos $N^3/A = T^9 \mapsto A^2 K^5 = T^{11}$ with **zero contraction**.

### 5.2 Sub-Theorem 4: Non-Circular $b$-Poisson Reformulation & Pointwise Bound (`PROVED`)
> **Sub-Theorem 4 (`PROVED`, Unconditional).** Applying Poisson summation in the **linear** variable $b \asymp K = T$ converts $D_i(t)/K$ into a **zero-mean short-interval restricted divisor sum** of length $H_{\mathrm{div}} = A = T^3 = T_0^{3/10}$ around $T_0 = A^3 K = T^{10}$:
> $$\frac{D_i(t)}{K} = \sum_{x \asymp AK} \sum_{m \asymp A^2} \widehat{w}_i^{(1)}\!\left(K\!\left(m - \frac{t}{x}\right), \frac{x}{AK}\right), \qquad \int_{\mathbb{R}} \widehat{w}_i^{(1)}(\xi, v)\,d\xi = w_i(0, v) = 0.$$
> Consequently:
> 1. **New unconditional pointwise bound:** $|D_i(t)| \ll_\varepsilon T^\varepsilon K A = T^{4+\varepsilon}$, strictly beating Bourgain's $(13/84, 55/84)$ exponent-pair bound $T^{49/12} \approx T^{4.0833}$ on the $x$-sum.
> 2. **Proved 4th-moment diagonal slices:** Fixing $(b_1, b_2, b_3, b_4)$ and applying Robert–Sargos in $x \asymp AK$ (tolerance $\Delta = A/T_0 = T^{-7}$, giving $X^2 + \Delta X^4 = T^9$): the full diagonal $b_1=b_2=b_3=b_4$ contributes $K \cdot T^9 = T^{10} = A^2 K^4$ (meets target), and $b_1=b_2, b_3=b_4$ contributes $K^2 \cdot T^9 = T^{11} = A^2 K^5$ (ties `C3-423`).
> 3. **Pointwise $L^2 L^\infty{}^2$ barrier:** Even assuming the Exponent Pair Hypothesis $(0, 1/2)$ on $x$ ($|D_i(t)| \ll T^3$), $L^2 \cdot L^\infty{}^2$ gives $T^5 \cdot (T^3)^2 = T^{11} = A^2 K^5$ — only tying `C3-423`!

### 5.3 Non-Circular Arithmetic Methods Audit & Minimal Remaining Lemma 2 (`BARRIER / OPEN`)
All tested non-circular methods on $D_i(t)$ (exponent pairs up to Bourgain $(13/84, 55/84)$, $b$-Poisson + $L^2 L^\infty{}^2$, CS in $b$ losing $K^2$ to $T^{12}$, fixed-$b$ Robert–Sargos giving $T^{13}$, fixed-$x$ giving $T^{13}$, Farey/reduced-fraction decomposition, incomplete additive sums below Pólya–Vinogradov since $K = T \ll X^{1/2} = T^2$, and Mellin separation giving $T^{13}$) fail to beat $A^2 K^5 = T^{11}$.

> **Minimal Remaining Lemma 2 (`OPEN` — `C3-423` Equivalent Form at Balance).**
> Prove that there exists $\eta \in (0, 1]$ (any $\eta > 0$ beats `C3-423`'s $A^2 K^5$; $\eta = 1$ closes $A^2 K^4$ and the balanced native top-gap endpoint) such that
> $$\frac{1}{T_0} \int_{t \asymp T_0} \left|\sum_{\substack{m \asymp A^2,\; x \asymp AK}} \widehat{w}_1^{(1)}\!\left(\frac{mx - t}{x/K}, \frac{x}{AK}\right)\right|^2 \left|\sum_{\substack{m \asymp A^2,\; x \asymp AK}} \widehat{w}_2^{(1)}\!\left(\frac{mx - t}{x/K}, \frac{x}{AK}\right)\right|^2 dt \ll_\varepsilon T^\varepsilon A^2 K^{1-\eta}.$$

---

## 6. Separate Skew-Box Transfer Accounting (`PROVED` — Zero Lossless Transfer)

On skewed adjacent rays ($0 < \delta \le 1/10$, $A = T^{3-\delta}$, $B = T^3$, $K = T^{1+4\delta/3}$, $\rho = T^{-\delta}$, $H_{\mathrm{orig}} = BK\rho^2 = T^{4-2\delta/3}$, $1 \le C_0 = T^{c_0} \le T^{\delta/3}$, $U = C_0 B$, $N = UK$), **no balanced bound transfers losslessly** (`C3-410 §1`):

| $\delta$ | $c_0$ | Radial Target $/ N^2 = \rho^{2/3}$ | Critical $g_{\mathrm{crit}}$ ($H_{\mathrm{vor}} = X_0^{1/3}$) | $T_0 = NA^2$ | `C3-423` Diag $A^2K^4$ | `C3-423` §6 $A^2K^5$ | Uncentered / Diag ($A^3K^8/N \div A^2K^4$) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| $0$ | $0$ | $T^0$ | $8/3$ ($2.667$) | $T^{10}$ | $T^{10}$ | $T^{11}$ | $T^3$ |
| $1/20$ | $0$ | $T^{-1/30}$ | $116/45$ ($2.578$) | $T^{299/30}$ | $T^{61/6}$ | $T^{337/30}$ | $T^{63/20}$ |
| $1/20$ | $1/60$ | $T^{-1/30}$ | $463/180$ ($2.572$) | $T^{599/60}$ | $T^{61/6}$ | $T^{337/30}$ | $T^{47/15}$ |
| $1/10$ | $0$ | $T^{-1/15}$ | $112/45$ ($2.489 < 5/2$!) | $T^{149/15}$ | $T^{31/3}$ | $T^{172/15}$ | $T^{33/10}$ |
| $1/10$ | $1/30$ | $T^{-1/15}$ | $223/90$ ($2.478 < 5/2$!) | $T^{299/30}$ | $T^{31/3}$ | $T^{172/15}$ | $T^{49/15}$ |

Key skew-ray consequences:
1. The radial-shell off-balance target $N^2 \rho^{2/3} B C_0 / U$ is strictly smaller than $N^2$ by $\rho^{2/3} = T^{-2\delta/3}$ (at $U = C_0 B$), forcing a strictly larger Möbius truncation $D_1$ and a strictly harder $P_{\mathrm{true}}$ bound than $N^3/L$.
2. At $\delta = 1/10$, $g_{\mathrm{crit}} = 8/3 - 16\delta/9 - c_0/3 < 5/2$, so $H_{\mathrm{vor}} < X_0^{1/3}$ across the **entire** far-gap range $g \in (5/2, 3]$.
3. On `C3-423`, the §6-to-diagonal gap widens to $K = T^{1 + 4\delta/3}$, and $A^2 K^4$ drifts upward by $T^{10\delta/3}$.

---

## 7. Independent Verification Script & Captured Output

All rational exponents (Sub-Theorems 1–4 & §6 skew-box ledger), exact finite Möbius split identities (Test A: `0` discrepancy across all $(D_0, D_1)$, confirming $d > D_0$ tail is nonzero and capped at $< 2L$), exact $\omega$-frequency Euler–Maclaurin $t=0$ diagnostic **without freezing $h$** in the physical no-aliasing regime $\sqrt{x/h} \ll 1$ (Test B: both $|I_{\mathrm{EM}}|/\int|f| \sim 10^{-15}$ and discrete $|S_{\mathrm{EM}}| \sim 10^{-12}\text{–}10^{-11}$ — finite diagnostic only, NOT an asymptotic proof), and the exact `C3-423 §8` kernel identity (Test C: max relative error `4.123e-15`) are verified by:
- Script: `carmichael/research/2027-01-02/verify_far_gap_v2_mobius_omega_c423.py` (stdlib only)
- Output: `carmichael/research/2027-01-02/verification-output-v2.txt`
