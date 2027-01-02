# Carmichael $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ — Wave 20 Handoff (`2027-01-01 18:49`)

## 1. Live Remote Repo Snapshot (`Run-Tao/Math-Run`, checked `2027-01-01 18:45`)
- **Global unconditional candidate**: unchanged at `178/525` (`C3-136`, `PROVED-CANDIDATE`); true $1/3$ remains `OPEN`.
- **`dot/c3-reviewed-20270101` live tip**: `9cf80b7771` (`2027-01-01T10:44:43Z`, **`C3-368`**, landed 54s *after* index commit `eceffda327` so `C3-368` is not yet indexed in `RESEARCH_INDEX.md`).
- **30 new notes** on `dot/c3-reviewed-20270101` since `C3-338`: `C3-339` through `C3-368`.

## 2. Wave 20 Track 1 — Architecture of Dot's Newest Wave (`C3-363`–`C3-368`)
Shared adjacent-box scales: $A = T^{3-\delta}$, $B = T^3$, $K = T^{1+4\delta/3}$, $\rho = A/B$, $H = A^2K/B$, $1 \lesssim C_0 \lesssim \rho^{-1/3}$, $0 \le \delta \le 1/10$, Target $= AKH\rho^{-1/3} = T^8$, $U \asymp tBH$.

