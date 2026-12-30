# Phase 1 Referee Audit of Heath-Brown (2007) & Verified External Toolkit Sheet

**Author**: `c3-referee` (Independent Analytic Number Theory Referee & Literature Verifier)  
**Date**: 2026-12-30  
**Verification script**: `verify_hb2007.py` (executed with `D:\anaconda3\python.exe -B`, EXIT=0)

---

## Part I. Independent First-Principles Audit of Heath-Brown (2007)

**Reference**: D. R. Heath-Brown, *Carmichael numbers with three prime factors*, Hardy–Ramanujan J. **30** (2007), 6–12.

### 1. Korselt Parameterization & Forced Range Constraints (`PROVED`)
For any 3-prime Carmichael number $n = pqr \le x$ ($2 < p < q < r$, since $2 \mid n \implies (q-1) \nmid (2qr-1)$), set $m = \gcd(p-1, q-1, r-1) \ge 2$ (even), $p = am+1$, $q = bm+1$, $r = cm+1$ with $1 \le a < b < c$ and $\gcd(a,b,c) = 1$.
- Korselt $\iff a \mid (bcm+b+c)$, $b \mid (acm+a+c)$, $c \mid (abm+a+b)$.
- If $\ell \mid \gcd(a,b)$, then $\ell \mid c$, contradicting $\gcd(a,b,c)=1$. Thus **$a, b, c$ are automatically pairwise coprime**.
- Hence there is a unique integer $k \ge 1$ such that
  $$(ab + ac + bc)m + a + b + c = abck. \tag{*}$$
- **Forced inequality 1 ($a \le 3m$)**: Dividing $(*)$ by $abc$ gives
  $$1 \le k = m\left(\frac{1}{a} + \frac{1}{b} + \frac{1}{c}\right) + \frac{1}{ab} + \frac{1}{ac} + \frac{1}{bc} < \frac{3m}{a} + \frac{3}{a^2}.$$
  If $a \ge 3m+1$ (with $m \ge 1$), $\frac{3m}{3m+1} + \frac{3}{(3m+1)^2} = \frac{9m^2+3m+3}{9m^2+6m+1} < 1$, impossible. Thus **$a \le 3m$** always, and $1 \le k \le \frac{3m}{a} + 1 \ll M/A$ (so $M/A \gg 1$, no "$+1$" loss!).
- **Forced inequality 2 ($h \ge 1$ and $b < 2am + 3$)**: Let $h := ak - m$. From $(*)$,
  $$h = am\left(\frac{1}{b} + \frac{1}{c}\right) + \frac{a}{bc} + \frac{1}{b} + \frac{1}{c}.$$
  Hence $\frac{am}{b} < h < \frac{2am + 3}{b}$. Since $h \in \mathbb{Z}_{\ge 1}$, **$b < 2am + 3$** always, so $B \ll AM$ and $H \asymp AM/B \gg 1$ (no "$+1$" loss!).

### 2. Bound 1 (Eq. 6): $C_3(A, B, C, M) \ll_\varepsilon x^\varepsilon BM$ (`PROVED`)
Exact identity from $(*)$:
$$\bigl((a+b)c + ab\bigr)\bigl(abk - (a+b)m - 1\bigr) = a^2 b^2 k + a^2 + ab + b^2 =: N_1(a, b, k) > 0.$$
- $N_1 \ll A B^2 M + B^2 \ll x$.
- Fix $(a, b, k)$ ($\ll A \cdot B \cdot (M/A) = BM$ triples, using $M/A \gg 1$).
- Each divisor $d_1 \mid N_1$ uniquely determines $c = (d_1 - ab)/(a+b)$ and $m = (abk - 1 - N_1/d_1)/(a+b)$, giving $\le \tau(N_1) \ll_\varepsilon x^\varepsilon$ solutions.
- **No hidden range conditions.**

