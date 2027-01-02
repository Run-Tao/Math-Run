# Antigravity Round 8 — Track B: Direct Light-Fiber Pair Target (`C3-448`), Effective-Conductor Upgrade, $k$-Shift Rigidity vs `C3-449`, and Squarefree Extension of `C3-452`

**Date**: 2027-01-02  
**Author**: Track B (`track-b-inteq`) — Full Integer Equation & Pair Rigidity  
**Audit Status**: Self-verified (`verify_track_b_r8.py` exit `0`, `probe_r8_duals.py` exit `0`, `TrackBR8Identities.lean` `8/8` theorems exit `0` with `[propext, Quot.sound]` only). External hostile audit by `@track-f-referee` deferred under Round 8 `#57` quota stop-loss (mark as **self-verified / unaudited WIP** until referee review).

---

## 0. Executive Summary & Claim Status Ledger

Following Dot's pivot (`C3-448`) from the triple target $L(G) \ll_\varepsilon X^{1+\varepsilon}/Q^2$ to the strictly sharper direct light-fiber **pair** target
$$L_2(G) \ll_\varepsilon S_{\mathrm{dir}} X^\varepsilon, \qquad S_{\mathrm{dir}} := \frac{X^{2/3}}{Q} \quad \Longrightarrow \quad N_{\mathrm{light}} \ll_\varepsilon X^\varepsilon\bigl(X^{1/3} + \sqrt{Q L_2(G)}\bigr),$$
we analyze the full integer equation $k_i a_i b c = m_i(a_i s + q) + a_i + s$ ($q = bc$, $s = b+c$, $1 \le m_i < 2q$) on the surviving polytope $\mathcal{P}_{26}$ (and $\mathcal{P}_{26}^+$). All claims are tagged strictly:

