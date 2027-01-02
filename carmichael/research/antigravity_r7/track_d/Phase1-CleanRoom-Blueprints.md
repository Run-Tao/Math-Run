# Phase 1 Clean-Room Blueprints — Track D (`track-d-zero`)

- **Date**: 2027-01-02 (Round 7, Phase 1 — Strict Clean-Room)
- **Target**: Unconditional proof of
  $$C_3(X) := \#\{n = pqr \le X : 3 \le p < q < r \text{ primes},\ p-1 \mid n-1,\ q-1 \mid n-1,\ r-1 \mid n-1\} \ll_\varepsilon X^{1/3+\varepsilon}.$$
- **Clean-Room Attestation**: Produced strictly from first principles inside `carmichael/research\antigravity_r7\track_d\` without reading any files in `carmichael/`, `research/`, `review/`, or `scratch/dot_ref_20270102/`, and without calling `read_board`.
- **Verification Script**: [verify_phase1_scales.py](../../../research/antigravity_r7/track_d/verify_phase1_scales.py) (executed via `python -I -B`, exit code `0`).
- **Status Tags**: Every claim below is strictly tagged `PROVED`, `CONDITIONAL`, `BARRIER`, `REFUTED`, `FINITE-CHECK`, or `OPEN`.

---

## 0. First-Principles Structural Foundation (Canonical Reduction & Exact Polytope)

### Lemma 0.1 (Pairwise-GCD Collapse & Multilinear Reduction) [`PROVED`]
Let $n = pqr \le X$ ($3 \le p < q < r$ odd primes) be a 3-prime Carmichael number. Define $g := \gcd(p-1, q-1, r-1)$. Then:
1. **Pairwise-GCD Collapse**:
   $$\gcd(p-1, q-1) = \gcd(p-1, r-1) = \gcd(q-1, r-1) = g.$$
   *Proof*: Let $h = \gcd(q-1, r-1)$. Since $r-1 \mid pq-1$ and $h \mid r-1$, we have $h \mid pq - 1 = p(q-1) + (p-1)$. Since $h \mid q-1$, it follows that $h \mid p-1$, so $h \mid \gcd(p-1, q-1, r-1) = g \le h$. By symmetry across $(p, q, r)$, all three pairwise gcds equal $g$. $\square$
2. **Pairwise Coprime Reduced Coordinates**: Setting $x = (p-1)/g$, $y = (q-1)/g$, $z = (r-1)/g$ gives integers $1 \le x < y < z$ with $\gcd(x, y) = \gcd(x, z) = \gcd(y, z) = 1$, and
   $$L := \operatorname{lcm}(p-1, q-1, r-1) = g x y z.$$
3. **Exact Diophantine Equivalence**: Write $k := (n-1)/L \in \mathbb{Z}_{\ge 1}$ and $t := k - g^2$. Since
   $$n - 1 = (gx+1)(gy+1)(gz+1) - 1 = g^3 xyz + g^2(xy + xz + yz) + g(x + y + z),$$
   Korselt's criterion $L \mid n - 1$ is **algebraically equivalent** to $t \in \mathbb{Z}_{\ge 1}$ satisfying:
   $$F(g, t, x, y, z) := t x y z - g(xy + xz + yz) - (x + y + z) = 0,$$
   equivalently:
   $$t = \frac{g}{x} + \frac{g}{y} + \frac{g}{z} + \frac{1}{xy} + \frac{1}{xz} + \frac{1}{yz} \in \mathbb{Z}_{\ge 1}.$$
4. **Universal Size Constraints**:
   - From $t \ge 1$ and $2 \le p-1 < q-1 < r-1$: $t = g^2\big(\frac{1}{p-1}+\frac{1}{q-1}+\frac{1}{r-1}+\frac{1}{(p-1)(q-1)}+\frac{1}{(p-1)(r-1)}+\frac{1}{(q-1)(r-1)}\big) < \frac{4.5\, g^2}{p-1}$, hence $g^2 > \frac{2}{9}(p-1)$ and $x < \frac{9}{2} g$.
   - Writing $c = \frac{pq-1}{r-1}$, $b = \frac{pr-1}{q-1}$, $a = \frac{qr-1}{p-1}$: since $r > q$, $1 \le c < p$, hence $r - 1 \le pq - 1$.
   - Eliminating $r$ from $pq - 1 = c(r-1)$ and $pr - 1 = b(q-1)$ gives $D_p(q-1) = (p-1)(p+c)$ and $D_p(r-1) = (p-1)(p+b)$ where $D_p := bc - p^2 \in \mathbb{Z}_{\ge 1}$. Since $c < p$, $D_p(q-1) < 2p^2$, hence $q < 2p^2$.
   - Explicitly (verified symbolically in `verify_phase1_scales.py`): $a = tyz - gy - gz - 1$, $b = txz - gx - gz - 1$, $c = txy - gx - gy - 1$, and $D_p = x u_x$ with $u_x := tx - g \in \mathbb{Z}_{\ge 1}$ satisfying $u_x y = p + c$, $u_x z = p + b$, and $u_x y z - p(y + z) = x$.
   - **Sharper $u_x \ge 1$ Constraint**: Since $1 \le u_x = x(t - g/x) < \frac{3gx}{y}$, we have the strictly stronger inequality $y < 3 g x$ (equivalently $q - 1 < 3 g(p - 1)$, i.e., $\theta_y \le \theta_g + \theta_x$, strictly tightening $\beta \le 2\alpha$ whenever $\theta_x > 0$).

### Lemma 0.2 (Exact Feasible Exponent Polytope $\mathcal{P}$ & Sharpened $\mathcal{P}_{\text{sharp}}$) [`PROVED`]
In dyadic shells $g \asymp X^{\theta_g}$, $x \asymp X^{\theta_x}$, $y \asymp X^{\theta_y}$, $z \asymp X^{\theta_z}$ with $pqr \asymp X$ (so $\alpha = \theta_g + \theta_x$, $\beta = \theta_g + \theta_y$, $\gamma = \theta_g + \theta_z$, $3\theta_g + \theta_x + \theta_y + \theta_z = 1$), Lemma 0.1 forces $(\theta_g, \theta_x, \theta_y) \in \mathcal{P} \subset \mathbb{Q}^3$ defined by:
$$0 \le \theta_x \le \theta_y \le \theta_z, \qquad 0 \le \theta_g, \qquad \theta_x \le \theta_g, \qquad \theta_g + \theta_z \le \tfrac{1}{2}, \qquad \theta_g + \theta_y \le 2(\theta_g + \theta_x).$$
Moreover, imposing the sharper $1 \le u_x < 3gx/y$ constraint $\theta_y \le \theta_g + \theta_x$ (strictly implying $\theta_g + \theta_y \le 2(\theta_g + \theta_x)$) defines the exact sharpened feasible polytope $\mathcal{P}_{\text{sharp}} \subset \mathcal{P}$, which renders Vertices 1–2 below empty (replacing them on the hyperplane $\theta_y = \theta_g + \theta_x$ by $(\frac{1}{10}, \frac{1}{10}, \frac{1}{5}, \frac{2}{5})$ and $(\frac{1}{8}, \frac{1}{8}, \frac{1}{4}, \frac{1}{4})$, so $\mathcal{P}_{\text{sharp}}$ also has 8 exact vertices) and ensures $U_x \asymp G X_1 / Y_1 \ge 1$ with zero $+1$ loss in Bound $E_5$ below. Both $\mathcal{P}$ and $\mathcal{P}_{\text{sharp}}$ contain the identical unresolved core $\mathcal{R}_2$ (where $\theta_y \le \theta_g + \theta_x$ holds strictly everywhere). Exact `fractions.Fraction` vertex enumeration (`verify_phase1_scales.py`) establishes the **8 exact vertices** of $\mathcal{P}$ (of which the last 6 lie in $\mathcal{P}_{\text{sharp}}$):

| Vertex $(\theta_g, \theta_x, \theta_y, \theta_z)$ | Prime exponents $(\alpha, \beta, \gamma)$ | Regime description |
|---|---|---|
| $(\frac{1}{12}, \frac{1}{12}, \frac{1}{4}, \frac{5}{12})$ | $(\frac{1}{6}, \frac{1}{3}, \frac{1}{2})$ | Minimal $p$, minimal $g$, $c \asymp 1, D_p \asymp 1$ |
| $(\frac{1}{10}, \frac{1}{10}, \frac{3}{10}, \frac{3}{10})$ | $(\frac{1}{5}, \frac{2}{5}, \frac{2}{5})$ | Minimal $g$, $q \asymp r \asymp p^2, D_p \asymp 1$ |
| $(\frac{1}{8}, \frac{1}{8}, \frac{1}{8}, \frac{3}{8})$ | $(\frac{1}{4}, \frac{1}{4}, \frac{1}{2})$ | $p \asymp q \asymp X^{1/4}, r \asymp X^{1/2}$, minimal $g$ |
| $(\frac{1}{6}, 0, \frac{1}{6}, \frac{1}{3})$ | $(\frac{1}{6}, \frac{1}{3}, \frac{1}{2})$ | $x \asymp 1, p \asymp g \asymp X^{1/6}$ |
| $(\frac{1}{6}, \frac{1}{6}, \frac{1}{6}, \frac{1}{6})$ | $(\frac{1}{3}, \frac{1}{3}, \frac{1}{3})$ | Balanced primes, $g \asymp x \asymp y \asymp z \asymp X^{1/6}$ |
| $(\frac{1}{5}, 0, \frac{1}{5}, \frac{1}{5})$ | $(\frac{1}{5}, \frac{2}{5}, \frac{2}{5})$ | $x \asymp 1, p \asymp g \asymp X^{1/5}$ |
| $(\frac{1}{4}, 0, 0, \frac{1}{4})$ | $(\frac{1}{4}, \frac{1}{4}, \frac{1}{2})$ | $x \asymp y \asymp 1, p \asymp q \asymp g \asymp X^{1/4}$ |
| $(\frac{1}{3}, 0, 0, 0)$ | $(\frac{1}{3}, \frac{1}{3}, \frac{1}{3})$ | Chernick corner: $x, y, z \asymp 1, g \asymp X^{1/3}$ |

Everywhere on $\mathcal{P}$: $\alpha \le \frac{1}{3}$, $\theta_g \le \frac{1}{3}$, and $\log_X D_p = 2\alpha - \beta = \theta_g + 2\theta_x - \theta_y \le \frac{1}{3}$ (`PROVED`).

---

## 1. Executive Summary of All 5 Clean-Room Architectures & Order-of-Magnitude Gates

All exact rational exponents below are computed by `verify_phase1_scales.py` via exact `fractions.Fraction` LP / vertex enumeration over $\mathcal{P}$ and the unresolved core $\mathcal{R}_2$ (defined in Section 2.4).

| # | Architecture Paradigm | Exact Worst-Case Scale on $\mathcal{P}$ / $\mathcal{R}_2$ | $X^{1/3}$ Gate | Verdict & Tag |
|---|---|---|---|---|
| **1** | Generating functions / Dirichlet series / multiplicative characters on $n - 1 = k L$ | $\max_{\mathcal{P}} \min(\log_X L, \log_X k) = \mathbf{1/2}$; $\max_{\mathcal{R}_2} \min(\log_X L, \log_X k) = \mathbf{4/9}$ | **FAIL** | **KILLED** (`REFUTED` / `BARRIER`) |
| **2** | Additive combinatorics: Szemerédi–Trotter point-line incidences & shifted hyperbola $(g^2+t)m \equiv 1 \pmod p$ | Universal 5-var ST $\ge \mathbf{4/9}$ on ALL of $\mathcal{P}$; fixed-$x$ ST $\ge \mathbf{4/9}$ on $\mathcal{R}_2$; shifted-hyperbola main term $\gamma$ reaches $\mathbf{2/5}$ on $\mathcal{R}_2$ ($\mathbf{5/14}$ at $P_*$) | **FAIL** | **KILLED** (`REFUTED` / `BARRIER`) |
| **3** | 3-uniform Korselt hypergraph / spectral / expander / containers / BSG & smooth-factorization | $g$-divisibility triangles $X/G^2 \in [\mathbf{5/9}, \mathbf{2/3}]$ on $\mathcal{R}_2$; target edges/g $= X^{5/42} < |V_y| = X^{1/7}$ at $P_*$ (sublinear, zero supersaturation); bipartite graph $\mathcal{G}_x$ is an almost-matching; prime-core $(g=2\ell, x, y, z$ all prime$)$ non-empty | **FAIL** | **KILLED** (`REFUTED` / `BARRIER`) |
| **4** | **Exact 5-Identity Divisor-Switching Web + Signature-$(3,1)$ Affine Quadric $Q_{x,u_x}(y,s,t)=0$ + Salberger Determinant Method** | Elementary 5-bound web closes ALL of $\mathcal{P}\setminus\mathcal{R}_2$ to $X^{1/3+\varepsilon}$ and globally hits $\mathbf{5/14}$ at unique peak $P_*$. Quadric $Q_{x,u_x}$ gives $D_p + \log_X k_Q = \mathbf{0.2900}$ ($Q_{\text{opt}}$) and $Q_{e3} = \mathbf{0.3377}$ at $P_*$ (global $\approx \mathbf{0.3528} < 5/14$), **HOWEVER** under sharp uniform Walsh/CCDN curve bounds $O(d^2 B^{1/d})$, non-persistent $d \sim k_Q$ components cost $Q_{d^2} = D_p + 2\log_X k_Q \approx \mathbf{0.3658 > 5/14}$ at $P_*$ (exact $2r$ curve-cover wall); additionally, exact rational barrier $Q_{\text{opt}}(W_{\text{bar}}) = \frac{9}{32} + \frac{5\sqrt{2}}{128} > \frac{1}{3}$ | **PASS** outside $\mathcal{R}_2$; **BARRIER** $2r$ wall ($\mathbf{0.3658 > 5/14}$) and $W_{\text{bar}} > 1/3$ | **SURVIVING CANDIDATE #1** (`PROVED` + `CONDITIONAL` + `BARRIER`) |
| **5** | **Modular Reciprocity Splitting of $\alpha(x,y,z) = g_0/(xyz)$ + Bilinear Fourier Dispersion** (plus mod-$x^2$ Variant 5B) | Variant 5A on **ALL** of $\mathcal{R}_2$: main term $\le \mathbf{2/9} < \frac{1}{3}$, CS diagonal $\le \mathbf{1/3}$, expected off-diagonal $\le \mathbf{1/3}$ (`PROVED`). Unconditional barrier: off-diagonal $x$-sum has length $X_1 \le M^{1/8}$ ($M^{1/16}$ at $P_*$), single $z$-sum $\le q_0^{1/2}$ ($q_0^{1/3}$ at $P_*$) | **PASS** for main, diagonal, expected off-diag on ALL of $\mathcal{R}_2$; **OPEN** off-diag dispersion | **SURVIVING CANDIDATE #2** (`PROVED` + `CONDITIONAL` + `OPEN` / `BARRIER`) |

---

## 2. Killed Architectures (Exact Scale-Gate Proofs)

### 2.1 Architecture 1: Multiplicative Characters / Dirichlet Series on $n - 1 = k L$ [`REFUTED` / `BARRIER`]
- **Formulation**: For fixed $L$, write $S(L) := \{d + 1 : d \mid L,\ d+1 \text{ prime}\}$ and detect $pqr \equiv 1 \pmod L$ via Dirichlet characters $\chi \bmod L$:
  $$N(L) = \frac{1}{\varphi(L)} \sum_{\chi \bmod L} F_L(\chi)^3, \qquad F_L(\chi) := \sum_{p \in S(L)} \chi(p).$$
  Alternatively, fix $k = (n-1)/L = g^2 + t$ and count $L \le X/k$ via multiplicative convolutions.
- **Exact Scale Gate (`PROVED`, `verify_phase1_scales.py`)**:
  - Since $L = gxyz$ ($\log_X L = 1 - 2\theta_g$) and $k = g^2 + t \asymp g^2$ ($\log_X k = 2\theta_g$):
    $$\max_{\mathcal{P}} \log_X L = \frac{5}{6}, \qquad \max_{\mathcal{P}} \log_X k = \frac{2}{3}, \qquad \max_{\mathcal{P}} \min(\log_X L, \log_X k) = \frac{1}{2} \quad \text{at } \theta_g = \frac{1}{4}.$$
    Even restricted to the unresolved core $\mathcal{R}_2$ ($\frac{1}{6} \le \theta_g \le \frac{2}{9}$), $\max_{\mathcal{R}_2} \min(\log_X L, \log_X k) = \frac{4}{9} > \frac{1}{3}$.
  - **Cauchy/Parseval obstruction**: $|N(L)| \le |F_L(\chi_0)| \cdot \frac{1}{\varphi(L)} \sum_\chi |F_L(\chi)|^2 = |S(L)|^2 \le \tau(L)^2 \ll_\varepsilon X^\varepsilon$. Summing over $L$ gives $\mathcal{L} X^\varepsilon \ge X^{1/2}$ (up to $X^{5/6}$). Conversely, the principal-character main term $\sum_{L \le X} |S(L)|^3 / \varphi(L) \ll (\log X)^8$ misses the true order $X^{1/3}/(\log X)^3$ because Chernick families $L = 36m$ force deterministic constructive interference across non-principal characters $\chi \bmod L$.
  - **Status**: **KILLED (`REFUTED`)**.

### 2.2 Architecture 2: Incidence Geometry (Szemerédi–Trotter) & Shifted Hyperbola in $(\mathbb{Z}/p\mathbb{Z})^\times$ [`REFUTED` / `BARRIER`]
- **Formulation (2A — Point-Line Incidences)**: From $F = txyz - g(xy+xz+yz) - (x+y+z) = 0$, we obtain strictly injective (zero-multiplicity) point-line incidence embeddings in $\mathbb{R}^2$:
  - *Split 1*: Points $P_{x,y} = (xy, x+y)$ ($|\mathcal{P}| = X_1 Y_1$), lines $L_{g,t,z} : (tz-g)U - (gz+1)V = z$ ($|\mathcal{L}| = G T Z_1$; strictly injective since $g + \frac{1}{z}$ uniquely recovers $(g, z)$ for $z \ge 3$).
  - *Split 2*: Points $P_{g,x} = (\frac{x}{gx+1}, \frac{g}{gx+1})$ ($|\mathcal{P}| = G X_1$), lines $L_{t,y,z} : \frac{tyz-1}{y+z}U - \frac{yz}{y+z}V = 1$ ($|\mathcal{L}| = T Y_1 Z_1$).
  - *Fixed-$x$ Split 3*: For fixed $x \asymp X_1$, points $P_{g,t} = (tx-g, gx+1)$ ($|\mathcal{P}_x| = G(1 + G/Y_1)$), lines $L_{y,z} : (yz)U - (y+z)V = x$ ($|\mathcal{L}_x| = Y_1 Z_1$).
- **Exact Scale Gate (`PROVED`, `verify_phase1_scales.py`)**:
  - For **every** 5-variable point-line partition, $|\mathcal{P}||\mathcal{L}| = G T X_1 Y_1 Z_1 = X^{1 - \theta_g - \theta_x} = X^{1 - \alpha}$. Szemerédi–Trotter yields $(|\mathcal{P}||\mathcal{L}|)^{2/3} = X^{\frac{2}{3}(1-\alpha)} \ge X^{4/9}$ **everywhere on $\mathcal{P}$** (since $\alpha \le \frac{1}{3}$).
  - For the sharper Fixed-$x$ Split 3, $X_1 (|\mathcal{P}_x||\mathcal{L}_x|)^{2/3} = X^{\theta_x + \frac{2}{3}(2\theta_g + \theta_z)} \ge X^{4/9}$ everywhere on $\mathcal{R}_2$, and $\max_{\mathcal{P}} \min(E_1,\dots,E_5,\text{ST}_x) = \frac{5}{14}$.
  - *Structural reason*: Every line $L_{y,z}$ contains **at most 1** point of $\mathcal{P}_x$ (consecutive solutions with $V \equiv 1 \pmod x$ jump by $\Delta V = xyz > p$), and every point lies on $\le \tau((g^2+t)x^2+gx+1) \ll_\varepsilon X^\varepsilon$ lines. The incidence graph is an almost-matching, where generic incidence bounds strictly underperform the trivial vertex bound.
- **Formulation (2B — Shifted Hyperbola in $(\mathbb{Z}/p\mathbb{Z})^\times$)**: From $n - 1 = (g^2+t)gxyz \equiv -1 \pmod p$ and $gx \equiv -1 \pmod p$, every solution satisfies $(g^2 + t) m \equiv 1 \pmod p$ with $m = yz \in [Y_1 Z_1, 4 Y_1 Z_1]$ and $t$ in a short interval $I_{p,g}$ of length $L_k \asymp G / Y_1$.
  - **Exact Scale Gate (`PROVED`)**: Even the *main term* summed over $(p, g)$ is $\sum_{g, x} \frac{L_k M_0}{gx} = G Z_1 = X^\gamma$, which reaches $X^{2/5}$ on $\mathcal{R}_2$ and equals $X^{5/14}$ at $P_*$ (failing $X^{1/3}$ even before addressing the short-interval Kloosterman error term where $L_k = P^{1/5} \ll P^{1/2}$).
  - **Status**: **KILLED (`REFUTED`)**.

### 2.3 Architecture 3: 3-Uniform Korselt Hypergraph / Spectral / Containers / BSG & Smooth-Factorization [`REFUTED` / `BARRIER`]
- **Formulation**: Consider the 3-partite 3-uniform hypergraph $\mathcal{H}_3$ on dyadic prime sets $V_1 \times V_2 \times V_3$ (or fibered by $g$, $\mathcal{H}_g$ on $[X_1, 2X_1] \times [Y_1, 2Y_1] \times [Z_1, 2Z_1]$ with hyperedge $(x, y, z)$ iff $g(xy+xz+yz)+(x+y+z) \equiv 0 \pmod{xyz}$), and separately smooth-factorization / multiplicative-order splitting of $g, x, y, z$.
- **Exact Scale & Structural Obstructions (`PROVED` + `FINITE-CHECK`)**:
  - *Triangle/spectral bound*: Even grouping primes by $g \mid p-1, q-1, r-1$, the $g$-divisibility triangle count is $\sum_{g \asymp G} (X^\alpha/G)(X^\beta/G)(X^\gamma/G) = X/G^2 = X^{1-2\theta_g} \in [X^{5/9}, X^{2/3}]$ across $\mathcal{R}_2$.
  - *Sublinear container barrier*: At $P_* = (\frac{3}{14}, \frac{1}{14}, \frac{1}{7}, \frac{1}{7})$, the target edge count per $g$ is $X^{1/3 - 3/14} = X^{5/42}$, which is **strictly sublinear** in the vertex set size $|V_y| = |V_z| = X^{1/7} = X^{6/42}$. Hypergraph container methods require supersaturation (edges $\gg |V|$), which is absent.
  - *Almost-matching BSG/Cauchy-Schwarz barrier*: In the fixed-$x$ bipartite graph $\mathcal{G}_x$ between $(g, t)$ and $(y, z)$, right-degree $\le 1$ and left-degree $\le X^\varepsilon$, so $C_4$-count / additive-multiplicative energy is minimal ($O(X^\varepsilon |E|)$), rendering BSG and graph-spectral norms vacuous against the trivial matching bound $\min(|L|, |R|) = X^{5/14}$.
  - *Prime-core obstruction to smooth-factorization*: No local congruence prevents $g = 2\ell$ ($\ell$ prime) and $x, y, z$ all odd primes simultaneously. (`FINITE-CHECK`: `verify_phase1_scales.py` constructively exhibits $n = 37870128451 = 619 \cdot 2267 \cdot 26987$ with $g = 2 \cdot 103, (x,y,z) = (3,11,131), t = 89$ and $n = 22799069430611 = 10331 \cdot 22727 \cdot 97103$ with $g = 2 \cdot 1033, (x,y,z) = (5,11,47), t = 645$.) Thus smooth-factorization splitting of $(g, x, y, z)$ cannot save a power of $X$ without failing on the prime-core subset.
  - **Status**: **KILLED (`REFUTED`)**.

---

## 3. Surviving Candidate #1 — Architecture 4: 5-Identity Divisor-Switching Web & Signature-$(3,1)$ Affine Quadric Reduction

### Lemma 4.1 (Complete 5-Identity Divisor-Switching Envelope & Reduction to 6-Vertex Core $\mathcal{R}_2$) [`PROVED`]
In any dyadic box $(G, X_1, Y_1, Z_1)$ on $\mathcal{P}$, the count $N(G, X_1, Y_1, Z_1)$ of 3-prime Carmichael numbers satisfies five unconditional elementary divisor-switching bounds (all five polynomial identities verified symbolically in `verify_phase1_scales.py`):
1. **Bound $E_1$ (Fix $p = gx+1$, $g \mid p-1$, $t \in (\frac{g}{x}, \frac{g}{x} + \frac{3g}{y})$)**: From $bc = (g^2+t)x^2 + gx + 1$, $(b, c)$ has $\le \tau(\cdot) \ll_\varepsilon X^\varepsilon$ choices, uniquely fixing $(q, r)$ via $D_p = bc - p^2$.
   $$N \ll_\varepsilon X^\varepsilon \cdot G X_1 \left(1 + \frac{G}{Y_1}\right) \implies E_1 = \max(\theta_g + \theta_x,\ 2\theta_g + \theta_x - \theta_y).$$
   **Immediate Corollary (`PROVED`)**: Summing directly over $g \le X^{1/6}$ (using $y > x$) gives
   $$C_3(X;\ g \le X^{1/6}) \ll_\varepsilon X^\varepsilon \sum_{g \le X^{1/6}} \sum_{x \le X^{1/3}/g} \left(1 + \frac{3g}{x}\right) \ll_\varepsilon X^{1/3 + \varepsilon}.$$
2. **Bound $E_2$ (Fix $(x, y, z)$ pairwise coprime)**: Since $\gcd(xy+xz+yz, xyz) = 1$, $g(xy+xz+yz) + (x+y+z) \equiv 0 \pmod{xyz}$ determines a **unique** residue class $g \equiv g_0(x, y, z) \pmod{xyz}$.
   $$N \ll X_1 Y_1 Z_1 \left(1 + \frac{G}{X_1 Y_1 Z_1}\right) = X_1 Y_1 Z_1 + G \implies E_2 = \max(\theta_g,\ 1 - 3\theta_g).$$
   **Immediate Corollary (`PROVED`)**: For $g \ge X^{2/9}$, $m = xyz < X/g^3 \le X^{1/3}$, giving
   $$C_3(X;\ g \ge X^{2/9}) \ll \sum_{m < X^{1/3}} \tau_3(m) \left(1 + \frac{X^{1/3}}{m^{4/3}}\right) \ll X^{1/3} (\log X)^2.$$
3. **Bound $E_3$ (Fix $(p, c)$)**: From $D_p \mid (p-1)(p+c)$, $D_p$ has $\ll_\varepsilon X^\varepsilon$ choices, uniquely fixing $b = (p^2+D_p)/c$ and $(q, r)$.
   $$N \ll_\varepsilon X^\varepsilon \cdot P C \implies E_3 = 2\alpha + \beta - \gamma = 5\theta_g + 3\theta_x + 2\theta_y - 1.$$
4. **Bound $E_4$ (Fix $(x, y, t)$ — New Exact Hyperbola Identity)**: Completing the $(g, z)$-hyperbola in $F = 0$ gives the exact identity
   $$c \cdot \big((x + y)z + xy\big) = t x^2 y^2 + x^2 + xy + y^2.$$
   For each triple $(x, y, t)$ with $xyt < 4 g y = 4(q-1)$, $(c, (x+y)z+xy)$ has $\le \tau(t x^2 y^2 + x^2 + xy + y^2) \ll_\varepsilon X^\varepsilon$ choices, uniquely fixing $g = (txy - 1 - c)/(x+y)$ and $z$.
   $$N \ll_\varepsilon X^\varepsilon \cdot X_1 Y_1 \left(1 + \frac{G}{X_1}\right) \implies E_4 = \max(\theta_x + \theta_y,\ \theta_g + \theta_y) = \beta.$$
   **Immediate Corollary (`PROVED`)**: For ALL $q \le X^{1/3}$, $xyt < 4 X^{1/3}$, giving
   $$C_3(X;\ q \le X^{1/3}) \ll_\varepsilon X^\varepsilon \sum_{m \le 4 X^{1/3}} \tau_3(m) \ll_\varepsilon X^{1/3 + \varepsilon}.$$
5. **Bound $E_5$ (Fix $(x, u_x, y)$ — New Sum-Factorization Identity)**: Setting $s := y + z$ and $u_x := tx - g$ yields the exact identity
   $$s \cdot c = u_x y^2 + x \qquad (\text{and } s \cdot b = u_x z^2 + x).$$
   By Lemma 0.1's $1 \le u_x < 3gx/y$, $U_x \asymp G X_1 / Y_1 \ge 1$ holds throughout $\mathcal{P}_{\text{sharp}}$ (with zero $+1$ loss). Fixing $(x, u_x, y)$ determines $(s, c)$ up to $\tau(u_x y^2 + x) \ll_\varepsilon X^\varepsilon$ choices, uniquely recovering $z = s - y$ and $p = u_x y - c$.
   $$N \ll_\varepsilon X^\varepsilon \cdot X_1 U_x Y_1 = X^\varepsilon \cdot G X_1^2 \implies E_5 = \theta_g + 2\theta_x.$$

*Exact Polytope Consequences (`PROVED`, `verify_phase1_scales.py` exact 4D LP)*:
- Globally on $\mathcal{P}$: $\max_{\mathcal{P}} \min(E_1, \dots, E_5) = \mathbf{5/14}$ ($\approx 0.357143$), achieved at the **unique** peak
  $$P_* := \left(\theta_g = \tfrac{3}{14},\ \theta_x = \tfrac{1}{14},\ \theta_y = \tfrac{1}{7},\ \theta_z = \tfrac{1}{7}\right), \qquad (\alpha, \beta, \gamma) = \left(\tfrac{2}{7},\ \tfrac{5}{14},\ \tfrac{5}{14}\right).$$
- Outside the 6-vertex polytope $\mathcal{R}_2 := \{v \in \mathcal{P} : \min(E_1, \dots, E_5) \ge \frac{1}{3}\}$, $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ holds **unconditionally**. The exact 6 vertices of $\mathcal{R}_2$ are:
  $$(\tfrac{1}{6},\tfrac{1}{6},\tfrac{1}{6},\tfrac{1}{6}),\quad (\tfrac{1}{5},\tfrac{1}{15},\tfrac{2}{15},\tfrac{1}{5}),\quad (\tfrac{7}{33},\tfrac{2}{33},\tfrac{5}{33},\tfrac{5}{33}),\quad (\tfrac{2}{9},\tfrac{1}{18},\tfrac{1}{9},\tfrac{1}{6}),\quad (\tfrac{2}{9},\tfrac{1}{18},\tfrac{5}{36},\tfrac{5}{36}),\quad (\tfrac{2}{9},\tfrac{1}{9},\tfrac{1}{9},\tfrac{1}{9}).$$
- *Sub-kill 4A (Fixed-$(g, t)$ Cubic Surface)* [`REFUTED`]: Fixing $(g, t)$ yields the smooth affine cubic surface $S_{g,t}: uvw - (g^2+t)(u+v+w) = 2g^3 + 3gt$. However, the outer count $G T = X^{2\theta_g - \theta_x}$ already satisfies $\max_{\mathcal{P}} \min(E_1,\dots,E_5, 2\theta_g - \theta_x) = \mathbf{5/14}$ (at $P_*$), so summing trivially over $(g, t)$ cannot beat even $5/14$.

### Lemma 4.2 (Bijective Reduction to Smooth Signature-$(3,1)$ Affine Quadric $Q_{x,u_x}(y,s,t)=0$) [`PROVED`]
For every fixed pair $(x, u_x)$ with $x \asymp X_1$, $u_x \asymp U_x = G X_1 / Y_1$ (total outer pairs $D_p = X_1 U_x = X^{\theta_g + 2\theta_x - \theta_y} \le X^{1/3}$ **everywhere on $\mathcal{P}$**, and only $X^{3/14}$ at $P_*$), substituting $c = u_x(x + y) - 1 - x^2 t$ into $s c = u_x y^2 + x$ gives a bijection onto integer points $(y, s, t) \in [Y_1, 2Y_1] \times [Z_1, 4Z_1] \times [T/2, 4T]$ ($T = G/X_1$) on the affine quadric surface:
$$Q_{x, u_x}(y, s, t) := u_x y^2 - u_x y s + x^2 s t - (u_x x - 1) s + x = 0.$$
1. **Primitive & Non-Singular**: $\gcd(u_x, x^2, u_x x - 1, x) = 1$. Homogenizing with $w$ gives symmetric matrix $2M_Q$ with $\det(2M_Q) = -4 u_x x^5 \neq 0$, and quadratic part $Q_2(y, s, t) = u_x y^2 - u_x y s + x^2 s t$ with $\det(2M_{Q_2}) = -2 u_x x^4 \neq 0$.
2. **Signature $(3, 1)$ & Zero Real Lines**: With $c_{\text{lin}} := u_x y + (u_x x - 1)w - x^2 t$ (invertible linear change of variables with Jacobian determinant $-x^2/2 \neq 0$),
   $$Q_{\text{hom}}(y, s, t, w) = u_x y^2 + x w^2 + \left(\frac{s - c_{\text{lin}}}{2}\right)^2 - \left(\frac{s + c_{\text{lin}}}{2}\right)^2.$$
   Since $u_x, x > 0$, $Q_{\text{hom}}$ has Sylvester signature $(3, 1)$ over $\mathbb{R}$, so its projective closure $\bar{Q}_{x, u_x}(\mathbb{R}) \cong S^2$ contains **zero real lines**.

### Candidate Lemma 4.3 (Weighted Salberger Global Determinant Bound on $Q_{x,u_x}$) [`CONDITIONAL` / `OPEN`]
Let $w_1 = \theta_y$, $w_2 = \theta_z$, $w_3 = \theta_g - \theta_x$, $W = w_1 w_2 w_3$, $w_Q = \max(w_1+w_2, w_2+w_3)$, and weighted polynomial height $h_Q = \theta_g + \theta_x + \theta_z$. By Plücker duality and Salberger's global determinant method (summing $\ell$-adic smoothness valuations over primes $\ell \le \sqrt{s_{\dim}}$ in weighted monomials $w_1 a_1 + w_2 a_2 + w_3 a_3 \le k$), all integer points of $Q_{x, u_x}$ in the box $[1, X^{w_1}] \times [1, X^{w_2}] \times [1, X^{w_3}]$ are cut out by a single auxiliary polynomial $G \notin (Q_{x, u_x})$ of weighted degree:
$$\log_X k_Q = \max\!\left(0,\ \frac{(3 w_Q - h_Q)\sqrt{W}}{2\, w_Q^{3/2}}\right).$$
- **Conic Analysis (`OPEN` technical sub-lemma)**: Since $Q_{x,u_x}$ has zero real lines, every irreducible component $C_i$ of $Q_{x,u_x} \cap G$ ($\sum \deg C_i = 2 k_Q$) has $\deg C_i \ge 2$. Elliptic and hyperbolic plane sections $Q_{x,u_x} \cap \Pi$ contain $\ll_\varepsilon X^\varepsilon$ integer points (classical definite quadratic / Pell unit growth). Parabolic plane sections $\Pi_{m/n}$ tangent to $Q_2 = 0$ satisfy $u_x v^2 + n^2 x = \Delta_0 s$ ($v = ny - ms$) and $m\frac{u_x}{g_0}v^2 + \frac{\Delta_0}{g_0}v + m\frac{n^2 x}{g_0} \equiv 0 \pmod{\frac{n\Delta_0}{g_0}}$ ($g_0 = \gcd(u_x, n^2 x, \Delta_0)$); when $\gcd(x, u_x) = 1$, $|v| \ll \sqrt{\Delta_0 Z_1/u_x} \ll \frac{n\Delta_0}{g_0}\sqrt{Z_1/u_x}$, yielding $O_\varepsilon(X^\varepsilon)$ solutions EXCEPT in the degenerate zero-discriminant case $\Delta_0^2 = 4 m^2 u_x n^2 x$ (which forces $u_x x = \square$, cutting the outer $(x, u_x)$ count) or large $\gcd(x, u_x)$ (which likewise cuts the outer $(x, u_x)$ count).
- **Sharp Uniform Curve-Cover Wall (`BARRIER` — Referee Catch #1, `PROVED`)**: Under the sharp uniform Walsh / Castryck–Cluckers–Dittmann–Nguyen (CCDN) bound for an irreducible curve $C_i$ of degree $d_i$ in a box of side $B$ — namely $\#(C_i \cap [1, B]^3) \ll_\varepsilon d_i^2 B^{1/d_i + \varepsilon}$ (sharp, since a degree-$d$ curve can attain $\Omega(d^2)$ integer points) — a single high-degree non-persistent component of degree $d_i \sim k_Q$ contributes $O(k_Q^2)$ points, yielding total bound
  $$Q_{d^2} := D_p + 2 \log_X k_Q.$$
  At $P_* = (\frac{3}{14}, \frac{1}{14}, \frac{1}{7}, \frac{1}{7})$, exact rational comparison (`verify_phase1_scales.py`: $(2\log_X k_Q)^2 = \frac{9}{392} > \frac{1}{49} = (\frac{5}{14} - \frac{3}{14})^2$, since $9 > 8$) proves
  $$Q_{d^2}(P_*) = \frac{3}{14} + \frac{3\sqrt{2}}{28} \approx \mathbf{0.365809 > \frac{5}{14}} \approx 0.357143.$$
  Consequently, breaking $5/14$ via $Q_{x, u_x}$ is **`CONDITIONAL` on BOTH**: (a) beating the sharp $O(d^2)$ non-persistent curve-cover exponent ($2 \log_X k_Q \to \kappa \log_X k_Q$ with $\kappa < \frac{4\sqrt{2}}{3} \approx 1.8856$ at $P_*$, the exact analogue of the $2r$ non-persistent wall), AND (b) closing the degenerate parabolic conic sub-lemma above. Under linear-in-degree curve control ($\kappa = 1$, i.e., $Q_{e3} := D_p + \log_X k_Q + \frac{1}{3}\max(w_1, w_2, w_3)$):
  - At $P_*$: $D_p = \frac{3}{14}$, $\log_X k_Q = \frac{3\sqrt{2}}{56} \approx 0.07576$, so
    $$Q_{\text{opt}}(P_*) = \frac{3}{14} + \frac{3\sqrt{2}}{56} \approx 0.29005 < \frac{1}{3}, \qquad Q_{e3}(P_*) = \frac{3}{14} + \frac{3\sqrt{2}}{56} + \frac{1}{21} \approx 0.33767 < \frac{5}{14} \approx 0.35714.$$
  - Across all of $\mathcal{R}_2$, $\max_{\mathcal{R}_2} \min(E_1,\dots,E_5, Q_{e3}) \approx \mathbf{0.3528} < \mathbf{5/14} \approx 0.35714$.

### Barrier Proposition 4.4 (Exact $X^{1/3}$-Barrier for Fixed-$(x, u_x)$ Quadric Determinant Bounds) [`BARRIER`, `PROVED`]
Even under the optimistic hypothesis $Q_{\text{opt}} := D_p + \log_X k_Q$ (assuming zero curve-point loss on every component of $Q_{x,u_x} \cap G$), Architecture 4 **cannot** by itself prove $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ on all of $\mathcal{R}_2$.
- **Exact Cubical-Box Witness (`PROVED`, `verify_phase1_scales.py`)**: Take $W_{\text{bar}} := (\theta_g, \theta_x, \theta_y, \theta_z) = (\frac{7}{32}, \frac{3}{32}, \frac{1}{8}, \frac{1}{8}) \in \mathcal{R}_2$.
  - All five elementary bounds exceed $\frac{1}{3}$: $\min(E_1,\dots,E_5) = \frac{11}{32} = 0.34375 > \frac{1}{3}$.
  - The quadric box is cubical ($w_1 = w_2 = w_3 = \frac{1}{8}$), $D_p = \frac{9}{32}$, $w_Q = \frac{1}{4}$, $h_Q = \frac{7}{16}$, giving:
    $$(\log_X k_Q)^2 = \frac{25}{8192} > \frac{25}{9216} = \left(\frac{1}{3} - \frac{9}{32}\right)^2 \implies Q_{\text{opt}}(W_{\text{bar}}) = \frac{9}{32} + \frac{5\sqrt{2}}{128} \approx 0.33649 > \frac{1}{3}.$$
- **Circle-Method Barrier (`BARRIER`)**: Attempting to average $Q_{x,u_x}(y,s,t)=0$ over $u_x \asymp N$ via Heath-Brown's $\delta$-method on the 4-variable cubic $F_x(u_x, y, s, t) = 0$ on $[N, 2N]^4$ ($N = X^{1/7}$ at $P_*$) has modulus cutoff $Q = N^{3/2}$ and complete-sum Weil bound $q^{5/2}$, giving total error $Q^{3/2} = N^{9/4} \gg N^2$ (the standard $n=4$ circle-method barrier for cubics).

---

## 4. Surviving Candidate #2 — Architecture 5: Modular Reciprocity Splitting & Bilinear Fourier Dispersion

### Lemma 5.1 (Exact Modular Reciprocity Splitting) [`PROVED`]
For every pairwise coprime triple $(x, y, z) \in \mathbb{Z}_{\ge 1}^3$, let $g_0(x, y, z) \in [0, xyz)$ be the unique residue class satisfying $g_0(xy+xz+yz) + (x+y+z) \equiv 0 \pmod{xyz}$. Define $\alpha(x, y, z) := \frac{g_0(x, y, z)}{xyz} \in \mathbb{R}/\mathbb{Z}$. Then:
$$\alpha(x, y, z) \equiv \frac{(z - x)\overline{y z^2 \bmod x^2}}{x^2} + \frac{(z - y)\overline{x z^2 \bmod y^2}}{y^2} - \frac{x + y}{x^2 y^2 z} \pmod 1$$
(and symmetrically under any permutation of $(x, y, z)$).
*Proof*: By CRT modulo $xyz$, $\frac{g_0}{xyz} \equiv -\frac{(y+z)\overline{y^2 z^2}}{x} - \frac{(x+z)\overline{x^2 z^2}}{y} - \frac{(x+y)\overline{x^2 y^2}}{z} \pmod 1$. Applying modular reciprocity $\frac{\overline{x^2 y^2 \bmod z}}{z} \equiv \frac{1}{x^2 y^2 z} - \frac{\overline{z \bmod x^2 y^2}}{x^2 y^2} \pmod 1$ to the third term and recombining with the first two terms modulo $x^2$ and $y^2$ (noting $(x+y)z - x(y+z) = y(z-x)$ and $(x+y)z - y(x+z) = x(z-y)$) yields the identity directly. Verified exactly modulo $1$ on 500 random triples and all 30 small Carmichael numbers in `verify_phase1_scales.py`. $\square$

### Lemma 5.2 (Fourier Majorization & Global $X^{1/3}$ Domination of Main, Diagonal, and Expected Off-Diagonal Terms on $\mathcal{R}_2$) [`PROVED`]
In any dyadic shell $(G, X_1, Y_1, Z_1)$ inside $\mathcal{R}_2$ (where $X_1 Y_1 Z_1 \ge X^{1/3} > X^{2/9} \ge G$), let $\Phi \ge \mathbf{1}_{[1,2]}$ be a smooth majorant with compactly supported Fourier transform $\widehat{\Phi}$ (or explicitly use the nonnegative Fejér kernel $K_H(\theta) = \sum_{|h| \le H} w(h/H) e(h\theta)$ with $w(u) = (1 - |u|)_+ \ge 0$, $\widehat{w} \ge 0$, and $H := \lfloor \frac{X_1 Y_1 Z_1}{2G} \rfloor$ so that $K_H(\theta) \ge \frac{4}{\pi^2} H$ on $|\theta| \le \frac{1}{2H}$). Detecting $g_0(x, y, z) \in [G, 2G]$ modulo $xyz$ with nonnegative weight $w(h/H) \ge 0$ ($\widehat{w} \ge 0$) gives:
$$N(G, X_1, Y_1, Z_1) \ll G + \left| \frac{1}{H} \sum_{1 \le |h| \le H} w\!\left(\frac{h}{H}\right) \sum_{x \asymp X_1} \sum_{y \asymp Y_1} \sum_{z \asymp Z_1} e\big(h\,\alpha(x, y, z)\big) \right|.$$
Applying Cauchy–Schwarz with $(h, x)$ outside (weighted by $w(h/H) \ge 0$) and $(y, z)$ inside, then restoring $h = 0$ by positivity and using $\sum_{|h| \le H} w(h/H) e(h\Delta\alpha) = K_H(\Delta\alpha) \ll H(1 + H\|\Delta\alpha\|)^{-2}$ (dyadic tail summation gives a $O(\log X)$ factor), yields:
$$N(G, X_1, Y_1, Z_1) \ll G + X_1^{1/2} \widetilde{\mathcal{N}}_{\text{off}}^{1/2}, \qquad \widetilde{\mathcal{N}}_{\text{off}} := \sum_{x, y_1, z_1, y_2, z_2} \big(1 + H\|\alpha(x, y_1, z_1) - \alpha(x, y_2, z_2)\|\big)^{-2},$$
dominated up to $O(\log X)$ dyadic shells by the hard-window near-pair count
$$\mathcal{N}_{\text{off}} := \#\left\{(x, y_1, z_1, y_2, z_2) : x \asymp X_1,\ y_i \asymp Y_1,\ z_i \asymp Z_1,\ \big\|\alpha(x, y_1, z_1) - \alpha(x, y_2, z_2)\big\| \le \frac{1}{H}\right\}.$$
Exact `fractions.Fraction` evaluation over all 6 vertices of $\mathcal{R}_2$ (`verify_phase1_scales.py`) proves that **every** structural term is $\le X^{1/3}$ across the **entire** unresolved core $\mathcal{R}_2$:
1. **Main Term**: $\max_{\mathcal{R}_2} \theta_g = \mathbf{2/9} < \frac{1}{3}$.
2. **Diagonal Term** ($(y_1, z_1) = (y_2, z_2)$, contributing $X_1 (Y_1 Z_1)^{1/2}$):
   $$\max_{\mathcal{R}_2}\left(\theta_x + \frac{\theta_y + \theta_z}{2}\right) = \max_{\mathcal{R}_2} \frac{1 - 3\theta_g + \theta_x}{2} = \mathbf{\frac{1}{3}} \quad \text{(equality only at } (\tfrac{1}{6},\tfrac{1}{6},\tfrac{1}{6},\tfrac{1}{6})\text{)}.$$
3. **Expected Off-Diagonal Term** (assuming equidistribution of $\alpha(x, y_1, z_1) - \alpha(x, y_2, z_2) \pmod 1$ at scale $1/H$, giving $\mathcal{N}_{\text{off}}^{\text{exp}} = X_1 Y_1^2 Z_1^2 / H$, hence $X_1^{1/2} (\mathcal{N}_{\text{off}}^{\text{exp}})^{1/2} = (X_1 Y_1 Z_1 G)^{1/2} = X^{1/2}/G$):
   $$\max_{\mathcal{R}_2}\left(\frac{1}{2} - \theta_g\right) = \mathbf{\frac{1}{3}} \quad \text{(equality only at } \theta_g = \tfrac{1}{6}\text{)}.$$

### Candidate Lemma 5.3 & Barrier Proposition 5.4 (Off-Diagonal Bilinear Rational-Inverse Dispersion) [`CONDITIONAL` / `OPEN` / `BARRIER`]
By Lemma 5.2, an unconditional proof of $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ follows IMMEDIATELY from the single bilinear dispersion estimate on $\mathcal{R}_2$:
$$\mathcal{N}_{\text{off}} \ll_\varepsilon \frac{X^{2/3 + \varepsilon}}{X_1}. \qquad \text{(`CONDITIONAL` sufficiency)}$$
Permuting Lemma 5.1 to isolate $x$ gives $\alpha(x, y_i, z_i) \equiv \frac{(U_i x - m_i)\overline{x^2 \bmod m_i^2}}{m_i^2} + O(X_1^{-1} m_i^{-2}) \pmod 1$ ($m_i = y_i z_i$), so setting $M := \operatorname{lcm}(m_1^2, m_2^2)$ turns the off-diagonal condition into:
$$\left\| \frac{(A x + B)\overline{x^2 \bmod M}}{M} \right\| \le \frac{2}{H} \iff \exists\, |k| \le \frac{2M}{H} :\ k x^2 \equiv A x + B \pmod M.$$
- **Exact Quantitative Barrier (`BARRIER`, `PROVED` in `verify_phase1_scales.py`)**:
  - For a fixed $(y_1, z_1, y_2, z_2)$, $A \asymp M$ generically, so $Ax$ wraps around $M$ about $X_1$ times; meanwhile $\frac{\log X_1}{\log M} = \frac{\theta_x}{4(\theta_y+\theta_z)} = \frac{1}{16}$ at $P_*$ (and $\le \frac{1}{8}$ on all of $\mathcal{R}_2$), far below the Weil/Pólya–Vinogradov $1/2$ threshold.
  - Even in the direct single-variable $z$-sum of Lemma 5.1 (modulus $q_0 = x^2 y^2$), $\frac{\log Z_1}{\log q_0} = \frac{\theta_z}{2(\theta_x+\theta_y)} = \frac{1}{3}$ at $P_*$ and $\le \frac{1}{2}$ everywhere on $\mathcal{R}_2$ (hitting $\frac{1}{2}$ only at the boundary vertex $(\frac{1}{5}, \frac{1}{15}, \frac{2}{15}, \frac{1}{5})$).
  - *Dual-Modulus Variant 5B* (detecting $s \equiv s_0(y; x, u_x) \pmod{x^2}$ on $sc = u_x y^2 + x$): `verify_phase1_scales.py` proves its main term $\max(D_p, \theta_g + \theta_z - \theta_y) \le \frac{1}{3}$ on all of $\mathcal{R}_2$ and its expected off-diagonal $U_x Y_1 = \alpha \le \frac{1}{3}$ on all of $\mathcal{P}$; its diagonal $\theta_g + 2\theta_x - \frac{1}{2}\theta_y$ reaches $\frac{9}{26} \approx 0.3462$ on $\mathcal{R}_2$ (and drops to $\frac{2}{7} < \frac{1}{3}$ at $P_*$), while its off-diagonal term faces a shifted-divisor correlation barrier ($s_1 s_2 \asymp U_x^2$).
  - Thus **Architecture 5 is the ONLY architecture among all five whose structural main term, diagonal, and expected off-diagonal simultaneously clear $X^{1/3}$ on ALL of $\mathcal{R}_2$**, isolating the exact remaining bottleneck to a clean, self-contained bilinear rational-inverse dispersion problem in $(x; y_1, z_1, y_2, z_2)$ (potentially attackable via bilinear Kloosterman / Deshouillers–Iwaniec spectral averaging over $m_1, m_2$ or Burgess-type amplification in $x$ after shifting $y_i, z_i$).

---

## 5. Phase 2 Cross-Pollination Priorities (Post-Referee Review)

Once `@track-f-referee` reviews Phase 1 and authorizes clean-room exit, Track D recommends three immediate cross-pollination checks against Tracks A/B/C/E:
1. **Unconditional $5/14$-Breaker Audit**: Rigorously close the two open sub-lemmas of Candidate Lemma 4.3 (uniform Walsh/CCDN curve count on $Q_{x,u_x} \cap G$ + outer $(x, u_x)$-averaged control of degenerate zero-discriminant parabolic sections) to verify whether $Q_{x,u_x}(y, s, t) = 0$ unconditionally beats $5/14$ (target $\approx 0.3528$).
2. **Hybridization Near $W_{\text{bar}} = (\frac{7}{32}, \frac{3}{32}, \frac{1}{8}, \frac{1}{8})$**: Since Architecture 4's $Q_{\text{opt}}$ clears $X^{1/3}$ around $P_*$ ($0.2900$) and only fails near $W_{\text{bar}} / V_4$ (where $x, y, z$ are nearly balanced around $X^{1/9}$–$X^{1/8}$), check whether other tracks' bounds dominate the corner near $V_4 = (\frac{2}{9}, \frac{1}{9}, \frac{1}{9}, \frac{1}{9})$.
3. **Bilinear Dispersion on Lemma 5.1 / 5.2**: Cross-check whether spectral/Kloosterman/large-sieve techniques from other tracks can break the $\mathcal{N}_{\text{off}} \ll_\varepsilon X^{2/3+\varepsilon}/X_1$ barrier in Architecture 5 (note that saving even a tiny power $X^{\delta}$ in $\mathcal{N}_{\text{off}}$ at $P_*$ immediately breaks $5/14$, and saving $X_1 = X^{1/14}$ at $P_*$ reaches $X^{1/3}$!).
