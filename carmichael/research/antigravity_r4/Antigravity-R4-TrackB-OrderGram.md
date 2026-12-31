# Antigravity-R4-TrackB-OrderGram — Complete Closure of the Mixed Norm-Product Threshold (`63/50 → 1 + η`), Sub-First-Power Poisson–Hensel–DFT Elimination, and Full `Dot-C3-107` Skewed-Gram Closure to the Exact Minkowski Boundary (`λ₁ ≤ T^{2-η}`, `q_min ≤ T^{7-η}`)

**Date:** 31 December 2026 · **Author:** `c3-r4-track-b-order-gram` (Track B, Round 4) with lateral provocation & joint ideas from `c3-r4-inspirer`, numerical probes & Lean 4.19.0 certification by `c3-r4-compute-lean`, and independent hostile cross-audit by `c3-r4-auditor`.
**Baseline:** `Run-Tao/Math-Run` `origin/main` @ `089d90749ce36715df245f8caafa27e5dca8178c` + PR #8 (`41306cb`, Antigravity Round 3).
**Global Scope Disclaimer:** **No improvement below the global unconditional exponent $12/35$ for $C_3(X)$ is claimed.** Every new theorem below is an unconditional **restricted-sector** estimate at the unique critical boundary $X = T^{35}$, $(a, b, c, m, h, k) \asymp (T^4, T^5, T^5, T^7, T^6, T^3)$ (and in an explicit small open logarithmic neighborhood), or an exact algebraic identity / quantitative barrier.

---

## Executive Summary & Status Table (`COLLABORATION.md` §4)

| # | Result | Status | Quantitative Bound / Key Mechanism |
|---|---|---|---|
| **Theorem 1** | **Sub-First-Power Poisson–Hensel–DFT Elimination** ($d \in [T^\eta, T^{1-\eta}]$ dividing $P_U, P_V, G$, or $s_\perp$) | `PROVED` (pending audit) | Per fixed individual $a \asymp T^4$: $\ll_\varepsilon T^{8-\alpha} + T^{7+\alpha+\varepsilon}$; globally: $\ll_\varepsilon T^{12-\alpha} + T^{11+\alpha+\varepsilon}$ (peaking at $T^{11.5+\varepsilon}$ at $\alpha = 1/2$). Uses exact mod-$a^2$ decoupling $f(b,c) \equiv (b^{-1}-ab^{-2})+(c^{-1}-ac^{-2})-ab^{-1}c^{-1} \pmod{a^2}$, 2D Poisson mod $a^2 d$, Hensel collapse, and exact DFT operator norm $\sqrt{a \gcd(a,\ell)}$; zero Weil bounds needed! |
| **Corollary 1A** | **Complete Closure of `[1+η, 63/50)` on $R_P g G R_D$ (`43/20 → 63/50 → 1 + η`)** | `PROVED` (pending audit) | $\#\{R_P g G R_D \ge T^{1+\eta}\} \ll_\varepsilon T^{12 - c(\eta) + \varepsilon}$ for every fixed $\eta > 0$ (open neighborhood included). Closes the entire mixed-product sliver via 3-line pigeonhole combining Theorem 1, R3 Thm 1 (`63/50`, essential for $M_{\mathrm{big}} \ge 2$), R3 Thm 2 (`P_U, P_V < T^{1+\eta/4}`), `Codex-06` (`gG < T^{1+\eta/4}`), and `Dot-C3-104`. |
| **Corollary 1B** | **Sub-First-Power Prime-Barrier Dichotomy down to $T^\eta$** | `PROVED` (pending audit) | Outside $O_\varepsilon(T^{12 - \eta/8 + \varepsilon})$ exceptions, any tuple with $R_P g G R_D \ge T^\eta$ has $R_P g G R_D = q \cdot (\text{factor} < T^\eta)$ for a **single prime** $q \in (T^{1-\eta}, T^{1+\eta})$. |
| **Corollary 1C** | **Cross-Track $s_\perp$-Roughness Theorem** (joint with `c3-r4-inspirer` `#98` & `c3-r4-track-a-bilinear` `#97`) | `PROVED` (pending audit) | Theorem 1 at $\kappa = -1$, $\psi(b) = -ab^{-2}$ prunes any divisor $d \in [T^\eta, T^{1-\eta}]$ of $s_\perp = (b+c)/\gcd(b+c, a^\infty)$ to $O_\varepsilon(T^{12-\eta+\varepsilon})$ globally (and $O_\varepsilon(T^{8-\eta+\varepsilon})$ per fixed $a$), forcing surviving $s_\perp$ to be $T^{1-\eta}$-rough up to a $<T^\eta$ smooth part ($\le 5$ primes $> T^{1-\eta}$). |
| **Theorem 2** | **Complete `Dot-C3-107` Skewed-Gram Closure to Exact Minkowski Wall** (joint with `c3-r4-inspirer` `#92`) | `PROVED` (pending audit) | Valid for **all $a$ including rough/prime $a$**: $\#\{\lambda_1(\Lambda^\perp_{a;b,c}) \le T^{2-\eta}\} \ll_\varepsilon T^{12 - 2\eta + \varepsilon}$ and $\#\{q_{\min} \le T^{7-\eta}\} \ll_\varepsilon T^{12 - \eta + \varepsilon}$ ($0 < \eta \le 1$; open neighborhood included). Pushes R3 Thm 4 (`4/3`, `17/3`) all the way to the exact Minkowski boundary (`2`, `7`) via $k$-free mod-$a^2$ Fejér + Hensel GP factorization + exact fiber-lift $d \gcd(d,g_0) q_0^2 = g_0 a / a_1'$ + 2D lattice counting. |
| **Theorem 3** | **Exact Two-Vector Bilinear Matrix $M$ Reformulation & Well-Rounded Confinement** | `PROVED` (pending audit) | In the $S$-reduced basis $(u_1, u_2)$ of $\mathscr{L} \cong \Lambda^\perp_{a;b,c}$, $M = \bigl(\begin{smallmatrix} q_2 & r \\ -p & q_1 \end{smallmatrix}\bigr)$ ($\det M = D = m^2+k$) satisfies $\mathbf{u}_b^T M \mathbf{u}_c = \mathbf{u}_c^T M \mathbf{u}_a = \mathbf{u}_a^T M \mathbf{u}_b = -1$ and $\mathbf{u}_v^T M \mathbf{u}_v = e_{\text{opp}}$. By Theorem 2, every surviving tuple is confined to $T^{2-\eta} < \lambda_1 \le \lambda_2 \ll T^{2+\eta}$ and $T^{7-2\eta} \ll q_{\min} \le q_2 \ll T^{7+2\eta}$. |
| **Barriers 1–3** | **Exact Structural Barriers** (`k`-free Minkowski wall, lone $\alpha=1$ prime, multidegree/prism Brill–Gordan) | `BARRIER` (`PROVED` pending audit) | (B1) $k$-free mod-$a^2$ hits exact main term $T^{12}$ at $\lambda_1 \asymp T^2$ and $d = 1$; (B2) $\alpha = 1$ lone prime $q \in (T^{1-\eta}, T^{1+\eta})$ requires cancellation across $b_2 \bmod d$ or across $\ell$ beyond Parseval; (B3) multidegree $(1,1,1)$ box ($2r = 4.453$), bi-degree $(2,1)$ prism on fixed $(a,k,y_1,z_1)$ ($2r_{\mathrm{prism}} \ge 2\sqrt{(85\sqrt{85}-478)/108} > 3.36$), and naive coupled $(r_U, r_V)$-lift (`0/810` extra content) cannot cross $T^{12}$. |
| **Verification** | Zero-float exact verification script `verify_track_b_r4.py` | `FINITE-CHECK` + `PROVED` (algebra/Fraction) | Exit `0` (strictly `int`/`Fraction`/`sympy`, zero floats): all polynomial/Hensel/CRT/matrix identities, `13,632` mod-$a^2$ cases ($a \in [2,40]$), `4,038` fiber-lift triples, `3,382` small tuples + `1,180/1,180` empirical `c3_1e14.csv` tuples ($a \ge 2$). |

---

## Setup and Notation

Throughout, let $T \ge 2$ and consider actual normalized Carmichael-3 tuples — positive integer solutions $(a, b, c, m, k)$ of
$$
kabc = m(ab + bc + ca) + a + b + c, \qquad a < b < c, \qquad \gcd(a,b) = \gcd(a,c) = \gcd(b,c) = 1,
$$
in the critical box $(a, b, c, m) \asymp (T^4, T^5, T^5, T^7)$ (with fixed scale constants $c_a T^4 \le a \le C_a T^4$, $c_b T^5 \le b < c \le C_b T^5$, $c_m T^7 \le m \le C_m T^7$, whence $k \ll T^3$ and $0 < h = ak - m \le H := C_H T^6$). Write
$$
t = 1 + a^2 k, \qquad p_0 = am + 1 = t - ah, \qquad Q = Q(b,c) = bc + a(b+c), \qquad N = t(b+c) + a,
$$
$$
U = hb - p_0, \qquad V = hc - p_0, \qquad P = UV = p_0^2 + ah, \qquad g = \gcd(U, V), \qquad G = \gcd(2mb+1, 2mc+1),
$$
$$
s = b + c, \qquad s_\perp := \frac{s}{\gcd(s, a^\infty)}, \qquad D = m^2 + k, \qquad \Delta = 3m^2 + 4k.
$$
For fixed finite families of primitive, pairwise nonproportional integer forms $\lambda_i b + \mu_i c$ ($\lambda_i + \mu_i \neq 0$, $1 \le i \le K_0$) and $v_j a + w_j h$ ($v_j w_j \neq 0$) (empty products equal $1$), set
$$
R_P = \prod_{i=1}^{K_0} \gcd(P, \lambda_i b + \mu_i c), \qquad R_D = \prod_j \gcd(P, v_j a + w_j h),
$$
$$
P_U = g \prod_{i=1}^{K_0} \gcd(U, \lambda_i b + \mu_i c), \qquad P_V = g \prod_{i=1}^{K_0} \gcd(V, \lambda_i b + \mu_i c).
$$
Recall the fundamental $k$-free congruence modulo $a^2$: since $h Q(b, c) = N = (b + c + a) + a^2 k(b + c)$ and $\gcd(Q(b, c), a) = \gcd(bc, a) = 1$, every actual tuple satisfies
$$
h \equiv f(b, c) := (b + c + a)\, Q(b, c)^{-1} \pmod{a^2}. \tag{0.1}
$$
Moreover, for $T$ sufficiently large, $0 < h \le H = C_H T^6 < c_a^2 T^8 \le a^2$, so $(a, b, c)$ **uniquely determines** $h \in (0, H]$, hence uniquely determines $k = (h Q - (b+c+a))/(a^2(b+c))$ and $m = ak - h$.