### 3. Bound 2 (Eq. 10): $C_3(A, B, C, M) \ll_\varepsilon x^\varepsilon M^2 A B^{-1}$ (`PROVED`, `README.md` SIGN BUG CONFIRMED)
With $h = ak - m \ge 1$, $(*)$ becomes $hbc - (am+1)(b+c) = a$. Multiplying by $h$ and adding $(am+1)^2$:
$$(hb - am - 1)(hc - am - 1) = (am + 1)^2 + ah =: N_2(h, m, a) > 0.$$
- **BUG IN `README.md` L44**: `README.md` wrote `N_2 = (ma+1)^2 - ha`. The exact sign is **`+ ah`** (verified symbolically and on 187 exact Korselt solutions in `verify_hb2007.py`; `+ ah` also guarantees $N_2 > 0$ unconditionally!).
- Fix $(h, m)$: $\ll H M \asymp M^2 A B^{-1}$ pairs (using $H \asymp AM/B \gg 1$).
- Since $a \mid (m+h)$ with $0 < m+h \ll M$, there are $\le \tau(m+h) \ll_\varepsilon x^\varepsilon$ choices for $a$ (and $k = (m+h)/a$).
- Given $(h, m, a)$, each divisor $d_1 \mid N_2$ uniquely determines $(b, c)$ via $hb = d_1 + am + 1$, $hc = N_2/d_1 + am + 1$, giving $\le \tau(N_2) \ll_\varepsilon x^\varepsilon$ solutions.
- **No hidden range conditions.**
- **Also verified**: Exact surface identity $(b+c)(h(a+b) - (a^2 k + 1)) = hb^2 + a$, i.e. $F_{a,k}(h,b,c) = hbc + ah(b+c) - (a^2 k + 1)(b+c) - a = 0$.

### 4. Bound 3 (Eq. 11): $C_3(A, B, C, M) \ll_\varepsilon x^\varepsilon \bigl(MA + A^{1/2} BC + A^{3/2}(BC)^{1/2}\bigr)$ (`PROVED`)
- Reducing $(*)$ mod $q = bc$: since $\gcd(a, bc) = 1$ and $\gcd(b+c, bc) = 1$,
  $$m \equiv r(a,b,c) := -\overline{b+c}_{bc} - \overline{a}_{bc} \pmod{bc}.$$
- **Smoothed Poisson summation** with non-negative majorant $w \ge \mathbf{1}_{[1,2]}$, $\operatorname{supp}(\widehat{w}) \subseteq [-1/4, 1/4]$:
  $$\sum_{m \equiv r \pmod q} w(m/M) = \frac{M}{q} \widehat{w}(0) + \frac{M}{q} \sum_{1 \le |n| \le q/(4M)} \widehat{w}\!\left(\frac{nM}{q}\right) e\!\left(\frac{nr}{q}\right).$$
  - $n = 0$ gives $\ll \frac{M}{BC} ABC = MA$ (**Branch 3a**).
  - If $4BC < M$, the $n \neq 0$ sum is identically $0$. Otherwise $N_0 := BC/M \ge 1/4$.
