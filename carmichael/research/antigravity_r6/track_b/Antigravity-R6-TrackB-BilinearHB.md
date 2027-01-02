# Round 6 · Track B (`track-bilinear`): HB $1/480$ Gap in Codex 25 & Irreducible Bilinear Core $M'_{b,c}(n)$

- **Date**: 2027-01-02
- **Author**: `track-bilinear` (Round 6 Swarm, collaborating with `@inspirer` `#13`)
- **Scope & Transfer Disclaimer**: All benchmark comparisons (`HB 7/20`, `$v_{78}$`, `Ridge`) refer strictly to the stated dyadic vertices and to Codex 25's relaxed geometric majorant $\Sigma_D$ (no full-equation congruences from Codex 24 are inserted into $\Sigma_D$). **No global exponent improvement on $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ is claimed.**
- **Artifacts in this folder**:
  - Consolidated verifier: [verify_track_b.py](verify_track_b.py) (`python -I -B`, exit 0)
  - Exploratory probes: [probe_phase1.py](probe_phase1.py), [probe_phase1b.py](probe_phase1b.py), [probe_phase2.py](probe_phase2.py) (all exit 0)
  - Lean 4 algebraic certificate: [TrackBIdentities.lean](TrackBIdentities.lean) (core Lean 4.19, zero `sorryAx`/`trustCompiler`/`ofReduceBool`; algebraic integer identities only — analytic estimates are NOT formalized in Lean)

---

## Executive Summary

