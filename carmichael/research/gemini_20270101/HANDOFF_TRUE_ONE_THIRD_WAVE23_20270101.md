# Carmichael $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ — Wave 23 Handoff (`2027-01-01 19:41`)

## 1. Live Remote Repo Snapshot (`Run-Tao/Math-Run`, checked `2027-01-01 19:37`)
- **Global unconditional candidate**: unchanged at `178/525` (`C3-136`, `PROVED-CANDIDATE`); true $1/3$ remains `OPEN`.
- **`C3-383` all-gap smooth cutoff**: unchanged at $U \lesssim T^{8/3 - 26\delta/9}$.
- **`dot/c3-reviewed-20270101` live tip**: `5bec40f2b7` (`2027-01-01T11:36:38Z`, `C3-389` §5 mixed parameter time-frequency correlation), 1 commit past index `419e0a5593` (`C3-387`–`C3-399`, 13 notes).

## 2. Wave 23 Track 1 — Frontier `C3-387`–`C3-399` & Hostile Audit (`C3-395`, `C3-399`)
- **`C3-394` (`78fbb94cae`, `PROVED-CANDIDATE` + `BARRIER`) & `C3-395` (`1515a7200e`, `CONFIRMED`)**:
  - Push top-scale small/medium gap sector up to $G \lesssim K^2$ at balance (`C3-394`: $G \lesssim T^{2-17\delta/3}$ uniformly on $0\le\delta\le 0.1$; `C3-395`: SymPy all zero residuals, exact `Fraction` crossover $\delta = 6/67$).
  - `C3-394` §6 proves a scale-natural positive self-pair density lower bound $\gg N^2 L/R$, blocking any positive self-pair spacing bound past $G \asymp K^2$ at balance.
- **Cross-$q$ Broad-Arc Progression (`C3-396`–`C3-399`)**:
  - `C3-396`–`C3-398`: Extend canonical §7 2D-difference bound **$T^{-41/20 - \delta/12}$** ($-2.05$) to all $1 \le d \lesssim A$, all separated signs, and shrinking conormal angle $\theta \ge T^{-1/2}$.
  - **`C3-399`** (`eb2e8c07dc`, **`CONFIRMED`**, top-$d$ separated positive only): Single Dirichlet rational approximant $b/r$ ($1\le r\le L$) per $d\sim A$ achieves raw broad-cone ratio **$B^{-1/4} K^{-3/2} \rho^{-1} C_0^{3/2} \le T^{-9/4 - \delta/2}$** ($-2.25$), strictly beating `C3-384/385` ($T^{-11/6-\delta/18}$) by $T^{-5/12-4\delta/9}$, Wave 22's 4th-deriv upgrade ($T^{-13/7-\delta/21}$) by $T^{-11/28-19\delta/42}$, and `C3-396`–`C3-398` by $T^{-1/5-5\delta/12}$.

## 3. Wave 23 Track 2 — `U`-Poisson Linear `V` Congruence & $\nu \ne 0$ Analysis (`C3-384/385/399`)
- **Exact Symmetric Hyperbolic Congruence at $\nu = 0$ (`PROVED-CANDIDATE`)**:
  - With $Q = D - dq \equiv D \pmod d$, $s = D' - dr \equiv D' \pmod d$, $e = qs + Dr$:
    $$Q s - D D' = -d e, \qquad |e| \le H/p.$$
  - Small-box verification (`150` random positive-branch cases): `1,924` non-trivial solutions vs `1,358.05` equidistribution heuristic (`ratio = 1.4167`, `0.0410` of naive `46,896`).
- **Poisson–Legendre Involution Barrier (`BARRIER`)**:
  - At fixed $(a,d,k,k',p)$, applying B-process to $S_h = \sum_{r\sim H} e(hDr/(D'-dr))$ returns *identically* to the original 2D `(U,V)`-sum $\Phi_0(U,V)$ under $(h,m)=(V,U)$. Thus 1D absolute-value Fourier bounds on $S_h$ cannot beat 1D exponent pairs (Bourgain `(13/84,55/84)` gives `(U,V) = T^{67/12}` / ratio `-23/12`, weaker than `C3-399`'s `-9/4`).
- **Exact $\nu \ne 0$ $V$-Stationary Phase (`PROVED-CANDIDATE`)**:
  - Exact stationary value $\Psi_q(V_*) = 2\mathrm{sgn}(e)\sqrt{-ep\nu}$ (independent of $s$), curvature $| \Psi_q''(V) | (pB)^2 \asymp H|\nu| \ge T^1 \gg 1$ for all $j\ne 0$.
  - Generic $\nu \sim p$ bound (zero `(q,r)` cancellation): `T^{11/2}` (ratio `-2`, beating `C3-384` §6 by `T^{1/6}`); small-$\nu$ regime with `1/r_0` weight: `T^4` (ratio `-7/2`).
- **`OPEN`**: Unconditional equidistribution of $Q \mid (DD'+de)$ in $Q \equiv D \pmod d$ averaged over $(a,d,k,k')$ (to bridge the `T^{7/4}` gap from `C3-399`'s `-9/4` to the `-4` target).

## 4. Wave 23 Track 3 — `C3-382` B2b $R_0^2$ Blocker & Positive Pair-Density Floor
- **Zero branch ($e \mid u$) — `PROVED-CANDIDATE`**: Eliminated unconditionally via `C3-382` §5 (ratio `-1` at balance $D=E=T^{1/2}$).
- **Outer-$\beta$ Rational Large Sieve (A1) — `PROVED-CANDIDATE` (vs $R_0^2$) / `BARRIER` (vs main term)**: Strictly beats fixed-$\beta$ $R_0^2$ by $T^{1/2}$–$T^{17/12}$ at balance, but `A1-t2` $= T^{+1}$ for all $D=E$ at balance; fixed-$e$ $P$-Poisson (B1) is strictly worse.
- **Scale-Natural Positive Pair-Density Floor (B2) — `BARRIER`**: Paralleling `C3-394` §6, any nonnegative Fejér majorant $\frac{1}{J_0}\sum_{u<U}\min(D, 1/\|u\beta\|)$ has an irreducible floor $(Q^2/E) R_0 \log D$, exceeding the B2b main term by $H/D = Y/K^2 = T^{2/3}$ at balance. Beating `C3-382`'s $D^2E \gtrsim T^2 K^4/Y$ strictly requires signed cancellation using the multiplicative structure of $\beta = b_3/q_3 \pm b_4/q_4$.