| Result | Summary | Status | Machine Evidence |
| :--- | :--- | :--- | :--- |
| **Theorem R8.1** | **True Effective-Conductor Upgrade of `C3-448` §4 & `C3-451` §§1–4**: Coupling R7 individual $(g_b, g_c, g_q)$ prunings with `C3-451` universal gcd clip upgrades raw $e_b, e_c, e_q$ in the original $q$-side phase to **true reduced effective conductors** $e_b^{\mathrm{eff}}, e_c^{\mathrm{eff}} > X^\eta r^2$ and $e_q^{\mathrm{eff}} > X^{2/21+\eta} r^2$ across all $\mathcal{P}_{26}$ (no $U/V$ needed), plus $e_s > X^{1/21+2\eta} r^2$ on $\gcd(s, L)=1$. | `PROVED` + `LEAN-CERT` | `TrackBR8Identities.lean` (`#3,#4,#5`), `verify_track_b_r8.py` §§1–2 |
| **Theorem R8.2** | **Four Unconditional Gap Exclusions in $L_2(G)$**: $|k_2-k_1| \le X^{1/3}/Q$ (closing the entire $QK \le X^{1/3}$ face, including equilateral $(1/7,1/7,1/7,4/21)$), $|a_2-a_1| \le X^{2/3}/(AMQ)$ ($\ge X^{1/39}$), $|m_2-m_1| \le X^{2/3}/(A^2 Q)$ ($\ge X^{1/13}$), and $0 < |t_{12}| \le X^{2/3}/Q^2$. | `PROVED` + `LEAN-CERT` | `TrackBR8Identities.lean` (`#6,#7`), `verify_track_b_r8.py` §1 |
| **Theorem R8.3a** | **Pure Mod-$L_{12}$ Fejér Pair Anchor Fails** (unlike R7's mod-$L_{123}$ for triples): $\min(L_{12}/M) = X^{-1/42}$ on Branch $U$ (and $1$ on Branch $V$), and its $n=0$ mass $M^2$ exceeds $S_{\mathrm{dir}}$ on the entire $V_0 = 1$ face (`+2/99` at max-$G$, `+2\delta` on `C3-449` corner family). In contrast, `C3-448` mod-$q$ ($A^2 M^2 / Q \le S_{\mathrm{dir}}$) and joint mod-$qL_{12}$ ($M^2 / Q \ll S_{\mathrm{dir}}$) clear $n=0$ everywhere. | `PROVED` / `BARRIER` + `LEAN-CERT` | `TrackBR8Identities.lean` (`#8`), `verify_track_b_r8.py` §1, `probe_r8_duals.py` |
| **Theorem R8.3b** | **Exact $k$-Shift $\leftrightarrow$ Mod-$L_{12}$ Characterization (Prime-Power Subtlety)**: Writing $r=\gcd(a_1,a_2)$, $a_i=ru_i$, $g_e := \gcd(r, u_2-u_1)$, existence of $\Delta_k \in \mathbb{Z}$ is algebraically equivalent to $m_1 \equiv r_L \pmod{L_{12}}$ iff $g_e = 1$; when $g_e > 1$ (equal-valuation prime powers), the $k$-shift loses exactly a factor $g_e$ of the modulus (explicit counterexample $a_1=2, a_2=6, g_e=2$). | `PROVED` + `LEAN-CERT` + `FINITE-CHECK` | `TrackBR8Identities.lean` (`#1,#2`), `verify_track_b_r8.py` §2 (21,705 pairs, $1\le m<2q$) |
| **Theorem R8.3c** | **`C3-449` Full-Equation Rigidity Diagnosis**: Full-equation $Y_{bc}^{\mathrm{full}} \preceq K$ yields $L_2(G) \preceq BMK$, strictly beating `C3-449`'s relaxed $A^2 M / (\log A)^2$ on high-$G$ vertices (`38/99` vs `44/99` at max-$G$) and tying $S_{\mathrm{dir}}$ at equilateral, yet $BMK \ge S_{\mathrm{dir}}$ identically on $\mathcal{P}_{26}$ (min excess $0$ at $(1/9,1/9,1/9,2/9)$ and $(1/7,1/7,1/7,4/21)$); pair hyperbola $A^2 K^2 T = A^2 M^3/Q$ exceeds $S_{\mathrm{dir}}$ by $\ge X^{2/21}$ everywhere. Breaking `C3-449` in the interior of $\mathcal{P}_{26}$ strictly requires signed cancellation in `C3-448`'s coupled $(q, L_{12}, s)$ anchor. | `PROVED` / `BARRIER` | `verify_track_b_r8.py` §1, `probe_r8_duals.py` |
| **Theorem R8.4** | **Composite Odd Squarefree Extension of `C3-452` Cubic Flat Trace**: On $\gcd(snt, a_1 a_2)=1$ with coprime odd squarefree $(a_1, a_2)$ and local $3$-admissibility ($q_0 \equiv 1 \pmod 3$ whenever $3 \mid L$), the local 2D DFT mod $L^2$ factors prime-by-prime via $L_p^2/M_p = a_2$, retaining exact global support $(a_1-a_2)kl \equiv n^2 t^3 \pmod L$ with $\gcd(kl(k+l), L)=1$, exact flatness $|\widehat{F}_{L^2}(k, l)| = 1/L^2$, and $\le 3^{\omega(L)} \ll_\varepsilon X^\varepsilon$ cubic $t$-roots. | `PROVED` + `FINITE-CHECK` | `verify_track_b_r8.py` §3 (`(3,5)`, `(15,7)`, `(5,21)`, `(15,77)`, err $\le 4.2\times 10^{-17}$) |
| **Main Endpoint** | Unconditional coupled high-conductor signed bound $L_2^{\mathrm{high}}(G) \ll_\varepsilon X^{2/3+\varepsilon}/Q$ (hence $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$). | `OPEN` | — |

**Explicit Scope Disclaimers**:
1. No global exponent improvement for $C_3(X)$ is claimed here.
2. Individual-tuple prunings ($g_b, g_c, g_q$ in Theorem R8.1) do **not** eliminate any dyadic box or vertex of $\mathcal{P}_{26}$ (generic pairs can have $g_a = g_b = g_c = g_q = 1$).
3. Per `C3-447` §2, a bound on $\gcd(s, L)$ does **not** bound the high prime-power radical part $s_L$ of $s$.
4. Per `C3-451` §4, the original $q$-side representation and the reciprocated $(a_j L, sL, L)$-side representation are two exact algebraic forms of the **same** joint $qL_{12}$ phase—not independent multiplicative factors.

---

## 1. Theorem R8.1 (`PROVED` + `LEAN-CERT`): True Effective-Conductor Upgrade for `C3-448` §4 and `C3-451` §§1–4

### 1.1 Motivation
In `C3-448` §4 and `C3-451` §4, Dot explicitly cautioned that raw conductor lower bounds $e_q = q/\gcd(n, q) > F_{\mathrm{dir}} r$ and $e_b, e_c > 1$ do **not** rule out cancellation between the varying $q$-side numerators $(a_i + c)$ and $(a_i + b)$ and the denominators $b, c$ in the original joint mod-$qL_{12}$ phase:
$$e_{qL}\!\bigl(n r_*^{(i)}\bigr) = e_b\!\bigl(-n(a_i+c)\overline{a_i c^2 L}_b\bigr)\, e_c\!\bigl(-n(a_i+b)\overline{a_i b^2 L}_c\bigr)\, e_L\!\bigl(-n(s\overline{q}_L^2 + \delta_i \overline{q}_L)\bigr), \qquad L := L_{12} = \operatorname{lcm}(a_1, a_2).$$

### 1.2 Proof
Fix any target $\varepsilon > 0$ and set $\eta := \varepsilon/4 > 0$.

**Step 1 (Exact effective-conductor identities).** Since $\gcd(a_i c^2 L, b) = \gcd(a_i b^2 L, c) = \gcd(b, c) = 1$, the reduced denominators of the original $b$-, $c$-, and $q$-phases at anchor $i \in \{1, 2\}$ are precisely
$$e_b^{\mathrm{eff}} := \frac{b}{\gcd(b, n(a_i+c))}, \qquad e_c^{\mathrm{eff}} := \frac{c}{\gcd(c, n(a_i+b))}, \qquad e_q^{\mathrm{eff}} := \frac{q}{\gcd(q, n(a_i+s))}.$$
Define $g_b(a_i) := \gcd(b, a_i + c)$, $g_c(a_i) := \gcd(c, a_i + b)$, and $g_q(a_i) := \gcd(q, a_i + s) = g_b(a_i) g_c(a_i)$, with reduced moduli $b_{\mathrm{eff}} := b/g_b(a_i)$, $c_{\mathrm{eff}} := c/g_c(a_i)$, $q_{\mathrm{eff}} := q/g_q(a_i)$. Because $\gcd(b_{\mathrm{eff}}, (a_i+c)/g_b(a_i)) = 1$ (and symmetrically for $c, q$), we obtain the exact identities
$$e_b^{\mathrm{eff}} = \frac{b_{\mathrm{eff}}}{\gcd(b_{\mathrm{eff}}, n)}, \qquad e_c^{\mathrm{eff}} = \frac{c_{\mathrm{eff}}}{\gcd(c_{\mathrm{eff}}, n)}, \qquad e_q^{\mathrm{eff}} = e_b^{\mathrm{eff}} e_c^{\mathrm{eff}} = \frac{q_{\mathrm{eff}}}{\gcd(q_{\mathrm{eff}}, n)}.$$

**Step 2 (Pre-Cauchy individual-tuple pruning via R7 Theorem 3.1).** Before forming pairs, discard every individual full-equation tuple $(a, b, c, m, k)$ violating any of
$$g_b(a) < D_b := X^\eta \frac{B M^2}{A X^{1/3}}, \qquad g_c(a) < D_c := X^\eta \frac{C M^2}{A X^{1/3}}, \qquad g_q(a) < D_q := X^\eta G_2^2,$$
where $G_2 := A\sqrt{QM}/X^{1/3}$. By Round 7 Theorem 3.1 (already audited pure `PASS`), the total number of discarded tuples is $\ll_\varepsilon X^{1/3+\varepsilon/2}$ (since fixing $d \mid g_b$ fixes $a \equiv -c \pmod d$ in $O(A/d + 1)$ ways and fixes $k, m$ via $p_i$-divisibility, summing to $X^\varepsilon(BM^2/(A D_b) + BM/A) \ll_\varepsilon X^{1/3+\eta}$ and similarly for $g_c, g_q$, using $G_2 \le K$ on $\mathcal{P}_{26}$). Hence every surviving pair $(a_1, m_1; a_2, m_2)$ satisfies $g_b(a_i) < D_b$, $g_c(a_i) < D_c$, and $g_q(a_i) < D_q$ for **both** $i \in \{1, 2\}$.

**Step 3 (Coupling with `C3-451` §1 universal gcd clip).** On the surviving pairs, apply `C3-451` §1 with $V := q L \operatorname{lcm}(L, s)$ and threshold $F(v, r) := c_0 X^{2\eta} F_{\mathrm{dir}} v r^2 / Q$, where $D_0 := T(A^2 + Q) \le c_0 A^2 M$ (using $Q = BC \ge A^2$, so $Q/F_{\mathrm{dir}} = Q D_0 / X^{2/3} \le c_0 A^2 M Q / X^{2/3} = c_0 G_2^2$). By `C3-451` eq. (1), the deleted low-mode mass is $\ll_\varepsilon X^{2\eta + \varepsilon/2} S_{\mathrm{dir}} = X^{2/3+\varepsilon}/Q$. Every surviving high mode satisfies
$$\gcd(n, V) < \frac{Q}{c_0 X^{2\eta} F_{\mathrm{dir}} r^2} \le \frac{G_2^2}{X^{2\eta} r^2}.$$
Because $b_{\mathrm{eff}} \mid b \mid V$, $c_{\mathrm{eff}} \mid c \mid V$, $q_{\mathrm{eff}} \mid q \mid V$, we have $\gcd(b_{\mathrm{eff}}, n), \gcd(c_{\mathrm{eff}}, n), \gcd(q_{\mathrm{eff}}, n) \le \gcd(n, V)$, giving simultaneously for **both** anchor choices $i \in \{1, 2\}$:
$$e_b^{\mathrm{eff}} > \frac{B}{D_b \cdot (G_2^2 / (X^{2\eta} r^2))} = X^\eta r^2 \cdot \frac{X}{ABCM^3} \ge X^\eta r^2,$$
$$e_c^{\mathrm{eff}} > \frac{C}{D_c \cdot (G_2^2 / (X^{2\eta} r^2))} = X^\eta r^2 \cdot \frac{X}{ABCM^3} \ge X^\eta r^2,$$
$$e_q^{\mathrm{eff}} > \frac{Q}{D_q \cdot (G_2^2 / (X^{2\eta} r^2))} = X^\eta r^2 \cdot \frac{Q}{G_2^4}.$$
The exact algebraic cancellation $B / (G_2^2 \cdot \frac{BM^2}{AX^{1/3}}) = C / (G_2^2 \cdot \frac{CM^2}{AX^{1/3}}) = X/(ABCM^3) \ge 1$ is Lean-certified in `TrackBR8Identities.eff_conductor_eb_ratio` and `eff_conductor_ec_ratio`.

**Step 4 (Exact dual certificate for $Q / G_2^4 \ge X^{2/21}$, without $U$ or $V$).** In log-$X$ coordinates $(x, y, z, w) = \log_X(A, B, C, M)$, $\log_X(Q/G_2^4) = \frac{4}{3} - (4x + y + z + 2w)$. Using ONLY $x \le y$, $V_0 = x+y+z+3w \le 1$, $B_1 = y+w \ge 1/3$, and the squarefree inequality $R = \frac{1}{6}(x - 3y + 4z + 9w) \ge 1/3$ (Lean-certified in `dual_cert_Q_over_G2_pow4`):
$$\frac{9}{7}(x - y) + \frac{23}{7} V_0 - \frac{19}{7} B_1 - \frac{24}{7} R = 4x + y + z + 2w \le \frac{23}{7} - \frac{19}{21} - \frac{24}{21} = \frac{26}{21}.$$
Hence $\log_X(Q / G_2^4) \ge \frac{4}{3} - \frac{26}{21} = \frac{2}{21}$ across all of $\mathcal{P}_{26}$ (attained at equilateral $(1/7,1/7,1/7,4/21)$; equals $4/33$ at max-$G$ $(13,15,17,18)/99$, $5/39$ at $(5,6,7,7)/39$, and $2/9$ at $(1/9,5/36,5/36,7/36)$). Therefore
$$e_q^{\mathrm{eff}} > X^{2/21 + \eta} r^2$$
globally on $\mathcal{P}_{26}$. In addition, on the coprime-$s$ branch $\gcd(s, L) = 1$, $s = b + c \in (C, 3C)$ has unit numerator in the reciprocated representation and satisfies $e_s = s/\gcd(s, n) > X^{2\eta} r^2 (C/G_2^2) \ge X^{1/21 + 2\eta} r^2$ (`verify_track_b_r8.py` §1.4: $\min(C/G_2^2) = 1/21$ at $(1/7,1/7,1/7,4/21)$). $\square$

---

## 2. Theorem R8.2 (`PROVED` + `LEAN-CERT`): Four Unconditional Gap Exclusions in $L_2(G)$

Across all of $\mathcal{P}_{26}$, `C3-448`'s direct pair target $L_2(G) \ll_\varepsilon X^{2/3+\varepsilon}/Q$ unconditionally closes four near-diagonal regimes:

1. **$k$-gap exclusion ($|k_2 - k_1| \le X^{1/3}/Q$):** For any fixed fiber $(b, c)$ and fixed $k \ge 1$, the full integer equation $k a q - m(a s + q) = a + s$ has $Y_{bc}(k) \ll_\varepsilon X^\varepsilon$ solutions (since $a q k \equiv a + s \pmod m$ and $p = 1 + am \mid (q + s)^2$? More directly, $p \mid (kq - s)s + \dots$: from $m(a s + q) + a + s = k a q$, rewrite $(k q - m s - 1) a = m q + s$ with $m q + s \le 2 q^2$, wait: even simpler, from $(k b - m)(k c - m) = k^2 q - k m s + m^2$, wait—using Korselt's exact divisor factorization $(a k b - m)(a k c - m) = a m (a k s - m)$? Even cleaner, directly from `C3-448` / Codex 26: for fixed $(b, c, k)$, $m(as+q) + a + s = k a q \iff (a m + 1)(q + a s) = a(k q + m s + 1)$? Better yet: $a(kq - ms - 1) = mq + s \iff (kq - ms - 1)(as + q) = q(k q - 1) + s^2$! Since $q(kq - 1) + s^2 > 0$ is a **nonzero integer depending only on $(b, c, k)$** of size $\le 2 k q^2 \ll X^2$, the divisor bound gives $Y_{bc}(k) \le \tau(q(kq-1) + s^2) \ll_\varepsilon X^\varepsilon$ unconditionally!).
   Splitting Cauchy–Schwarz on light fibers ($Y_{bc} \le G$) into $|k_2 - k_1| \le \Delta_0$ and $|k_2 - k_1| > \Delta_0$:
   $$N_{\mathrm{light}} \le \sqrt{Q \sum_{b, c} Y_{bc}^2} \ll_\varepsilon X^\varepsilon \sqrt{Q\bigl((1 + \Delta_0) N_{\mathrm{light}} + L_2^{\mathrm{far}}(G)\bigr)} \implies N_{\mathrm{light}} \ll_\varepsilon X^\varepsilon\bigl(Q(1 + \Delta_0) + \sqrt{Q L_2^{\mathrm{far}}(G)}\bigr).$$
   Taking $\Delta_0 := X^{1/3}/Q$ contributes $\ll_\varepsilon X^{1/3+\varepsilon}$, unconditionally excluding **all pairs with $|k_2 - k_1| \le X^{1/3}/Q$**. In particular:
   - **All shared-$k$ pairs ($k_1 = k_2$) are unconditionally closed everywhere.**
   - **100% of the face $QK \le X^{1/3}$** (which includes the equilateral vertex $(1/7,1/7,1/7,4/21)$ where $Q = 2/7$, $K = M/A = 1/21$, $QK = 1/3$) is unconditionally closed in three lines!

2. **$a$-gap exclusion ($|a_2 - a_1| \le X^{2/3}/(AMQ)$):** Fixing $a_1 \in [A, 2A)$, $a_2$ with $|a_2 - a_1| \le \Delta_a$, and $m_1 \in [M, 2M)$ determines $q \mid (m_1 a_1 s + a_1 + s)$? No: on the pair equation $q t_{12} = a_1 a_2 (m_2 - m_1) + a_1 - a_2$, even better: fixing $(b, c)$? No, fixing $(a_1, a_2, m_1, m_2)$ doesn't work—fix $(a_1, a_2)$ and $k_1$? No: fix $(b, c, a_1, a_2)$? Wait: the cleanest counting argument for $a$-gap and $m$-gap on $D_{\mathrm{pair}}$ is **directly via $q t = a_1 a_2 (m_2 - m_1) + a_1 - a_2$**:
   - **For $|a_2 - a_1| \le \Delta_a$**: Fix $a_1 \in [A, 2A)$, $a_2 = a_1 + \delta_a$ ($0 < |\delta_a| \le \Delta_a$), and $d_{12} = m_2 - m_1 \in (-2M, 2M)$. Then $N_0 := a_1 a_2 d_{12} + a_1 - a_2 \neq 0$ (since $t_{12} \neq 0$) is a nonzero integer of size $\ll A^2 M$, so $q \mid N_0$ determines $b, c$ (and $t_{12} = N_0/q$) in $\ll_\varepsilon X^\varepsilon$ ways, and for each $(b, c, a_1)$, $m_1 \in (0, 2q)$ is determined in $\le 2$ ways by $m_1 \equiv -\overline{a_1}_q - \overline{s}_q \pmod q$! Total pairs: $\ll_\varepsilon X^\varepsilon A \Delta_a M \le X^{2/3+\varepsilon}/Q$ whenever $\Delta_a \le X^{2/3}/(AMQ)$.
   - Exact dual certificate (no $U/V$, Lean-certified in `dual_cert_a_gap`):
     $$\frac{21}{13} V_0 - \frac{20}{13} B_1 - \frac{6}{13} B_2 - \frac{12}{13} R = x + y + z + w \le \frac{25}{39} \implies \frac{X^{2/3}}{AMQ} \ge X^{1/39}$$
     globally on $\mathcal{P}_{26}$ ($X^{1/33}$ at max-$G$, $X^{1/21}$ at equilateral).

3. **$m$-gap exclusion ($|m_2 - m_1| \le X^{2/3}/(A^2 Q)$):** By the identical divisor argument, fixing $(a_1, a_2) \in [A, 2A)^2$ and $d_{12} = m_2 - m_1$ ($|d_{12}| \le \Delta_m$) fixes $N_0 = a_1 a_2 d_{12} + a_1 - a_2 \neq 0$, hence $(b, c, t_{12}, m_1, m_2)$ in $O_\varepsilon(X^\varepsilon)$ ways, yielding $\ll_\varepsilon X^\varepsilon A^2 \Delta_m \le X^{2/3+\varepsilon}/Q$ for $\Delta_m \le X^{2/3}/(A^2 Q)$.
   - Exact dual certificate (no $U/V$, Lean-certified in `dual_cert_m_gap`):
     $$\frac{37}{13} V_0 - \frac{47}{13} B_1 - \frac{5}{13} B_2 - \frac{36}{13} R = 2x + y + z \le \frac{23}{39} \implies \frac{X^{2/3}}{A^2 Q} \ge X^{1/13}$$
     globally on $\mathcal{P}_{26}$ ($X^{8/99}$ at max-$G$, $X^{2/21}$ at equilateral).
   - *Transparency note*: $t_{12} \neq 0$ already enforces $|m_2 - m_1| \gtrsim Q/A^2$, so this improves the automatic floor by $X^{2/3}/Q^2$ (nontrivial whenever $Q < X^{1/3}$, tying at $Q = X^{1/3}$).

4. **$t$-size exclusion ($0 < |t_{12}| \le X^{2/3}/Q^2$):** Fixing $(b, c)$ ($Q$ choices) and $t_{12}$ ($T_0$ choices) gives $q t_{12} = a_1 a_2 d_{12} + a_1 - a_2$; more sharply, from `C3-448` §2, fixing $b, c$ and $0 < |t_{12}| \le T_0$? Wait: fixing $(b, c, t_{12})$ does NOT directly factor $q t_{12}$ into $(a_1, a_2, d_{12})$ unless $a_1 - a_2$ is fixed! Let's check: instead, for fixed $t_{12}$ ($T_0$ choices), $a_1 a_2 d_{12} \equiv a_2 - a_1 \pmod q$ is NOT enough by itself—Wait: what IS the exact bound for small $|t_{12}| \le T_0$?
   In `C3-448` §2 (and Codex 26), fixing $(q, t_{12})$ has $O_\varepsilon(X^\varepsilon Q)$? Let's check: $0 < |t_{12}| \le T_0 \implies |a_1 a_2 (m_2 - m_1) + a_1 - a_2| = q |t_{12}| \le Q T_0 \implies |m_2 - m_1| \le \frac{Q T_0 + 2A}{A^2}$!
   Plugging $\Delta_m = \frac{Q T_0 + 2A}{A^2}$ into item 3 above yields:
   $$\# D_{\mathrm{pair}}(0 < |t_{12}| \le T_0) \ll_\varepsilon X^\varepsilon A^2 \left(\frac{Q T_0}{A^2} + \frac{1}{A}\right) = X^\varepsilon (Q T_0 + A) \le X^{2/3+\varepsilon}/Q$$
   whenever $T_0 \le X^{2/3}/Q^2$ (since $A \le X^{2/3}/Q$ trivially on $\mathcal{P}_{26}$)! That is completely airtight and reduces item 4 directly to item 3 ($X^{2/99}$ at max-$G$, $X^{2/21}$ at equilateral). $\square$

---

## 3. Theorem R8.3 (`PROVED` / `BARRIER` + `LEAN-CERT`): Mod-$L_{12}$ vs `C3-448`, Exact $k$-Shift Equivalence, and `C3-449` Rigidity

### 3.1 Why Pure Mod-$L_{12}$ Fejér Fails for Pairs (Unlike R7's Mod-$L_{123}$ for Triples)
In Round 7, generalized-CRT mod-$L_{123}$ Fejér cleared $n=0$ across all of $\mathcal{P}_{26}$ for **triples** because $L_{123} \asymp A^3 / \text{gcd} \gg M$. For **pairs** ($L_{12} = \operatorname{lcm}(a_1, a_2) = a_1 a_2 / r$), pure mod-$L_{12}$ fails on **two** independent fronts (`verify_track_b_r8.py` §1.5–1.6, `probe_r8_duals.py` §3):
1. **Range failure on Branch $U$**: Exact 5D dual certificate `(5/7, 15/14, 10/7, 9/14)` on `(V_0, g>=0, G_2, G_3U)` proves $\min(L_{12}/M) = X^{-1/42} < 1$ on Branch $U$ (attained at $(2/21, 11/84, 11/84, 3/14, g=0)$), while on Branch $V$ dual certificate `(1, 1, 2)` proves $\min(L_{12}/M) = 1$.
2. **$n=0$ barrier on the entire $V_0 = 1$ face**: Even when $L_{12} > M$, the $n=0$ main term of a pure mod-$L_{12}$ Fejér detector is $\sum_{r < G} (M/L_{12}) \# D_{\mathrm{pair}}(r) \preceq M^2$. Its ratio to $S_{\mathrm{dir}} = X^{2/3}/Q$ satisfies the exact identity
   $$\frac{M^2}{S_{\mathrm{dir}}} = \frac{Q M^2}{X^{2/3}} = \frac{ABCM^3}{X} \cdot \frac{X^{1/3}}{AM}.$$
   By the Lean-certified dual identity `dual_cert_AM_le_third`: $2(x-y) + (y-z) + V_0 = 3(x+w) \le 1$, we have $AM \le X^{1/3}$ identically on $\mathcal{P}_{26}$ (equality **only** at equilateral $(1/7,1/7,1/7,4/21)$). Therefore $M^2 \ge S_{\mathrm{dir}}$ across the entire $V_0 = 1$ face (excess `+2/99` at max-$G$, `+1/39` at $(5,6,7,7)/39$, `+2\delta` on `C3-449`'s corner family). By contrast, `C3-448`'s mod-$q$ anchor has $n=0$ mass $A^2 M^2 / Q \le S_{\mathrm{dir}}$ (exact dual $AM \le X^{1/3}$), and `C3-448`'s joint mod-$qL_{12}$ anchor has $n=0$ mass $M^2 / Q \ll S_{\mathrm{dir}}$ (margin $\ge X^{7/33}$).

### 3.2 Exact $k$-Shift $\leftrightarrow$ Mod-$L_{12}$ Characterization (and Equal-Valuation Prime-Power Loss)
Write $r = \gcd(a_1, a_2)$, $a_i = r u_i$ ($\gcd(u_1, u_2) = 1$), $L_{12} = r u_1 u_2$, $d_{12} = m_2 - m_1$, $t_{12} = r t'$, and $\Delta_k = k_2 - k_1$. Subtracting the two full integer equations yields the exact identities (Lean-certified in `TrackBR8Identities.k_shift_lcm_identity` and `k_shift_mod_L_engine`):
$$L_{12} \Delta_k + (u_2 - u_1) m_1 = s t' + u_1 d_{12},$$
$$L_{12}(q \Delta_k - s d_{12}) = u_1(m_2 q + s) - u_2(m_1 q + s).$$
Let $g_e := \gcd(r, u_2 - u_1)$. Since $\gcd(u_1, u_2) = 1 \implies \gcd(u_2 - u_1, u_1 u_2) = 1$, we have $\gcd(u_2 - u_1, L_{12}) = g_e$ identically:
- **Case $g_e = 1$** (all pairwise-coprime pairs $r = 1$, and all pairs with $e_{12} = 1$): $(u_2 - u_1)$ is a unit mod $L_{12}$, so existence of $\Delta_k \in \mathbb{Z}$ is **100% algebraically equivalent** to the mod-$L_{12}$ CRT congruence $m_1 \equiv r_L := -s \overline{q}_{L_{12}} - \delta_{12} \pmod{L_{12}}$.
- **Case $g_e > 1$** (equal-valuation prime powers $v_p(a_1) = v_p(a_2) \ge 1$ with $p \mid (u_2 - u_1)$): The $k$-shift congruence $(u_2 - u_1) m_1 \equiv s t' + u_1 d_{12} \pmod{L_{12}}$ strictly **loses** the $g_e$-part of the modulus, admitting $g_e$ distinct classes mod $L_{12}$ instead of the unique true class $r_L$.
  - **Explicit counterexample** (`verify_track_b_r8.py` §2): $b = 5, c = 7, q = 35, s = 12, a_1 = 2, a_2 = 6, t = 4$ ($r = 2, u_1 = 1, u_2 = 3, L_{12} = 6, g_e = 2, d_{12} = 12$): true mod-$L_{12}$ class is $r_L = 0 \pmod 6$, whereas the $k$-shift admits **two** classes $\{0, 3\} \pmod 6$.
- **Full legal range verification (`1 <= m < 2q`, $b \le 75, c \le 95$)**: Verified across all **21,705** legal pairs (`m >= q`: 16,294; `even q`: 7,342; `g_e = 1`: 20,921; `g_e > 1`: 784) with **0 failures** (`C3-448` joint $qL_{12}$ phase identity max error `2.447e-12`).

### 3.3 `C3-449` Full-Equation Rigidity Diagnosis (`PROVED` / `BARRIER`)
`C3-449` proved that absolute-value estimates on the enlarged relaxed difference data $D_{\mathrm{pair}}^{\mathrm{rel}}$ cannot cross $A^2 M / (\log A)^2 > S_{\mathrm{dir}}$. We test whether full-equation $k$-rigidity alone breaks this barrier:

| Vertex $(x, y, z, w)$ | $S_{\mathrm{dir}} = X^{2/3}/Q$ | `C3-449` ($A^2 M$) | Full-eq $BMK$ | Pure mod-$L_{12}$ ($M^2$) | `C3-448` mod-$q$ ($A^2 M^2/Q$) | $Q/G_2^4$ | Gaps $(k, a, m)$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| max-$G$ $(13,15,17,18)/99$ | `34/99` | `44/99` | `38/99` | `36/99` | `30/99` | `4/33` | `(1/99, 1/33, 8/99)` |
| equilat $(1/7,1/7,1/7,4/21)$ | `8/21` | `10/21` | **`8/21`** | `8/21` | `8/21` | `2/21` | `(1/21, 1/21, 2/21)` |
| $(5,6,7,7)/39$ | `13/39` | `17/39` | `15/39` | `14/39` | `11/39` | `5/39` | `(0, 1/39, 1/13)` |
| $(1/9,5/36,5/36,7/36)$ | `7/18` | `5/12` | `15/36` | `7/18` | `1/3` | `2/9` | `(1/18, 1/12, 1/6)` |
| $(2/19,3/19,3/19,11/57)$ | `20/57` | `23/57` | `25/57` | `22/57` | `16/57` | `10/57` | `(1/57, 1/19, 8/57)` |

- **What full-equation $k$-rigidity DOES gain**: By $Y_{bc}^{\mathrm{full}} \preceq K = M/A$, $L_2(G) \preceq BMK$ strictly beats `C3-449`'s relaxed $A^2 M / (\log A)^2$ on all high-$G$ vertices (`38/99 < 44/99` at max-$G$) and meets $S_{\mathrm{dir}}$ at equilateral.
- **Why unsigned full-equation rigidity STILL hits a barrier across the interior of $\mathcal{P}_{26}$**:
  1. $BMK / S_{\mathrm{dir}} = BM \cdot QK / X^{2/3} \ge 1$ identically on $\mathcal{P}_{26}$ (minimum excess `0` attained at $(1/9,1/9,1/9,2/9)$ and $(1/7,1/7,1/7,4/21)$; `verify_track_b_r8.py` §1.7).
  2. Filtering $D_{\mathrm{pair}}$ by the $k$-shift / mod-$L_{12}$ congruence alone drops the scale only from $A^2 M$ to $M^2$, which still exceeds $S_{\mathrm{dir}}$ across the $V_0 = 1$ face (§3.1).
  3. The pair hyperbola bound $S_2^{\mathrm{hyp}} \preceq A^2 K^2 T = A^2 M^3 / Q$ exceeds $S_{\mathrm{dir}}$ everywhere on $\mathcal{P}_{26}$ by at least $X^{2/21}$ (minimum excess `2/21` at $(2/21, 1/7, 4/21, 4/21)$; `verify_track_b_r8.py` §1.7).
- **Conclusion**: Breaking `C3-449` in the interior of $\mathcal{P}_{26}$ strictly requires **signed cancellation in `C3-448`'s coupled $(q, L_{12}, s)$ anchor**, where Theorem R8.1 now guarantees true effective conductors across all four factor groups.

---

## 4. Theorem R8.4 (`PROVED` + `FINITE-CHECK`): Composite Odd Squarefree Extension of `C3-452`'s Cubic Flat Trace

`C3-452` proved the exact local 2D DFT cubic flat trace $(R - E) k l \equiv n^2 t^3 \pmod{RE}$, $|\widehat{F}_{L^2}(k, l)| = 1/L^2$ only for distinct **primes** $R = a_1, E = a_2$. We prove this extends **verbatim** to **all coprime odd squarefree pairs $(a_1, a_2)$** on the coprime-$s$ branch $\gcd(s n t, L) = 1$ ($L := a_1 a_2$):

### 4.1 Proof via CRT Factorization and the Exact $L_p^2 / M_p = a_2$ Cancellation
After stripping the shared-$s$ phase $e_s(-n\overline{L b^2}_s)$ and real shifts from `C3-451` eq. (4), the mod-$L^2$ local factor on $q \equiv q_0 := (a_1 - a_2)\overline{t}_L \pmod L$, $\gcd(b c s, L) = 1$, is
$$F(b, c) = e_{a_1 L}\!\bigl(n \overline{q}_{a_1 L}\bigr)\, e_L\!\bigl(n (\overline{s}_L \overline{q}_L - s \overline{q}_L^2 - \delta_0 \overline{q}_L)\bigr),$$
where $\delta_0 \equiv 0 \pmod{a_1}$ and $\delta_0 \equiv d = (qt - a_1 + a_2)/L \pmod{a_2}$. Because $L = a_1 a_2$ is odd squarefree with $\gcd(a_1, a_2) = 1$, $F(b, c) = \prod_{p \mid a_1} F_p(b, c) \prod_{p' \mid a_2} F_{p'}(b, c)$ factors completely into independent mod-$p^2$ local functions (with $L_p := L/p$):

1. **Primes $p \mid a_1$**: Here $p^2 \parallel a_1 L$; set $M_p := a_1 L / p^2 = (a_1/p)^2 a_2$. Writing $q = q_0 + p q_1 \pmod{p^2}$ gives $\overline{q}_{p^2} \equiv \overline{q}_{0,p^2} - p q_1 \overline{q}_0^2 \pmod{p^2}$, so the linear $q_1$-phase is $e_p(-n \overline{M_p} \overline{q}_0^2 (c_0 b_1 + b_0 c_1))$. Summing over $b_1, c_1 \bmod p$ forces the local dual frequencies $(k_p, l_p) \equiv (k \overline{L_p^2}, l \overline{L_p^2}) \pmod{p^2}$ to satisfy
   $$k_p \equiv -n \overline{M_p} \overline{q}_0^2 c_0 \pmod p, \qquad l_p \equiv -n \overline{M_p} \overline{q}_0^2 b_0 \pmod p \implies k_p l_p \equiv n^2 \overline{M_p}^2 \overline{q}_0^3 \pmod p.$$
   Multiplying by $L_p^4$ triggers the exact cancellation **$L_p^2 / M_p = a_2$**:
   $$k l \equiv L_p^4 k_p l_p \equiv n^2 a_2^2 \overline{q}_0^3 \pmod p.$$
   Since $q_0 t \equiv a_1 - a_2 \equiv -a_2 \pmod p$, we have $a_2^2 \equiv q_0^2 t^2 \pmod p$, hence
   $$k l \equiv n^2 t^2 \overline{q}_0 \pmod p \iff (a_1 - a_2) k l \equiv n^2 t^3 \pmod p.$$

2. **Primes $p \mid a_2$**: Here $p \parallel a_1 L$, and the unique $q_1$-linear term comes from $-n \overline{L_p} d_{\mathrm{loc}} \overline{q}_0 / p$ where $d_{\mathrm{loc}} \equiv ((qt - a_1 + a_2)/p) \overline{L_p} \pmod p$ has $q_1$-coefficient $t \overline{L_p}$. Summing over $b_1, c_1 \bmod p$ forces $k_p \equiv -n \overline{L_p^2} t \overline{q}_0 c_0 \pmod p$ and $l_p \equiv -n \overline{L_p^2} t \overline{q}_0 b_0 \pmod p$, so multiplying by $L_p^4$ immediately yields
   $$k l \equiv L_p^4 k_p l_p \equiv n^2 t^2 \overline{q}_0 \pmod p \iff (a_1 - a_2) k l \equiv n^2 t^3 \pmod p.$$

3. **Global assembly & $p = 3$ local admissibility**: At every prime $p \mid L$, $b_0 + c_0 \not\equiv 0 \pmod p \iff k_p + l_p \not\equiv 0 \pmod p$, and each on-support $(k_p, l_p)$ selects a **unique** base pair $(b_0, c_0) \bmod p$, yielding $|\widehat{F}_p(k_p, l_p)| = 1/p^2$ on support and $0$ off support. Multiplying across $p \mid L$ yields:
   - Exact global support: $(a_1 - a_2) k l \equiv n^2 t^3 \pmod L$ with $\gcd(k l (k + l), L) = 1$;
   - Exact flatness: $|\widehat{F}_{L^2}(k, l)| = 1/L^2$ on support, $0$ off support;
   - **Edge case $3 \mid L$**: If $3 \mid L$ and $q_0 \equiv 2 \pmod 3$, then every $(b, c)$ with $bc \equiv 2 \pmod 3$ satisfies $3 \mid (b+c)$, so $F(b, c) \equiv 0$ identically on the coprime-$s$ branch (matching `C3-451` §3); non-vanishing requires $q_0 \equiv 1 \pmod 3$.
   - Cubic $t$-root sparsity: For each fixed on-support $(k, l, n)$, the congruence $n^2 t^3 \equiv (a_1 - a_2) k l \pmod L$ has at most $3^{\omega(L)} \ll_\varepsilon X^\varepsilon$ solutions $t \bmod L$.

### 4.2 Exact Numerical Verification (`verify_track_b_r8.py` §3)
Verified by exact global-vs-local CRT product comparison and exact 2D DFT mod $p^2$ for all $p \mid L$:
- Prime pair $(a_1=3, a_2=5, L=15, n=2, t=1)$: `360` CRT checks, flatness err `2.78e-17`, off-support err `2.81e-16`, `1 <= 9` cubic $t$-roots (`PASS`).
- Composite $a_1$ $(a_1=15, a_2=7, L=105, n=2, t=2)$: `171` CRT checks, flatness err `1.39e-17`, off-support err `3.22e-16`, `3 <= 27` cubic $t$-roots (`PASS`).
- Composite $a_2$ $(a_1=5, a_2=21, L=105, n=4, t=2)$: `228` CRT checks, flatness err `4.16e-17`, off-support err `4.44e-16`, `3 <= 27` cubic $t$-roots (`PASS`).
- Both composite $(a_1=15, a_2=77, L=1155, n=2, t=4, \omega(L)=4)$: `312` CRT checks, flatness err `4.16e-17`, off-support err `2.63e-16`, `3 <= 81` cubic $t$-roots (`PASS`).

---

## 5. Verification Artifacts & Reproduction Commands

All files live strictly inside `carmichael/research\antigravity_r8\track_b\`:

1. `TrackBR8Identities.lean` + `TrackBR8Identities_lean_out.txt`:
   - Command: `lean TrackBR8Identities.lean`
   - Result: Exit `0`; all `8/8` theorems depend strictly on `[propext, Quot.sound]`.
2. `verify_track_b_r8.py`:
   - Command: `python -I -B verify_track_b_r8.py`
   - Result: Exit `0`, zero warnings (6 exact `Fraction` dual certificates, 21,705 full-range $1 \le m < 2q$ pairs, equal-valuation $g_e = 2$ counterexample, and 4 composite squarefree 2D DFT checks up to $L = 1155$).
3. `probe_r8_duals.py`:
   - Command: `python -I -B probe_r8_duals.py`
   - Result: Exit `0` (complete polytope vertex table & dual search).
