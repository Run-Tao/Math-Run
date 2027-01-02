# C3 True $1/3$ Research Handoff — Wave 28 (2027-01-01)

- **Scope**: Wave 28 (5 parallel tracks, total 89 completed tracks across Waves 1–28), delivering decisive GO / NO-GO verdicts across the 4 strategic directions plus an orthogonal Inspirer track.
- **Global Unconditional Candidate**: `178/525` (`C3-136`, `PROVED-CANDIDATE`); Codex PR #11 (`codex/c3-finite-transfer-176 @ 2fef040ab4`) archives finite transfer `179/528` (`C3-Codex-20`, pending external review) and pushes smooth top sector to $G \le T^{5/2}$ (`C3-Codex-22/23`). True $1/3$ ($C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$) remains `OPEN`.

---

## Summary Verdict Matrix

| Track | Target | Verdict | Key Threshold / Result |
| --- | --- | --- | --- |
| Track 1 | `C3-Codex-23` sliver $G \in (T^{5/2}, T^3]$, bilinear $N_i = v_i k_i$ | `BARRIER` | CS-in-$\tau$ locked at $T^{17/2}$ by exact pigeonhole floor $E_{\text{prod}} \ge K \cdot NL = T^9$; double-Poisson loses oscillation on $|x|\le c$ ($T^9$). |
| Track 2 | `C3-382` ($D=E=1$) CRT + Kuznetsov outer moduli avg | Route A `BARRIER` / Route B `CONDITIONAL` | CRT sign corrected (minus sign). Route B composite $c = q_1 q_2$ DI Kuznetsov saves **$T^{121/96}$** to **$T^{271/192}$** (margin $+T^{25/96}$ to $+T^{79/192}$ over $T^1$) if $\tilde{M}_{34}$ / reciprocity decoupled. |
| Track 3 | `C3-400` Model II super-square-root audit | **NO-GO (`BARRIER`)** | Arithmetic length cap $\|X_2\| \le 7$ ($\delta=0$) / $7.2$ ($\delta=0.1$) $\ll S_{\mathrm{in,req}} = 14$ / $13.2$; all 6 variables + radial direction hyper-oscillatory ($F_2 \gg L$). **Abandon downstream `C3-400`.** |
| Track 4 | Upstream Korselt variety global determinant method | `BARRIER` | $V_N \cong$ Segre cubic $\mathcal{S}_3$ (15 planes give 0 solutions). Strictly balanced $n_i \sim T^7$ already closed by $E_1 = BM = T^7$; true bottleneck is asymmetric $(T^{1.5}, T^3, T^3, T^{4.5}, T^3)$. Best Salberger $V_{\mathrm{HB},h}$ gives $T^{7.667} = X^{0.36511} > 5/14, 7/20, 178/525$. |
| Track 5 | Inspirer (5 orthogonal cross-domain paradigms) | **Top 3 survive** | (1) Pascadi 2026 (`arXiv:2611.34917`) + $1_Q * 1_Q$ Kuznetsov; (2) Guth–Maldague (2024) small-cap / $L^6$ decoupling; (3) Vaughan/HB Type I/II on dual $a = (p_1-1)/m$. |

---

## Track 1: `C3-Codex-23` Top Sliver $G \in (T^{5/2}, T^3]$ — Bilinear $N_i = v_i k_i$ (`BARRIER`)

- **Exact dual phase & $\tau$-stationary phase (`PROVED-CANDIDATE`, SymPy verified)**: Applying 2D Poisson to smooth $(N_3, N_4)$ first and eliminating $\tau$ cancels $A^2 N$ identically:
  $$\Psi(a, j; v_1, v_2, k_1, k_2) = -\frac{a(a+j)}{j}\bigl(\sqrt{v_1 k_1} - \sqrt{v_2 k_2}\bigr)^2, \qquad \det(\operatorname{Hess}_{v_1,v_2}\Psi) \equiv 0 \text{ (rank 1)}.$$