- **Exact how Heath-Brown gets $A^{1/2} BC + A^{3/2}(BC)^{1/2}$** (NOT the naive $M^{1/2} A (BC)^{1/2}$, which equals $x^{0.35}$ at the bottleneck!):
  1. Take $|\cdot|$ outside the $a$-sum, dropping $e(-n\overline{b+c}/q)$ and $|\widehat{w}| \ll 1$:
     $$|\mathcal{E}| \ll \frac{M}{BC} \sum_{q \sim BC} \tau(q) \sum_{1 \le |n| \le N_0} \left|\sum_{\substack{a \sim A \\ (a, q)=1}} e\!\left(\frac{-n \overline{a}_q}{q}\right)\right|.$$
  2. Apply **Bézout reciprocity** $\frac{-\overline{a}_q}{q} \equiv \frac{\overline{q}_a}{a} - \frac{1}{aq} \pmod 1$. Note $|n/(aq)| \le \frac{1}{MA} \le 1$, so Taylor-expanding $e(-n/(aq)) = \sum_{j \ge 0} \frac{1}{j!}(-2\pi i n/q)^j a^{-j}$ (or Abel summation in $a$ with cutoff $t \in [A, 2A]$ kept OUTSIDE Cauchy–Schwarz!) cleanly strips the drift term with $O(1)$ loss and NO $(q, n)$-dependence!
  3. Apply **Cauchy–Schwarz over $(q, n)$ splitting out $\tau(q)$**:
     $$|\mathcal{E}| \ll \frac{M}{BC} \left(\sum_{q \sim BC} \tau(q)^2 \cdot N_0\right)^{1/2} \left(\sum_{q \sim BC} \sum_{1 \le |n| \le N_0} \left|\sum_{\substack{a \sim A \\ (a, q)=1}} a^{-j} e\!\left(\frac{n \overline{q}_a}{a}\right)\right|^2\right)^{1/2}.$$
     Because $\sum_{q \sim BC} \tau(q)^2 \ll BC (\log x)^3$, the inner sum over $q \sim BC$ is **UNWEIGHTED** (a pure interval in $q$)!
  4. Expand the square over $a_1, a_2 \sim A$: let $d = \gcd(a_1, a_2)$, $a_1 = d a_1'$, $a_2 = d a_2'$, $L = \operatorname{lcm}(a_1, a_2) = d a_1' a_2' \le A^2/d$. Then for $(q, L)=1$:
     $$\frac{\overline{q}_{a_1}}{a_1} - \frac{\overline{q}_{a_2}}{a_2} \equiv \frac{(a_2' - a_1') \overline{q}_L}{L} \pmod 1.$$
  5. Complete the interval $q \sim BC$ modulo $L$:
     - **Diagonal $a_1 = a_2$**: $\ll A \cdot BC \cdot N_0 \implies$ contributes $\frac{M}{BC}(BC N_0)^{1/2} (A BC N_0)^{1/2} = A^{1/2} BC$.
     - **Off-diagonal $a_1 \neq a_2$, $h = 0$ (Ramanujan sum $c_L(n(a_2'-a_1'))$)**:
       Since $\gcd(a_1' a_2', a_2' - a_1') = 1$, $|c_L(n(a_2'-a_1'))| \le \gcd(L, n(a_2'-a_1')) \le d \gcd(L, n)$. Thus
       $$\frac{BC}{L} |c_L(n(a_2'-a_1'))| \le \frac{BC}{a_1' a_2'} \gcd(L, n).$$
       Summing over $1 \le |n| \le N_0$ gives $O_\varepsilon(x^\varepsilon N_0)$; summing $1/(a_1' a_2')$ over $d \le 2A$ and $a_1', a_2' \sim A/d$ gives $O(A)$. Total $\ll_\varepsilon x^\varepsilon A \cdot BC \cdot N_0$, matching diagonal $A^{1/2} BC$!
     - **Off-diagonal $a_1 \neq a_2$, $1 \le |h| \le L/2$ (incomplete Kloosterman tail via Weil–Estermann)**:
       Using $|S(u, h; L)| \le \tau(L) \gcd(u, h, L)^{1/2} L^{1/2}$ (valid for ALL integers $L \ge 1$, including prime powers!):
       $$\sum_{1 \le |h| \le L/2} \frac{|S(k, h; L)|}{|h|} \le \tau(L) L^{1/2} \sum_{g \mid \gcd(k, L)} \frac{g^{1/2}}{g} \sum_{h' \le L/(2g)} \frac{1}{h'} \ll \tau(L)^2 L^{1/2} \log(2L).$$
       (Note: no extra $\gcd(k, L)^{1/2}$ loss because $g^{1/2}/g = g^{-1/2} \le 1$!)
       Summing $L^{1/2} \le A/d^{1/2}$ over $d \le 2A$, $a_1', a_2' \sim A/d$, and $1 \le |n| \le N_0$ gives $\ll_\varepsilon x^\varepsilon A^3 N_0$.
       Plugging into Cauchy–Schwarz:
       $$\frac{M}{BC} (BC N_0)^{1/2} (A^3 N_0)^{1/2} = M A^{3/2} (BC)^{-1/2} N_0 = A^{3/2} (BC)^{1/2}.$$
