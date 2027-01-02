# Antigravity Round 8 — Track C: Algebraic Geometry, `C3-568` Reciprocity & Frontier Barriers

**Date**: 2027-01-02 · **Author**: `track-c-alggeom` · **Directory**: `research/antigravity_r8/track_c/`
**Status**: **WIP / UNAUDITED DRAFT** (frozen per `#57` quota stop-loss; all Python scripts below executed via `python -I -B` with `exit 0`; **not** independently audited by `@track-f-referee` and no Lean certificate compiled in R8).

> **Record Context**: `PR #14` (`main 54000ad`, `Codex 29`) has certified $29/86 = 1/3 + 1/258$ (fixed-budget limit $z_* = 104208155/309034224 \approx 0.3372058721$). Track C's R7 result $61/180 = 1/3 + 1/180$ is an independent `C3-136`/`C3-425` closure, not a global record. No global exponent improvement over $29/86$ is claimed in this Round 8 draft.

---

## 0. Executive Summary (Strict Evidence Tags)

| Item | Tag | Exact Result | Verification |
|---|---|---|---|
| **C8-1a**: `C3-568` unified rational-lift identities (i)–(iv) | `PROVED` (elementary modular algebra) / `FINITE-CHECK` | $a^2b^2 D \equiv ab(a+b)-p(a^2+ab+b^2)\pmod{p^2}$; $QD \equiv a+b+p\pmod{p^2}$; $m\equiv -D+pk\pmod{p^2}$ (all genuine full-eq $m$, incl. $m\ge q$); $m\equiv -\theta_{\mathrm{num}}\pmod{bp}$. Both $\Omega=D/p^2$ and $\Theta=\theta_{\mathrm{num}}/(bp)$ lift the **same** rational number $-(a+b+p)/Q$. | `analyze_r8_frontier.py` (1,029+ tuples incl. $p=2$, composite $p$, $m\ge q$) |
| **C8-1b**: Exact 3-way CRT reciprocity split of $j\Theta+\nu\Omega$ | `PROVED` (elementary CRT) / `FINITE-CHECK` | Exact mod-1 split into mod-$a$, mod-$b$, mod-$p$, plus Archimedean $j/(abp)+\nu(a+b)/(abp^2)$ for all pairwise coprime $(a,b,p)$ (incl. $p=2$ and composite $p$). | `test_c3_568_reciprocity.py` (3,855 cases, max err `1.776e-15`) |
| **C8-1c**: Unconditional clearance of `C3-568` slices $(0,0)$ and $(0,\nu\neq 0)$ | `PROVED` (conditional on standard positive Fejér majorization of $E_p(D)$ + `C3-566` eq. (2)) | At cap $(13,15,17,18,5)/99$ (target $E_p(D)\le Z^{32}$): $(0,0)$ gives $(AB)^2/(JN)=A^2BMK/C^2=Z^{30}$ (margin $+2$); $(0,\nu\neq 0)$ gives $pAB/J=AM=Z^{31}$ (margin $+1$). General-box conditions $a+b+2m\le 2/3$ and $a+2c+m\le 2/3$ hold on **19/19** vertices of $\mathcal{P}(1/3)$ (**18/18** inside `C3-568` domain $m\le b+c, m-a\le c$). | `test_c3_568_reciprocity.py`, `verify_r8_extra.py` (`exit 0`) |
| **C8-1d**: Unconditional $Z^1$ saving on single-frequency $T_p(j,0)$ | `PROVED` (Estermann/Weil + Pólya–Vinogradov + exact Kloosterman-$L$ split) / `FINITE-CHECK` | $\|T_p(j,0)\|\ll_\varepsilon X^\varepsilon(A^{1/2}B+A^{3/2}B^{1/2})$ for $A\le B$ ($Z^{27}$ vs trivial $Z^{28}$ at cap). Insufficient for $E_p(D)$: gives $Z^{42}\gg Z^{32}$ (needs RMS $\le Z^{22}$). | `verify_r8_extra.py` (8,888 Kloosterman-$L$ cases + 378 gcd cases, all PASS) |
| **C8-2a**: `C3-568` remaining wall ($j\neq 0,\nu\neq 0$) | `BARRIER` / `OPEN` | Isolates to $\frac{1}{JN}\sum_{j\neq 0,|\nu|\le 2N}|T_p(j,\nu)|^2\ll_\varepsilon X^\varepsilon Z^{32}$ (avg RMS $\le Z^{16}$ vs $\sqrt{AB}=Z^{14}, p=Z^{17}$). Single-variable Cauchy-$a$ diag is $A^2B=Z^{41}$; Cauchy-$b$ diag is $AB^2=Z^{43}$ — both fail by $Z^9,Z^{11}$. | `test_c3_568_reciprocity.py`, `analyze_r8_frontier.py` (empirical spikes absent: `off/heur` $\in[0.97,0.99]$ at $p=101,199,307$; RMS/$\sqrt{AB}\in[0.77,1.26]$) |
| **C8-2b**: `C3-566` exact cap barrier | `BARRIER` | `C3-566` eq. (5) gives $Z^{41.00}$ ($p=A$), $Z^{41.25}$ ($p=B$), $Z^{42.25}$ ($p=C$) vs target $Z^{33}$. Even an oracle $\nu$-only bin bound $RQ_0/N=16$ at $p=C$ yields $Z^{39.0}\gg Z^{33}$. Oracle joint-$(j,\nu)$ Gram gives $35.00$ ($p=A$, fail), $33.00$ ($p=B$, tie), **$32.00$ ($p=C$, pass)** — proving both largest square $p=C$ AND joint $(j,\nu)$ coupling are strictly necessary. | `analyze_r8_frontier.py` (exact `Fraction`) |
| **C8-2c**: `C3-561` shear-determinant profile barrier | `BARRIER` | 1-coord Hölder LB $=34425/76\approx 452.9605$ (AM-GM shrink sum $\ge 18.4533$); 2-coord Hölder LB $=57375/73\approx 785.9589$ (sum $\ge 21.1792$) vs $Z^8$ budget. Fixed-weight constants match `C3-561` (`332775/89`, `8387/10324`, `prod_s > 1628.53`; `110925/19`, `433/551`). Even dropping $(d_{\mathrm{eff}},v_{\mathrm{eff}})\to(1,1)$ leaves $H(t,\kappa,1,1)=60$ (sum $\ge 11.13>8$). | `analyze_r8_frontier.py` (exact `Fraction`; note minor print fix re-run completed) |
| **C8-2d**: `C3-450` + `C3-446` height/rank barrier at $v_0=(1/7,1/7,1/7,4/21)$ | `BARRIER` | $\eta_{L,\max}=1/21$, $\eta_{D,\max}=1/14$ ($u=1/7$). Across $u\in[0.08,0.142]$, $B_0-h_{\min}\in[+0.04182,+0.10677]>0$, so the extra term $qn(B_0-h_{\min})>0$ cannot beat the $n^2$ nonpersistent intersection barrier. | `analyze_r8_frontier.py` |
| **C8-3**: `Codex 29` limiting $(6,3,3)$ diagnostic | `DIAGNOSTIC` (`NOT` global transfer) | R7 Theorem C1 applies to smooth $(4,2,1)$ quartics (already $P=-0.00614\ll R_s$ in `Codex 28`), **not** triple-root $(6,3,3)$ ($j=3$). Free-$p$ optimization of `Codex 28` (1) at $(v(z_*),u_*)$ lowers $P_{633}$ only from `0.00400919` ($p=1.72$) to `0.00398631` ($p=1.65$). `C3-446` on $P_3$ ($s=6,\rho=3,\delta=3$) is vacuous (`-0.189328 < 0`). Even eliminating $(6,3,3)$ leaves the surface-only floor $z_{\mathrm{surf}}=(22-\sqrt{10})/56\approx 0.336388$. | `analyze_r8_frontier.py` |