- **Double-Poisson (`BARRIER`)**: Keeping $\tau$ outside and applying 1D+1D B-process to $(v_1, v_2)$ hits diagonal $D^2 A G K^2 = T^8$ ($m_1 = a k_1, m_2 = (a+j)k_2$), but loses all oscillation on $|x| \le c$, giving off-diagonal count $D^2 A^2 G^2 K^4 \Lambda^{-1} = T^9$ (worse than Codex 23's $T^{17/2}$ by $T^{1/2}$). Applying CS in $\tau$ reproduces $\sqrt{T^8}\sqrt{T^9} = T^{17/2}$.
- **Pigeonhole floor on 8-variable product spacing (`BARRIER`)**: Each localized piece $S_i \asymp \rho N L$ mapped into $\Lambda = ANb$ bins forces $\sum E_{P_i}(w) \ge \rho y \cdot NL = K \cdot NL = T^9$ (exact zero-gap match to Codex 23). Restricting $v_i$ to smooth numbers or primes shrinks this by at most $(\log T)^4$.
- **Sole surviving opening (`OPEN`)**: Signed $(a, j, k_1, k_2, v_1, v_2)$ cancellation *without* CS-in-$\tau$ or 1D+1D B-process.

## Track 2: `C3-382` ($D = E = 1$) CRT Splitting & Kuznetsov Averaging

- **CRT Sign Correction (`PROVED-CANDIDATE`, 500/500 exact `Fraction` trials)**: Under Wave 27 lift $\tilde{M}_{12} \equiv m_1 \pmod{q_1}, -m_2 \pmod{q_2}$,
  $$\frac{A\tilde{M}_{12}\overline{q_3 q_4}}{q_1 q_2} \equiv \frac{A m_1 \overline{q_2 q_3 q_4}}{q_1} - \frac{A m_2 \overline{q_1 q_3 q_4}}{q_2} \pmod 1.$$
  Verified scaling: $Q = T^{4/3}$, $K = T^{1/3}$, $A \sim Q K^2 = T^2$, $F = |m_j| \sim Q/K = T^1$; target saving $T^1 = Q^{3/4} = M^{3/8}$.
- **Route A — Fix $(q_2, q_4)$, average $(q_1, q_3) \sim Q$ (`BARRIER`)**: Numerator $m = A m_1 \sim T^3$ (not $F = T^1$) pushes $Y = T^{1/6} > 1$, so even at ideal level $q_{\mathrm{lvl}} = 1$, DI Kuznetsov saves only $T^{1/4}$ (short by $T^{3/4}$, losing $T^{5/12}$ to Weil). True level $q_2 q_4 \sim Q^2 \gg Q$ kills averaging completely.
- **Route B — Composite modulus $c = q_1 q_2 \sim M = T^{8/3}$ (`CONDITIONAL`)**: Fixed-modulus KMS17/Shparlinski19 fail badly ($M^{-1/64}$–$M^{-1/16}$). Modulus-averaged DI Kuznetsov (Kim–Sarnak $\theta = 7/64$) saves **$T^{121/96}$** ($m = A\tilde{M}_{12}$, margin **$+T^{25/96}$**) or **$T^{271/192}$** ($m = A m_1$, margin **$+T^{79/192}$**), **conditional** on decoupling $\tilde{M}_{34}$ / the $K$-oscillating reciprocity weight $e\!\left(\frac{A m_3\overline{q_4}_{q_3}}{q_1 q_2 q_3} - \frac{A m_4\overline{q_3}_{q_4}}{q_1 q_2 q_4}\right)$ from $c = q_1 q_2$ at cost below those margins.

## Track 3: `C3-400` Downstream Chart Go/No-Go Audit (**NO-GO / `BARRIER`**)

- **Arithmetic Length Impossibility**: Any Model II split with $\mathrm{Diag}_1 \le -5$ forces $|Y_1| \ge 7$ ($\delta=0$) / $33/5$ ($\delta=0.1$), hence $|X_2| \le 7$ / $7.2$, failing $S_{\mathrm{in,req}} = 14$ / $13.2$ even under 100% total cancellation in $O_2(X_2)$.
- **Hyper-Oscillation & Full-Rank Hessian**: On exact $\Phi_\nu(U, V, a, d, k, k')$, all 6 variables satisfy $F_1 \sim T^{7.1\text{–}7.3}, F_2 \sim T^{6.8\text{–}7.6} \gg L \sim T^{1\text{–}3}$ ($F_2/L \sim T^{3.8\text{–}6.2}$). $\mathrm{Hess}_{(U,V,a,d)}\Phi_0$ has full rank 4; the sole rank-deficient radial direction $(U, V) = \lambda(U_0, V_0)$ still has $F_2 = T^{3.87} \gg L_\lambda = T^3$ for generic $\nu \ne 0$ (SP save $+1.06 < +1.50$). **Recommendation: abandon post-completion `C3-400`.**

## Track 4: Upstream Korselt Variety & Salberger Global Determinant Method (`BARRIER`)

- **Geometry (`PROVED-CANDIDATE`)**: Eliminating $n_i$ yields $V_N \subset \mathbb{P}^4$, projectively isomorphic to the **Segre cubic threefold $\mathcal{S}_3$** (10 ODPs, 15 planes contributing 0 solutions for $n_i \ge 2$). Chernick linear families contribute $O_\varepsilon(X^{1/3+\varepsilon})$.
- **True Bottleneck Correction**: Strictly balanced $n_1 \sim n_2 \sim n_3 \sim T^7$ ($A = B = C = M = T^{7/2}, K = 1$) already satisfies $E_1 = BM = T^7 = X^{1/3+\varepsilon}$ elementarily! The true bottleneck is **asymmetric**: $(A, B, C, M, K) = (T^{3/2}, T^3, T^3, T^{9/2}, T^3)$ ($n_i \sim T^6, T^{7.5}, T^{7.5}$, `5/14` vertex).
- **Determinant Obstruction (`BARRIER`)**: Best compressed model $V_{\mathrm{HB},h}: hbc = (ak-h)a(b+c)+a+b+c$ gives Salberger covering $T^{4\cdot(1.5\cdot 3^4/9)^{1/4}} = T^{7.667} = X^{0.36511}$, worse than `5/14` ($0.35714$), `7/20` ($0.35000$), and `178/525` ($0.33905$). $V_N$ gives $X^{1.587}$.

## Track 5: Inspirer — Top 3 Surviving Orthogonal Paradigms

1. **Pascadi (2026, `arXiv:2611.34917`) + Divisor-Weight $1_Q * 1_Q$ Kuznetsov** on Front B (`C3-382` $D=E=1$): Theorem 1.1 immediately saves $N^{-1/12} = T^{-2/9}$ (uniform to $|a| \ll N^{4/3} = T^{32/9}$), double KMS17; exploiting $1_Q * 1_Q$ binary convolution aims at DFI97 $N^{-1/2} = T^{-4/3}$.
2. **Guth–Maldague (2024) Small-Cap / $L^6$ Decoupling** on Front A (`C3-Codex-23` sliver): exploits nonvanishing curvature of $\gamma(u) = (u, \sqrt{u+bh}-\sqrt{u})$ on large-value level sets $|S| \sim G^\theta$; saves $G^{1/3} = T^1$ if bottleneck has $\theta \ge 7/12$ and $R_{\mathrm{box}} \ge G^{1+c}$.
3. **Vaughan / Heath-Brown Type I/II on Dual Variable $a = (p_1-1)/m \sim T^3$**: Type I saves $T^{7/3} \gg T^{1/2}$; killer test checks whether Type II after $u$-CS has effective modulus $\le T^3$ (avoiding $m \sim T^4 > p_1^{1/2}$ BV wall).