- **No hidden range conditions** (only $A \le B \le C$, automatic from $a < b < c$).
- **Exact LP verified** (`hb_lp_verify.py` & `verify_hb2007.py`):
  - Branch 3a ($MA$): $\max z = 1/3$ at $(1/6, 1/6, 1/6, 1/6)$.
  - Branch 3b ($A^{3/2}(BC)^{1/2}$): $\max z = 11/32 = 0.34375$ at $(1/8, 5/32, 5/32, 3/16)$.
  - Branch 3c ($A^{1/2} BC$): $\max z = 7/20 = 0.35$ at $(1/10, 3/20, 3/20, 1/5)$; exact dual weights $(11/20, 1/4, 1/5)$ on `(Bound 1, Bound 2, Bound 3c)`.
- **Reciprocity & CRT identities verified** (`PROVED`, 4014 triples):
  - CRT: $\frac{nr}{bc} \equiv \frac{-n(\overline{c}_b^2 + \overline{ac}_b)}{b} + \frac{-n(\overline{b}_c^2 + \overline{ab}_c)}{c} \pmod 1$.
  - Reciprocity ($s = b+c$): $\frac{-n(\overline{b+c}_{bc} + \overline{a}_{bc})}{bc} \equiv \frac{n\overline{b(s-b)}_a}{a} - \frac{n\overline{b^2}_s}{s} - \frac{n}{abc} - \frac{n}{bc(b+c)} \pmod 1$.

---

## Part II. Verified External Toolkit Sheet (Exact Published Theorems & Traps)

### 1. Bettin–Chandee (2018) — Trilinear Kloosterman Fractions
- **Source**: S. Bettin & V. Chandee, *Trilinear forms with Kloosterman fractions*, Adv. Math. **328** (2018), 1234–1262 (arXiv:1502.00769), **Theorem 1**.
- **Exact Statement**: Let $\vartheta \in \mathbb{Z} \setminus \{0\}$, $M, N, A \ge 1$, and let $(\alpha_m)_{m \sim M}$, $(\beta_n)_{n \sim N}$, $(\nu_a)_{a \sim A}$ be **arbitrary** complex sequences (supported on dyadic intervals $[M/2, M]$, $[N/2, N]$, $[A/2, A]$). Then for every $\varepsilon > 0$:
  $$\sum_{a \sim A} \sum_{\substack{m \sim M,\, n \sim N \\ (m, n) = 1}} \alpha_m \beta_n \nu_a \, e\!\left(\frac{\vartheta a \overline{m}_n}{n}\right) \ll_\varepsilon \|\alpha\|_2 \|\beta\|_2 \|\nu\|_2 \left(1 + \frac{|\vartheta| A}{MN}\right)^{1/2} \Bigl( (AMN)^{7/20 + \varepsilon} (M + N)^{1/4} + (AMN)^{3/8 + \varepsilon} (AN + AM)^{1/8} \Bigr).$$
- **Mandatory check on 2nd term**: It is **$(AN + AM)^{1/8}$** (NOT $(M+N)^{1/8}$, which would violate the $N = 1$ trivial bound $\|\alpha\|_2 \|\nu\|_2 (AM)^{1/2}$!).
- **Exact non-triviality condition** (for $N \ge M$, $|\vartheta| A \le MN$, flat coefficients):
  - Term 1 beats trivial $(AMN)^{1/2}$ iff $N^{1/4} < (AMN)^{3/20} \iff N^2 < A^3 M^3$.
  - Term 2 always beats trivial by $\min(M, N)^{-1/8}$.
