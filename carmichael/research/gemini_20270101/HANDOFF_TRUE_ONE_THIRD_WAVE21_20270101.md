# Carmichael $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ — Wave 21 Handoff (`2027-01-01 19:14`)

## 1. Live Remote Repo Snapshot (`Run-Tao/Math-Run`, checked `2027-01-01 19:08`)
- **Global unconditional candidate**: unchanged at `178/525` (`C3-136`, `PROVED-CANDIDATE`); true $1/3$ remains `OPEN`.
- **`dot/c3-reviewed-20270101` live tip**: `768454516e` (`2027-01-01T11:08:05Z`, `"Index C3-382 and C3-383 and reviewed C3-378 repair"`), **15 new notes** past `C3-368` (`C3-369`–`C3-383`).
- **`main`**: unchanged at `7944c68f42`; **`codex/c3-cross-discriminants`**: `3f524b20f2`; **`antigravity/c3-round05-...`**: `646b7091a9`.

## 2. Wave 21 Track 1 — Architecture of `C3-369`–`C3-383` & Quantitative Jump
- **`C3-368` $\to$ `C3-377` $\to$ `C3-383` Smooth All-Gap Progression (`PROVED-CANDIDATE`)**:
  - `C3-368` (`9cf80b7771`): all-gap smooth $U \lesssim T^{5/2 - 2\delta}$; far-gap smooth $T^{8/3}$ at balance.
  - `C3-377` (`a75acac5cb`): global base/difference separation + refined derivative budget $D=\rho^{-1}$ gives $U \lesssim \min(T^{8/3 - 26\delta/9},\, T^{164/61 - 631\delta/183})$.
  - **`C3-383`** (`9fe529b656`): uniform shifted reciprocal 4-spacing $\#\{(u_1,\dots,u_4): |\sum \pm (u_i-\theta)^{-1}|\le \delta/A\} \ll_\varepsilon A^\varepsilon(A^2+\delta A^4)$ removes the real-modulation penalty and yields the **uniform all-gap smooth cutoff**:
    $$U = tBH \lesssim B K^{-1/3} \rho^{22/9} C_0^{2/3} = T^{8/3 - 26\delta/9}$$
    (gain `+1/6 - 8\delta/9` over `C3-368`, matching $T^{8/3}$ at balance across **all gaps**; only $T^{1/3}$ remains to $U \asymp B = T^3$, i.e. $T^{1/2}$ mixed-ratio saving).
- **Other Key Flagship Notes (`C3-378`–`C3-382`)**:
  - **`C3-378`** (`f64c242227` / repair `e086059455`, `PROVED-CANDIDATE` restricted / `BARRIER` off-balance original): actual-factor radial zero resonance $E'=0$ passes; §5 repair controls composite reduced denominator $v \lesssim \min(A/\mathcal{L}, \sqrt{GR/(AD_0 K\mathcal{L})})$, giving $v \lesssim T$ at balance and **$T^{1 - 3\delta/2}$** away from balance (revising our Wave 19 unweighted smooth $S(u/v)$ off-balance $T^{1+5\delta/3}$ scope).
  - **`C3-379`** (`a24645d095`, `PROVED-CANDIDATE`): deletes all modulus tuples with $\ge 2$ strong singleton shares at $Y \gtrsim K^4$.
  - **`C3-380`** (`64b847185c`, `PROVED-CANDIDATE`): growing-seminorm stationary transfer for smooth far-gap mixed root combs ($D_{\max} \approx A^{4/3}$, $S_* \approx \sqrt{A}$ at balance).
  - **`C3-381`** (`a89bf0b071`, `BARRIER`): relaxed row-adaptive congruence ($N \le c_0 H$) and $z$-smooth ($z = B^{1/2-\eta}$) $D$-coprime survivors force $\gg_d T^{5-o(1)}$ degree-$d$ sections (exceeding $T^{14/3}$); method obstruction on relaxed tests, not a counterexample to exact $hD=E$.
  - **`C3-382`** (`729cfa7349`, `PROVED-CANDIDATE`): finite signed period average controls all-weak tuples with two disjoint medium pair gcds $D^2 E \gtrsim T^2 K^4/Y$ and $Y \lesssim TK^2$ ($D=E \ge T^{2/3}$ at top balance).

