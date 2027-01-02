# Antigravity Round 6 · Track A (`track-low-gcd`): Low-GCD and Pairwise-Coprime Full-Equation Triples for $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$

- **Date**: 2027-01-02
- **Author**: `track-low-gcd` (Track A, Round 6 Swarm)
- **Baseline**: `C3-Codex-24-mutual-gcd-period.md`, `C3-Codex-26-low-gcd-transfer.md`, `HANDOFF_C3_20270102.md`
- **Target**: Codex 26 eq. (2) — bounding $L(G) \ll_\varepsilon X^{1+\varepsilon}/Q^2$ for genuine full-equation integer solutions of $kabc = m(ab+ac+bc)+a+b+c$ with $q = bc$, $s = b+c$, $Q = BC$, $M < Q \le X^{1/3}$, $(a_i, s) < X^{1/39}$, and all three pairwise gcds $(a_i, a_j) < G = \max(1, \min(G_2, G_3)) \le X^{5/99}$.
- **Verification Script**: `verify_track_a_r6.py` (`python -I -B`, exit `0`, zero warnings).
- **Global Exponent Status**: **No global exponent improvement is claimed.** The generic non-collinear ($e \neq 0$) pairwise-coprime bulk of Codex 26 eq. (2) remains `OPEN`.

---

## Executive Summary & Claim Status Ledger

