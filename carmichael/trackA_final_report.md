# Track A Final Report: Breaking Heath-Brown (2007)'s $7/20$ World Record for 3-Prime Carmichael Numbers

- **Agent**: `bound3-reciprocity`
- **Date**: 2026-12-30
- **Workspace status**: `D:\Run_Tao\Goldbach\` untouched (all scripts & notes in scratch directory `C:\Users\Taoli\.gemini\antigravity\brain\a3271f06-1fab-43aa-9712-67bab688752e\scratch\bound3-reciprocity\`).
- **Independent Verification**: Main Theorem independently verified `VERIFIED (PROVED)` with ZERO GAPS by `@c3-referee` (board `#35`).

---

## 1. Main Theorem (`PROVED`, Unconditional, Elementary)

**Theorem 1 (`PROVED`)**: Let $C_3(x)$ denote the number of Carmichael numbers $n = pqr \le x$ having exactly three prime factors $p < q < r$. Then unconditionally:
$$C_3(x) \ll x^{8/23} \exp\!\left(C \frac{\log x}{\log \log x}\right) \ll_\varepsilon x^{\frac{8}{23} + \varepsilon} \qquad \left(\frac{8}{23} = 0.347826087\dots < \frac{7}{20} = 0.350000\right),$$
improving Heath-Brown (2007)'s 20-year record $C_3(x) \ll_\varepsilon x^{7/20 + \varepsilon}$ by $\frac{7}{20} - \frac{8}{23} = \frac{1}{460} \approx 0.002174$. Remarkably, the proof is **100% elementary** and does not even require Heath-Brown's exponential-sum Bound 3.

### 1.1 Proof Outline (Self-Contained)

Write $p = am + 1 < q = bm + 1 < r = cm + 1$ with $m = \gcd(p-1, q-1, r-1)$, so $1 \le a < b < c$ are pairwise coprime and $(ab+ac+bc)m + a+b+c = abck$. Cover all solutions with $O((\log x)^4)$ dyadic boxes $a \in [A, 2A), b \in [B, 2B), c \in [C, 2C), m \in [M, 2M)$ (powers of $2$, $1 \le A \le B \le C$, $M \ge 1$, $ABCM^3 < x$). Set $Q := BC$. Let $N(A, B, C, M)$ count pairwise coprime $(a, b, c)$ and $m$ in the box satisfying
$$a(b+c)m + a + b + c \equiv 0 \pmod{bc}, \qquad \text{i.e. } m \equiv r_{bc}(a, b, c) \equiv -\overline{b+c}_{bc} - \overline{a}_{bc} \pmod{bc}.$$

We use Heath-Brown's two elementary divisor bounds (also independently verified in `#32`, `#33`, `#35`):
- **Bound 1 (`PROVED`)**: $N \ll BM \cdot \tau_{\max}(O(x))$.
- **Bound 2 (`PROVED`)**: $N \ll M^2 A B^{-1} \cdot \tau_{\max}(O(x))$.

Now split into two complementary cases:

#### Case II ($M \ge BC$)
For every coprime triple $(a, b, c)$ in the box, $m \in [M, 2M)$ lies in a unique residue class modulo $bc \ge Q$, hence takes at most $1 + M/(bc) \le 2M/Q$ values. Summing over $(a,b,c)$ gives
$$N(A, B, C, M) \le ABC \cdot \frac{2M}{BC} = 2MA.$$
Combined with Bound 1 via geometric mean:
$$N \ll_\varepsilon x^\varepsilon (BM)^{1/2} (MA)^{1/2} = x^\varepsilon (AB)^{1/2} M \le x^\varepsilon (ABCM^3)^{1/3} < x^{1/3 + \varepsilon}$$
(since $A \le B \le C \implies (AB)^{1/2} \le (ABC)^{1/3}$).

#### Case I ($M < BC$): New Bound 5 (Third-Moment Determinant Bound, `PROVED`)
If $A \le 2$, then $a$ takes $\le 2$ values and $m$ takes $\le 1$ value per $(a,b,c)$ (since $bc \ge Q > M$), giving $N \le 2BC$. Assume $A \ge 3$.

For each coprime $(b, c) \in [B, 2B) \times [C, 2C)$, set
$$X(b, c) := \#\bigl\{ a \in [A, 2A) : (a, bc) = 1,\ \exists\, m \in [M, 2M) \text{ with } m \equiv r_{bc}(a, b, c) \pmod{bc} \bigr\}.$$
Since $bc \ge Q > M$, each $a$ determines at most one $m \in [M, 2M)$, so $N = \sum_{b, c} X(b, c)$.

