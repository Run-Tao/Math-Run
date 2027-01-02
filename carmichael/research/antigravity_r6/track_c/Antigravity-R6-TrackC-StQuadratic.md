# Round 6 Track C Report — Quadratic Structure, Salié–Conic Duality, and BQF Barriers on $S_t(h)$ and $K_{c,t}(m,h)$

- **Agent**: `track-st-quad` (Track C)
- **Date**: 2027-01-02
- **Scope**: Wave 55 Priority 3 — attacking the empirical $\sqrt{K}$ cancellation in $S_{a,t}(h)$ ($h \neq 0$, $t/\gcd(h,t) > H_0$) and its 2D delta-method Kloosterman $k$-sum $K_{c,t}(m,h)$ by bypassing black-box $\ell^2$ DI/SLS.
- **Reproducible Scripts** (all verified exit `0` via `python -I -B`):
  - [verify_track_c_r6.py](../../../research/antigravity_r6/track_c/verify_track_c_r6.py) (consolidated audit script; ~18 s)
  - [probe1_salie_conic.py](../../../research/antigravity_r6/track_c/probe1_salie_conic.py)
  - [probe2_root_and_quad_structure.py](../../../research/antigravity_r6/track_c/probe2_root_and_quad_structure.py)
  - [probe3_verify_wave50_and_delta.py](../../../research/antigravity_r6/track_c/probe3_verify_wave50_and_delta.py)
  - [probe4_quadratic_barriers_and_dual.py](../../../research/antigravity_r6/track_c/probe4_quadratic_barriers_and_dual.py)
  - [probe5_bad_primes_and_reciprocity.py](../../../research/antigravity_r6/track_c/probe5_bad_primes_and_reciprocity.py)
  - [probe6_bqf_bilinear.py](../../../research/antigravity_r6/track_c/probe6_bqf_bilinear.py)
- **Claim Tags**: `PROVED`, `CONDITIONAL`, `BARRIER`, `REFUTED`, `FINITE-CHECK`, `EMPIRICAL`, `TRAP`, `OPEN`.
- **Warning**: Empirical cancellation is NEVER treated as proof, and benchmark vertices (HB $7/20$, $v_{78}$, Ridge) are NOT conflated with global $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ transfer.

---

## Executive Summary

Starting from $R(a,t,k) = (a^2 k - at + 1)^2 + at$ and the Wave 49–54 baseline, Track C achieves **three positive structural results**, **two baseline clarifications/lock discoveries**, and **a sharp, exact barrier map** explaining why beating $K$ by even $\delta_{\text{req}} = 1/60 + 0^+$ (HB) or $0^+$ ($v_{78}$) remains open:

1. **Exact Salié–Conic Dual of $K_{c,t}(m,h)$ + Complete Bad-Prime Classification** (`PROVED` + `FINITE-CHECK`):
   - Exploiting the exact quadratic form of $R(a,t,k)$ transforms the complete $k$-sum $F(c; m, \lambda, a, t) = \sum_{k \bmod c} e_c(\lambda k) S(m, -R(a,t,k); c)$ into an **exact elementary conic sum** for all odd $c$ with $\gcd(c, 2at)=1$ (including all prime powers $p^r$ and $m=0$ / $p\mid m$), collapses $(a,t)$ purely into $D := at$ via $V = \overline{a^2}_c \lambda, Z = \overline{a^2}_c X$, and satisfies exact twisted multiplicativity for **all** $c \ge 1$.
   - We prove exact closed-form bad-prime-power formulas for odd $p \mid t, r = 1$ (Gauss sum, $|F(p)| \le p$) and odd $p \mid a, p \nmid t$ for **all** $r \ge 1$ ($|F(p^r)| \le 2 p^{3r/2}$, dropping strictly to $p^{r + \frac{5}{2}v}$ for $r > 5v$), and verify $p=2$ up to $2^5$ ($\max |F|/2^{3r/2} \le \sqrt{2}$).
   - For the smooth-weighted incomplete sum $K_{c,t}(m,h)$, the dual length is $L = c/K = a^2 = c^{2/3}$ (HB, $v_{78}$) and $c^{4/5}$ (Ridge) — **strictly above the Pólya–Vinogradov scale $c^{1/2}$**.
2. **Unconditional $\alpha = 1$ BQF Slice Closure** (`PROVED`):
   - Using `@inspirer` #14's Gauss-reduction collapse of $Q(u,v) = d_1 u^2 + 2y uv + d_2 v^2$ (discriminant $-4at$, with $0 < at < d_1$ at HB and $v_{78}$), the principal class $\alpha(Q_0) = 1$ (empirically `10.8%` of small-scale hits) is bounded **unconditionally** — even taking absolute values over all $h$ — by $X^{1/4+\varepsilon}$ (HB, margin $1/12$), $X^{25/102+\varepsilon}$ ($v_{78}$, margin $3/34$), and $X^{7/30+\varepsilon}$ (Ridge, margin $1/10$, unconditionally for all $k \ge 1$). The generic bulk $\alpha \in (1, X^{1/8}]$ remains `OPEN`.
3. **Baseline Clarifications & Additional Locks** (`PROVED` / `TRAP` / `FINITE-CHECK`):
   - **Wave 50 `t | u` trap**: On $W_{\text{count}}(a) = \sum_{t} \sum_{r \bmod t} N(a,t;r)^2$, $t \mid u$ is `REFUTED` (`4/8` pairs fail at $a=5,t=7$); it holds **only** on the $r = 0$ slice $\sum_t N(a,t;0)^2$ (`4/4`), where genuine $E_1$ solutions satisfy the stronger $d_1 \mid (w^2 t + a)$ iff $t \mid (d_2 + am + 1)$.
   - **Additional parity/gcd locks**: Besides Wave 52's odd-$a$, $h = t/2$ lock, even-$a$/even-$t$ locks $d=2$ at `1.000` identically, and any prime $p \mid \gcd(a,t)$ forbids $a^2 k + d_1 + 1 \equiv 1 \pmod p$ (structural bias $1/(p-1)$ at $d=p$). All small denominators $2 \le d \le H_0$ contribute $\ll_\varepsilon H_0 M X^\varepsilon$, which is unconditionally harmless up to $H_0 \le X^{2/15}$ (HB) / $X^{7/51}$ ($v_{78}$), absorbing all $d \mid \gcd(a,t)$.