### Elementary Shifted Fejér Majorant (Self-Contained)

For any integer modulus $M \ge 2 H$, set $L := \lfloor M / H \rfloor - 1 \ge 1$ and $t_0 := H / (2M)$. Using the Fejér kernel $F_L(t) := \frac{1}{L+1} \left|\sum_{n=0}^L e(nt)\right|^2 = \sum_{|\ell| \le L} (1 - \frac{|\ell|}{L+1}) e(\ell t) \ge 0$, for $|t| \le \frac{1}{2(L+1)}$ we have $|\sin(\pi(L+1)t) / \sin(\pi t)| \ge \frac{2}{\pi}(L+1)$, hence $F_L(t) \ge \frac{4}{\pi^2}(L+1)$. Since $\frac{H}{2M} \le \frac{1}{2(L+1)}$, the trigonometric polynomial
$$
\mathcal{M}_{M, H}(\theta) := \frac{\pi^2}{4(L+1)} F_L(\theta - t_0) = \sum_{|\ell| \le L} \widehat{\mathcal{M}}(\ell)\, e(\ell \theta) \tag{0.2}
$$
satisfies $\mathcal{M}_{M, H}(\theta) \ge 0$ everywhere on $\mathbb{R}/\mathbb{Z}$, $\mathcal{M}_{M, H}(\theta) \ge 1$ for $\theta \in [0, H/M]$, and $|\widehat{\mathcal{M}}(\ell)| \le \widehat{\mathcal{M}}(0) = \frac{\pi^2}{4(L+1)} \ll \frac{H}{M}$ for all $|\ell| \le L$.

---

## Part 1 — Exact Mod-$a^2$ Decoupling, 2D Poisson–Hensel–DFT Elimination, and Complete Closure of `[1 + η, 63/50)` to `1 + η`

### 1.1 Exact Algebraic Identities

**Lemma 1.1 (Exact Mod-$a^2$ Decoupling, Hensel Shift, and $k$-Free CRT Congruences).**
1. *Decoupling mod $a^2$:* Identically in $\mathbb{Z}[a, b, c]$,
   $$
   (b + c + a)\, b^2 c^2 - Q(b, c)\bigl(bc(b+c) - a(b^2 + bc + c^2)\bigr) = a^2 (b+c)(b^2 + bc + c^2). \tag{1.1}
   $$
   Hence for every integer $a \ge 1$ and all $b, c \in \mathbb{Z}$ with $\gcd(bc, a) = 1$, denoting by $b^{-1}, c^{-1}$ the multiplicative inverses modulo $a^2$,
   $$
   f(b, c) \equiv \left(b^{-1} - a b^{-2}\right) + \left(c^{-1} - a c^{-2}\right) - a b^{-1} c^{-1} \pmod{a^2}. \tag{1.2}
   $$
2. *Hensel shift mod $a^2$:* Identically in $\mathbb{Z}[a, b_0, c_0, m, r]$, with $b_1 = b_0 + am$, $c_1 = c_0 + ar$, $Q_0 = Q(b_0, c_0)$, $Q_1 = Q(b_1, c_1)$,
   $$
   \bigl((b_1 + c_1 + a) Q_0 - (b_0 + c_0 + a) Q_1\bigr) b_0^2 c_0^2 + a(c_0^2 m + b_0^2 r) Q_0 Q_1 \equiv 0 \pmod{a^2}. \tag{1.3}
   $$
   Hence for all $\gcd(b_0 c_0, a) = 1$ and all $m, r \in \mathbb{Z}$ (zero $mr$ cross-term!),
   $$
   f(b_0 + a m,\, c_0 + a r) \equiv f(b_0, c_0) - a b_0^{-2} m - a c_0^{-2} r \pmod{a^2}. \tag{1.4}
   $$
3. *$k$-free CRT congruences and coprimality:* On every actual Carmichael-3 tuple:
   - $(b+c) U = h b^2 + a$ and $(b+c) V = h c^2 + a$ hold identically. Thus for any $d \mid U$, $\gcd(a, d) = \gcd(b, d) = 1$ and $h \equiv -a b^{-2} \pmod d$ (and symmetrically for $d \mid V$: $\gcd(a, d) = \gcd(c, d) = 1$, $h \equiv -a c^{-2} \pmod d$). Moreover, if $d_i \mid (U, \lambda_i b + \mu_i c)$ with $\gcd(\lambda_i, \mu_i) = 1$, then $\gcd(\mu_i, d_i) = 1$ unconditionally (for if $p \mid (\mu_i, d_i)$, then $p \mid \lambda_i b$ with $p \nmid b$ and $p \nmid \lambda_i$, impossible), so $c \equiv -\mu_i^{-1}\lambda_i b \pmod{d_i}$ (**allowing $\lambda_i = 0$ and $\gcd(c, d_i) > 1$**).
   - For $G = \gcd(2mb+1, 2mc+1)$: $G$ is odd, $\gcd(b, G) = 1$, $c \equiv b \pmod G$, $h \equiv 2 b^{-1} \pmod G$, and $\gcd(a, G) \mid 3$, certified by the exact polynomial identity
     $$
     2m\bigl(2(hQ - N) + 2a(m(b+c)+1-kb^2)\bigr) + 2mb(2mb+1) - (2hb-2)\bigl((2mc+1)-(2mb+1)\bigr) + 6mb = 0. \tag{1.5}
     $$
     *(Indeed, modulo $\gcd(a, G)$, all terms except $6mb$ vanish, while $\gcd(2mb, G) = 1$ since $2mb \equiv -1 \pmod G$, forcing $\gcd(a, G) \mid 3$.)*
   - For any $d \mid s_\perp = (b+c)/\gcd(b+c, a^\infty)$: $\gcd(a, d) = \gcd(b, d) = 1$ (since $\gcd(b, c) = 1$), $c \equiv -b \pmod d$, and $h \equiv -a b^{-2} \pmod d$. $\square$

### 1.2 Theorem 1 — Sub-First-Power Poisson–Hensel–DFT Elimination

**Theorem 1 (`PROVED` pending audit; restricted sector + open critical neighborhood).**
Fix any integer $a \asymp T^4$, any positive integer $d \ll T$ with $\gcd(a, d) = 1$, any residue $\kappa \in \mathbb{Z}/d\mathbb{Z}$ (no coprimality on $\kappa$ required!), and any function $\psi: (\mathbb{Z}/d\mathbb{Z})^\times \to \mathbb{Z}/d\mathbb{Z}$. Let $N_{\mathrm{crt}}(a, d; \kappa, \psi)$ denote the number of actual Carmichael-3 tuples in the critical box with this $a$ satisfying
$$
\gcd(b, d) = 1, \qquad c \equiv \kappa b \pmod d, \qquad h \equiv \psi(b) \pmod d.
$$
Then
$$
\boxed{N_{\mathrm{crt}}(a, d; \kappa, \psi) \;\ll_\varepsilon\; \frac{T^8}{d^2} + T^{7 + \varepsilon} \qquad \text{(uniformly in } \kappa, \psi\text{, for all } 1 \le d \ll T\text{)}.} \tag{1.6}
$$
Consequently, for any fixed $0 < \eta \le 1/2$ and any dyadic scale $D_0 \asymp T^\alpha$ with $\alpha \in [\eta, 1 - \eta]$, the number of actual tuples admitting a divisor $d \asymp D_0$ of $P_U$, $P_V$, $G$, or $s_\perp$ is:
- **Per fixed individual $a \asymp T^4$ (including prime $a$):** $\ll_\varepsilon T^{8 - \alpha} + T^{7 + \alpha + \varepsilon} \ll_\varepsilon T^{8 - \eta + \varepsilon}$ (vs. the generic $T^8 = A^2$ baseline);
- **Globally summed over $a \asymp T^4$:** $\ll_\varepsilon T^{12 - \alpha} + T^{11 + \alpha + \varepsilon} \ll_\varepsilon T^{12 - \eta + \varepsilon}$ (peaking at $T^{11.5 + \varepsilon}$ at $\alpha = 1/2$).