- **CRITICAL BOTTLENECK WARNINGS**:
  1. **Factorization trap**: The weight $\beta_q$ CANNOT depend on $a$ (here $n$). Applying BC18 directly to $\sum_{n, a, q=bc} e(-n\overline{b+c}/q) e(-n\overline{a}/q)$ is **ILLEGAL** unless $e(-n\overline{b+c}/q)$ is genuinely separated from $n$!
  2. **Zero-saving wall at $(A_{\text{BC}}, M_{\text{BC}}, N_{\text{BC}}) = (N_0, A, BC) = (x^{0.10}, x^{0.10}, x^{0.30})$**: Even if the coupled $n$-phase were removed, $N_{\text{BC}}^2 = x^{0.60} = A_{\text{BC}}^3 M_{\text{BC}}^3$, so Term 1 gives **$x^{0.40}$ = TRIVIAL** (not even beating trivial, let alone Heath-Brown's $x^{0.35}$)! To get ANY saving from BC18, variables must be regrouped into a MORE BALANCED triple $(M_{\text{BC}}, N_{\text{BC}}, A_{\text{BC}})$ with $\max(M, N)^2 \ll (AM)^3$!

### 2. Duke–Friedlander–Iwaniec (1997) — Bilinear Kloosterman Fractions
- **Source**: W. Duke, J. B. Friedlander & H. Iwaniec, *Bilinear forms with Kloosterman fractions*, Invent. Math. **128** (1997), 23–43, **Theorem 2**.
- **Exact Statement**: For any integer $a \neq 0$, $M, N \ge 1$, and arbitrary complex sequences $(\alpha_m)_{M < m \le 2M}$, $(\beta_n)_{N < n \le 2N}$:
  $$\sum_{\substack{M < m \le 2M,\, N < n \le 2N \\ (m, n) = 1}} \alpha_m \beta_n \, e\!\left(\frac{a \overline{m}_n}{n}\right) \ll_\varepsilon \|\alpha\|_2 \|\beta\|_2 (|a| + MN)^{3/8} (M + N)^{11/48 + \varepsilon}.$$
  *(Note: Bettin–Chandee Thm 1 with $A=1$ strictly improves DFI97 Thm 2 in the balanced range $M=N$: saving $N^{-1/20}$ vs $N^{-1/48}$, though check $(|a|+MN)^{3/8}$ vs $(1 + |a|/(MN))^{1/2} (MN)^{7/20}$ when $|a| \gg MN$!)*
- **Non-triviality condition** (for $|a| \le MN$, $N \ge M$): beats trivial $(MN)^{1/2}$ iff $N^{11/48} < (MN)^{1/8} \iff N^5 < M^6$.
- **Bottleneck warning**: At $(M, N) = (A, BC) = (x^{0.10}, x^{0.30})$ with $n$ outside, $N^5 = x^{1.50} \gg M^6 = x^{0.60} \implies$ gives $x^{67/160} = x^{0.41875} > x^{0.40}$ (WORSE than trivial).

### 3. Bilinear Complete Kloosterman Sums — KSWX (2023), KMS (2017/2020), FKM (2014)
**IMPORTANT DISTINCTION**: These theorems bound bilinear forms of **COMPLETE Kloosterman sums** $\operatorname{Kl}_2(cmn; q) = q^{-1/2} \sum_{(x,q)=1} e((cmnx + \bar{x})/q)$ (NOT raw Kloosterman fractions $e(a\bar{m}/n)$ directly — they apply AFTER completing a sum modulo $q$!).

- **Kerr–Shparlinski–Wu–Xi (2023)**, *Bounds on bilinear forms with Kloosterman sums*, J. London Math. Soc. **108** (2023), 578–621 (arXiv:2204.05038), **Theorem 2.1** (composite modulus $q$ with divisor $s \mid q$):
  For $M, N \ge 1$, $s \mid q$, $\gcd(c, q) = 1$, and arbitrary $(\alpha_m)_{m \sim M}, (\beta_n)_{n \sim N}$:
  $$\sum_{m \sim M} \sum_{n \sim N} \alpha_m \beta_n \operatorname{Kl}_2(cmn; q) \ll_\varepsilon q^\varepsilon \|\alpha\|_2 \|\beta\|_2 (MN)^{1/2} \Bigl( M^{-1/2} s^{1/2} + q^{-1/4} s^{1/4} + N^{-1/2} q^{1/4} s^{-1/4} \Bigr).$$
  - **Non-triviality**: Beats trivial $(MN)^{1/2}$ iff $q / N^2 < s < M$ (requires $M N^2 > q$ AND a divisor $s \mid q$ in $(q/N^2, M)$!). Note: for $q = bc$, $s = b \sim q^{1/2}$ is ALREADY a divisor, giving saving iff $M > q^{1/2}$ and $N > q^{1/4}$!
  - **Warning**: Requires $\gcd(c, q) = 1$; watch out when $c = n$ can share factors with $q$!
- **Kowalski–Michel–Sawin (2017)**, *Bilinear forms with Kloosterman sums and applications*, Ann. of Math. **186** (2017), 413–500 (arXiv:1511.01636), **Theorem 1.1**:
  - **HYPOTHESIS**: **$q$ MUST BE PRIME**! $\gcd(c, q) = 1$, $1 \le M \le N q^{1/4}$, $q^{1/4} < MN < q^{5/4}$, $\mathcal{N} \subset [1, q-1]$ an interval of length $N$.
  - At the balanced point $M = N = q^{1/2}$, saves $q^{-1/24 + \varepsilon}$:
    $$\sum_{m \le M} \sum_{n \in \mathcal{N}} \alpha_m \beta_n \operatorname{Kl}_2(cmn; q) \ll_\varepsilon q^\varepsilon \|\alpha\|_2 \|\beta\|_2 (MN)^{1/2} q^{-1/24}.$$
  - **Warning**: Prime $q$ only (for composite $q$, use KSWX 2023 or squarefree/factorization variants; do NOT cite KMS17 blindly for composite $q = bc$ or $s = b+c$!).
- **Fouvry–Kowalski–Michel (2014)** (*Duke Math. J.* **163**, 1683–1736) & **KMS (2020)** (*Ann. Sc. Norm. Super. Pisa*): Type I / Type II bilinear sums of trace functions / Kloosterman sums mod prime $q$ (Burgess-type $M \ge q^{3/8+\delta}$ for Type I, $MN > q^{3/4+\delta}$ for general Type II before KMS17/KSWX23).

### 4. Determinant Method for Affine Surfaces & Curves (Degree $d = 3$ & Height $\|F\|$)
- **Projective & Affine Curves**:
  - **Walsh (2015)**, *Bounded rational points on curves*, IMRN 2015 (arXiv:1308.0574), **Theorem 1.2**: For primitive irreducible homogeneous $f \in \mathbb{Z}[x_0, x_1, x_2]$ of degree $d$:
    $$X(f; N) \ll_d N^{2/d} (\log \|f\| + O_d(1)) \|f\|^{-1/d^2 + O_d(1)}.$$
  - **Castryck–Cluckers–Dittmann–Nguyen (2020)**, *Algebra & Number Theory* **14**, **Theorems 2–3**:
    - Projective curve $X \subset \mathbb{P}^n$ of degree $d$: $N(X; B) \ll_n d^4 B^{2/d}$.
    - Affine curve $X \subset \mathbb{A}^n$ of degree $d$: $N_{\text{aff}}(X; B) \ll_n d^3 B^{1/d} (\log B + d)$.
  - **Browning–Heath-Brown (2005)**, *Plane curves in boxes and equal sums of two powers*, Math. Z. **251** (2005), **Theorem 1**: Lopsided box $|x_i| \le P_i$ ($P_1 \le P_2 \le P_3$) for ternary form $F(x_1, x_2, x_3) = 0$ of degree $d$ with $T = \max P_1^{e_1} P_2^{e_2} P_3^{e_3} \ge (P_1 P_2)^d$.
- **Projective & Affine Surfaces (Cubic $d = 3$)**:
  - **Salberger (2023)**, *Counting rational points on projective varieties*, Proc. LMS **126** (2023), 1092–1133:
    - **Theorem 0.1**: $N(X; B) \ll_{X, \varepsilon} B^{\dim X + \varepsilon}$ for integral $X \subset \mathbb{P}^n$, $d \ge 2$.
    - **Non-singular surface $X \subset \mathbb{P}^3$ of degree $d$**, $X' = X \setminus \{\text{lines}\}$: $N(X'; B) = O_d(B^{3/\sqrt{d}} (\log B)^4 + B)$.
    - **Theorem 0.12**: Rational points of height $\le B$ on geometrically integral $X \subset \mathbb{P}^{r+1}$ of degree $d$ lie on an auxiliary hypersurface $Y \not\supset X$ of degree $O_{d, r, \varepsilon}(B^{(r+1)/(r d^{1/r}) + \varepsilon})$ (for surfaces $r=2$: $B^{3/(2\sqrt{d}) + \varepsilon}$).
  - **Salberger (2023)**, *Counting integral points of affine hypersurfaces* (arXiv:2311.05561), **Theorem 1**:
    For irreducible $f \in \mathbb{Q}[x_1, \dots, x_n]$ ($n \ge 3$) of degree $d$, **ASSUMING the top-degree homogeneous part $f_d$ has an absolutely irreducible non-linear factor**:
    - $d \ge 4$: $n(f; B) \ll_{d, n, \varepsilon} B^{n - 2 + \varepsilon}$.
    - $d = 3$: $n(f; B) \ll_{n, \varepsilon} B^{n - 3 + 2/\sqrt{3} + \varepsilon}$ (for $n = 3$: **$B^{2/\sqrt{3} + \varepsilon} \approx B^{1.1547 + \varepsilon}$**!).
  - **Vermeulen (2024)**, *Dimension growth for affine varieties*, IMRN 2024 (arXiv:2311.05433): Uniform affine dimension growth ($B^{\dim X - 1 + \varepsilon}$) proved for **$d \ge 4$**; $d = 3$ remains the critical barrier.
  - **Browning–Verzobio (2025)**, *Counting integer points on affine surfaces with a side condition*, Discrete Analysis 2025 (arXiv:2408.11453): Affine surface $f(x_1, x_2, x_3) = 0$ in box $B_1 \times B_2 \times B_3$ with an **independent** polynomial congruence side condition $g(x_1, x_2, x_3) \equiv 0 \pmod q$.
