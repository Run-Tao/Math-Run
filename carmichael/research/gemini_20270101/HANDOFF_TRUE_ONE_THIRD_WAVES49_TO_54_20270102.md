# 3-Prime Carmichael True $1/3$ Exponent — Cloud Swarm Handoff (Waves 49–54)

- **Date**: 2027-01-02
- **Target**: Unconditional proof of $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ (zero LP fraction-shaving)
- **Cloud Master Doc**: `C3_True_One_Third_Handoff_Wave3_to_Wave6_20270101` (full export saved alongside as `HANDOFF_TRUE_ONE_THIRD_CLOUD_FULL_THROUGH_WAVE54_20270102.txt`)
- **Benchmark Vertices** ($\log_X$ scale):
  - **HB 7/20**: $(a,b,c,m) = (1/10, 3/20, 3/20, 1/5)$, $K = 1/10$, $T = 3/20$, $D_1 = 3/10$, $H = 1/10$, $B^* = 1/10$, $M B^{7/8} = 53/160$, $\text{Weil}_{\text{kernel}} = 3/8$, $\text{Weil}_{\text{std}} = 19/40$, $\text{Target}_{\text{std}} = 69/160$ (required saving $7/160$ in $\log_X$, i.e., $147/160 = 0.91875$ in scale-21 $\log_T$).
  - **$v_{78}$**: $(a,b,c,m) = (5/51, 8/51, 8/51, 10/51)$, $K = 5/51$, $T = 7/51$, $D_1 = 5/17$, $H = 6/51$, $B^* = 5/51$, $M B^{7/8} = 1/3$, $\text{Weil}_{\text{kernel}} = 13/34 = 39/102$, $\text{Weil}_{\text{std}} = 1/2$, $\text{Target}_{\text{std}} = 46/102 = 23/51$ (required saving $5/102$ in $\log_X$).
  - **Ridge**: $(a,b,c,m) = (2/15, 2/15, 2/15, 1/5)$, $K = 1/15$, $T = 1/5$, $D_1 = 1/3$, $M B^{7/8} = 19/60$.

---

## Executive Summary of Active Fronts (Post-Wave 54)

1. **Top Active Lead 1 — Primal $S_{\text{DR}}$ Exact CRT Separation & 1D $L^1$ Target $\Sigma$** (`PROVED` identity / `PROVED` small-$|u|$ closure / `OPEN` top-$|u|$):
   - Exact separation identity (`PROVED` / `VERIFIED` 2,580/2,580 exact `Fraction` tuples, max float err `2.22e-16`):
     $$\Phi(a, b+c, n, b) = e_a(-n\overline{b(s-b)}_a)\,e_s(n\overline{b^2}_s) = e\!\left(-\frac{n(a+b+c)}{a(b+c)bc}\right) e_b\!\left(n\overline{ac}_b + n\overline{c^2}_b\right) e_c\!\left(n\overline{ab}_c + n\overline{b^2}_c\right).$$
   - Exact 3-factor CRT collapse (`PROVED` / `VERIFIED`):
     $$e_b(n\overline{ac}_b)\,e_c(n\overline{ab}_c) = e_a(-n\overline{bc}_a)\,e\!\left(\frac{n}{abc}\right),$$
     isolating the **irreducible symmetric bilinear core** $M'_{b,c} = e_b(n\overline{c^2}_b)\,e_c(n\overline{b^2}_c)$ (needs $B^{11/24}$ saving at HB, $B^{1/2}$ at $v_{78}$ without `CS(b|c)` first).
   - Summing $n \sim H$ first gives $\Sigma = \sum_{a,b,c} \min(H, \|(\overline{a}_{bc} + \overline{b+c}_{bc})/(bc)\|^{-1})$. Proving $\Sigma \ll_\varepsilon ABC \cdot X^\varepsilon$ clears **HB 7/20** (`64/160 < 69/160`, margin `+1/32`) and **$v_{78}$** (`42/102 < 46/102`, margin `+2/51`).
   - Exact factorization $(au - kb - 1)(b+c) = a - kb^2$ ($a - kb^2 \ne 0$) proves **$N(R) \ll_\varepsilon A^2 R \cdot X^\varepsilon$** (`PROVED`), beating Trivial `ABCH` at $v_{78}$ (`52/102` vs `54/102`) and unconditionally closing all $|u| \le X^{21/160}$ (HB) and $|u| \le X^{7/51}$ ($v_{78}$). On the remaining top dyadic range of $|u|$, saving `11/16` of $A$ (HB) / `3/5` of $A$ ($v_{78}$) from $v = (a-kb^2)/(b+c) \equiv -(kb+1) \pmod a$ clears `Target_std` (`OPEN`).
   - Exhaustive C numerics (`A ≤ 24`, 98,678 triples HB; `A ≤ 18`, 54,088 triples $v_{78}$) confirm zero heavy tail: $\Sigma_2/(NH)$ matches uniform $4 - 4/H$ within `1–2%` (`3.893` vs `3.833` HB; `3.886` vs `3.875` $v_{78}$) (`EMPIRICAL`).