| Note (SHA) | Status | Core Mechanism & Verified Thresholds |
|---|---|---|
| `C3-363` (`8575c51de9`) | `PROVED-CANDIDATE` (restricted) | Small label-gap (`|d| \asymp D \ne 0`) sparse-$k$ resonances; signed bound $O_\varepsilon(X^\varepsilon (AH/C_0)(1+M)^2(1+DK/B)^2)$, endpoint-compatible for $(1+M)(1+DK/B) \lesssim (KC_0\rho^{-1/3})^{1/2}$. |
| `C3-364` (`f5f598143a`) | `PROVED-CANDIDATE` (restricted) | Unmasked intermediate determinant dyads ($c \le U \lesssim B$); §6 second Poisson in $m'$ removes positive $V/K$ near-pair density (valid for sharp $t$ endpoints). Cutoff: $U \lesssim T^{2/3 + \delta/9} C_0^{2/3}$ ($T^{2/3}$ at balance). |
| `C3-365` (`084f745c3e`) | `PROVED-CANDIDATE` (finite-field); `BARRIER`/`OPEN` (real transfer) | Prime $q \ge 7$: parabolic shear cubic leading form $P(X)-P(X-t) = 4tz(z^2+(t^2-1)/4)$ gives $|\mathrm{Corr}| \ll q$ ($t \notin \{0,\pm 1\}$), parabolic average $O(q\Delta^{1/2})$, generic graph line $O(q + \Delta q^{1/2})$ ($\le 2$ exceptions). **Real transfer barrier**: conormal parabola coeff involves $\sqrt{vwk'/k} \notin (1/q)\mathbb{Z}$. |
| `C3-366` (`b256c3b247`) | `PROVED-CANDIDATE` (restricted) | Uniform off-diagonal ($d \ne 0$) low determinant-frequency band $\mathfrak{m} = T_t BH$; joint $(h,h')$ Poisson + 1D signed $t$-stationary phase. Cutoff: $\mathfrak{m} \lesssim (B/K)^{1/3}\rho^{-5/9} C_0^{2/3} = T^{2/3+\delta/9} C_0^{2/3}$ ($B^{2/9}=T^{2/3}$ at balance, **exact match** with `C3-364 §6`). |
| `C3-367` (`649ba2f0db`) | `PROVED-CANDIDATE` (restricted); `BARRIER` (coverage) | Selected large-denominator dyads $q \asymp Q \ge H$, arc half-width $c\Theta/(BH^2)$, coverage fraction $f = \Theta Q^2/(BH^2)$. Ratio $= K^2\rho^{4/3}Uf^2/C_0$; natural arcs ($\Theta=1, Q\asymp BH/U$) work for $U \gtrsim B^{8/9}$ at balance. **Coverage barrier**: budget forces $f \lesssim T^{-1} U^{-1/2}$ ($T^{-1}$ at $U=1$, $T^{-5/2}$ at $U=B$). |
| **`C3-368`** (`9cf80b7771`, **new tip, unindexed**) | `PROVED-CANDIDATE` (smooth $t$ only); `BARRIER` (self-dual at $U\asymp B$) | **Unifies & supersedes** smooth-$t$ intermediate upper cutoff via 3 exact Poisson/stationary steps $\to$ exact affine radical $a$-gap action $((n'(1+la'^2))^{1/2} - (n(1+pa^2))^{1/2})^2 / d$ (including $d=0$). Transfers to `C3-339` (all gaps): **$U \lesssim B K^{-1/2}\rho^{4/3} = T^{5/2-2\delta}$** ($T^{5/2}$ at balance); transfers to `C3-343` (far gap $G \asymp A$): **$U \lesssim B K^{-1/3}\rho^{22/9} C_0^{-5/3}$** ($T^{8/3}$ at balance). Self-dual barrier at $U \asymp B$. |

## 3. Wave 20 Track 3 — Hostile Referee Audit (`C3-364`–`C3-367`)
- **`C3-364` (`f5f598143a`) — `CONFIRMED`**: All SymPy identities residual `0` ($\det H = a^4 a'^4 t^4$, $\phi_{\rm stat}$, $J/(mm') = \mathfrak{x}-\mathfrak{x}'$, §6 phase (8) & Jacobian $V dt/dy = t^2/L_m$); all `Fraction` exponents verified; no circularity or sharp-endpoint trap.
- **`C3-365` (`084f745c3e`) — `CONFIRMED`**: All SymPy identities residual `0`; **442 small-box numerical cases** across $q \in \{7,11,13,17,19\}$ (`210` shear correlations: `max |Corr|/q = 3.0812`, `max |Corr|/q^{3/2} = 1.1542`; `232` graph lines: `max exceptional offsets = 2`, `0` violations, `max |L(s)|/sqrt(q) = 2.4908`, `max |L(s)|/q = 0.5438`).
- **`C3-366` (`b256c3b247`) — `CONFIRMED`**: All SymPy identities & `Fraction` exponents verified; $d=0$ explicitly excluded.
- **`C3-367` (`649ba2f0db`) — `CONFIRMED / BARRIER`**: All `Fraction` exponents verified; no coprimality loss; hard proof-budget barrier $f \le T^{-1}$ at $U=1$ down to $T^{-5/2}$ at $U=B$.

## 4. Wave 20 Track 2 — Direct Attacks on `C3-364 §6` / `C3-366` Bottlenecks
1. **Exact Structural Equivalence (`PROVED-CANDIDATE`)**: Verified `U_366 == U_364_6 == T^{2/3 + δ/9} C_0^{2/3}` identically, plus gap-by-gap coverage of `C3-366` at balance ($|d| \le T^{11/3 - u}$ for $U=T^u$).
2. **Attack 1A — 1D Exponent Pairs on `C3-364 §6`'s $m$-sum (`BARRIER`)**: Every standard 1D exponent pair (vdC $r=3,4$, $BA(1/2,1/2)$, $AB(2/7,4/7)$, $BA(2/7,4/7)$, Bourgain $(13/84,55/84)$) gives $U_{\max} \le T^{41/62} < T^{2/3}$, strictly worse than vdC $(1/2,1/2)$.
3. **Attack 1B — Exact B-Process in $m$ (`PROVED-CANDIDATE` identity, `OPEN` bilinear bound)**: Exact separable dual phase $\Phi(r) = -r(na^2/d) + \frac{2aa'}{d}\sqrt{rjnn'}$ (separates $(a,a',r,n) \times (j,n')$); full 1D $\sqrt{V}$ cancellation in $m$ reaches $U=T^1$, 2D $\sqrt{UV}$ in $(n',m)$ reaches $U=T^{3/2}$.
4. **Attack 2 — Exact `C3-366` $t$-Stationary Perfect Square & $k$-CS (`PROVED-CANDIDATE` identity & diagonal, `BARRIER` for $u>1$)**:
   - Exact identity: $F(t_*) = (\sqrt{Dj}-\sqrt{\ell D'})^2/d$ (explaining structurally why `C3-368` recovers the exact affine radical $a$-gap action!).
   - 1D vdC/B-process in $k$ is a `BARRIER` ($\lambda_{2k} \ge T^2\mathfrak{m} \gg 1$, B-process merely dualizes back to `C3-364`'s $m$).
   - Cauchy–Schwarz in $k$ keeping $(k',j,\ell)$ inside: diagonal (`1==2`) fits Target for **all $u \le 3$** (exact equality at $U=B=T^3$!); for $j_1=j_2$, $|D'_1\ell_1 - D'_2\ell_2|\le T^3 \implies k'_1\ell_1 = k'_2\ell_2$ exact multiplicative collision. However, taking absolute values outside $\sum_{1,2} |\Sigma_k(1,2)|$ hits a hard `BARRIER` at $u = 5/6$ ($\sqrt{K}$ saving) and $u = 1$ (full $O(1)$ saving).

## 5. Exact Remaining Open Frontier at `dot/c3-reviewed-20270101 @ 9cf80b7771`
1. **Smooth-$t$ upper intermediate self-dual window (`OPEN` / `BARRIER` at $U \asymp B$)**: $T^{5/2-2\delta} \ll U \lesssim B$ (all gaps) and $BK^{-1/3}\rho^{22/9}C_0^{-5/3} \ll U \lesssim B$ (far gap $G \asymp A$; $T^{8/3} \ll U \lesssim T^3$ at balance) — maps back to the generic high-product signed radical covariance (`C3-339`/`C3-343`) at $U \asymp B$.
2. **Sharp-$t$ upper intermediate gap (`OPEN`)**: Sharp-$t$ cutoffs stop at $U \lesssim T^{2/3+\delta/9} C_0^{2/3}$ (`C3-364 §6` / `C3-366`), far below `C3-368`'s smooth-$t$ cutoffs ($T^{5/2}$ / $T^{8/3}$).
3. **Real conormal thick-parabola transfer (`OPEN`)**: Bridging `C3-365`'s exact modular parabola bounds to the real conormal strip of width $H/A$ with irrational coeff $\sqrt{vwk'/k}$.
4. **Cross-arc signed cancellation (`OPEN`)**: Beating `C3-367`'s absolute-per-arc coverage barrier $f \lesssim T^{-1} U^{-1/2}$.
