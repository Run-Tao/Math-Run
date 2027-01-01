# Carmichael $C_3(X) \ll_\varepsilon X^{1/3+\varepsilon}$ — Wave 25 Handoff (`2027-01-01 19:59`)

## 1. Remote Status
- `dot/c3-reviewed-20270101` remains at `022cefdb10` (`C3-400`); global unconditional candidate remains `178/525` (`C3-136`). Wave 25 ran 3 pure-offensive tracks on the top 3 open bottlenecks.

## 2. Wave 25 Track 1 — Joint `(a, d, k, k')` Signed Mean on `C3-399`/`C3-400`
- **Direct Divisor-Weyl Bound for $\nu = 0$ (`PROVED-CANDIDATE`)**:
  - Since $C_0(k,k') = (\sqrt{kV}-\sqrt{k'U})^2$ is independent of $d$ at $\nu=0$, Cauchy–Schwarz in $d \sim D_s$ + divisor bound on $|bd - \alpha h| \le D_s/M$ gives $\sum_{d\sim D_s} |\sum_{a\in I_d} w_d(a) e(\Phi_0)| \ll_\varepsilon X^\varepsilon D_s L^{1/2}\max(1,\sqrt{\rho/\sigma})$ (`55/55` Weyl cases `<= 0.8982`, `54/54` divisor-count cases `<= 1.3412`).
  - Saves an extra $L^{-1/4} = T^{-3/4+\delta/2}$ over `C3-399`/`C3-400`, pushing the $\nu=0$ broad-cone ratio from $T^{-9/4-\delta/2}$ to **$T^{-3}$** across all $0\le\delta\le 1/10$ at $C_0 = \rho^{-1/3}$.
- **Structural Barriers for $\nu \ne 0$ & Single-CS Ceiling (`BARRIER`)**:
  - Direct $r=h$ divisor-Weyl hits a curvature wall $T^{1/4 - 11\delta/12 + \gamma/4}$ for $\nu \ne 0$.
  - $\det H_{(k,k')} \equiv 0$ identically; $\det H_{(a,k)} \asymp -p^2 B^2$ is nondegenerate hyperbolic, but $\partial_k^2\Phi \asymp pAB/(\sigma K) \gg K$ kills 2D B-process.
  - **Single-CS Ceiling**: No single Cauchy–Schwarz over any subset of $(a,d,k,k')$ alone can pass ratio **`-5/2`** at balance (target `-5`). Closing the remaining $T^{11/4}$ deficit strictly requires bringing $(U,V)$ (and/or $p,\nu$) inside the joint average.

## 3. Wave 25 Track 2 — Breaking `C3-383`'s Residual $T^{1/3}$ Window via Bilinear $n = v_1 v_2$
- **Exact Simultaneous 4-Comb B-Process Reduction (`PROVED-CANDIDATE` reduction / `OPEN` Diophantine bound)**:
  - Applying exact B-process simultaneously to $F_m, \overline{F_m}, S_{v_2}, \overline{S_{v'_2}}$ eliminates all square roots and linear $\tau$ terms and breaks 1D $\gamma$-circularity completely:
    $$I_{\rm mix} \ll_\varepsilon \frac{A^2}{y^2} E_\delta(\mathcal{U}, \mathcal{R}) + O(T^{-100}), \qquad \delta = \frac{T^\varepsilon}{A y^3},$$
    with $\mathcal{U} = \{(u-\theta)^{-1} : u\sim y\}$ and $\mathcal{R} = \{v/r : v\sim y, r\sim y^2\}$ (`SymPy` exact; small-$y\le 10$ numerics consistent with $y^4$ diag + $y^3$ off-diag).
  - **Immediate Gain**: Cauchy–Schwarz on $E_\delta(\mathcal{U}, \mathcal{R})$ reproduces exact Hölder ($T^{17/2}$) at balance AND **strictly beats Hölder for every intermediate $y \in (T^{2/3}, T)$** (e.g., $T^{97/12} < T^{101/12}$ at $N=T^4, y=T^{5/6}$).
  - **Target**: Off-diagonal heuristic is $T^7$ ($T^1$ below diagonal!). Any unconditional $E_\delta(\mathcal{U}, \mathcal{R}) \ll y^{9/2-\eta}$ breaks `C3-383` at balance; $y^{4+\varepsilon}$ closes the entire $T^{1/3}$ gap.
- **Confirmed Dead Ends (`BARRIER`)**: Factor-outer CS `|S_prod|^2 <= K sum |S_{v_2}|^2` hits $T^9$; $u_1$-Gauss reciprocity hits $|\alpha|^{1/2}y$; $v_1$-B-process converges algebraically to the exact same $E_\delta(\mathcal{U}, \mathcal{R})$ inequality.

## 4. Wave 25 Track 3 — All-Coprime Short-Product Fourth Moment ($D = E = 1$)
- **Naive Dispersion / CS across $(q_1,q_3)\mid(q_2,q_4)$ (`BARRIER`)**: Hard diagonal floor $T^{11/2}$–$T^6$ (above target $T^{16/3}$); pointwise vdC on $K_1(x,x')$ gives $T^{7/6}$, losing $T^{1/2}$ vs spike density $Q/K^2 = T^{2/3}$.
- **Exact Symmetric 4-Factor CRT Bilinear Kloosterman Reduction (`PROVED-CANDIDATE` identity / `OPEN` simultaneous saving)**:
  - For pairwise coprime $q_1,q_2,q_3,q_4 \sim Q = TK$, $A = q_1 q_2 q_3 q_4 \alpha \in [-T^2, T^2]\setminus\{0\}$, the combined $(b_1, b_2)$ Poisson phase reduces *exactly* to:
    $$e\!\left(\frac{A \widetilde{M}_{12} \overline{q_3 q_4}}{q_1 q_2}\right), \qquad \widetilde{M}_{12} \equiv m_1 \pmod{q_1},\quad \widetilde{M}_{12} \equiv -m_2 \pmod{q_2}$$
    (verified on all test quads; naive non-CRT lift $m_1 q_2 - m_2 q_1$ fails).
  - The bilinear box $Q^2 = T^{8/3}$ **matches the modulus $q_1 q_2 = T^{8/3}$ identically**, and the exact remaining $T^1$ gap from the exact resonance count $Q^5/K = T^{19/3}$ to target $T^{16/3}$ factors cleanly as $Q^{1/2}\cdot K = T^{2/3}\cdot T^{1/3} = T^1$.