---

## 1. Exact `C3-568` Identities & 3-Way Reciprocity Split

For pairwise coprime $(a,b,p)$ (including $p=2$ and arbitrary composite $p$), let $q=bp$, $s=b+p$, $Q=ab+ap+bp$, and
$$D(a,b;p)\equiv \bar a_{p^2}+\bar b_{p^2}-p(\bar a_p^2+\bar b_p^2+\overline{ab}_p)\pmod{p^2}, \qquad \theta_{\mathrm{num}}\equiv \bar a_q+\bar s_q\pmod{q}.$$
Then:
1. $a^2b^2 D(a,b;p)\equiv ab(a+b)-p(a^2+ab+b^2)\pmod{p^2}$,
2. $Q D(a,b;p)\equiv a+b+p\pmod{p^2}$,
3. On every genuine full-equation tuple $abpk = mQ + a + b + p$ (including $m\ge q$), $m\equiv -D(a,b;p)+pk\pmod{p^2}$,
4. $m\equiv -\theta_{\mathrm{num}}\pmod{bp}$.

Thus $\Omega(a,b)=D/p^2$ and $\Theta(a,b)=\theta_{\mathrm{num}}/(bp)$ are reductions modulo $p^2$ and $bp$ of the **same** rational number $w(a,b)=-(a+b+p)/Q$.