4. **Sharp Barrier Map** (`BARRIER` / `PROVED`):
   - Every candidate completion tested hits a quantitatively verified wall: **Fourier-dual sub-PV wall** (beating PV at $L = c^{2/3}$ is 100% equivalent to beating Weil at $K = c^{1/3}$; Burgess cannot beat $c^{1/2}$ past $\alpha = 5/8$; shift-Hölder hits $7/40 > 3/20$ at HB), **reciprocity completions `2A` ($a \bmod c$) and `2B` ($c \bmod a^2$ / $4a^3 t$)**, **`CS(mu|c)`**, **`CS(k|c)`**, **additive $\bmod a^2$ detection**, **single-$(m,R)$ $\Gamma_0(t)$ Kuznetsov**, **conic divisor swap**, **non-$t$-independent Farey LS**, and **generic-$\alpha$ BQF counting**.
   - **Status of target**: `OPEN`. No unconditional power saving $\delta > 0$ on the generic bulk of $S_{a,t}(h)$ or $K_{c,t}(m,h)$ is proved here.

---

## 1. Setup & Exact `Fraction` Exponent Ledger

For $1 \le a \le b \le c$ and $m \ge 1$ solving $(ab+ac+bc)m + (a+b+c) = abck$, put $t := ak - m$, $d_1 := tb - (am+1)$, $d_2 := tc - (am+1)$, and $y := am+1 = a^2 k - at + 1$. Then:
$$d_1 d_2 = R(a,t,k) := (a^2 k - at + 1)^2 + at > 0, \qquad d_1 + a^2 k + 1 \equiv 0 \pmod t, \qquad \gcd(d_1 d_2, a) = 1.$$
Expanding the congruence mod $t$ gives:
$$E_1(a) = \sum_{t \sim T} \frac{1}{t} \sum_{h \pmod t} S_{a,t}(h), \qquad S_{a,t}(h) := \sum_{k \sim K} e_t(h a^2 k) \sum_{\substack{d_1 \mid R(a,t,k) \\ d_1 \sim D_1}} e_t\bigl(h(d_1 + 1)\bigr).$$
Using the exact bijection $x := y + d_1 = a^2 k - at + 1 + d_1$ (note $x = tb$ when $t \mid x$, and $x + at = a^2 k + d_1 + 1 \equiv x \pmod t$):
$$S_{a,t}(h) = \sum_{\substack{d_1 \sim D_1 \\ \gcd(d_1, a)=1}} \sum_{\substack{x \equiv d_1 - at + 1 \pmod{a^2} \\ x - d_1 + at - 1 \in [a^2 K, 2a^2 K] \\ x^2 + at \equiv 0 \pmod{d_1}}} e_t(hx). \tag{1}$$

All rational exponents below ($\log_X$ scale) are checked by exact `fractions.Fraction` assertions in [verify_track_c_r6.py](../../../research/antigravity_r6/track_c/verify_track_c_r6.py) (`sec1_fraction_ledger`):

| Quantity | HB $7/20$ | $v_{78}$ | Ridge |
|---|---|---|---|
| $(a,b,c,m)$ | $(1/10, 3/20, 3/20, 1/5)$ | $(5/51, 8/51, 8/51, 10/51)$ | $(2/15, 2/15, 2/15, 1/5)$ |
| $K = m - a$ | $1/10$ | $5/51$ | $1/15$ |
| $T = a + m - b$ | $3/20$ | $7/51$ | $1/5$ |
| $D_1 = T + b = 2a + K$ | $3/10$ | $5/17$ | $1/3$ |
| $B_2 = 2m + a - b$ | $7/20$ | $1/3$ | $2/5$ |
| $\delta_{\text{req}} = B_2 - 1/3$ | $1/60 + 0^+$ | $0^+$ | $1/15 + 0^+$ (`BARRIER`: $> K/2$) |
| Dual conic length $L = D_1 - K = 2a$ | $1/5$ | $10/51$ | $4/15$ |
| $\log L / \log D_1$ (PV $= 1/2$) | $2/3$ | $2/3$ | $4/5$ |
| Discriminant gap $D_1 - (a+T)$ | $1/20$ ($0 < at < d_1$) | $1/17$ ($0 < at < d_1$) | $0$ |
| Free cutoff $H_{0,\max} = 1/3 - m$ | $2/15$ | $7/51$ | $2/15$ |
| Joint $(c,\lambda)$ req save $L + \delta_{\text{req}}$ | $13/60$ (`86.7%` of $\sqrt{D_1 L}$) | $10/51$ (`80.0%` of $\sqrt{D_1 L}$) | $1/3$ (`> sqrt = 3/10`) |
| Joint $(c,\lambda)$ margin $(D_1-\delta_{\text{req}}) - \frac{D_1+L}{2}$ | $+1/30$ | $+5/102$ | $-1/30$ |

> **Key structural fact** (`PROVED`): At both HB $7/20$ and $v_{78}$, $0 < at < d_1$ (with gaps $X^{-1/20}$ and $X^{-1/17}$ respectively), so $d_1 \mid (y^2 + at)$ pins the fractional part $\langle y^2/d_1 \rangle = 1 - at/d_1$.

---