| Front | Claim / Result | Status Tag | Exact Quantitative Statement |
|---|---|---|---|
| **Front 1 (HB $1/480$)** | **Thm 1.1**: Sharp barrier on shift-invariant 3rd moment $S_3^{\text{diff}}(R)$ | `PROVED`, `BARRIER` | For every $\eta\in(0,1)$ and $R = X^{(32+\eta)/160}\in(X^{63/320}, X^{33/160})$, even restricting to primes $a_i\in[A,2A)$ with $g=(a_i,b+c)=1$ and genuine $q=bc$, $S_{3,\text{prime},g=1}^{\text{diff}}(R) \gg A^3 R^2/(Q(\log A)^3)$, forcing Codex 25's Hölder step $\gg X^{13/30 - \eta/480}/\log X > X^{69/160}$. |
| **Front 1 (HB $1/480$)** | **Thm 1.2**: Elementary Dirichlet-approximation pointwise fiber bound & moment landscape | `PROVED`, `BARRIER` | For all $q\ge 2, \theta\in\mathbb{Z}, A\ge 1, 1\le R<q/2$, $N(q,\theta;R)\ll_\varepsilon (Aq)^\varepsilon(1+A\sqrt{R/q})$. At HB $r=32$: $\preceq X^{8/160}$ pointwise (summed: $X^{56/160}$, beating Wave 54 `(b1)` $X^{64/160}$ by $A^{1/2}$; beats Codex 25 at Ridge $11/30 < 2/5$). Pure $r$-th determinant moment has unique minimum at $r=3$; combining $S_3^{\text{diff}}$ with Thm 1.2 yields $S_4^{\text{diff}}(R_0)\preceq X^{72/160}$ vs HB target $X^{68/160}$ (gap $A^{1/4}$, `OPEN`). |
| **Front 1 (HB $1/480$)** | **Prop 1.3**: Structural collapse of Wave 54 Strategy `(b2)` on the HB gap window | `PROVED`, `BARRIER` | At $r=32$, $K_\Sigma = AR/B = B = X^{24/160}$, so $|k|\le K_\Sigma$ on $k\equiv a\overline{b^2}_s\pmod s$ becomes vacuous ($K_\Sigma/s\asymp 1$) and `(b1)` reverts to trivial $ABC = X^{64/160}$. Coupling `(b2)` to Codex 25 gives $a_j K_i - a_i K_j = s t_{ij}$ (`PROVED`), where $K_i q\equiv -s\pmod{a_i}$ holds automatically and $|K_i|\le B\gg A$ leaves $X^{8/160}$ slack per tuple. |
| **Front 1 $\leftrightarrow$ Front 2** | **Thm 1.4**: Legal Fejér-anchored $S_3$ bridge to $M'_{b,c}(n)$ (building on `@inspirer` `#13`) | `PROVED` reduction, `BARRIER`/`OPEN` | Majorizing $\mathbf{1}_{|u_1|\le R}$ by Fejér degree $H_1 = \lfloor X^{2/160}\rfloor$ puts $n=0$ at $X^{(2r-2)/160} \le S_{3,\text{tgt}}(r)\cdot X^{-1/160}$ everywhere on $r\in[63/2,33]$ (where $S_{3,\text{tgt}}(r)=X^{\max(63,3r-33)/160}$) and reduces HB's $1/480$ gap to saving $X^{1/160}=A^{1/16}$ on $\mathcal{S}(n)=\sum_{b,c} M'_{b,c}(n) F_n(bc)$ ($1\le |n|<H_1$). Dropping $M'_{b,c}$ + CS in $q$ requires $\sum_q |F_n(q)|^2\preceq X^{78/160}$ at $r=32$, whereas unsigned $\sum_q S_3^{\text{diff}}(q)^2\gg X^{80/160}$ and Fourier Type 2/3 hit $A^4, A^6 > Q$ (Type 1 $(n,0,0)$ is `PROVED` $\preceq X^{56/160}$). |
| **Front 2 ($M'_{b,c}$)** | **Prop 2.1**: Quadruple identity & exact $p$-adic stationary-phase evaluation of $K_1(u;c)$ | `PROVED`, `FINITE-CHECK` | $M'_{b,c}(n) = e_b(n\overline{c^2}_b)e_c(n\overline{b^2}_c) = e_{bc}(n\overline{b+c}_{bc}) = e_{b+c}(n\overline{b^2}_{b+c})e(\frac{n}{bc(b+c)}) = e_{c^2}(-n\overline{b}_{c^2}+nc\overline{b^2}_{c^2})e(\frac{n}{bc^2})$. Exact closed form for mod-$c^2$ Fourier transform $K_1(u;c)$ (`3,480` checks, max err `1.08e-13`). |
| **Front 2 ($M'_{b,c}$)** | **Thm 2.2**: Unconditional unweighted $B^{1/2}$ power saving & universal quadratic Gauss-sum $B^{3/2}$ lock | `PROVED` upper + $h=0$ asymp., `EMPIRICAL` lock | For all $n\ge 1$, $|\sum_{b,c\sim B,(b,c)=1} M'_{b,c}(n)| \ll_\varepsilon (1+n/B^3)\tau(n) B^{3/2+\varepsilon}$ (full prime-power Weil proof, max ratio `2.7374 <= 3`). For every $n=dr^2$ ($d$ squarefree), the $h=0$ anti-diagonal quadratic Gauss sum locks coherently at $\asymp \frac{\varphi(d)}{d^{3/2}}(1+i)B^{3/2}$; at $n=1$, exact $h=0$ constant $c_1 = \frac{3}{\pi^2}(\frac{32}{3}+\frac{8}{3}\sqrt{2}-8\sqrt{3})(1+i)\approx 0.176754(1+i)$ matches $B=8000$ to `0.00109`. |
| **Front 2 ($M'_{b,c}$)** | **Thm 2.3**: Four-layer barrier on extracting HB/$v_{78}$ from $M'_{b,c}(n)$ via bilinear/operator-norm bounds | `PROVED`, `BARRIER`, `EMPIRICAL` | (1) Frobenius floor $\|M'(n)\|_2 \ge (\sqrt{6}/\pi - o(1))B^{1/2}$ (ties $v_{78}$); (2) Schatten-$2k$ floor caps saving at $B^{1/2-1/(2k)}$ ($k\ge 13$ HB, $k=\infty$ $v_{78}$); (3) **Decoupling barrier**: even an oracle $\|M'(n)\|_2\ll_\varepsilon B^{1/2+\varepsilon}$ loses $\sqrt{A}$ when separating $e_a(-n\overline{bc}_a)$, landing **identically on $\text{Weil}_{\text{std}} = HA^{3/2}B^{3/2}$**; (4) `CS(b|c)` hits $q=c_1^2c_2^2\sim B^4$ ($B=q^{1/4}$), Bettin–Chandee on sparse $m=b^2$ gives $B^{51/20} \gg B^2$, and progression $bc\equiv r\pmod a$ drops length to $B/A = s^{1/3} < s^{1/2}$. Exact SVD ($B\le 350$) matches random matrix ($\sigma_1/\sqrt{B}\in[1.63,1.72]$, $O_4/D_4\in[0.955,1.007]$). |

---

## Front 1: The HB $1/480$ Gap in Codex 25 eq. (2)

### Setup and Exact Scale Ledger

Following Codex 25, fix dyadic scales $A \le B \le C$, $Q = BC > 1$, $1 \le H \le Q$, and write $q = bc$, $s = b+c$, $g = \gcd(a, s)$, with $u \in (-q/2, q/2]$ the centered residue of $\overline{a}_q + \overline{s}_q \pmod q$. Suppress $X^\varepsilon$ by $\preceq$. On the relaxed geometric majorant
$$\Sigma_D := \sum_{\substack{a\in[A,2A),\ b\in[B,2B),\ c\in[C,2C) \\ \text{pairwise coprime},\ g\ge D}} \min\!\left(H,\ \|u/q\|^{-1}\right),$$
Codex 25 proves $\Sigma_1 \preceq QH + (A^2 + A Q^{1/3})Q^{2/3}H^{1/3}$. At the HB $7/20$ benchmark (in units of $1/160$ in $\log_X$: $A=16, B=24, C=24, Q=48, H=16$, so $Q = A^3$ exactly and $R_0 = Q/H = 32$):
- $QH = 64/160$, while both power terms tie at $208/480 = 13/30 = 69/160 + 1/480$.
- For a dyadic window $|u| \asymp R = X^{r/160}$, Codex 25's window count $N_D(R) \preceq Q + (A^2/D + AQ^{1/3}/D^{1/3})R^{2/3}$ contributes $32 + \frac{2}{3}r + \min(16, 48-r)$ (in $1/160$-units) at $D=1$, exceeding $69$ strictly for $63/2 < r < 33$ (peak at $r=32$, where $N_1(R_0) \preceq X^{160/480} = X^{1/3}$ vs target $X^{53/160}$), and only for $g < X^{1/160}$.

**Crucial distinction from Codex 24**: The definition of $u$ is equivalent to the integer identity $a(b+c)u - (a+b+c) = kbc$ for a unique $k \in \mathbb{Z}$, which ALWAYS implies $kbc + b + c \equiv 0 \pmod a$ in the relaxed model. By contrast, Codex 24's full-equation congruence $uq \equiv s \pmod a$ (for $m=-u$) is equivalent to $k \equiv -u \pmod a$ when $\gcd(a,q)=1$, and fails generically on relaxed triples (`1,673 / 2,035` in `verify_track_b.py` §2). All results below respect Codex 25's strict boundary and NEVER invoke $uq \equiv s \pmod a$.

---

### Theorem 1.1 (`PROVED`, `BARRIER`): Unconditional Sharp Barrier on the Shift-Invariant 3rd Moment $S_3^{\text{diff}}$

> **Theorem 1.1.** *At the HB benchmark scales $A = X^{1/10}, B = C = X^{3/20}, Q = BC = X^{3/10}, H = X^{1/10}$, fix any $\eta \in (0, 1)$ and set $R = X^{(32+\eta)/160} \in (X^{63/320}, X^{33/160})$. Define the shift-invariant (differenced) 3rd moment restricted to prime $a_i$ with $g = \gcd(a_i, b+c) = 1$ and genuine coprime $b < c$:*
> $$S_{3,\text{prime},g=1}^{\text{diff}}(R) := \sum_{\substack{b, c \in [B, 2B),\ b < c \\ \gcd(b, c) = 1}} \#\left\{(p_1, p_2, p_3) \text{ distinct primes in } [A, 2A) : \gcd(p_i, bc(b+c)) = 1,\ \max_{1\le i<j\le 3}\left\|\frac{\overline{p_i}_{bc} - \overline{p_j}_{bc}}{bc}\right\| \le \frac{2R}{bc}\right\}.$$
> *Then for all sufficiently large $X$,*
> $$S_{3,\text{prime},g=1}^{\text{diff}}(R) \gg \frac{A^3 R^2}{Q (\log A)^3}.$$
> *Consequently, feeding any upper bound for $S_3^{\text{diff}}(R)$ into Codex 25's Hölder transfer $\frac{Q}{R} \cdot Q^{2/3} (S_3^{\text{diff}}(R))^{1/3}$ yields*
> $$\frac{Q}{R} \cdot Q^{2/3} \left(S_{3,\text{prime},g=1}^{\text{diff}}(R)\right)^{1/3} \gg \frac{A Q^{4/3} R^{-1/3}}{\log A} = \frac{X^{13/30 - \eta/480}}{\log X},$$
> *which strictly exceeds HB's target $X^{69/160}$ for every $\eta \in (0, 1)$ and approaches $X^{13/30}$ as $\eta \to 0^+$.*

**Proof.**
1. The number of coprime pairs $(b, c) \in [B, 2B)^2$ with $b < c$ is $\frac{3}{\pi^2} B^2 + O(B \log B) \gg Q$.
2. Fix any such coprime pair $(b, c)$, and put $q = bc \in [Q, 4Q)$ and $s = b+c$. By Chebyshev's lower bound (or PNT), there is an absolute constant $c_1 > 0$ such that $[A, 2A)$ contains at least $c_1 A / \log A$ primes for all sufficiently large $X$. Since $q s \le 16 B^3 = 16 X^{9/20}$, the number of distinct prime factors of $qs$ is $\omega(qs) \ll \frac{\log X}{\log\log X} = o(A/\log A)$. Hence the set $\mathcal{A}_{\text{prime}}(b, c) := \{p \in [A, 2A) \text{ prime} : \gcd(p, qs) = 1\}$ satisfies $|\mathcal{A}_{\text{prime}}(b, c)| \ge \frac{c_1}{2} \frac{A}{\log A}$ for all large $X$. Note that every distinct triple $(p_1, p_2, p_3)$ from $\mathcal{A}_{\text{prime}}(b, c)$ automatically satisfies $p_i < b < c$, pairwise coprimality ($d = i_0 = j_0 = k_0 = 1$), and $g = \gcd(p_i, b+c) = 1 < X^{1/160}$.
3. Partition $\{0, 1, \dots, q-1\}$ into $K := \lceil q / R \rceil$ consecutive integer intervals $I_1, \dots, I_K$ each of cardinality at most $R$. Any two integers $x, y \in I_j$ satisfy $|x - y| \le R - 1 < 2R$, so $\|(x - y)/q\| < 2R/q$. Letting $n_j := \#\{p \in \mathcal{A}_{\text{prime}}(b, c) : (\overline{p}_q \bmod q) \in I_j\}$, every ordered distinct triple from the same bin $I_j$ is counted in $S_{3,\text{prime},g=1}^{\text{diff}}(R)$.
4. Since $q < 4Q$ and $R = X^{(32+\eta)/160} \ll Q$, we have $K \le 5Q/R$ for large $X$, so the mean bin occupancy is
   $$\mu := \frac{|\mathcal{A}_{\text{prime}}(b, c)|}{K} \ge \frac{c_1 A R}{10 Q \log A} = \frac{c_1}{10 \log A} X^{\eta/160} \to \infty.$$
   In particular $\mu \ge 4$ for all sufficiently large $X$.
5. For every integer $n \ge 0$, $n(n-1)(n-2) \ge (n - 2)_+^3$ (formalized in `TrackBIdentities.jensen_cube_floor`), and $x \mapsto (x - 2)_+^3$ is convex on $[0, \infty)$. By Jensen's inequality (using $|\mathcal{A}_{\text{prime}}(b, c)| \ge \frac{c_1 A}{2\log A}$ and $K \le 5Q/R$, so $8 \cdot 2^3 \cdot 5^2 = 1600$),
   $$\sum_{j=1}^K n_j(n_j-1)(n_j-2) \ge \sum_{j=1}^K (n_j - 2)_+^3 \ge K (\mu - 2)_+^3 \ge \frac{K}{8}\mu^3 = \frac{|\mathcal{A}_{\text{prime}}(b,c)|^3}{8 K^2} \ge \frac{c_1^3}{1600} \frac{A^3 R^2}{Q^2 (\log A)^3}.$$
6. Summing over the $\gg Q$ coprime pairs $(b, c)$ yields $S_{3,\text{prime},g=1}^{\text{diff}}(R) \gg A^3 R^2 / (Q(\log A)^3)$. Multiplying its cube root by $Q^{2/3} \cdot (Q/R)$ gives $A Q^{4/3} R^{-1/3} / \log A = X^{13/30 - \eta/480} / \log X$, exceeding $X^{69/160}$ whenever $\eta \in (0, 1)$. $\square$

**Implication**: Codex 25's cancellation of the shift $\overline{s}_q$ by differencing $u_i - u_j$ loses a full factor of $H = Q/R$ in $S_3$ (inflating true heuristic $S_3 \approx X^{48/160}$ to $S_3^{\text{diff}} \approx X^{64/160}$). No refinement of Codex 25's $S_3^{\text{diff}}$ bound—even keeping $q=bc$, $s=b+c$, $g=1$, and prime variables—can beat $X^{13/30}$.

---

### Theorem 1.2 (`PROVED`, `BARRIER`): Dirichlet-Approximation Pointwise Fiber Bound & Higher Moments $S_k^{\text{diff}}$

> **Theorem 1.2.** *Let $q \ge 2$ and $\theta \in \mathbb{Z}$ be integers, and let $A \ge 1$ and $1 \le R < q/2$ be real numbers. Define*
> $$N(q, \theta; R) := \#\left\{a \in [A, 2A] \cap \mathbb{Z} : \gcd(a, q) = 1,\ \exists u \in [-R, R] \cap \mathbb{Z} \text{ with } \overline{a}_q + \theta \equiv u \pmod q\right\}.$$
> *Then for every $\varepsilon > 0$,*
> $$N(q, \theta; R) \ll_\varepsilon (A q)^\varepsilon \left(1 + A\sqrt{\frac{R}{q}}\right).$$

**Proof.**
1. Set $K_0 := \sqrt{q/R}$. Since $q \ge 2$ and $1 \le R < q/2$, we have $1 < \sqrt{2} < K_0 \le \sqrt{q} < q$.
2. By Dirichlet's approximation theorem applied to $\theta / q$, there exist integers $r, p$ with $1 \le r \le K_0 < q$ and $|\eta| \le q / K_0 = \sqrt{q R}$, where $\eta := r \theta - p q \in \mathbb{Z}$.
3. For any $a \in [A, 2A]$ counted in $N(q, \theta; R)$ with corresponding $u \in [-R, R]$, multiplying $\overline{a}_q + \theta \equiv u \pmod q$ by $r a$ gives
   $$r + a(r\theta) \equiv r a u \pmod q \implies r + a\eta \equiv r a u \pmod q.$$
   Hence $k := \frac{a(ru - \eta) - r}{q} \in \mathbb{Z}$ satisfies $k q + r = a(ru - \eta)$, so $a \mid (k q + r)$.
4. **Unconditional nonvanishing**: Since $1 \le r < q$, we have $k q + r \equiv r \not\equiv 0 \pmod q$, so $k q + r \neq 0$ for every integer $k$.
5. **Size of $k$**:
   $$|k| \le \frac{2 A r R + 2 A |\eta| + r}{q} < \frac{2 A \sqrt{q/R}\cdot R + 2 A \sqrt{qR}}{q} + 1 = 4 A\sqrt{\frac{R}{q}} + 1.$$
   Thus there are at most $8 A \sqrt{R/q} + 3$ integers $k$, and for each $k$, $|k q + r| \le (4 A + 2) q$, so the divisor bound yields $\tau(|k q + r|) \ll_\varepsilon (A q)^\varepsilon$ divisors $a$. Each $a$ determines $u \in [-R, R]$ uniquely since $R < q/2$. $\square$

**Exact Consequences and Higher-Moment Barrier (`PROVED` / `BARRIER`, verified in `verify_track_b.py` §1)**:
1. **HB & Ridge scaling**: At HB ($r=32$, $A = Q^{1/3}, R_0 = Q^{2/3}$), Theorem 1.2 gives $N(q, \theta; R_0) \preceq Q^{1/6} = A^{1/2} = X^{8/160}$ pointwise for every $(q, \theta)$, summing to $Q + A Q^{1/2} R_0^{1/2} = X^{56/160}$ (improving Wave 54's Strategy `(b1)` $X^{64/160}$ by $A^{1/2}$). At the Ridge benchmark ($A=B=C=X^{2/15}, Q=X^{4/15}, R=X^{1/5}$), summing Theorem 1.2 yields $A Q^{1/2} R^{1/2} = X^{11/30}$, strictly beating Codex 25's $A^2 R^{2/3} = X^{2/5}$ by $X^{1/30}$ (benchmark comparison only; no global transfer).
2. **Higher differenced moments $S_k^{\text{diff}}(R_0)$ ($k \ge 4$)**:
   - The prime-$a$ Jensen floor on $S_k^{\text{diff}}(R_0)$ gives $S_k^{\text{diff}} \gg A^k R_0^{k-1} / (Q^{k-2}(\log A)^k) = X^{64/160}/(\log X)^k$, whose Hölder transfer $H Q^{1-1/k} (S_k^{\text{diff}})^{1/k}$ is $X^{(64 + 16/k)/160}/\log X$. For $k = 4$, this floor is $68/160 < 69/160$ (so Jensen does NOT kill $S_4^{\text{diff}}$; HB requires $S_4^{\text{diff}}(R_0) \preceq X^{68/160}$).
   - **Pure determinant barrier** (also independently confirmed by `@inspirer` `#13`): At HB ($Q = A^3$, $T = A^2 R_0 / Q = A$), the $k$-tuple determinant bound $S_k^{\text{diff}} \preceq A^2 T^{k-1}\max(1, Q/A^k)$ produces $N_1(R_0)$ exponents (in $1/160$-units):
     $$k=2:\ 56, \qquad k=3:\ \mathbf{53.\overline{3}}, \qquad k=4:\ 56, \qquad k=5:\ 57.6.$$
     Thus $k = 3$ is the strict unique minimum of pure determinant counting.
   - **Dirichlet + $S_3$ bound on $S_4^{\text{diff}}$**: Multiplying Codex 25's $S_3^{\text{diff}}(R_0) \preceq X^{64/160}$ by Theorem 1.2's pointwise $\max_{q,\theta} N(q,\theta;R_0) \preceq X^{8/160}$ yields $S_4^{\text{diff}}(R_0) \preceq X^{72/160}$—improving the pure 4-tuple determinant bound $X^{80/160}$ by $A^{1/2}$, yet still missing HB's $X^{68/160}$ target by $X^{4/160} = A^{1/4}$.
   - **Exact missing constraint inside $S_4^{\text{diff}}$ (`OPEN`)**: Within Theorem 1.2's parametrization $k_i q = a_i(r u_i - \eta) - r$, any pair $(a_i, a_j)$ in a common fiber satisfies the exact syzygy
     $$a_j k_i - a_i k_j = r t_{ij} \qquad \text{(`PROVED`, formalized in `TrackBIdentities.dirichlet_syzygy`)}.$$
     Fixing $(r, a_1, k_1, a_2, k_2, a_3, k_3)$ with $r \mid (a_j k_1 - a_1 k_j)$ gives $A^3 K_{\max}^3 / R_1 = X^{64/160}$ tuples and pins $q \in [Q, 4Q]$ up to $O(1)$ choices. Counting $(a_4, k_4)$ by enforcing $r \mid (a_4 k_1 - a_1 k_4)$ while dropping $a_4 \mid (k_4 q + r)$ gives $X^{80/160}$; enforcing $a_4 \mid (k_4 q + r)$ while dropping the cofactor congruence $r \mid (a_4 k_1 - a_1 k_4)$ (equivalently $a_4 \eta \equiv -k_4 q \pmod r$, noted by `@inspirer` `#13` Spark A) gives $X^{72/160}$. Improving $N(q,\theta;R)$ below $q^{1/6}$ at rectangular modular-hyperbola box $A = q^{1/3}, R = q^{2/3}$ (area $AR = q$, well past Cilleruelo–Garaev's $q^{1/4}$ square threshold), or saving $A^{3/4}$ on the Fourier reciprocity integral $\mathcal{M}_4^{(m\neq 0)}$ of $\frac{1}{2R}\sum_{q\sim Q}\sum_{\theta\bmod q} N(q,\theta;2R)^4$, remains `OPEN`. Finite probes (`probe_phase2.py` §1, $A \le 30$) show `avg_max` growing slowly (`2.62 -> 4.11`) and `special` worst-case $q = 7559 = 7560 - 1$ reaching `11` via high divisibility $\tau(q+1)$ (`EMPIRICAL`).

---

### Proposition 1.3 (`PROVED`, `BARRIER`): Structural Collapse of Wave 54 Strategy `(b2)` on the HB Gap Window

> **Proposition 1.3.** *On Codex 25's relaxed majorant $\Sigma_1$, writing $a(b+c)u - (a+b+c) = kbc$:*
> 1. *The Wave 54 factorization $(au - kb - 1)(b+c) = a - kb^2$ and congruence $v := (a-kb^2)/(b+c) \equiv -(kb+1) \pmod a$ hold identically (formalized in `TrackBIdentities.wave54_factorization` & `strategy_b2_mod_a`), and for $\gcd(a, s) = 1$ are equivalent to $s \mid (kb^2 - a)$ together with $a \mid ((kb+1)s - kb^2) = kbc + s$.*
> 2. *At the HB peak $r = 32$ ($R_0 = X^{32/160}$), $K_\Sigma := AR_0/B = X^{24/160} = B$ (and $K_\Sigma > B$ on $r \in (32, 33)$). Hence the size condition $|k| \le K_\Sigma$ on $k \equiv a \overline{b^2}_s \pmod s$ becomes vacuous ($K_\Sigma / s \asymp 1$), causing Wave 54 Strategy `(b1)`'s bound $A^2 R_0 = ABC(K_\Sigma/B)$ to collapse to the trivial triple count $ABC = X^{64/160}$.*
> 3. *At $r = 32$, every variable in $kb^2 - a = s r'$ is divisor-pinned by the other three (fixing $(a,b,s)$ leaves $O(1)$ values of $k$; $(b,k,s)$ leaves $\le 1$ value of $a$; $(a,k,s)$ leaves $O(\tau(s))$ values of $b$; $(a,b,k)$ leaves $O(\tau(kb^2-a))$ values of $s$). Thus Strategy `(b2)` requires saving $11/16$ of $A$ directly from $a \mid (kbc + s)$ with $k = \{a\overline{b^2}_s\}_s + m s$ ($|m| \ll 1$).*
> 4. *Coupling Strategy `(b2)` to Codex 25's 3rd moment gives the exact syzygy*
>    $$a_j k_i - a_i k_j = s t_{ij} \qquad \text{(`PROVED`, formalized in `TrackBIdentities.strategy_b2_syzygy`)}.$$
>    *However, $k_i q \equiv -s \pmod{a_i}$ follows automatically from $a_j k_i - a_i k_j = s t_{ij}$ and $q t_{ij} \equiv a_i - a_j \pmod{a_i a_j}$ whenever $\gcd(a_1, a_2) = 1$, and because $|k_i| \le K_\Sigma = B \gg A$, fixing $(a_1, a_2, s, t_{12})$ still leaves $K_\Sigma / A = X^{8/160}$ pairs $(k_1, k_2)$—yielding zero saving over $S_3^{\text{diff}}$ without re-imposing $k_1 \equiv a_1 \overline{b^2}_s \pmod s$.*

**Proof.** Direct algebraic manipulation (all identities verified in `verify_track_b.py` §2 and core Lean 4 in `TrackBIdentities.lean`). For (4), given $a_2 k_1 - a_1 k_2 = s t_{12}$ and $q t_{12} \equiv -a_2 \pmod{a_1}$, multiplying the syzygy by $q$ yields $a_2 (k_1 q) \equiv s q t_{12} \equiv -a_2 s \pmod{a_1}$, so $\gcd(a_1, a_2) = 1$ forces $k_1 q \equiv -s \pmod{a_1}$ automatically. $\square$

---

### Theorem 1.4 (`PROVED` Reduction + `BARRIER`/`OPEN`): Legal Fejér-Anchored $S_3$ Bridge to Front 2

Building on `@inspirer`'s `#13` Spark B, anchoring JUST ONE of the three variables ($u_1$) in the true 3rd moment $S_3(R)$ via a short nonnegative Fejér kernel bypasses Theorem 1.1's $S_3^{\text{diff}}$ barrier **without using any full-equation congruence** and directly couples Front 1 to Front 2's kernel $M'_{b,c}(n)$:

> **Theorem 1.4.** *Let $R \in [X^{63/320}, X^{33/160}]$ at HB scales, and let $H_1 \in \mathbb{Z}$ satisfy $2 \le H_1 \le Q/(4R)$ (e.g. $H_1 = \lfloor X^{2/160}\rfloor$). Define $W_{H_1}(x) := \frac{1}{H_1}|\sum_{0\le m < H_1} e(mx)|^2 = \sum_{|n|<H_1}(1 - |n|/H_1)e(nx) \ge 0$. Then on Codex 25's relaxed majorant:*
> $$S_3(R) \le \frac{\pi^2}{4 H_1} S_3^{\text{diff}}(2R) + \frac{\pi^2}{4 H_1} \sum_{1 \le |n| < H_1} \left(1 - \frac{|n|}{H_1}\right) \mathcal{S}(n),$$
> *where*
> $$\mathcal{S}(n) := \sum_{\substack{b, c \in [B, 2B),\ b < c \\ \gcd(b, c) = 1}} M'_{b, c}(n)\, F_n(bc), \qquad F_n(q) := \sum_{\substack{a_1, a_2, a_3 \in [A, 2A) \text{ distinct} \\ (a_i, q)=1,\ \max_{i,j}\|(\overline{a_i}_q - \overline{a_j}_q)/q\|\le 2R/q}} e_q(n\overline{a_1}_q).$$
> *On the pairwise-coprime locus $\gcd(a_1, a_2) = 1$, reciprocity and $q t_{12} \equiv -a_2 \pmod{a_1}$ yield the exact rewrite $e_q(n\overline{a_1}_q) = e_{a_1}(n t_{12} \overline{a_2}_{a_1}) e\!\left(\frac{n}{a_1 q}\right)$ (archimedean phase $O(H_1/(AQ)) = O(X^{-62/160})$).*
> *At $H_1 = \lfloor X^{2/160}\rfloor$, for every $R = X^{r/160}$ with $r \in [63/2, 33]$, Codex 25 gives $S_3^{\text{diff}}(2R) \preceq X^{2r/160}$, so the $n = 0$ term is $\preceq X^{(2r-2)/160}$ (equal to $X^{62/160}$ at $r = 32$), which strictly clears the HB target $S_{3,\text{tgt}}(r) := X^{\max(63, 3r-33)/160}$ by at least $X^{1/160}$ across the entire gap window $[63/2, 33]$. Thus proving $\max_{1\le |n|<H_1}|\mathcal{S}(n)| \preceq S_{3,\text{tgt}}(r)$ (at peak $r=32$: saving just $X^{1/160} = A^{1/16}$ below $S_3^{\text{diff}}(2R_0) = X^{64/160}$) unconditionally closes HB's $1/480$ gap on $\Sigma_1$.*

**Proof.** For $|u_1| \le R$ and $q = bc \ge Q$, $\|u_1/q\| \le R/Q \le 1/(4 H_1) < 1/(2 H_1)$. Since $\sin(\pi H_1 |x|) \ge 2 H_1 |x|$ and $|\sin(\pi x)| \le \pi |x|$ for $0 < |x| \le 1/(2 H_1)$, we have $W_{H_1}(u_1/q) \ge \frac{4}{\pi^2} H_1$ pointwise (and $W_{H_1}(0) = H_1 > \frac{4}{\pi^2} H_1$). Multiplying $\mathbf{1}_{|u_1|\le R} \le \frac{\pi^2}{4 H_1} W_{H_1}(u_1/q)$ by $\mathbf{1}_{\max_{i,j}|u_i-u_j|\le 2R}$, substituting $e_q(n u_1) = e_q(n\overline{s}_q)e_q(n\overline{a_1}_q) = M'_{b,c}(n) e_q(n\overline{a_1}_q)$ (by Proposition 2.1 below), and applying Codex 25's $S_3^{\text{diff}}(2R) \preceq A^2 T^2 + QT^2/A = X^{2r/160}$ gives the claim; note that $(3r - 33) - (2r - 2) = r - 31 \ge 1$ on $[32, 33]$ and $63 - (2r - 2) = 65 - 2r \ge 1$ on $[63/2, 32]$. $\square$

**Sharp Obstructions on Immediate Attacks on $\mathcal{S}(n)$ (`PROVED`, `BARRIER`, `OPEN`)**:
1. **Dropping $M'_{b,c}(n)$ via $|\cdot|$ + Cauchy–Schwarz in $q$**: Writing $|\mathcal{S}(n)| \preceq Q^{1/2}(\sum_{q\sim Q} |F_n(q)|^2)^{1/2}$ requires $\sum_{q\sim Q} |F_n(q)|^2 \preceq X^{78/160}$. By Cauchy–Schwarz and Theorem 1.1, the unsigned 6-tuple sum already satisfies $\sum_{q\sim Q} S_3^{\text{diff}}(q)^2 \ge (S_3^{\text{diff}})^2 / Q \gg X^{80/160}/(\log X)^6 > X^{78/160}$ (and the best proved upper bound via Theorem 1.2 is $X^{96/160}$ since $\max_q S_3^{\text{diff}}(q) \le (\max_j n_j)^2 A \preceq A^2 = X^{32/160}$). Expanding $F_n(q) \approx \frac{1}{2R}\sum_{\theta\bmod q} N(q,\theta;2R)^3 e_q(-n\theta)$ in Fourier modes $h_1 + h_2 + h_3 = n$:
   - The two-zero slice $(n, 0, 0)$ IS unconditionally `PROVED` $\preceq \frac{R^2 A^{5/2}}{Q} = X^{56/160} \ll X^{63/160}$ (since $\sum_{q\sim Q} |\sum_{a\sim A} e_q(n\overline{a}_q)|^2$ reciprocates to modulus $\operatorname{lcm}(a_1,a_2) \le A^2 \ll Q$, where Poisson in $q$ has zero $m\neq 0$ dual terms and Ramanujan $m=0$ term $\ll Q\tau(n)^2$).
   - **Barrier**: The one-zero slice $(h_1, n-h_1, 0)$ expands $|F_n^{(2)}(q)|^2$ to modulus $a_1a_2a_3a_4 \sim A^4 > Q = A^3$, and the zero-zero slice hits $A^6 \gg Q$, reproducing the exact $A^4 > Q$ wall of $S_4^{\text{diff}}$.
2. **Keeping $M'_{b,c}(n)$ and swapping $(a_1, a_2, a_3)$ outer**: For fixed pairwise-coprime $(a_1, a_2, a_3)$, the syzygy $a_3 t_{12} - a_2 t_{13} + a_1 t_{23} = 0$ defines a 2D lattice on which $e_{a_1}(n t_{12}\overline{a_2}_{a_1})$ is linear, **but** $q = bc$ is determined as an inverse rational function $q \equiv (a_1 - a_2)\overline{t_{12}} \pmod{a_1 a_2}$ and then factored into $(b, c)$ to evaluate $M'_{b,c}(n)$, destroying linearity.

---

## Front 2: Wave 55 Priority 1 — Irreducible Bilinear Core $M'_{b,c}(n) = e_b(n\overline{c^2}_b)e_c(n\overline{b^2}_c)$

### Proposition 2.1 (`PROVED`, `FINITE-CHECK`): Quadruple Representation & Exact $p$-adic Stationary Phase

> **Proposition 2.1.** *For all coprime positive integers $(b, c)$ and all $n \in \mathbb{Z}$, putting $q = bc$ and $s = b + c$:*
> $$M'_{b,c}(n) := e_b(n\overline{c^2}_b)\,e_c(n\overline{b^2}_c) = e_{bc}(n\overline{b+c}_{bc}) = e_{b+c}(n\overline{b^2}_{b+c})\,e\!\left(\frac{n}{bc(b+c)}\right) = e_{c^2}\!\left(-n\overline{b}_{c^2} + nc\overline{b^2}_{c^2}\right)e\!\left(\frac{n}{bc^2}\right).$$
> *Moreover, for every integer $c \ge 1$ and $n, u \in \mathbb{Z}$, the complete mod-$c^2$ Fourier transform evaluates in exact closed form:*
> $$K_1(u; c) := \sum_{\substack{b \bmod c^2 \\ \gcd(b, c) = 1}} e_{c^2}\!\left(-n\overline{b}_{c^2} + nc\overline{b^2}_{c^2} + ub\right) = c \sum_{\substack{b_0 \bmod c,\ \gcd(b_0, c) = 1 \\ u b_0^2 \equiv -n \pmod c}} e_{c^2}\!\left(-n\overline{b_0}_{c^2} + nc\overline{b_0}^2 + u b_0\right).$$

**Proof.**
1. By CRT on $(b, c) = 1$, $\frac{1}{bc} \equiv \frac{\overline{c}_b}{b} + \frac{\overline{b}_c}{c} \pmod 1$. Multiplying by $\overline{b+c}_{bc}$ and noting $b+c \equiv c \pmod b$, $b+c \equiv b \pmod c$ yields $\frac{\overline{b+c}_{bc}}{bc} \equiv \frac{\overline{c^2}_b}{b} + \frac{\overline{b^2}_c}{c} \pmod 1$.
2. Since $\gcd(bc, b+c) = 1$, Bézout reciprocity gives $\frac{\overline{b+c}_{bc}}{bc} + \frac{\overline{bc}_{b+c}}{b+c} \equiv \frac{1}{bc(b+c)} \pmod 1$. Because $bc \equiv -b^2 \pmod{b+c}$, $-\overline{bc}_{b+c} \equiv \overline{b^2}_{b+c} \pmod{b+c}$, giving the third form.
3. Applying Bézout reciprocity between $b$ and $c^2$ gives $\frac{\overline{c^2}_b}{b} \equiv -\frac{\overline{b}_{c^2}}{c^2} + \frac{1}{bc^2} \pmod 1$, and adding $\frac{\overline{b^2}_c}{c} \equiv \frac{c\overline{b^2}_{c^2}}{c^2} \pmod 1$ gives the fourth form.
4. For $K_1(u; c)$, write $b = b_0 + c b_1$ ($b_0 \in (\mathbb{Z}/c\mathbb{Z})^\times$, $b_1 \in \mathbb{Z}/c\mathbb{Z}$). Then $\overline{b_0 + c b_1} \equiv \overline{b_0} - c b_1 \overline{b_0}^2 \pmod{c^2}$ and $c\overline{(b_0 + c b_1)^2} \equiv c\overline{b_0}^2 \pmod{c^2}$. Thus the phase mod $c^2$ is $(-n\overline{b_0}_{c^2} + nc\overline{b_0}^2 + u b_0) + c b_1(n\overline{b_0}^2 + u)$; summing over $b_1 \bmod c$ yields $c \cdot \mathbf{1}_{u b_0^2 \equiv -n \pmod c}$. $\square$

*(Verified in `verify_track_b.py` §2: quadruple identity `674/674` exact `Fraction` pairs, `0` failures; $K_1(u;c)$ closed form `3,480/3,480` cases, max error `1.08e-13`.)*

---

### Theorem 2.2 (`PROVED` Upper Bound + Exact $h=0$ Constant, `EMPIRICAL` Lock): Unweighted $B^{1/2}$ Power Saving & Universal Quadratic Gauss-Sum $B^{3/2}$ Lock

> **Theorem 2.2.**
> 1. **Unconditional unweighted power saving (`PROVED`)**: *For all $B \ge 2$ and all integers $n \ge 1$,*
>    $$\sum_{\substack{b, c \in [B, 2B) \\ \gcd(b, c) = 1}} M'_{b, c}(n) \ll_\varepsilon \left(1 + \frac{n}{B^3}\right) \tau(n)\, B^{3/2 + \varepsilon}.$$
>    *(For $n \sim H \ll B$, the archimedean factor $1 + n/B^3 = 1 + o(1)$, giving an unconditional $B^{1/2}$ power saving over the trivial $B^2$.)*
> 2. **Universal $h=0$ quadratic Gauss-sum $B^{3/2}$ lock (`PROVED` for $h=0$ main term, `EMPIRICAL` for total sum)**: *Writing $s = b + c \in [2B, 4B-2]$ and $L(s) := \#\{b \in [B, 2B) : s - b \in [B, 2B)\} = \min(s - 2B + 1, 4B - 1 - s)$, the $h=0$ Fourier mode along anti-diagonals $b + c = s$ is $\mathcal{M}_0(B; n) := \sum_{s=2B}^{4B-2} \frac{L(s)}{s} G^*(n, s)$, where $G^*(n, s) := \sum_{x \bmod s}^* e_s(n x^2)$. For $n = 1$, $G^*(1, s) = 0$ identically whenever $p^2 \mid s$ ($p$ odd) or $16 \mid s$, the class $2\parallel s$ ($a_2 = 1$) cancels, and the three classes $a_2 \in \{0, 2, 3\}$ ($s = 2^{a_2} m$ with $m$ odd squarefree) cohere with respective weights $(\frac{2}{\pi^2}, \frac{1}{2\pi^2}, \frac{1}{2\pi^2}) I_0(1+i)$, summing to*
>    $$\mathcal{M}_0(B; 1) = \frac{3}{\pi^2}\left(\frac{32}{3} + \frac{8}{3}\sqrt{2} - 8\sqrt{3}\right)(1 + i)\,B^{3/2} + O_\varepsilon(B^{1+\varepsilon}) \approx (0.176754)(1 + i)\,B^{3/2}.$$
>    *More generally, for every integer $n = d r^2$ ($d$ squarefree), the subsequence $d \mid s$ locks coherently at magnitude $\asymp \frac{\varphi(d)}{d^{3/2}} B^{3/2}$ in quadrant I.*

**Proof of (1) (complete prime-power Weil bound).**
Change variables to $(s, b)$ with $s = b + c \in [2B, 4B-2]$ and $b \in I_s = [\max(B, s-2B+1), \min(2B-1, s-B)]$; note $\gcd(b, c) = 1 \iff \gcd(b, s) = 1$. By Proposition 2.1, $M'_{b, s-b}(n) = e_s(n\overline{b^2}_s) g_s(b)$ where $g_s(b) = e\!\left(\frac{n}{b(s-b)s}\right)$ has derivative $|g_s'(b)| \ll n / B^4$ and total variation $V(g_s) \ll n / B^3$ on $I_s$. By Abel summation and standard Pólya–Vinogradov completion modulo $s$,
$$\left|\sum_{\substack{b \in I_s \\ \gcd(b, s) = 1}} M'_{b, s-b}(n)\right| \ll \left(1 + \frac{n}{B^3}\right)(\log 2s) \max_{h \bmod s} \left|K_s^{(2,1)}(n, h)\right|, \qquad K_s^{(2,1)}(n, h) := \sum_{\substack{b \bmod s \\ \gcd(b, s) = 1}} e_s(n\overline{b^2}_s + h b).$$
By twisted multiplicativity of $K_s^{(2,1)}(n, h)$, it suffices to bound $K_{p^e}^{(2,1)}(n, h)$ for every prime power $p^e$:
- If $v := v_p(n) \ge e$: $K_{p^e}^{(2,1)}(n, h) = c_{p^e}(h)$ (Ramanujan sum), so $|K_{p^e}^{(2,1)}(n, h)| \le \gcd(p^e, h) \le p^e = \gcd(n, p^e)^{1/2} p^{e/2}$.
- If $1 \le v < e$: put $e' = e - v \ge 1$, $n = p^v n'$ ($p \nmid n'$), and write $b = b_0 + p^{e'} b_1$ ($b_1 \bmod p^v$). The $n\overline{b^2}/p^e$ phase depends only on $b_0$, so summing over $b_1$ yields $p^v \mathbf{1}_{p^v \mid h} K_{p^{e'}}^{(2,1)}(n', h/p^v)$, reducing to $v = 0$ with multiplier $p^v \cdot p^{-v/2} = \gcd(n, p^e)^{1/2}$.
- If $v = 0$ ($p \nmid n$):
  - For $e = 1$: if $p \mid h$, $K_p^{(2,1)}(n, 0) = \sum_{x \bmod p}^* e_p(n x^2)$ has magnitude $\le \sqrt{p} + 1 \le 2\sqrt{p}$ (odd $p$) or $1 < \sqrt{2}$ ($p=2$); if $p \nmid h$, Bombieri–Weil for rational function $n b^{-2} + h b$ on $\mathbb{G}_m(\mathbb{F}_p)$ (poles of orders $2$ at $0$ and $1$ at $\infty$) yields $|K_p^{(2,1)}(n, h)| \le 3\sqrt{p}$.
  - For $e \ge 2$: put $m = \lfloor e/2 \rfloor \ge 1$ and $b = x + p^{e-m} y$ ($y \bmod p^m$). Since $2(e-m) \ge e$, $(x + p^{e-m} y)^{-2} \equiv x^{-2} - 2 p^{e-m} y x^{-3} \pmod{p^e}$; summing over $y \bmod p^m$ gives $p^m \mathbf{1}(h x^3 \equiv 2n \pmod{p^m})$.
    - For $p \ge 5$: $h x^3 \equiv 2n \pmod{p^m}$ has $0$ roots if $p \mid h$ and $\le 3$ roots mod $p^m$ if $p \nmid h$ (Hensel, as $3 h x^2 \not\equiv 0 \pmod p$). If $e = 2m$, this gives $\le 3 p^{e/2}$; if $e = 2m + 1$, expanding $x = x_0 + p^m x_1$ gives $(x_0 + p^m x_1)^{-2} \equiv x_0^{-2} - 2 p^m x_1 x_0^{-3} + 3 p^{2m} x_1^2 x_0^{-4} \pmod{p^{2m+1}}$, where $3n x_0^{-4} \not\equiv 0 \pmod p$ yields a complete non-degenerate quadratic Gauss sum of modulus $\sqrt{p}$, hence $\le 3 p^m \sqrt{p} = 3 p^{e/2}$.
    - For $p = 3$: the cube map on $(\mathbb{Z}/3^m\mathbb{Z})^\times$ has kernel size $\le 3$, giving $\le 3 \cdot 3^{e/2}$ ($e$ even) and $\le 3\sqrt{3} \cdot 3^{e/2}$ ($e$ odd, bounding the $x_1$-sum trivially by $3$).
    - For $p = 2$: $2n x^{-3} \equiv h \pmod{2^m}$ requires $2 \mid h$ and $(h/2) x^3 \equiv n \pmod{2^{m-1}}$; since $\gcd(3, \varphi(2^{m-1})) = 1$, $x \mapsto x^3$ is bijective on units mod $2^{m-1}$, leaving $\le 2$ roots mod $2^m$, hence $\le 2 \cdot 2^{e/2}$ ($e$ even) and $\le 2\sqrt{2} \cdot 2^{e/2}$ ($e$ odd).

Multiplying over all $p^e \parallel s$ yields $|K_s^{(2,1)}(n, h)| \le \sqrt{3} \cdot 3^{\omega(s)} \gcd(n, s)^{1/2} s^{1/2}$ universally for all $s, n \ge 1$ and $h \in \mathbb{Z}$ (exhaustively checked in `verify_track_b.py` §3 across prime powers up to $2^5, 3^4, 5^3, 7^2, 11, 13, 17$: max ratio `2.7374 <= 3`). Summing over $s \in [2B, 4B-2]$ and setting $d = \gcd(n, s) \le 4B$:
$$\sum_{s=2B}^{4B-2} 3^{\omega(s)} \gcd(n, s)^{1/2} s^{1/2} \ll_\varepsilon B^{1/2+\varepsilon} \sum_{\substack{d \mid n \\ d \le 4B}} d^{1/2} \left(\frac{B}{d} + 1\right) \ll_\varepsilon B^{3/2+\varepsilon}\sum_{d \mid n} d^{-1/2} + B^{1+\varepsilon}\tau(n) \ll_\varepsilon \tau(n) B^{3/2+\varepsilon}. \quad \square$$

**Proof sketch of (2) ($n = 1$ exact constant).** Write $s = 2^{a_2} m$ with $m$ odd. If $p^2 \mid m$ ($p$ odd), substituting $x = x_0 + (s/p) x_1$ makes $x^2 \equiv x_0^2 + 2(s/p) x_0 x_1 \pmod s$, whose sum over $x_1 \bmod p$ vanishes identically; similarly if $a_2 \ge 4$, shifting $x \mapsto x + 2^{a_2-1}$ shifts $x^2$ by $2^{a_2-1} \cdot 2 x_0 \equiv 0$, while shifting $x \mapsto x + 2^{a_2-2}$ shifts $x^2 \pmod{2^{a_2}}$ by $2^{a_2-1} x_0 \equiv 2^{a_2-1} \pmod{2^{a_2}}$ (sign flip!), so $G^*(1, s) = 0$ identically whenever $16 \mid s$ (verified for all $s < 240$ in `verify_track_b.py` §3). For $m$ odd squarefree:
- By Möbius inversion, $G^*(1, m) = \sum_{k \mid m} \mu(k) \left(\frac{k}{m/k}\right)\varepsilon_{m/k}\sqrt{m/k}$. Every $k > 1$ carries a non-principal odd character $\left(\frac{k}{\cdot}\right)$ (and $\left(\frac{k}{\cdot}\right)\chi_{-4}$), cancelling to $O_\varepsilon(B^{1+\varepsilon})$; only $k = 1$ coheres ($\varepsilon_m \sqrt{m}$ on $m \equiv 1, 3 \pmod 4$, average $\frac{1+i}{2}$ over odd squarefree $m$, density $\frac{1}{2} \cdot \frac{8}{\pi^2} = \frac{4}{\pi^2}$, weight $\frac{2}{\pi^2}(1+i)$).
- At $a_2 = 1$ ($s = 2m$): $G^*(1, 2m) = -G^*(\overline{2}_m, m)$ carries the non-principal character $\left(\frac{2}{m}\right)$ and cancels.
- At $a_2 = 2$ ($s = 4m$): $G^*(1, 4m) = G^*(\overline{m}_4, 4)\,G^*(\overline{4}_m, m) = 2 i^{\overline{m}_4} G^*(1, m)$ (since $\left(\frac{\overline{4}}{m}\right) = 1$), whose $k = 1$ main term is $2i\sqrt{m} = i\sqrt{s}$ ($m \equiv 1 \pmod 4$) and $2(-i)(i\sqrt{m}) = +\sqrt{s}$ ($m \equiv 3 \pmod 4$). Since odd squarefree integers have density $\frac{4}{\pi^2}$ in $\mathbb{N}$, the set $\{4m \le Y : m \text{ odd squarefree}\}$ has total density $\frac{1}{4}\cdot\frac{4}{\pi^2} = \frac{1}{\pi^2}$ ($\frac{1}{2\pi^2}$ in each of $m \equiv 1, 3 \pmod 4$), contributing $\frac{1}{2\pi^2}(1+i) I_0 B^{3/2}$.
- At $a_2 = 3$ ($s = 8m$): $G^*(1, 8m) = G^*(\overline{m}_8, 8)\,G^*(\overline{8}_m, m) = 4 e_8(\overline{m}_8)\left(\frac{2}{m}\right)\varepsilon_m \sqrt{m} + \text{($k>1$ terms)}$ (since $\left(\frac{\overline{8}}{m}\right) = \left(\frac{2}{m}\right)$). Checking all four odd classes $m \equiv 1, 3, 5, 7 \pmod 8$:
  - $m \equiv 1 \pmod 8$: $4\cdot\frac{1+i}{\sqrt{2}}\cdot(+1)\cdot 1\cdot\sqrt{m} = (1+i)\sqrt{s}$;
  - $m \equiv 3 \pmod 8$: $4\cdot\frac{-1+i}{\sqrt{2}}\cdot(-1)\cdot i\cdot\sqrt{m} = (1+i)\sqrt{s}$;
  - $m \equiv 5 \pmod 8$: $4\cdot\frac{-1-i}{\sqrt{2}}\cdot(-1)\cdot 1\cdot\sqrt{m} = (1+i)\sqrt{s}$;
  - $m \equiv 7 \pmod 8$: $4\cdot\frac{1-i}{\sqrt{2}}\cdot(+1)\cdot i\cdot\sqrt{m} = (1+i)\sqrt{s}$.
  Hence all four classes cohere identically to $(1+i)\sqrt{s}$! The set $\{8m \le Y : m \text{ odd squarefree}\}$ has total density $\frac{1}{8}\cdot\frac{4}{\pi^2} = \frac{1}{2\pi^2}$, contributing $\frac{1}{2\pi^2}(1+i) I_0 B^{3/2}$.
- Combining $a_2 \in \{0, 2, 3\}$ gives total density factor $\left(\frac{2}{\pi^2} + \frac{1}{2\pi^2} + \frac{1}{2\pi^2}\right)(1+i) = \frac{3}{\pi^2}(1+i)$, multiplied by the triangle integral $I_0 := \int_2^4 \frac{\min(t-2, 4-t)}{\sqrt{t}}\,dt = \frac{32}{3} + \frac{8}{3}\sqrt{2} - 8\sqrt{3} \approx 0.581523$, yielding $c_1 \approx 0.176754(1+i)$ (each $a_2$-slice is individually verified at $B = 8000$ in `verify_track_b.py` §3). $\square$

**Empirical Verification (`probe_phase2.py` §2 & `verify_track_b.py` §3 — `EMPIRICAL`, `FINITE-CHECK`)**:
- Convergence of $\mathcal{M}_0(B; 1) / B^{3/2}$ to $c_1 = 0.176754 + 0.176754i$:
  - $B = 500$: `0.173253 + 0.183578i` (`err = 0.00767`)
  - $B = 2000$: `0.177938 + 0.174626i` (`err = 0.00243`)
  - $B = 8000$: `0.176264 + 0.177732i` (`err = 0.00109`)
- Total sum vs $h=0$ prediction at $B = 320$:
  - $n = 1$: `actual/B^1.5 = +0.2805+0.1614i` vs `h0_pred = +0.1805+0.1699i`, `|diff|/B = 1.80`
  - $n = 2$: `actual/B^1.5 = +0.1713+0.0075i` vs `h0_pred = +0.0872+0.0729i`, `|diff|/B = 1.91` (confirming the $d=2 \mid s$ lock!)
  - $n = 4$: `actual/B^1.5 = +0.1116+0.2102i` vs `h0_pred = +0.1759+0.1782i`, `|diff|/B = 1.29`
  - $n = 9$: `actual/B^1.5 = +0.2567+0.1598i` vs `h0_pred = +0.1807+0.1740i`, `|diff|/B = 1.38`
  Thus the entire $h \neq 0$ error cancels to $O(B)$ empirically, while the $h = 0$ Gauss sum locks at $c_n B^{3/2}$.

---

### Theorem 2.3 (`PROVED`, `BARRIER`, `EMPIRICAL`): Four-Layer Barrier on Bilinear / Operator-Norm Extraction from $M'_{b,c}(n)$

Consider the $B \times B$ symmetric matrix $M'(n) := \big(\mathbf{1}_{\gcd(b,c)=1} M'_{b,c}(n)\big)_{b,c\in[B,2B)}$ and the general bilinear form $\mathcal{B}(\alpha, \beta; n) := \alpha^T M'(n) \beta$ ($|\alpha_b|, |\beta_c| \le 1$). Clearing $\text{Target}_{\text{std}}$ in $S_{\text{DR,primal}}$ without saving from $(a, n)$ requires saving $B^{11/24}$ at HB ($11/160$) and $B^{1/2}$ at $v_{78}$ ($4/51$).

> **Theorem 2.3 (`PROVED`, `BARRIER`).**
> 1. **Layer 1 (Frobenius Operator-Norm Floor)**: Since $\|M'(n)\|_F^2 = \sum_{b,c\sim B, (b,c)=1} 1 = \frac{6}{\pi^2} B^2 + O(B\log B)$ and $\|M'(n)\|_F^2 \le B\|M'(n)\|_2^2$,
>    $$\|M'(n)\|_2 \ge \left(\frac{\sqrt{6}}{\pi} - o(1)\right) B^{1/2}$$
>    unconditionally. Thus operator-norm bounds on $\mathcal{B}(\alpha, \beta; n)$ can save at most $B^{1/2}$, tying $v_{78}$'s $B^{1/2}$ deficit with zero margin.
> 2. **Layer 2 (Schatten-$2k$ / Trace-Moment Floor)**: Set $A := M'(n)M'(n)^*$, which is Hermitian positive semidefinite with spectral decomposition $A = U\Lambda U^*$ ($\lambda_j \ge 0$) and diagonal entries $A_{b,b} = \deg b = \#\{c\in[B,2B) : \gcd(b,c)=1\}$. For every integer $k \ge 1$ and every $b$, convexity of $t \mapsto t^k$ on $[0, \infty)$ with weights $\sum_j |U_{b,j}|^2 = 1$ gives $(A^k)_{b,b} = \sum_j |U_{b,j}|^2 \lambda_j^k \ge \left(\sum_j |U_{b,j}|^2 \lambda_j\right)^k = (A_{b,b})^k = (\deg b)^k$, hence $\operatorname{Tr}(A^k) = \sum_{b\sim B} (A^k)_{b,b} \ge \sum_{b\sim B} (\deg b)^k \asymp B^{k+1}$. This unconditionally caps the trace-moment bound $\|M'(n)\|_2 \le (\operatorname{Tr}(A^k))^{1/(2k)}$ at $B^{1/2 + 1/(2k)}$ (saving $B^{1/2 - 1/(2k)}$). Clearing HB's $B^{11/24}$ requires $k \ge 13$ (26th moment; $k=12$ ties), and no finite $k$ clears $v_{78}$.
> 3. **Layer 3 (Critical Decoupling $\sqrt{A}$-Loss Barrier)**: In $S_{\text{DR,primal}} = \sum_{n\sim H}\sum_{a\sim A}\sum_{b,c\sim B} e_a(-n\overline{bc}_a) M'_{b,c}(n) e(-\frac{n}{bc(b+c)})$, the phase $e_a(-n\overline{bc}_a)$ does NOT factor as $\alpha_b \beta_c$. Even assuming an **oracle** optimal operator-norm bound $\|M'(n)\|_2 \ll_\varepsilon B^{1/2+\varepsilon}$:
>    - Expanding $e_a(-n\overline{bc}_a)$ in Dirichlet characters $\chi \bmod a$ (for prime $a \nmid n$: $\frac{1}{a-1}\sum_\chi \tau(\bar\chi)\chi(-n)\bar\chi(b)\bar\chi(c)$) incurs the Gauss-sum $L^1$ factor $\frac{1}{a-1}\sum_\chi |\tau(\bar\chi)| \asymp a^{1/2}$, giving $\sum_{n\sim H}\sum_{a\sim A} A^{1/2} B^{3/2} = H A^{3/2} B^{3/2} = \text{Weil}_{\text{std}}$ ($76/160$ HB, $51/102$ $v_{78}$)—**zero saving over $\text{Weil}_{\text{std}}$**.
>    - Partitioning into residue classes $(b_0, c_0) \bmod a$ gives $a^2$ submatrices of size $(B/a)\times(B/a)$, yielding $A^2 (B/A)^{3/2} = A^{1/2} B^{3/2}$ per $(a, n)$—again landing identically on $\text{Weil}_{\text{std}} = H A^{3/2} B^{3/2}$.
>    - Fixing $bc \equiv r \pmod a$ in $C_r(a; n) := \sum_{bc\equiv r(a)} M'_{b,c}(n)$ restricts $b$ along $s = b+c$ to $\le 2$ progressions $b \equiv \rho \pmod a$ of length $B/A = s^{1/3} \ll s^{1/2}$ (HB: $8/160 < 12/160$; $v_{78}$: $3/51 < 4/51$), strictly below the single-modulus Pólya–Vinogradov threshold.
> 4. **Layer 4 (General-Weight Variable-Modulus / Dispersion Obstructions)**:
>    - Applying `CS(b|c)` + Proposition 2.1's fourth form yields fixed square modulus $q = c_1^2 c_2^2 \sim B^4$, putting $b \sim B = q^{1/4}$ a full factor of $B$ below PV. Poisson completion modulo $c_1^2 c_2^2$ via Proposition 2.1's exact $K_1(u; c)$ has dual length $H^* = B^3$ and $|K| \approx B^2$, giving trivial dual bound $B \cdot B^3 \cdot B^2 / B^4 = B^2$ (losing $B$, and summing the $m$-shift in $h = h_0 + c_1 c_2 m$ inverts back to $b \sim B$).
>    - Embedding the Type I sum $\sum_{b\sim B}\alpha_b \sum_{s\sim B} \beta_s e_s(n\overline{b^2}_s)$ into Bettin–Chandee (2018, Thm 1) with sparse $m = b^2 \sim M = B^2$, $\|\tilde\alpha\|_2 = B^{1/2}$, $N = B$ hits the sparse-square $M = N^2 > N^{3/2}$ penalty: $\|\tilde\alpha\|_2\|\beta\|_2(MN)^{7/20}(M+N)^{1/4} = B^{51/20} \gg B^2$ (fixed $n$), and $H^{17/20} B^{51/20} \gg H B^2$ (averaged over $n\sim H$, verified in `verify_track_b.py` §1).
>    - Separating $s = b+c$ in $e_{b+c}(n\overline{b^2}_{b+c})$ via additive Fourier $\beta_{s-b} = \int \widehat{\beta}(\theta)e(-\theta(s-b))\,d\theta$ loses $B^{1/2}$ from $\|\widehat{\beta}\|_{L^1}$ for arbitrary $\beta$. $\square$

**Exact Finite Spectrum & Type I Probes (`probe_phase1.py` §4, `probe_phase1b.py` §1, `verify_track_b.py` §4 — `EMPIRICAL`, `FINITE-CHECK`)**:
- **SVD & 4th trace moment ($B \le 350, n = 1..5$)**: Zero spectral spike; $M'(n)$ matches a symmetric Rademacher random matrix on the coprime graph:
  - $B = 100, n = 1..5$: $\sigma_1/\sqrt{B} \in [1.632, 1.741]$ vs random `[1.586, 1.668]`; $O_4/D_4 \in [0.946, 1.016]$.
  - $B = 200, n = 1..5$: $\sigma_1/\sqrt{B} \in [1.633, 1.706]$ vs random `[1.647, 1.755]`; $O_4/D_4 \in [0.978, 1.022]$.
  - $B = 350, n = 1..5$: $\sigma_1/\sqrt{B} \in [1.661, 1.706]$ vs random `[1.672, 1.728]`; $D_4/B^3 = 0.4271$ (vs theoretical $\prod_p(1 - 2/p^2 + 1/p^3) = 0.42827$), $O_4/D_4 \in [0.9925, 1.0024]$ (non-diagonal 4-cycles $< 1\%$ of $D_4$, since symmetric matching $c_1=c_2$ accounts for $O_4/D_4 = 1.000$).
- **Type I row sums $S_{\text{Type I}}(b; n) = \sum_{c\sim B, (b,c)=1} M'_{b,c}(n)$ ($B = 60..480, n = 1..3$)**: Clean square-root cancellation $\text{RMS}(|S_{\text{Type I}}|)/\sqrt{B} \in [0.741, 0.819]$ and $\max_b |S_{\text{Type I}}|/\sqrt{B} \in [1.49, 2.91]$ (`EMPIRICAL`). Proving any power saving $B^{2-\delta}$ on general-weight $\mathcal{B}(\alpha, \beta; n)$ or Type I $\sum_b \alpha_b S_{\text{Type I}}(b; n)$ (at $B = (b^2)^{1/2}$ PV boundary) remains `OPEN`.

---

## Sharp Next Frontier (Open Problems Post-Round 6)

1. **Closing HB $1/480$ on Codex 25's relaxed majorant $\Sigma_1$** (`OPEN`): By Theorem 1.1 and Proposition 1.3, the shift-invariant 3rd moment $S_3^{\text{diff}}$ and Strategy `(b2)` collapse at $r = 32$. The two sharpest remaining openings on $\Sigma_1$ itself are:
   - *(a) Fejér-anchored $S_3$ (Theorem 1.4)*: Save $X^{1/160} = A^{1/16}$ below $X^{64/160}$ on $\mathcal{S}(n) = \sum_{b,c} M'_{b,c}(n) F_n(bc)$ for tiny $1 \le |n| < X^{2/160}$ without dropping $M'_{b,c}(n)$ into the $X^{80/160}$ 6-tuple $L^2$ wall.
   - *(b) 4th moment $S_4^{\text{diff}}$ via cofactor congruence (Theorem 1.2)*: Save $X^{4/160} = A^{1/4}$ below $X^{72/160}$ by jointly exploiting $a_4 \mid (k_4 q + r)$ and $r \mid (a_4 k_1 - a_1 k_4)$ (or improving rectangular modular-hyperbola concentration $N(q,\theta;R)$ below $q^{1/6}$ at $A = q^{1/3}, R = q^{2/3}$).
2. **Coupled $(a, b, c)$ cancellation on $S_{\text{DR,primal}}$** (`OPEN`): By Theorem 2.3 Layer 3, any route through $M'_{b,c}(n)$ as an isolated bilinear kernel is capped at $\text{Weil}_{\text{std}} = HA^{3/2}B^{3/2}$; beating $\text{Weil}_{\text{std}}$ requires non-decoupled cancellation jointly across $e_a(-n\overline{bc}_a)$ and $M'_{b,c}(n)$ (or directly on the $L^1$ majorant $\Sigma_1$ via Front 1).

---

## Reproduction Commands

```powershell
python -I -B carmichael\research\antigravity_r6\track_b\verify_track_b.py
python -I -B carmichael\research\antigravity_r6\track_b\probe_phase1.py
python -I -B carmichael\research\antigravity_r6\track_b\probe_phase1b.py
python -I -B carmichael\research\antigravity_r6\track_b\probe_phase2.py
lean carmichael\research\antigravity_r6\track_b\TrackBIdentities.lean
```
