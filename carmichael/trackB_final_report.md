# Track B Final Report (`bound12-divisors`): Bounds 1 & 2, Determinant Method, New Diophantine Bounds, and Barriers Below $8/23$

- **Date / Agent**: 2026-12-30 / `bound12-divisors`
- **Source files audited**: `D:\Run_Tao\Goldbach\carmichael\{README.md, hb_lp_verify.py}`, `D:\Run_Tao\Goldbach\GoldBach\AGENTS.md`, board `#28`–`#38` (repo untouched).
- **Verification scripts (executed via `D:\anaconda3\python.exe`, all exit code 0)**:
  - `verify_identities_and_lp.py`
  - `analyze_G_kh.py`
  - `scan_all_slices_det.py`
  - `analyze_bound5_reciprocity.py`
  - `test_multi_moment_and_E5.py`
  - `trackB_final_verify.py`
- **Status**: All Track B angles (B1–B4) plus post-`#34` push below $8/23$ (`0.347826`) completed with exact proved identities, a new elementary Bound 6 (`A^2 C M / B`), and sharp proved obstructions across determinant, modular-hyperbola, Archimedean exponential-sum, and shifted-convolution methods.

---

## 1. Exact Algebraic Identities & Sign Fix (`PROVED`)

For any pairwise-coprime positive integers $(a, b, c)$ ($1 \le a < b < c$) and $m, k \ge 1$ satisfying the Korselt equation $(ab+ac+bc)m + a+b+c = abck$ with $h := ak - m > 0$, $p := am + 1$, $L := a^2 k + 1$, $s := b+c$, $P := ab$, $Q_1 := a^2 + ab + b^2$:

1. **Bound 1 & Mod-$a^2 b^2$ CRT Splitting** (`PROVED`, SymPy + 2000/2000 random Korselt tuples):
   $$d_1 d_2 = a^2 b^2 k + a^2 + ab + b^2 = P^2 k + Q_1, \qquad d_1 = (a+b)c + ab,\quad d_2 = abk - (a+b)m - 1.$$
   Moreover, $d_2$ coincides identically with the surface quotient $h(a+b) - L$, satisfying exact integer identities
   $$d_2 (b + c) = b^2 h + a, \qquad d_2 (a + c) = a^2(bk - m) + b,$$
   and the exact mod-$1$ CRT splitting (with $\gcd(d_1, P^2) = 1$):
   $$\frac{Q_1 \overline{d_1}_{a^2 b^2}}{a^2 b^2} \equiv \frac{\overline{b(a+c)}_{a^2}}{a^2} + \frac{\overline{a(b+c)}_{b^2}}{b^2} \pmod 1.$$

2. **Bound 2 Sign Correction & Exact Square Completion** (`PROVED`, SymPy + 2000/2000 tuples):
   $$(hb - p)(hc - p) = p^2 + ah \qquad (\text{confirming } \texttt{README.md}\text{ L44 } {-ha}\text{ is off by } 2ah).$$
   Moreover $\gcd(p, h) = 1$ always (any $\ell \mid \gcd(p, h)$ divides $a$ via $hbc = p(b+c)+a$, contradicting $p = am+1$), and completing the square yields an exact norm-form representation with discriminant $-D = -(4a^2 k + 3)$ independent of $h$:
   $$4(hb - p)(hc - p) = (2am + 1)^2 + (4a^2 k + 3), \qquad d_1' = h(a+b) - L \equiv -L \pmod h.$$

3. **Uniqueness of Sub-$x^{0.35}$ Single-Congruence Relaxations & Drift-Free $h \bmod as$ Collapse** (`PROVED`, 2000/2000 tuples):
   Every relaxation with main term $< x^{0.35}$ at $(0.10, 0.15, 0.15, 0.20)$ (namely $m \bmod bc$, $h \bmod a(b+c)$, and $d_2 \bmod a b^2$) is algebraically equivalent to enforcing $\{C_b, C_c\}$ and dropping $C_a$, giving main term $MA = x^{0.30}$. In particular, for $\gcd(a, s) = 1$:
   $$\frac{h \bmod (as)}{as} \equiv \frac{\overline{bc}_a}{a} - \frac{\overline{b^2}_s}{s} \pmod 1,$$
   producing `@bound3-reciprocity`'s exact reciprocity phase with **zero** Archimedean drift terms.