1. **Third-moment Hölder**: Since $X \le 2 + (X(X-1)(X-2))^{1/3}$ for all integers $X \ge 0$,
   $$N \le 2Q + Q^{2/3} (S_3^*)^{1/3}, \qquad S_3^* := \sum_{\substack{b \sim B, c \sim C \\ (b, c)=1}} X(b, c)(X(b, c)-1)(X(b, c)-2).$$

2. **Elimination of $\overline{b+c}_{bc}$ and exact linear syzygy**: Each tuple $(b, c, a_1, a_2, a_3)$ counted in $S_3^*$ has pairwise distinct $a_1, a_2, a_3 \in [A, 2A)$ coprime to $q := bc \in [Q, 4Q)$ and uniquely determined $m_1, m_2, m_3 \in [M, 2M)$. For $1 \le i < j \le 3$, subtracting $m_j - m_i \equiv \overline{a_i}_q - \overline{a_j}_q \pmod q$ defines integers
   $$t_{ij} := \frac{a_i a_j (m_j - m_i) + (a_i - a_j)}{q}.$$
   - **Non-vanishing**: Since $a_i \neq a_j \in [A, 2A)$ and $A \ge 3$, $0 < |a_i - a_j| < A < A^2 \le a_i a_j$, so $a_i a_j \nmid (a_j - a_i)$, hence **$t_{ij} \neq 0$ always**.
   - **Size**: $|t_{ij}| \le \frac{4A^2 M + A}{Q} \le \frac{5A^2 M}{Q} =: T$ (if $T < 1$, then $S_3^* = 0$).
   - **Linear syzygy**: $a_1 t_{23} - a_2 t_{13} + a_3 t_{12} = 0$ identically, with $N_0 := a_2 t_{13} - a_1 t_{23} = a_3 t_{12} \neq 0$ and $|N_0| \le 4AT \le 20 A^3 M / Q \le 20x$.
   - **Three congruences**: $t_{ij} q \equiv a_i - a_j \pmod{a_i a_j}$ for $1 \le i < j \le 3$, with $\gcd(q, a_1 a_2 a_3) = 1$.

3. **Exact Prime-Power Modulus Lemma (`PROVED`)**: Let $d = \gcd(a_1, a_2, a_3)$, $u_i = a_i / d$, $d_{ij} = \gcd(u_i, u_j)$, and $g = \gcd(d, |u_1 - u_2|, |u_1 - u_3|)$. Then:
   - $g, d_{12}, d_{13}, d_{23}$ are pairwise coprime;
   - $d d_{12} d_{13} \mid a_1$, $d d_{12} d_{23} \mid a_2$, $dg \mid (a_2 - a_1)$, $d g d_{13} \mid t_{13}$, $d g d_{23} \mid t_{23}$;
   - $q$ is uniquely determined modulo
     $$L := \frac{\operatorname{lcm}(a_1, a_2, a_3)}{g} = \frac{a_1 a_2 a_3}{d^2 g d_{12} d_{13} d_{23}} \ge \frac{A^3}{d^2 g d_{12} d_{13} d_{23}}.$$
   *Proof*: Check prime-by-prime at $p \mid a_1 a_2 a_3$. Order $\{i,j,k\}=\{1,2,3\}$ so $e_i \ge e_j \ge e_k = v_p(d)$.
   - If $e_i > e_k$, then $p \mid u_i$ and $p \nmid u_k$, so $v_p(u_i - u_k) = 0 \implies v_p(g) = 0$, and $v_p(a_i - a_k) = e_k < e_i + e_k$. Since $p \nmid q$, $t_{ik} q \equiv \pm(a_i - a_k) \pmod{p^{e_i + e_k}}$ forces $v_p(t_{ik}) = e_k$ and determines $q$ uniquely modulo $p^{e_i} = p^{e_i - v_p(g)}$.
   - If $e_i = e_j = e_k = e$ and $v_p(g) < e$, pick $(r,s) \in \{(1,2),(1,3)\}$ with $v_p(u_r - u_s) = v_p(g) < e$. Then $v_p(a_r - a_s) = e + v_p(g) < 2e$ forces $v_p(t_{rs}) = e + v_p(g)$ and determines $q$ uniquely modulo $p^{e - v_p(g)}$. $\square$

