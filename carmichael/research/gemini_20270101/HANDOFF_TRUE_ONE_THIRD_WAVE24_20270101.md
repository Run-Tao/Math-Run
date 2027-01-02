# Carmichael $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ — Wave 24 Handoff (`2027-01-01 19:52`)

## 1. Live Remote Repo Snapshot (`Run-Tao/Math-Run`, checked `2027-01-01 19:48`)
- **Global unconditional candidate**: unchanged at `178/525` (`C3-136`, `PROVED-CANDIDATE`); true $1/3$ remains `OPEN`.
- **`C3-383` all-gap smooth cutoff**: unchanged at $U \lesssim T^{8/3 - 26\delta/9}$.
- **`dot/c3-reviewed-20270101` live tip**: `022cefdb10` (`2027-01-01T11:38:47Z`, **`C3-400`** — nonsingular swapped normal chart & broad $d=0$ endpoint).

## 2. Wave 24 Track 1 — Hostile Referee Audits (`C3-400` & `C3-389` §5)
- **`C3-400` (`022cefdb10`) — `CONFIRMED`** (with explicit scope caveat: redundantly masked broad conormal branch $v,w\sim B$, not global broad closure):
  - Swapped normal chart nonsingular through $g=0$ (`120/120` exact checks; real square compensation max rel err `9.734e-15`; finite-digit quotient max rel err `9.797e-11`).
  - Closes the **broad $d=0$ endpoint** at $AKH = T^{8-\delta/3}$ (ratio $T^{-5-5\delta/3}$ to raw broad scale; `120/120` congruence elimination checks pass, relying on inserted $a\sim A$ mask so $p g_0 a^2 \gg n$).
  - Lifts $d\ne 0$ all-angle aggregate to $B^{11/4} K^{5/2} \rho^3 C_{0,\max}^{3/2}$ (ratio **$T^{-9/4-\delta/2}$** to raw broad scale).
- **`C3-389` §5 (`5bec40f2b7`) — `CONFIRMED`** (complete local mod-$p$ mixed parameter/shift/modulation correlation):
  - SymPy confirms exact depressed quartic, $\operatorname{disc}((ka^2-ha+1)^2+ha) = h^2 k^3(12h^4-11h^2k+256k^2)$, and shift rigidity ($r=0$).
  - Exhaustive small-prime check ($p \in \{5,7,11,13,17,19\}$): **`876/876` pairs**, `24` singular fibers (all at $p=13$), **`0` mismatches** vs `gcd(Q,Q')`; `774` $F_p(a)$ checks (`max_err = 7.80e-15`); `49` correlation checks (`max_err = 1.05e-15`).

## 3. Wave 24 Track 2 — Independent Scope Extension of `C3-399` Across `C3-396/397/398`
- **Exact $\theta$-Cancellation & Optimal Block Length (`PROVED-CANDIDATE`)**:
  - SymPy Taylor expansion gives $\partial_x^2 Q_0 = O(\theta)$ ($O(\theta^2)$ for $k=k'$), canceling $\theta$ identically in `TV(R)`: $\mathrm{TV}(R) \le p\rho\zeta \le T^{-2\delta/3} \ll 1$ uniformly for all $1 \le D_d \le A\theta$, $T^{-1/2} \le \theta \le 1$.
  - Optimal block length $L^*(D_d, \theta) = \min(\rho A\zeta, D_d)$ keeps the curvature-loss ratio $\le T^{-1/8 - 7\delta/12}\theta^{1/4}\zeta^{1/8} \ll 1$ everywhere.
- **Extended Scope (`PROVED-CANDIDATE` / `BARRIER`)**:
  - Extends `C3-399`'s **$T^{-9/4-\delta/2}$** unconditionally to all large-$\zeta$ dyads ($\zeta \ge (L_0\theta)^{-1/2}$), all separated signs ($\varepsilon=\pm 1, s_d=\pm 1$), and all $T^{-1/2} \le \theta \le 1$, plus all small-$\zeta$ dyads via tightened raw-deletion cutoff $\zeta_{\rm del} = T^{-11/6+8\delta/9}/\theta$ (for $0\le\delta<3/32$).
  - **`BARRIER` in unswapped `C3-398` §4 chart**: the mid-$\zeta$ absolute $q$-window at $\theta=T^{-1/2}, \delta>0$ gives $T^{-9/4+91\delta/60}$ (missing $T^{-9/4-\delta/2}$ by $T^{+121\delta/60}$, though still beating `C3-396/397/398` for $0\le\delta\le 1/8$) — explaining structurally why `C3-400`'s swapped normal chart was needed.

## 4. Wave 24 Track 3 — `a`-Averaged Attack on `U`-Poisson Congruence `Q s - D D' = -d e`
- **All Degenerate Loci Closed (`PROVED-CANDIDATE`)**: Diagonal `(0,0)` ($T^3$), axes `q=0`/`r=0` ($0$ when $\min(D,D')>E$, $\le O(T^4)$ if $a=d$ allowed), and degenerate `L = k'q + kr = 0` ($O(g T^3) \le O(T^4)$) are all unconditionally $\le O(T^4)$ (matching/beating the heuristic target!).
- **Order-of-Summation Reversal Barriers (`BARRIER`)**:
  - Attack (A) (fix `(q,r)`, count `a ~ A`): Archimedean width is $\ll 1$ ($T^{-4}$ far from vertex, $T^{-1/2}$ near vertex), but integer-rounding `+1` gives $H^2 = T^8 > T^7$ (trivial).
  - Attack (B) (fix `(Q,s,e)` / `(Q,e)` / `(q,e)`): ambient counts give $T^{18} / T^{11} / T^8 > T^7$.
  - `150` small-box `(d,k,k')` tuples verified all algebraic identities (`0` mismatches).
- **`OPEN`**: Beating `C3-399`-equivalent $T^{23/4}$ requires genuine arithmetic cancellation in $\sum_{a\sim A}\sum_{|e|\le E}\#\{Q \mid D(a)D'(a)+de : Q \equiv D(a) \pmod d\}$ at $d = N^{3/14}$.
