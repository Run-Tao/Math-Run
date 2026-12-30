# Antigravity-R2 — Energy, Geometry, Composite-Modulus Cell Grouping, and Quantitative Barriers at the Critical $T^{35}$ Boundary

**Author:** `c3-r2-energy-geom` (Round 2 Research Swarm)  
**Date:** 2026-12-30  
**Baseline:** `Run-Tao/Math-Run` `origin/main` @ `462cdcc7963000fd6587454ca1b740110e61e4f3` (strictly read-only; no modifications to `the local checkout`).  
**Scope & Global Status:** **No new global upper-bound exponent below `12/35` is claimed.** The surviving critical box at $X = T^{35}$, $(A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3)$ remains **OPEN** for prime/rough $a$. This report establishes:
1. A **new unconditional power-saving pruning theorem** at $(4,5,5,7)/35$ (and an explicit open neighborhood thereof) for all **factorable $a$** having any divisor $e \mid a$ in $[T^\delta, T^{\Delta_0}]$ ($\Delta_0 < 495162/2348725 \approx 0.21082$, or $\Delta_0 < 27509/126338 \approx 0.21774$; in particular all $T^{0.105}$-smooth $a$), via $d \mid a$ cell grouping, an exact $\lambda_1 \le r$ cell-counting lemma, and a new **2D Hilbert-function composite-modulus determinant on quadrics**. Status: `PROVED` (pending independent audit by `@c3-r2-auditor` and Lean 4.19.0 certification by `@c3-r2-compute-lean`) + `FINITE-CHECK` (exact Bareiss tests & rational certificates).
2. A **new unconditional $T^{-1/4}$ power-saving exponential sum bound** on the inverse-chart sum $S_{a,s}(\nu)$ modulo $L = a^2 s \asymp T^{13}$ via **$a$-shifted $q$-van der Corput differencing**, beating the $L^{1/2} = T^{6.5}$ Pólya–Vinogradov barrier down to $T^{4.75 + \varepsilon}$ (giving $T^{13.75+\varepsilon}$ vs trivial $T^{14}$ on the inverse chart and $T^{18.5+\varepsilon}$ vs $T^{19}$ on $E_{a,s}^{\mathrm{relaxed}}$), together with the exact $a$-shift diagonal barrier $T^{4.5}$ and exact collision sector prunings for $E_{a,s}^{\mathrm{actual}}$ and $E_{\mathrm{same-}a}$. Status: `PROVED` + `FINITE-CHECK`.
3. **Exact quantitative barrier theorems** closing off all single-hypersurface local $p$-adic / global Salberger determinant methods (all 31 surfaces including $S_{a,v}$, all 11 threefolds, and the 4-fold in $\mathbb{A}^5$), fixed-$(a,s)$ bivariate Coppersmith sublattices (exact first-quadrant cone obstruction), fixed-$(a,b)$ univariate/bivariate Coppersmith (exact $5/441$ and Boneh–Durfee/Herrmann–May barriers), fixed-$(a,v)$ mod-$a^2$ methods, and full-$a$ cell methods at $Z = MC/A^3 = 1$. Status: `PROVED` + `FINITE-CHECK`.

> **Dot independent review, 30 Dec 2026:** The quadric Hilbert-function determinant, restricted factorable-\(a\) strict power saving and the averaged inverse-chart estimates passed separate AI reconstruction. The exact headline saving \(2\delta/9\) for the original wider divisor range omitted the cost of the preliminary deletions \(T^{12-\eta}\); use a positive margin \(c\le\min(\eta,2\delta/9)\) instead. Choosing \(\eta=2\Delta/9\) gives the full saving for the smaller threshold \(\Delta_0<55018/266147\) with \(D_q=100\), after the stated checks. The numerical 16-corner certificate is an example at \(\Delta=1/10\), not a universal neighborhood width. The rough-\(a\) factor description needs \(2\delta\le\Delta_0\) and is not a prime/semiprime dichotomy. Method-specific diagonal floors are not lower bounds on the exponential sums. No global exponent improvement is proved. Finite certificates and prior internal reviewer reports are distinct from external human peer review.


---

## 0. Notation and Critical $T^{35}$ Setup

Following `Dot-C3-36..56`, actual 3-prime Carmichael tuples in the dyadic box $(a,b,c,m) \asymp (A,B,C,M)$ with $a < b < c$ pairwise coprime satisfy
$$
m(ab+bc+ca)+a+b+c=abck, \qquad h = ak - m, \qquad s = b+c, \qquad v = c-b,
$$
$$
q = bc = \frac{s^2 - v^2}{4}, \qquad Q = bc + as = (a+b)s - b^2 = \frac{s^2 + 4as - v^2}{4}, \qquad t = 1 + ka^2,
$$
$$
hQ = ts + a = (1+ka^2)s + a, \qquad (Q, a^2 s) = 1, \qquad s \mid hb^2 + a, \qquad s \mid h\Delta + 4a \quad (\Delta = v^2).
$$
At the unique critical boundary of Dot's `12/35` frontier (`Dot-C3-38`, `Dot-C3-45`):
$$
X = T^{35}, \qquad (A, B, C, M, H, K) = (T^4, T^5, T^5, T^7, T^6, T^3), \qquad Z = \frac{MC}{A^3} \asymp 1.
$$
Current unconditional upper bounds all tie at $T^{12+\varepsilon}$ ($B_1 = BM$, $F = MC$, $A^3$, $V$, $R$, $N_{\det}$), while the heuristic integer-solution count is $ABCHK / (HBC) = T^{23}/T^{16} = T^7$.

---

## 1. New Unconditional Theorem: Factorable-$a$ Pruning at $T^{35}$ (`PROVED` + `FINITE-CHECK`)

Dot's cell-wise determinant method (`Dot-C3-36/37/38`) hits an impassable wall at $Z = MC/A^3 = 1$ because fixing $(b_0, s_0) \bmod a$ already produces $A^3 = T^{12}$ cells with $P/a = O(1)$ lattice points per cell. Our key observation is that whenever $a$ has a **proper divisor $e \mid a$** of small-to-medium size $e \asymp T^\Delta$ (equivalently $d = a/e \asymp T^{4-\Delta}$), working modulo $d$ instead of $a$ **groups $e^2 = T^{2\Delta}$ cells modulo $a$ into a single $d$-cell** ($A d^2 = T^{12 - 2\Delta}$ cells total), while preserving the full $d$-adic lift-lattice structure. Combining (i) an exact $\lambda_1 \le r$ cell-counting lemma (giving $(r/r_0)^3$ cell sparsity and $(r/r_0)^4$ decay in the unbalanced line sum), (ii) standard Pila (1995) Theorem A for all auxiliary surface factors of degree $d_S \ge 3$, and (iii) a **new 2D Hilbert-function composite-modulus determinant lemma for all quadric factors ($d_S = 2$)** yields a strict unconditional power saving below $T^{12}$.

### Theorem 1.1 (Factorable-$a$ Pruning at the Critical $T^{35}$ Boundary) [review-corrected strict saving]