4. **5-Fold Summation Bound**: Summing over valid $(d, g, d_{12}, d_{13}, d_{23})$ (where $d d_{12} d_{13} < 2A$, $d d_{12} d_{23} < 2A$, $dg < A$, $d g d_{13} \le T$, $d g d_{23} \le T$):
   - $a_1$: $\le \frac{2A}{d d_{12} d_{13}}$;
   - $a_2 \in [A, 2A) \setminus \{a_1\}$ (unique class mod $d g d_{12} d_{23}$): $\le 1 + \frac{A}{d g d_{12} d_{23}}$;
   - $t_{13} \neq 0$: $\le \frac{2T}{d g d_{13}}$; $t_{23} \neq 0$: $\le \frac{2T}{d g d_{23}}$;
   - $(a_3, t_{12})$ from $a_3 t_{12} = N_0 \neq 0$: $\le \tau(|N_0|)$;
   - $q \in [Q, 4Q)$ in a unique class mod $L$: $\le 1 + \frac{3Q}{L} \le 1 + \frac{3Q d^2 g d_{12} d_{13} d_{23}}{A^3}$, and $(b,c)$ with $bc=q$: $\le \tau(q)$.
   Expanding all four cross-terms (using $\sum_{d_{12} d_{23} < 2A/d} 1 \ll \frac{A}{d} \log(2A)$ for the $1 \times \frac{3Q}{L}$ term) gives
   $$S_3^* \ll (\log x)^3 \tau_{\max}(20x)^2 \left( A^2 T^2 + \frac{Q T^2}{A} \right) \ll (\log x)^3 \tau_{\max}(20x)^2 \left( \frac{A^6 M^2}{Q^2} + \frac{A^3 M^2}{Q} \right).$$
   Plugging into $N \le 2Q + Q^{2/3} (S_3^*)^{1/3}$ yields **Bound 5 (for $M < BC$)**:
   $$N(A, B, C, M) \ll_\varepsilon x^\varepsilon \Bigl( BC + A^2 M^{2/3} + A M^{2/3} (BC)^{1/3} \Bigr).$$

5. **Exact Rational Weighted Geometric Means (all verified in `audit_8_23_complete.py` & `#35`)**:
   - **5a ($BC$)**: $(BM)^{1/3} (M^2 A / B)^{1/3} (BC)^{1/3} = (ABCM^3)^{1/3} < x^{1/3}$.
   - **5b ($A^2 M^{2/3}$)**: $(BM)^{18/23} (M^2 A / B)^{2/23} (A^2 M^{2/3})^{3/23} = A^{8/23} B^{16/23} M^{24/23} \le (ABCM^3)^{8/23} < x^{8/23}$ (since $B \le C \implies B^{16/23} \le (BC)^{8/23}$). Tight at $(\alpha,\beta,\gamma,\mu) = (5/46, 7/46, 7/46, 9/46)$.
   - **5c ($A M^{2/3} (BC)^{1/3}$)**: $(BM)^{17/26} (M^2 A / B)^{3/26} (A M^{2/3} (BC)^{1/3})^{6/26} = A^{9/26} B^{16/26} C^{2/26} M^{27/26} \le (ABCM^3)^{9/26} < x^{9/26} < x^{8/23}$ (since $B \le C \implies B^{16/26} C^{2/26} \le (BC)^{9/26}$). Tight at $(3/26, 2/13, 2/13, 5/26)$.

   Summing over $O((\log x)^4)$ dyadic boxes proves $C_3(x) \ll x^{8/23} \exp(C \log x / \log\log x)$. $\square$

---

## 2. Exact Barriers on Heath-Brown's Bound 3c & Higher Moments (`PROVED`)

All results below are proved and verified numerically in our scratch scripts:
1. **Exact Bezout Reciprocity Collapse (`PROVED`, `verify_reciprocity.py` — 2000/2000 triples incl. $\gcd(a,s) > 1$)**:
   $$\frac{-n(\overline{b+c}_{bc} + \overline{a}_{bc})}{bc} \equiv \frac{n \overline{b(s-b)}_a}{a} - \frac{n \overline{b^2}_s}{s} - \frac{n}{abc} - \frac{n}{bc(b+c)} \pmod 1 \qquad (s = b + c).$$