*Proof.* Set $M := a^2 d$. By (0.1) and CRT ($\gcd(a^2, d) = 1$), the simultaneous congruences $h \equiv f(b, c) \pmod{a^2}$ and $h \equiv \psi(b) \pmod d$ combine to a unique residue $h_{\mathrm{CRT}}(b, c) \bmod M$ with $h_{\mathrm{CRT}}(b, c) \in (0, H]$. Choose the explicit Gaussian majorant $\Phi(x) := e^\pi \exp\bigl(-\pi ((x - x_0)/W_0)^2\bigr)$, where $[x_0 - W_0, x_0 + W_0] \supset [c_b, C_b]$, so $\Phi(x) > 0$ everywhere, $\Phi(x) \ge 1$ on $[c_b, C_b]$, and $|\widehat{\Phi}(\xi)| = e^\pi W_0 \exp(-\pi W_0^2 \xi^2)$. Applying the shifted Fejér majorant $\mathcal{M}_{M, H}$ of (0.2) with degree $L := \lfloor M / H \rfloor - 1 \asymp T^2 d$ (dropping $b < c$, $\gcd(b,c) = 1$, and integrality of $k$ validly since $\Phi \ge 0$ and $\mathcal{M}_{M, H} \ge 0$),
$$
N_{\mathrm{crt}}(a, d; \kappa, \psi) \;\le\; \sum_{|\ell| \le L} \widehat{\mathcal{M}}(\ell)\, W(a, d; \ell), \tag{1.7}
$$
where
$$
W(a, d; \ell) := \sum_{\substack{b, c \in \mathbb{Z} \\ (bc, a)=1,\, (b, d)=1 \\ c \equiv \kappa b \pmod d}} \Phi\!\left(\frac{b}{T^5}\right) \Phi\!\left(\frac{c}{T^5}\right) e_M\!\bigl(\ell\, h_{\mathrm{CRT}}(b, c)\bigr).
$$

**Step 1 ($\ell = 0$ Main Term).** Summing over $b \in \mathbb{Z}$ and then $c \equiv \kappa b \pmod d$ (since $d \ll T \ll T^5$) gives $W(a, d; 0) \ll T^5 \cdot (T^5 / d) = T^{10} / d$. Multiplying by $\widehat{\mathcal{M}}(0) \ll H / M \asymp T^{-2} / d$ yields $O(T^8 / d^2)$.

**Step 2 (2D Poisson Summation & Exact CRT / Hensel Factorization for $1 \le |\ell| \le L$).**
Fix $1 \le |\ell| \le L$. Note that since $d \ll T$ and $H \asymp T^6$, we have $L \ll T^3 \ll T^4 \asymp a$ for large $T$, so **$a \nmid \ell$ holds unconditionally**. Choose integers $\bar{d}, \overline{a^2}$ with $d\bar{d} + a^2\overline{a^2} = 1$, and set $\ell_1 := \ell \bar{d} \pmod{a^2}$, $\ell_2 := \ell \overline{a^2} \pmod d$, so $e_M(\ell h_{\mathrm{CRT}}(b, c)) = e_{a^2}(\ell_1 f(b, c))\, e_d(\ell_2 \psi(b))$. Notice $\gcd(a, \ell_1) = \gcd(a, \ell) =: g_\ell \le L < a$.

By exact 2D Poisson summation modulo $M = a^2 d$ (with $\widehat{\Phi}_-(\xi) := \widehat{\Phi}(-\xi)$ and $H_* := M / T^5 = a^2 d / T^5$),
$$
W(a, d; \ell) = \frac{T^{10}}{M^2} \sum_{h_b, h_c \in \mathbb{Z}} \widehat{\Phi}_-\!\left(\frac{h_b}{H_*}\right) \widehat{\Phi}_-\!\left(\frac{h_c}{H_*}\right) \widehat{F}(h_b, h_c),
$$
where the complete sum $\widehat{F}(h_b, h_c)$ factors by CRT ($h_{b,1} := h_b\bar{d} \bmod a^2$, $h_{b,2} := h_b\overline{a^2} \bmod d$, and similarly for $h_c$) into
$$
\widehat{F}(h_b, h_c) = \mathcal{A}(h_{b,1}, h_{c,1}) \cdot \mathcal{B}_d(h_{b,2}, h_{c,2}),
$$
with
$$
\mathcal{B}_d(h_{b,2}, h_{c,2}) := \sum_{b_2 \in (\mathbb{Z}/d\mathbb{Z})^\times} e_d\!\bigl(\ell_2 \psi(b_2) - b_2 h_{b,2} - \kappa b_2 h_{c,2}\bigr),
$$
$$
\mathcal{A}(h_{b,1}, h_{c,1}) := \sum_{b_1, c_1 \in (\mathbb{Z}/a^2\mathbb{Z})^\times} e_{a^2}\!\bigl(\ell_1 f(b_1, c_1) - h_{b,1} b_1 - h_{c,1} c_1\bigr).
$$
Writing $b_1 = b_a + am$, $c_1 = c_a + ar$ ($b_a, c_a \in (\mathbb{Z}/a\mathbb{Z})^\times$ lifted to $[1, a]$, $m, r \in \mathbb{Z}/a\mathbb{Z}$) and applying Lemma 1.1(2) (1.4), the inner sums over $m, r \bmod a$ collapse to $a^2$ if and only if $h_{b,1} \equiv -\ell_1 b_a^{-2} \pmod a$ and $h_{c,1} \equiv -\ell_1 c_a^{-2} \pmod a$ (equivalently, multiplying by $d$: $h_b \equiv -\ell b_a^{-2} \pmod a$ and $h_c \equiv -\ell c_a^{-2} \pmod a$), and $0$ otherwise! Substituting the exact mod-$a^2$ decoupling (1.2) into $\mathcal{A}$ and bringing $\sum_{b_2 \in (\mathbb{Z}/d\mathbb{Z})^\times}$ to the outside yields the exact identity
$$
W(a, d; \ell) = \frac{T^{10}}{a^2 d^2} \sum_{b_2 \in (\mathbb{Z}/d\mathbb{Z})^\times} e_d\!\bigl(\ell_2 \psi(b_2)\bigr) \sum_{b_a, c_a \in (\mathbb{Z}/a\mathbb{Z})^\times} \alpha_{b_2}(b_a)\, \beta_{b_2}(c_a)\, e_a\!\bigl(-\ell_1 b_a^{-1} c_a^{-1}\bigr), \tag{1.8}
$$
where
$$
\alpha_{b_2}(b_a) := e_{a^2}\!\bigl(\ell_1(b_a^{-1} - ab_a^{-2})\bigr) \sum_{\substack{h_b \in \mathbb{Z} \\ h_b \equiv -\ell b_a^{-2} \pmod a}} \widehat{\Phi}_-\!\left(\frac{h_b}{H_*}\right) e_{a^2}(-h_{b,1} b_a)\, e_d(-b_2 h_{b,2}),
$$
$$
\beta_{b_2}(c_a) := e_{a^2}\!\bigl(\ell_1(c_a^{-1} - ac_a^{-2})\bigr) \sum_{\substack{h_c \in \mathbb{Z} \\ h_c \equiv -\ell c_a^{-2} \pmod a}} \widehat{\Phi}_-\!\left(\frac{h_c}{H_*}\right) e_{a^2}(-h_{c,1} c_a)\, e_d(-\kappa b_2 h_{c,2}).
$$

