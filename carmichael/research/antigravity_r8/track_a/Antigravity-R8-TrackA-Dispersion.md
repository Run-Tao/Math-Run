# Round 8 · Track A (`track-a-disp`): Direct Light-Fiber Pair Transfer (`C3-448`), Two-Prime Fixed-$s$ Flat Conic (`C3-451`/`C3-452`), and Exact HB Second-Moment Decomposition

- **Date**: 2027-01-02
- **Author**: `track-a-disp` (Round 8 Math-Run Swarm)
- **Strict Ownership & Scope Disclaimer**: All new Round 8 files reside strictly inside `carmichael/research\antigravity_r8\track_a\`. All benchmark and polytope comparisons (`P_26`, `HB 7/20`, `v78`, `Ridge`, `Max-G`, `v0`) refer strictly to the stated dyadic boxes and to `C3-448` / `C3-451` / `C3-452` / `C3-406`. **No unconditional global improvement on $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ (beyond existing `PR #14` `29/86` on `main 54000ad`) is claimed, and no full-equation congruence is leaked into relaxed majorants.**
- **Self-Contained Artifacts in this Folder**:
  - [verify_r8_track_a.py](verify_r8_track_a.py) (`python -I -B`, exit `0`): exact `Fraction` 17-vertex $\mathcal{P}_{26}$ enumeration & audit (Tests 1 & 4), 134-case `C3-451`/`C3-452` fixed-$s$ flat conic + 20-case exact 1D Poisson verification (Test 2), and exact anchored $L_2^{\text{rel}}$ decomposition check (Test 3).
  - [TrackA_R8_Identities.lean](TrackA_R8_Identities.lean) + [TrackA_R8_Identities_lean_out.txt](TrackA_R8_Identities_lean_out.txt): core Lean 4.19 algebraic integer and linear-dual certificates (8/8 theorems, `[propext, Quot.sound]` / `[propext]` only, zero `sorryAx`/`Classical.choice`/`native_decide`; analytic estimates are NOT formalized in Lean).

---

## Executive Summary