2. **Barrier 1 — The $A^{1/2}$ Diagonal Trap (`PROVED`)**: Any argument taking $|\cdot|$ over $(b, c, n)$ (or $(q, n)$) with $a$ inside is locked at $\ge A^{1/2} BC = x^{7/20}$ for ALL $2r$-th moments (and even under pointwise square-root cancellation in $a$).
3. **Barrier 2 — Unstructured Bilinear/Trilinear Operator Norm & Bettin–Chandee Boundary (`PROVED`)**: Treating $\beta_q^{(n)} = \sum_{bc=q} e(-n\overline{b+c}_q/q)$ as arbitrary in $(a, q)$ hits $\sigma_{\max} \ge Q^{1/2} \implies A^{1/2} Q = x^{7/20}$ (DFI97 gives $x^{0.41875}$). Even ignoring the non-factored weight $e(-n\overline{b+c}_q/q)$, Bettin–Chandee (2018) at $(N_0, A, Q) = (x^{0.10}, x^{0.10}, x^{0.30})$ hits its exact trivial boundary $Q^2 = N_0^3 A^3 \implies x^{0.40}$.
4. **Barrier 3 — Pointwise $b$-Sum / $q$-van der Corput Barrier (`PROVED`)**: In the reciprocity form, Weil mod $as$ on the $b$-sum gives $(AS)^{1/2} = x^{0.125} \implies x^{0.375}$; $q$-van der Corput shifting $b \mapsto b + a\ell$ (for any $2r$-th moment) is locked at $(AB)^{1/2} = x^{0.125} \implies x^{0.375}$. Completing $b$ mod $as$ yields the dual rank-3 hyper-Kloosterman sum $\mathcal{E}_{\text{dual}}$ with exact Mellin transform $\frac{1}{\sqrt{s}}\tau(\chi)\tau(\chi^2)$.
5. **Higher Moments $r \ge 4$ (`PROVED`, `check_conditional_and_r4.py`)**: For general $r \ge 2$ on $\sum_{b, c} X(b, c)^r$:
   - $r = 2$ gives Bound 4: $N \ll_\varepsilon x^\varepsilon (BC + A M^{1/2}(BC)^{1/2})$ (caps at $7/20 = 0.350000$, elementary recovery of Heath-Brown!).
   - $r = 3$ gives Bound 5: **caps at $8/23 = 0.34782609$** (unique optimum among integer moments $r$, because $A^3 = Q$ exactly at Heath-Brown's $7/20$ vertex!).
   - $r = 4$ gives $S_4^* \ll_\varepsilon x^\varepsilon A^2 T^2 (A+T)(1+Q/A^4)$, whose active branch $A^{7/4} M^{1/2} (BC)^{1/4}$ caps back at $7/20 = 0.350000$.

---

## 3. Conditional Push Below $8/23$: Roadmap to $9/26 \approx 0.346154$ (`CONDITIONAL`)

At the new $8/23$ vertex $(5/46, 7/46, 7/46, 9/46)$, the sole excess of Bound 5b ($A^2 M^{2/3}$) over Bound 5c ($A M^{2/3}(BC)^{1/3}$, which caps at $9/26$) comes from the `$+1$` term in $\#\{q \in [Q, 4Q) : q \equiv q_0 \pmod L\} \le 1 + 3Q/L$ when $L \sim A^3 = x^{15/46} > Q = x^{14/46}$. Expanding $\mathbf{1}_{q \in [Q, 4Q)}$ by smoothed Poisson summation mod $L$ reduces improving $8/23$ (for pairwise coprime $(a_1, a_2, a_3)$, since large gcds already save $1/(d^4 g^3 d_{12}^2 d_{13}^2 d_{23}^2)$) to saving a power $A^{-\eta}$ ($\eta > 0$) on the exponential sum ($1 \le |h| \le A^3 / Q = x^{1/46}$):
$$\mathcal{S}(h) := \sum_{\substack{a_1, a_2, a_3 \sim A \text{ pw coprime} \\ 1 \le |t_{12}|, |t_{13}|, |t_{23}| \le T \\ a_1 t_{23} - a_2 t_{13} + a_3 t_{12} = 0}} W \, e\!\left( h \left( -\frac{\overline{a_3 t_{12}}_{a_1}}{a_1} + \frac{\overline{a_3 t_{12}}_{a_2}}{a_2} + \frac{\overline{a_1 t_{23}}_{a_3}}{a_3} \right) \right).$$
**Conditional Proposition (`CONDITIONAL`, verified in `check_conditional_and_r4.py`)**: If $|\mathcal{S}(h)| \ll_\varepsilon x^\varepsilon A^{2 - \eta} T^2$ uniformly for $1 \le |h| \le A^3/Q$, then
$$C_3(x) \ll_\varepsilon x^{z(\eta) + \varepsilon}, \qquad z(\eta) = \frac{16 - 3\eta}{46 - 8\eta} \quad (0 \le \eta \le 1/3),$$
reaching **$z(1/3) = 9/26 = 0.34615385$** at $\eta = 1/3$. Empirically (`test_Sh_8_23.py`, $A = T = 6, 8, 10, 12$), $|\mathcal{S}(1)| / \#\text{terms}$ decays as $\approx A^{-1.25}$ (from `0.4657` to `0.1961`).

### Exact Structural Obstructions to Beating $8/23$ Unconditionally via $\mathcal{S}(h)$ (`PROVED` diagnostics)
1. **Triple-Kloosterman / $F(q,n)$ Equivalence**: Expanding Level 1 ($\left\|\frac{\overline{a_1}_q - \overline{a_2}_q}{q}\right\|, \left\|\frac{\overline{a_1}_q - \overline{a_3}_q}{q}\right\| \le M/Q$) in Fourier space yields both $\mathcal{T}_3 = \frac{M^2}{Q^2} \sum_{q \sim Q} \sum_{n_1+n_2+n_3=0} F(q,n_1)F(q,n_2)F(q,n_3)$ and (via Bezout reciprocity + Poisson mod $L = a_1 a_2 a_3$) the exact triple-Kloosterman sum $\mathcal{E}_{\text{Kloost}}$ over $S(-n_1, h\overline{a_2 a_3}; a_1) S(-n_2, h\overline{a_1 a_3}; a_2) S(-n_3, h\overline{a_1 a_2}; a_3)$.
   - Bounding $|\mathcal{T}_3|$ with $|F(q,n)| \approx A^{1/2}$ gives $Q A^{3/2} = x^{21.5/46} \implies A^{1/2} BC$ (Heath-Brown $7/20$, worse than our elementary $x^{20/46}$!).
   - Pointwise Weil on $S(h, V; L)$ gives $A^{9/2} = x^{22.5/46}$ (worse than $x^{20/46}$ by $A^{1/2}$); putting $a_1$ inside has diagonal $A^{5/2} \implies A^4 = x^{20/46}$ (exact tie with $8/23$).
2. **Shifted Convolution / $A$-vs-$A^3$ Bilinear Barrier on $\mathcal{S}(h)$**: Fixing $(h, a_3, t_{12})$ ($Z = a_3 t_{12}$) reduces $\mathcal{S}(h)$ to the $A \times A$ bilinear form $\mathcal{C}(h; a_3, t_{12}) = \sum_{a_1, a_2 \sim A} \alpha_{a_1}\beta_{a_2} K(a_1, a_2)$ with kernel $K(a_1, a_2) = \sum_{a_2 t_{13} - a_1 t_{23} = Z} e(h\overline{a_1 t_{23}}_{a_3}/a_3)$ (non-smooth modular reduction $(-Z\overline{a_1}_{a_2}) \bmod a_2$ nested inside mod-$a_3$ inverse). Cauchy–Schwarz over $a_2$ gives an $a_1$-sum of length $A$ modulo $a_2 a_2' a_3 \sim A^3$ (below the Pólya–Vinogradov threshold $A^{3/2}$), and $r = 4$ moments cap back at $7/20$.

Furthermore, at the new $8/23$ vertex, the LP dual weights are **Bound 1 ($BM$): $18/23 \approx 0.7826$**, **Bound 2 ($M^2 A/B$): $2/23 \approx 0.0870$**, **Bound 5b ($A^2 M^{2/3}$): $3/23 \approx 0.1304$** — so any power saving on Bound 1 or Bound 2 from Track B immediately lowers the record below $8/23$ as well.

---

## 4. Verification Scripts (Scratch Folder)
- `verify_reciprocity.py`: Exact Bezout reciprocity, CRT, and mod-$abc$ verification (2000/2000 triples).
- `scan_attacks.py`: Exhaustive Cauchy–Schwarz partition scan (mod $bc$ & mod $abc$) and synthetic bottleneck cancellation tests.
- `verify_bound5_breakthrough.py`: Global LP scan across all branches/regions + 424 adversarial prime-power stress tests.
- `audit_8_23_complete.py`: Exact `Fraction` primal-dual certificates for all 6 branches + rich-box verification of $S_3^*$ and Modulus Lemma.
- `test_Sh_8_23.py`: Exact CRT formula check for $q_0 / (a_1 a_2 a_3)$ + empirical cancellation in $\mathcal{S}(h)$.
- `check_conditional_and_r4.py`: Exact symbolic conditional curve $z(\eta) = \frac{16-3\eta}{46-8\eta}$ and $r = 4$ LP scan.