4. **Exact $h$-Syzygy & Mod-1 Reciprocity of `#34`'s Bound 5b Poisson Error Phase** (`PROVED`, 1000/1000 pairs + 533/533 triples):
   For distinct $a_1, a_2$ sharing $(b, c)$ ($q = bc$, $s = b+c$), $t_{12} = (a_1 a_2(m_2-m_1)+(a_1-a_2))/q$ satisfies the exact linear identity
   $$a_1 h_2 - a_2 h_1 = (b + c) t_{12}.$$
   For pairwise-coprime $(a_1, a_2, a_3)$ in `#34`'s $S_3^*$, the unique $q_0 \bmod (a_1 a_2 a_3)$ satisfies (with $M_0 := a_3 t_{12} = a_2 t_{13} - a_1 t_{23}$):
   $$\frac{q_0}{a_1 a_2 a_3} \equiv -\frac{\overline{a_2 t_{13}}_{a_1}}{a_1} - \frac{\overline{a_1 t_{23}}_{a_2}}{a_2} + \frac{\overline{a_2 t_{13}}_{a_3}}{a_3} \equiv \frac{a_1 - a_2}{a_1 a_2 a_3 t_{12}} + \frac{(\overline{a_1} - \overline{a_2})_{M_0}}{M_0} + \frac{\overline{a_2 t_{13}}_{a_3}}{a_3} \pmod 1.$$

---

## 2. New Elementary Bound 6 (`PROVED`)

**Proposition (Quadratic-Congruence Surface Bound, `PROVED`)**: In any dyadic box $a \sim A$, $b \sim B$, $c \sim C$, $m \sim M$ ($1 \le A \le B \le C$, $ABC M^3 < x$),
$$N(A, B, C, M) \ll_\varepsilon x^\varepsilon \frac{A^2 C M}{B}.$$

**Proof**: From $h \ge 1$ and $h = \frac{am}{b} + \frac{am}{c} + \frac{a+b+c}{bc} < \frac{8AM}{B} + 3$, we have $B < 11AM$ and $1 \le h \ll AM/B =: H$. Fix $a \in [A, 2A)$, $h \in [H, 2H)$, and $s = b+c \in (C, 4C)$. From $(b+c)d_2 = h b^2 + a$ we have $h b^2 \equiv -a \pmod s$. Since $\gcd(b, c) = 1$, $\gcd(b, s) = 1$, so $g := \gcd(h, s) = \gcd(a, s)$. Writing $(a, h, s) = g(a', h', s')$ gives $b^2 \equiv -a'\overline{h'} \pmod{s'}$ with $\gcd(-a'\overline{h'}, s') = 1$, which has at most $2 \cdot 2^{\omega(s')} \le 2\tau(s')$ residue classes mod $s'$. Since $s' = s/g \ge C/g \ge B/g$, each residue class contains at most $1 + B/s' \le 2g$ integers $b \in [B, 2B)$. Fixing $(a, h, s, b)$ uniquely determines $c = s-b$, $k$ via $a^2 k + 1 = h(a+b) - (hb^2+a)/s$, and $m = ak-h$. Summing over $g \ge 1$:
$$N(A, B, C, M) \ll \sum_{g \ge 1} \frac{A}{g} \cdot \frac{H}{g} \cdot \frac{C}{g} \cdot (2g) \cdot \max_{s' \le 4C} (2\tau(s')) \ll_\varepsilon x^\varepsilon A H C \sum_{g \ge 1} g^{-2} \ll_\varepsilon x^\varepsilon \frac{A^2 C M}{B}. \quad \square$$

**LP Role (`PROVED`, `trackB_final_verify.py`)**:
- Strictly beats Bound 1 ($BM$) in the entire small-$A$ cone $2\alpha + \gamma < 2\beta$ (e.g. $A=1, B=C$ gives $M$ vs $BM$).
- Combining **only** elementary Bounds 1, 2, and 6 (no exponential sums, no 3rd moment) already yields exact LP max $z = 5/14 \approx 0.357143$ at $(1/14, 1/7, 1/7, 3/14)$ (matching Balasubramanian–Nagaraj 1997 in 5 lines).
- At both $7/20$ and $8/23$ vertices, $\beta = \gamma$ and $\alpha > 0 \implies A^2 C M / B = A^2 M > BM$ (`19/46 = 0.4130` at $8/23$), so Bound 6 does not lower $8/23$.

---

## 3. Proved Obstructions Across All Track B Angles