2. **Top Active Lead 2 — $S_t(h)$ ($h \ne 0$, $t/\gcd(h,t) > H_0$) Empirical $\sqrt{K}$ Gap** (`PROVED` threshold / `EMPIRICAL` $\delta \approx 0.50$ / `OPEN` non-$\ell^2$ proof):
   - Exact universal threshold $\delta_{\text{req}} = T - (a+b+c)/3$: `1/60 + 0^+` (HB 7/20), `0^+` ($v_{78}$), `1/15 + 0^+` (Ridge — unconditionally impossible due to diagonal RMS floor $\delta_{\max} = K/2 = 1/30$ [`BARRIER`]).
   - Exact numerics (both fixed prime $a \le 41$ and $a$-averaged $a \in [A, 2A]$, $A \le 24$, with parity filter $d = t/\gcd(h,t) > H_0$) confirm clean $\sim A^{-0.51}$ decay (`R_rms √M_0 ∈ [1.013, 1.041]`, ~30× HB's `1/60` requirement), while catching an exact parity lock at $h = t/2$ (`TRAP`).
   - Direct 2D delta-method Kloosterman $k$-sum $K_{c,t}(m,h)$ also exhibits clean $\sqrt{K}$ Sato–Tate cancellation (`RMS/√K ∈ [0.92, 1.27]`, `EMPIRICAL`), though black-box $\ell^2$ DI/SLS fails due to $K/D_1^2 = X^{-1/2}$ sparsity (`NO-GO`).

---

## Wave-by-Wave Audited Summary (Waves 49–54)

### Wave 49 (7 Tracks)
- **Hyperbola $k$-Average `W_off(a)`** (`PROVED` / `BREAKTHROUGH-CANDIDATE`): Fixing $a$ and applying CS in $(t,h)$ vs $k$ removes all additive characters into $W_{\text{diag}}(a) + W_{\text{off}}(a)$ with $W_{\text{diag}}$ clearing HB (`24/60 < 28/60`) and $v_{78}$ (`19/51 < 24/51`); setting $d_1 - d_1' - a^2(k_2 - k_1) = \ell t$ gives $d_1' \mid R_{a,t,k_1,d_1}(\ell) = (a^2 k_1 + d_1 - (\ell+a)t + 1)^2 + at > 0$ with $d_1' \equiv d_1 - \ell t \pmod{a^2}$.
- **Exact Mellin Decoupling of $K_a, K_s$** (`PROVED` identities / `BARRIER` & `NO-GO`): Prime $a$ gives $\frac{1}{a-1}\sum_\psi \tau(\bar\psi)\psi(-1)\psi(n)\bar\psi^2(s) J_a(\psi,b^*)$; prime $s$ gives $\frac{1}{s-1}\sum_\chi \tau(\bar\chi)\tau(\bar\chi^2)\chi(n)\chi^2(b^*)\bar\chi^2(a)$ (with scaling $K_s(t^2 n, w) = K_s(n, tw)$). Burgess (`NO-GO`, needs $H > q^{11/8}$), two-sided Mellin + Multiplicative LS (`BARRIER`, $HB^* < AC$ at both HB & $v_{78}$), one-sided Mellin, and $\mathrm{GL}_3$ lifting all fail.
- **Other Closures**: $s \equiv s_0 \pmod a$ CS/Plancherel ($A^2 C$ barrier); $O_{\text{elem}}$ bare Large Sieve (loses factor $K$); Wave 48 near-diagonal bound on generic $D = B$ (`BARRIER`).

### Wave 50 (7 Tracks)
- **`W_off(a)` Reconciled & Hidden Divisibility $t \mid u$** (`PROVED` / `VERIFIED`): Reconciled Wave 49's entire `Fraction` ledger; dropping $\bmod t$ recovers `B2 = 2m+a-b` (`30/60` HB, exact tie `24/51` $v_{78}$). Proved $t \mid u$ ($u = wt$, $|w| \ll W = D_1/T$), giving symmetric bijection onto $d_1 \mid (w+\ell)^2 t^2 + at$, $d_1' \mid w^2 t^2 + at$ with $\gcd(d_1 d_1', a) = 1$. Single-variable attacks ($w$, $t$, $k_1$, divisor switch $d_1' \leftrightarrow d_2'$) all fail at HB `7/20` (`BARRIER / NO-GO`). Composite-$a$ local factor $f_{\text{loc}}(a,t) = \gcd(a,t)/\varphi(\gcd(a,t))$ patched (`TRAP`).
- **Deferred Wave 49 Numerics** (`VERIFIED` `< 1.5e-14` / `TRAP` / `EMPIRICAL`): Verified $K_a, K_s$ Mellin, scaling, and $s_0$-decoupling; caught $K_s$ Mellin failure at $b^* \equiv 0 \pmod s$ (`TRAP`); disjoint-box $S_{\text{DR}}$ maintains 4D cancellation and $M_2/(A^2 C)$ decays `0.092 → 0.024`.
- **Closures**: Hyperbola split $t = \nu + m d_1$ collapses to $m = 0$ with $\Delta_0 \asymp D_1$ and $\Delta\Phi \le 0$ even at $\theta = 1/2$ (`NO-GO / BARRIER`); pre-squaring coupled Poisson on $I_{\text{off}}$ lifts modulus to $A^2 C$ (`BARRIER`); tiny-$g$ divisor switching & $g = g_1 g_2$ fail at $g = 1$ (`NO-GO / BARRIER`); single-$a$ Bykovskii/DFI/Blomer, single-modulus FKM/KMS/Blomer–Pascadi 2026, and composite-ring Rudnev incidence all closed (`BARRIER / NO-GO`).

### Wave 51 (7 Tracks)
- **Scale Clarification** (`VERIFIED`): HB `147/160 = 0.91875` is scale-21 ($\log_T$), equal to `7/160 = 0.04375` in $\log_X$.
- **Sparse-Square DI/ABL Penalty** (`FATAL-TRAP / NO-GO`): Applying DI/ABL to sparse squares $q = a^2$ (density $1/A$) costs $+a$ ($3\times$ the `1/30` `B2` deficit), plus $t$-phase conductor collapses to $a$ (`PROVED`).
- **Numerics Resolved Two Mysteries** (`VERIFIED / EMPIRICAL / TRAP`): C-accelerated $M_{a,s} = K_a K_s/\sqrt{as}$ up to `(56, 419)` has **zero rank-1 bilinear phase spike** ($\sigma_1/\mathbb{E}[\sigma_1(\varepsilon\odot M)] \in [0.962, 1.121]$, apparent MP excess was row heteroscedasticity [`TRAP`]); Wave 50's `1.3–3.9×` `sk_lnz` enrichment is fully explained by same-$N$ divisor-pair second moment $R_2 \in [1.29, 2.24]$.
- **Six Closures** (`BARRIER / NO-GO / FATAL-TRAP`): Direct $\Delta_k$-uniqueness counting; decoupled Double-Mellin LS/operator-norm/Burgess on $S_{\text{DR}}$; 2-equation Minkowski lattice on $O_{\text{elem}}$ & pointwise tiny-$g$ Coppersmith/LLL ($\#\{(d_1',d_2')\} \gg A^2 B$); Patterson/Dunn–Radziwiłł $C^{5/6}$ cubic Gauss sums; multi-equation Salberger (2023) determinant method; Harman's sieve $d = uv$ ($\theta = 2/3$ identically at HB & $v_{78}$).

### Wave 52 (7 Tracks)
- **Dense-Modulus $C = d \sim D_1$ Closed** (`BARRIER / NO-GO / FATAL-TRAP`): Restoring $d \equiv (w+a)t - 1 \pmod{a^2}$ and $t \mid y$ inflates level to $\Gamma_0(a^4)$ ($a^4 > D_1$), $q = a^2 t > D_1$ (empty sum), optimistic $D_1/2 - a <$ target, and Kim–Sarnak $q^{2\theta} = 7/160$ eats the entire HB budget.
- **$S_{\text{DR}}$ Trace-Moment Barrier** (`PROVED / NO-GO / FATAL-TRAP`): $\|M\|_2 \ll C^{1/2}$ saves $A^{1/2}$ (`8/160 > 7/160` HB, `5/102 == 5/102` $v_{78}$) and numerics up to `(32, 181)` show $|O_4|/D_4 = 0.68\%\text{–}1.67\%$, **but** nonnegative diagonal $\operatorname{Tr}((MM^*)^k) \ge A C^k$ caps saving at $A^{1/2 - 1/(2k)}$ (requires $k \ge 9$ at HB, $k = \infty$ at $v_{78}$), and $C < A^2$ breaks Poisson mod $a_1\cdots a_k$. FKM shifted $\mathcal{K}l_3 \otimes \mathcal{K}l_3$ on $b^* < s$ also falls short (`BARRIER`).
- **$S_t(h)$ Threshold, Parity Lock & Numerics**: $\delta_{\text{req}} = T - (a+b+c)/3$; Ridge impossible (`BARRIER`); 40 exact runs show $\delta \approx 0.45\text{–}0.54$; parity lock at $h = t/2$ (`TRAP`).

### Wave 53 (7 Tracks)
- **Exact $S_{\text{DR}}$ Reciprocity & $a/s$ Separation mod $bc$** (`PROVED / VERIFIED`): Established the CRT-separated primal $S_{\text{DR}}$, corrected the Poisson+Weil baseline ($\text{Weil}_{\text{std}} = H A^{3/2}C^{3/2}$), and introduced the 1D $L^1$ target $\Sigma$.
- **Cramer $O_{\text{elem}}$ Cross-Energy Bridge Closed as Normalization Mirage** (`PROVED / FATAL-TRAP / NO-GO`): Because $G_0 > B$, divisor bound on $g_0 \mid \Delta$ gives $S_2^{\text{off}}/B = (AM)^2/B > A^2 M$ everywhere.
- **$S_t(h)$ Closures**: Weyl differencing in $k$, Heath-Brown square sieve ($D_1^{4/3} \gg K$), and 3D DFI/HB delta-method ($D_1/2 > K$) all closed (`BARRIER / NO-GO / FATAL-TRAP`); $a$-averaged filtered $S_t(h)$ numerics confirm `~A^{-0.51}` decay (`EMPIRICAL`).

### Wave 54 (7 Tracks)
- **Unconditional Small-$|u|$ Closure on $\Sigma$** (`PROVED`): $N(R) \ll_\varepsilon A^2 R \cdot X^\varepsilon$ via $(au-kb-1)(b+c) = a-kb^2$; closes $|u| \le X^{21/160}$ (HB) & $|u| \le X^{7/51}$ ($v_{78}$); exhaustive C numerics confirm clean $O(H)$ second moment $\Sigma_2$.
- **3-Factor CRT Collapse & Exhaustive 14-Split CS Audit of Primal $S_{\text{DR}}$**: Isolated $M'_{b,c} = e_b(n\overline{c^2}_b)e_c(n\overline{b^2}_c)$; `0/14` CS splits clear `Target_std` unconditionally (`BARRIER / NO-GO`).
- **2D Delta-Method + DI Closed** (`PROVED / FATAL-TRAP / NO-GO`): True sum is on $\Gamma_0(t)$; $K/D_1^2 = X^{-1/2}$ sparsity gives $D_1 K^{1/2} \gg K$ even at $q=1, M=1, \theta=0$.
- **Original $O_{\text{elem}}$**: $m_1 = m_2$ slice strictly EMPTY at all 3 vertices (`PROVED`); Ridge heuristic $A^2 M^2/BC = 2/5 > 19/60$ (`BARRIER`).

---

## Wave 55 Priorities
1. Attack the irreducible symmetric bilinear core $M'_{b,c} = e_b(n\overline{c^2}_b) e_c(n\overline{b^2}_c)$ via variable-modulus bilinear methods (without `CS(b|c)` first) + finite SVD spectrum.
2. Attack Strategy `(b2)` on the narrowed top-$|u|$ range of $\Sigma$: $v = (a-kb^2)/(b+c) \equiv -(kb+1) \pmod a$.
3. Bypass $\ell^2$ DI/SLS on $K_{c,t}(m,h)$ via direct quadratic $k$-completion exploiting $R(a,t,k) = (a^2 k - at + 1)^2 + at$.