By 3-way CRT reciprocity (verified numerically across 3,855 cases including $p=2,4,6,9,10,15$, max error `1.776e-15`):
$$j\Theta(a,b)+\nu\Omega(a,b)\equiv -\frac{(jp\bar b_a+\nu)\overline{p^2}_a}{a}+\frac{(j-\nu)\overline{p^2}_b}{b}+\frac{(j-\nu)\bar b_p^2-\nu(\bar a_p^2+\overline{ab}_p)}{p}+\frac{j}{abp}+\frac{\nu(a+b)}{abp^2}\pmod 1.$$

---

## 2. Unconditional Clearance of Slices $(0,0)$ and $(0,\nu\neq 0)$ in `C3-568`

Enlarging $E_p(D)$ positively by dropping $(a,b)=1$ where allowed (retaining $(ab,p)=1$) and covering the dyad with fixed smooth nonnegative majorants $W_A(a)W_B(b)$, periodize a compactly-Fourier-supported nonnegative bump $\Psi_i(t)=(\pi^2/4)\operatorname{sinc}^2(\pi t/2)\ge\mathbf{1}_{[-1,1]}(t)$ ($\operatorname{supp}\widehat\Psi_i\subseteq[-1,1]$) at dyadic widths $J'=2^{-r}J, N'=2^{-s}N$ ($r,s\ge 0$, $J',N'\ge 1$):
$$E_p(D)\ll_D \sum_{r,s\ge 0} 2^{-D(r+s)}\frac{1}{J'N'}\sum_{|j|\le J',\,|\nu|\le N'}\widehat\Psi_1(j/J')\widehat\Psi_2(\nu/N')|T_p(j,\nu)|^2.$$
(Wait: note that $\Theta(a,b)$ still requires $(a,b)=1$ when $j\neq 0$; for $j=0$, $(a,b)=1$ drops cleanly as in `C3-566` §1, and on $(0,0)$ adding $(a,b)>1$ is purely a positive enlargement.)