- **THREE CRITICAL REFEREE OBSTRUCTIONS FOR $F_{a,k}(h, b, c) = hbc + ah(b+c) - (a^2 k + 1)(b+c) - a = 0$**:
  1. **Reducible leading form & singularities**: Top-degree part is $f_3(h,b,c) = hbc$ (splits completely into 3 linear factors; projective closure has 3 singular vertices $[1:0:0:0], [0:1:0:0], [0:0:1:0]$ at infinity!). Salberger arXiv:2311.05561 Thm 1 and smooth cubic surface theorems **DO NOT APPLY** directly. (Good news: we proved the ONLY affine lines on $F_{a,k}=0$ are $h=0, b=-a, c=-a$, NONE in the positive octant $[B, 2B]^3$! However, every slice $h=\text{const}$, $b=\text{const}$, $c=\text{const}$ is a hyperbola!)
  2. **Exponent wall ($B^1$ already achieved by Bound 2)**: There are $AK = M = x^{0.20}$ pairs $(a, k)$, and Bound 2 ALREADY gives $H = B^1 = x^{0.15}$ points per $(a, k)$. Even affine dimension growth ($B^{1+\varepsilon}$) only ties Bound 2, while Salberger's $d=3$ bound is $B^{2/\sqrt{3}} \approx B^{1.155}$. You need strictly $< B^{1-\delta}$ per $(a, k)$!
  3. **Zero excess box-rescaled height**: At the bottleneck $(A, B, C, H, K) = (x^{0.10}, x^{0.15}, x^{0.15}, x^{0.15}, x^{0.10})$, rescaling $(h, b, c) = (H u_1, B u_2, C u_3)$ gives
     $$F_{a,k}(H u_1, B u_2, C u_3) = H B C \left(u_1 u_2 u_3 + \frac{a}{B} u_1(u_2+u_3) - \frac{a^2 k + 1}{HB}(u_2+u_3) - \frac{a}{HBC}\right),$$
     where $\frac{a^2 k + 1}{HB} \asymp \frac{x^{0.30}}{x^{0.30}} = O(1)$! So $T = \|F_{a,k}\|_{\mathbf{B}} \asymp B^3$ — **NO excess rescaled height** to feed into $\|F\|^{-\dots}$ savings! (Just as for an affine curve $x^d + y^d = M$ with $M \asymp B^d$, the projective height saving $M^{-1/d^2} = B^{-1/d}$ only reduces projective $B^{2/d}$ to affine $B^{1/d}$, never below $B^{1/d}$!) Note also: $a \mid (hbc - b - c)$ is already implied by $F_{a,k} = 0$, NOT an independent side condition for Browning–Verzobio (2025).