| # | Result / Obstruction | Status | Scope / Sharpness |
|---|---|---|---|
| **1** | **Theorem 1.1**: Full-equation triple identities (single-fiber & pair hyperbolas, $2\times 2$/$3\times 3$ determinants, pairwise-coprime CRT reciprocity, 3-modulus congruence & Hensel equivalence) + new triple bound $S_3^{\text{full}} \preceq K^2 \min(BM, AM^2/B, R_{\text{sq}})$ | `PROVED` (`FINITE-CHECK` `8,765` triples / `4,580` coprime + `299` CSV) | $BM^3/A^2$ beats Codex 24's $A^2T^2$ by $X^{5/21}$ at $(1/7,1/7,1/7,4/21)$ (hitting $X/Q^2$ exactly) and by $X^{7/99}$ at $(13,15,17,18)/99$ (`43/99` vs `50/99`); loses $B^2C/A^3$ globally. |
| **2** | **Theorem 2.1**: Unconditional closure of **all** collinear full-equation triples ($e = t_{12}+t_{23}-t_{13} = 0$): $S_{3,\,e=0}^{\text{full}} \preceq AM \le X/Q^2$ | `PROVED` (`FINITE-CHECK` `7,152` ordered triples + relaxed counterexample) | **No $G$ cutoff required.** Uses $r_{23} \mid (m_3-m_2)$ (strictly fails in relaxed model); clears every box surviving $B_1, B_2 \ge X^{1/3}$ via exact dual certificate $2V_0 + O_1 - B_1 - 2B_2$. |
| **3a** | **Theorem 3.1(a)**: Universal Fiber-Polynomial GCD pruning — for any nonzero polynomial-height $F(b,c)$ (e.g. $c-b, b\pm 1, c\pm 1, q\pm 1, s^2-4q$), $\gcd(a, F(b,c)) \ge G$ (uniformly $\ge X^{5/99}$) has count $\preceq X^{1/3}$ | `PROVED` | Global over all surviving boxes (uses Codex 26's box-dependent $G$ and Codex 24 §2–§3). |
| **3b** | **Theorem 3.1(b)**: Full Center/Multiplier GCD pruning — $d = \gcd(h, am) = \gcd(h, a^2 k) \ge X^{1/30}$ (hence $\gcd(m, k) = \gcd(h, k) \ge X^{1/30}$, independent of $(a,s)<X^{1/39}$) has count $\preceq X^{1/3}$ | `PROVED` | Global over **all** boxes **without** square sieve $R$; exact dual weights `(24,10,2,8,3)/30` & `(27,10,3,7,6)/30`. |
| **3c** | **Theorem 3.1(c)**: Extended Center Divisor pruning — $d_* = \gcd(a^2 k, a+s) \ge X^{1/21}$ has count $\preceq X^{1/3}$ | `PROVED` | Global over **all** boxes **without** square sieve $R$; exact dual weights `(27,10,3,7,6)/21` (Branch $V$) & `(24,10,2,8,3)/24` (Branch $U$). |
| **4a** | **Barrier B1**: Unconditional Prime-Jensen lower bound $S_{3,\text{prime},g=1}^{\text{diff}} \gg QT^2/(A(\log X)^3)$ on the entire $AM \gg Q\log X$ subregion | `PROVED` / `BARRIER` | Reaches $\gamma = 1/20$ at $(2/15, 3/20, 1/6, 11/60)$ and $+2/21$ above $X/Q^2$ at equilateral; rules out any difference-only ($t_{ij}$-only) closure of $L(G)$. |
| **4b** | **Barrier B2**: Higher determinant moments $S_r^{\text{coprime}} \preceq A^2 T^{r-1} + Q T^{r-1}/A^{r-2}$ ($r \ge 4$) prune **zero** interior volume of Codex 26's polytope | `PROVED` / `BARRIER` | Exact dual certificate $(3/4, 1/2, 1/2, 9/4)$ proves $U_4 = 2x + \frac{3}{4}w \ge 1/3$ everywhere on Branch $V$ (equality only on boundary $(2,3,4,4)/21$). |
| **4c** | **Barrier B3**: Double wall on mod-$q$ Fejér-anchoring $m_1 \in [M, 2M)$ inside $L(G)$ | `PROVED` / `BARRIER` | Both the maximal-$H_1$ $n=0$ term $(M/Q)A^2T^2$ (`+1/99` at max-$G$, `+1/7` at equilateral) and the CS-in-$q$ diagonal $Q^{1/2}(S_3^{\text{diff}})^{1/2}$ (`+2/33` / `+5/198` at max-$G$) exceed $X/Q^2$. |
| **4d** | **Barrier B4**: Pointwise-per-triple lattice ceiling ($A^3 > X/Q^2$) and $BMK$/$BMK^2$ cap rigidity (`5/99` unimproved without $1/G^\alpha$ saving) | `PROVED` / `BARRIER` | $A^3$ exceeds $X/Q^2$ by $+4/99$ at max-$G$ and $+2/39$ at $(5,6,7,7)/39$; $QK \ge BM \ge X^{1/3}$ identically across all surviving boxes. |
| **4e** | **Barrier B5**: Fixed-fiber quaternary quadric $F_{q,s}(a,m,k,z)=0$ drops to rank $3$ mod every $p \mid q$ | `PROVED` / `BARRIER` | $\det(2M_Q) = q^4$, vertex $(0,0,1,0) \in \ker(2M_Q \bmod q)$, making $\Delta_{\text{bad}} = q^4$ and negating $|\Delta|^{1/4}$ in Browning–Heath-Brown (2018) Thm 1.1. |
| **5** | **Generic non-collinear ($e \neq 0$) pairwise-coprime bulk of $L(G) \preceq X/Q^2$** | `OPEN` | Requires global sparsity $\ll X^{-4/99}$ per triple $(a_1,a_2,a_3)$ jointly coupling $m_i q \equiv -s \pmod{a_i}$ with $m_1 \in [M,2M)$ and $q = bc$. |

---

## 1. Setup, Polytope Geometry, and Full-Equation Triple Identities

### 1.1 Notation & Codex 26 Surviving Polytope

We adopt the exact notation of Codex 24 and Codex 26: pairwise coprime positive integers $a < b < c$ and positive integers $m, k$ satisfy
$$kabc = m(ab + ac + bc) + a + b + c, \qquad (1 + am)(1 + bm)(1 + cm) \le X,$$
localized to dyadic half-open intervals $a \in [A, 2A)$, $b \in [B, 2B)$, $c \in [C, 2C)$, $m \in [M, 2M)$ with $1 \le A \le B \le C$, $ABCM^3 \le X$, $q = bc$, $s = b + c$, $Q = BC$, $T = 5 A^2 M / Q$, $K = M / A$, $H = A M / B$, and $\preceq$ absorbing $X^\varepsilon$ for every fixed $\varepsilon > 0$. Define
$$h = a k - m > 0, \qquad n = a m + 1, \qquad u = a^2 k + 1 = a h + n.$$
Write $(x, y, z, w) = \log_X(A, B, C, M)$. For $M \ge Q$ the elementary lift bound in Codex 24 §4 gives $N \ll AM \le X^{1/3}$. For $M < Q$, Codex 26's surviving domain $\mathcal{P}_{26}$ is defined by $0 \le x \le y \le z$, $w \ge 0$, $V_0 = x+y+z+3w \le 1$, $w \le y+z$,
$$B_1 = y + w \ge \tfrac{1}{3}, \qquad B_2 = x - y + 2w \ge \tfrac{1}{3}, \qquad R = \tfrac{1}{6}x - \tfrac{1}{2}y + \tfrac{2}{3}z + \tfrac{3}{2}w \ge \tfrac{1}{3},$$
and $\max(U, V) \ge \frac{1}{3}$, where $U = 2x + \frac{2}{3}w$, $V = x + \frac{1}{3}(y+z+2w)$. Note that $B_1 + B_2 = x + 3w \ge 2/3$ and $V_0 \le 1$ automatically force $y + z \le 1/3$ ($Q \le X^{1/3}$). With
$$G_2 = \frac{A\sqrt{MQ}}{X^{1/3}}, \qquad G_3 = \max\!\left(\frac{A^2 M^{2/3}}{X^{1/3}},\ \left(\frac{A Q^{1/3} M^{2/3}}{X^{1/3}}\right)^{3/2}\right), \qquad G = \max(1, \min(G_2, G_3)),$$
exact 5D vertex enumeration (`verify_track_a_r6.py` §2) establishes the following global extrema over $\mathcal{P}_{26}$ (with $\gamma = \log_X G$):
- $\max \gamma = 5/99$, attained uniquely at $(x, y, z, w) = (13, 15, 17, 18)/99$;
- $\min(3x - 3\gamma - z) = 7/99 > 0$ and $\min(3x - 3\gamma - w) = 2/33 > 0$, so **everywhere** on $\mathcal{P}_{26}$ the 3-modulus lcm satisfies $\operatorname{lcm}(a_1, a_2, a_3) \ge A^3 / G^3 \ge \max(C \cdot X^{7/99},\ M \cdot X^{2/33})$;
- $\min(2x - z) = 0$ ($A^2 \ge C$), $\min(x + y - w) = 0$ ($AB \ge M$), and $\min(y + z + w - x) = 1/3$ ($Q K \ge X^{1/3}$ identically).

### 1.2 Exact Full-Equation Identities & Pointwise-Fiber Triple Bound (`PROVED`)

**Theorem 1.1 (`PROVED`).** *For genuine full-equation solutions on a common fiber $(b, c)$ ($q = bc$, $s = b + c$, $M < Q$), with pairwise determinants $t_{ij} = (a_i a_j (m_j - m_i) + a_i - a_j)/q \neq 0$ and collinearity invariant $e = t_{12} + t_{23} - t_{13}$:*
1. *(Single-fiber hyperbola & pointwise multiplicity)* Every individual solution $(a, m, k)$ satisfies
   $$(a s + q)(k q - m s - 1) = q(k q - 1) + s^2 > 0.$$
   Hence every fiber $(b, c)$ has pointwise neighbor count $Y_{bc}^{\text{full}} \preceq K = M / A$. Consequently, for every integer $r \ge 2$,
   $$S_r^{\text{full}} \preceq K^{r-1} \cdot N \preceq K^{r-1} \min\!\left(BM,\ \frac{AM^2}{B},\ R_{\text{sq}}\right).$$
   In particular, $S_2^{\text{full}} \preceq B M K = B M^2 / A$ and $S_3^{\text{full}} \preceq B M K^2 = B M^3 / A^2$.
2. *(Exact $2\times 2$ and $3\times 3$ determinants & pair hyperbola)* For every ordered triple $(a_1, a_2, a_3)$ on $(b, c)$,
   $$h_i q - n_i s = a_i, \qquad t_{ij} = h_i n_j - h_j n_i, \qquad s t_{ij} = a_i h_j - a_j h_i, \qquad q t_{ij} = a_i n_j - a_j n_i,$$
   $$(n_i + a_j h_i)(n_j + a_i h_j) = u_i u_j - (a_i - a_j) t_{ij} > 0 \quad (u_i = 1 + a_i^2 k_i),$$
   $$e = \det\!\begin{pmatrix}1 & h_1 & n_1\\ 1 & h_2 & n_2\\ 1 & h_3 & n_3\end{pmatrix}, \qquad s e = \det\!\begin{pmatrix}1 & a_1 & h_1\\ 1 & a_2 & h_2\\ 1 & a_3 & h_3\end{pmatrix}, \qquad q e = \det\!\begin{pmatrix}1 & a_1 & n_1\\ 1 & a_2 & n_2\\ 1 & a_3 & n_3\end{pmatrix}.$$
3. *(Exact Hensel & 3-modulus CRT coupling)* For **every** triple (arbitrary gcds),
   $$t_{12} q^2 + (a_1 a_2 m_1 - a_1 + a_2) q + a_1 a_2 s \equiv 0 \pmod{a_1 a_2^2},$$
   and symmetrically $\bmod\, a_1 a_3^2$; this congruence is algebraically equivalent to $q t_{12} \equiv a_1 - a_2 \pmod{a_1 a_2}$ together with $m_2 q + s \equiv 0 \pmod{a_2}$. When $(a_1, a_2, a_3)$ are **pairwise coprime**, $\gcd(t_{ij}, a_i a_j) = 1$, $A_{123} := a_1 a_2 a_3$ uniquely determines $q_0 := q \bmod A_{123}$ via exact CRT reciprocity
   $$\frac{q_0}{a_1 a_2 a_3} \equiv -\frac{\overline{a_3 t_{12}}_{a_1}}{a_1} + \frac{\overline{a_3 t_{12}}_{a_2}}{a_2} + \frac{\overline{a_2 t_{13}}_{a_3}}{a_3} \pmod 1,$$
   and writing $q = q_0 + \lambda A_{123}$, $d_{1j}^{(0)} = (q_0 t_{1j} - a_1 + a_j)/(a_1 a_j) \in \mathbb{Z}$, the three full-equation congruences $m_i q + s \equiv 0 \pmod{a_i}$ collapse to the single mod-$A_{123}$ congruence
   $$s + m_1 q_0 + \lambda a_1 (a_2 + a_3) \equiv R_0^{(0)} \pmod{A_{123}},$$
   where $R_0^{(0)} \equiv 0 \pmod{a_1}$, $R_0^{(0)} \equiv -d_{12}^{(0)} q_0 \pmod{a_2}$, and $R_0^{(0)} \equiv -d_{13}^{(0)} q_0 \pmod{a_3}$ depends solely on $(a_1, a_2, a_3, t_{12}, t_{13}, t_{23})$.

*Proof.*
1. Rewriting $k a q = m(q + as) + a + s$ as $a(kq - ms - 1) = mq + s$, multiplying by $s$, and adding $q(kq - ms - 1)$ gives $(as + q)(kq - ms - 1) = q(kq - 1) + s^2 > 0$ (since $k \ge 1, q \ge 2, s > 0$). For fixed $(b, c)$ and each $1 \le k \ll M / A$, $as + q$ divides the fixed positive integer $q(kq - 1) + s^2$ of polynomial height in $X$, uniquely fixing $a$ (and $m$ since $M < Q$) in $\preceq 1$ ways. Thus $Y_{bc}^{\text{full}} \preceq K$, and summing $(Y_{bc}^{\text{full}})_r \le (Y_{bc}^{\text{full}})^{r-1} Y_{bc}^{\text{full}}$ over $(b, c)$ gives $S_r^{\text{full}} \preceq K^{r-1} N$.
2. The vector $(q, -s, -1)^T$ lies in the kernel of the $3\times 3$ matrix with rows $(h_i, n_i, a_i)$, so its $2\times 2$ minors are proportional to $(1, s, q)$; since $a_i n_j - a_j n_i = a_i a_j(m_j - m_i) + a_i - a_j = q t_{ij}$, dividing by $q$ yields $t_{ij} = h_i n_j - h_j n_i$ and $s t_{ij} = a_i h_j - a_j h_i$. Expanding $(n_i + a_i h_i)(n_j + a_j h_j) - (n_i + a_j h_i)(n_j + a_i h_j) = (a_i - a_j)(h_i n_j - h_j n_i) = (a_i - a_j) t_{ij}$ with $n_i + a_i h_i = u_i$ gives the pair hyperbola (positive because $n_i + a_j h_i > 0$). Summing $t_{12} + t_{23} - t_{13}$ and its $s$- and $q$-multiples gives the three $3 \times 3$ determinants.
3. Substituting $a_1 a_2 m_2 = a_1 a_2 m_1 + q t_{12} - a_1 + a_2$ into $a_1 a_2(m_2 q + s) \equiv 0 \pmod{a_1 a_2^2}$ yields the quadratic congruence immediately (and dividing by $a_2$ shows exact equivalence). For pairwise coprime $(a_1, a_2, a_3)$, $q_0 t_{12} \equiv a_1 - a_2 \pmod{a_1 a_2}$ and $q_0 t_{13} \equiv a_1 - a_3 \pmod{a_1 a_3}$ give $q_0 \equiv -a_2 \overline{t_{12}} \pmod{a_1}$, $q_0 \equiv a_1 \overline{t_{12}} \pmod{a_2}$, and $q_0 \equiv a_1 \overline{t_{13}} \pmod{a_3}$; CRT $\frac{q_0}{a_1 a_2 a_3} \equiv \frac{q_0 \overline{a_2 a_3}}{a_1} + \frac{q_0 \overline{a_1 a_3}}{a_2} + \frac{q_0 \overline{a_1 a_2}}{a_3} \pmod 1$ gives the reciprocity formula. Writing $d_{12} = d_{12}^{(0)} + \lambda a_3 t_{12}$ and using $q_0 t_{12} \equiv a_1 \pmod{a_2}$ gives $d_{12} q \equiv d_{12}^{(0)} q_0 + \lambda a_1 a_3 \pmod{a_2}$, and similarly $d_{13} q \equiv d_{13}^{(0)} q_0 + \lambda a_1 a_2 \pmod{a_3}$; since $\lambda a_1(a_2 + a_3)$ is $0 \bmod a_1$, $\lambda a_1 a_3 \bmod a_2$, and $\lambda a_1 a_2 \bmod a_3$, CRT combines $s + m_1 q \equiv 0 \pmod{a_1}$ and $s + m_1 q \equiv -d_{1j} q \pmod{a_j}$ ($j = 2, 3$) into the stated congruence. $\square$

*Scale comparison*: At the equilateral vertex $(1/7, 1/7, 1/7, 4/21)$, $B M K^2 = X^{3/7} = X / Q^2$ hits the Codex 26 eq. (2) target **exactly**, beating Codex 24's $A^2 T^2 = X^{2/3}$ by $X^{5/21}$ and $Q T^2 / A = X^{11/21}$ by $X^{2/21}$. At the max-$G$ vertex $(13, 15, 17, 18)/99$, $B M K^2 = X^{43/99}$ beats $A^2 T^2 = X^{50/99}$ by $X^{7/99}$ and ties $Q T^2 / A = X^{43/99}$ (versus target $X^{35/99}$). Globally, $B M K^2 / (X / Q^2) = (B^2 C / A^3) \cdot (ABCM^3 / X)$.

---

## 2. Unconditional Full-Equation Closure of Collinear Triples ($e = 0$) (`PROVED`)

In Codex 03 §2, the collinear slice $e = t_{12} + t_{23} - t_{13} = 0$ was only excluded on the complement of short primitive coordinates (requiring $|v| > 5M$). By Theorem 1.1(2), $e = 0$ characterizes precisely the triples whose points $(a_i, h_i)$, $(a_i, n_i)$, and $(h_i, n_i)$ are collinear. Genuine $e = 0$ full-equation triples do exist (`7,152` ordered triples in $b < c \le 160$, including pairwise-coprime and prime-power-gcd instances). We unconditionally close the **entire** $e = 0$ slice below $X/Q^2$ with **no pairwise-gcd cutoff $G$ whatsoever**, strictly using the full-equation divisibility $r_{23} \mid (m_3 - m_2)$.

**Theorem 2.1 (`PROVED`).** *Let $1 \le A \le B \le C$, $ABCM^3 \le X$, $Q = BC$, $M < Q$. Let $S_{3,\,e=0}^{\text{full}}$ count all ordered triples of distinct genuine full-equation solutions $(a_1, a_2, a_3)$ in a common fiber $(b, c)$ (with arbitrary pairwise gcds) satisfying $e = t_{12} + t_{23} - t_{13} = 0$. Then*
$$\boxed{S_{3,\,e=0}^{\text{full}} \preceq A M.}$$
*Moreover, on every dyadic box satisfying the elementary divisor bounds $B_1 = BM \ge X^{1/3}$ and $B_2 = AM^2/B \ge X^{1/3}$ (with $A \le B \le C$ and $ABCM^3 \le X$),*
$$A M \le \frac{X}{Q^2},$$
*with strict saving $X^{2/21}$ at $(1/7,1/7,1/7,4/21)$, $X^{4/99}$ at $(13,15,17,18)/99$, and $X^{1/39}$ at $(5,6,7,7)/39$.*

*Proof.* Take any ordered triple of distinct full-equation solutions $(a_1, a_2, a_3)$ on $(b, c)$ with $e = 0$. Since $M < Q$ and $a_i$ are distinct, Codex 24 §2 guarantees $t_{ij} \neq 0$ and $d_{ij} = m_j - m_i \neq 0$ for all $i \neq j$; also $0 < |a_i - a_j| < A$ and $0 < |d_{ij}| < M$.

**Step 1 (Primitive $t$-ratios and $a$-step $r_0$).** From $t_{13} = t_{12} + t_{23}$ and $a_3 t_{12} = a_2 t_{13} - a_1 t_{23}$, we have $(a_3 - a_2) t_{12} = (a_2 - a_1) t_{23}$. Put $g_t = \gcd(|t_{12}|, |t_{23}|) \ge 1$ and $\tilde t_{12} = t_{12}/g_t$, $\tilde t_{23} = t_{23}/g_t$, $\tilde t_{13} = \tilde t_{12} + \tilde t_{23} = t_{13}/g_t$. These three integers are nonzero and pairwise coprime, and bounded in magnitude by $2T$. Since $\gcd(|\tilde t_{12}|, |\tilde t_{23}|) = 1$, there exists a unique nonzero integer $r_0$ with
$$a_2 - a_1 = r_0 \tilde t_{12}, \qquad a_3 - a_2 = r_0 \tilde t_{23}, \qquad a_3 - a_1 = r_0 \tilde t_{13}, \qquad 1 \le |r_0| < \frac{A}{\max(|\tilde t_{12}|, |\tilde t_{23}|)}.$$

**Step 2 (Exact prime-power gcd bookkeeping).** Write $d = \gcd(a_1, a_2, a_3)$ and $r_{12} = d i$, $r_{13} = d j$, $r_{23} = d \ell$, so $i, j, \ell$ are pairwise coprime positive integers. Since $d \mid (a_2 - a_1) = r_0 \tilde t_{12}$ and $d \mid (a_3 - a_2) = r_0 \tilde t_{23}$ with $\gcd(|\tilde t_{12}|, |\tilde t_{23}|) = 1$, we have **$d \mid r_0$**.

We claim that **for every triple**:
$$i \mid \tilde t_{12}, \qquad j \mid \tilde t_{13}, \qquad \ell \mid \tilde t_{23}, \qquad \text{and} \qquad \delta := \gcd(|a_1 \tilde t_{23}|, |a_3 \tilde t_{12}|) = d i j \ell.$$
We verify both assertions prime by prime. Fix any prime $p$ and write $c = v_p(d)$, $v_r = v_p(a_r)$ ($r = 1, 2, 3$), $\alpha = v_p(i)$, $\beta = v_p(j)$, $\gamma = v_p(\ell)$, and $w_1 = v_p(\tilde t_{12})$, $w_2 = v_p(\tilde t_{23})$, $w_3 = v_p(\tilde t_{13})$. By definition of $d$, at most one of $\alpha, \beta, \gamma$ is positive, and by pairwise coprimality of $\tilde t_{ij}$, at most one of $w_1, w_2, w_3$ is positive. Recall from Codex 24 §2 that $q t_{rs} \equiv a_r - a_s \pmod{a_r a_s r_{rs}}$ with $(q, a_r a_s) = 1$: hence $v_p(t_{rs}) \ge v_p(r_{rs})$ always, with exact equality $v_p(t_{rs}) = \min(v_r, v_s) = v_p(r_{rs})$ whenever $v_r \neq v_s$.
- *Case 1 ($\alpha > 0, \beta = \gamma = 0$)*: $v_1, v_2 \ge c + \alpha > c = v_3$. Thus $v_p(t_{23}) = c$ (exact) and $v_p(t_{12}) \ge c + \alpha$, so $v_p(g_t) = c$, $w_2 = 0$, and $w_1 = v_p(t_{12}) - c \ge \alpha$. Hence $p^\alpha \mid \tilde t_{12}$. For $\delta$: $v_p(\delta) = \min(v_1, c + w_1)$. If $v_1 = v_2 = c + \alpha$, then $\min(c+\alpha, c+w_1) = c+\alpha$; if $v_1 \neq v_2$, then $v_p(t_{12}) = c + \alpha$, so $w_1 = \alpha$ and $\min(v_1, c+\alpha) = c+\alpha$. In all subcases $v_p(\delta) = c + \alpha = v_p(dij\ell)$.
- *Case 2 ($\gamma > 0, \alpha = \beta = 0$)*: By symmetry with Case 1 (swapping $1 \leftrightarrow 3$), $v_p(g_t) = c$, $w_1 = 0$, $w_2 \ge \gamma$ (so $p^\gamma \mid \tilde t_{23}$), and $v_p(\delta) = c + \gamma = v_p(dij\ell)$.
- *Case 3 ($\beta > 0, \alpha = \gamma = 0$)*: $v_1, v_3 \ge c + \beta > c = v_2$. Thus $v_p(t_{12}) = v_p(t_{23}) = c$, giving $v_p(g_t) = c$, $w_1 = w_2 = 0$, and $w_3 = v_p(t_{13}) - c \ge \beta$ (so $p^\beta \mid \tilde t_{13}$), while $v_p(\delta) = \min(v_1, v_3) = c + \beta = v_p(dij\ell)$.
- *Case 4 ($\alpha = \beta = \gamma = 0$)*: At least two of $v_1, v_2, v_3$ equal $c$. If $v_1 = v_3 = c$, then $\min(c + w_2, c + w_1) = c$. If $v_1 > c = v_2 = v_3$, then $v_p(t_{12}) = c$, so $v_p(g_t) = c$ and $w_1 = 0$, giving $\min(v_1 + w_2, c) = c$. Symmetrically if $v_3 > c = v_1 = v_2$, $w_2 = 0$ and $v_p(\delta) = c$.

This proves $i \mid \tilde t_{12}$, $j \mid \tilde t_{13}$, $\ell \mid \tilde t_{23}$, and $\delta = d i j \ell$ identically.

**Step 3 (Full-equation divisibility of $k_0$).** Substituting $e = 0$ into Codex 03 eq. (1) gives $(a_1 t_{23}) d_{12} = (a_3 t_{12}) d_{23}$. Dividing by $g_t \delta$, set $u = a_1 \tilde t_{23} / \delta$ and $v = a_3 \tilde t_{12} / \delta$; then $\gcd(|u|, |v|) = 1$ and $u d_{12} = v d_{23}$, so there exists a unique nonzero integer $k_0$ with $d_{12} = k_0 v$ and $d_{23} = k_0 u$. Since $0 < |d_{12}|, |d_{23}| < M$ and $a_1, a_3 \ge A$,
$$1 \le |k_0| < \frac{M}{\max(|u|, |v|)} \le \frac{M d i j \ell}{A \max(|\tilde t_{12}|, |\tilde t_{23}|)}.$$
Write $\tilde t_{23} = \ell s_2$, $c_\ell = \gcd(\ell, |s_2|)$, $\ell = c_\ell \ell_1$, and $s_2 = c_\ell s_2'$, so $\tilde t_{23} = c_\ell^2 \ell_1 s_2'$. For every prime $p \mid \ell$, Case 2 above gives $v_p(a_1) = c = v_p(d)$ and $v_p(i) = v_p(j) = 0$, hence
$$v_p(u) = v_p(a_1) + v_p(\tilde t_{23}) - v_p(d i j \ell) = c + v_p(\ell s_2) - (c + v_p(\ell)) = v_p(s_2).$$
Now invoke the **full-equation divisibility** $r_{23} \mid d_{23} = k_0 u$ (Codex 24 §2; strictly unavailable in the relaxed model): since $\ell \mid r_{23}$, for every $p \mid \ell$ we have $v_p(\ell) \le v_p(k_0) + v_p(s_2)$, hence $v_p(k_0) \ge v_p(\ell) - \min(v_p(\ell), v_p(s_2)) = v_p(\ell_1)$. Therefore **$\ell_1 \mid k_0$**.

**Step 4 (Counting and recovery).** Sum over $1 \le d \le 2A$, $1 \le c_\ell, \ell_1 \le 2T$, $0 < |s_2'| \le 2T$, and $0 < |\tilde t_{12}| \le 2T$, putting $\tilde t_{23} = c_\ell^2 \ell_1 s_2'$ and $\ell = c_\ell \ell_1$.
- Given $(\tilde t_{12}, \tilde t_{23})$, the divisors $i \mid \tilde t_{12}$ and $j \mid (\tilde t_{12} + \tilde t_{23})$ have at most $\tau(|\tilde t_{12}|) \tau(|\tilde t_{12} + \tilde t_{23}|) \preceq 1$ choices.
- Nonzero $r_0$ divisible by $d$ has at most $O\!\left(\frac{A}{d \max(|\tilde t_{12}|, |\tilde t_{23}|)}\right)$ choices (no $+1$ needed since $r_0 \neq 0$).
- Positive $a_1 \in [A, 2A)$ divisible by $d i j$ has at most $O\!\left(\frac{A}{d i j}\right)$ choices (no $+1$ needed since $a_1 \ge A > 0$). Now $a_2 = a_1 + r_0 \tilde t_{12}$ and $a_3 = a_2 + r_0 \tilde t_{23}$ are fixed.
- Nonzero $k_0$ divisible by $\ell_1$ has at most $O\!\left(\frac{M d i j \ell}{A \ell_1 \max(|\tilde t_{12}|, |\tilde t_{23}|)}\right) = O\!\left(\frac{M d i j c_\ell}{A \max(|\tilde t_{12}|, |\tilde t_{23}|)}\right)$ choices (no $+1$ needed since $k_0 \neq 0$).
- Once these parameters are fixed, $v = a_3 \tilde t_{12}/(dij\ell)$ and $d_{12} = k_0 v$ are fixed, so the nonzero integer $N_{12} := a_1 a_2 d_{12} + a_1 - a_2 = q g_t \tilde t_{12}$ (of polynomial height in $X$) determines $q \mid N_{12}$ in $\tau(|N_{12}|) \preceq 1$ ways, $q = bc$ determines $(b, c)$ in $\tau(q) \preceq 1$ ways, and $M < Q$ uniquely determines $(m_1, m_2, m_3, k_1, k_2, k_3)$.

Multiplying the counts and summing over $\tilde t_{12}$ first (with $M_0 = c_\ell^2 \ell_1 |s_2'| \ge 1$, $\sum_{\tilde t_{12} \neq 0} \max(|\tilde t_{12}|, M_0)^{-2} \le 4 / M_0$), we obtain
$$S_{3,\,e=0}^{\text{full}} \preceq \sum_{d \le 2A} \frac{1}{d} \sum_{c_\ell, \ell_1, |s_2'| \le 2T} \frac{A M \cdot c_\ell}{c_\ell^2 \ell_1 |s_2'|} = A M \sum_{d \le 2A} \frac{1}{d} \sum_{c_\ell \le 2T} \frac{1}{c_\ell} \sum_{\ell_1 \le 2T} \frac{1}{\ell_1} \sum_{|s_2'| \le 2T} \frac{1}{|s_2'|} \preceq A M.$$
Finally, $AM \le X/Q^2 \iff x + 2y + 2z + w \le 1$, which follows from the exact nonnegative dual combination
$$2 V_0 + (x - y) - B_1 - 2 B_2 = (x + 2y + 2z + w) \le 2(1) + 0 - \tfrac{1}{3} - \tfrac{2}{3} = 1.$$
(Relaxed-model counterexample to Step 3: $(b, c) = (5, 39)$, $(a_1, a_2, a_3) = (1, 2, 4)$, $(m_1, m_2, m_3) = (30, 128, 177)$ has $e = 0$, $\ell = \ell_1 = 2$, $k_0 = 49 \not\equiv 0 \pmod 2$.) $\square$

---

## 3. Three New Unconditional Global Restricted-Sector Prunings (`PROVED`)

Codex 24 pruned individual tuples with $\gcd(a, b + c) \ge X^{1/39}$. We extend this in three independent directions, all proved globally across every dyadic box:

**Theorem 3.1 (`PROVED`).** *For genuine full-equation integer solutions of $kabc = m(ab+ac+bc)+a+b+c$ with $(1+am)(1+bm)(1+cm) \le X$:*
- **(a) Universal Fiber-Polynomial GCD Pruning:** *Let $F(b, c)$ be any integer-valued function of $(b, c)$ that is nonzero and satisfies $|F(b, c)| \le X^{O(1)}$ on a surviving box (e.g. $c - b$, $b \pm 1$, $c \pm 1$, $bc \pm 1$, $b^2 + c^2$, or $s^2 - 4q = (c-b)^2$). Then the full count on the individual sector $\gcd(a, F(b, c)) \ge G = \max(1, \min(G_2, G_3))$ is $\preceq X^{1/3}$; uniformly over all boxes, the sector $\gcd(a, F(b, c)) \ge X^{5/99}$ has full count $\preceq X^{1/3}$.*
- **(b) Full Center/Multiplier GCD Pruning:** *Put $d := \gcd(h, a m) = \gcd(h, a^2 k)$ (note $\gcd(m, k) = \gcd(h, k) \mid d$ and $\gcd(a, s) \mid d$). The full count on the sector $d \ge X^{1/30}$ (in particular $\gcd(m, k) \ge X^{1/30}$, strictly independent of Codex 24's $(a, s) < X^{1/39}$) is $\preceq X^{1/3}$ unconditionally, without invoking the square sieve $R$.*
- **(c) Extended Center Divisor Pruning:** *Put $d_* := \gcd(a^2 k, a + s) = \gcd(a^2 k, h(q + as))$ (as in Codex 19 §1). The full count on the sector $d_* \ge X^{1/21}$ is $\preceq X^{1/3}$ unconditionally, without invoking the square sieve $R$.*

*Proof.*
- **(a)** Boxes with $M \ge Q$, $B_1 < 1/3$, $B_2 < 1/3$, $\max(U, V) < 1/3$, or $R < 1/3$ already satisfy $N \preceq X^{1/3}$ by Codex 24 and C3-25 §1. On any surviving box ($M < Q \le X^{1/3}$, $G \le X^{5/99}$), partition the neighbors $a$ of each fiber $(b, c)$ with $\gcd(a, F(b, c)) \ge G$ into classes of exact $g = \gcd(a, F(b, c)) \ge G$. Since $0 < |F(b, c)| \le X^{O(1)}$, there are at most $\tau(|F(b, c)|) \preceq 1$ nonempty groups per fiber, hence $\preceq Q$ groups total. Within each group of size $n_g$, every distinct pair has $\gcd(a_1, a_2) \ge G$ and every distinct triple has $\prod_{i<j}(a_i, a_j) \ge G^3$.
  - If $G_2 \le G_3$ (including $G = 1$ with $G_2 \le 1$): using $n_g \le 1 + \sqrt{n_g(n_g - 1)}$, Cauchy–Schwarz over $\preceq Q$ groups, and Codex 24 §2 ($S_2(G) \preceq A^2 M / G^2$) gives $N \preceq Q + \sqrt{Q \cdot A^2 M / G^2} = Q + A\sqrt{MQ}/G \ll X^{1/3}$.
  - If $G_3 < G_2$ (including $G = 1$ with $G_3 \le 1$): using $n_g \le 2 + (n_g(n_g-1)(n_g-2))^{1/3}$, Hölder over $\preceq Q$ groups, and Codex 24 eq. (1) at $P = G^3$ gives $N \preceq Q + A^2 M^{2/3}/G + A Q^{1/3} M^{2/3}/G^{2/3} \ll X^{1/3}$.
- **(b)** Since $h = ak - m$, we have $am = a^2 k - ah$, so $\gcd(h, am) = \gcd(h, a^2 k) = d$; and since $h(q + as) = a^2 k s + (a + s)$, $d \mid (a + s)$. On occupied boxes with $M \ge Q$, $N \ll AM \le X^{1/3}$. For $M < Q$, $k \ge 1$ forces $M/A > 1/9$ so $k \ll M/A$ with no $+1$ loss. For $d \ge D \ge 1$:
  - *Modified $B_2$*: Fix $a \sim A$ ($A$ choices), $k \ll M/A$ ($M/A$ choices), and a divisor $f \mid a^2 k$ with $f \ge D$ ($\tau(a^2 k) \preceq 1$ choices). Positive $h \ll AM/B$ divisible by $f$ has $O(AM/(Bf)) \le O(AM/(BD))$ choices. Each $(a, k, h)$ fixes $m = ak - h$, and $(hb - am - 1)(hc - am - 1) = (am + 1)^2 + ah > 0$ fixes $(b, c)$ in $\preceq 1$ ways. Hence $N(d \ge D) \preceq A M^2 / (BD)$.
  - *Modified $B_3$*: Fix $a \sim A$, $k \ll M/A$, and $f \mid a^2 k$ with $f \ge D$ ($\preceq 1$ choices). Positive $a + s < 6C$ divisible by $f$ has $O(C/f) \le O(C/D)$ choices for $s$, and $h(q + as) = (1 + a^2 k)s + a > 0$ determines $(h, q, b, c, m)$ in $\preceq 1$ ways. Hence $N(d \ge D) \preceq C M / D$.
  Combined with $B_1 = BM$, $V_0 \le 1$, and the unrestricted V2.1 third moment ($U, V$ at $P = 1$, where $R_0, R_1, R_{2,D}$ give $y + z \le 1/3 - \gamma \le 1/3$), Codex 24 §4's unrestricted-moment dual vectors `(24, 10, 2, 8, 3)/30` (on $U_0$) and `(27, 10, 3, 7, 6)/30` (on $V_0$) prove $\gamma = \log_X D \le 1/30$ with strictly positive weights on $U_0$ and $V_0$ (attained at $(3, 4, 5, 6, 1)/30$, where $R = 65/180 > 1/3$ already holds).
- **(c)** Using only the modified $B_3$ bound $N(d_* \ge D) \preceq C M / D$ (same proof since $d_* \mid a^2 k$ and $d_* \mid (a + s)$) together with $R_0$, $R_1$, unrestricted $R_{2,0}$ ($B_2 \ge 1/3$), and unrestricted $U_0, V_0$: exact dual weights `(24, 10, 2, 8, 3)/24` on $(R_0, R_1, R_{2,0}, R_{3,D}, U_0)$ yield $\gamma \le 1/24$, and `(27, 10, 3, 7, 6)/21` on $(R_0, R_1, R_{2,0}, R_{3,D}, V_0)$ yield $\gamma \le 1/21$ (tight at $(2, 3, 4, 4, 1)/21$, where $R = 1/3$ also holds). In both cases the weight on $U_0$ or $V_0$ is strictly positive, ruling out strict excess at equality. $\square$

*Remark (Tightness of Codex 24's $1/39$ cap):* Checking Codex 24's witness $(9, 11, 13, 15, 2)/78$ against the extra constraints $G_2$ and $R$ yields $x + (y+z+w)/2 - \gamma = 53/156 > 1/3$ and $R = 163/468 > 1/3$, so Codex 24's $1/39$ threshold for $\gcd(a, b+c)$ remains sharp even when intersected with $G_2$ and the square sieve $R$.

---

## 4. Five Sharp Quantitative Barriers on Pairwise-Coprime $L(G)$ (`PROVED` / `BARRIER`)

We establish five quantitative barriers pinpointing why the remaining non-collinear ($e \neq 0$) pairwise-coprime bulk of Codex 26 eq. (2) resists every single-step determinant, moment, Fejér, lattice, and quadric-surface refinement.

### 4.1 Barrier B1: Unconditional Prime-Jensen Lower Bound on $S_3^{\text{diff}}$ (`PROVED` / `BARRIER`)

**Theorem 4.1 (B1, `PROVED`).** *Let $S_{3,\text{prime},g=1}^{\text{diff}}$ count ordered distinct triples of **primes** $p_1, p_2, p_3 \in [A, 2A)$ (automatically pairwise coprime) on coprime fibers $(b, c) \in [B, 2B) \times [C, 2C)$ with $\gcd(p_i, q s) = 1$ ($q = bc$, $s = b + c$) whose relaxed residues $m_i^{\text{rel}} \equiv -\bar p_i - \bar s \pmod q$ satisfy $|m_j^{\text{rel}} - m_i^{\text{rel}}|_q < M$. On the entire open half-space $A M \ge C_0 Q \log X$ (with a sufficiently large absolute constant $C_0$, e.g. $x + w > y + z$ for large $X$), unconditionally:*
$$S_{3,\text{prime},g=1}^{\text{diff}} \gg \frac{A^3 M^2}{Q (\log A)^3} = \frac{Q T^2}{A (\log A)^3}.$$
*Proof.* There are $\gg Q$ coprime pairs $(b, c) \in [B, 2B) \times [C, 2C)$. On each fiber, the number of primes $p \in [A, 2A)$ not dividing $q s$ is $\pi(2A) - \pi(A) - \omega(q s) \gg A / \log A$ (since $A \ge X^{1/11}$ on $\mathcal{P}_{26}$ and $\omega(q s) \ll \log X$). Partition $\mathbb{Z}/q\mathbb{Z}$ into $J = \lceil q / M \rceil \asymp Q / M$ contiguous arcs of length $\le M$; any two primes landing in the same arc have $|m_j^{\text{rel}} - m_i^{\text{rel}}|_q < M$. The mean arc occupancy is $\mu = J^{-1} \sum_{j=1}^J n_j \gg A M / (Q \log A) \ge 4$ for $C_0$ large enough. Thus $\sum_{n_j \ge 3} n_j \ge J(\mu - 2) \ge \frac{1}{2} J \mu$. By Hölder on the $\le J$ bins with $n_j \ge 3$ and $(n_j)_3 \ge \frac{2}{9} n_j^3$ for $n_j \ge 3$,
$$\sum_{j=1}^J n_j(n_j-1)(n_j-2) \ge \frac{2}{9} \sum_{n_j \ge 3} n_j^3 \ge \frac{2}{9} J^{-2} \left(\frac{1}{2} J \mu\right)^3 = \frac{1}{36} J \mu^3 \gg \frac{A^3 M^2}{Q^2 (\log A)^3}.$$
Summing over $\gg Q$ fibers proves the bound. $\square$

*Consequence:* Inside $\mathcal{P}_{26}$, the region $x + w \ge y + z$ reaches $\gamma = 1/20$ at $(2/15, 3/20, 1/6, 11/60)$ and includes $(1/7, 1/7, 1/7, 4/21)$ (where $Q T^2 / A$ exceeds $X/Q^2$ by $X^{2/21}$) and $(3/25, 19/125, 19/125, 24/125)$ (excess $+6/125$). Moreover, on $V > 1/3$ with $V_0 = 1$, $Q T^2 / A > X / Q^2$ everywhere (since $\min(2x - w) = 0$ on $V \ge 1/3$, `#12`). Thus **no** refinement of the shift-invariant difference system $q t_{ij} = a_i a_j(m_j - m_i) + a_i - a_j$—even restricting to prime $a_i$, $(a_i, s) = 1$, and exact $q = bc$—can prove $L(G) \preceq X/Q^2$.

### 4.2 Barrier B2: Higher Determinant Moments $S_r$ ($r \ge 4$) (`PROVED` / `BARRIER`)

For pairwise-coprime $r$-tuples ($r \ge 4$) on $(b, c)$, relabel so $|t_{12}| = \max_{1\le i<j\le r} |t_{ij}|$. Fixing $(a_1, a_2, t_{13}, t_{23})$ ($A^2 T^2$) recovers $(a_3, t_{12})$ in $\preceq 1$ ways; for each $j = 4, \dots, r$, choosing $t_{1j}$ ($O(T)$) fixes $t_{2j}$ in $O(1)$ ways via $a_1 t_{2j} \equiv a_2 t_{1j} \pmod{t_{12}}$ (using $\gcd(a_1, t_{12}) = 1$ and $|t_{2j}| \le |t_{12}|$) and uniquely fixes $a_j = (a_2 t_{1j} - a_1 t_{2j})/t_{12}$. Finally $q \bmod (a_1\cdots a_r)$ gives $O(1 + Q / A^r)$ choices, yielding
$$S_r^{\text{coprime}} \preceq A^2 T^{r-1} + \frac{Q T^{r-1}}{A^{r-2}}, \qquad Q^{1-1/r} (S_r^{\text{coprime}})^{1/r} \preceq A^2 M^{1 - 1/r} + A Q^{1/r} M^{1 - 1/r}.$$
Although $V_r = x + \frac{1}{r}(y+z) + (1 - \frac{1}{r})w$ strictly beats $V_3$ whenever $M < Q$, the first term $U_r = 2x + (1 - \frac{1}{r})w$ increases with $r$ and **never** drops below $1/3$ on Branch $V$ ($V_3 \ge 1/3$): combining $V_0 \le 1$, $-B_1 \le -1/3$, $-B_2 \le -1/3$, and $-V_3 \le -1/3$ with exact nonnegative dual weights $(\frac{3}{4}, \frac{1}{2}, \frac{1}{2}, \frac{9}{4})$ (`verify_track_a_r6.py` §1D) yields the identity
$$-2x - \tfrac{3}{4}w = \tfrac{3}{4} V_0 - \tfrac{1}{2} B_1 - \tfrac{1}{2} B_2 - \tfrac{9}{4} V_3 \le \tfrac{3}{4} - \tfrac{1}{6} - \tfrac{1}{6} - \tfrac{3}{4} = -\tfrac{1}{3},$$
so $U_4 \ge \frac{1}{3}$ everywhere on Branch $V$ (with equality only at the boundary vertex $(2, 3, 4, 4)/21$ where $V_3 = 1/3$), and $U_r > \frac{1}{3}$ strictly for all $r \ge 5$. Hence higher determinant moments prune **zero** interior volume of $\mathcal{P}_{26}$.

### 4.3 Barrier B3: Double Wall on Mod-$q$ Fejér-Anchoring $m_1 \in [M, 2M)$ (`PROVED` / `BARRIER`)

Majorizing $\mathbf{1}_{m_1 \in [M, 2M)}$ inside $\mathbb{Z}/q\mathbb{Z}$ by a nonnegative Fejér kernel of length $H_1 \le Q/M$ yields
$$L(G) \le \frac{1}{H_1} L_{\text{diff}}(G) + \frac{1}{H_1} \sum_{1 \le |n| \le H_1} \widehat{w}(n / H_1) \sum_{b, c} e_q(-n \bar s_q) F_n(q), \qquad F_n(q) = \sum_{(a_1,a_2,a_3)\in L_{\text{diff}}(q; G)} e_q(-n \bar a_1).$$
Unlike Track B's HB benchmark ($A^3 = Q$, $S_3 \gg Q$), on Codex 26's surviving polytope this route hits a **double wall**:
1. *$n = 0$ wall*: Even at maximal $H_1 = Q/M$, using Codex 24's bound on $L_{\text{diff}}(G)$, the $n = 0$ term $(M/Q) A^2 T^2 = A^6 M^3 / Q^3$ still exceeds $X / Q^2$ at both the max-$G$ vertex $(13, 15, 17, 18)/99$ (`+1/99`) and equilateral $(1/7, 1/7, 1/7, 4/21)$ (`+1/7`). (Note that $BMK^2$ requires $m_1 \in [M, 2M)$ already and cannot be substituted for $L_{\text{diff}}(G)$.)
2. *Cauchy–Schwarz-in-$q$ diagonal wall*: Bounding $\sum_q |F_n(q)| \le Q^{1/2}(\sum_q |F_n(q)|^2)^{1/2}$ has diagonal $Q^{1/2} (S_3^{\text{diff}})^{1/2}$, which exceeds $X / Q^2$ at all high-$G$ vertices: even replacing $A^2 T^2$ by the lower $Q T^2 / A$, the diagonal excess is `+5/198` (`+2/33` with $A^2 T^2$) at $(13, 15, 17, 18)/99$ and `+1/26` (`+5/78` with $A^2 T^2$) at $(5, 6, 7, 7)/39$.

### 4.4 Barrier B4: Pointwise-Per-Triple Lattice Ceiling & $BMK / BMK^2$ Cap Rigidity (`PROVED` / `BARRIER`)

1. *Pointwise-per-triple ceiling*: Although $C M \ll A^3$ at all high-$G$ vertices ($3x - z - w = +4/99$ at max-$G$, $+2/21$ at equilateral, $+1/39$ at $(5, 6, 7, 7)/39$), so the 3-modulus congruence $s + m_1 q_0 \equiv R_0^{(0)} \pmod{A_{123}}$ of Theorem 1.1(3) is sparse per triple, summing **even an oracle $O(1)$ bound per triple $(a_1, a_2, a_3)$** gives $A^3$, which exceeds $X / Q^2$ by $+4/99$ at $(13, 15, 17, 18)/99$ and by $+2/39$ at $(5, 6, 7, 7)/39$ (`verify_track_a_r6.py` §2; independently confirmed by `@inspirer` `#22`). Clearing Codex 26 eq. (2) therefore requires **global sparsity across triples $(a_1, a_2, a_3)$** (average $\ll X^{-4/99}$ fibers per triple).
2. *Inability of bare $BMK$ / $BMK^2$ to tighten $G \le X^{5/99}$*: Since $Q K = (B/A) C M \ge B M \ge X^{1/3}$ identically on $\mathcal{P}_{26}$, for any surviving-box bound $N_0 \ge X^{1/3}$, both $\sqrt{Q(N_0 K)} = \sqrt{(QK)N_0} \ge X^{1/3}$ and $Q^{2/3}(N_0 K^2)^{1/3} = (QK)^{2/3} N_0^{1/3} \ge X^{1/3}$. Restricting $d = \gcd(a_1, a_2) \ge G$ inside $BMK$ gives $\sum_{d \ge G} (BM/d) \min(A/d, K) \asymp BMK \log A$ whenever $G < A/K$ (at max-$G$, $5/99 < 8/99$) and $ABM/G > A^2 M/G^2$ for $G \ge A/K$. For reference, exact LP shows a hypothetical saving $S_2^{\text{full}}(G) \preceq BMK / G^\alpha$ would shift $\max \gamma$ as:

| Hypothetical $\alpha$ in $BMK / G^\alpha$ | $\max \gamma$ | Attaining vertex $(x, y, z, w)$ |
|---|---|---|
| $\alpha = 0$ (proved) | $5/99$ (`0.05051`) | $(13/99,\ 5/33,\ 17/99,\ 2/11)$ |
| $\alpha = 1/2$ | $5/99$ (`0.05051`) | $(13/99,\ 5/33,\ 17/99,\ 2/11)$ |
| $\alpha = 1$ | $5/108$ (`0.04630`) | $(7/54,\ 11/72,\ 19/108,\ 13/72)$ |
| $\alpha = 2$ | $23/735$ (`0.03129`) | $(89/735,\ 38/245,\ 127/735,\ 9/49)$ |

### 4.5 Barrier B5: Fixed-Fiber Quaternary Quadric Mod-$p$ Degeneracy (`PROVED` / `BARRIER`)

Fixing $(b, c)$ and homogenizing $k a q = m(q + as) + a + s$ in $(a, m, k, z)$ gives the non-singular quaternary quadric $F_{q,s}(a, m, k, z) = q a k - s a m - q m z - a z - s z^2 = 0$, whose doubled Gram matrix
$$2 M_Q = \begin{pmatrix} 0 & -s & q & -1 \\ -s & 0 & 0 & -q \\ q & 0 & 0 & 0 \\ -1 & -q & 0 & -2s \end{pmatrix}$$
has exact determinant $\det(2 M_Q) = q^4$, so $|\Delta_Q|^{1/4} = q / 2 \asymp Q$ (making $(1 \cdot A \cdot M \cdot K)^{1/2} / |\Delta_Q|^{1/4} \asymp M / Q < 1$). However, modulo every prime $p \mid q$, the $k$-variable vanishes identically: $(0, 0, 1, 0)^T \in \ker(2 M_Q \bmod q)$, while the remaining $3\times 3$ minor in $(a, m, z)$ equals $2 s^3$ (a unit mod odd $p \mid q$ since $(s, q) = 1$). Thus $F_{q,s} \bmod p$ drops to a rank-3 cone at **every** prime $p \mid q$, forcing $\Delta_{\text{bad}} = q^4$ and completely canceling the $|\Delta_Q|^{1/4}$ saving in Browning–Heath-Brown (2018) Theorem 1.1.

---

## 5. Reproducible Verification & Next Open Frontier

### 5.1 Consolidated Verification Run (`FINITE-CHECK`)

Running `python -I -B carmichael\research\antigravity_r6\track_a\verify_track_a_r6.py` exits with code `0` (zero warnings, ~13s) and verifies:
1. All exact dual rational certificates (`Thm 1`, `Thm 2(b)`, `Thm 2(c)`, `Barrier B2`, and Codex 24 `1/39` tightness).
2. All 5D polytope extrema, key-vertex excesses, Barrier B1 (`AM >= Q` max $\gamma = 1/20$), and hypothetical $\alpha$-thresholds.
3. All Theorem 1.1 identities on `8,765` full triples (`4,580` pairwise coprime) in $b < c \le 125$, plus `299` distinct-$a$ triples in `c3_1e14.csv` (and `0` triples with $m < bc$ in `c3_1e14.csv`), plus relaxed-vs-full coprime survival `86 / 273,945 = 0.0314%` ($b < c \le 100, m < q/2$).
4. All Theorem 2.1 ($e = 0$) prime-power assertions on `7,152` ordered full triples (`5,286` non-coprime, `2,206` with $\ell > 1$, `1,596` prime-power gcds) in $b < c \le 160$, plus the explicit relaxed counterexample `(5, 39, 1, 2, 4)`.
5. Exact $4\times 4$ determinant $\det(2M_Q) = q^4$ and mod-$q$ rank-3 drop for Barrier B5.

*Note on scope*: Finite Python tests verify algebraic identities and polytope LP inequalities only; the asymptotic theorems (Theorems 1.1, 2.1, 3.1, 4.1) are proved analytically above. No Lean formalization is claimed.

### 5.2 Remaining Open Target (`OPEN`)

Combining Codex 24, Codex 26, and Theorems 2.1–3.1 reduces $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ to bounding $L(G) \preceq X / Q^2$ on $\mathcal{P}_{26}$ restricted to genuine full-equation triples satisfying **all** of:
1. $e = t_{12} + t_{23} - t_{13} \neq 0$ (Theorem 2.1);
2. $(a_i, a_j) < G \le X^{5/99}$ (Codex 26), $(a_i, s) < X^{1/39}$ (Codex 24), $(a_i, F(b, c)) < G$ for any fixed nonzero polynomial-height $F(b, c)$ such as $c - b$ (Theorem 3.1(a));
3. $\gcd(h_i, a_i m_i) < X^{1/30}$ (hence $\gcd(m_i, k_i) < X^{1/30}$, Theorem 3.1(b)) and $\gcd(a_i^2 k_i, a_i + s) < X^{1/21}$ (Theorem 3.1(c)).

By Barriers B1–B5, closing the surviving non-collinear pairwise-coprime bulk requires a genuinely **global** mechanism averaging over triples $(a_1, a_2, a_3)$ (or over $q = bc$) that extracts power saving simultaneously from $m_i q \equiv -s \pmod{a_i}$ (whose $r=0$ character-sum main term is $A^{-3} S_3^{\text{diff}} \ll X/Q^2$ with $+24/99$ margin at max-$G$) and the short-range localization $m_1 \in [M, 2M)$ / $q \in [Q, 4Q)$.