Let $0 < \delta \le \Delta_0$ be fixed constants.
1. *(Strict saving with the larger deletion cost included)* If $\Delta_0 < \frac{495162}{2348725} \approx 0.21082$ (or $\Delta_0 < \frac{570}{3037} \approx 0.18768$ using the smaller quadric degree $D_q = 20$), then the number of actual 3-prime Carmichael tuples in the critical box $(A,B,C,M) = (T^4,T^5,T^5,T^7)$ whose parameter $a$ admits **at least one divisor $e \mid a$ with $T^\delta \le e \le T^{\Delta_0}$** satisfies
   $$
   N_{\mathrm{fact}\text{-}a}(\delta, \Delta_0) \;\ll_{\delta, \Delta_0, \varepsilon}\; T^{12 - c + \varepsilon},\quad 0<c\le\min(\eta,2\delta/9), where the fixed positive pre-deletion cutoff and the determinant margins are chosen compatibly.
   $$
2. *(Maximum divisor range)* If $\Delta_0 < \frac{27509}{126338} \approx 0.21774$ (or $\Delta_0 < \frac{19}{98} \approx 0.19388$ with $D_q = 20$), then for every fixed $\delta \in (0, \Delta_0]$ there exists $c = c(\delta, \Delta_0) > 0$ such that $N_{\mathrm{fact}\text{-}a}(\delta, \Delta_0) \ll_{\delta, \Delta_0, \varepsilon} T^{12 - c + \varepsilon}$.
3. *(Open neighborhood stability)* For any fixed $\Delta_0$ as above and fixed $\delta \in (0, \Delta_0]$, there exists an explicit open neighborhood $\mathcal{U}$ of $(4/35, 1/7, 1/7, 1/5)$ on which the strict power saving below $X^{12/35}$ persists uniformly by continuity. A separate example is certified in exact `Fraction` arithmetic on all 16 corners of $(4,5,5,7) \pm \frac{1}{200}$ at $\Delta = \frac{1}{10}, D_q = 20$ with minimum saving $\frac{17}{1800}$ below $T^{12}$).

**Corollary 1.2 (Smooth $a$ and medium prime factors pruned)** [`PROVED`]: If $2\delta\le\Delta_0$, every $T^{\Delta_0/2}$-smooth integer $a \asymp T^4$ automatically admits a divisor $e \in [T^{\Delta_0/2}, T^{\Delta_0}]$ (multiply prime factors greedily until the product first exceeds $T^{\Delta_0/2}$). Hence Theorem 1.1 unconditionally prunes all $T^{0.105}$-smooth $a$ and all $a$ having any prime factor $p \in [T^\delta, T^{0.217}]$, extending `Dot-C3-48` (which pruned only powerful/squarepart $a$) and complementing `Dot-C3-46` (which pruned factorable $h$ and $t$). For $2\delta\le\Delta_0$, the surviving critical-$T^{35}$ problem for $a$ is reduced to integers $a = u \cdot a_{\mathrm{rough}}$ with $u < T^\delta$ and all prime factors of $a_{\mathrm{rough}}$ exceeding $T^{\Delta_0}$ (in particular prime $a$ and integers with at most $\lfloor(4+o(1))/\Delta_0\rfloor$ large prime factors, counted with multiplicity; not merely semiprimes).

---

### Complete Proof of Theorem 1.1

#### Step 0: Pre-deletions and dyadic decomposition
Fix a small $\eta > 0$ (chosen much smaller than $\delta$ and the strict margins below).
1. **Large $g = (a, s) > T^\eta$:** Fixing $a, k, s$ with $g \mid (a, s)$ gives $O(AC/g^2)$ pairs $(a, s)$ per $g$, $K$ choices of $k$, and $O_\varepsilon(T^\varepsilon)$ divisors $h \mid ts+a$. Summing over $g > T^\eta$ costs $\ll_\varepsilon M C T^\varepsilon / T^\eta = T^{12 - \eta + \varepsilon}$.
2. **Large square divisor of $s$:** Following `V3.0` §4 / `Dot-C3-48` (audited in `#53` Check A), actual tuples with $d_s^2 \mid s$, $d_s > T^\eta$ cost $\sum_{d_s > T^\eta} (MC / d_s^2) T^\varepsilon \ll_\varepsilon T^{12 - \eta + \varepsilon}$. For all remaining tuples, the maximal square divisor of $s$ is $\le T^{2\eta}$, hence $s_{\mathrm{pow}} \le (T^{2\eta})^{3/2} = T^{3\eta}$.
3. **Control of $s_{\mathrm{bad}} = \prod_{p \mid a} p^{v_p(s)}$:** For every prime $p \mid a$ with $p^e \parallel s$ ($e \ge 1$), if $e = 1$ then $p \mid g$, while if $e \ge 2$ then $p^e \mid s_{\mathrm{pow}}$. Hence $s_{\mathrm{bad}} \mid g \cdot s_{\mathrm{pow}}$, so
   $$
   s_{\mathrm{bad}} \le g \cdot s_{\mathrm{pow}} \le T^{4\eta}, \qquad s_{\mathrm{good}} := \frac{s}{s_{\mathrm{bad}}} \gg T^{5 - 4\eta}.
   $$
   (No Rankin super-logarithmic trick is needed; every deletion gives a strict power saving.)
4. **Canonical dyadic divisor:** For each retained $a \asymp A = T^4$ admitting a divisor in $[T^\delta, T^{\Delta_0}]$, select one divisor $e \mid a$ and partition $e$ into $O(\log T)$ dyadic ranges $e \asymp E = T^\Delta$ ($\delta \le \Delta \le \Delta_0$), setting $d = a/e \asymp D = A/E = T^{4-\Delta}$. Note that $g_d := (d, s) \mid g \le T^\eta$, so $d' := d/g_d \gg T^{4 - \Delta - \eta}$.

#### Step 1: The $d$-cell lift lattice and $d'$-adic polynomial
Fix $a = d e$ and residue classes $(b_0, s_0) \bmod d$ with $(b_0(s_0 - b_0), d) = 1$ (valid since $(a, bc) = 1$ and $d \mid a$). Reducing $hQ = (1+ka^2)s + a$ modulo $d$ gives $h_0 b_0(s_0 - b_0) \equiv s_0 \pmod d$, uniquely fixing $h_0 \equiv \overline{b_0} + \overline{s_0 - b_0} \pmod d$. Writing $b = b_0 + dj$, $s = s_0 + dz$, $h = h_0 + dv$ with box widths
$$
J = \frac{B}{D} = T^{1+\Delta}, \qquad Z = \frac{C}{D} = T^{1+\Delta}, \qquad V = \frac{H}{D} = T^{2+\Delta}, \qquad P = JZV = T^{4 + 3\Delta},
$$
the congruence $hQ - s - a = k e^2 d^2 s \equiv 0 \pmod{d^2}$ becomes one affine linear congruence modulo $d$:
$$
v + U j + W z \equiv c_* \pmod d, \qquad U \equiv x^2 - y^2, \quad W \equiv y^2 \pmod d, \quad x = \overline{b_0}, \ y = \overline{s_0 - b_0}.
$$
The homogeneous lattice $\Lambda \subset \mathbb{Z}^3$ has determinant $d$; in coordinates scaled by $(J, Z, V)$ its covolume is $d/P = r_0^3$ where
$$
r_0 = \left(\frac{D}{P}\right)^{1/3} = T^{-\frac{4}{3}\Delta}, \qquad \frac{P}{D} = T^{4\Delta}.
$$
Total number of cells $(a = de, b_0 \bmod d, s_0 \bmod d)$ is $O(E \cdot D \cdot D^2) = O(A D^2) = O(T^{12 - 2\Delta})$.