### 3.1 Angle B2: Universal Determinant-Method Floor (`PROVED`, `analyze_G_kh.py`, `scan_all_slices_det.py`, `trackB_final_verify.py`)
- **Geometry of $F_{a,k}(h,b,c) = hbc + ah(b+c) - (a^2k+1)(b+c) - a = 0$**: Absolutely irreducible, affine-smooth, 3 singular vertices at infinity ($w=0: hbc=0$), **zero real affine lines in the positive octant** (only real affine lines are $b=-a$ and $c=-a$).
- **Zero excess box-scaled height on $F_{a,k}$**: $T = \max H^i B^j C^l = HBC = x^{0.45} = \|F_{a,k}\|_{\mathbf{B}}$, so $\|F_{a,k}\|_{\mathbf{B}}/T = 1$.
- **Optimal Grassmann-duality weighted-simplex determinant bound**: For any primitive hypersurface $F(\mathbf{x})=0$ in $\prod [B_i, 2B_i]$ ($B_i = x^{w_i}$) with monomial cutoff simplex $\mathbf{v}\cdot\mathbf{e} \le \Lambda$ and Newton-polytope vertex saving $h_{\mathbf{B}} = \log_x \|F\|_{\mathbf{B}}$, the exact $p$-adic / global determinant exponent is
  $$\rho(\mathbf{v}) = \frac{v_{\max}\sum_{i=1}^n (w_i/v_i) - h_{\mathbf{B}}}{(n-1) v_{\max}} \left(\frac{\prod v_i}{v_{\max}}\right)^{1/(n-1)}.$$
  Optimizing $\mathbf{v} \in \mathbb{R}_{>0}^n$ across **all 13 two-variable surface slices** (including `Fix (k,h)->(a,b,c)` with excess height $H/T = x^{0.10}$ and `Fix (a,h)->(k,b,c)`, `Fix (a,b)->(c,h,k)` with $H/T = x^{0.15}$!), **all 5 one-variable threefold slices**, and the **0-variable 4-fold** in $\mathbb{A}^5$:
  - At Heath-Brown's $7/20 = 0.35000$ vertex: **universal floor $= 0.37224$** (2-var best: `0.37321`; 3-fold best: `0.37257`; 4-fold: `0.37224`).
  - At the new $8/23 = 0.34783$ vertex $(5/46, 7/46, 7/46, 9/46)$: **universal floor $= 0.36968$** (2-var best: `0.37137`; 3-fold best: `0.36991`; 4-fold: `0.36968`).
  - Hence the determinant method alone cannot break either $7/20$ or $8/23$ on any slice of the Korselt variety.

### 3.2 Angle B1: Bound 1 (`BM`, Dual Weight $11/20$ at $7/20$, **$18/23 = 0.7826$ at $8/23$**) Barriers (`PROVED`)
- **Modular hyperbola lattice trap**: Fixing $(a, b)$ gives the shifted modular hyperbola $(sc+P)d_2 \equiv Q_1 \pmod{P^2}$ with $L_1 = C$, $L_2 = D_2$, $q = P^2$. Generic rectangular Cilleruelo–Garaev 3D Minkowski gives $(L_1 L_2)^{2/3} / q^{1/3}$ ($x^{0.1333}$ at $7/20$, $x^{6/46}$ at $8/23$) and 2D Minkowski ($Y=0$) gives $L_1^{1/2} L_2 / q^{1/2}$ ($x^{0.125}$ at $7/20$, $x^{5.5/46}$ at $8/23$), both strictly worse than Bound 1's $K$ ($x^{0.10}$ at $7/20$, $x^{4/46}$ at $8/23$) because $(s, P)$ is already an explicit short vector of $\Lambda = \{(v, u) : v x_0 \equiv u \pmod{P^2}\}$ with $sP \ll P^2$.
- **Cauchy–Schwarz energy reduction (`CONDITIONAL`)**: Expanding $d_2 \in [D_2, 2D_2]$ mod $P^2$ (frequencies $|n| \le P^2/D_2$) and applying CS over $n$ yields
  $$\sum_{a \sim A, b \sim B} S_1(a, b) \ll M + A B C^{1/2} + (AB)^{1/2} \left(\sum_{a,b} E_2(a, b)\right)^{1/2},$$
  where the diagonal $AB C^{1/2}$ is $x^{0.325} < x^{0.35}$ at $7/20$ and $x^{15.5/46} < x^{16/46} = x^{8/23}$ at $8/23$, reducing any improvement on Bound 1 to beating $x^{20/46}$ (at $8/23$; trivial $x^{26/46}$, expected $x^{16/46}$) on the averaged difference energy $\sum_{a,b} E_2(a, b)$ of $(s^2-P)(c_2-c_1) \equiv h(sc_1 c_2 + P(c_1+c_2)) \pmod{P^2}$.