| Result | Status Tag | Exact Quantitative Statement |
|---|---|---|
| **Theorem R8-1 (Direct Pair Transfer of Deligne $Kl_3$ onto `C3-448` across all of $\mathcal{P}_{26}$)** | `PROVED` (unconditional, uses R7 Thm 1 + `C3-448` §1) | For EVERY dyadic box $(A,B,C,M)$ with $A\le B\le C, Q=BC, M<Q$, anchoring $L_2(G)\le L_2^{\text{rel}}$ via smooth $q$-window and applying R7 Thm 1 gives $L_2(G) \ll_\varepsilon X^\varepsilon \left(\frac{A^2 M^2}{Q} + AQ + A^4 + A^2 C\right)$, hence $N_{\text{box}} \ll_\varepsilon X^\varepsilon \max(X^{1/3}, A^{1/2}Q, A^2 Q^{1/2}, A C^{1/2} Q^{1/2})$ (Method 1A). Exact 17-vertex $\mathcal{P}_{26}$ audit: closes **4/17** vertices unconditionally to $1/3$, strictly beats **Codex 25** at $(1/9,1/9,1/9,2/9)$ ($1/3 < 10/27$) and an open neighborhood inside $M<Q$, and strictly beats `C3-406` Weil on **12/17** vertices. Splitting $L_2^{\text{rel}}$ into $n_1=n_2$ vs $n_1\neq n_2$ (without Cauchy in $n$): **$n_1=n_2=0$** ($\frac{A^2 M^2}{Q}$) clears $X^{2/3}/Q$ on **17/17** vertices (`PROVED` via $3(x+w)=V_0-(y-x)-(z-x)$); **$n_1=n_2\neq 0$** ($\frac{M}{Q}(AQ+A^4+A^2C)$ via R7 Thm 1) clears $X^{2/3}/Q$ on **15/17** vertices (subterms $AM$ and $A^2CM/Q$ clear **17/17** universally via $x+y+z+w=V_0-B_2-(y-x)$ and $2x+z+w=V_0-B_2-2(y-x)$; ONLY $A^4M/Q$ exceeds $X^{2/3}/Q$ on 2/17 vertices near $v_0$). |
| **Theorem R8-2 (Simultaneous Two-Prime Fixed-$s$ Flat Conic & Exact Quartic Support for `C3-451`/`C3-452`)** | `PROVED` + `FINITE-CHECK` | Restricting `C3-452`'s local periodic mod-$L^2$ factor $F(b,c)=F_R F_E$ ($R\neq E$ odd primes, $L=RE, (s,L)=(n,L)=(t,L)=1, q_0 t\equiv R-E\pmod L$) to $c=s-b$ gives a 1D periodic function $F^{(s)}(b)$ whose normalized mod-$L^2$ DFT $\widehat{F_L^{(s)}}(k)$ collapses BOTH prime factors to ONE global quartic-in-$t$ congruence $(R-E)^2 k^2 \equiv n^2 t^3(s^2 t - 4(R-E))\pmod L$ (equivalently $q_0^2 k^2\equiv n^2 t^2(s^2-4q_0)\pmod L$), has exact flat magnitude $|\widehat{F_L^{(s)}}(k)|\in\{0, 1/L\}$ everywhere (including the tangent locus $p\mid(s^2-4q_0)$!), complete 1D $L^1$ norm $\le 4$ (independent of $L$!), $O(1)$ sparsity in $t\in[-T,T]$, and exact 1D Poisson dual modulo $sL^2$ coupled with $Q_s(-n\overline{L^5}_s, k)$. Verified on 134 cases (66 tangent; 0 violations, flatness err $2.8\times 10^{-17}$, $L^1 \le 4.000000$) + 20 exact 1D Poisson cases (12 tangent; max err $9.73\times 10^{-16}$). |
| **Theorem R8-3 (Exact HB High-Band Second-Moment Decomposition — Both Diagonal & $a_1=a_2$ Slices Cleared Below `69/160`!)** | `PROVED` reduction, `OPEN` $\mathcal{K}_{\text{off}}$ | On HB ($A=H=X^{16/160}, B=C=X^{24/160}, Q=X^{48/160}$), applying Cauchy-Schwarz over $(b,c)$ to $|\sum_{J<n\le H} c_H(n)T(n)|$ and invoking R7 Thm 1 + R7 Cor 1.1 **unconditionally clears BOTH non-generic slices strictly below `69/160`**: Slice 1 ($n_1=n_2$, all $a_1, a_2$) $\le \mathbf{64/160}$ (5 units below `69/160`); Slice 2 ($n_1\neq n_2, a_1=a_2$) $\le \mathbf{68/160}$ (1 unit below `69/160`, improving `C3-406 §5`'s `70/160 > 69/160`!). Thus closing HB `69/160` reduces to saving just **$A^{3/8} = X^{6/160}$** below the already-proved Deligne-$Kl_3$ baseline $X^{96/160}$ (down to $X^{90/160}$; heuristic $X^{80/160}$) on the single coupled off-diagonal sum $\mathcal{K}_{\text{off}}$ ($n_1\neq n_2, a_1\neq a_2$), where $e_q((n_1-n_2)\overline{s}_q)$ is the sole factor separating it from $S_2^{\text{diff}}$. |
| **Theorem R8-4 (Sharp Structural Barriers on `C3-448`/`C3-451`/`C3-452` & $n$-Cauchy Second Moments)** | `PROVED`, `BARRIER` | **(4A) Universal $n$-Cauchy Floor**: Applying Cauchy-Schwarz over $n$ inside $\sum_{b,c}|N(b,c)|^2$ ALWAYS floors $L_2 \ge AQ$ (hence $N\ge A^{1/2}Q$) identically for BOTH the $q$-anchor ($H=Q/M$) and the full $aq$-anchor ($H=AQ/M$). **(4B) `C3-452` 2D Modulus Overflow**: On ALL 17 vertices of $\mathcal{P}_{26}$, $\log_X(L^2/Q) = 4x-y-z \ge \mathbf{1/21} > 0$ strictly (min at $(2/21,1/7,4/21,4/21)$), so 2D absolute Poisson completion of `C3-452` (even ignoring $e_s$ and exploiting $O(1)$ cubic $t$-sparsity!) loses $L^2/Q \ge X^{1/21}$ everywhere on $\mathcal{P}_{26}$. **(4C) Theorem R8-2 1D Coupled Absolute Loss**: Keeping $e_s$ coupled via 1D Poisson mod $sL^2$ strictly improves `C3-452` 2D Poisson on 5/17 vertices (where $3z/2 < 2x$, incl. $v_0$ and Max-$G$), yet still has min loss $2/17 > 0$ over $\mathcal{P}_{26}$. |

---

## 1. Theorem R8-1 (`PROVED`): Direct Pair Transfer of R7 Deligne $Kl_3$ onto `C3-448` Across All of $\mathcal{P}_{26}$

### 1.1 Exact Anchored Second-Moment Decomposition & Method 1A (`PROVED`)

Let $(A, B, C, M)$ be any dyadic box in the `Codex 26` / `C3-448` surviving domain $\mathcal{P}_{26}$ ($A \le B \le C$, $Q = BC \le X^{1/3}$, $M \le Q$, $A Q M^3 \le X$, $B_1 = y + w \ge 1/3$, $B_2 = x - y + 2w \ge 1/3$, $R \ge 1/3$, $F \ge 1/3$, and $U \ge 1/3$ or $V \ge 1/3$, where $(x,y,z,w) = \log_X(A,B,C,M)$). By `C3-448` eq. (1)–(2), $N_{\text{box}} \ll_\varepsilon X^\varepsilon(X^{1/3} + \sqrt{Q L_2(G)})$, so proving $L_2(G) \ll_\varepsilon X^{2/3+\varepsilon}/Q$ suffices for $X^{1/3+\varepsilon}$.

For each coprime fiber $(b, c) \in [B, 2B) \times [C, 2C)$ ($q = bc$, $s = b+c$), choose a fixed smooth nonnegative compact bump $w \in C_c^\infty((0, \infty))$ with $w \ge 1$ on $[1, 2]$. Every genuine neighbor $a \in [A, 2A)$ satisfies $m_a \equiv -\overline{a}_q - \overline{s}_q \pmod q$ with $m_a \in [M, 2M)$, so the fiber size satisfies
$$N_{\text{full}}(b, c) \le N_{\text{rel}}(b, c) \le \frac{M}{q} \sum_{n \in \mathbb{Z}} \widehat{w}\!\left(\frac{n M}{q}\right) e_q(n \overline{s}_q) S_a(n; q), \qquad S_a(n; q) := \sum_{\substack{a \in [A, 2A) \\ \gcd(a, q) = 1}} e_q(n \overline{a}_q).$$
Squaring and summing over all coprime $(b, c) \in [B, 2B) \times [C, 2C)$ yields the **exact three-part decomposition** (verified to $1.67 \times 10^{-15}$ in `verify_r8_track_a.py` Test 3):
$$L_2(G) \le \sum_{\substack{b, c \\ (b, c)=1}} N_{\text{rel}}(b, c)^2 = \underbrace{\sum_{\substack{b, c \\ (b, c)=1}} \frac{M^2}{q^2} |\widehat{w}(0)|^2 |S_a(0; q)|^2}_{\mathcal{L}_{0}:\ n_1 = n_2 = 0} + \underbrace{\sum_{\substack{b, c \\ (b, c)=1}} \frac{M^2}{q^2} \sum_{n \neq 0} \left|\widehat{w}\!\left(\frac{n M}{q}\right)\right|^2 |S_a(n; q)|^2}_{\mathcal{L}_{\text{diag}}:\ n_1 = n_2 \neq 0} + \underbrace{\mathcal{L}_{\text{off}}}_{n_1 \neq n_2}.$$

> **Theorem R8-1 (`PROVED`, unconditional via R7 Theorem 1 + `C3-448` §1).**
> 1. **Universal $n_1 = n_2 = 0$ clearance on ALL of $\mathcal{P}_{26}$**:
>    $$\mathcal{L}_0 \ll \frac{A^2 M^2}{Q} \le \frac{X^{2/3}}{Q}$$
>    *uniformly across all of $\mathcal{P}_{26}$, by the exact algebraic dual identity $3(x + w) = (x+y+z+3w) - (y-x) - (z-x) \le 1$ (formalized in `TrackA_R8_Identities.p26_clear_n0`).*
> 2. **Unconditional Deligne-$Kl_3$ bound on the $n_1 = n_2 \neq 0$ slice (15/17 vertices of $\mathcal{P}_{26}$ cleared!)**:
>    *In $\mathcal{L}_{\text{diag}}$, the moving shift $e_q((n_1 - n_2)\overline{s}_q) = 1$ vanishes identically! Dominating $\mathbf{1}_{[B,2B)\times[C,2C),(b,c)=1} \frac{M^2}{q^2}|\widehat{w}(nM/q)|^2$ by a fixed nonnegative smooth bump $W_1(b/B) W_2(c/C)$ times $\frac{M^2}{Q^2}(1 + |n|M/Q)^{-4}$ and applying R7 Theorem 1 (Deligne $Kl_3$ mean-square dispersion, which uses $W_1, W_2 \ge 0$ and handles $|n| \le K_0 Q/M \le K_0 A Q$ plus rapid tail decay $|n| > Q X^\zeta / M$) yields*
>    $$\mathcal{L}_{\text{diag}} \ll_\varepsilon X^\varepsilon \frac{M}{Q}\left(A Q + A^4 + A^2 C\right) = X^\varepsilon \left(A M + \frac{A^4 M}{Q} + \frac{A^2 C M}{Q}\right).$$
>    *Both $A M \le X^{2/3}/Q$ and $A^2 C M / Q \le X^{2/3}/Q$ hold **UNIVERSALLY across all 17 vertices of $\mathcal{P}_{26}$** by the exact dual identities (formalized in `TrackA_R8_Identities.p26_clear_subterm1` and `p26_clear_subterm3`):*
>    $$x + y + z + w = V_0 - B_2 - (y - x) \le \frac{2}{3}, \qquad 2x + z + w = V_0 - B_2 - 2(y - x) \le \frac{2}{3}.$$
>    *Consequently $\mathcal{L}_{\text{diag}} \ll_\varepsilon X^{2/3+\varepsilon}/Q$ on **15 of the 17 vertices** of $\mathcal{P}_{26}$ (including HB `48/160` vs `58.67/160` and $v_{78}$ `5/17` vs `6/17`); ONLY the single subterm $A^4 M / Q$ exceeds $X^{2/3}/Q$ on 2/17 vertices (peaking at $v_0 = (1/7,1/7,1/7,4/21)$ by $2/21$).*
> 3. **Unconditional Method 1A bound (via Cauchy-Schwarz in $n$ + R7 Theorem 1)**:
>    *Applying Cauchy-Schwarz over $n \neq 0$ (weight $|\widehat{w}(nM/Q)|$ of $L^1$ mass $\asymp Q/M$) and R7 Theorem 1 bounds the ENTIRE $L_2^{\text{rel}}$ unconditionally:*
>    $$L_2(G) \le L_2^{\text{rel}} \ll_\varepsilon X^\varepsilon \left(\frac{A^2 M^2}{Q} + A Q + A^4 + A^2 C\right),$$
>    $$N_{\text{box}} \ll_\varepsilon X^\varepsilon \left(X^{1/3} + A^{1/2} Q + A^2 Q^{1/2} + A C^{1/2} Q^{1/2}\right).$$
>    *Across the exact 17 vertices of $\mathcal{P}_{26}$ (`verify_r8_track_a.py` Test 1): Method 1A unconditionally closes **4/17** vertices to $X^{1/3+\varepsilon}$, strictly beats `C3-406` Weil on **12/17** vertices, and strictly beats **Codex 25** $N(M)$ at the equilateral boundary vertex $(1/9,1/9,1/9,2/9)$ ($1/3 < 10/27$, extending to an open neighborhood inside $M < Q$).*

**Remark (Respecting `C3-449`)**: Notice WHY `C3-449`'s pigeonhole lower bound $D_{\text{pair}}^{\text{rel}} \gg A^2 M / (\log A)^2$ does NOT obstruct $L_2^{\text{rel}} \ll_\varepsilon X^{2/3+\varepsilon}/Q$: `C3-449` lower-bounds the *unanchored differenced* pair population across ALL $Q/M$ bins, whereas $L_2^{\text{rel}}$ counts pairs anchored to the SINGLE bin $[M, 2M)$, whose heuristic size is $\mathcal{L}_0 = A^2 M^2/Q \le X^{2/3}/Q$ everywhere on $\mathcal{P}_{26}$.

---

## 2. Theorem R8-2 (`PROVED` + `FINITE-CHECK`): Simultaneous Two-Prime Fixed-$s$ Flat Conic & Coupled 1D Poisson Dual (`C3-451` / `C3-452`)

In `C3-452`, for distinct odd primes $R = a_1, E = a_2 \sim A$, $L = R E$, $(s, L) = (n, L) = (t, L) = 1$, and $q_0 t \equiv R - E \pmod L$, the local periodic factor modulo $D = L^2$ is $F(b, c) = F_R(b, c) F_E(b, c)$, where:
$$F_R(b, c) = \mathbf{1}_{bc \equiv q_0 (R),\, (b+c, R)=1} e_{R^2}(n \overline{E}_{R^2}\overline{bc}_{R^2}) e_R(n \overline{E}_R(\overline{s}_R \overline{q}_R - s \overline{q}_R^2)),$$
$$F_E(b, c) = \mathbf{1}_{bc \equiv q_0 (E),\, (b+c, E)=1} e_E(n \overline{R}_E(\overline{R}_E\overline{q}_E + \overline{s}_E\overline{q}_E - s\overline{q}_E^2 - d\overline{q}_E)), \qquad d = \frac{bc t - (R - E)}{E}\overline{R}_E.$$
`C3-452 §4` left open how to couple $F(b, c)$ with the moving shared-$s$ inverse-square phase $e_s(-n\overline{L b^2}_s)$ (`s = b+c`). Changing variables to $(s, b)$ with $c = s - b$ resolves the exact 1D harmonic profile simultaneously at BOTH primes $R$ and $E$ (unifying `C3-451 §3` for $R$ and `C3-452 §3` for $(R, E)$):

> **Theorem R8-2 (`PROVED`, verified in `verify_r8_track_a.py` Test 2 across 134 cases incl. 66 tangent + 20 exact 1D Poisson cases).** *Fix distinct odd primes $R \neq E$, $L = R E$, and integers $s, n, t$ with $\gcd(s n t, L) = 1$ and $q_0 t \equiv R - E \pmod L$. Put $F^{(s)}(b) := F(b, s - b)$ (periodic mod $L^2$) and define its normalized 1D discrete Fourier transform $\widehat{F_L^{(s)}}(k) := L^{-2}\sum_{b \bmod L^2} F^{(s)}(b) e_{L^2}(-k b)$.*
> 1. **Exact Global Quartic-in-$t$ Support**: *Whenever $\widehat{F_L^{(s)}}(k) \neq 0$, BOTH prime conditions collapse into the single global congruence modulo $L$:*
>    $$(R - E)^2 k^2 \equiv n^2 t^3 \left(s^2 t - 4(R - E)\right) \pmod L \qquad \left(\Longleftrightarrow\ q_0^2 k^2 \equiv n^2 t^2 (s^2 - 4 q_0) \pmod L\right).$$
> 2. **Exact Flatness & Uniform $O(1)$ $L^1$ Norm (including tangent locus $p \mid (s^2 - 4 q_0)$)**: *For EVERY $k \bmod L^2$, $|\widehat{F_L^{(s)}}(k)| \in \{0, 1/L\}$ identically. The support mod $L$ consists of at most $4$ residue classes (corresponding to the $\le 2$ roots of $b_0(s - b_0) \equiv q_0 \pmod p$ for each $p \in \{R, E\}$, including a single stationary class $k \equiv 0 \pmod p$ when $p \mid (s^2 - 4 q_0)$), each lifting $L$ ways mod $L^2$. Consequently the complete 1D Fourier $L^1$ norm satisfies $\sum_{k \bmod L^2} |\widehat{F_L^{(s)}}(k)| \le 4$ uniformly in $R, E, s, n, t$.*
> 3. **Exact $O(1)$ Sparsity in $t$ & Coupled 1D Poisson Dual mod $s L^2$**: *For fixed $(R, E, n, s, k)$ with $\gcd(ns, L)=1$, the quartic in $t$ has at most $16$ roots mod $L$, hence at most $O(1)$ actual $t \in [-T, T]$ whenever $T \ll L$. For any smooth $w_s \in C_c^\infty(\mathbb{R})$,*
>    $$\sum_{\substack{b \in \mathbb{Z} \\ (b, s) = 1}} w_s\!\left(\frac{b}{B}\right) F^{(s)}(b)\, e_s\!\left(-n \overline{L b^2}_s\right) = \frac{B}{\sqrt{s}} \sum_{k \in \mathbb{Z}} \widehat{w}_s\!\left(\frac{k B}{s L^2}\right) \widehat{F_L^{(s)}}\!\left(-k \overline{s}_{L^2}\right) Q_s\!\left(-n \overline{L^5}_s,\, k\right),$$
>    *where $Q_s(-n\overline{L^5}_s, k) = \mathcal{K}_s(-n k^2 \overline{L^5}_s)$ for $\gcd(k, s) = 1$ (by R7 Theorem 2).*

**Proof.**
By CRT ($\gcd(R^2, E^2) = 1$), $\widehat{F_L^{(s)}}(k) = \widehat{F_R^{(s)}}(k \overline{E^2}_{R^2}) \, \widehat{F_E^{(s)}}(k \overline{R^2}_{E^2})$. For each $p \in \{R, E\}$, write $b = b_0 + p x$ ($x \bmod p$), so $c = s - b = c_0 - p x$ with $b_0 c_0 \equiv q_0 \pmod p$ ($\le 2$ roots $b_0 \bmod p$). By `C3-452 §2`, the lift of $q = bc$ is $p(c_0 x - b_0 x) = p(s - 2 b_0) x$, yielding lift character $e_p(-A_p(s - 2 b_0) x)$ where $A_R = n\overline{E}_R \overline{q_0^2}_R$ and $A_E = n t \overline{R^2}_E \overline{q_0}_E$. Summing $x \bmod p$ vanishes unless $k_p \equiv -A_p(s - 2 b_0) \pmod p$ (contributing $p / p^2 = 1/p$ per matching root). Since $p$ is odd, distinct roots $b_0, s - b_0$ satisfy $s - 2(s - b_0) = -(s - 2 b_0) \not\equiv s - 2 b_0 \pmod p$ when $p \nmid (s - 2 b_0)$ (disjoint classes!), while when $p \mid (s - 2 b_0)$ there is a unique double root $b_0 \equiv s/2 \pmod p$ giving the single class $k_p \equiv 0 \pmod p$ (still magnitude $1/p$!). Squaring and using $(s - 2 b_0)^2 = s^2 - 4 b_0(s - b_0) \equiv s^2 - 4 q_0 \pmod p$ (formalized in `TrackA_R8_Identities.c3_452_discriminant_identity`) gives:
- At $p = R$: $k^2 \equiv E^4 A_R^2(s^2 - 4 q_0) = n^2 E^2 \overline{q_0^4}_R(s^2 - 4 q_0) \equiv n^2 t^2 \overline{q_0^2}_R(s^2 - 4 q_0) \pmod R$ (using $q_0 t \equiv -E \pmod R$);
- At $p = E$: $k^2 \equiv R^4 A_E^2(s^2 - 4 q_0) = n^2 t^2 \overline{q_0^2}_E(s^2 - 4 q_0) \pmod E$.

Hence $q_0^2 k^2 \equiv n^2 t^2(s^2 - 4 q_0) \pmod L$ globally; multiplying by $t^2$ and substituting $q_0 t \equiv R - E \pmod L$ (formalized in `TrackA_R8_Identities.c3_452_quartic_conic_collapse`) yields $(R - E)^2 k^2 \equiv n^2 t^3(s^2 t - 4(R - E)) \pmod L$. Exact 1D Poisson summation mod $s L^2$ with CRT decomposition $b = b_1 s + b_2 L^2$ (so $b^2 \equiv L^4 b_2^2 \pmod s \implies \overline{L b^2}_s \equiv \overline{L^5 b_2^2}_s \pmod s$) proves (3). $\square$

*(Finite check in `verify_r8_track_a.py` Test 2: 134 cases across $(R,E)\in\{(3,5),(3,7),(5,7)\}$ including 66 tangent cases — 0 quartic violations, max flatness error $2.78 \times 10^{-17}$, max $L^1$ norm $4.000000$; 20 explicit 1D Poisson mod $sL^2$ tests including 12 tangent cases — max error $9.73 \times 10^{-16}$.)*

---

## 3. Theorem R8-3 (`PROVED` Reduction): Exact HB High-Band Second-Moment Decomposition (Both Diagonal `64/160` & $a_1=a_2$ `68/160` Slices Cleared Below `69/160`!)

Attacking the final $3/160$ gap (`72/160` $\to$ `69/160`) on `C3-406`'s HB signed high-frequency band $\mathcal{S}_{\text{high}} := \sum_{J < n \le H} c_H(n) T(n)$ ($A = H = X^{16/160}, B = C = X^{24/160}, Q = X^{48/160}, J = X^{15/160}$): apply Cauchy-Schwarz over $(b, c)$ WITHOUT applying Cauchy over $n$:
$$|\mathcal{S}_{\text{high}}|^2 \le Q \sum_{\substack{b, c \in [B, 2B) \\ \gcd(b, c) = 1}} \left|\sum_{J < n \le H} c_H(n)\, e_q(n \overline{s}_q) \sum_{\substack{a \in [A, 2A) \\ \gcd(a, q) = 1}} e_q(n \overline{a}_q)\right|^2.$$

> **Theorem R8-3 (`PROVED`, unconditional via R7 Theorem 1 + R7 Corollary 1.1).** *Expanding the RHS into its three disjoint index strata yields at HB ($A = H = X^{16/160}, Q = A^3 = X^{48/160}$):*
> $$|\mathcal{S}_{\text{high}}|^2 \ll_\varepsilon X^\varepsilon Q \left( \underbrace{\mathcal{M}_{n_1 = n_2}}_{\ll_\varepsilon X^{80/160+\varepsilon}} + \underbrace{\mathcal{M}_{n_1 \neq n_2,\, a_1 = a_2}}_{\ll_\varepsilon X^{88/160+\varepsilon}} + \left|\mathcal{K}_{\text{off}}\right| \right),$$
> *where:*
> 1. **Slice 1 ($n_1 = n_2$, all $a_1, a_2$)**: $e_q((n_1-n_2)\overline{s}_q) = 1$; by R7 Theorem 1 (Deligne $Kl_3$), $\mathcal{M}_{n_1=n_2} \ll_\varepsilon X^\varepsilon H (A Q + A^4 + A^2 B) = X^{80/160+\varepsilon}$, contributing $\sqrt{Q \cdot X^{80/160}} = \mathbf{X^{64/160+\varepsilon}}$ (**5 units below `69/160`**).
> 2. **Slice 2 ($n_1 \neq n_2, a_1 = a_2$)**: Setting $m = n_1 - n_2 \neq 0$, the phase $e_q(m(\overline{s}_q + \overline{a}_q))$ depends ONLY on $m$, so $\mathcal{M}_{n_1\neq n_2, a_1=a_2} = \sum_{1 \le |m| < H} \gamma(m) T(m)$ with $\gamma(m) := \sum_{J < n, n-m \le H} c_H(n) c_H(n-m) \ll H \log^2 H$. Applying **R7 Corollary 1.1** ($|T(m)| \ll_\varepsilon X^{56/160+\varepsilon}$ for every $m \neq 0$) gives $\mathcal{M}_{n_1\neq n_2, a_1=a_2} \ll_\varepsilon X^\varepsilon H^2 \cdot X^{56/160} = X^{88/160+\varepsilon}$, contributing $\sqrt{Q \cdot X^{88/160}} = \mathbf{X^{68/160+\varepsilon}}$ (**1 unit below `69/160`**! Note `C3-406 §5` gave $X^{70/160} > X^{69/160}$ here!).
> 3. **Slice 3 ($\mathcal{K}_{\text{off}}$: $n_1 \neq n_2, a_1 \neq a_2$)**:
>    $$\mathcal{K}_{\text{off}} := \sum_{J < n_1 \neq n_2 \le H} c_H(n_1) c_H(n_2) \sum_{a_1 \neq a_2 \sim A} \sum_{\substack{b, c \sim B \\ (b, c)=1, (bc, a_1 a_2)=1}} e_{bc}\!\left((n_1 - n_2)\overline{b+c}_{bc} + n_1\overline{a_1}_{bc} - n_2\overline{a_2}_{bc}\right).$$
>    *Closing HB `69/160` reduces cleanly to proving $|\mathcal{K}_{\text{off}}| \ll_\varepsilon X^{90/160+\varepsilon}$ — saving just **$A^{3/8} = X^{6/160}$** below the already-proved Deligne-$Kl_3$ + $n$-Cauchy baseline $X^{96/160}$ (giving `72/160`), whereas the anchored heuristic size of $\mathcal{K}_{\text{off}}$ is $Q H^2 = X^{80/160}$ (`64/160`).*

---

## 4. Theorem R8-4 (`PROVED`, `BARRIER`): Structural Barriers for `C3-448` / `C3-451` / `C3-452` & Second Moments

1. **Barrier 4A (Universal $n$-Cauchy Floor for Both $q$-Anchor and Full $aq$-Anchor — `PROVED`)**: For ANY smooth anchor $N(b, c) \le H^{-1}\sum_{|n|\lesssim H}\widehat{w}(n/H)\sum_{a\sim A}\psi_n(a,b,c)$ (whether $H=Q/M$ in the $q$-anchor or $H=AQ/M$ in the full $aq$-anchor), applying Cauchy-Schwarz over $n$ inside $\sum_{b,c}|N(b,c)|^2$ ALWAYS produces diagonal $a_1=a_2$ size $\frac{1}{H}\cdot H \cdot A Q = A Q$, independent of $H$. Thus no $n$-Cauchy second-moment argument can beat $L_2 = AQ$ (i.e. $N = A^{1/2}Q$, which exceeds $X^{1/3}$ at HB, $v_0$, and Max-$G$).
2. **Barrier 4B (`C3-452` Universal 2D Flat-Trace Modulus Overflow on $\mathcal{P}_{26}$ — `PROVED`)**: In `C3-452`, the local two-prime factor $F(b, c)$ has modulus $D = L^2 \asymp A^4$, whereas the $(b, c)$ box has area $Q = BC$. Across ALL 17 exact vertices of $\mathcal{P}_{26}$ (`verify_r8_track_a.py` Test 4),
   $$\min_{\mathcal{P}_{26}} \log_X(L^2 / Q) = \min_{\mathcal{P}_{26}}(4x - y - z) = \frac{1}{21} > 0 \qquad \left(\text{attained at } (2/21, 1/7, 4/21, 4/21)\right).$$
   Consequently, 2D absolute Poisson completion of `C3-452` modulo $L^2$ — even ignoring the moving $s$-phase $e_s(-n\overline{Lb^2}_s)$ AND exploiting `C3-452 §3`'s $O(1)$ cubic $t$-sparsity — yields $B C \cdot L^{-2} \cdot (L^4/(BC) \cdot T/L) = L T$, losing $\min(L, L^2/Q) \ge X^{1/21}$ everywhere on $\mathcal{P}_{26}$ (e.g. $X^{2/7}$ at $v_0$, $Z^{20}$ at Max-$G$) relative to the physical count $T(1 + Q/L)$.
3. **Barrier 4C (Theorem R8-2 Coupled 1D Fixed-$s$ Absolute Loss — `PROVED`)**: Taking absolute values in Theorem R8-2's coupled 1D Poisson dual modulo $s L^2$ (keeping $e_s(-n\overline{Lb^2}_s)$ exact!) gives $C^{3/2} T$ per $(R, E)$, which strictly improves `C3-452`'s 2D bound $L T$ on **5/17 vertices** of $\mathcal{P}_{26}$ (where $3z/2 < 2x$, including $v_0$: $X^{3/14}$ vs $X^{2/7}$, and Max-$G$: $Z^{19.5}$ vs $Z^{20}$), yet still loses $\ge X^{2/17}$ across all 17 vertices of $\mathcal{P}_{26}$. Thus exploiting `C3-451`/`C3-452`'s flat traces MUST retain signed oscillation across $(k, t, n)$ or $(R, E)$ rather than taking $|\cdot|$ after completion.

---

## Reproduction Commands

```powershell
python -I -B carmichael/research\antigravity_r8\track_a\verify_r8_track_a.py
lean carmichael/research\antigravity_r8\track_a\TrackA_R8_Identities.lean
```