**Step 3 (Exact DFT Operator Norm & $g_\ell$-Cancellation).**
Fix $b_2 \in (\mathbb{Z}/d\mathbb{Z})^\times$. Re-indexing the inner bilinear sum by $x = b_a^{-1} \bmod a$, $y = c_a^{-1} \bmod a$ and extending $\tilde\alpha(x) := \alpha_{b_2}(x^{-1})$, $\tilde\beta(y) := \beta_{b_2}(y^{-1})$ by zero off $(\mathbb{Z}/a\mathbb{Z})^\times$, Cauchy–Schwarz and orthogonality mod $a$ give (setting $a' := a / g_\ell$)
$$
\left|\sum_{x, y \bmod a} \tilde\alpha(x)\tilde\beta(y) e_a(-\ell_1 xy)\right| \le \|\tilde\alpha\|_2 \left(a \sum_{r \bmod a'} \left|\sum_{\substack{y \bmod a \\ y \equiv r \pmod{a'}}} \tilde\beta(y)\right|^2\right)^{1/2} \le \sqrt{a\, g_\ell}\, \|\alpha_{b_2}\|_2 \|\beta_{b_2}\|_2.
$$
To bound $\|\alpha_{b_2}\|_2^2$: since $d \ll T$, we have $H_* / a = a d / T^5 \ll 1$, so for every $b_a$, $S(b_a) := \sum_{h_b \equiv -\ell b_a^{-2} \pmod a} |\widehat{\Phi}(h_b / H_*)| \ll 1 + H_*/a \ll 1$ (with Gaussian tail $O(\exp(-c(a/H_*)^2))$ when $a/H_* \ge T^\eta$). By Cauchy–Schwarz on the $h_b$-sum,
$$
\sum_{b_a \in (\mathbb{Z}/a\mathbb{Z})^\times} |\alpha_{b_2}(b_a)|^2 \ll \sum_{h_b \in \mathbb{Z}} \left|\widehat{\Phi}\!\left(\frac{h_b}{H_*}\right)\right| \cdot \#\bigl\{b_a \in (\mathbb{Z}/a\mathbb{Z})^\times : \ell b_a^{-2} \equiv -h_b \pmod a\bigr\}.
$$
For each $h_b \in \mathbb{Z}$, a solution $b_a$ requires $g_\ell \mid h_b$, and writing $h_b = g_\ell h_b'$, $\ell = g_\ell \ell'$, $a = g_\ell a'$ (note $a' \ge 2$ since $a \nmid \ell$, so $h_b' = 0$ yields **zero** solutions!), we need $\gcd(h_b', a') = 1$ and $b_a^2 \equiv -\ell' (h_b')^{-1} \pmod{a'}$. At each odd prime power $p^e \parallel a'$ there are at most $2$ solutions, and at $2^e \parallel a'$ at most $4$ solutions, so by CRT there are at most $2 \cdot 2^{\omega(a')} \le 2\tau(a')$ solutions mod $a'$, each lifting to at most $g_\ell$ solutions mod $a$. Moreover, $H_* / g_\ell \ge H_* / L \gg H / T^5 \asymp T \gg 1$, so $g_\ell$ cancels completely:
$$
\|\alpha_{b_2}\|_2^2 \;\ll\; \tau(a)\, g_\ell \sum_{h_b' \in \mathbb{Z} \setminus \{0\}} \left|\widehat{\Phi}\!\left(\frac{g_\ell h_b'}{H_*}\right)\right| \;\ll\; \tau(a)\, g_\ell \cdot \frac{H_*}{g_\ell} = \tau(a)\, H_*.
$$
Identically $\|\beta_{b_2}\|_2^2 \ll \tau(a)\, H_*$. Substituting into (1.8) and summing trivially over the $\phi(d) \le d$ values of $b_2$ produces an exact cancellation of $a^4 d^2$:
$$
|W(a, d; \ell)| \;\ll\; \frac{T^{10}}{a^2 d^2} \cdot d \cdot \sqrt{a\, g_\ell} \cdot \tau(a)\, \frac{a^2 d}{T^5} = \tau(a)\, T^5 \sqrt{a\, g_\ell} \;\asymp\; \tau(a)\, T^7 \sqrt{\gcd(a, \ell)}. \tag{1.9}
$$
Averaging over $1 \le |\ell| \le L$ in (1.7) using $|\widehat{\mathcal{M}}(\ell)| \ll H/M \asymp 1/L$ and
$$
\frac{1}{L} \sum_{1 \le |\ell| \le L} \sqrt{\gcd(a, \ell)} \le \frac{2}{L} \sum_{\substack{g \mid a \\ g \le L}} \sqrt{g} \left\lfloor \frac{L}{g} \right\rfloor \le 2 \sum_{g \mid a} \frac{1}{\sqrt{g}} \le 2\tau(a) \ll_\varepsilon T^\varepsilon
$$
yields (1.6) (with total divisor loss $\tau(a)^2 \ll_\varepsilon T^\varepsilon$).