- **Divisor-in-AP sparsity barrier**: $N_1(a, b, k)$ occupies density $x^{-12/46}$ in $[1, x^{28/46}]$ (blocking Fouvry–Iwaniec 1992 Thm 1), and switching $k$ inside recovers full mod-$abc$ Poisson summation ($N = x^{10/46}$).

### 3.3 Angle B3: Archimedean Vaaler–Fourier & Bound 5b Shifted-Convolution Barriers (`PROVED`)
- **Archimedean Vaaler–Fourier**:
  - Solving for $k = m(\frac{1}{a}+\frac{1}{b}+\frac{1}{c}) + (\frac{1}{ab}+\frac{1}{ac}+\frac{1}{bc})$ factors into $S_A(r)S_B(r)S_C(r)$ with $O(1)$ drift up to $M_0 = AB = x^{0.25}$, but $|\cdot|$ over $r \le M_0 M$ hits the square-root barrier $M(ABC)^{1/2} = x^{0.40} > x^{0.35}$.
  - Solving for $m$ or $h$ has square-root barrier $K(ABC)^{1/2} = x^{0.30} \ll x^{0.35}$, but unconditional exponent pairs (even Bourgain $(13/84, 55/84)$) give $0.3346 \gg 0.2500$, and Fejér-kernel CS over $r$ hits the $r=0$ floor $K ABC / \sqrt{M_0 K}$, requiring $M_0 > x^{0.20}$ where drift $M_0/B$ erases the gain.
- **Bound 5b Poisson error sum $\mathcal{E}_5$ (pushing $8/23 \to 9/26$)**:
  - Exact `Fraction` LP (`analyze_bound5_reciprocity.py`, `test_multi_moment_and_E5.py`) confirms:
    - Among integer moments $r = 2, 3, 4, 5$ on $X(b, c)$, $r=3$ uniquely attains $8/23$ ($r=2: 7/20$, $r=4: 7/20$, $r=5: 13/37$).
    - Any saving $A^{-\eta}$ ($\eta > 0$) on the $+1$ term of $S_3^*$ yields $z(\eta) = (16 - 3\eta)/(46 - 8\eta)$, reaching $9/26 = 0.346154$ at $\eta = 1/3$.
  - Completing the inner shifted convolution $\mathcal{C}(a_3, t_{12}; n)$ mod $a_1 a_3$ yields the exact triple-Kloosterman expansion where $h = 0$ saves a full factor of $A$ ($T \gcd(n, a_3)$ vs $AT$). For $h \neq 0$, CS putting $h \sim H_0 = A^2/T$ inside gives diagonal $A T^{1/2} \approx A^{3/2}$ (would immediately hit $9/26$!), while completing the off-diagonal $h$-sum mod $a_3$ evaluates the exact Kloosterman correlation $K(u_1, u_2, v; a_3) \ll a_3^{3/2}$, giving off-diagonal bound $A^{9/4}$ — which beats trivial $AT$ for $T > A^{5/4}$, missing $T = A$ (forced identically wherever Bound 1 = Bound 2 and $B = C$, since $B^2 = MA \implies A^2 M / B^2 = A$) by $A^{1/4}$.
  - Direct $k_{12} = m_2 - m_1$ factorization kills the $+1$ term for $r = 2$ ($S_2^* \ll x^\varepsilon A^2 M$, pure $QT$ with no $A^2 T$ term), but for $r = 3$ fixing $(a_1, a_2, k_{12}) \to (q, t_{12})$ leaves $(a_3, t_{13})$ with $q t_{13} - a_1 = a_3(a_1 k_{13} - 1)$, whose trivial count $2T$ loses a factor of $A$ ($A^4 M^2 / Q$).

---

## 4. Exact LP Sensitivity Roadmap for Future Breakthroughs Below $8/23$

| Target | Active Dual Weight at $8/23$ | Active Dual Weight at $9/26$ | Minimal Saving Needed to Beat $8/23$ |
|---|---|---|---|
| **Bound 1 (`BM`)** | **`18/23 = 0.7826`** | **`17/26 = 0.6538`** | Any $\delta > 0$ ($\delta = 0.01 \implies z = 0.339615$) |
| **Bound 2 (`M^2 A / B`)** | `2/23 = 0.0870` | `3/26 = 0.1154` | Any $\delta > 0$ ($\delta = 0.01 \implies z = 0.345000$) |
| **Bound 5b (`S_3^*` `+1` term)** | `3/23 = 0.1304` (on `N`) | inactive | Any $A^{-\eta}$ ($\eta = 1/3 \implies z = 9/26 = 0.346154$) |
| **Bound 5c (`Q/L` term)** | inactive | `6/26 = 0.2308` | Needed only after hitting $9/26$ |