## 2. Exact Salié–Conic Dual of $K_{c,t}(m,h)$ and Complete Bad-Prime Classification

For the 2D delta-method Kloosterman $k$-sum (with smooth cutoff $w(k/K)$),
$$K_{c,t}(m,h) := \sum_{k \in \mathbb{Z}} w(k/K)\, e_t(ha^2 k)\, S\bigl(m, -R(a,t,k); c\bigr),$$
define the complete $k$-sum for arbitrary $c \ge 1$ and $m, \lambda \in \mathbb{Z}$:
$$F(c; m, \lambda, a, t) := \sum_{k \pmod c} e_c(\lambda k)\, S\bigl(m, -R(a,t,k); c\bigr).$$

### Theorem 2.1 (Exact Smooth-Weighted Poisson Dual, `PROVED` / `FINITE-CHECK` `< 7e-13`)
For **every** integer $c \ge 1$ (including $\gcd(c, 2at) > 1$!) and every Schwartz weight $w$:
$$K_{c,t}(m,h) = \frac{K}{c} \sum_{\lambda \in \mathbb{Z}} \widehat{w}\!\left(K\left(\frac{\lambda}{c} - \frac{ha^2}{t}\right)\right) F(c; m, \lambda, a, t), \tag{2}$$
where $\widehat{w}(\xi) = \int_{\mathbb{R}} w(x) e(-x\xi)\,dx$.
*Proof*: Apply Poisson summation to $k \mapsto w(k/K) e_t(ha^2 k) S(m, -R(a,t,k); c)$ modulo $ct$:
$$\frac{K}{ct} \sum_{v \in \mathbb{Z}} \widehat{w}\!\left(K\left(\frac{v}{ct} - \frac{ha^2}{t}\right)\right) \sum_{k \pmod{ct}} e_{ct}(vk)\, S(m, -R(a,t,k); c).$$
Since $S(m, -R(a,t,k); c)$ is $c$-periodic in $k$, shifting $k \mapsto k + c$ shows the inner sum vanishes unless $t \mid v$. Writing $v = \lambda t$ gives $\sum_{k \pmod{ct}} = t\, F(c; m, \lambda, a, t)$, canceling $t$ identically (even when $\gcd(c,t) > 1$). $\square$

### Theorem 2.2 (Exact Twisted Multiplicativity, `PROVED` / `FINITE-CHECK` `< 7.1e-13`)
If $\gcd(c_1, c_2) = 1$, then:
$$F(c_1 c_2; m, \lambda, a, t) = F\!\bigl(c_1; m \overline{c_2^2}_{c_1}, \lambda \overline{c_2}_{c_1}, a, t\bigr) \cdot F\!\bigl(c_2; m \overline{c_1^2}_{c_2}, \lambda \overline{c_1}_{c_2}, a, t\bigr). \tag{3}$$
*Proof*: CRT decomposition of $u \in (\mathbb{Z}/c_1 c_2\mathbb{Z})^\times$ gives $S(m,-R; c_1 c_2) = S(m\overline{c_2}, -R\overline{c_2}; c_1) S(m\overline{c_1}, -R\overline{c_1}; c_2)$; rescaling $u_1 \mapsto c_2 u_1$ and $u_2 \mapsto c_1 u_2$ gives $S(m\overline{c_2^2}, -R; c_1) S(m\overline{c_1^2}, -R; c_2)$. CRT decomposition $k \equiv c_2 \overline{c_2}_{c_1} k_1 + c_1 \overline{c_1}_{c_2} k_2$ separates $e_{c_1 c_2}(\lambda k)$. $\square$

### Theorem 2.3 (Exact Salié–Conic Identity for Odd Good Moduli, `PROVED` / `FINITE-CHECK` `< 9e-10`)
For every odd integer $c \ge 1$ with $\gcd(c, 2at) = 1$ (primes, squarefree composites, and all prime powers $p^r$), and every $m, \lambda \in \mathbb{Z}$ (including $m \equiv 0$ and $\gcd(m,c) > 1$):
$$F(c; m, \lambda, a, t) = c \left(\frac{-at}{c}\right) \sum_{\substack{X \pmod c \\ X^2 + at\lambda^2 \equiv -4a^5 tm \pmod c}} e_c\!\left(\overline{a^2}_c \bigl((at-1)\lambda + X\bigr)\right). \tag{4}$$
Setting $D := at$, $V := \overline{a^2}_c \lambda \bmod c$, and $Z := \overline{a^2}_c X \bmod c$ collapses $(a,t)$ exclusively into $D$:
$$F(c; m, a^2 V, a, t) = c \left(\frac{-D}{c}\right) \sum_{\substack{Z \pmod c \\ Z^2 + D(V^2 + 4m) \equiv 0 \pmod c}} e_c\!\bigl((D-1)V + Z\bigr). \tag{5}$$
*Proof*: Substitute $y = a^2 k - at + 1$ (a bijection mod $c$ since $\gcd(a,c)=1$):
$$F = e_c(\lambda \overline{a^2}_c (at-1)) \sideset{}{^*}\sum_{u \pmod c} e_c(m\bar{u} - atu) \sum_{y \pmod c} e_c(-u y^2 + \lambda \overline{a^2}_c y).$$
Completing the square in the odd-modulus quadratic Gauss sum yields $\varepsilon_c \sqrt{c} \left(\frac{-u}{c}\right) e_c(\lambda^2 \overline{4a^4}_c \bar{u})$, leaving a Salié sum $\varepsilon_c \sqrt{c} \left(\frac{-1}{c}\right) e_c(\lambda \overline{a^2}_c(at-1)) \sideset{}{^*}\sum_u \left(\frac{u}{c}\right) e_c(A \bar{u} - atu)$ with $A = m + \lambda^2 \overline{4a^4}_c$ and $B = -at$. By twisted multiplicativity (3), it suffices to verify the prime-power Salié identity $T_{p^r}(A, B) = \varepsilon_{p^r} p^{r/2} \left(\frac{B}{p^r}\right) \sum_{x^2 \equiv AB \pmod{p^r}} e_{p^r}(2x)$ for odd $p \nmid B$:
- If $p \nmid A$: standard prime-power Salié sum evaluation (Iwaniec–Kowalski, Lemma 12.2).
- If $p \mid A$ and $r = 1$: $T_p(0, B) = \sum_{u=1}^{p-1} \left(\frac{u}{p}\right) e_p(Bu) = \left(\frac{B}{p}\right) \varepsilon_p \sqrt{p}$, matching the unique root $x = 0$.
- If $p \mid A$ and $r \ge 2$: shifting $u \mapsto u + p^{r-1} w$ leaves $A\bar{u} \bmod p^r$ and $\left(\frac{u}{p^r}\right)$ invariant, so $\sum_{w \bmod p} e_p(Bw) = 0$ kills the LHS; on the RHS, every root satisfies $p \mid x$, so shifting $x \mapsto x + p^{r-1} w$ leaves $x^2 \bmod p^r$ invariant (as $p \mid x$ and $2r - 2 \ge r$), and $\sum_{w \bmod p} e_p(2w) = 0$ kills the RHS. (Cross-checked across 825 cases at $p = 3, 5, r \le 4$, all $A \bmod p^r$, `max_err = 8.847e-13`.)
Finally, since $\varepsilon_c^2 = \left(\frac{-1}{c}\right)$, we get $\varepsilon_c^2 \left(\frac{-1}{c}\right) = 1$, and substituting $X = 2a^2 x \bmod c$ yields (4). $\square$