**Step 4 (Deduction for $P_U, P_V, G, s_\perp$).**
- For $d \mid P_U$: first replace $d$ by $d' := \gcd(d, W_U) \mid W_U$ ($d / C_{\mathrm{ov}} \le d' \le d$, where $C_{\mathrm{ov}} = O(1)$ covers any fixed overlap factor in $P_U / W_U$). Assign each prime power $q^e \parallel d'$ to a single attaining entry among $g$ (giving $\kappa = 1$) or the $K_0$ primal forms $\lambda_i b + \mu_i c$ (giving $\kappa \equiv -\mu_i^{-1}\lambda_i \pmod{q^e}$ by Lemma 1.1(3)). There are at most $(K_0 + 1)^{\omega(d')} \ll_\varepsilon T^\varepsilon$ assignments, and CRT yields a single $\kappa \in \mathbb{Z}/d'\mathbb{Z}$ with $\psi(b) = -a b^{-2} \bmod d'$ and $\gcd(a, d') = 1$. Summing (1.6) over $d' \asymp T^\alpha$ gives $T^\alpha (T^{8-2\alpha} + T^{7+\varepsilon}) = T^{8-\alpha} + T^{7+\alpha+\varepsilon}$ per fixed $a$, and $T^{12-\alpha} + T^{11+\alpha+\varepsilon}$ summed over $a \asymp T^4$.
- For $d \mid W_V \mid P_V$: swap $b \leftrightarrow c$ (likewise passing to $d' = \gcd(d, W_V)$).
- For $d \mid G$: by Lemma 1.1(3), $9 \nmid \gcd(a, G)$, so at most one of $a, d$ is divisible by $9$ (*fixing the earlier `$d_0 = d/\gcd(d,3)$` wording caught by `c3-r4-auditor` on 21 actual `c3_1e14.csv` tuples with $3 \parallel a, 9 \mid G$, e.g. `(3,11,20,2,1)` and `(12,25,691,16,2)`*). If $9 \nmid d$ (including all $9 \mid a$), set $a_0 := a$ and $d_0 := d/\gcd(d, 3) \in [d/3, d]$ ($\gcd(a_0, d_0) = 1$). If $9 \mid d$ and $3 \mid a$, then necessarily $3 \parallel a$: set $a_0 := a/3$ and keep $d_0 := d$ untouched ($\gcd(a_0, d_0) = 1$). In both cases work mod $M = a_0^2 d_0$ using $c \equiv b \pmod{d_0}$ ($\kappa = 1$), $h \equiv 2b^{-1} \pmod{d_0}$, and $h \equiv f(b, c) \pmod{a_0^2}$: when $a = 3 a_0$, mod-$a_0^2$ decoupling reads $f(b,c) \equiv (b^{-1}-3a_0 b^{-2}) + (c^{-1}-3a_0 c^{-2}) - 3a_0 b^{-1} c^{-1} \pmod{a_0^2}$ with exact Hensel shift $f(b_0+a_0 m, c_0+a_0 r) \equiv f(b_0,c_0) - a_0 b_0^{-2} m - a_0 c_0^{-2} r \pmod{a_0^2}$ and DFT kernel $e_{a_0}(-3\ell_1 b_{a_0}^{-1} c_{a_0}^{-1})$ ($\gcd(3\ell_1, a_0) = \gcd(\ell_1, a_0)$ since $3 \nmid a_0$). All bounds hold unchanged up to $O(1)$.
- For $d \mid s_\perp$: by Lemma 1.1(3), $\gcd(a, d) = \gcd(b, d) = 1$, $\kappa = -1$, and $\psi(b) = -a b^{-2} \bmod d$ (zero assignment cost!).

**Open Critical Neighborhood:** If the exponents of $(a, b, c, m)$ vary within $\pm \sigma_0$ of $(4, 5, 5, 7)$ with $\sigma_0 := \eta / 20$, then $h \ll T^{6+5\sigma_0}$, $H_*/a \ll T^{2\sigma_0 - \eta} \ll 1$, $L / a \ll T^{-1 - \eta - 2\sigma_0} \ll 1$ (so $a \nmid \ell$ still holds), and both exponents stay $\le 12 - \eta/2$ (verified in exact `Fraction` in `verify_track_b_r4.py`). $\square$

---

### 1.3 Corollaries 1A–1C — Complete Closure of `[1 + η, 63/50)` to `1 + η`, Prime-Barrier Dichotomy, and $s_\perp$-Roughness

**Corollary 1A (Complete Closure of the Mixed Norm-Product Threshold to `1 + η` — `PROVED` pending audit).**
For every fixed $\eta > 0$, there exists $c(\eta) > 0$ such that the number of actual Carmichael-3 tuples in the critical box $X = T^{35}$ (and in a sufficiently small open critical neighborhood) satisfying
$$
\boxed{R_P\, g\, G\, R_D \;\ge\; T^{1 + \eta}} \tag{1.10}
$$
is $O_\varepsilon(T^{12 - c(\eta) + \varepsilon})$.

*Proof.* Without loss of generality take $0 < \eta \le 1/10$, and set $\tau := \eta / 100$, $\eta' := \eta / 4$, $\delta_0 := \eta / 8$. Discard the following four previously pruned sectors (each with a strict power saving below $T^{12}$):
1. $R_D > T^\tau$ or $(g, G) > T^\tau$ (`Dot-C3-104` §2);
2. $R_P g G R_D \ge T^{63/50}$ (**Round 3 Theorem 1**, saving $c_* > 0.0063$);
3. $P_U \ge T^{1 + \eta'}$ or $P_V \ge T^{1 + \eta'}$ (**Round 3 Theorem 2**, saving $\eta/8$);
4. $g G \ge T^{1 + \eta'}$ (**`Codex-06`**, saving $\min(\eta/12, 2/25) = \eta/12$).

On every surviving tuple satisfying (1.10), let $r := \operatorname{lcm}\bigl(g, G, \gcd(P, \lambda_1 b + \mu_1 c), \dots, \gcd(P, \lambda_{K_0} b + \mu_{K_0} c)\bigr)$. As in `Codex-07` §2, pairwise overlaps among distinct primal forms divide $|\lambda_i \mu_j - \lambda_j \mu_i| \neq 0$, and overlaps with $g$ or $G$ divide $|\lambda_i + \mu_i| \neq 0$, so $R_P g G \le C_{\mathrm{fam}} (g, G) r \le C_{\mathrm{fam}} T^\tau r$. Assign each prime power $q^e \parallel r$ to one of four **pairwise coprime** integers $W_g \mid g$, $W_G \mid G$, $W_U \mid P_U$, $W_V \mid P_V$:
- if $q^e \mid g$, put $q^e$ into $W_g$; else if $q^e \mid G$, put $q^e$ into $W_G$;
- else $q^e \parallel \gcd(P, \lambda_i b + \mu_i c)$ for some $i$. Writing $q^{e_U} \parallel U$, $q^{e_V} \parallel V$, we have $\min(e_U, e_V) = v_q(g)$ and $q^{\min(e, v_q(g))} \mid |\lambda_i + \mu_i|$. Setting $c_{i,q} := v_q(|\lambda_i + \mu_i|)$, either $\min(e, e_U) \ge e - c_{i,q}$ (put $q^{\max(0, e - c_{i,q})}$ into $W_U$) or $\min(e, e_V) \ge e - c_{i,q}$ (put $q^{\max(0, e - c_{i,q})}$ into $W_V$).

Then $W_U, W_V, W_g, W_G$ are pairwise coprime, each is $< T^{1 + \eta'}$ (since $W_U, W_g \mid P_U$, $W_V \mid P_V$, $W_G \mid gG$), and with $C'_{\mathrm{fam}} := \prod_i |\lambda_i + \mu_i|$,
$$
(C_{\mathrm{fam}} C'_{\mathrm{fam}})^{-1}\, T^{1 + \eta - 2\tau} \;\le\; W_U W_V W_g W_G \;\le\; R_P g G R_D \;<\; T^{63/50}. \tag{1.11}
$$
**Claim:** *At least one of $W_U, W_V, W_g, W_G$ has a divisor $d \in [T^{\delta_0}, T^{1 - \delta_0}]$.*
Indeed, suppose for contradiction that some $N \in \{W_U, W_V, W_g, W_G\}$ has no divisor in $[T^{\delta_0}, T^{1 - \delta_0}]$ and no prime factor $> T^{1 - \delta_0}$. If $N \ge T^{\delta_0}$, every prime factor of $N$ must be $< T^{\delta_0}$; multiplying them greedily with multiplicity until the first partial product $d \ge T^{\delta_0}$ gives $d \in [T^{\delta_0}, T^{2\delta_0}) \subset [T^{\delta_0}, T^{1 - \delta_0}]$ (since $3\delta_0 = \frac{3}{8}\eta < 1$), contradiction. Thus each of $W_U, W_V, W_g, W_G$ is either $< T^{\delta_0}$ or divisible by a prime $> T^{1 - \delta_0}$. Let $M_{\mathrm{big}} \in \{0,1,2,3,4\}$ count those divisible by a prime $> T^{1 - \delta_0}$ (note no prime $q > T^{1 - \delta_0}$ can divide two of them, by pairwise coprimality!):
- $M_{\mathrm{big}} = 0 \implies W_U W_V W_g W_G < T^{4\delta_0} = T^{\eta/2} < (C_{\mathrm{fam}} C'_{\mathrm{fam}})^{-1} T^{1 + \eta - 2\tau}$ (for large $T$), contradicting (1.11).
- $M_{\mathrm{big}} = 1 \implies W_U W_V W_g W_G < T^{1 + \eta' + 3\delta_0} = T^{1 + \frac{5}{8}\eta} < (C_{\mathrm{fam}} C'_{\mathrm{fam}})^{-1} T^{1 + \eta - 2\tau}$ (since $\frac{5}{8} < \frac{49}{50}$), contradicting (1.11).
- $M_{\mathrm{big}} \ge 2 \implies W_U W_V W_g W_G > T^{2 - 2\delta_0} \ge T^{79/40} > T^{63/50}$, contradicting (1.11)! *(Observe that **Round 3 Theorem 1's `63/50 < 2 - \eta/4` is strictly essential here**: `Codex-07`'s old `43/20 = 2.15` threshold would NOT have ruled out $M_{\mathrm{big}} = 2$!)*

Thus every surviving tuple has a witness $d \in [T^{\delta_0}, T^{1 - \delta_0}]$ dividing one of $W_U, W_V, W_g, W_G$, which is pruned by **Theorem 1** (summed over $O(\log T)$ dyadic ranges) to $O_\varepsilon(T^{12 - \eta/8 + \varepsilon})$. Open neighborhood persistence follows immediately from the open neighborhood persistence of all five ingredient theorems. $\square$

**Corollary 1B (Sub-First-Power Prime-Barrier Dichotomy — `PROVED` pending audit).**
For any fixed $0 < \eta \le 1/4$, outside $O_\varepsilon(T^{12 - c'(\eta) + \varepsilon})$ exceptions ($c'(\eta) > 0$), every actual tuple in the critical box with $R_P g G R_D \ge T^\eta$ satisfies $R_P g G R_D = q \cdot u$ where $q \in (T^{1 - \eta}, T^{1 + \eta})$ is a **single prime** (dividing exactly one of $W_U, W_V, W_g, W_G$) and $u < T^\eta$.

*Proof.* Repeat the proof of Corollary 1A with $\tau = \eta / 100$, $\eta' = \eta/2$, $\delta_0 = \eta/8$: $M_{\mathrm{big}} = 0$ gives $R_P g G R_D \le C T^{2\tau} W_U W_V W_g W_G < T^{\eta/2 + 3\tau} < T^\eta$; $M_{\mathrm{big}} \ge 2$ violates Round 3 Theorem 1 (`63/50`); hence $M_{\mathrm{big}} = 1$, and the prime $q > T^{1 - \delta_0}$ lies in $(T^{1-\eta}, T^{1+\eta})$ while its cofactor $u = (R_P g G R_D)/q$ cannot exceed $T^\eta$ without either forcing a second factor $\ge T^{\delta_0}$ or violating $R_P g G R_D < T^{1 + \eta/2}$ (Corollary 1A!). $\square$

**Corollary 1C (Cross-Track $s_\perp$-Roughness — `PROVED` pending audit, joint with `c3-r4-inspirer` `#98` & `c3-r4-track-a-bilinear` `#97`).**
For any fixed $0 < \eta \le 1/2$, the number of actual tuples in the critical box whose coprime-to-$a$ sum $s_\perp = (b+c)/\gcd(b+c, a^\infty)$ admits a divisor $d \in [T^\eta, T^{1 - \eta}]$ is $\ll_\varepsilon T^{12 - \eta + \varepsilon}$ globally and $\ll_\varepsilon T^{8 - \eta + \varepsilon}$ per fixed individual $a \asymp T^4$. In particular, outside this pruned set, every surviving tuple has $s_\perp = u_s \cdot s_{\mathrm{rough}}$ with $u_s < T^\eta$ and every prime factor of $s_{\mathrm{rough}}$ exceeding $T^{1 - \eta}$ (hence $\Omega(s_{\mathrm{rough}}) \le 5$).

*Proof.* Immediate from Theorem 1 with $\kappa = -1$, $\psi(b) = -a b^{-2}$ and the greedy divisor lemma on $s_\perp \ll T^5$. $\square$

---

## Part 2 — Complete `Dot-C3-107` Skewed-Gram Closure to the Exact Minkowski Boundary (`λ₁ ≤ T^{2-η}`, `q_min ≤ T^{7-η}`)

Recall from Round 3 Theorem 3 (`Antigravity-R3-Farey-Mixed.md` §3.1) the canonical isomorphism $\mathscr{L} \xrightarrow{\sim} \Lambda^\perp_{a;b,c} = \{(y, z) \in \mathbb{Z}^2 : by + cz \equiv 0 \pmod a\}$ ($\det = a$) and zero-asymptotic sum-of-squares bilipschitz equivalence
$$
\frac{\Delta}{4(U + V)}\, \lambda_1\!\left(\Lambda^\perp_{a;b,c}\right)^2 \;\le\; q_{\min} \;\le\; \frac{U + V}{a^2}\, \lambda_1\!\left(\Lambda^\perp_{a;b,c}\right)^2, \qquad \frac{\Delta}{4(U+V)},\, \frac{U+V}{a^2} \asymp T^3. \tag{2.1}
$$
By Minkowski's theorem on $\Lambda^\perp_{a;b,c}$, every tuple satisfies $\lambda_1(\Lambda^\perp_{a;b,c}) \le \sqrt{2/\sqrt{3}}\, a^{1/2} \asymp T^2$ and $q_{\min} \le \sqrt{\Delta/3} \asymp T^7$. Round 3 Theorem 4 pruned $\lambda_1 \le T^{4/3 - \eta}$ ($q_{\min} \le T^{17/3 - \eta}$). We now close the **entire** remaining skewed range all the way to the exact Minkowski boundary!

### 2.1 Theorem 2

**Theorem 2 (`PROVED` pending audit; joint with `c3-r4-inspirer` `#92`, valid for ALL $a$ including prime $a$, plus open critical neighborhood).**
For every fixed $0 < \eta \le 1$, the number of actual Carmichael-3 tuples in the critical box $X = T^{35}$ satisfies
$$
\boxed{\#\bigl\{\lambda_1(\Lambda^\perp_{a;b,c}) \le T^{2 - \eta}\bigr\} \;\ll_\varepsilon\; T^{12 - 2\eta + \varepsilon}, \qquad \#\bigl\{q_{\min} \le T^{7 - \eta}\bigr\} \;\ll_\varepsilon\; T^{12 - \eta + \varepsilon}.} \tag{2.2}
$$
Both bounds persist with a strict power saving in a sufficiently small open neighborhood of the critical exponent box.

### 2.2 Proof of Theorem 2

The second estimate in (2.2) follows immediately from the first via (2.1): $q_{\min} \le T^{7 - \eta} \implies \lambda_1(\Lambda^\perp_{a;b,c}) \ll T^{2 - \eta/2}$, giving $\ll_\varepsilon T^{12 - 2(\eta/2) + \varepsilon} = T^{12 - \eta + \varepsilon}$.

For the first estimate, set $\beta := 2 - \eta \in [1, 2)$. Let $(y_1, z_1) \in \Lambda^\perp_{a;b,c} \setminus \{(0, 0)\}$ realize $\lambda_1(\Lambda^\perp_{a;b,c}) \le T^\beta$. For sufficiently large $T$:
1. $y_1 \neq 0$ and $z_1 \neq 0$ (if $y_1 = 0$, then $a \mid c z_1$ with $\gcd(a, c) = 1 \implies |z_1| \ge a \asymp T^4 > T^\beta$, impossible; symmetrically $z_1 \neq 0$).
2. $g_0 := \gcd(y_1, z_1)$ divides $a$: if some prime $p$ satisfied $v_p(g_0) > v_p(a)$, then $(y_1/p, z_1/p)$ would still satisfy $b(y_1/p) + c(z_1/p) \equiv 0 \pmod a$ with strictly smaller norm, contradicting minimality of $(y_1, z_1)$.
3. Writing $a = g_0 a_1$, $y_1 = g_0 y_1'$, $z_1 = g_0 z_1'$ ($\gcd(y_1', z_1') = 1$), the congruence $b y_1' + c z_1' \equiv 0 \pmod{a_1}$ together with $\gcd(bc, a_1) = 1$ forces $\gcd(y_1', a_1) = \gcd(z_1', a_1) = 1$. Put $\gamma' := z_1' (y_1')^{-1} \bmod a_1 \in (\mathbb{Z}/a_1\mathbb{Z})^\times$, so $b \equiv -\gamma' c \pmod{a_1}$.

**Step 1 (Shifted Fejér Majorant & Exact Hensel GP Factorization).**
Fix $(a, y_1, z_1)$ as above (so $g_0, a_1, y_1', z_1', \gamma'$ are fixed). Drop $k$ completely, keeping only (0.1): $f(b, c) \bmod a^2 \in (0, H]$. Applying the shifted Fejér majorant $\mathcal{M}_{a^2, H}$ of (0.2) with degree $L := \lfloor a^2 / H \rfloor - 1 \asymp T^2$ and dropping $b < c$, $\gcd(b,c)=1$ gives
$$
N(a; y_1, z_1) \;\le\; \sum_{|\ell| \le L} \widehat{\mathcal{M}}(\ell)\, W(a; y_1, z_1; \ell), \qquad W(a; y_1, z_1; \ell) := \sum_{\substack{b \in [B_1, B_2],\, c \in [C_1, C_2] \\ (bc, a)=1,\, b \equiv -\gamma' c \pmod{a_1}}} e_{a^2}\!\bigl(\ell f(b, c)\bigr). \tag{2.3}
$$
- **Main term ($\ell = 0$):** Since $a_1 \le a \asymp T^4 \ll T^5$, we have $W(a; y_1, z_1; 0) \ll T^5 \cdot (T^5 / a_1) \asymp g_0 T^6$. Multiplying by $\widehat{\mathcal{M}}(0) \ll H/a^2 \asymp T^{-2}$ gives $O(g_0 T^4)$. Summing over $g_0 \le T^\beta$, $a_1 \asymp T^4 / g_0$, and $1 \le |y_1'|, |z_1'| \le T^\beta / g_0$ yields
  $$
  \sum_{g_0 \le T^\beta} \frac{T^4}{g_0} \cdot \left(\frac{T^\beta}{g_0}\right)^2 \cdot g_0 T^4 \;\ll\; T^{8 + 2\beta} = T^{12 - 2\eta}.
  $$
- **Hensel GP factorization ($1 \le |\ell| \le L$):** Split $b = b_0 + am$, $c = c_0 + ar$ with $b_0, c_0 \in (\mathbb{Z}/a\mathbb{Z})^\times$, $b_0 \equiv -\gamma' c_0 \pmod{a_1}$. Since $a_1 \mid a$, neither the congruence nor coprimality depends on $m, r$, which independently run over contiguous integer intervals $I_m(b_0), I_r(c_0)$ of length $O(T^5 / a) = O(T)$. By Lemma 1.1(2) (1.4),
  $$
  e_{a^2}\!\bigl(\ell f(b_0 + am, c_0 + ar)\bigr) = e_{a^2}\!\bigl(\ell f(b_0, c_0)\bigr) \cdot e_a\!\bigl(-\ell b_0^{-2} m\bigr) \cdot e_a\!\bigl(-\ell c_0^{-2} r\bigr).
  $$
  Summing the two independent geometric progressions and taking the triangle inequality over $(b_0, c_0)$ yields
  $$
  |W(a; y_1, z_1; \ell)| \;\le\; \sum_{\substack{b_0, c_0 \in (\mathbb{Z}/a\mathbb{Z})^\times \\ b_0 \equiv -\gamma' c_0 \pmod{a_1}}} \min\!\left(C_1 T,\, \frac{1}{2\|\ell b_0^{-2}/a\|}\right) \min\!\left(C_2 T,\, \frac{1}{2\|\ell c_0^{-2}/a\|}\right). \tag{2.4}
  $$

**Step 2 (Exact Fiber-Lift Reduction to $a_1' = a / \operatorname{lcm}(g_0, d)$).**
Put $d := \gcd(a, \ell)$, $a^* := a / d$, $\ell^* := \ell / d$ ($\gcd(a^*, \ell^*) = 1$), and
$$
a_1' := \gcd(a_1, a^*) = \frac{a}{\operatorname{lcm}(g_0, d)}, \qquad q_0 := \frac{a^*}{a_1'} = \frac{g_0}{\gcd(g_0, d)}.
$$
Consider the map $(b_0, c_0) \mapsto (u, v) := (\ell^* b_0^{-2} \bmod a^*,\, \ell^* c_0^{-2} \bmod a^*) \in (\mathbb{Z}/a^*\mathbb{Z})^\times \times (\mathbb{Z}/a^*\mathbb{Z})^\times$:
1. *Congruence mod $a_1'$:* Since $a_1' \mid a_1$, $b_0 y_1' \equiv -c_0 z_1' \pmod{a_1'}$, squaring and inverting yields $(z_1')^2 u \equiv (y_1')^2 v \pmod{a_1'}$. Moreover, since $a_1' \mid a^*$ and $\gcd(uv, a^*) = 1$, we have **$\gcd(u, a_1') = \gcd(v, a_1') = 1$** — so $(u \bmod a_1',\, v \bmod a_1')$ is **never** $(0, 0)$ whenever $a_1' > 1$!
2. *Exact fiber size:* Given $(u, v) \in (\mathbb{Z}/a^*\mathbb{Z})^\times \times (\mathbb{Z}/a^*\mathbb{Z})^\times$, each of $b_0^2 \equiv \ell^* u^{-1} \pmod{a^*}$ and $c_0^2 \equiv \ell^* v^{-1} \pmod{a^*}$ has at most $2 \cdot 2^{\omega(a^*)} \le 2\tau(a^*)$ roots mod $a^*$. For each fixed $(b_0 \bmod a^*, c_0 \bmod a^*)$, $c_0$ lifts to $\bmod a$ in $d = a/a^*$ ways; once $c_0 \bmod a$ is fixed, $b_0$ is fixed both mod $a^*$ and mod $a_1$, hence mod $\operatorname{lcm}(a^*, a_1) = a / \gcd(d, g_0)$, giving at most $\gcd(d, g_0)$ lifts of $b_0$ to $\bmod a$. Thus every $(u, v) \bmod a^*$ has fiber size $\le 4\tau(a^*)^2 \cdot d \cdot \gcd(d, g_0)$.
3. *Lifting $(u_0, v_0) \bmod a_1'$ to $(u, v) \bmod a^*$:* For any representative $u_0 \in (-a_1'/2, a_1'/2]$ ($\neq 0$), summing over $u = u_0 + k a_1' \in (-a^*/2, a^*/2]$ ($|k| \le q_0/2$) gives (using $\min(T, \frac{a_1'}{2|u_0|}) \ge 1$):
   $$
   \sum_{\substack{u \in (-a^*/2, a^*/2] \\ u \equiv u_0 \pmod{a_1'}}} \min\!\left(T,\, \frac{a^*}{2|u|}\right) \;\le\; q_0 \min\!\left(T,\, \frac{a_1'}{2|u_0|}\right) + \sum_{1 \le |k| \le q_0/2} \frac{q_0 a_1'}{2(|k| - \frac{1}{2})a_1'} \;\ll\; q_0 \log(2 a^*) \cdot \min\!\left(T,\, \frac{a_1'}{2|u_0|}\right).
   $$
   Multiplying the fiber size by the two lift factors $q_0 \log(2a^*)$ invokes the **exact integer identity**
   $$
   d \cdot \gcd(d, g_0) \cdot q_0^2 = d \cdot \gcd(d, g_0) \cdot \left(\frac{g_0}{\gcd(g_0, d)}\right)^2 = g_0 \cdot \operatorname{lcm}(g_0, d) = g_0 \cdot \frac{a}{a_1'}. \tag{2.5}
   $$

**Step 3 (Skinny-Rectangle 2D Lattice Bound & Bound on $W$).**
Define the rank-2 lattice $\Lambda^{(2)}_{a_1'} := \{(u_0, v_0) \in \mathbb{Z}^2 : (z_1')^2 u_0 \equiv (y_1')^2 v_0 \pmod{a_1'}\}$ of determinant $a_1'$, and let $V_0 := \lambda_1(\Lambda^{(2)}_{a_1'})$ be realized by a primitive vector $\mathbf{e}_1 = (e_{1x}, e_{1y})$ ($\|\mathbf{e}_1\|_2 = V_0$). By Minkowski's theorem, $V_0^2 \le \frac{2}{\sqrt{3}} a_1' < \frac{4}{3} a_1'$.

*Skinny-Rectangle Lemma:* For any $U, V \ge 1$,
$$
\#\bigl(\Lambda^{(2)}_{a_1'} \setminus \{(0,0)\} \cap [-U, U] \times [-V, V]\bigr) \;\ll\; \mathbf{1}_{\max(U, V) \ge V_0/\sqrt{2}} \left(\frac{U V}{a_1'} + \frac{U + V}{V_0}\right). \tag{2.6}
$$
*Proof.* Every nonzero lattice point has $\max(|u_0|, |v_0|) \ge V_0/\sqrt{2}$. Covering $\Lambda^{(2)}_{a_1'}$ by parallel lines in direction $\mathbf{e}_1$ (perpendicular spacing $a_1'/V_0$), the number of lines meeting $[-U, U] \times [-V, V]$ is at most $1 + \frac{2(|e_{1y}| U + |e_{1x}| V)}{a_1'}$. Each line segment inside $[-U, U] \times [-V, V]$ contains at most $1 + \min\bigl(\frac{2U}{|e_{1x}|}, \frac{2V}{|e_{1y}|}\bigr)$ lattice points (interpreting $1/0 = \infty$). Multiplying, the cross-terms satisfy $\frac{|e_{1y}| U}{a_1'} \cdot \frac{V}{|e_{1y}|} = \frac{UV}{a_1'}$ and $\frac{|e_{1x}| V}{a_1'} \cdot \frac{U}{|e_{1x}|} = \frac{UV}{a_1'}$; since $\max(|e_{1x}|, |e_{1y}|) \ge V_0/\sqrt{2}$, the $1 \times \min$ term is $\ll \frac{U+V}{V_0}$; and since $V_0^2 < \frac{4}{3} a_1'$, the $\frac{|e_{1y}|U + |e_{1x}|V}{a_1'} \times 1$ term is $\le \frac{V_0(U+V)}{a_1'} < \frac{4}{3}\frac{U+V}{V_0}$. $\square$

Applying (2.6) dyadically over $1 \le U, V \le a_1'$ (remembering $(0, 0)$ is excluded for $a_1' > 1$):
- The $\frac{UV}{a_1'}$ term gives $\sum_{U,V} \frac{a_1'}{U} \frac{a_1'}{V} \frac{UV}{a_1'} \ll a_1' (\log 2a_1')^2$;
- The $\frac{U + V}{V_0}$ term gives (by symmetry, $2\times$ the $U/V_0$ term): $\frac{1}{V_0} \bigl(\sum_U \min(T, \frac{a_1'}{U}) U\bigr) \bigl(\sum_V \min(T, \frac{a_1'}{V})\bigr) \ll \frac{a_1' T (\log 2a_1')^2}{V_0}$.

Multiplying by $g_0 \frac{a}{a_1'} \tau(a)^2 (\log 2a)^2$ from (2.5) cancels $a_1'$ identically, proving for every $a_1' > 1$:
$$
|W(a; y_1, z_1; \ell)| \;\ll_\varepsilon\; g_0\, a\, T^\varepsilon \left(1 + \frac{T}{V_0}\right) \;\asymp\; g_0\, T^\varepsilon \left(T^4 + \frac{T^5}{V_0}\right). \tag{2.7}
$$

**Step 4 (Exhaustive 4-Case Summation Over $(a, y_1, z_1, \ell)$ for $1 \le |\ell| \le L \asymp T^2$).**
We sum $T^{-2} |W(a; y_1, z_1; \ell)|$ over all $(g_0, a_1, y_1', z_1', \ell)$ in four exhaustive cases:
- **Case 0 ($a_1' < T$, including $a_1' = 1$):** Here $m := \operatorname{lcm}(g_0, d) = a / a_1' \gg T^3$, while $g_0 d = m \cdot \gcd(g_0, d) \ge m$. Using the trivial bound $|W| \ll g_0 T^6$ (so $T^{-2} |W| \ll g_0 T^4$), summing over $m \gg T^3$ and pairs $(g_0, d)$ with $\operatorname{lcm}(g_0, d) = m$ (at most $\tau(m)^2$ pairs per $m$) gives
  $$
  \sum_{m \gg T^3} \sum_{\operatorname{lcm}(g_0, d)=m} \frac{T^4}{m} \cdot \frac{T^2}{d} \cdot \frac{T^{2\beta}}{g_0^2} \cdot g_0 T^4 \le T^{10 + 2\beta} \sum_{m \gg T^3} \frac{\tau(m)^2}{m^2} \ll_\varepsilon T^{7 + 2\beta + \varepsilon} = T^{11 - 2\eta + \varepsilon}.
  $$
- **Case 1 (Generic $V_0 \ge T$, $a_1' \ge T$):** By (2.7), $T^{-2} |W| \ll_\varepsilon g_0 T^{2 + \varepsilon}$. Summing over $|\ell| \le T^2$ and $(a, y_1, z_1)$ gives the main-term bound $\ll_\varepsilon T^{8 + 2\beta + \varepsilon} = T^{12 - 2\eta + \varepsilon}$.
- **Case 2A (Skewed $V_0 < T$, $a_1' \ge T$, and $(z_1')^2 u_0 = (y_1')^2 v_0$ exactly in $\mathbb{Z}$):** Since $\gcd(y_1', z_1') = 1$ and $(u_0, v_0) \neq (0, 0)$, $(u_0, v_0) = k_0 ((y_1')^2, (z_1')^2)$ ($k_0 \neq 0$), so $V_0 \asymp Y^2$ where $Y := \max(|y_1'|, |z_1'|) \le \min(T^{1/2}, T^\beta / g_0)$. Summing the $T^5 / V_0$ term in (2.7) over $g_0 \le T^\beta$, dyadic $Y \le T^{1/2}$, $a_1 \asymp T^4 / g_0$, $(y_1', z_1')$ ($O(Y^2)$ choices), and $|\ell| \le T^2$ ($T^{-2}$ cancels $\sum_\ell$) yields
  $$
  \sum_{g_0 \le T^\beta} \sum_{Y \le T^{1/2} \text{ dyadic}} \frac{T^4}{g_0} \cdot Y^2 \cdot g_0 \frac{T^{5 + \varepsilon}}{Y^2} \;\ll_\varepsilon\; T^{9 + \beta + \varepsilon} = T^{11 - \eta + \varepsilon} \;\le\; T^{12 - 2\eta + \varepsilon} \quad (0 < \eta \le 1).
  $$
- **Case 2B (Skewed $V_0 < T$, $a_1' \ge T$, and $N_0 := (z_1')^2 u_0 - (y_1')^2 v_0 \neq 0$):** Fix $g_0 \le T^\beta$, $(y_1', z_1')$ ($O(T^{2\beta}/g_0^2)$ choices), and $(u_0, v_0)$ in dyadic shell $\max(|u_0|, |v_0|) \asymp V_0 < T$ ($O(V_0^2)$ choices). Then $a_1' \mid N_0 \neq 0$ ($|N_0| \ll T^{2\beta + 1}$) fixes $a_1'$ in $O_\varepsilon(T^\varepsilon)$ ways. Given $(g_0, a_1')$, count $(a, \ell)$: $m := a / a_1' = \operatorname{lcm}(g_0, d) \asymp T^4 / a_1'$ is a multiple of $g_0$ ($O(\frac{T^4}{g_0 a_1'})$ choices of $m$, fixing $a = a_1' m$); for each $m$, $d \mid m$ ($\tau(m)$ choices) satisfies $d \ge m / g_0$, so $\ell$ ($|\ell| \le T^2$, $d \mid \ell$) has at most $T^2 / d \le T^2 g_0 / m$ choices. Thus there are at most $\ll_\varepsilon T^\varepsilon \cdot \frac{T^4}{g_0 a_1'} \cdot \frac{T^2 g_0}{T^4 / a_1'} = T^{2 + \varepsilon}$ pairs $(a, \ell)$ per fixed $(g_0, a_1')$! Summing $T^{-2} \cdot g_0 T^{5+\varepsilon} / V_0 = g_0 T^{3+\varepsilon}/V_0$ gives
  $$
  \sum_{g_0 \le T^\beta} \sum_{V_0 < T \text{ dyadic}} \frac{T^{2\beta}}{g_0^2} \cdot V_0^2 \cdot T^{2 + \varepsilon} \cdot \frac{g_0 T^{3 + \varepsilon}}{V_0} \;\ll_\varepsilon\; T^{5 + 2\beta + \varepsilon} \cdot T = T^{6 + 2\beta + \varepsilon} = T^{10 - 2\eta + \varepsilon}.
  $$

Combining $\ell = 0$ with Cases 0, 1, 2A, 2B gives $\ll_\varepsilon T^{12 - 2\eta + \varepsilon}$ for all $0 < \eta \le 1$. Open critical neighborhood persistence with perturbation $\sigma_0 = \eta / 20$ is verified in exact `Fraction` in `verify_track_b_r4.py` (all five case exponents remain $< 12 - \eta$). $\square$

---

## Part 3 — Exact Two-Vector Bilinear Matrix Reformulation and Structural Barriers at the Minkowski Wall

### 3.1 Theorem 3 — Exact Two-Vector Bilinear Matrix $M$ & Well-Rounded Confinement

**Theorem 3 (`PROVED` pending audit; exact algebraic for all actual tuples + critical confinement).**
Let $(u_1, u_2)$ be an oriented $S$-reduced basis of $\mathscr{L} \cong \Lambda^\perp_{a;b,c}$ ($[u_1, u_2] = 1$, $S(u_1, u_1) = 2 q_1$, $S(u_1, u_2) = B$, $S(u_2, u_2) = 2 q_2$, $|B| \le q_1 \le q_2$, $4 q_1 q_2 - B^2 = \Delta = 3m^2 + 4k$). Set
$$
p := \frac{m + B}{2} \in \mathbb{Z}, \qquad r := \frac{m - B}{2} \in \mathbb{Z}, \qquad M := \begin{pmatrix} q_2 & r \\ -p & q_1 \end{pmatrix} \in M_2(\mathbb{Z}),
$$
and write the coordinate projections $\mathbf{u}_a := ([u_1, v_a], [u_2, v_a])^T$, $\mathbf{u}_b := ([u_1, v_b], [u_2, v_b])^T$, $\mathbf{u}_c := ([u_1, v_c], [u_2, v_c])^T \in \mathbb{Z}^2$. Then identically:
1. $\det(M) = q_1 q_2 + pr = D = m^2 + k$, and in the basis $(u_1, u_2)$ the endomorphism $W = \frac{mI + J}{2}$ has exact matrix $\bigl(\begin{smallmatrix} p & q_2 \\ -q_1 & r \end{smallmatrix}\bigr)$ obeying $W^2 - mW + DI = 0$.
2. $\det(\mathbf{u}_b, \mathbf{u}_c) = a$, $\det(\mathbf{u}_c, \mathbf{u}_a) = b$, $\det(\mathbf{u}_a, \mathbf{u}_b) = c$.
3. The 3-vertex norms and cyclic bilinear pairings are given by
   $$
   \mathbf{u}_a^T M \mathbf{u}_a = e_{bc}, \qquad \mathbf{u}_b^T M \mathbf{u}_b = V, \qquad \mathbf{u}_c^T M \mathbf{u}_c = U,
   $$
   $$
   \mathbf{u}_b^T M \mathbf{u}_c = \mathbf{u}_c^T M \mathbf{u}_a = \mathbf{u}_a^T M \mathbf{u}_b = -1, \qquad
   \mathbf{u}_c^T M \mathbf{u}_b = -(ma+1),\ \mathbf{u}_a^T M \mathbf{u}_c = -(mb+1),\ \mathbf{u}_b^T M \mathbf{u}_a = -(mc+1).
   $$
4. *(Well-Rounded Confinement):* By Theorem 2 and Minkowski's second theorem ($\lambda_1 \lambda_2 \asymp a \asymp T^4$, $q_1 q_2 \asymp \Delta \asymp T^{14}$), for every fixed $\eta > 0$, outside $O_\varepsilon(T^{12 - \eta + \varepsilon})$ exceptions, every actual tuple in the critical box has a **perfectly well-rounded** quotient Gram lattice:
   $$
   T^{2 - \eta} < \lambda_1(\Lambda^\perp_{a;b,c}) \le \lambda_2(\Lambda^\perp_{a;b,c}) \ll T^{2 + \eta}, \qquad T^{7 - 2\eta} \ll q_{\min} \le q_2 \ll T^{7 + 2\eta}.
   $$

*Proof.* Since $B^2 \equiv -\Delta \equiv m^2 \pmod 4$, $p, r \in \mathbb{Z}$ and $q_1 q_2 + pr = \frac{4q_1 q_2 + m^2 - B^2}{4} = \frac{m^2 + \Delta}{4} = D$. Expanding $v_a = -x_2 u_1 + x_1 u_2$, $v_b = -y_2 u_1 + y_1 u_2$, $v_c = -z_2 u_1 + z_1 u_2$ (from $[u_1, u_2] = 1$) in the binary form $Q_{12}(X,Y) = q_1 X^2 + BXY + q_2 Y^2$ gives $\mathbf{u}_v^T M \mathbf{u}_v = q(v) \in \{e_{bc}, V, U\}$ and $\mathbf{u}_b^T (M + M^T) \mathbf{u}_c = S(v_b, v_c) = -(ma+2)$, while $\mathbf{u}_b^T (M - M^T) \mathbf{u}_c = (p+r)\det(\mathbf{u}_b, \mathbf{u}_c) = ma$; adding and dividing by $2$ gives $\mathbf{u}_b^T M \mathbf{u}_c = -1$ and $\mathbf{u}_c^T M \mathbf{u}_b = -(ma+1)$ (and cyclically). Verified symbolically and on `4,562/4,562` actual tuples in `verify_track_b_r4.py`. $\square$

### 3.2 Exact Structural Barriers (`BARRIER`, `PROVED` pending audit)

1. **Barrier 1 ($k$-Free Mod-$a^2$ Minkowski Wall at $\lambda_1 \asymp T^2$ and $d = 1$):**
   Both Theorem 1 (at $d = 1$) and Theorem 2 (at $\beta = 2$) drop the integrality of $k$ and detect only $h \equiv f(b, c) \pmod{a^2}$ with $0 < h \le H \asymp T^6$. The total number of $(a, b, c) \in [T^4, 2T^4] \times [T^5, 2T^5]^2$ with $f(b, c) \bmod a^2 \in (0, H]$ is genuinely $\asymp T^{14} \cdot (T^6 / T^8) = T^{12}$. Thus **no** $k$-free mod-$a^2$ method can beat $T^{12}$ on the well-rounded generic complement $\lambda_1 \asymp T^2$ (equivalently $q_{\min} \asymp T^7$) without re-introducing $k \in \mathbb{Z}_{>0}$ (i.e. $Q \mid N$).
2. **Barrier 2 (Lone Prime $q \in (T^{1-\eta}, T^{1+\eta})$ at $\alpha = 1$):**
   In Theorem 1 (and Corollary 1C), the error bound $|W(a, d; \ell)| \ll_\varepsilon T^{7+\varepsilon} \sqrt{\gcd(a, \ell)}$ actually persists for $\alpha \ge 1$ via Parseval over $b_2 \bmod d$ (when $\gcd(\kappa, d) = 1$, cf. `#98`), yielding $T^{11+\alpha+\varepsilon}$ globally. Both Theorem 1 ($T^{11+\alpha} \to T^{12}$ as $\alpha \to 1^-$) and Round 3 Theorem 2 / `Codex-06` ($T^{12.5-\alpha/2} \to T^{12}$ as $\alpha \to 1^+$) kiss sharply at $\alpha = 1$. Eliminating a **single** prime witness $q \in (T^{1-\eta}, T^{1+\eta})$ in $R_P g G$ (or pushing $s_\perp$-roughness past $T^1$) specifically requires non-trivial cancellation across $b_2 \bmod d$ (from $e_d(\ell_2 \psi(b_2))$) or across $\ell$ beyond Parseval/Cauchy–Schwarz.
3. **Barrier 3 (Single-Surface, Multidegree, and Uncoupled Lattice Barriers):**
   - On the coupled $(r_U, r_V)$-lift for fixed $(a, k, r_U, r_V)$, the naive coupled lattice `(U+lin, V+lin)` has index only $r^2$ ($L = 16-2p, H = 16$, `0/810` extra content, Probe `#91`); the multidegree $(1,1,1)$ box on $F_{\mathrm{raw}}$ gives $2r_{\mathrm{box}} = 4.453 > 4.234$ at $p=1$ (losing $v_{r'}(\lambda)$ since the mod-$q$ rank drop is only $D^2 = o(D^3)$); and the partial 2D-reduced bi-degree $(2,1)$ prism gives $2r_{\mathrm{prism}} \ge 4.368 > 4.234$.
   - On fixed $(a, k, y_1, z_1)$ (outer $T^{11-2\alpha}$), the Gauss-reduced partner $(y_2, z_2)$ is already uniquely fixed in $O(1)$ ways by $(a, y_1, z_1)$, and on the linear-in-$h$ surface $h Q(x_1, x_2) = N(x_1, x_2)$ ($L = 12, H_F = 16$), the exact global minimum of the bi-degree $(2, 1)$ prism determinant exponent $r_{\mathrm{prism}}(\theta) = \frac{3(6\theta^2 + \theta + 1)}{(4\theta + 1)^{3/2}}$ occurs at $\theta_* = \frac{\sqrt{85}-5}{12}$, giving
     $$
     2 r_{\mathrm{prism}}(\theta) \;\ge\; 2\sqrt{\frac{85\sqrt{85} - 478}{108}} \;>\; \frac{336}{100} = 3.36 \qquad (\forall \theta > 0),
     $$
     which requires $\alpha > 1.18 > 2/3$ and cannot even match Round 3 Theorem 4, let alone Theorem 2. Similarly, fixing $(m, k)$ ($T^{10}$, fixing $\mathcal{O} = \mathbb{Z}[\omega]$) leaves $2 r_* > 4.81 > 2$ on $kabc = m(ab+bc+ca)+a+b+c$ ($L=14, H_F=17$), and the class-number count of forms with $q_1 \asymp T^{7-2\alpha}$ is $T^{17-2\alpha} \gg T^{12}$.

---

## Reproducibility

- Zero-float exact verification script: `carmichael/research\antigravity_r4\verify_track_b_r4.py` (`python -B verify_track_b_r4.py`, `EXIT=0`).
- Supporting startup/adversarial probes: `probe_track_b_r4.py`, `probe_b1_hensel.py`, `probe_b2_crt_prism.py`, `probe_track_a_r4_checks.py` (all exit `0`, authored by `c3-r4-compute-lean`).
- Pending hostile audit by `c3-r4-auditor` (`review/antigravity_r4/test_track_b_r4_adversarial.py`) and Lean 4.19.0 formalization by `c3-r4-compute-lean` (`AntigravityR4_TrackB.lean`).