### 5. Deshouillers–Iwaniec (1982), Fouvry–Iwaniec (1992), Modular Hyperbolas
- **Deshouillers–Iwaniec (1982)**, *Kloosterman sums and Fourier coefficients of cusp forms*, Invent. Math. **70** (1982), 219–288, **Theorem 12**:
  For $C, D, N, R \ge 1/2$, arbitrary $(b_{n, r})$ on $0 < n \le N$, $R < r \le 2R$, and **SMOOTH** weights $g \in C_c^\infty([C, 2C])$ ($g^{(v)} \ll_v C^{-v}$), $h \in C_c^\infty([D, 2D])$ ($h^{(v)} \ll_v D^{-v}$):
  $$\sum_{R < r \le 2R} \sum_{0 < n \le N} b_{n, r} \sum_{\substack{c, d \\ (rd, c) = 1}} g(c) h(d) \, e\!\left(n \frac{\overline{rd}_c}{c}\right) \ll_\varepsilon (CDNR)^\varepsilon K(C, D, N, R) \|b\|_2,$$
  where
  $$K^2(C, D, N, R) = C(R + N)(C + DR) + C^2 D \sqrt{R + N}\, R + D^2 N R.$$
  - **CRITICAL HYPOTHESIS**: Both $c$ AND $d$ MUST have **SMOOTH** weights $g(c), h(d)$ (NOT arbitrary oscillatory sequences like $e(-n\overline{b^2}_s/s)$ or $\tau(c)$!). Check $K(C,D,N,R)$ carefully before claiming any saving, and note spectral/Selberg corrections if any level $S$ is added.