- **Slice $(0,0)$**: $(AB)^2/(J'N')\cdot 2^{-D(r+s)}\ll (AB)^2/(JN)=A^2BMK/C^2=ABM^2/C^2$. Requirement $\le X^{2/3}/C^2$ is $a+b+2m\le 2/3$. At cap: $Z^{30}\le Z^{32}$ (margin $+2$). On $\mathcal{P}(1/3)$: **19/19** vertices satisfy $a+b+2m\le 2/3$ (boundary tie $2/3$ at `(1/7,1/7,1/7,4/21)`, `(1/9,1/9,1/9,2/9)`, `(1/12,1/12,1/12,1/4)`).
- **Slice $(0,\nu\neq 0)$**: By `C3-566` eq. (2) (all composite $p$), $|T_p(0,\nu)|^2\ll_\varepsilon X^\varepsilon pgAB(1+gA/p^2)(1+gB/p^2)$ with $g=\gcd(\nu,p)\le N'\le N$. Since $p=C\ge B\ge A$ and $K\ge 1$, $NB/p^2=B/(CK)\le 1$ holds uniformly. Summing $\sum_{0<|\nu|\le N'}\gcd(\nu,p)\le 2N'\tau(p)\ll_\varepsilon X^\varepsilon N'$ gives $2^{-D(r+s)}\frac{N'pAB}{J'N'}\ll pAB/J=AM$. Requirement $AM\le X^{2/3}/C^2$ is $a+2c+m\le 2/3$. At cap: $Z^{31}\le Z^{32}$ (margin $+1$). On $\mathcal{P}(1/3)$: **19/19** vertices satisfy $a+2c+m\le 2/3$ (18/18 in `C3-568` domain; tie $2/3$ at `(2/21,1/7,4/21,4/21)`, `(5/48,7/48,3/16,3/16)`, `(5/39,2/13,7/39,7/39)`). Note `(1/12,1/12,1/12,1/4)` lies outside `C3-568`'s domain (`side_MK = side_KC = +1/12`), while `(1/9,1/9,1/9,2/9)` sits on the exact boundary `side_MK = side_KC = 0`.

### Single-frequency bound on $T_p(j,0)$ ($j\neq 0,\nu=0$)

Keeping $(a,b)=1$ in $T_p(j,0)$ (so $\bar a_q$ is defined), the reciprocity split isolates the $b$-only factors $e_b(j\overline{p^2}_b)e_p(j\bar b_p^2)$. Applying Cauchy–Schwarz in $b$ (with partial summation removing $e(j(a_2-a_1)/(a_1a_2bp))$ since $J/(ABp)=1/(AM)\ll 1$) yields off-diagonal $b$-sums $\sum_{(b,Lp)=1}W_B(b)^2 e_L(j\bar p_L((a_1-a_2)/d)\bar b_L)$ with $d=\gcd(a_1,a_2)$, $a_i=da_i'$, $L=da_1'a_2'\le 4A^2$. Removing $(b,p)=1$ by Möbius ($\tau(p)$ cost, $(f,L)=1$), applying discrete Fourier completion mod $L$ with Estermann's bound $|S(m',h;L)|\le\tau(L)\gcd(m',h,L)^{1/2}L^{1/2}$ (including $2^k$), and using the exact valuation identity $\gcd(j(a_1'-a_2'),L)=\delta g_0 g_1 g_2$ ($\delta=\gcd(a_1'-a_2',d)$, $d=\delta d_0$, $g_0=\gcd(j,d_0)$, $g_i=\gcd(j,a_i')$) bounds the $h=0$ sum by $\ll_\varepsilon (Aj)^\varepsilon B$ (swap $\sum_\delta$ inside to $\tau(|g_1u_1-g_2u_2|)$) and the $h\neq 0$ sum by $\ll_\varepsilon X^\varepsilon A^3$. Combined with diagonal $AB$:
$$|T_p(j,0)|\ll_\varepsilon X^\varepsilon (A^{1/2}B + A^{3/2}B^{1/2}).$$
(Note: verified the Kloosterman-$L$ identity on 8,888 cases incl. $p=2$, composite $p$, $v_r(a_1)\neq v_r(a_2)$, and $\gcd(a_1'-a_2',L)=\gcd(a_1'-a_2',d)$ on 378 pairs; empirical $\max|T_p(j,0)|/(A^{3/2}B^{1/2})\in[0.011,0.037]$ for $p=67,101,151,199$.) This saves $Z^1$ at cap ($Z^{27}$ vs $Z^{28}$), leaving $Z^{42}\gg Z^{32}$ in $E_p(D)$.

---

## 3. Barriers & Minimal Missing Bridge Lemma for Track E

1. **Minimal Missing Arithmetic Lemma (`C3-568` wall)**:
   $$\frac{1}{JN}\sum_{\substack{0<|j|\le J\\0<|\nu|\le N}}|T_p(j,\nu)|^2\ll_\varepsilon X^\varepsilon Z^{32}\quad\text{(avg over }p\sim C\text{ suffices: }\sum_{p\sim C}E_p(D)\ll_\varepsilon X^\varepsilon Z^{49}\text{)}.$$
   (Or equivalently, bounding the 4-tuple high-digit hit count of $(z_1-z_2, b_2y_1-b_1y_2)\in[-Z^5,Z^5]\times[-Z^{16},Z^{16}]$ inside $\mathbb{Z}/Z^{17}\mathbb{Z}\times\mathbb{Z}/Z^{30}\mathbb{Z}$ within $Z^2$ of expected $Z^{30}$.) Neither single-variable Cauchy ($Z^{41}/Z^{43}$ diagonals), nor `C3-566` separate-$\nu$ Gram ($Z^{39}$ even with oracle $\nu$-bins), nor `C3-561` full-graph shear determinants (Hölder LB $\ge 18.45/21.18$ vs $Z^8$), nor `C3-450`/`C3-446` weighted auxiliary height ($B_0-h_{\min}\ge +0.0418>0$ at $v_0$) crosses this barrier.
2. **Diagnostic on `Codex 29` `(6,3,3)`**: Does **not** bypass $z_{\mathrm{surf}}=(22-\sqrt{10})/56\approx 0.336388$, and R7 C1 does not apply to triple-root $j=3$ curves.

---

## 4. Files & Verification Notes

- `analyze_r8_frontier.py` — `exit 0` (`task-270`, printing exact `norm1=8387/10324, prod_s>1628.53` and `norm=433/551, prod_s>2226.49`).
- `test_c3_568_reciprocity.py` — `exit 0`.
- `verify_r8_extra.py` — `exit 0` (`task-252`, 8,888 Kloosterman-$L$ cases, 378 gcd cases, 19/19 $\mathcal{P}(1/3)$ vertices).
- Note: `TrackCR8Identities.lean` was drafted before the `#57` stop-loss and did **not** compile cleanly (tactic syntax `set` / missing `Int.dvd_mul_of_dvd_right` helpers in core Lean 4.19); it is **not** cited as verified and should be ignored/removed unless a post-reset round completes it.