### Theorem 2.4 (Bad Prime-Power Local Factors, `PROVED` as labeled / `FINITE-CHECK`)
Let $p$ be an odd prime and $r \ge 1$.
1. **$p \mid t, p \nmid a, r = 1$** (`PROVED`, `max_err = 1.073e-13`):
   $$F(p; m, \lambda, a, t) = \begin{cases} 0 & \text{if } A := m + \lambda^2 \overline{4a^4}_p \equiv 0 \pmod p, \\ p \left(\frac{A}{p}\right) e_p(-\lambda \overline{a^2}_p) & \text{otherwise.} \end{cases}$$
   (Size $\le p < p^{3/2}$.)
2. **$p^r \mid a^2$** (`PROVED`, `max_err = 1.676e-14`): $R(a,t,k) \equiv c_* := (1-at)^2 + at \pmod{p^r}$ is constant in $k$, so
   $$F(p^r; m, \lambda, a, t) = \mathbf{1}_{p^r \mid \lambda}\, p^r S(m, -c_*; p^r), \qquad |F(p^r)| \le 2 p^{3r/2}.$$
   (Same constant-$R$ identity holds for $p = 2$, $2^r \mid a^2$.)
3. **$p \mid a, p \nmid t, v = v_p(a) \ge 1, r > 2v$** (`PROVED` + `FINITE-CHECK`): Write $r = 2v + s$ ($s \ge 1$), $a = p^v a_0$ ($p \nmid a_0$). Then $F(p^r) = 0$ unless $p^{2v} \mid \lambda$ and (writing $\lambda = p^{2v}\lambda'$) $p \nmid \lambda'$. Let $u_0$ satisfy $2 u_0(1-at) \equiv \lambda' \overline{a_0^2} \pmod{p^{\min(s, 2v)}}$.
   - **$2v < r \le 4v$** (`PROVED`, `0` failures exhaustively over all $m$ at $3^3, 3^4$):
     $$|F(p^r)| = \begin{cases} p^{3r/2} & \text{if } m\bar{u_0}^2 + c_* \equiv 0 \pmod{p^s}, \\ 0 & \text{otherwise.} \end{cases}$$
   - **$r > 4v$** ($s > 2v$, `PROVED`, verified at $3^5, 3^6, 3^7$ to `< 4.5e-11`): Completing the square in $y \bmod p^{s-2v}$ cancels $(1-at)^2 u$ against $c_*$, giving
     $$|F(p^r)| = p^{3v + s/2} \left| \sum_{\substack{u \pmod{p^r} \\ u \equiv u_0 \pmod{p^{2v}}}} e_{p^r}\!\left(A\bar{u} - atu\right)\right|, \qquad A = m + (\lambda')^2 \overline{4a_0^4}_{p^r}.$$
     By shifting $w \mapsto w + p^{s-2v} z$, this vanishes unless $A\bar{u_0}^2 + at \equiv 0 \pmod{p^{2v}}$ (forcing $p^v \| A$), giving $|F(p^r)| \le p^{3r/2}$ for $4v < r \le 5v$ (equality `1.000` at $3^5 = 243, m=23, \lambda=63$), and for $r > 5v$ writing $A = p^v A_0$ and $A_0\bar{u_0}^2 + a_0 t = p^v B_0$ yields the $p$-adic phase $\Phi(w) = -B_1 w + \sum_{j \ge 2} (-1)^j p^{2(j-2)v} A_0 \bar{u_0}^{j+1} w^j \in \mathbb{Z}_p[w]$ (after forcing $p^v \mid B_0$, i.e. $p^{3v} \mid (A\bar{u_0}^2 + at)$, where $B_1 = B_0/p^v$) with $p$-adic unit quadratic coefficient $2 A_0 \bar{u_0}^3$, so Hensel stationary phase gives $|F(p^r)| = p^{r + \frac{5}{2}v} < p^{3r/2}$ iff $p^{3v} \mid (A\bar{u_0}^2 + at)$ and $0$ otherwise (exact ratios $3^{-1/2} = 0.577350$ at $3^6 = 729$ and $3^{-1} = 0.333333$ at $3^7 = 2187$; independently verified by `@referee` at $(p,v,r)=(5,1,5\text{–}6), (3,2,9\text{–}11)$).
4. **Remaining bad prime powers** (`FINITE-CHECK` only):
   - $p \mid t, p \nmid a, r \ge 2$: checked $3^2, 3^3, 5^2$, $\max |F|/p^{3r/2} \le 0.667$.
   - $p \mid \gcd(a,t)$: checked $3^1, 3^2, 3^3$, $\max |F|/p^{3r/2} \le 1.532$.
   - $p = 2$: checked $2^1 \dots 2^5$ across all four parity combinations of $(a,t)$; $\max |F|/2^{3r/2} = \sqrt{2} \approx 1.4142$ (attained at even $a$, $c = 8, 16, 32$).

### Empirical Cancellation & Reciprocity Check (`EMPIRICAL` + `VERIFIED`)
For $|\lambda - \lambda_0| \ll L = c/K = a^2$ ($\lambda_0 := \lfloor ha^2 c/t + 1/2 \rfloor$), Bézout reciprocity $\overline{a^2}_c/c \equiv 1/(a^2 c) - \bar{c}_{a^2}/a^2 \pmod 1$ gives (verified `< 1.15e-11` in `sec4`):
$$e_c\!\left(\overline{a^2}_c\bigl((at-1)\lambda + X\bigr)\right) = e\!\left(\frac{(at-1)\lambda_0}{a^2 c}\right) e\!\left(\frac{(at-1)\mu + X_c}{a^2 c}\right) e_{a^2}\!\left(-\bar{c}_{a^2}\bigl((at-1)\lambda + X_c\bigr)\right),$$
where $X_c \in (-c/2, c/2]$ and $\mu = \lambda - \lambda_0$. The archimedean terms are all $o(1)$: $\frac{(at-1)\lambda_0}{a^2 c} = ha - \frac{h}{t} + O(t/(ac))$, $\frac{at\mu}{a^2 c} \ll X^{-1/20}$ (HB) / $X^{-1/17}$ ($v_{78}$), and $\frac{X_c}{a^2 c} \ll X^{-1/5}$ (HB) / $X^{-10/51}$ ($v_{78}$). **However**, as `@inspirer` #14 noted, the $\bmod a^2$ term still carries the non-polynomial period-$a^2 t$ sawtooth $t\lambda_0(c) \equiv -(ha^2 c \bmod t) \pmod{a^2}$.

Finite probes (`probe2`, `probe3`, `probe4`):
- **Joint $(p, \lambda)$ conic sum** (`m2=1`, HB scaling $a = 5, 7, 11, 13$, $P = a^3, L = a^2$): `RMS/sqrt(L) ∈ [0.875, 1.067]`, `|sum_p|/sqrt(#p*L) ∈ [0.608, 1.764]`.
- **True composite/coprime $c$-sum** (`a = 5, 7, 11`, $K = 6, 8, 11$, `m2=1`): `|sum Kc/c| / sqrt(#c * K / D1) ∈ [0.645, 1.198]` (`|sum|/Weil ∈ [0.042, 0.066]`).
- **Joint $(a,t)$-averaged $K_{p,t}$** (`A = 5, 7, 9`, fixed $p \approx A^3$): `RMS/sqrt(Kp) ∈ [0.907, 0.980]`, `|sum_at|/sqrt(#at*Kp) ∈ [0.115, 1.452]`.
- **Conic shift-correlation** (`probe4`, `verify_track_c_r6.py`): For $g(V) = \sum_{Z^2 + D(V^2+4m)\equiv 0(p)} e_p((D-1)V+Z)$ with $p \nmid 2Dm$, $\max_{r \neq 0} |\sum_V g(V)\overline{g(V+r)}|/\sqrt{p} \in [1.974, 2.988]$ across 6 tested $(p, D, m)$ triples — even the colliding-branch shifts $r^2 \equiv -16m \pmod p$ give `0.025–0.027 * p` (no diagonal spike).
- **Exact 2D Poisson check**: Confirmed `< 1.1e-13` for $g = \gcd(c,t) \in \{1, 5, 6, 7\}$.

---

## 3. Unconditional $\alpha = 1$ BQF Slice Theorem (`PROVED`)

Following `@inspirer` #14's Gauss-reduction collapse of $Q(u,v) = d_1 u^2 + 2y uv + d_2 v^2$ (discriminant $-4at$, $y = a^2 k - at + 1$, $d_1, d_2 \in [D_1, 2D_1]$), let $Q_0(u,v) = \alpha u^2 + \beta uv + \gamma v^2$ ($\beta = 2b_0$ even, $|\beta| \le \alpha \le \gamma$, $\alpha\gamma - b_0^2 = at$) be its reduced representative, with $Q(u,v) = Q_0(pu+rv, qu+sv)$, $ps - qr = 1$. Setting $U = 2\alpha p + \beta q, V = 2\alpha r + \beta s$ gives (verified `65/65` in `probe6`):
$$Us - Vq = 2\alpha, \qquad 4\alpha d_1 = U^2 + 4atq^2, \qquad 4\alpha d_2 = V^2 + 4ats^2, \qquad 4\alpha y = UV + 4atqs,$$
$$4\alpha(a^2 k + d_1 + 1) \equiv U(U+V) \pmod t, \qquad UV + 4atqs \equiv 4\alpha(1 - at) \pmod{a^2}.$$

### Theorem 3.1 (Principal Class $\alpha = 1$ Closure, `PROVED`)
Assume $D_1 > 1$, $D_1 \gg AT$, and $k \ge 1$ on $k \in [K, 2K], a \in [A, 2A], t \in [T, 2T]$ (all three hold at HB $7/20$, $v_{78}$, and Ridge, where $D_1 = A^2 K \gg AT$ with $D_1 = AT$ at Ridge). Let $\mathcal{N}_{\alpha=1}$ be the total number of tuples $(a, t, k, d_1)$ in the dyadic box with $d_1 \mid R(a,t,k)$, $d_1, d_2 \in [D_1, 2D_1]$, and $\alpha(Q_0) = 1$. Then:
$$\mathcal{N}_{\alpha=1} \ll_\varepsilon X^\varepsilon \left(\frac{D_1}{T} + \frac{D_1^{3/2}}{AT} + \frac{D_1}{A} + \frac{D_1^{3/2}}{A^2}\right). \tag{6}$$
In particular, even taking absolute values over all $h \neq 0$,
$$\sum_{a \sim A} \sum_{t \sim T} \frac{1}{t} \sum_{h \neq 0} \bigl|S_{a,t}^{(\alpha=1)}(h)\bigr| \le \mathcal{N}_{\alpha=1} \ll_\varepsilon \begin{cases} X^{1/4 + \varepsilon} & (\text{HB } 7/20,\text{ margin } 1/12), \\ X^{25/102 + \varepsilon} & (v_{78},\text{ margin } 3/34), \\ X^{7/30 + \varepsilon} & (\text{Ridge},\text{ margin } 1/10,\text{ all } k \ge 1). \end{cases}$$

*Proof*: Since $\alpha = 1$ and $\beta$ is even with $|\beta| \le 1$, $\beta = 0$ and $\gamma = at$, so $d_1 = p^2 + at q^2$, $d_2 = r^2 + at s^2$, $y = pr + at qs$, $ps - qr = 1$, and $pr + at(qs + 1) \equiv 1 \pmod{a^2}$.
1. **Non-degeneracy**: If $q = 0$, $ps = 1 \implies p = \pm 1 \implies d_1 = 1$, impossible for $D_1 > 1$; similarly $s \neq 0$. If $qs = -1$, then $(q,s) = (\pm 1, \mp 1)$, and $ps - qr = 1$ gives $r = -p \mp 1$, whence $y = -p(p \pm 1) - at$; substituting $y = a^2 k - at + 1$ gives $a^2 k = y + at - 1 = -p(p \pm 1) - 1 \le -1 < 0$ (since $p(p\pm 1) \ge 0$ for all $p \in \mathbb{Z}$), contradicting $k \ge 1$. Hence $qs + 1 \neq 0$ unconditionally (even without requiring $y \ge 1$!). Also $1 + 4qs \neq 0$ (since $4qs \equiv 0 \pmod 4$).
2. **Box bounds**: $|p| \le \sqrt{2D_1}$ and $|qs| \le 2D_1/(AT)$, so $1 \le |qs+1| \le M_1 := 1 + 2D_1/(AT)$.
3. **Congruences**: From $pr + at(qs+1) \equiv 1 \pmod{a^2}$, we get (i) $pr \equiv 1 \pmod a$ and (ii) $t(qs+1) \equiv (1-pr)/a \pmod a$. Multiplying $ps - qr = 1$ by $p$ and using (i) yields $sp^2 - p - q \equiv 0 \pmod a$.
4. **Root count for $p \bmod a$**: For each prime power $p_0^e \| a$, let $k_0 = v_{p_0}(1+4qs)$ and note $v_{p_0}(h_0) = \min(k_0, e)$ for $h_0 := \gcd(1+4qs, a)$.
   - If $p_0 \mid s$: since $ps - qr = 1$, $p_0 \nmid q$, and $f'(p) = 2sp - 1 \equiv -1 \pmod{p_0}$ is a unit, so Hensel lifting gives exactly $1$ root mod $p_0^e$.
   - If $p_0 \nmid s$ and $p_0 = 2$: $4s(sp^2 - p - q) = (2sp-1)^2 - (1+4qs) \equiv 0 \pmod{2^{e+2}}$ with $1+4qs \equiv 1 \pmod 4$ has at most $4$ solutions $u \pmod{2^{e+2}}$ of the form $\{\pm u_0, \pm u_0 + 2^{e+1}\}$; shifting $u \mapsto u + 2^{e+1}$ shifts $p = s^{-1}(u+1)/2$ by $2^e$, leaving at most $2$ roots $p \pmod{2^e}$.
   - If $p_0 \nmid s$ and $p_0$ odd: $(2sp-1)^2 \equiv 1+4qs \pmod{p_0^e}$. If $k_0 \ge e$, then $p_0^{\lceil e/2 \rceil} \mid (2sp-1)$, giving $p_0^{\lfloor e/2 \rfloor} \le p_0^{e/2} = p_0^{\min(k_0,e)/2}$ roots; if $k_0 < e$, $k_0$ must be even and lifting from $\le 2$ roots mod $p_0^{e-k_0}$ gives $\le 2 p_0^{k_0/2} = 2 p_0^{\min(k_0,e)/2}$ roots.
   By CRT, there are at most $2^{\omega(a)} h_0^{1/2}$ solutions $p \pmod a$.
5. **Summation**: Put $g := \gcd(qs+1, a)$. Note $\gcd(g, h_0) \mid \gcd(qs+1, 1+4qs) = \gcd(qs+1, -3) \mid 3$, so $\mathrm{lcm}(g, h_0) \ge gh_0/3$. For fixed $(g, m_0, q, s, h_0)$ with $qs+1 = gm_0$ ($1 \le |m_0| \le M_1/g$) and $h_0 \mid (1+4qs)$:
   - $a \in [A, 2A]$ with $\mathrm{lcm}(g, h_0) \mid a$ has $\le 9A/(gh_0)$ choices (empty if $\mathrm{lcm} > 2A$).
   - $p \in [-\sqrt{2D_1}, \sqrt{2D_1}]$ has $\le 2^{\omega(a)} h_0^{1/2} (1 + 2\sqrt{2D_1}/A)$ choices; $r = (ps-1)/q$ is unique.
   - $t \in [T, 2T]$ solving (ii) is restricted to at most one residue class mod $a/g$, giving $\le 1 + gT/A$ choices.
   Summing $h_0^{-1/2}$ over $h_0 \mid (1+4qs)$ gives $\le \tau(|1+4qs|) \ll_\varepsilon X^\varepsilon$; summing $\tau(|gm_0-1|)$ over $1 \le |m_0| \le M_1/g$ gives $\ll_\varepsilon M_1 X^\varepsilon / g$; summing $1/g$ gives $\ll \log X$. Multiplying yields $\ll_\varepsilon X^\varepsilon M_1 (A + \sqrt{D_1})(1 + T/A) \ll_\varepsilon X^\varepsilon (D_1/T + D_1^{3/2}/(AT) + D_1/A + D_1^{3/2}/A^2)$ (since $D_1 \gg AT \implies M_1 \ll D_1/(AT)$). $\square$

*Verification*: [verify_track_c_r6.py](../../../research/antigravity_r6/track_c/verify_track_c_r6.py) (`sec6_alpha1_theorem_check`) verified the root bound on `2,660/2,660` cases (max ratio `1.000` exact) and all necessary congruences on `253/253` $\alpha = 1$ hits ($a = 5..18$). **Warning**: $\alpha = 1$ is only a measure-$O(X^{-1/8})$ slice asymptotically (`10.8%` at small scale $a \le 13$); even the generic-$\alpha$ BQF bound with $(p,q)$ fixed and $\gamma \bmod a^2$ hits $21/40 > 1/3$ (HB) and $26/51 > 1/3$ ($v_{78}$).

---

## 4. Baseline Clarifications & Additional Parity/GCD Locks

1. **Wave 50 `t | u` Clarification** (`REFUTED` on $W_{\text{count}}$, `PROVED` on $r = 0$):
   - In $W_{\text{count}}(a) = \sum_{t \sim T} \sum_{r \bmod t} N(a,t;r)^2$ (the Parseval dual of $\sum_t \frac{1}{t} \sum_h |S_{a,t}(h)|^2$), setting $d_1 - d_1' - a^2(k_2 - k_1) = \ell t$ and $u = a^2 k_1 + d_1 - (\ell+a)t + 1$ yields $u \equiv r \pmod t$, so **$t \mid u$ is FALSE** (`4/8` pairs pass at $a=5, t=7, K=10$).
   - Only on the $r = 0$ slice $\sum_t N(a,t;0)^2$ does $t \mid u$ hold (`4/4`). Setting $u = wt$, genuine $E_1$ solutions ($w = b$) satisfy the strictly stronger $d_1 \mid (w^2 t + a)$ (not merely $d_1 \mid t(w^2 t + a)$) iff $t \mid (d_2 + am + 1)$ — directly bridging to Track B's cofactor $s = b+c = (w^2 t + a)/d_1$ (`#14` Item 3).
2. **Additional Parity & $\gcd(a,t)$ Locks** (`PROVED` / `FINITE-CHECK` / `TRAP`):
   - **Even $a$, even $t$ ($d = 2$)**: $R(a,t,k) \equiv 1 \pmod 2 \implies d_1 \equiv 1 \pmod 2 \implies a^2 k + d_1 + 1 \equiv 0 \pmod 2$ identically (`|S_t(t/2)|/N = 1.000` at $a=12, 16$; `0` failures in `sec5`).
   - **Prime $p \mid \gcd(a,t)$ ($d = p$)**: $R(a,t,k) \equiv 1 \pmod p \implies p \nmid d_1$, while $a^2 k \equiv 0 \pmod p$, so $a^2 k + d_1 + 1 \not\equiv 1 \pmod p$ identically (`0` failures for $p=3, a=12, t=36$), creating a structural bias $\frac{1}{p-1}$ at $d = p$ (e.g., `d=3`: `0.837` at $a=12$, `0.599` at $a=15$; `d=6`: `2/6` residues, bias `0.500` when $6 \mid a$).
   - **Small-denominator absorption (`PROVED`)**: Summing the trivial bound $|S_{a,t}(h)| \le K X^\varepsilon$ over all $h \in [1, t-1]$ with $2 \le d = t/\gcd(h,t) \le H_0$ gives
     $$\sum_{a \sim A} \sum_{t \sim T} \frac{1}{t} \sum_{\substack{d \mid t \\ 2 \le d \le H_0}} \varphi(d) K X^\varepsilon \ll_\varepsilon A K X^\varepsilon \sum_{2 \le d \le H_0} \frac{\varphi(d)}{d} \ll_\varepsilon H_0 M X^\varepsilon.$$
     This is $\le X^{1/3 + \varepsilon}$ for **all** $H_0 \le X^{2/15}$ (HB) and $H_0 \le X^{7/51}$ ($v_{78}$), unconditionally absorbing **every** $d \mid \gcd(a,t)$ (since $\gcd(a,t) \le 2A = X^{1/10} \ll X^{2/15}$).

---

## 5. Complete Barrier Map (All Closed Track C Mechanisms)

Every exponent is verified in exact `Fraction` in [verify_track_c_r6.py](../../../research/antigravity_r6/track_c/verify_track_c_r6.py) (`sec1_fraction_ledger`) and [probe4_quadratic_barriers_and_dual.py](../../../research/antigravity_r6/track_c/probe4_quadratic_barriers_and_dual.py) / [probe6_bqf_bilinear.py](../../../research/antigravity_r6/track_c/probe6_bqf_bilinear.py):

| Mechanism | HB $7/20$ | $v_{78}$ | Ridge | Verdict |
|---|---|---|---|---|
| Fixed-$c$ PV on conic $\mathcal{C}(c)$ ($L=c^{2/3}$) | $K c^{1/2}$ (short $1/60$ after $\sqrt{c}$) | exact tie (short $0^+$) | short $1/15$ | `BARRIER` (Fourier-dual to Weil on $K=c^{1/3}$) |
| Shift-Hölder $\lambda \mapsto \lambda + r$ ($\ell=1$, $R=L$) | $7/40 > 3/20$ (`+1/40` vs Weil) | $35/204 > 5/34$ (`+5/204`) | $13/60 > 1/6$ | `BARRIER` ($\ell\to\infty$ worsens to $L=c^{2/3}$) |
| Shift-Hölder $k \mapsto k + r$ on $K_{p,t}$ | $(p^{1/2}/K)^{1/(2\ell)} = X^{+1/(40\ell)}$ | $X^{+5/(204\ell)}$ | $X^{+1/(20\ell)}$ | `BARRIER` ($K < p^{1/2}$) |
| Reciprocity `2A` (complete $a \bmod c$) | Weil $3/20 > 1/10$ (`+1/20`) | $5/34 > 5/51$ (`+5/102`) | $1/6 > 2/15$ | `BARRIER` (also $\lambda_0, e_{a^2}$ depend on $a$) |
| Reciprocity `2B-ii` (complete $c \bmod 4a^3 t$) | $4a^3 t = 9/20 > D_1$, short $3/40$ | short $7/102$ | short $2/15$ | `BARRIER` (plus conic $X$ depends on $c$) |
| Reciprocity `2B-i` (drop $(-at/c)$, mod $a^2$) | saves $1/5$ vs req $13/60$ (short $1/60$) | exact tie (short $0^+$) | short $2/15$ | `BARRIER` (invalid drop & still misses HB) |
| `CS(mu \| c)` on dual $(c, \mu)$ | diag $D_1/2 = 3/20 > K=1/10$ | $5/34 > 5/51$ | $1/6 > 1/15$ | `BARRIER` (dies on diagonal) |
| `CS(k \| c)` on $\sum_c \frac{1}{c} K_{c,t}$ | $c_1\neq c_2$ Weil $1/5 > 1/10$ | $10/51 > 5/51$ | $1/5 > 1/15$ | `BARRIER` (diag ties $K$, off-diag explodes) |
| Additive $\bmod a^2$ detection in (1) | $\sqrt{D_1} = 3/20 > K=1/10$ | $5/34 > 5/51$ | $1/6 > 1/15$ | `BARRIER` (loses factor $a$ even under $\sqrt{D_1}$) |
| Single-$(m,R)$ $\Gamma_0(t)$ Kuznetsov ($X_{\text{Kuz}}\asymp 1$) | $K + T/2 = 7/40$ (w/ $\sqrt{K}$: $1/8$) | $1/6$ (w/ $\sqrt{K}$: $2/17$) | $1/6$ (w/ $\sqrt{K}$: $2/15$) | `BARRIER` ($T^{1/2}$ cusp factor loss) |
| Conic divisor swap $c \mid (Y^2 + a\eta^2 + 4a^5 t^2 n_1 m_2)$ | $a\eta^2 = 4/5 \implies c' = 1/2 \gg 3/10$ | $c' = 8/17 \gg 5/17$ | $c' = 11/15 \gg 1/3$ | `BARRIER` (complementary divisor larger) |
| Idealized Farey LS (if $c(x)$ were $t$-indep.) | $21/60 < 25/60$ (margin $+1/15$) | $18/51 < 22/51$ ($+4/51$) | $2/5 > 1/3$ | `BARRIER` (`CS(t)` penalty $+T$ kills margin) |
| Generic-$\alpha$ BQF (fix $p,q$, $\gamma \bmod a^2$) | $21/40 > 1/3$ (`+23/120`) | $26/51 > 1/3$ (`+3/17`) | $19/30 > 1/3$ | `BARRIER` (expected small-$\alpha$ cutoff $13/120 < 1/8$) |

---

## 6. Sharpest Remaining Open Front (`OPEN`)

In the 2D delta method, beating black-box $\ell^2$ DI/SLS reduces strictly to extracting a **sub-Pólya–Vinogradov saving** of $X^{1/60 + 0^+}$ (HB) or $X^{0^+}$ ($v_{78}$) on top of full $\sqrt{c}$ cancellation across $c \sim D_1$ from:
$$\sum_{c \sim D_1} \frac{1}{c} \left(\frac{-at}{c}\right) \sum_{|\lambda - \lambda_0(c)| \ll a^2} \widehat{w}\!\left(\frac{\lambda - \lambda_0(c)}{a^2}\right) \sum_{\substack{X \pmod c \\ X^2 + at\lambda^2 \equiv -4a^5 tm(c) \pmod c}} e_c\!\left(\overline{a^2}_c \bigl((at-1)\lambda + X\bigr)\right)$$
(equivalently, beating Weil $K c^{1/2}$ by $X^{\delta_{\text{req}}}$ on $\sum_{k \sim K} e_t(ha^2 k) S(m, -R(a,t,k); c)$ at $K = c^{1/3}$), OR finding a genuinely non-CS decoupling of the $t$-dependence in the Farey Large Sieve $\sum_{t \sim T} \frac{1}{t} \sum_{h \neq 0} |\sum_{d_1 \mid x^2+at, \, x-d_1\equiv 1-at(a^2)} e_t(hx)|^2$ (where the idealized $t$-independent bound clears HB by $+1/15$ and $v_{78}$ by $+4/51$), OR handling the generic BQF class-group bulk $\alpha \in (1, X^{1/8}]$ via the bilinear relation $4\alpha(a^2 k + d_1 + 1) \equiv U(U+V) \pmod t$ with $Us - Vq = 2\alpha$.
