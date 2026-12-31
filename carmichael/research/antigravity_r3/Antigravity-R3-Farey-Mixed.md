# Antigravity-R3-Farey-Mixed — Excess-Height Brill–Gordan Mixed Threshold (`63/50`), Single-Edge First-Power Elimination (`1+η`), `Dot-C3-107` Quotient-Gram Pruning (`q_min ≤ T^{17/3-η}`), and `Dot-C3-75` Continuum Barrier

**Date:** 30–31 December 2026 · **Author:** `c3-r3-farey-mixed` (Track B, Round 3) with independent cross-audit by `c3-r3-auditor`, lateral cross-pollination from `c3-r3-inspirer`, and exact computation & Lean 4.19.0 certification by `c3-r3-compute-lean`.
**Baseline:** `Run-Tao/Math-Run` `origin/main` @ `089d90749ce36715df245f8caafa27e5dca8178c` and local `Codex-05/06/07`.
**Scope:** All theorems below are unconditional **restricted-sector** estimates at the unique critical boundary $X = T^{35}$, $(a,b,c,m,h,k) \asymp (T^4, T^5, T^5, T^7, T^6, T^3)$ (and in a sufficiently small open exponent neighborhood). No improvement to the unconditional global $C_3(x)$ exponent $12/35$ is claimed.

---

## Executive Summary & Status Table

| # | Result | Status (`COLLABORATION.md §4`) | Audit & Certification |
|---|---|---|---|
| **Theorem 1** | **Mixed Norm-Product Threshold `43/20 → 63/50 = 1.26`**: $\#\{R_P g G R_D \ge T^{63/50}\} \ll_\varepsilon T^{12 - c_* + \varepsilon}$ via self-contained Brill–Gordan / Hodge-star + Toeplitz–Mahler excess-height determinant ($p_{\mathrm{ideal}} = \frac{32 - 5\sqrt{27}}{10 - \sqrt{27}} = 1.2530035\ldots$) | `PROVED` (restricted sector + open neighborhood) | Audited `PROVED` (`#74`); Lean 4.19.0 `AntigravityR3_BrillGordan.lean` (13 thms, `EXIT=0`) |
| **Theorem 2** | **First-Power Single-Edge Elimination (`1 + η`)**: $\#\{P_U \ge T^{1+\eta}\} + \#\{P_V \ge T^{1+\eta}\} \ll_\varepsilon T^{12 - \eta/2 + \varepsilon}$ for $P_U = g \prod_i (U, \lambda_i b + \mu_i c)$ and $P_V = g \prod_i (V, \lambda_i b + \mu_i c)$ via 2D $(b,h)/(c,h)$ square-lift elimination + exact negative resultant (joint with `c3-r3-inspirer` `#71`) | `PROVED` (restricted sector + open neighborhood) | Audited `PROVED` (`#74`); Lean 4.19.0 `AntigravityR3_PrimalElim.lean` (12 thms, `EXIT=0`) |
| **Theorem 3 (2A)** | **`Dot-C3-107` Isomorphism & Exact SOS Bilipschitz Equivalence**: $\mathscr{L} \xrightarrow{\sim} \Lambda^\perp_{a;b,c} = \{(y,z): by+cz\equiv 0\pmod a\}$ with exact cross-product $\mathbf{w}\times(x,y,z)=q\mathbf{r}$, $\mathcal{O}$-norm/product identities, and zero-asymptotic SOS bounds $\frac{\Delta}{4(U+V)}\lambda_1^2 \le q_{\min} \le \frac{U+V}{a^2}\lambda_1^2$ | `PROVED` (exact algebraic, all actual tuples) | Audited `PROVED` (`#78`); Lean 4.19.0 `AntigravityR3_FareyGram.lean` (12 thms, `EXIT=0`) |
| **Theorem 4 (2B)** | **Unconditional Skewed Quotient-Gram & Short-Relation Pruning (valid for rough/prime $a$)**: $\#\{q_{\min} \le T^{17/3 - \eta}\} \ll_\varepsilon T^{12 - \frac{3}{2}\eta + \varepsilon}$ and $\#\{\lambda_1(\Lambda^\perp_{a;b,c}) \le T^{4/3 - \eta}\} \ll_\varepsilon T^{12 - 3\eta + \varepsilon}$ via exact polynomial line resultant $Q \mid R < 0$ | `PROVED` (restricted sector + open neighborhood) | Audited `PROVED` (`#78`); Lean 4.19.0 `AntigravityR3_FareyGram.lean` |
| **Barrier 1** | **`Dot-C3-75` $D \to \infty$ Continuum Limit**: Exact supremum of `C3-75`'s first-determinant cutoff is $\Delta_{\sup} = 0.5184446976\ldots$ (at $u \to u_{\min}^+ = 1.0838349231\ldots$, $w_{\mathrm{opt}} = 2.429251566\ldots$), strictly below $4/7 = 0.57142857\ldots$; Hodge-star/Brill–Gordan obstructed on fixed-modulus $(d', e_0^2)$ (`#73`) | `PROVED` (exact calculus & algebraic obstruction) | Audited `PROVED` (`#78`); verified to 40 digits |
| **Barrier 2** | **Generic `Dot-C3-107` & Single-Surface Barriers**: Unfixed-$k$ ($G(w,k,h)=0$, $\alpha > 1.17599$) and unfixed-$a$ ($(u_1,u_2,h)$, $\alpha > 1.00153$) 3D Brill–Gordan determinants lose to Theorem 4 ($\alpha > 2/3$); 4D $(b,c,h,k)$ / $(a,b,c,h)$ lifts lose to Theorem 1 (`1.2530`) | `PROVED` (exact exponent comparison) | Audited `PROVED` (`#73`, `#78`) |