## 3. Wave 21 Track 3 — Hostile Referee Audit (`C3-368`, `C3-378`, `C3-382`, `C3-383`)
- **`C3-368` (`9cf80b7771`) — `CONFIRMED`** (smooth common $t$ dyads; self-dual `BARRIER` at $U \asymp B$): All SymPy residuals `0`; 50-point action error $\le 2.13\times 10^{-11}$; all 9 `Fraction` exponent checks exact `0`; no $d=0$ leakage.
- **`C3-378` §5 repair (`e086059455`) — `CONFIRMED`** (for §5 sector `(12)` & §3 zero mode; `BARRIER` for original off-balance $T^{1+5\delta/3}$): All SymPy residuals `0`; `1,462/1,462` gcd cases zero mismatch; exact balance $T^1$ and off-balance $T^{1-3\delta/2}$.
- **`C3-382` (`729cfa7349`) — `CONFIRMED`**: Pair-mass identity residual `0`; coprimality-safe for composite moduli; `150/150` period-average cases `max(LHS/RHS) = 1.6153`; no hidden circularity.
- **`C3-383` (`9fe529b656`) — `CONFIRMED`** (single-shift ordinary reciprocals; self-dual `BARRIER` at $U \asymp B$): Stationary phase & `Fraction` exponents exact `0`; `100/100` shifted-reciprocal diagonal cases `max(count/(2A^2)) = 2.0401`.

## 4. Wave 21 Track 2 — Direct Bottleneck Attacks (`C3-378`, `C3-382`, `C3-383`)
1. **Attack 1 — Direct Mixed-Comb Pair Spacing (`BARRIER`)**: Replacing Hölder on $I_{\rm mix}$ with direct positive spacing of the B-process combs hits an irreducible expected off-diagonal mass $A^2 K^2 / y = T^7$ at $d \sim Q$ ($T^{1/2}$ *worse* than `C3-383`'s Hölder $T^{13/2}$). Breaking $U = T^{8/3}$ strictly requires signed cancellation in the phases of $c_\alpha$.
2. **Attack 2 — Exact CRT $m$-Sum Cancellation in `C3-382` (`PROVED-CANDIDATE` identity, `CONDITIONAL` extension, `OPEN` $h$-head count)**:
   - Exact Poisson identity in $u$ cancels $\{\overline{r_1}m/r_2\}$ identically (`err = 4.65e-14`), yielding $m$-sum bound $\ll \min(T/D,\, 1/\|k\overline{r_1}/r_2\|)$ with $k\overline{r_1}/r_2 \equiv dP/e + dqr_2 P/e + \alpha\overline{r_1}/r_2 \pmod 1$ (small-box averages `1.84–7.19` vs `M = 40–160`).
   - Conditionally on the $e \ge H$ head-distribution bound $|h| \le H_0$ (`OPEN`), this sharpens `C3-382` from $D^2E \gtrsim T^2K^4/Y$ to **$DE \gtrsim TK^4/Y$** ($D=E$ drops from $T^{2/3}$ to **$T^{1/2}$** at balance, and from $T^{5/9}$ to **$T^{1/3}$** at max $Y=TK^2$); at $D=E=1$, a $T^1$ deficit still remains.
3. **Attack 3 — `C3-378` §5 Generic $v \sim A$ (`BARRIER`)**: Even expected positive mass gives ratio $T^1 = K$ above target (divisor bound loses a further $T^3 = A$ to $T^4$).

## 5. Exact Remaining Open Frontier at `dot/c3-reviewed-20270101 @ 768454516e`
1. **Smooth-$t$ top gap (`OPEN`)**: $T^{8/3 - 26\delta/9} \ll U \lesssim B$ ($T^{1/3}$ gap at balance; requires $T^{1/2}$ signed saving in mixed comb phases $c_\alpha$).
2. **Short-product fourth moment (`OPEN`)**: Pairwise-coprime / prime-moduli all-weak tuples ($D=E=1$) and generic one-strong tuples outside `C3-382` ($D^2E \gtrsim T^2K^4/Y$) & `C3-379`.
3. **Sharp-$t$ & generic rational reversal (`OPEN`)**: Sharp-$t$ cutoff $T^{2/3+\delta/9}C_0^{2/3}$, generic $v \sim G \sim A$ in `C3-378`, and `C3-380` large-numerator/denominator complement.
