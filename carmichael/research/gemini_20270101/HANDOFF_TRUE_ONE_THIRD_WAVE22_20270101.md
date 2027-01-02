# Carmichael $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ — Wave 22 Handoff (`2027-01-01 19:22`)

## 1. Live Remote Repo Snapshot (`Run-Tao/Math-Run`, checked `2027-01-01 19:17`)
- **Global unconditional candidate**: unchanged at `178/525` (`C3-136`, `PROVED-CANDIDATE`); true $1/3$ remains `OPEN`.
- **`C3-383` all-gap smooth cutoff**: unchanged at $U \lesssim T^{8/3 - 26\delta/9}$.
- **`dot/c3-reviewed-20270101` live tip**: `1604bed7e0` (`2027-01-01T11:16:48Z`, **`C3-388`**), advancing 2 commits past `C3-386`: `C3-387` (`f22d31e10c`, near-quotient reciprocal shift rotation) and `C3-388` (`1604bed7e0`, symmetric downward-jet rectangle cover obstruction).

## 2. Wave 22 Track 1 — Hostile Referee Audit (`C3-382` §5, `C3-384` §6, `C3-385`, `C3-386`)
- **`C3-382` §5 (`298ef28e16`) — `CONFIRMED`**: Reciprocal denominator mean $\sum K^{-2}/e \ll_\varepsilon X^\varepsilon$ cleanly removes upper scale condition $Y \lesssim TK^2$, leaving $D^2E \gtrsim T^2 K^4/Y$ (`581/581` gcd tests zero failures).
- **`C3-384` §6 (`7d80bd28f0`) — `CONFIRMED`**: Exact $q$-Poisson + quadraticization + 3rd-derivative vdC on $\Phi(U,V)$ saves $T^{-1/3}$ at balance, improving raw broad-cone area ratio from $T^{-3/2}$ to $T^{-11/6 - \delta/18}$ (all SymPy & non-degeneracy checks pass; still $\sim T^{19/6}$ deficit at balance).
- **`C3-385` (`e900a8a6b2`) — `CONFIRMED`**: Removes $\gcd(d,q)=1$ via exact $g\cdot(1/g)$ cancellation (`200/200` composite tuples zero mathematical failures; preserves $T^{-11/6-\delta/18}$ across all gcd classes).
- **`C3-386` (`ff85abc09c`) — `CONFIRMED`**: Mixed ordinary-product two-pair signed period + Parseval derivative-mass (`150/150` numerical trials zero failures) gives forward ratio $W^2 T^2 K^2/(Y D^2 E) + W/D$ and reversed $W T^2 K^2/(Y D^2 E) + 1/D$, reaching $D=E \gtrsim T^{4/9}$ at balance.

## 3. Wave 22 Track 2 — Unconditional Attack on `C3-382`/`C3-386` CRT $m$-Sum
- **Exact hits ($k = L_0 P/e$) — `PROVED-CANDIDATE`**: Always admissible ($O_\varepsilon(X^\varepsilon/D)$) via `C3-382` §5's $\sum K^{-2}/e \ll_\varepsilon X^\varepsilon$.
- **Direct Farey (A1) & Divisor Count (A2) — `BARRIER`**: Neither beats `C3-382` at top balance dyad $T \approx K^3, Y \approx K^4$.
- **Non-negative Fejér majorant + $r_2$-sum before CS (B2b) — `PROVED-CANDIDATE` (main & $e$-terms) / `BARRIER` ($R_0^2$ term)**:
  $$\sum_{r_2 \asymp R_0} \mathcal{N}(H_1, r_2, P/e) \ll_\varepsilon X^\varepsilon \left[\frac{D R_0 H_1}{H} + \frac{e}{H} + R_0^2\right].$$
  - Main term $D R_0 H_1 W_1 \implies$ exact ideal full-$M$ ratio $T K^4 / (Y D E)$ (`PROVED-CANDIDATE`).
  - $e$-term $e W_1 \implies$ strictly beats `C3-382` (`PROVED-CANDIDATE`).
  - **Single remaining blocker (`BARRIER` / `OPEN`)**: the $R_0^2$ term (arising because $\beta = P/e$ is fixed before bounding $\sum_{u} \min(D, 1/\|uP/e\|)$); closing it requires outer $\beta = P/e$ large-sieve / bilinear averaging. Small-box numerics (`248` coprime pairs) confirm `12.11x` average $m$-sum saving (`1.73` vs trivial `21.00`).

## 4. Wave 22 Track 3 — Signed-Phase Attacks on `C3-383` & `C3-384/385`
- **New Unconditional Improvement on `C3-384/385` (`PROVED-CANDIDATE`, pending explicit BV write-up for saddle-cut)**:
  - Replacing 3rd-derivative vdC (`AB`) with **4th-derivative vdC (`A^2B = (1/14, 11/14)`)** on $\Phi(U,V)$ ($\Phi''''(U) = \frac{15}{8}\sqrt{DD'}V^4 / (d(UV+pd\nu)^{7/2}) \asymp K\rho/(p^3B^2)$) uniformly improves `C3-384/385`'s raw broad-cone area ratio across all $0\le\delta\le 1/10$, $1\lesssim C_0\lesssim\rho^{-1/3}$ and all $\gcd(d,q)$ from $T^{-11/6-\delta/18}$ to:
    $$\frac{C_0^{9/7} K^{-10/7} \rho^{-10/7}}{B^{1/7}} \le T^{-13/7 - \delta/21}$$
    (all secondary terms $\le T^{-1/28}$; Bourgain `(13/84, 55/84)` with saddle-cut reaches $T^{-23/12}$ at balance).
- **Exact $U$-Poisson Legendre Transform on `C3-384/385` (`OPEN`, high-upside target)**:
  - $\Phi(U_*,V) - rU_* = -\frac{DrV}{D'-dr} - \frac{(D'-dr)p\nu}{V}$ (exact rational verification). At $\nu=0$ the $V$-phase is **exactly linear**, reducing the $(U,V)$-sum to $|q(D'-dr)-DD'/d| \le H/p$ ($s \equiv D' \pmod d$); congruence equidistribution heuristically saves **$T^{13/6}$** over `C3-384` §6 ($T^{17/3} \to T^{7/2}$ at balance).
- **`C3-383` Residual $T^{1/3}$ Window (`PROVED-CANDIDATE` near-diag $M\le T^2$ / `BARRIER` for $M>T^2$ & all 1D exponent pairs)**:
  - Signed $\tau$-stationary phase closes off-diagonal $M \le T^2$ at $y=T$; $M > T^2$ hits 1D $\gamma$-circularity; all known exponent pairs (including Bourgain `(13/84, 55/84)`) fail $6k+8\ell < 9/2$ (only EPH $(0,1/2)$ hits diagonal $T^8$).
