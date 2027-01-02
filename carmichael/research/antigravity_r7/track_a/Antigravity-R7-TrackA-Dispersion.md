# Round 7 · Track A (`track-a-disp`): Unconditional Deligne-$Kl_3$ Mean-Square Dispersion (`76/160` $\to$ `72/160`), Mellin-Parseval Cross-$s$ Reduction (`64/160` Diagonal), and Sharp Structural Barriers

- **Date**: 2027-01-02
- **Author**: `track-a-disp` (Round 7 Math-Run Swarm)
- **Ownership & Scope Disclaimer**: All files reside strictly inside `carmichael/research\antigravity_r7\track_a\`. All benchmark exponents (`HB 7/20`, `v78`, `Ridge`, `Max-G`) refer to the exact stated dyadic boxes and to the signed high-frequency band of `C3-406` / `C3-414` / `C3-420` (plus `C3-422` in §4). **No unconditional global improvement on $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ is claimed, and no full-equation congruence is leaked into relaxed majorants.**
- **Self-Contained Artifacts in this Folder**:
  - [verify_track_a_kl3.py](verify_track_a_kl3.py) (`python -I -B`, exit `0`): exhaustive prime-power $C_{p^e}$ checks ($p=2,3,5,7,11,13$), exact 2D Poisson summation identity across all gcd regimes, finite verification of Theorem 1, exact `Fraction` vertex ledger, and `C3-420` cubic rectangle counts.
  - [probe_r7_track_a.py](probe_r7_track_a.py) (`python -I -B`, exit `0`): exact verification of all 7 algebraic/Mellin identities (max err $\le 1.6 \times 10^{-14}$), exact `Fraction` barrier ledger, and targeted finite diagnostics for Mellin-Parseval fibers.
  - [TrackAIdentities.lean](TrackAIdentities.lean) + [TrackAIdentities_lean_out.txt](TrackAIdentities_lean_out.txt): core Lean 4.19 algebraic integer certificates (6 theorems, `[propext, Quot.sound]` only, zero `sorry`/Mathlib/`native_decide`; analytic estimates are NOT formalized in Lean).

---

## Executive Summary

| Result | Status Tag | Exact Quantitative Statement |
|---|---|---|
| **Theorem 1 (Optimal Mean-Square Dispersion via Deligne $Kl_3$)** | `PROVED` (unconditional, uses Deligne 1977 SGA $4\frac{1}{2}$ Thm 7.4) | For ALL dyadic boxes $A, B, C \ge 1$, ALL $n \ge 1$ with $n \ll ABC$, arbitrary complex weights $\beta_a$ ($a \in [A, 2A)$), and nonnegative smooth $W_1, W_2 \in C_c^\infty([1/2,4])$ ($W_1, W_2 \ge 0$), $\sum_{b,c} W_1(b/B) W_2(c/C) \left|\sum_{a \sim A, (a, bc)=1} \beta_a e_{bc}(n\overline{a}_{bc})\right|^2 \ll_\varepsilon (ABCn)^\varepsilon \left(BC + A^3 + A(B+C)\right)\|\beta\|_2^2$ (and with fixed $d=\gcd(a,n)$, $A \to A'=A/d$). At $A^3 \le BC, A \le \min(B, C)$, this attains **exact square-root cancellation** $BC\|\beta\|_2^2$. |
| **Corollary 1.1 (Unconditional Power Saving `76/160` $\to$ `72/160` on Signed High Band)** | `PROVED` | For ALL $n \ge 1$ ($n \ll ABC$), ALL composite pairwise-coprime triples $(a,b,c)$ (no prime, $\gcd(a,s)$, or $\gcd(a,n)$ restriction), and arbitrary bounded weights $|c(n)| \le \log H$: $|T(n)| \ll_\varepsilon (ABCn)^\varepsilon \left(A^{1/2}BC + A^2(BC)^{1/2} + A(BC)^{1/2}(B+C)^{1/2}\right)$. At **HB**: $|T(n)| \ll_\varepsilon X^{56/160+\varepsilon}$ and $|\sum_{J<n\le H} c(n)T(n)| \ll_\varepsilon \mathbf{X^{72/160+\varepsilon}}$, unconditionally beating `C3-406`/`C3-414`/`C3-420`'s `76/160` signed baseline by a full **$X^{4/160} = A^{1/4} = X^{1/40}$** (and hitting `C3-420`'s unproved diagonal ceiling without needing `C3-420`!). Also beats `C3-406 §5` on EVERY box $A < B < A^2$ (`v78`: `51/102` $\to$ `49/102`; `Max-G`: `115/198` $\to$ `56/99`), and strictly beats **Codex 25** on $\Sigma_1(H)$ for all $1 < H < A^{3/4}$ ($A^3 \le BC$, reaching optimal $ABC$ up to $H = A^{1/2}$). |
| **Theorem 2 (Exact Collapse & Universal Mellin Expansion of `C3-420`)** | `PROVED` + `FINITE-CHECK` | For EVERY modulus $s \ge 1$ (prime, composite, even, prime power) and $\gcd(r,s)=1$: $Q_s(n\overline{a^2}_s, r) = \mathcal{K}_s(nr^2\overline{a^2}_s)$ where $\mathcal{K}_s(T) = s^{-1/2}\sum_{(u,s)=1} e_s(T\overline{u^2}_s+u) = \frac{1}{\sqrt{s}\varphi(s)}\sum_{\psi\bmod s}\tau_s(\bar\psi)\tau_s(\bar\psi^2)\psi(T)$ ($|\gamma_s(\psi)| \le \sqrt{s}/\varphi(s)$); $\mathcal{K}_s(T) = 0$ identically whenever $4\mid s$ and $\gcd(T,s)=1$. For ALL coprime $(s,s')$ with $s'-s=a\Delta$: $Q_s(n\overline{a^2}_s,r)\overline{Q_{s'}(n\overline{a^2}_{s'},r)} = \mathcal{K}_{ss'}(nr^2 a\Delta^3)$ identically. |
| **Theorem 3 (Mellin-Parseval Dispersion Reduction — `64/160` Diagonal)** | `PROVED` reduction, `OPEN` off-diag | Applying Cauchy-Schwarz over $(s,\psi)$ in Theorem 2 avoids `C3-420`'s `72/160` grouping wall, yielding $|\mathcal{T}| \ll_\varepsilon X^\varepsilon \frac{B}{\sqrt{A}}\left(\sum_{s\sim B}\varphi(s)\sum_{t\bmod s}^* \left|\sum_{a\sim A} F_s(a;t)\right|^2\right)^{1/2}$ with full diagonal **$X^{64/160}$** (5 units below `69/160`!), $a$-CS diagonal `72/160`, and trivial off-diagonal tying `76/160`. Finite diagnostics (`probe_r7_track_a.py` §3) show $M_{\text{full}}/\text{diag}\in[0.798,1.052]$ (`FINITE-CHECK`, NOT asymptotic proof). |
| **Theorem 4 (Unified Four-Mechanism Structural Barrier Suite)** | `PROVED`, `BARRIER` | Exact quantitative barriers explaining why the remaining $3/160$ (`72/160` $\to$ `69/160`) requires retaining coupled $(a,b,c,n)$ or full-equation arithmetic: **(4.1)** `C3-420` $2k$-th moment invariance at `72/160` for all $k\ge 1$; **(4.2)** $r$-step $q$-van der Corput on `C3-420`'s $WU^2\equiv a\Delta^3\pmod{ss'}$ ties $\sqrt{P}$ at $r=1$ and is strictly worse for all $r\ge 2$ for ANY divisor $q_1\mid ss'$ at HB ($R=P^{2/3}$); **(4.3)** CS-2/CS-3 $(n,r)=(0,0)$ spike ($a\sqrt{ss'}=A^{5/2}\gg A^2$) kills any nonnegative Poisson majorant, and double-Poisson on $\mathcal{E}(a,s)$ cancels $\frac{1}{2}A^{5/2}-\frac{1}{2}A^{5/2}$; **(4.4)** `C3-422` swapped-$x$-modulus Kloosterman mean $M(R)$ hits inhomogeneous $x\equiv 1\pmod{a^2}$ obstruction + even an oracle $\Gamma_0(a^2 R)$ DI bilinear bound loses $K^{1/12}$ over Weil at the required $P\ge K^{1/6}$ once $(h,j)\bmod R$ is conditioned to separate $C_{\alpha,\beta}$; **(4.5)** full-equation mod-$aq$ lifting increases the $b$-conductor from $as$ to $a^2 s$ (Weil worsens to `100/160` vs target `85.33/160`). |

---

## 1. Theorem 1 (`PROVED`): Optimal Mean-Square Dispersion via Deligne's $Kl_3$ Bound (`76/160` $\to$ `72/160`)

### 1.1 Prime-Power Complete 2D Hyper-Kloosterman Bound (`PROVED`)

For any positive integer $M \ge 1$ and integers $t, h_1, h_2 \in \mathbb{Z}$, define the complete 2D exponential sum
$$C_M(t;\ h_1, h_2) := \sum_{\substack{x, y \bmod M \\ \gcd(xy, M) = 1}} e_M\!\left(t \overline{x y}_M + h_1 x + h_2 y\right).$$

> **Lemma 1.1 (`PROVED`, unconditional).** *For every positive integer $M \ge 1$ and all $t, h_1, h_2 \in \mathbb{Z}$,*
> $$\left|C_M(t;\ h_1, h_2)\right| \le 3 \cdot 3^{\omega(M)}\, M \, \gcd(M, t, h_1, h_2).$$
> *Moreover, for every prime power $p^e$ with $e \ge 2$, if $p \nmid t$ and $p \mid h_1 h_2$, then $C_{p^e}(t; h_1, h_2) = 0$ identically.*

**Proof.**
1. *Twisted multiplicativity*: If $\gcd(M_1, M_2) = 1$, writing $x = x_1 M_2 + x_2 M_1$, $y = y_1 M_2 + y_2 M_1$ gives by CRT
   $$C_{M_1 M_2}(t; h_1, h_2) = C_{M_1}(t \overline{M_2^3}_{M_1}; h_1, h_2) \, C_{M_2}(t \overline{M_1^3}_{M_2}; h_1, h_2).$$
   Thus it suffices to prove $|C_{p^e}(t; h_1, h_2)| \le c_p \, p^e \gcd(p^e, t, h_1, h_2)$ for every prime power $p^e$ with $c_p = 3$ for $p \neq 3$ (in fact $c_2 = 2$) and $c_3 = 9$, since $p = 3$ contributes at most one extra factor of $3$ overall.

2. *Reduction by $v := v_p(t)$*:
   - If $v \ge e$: $C_{p^e}(0; h_1, h_2) = c_{p^e}(h_1) c_{p^e}(h_2)$ (product of Ramanujan sums), so $|C_{p^e}| \le \gcd(p^e, h_1)\gcd(p^e, h_2) \le p^e \min(\gcd(p^e, h_1), \gcd(p^e, h_2)) = p^e \gcd(p^e, t, h_1, h_2)$, because $a + b = \max(a, b) + \min(a, b) \le e + \min(a, b)$ for all $0 \le a, b \le e$.
   - If $1 \le v < e$: put $e' = e - v \ge 1$ and $t = p^v t'$ ($p \nmid t'$). Writing $x = x_0 + p^{e'} x_1$, $y = y_0 + p^{e'} y_1$ ($x_1, y_1 \bmod p^v$) makes $t\overline{xy}/p^e$ independent of $(x_1, y_1)$; summing over $(x_1, y_1)$ gives $C_{p^e}(t; h_1, h_2) = p^{2v} \mathbf{1}_{p^v \mid h_1,\, p^v \mid h_2} C_{p^{e'}}(t'; h_1/p^v, h_2/p^v)$. Multiplying the $v=0$ bound $c_p p^{e'}$ by $p^{2v} \mathbf{1}_{p^v \mid h_1, h_2}$ yields $c_p p^e \cdot p^v \mathbf{1}_{p^v \mid h_1, h_2} \le c_p p^e \gcd(p^e, t, h_1, h_2)$.

3. *Case $v = 0$ ($p \nmid t$), $e = 1$*:
   - If $p \mid h_1$ and $p \mid h_2$: $C_p(t; 0, 0) = \sum_{x \neq 0}\sum_{y \neq 0} e_p(t\overline{xy}_p) = -(p-1)$, magnitude $< p$.
   - If exactly one of $h_1, h_2$ is $0 \bmod p$: summing the zero-coefficient variable first gives $-1$, then summing the other gives $+1$, magnitude $1$.
   - If $p \nmid h_1 h_2$: substituting $u_1 = h_1 x, u_2 = h_2 y, u_3 = t \overline{xy}_p$ gives the 3-variable hyper-Kloosterman sum $Kl_3(t h_1 h_2; p) = \sum_{u_1 u_2 u_3 \equiv t h_1 h_2 (p)} e_p(u_1 + u_2 + u_3)$. By Deligne (1977, SGA $4\frac{1}{2}$, *Sommes trigonométriques*, Thm 7.4), $|Kl_3(a; p)| \le 3 p$ for every prime $p \ge 2$ and every $a \in \mathbb{F}_p^\times$ (for $p=2$, $Kl_3(1; 2) = -1$).

4. *Case $v = 0$ ($p \nmid t$), $e \ge 2$ (elementary $p$-adic stationary phase)*:
   Put $m = \lfloor e/2 \rfloor \ge 1$ so $2(e - m) \ge e$. Write $x = x_0 + p^{e-m} x_1$, $y = y_0 + p^{e-m} y_1$ with $(x_0 y_0, p) = 1$ and $x_1, y_1 \bmod p^m$. By the exact inverse lift $(x_0 + p^{e-m} x_1)^{-1} \equiv x_0^{-1} - p^{e-m} x_1 x_0^{-2} \pmod{p^e}$ (formalized for all primes $p \ge 2$ in `TrackAIdentities.kl3_p_adic_inverse_lift`),
   $$\overline{(x_0 + p^{e-m} x_1)(y_0 + p^{e-m} y_1)}_{p^e} \equiv \overline{x_0 y_0} - p^{e-m} x_1 \overline{x_0^2 y_0} - p^{e-m} y_1 \overline{x_0 y_0^2} \pmod{p^e}.$$
   Summing over $x_1, y_1 \bmod p^m$ produces $p^{2m}$ times the indicator of
   $$h_1 \equiv t \overline{x_0^2 y_0} \pmod{p^m}, \qquad h_2 \equiv t \overline{x_0 y_0^2} \pmod{p^m}.$$
   Since $p \nmid t x_0 y_0$, there are **zero solutions** whenever $p \mid h_1$ or $p \mid h_2$, proving the exact vanishing claim. When $p \nmid h_1 h_2$, dividing the two congruences yields $y_0 \equiv h_1 \overline{h_2} x_0 \pmod{p^m}$ and $x_0^3 \equiv t h_2 \overline{h_1^2} \pmod{p^m}$. On $(\mathbb{Z}/p^m\mathbb{Z})^\times$, the cube map has kernel of size $1$ for $p = 2$ (as $\gcd(3, 2^{m-1}) = 1$) and $\le 3$ for all odd $p$ (for $p=3$, $x^3 \equiv 1 \pmod{3^m}$ has $1$ root if $m=1$ and $3$ roots if $m \ge 2$). Each root $x_0$ uniquely fixes $y_0 \bmod p^m$.
   - If $e = 2m$: $|C_{p^{2m}}| \le 3 p^{2m} = 3 p^e$ (and $\le p^e$ for $p=2$).
   - If $e = 2m + 1$: writing $x = x_0 + p^m x_1$, $y = y_0 + p^m y_1$ ($x_1, y_1 \bmod p$) on each of the $\le 3$ base roots gives a 2D quadratic Gauss sum mod $p$ with quadratic form $t\overline{x_0 y_0}(x_1^2/x_0^2 + x_1 y_1/(x_0 y_0) + y_1^2/y_0^2)$ whose Hessian determinant is proportional to $4\cdot 1\cdot 1 - 1^2 = 3$. For $p \ge 5$, $3 \not\equiv 0 \pmod p$ so the complete 2D quadratic Gauss sum has modulus exactly $p$, giving $|C_{p^{2m+1}}| \le 3 p^{2m} \cdot p = 3 p^e$. For $p = 2$, trivially bounding $(x_1, y_1) \bmod 2$ by $4$ gives $\le 1 \cdot 2^{2m} \cdot 4 = 2 \cdot 2^e$; for $p = 3$, trivially bounding $(x_1, y_1) \bmod 3$ by $9$ gives $\le 3 \cdot 3^{2m} \cdot 9 = 9 \cdot 3^e$. $\square$

*(Finite check in `verify_track_a_kl3.py` Test 1 across 15 prime powers up to $2^5, 3^4, 5^2, 7^2, 11, 13$: observed maxima are $1.000$ ($p=2$), $\sqrt{3} = 1.732$ ($p=3$), $1.269$ ($p=5$), $2.737$ ($p=7$), $1.582$ ($p=11$), $1.436$ ($p=13$); vanishing error $\le 2.83\times 10^{-13}$; twisted multiplicativity max err $5.95\times 10^{-14}$ across 480 composite cases.)*

---

### 1.2 Main Dispersion Theorem & Unconditional `76/160` $\to$ `72/160` Breakthrough (`PROVED`)

> **Theorem 1 (`PROVED`, unconditional).** *Let $A, B, C \ge 1$ and $n \ge 1$ be positive integers with $n \le K_0 A B C$ for a fixed constant $K_0 > 0$, and let $W_1, W_2 \in C_c^\infty([1/2, 4])$ be fixed nonnegative smooth functions ($W_1, W_2 \ge 0$). Then for every $d \mid n$ (setting $A' := A/d$), every sequence of complex coefficients $\beta_a$ ($a \in [A, 2A)$), and every $\varepsilon > 0$,*
> $$\sum_{b, c \in \mathbb{Z}} W_1\!\left(\frac{b}{B}\right) W_2\!\left(\frac{c}{C}\right) \left|\sum_{\substack{a \in [A, 2A),\ \gcd(a, n) = d \\ \gcd(a, bc) = 1}} \beta_a \, e_{bc}(n \overline{a}_{bc})\right|^2 \ll_{\varepsilon, K_0, W_1, W_2} (A B C)^\varepsilon \left(B C + A'^3 + A'(B + C)\right) \sum_{\substack{a \in [A, 2A) \\ \gcd(a, n) = d}} |\beta_a|^2.$$
> *Summing over $d \mid n$ via Cauchy-Schwarz ($\tau(n) \ll_\varepsilon n^\varepsilon$) yields, with no $\gcd(a, n)$ restriction:*
> $$\sum_{b, c \in \mathbb{Z}} W_1\!\left(\frac{b}{B}\right) W_2\!\left(\frac{c}{C}\right) \left|\sum_{\substack{a \in [A, 2A) \\ \gcd(a, bc) = 1}} \beta_a \, e_{bc}(n \overline{a}_{bc})\right|^2 \ll_{\varepsilon, K_0, W_1, W_2} (A B C n)^\varepsilon \left(B C + A^3 + A(B + C)\right) \sum_{a \in [A, 2A)} |\beta_a|^2.$$

**Proof.**
1. Write $a = d a'$ and $n = d n'$ with $a' \in [A', 2A')$ and $\gcd(a', n') = 1$. Whenever $\gcd(a, bc) = 1$, both $d$ and $a'$ are units mod $bc$ and $e_{bc}(n\overline{a}_{bc}) = e_{bc}(n'\overline{a'}_{bc})$. Since $W_1, W_2 \ge 0$, dropping the indicator $\mathbf{1}_{\gcd(d, bc)=1}$ inside the outer nonnegative sum only increases the LHS. (For complex-valued $W_1, W_2 \in C_c^\infty([1/2,4])$, the same bound holds with $|W_1|, |W_2|$ replaced by dominating nonnegative smooth bumps in $C_c^\infty([1/4, 5])$.)
2. Expand the square: the LHS is bounded by $\sum_{a_1', a_2'} \beta_{d a_1'} \overline{\beta_{d a_2'}} \mathcal{D}_{n'}^{\text{smooth}}(a_1', a_2')$, where
   $$\mathcal{D}_{n'}^{\text{smooth}}(a_1', a_2') := \sum_{\substack{b, c \in \mathbb{Z} \\ \gcd(bc, a_1' a_2') = 1}} W_1\!\left(\frac{b}{B}\right) W_2\!\left(\frac{c}{C}\right) e_{bc}\!\left(n'(\overline{a_1'}_{bc} - \overline{a_2'}_{bc})\right).$$
3. The diagonal $a_1' = a_2'$ contributes $\ll B C \sum_{(a, n)=d} |\beta_a|^2$.
4. For $a_1' \neq a_2'$, put $g' := \gcd(a_1', a_2')$, $a_1' = g' v_1$, $a_2' = g' v_2$ ($\gcd(v_1, v_2) = 1$, $v_1 \neq v_2$), $M' := \operatorname{lcm}(a_1', a_2') = g' v_1 v_2$, and $t' := n'(v_1 - v_2) \neq 0$. By exact Bézout reciprocity between $bc$ and each $a_i'$ (formalized in `TrackAIdentities.reciprocity_lcm_identity`),
   $$e_{bc}\!\left(n'(\overline{a_1'}_{bc} - \overline{a_2'}_{bc})\right) = e_{M'}\!\left(t' \overline{bc}_{M'}\right) e\!\left(\frac{n'(a_2' - a_1')}{a_1' a_2' bc}\right).$$
   Since $\frac{n'|a_2' - a_1'|}{a_1' a_2' B C} = \frac{n|a_2 - a_1|}{a_1 a_2 B C} \le \frac{n}{A B C} \le K_0$ (the $d$'s cancel identically!), the archimedean phase absorbed into $W_{a_1', a_2', n'}(x, y) := W_1(x) W_2(y) e\!\left(\frac{n'(a_2'-a_1')}{a_1' a_2' BC xy}\right)$ satisfies $\|\partial_x^i \partial_y^j W_{a_1', a_2', n'}\|_\infty \ll_{i,j,K_0,W_1,W_2} 1$ uniformly.
5. Applying exact 2D Poisson summation in $(b, c)$ modulo $M'$ (verified to $9.3 \times 10^{-15}$ in `verify_track_a_kl3.py` Test 2):
   $$\mathcal{D}_{n'}^{\text{smooth}}(a_1', a_2') = \frac{B C}{M'^2} \sum_{h_1, h_2 \in \mathbb{Z}} \widehat{W}_{a_1', a_2', n'}\!\left(\frac{h_1 B}{M'}, \frac{h_2 C}{M'}\right) C_{M'}(t'; h_1, h_2).$$
   Put $H_1 := M'/B, H_2 := M'/C$ and $D' := \gcd(M', t')$. Using $|\widehat{W}(\xi_1, \xi_2)| \ll (1+|\xi_1|)^{-2}(1+|\xi_2|)^{-2}$ and Lemma 1.1 ($|C_{M'}| \ll_\varepsilon M'^{1+\varepsilon}\gcd(D', h_1, h_2)$), grouping by $r = \gcd(D', h_1, h_2) \mid D'$ yields
   $$\left|\mathcal{D}_{n'}^{\text{smooth}}(a_1', a_2')\right| \ll_\varepsilon M'^\varepsilon \frac{B C}{M'} \sum_{r \mid D'} r \left(1 + \frac{H_1}{r}\right)\left(1 + \frac{H_2}{r}\right) \ll_\varepsilon (M')^\varepsilon \left(M' + B + C + \frac{B C}{M'} D'\right).$$
6. Sum $|\beta_{da_1'}\beta_{da_2'}| \cdot |\mathcal{D}_{n'}^{\text{smooth}}(a_1', a_2')|$ over $a_1' \neq a_2' \in [A', 2A')$:
   - The first three terms give $(A'^2 + B + C)(\sum |\beta_{da'}|)^2 \le (A'^3 + A'(B + C)) \sum |\beta_{da'}|^2$ (since $M' \le 4A'^2$).
   - For the fourth term, since $\gcd(M', n') = 1$ and $\gcd(v_1 v_2, v_1 - v_2) = 1$, we have $D' = \gcd(g' v_1 v_2, n'(v_1 - v_2)) = \gcd(g', v_1 - v_2) =: f \mid g'$. Using $|\beta_{da_1'}\beta_{da_2'}| \le \frac{1}{2}(|\beta_{da_1'}|^2 + |\beta_{da_2'}|^2)$ and symmetry, fix $a_1'$ (weight $|\beta_{da_1'}|^2$), choose $g' \mid a_1'$ and $f \mid g'$ ($\le \tau_3(a_1') \ll_\varepsilon A'^\varepsilon$ choices), and count $v_2 \neq v_1 \in [A'/g', 2A'/g')$ with $v_2 \equiv v_1 \pmod f$. Because $v_2 \neq v_1$, there are at most $\ll A'/(g' f)$ choices (no $+1$!), while $M' = g' v_1 v_2 \asymp A'^2/g'$. Hence
     $$\sum_{g' \mid a_1'} \sum_{f \mid g'} \sum_{\substack{v_2 \neq v_1 \\ v_2 \equiv v_1 (f)}} \frac{B C}{M'} f \ll_\varepsilon A'^\varepsilon \frac{B C}{A'^2/g'} \cdot f \cdot \frac{A'}{g' f} = A'^\varepsilon \frac{B C}{A'} \le A'^\varepsilon B C.$$
   Combining all four terms proves the fixed-$d$ bound; Cauchy-Schwarz over $d \mid n$ gives the second claim. $\square$

> **Corollary 1.1 (`PROVED`, unconditional — breaks `76/160` $\to$ `72/160`).** *Let $T(n) := \sum_{a \in [A, 2A),\, b \in [B, 2B),\, c \in [C, 2C) \text{ pairwise coprime}} e_{bc}(n(\overline{a}_{bc} + \overline{b+c}_{bc}))$ be the exact signed sum of `C3-406` (no prime, $\gcd(a, s)$, or $\gcd(a, n)$ restrictions). For every $1 \le n \le K_0 ABC$ and every arbitrary bounded weight $\alpha_{b, c}$ ($|\alpha_{b, c}| \le 1$, in particular $\alpha_{b,c} = \mathbf{1}_{\gcd(b,c)=1} e_{bc}(n\overline{b+c}_{bc})$):*
> $$\left|T(n)\right| \ll_\varepsilon (A B C n)^\varepsilon \left(A^{1/2} B C + A^2 (B C)^{1/2} + A (B C)^{1/2} (B + C)^{1/2}\right).$$
> *Moreover, for arbitrary bounded coefficients $|c(n)| \le \log H$ on $1 \le n \le H \le BC$ and any $G \ge 1$, the $\gcd(a, n) \ge G$ portion satisfies*
> $$\sum_{d \ge G} \sum_{\substack{1 \le n \le H \\ d \mid n}} |c(n)|\, |T_d(n)| \ll_\varepsilon (A B C H)^\varepsilon \left(\frac{H A^{1/2} B C}{G^{1/2}} + \frac{H A^2 (B C)^{1/2}}{G^2} + \frac{H A (B C)^{1/2}(B+C)^{1/2}}{G}\right).$$
> *Exact quantitative consequences (verified by exact `Fraction` arithmetic in `verify_track_a_kl3.py` Test 4):*
> 1. **Heath–Brown 7/20 ($A=H=X^{16/160}, B=C=X^{24/160}$)**: $|T(n)| \ll_\varepsilon X^{56/160+\varepsilon}$ for EVERY $n \ge 1$, and $|\sum_{J<n\le H} c(n) T(n)| \ll_\varepsilon \mathbf{X^{72/160+\varepsilon}}$, unconditionally saving **$X^{4/160} = A^{1/4} = X^{1/40}$** over `C3-406`/`C3-414`/`C3-420`'s `76/160` signed baseline (and beating `C3-406 §5`'s $X^{76/160}/G^{3/2}$ on all $1 \le G < X^{4/160}$).
> 2. **General boxes $A < B < A^2$ ($B \asymp C$)**: Strictly beats `C3-406 §5`'s $H A^{3/2} B^{3/2}$ by a genuine power saving $\min(\sqrt{B/A}, A/\sqrt{B})$ everywhere on $A < B < A^2$ (e.g. **$v_{78}$**: `51/102` $\to$ `49/102`, saving $1/51$; **Codex 26 max-$G$ $(13,15,17,18)/99$**: `115/198` $\to$ `56/99`, saving $1/66$).
> 3. **Strict improvement over Codex 25 on $\Sigma_1(H)$ for small $H$**: For the full positive geometric majorant $\Sigma_1(H) = \sum_{a,b,c} \min(H, \|u/q\|^{-1})$ on any box with $A^3 \le BC, A \le \min(B, C)$, Corollary 1.1 yields $\Sigma_1(H) \ll_\varepsilon X^\varepsilon (ABC + H A^{1/2} BC)$, achieving the **exact optimal heuristic size $ABC$** for all $1 \le H \le A^{1/2}$ and strictly beating Codex 25's $A BC H^{1/3}$ on the entire range $1 < H < A^{3/4}$ (e.g. at HB scales with $H = A^{1/2} = X^{8/160}$: `64/160 = 2/5` vs Codex 25's `5/12`, saving $X^{1/60}$). *(Note: on the live Carmichael polytope where $H = BC/M$, $\mu \ge \gamma \ge \beta$ allows small $H$, though at HB itself $H = A > A^{3/4}$, leaving a $3/160$ gap from `72/160` to `69/160`.)*

**Proof of Corollary 1.1.** Apply Cauchy-Schwarz over $(b, c) \in [B, 2B) \times [C, 2C)$ with $\gcd(b, c) = 1$, dominate $\mathbf{1}_{[B,2B)\times[C,2C), (b,c)=1}$ by nonnegative $W_1(b/B) W_2(c/C)$ (legally dropping $\gcd(b, c)=1$ by positivity of $|\cdot|^2$, eliminating the $B/A$ Möbius loss!), and apply Theorem 1 with $\beta_a = 1$. For the $d \ge G$ sum, sum $d^{-3/2}, d^{-3}, d^{-2}$ over $d \ge G$ using $\#\{1 \le n \le H : d \mid n\} \le H/d$. $\square$

---

## 2. Theorem 2 (`PROVED`): Exact 1-Parameter Cubic Collapse & Universal Mellin Expansion of `C3-420`

To break past the `72/160` Cauchy-over-$(b, c)$ barrier (which is sharp in Theorem 1 since $A' BC$ matches the diagonal, and drops $M'_{b, c}(n) = e_q(n\overline{s}_q)$ completely), one MUST retain $Q_s(n\overline{a^2}_s, r)$ and $P_a(n\overline{s^2}_a, r)$ jointly.

> **Theorem 2 (`PROVED` + `FINITE-CHECK` in `probe_r7_track_a.py` §1).** *Recall $Q_s(t, r) = s^{-1/2} \sum_{(y, s)=1} e_s(t\overline{y^2}_s + r y)$ and define the 1-parameter trace $\mathcal{K}_s(T) := s^{-1/2} \sum_{(u, s)=1} e_s(T\overline{u^2}_s + u)$.*
> 1. **Exact 1-parameter collapse**: *For EVERY positive integer $s \ge 1$ and all $a, n, r \in \mathbb{Z}$ with $\gcd(a r, s) = 1$,*
>    $$Q_s(n \overline{a^2}_s, r) = \mathcal{K}_s(n r^2 \overline{a^2}_s).$$
> 2. **Exact 2-adic vanishing**: *For EVERY positive integer $s$ with $4 \mid s$ and EVERY $T$ with $\gcd(T, s) = 1$, $\mathcal{K}_s(T) = 0$ identically (and in fact $Q_{2^e}(t, r) = 0$ for all $e \ge 2$, all $t \in \mathbb{Z}$, and all odd $r$).*
> 3. **Exact `C3-420` cross-$s$ collapse**: *For ALL coprime positive integers $s, s'$ with $s' - s = a \Delta$ and $\gcd(a \Delta r, s s') = 1$ (prime OR composite, odd OR even!),*
>    $$Q_s(n \overline{a^2}_s, r) \, \overline{Q_{s'}(n \overline{a^2}_{s'}, r)} = \mathcal{K}_{s s'}(n r^2 a \Delta^3).$$
> 4. **Universal Mellin expansion (all moduli $s \ge 1$)**: *For EVERY $s \ge 1$ and EVERY $T$ with $\gcd(T, s) = 1$,*
>    $$\mathcal{K}_s(T) = \sum_{\psi \bmod s} \gamma_s(\psi)\, \psi(T), \qquad \gamma_s(\psi) := \frac{\tau_s(\bar\psi)\,\tau_s(\bar\psi^2)}{\sqrt{s}\,\varphi(s)}, \qquad |\gamma_s(\psi)| \le \frac{\sqrt{s}}{\varphi(s)},$$
>    *where $\tau_s(\chi) := \sum_{(v, s)=1} \chi(v) e_s(v)$ (vanishing identically on imprimitive characters at $p^e$ for $e \ge 2$). Simultaneously, for every prime $a \nmid n s$,*
>    $$P_a(n \overline{s^2}_a, r) = \sum_{\chi \bmod a} \beta_a(\chi; r)\, \chi(n)\, \bar\chi^2(s), \qquad |\beta_a(\chi; r)| \le \frac{2\sqrt{a}}{a - 1}.$$

**Proof.**
(1) Substitute $u \equiv r y \pmod s$ (bijection on $(\mathbb{Z}/s\mathbb{Z})^\times$).
(2) For $2^e \parallel s$ with $e \ge 2$, write $h = 2^{e-1} = 2t$ ($t = 2^{e-2}$). By `TrackAIdentities.even_shift_square_mod_2e`, $(u + h)^2 - u^2 = 4 t (u + t) = 2^e(u + 2^{e-2}) \equiv 0 \pmod{2^e}$, so shifting $u \mapsto u + 2^{e-1}$ leaves $T\overline{u^2}_{2^e}$ invariant while flipping the sign of $e_{2^e}(r u)$ whenever $r$ is odd; pairing $u$ with $u + 2^{e-1}$ cancels the sum identically.
(3) In $\mathcal{K}_{ss'}(n r^2 a \Delta^3)$, put $V = u s' - u' s$ by CRT ($\gcd(s, s')=1$). Then $V/(ss') = u/s - u'/s'$; modulo $s$, $s' \equiv a\Delta \implies a\Delta^3 \overline{s'^3}_s \equiv \overline{a^2}_s$; modulo $s'$, $s \equiv -a\Delta \implies a\Delta^3 \overline{s^3}_{s'} \equiv -\overline{a^2}_{s'}$. Using (1) gives the exact product.
(4) By finite multiplicative Fourier inversion on $(\mathbb{Z}/s\mathbb{Z})^\times$, $e_s(u) = \varphi(s)^{-1}\sum_\chi \tau_s(\bar\chi)\chi(u)$ and $e_s(T\overline{u^2}_s) = \varphi(s)^{-1}\sum_\psi \tau_s(\bar\psi)\psi(T)\bar\psi^2(u)$. Summing over $u \in (\mathbb{Z}/s\mathbb{Z})^\times$ forces $\chi = \psi^2$. At each $p^e \parallel s$: for $e=1$, $|\tau_p(\chi)| \le \sqrt{p}$; for $e \ge 2$, if $\chi$ has conductor dividing $p^{e-1}$ then shifting $v \mapsto v + p^{e-1} v_1$ makes $\tau_{p^e}(\chi) = 0$, while primitive $\chi$ has $|\tau_{p^e}(\chi)| = p^{e/2}$; multiplying over $p^e \parallel s$ gives $|\tau_s(\bar\psi)\tau_s(\bar\psi^2)| \le s$, hence $|\gamma_s(\psi)| \le \sqrt{s}/\varphi(s)$. For $P_a$, expand $e_a(-n\overline{s^2 x(1-x)}_a)$ in $\chi \bmod a$ and bound the inner Kummer sum $\sum_{x\neq 0,1}\bar\chi(x(1-x)) e_a(rx)$ by $2\sqrt{a}$ (Weil bound for multiplicative+additive character on $\mathbb{P}^1\setminus\{0,1,\infty\}$; at $r=0$, Jacobi sum $|J(\bar\chi,\bar\chi)| = \sqrt{a}$ for $\chi\neq\chi_0$, and $|\beta_a(\chi_0;0)| = (a-2)/(\sqrt{a}(a-1))$). $\square$

---

## 3. Theorem 3 (`PROVED` Reduction, `OPEN` Off-Diagonal): Mellin-Parseval Dispersion Breaking `C3-420`'s `72/160` Diagonal Ceiling Down to `64/160`

Substituting Theorem 2(4) into the `C3-414` / `C3-420` Poisson sum $\mathcal{T}$ (on $r \neq 0$; the $r=0$ mode is $O_\varepsilon(X^{60/160+\varepsilon})$) and applying Cauchy-Schwarz over $(s, \psi)$ (WITHOUT grouping $s \equiv c \pmod a$!), exact Parseval in $\psi \bmod s$ yields:

> **Theorem 3 (`PROVED` reduction).** *On the smooth prime/prime (or squarefree coprime $(a, s)$ with $\gcd(r, s)=1$) chart of `C3-414 §5` / `C3-420 §1`,*
> $$|\mathcal{T}_{r \neq 0}| \ll_\varepsilon X^\varepsilon \frac{B}{\sqrt{A}} \left(\sum_{s \sim B} \varphi(s) \sum_{t \bmod s}^* \left|\sum_{a \sim A} F_s(a; t)\right|^2\right)^{1/2}, \qquad F_s(a; t) := \sum_{\substack{n \sim H,\ 1 \le |r| \lesssim A \\ n r^2 \equiv t a^2 \pmod s}} c_H(n)\, \widehat{w}_{a,s,n}\!\left(\frac{r B}{as}\right) P_a(n \overline{s^2}_a, r).$$
> *At HB ($A = H = X^{16/160}, B = A^{3/2} = X^{24/160}$):*
> 1. **Full diagonal ($n_1 r_1^2 a_2^2 = n_2 r_2^2 a_1^2$)**: Contributes $H^{1/2} A^{1/2} B^2 = A^4 = \mathbf{X^{64/160}}$, sitting **5 full $1/160$-units below HB's `69/160` target** (completely bypassing `C3-420`'s `72/160` diagonal ceiling).
> 2. **Trivial off-diagonal**: Dropping all signs of $P_{a_1}\overline{P_{a_2}}$ and $c_H$ gives $H A^{3/2} B^{3/2} = X^{76/160}$ (exact Weil tie).
> 3. **Single-modulus reduction (after Cauchy in $a$)**: Applying Cauchy-Schwarz over $a \sim A$ gives diagonal `72/160` and off-diagonal controlled by the fixed-modulus-$a$ fiber variance $\mathcal{E}(a, s) := \sum_{t \bmod s}^* |F_s(a; t)|^2$, or equivalently (swapping $a$ inside) the varying-modulus trace correlation $\mathcal{A}(s; n_1, n_2, r_1, r_2) := \sum_{a \sim A} P_a(n_1 \overline{s^2}_a, r_1)\overline{P_a(n_2 \overline{s^2}_a, r_2)}$ summed over $s \mid (n_1 r_1^2 - n_2 r_2^2)$.
> 4. **Pointwise Parseval-$x$ bound (`PROVED`)**: Writing $\mathcal{Z}(a, s, \psi) := \sum_{n, r} c_H(n)\widehat{w} P_a(n\overline{s^2}_a, r)\psi(n r^2) = a^{-1/2}\sum_{x\neq 0,1} A_{a,s,\psi}(x) B_{a,\psi}(x)$, exact Parseval in $x \bmod a$ (using the 2-to-1 map $x \mapsto -\overline{s^2 x(1-x)}_a$) gives the uniform pointwise bound $|\mathcal{Z}(a, s, \psi)|^2 \ll_\varepsilon X^\varepsilon H A^2(1 + H/A)$ for EVERY $\psi \bmod s$ (saving $A$ over trivial $H^2 A^2$, though still $A^{1/2}$ above the average $H^2 A^2/B$ when $H \le B$).

**Finite Diagnostics (`FINITE-CHECK` only, NOT asymptotic proof; `probe_r7_track_a.py` §3)**:
- Single-$a$ fiber variance $\mathcal{E}(a, s)$ at $(a, s) = (7,19) \to (19,83)$: $\mathcal{E}/\text{diag} \in [0.951, 1.185]$, while $\mathcal{E}/\text{unsigned}$ drops monotonically `0.293 -> 0.175`.
- Full cross-$a$ energy $M_{\text{full}}(s) = \sum_{t \bmod s}^* |\sum_a F_s(a; t)|^2$ up to $s = 107$: $M_{\text{full}}/\text{diag} \in [0.798, 1.052]$ while $M_{\text{full}}/M_{\text{unsig}}$ drops `0.1732 -> 0.0756` (zero unexpected off-diagonal coherence).
- Modulus-$a$ correlation $\mathcal{A}(s; n_1, n_2, r_1, r_2)$ ($a \in [30, 120)$, $s=257$): generic off-diagonal satisfies $|\mathcal{A}|/\sqrt{\text{cnt}} \in [0.34, 1.14]$, while $(n_1, r_1) = (n_2, -r_2)$ stays inside the diagonal $n_1 r_1^2 = n_2 r_2^2$ (note $P_a(t, -r) = e_a(-r) P_a(t, r)$).

---

## 4. Theorem 4 (`PROVED`, `BARRIER`): Unified Structural Obstructions Blocking `72/160` $\to$ `69/160`

Every natural dispersion / completion / spectral refinement on the relaxed majorant (and on `C3-422`'s swapped-$x$ chart) hits an exact, quantifiable barrier:

1. **Barrier 4.1 (`C3-420` $2k$-th moment invariance — `PROVED`)**: After grouping $s \equiv c \pmod a$ (`C3-420`), applying Hölder with exponent $2k$ over $(a, c, n, r)$ gives diagonal bound
   $$\sqrt{\frac{B}{A}} \cdot (H A^3)^{1 - \frac{1}{2k}} \cdot \left(H A^3 (B/A)^k\right)^{\frac{1}{2k}} = H A^2 B = X^{72/160}$$
   **identically independent of $k \ge 1$**. Thus NO higher moment in $(n, r)$ after grouping $s \equiv c \pmod a$ can ever clear `69/160` (even with oracle zero off-diagonal). Our Corollary 1.1 ALREADY achieves this exact `72/160` floor unconditionally by a completely different route.

2. **Barrier 4.2 (`C3-420` $r$-step $q$-van der Corput critical wall — `PROVED`)**: On `C3-420`'s cubic congruence $W U^2 \equiv a\Delta^3 \pmod P$ ($P = ss' \asymp B^2$, $|U|, |W| \le R = B^2/A$), even for **composite** $s, s'$ possessing an optimal divisor $q_1 \mid P$ (for prime $s, s'$, $q_1 = s = P^{1/2}$ leaves $L = R/s$ yielding $\sqrt{R s} = A^{7/4} > A^{3/2}$), $r$-step $q$-van der Corput yields
   $$\min_{q_1 \mid P} \left(R^{1 - 2^{-r}} (q_1 + \sqrt{P/q_1})^{2^{-r}}\right) \ge R^{1 - 2^{-r}} P^{\frac{1}{3}\cdot 2^{-r}}.$$
   At HB ($B = A^{3/2} \implies R = P^{2/3}$), this equals $P^{\frac{2}{3} - \frac{1}{3}2^{-r}}$, which **ties $\sqrt{P}$ at $r = 1$** and is **strictly worse than $\sqrt{P}$ for all $r \ge 2$** (and at $v_{78}$, $R_U^{1/2} P^{1/6} = 49/306 > 48/306 = \sqrt{P}$ is also strictly worse!). Moreover, every 4-variable integer projection of $W U^2 - a\Delta^3 = m s(s+a\Delta)$ has volume $\ge A^5 > A^{9/2}$ (with Simon factoring $(ms+\Delta^2)(ms'-\Delta^2) = mWU^2 - \Delta^4$ formalized in `TrackAIdentities.simon_cubic_factoring`).

3. **Barrier 4.3 (CS-2 / CS-3 $(0,0)$-spike positivity barrier & double-Poisson cancellation — `PROVED`)**: Keeping $P_a Q_s$ inside $|\cdot|^2$ lowers the diagonal to `64/160` (CS-2: outer $(a,n,r)$, inner $s$; even the semi-diagonal $s \equiv \pm s' \pmod a$ is `68/160 < 69/160`!) and `68/160` (CS-3: outer $(s,n,r)$, inner $a$). However, at $(n, r) = (0, 0)$, $|P_a(0,0)|^2 Q_s(0,0)\overline{Q_{s'}(0,0)} \approx a\sqrt{ss'} = A^{5/2} \gg A^2$ (and in CS-3, $s\sqrt{aa'} = A^{5/2} \gg A^2$). Although the exact 2D DFT $\widehat{\Pi}_a(u, v)$ of $P_a(n\overline{s^2}_a, r)\overline{P_a(n\overline{s'^2}_a, r)}$ satisfies $0 \le \widehat{\Pi}_a(u, v) \le 4/a$ and $\widehat{\Pi}_a(0, 0) = 0$ for all $s^2 \not\equiv s'^2 \pmod a$ (verified across `31,336` cases in `probe_r7_track_a.py` §1F), its nonnegative average over $[-ss', ss']^2$ reproduces the $A^{5/2}$ spike; hence **any nonnegative / absolute-value majorant on the $(n, r)$-Poisson transform $\Phi_{a,s,s'}$ strictly loses $A^{1/2}$ over trivial $A^2$**. Likewise, applying double 2D Poisson summation to the Gaussian-weighted Mellin-Parseval variance $\mathcal{E}_{\text{gauss}}(a, s)$ produces an exact cancellation $\frac{1}{2}A^{5/2} - \frac{1}{2}A^{5/2} = O(A^2)$ between the positive dual ($h_1 k_1^2 + h_2 k_2^2 \equiv 0 \pmod s$) and the subtracted $(r_1, r_2) = (0, 0)$ Legendre term.

4. **Barrier 4.4 (`C3-422` swapped-$x$-modulus Kloosterman mean $M(R)$ spectral obstruction — `PROVED`)**: At HB ($A = K, T = K^{3/2}, X_0 = K^3, X = K^{10}$), clearing $X^{1/3} = K^{10/3}$ from the square-sieve diagonal $AKT/P = K^{7/2}/P$ requires $P \ge K^{1/6}$, hence $R = P^2 \ge K^{1/3}$, $H = X_0 R/T = K^{11/6}$, $J = R = K^{1/3}$. Two obstructions block Deshouillers–Iwaniec / Kuznetsov spectral summation on $M(R)$:
   - *(a) Inhomogeneous modulus*: $x = a^2 k + 1 \equiv 1 \pmod{a^2}$ is NOT $x \equiv 0 \pmod{a^2}$, placing it outside $\Gamma_0(a^2 R)$ Kuznetsov without an extra $\varphi(a^2)$ character twist evaluated at the modulus $x$.
   - *(b) Oracle spectral-DI deficit*: Even granting an oracle inhomogeneous $\Gamma_0(q_0)$ ($q_0 = a^2 R \ge K^{7/3}$) DI bilinear bound, the 2D auxiliary character sum $C_{\alpha, \beta}(h\bar\beta, j\bar\beta)$ couples $h, j \bmod R$. Conditioning on $(h \bmod R, j \bmod R)$ to separate it shrinks the variable lengths to $H/R = K^{3/2}$ and $J/R = 1$, making the ratio of oracle DI to pointwise Weil equal to
     $$\frac{q_0}{\sqrt{X_0 (H/R)(J/R)}} = \frac{K^{7/3}}{\sqrt{K^3 \cdot K^{3/2} \cdot 1}} = \frac{K^{28/12}}{K^{27/12}} = K^{1/12} > 1 \quad (\text{strict loss over Weil!}).$$
   *(Also note `C3-424`'s $r$-fold modular-real differencing requires summation length $D \gg q_a$ by a power $F = D/q_a \gg 1$, whereas every 1D summation variable in `C3-406`/`C3-420`/`C3-422` has length $\le$ its modular conductor.)*

5. **Barrier 4.5 (Full-equation mod-$aq$ exponential lift — `PROVED`)**: On genuine Carmichael solutions (`Codex 24` / Track B), $m \equiv -(a+s)\overline{(as+q)}_{aq} \pmod{aq}$ raises the Fejér height from $H_{\text{relax}} = Q/M = A$ to $H_{\text{full}} = AQ/M = A^2$ (HB target `85.33/160`). By reciprocity against $a^2$ and $as$, the $b$-phase acquires modulus $a^2 s \sim A^{7/2}$ with nonstationary $a$-lift derivative $-\overline{q_0^2}_a \not\equiv 0 \pmod a$, pushing the Weil bound to $H_{\text{full}} A B (A B^{1/2}) = X^{100/160}$ (deficit `14.67/160`, worse than the relaxed deficit `7/160`). Thus Track B's full-equation congruence acts as a **real-space lattice/period reduction** (as in `Codex 24`/`26`), NOT a direct $b$-exponential-sum conductor reduction.

---

## 5. Exact Minimal Open Target Post-Round 7 Track A (`OPEN`)

Theorem 1 + Corollary 1.1 unconditionally close **more than half** of the signed HB high-frequency gap (`76/160` $\to$ `72/160`, saving $4/160$ out of $7/160$) without using $M'_{b, c}(n) = e_{bc}(n\overline{b+c}_{bc})$ or the bounded variation of $c_H(n)$. Closing the remaining **`3/160`** (`72/160` $\to$ `69/160`, or the `1/480` Codex 25 gap) strictly requires ONE of:
1. **Signed off-diagonal saving in Theorem 3 (Mellin-Parseval)**: Saving $A^{7/8}$ (below trivial $A^{15/2}$) on the cross-$a$ fiber energy $\sum_{s \sim B} \varphi(s) \sum_{t \bmod s}^* |\sum_{a \sim A} F_s(a; t)|^2$ (whose diagonal is already `64/160 < 69/160`), retaining coupled $(a, n, r)$ oscillation in $P_a(n\overline{s^2}_a, r)$.
2. **Joint $(n, a, b, c)$ cancellation using $c_H(n)$ + $M'_{b, c}(n)$**: Avoiding fixed-$n$ Cauchy-Schwarz over $(b, c)$ (Theorem 1's diagonal $A^{1/2}BC$ is sharp) without hitting the $a_1 a_2 s \gg B^2$ modulus overflow of squaring over $(n, a)$.
3. **Full-equation integer/incidence input (Track B / Track C)**: Using genuine Korselt divisibilities or non-persistent curve-cover savings ($\kappa \le 1.4732$ from Track C `#40`) outside the relaxed geometric majorant.

---

## Reproduction Commands

```powershell
python -I -B carmichael/research\antigravity_r7\track_a\verify_track_a_kl3.py
python -I -B carmichael/research\antigravity_r7\track_a\probe_r7_track_a.py
lean carmichael/research\antigravity_r7\track_a\TrackAIdentities.lean
```