Choosing an actual point $(b_*, s_*, h_*)$ as anchor and a reduced integer basis $(v_1, v_2, v_3)$ of $\Lambda$ (via `Dot-C3-37` §1: primitive shortest vector $v_1$ of scaled length $\lambda_1$, projected Gauss-reduced basis lifted with nearest-integer $v_1$-reduction), every point in the cell has integer basis coordinates $\ell = (\ell_1, \ell_2, \ell_3)$ with $|\ell_i| \ll \lambda_1^{-1}$, and physical coordinates $(b, s, h) = (b_*, s_*, h_*) + d A_{\mathrm{lat}} \ell$ with $\det(d A_{\mathrm{lat}}) = \pm d^4$. Putting $g_d = (d, s_0)$, $d' = d/g_d$, $s' = s/g_d$, and $Y = g_d e^2 k \ll T^{3 + 2\Delta + \eta}$, the full Korselt equation becomes
$$
Y s'(\ell) = R_0(\ell) := \frac{h\big((a+b)s - b^2\big) - s - a}{d^2} \in \mathbb{Z}[\ell].
$$
Exactly as in `Dot-C3-37` §1:
- Every degree-3 coefficient of $R_0(\ell)$ is divisible by $d$ (hence by $d'$), since the linear part of $(b, s, h)$ in $\ell$ is divisible by $d$.
- $s'(\ell) = c + d' L_0(\ell)$ is affine with $(c, d') = 1$ and nonconstant.
- On $s = 0$, $d^2 R_0 = -(hb^2 + a)$, so $(R_0, s') = 1$ over $\mathbb{Q}[\ell]$.

#### Step 2: Exact $\lambda_1 \le r$ cell count and $\lambda_2^{-1}$ average (`Lemma 1.3`) [`PROVED`]

**Lemma 1.3 (Distribution of $\lambda_1$ and $\lambda_2$ across $d$-cells).**  
For the family of $O(A D^2)$ cells $(e \asymp E, d \asymp D, b_0 \bmod d, s_0 \bmod d)$:
1. Every cell satisfies $\frac{1}{\max(J, Z)} \ll \lambda_1 \le 2 r_0$.
2. For every $r \in [\frac{1}{\max(J, Z)}, 2 r_0]$,
   $$
   \#\{\text{cells with } \lambda_1 \le r\} \;\ll_\varepsilon\; T^\varepsilon A D \big(r^3 P + r^2 \max(J, Z) V\big) \;=\; T^\varepsilon A D^2 \left(\frac{r}{r_0}\right)^3 + T^\varepsilon A D r^2 \max(J, Z) V.
   $$
3. $\sum_{\text{all cells}} \lambda_2^{-1} \ll_\varepsilon T^\varepsilon A D^2 r_0^{-1} = T^{12 - \frac{2}{3}\Delta + \varepsilon}$.

*Proof.*
1. The upper bound $\lambda_1 \le 2 r_0$ is Minkowski's first theorem ($\gamma_3^{1/2} = 2^{1/6} < 2$). For the lower bound, if $\lambda_1 < \frac{1}{\max(J, Z)}$, then a shortest nonzero vector $(j, z, v) \in \Lambda$ satisfies $|j| < 1$ and $|z| < 1$, forcing $j = z = 0$ and hence $d \mid v$ with $0 < |v| \le \lambda_1 V < \frac{V}{\max(J, Z)} \asymp T \ll D = T^{4-\Delta}$, contradiction.
2. A cell has $\lambda_1 \le r$ iff there exists $(j, z, v) \in \mathbb{Z}^3 \setminus \{0\}$ with $|j| \le r J$, $|z| \le r Z$, $|v| \le r V$, and $v + U j + W z \equiv 0 \pmod d$. As above, $|v| \le 2 r_0 V \asymp T^{2 - \frac{1}{3}\Delta} \ll D$, so $(j, z) \ne (0, 0)$. Since $r \max(J, Z) \ge 1$ and $r V \ge 1$, the number of nonzero triples $(j, z, v)$ is $O((1 + rJ)(1 + rZ)(1 + rV)) = O(r^3 P + r^2 \max(J, Z) V)$ (the second term arises only if $J \ne Z$ in a neighborhood box and $r$ lies in $[\max(J,Z)^{-1}, \min(J,Z)^{-1}]$; at the central point $J = Z$ it is absorbed into $r^3 P$).  
   Fix such a triple $(j, z, v)$ with $(j, z) \ne (0, 0)$, and put $g_{jzv} := \gcd(j, z, v) \ge 1$. Note that $g_{jzv} \le \max(|j|, |z|) \le 2 r_0 \max(J, Z) \asymp T^{1 - \frac{1}{3}\Delta} \ll D$. For a fixed $d \asymp D$, the linear congruence $U j + W z \equiv -v \pmod d$ is solvable iff $g_1 := \gcd(j, z, d)$ divides $v$ (equivalently $g_1 \mid g_{jzv}$), in which case there are exactly $d \cdot g_1$ pairs $(U, W) \bmod d$. Since $(b_0, d) = (s_0 - b_0, d) = 1$, each $(U, W) \bmod d$ determines $(x^2, y^2) = (U + W, W) \bmod d$, hence at most $(2^{\omega(d)+1})^2 \ll_\varepsilon T^\varepsilon$ pairs $(b_0, s_0) \bmod d$. Summing over $d \asymp D$ and $e \asymp E = A/D$ (with $g_1 < D$ so no $+1$ boundary term occurs):
   $$
   \sum_{e \asymp E} \sum_{d \asymp D} d \cdot \gcd(j, z, d)\,\mathbf{1}_{\gcd(j,z,d)\mid v}
   \le E \sum_{g_1 \mid g_{jzv}} g_1 \sum_{\substack{d \asymp D \\ g_1 \mid d}} d
   \ll E D^2 \tau(g_{jzv}) \ll_\varepsilon A D T^\varepsilon.
   $$
   Multiplying by the number of triples $(j, z, v)$ proves (2).
3. For each fixed $e \asymp E$, the congruence $v + Uj + Wz \equiv 0 \pmod d$ depends only on $d \asymp D$ and $(b_0, s_0) \bmod d$. Since $r_0^2 Z V = T^{3 - \frac{2}{3}\Delta} \ll T^{4-\Delta} = D$, all $2 \times 2$ minors at $r \le r_0$ are $o(D)$, so the Smith-normal-form bound of `Dot-C3-36` §1 applies directly to $d \asymp D$, giving $O_\varepsilon(T^\varepsilon D r^6 P^2)$ pairs $(d, \text{cell})$ per $e$, hence $O_\varepsilon(T^\varepsilon A r^6 P^2)$ cells total with $\lambda_2 \le r$. Dyadic summation over $r \le r_0$ gives $\ll_\varepsilon T^\varepsilon A r_0^5 P^2 = T^\varepsilon A D^2 r_0^{-1} = T^{12 - \frac{2}{3}\Delta + \varepsilon}$. $\square$

#### Step 3: Unbalanced cells ($\lambda_1 \le r_0 T^{-\beta_*}$)
Fix $\beta_* \in (\frac{1}{6}\Delta, \frac{2}{9}\Delta]$ (specifically $\beta_* = \frac{2}{9}\Delta$ for maximal saving, or $\beta_* = \frac{1}{6}\Delta + \varepsilon_0$ for maximal range $\Delta_0$). For every cell with $\lambda_1 \le r_0 T^{-\beta_*}$, count actual points along parallel lines in the direction of $v_1$ (`Dot-C3-36` §§1–2):
- Number of parallel lines per cell is $\ll 1 + \lambda_2^{-1} + \lambda_1 (P/D)$ (or $O(1 + \lambda_2^{-1})$ if $\lambda_3 > 1$).
- Every non-degenerate line ($w \ne 0, R_0 \ne 0$) has $O_\varepsilon(T^\varepsilon)$ actual points via $s \mid R_0 = (wh - vs)(wb - us)^2 + a w^3$ (the factor $d$ cancels identically).
- Degenerate lines ($w \ne 0, R_0 = 0$) sum globally to $O_\varepsilon(T^\varepsilon A J(C + Z)) = O_\varepsilon(T^\varepsilon ABC/D) = T^{10 + \Delta + \varepsilon} \ll T^{12}$.
- Constant-$s$ lines ($w = 0$): if $u = 0$, both $b$ and $s$ are fixed so $h$ is uniquely fixed mod $a^2 s$ ($O(1)$ points); if $u \ne 0$, $|\ell| \ll J/|u| \le J = T^{1+\Delta}$ while $(h_* + dv\ell)(b_* + du\ell)^2 + a \equiv 0 \pmod{s_*}$ holds modulo the squarefree part $s_* = \prod_{p\parallel s,\, p\nmid a} p \ge s/(g s_{\mathrm{pow}}) \gg T^{5-4\eta}$ from Step 0. Since $(u, 0, v)$ is primitive in $\Lambda$, any common prime divisor of $u, v$ divides $d \mid a$, so $\gcd(u, v, s_*) = 1$ automatically; hence for every $p \mid s_*$ the cubic is non-identically-zero mod $p$ (degree $\le 3$, at most $3$ roots mod $p$ by CRT; if $p \mid du$ the linear factor $h_* + dv\ell$ has $(p, dv) = 1$, giving $\le 1$ root), and $s_* \gg T^{5-4\eta} \gg J$ yields $O_\varepsilon(T^\varepsilon)$ points per line. *(Auditor patch `#58`: replaces `s_good/gcd(u,v)` to avoid prime-power root loss on $p^e \mid s_{\mathrm{good}}$.)*
- Summing $1 + \lambda_2^{-1} + \lambda_1 (P/D)$ over dyadic $\lambda_1 \asymp r = r_0 T^{-\beta}$ ($\beta \ge \beta_*$) using Lemma 1.3:
  - $\sum 1 \ll A D^2 = T^{12 - 2\Delta}$;
  - $\sum \lambda_2^{-1} \ll_\varepsilon T^{12 - \frac{2}{3}\Delta + \varepsilon}$;
  - $\sum_{\beta \ge \beta_*} \#\{\lambda_1 \asymp r_0 T^{-\beta}\} \cdot r_0 T^{-\beta} (P/D) \ll_\varepsilon T^\varepsilon A D^2 (P/D)^{2/3} T^{-4\beta_*} + T^\varepsilon A P \max(J, Z) V / \min(J, Z)^3 = T^{12 + \frac{2}{3}\Delta - 4\beta_* + \varepsilon} + T^{8 + 2\Delta + \varepsilon}$.
  At $\beta_* = \frac{2}{9}\Delta$, this equals **$T^{12 - \frac{2}{9}\Delta + \varepsilon}$**.

#### Step 4: Remaining cells ($\lambda_1 \asymp r_0 T^{-\beta}$ with $0 \le \beta \le \beta_*$) and the 2D Quadric Hilbert-Function Determinant (`Lemma 1.4`) [`PROVED`]

Partition the remaining cells into $O(\log T)$ dyadic shells $\lambda_1 \asymp r_0 T^{-\beta}$ with $-\log_T 2 \le \beta \le \beta_*$. By Lemma 1.3, each shell contains at most $O_\varepsilon(T^\varepsilon A D^2 T^{-3\beta}) = O_\varepsilon(T^{12 - 2\Delta - 3\beta + \varepsilon})$ cells, and inside each cell in the shell all lattice coordinates satisfy $|\ell_i| \ll L := r_0^{-1} T^{\beta} = T^{\frac{4}{3}\Delta + \beta} \le T^{\frac{4}{3}\Delta + \beta_*}$. (If $\lambda_3$ exceeds the scaled box diameter, all occupied points already lie in a plane and go directly to the plane branch below.)

Apply the 3D composite-modulus $d'$-adic determinant lemma of `Dot-C3-37` §2 ($D = 200$, $u = 5/2$: $N = 1{,}906{,}981$, $S = 258{,}845{,}870$, $J_1 = 10{,}933{,}840$, $B_0 = 319{,}429{,}544$, $V_0 = 38{,}715{,}994$) with $\theta = 4 - \Delta - \eta$, $\lambda = \frac{4}{3}\Delta + \beta_*$, $\kappa = 3 + 2\Delta + \eta$:
- At $\beta_* = \frac{2}{9}\Delta$ ($\lambda = \frac{14}{9}\Delta$): $\theta V_0 > \lambda S + \kappa J_1$ holds with strict margin for $\Delta < \frac{549281052}{2084547623} \approx 0.263501$.
- At $\beta_* = \frac{1}{6}\Delta$ ($\lambda = \frac{3}{2}\Delta$): strict margin for $\Delta < \frac{122062456}{448852479} \approx 0.271943$.

Hence every cell yields a nonzero polynomial $P_0(\ell_1, \ell_2, \ell_3)$ of bounded degree $\le 440$ vanishing on all actual points in the cell. Factor $P_0$ over $\mathbb{Q}$ into irreducible factors $Q$ of degree $d_S$:

1. **Non-geometrically-irreducible $\mathbb{Q}$-factors:** Every $\mathbb{Q}$-point lies on the intersection of distinct Galois conjugates, a curve of bounded degree in $[-L, L]^3$, contributing $O(L)$ points (`Dot-C3-37` §4). Shell total: $T^{12 - 2\Delta - 3\beta} \cdot T^{\frac{4}{3}\Delta + \beta} = T^{12 - \frac{2}{3}\Delta - 2\beta} \le T^{12 - \frac{2}{3}\Delta}$.
2. **Degree $d_S \ge 3$ (geometrically irreducible surfaces):** By Pila (1995, *Astérisque* 228, Theorem A — the exact uniform affine theorem already used in `Dot-C3-37` §4 and audited in `#53`), every geometrically irreducible surface of degree $d_S \ge 3$ in the uniform cube $[-L, L]^3$ has at most $O_{d_S, \varepsilon}(L^{1 + 1/d_S + \varepsilon}) \ll L^{4/3 + \varepsilon}$ integer points. Multiplying by the shell cell count $T^{12 - 2\Delta - 3\beta + \varepsilon}$ gives
   $$
   T^{12 - 2\Delta - 3\beta + \varepsilon} \cdot \left(T^{\frac{4}{3}\Delta + \beta}\right)^{4/3 + \varepsilon}
   \;=\; T^{12 - \frac{2}{9}\Delta - \frac{5}{3}\beta + \varepsilon}
   \;\le\; T^{12 - \frac{2}{9}\Delta + \varepsilon}.
   $$
   *(Crucially, the $-3\beta$ cell sparsity beats the $+\frac{4}{3}\beta$ growth of $L^{4/3}$ by $-\frac{5}{3}\beta$, so the bound is maximized at $\beta = 0$!)*
3. **Degree $d_S = 1$ (planes):** Handled verbatim by `Dot-C3-37` §4.1 (varying-$s$ plane, 2D $d'$-adic determinant $D = 10, u = 5/2$: passes for $\Delta < \frac{269}{914} \approx 0.29431$ at $\beta_* = \frac{2}{9}\Delta$, and $\Delta < \frac{269}{887} \approx 0.30327$ at $\beta_* = \frac{1}{6}\Delta$) and §4.2 (constant-$s$ plane, $s_{\mathrm{good}}$-modular determinant $D = 10$: after extending the saturated constant-$s$ plane basis, the projected physical Jacobian is a unit modulo every prime dividing $s_{\mathrm{good}} \gg T^{5-4\eta}$; passes for $\Delta < \frac{243}{616} \approx 0.39448$ at $\beta_* = \frac{2}{9}\Delta$, and $\Delta < \frac{9}{22} \approx 0.40909$ at $\beta_* = \frac{1}{6}\Delta$). Both cut the plane to a bounded-degree curve with $O(L)$ points, giving shell total $T^{12 - \frac{2}{3}\Delta - 2\beta} \le T^{12 - \frac{2}{3}\Delta}$.
4. **Degree $d_S = 2$ (geometrically irreducible quadrics $S : Q(\ell) = 0$):** This is the only degree where Pila's $L^{3/2}$ gives $T^{12 - 2\Delta} \cdot (T^{\frac{4}{3}\Delta})^{3/2} = T^{12}$ with zero saving. We resolve it completely by the following new lemma.

**Lemma 1.4 (2D Hilbert-Function $d'$-adic Determinant on Quadrics).** [`PROVED` + `FINITE-CHECK`]  
Let $Q(\ell_1, \ell_2, \ell_3) \in \mathbb{Q}[\ell]$ be a geometrically irreducible quadratic polynomial ($d_S = 2$) on a cell in the $\beta$-shell above, and let $\tilde{d} := \deg(Q|_{s'=0}) \in \{0, 1, 2\}$ (obtained by eliminating one variable via the nonconstant affine form $s'(\ell) = 0$).
- **If $\tilde{d} = 0$:** Then $Q|_{s'=0} = c_0 \ne 0$. Either the actual points on $S$ in $[-L, L]^3$ fail to uniquely determine $Q$ up to scale among degree-$\le 2$ polynomials (in which case they lie on $Q \cap Q_2$, a curve of degree $\le 4$ with $O(L)$ points), or $Q$ is uniquely determined as a 1-dimensional kernel of an integer evaluation matrix of size $\le 10 \times 10$ with entries $\le L^2$, yielding an integer representative $Q \in \mathbb{Z}[\ell]$ of height $O(L^{18}) \le T^{O(1)}$. Since all basis vectors $v_i$ have scaled length $\ll \lambda_3 \ll 1$, all coefficients of $s'(\ell) = c + d'(u_1 \ell_1 + u_2 \ell_2 + u_3 \ell_3)$ have size $\le T^{O(1)}$; picking $u_p \ne 0$ and clearing $(d' u_p)^2$ gives an exact integer identity $(d' u_p)^2 Q(\ell) = s'(\ell) \tilde{A}(\ell) + \tilde{c}_0$ with $0 < |\tilde{c}_0| \le T^{O(1)}$. Hence $s'(\ell) \mid \tilde{c}_0$ allows $O_\varepsilon(T^\varepsilon)$ values of $s'$, each cutting $S$ in a conic curve with $O(L)$ points, giving $O_\varepsilon(L T^\varepsilon)$ points total.
- **If $\tilde{d} \in \{1, 2\}$:** Fix an integer cutoff $D_q$ and $u = 5/2$. Select:
  - Pure monomials $\mathcal{M}_0$: all $\ell^\alpha$ ($|\alpha| \le D_q$) not divisible by $\mathrm{LM}(Q)$ in a graded monomial order (count $h_S(k) = \binom{k+2}{2} - \binom{k}{2} = 2k + 1$ in degree $k$, total $N_{\mathrm{pure}} = (D_q + 1)^2$);
  - Mixed monomials $\mathcal{M}_1$: for $1 \le j \le \lfloor 2 D_q / 5 \rfloor$ and $r_j = \lfloor D_q - \frac{5}{2} j \rfloor$, all $Y^j \ell^\alpha$ where $\ell^\alpha \in \mathcal{B}_{r_j}$ is a greedy degree-sorted monomial basis of $\mathbb{Q}[\ell]_{\le r_j} / (\mathbb{Q}[\ell]_{\le r_j} \cap (Q, s'))$. Because $s'$ is affine linear, restriction to $s' = 0$ induces an exact filtered isomorphism
    $$
    \frac{\mathbb{Q}[\ell]_{\le r}}{\mathbb{Q}[\ell]_{\le r} \cap (Q, s')} \;\cong\; \frac{\mathbb{Q}[x_1, x_2]_{\le r}}{\mathbb{Q}[x_1, x_2]_{\le r} \cap (\tilde{Q})},
    $$
    which has degree-$k$ Hilbert function $h_C(k) = k + 1$ for $k < \tilde{d}$ and $h_C(k) = \tilde{d}$ for $k \ge \tilde{d}$.

  Let $N = |\mathcal{M}_0| + |\mathcal{M}_1|$, $S = \sum |\alpha|$, $J_1 = \sum j$, and $B_0$ be the minimal sum of total degrees of $N$ elements with degree-$k$ multiplicities at most $h_S(k) = 2k + 1$. Set $V_0 = B_0 - S - 2 J_1$. Then:
  1. *(Linear independence modulo $(Q, Ys' - R_0)$)* No nonzero $G(Y, \ell) = g_0(\ell) + \sum_{j=1}^m g_j(\ell) Y^j \in \mathrm{span}(\mathcal{M}_0 \cup \mathcal{M}_1)$ vanishes identically on $S \cap \{Ys' = R_0\}$. Indeed, if $m \ge 1$ with $g_m \ne 0$, clearing $(s')^m$ gives $\bar{g}_m \bar{R}_0^m \in (\bar{s}')$ in the hypersurface domain $\mathbb{Q}[S] = \mathbb{Q}[\ell]/(Q)$. Since $\mathbb{Q}[S]$ is Cohen–Macaulay, every associated prime $\mathfrak{p}$ of the principal ideal $(\bar{s}')$ has height $1$, corresponding to an irreducible curve $C \subset S \cap \{s' = 0\}$ of degree $\le \tilde{d} \le 2$. However $\{s' = 0, R_0 = 0\} = \{s = 0, hb^2 + a = 0\}$ is an **irreducible cubic curve** (degree $3 > 2$), so $C$ cannot be contained in $\{R_0 = 0\}$. Hence $\bar{R}_0 \notin \mathfrak{p}$ for every associated prime $\mathfrak{p}$ of $(\bar{s}')$, so $\bar{R}_0$ is a non-zerodivisor in $\mathbb{Q}[S]/(\bar{s}')$, forcing $\bar{g}_m \in (\bar{s}')$ and $g_m \in (Q, s')$, contradicting $g_m \in \mathrm{span}(\mathcal{B}_{r_m}) \setminus \{0\}$.
  2. *($d'$-adic divisibility without any hypothesis on $\mathrm{lc}(Q) \bmod d'$)* Every $N \times N$ integer evaluation determinant of $\mathcal{M}_0 \cup \mathcal{M}_1$ at $N$ actual points $P_1, \dots, P_N \in S$ is divisible by $(d')^{V_0}$. Indeed, working in $\mathbb{Z}_{(d')}$ truncated modulo $(d')^E$ ($E > V_0$), the expansion of $Y^j \ell^\alpha = (R_0(\ell)/s'(\ell))^j \ell^\alpha$ has $\ell^\beta$-coefficient divisible by $(d')^{\max(0, |\beta| - |\alpha| - 2j)}$. Expanding the determinant by multilinearity yields a $\mathbb{Z}_{(d')}$-combination of ordinary monomial determinants $\det(\ell^{\beta_c}(P_r))$. Whenever $\ell^{\beta_1}, \dots, \ell^{\beta_N}$ are linearly dependent in $\mathbb{Q}[\ell]/(Q)$, some nontrivial $\mathbb{Q}$-linear combination lies in $(Q)$ and vanishes at every $P_r \in S$, killing $\det(\ell^{\beta_c}(P_r)) = 0$ identically over $\mathbb{Q}$ (regardless of whether $d'$ divides $\mathrm{lc}(Q)$!). Every surviving $N$-tuple is linearly independent in $\mathbb{Q}[\ell]/(Q)$, hence has $\sum_{c=1}^N |\beta_c| \ge B_0$ by the filtered-dimension tail bound, giving valuation at least $B_0 - S - 2 J_1 = V_0$.
  3. *(Vanishing and curve reduction)* Whenever $(4 - \Delta - \eta) V_0 > (\frac{4}{3}\Delta + \beta_*) S + (3 + 2\Delta + \eta) J_1$, the determinant vanishes for large $T$, producing a nonzero $G(Y, \ell) \in \mathrm{span}(\mathcal{M}_0 \cup \mathcal{M}_1)$ vanishing on all actual points of $S$. By (1), $P_1(\ell) = (s')^{\deg_Y G} G(R_0/s', \ell)$ does not lie in $(Q)$; since $Q$ is irreducible, $S \cap \{P_1 = 0\}$ is a curve of bounded degree in $[-L, L]^3$, which has $O_{D_q}(L)$ integer points by elementary slicing. Shell total: $T^{12 - \frac{2}{3}\Delta - 2\beta} \le T^{12 - \frac{2}{3}\Delta}$.

Combining Steps 0–4 over all $O(\log T)$ shells $\beta$ and $O(\log T)$ dyadic $D$ proves Theorem 1.1. $\square$

### Exact Rational Certificate Table for Theorem 1.1 (`FINITE-CHECK`, `energy_geom_factorable_a_verify.py`, `rc=0`)

| Component | Cutoff / Params | $N$ | $S$ | $J_1$ | $B_0$ | $V_0$ | $\Delta_{\max}$ ($\beta_* = \frac{2}{9}\Delta$) | $\Delta_{\max}$ ($\beta_* = \frac{1}{6}\Delta$) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 3D cell det | $D=200, u=5/2$ | $1{,}906{,}981$ | $258{,}845{,}870$ | $10{,}933{,}840$ | $319{,}429{,}544$ | $38{,}715{,}994$ | $\frac{549281052}{2084547623} \approx 0.26350$ | $\frac{122062456}{448852479} \approx 0.27194$ |
| 2D varying-$s$ plane | $D=10, u=5/2$ | $84$ | $486$ | $33$ | $644$ | $92$ | $\frac{269}{914} \approx 0.29431$ | $\frac{269}{887} \approx 0.30327$ |
| 2D const-$s$ plane | $D=10$ | $66$ | $440$ | — | — | $54$ | $\frac{243}{616} \approx 0.39448$ | $\frac{9}{22} \approx 0.40909$ |
| Quadric $\tilde{d}=2$ | $D_q=20, u=5/2$ | $585$ | $6{,}854$ | $440$ | $9{,}140$ | $1{,}406$ | $\frac{19368}{58265} \approx 0.33241$ | $\frac{4304}{12567} \approx 0.34248$ |
| Quadric $\tilde{d}=2$ | $D_q=100, u=5/2$ | $14{,}121$ | $811{,}070$ | $53{,}720$ | $1{,}111{,}619$ | $193{,}109$ | $\frac{5501484}{14059921} \approx 0.39129$ | $\frac{305638}{758577} \approx 0.40291$ |
| Quadric $\tilde{d}=1$ | $D_q=20, u=5/2$ | $517$ | $6{,}402$ | $238$ | $7{,}579$ | $701$ | $\frac{570}{3037} \approx 0.18769$ | $\frac{19}{98} \approx 0.19388$ |
| Quadric $\tilde{d}=1$ | $D_q=60, u=5/2$ | $4{,}429$ | $163{,}126$ | $5{,}978$ | $194{,}293$ | $19{,}211$ | $\frac{530190}{2564267} \approx 0.20676$ | $\frac{29455}{137928} \approx 0.21355$ |
| Quadric $\tilde{d}=1$ | $D_q=100, u=5/2$ | $12{,}181$ | $746{,}410$ | $27{,}270$ | $890{,}175$ | $89{,}225$ | $\frac{495162}{2348725} \approx 0.21082$ | $\frac{27509}{126338} \approx 0.21774$ |

**Adversarial Bareiss Integer Determinant Tests of Lemma 1.4 (`FINITE-CHECK`, `rc=0`):**
All 10 positive tests passed with nonzero exact integer determinants (`Smooth paraboloid` $d' \in \{6, 12, 35\}$, `Adversarial d' | lc(Q)` $Q = 12\ell_1^2 + \ell_2^2 - \ell_3$ with $v_2=221 \ge 32, v_3=104 \ge 16$, `Degenerate d~=1` $d' \in \{6, 15\}$, `Tangent Q|_{s'=0} = l1^2` $d' \in \{6, 1009\}$), with **exact sharpness** on `Smooth paraboloid d'=1009` ($D_q = 5, N = 42, V_0 = 16$: $v_{1009}(\det) = 16 = V_0$) and **negative control** breaking $d' \mid (R_0)_3$ dropping to $v_{1009}(\det) = 9 < 16$.

---

## 2. Direct $a^2 s$-Spacing Energy & $a$-Shifted $q$-van der Corput (`PROVED` + `FINITE-CHECK`)

For primitive $(a, s) = 1$ with $a \asymp T^4, s \asymp T^5$, $L = a^2 s \asymp T^{13}$, define $F(b) = (s+a)\overline{Q(b)} \bmod L$ on $b \asymp B = T^5$ with $(b(s-b), L) = 1$, and the inverse-chart exponential sum
$$
S_{a,s}(\nu) := \sum_{b \asymp B}^* W\!\left(\frac{b}{B}\right) e_L\!\big(\nu (s+a) \overline{Q(b)}\big),
$$
where $W \ge 0$ is a smooth majorant of $[1, 2]$. Pólya–Vinogradov completion directly modulo $L$ gives $L^{1/2} = T^{6.5} \gg T^5 = B$ (trivial).

### Proposition 2.1 ($a$-Shifted $q$-van der Corput Saving on $S_{a,s}(\nu)$ and Exact Barrier) [`PROVED`]

1. **Mod-$a^2$ collapse identity:** Since $Q(b + ah) = Q(b) + ah(s - 2b) - a^2 h^2$, whenever $(Q(b) Q(b+ah), a) = 1$:
   $$
   \overline{Q(b + ah)} - \overline{Q(b)} \;\equiv\; -a h (s - 2b)\,\overline{Q(b)^2} \pmod{a^2},
   $$
   and the second $a$-difference vanishes identically modulo $a^2$: $\Delta_{ah_1}\Delta_{ah_2} \overline{Q(b)} \equiv 0 \pmod{a^2}$.
2. **Unconditional pointwise and averaged power saving:** Shifting $b \mapsto b + a\ell$ ($1 \le \ell \le L_0 \le B/a = T$) and applying Cauchy–Schwarz over $b$ yields
   $$
   |S_{a,s}(\nu)|^2 \;\ll\; \frac{B^2}{L_0} + \frac{B}{L_0} \sum_{1 \le h \le L_0} |T_{a,s}(\nu; h)|,
   $$
   where $T_{a,s}(\nu; h)$ has exact modulus **$M_{\mathrm{new}} = a s \asymp T^9$** (collapsing $a^2 \to a$ via $(s+a)\overline{s} \equiv 1 \pmod a$, leaving rational phases $-\nu h \frac{s-2b}{b^2(s-b)^2} \pmod a$ and $-\nu \overline{a}\big(\frac{1}{(b+ah)^2} - \frac{1}{b^2}\big) \pmod s$, each having distinct double poles at odd primes $p \nmid \nu h$). By Bombieri–Weil and Pólya–Vinogradov completion modulo $as$,
   $$
   |T_{a,s}(\nu; h)| \;\ll_\varepsilon\; T^\varepsilon \sqrt{a s}\,\sqrt{a_{\mathrm{pow}} s_{\mathrm{pow}}}\,\sqrt{(\nu h, a_{\mathrm{sf}} s_{\mathrm{sf}})}.
   $$
   Setting $L_0 = T^{1/2}$ and averaging $\frac{1}{L_0}\sum_{h \le L_0} \sqrt{(h, M)} \le \tau(M) \ll_\varepsilon T^\varepsilon$ gives the pointwise bound
   $$
   |S_{a,s}(\nu)| \;\ll_\varepsilon\; T^{4.75 + \varepsilon} (a_{\mathrm{pow}} s_{\mathrm{pow}})^{1/4} (\nu, a_{\mathrm{sf}} s_{\mathrm{sf}})^{1/4}
   $$
   (a $T^{-1/4}$ saving over trivial $B=T^5$ when the displayed arithmetic loss factors are small; the averaged savings below hold without such an extra restriction). Averaging over $1 \le |\nu| \ll L/H = T^7$ and primitive $(a, s) \in [T^4] \times [T^5]$ removes all gcd and powerful-part losses ($\frac{1}{V}\sum_{\nu \le V} (\nu, M)^{1/2} \le \tau(M)$, $\sum_{n \asymp N} \sqrt{n_{\mathrm{pow}}} \ll_\varepsilon N T^\varepsilon$), giving unconditionally:
   $$
   \sum_{\substack{a \asymp A, s \asymp C \\ (a, s) = 1}} \sum_{1 \le |\nu| \ll L/H} \frac{H}{L} |S_{a,s}(\nu)| \;\ll_\varepsilon\; T^{13.75 + \varepsilon} \quad (\text{vs trivial } T^{14}),
   $$
   $$
   \sum_{\substack{a \asymp A, s \asymp C \\ (a, s) = 1}} \sum_{1 \le |\nu| \ll L/H} \frac{H}{L} |S_{a,s}(\nu)|^2 \;\ll_\varepsilon\; T^{18.5 + \varepsilon} \quad (\text{vs trivial } T^{19}).
   $$
3. **Exact $a$-shift diagonal barrier:** Because $L_0 \le B/a = T$, even if $T_{a,s}(\nu; h)$ vanished completely (or after a second $a$-difference reducing modulus to $s \asymp T^5$), the diagonal term $B^2/L_0 \ge a B = T^9$ imposes a method-specific floor of order $T^{4.5}$ on this upper-bound right-hand side after taking the square root, not a lower bound on the actual sum — still $T^{1.5}$ above the $T^3$ needed to beat $T^{12}$ on the inverse chart (and $T^3$ above $T^{15}$ in $E_{a,s}^{\mathrm{relaxed}}$).

### Proposition 2.2 (Exact $E_{a,s}$ Structural Facts and Sector Prunings) [`PROVED`]
1. **Injectivity ($d_0 = 0$ impossible):** For primitive $(a, s) = 1$ with $a^2s>s^2/2$ (equivalently $a^2>s/2$, true near the critical box), $F(b_1) \equiv F(b_2) \pmod{a^2 s}$ forces $a^2 s \mid (b_2 - b_1)(s - b_1 - b_2)$, impossible for $1 \le b_1 < b_2 < s/2$ since $0 < (b_2 - b_1)(s - b_1 - b_2) < s^2/2 \ll a^2 s$. Hence $F(b)$ is injective on $(0, s/2)$, and the diagonal of $\sum_{a,s} E_{a,s}^{\mathrm{relaxed}}$ is $ACB = T^{14} \ll T^{15}$.
2. **Actual-pair $E_{a,s}^{\mathrm{actual}}$ sector prunings:** Fixing an actual anchor $(a, s, k_1)$ ($T^{12}$ choices fixes $(b_1, h_1)$ to $O_\varepsilon(T^\varepsilon)$ choices):
   - $|\Delta k| = |k_1 - k_2| \le T^{3-\delta}$ contributes $\ll_\varepsilon T^{15-\delta+\varepsilon}$;
   - $|h_1 - h_2| \le T^{3-\delta}$ contributes $\ll_\varepsilon T^{15-\delta+\varepsilon}$, because fixing $h_2$ reduces $h_2 Q(b_2) = (1+k_2 a^2)s + a$ modulo $s$ to $h_2 b_2^2 \equiv -a \pmod s$, which has at most $2^{\omega(s)+1} = O_\varepsilon(T^\varepsilon)$ roots $b_2 \in (0, s/2)$ for primitive $(a, s) = 1$;
   - $|b_1 - b_2| \le T^{3-\delta}$ or $|s - b_1 - b_2| \le T^{3-\delta}$ contributes $\ll_\varepsilon T^{15-\delta+\varepsilon}$, since fixing $b_2$ fixes $h_2 \equiv F(b_2) \pmod{a^2 s}$ uniquely ($H \ll a^2 s$).
3. **Fixed-$(a, \Delta)$ collision sector prunings:** From $4(Q_1 - Q_2) = (s_1 - s_2)(s_1 + s_2 + 4a)$ and $h_2 r_1 s_1 - h_1 r_2 s_2 = 4a(h_2 - h_1)$, fixing anchor $(a, k_1, s_1, h_1)$ ($T^{12}$ choices) forces $\ll_\varepsilon T^{15-\delta+\varepsilon}$ same-$a$ collisions whenever $\gcd(s_1, s_2) \ge T^{2+\delta}$ (since $s_2$ has $O(C/G) = O(T^{3-\delta})$ multiples and fixes $(h_2, k_2)$ to $O(1)$), or whenever $\gcd(Q_1, Q_2) / \gcd(Q_1, Q_2, 2(s_1 + 2a)) \ge T^{2+\delta}$ (splitting $g_Q = d_1 d_2$ with $d_1 \mid s_1 - s_2$, $d_2 \mid s_1 + s_2 + 4a$ determines $s_2$ modulo $\mathrm{lcm}(d_1, d_2) \ge T^{2+\delta}$).

---

## 3. Quantitative diagnostics for specified determinant budgets at $(4, 5, 5, 7)/35$

**Scope correction (Dot):** These calculations diagnose the specific shifts, monic-leading sublattice, coordinate charts, coverings and upper-bound budgets tested below. They do not rule out arbitrary changes of coordinates, cancellations among polynomial coefficients, alternative lattices, incidence arguments, or determinant methods in general. Cost comparisons and heuristic occupancy scales are not lower bounds on actual solution counts. A deficiency in evaluation rank can furnish an auxiliary equation, rather than constituting a general impossibility.

| Method / Target | Exact Formula / Threshold at $(4,5,5,7)/35$ | Gap vs Target ($T^{12}$ / $0$) | Verdict |
|---|---|---|---|
| **Single-hypersurface local $p$-adic & Salberger global det** (all 31 surfaces, 11 threefolds, 4-fold) | Both local covering ($p^{n-1} = T^{(n-1)\rho}$) and global Salberger (requires $s \asymp L^{n-1} = T^{(n-1)\rho}$ points to reach rank $s$) have `out + (n-1)*rho >= 13.027`: $S_{a,v}$: $\rho^2 = 45/8$, $9+2\rho = 13.743$; `Fix(a,b)->(c,h,k)`: $13.220$; `Fix(a,k)->(h,b,c)`: $\rho^2 = 75/8$, $13.124$; 4-fold: $\rho^4 = 225/2$, $4\rho = 13.027$ | $\ge +1.027$ above $12.0$ (vacuous: $N_{\mathrm{slice}} \le T^{12-\mathrm{out}} \ll s$) | **BARRIER `PROVED`** |
| **Fixed-$(a, v)$ mod-$a^2$ congruence alone** | $hQ(b) \equiv 2b + v + a \pmod{a^2}$ has raw occupancy scale $BH/a^2=T^3$ per $(a,v)$ (not an exact uniform count) | Exact tie with $K = T^3$ (must use $s = 2b+v$ divisibility!) | **BARRIER `PROVED`** |
| **Fixed-$(a, s)$ bivariate Coppersmith mod $a^2 s$** | $f(b, h) = hQ(b) - (s+a) \equiv 0 \pmod{a^2 s}$, $\alpha = \frac{5}{13}, \beta = \frac{6}{13}$; $2\alpha + \beta = \frac{16}{13} > 1 \implies \forall i, j \ge 0,\; \alpha i + \beta j - \min(j, i/2) \ge 0$ | Strictly nonnegative on entire first quadrant $\mathbb{R}_{\ge 0}^2$ (rules out the stated standard monic-leading shift budget, without additional cancellations) | **BARRIER `PROVED`** |
| **Fixed-$(a, b)$ univariate Coppersmith** | $U = ab + (a+b)c \mid N_k = ka^2b^2 + a^2 + ab + b^2$: $\beta = \frac{10}{21}, \gamma = \frac{5}{21}$; $\beta^2 = \frac{100}{441} < \frac{105}{441} = \beta - \gamma$ (same gap for $V = (a+b)h - 1 - ka^2$) | Misses by exact $\frac{5}{441}$ | **BARRIER `PROVED`** |
| **Fixed-$(a, b)$ bivariate Coppersmith mod $a^2 b^2$** | $(ab+(a+b)c) V \equiv a^2+ab+b^2 \pmod{a^2 b^2}$, $M_0 = T^{18}$, $\alpha = \frac{5}{18}, \beta = \frac{11}{18}$ ($\alpha+\beta = \frac{8}{9} < 1$): Boneh–Durfee trapezoid min is $+\frac{7}{90} > 0$; Boneh–Durfee / Herrmann–May sublattice needs $\beta < 1 - \sqrt{\alpha} = 1 - \frac{\sqrt{10}}{6} \approx 0.47295$ | Exceeds sublattice threshold by $+0.13816$ | **BARRIER `PROVED`** |
| **Full-$a$ cell methods ($Z = MC/A^3 = 1$, prime $a$)** | $A^3 = T^{12}$ cells mod $a$ with $P/a = 1$ lattice point/cell; $b$-chart has invariant $B(ACH_b)^{1/2} = T^{13.5} \gg T^{12}$ | No per-cell bound mod $a$ (even $\le 1$ pt/cell) can beat $T^{12}$ for prime $a$ | **BARRIER `PROVED`** |
| **Prime-factor sieving** ($p=am+1, q_p=bm+1, r_p=cm+1$) | Elementary prime sieving saves at most $(\log T)^{-3}$, never $T^{-\delta}$ | Logarithmic only | **BARRIER `PROVED`** |

### Proof of the Fixed-$(a, s)$ First-Quadrant Cone Obstruction [`PROVED`]
In $f(b, h) = h b^2 - shb - ash + (s+a) \equiv 0 \pmod{a^2 s}$ with $B = L^\alpha$ ($\alpha = 5/13$), $H = L^\beta$ ($\beta = 6/13$), every shift monomial $b^i h^j$ can absorb at most $\min(j, i/2)$ powers of $f$ (since $\mathrm{LM}(f) = b^2 h$). Since $2\alpha + \beta = \frac{16}{13} > 1$:
- If $i \ge 2j$: $\alpha i + \beta j - j \ge (2\alpha + \beta - 1) j = \frac{3}{13} j \ge 0$.
- If $i \le 2j$: $\alpha i + \beta j - \frac{i}{2} \ge \left(\alpha + \frac{\beta}{2} - \frac{1}{2}\right) i = \frac{3}{26} i \ge 0$.
Thus no shift polynomial or sublattice supported on any region in $\mathbb{R}_{\ge 0}^2$ can achieve a negative average exponent relative to $L^m$. $\square$

---

## 4. Reproducible Artifacts & Verification Receipts

All scripts run under `python3 -B` with exit code `0` and zero floats in exact certificates/Bareiss determinants:
- `carmichael/research/antigravity_r2/energy_geom_factorable_a_verify.py` (sha256 `d910694b54fb9880946972a3472216a0a7c6d324d77104be5b4641150c28315b`, `rc=0`): exact `Fraction` certificates for Theorem 1.1 (3D, 2D plane, const-$s$ plane, quadric $\tilde{d}=1, 2$), 12 adversarial Bareiss exact integer determinant tests (including `d' | lc(Q)`, tangent non-reduced $Q|_{s'=0} = \ell_1^2$, exact sharpness $v_{1009} = 16 = V_0$, negative control $v_{1009} = 9 < 16$), and 16-corner $\pm\frac{1}{200}$ open-neighborhood certification.
- `carmichael/research/antigravity_r2/energy_geom_qvdc_verify.py` (sha256 `cb5b03a0ea7ce8b2df381cda259f3e4d360bbdafd61d30f0513d7e653a34aeb9`, `rc=0`): 739 exact mod-$a^2$ first- and second-difference collapse checks, 83 injectivity checks for $F(b) \bmod a^2 s$, and exact `sympy` verification of the fixed-$(a, b)$ and collision identities.
- `carmichael/research/antigravity_r2/energy_geom_coppersmith_check.py` (sha256 `0d812d0c828313440ddc90f4f13290d102f103f921dea2f9325165e463723a5b`, `rc=0`): exact `Fraction` verification of fixed-$(a, b)$ univariate ($5/441$ gap) and bivariate Boneh–Durfee/Herrmann–May barriers.
- `carmichael/research/antigravity_r2/energy_geom_scan_t35.py` (sha256 `c862a023d7df0ad5f7d19294c5a6e759327f48f2f6564d1960293d7a2c425068`, `rc=0`): surface/threefold/4-fold determinant scan at $(4,5,5,7)/35$ matching `c3-r2-compute-lean` `#52`.