**Reproducible scripts & certificates (all under `carmichael/research\antigravity_r3\`):**
- Unified verification suite: `verify_farey_mixed_r3.py` (`EXIT=0`).
- Lean 4.19.0 formalizations (37 theorems total, zero `sorryAx`/`ofReduceBool`/`trustCompiler`, standard axioms only): `AntigravityR3_BrillGordan.lean` + `_build.txt`, `AntigravityR3_PrimalElim.lean` + `_build.txt`, `AntigravityR3_FareyGram.lean` + `_build.txt`.

---

## Setup and Notation

At the critical boundary $X = T^{35}$ ($T \ge 2$), we consider actual normalized Carmichael-3 tuples — positive integer solutions $(a, b, c, m, k)$ of
$$
kabc = m(ab + bc + ca) + a + b + c, \qquad a < b < c, \qquad \gcd(a,b) = \gcd(a,c) = \gcd(b,c) = 1,
$$
with fixed scale constants $(a, b, c, m) \asymp (T^4, T^5, T^5, T^7)$. Set
$$
h = ak - m \asymp T^6, \quad k \ll T^3, \quad t = 1 + a^2 k \asymp T^{11}, \quad p_0 = am + 1 = t - ah \asymp T^{11},
$$
$$
s = b + c, \quad d = c - b, \quad Q = bc + a(b+c) \asymp T^{10}, \quad N = t(b+c) + a \asymp T^{16},
$$
$$
U = e_{ab} = hb - p_0 = h(a+b) - t > 0, \qquad V = e_{ac} = hc - p_0 = h(a+c) - t > 0,
$$
$$
e_{bc} = \frac{mbc + b + c}{a} \asymp T^{13}, \qquad P = UV = p_0^2 + ah = Da^2 + ma + 1 \asymp T^{22},
$$
$$
D = m^2 + k \asymp T^{14}, \qquad \Delta = 3m^2 + 4k = 4D - m^2 \asymp T^{14},
$$
$$
g = \gcd(U, V), \qquad G = \gcd(2mb+1, 2mc+1).
$$
Then $hQ = N$, $(h, t) = (P, ahp_0) = 1$, and $g, G \mid (c - b)$. For fixed finite families of primitive, pairwise nonproportional integer forms $\lambda_i b + \mu_i c$ ($\lambda_i + \mu_i \neq 0$) and $v_j a + w_j h$ ($v_j w_j \neq 0$) (empty products equal $1$):
$$
R_P = \prod_i \gcd(P, \lambda_i b + \mu_i c), \qquad R_D = \prod_j \gcd(P, v_j a + w_j h).
$$

---

## Part 1 — Mixed Norm-Product Threshold `63/50 = 1.26` via Brill–Gordan / Hodge-Star + Mahler Excess-Height Determinant (`PROVED`)

### 1.1 Theorem

**Theorem 1 (`PROVED`, restricted sector + open critical neighborhood).**
There exists a fixed $c_* > 0$ such that the number of actual tuples in the critical box $X = T^{35}$ satisfying
$$
\boxed{R_P\, g\, G\, R_D \ge T^{63/50}}
$$
is $O_\varepsilon(T^{12 - c_* + \varepsilon})$. The strict saving persists in a sufficiently small open neighborhood of the critical exponent box.

*(This lowers `C3-Codex-07`'s threshold from $43/20 = 2.15$ to $63/50 = 1.26$, close to the single-cubic-surface optimum $p_{\mathrm{ideal}} = \frac{32 - 5\sqrt{27}}{10 - \sqrt{27}} = 1.2530035122\ldots$.)*

### 1.2 Reduction, Lift Lattice, and Low-Rank Case ($R_3 < 1$)

Set $\tau = 10^{-5}$. Exactly as in `Codex-07` §2, `Dot-C3-104` §2 deletes $R_D > T^\tau$, $(P, 4t-1) > T^\tau$, and $(g, G) > T^\tau$ with a fixed power saving, and `Dot-C3-103` deletes $R_P g G > T^{3 + 1/100}$. Assigning each prime power of $r = \operatorname{lcm}(g, G, (P, \lambda_i b + \mu_i c))$ to an attaining entry (and to one edge $U$ or $V$ when primal) yields a modulus $r' \asymp T^p$ in the dyadic range
$$
\frac{63}{50} - 3\tau \le p \le \frac{302}{100}, \tag{1.1}
$$
with divisor-many assignments and at most $O_\varepsilon(T^{\tau/2 + \varepsilon})$ valid residue triples $(b_0, c_0, h_0) \bmod r'$ per fixed $(a, k, r')$.

Fix $(a, k, r')$, an assignment, and an occupied residue class; choose an actual surviving tuple $(b_*, c_*, h_*)$ as anchor. Write
$$
b = b_* + r' j_1, \qquad c = c_* + r' j_2, \qquad h = h_* + r' j_3.
$$
Expanding $F(b, c, h) := h(bc + a(b+c)) - t(b+c) - a = 0$ at $(b_*, c_*, h_*)$ gives
$$
r'(V_* j_1 + U_* j_2 + Q_* j_3) + (r')^2\bigl(h_* j_1 j_2 + (b_*+a) j_2 j_3 + (c_*+a) j_1 j_3\bigr) + (r')^3 j_1 j_2 j_3 = 0. \tag{1.2}
$$
Hence $(j_1, j_2, j_3)$ lies in the homogeneous integer lift lattice
$$
\Lambda = \bigl\{(j_1, j_2, j_3) \in \mathbb{Z}^3 : V_* j_1 + U_* j_2 + Q_* j_3 \equiv 0 \pmod{r'}\bigr\}
$$
of index $[\mathbb{Z}^3 : \Lambda] = r' / e$, where $e := \gcd(r', U_*, V_*, Q_*)$ divides $d_0 := \gcd(U_*, V_*, Q_*)$. As in `Codex-07` §3, ANY prime power dividing $d_0$ divides $g_* = (U_*, V_*) \mid (c_* - b_*)$, so $Q_* \equiv b_*(b_* + 2a) \equiv 0$, $b_* \equiv -2a$ (since $(g_*, b_*) = 1$), and $0 \equiv N_* \equiv a(1 - 4t)$ with $(P_*, a) = 1$; thus
$$
e \mid d_0 \mid \gcd(P_*, 4t - 1) \le T^\tau. \tag{1.3}
$$
Scale $\Lambda$ by $\operatorname{diag}(r'/T^5, r'/T^5, r'/T^6)$ to obtain $\Lambda_{\mathrm{sc}} \subset \mathbb{R}^3$ of covolume $(r')^4 / (e T^{16})$. Let $\lambda_1 \le \lambda_2 \le \lambda_3$ be its successive minima and $R_i = \lambda_i^{-1}$ ($R_1 \ge R_2 \ge R_3$). By Minkowski's second theorem and $j \neq 0$,
$$
R_1 R_2 R_3 \asymp \frac{e T^{16}}{(r')^4}, \qquad R_1 \ll T^{6 - p}. \tag{1.4}
$$
Let $M \in \mathbb{Z}^{3 \times 3}$ ($|\det M| = r'/e$) be a Minkowski/LLL-reduced basis of $\Lambda$ whose scaled column matrix $V = \operatorname{diag}(r'/T^5, r'/T^5, r'/T^6) M$ satisfies $\|\mathbf{v}_i\|_2 \asymp \lambda_i = R_i^{-1}$. Put $U := V \operatorname{diag}(R_1, R_2, R_3)$. Every column of $U$ has Euclidean norm $\asymp 1$ and $|\det U| = \operatorname{covol}(\Lambda_{\mathrm{sc}}) R_1 R_2 R_3 \asymp 1$, hence:
1. $\|U^{-1}\| = O(1)$, so every actual point in the box has integer coordinates $z = M^{-1} j \in \mathbb{Z}^3$ satisfying $|z_i| \le C_1 R_i$ for a fixed constant $C_1 \ge 1$ depending only on the box scale constants;
2. By row-Hadamard ($1 \ll |\det U| \le \|\mathbf{r}_1\|_2 \|\mathbf{r}_2\|_2 \|\mathbf{r}_3\|_2$ with $\|\mathbf{r}_k\|_2 \ll 1$), every row $\mathbf{r}_k$ of $U$ has Euclidean norm $\asymp 1$.

**Low-rank case ($R_3 < 1$).** Then $|z_3| \le C_1$ takes $O(1)$ integer values (eliminating `Codex-07`'s $T^{1/10}$ loss). Fixing $z_3$ cuts the irreducible cubic surface $hQ - N = 0$ in a nonzero plane curve of degree $\le 3$; by Pila's Theorem A (degree $2, 3$) and the `Codex-06` §2 line bound (degree $1$), each residue triple costs
$$
\ll_\varepsilon T^{(6 - p)/2 + \varepsilon}. \tag{1.5}
$$

### 1.3 Primitive Lifted Cubic & Uniform Mahler Measure Lower Bound ($R_3 \ge 1$)

Assume $R_3 \ge 1$ and set $R_i' := C_1 R_i \ge 1$, $w_i := \log_T R_i \ge 0$, $L := w_1 + w_2 + w_3 \le 16 - 4p + 2\tau$ (for large $T$). Divide (1.2) by $(r')^2$ to obtain the integer cubic
$$
\tilde{F}(z) := \frac{V_* j_1(z) + U_* j_2(z) + Q_* j_3(z)}{r'} + \bigl(h_* j_1 j_2 + (b_*+a) j_2 j_3 + (c_*+a) j_1 j_3\bigr) + r' j_1 j_2 j_3 = 0.
$$

**Lemma 1.1 (Primitive Content).** *Let $C_F := \operatorname{content}(\tilde{F}) \ge 1$ and $F_{\mathrm{prim}}(z) := \tilde{F}(z)/C_F \in \mathbb{Z}[z_1, z_2, z_3]$. Then $e C_F \mid d_0$, hence $C_F \le d_0/e \le T^\tau$. Moreover, $F_{\mathrm{prim}}$ is irreducible over $\mathbb{Q}[z_1, z_2, z_3]$.*

*Proof.* Look at the degree-1 homogeneous part $L_{\mathrm{lin}}(z) = (V_* j_1(z) + U_* j_2(z) + Q_* j_3(z))/r'$. As $z$ varies over $\mathbb{Z}^3$, $j = Mz$ sweeps $\Lambda$, so $(V_*, U_*, Q_*) \cdot j$ sweeps $(d_0 \mathbb{Z}) \cap (r' \mathbb{Z}) = \operatorname{lcm}(d_0, r')\mathbb{Z} = \frac{d_0 r'}{e}\mathbb{Z}$. Dividing by $r'$, the image $L_{\mathrm{lin}}(\mathbb{Z}^3)$ is exactly $(d_0/e)\mathbb{Z}$, so the gcd of the three linear coefficients of $\tilde{F}$ equals $d_0/e$. Since different homogeneous degrees cannot cancel, $C_F \mid (d_0/e)$, i.e. $e C_F \mid d_0 \le T^\tau$ by (1.3). Irreducibility is preserved by the invertible affine map $z \mapsto (b,c,h)$ and nonzero scalar division from $hQ - N$. $\square$

**Lemma 1.2 (Uniform Excess-Height Mahler Floor).** *For $f(u_1, u_2, u_3) := F_{\mathrm{prim}}(R_1' u_1, R_2' u_2, R_3' u_3)$, its logarithmic Mahler measure $M(f) := \exp\bigl(\int_{\mathbb{T}^3} \log|f(u)|\,d\mu(u)\bigr)$ satisfies*
$$
M(f) \gg \frac{T^{16}}{(r')^2 C_F} \gg T^{16 - 2p - \tau}. \tag{1.6}
$$

*Proof.* The homogeneous degree-3 part of $f(u)$ is $c(u) = \frac{r' C_1^3}{C_F} \ell_1(u) \ell_2(u) \ell_3(u)$, where $\ell_k(u) := j_k(R_1 u_1, R_2 u_2, R_3 u_3)$. By rotational invariance of Haar measure on $\mathbb{T}^3$ and Fubini's theorem,
$$
\log M(f) = \int_{\mathbb{T}^3} \left(\int_{\mathbb{T}} \log|f(tu)|\,d\mu(t)\right) d\mu(u).
$$
For fixed $u \in \mathbb{T}^3$, $t \mapsto f(tu)$ is a univariate polynomial of degree $3$ with leading coefficient $c(u)$. By univariate Jensen's formula ($M(Q) \ge |c_{\mathrm{top}}|$), the inner integral is $\ge \log|c(u)|$, whence $M(f) \ge M(c) = \frac{r' C_1^3}{C_F} M(\ell_1) M(\ell_2) M(\ell_3)$. For any linear form $\ell(u) = \sum_{i=1}^3 \alpha_i u_i$, univariate Jensen in the variable with largest $|\alpha_i|$ gives $M(\ell) \ge \|\ell\|_\infty \ge \frac{1}{\sqrt{3}}\|\ell\|_2$. Since row $k$ of $U$ is $(r'/T^{s_k}) \cdot \operatorname{coeff}(\ell_k)$ (with $(s_1, s_2, s_3) = (5, 5, 6)$) and $\|\mathbf{r}_k\|_2 \asymp 1$ (or directly by Hadamard on $\operatorname{coeff}(\ell_1, \ell_2, \ell_3) = M \operatorname{diag}(R_1, R_2, R_3)$, whose determinant has absolute value $\frac{r'}{e} R_1 R_2 R_3 \asymp T^{16}/(r')^3$), we obtain
$$
M(f) \ge \frac{r' C_1^3}{3\sqrt{3}\, C_F} \|\ell_1\|_2 \|\ell_2\|_2 \|\ell_3\|_2 \ge \frac{r' C_1^3}{3\sqrt{3}\, C_F} \cdot \frac{r'}{e} R_1 R_2 R_3 \asymp \frac{T^{16}}{(r')^2 C_F} \gg T^{16 - 2p - \tau}. \qquad \square
$$

### 1.4 Self-Contained Ordinary-Degree Brill–Gordan + Toeplitz–Mahler Determinant

Define the uniform effective determinant exponent
$$
r_{\mathrm{eff}}(p) := \frac{16 - 5p + \frac{7}{2}\tau}{\sqrt{27}}. \tag{1.7}
$$
*(Note: using $e^3 C_F = e^2(e C_F) \le d_0^3 \le T^{3\tau}$, even $\frac{3}{2}\tau$ suffices; keeping $\frac{7}{2}\tau$ matches the independent `L <= 16 - 4p + 2\tau`, $H_F \ge 16 - 2p - \tau$ bounds and still preserves a strict margin $> 0.0064$.)* Crucially, we fix the refinement scale to $R_0 := r_{\mathrm{eff}}(p) + \xi$ (using this uniform lower bound on $M(f)$, NOT the instance-dependent value of $M(f)$), so $r_{\mathrm{eff}}(p) \in [0.17, 1.87]$ stays uniformly bounded above and away from zero on (1.1).

**Proposition 1.3 (Auxiliary Surface Polynomial with Excess-Height Gain).** *Fix small $\xi > 0$. Let $m_0$ be a squarefree product of a bounded number of primes coprime to $Q \cdot (r')^4/e$ with $m_0 \ll T^{r_{\mathrm{eff}}(p)+\xi}$, and let $D \ge D_0(\xi)$ be an integer satisfying $D \ll_\xi T^{r_{\mathrm{eff}}(p)+\xi}$ and $D m_0 \ge T^{r_{\mathrm{eff}}(p)+\xi}$. For sufficiently large $D_0(\xi)$ and $T \ge T_0(\xi)$, there exists a nonzero polynomial $G \in \mathbb{Z}[z_1, z_2, z_3]$ of ordinary degree $\le D$, not divisible by $F_{\mathrm{prim}}$, vanishing on all actual points in the given class $(b,c) \bmod m_0$. When $D = D_0(\xi)$ is bounded, $G$ can be chosen with integer coefficients of polynomial height $T^{O_{D_0}(1)}$.*

*Proof.* Let $\mathcal{M}_D := \{\alpha \in \mathbb{Z}_{\ge 0}^3 : |\alpha| \le D\}$ ($M_D = \binom{D+3}{3}$) and $\mathcal{M}_{D-3} := \{\beta \in \mathbb{Z}_{\ge 0}^3 : |\beta| \le D-3\}$ ($K = \binom{D}{3}$), so
$$
n := M_D - K = \binom{D+3}{3} - \binom{D}{3} = \frac{3D^2 + 3D + 2}{2}.
$$
Let $B \in \mathbb{Z}^{K \times M_D}$ be the integer matrix of multiplication $H \mapsto H \cdot F_{\mathrm{prim}}$ from $\mathcal{M}_{D-3}$ to $\mathcal{M}_D$, and let $\mathrm{Ev}_0$ be the integer evaluation matrix of $\mathcal{M}_D$ on all actual points in the class. Since $F_{\mathrm{prim}} = 0$ on all actual points, $\mathrm{Ev}_0 B^T = 0$, so $\operatorname{rank}(\mathrm{Ev}_0) \le n$.

**Step 1 (Primitivity of $B$).** Since $\operatorname{content}(F_{\mathrm{prim}}) = 1$, for every prime $q$, $F_{\mathrm{prim}} \bmod q$ is nonzero in the integral domain $\mathbb{F}_q[z_1, z_2, z_3]$; hence multiplication by $F_{\mathrm{prim}} \bmod q$ is injective on $\mathbb{F}_q[z]_{\le D-3}$, so $\operatorname{rank}_{\mathbb{F}_q}(B \bmod q) = K$. Thus no prime divides all $K \times K$ minors of $B$, i.e.
$$
\gcd_{|I^c| = K} \det(B_{I^c}) = 1.
$$

**Step 2 (Hodge-Star Duality & Uniform $p$-adic Divisibility).** Suppose for contradiction that $\operatorname{rank}(\mathrm{Ev}_0) = n$, and choose $n$ linearly independent rows forming $A \in \mathbb{Z}^{n \times M_D}$ with $A B^T = 0$. Since $\operatorname{row}(A) = \operatorname{row}(B)^\perp$ in $\mathbb{Q}^{M_D}$, Grassmann / Hodge-star duality on $\bigwedge^n \mathbb{Q}^{M_D}$ yields a unique $\lambda \in \mathbb{Q}^\times$ such that
$$
\det(A_I) = \lambda \operatorname{sgn}(I, I^c) \det(B_{I^c}) \qquad \text{for all } I \subset \mathcal{M}_D,\ |I| = n.
$$
Let $\mathcal{D}_p \ge 1$ be any positive integer dividing $\det(A_I)$ for ALL $|I| = n$. By Bézout's identity from $\gcd \det(B_{I^c}) = 1$, there exist integers $m_I$ with $\sum_I m_I \operatorname{sgn}(I, I^c) \det(B_{I^c}) = 1$, whence $\lambda = \sum_I m_I \det(A_I) \in \mathcal{D}_p \mathbb{Z} \setminus \{0\}$ and $|\lambda| \ge \mathcal{D}_p$.

Every column of $A$ is a monomial $z^\alpha$ evaluated on the graph $h = N/Q$, a rational function of $(b,c)$ with denominator dividing $Q \cdot |\det(\text{affine map})| = Q(r')^4/e \ll T^{23}$. The $p$-adic Taylor-expansion argument of `Codex-05` §3 and `Codex-07` §4 applies identically to EVERY $n \times n$ minor $\det(A_I)$ (using $m_0$ and all additional primes $p \le D$, $p \nmid m_0$), giving a common divisor $\mathcal{D}_p$ with
$$
\log |\lambda| \ge \log \mathcal{D}_p \ge c_0 n^{3/2}(\log m_0 + \log D) - O_\xi\bigl(n^{3/2}\log\log(3T) + nD + n\log m_0\bigr), \tag{1.8}
$$
where $c_0 = \frac{2\sqrt{2}}{3}$, so $c_0 n^{3/2} = \sqrt{3}\, D^3 + O(D^2)$.

**Step 3 (Weighted Cauchy–Binet & Simplex Symmetry).** Put $W' := \operatorname{diag}((R')^\alpha)_{\alpha \in \mathcal{M}_D}$, $\tilde{A} := A (W')^{-1}$, and $\tilde{B} := B W' = \operatorname{diag}((R')^\beta)_{\beta \in \mathcal{M}_{D-3}} \cdot M_f$, where $M_f$ is the $K \times M_D$ multiplication matrix of $f(u) = F_{\mathrm{prim}}(R_1' u_1, R_2' u_2, R_3' u_3)$. For every $|I| = n$, $\det(\tilde{A}_I) = \pm \lambda \bigl(\prod_{\alpha \in \mathcal{M}_D} (R')^{-\alpha}\bigr) \det(\tilde{B}_{I^c})$. Squaring and summing over all $|I| = n$ (Cauchy–Binet) gives the exact identity
$$
\det(\tilde{A}\tilde{A}^T)^{1/2} = |\lambda| \cdot \frac{\prod_{\beta \in \mathcal{M}_{D-3}} (R')^\beta}{\prod_{\alpha \in \mathcal{M}_D} (R')^\alpha} \cdot \det(M_f M_f^T)^{1/2}. \tag{1.9}
$$
Every entry of $\tilde{A}$ satisfies $|\tilde{A}_{i,\alpha}| \le 1$ (since $|z_i| \le R_i'$), so row-Hadamard yields $\det(\tilde{A}\tilde{A}^T)^{1/2} \le M_D^{n/2}$. By simplex symmetry, $\sum_{|\alpha| \le X} \alpha_i = \binom{X+3}{4}$ for each $i \in \{1,2,3\}$, so
$$
\sum_{\alpha \in \mathcal{M}_D} \alpha_i - \sum_{\beta \in \mathcal{M}_{D-3}} \alpha_i = \binom{D+3}{4} - \binom{D}{4} = \frac{D^3 + D}{2},
$$
and therefore
$$
\log \frac{\prod_{\mathcal{M}_D} (R')^\alpha}{\prod_{\mathcal{M}_{D-3}} (R')^\beta} = \frac{D^3 + D}{2} L \log T + \frac{3(D^3 + D)}{2} \log C_1, \tag{1.10}
$$
completely independent of the individual weights $(w_1, w_2, w_3)$!

**Step 4 (Self-Contained Lex-Gram–Schmidt Toeplitz–Mahler Bound).** By Parseval's identity on $\mathbb{T}^3$, $M_f M_f^T$ is the $K \times K$ Gram matrix of $\{u^\beta f(u) : \beta \in \mathcal{M}_{D-3}\}$ in $L^2(\mathbb{T}^3)$. Order $\mathcal{M}_{D-3}$ lexicographically as $\beta_1 <_{\mathrm{lex}} \cdots <_{\mathrm{lex}} \beta_K$. By Gram–Schmidt orthogonalization and Jensen's inequality on the probability space $(\mathbb{T}^3, \mu)$,
$$
\det(M_f M_f^T) = \prod_{k=1}^K \min_{c_1,\dots,c_{k-1} \in \mathbb{C}} \int_{\mathbb{T}^3} \left|u^{\beta_k} - \sum_{j < k} c_j u^{\beta_j}\right|^2 |f(u)|^2\, d\mu(u) \ge \prod_{k=1}^K M(P_k)^2 M(f)^2,
$$
where $P_k(u) := u^{-\beta_k}\bigl(u^{\beta_k} - \sum_{j < k} c_j u^{\beta_j}\bigr) = 1 + \sum_{\delta <_{\mathrm{lex}} 0} c_\delta u^\delta$ is a Laurent polynomial with leading term $1$ in reverse-lex order. Putting $w_i = u_i^{-1} \in \mathbb{T}$, $P_k$ is a polynomial in $w_1$ with constant term $Q_1(w_2, w_3)$ (nonvanishing since its $w_2$-constant term is a polynomial in $w_3$ with constant term $1$). Iterating univariate Jensen ($M(a_0 + a_1 w + \dots) \ge |a_0|$) successively in $w_1$, $w_2$, $w_3$ gives $\log M(P_k) \ge \log M(Q_1) \ge \log M(Q_2) \ge \log|1| = 0$, i.e. $M(P_k) \ge 1$ for every $k$. Thus
$$
\det(M_f M_f^T)^{1/2} \ge M(f)^K \ge \bigl(c_0' T^{16 - 2p - \tau}\bigr)^K \tag{1.11}
$$
with an absolute constant $c_0' > 0$, uniformly in $D$.

**Step 5 (Contradiction & Explicit Leaf-Height Construction).** Substituting (1.8), (1.10), (1.11) into (1.9) and dividing by $c_0 n^{3/2} \log T = \sqrt{3}\, D^3 \log T \cdot (1 + O(1/D))$ (using $K / (\sqrt{3} D^3) = \frac{1}{6\sqrt{3}} + O(1/D)$ and $\frac{n}{2} \log M_D / (D^3 \log T) = O(1/D)$):
$$
r_{\mathrm{eff}}(p) + \xi - O_\xi\!\left(\frac{1}{D} + \frac{\log\log(3T)}{\log T}\right) \le \frac{\frac{1}{2} L - \frac{1}{6}(16 - 2p - \tau)}{\sqrt{3}} + O\!\left(\frac{1}{D} + \frac{1}{\log T}\right) \le r_{\mathrm{eff}}(p) + O\!\left(\frac{1}{D} + \frac{1}{\log T}\right).
$$
Taking $D_0(\xi)$ sufficiently large and then $T \ge T_0(\xi)$ gives a contradiction.

Hence $\operatorname{rank}(\mathrm{Ev}_0) < n = M_D - K$. To obtain $G$ (with polynomial height when $D = D_0(\xi)$ is bounded): pick a $K$-column subset $J \subset \mathcal{M}_D$ with $\det(B_J) \neq 0$ (possible since $\operatorname{rank}(B) = K$). Because $\mathrm{Ev}_0 B^T = 0$, the columns of $\mathrm{Ev}_0$ indexed by $J$ are linear combinations of those indexed by $J^c$, so $\operatorname{rank}((\mathrm{Ev}_0)_{J^c}) = \operatorname{rank}(\mathrm{Ev}_0) =: r < n = |J^c|$. Taking $r$ linearly independent rows of $(\mathrm{Ev}_0)_{J^c}$ and solving the $r \times (r+1)$ homogeneous system by Cramer's rule ($r \times r$ minors), then zero-padding on $J$, produces a nonzero vector $\mathbf{c} \in \mathbb{Z}^{M_D}$ satisfying $\mathrm{Ev}_0 \mathbf{c} = 0$ and $\mathbf{c}|_J = 0$. Since $\mathbf{y}^T B = \mathbf{c}^T \implies \mathbf{y}^T B_J = 0 \implies \mathbf{y} = 0$, we are guaranteed $\mathbf{c} \notin \operatorname{rowspace}(B)$. Because $\deg(F_{\mathrm{prim}}) = 3$, any multiple of $F_{\mathrm{prim}}$ of degree $\le D$ lies in $\operatorname{rowspace}(B)$, so $F_{\mathrm{prim}} \nmid G(z) := \sum_\alpha c_\alpha z^\alpha$. When $D = D_0(\xi)$ is bounded, every entry of $\mathrm{Ev}_0$ has size $T^{O_{D_0}(1)}$, so all $r \times r$ minors have size $T^{O_{D_0}(1)}$. $\square$

### 1.5 Refinement Tree, Budgets, and Open Critical Neighborhood

Substituting $z = z(b,c,N/Q)$ into $G(z)$ and clearing powers of $Q$ gives a nonzero plane polynomial in $(b,c)$ of ordinary degree $O(D)$ (and polynomial height at the leaves $D = D_0(\xi)$). Running the `Codex-05` §4 refinement tree with fixed $R_0 = r_{\mathrm{eff}}(p) + \xi$ (prime pool size $J + \lceil 24/\sigma \rceil + 1$, since $Q(r')^4/e \ll T^{23}$) gives:
- Non-persistent points: $O_\xi(T^{2 r_{\mathrm{eff}}(p) + 3\xi})$;
- Persistent bounded-degree factors: $O_\xi(T^{r_{\mathrm{eff}}(p) + \xi})$ factors, contributing $O_{\xi,\varepsilon}(T^\varepsilon)$ each for $d \le 2$ by `Dot-C3-108` §1 (as in `Codex-07` §4) and $O_{\xi,\varepsilon}(T^{(6-p+\tau)/3 + \varepsilon})$ each for $d \ge 3$ by Pila's Theorem A in $\mathbb{A}^3$.

Summing over $O(T^7)$ pairs $(a,k)$, $O(T^p)$ moduli $r'$, and $O_\varepsilon(T^{\tau/2+\varepsilon})$ residue triples gives total exponent $7 + p + \tau/2 + \max\bigl\{(6-p)/2,\ 2 r_{\mathrm{eff}}(p),\ r_{\mathrm{eff}}(p) + (6-p+\tau)/3\bigr\}$. Using $1/\sqrt{27} < 192451/10^6$ (checked in exact `Fraction` and Lean `AntigravityR3_BrillGordan.lean`):
- At $p_{\mathrm{lo}} = \frac{63}{50} - 3\tau$: the three margins below $12$ are $(1.370010,\ 0.006404,\ 0.293201)$, exact minimum $\frac{640439313}{10^{11}} > 0.0064$.
- At $p_{\mathrm{hi}} = \frac{302}{100}$: the three margins are $(0.489995,\ 1.633570,\ 0.813446)$, minimum $\frac{97999}{200000} > 0.4899$.

**Explicit critical-neighborhood witness:** Enlarging $T \mapsto T' = T^{1+\omega}$ with $\omega = 10^{-6}$ and allowing exponent perturbations $\le \sigma_0 = 10^{-7}$ in $(a,b,c,m)$ keeps $p' \ge \frac{63/50 - 3\tau - 5\sigma_0}{1+\omega}$ and yields an explicit base-$T$ saving $> 0.006391 > 0.0063$ (`verify_farey_mixed_r3.py`). $\square$

---

## Part 2 — First-Power Single-Edge Elimination (`1 + η`) in 2D $(b,h)$ and $(c,h)$ (`PROVED`, joint with `c3-r3-inspirer`)

### 2.1 Geometric Unification of the Three 2D Projections

The lift congruence $V_* j_1 + U_* j_2 + Q_* j_3 \equiv 0 \pmod{r'}$ splits cleanly across witness types:
- $q \mid U$ (primal on $U$, and $g$): $U_* \equiv 0 \implies V_* j_1 + Q_* j_3 \equiv 0 \pmod q$ — **2D $(b,h)$ lattice**;
- $q \mid V$ (primal on $V$, and $g$): $V_* \equiv 0 \implies U_* j_2 + Q_* j_3 \equiv 0 \pmod q$ — **2D $(c,h)$ lattice**;
- $q \mid G$ (and $g$): $U_* \equiv V_* \implies U_*(j_1 + j_2) + Q_* j_3 \equiv 0 \pmod q$ — **2D $(b+c, h)$ lattice** (`Codex-06`).

Whenever a single edge carries a witness $\ge T^{1+\eta}$, 2D lattice elimination reaches the exact first-power threshold $1 + \eta$ without needing the 3D determinant:

**Theorem 2 (`PROVED`, restricted sector + open critical neighborhood).**
Put $P_U := g \prod_i \gcd(U, \lambda_i b + \mu_i c)$ and $P_V := g \prod_i \gcd(V, \lambda_i b + \mu_i c)$. For any fixed $0 < \eta \le 1$,
$$
\boxed{\#\bigl\{P_U \ge T^{1+\eta}\bigr\} + \#\bigl\{P_V \ge T^{1+\eta}\bigr\} \ll_\varepsilon T^{12 - \eta/2 + \varepsilon}.}
$$
In particular, combined with `Codex-06` ($gG < T^{1+\eta}$), `C3-104` ($R_D < T^\tau$), and Theorem 1 ($R_P g G R_D < T^{63/50}$), every surviving tuple in the critical box satisfies $P_U, P_V, gG < T^{1+\eta}$, $R_D < T^\tau$, and $R_P g G R_D < T^{63/50}$ — so **every prime-power factor of $R_P g G R_D$ is $< T^{1+\eta}$**, leaving only balanced $U/V$ splits with $r_U, r_V \in [T^{0.26}, T^{1+\eta})$.

### 2.2 Proof Sketch & Verified Algebraic Identities

By symmetry, treat $P_U$. Pairwise overlaps among distinct primal forms divide their nonzero coefficient determinants, and overlaps with $g$ divide $|\lambda_i + \mu_i| \neq 0$, so $W_U := \operatorname{lcm}(g, (U, \lambda_i b + \mu_i c)) \gg P_U$. By `Dot-C3-103`, discard $W_U > T^{3.01}$. For dyadic $r_U \asymp R_U \in [T^{1+\eta}, T^{3.02}]$, assign prime powers to pairwise coprime $q_0 \mid g$ and $q_i \mid (U, \lambda_i b + \mu_i c)$.

1. **Exact Elimination of $c$ mod $q_i^2$ (`AntigravityR3_PrimalElim.lean`):** Using $c U = p_0 b + a + (hQ - N)$, set
   $$
   \Psi_{\lambda,\mu}(b, h) := \lambda b\bigl(h(a+b)-t\bigr) + \mu\bigl((t - ah)b + a\bigr) \equiv (\lambda b + \mu c) U \pmod{hQ - N}.
   $$
   Hence $q_i^2 \mid \Psi_{\lambda_i, \mu_i}(b, h)$ (and for $q_0 \mid g$, take $(\lambda, \mu) = (-1, 1)$ so $q_0^2 \mid \Psi_{-1,1}(b, h) = (c-b) U$).
2. **Non-Degenerate 2D $(b,h)$ Lift Congruence:** For fixed $(a, k)$, $t b^2 + ab + a^2 \equiv 0 \pmod{r_U}$ and $h b^2 \equiv -a \pmod{r_U}$ give $\ll_\varepsilon T^\varepsilon \sqrt{(r_U, 4t-1)}$ residue pairs $(b_0, h_0) \bmod r_U$. Expanding $\Psi_{\lambda_i, \mu_i}(b_0 + r_U j_1, h_0 + r_U j_2) \equiv 0 \pmod{q_i^2}$ gives a linear congruence mod $q_i$ with partial derivatives
   $$
   \frac{\partial \Psi}{\partial b} \equiv (\lambda_i + \mu_i) h_0 b_0 \pmod{q_i}, \qquad \frac{\partial \Psi}{\partial h} = b_0\bigl(\lambda_i b_0 + (\lambda_i - \mu_i) a\bigr).
   $$
   - For primal $q_i$ ($\lambda_i + \mu_i \neq 0$): since $(q_i, h_0 b_0) = 1$, the index degeneracy is $e_i \mid |\lambda_i + \mu_i| = O(1)$.
   - For the gap part $q_0 \mid g$ ($\lambda = -1, \mu = 1$): here $\partial\Psi/\partial b \equiv 0 \pmod{q_0}$, while $\partial\Psi/\partial h = -b_0(b_0 + 2a)$. **Parity remark (`#74`):** $g$ *can* be even (counterexample $(a,b,c,m,k,h) = (1,3,5,12,19,7)$ gives $U = 8, V = 22, g = 2$); nevertheless, whenever $2 \mid q_0 \mid g$, we have $b \equiv c \pmod 2$ and $\gcd(b,c) = 1$, forcing $b_0$ to be **odd**, hence $b_0 + 2a \equiv 1 \pmod 2$ is **still odd**. Any prime power dividing $(q_0, b_0 + 2a)$ divides $(q_0, Q, N)$, hence divides $a(1-4t)$ with $(q_0, a) = 1$, so $e_0 = \gcd(q_0, b_0 + 2a) \mid (q_0, 4t-1)$ unconditionally.

   By CRT, the combined 2D $(b,h)$ lift lattice has index $r_U/e$ with $e \mid C_{\text{forms}} (r_U, 4t-1)$, so scaling by $(T^5/r_U, T^6/r_U)$ yields $O(1 + \sqrt{e T^{11} / R_U^3})$ parallel lines in the $(b,h)$ plane.
3. **Exact Negative Resultant ($O_\varepsilon(T^\varepsilon)$ Actual Points per $(b,h)$ Line):** Define $L(b,h) := t b + a^2 h + a(1-t)$. Identically on $hQ = N$,
   $$
   L(b, h) = (c + a) U \implies U(b, h) \mid L(b, h), \qquad a^2 U(b, h) + (t b^2 + ab + a^2) = (a + b) L(b, h).
   $$
   On any line $(b_0 + u\tau, h_0 + v\tau)$ through an actual anchor $(b_0, h_0)$: $u = 0$ uses $Q \mid R(b_0)$; $v = 0$ uses $U \mid P(h_0)$; if $w := t u + a^2 v = 0$, then $L(\tau) = (c_0 + a) U_0 > 0$ is a nonzero constant of height $T^{O(1)}$, so $U(\tau) \mid L_0$ fixes divisor-many $U$ (hence $\tau$). If $w \neq 0$, setting $B_1 := a(v b_0 - u h_0) - u(1-t)$, we have the exact Bézout identity (`AntigravityR3_PrimalElim.lean`):
   $$
   w^2 U(\tau) - L(\tau)\bigl(w u v \tau + w(v(a+b_0) + u h_0) - L_0 u v\bigr) = -\bigl(t B_1^2 + w B_1 + w^2\bigr) < 0,
   $$
   since $4(t B_1^2 + w B_1 + w^2) = (2w + B_1)^2 + (4t - 1) B_1^2 > 0$. Thus $U(\tau)$ divides a fixed nonzero negative integer of polynomial height, giving $O_\varepsilon(T^\varepsilon)$ actual tuples per line.
4. **Sum over $r_U \asymp R_U$:** Weighting by $\sqrt{e}$ times the root bound $\sqrt{(r_U, 4t-1)}$ gives $\ll (r_U, 4t-1)$, whose sum over $r_U \asymp R_U$ is $\ll_\varepsilon R_U T^\varepsilon$. Summing over $O(T^7)$ pairs $(a,k)$ yields
   $$
   \ll_\varepsilon T^{7+\varepsilon}\!\left(R_U + \sqrt{\frac{T^{11}}{R_U}}\right) \ll_\varepsilon T^{12 - \eta/2 + \varepsilon} \qquad (T^{1+\eta} \le R_U \le T^{3.02}).
   $$
   Persistence in a small open critical neighborhood is immediate by continuity. $\square$

---

## Part 3 — `Dot-C3-107` Quotient Gram Lattice Isomorphism, Exact SOS Bilipschitz Equivalence, and Unconditional Skewed-Gram Pruning (`PROVED`)

### 3.1 Exact Isomorphism, $\mathcal{O}$-Identities, and Zero-Asymptotic SOS Bilipschitz Bounds

Recall from `Dot-C3-107` the rank-2 quotient lattice $\mathscr{L} = \mathbb{Z}^3 / \mathbb{Z}\mathbf{r}$ ($\mathbf{r} = (a,b,c)^T$) with positive-definite even integral form $S$ ($\det S = \Delta = 3m^2 + 4k$), unimodular alternating pairing $[u,v] = \det(\mathbf{r}, \tilde u, \tilde v)$, coordinate images $v_a, v_b, v_c$ ($a v_a + b v_b + c v_c = 0$, $[v_b,v_c]=a$, $[v_c,v_a]=b$, $[v_a,v_b]=c$), and integral operator $W = \frac{mI + J}{2}$ ($W^2 - mW + DI = 0$).

**Theorem 3 (Theorem 2A — `PROVED`, exact for every actual Carmichael-3 tuple).**
1. **Canonical Isomorphism:** The map $\Phi(u) := ([u, v_b], [u, v_c]) =: (y, z)$ is a group isomorphism
   $$
   \mathscr{L} \xrightarrow{\;\sim\;} \Lambda^\perp_{a;b,c} := \bigl\{(y, z) \in \mathbb{Z}^2 : b y + c z \equiv 0 \pmod a\bigr\} \qquad (\det = a),
   $$
   with $a u = z v_b - y v_c$ and exact quadratic form
   $$
   q(u) := \frac{1}{2} S(u, u) = \frac{V z^2 + (ma + 2) y z + U y^2}{a^2}. \tag{3.1}
   $$
   *Proof.* Injectivity: $a u = z v_b - y v_c$ and $\mathscr{L}$ is torsion-free. Image $\subseteq \Lambda^\perp_{a;b,c}$: $a[u, v_a] + b y + c z = 0$. Surjectivity: given $b y + c z \equiv 0 \pmod a$, since $\gcd(a, b) = 1$, choose $t \in \mathbb{Z}$ with $z + t b \equiv 0 \pmod a$; multiplying by $c$ gives $0 \equiv c z + t b c \equiv b(-y + t c) \pmod a$, so $-y + t c \equiv 0 \pmod a$. Then $\tilde u := (t, (z+tb)/a, (-y+tc)/a) \in \mathbb{Z}^3$ satisfies $a \tilde u = (0, z, -y) + t(a,b,c)$, so its class $u \in \mathscr{L}$ obeys $a u = z v_b - y v_c$ and $\Phi(u) = (y, z)$. Expanding $\frac{1}{2} S(z v_b - y v_c, z v_b - y v_c)$ using $\frac{1}{2} S(v_b, v_b) = V$, $\frac{1}{2} S(v_c, v_c) = U$, $S(v_b, v_c) = -(ma+2)$ gives (3.1). $\square$

2. **Exact Cross-Product, Cyclic Shift, and Quadratic-Order Identities:** For any $u \in \mathscr{L}$, let $(x, y, z) = ([u, v_a], [u, v_b], [u, v_c])$ and $\mathbf{w} = (w_a, w_b, w_c) := ([W u, v_a], [W u, v_b], [W u, v_c]) \in \mathbb{Z}^3$. Then $w_b = (V z + p_0 y)/a$, $w_c = -(U y + z)/a$, $w_a = -(b w_b + c w_c)/a$, and identically (verified symbolically, on `8,139/8,139` actual tuples in `verify_farey_mixed_r3.py`, and in `AntigravityR3_FareyGram.lean`):
   - $\mathbf{w} \times (x, y, z) = q(u) \cdot (a, b, c)$;
   - $w_b - w_c = -h_a x - m z$, $w_c - w_a = -h_b y - m x$, $w_a - w_b = -h_c z - m y$ (where $h_v = vk - m$);
   - In $\mathcal{O} = \mathbb{Z}[\omega]$ ($\omega^2 - m\omega + D = 0$, $\bar\omega = m - \omega$):
     $$
     q e_{bc} = N(w_a - x\omega), \quad q V = N(w_b - y\omega), \quad q U = N(w_c - z\omega), \quad (w_c - z\omega)\overline{(w_b - y\omega)} = -q(1 + a\omega).
     $$

3. **Zero-Asymptotic Sum-of-Squares Bilipschitz Equivalence:** Using $4UV - (ma+2)^2 = \Delta a^2$, identically:
   $$
   4 a^2 (U + V) q - \Delta a^2 (y^2 + z^2) = \bigl(2 V z + (ma+2) y\bigr)^2 + \bigl(2 U y + (ma+2) z\bigr)^2 \ge 0, \tag{3.2}
   $$
   $$
   4 V\bigl((U + V)(y^2 + z^2) - a^2 q\bigr) = \bigl(2 V y - (ma+2) z\bigr)^2 + \Delta a^2 z^2 \ge 0. \tag{3.3}
   $$
   Taking the minimum over $u \in \mathscr{L} \setminus \{0\}$ yields for EVERY actual tuple:
   $$
   \boxed{\frac{\Delta}{4(U + V)}\, \lambda_1\!\left(\Lambda^\perp_{a;b,c}\right)^2 \;\le\; q_{\min} \;\le\; \frac{U + V}{a^2}\, \lambda_1\!\left(\Lambda^\perp_{a;b,c}\right)^2.} \tag{3.4}
   $$
   At the critical box $X = T^{35}$, both $\frac{\Delta}{4(U+V)}$ and $\frac{U+V}{a^2}$ are $\asymp T^3$, so $q_{\min} \asymp T^3 \lambda_1(\Lambda^\perp_{a;b,c})^2$.

### 3.2 Unconditional Skewed Quotient-Gram & Short-Relation Sector Pruning (Valid for Rough/Prime $a$)

**Theorem 4 (Theorem 2B — `PROVED`, restricted sector + open critical neighborhood, ZERO factorability on $a$).**
At $X = T^{35}$ and for any fixed $\eta > 0$:
1. The number of actual tuples admitting a primitive vector $u \in \mathscr{L}$ with $0 < |[u, v_a][u, v_b][u, v_c]| \le T^{5 - \eta}$ is $\ll_\varepsilon T^{12 - \eta + \varepsilon}$.
2. The number of actual tuples with $\lambda_1(\Lambda^\perp_{a;b,c}) \le T^{4/3 - \eta}$ is $\ll_\varepsilon T^{12 - 3\eta + \varepsilon}$.
3. Consequently, the number of actual tuples in the skewed quotient Gram sector
   $$
   \boxed{q_{\min} \le T^{17/3 - \eta}} \qquad \Bigl(\text{equivalently } \lambda_1(S) \le T^{17/6 - \eta/2} \asymp \Delta^{1/4} T^{-2/3 - \eta/2}\Bigr)
   $$
   is $\ll_\varepsilon T^{12 - \frac{3}{2}\eta + \varepsilon}$.

*Proof.* Let $u \in \mathscr{L}$ be primitive with $(x,y,z) = ([u,v_a], [u,v_b], [u,v_c])$. Since $a u, b u, c u \in \mathbb{Z} u$ have gcd coefficients in $\mathscr{L}$ and $\gcd(a,b,c) = 1$, primitivity forces $\gcd(x,y,z) = 1$; in particular, $g_0 := \gcd(y,z)$ divides $a$ (from $a u = z v_b - y v_c$ and primitivity of $u$). Write $a = g_0 a_1$, $y = g_0 y_1$, $z = g_0 z_1$ ($\gcd(y_1, z_1) = 1$), so $b y_1 + c z_1 = -a_1 x$.

**Exact Line-Resultant Count per Fixed $(g_0, a_1, k, x, y_1, z_1)$:**
- If $y_1 = 0$: $z_1 = \pm 1$, fixing $c = \mp a_1 x$; then $VQ = t c^2 + ac + a^2 > 0$ fixes $Q$ (hence $b$) in $O_\varepsilon(T^\varepsilon)$ ways.
- If $z_1 = 0$: $y_1 = \pm 1$, fixing $b = \mp a_1 x$; symmetrically $UQ = t b^2 + ab + a^2 > 0$ gives $O_\varepsilon(T^\varepsilon)$ tuples.
- If $y_1 = z_1$: $y_1 = z_1 = \pm 1$, fixing $s = b + c = \mp a_1 x$; then $hQ = ts + a > 0$ fixes $h, Q$ (hence $b, c$) in $O_\varepsilon(T^\varepsilon)$ ways.
- If $y_1 z_1 \neq 0$ and $y_1 \neq z_1$: define
  $$
  R := -t^2 a_1^2 x^2 + a t a_1 x(y_1 + z_1) - a^2 y_1 z_1 - a^2 t(y_1 - z_1)^2,
  $$
  $$
  A := y_1(a z_1 - t a_1 x) - z_1(t a_1 x - a y_1) - y_1 z_1 N + a t(y_1 - z_1)^2.
  $$
  Identically in $\mathbb{Z}[a,b,c,t,x,y_1,z_1,a_1]$ (`AntigravityR3_FareyGram.lean`):
  $$
  t^2(y_1 - z_1)^2 Q - (A N + R) = (b y_1 + c z_1 + a_1 x) \cdot t^2(a_1 x + b z_1 + c y_1), \tag{3.5}
  $$
  $$
  -4 R = \bigl(2 t a_1 x - a(y_1 + z_1)\bigr)^2 + a^2 (4t - 1)(y_1 - z_1)^2 > 0. \tag{3.6}
  $$
  On $b y_1 + c z_1 = -a_1 x$ and $hQ = N$, (3.5)–(3.6) force $Q \mid R < 0$ with $|R| \ll T^{O(1)}$, giving $O_\varepsilon(T^\varepsilon)$ choices of $Q$. Substituting $c = (-a_1 x - b y_1)/z_1$ into $Q = bc + a(b+c)$ yields the nondegenerate quadratic $-y_1 b^2 + (a(z_1-y_1)-a_1 x)b - (a a_1 x + z_1 Q) = 0$ (leading coefficient $-y_1 \neq 0$), fixing at most $2$ values of $b$ and hence uniquely $(c, h, m)$.

**Summation & Explicit Zero-Coordinate Exclusions:**
1. For dyadic $|x| \asymp X$, $|y| \asymp Y$, $|z| \asymp Z$ with $X Y Z \le T^{5-\eta}$ ($x y z \neq 0$), summing over $g_0 \le \min(Y, Z)$, $a_1 \asymp T^4/g_0$, $k \ll T^3$, $|y_1| \le Y/g_0$, $|z_1| \le Z/g_0$, $|x| \le X$ gives
   $$
   \sum_{g_0 \ge 1} \frac{T^4}{g_0} \cdot T^3 \cdot \frac{Y}{g_0} \cdot \frac{Z}{g_0} \cdot X \cdot O_\varepsilon(T^\varepsilon) \ll_\varepsilon \zeta(3)\, T^{7+\varepsilon} X Y Z \ll_\varepsilon T^{12 - \eta + \varepsilon}.
   $$
2. If $\lambda_1(\Lambda^\perp_{a;b,c}) \le T^{4/3 - \eta}$, let $(y,z) \neq (0,0)$ realize $\lambda_1$ (automatically primitive in $\mathscr{L}$). For large $T$, all three coordinates $x, y, z$ are **strictly nonzero**:
   - $y = 0 \implies a \mid c z$ with $\gcd(a,c) = 1 \implies a \mid z \implies |z| \ge a \asymp T^4 > T^{4/3-\eta}$, impossible;
   - $z = 0 \implies a \mid b y$ with $\gcd(a,b) = 1 \implies a \mid y \implies |y| \ge a \asymp T^4 > T^{4/3-\eta}$, impossible;
   - $x = 0 \implies b y + c z = 0$ with $\gcd(b,c) = 1 \implies |y| \ge c \asymp T^5$ and $|z| \ge b \asymp T^5$, impossible.
   Moreover $|x| = |by+cz|/a \ll T^5 T^{4/3-\eta}/T^4 = T^{7/3-\eta}$, so $0 < |xyz| \ll T^{5 - 3\eta}$, giving $\ll_\varepsilon T^{12 - 3\eta + \varepsilon}$ by (1).
3. If $q_{\min} \le T^{17/3 - \eta}$, then (3.4) implies $\lambda_1(\Lambda^\perp_{a;b,c}) \ll \sqrt{q_{\min} / T^3} \ll T^{4/3 - \eta/2}$, giving $\ll_\varepsilon T^{12 - \frac{3}{2}\eta + \varepsilon}$ by (2). Persistence in a small open critical neighborhood follows immediately from the strict saving $\frac{3}{2}\eta > 0$. $\square$

---

## Part 4 — Exact Structural Barriers (`Dot-C3-75` and `Dot-C3-107`) (`PROVED`)

### 4.1 Exact $D \to \infty$ Continuum Barrier of `Dot-C3-75`

In `Dot-C3-75` §4, the first-determinant cutoff is computed at finite degree $D = 10000$, $w = 243/100$, $u = 271/250$, giving $\Delta_0 = 0.5180499675\ldots$ (leaving the rough-$a$ complement where $a \asymp T^4$ has $\le 7$ prime factors; crossing $4/7 = 0.57142857\ldots$ is required to cut this to $\le 6$ prime factors).

Taking the exact $D \to \infty$ continuum limit of `Dot-C3-75` §4 for arbitrary real weight $w > 0$ and subdivision parameter $u > u_{\min} := \frac{2}{3 - 2/\sqrt{3}} = 1.0838349231\ldots$ (required by the Salberger high-degree curve exponent $2 - (3 - 2/\sqrt{3})u < 0$):
$$
\frac{N}{D^3} \to \frac{1 + w^{-1}}{6}, \qquad \frac{S}{D^4} \to \frac{1}{8} + \frac{1}{12 w}, \qquad \frac{J_1}{D^4} \to \frac{1}{24 w^2},
$$
$$
\frac{B_0}{D^4} \to \frac{1}{8}\bigl(1 + w^{-1}\bigr)^{4/3}, \qquad \frac{V_0}{D^4} \to \frac{B_0 - S - 2 J_1}{D^4}, \qquad \frac{E}{D^4} \to \frac{1 + w^{-1}}{72}.
$$
The strict determinant inequality of `Dot-C3-75` §2 at $\eta = \eta_a = 0$ is $\operatorname{num}(w) - \Delta \cdot \operatorname{den}(u, w) > 0$, where
$$
\operatorname{num}(w) := 4 V_0 - 3 J_1, \qquad \operatorname{den}(u, w) := V_0 + u S - 2 E - \left(\frac{4}{3} - u\right)(V_0 + 2 J_1).
$$
On the **valid domain** $\{w > 0 : V_0(w) \ge 0,\ \operatorname{num}(w) > 0,\ \operatorname{den}(u, w) > 0\}$ (excluding spurious double-negative ratios at tiny $w$ where $V_0 < 0$ and both $\operatorname{num}, \operatorname{den} < 0$, which fail $\operatorname{num} - \Delta \cdot \operatorname{den} > 0$), we have identically
$$
\frac{\partial \operatorname{den}}{\partial u} = V_0 + S + 2 J_1 = B_0 > 0,
$$
so the supremum over $u > u_{\min}$ is achieved as $u \to u_{\min}^+$. Maximizing $\operatorname{num}(w)/\operatorname{den}(u_{\min}, w)$ on the valid domain gives (verified to 40 digits by `c3-r3-auditor` and in `verify_farey_mixed_r3.py`):
$$
w_{\mathrm{opt}} = 2.429251566\ldots, \qquad \boxed{\Delta_{\sup} = 0.5184446976\ldots < \frac{4}{7} = 0.5714285714\ldots}
$$
Thus optimizing $(D, w, u)$ in `Dot-C3-75` can gain at most $+0.000395$ and **cannot** reach $4/7$. Furthermore, as established in `#73`, Part 1's Brill–Gordan / Hodge-star mechanism does **not** transfer to `Dot-C3-75`'s fixed-modulus $(d', e_0^2)$ determinant (since $v_{d'}(\det A_I)$ depends on the column subset $I$ and drops to $0$ on $Y$-heavy subsets, killing $v_{d'}(\lambda)$).

### 4.2 Barriers Beyond Theorem 1 (`1.2530`) and Theorem 4 (`q_min ≤ T^{17/3}`)

1. **Single-surface barrier for Theorem 1:** On the 3D lifted cubic $F_{\mathrm{prim}}(z)$, the linear, quadratic, and cubic parts all have box-scaled height $\asymp T^{16 - 2p}$, so $H_F \le 16 - 2p$ is tight, and at a balanced lattice $w_1 = w_2 = w_3 = L/3$ with all cubic monomials present, unweighted degree $u = (1,1,1)$ uniquely minimizes $r_*$. Thus $p_{\mathrm{ideal}} = \frac{32 - 5\sqrt{27}}{10 - \sqrt{27}} = 1.2530035\ldots$ is the sharp single-cubic-surface wall for full mixed products (while 4D lifts $(b,c,h,k)$ and $(a,b,c,h)$ yield worse budgets $8.47 > 8$ and $9.16 > 9$ at $p = 1$).
2. **Unskewed generic `Dot-C3-107` barrier:** Theorem 3 shows that for generic tuples ($q_{\min} \asymp T^7$), $\Lambda^\perp_{a;b,c}$ is simply a well-rounded 2D lattice of determinant $a \asymp T^4$ ($\lambda_1 \asymp T^2$). Attempting to beat Theorem 4's $\alpha > 2/3$ ($\lambda_1 \le T^{2-\alpha}$) by unfixing $k$ into the 3D cubic surface $G(w,k,h) = hQ(w) - a^2 k S(w) - S(w) - a = 0$ ($L = 12+\alpha$, $H_G = 16$, outer $T^{11-3\alpha}$) or unfixing $a$ on $(u_1,u_2,h)$ ($L = 13+\alpha$, $H = 16$, outer $T^{10-3\alpha}$) gives Brill–Gordan thresholds $\alpha > 1.17599$ and $\alpha > 1.00153$, both strictly weaker than Theorem 4's elementary $\alpha > 2/3$. Reaching the unskewed sector requires exploiting the simultaneous 3-vertex Farey structure of $W$ beyond a single shortest vector $u \in \mathscr{L}$.