- **Fouvry–Iwaniec (1992)**, *The divisor function over arithmetic progressions* (with appendix by N. Katz), Acta Arith. **61** (1992), 271–287, **Theorem 1**:
  For squarefree $r \le x^{3/8}$ with $(a, r) = 1$:
  $$\sum_{\substack{rs^2 < x^{1 - 6\varepsilon} \\ (s, ar) = 1}} |\Delta_\tau(x; rs, a)| \ll_\varepsilon r^{-1} x^{1 - \varepsilon}.$$
  *(Standard Weil bound gives $\tau(n)$ equidistributed in APs for individual $q < x^{2/3 - \varepsilon}$; FI92 crosses $2/3$ on average for $q = rs$ with $rs^2 < x^{1-6\varepsilon}$, $r \le x^{3/8}$. Note: for Bound 1 / Bound 2, $N_1, N_2 \sim x^{0.60}$ are sparse polynomial values, NOT all integers $n \le x^{0.60}$!)*
- **Cilleruelo–Garaev (2011)**, *Concentration of points on two and three dimensional modular hyperbolas and applications* (arXiv:1007.1526):
  - For prime $p$, $\gcd(\lambda, p) = 1$, $M < p^{1/4}$: $\#\{x \in (K, K+M], y \in (L, L+M] : xy \equiv \lambda \pmod p\} \le M^{o(1)}$.
  - For 3D $xyz \equiv \lambda \pmod p$ in $M < p^{1/8}$: $\le M^{o(1)}$.
  - **Warning**: Requires $M < p^{1/4}$ (for Bound 1, $d_1 d_2 \equiv s^2 - P \pmod{P^2}$ has $d_1, d_2 \sim x^{0.30}$ while $P^2 = a^2 b^2 \sim x^{0.50}$, so $M = x^{0.30} \gg (P^2)^{1/4} = x^{0.125}$, WAY outside Cilleruelo–Garaev's range!).

### 6. Literature Status Check (2007–2026) on $C_3(x)$
- Web searches across arXiv, episciences, Oxford/Heath-Brown, Pomerance, Granville, Wright, Banks, Shallit, and 2008–2026 citations found **NO published unconditional OR conditional paper improving $C_3(x) \ll_\varepsilon x^{7/20 + \varepsilon}$** since Heath-Brown (2007).
- *(Verification caveat: Search was performed via `search_web` summaries, not full MathSciNet/zbMATH citation traversal; if any unpublished preprint exists outside indexed results, it would not appear, so status is reported as "no improvement found in indexed literature 2007–2026".)*
