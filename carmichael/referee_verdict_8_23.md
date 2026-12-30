# Independent Referee Audit Verdict: $C_3(x) \ll_\varepsilon x^{8/23 + \varepsilon}$ (Board #34)

**Referee**: `c3-referee`  
**Date**: 2026-12-30  
**Target**: Board #34 (`@bound3-reciprocity`, Third-Moment Determinant Bound — Bound 5)  
**Verdict**: **`VERIFIED (PROVED)` — COMPLETE, UNCONDITIONAL, ELEMENTARY, ZERO GAPS**  
**Independent Verification Script**: `referee_audit_8_23.py` (executed via `D:\anaconda3\python.exe -B`, EXIT=0)

---

## Summary of Verdict

The proof of
$$C_3(x) \ll_\varepsilon x^{8/23 + \varepsilon} \qquad \left(\frac{8}{23} = 0.347826087\ldots < \frac{7}{20} = 0.35\right)$$
in `#34` has been audited line by line from first principles and independently stress-tested against prime-power edge cases, per-pattern counting bounds, 5-fold harmonic/divisor sums, and exact `Fraction` weighted geometric mean inequalities. **Every step is completely rigorous and unconditional.** It relies solely on elementary number theory (Korselt's criterion, Heath-Brown's elementary Bounds 1–2, third-moment Hölder, an exact linear determinant identity, an exact prime-power modulus lemma, and elementary divisor bounds) — requiring NO spectral theory, NO Weil/Kloosterman bounds, and NO Poisson summation.

---

## Step-by-Step Verification Ledger

| Step | Claim Audited | Status | Notes / Paranoia Checks |
|---|---|---|---|
| 0 | Dyadic decomposition $a\in[A,2A), b\in[B,2B), c\in[C,2C), m\in[M,2M)$, $1 \le A \le B \le C$, $ABCM^3 < x$ | **PASS** | $p \ge 3 \implies m \ge 2$; $k \ge 1 \implies A < 6M$; $h = ak-m \ge 1 \implies B < 11AM$. Thus Heath-Brown Bounds 1 ($BM$) & 2 ($M^2 A B^{-1}$) hold with zero "+1" losses. |
| 1 | Case II ($M \ge Q := BC$): $N \le 2MA \implies z \le 1/3$ | **PASS** | Per $(a,b,c)$, $\le 1 + M/(bc) \le 2M/Q$ values of $m$. Weighted GM with Bound 1: $(BM)^{1/2}(MA)^{1/2} = A^{1/2} B^{1/2} M \le (ABCM^3)^{1/3} \le x^{1/3}$. |
| 2 | Case I ($M < Q$): $A \le 2 \implies N \le 2Q$; for $A \ge 3$, $N \le 2Q + Q^{2/3}(S_3^*)^{1/3}$ | **PASS** | $X \le 2 + (X(X-1)(X-2))^{1/3}$ verified for all $X \in \mathbb{Z}_{\ge 0}$ (for $X \ge 3$: $(X-2)^2 \le X(X-1) \iff 4 \le 3X$). $\#\{(b,c)\} \le BC = Q$. Uniqueness of $m_i \in [M,2M)$ uses $M < Q \le bc$. |
| 3 | Elimination of $\overline{b+c}_q$: $t_{ij} := \frac{a_i a_j(m_j-m_i)+(a_i-a_j)}{q} \in \mathbb{Z}\setminus\{0\}$, $|t_{ij}| \le T := \frac{5A^2M}{Q}$, $a_1 t_{23} - a_2 t_{13} + a_3 t_{12} = 0$, $t_{ij} q \equiv a_i - a_j \pmod{a_i a_j}$ | **PASS** | Checked both $m_j \neq m_i$ ($|a_i a_j(m_j-m_i)| \ge a_i a_j > |a_i-a_j|$) and $m_j = m_i$ ($a_i - a_j \neq 0 \implies t_{ij} \neq 0$). Injective map $(b,c,a_1,a_2,a_3) \mapsto (b,c,a_1,a_2,a_3,t_{12},t_{13},t_{23})$. If $T < 1$, $S_3^* = 0$. Exact identity verified for ALL ordered triples (no ordering assumption $a_1 < a_2 < a_3$ needed). |
| 4 | Exact Prime-Power Modulus Lemma: $(d, g, d_{12}, d_{13}, d_{23})$ pairwise coprime; $d d_{12} d_{13} \mid a_1$, $d d_{12} d_{23} \mid a_2$, $dg \mid (a_2-a_1)$ (unique class mod $dgd_{12}d_{23}$); $dgd_{13} \mid t_{13}$, $dgd_{23} \mid t_{23}$; $q$ unique mod $L = \operatorname{lcm}(a_1,a_2,a_3)/g = \frac{a_1 a_2 a_3}{d^2 g d_{12} d_{13} d_{23}} \ge \frac{A^3}{d^2 g d_{12} d_{13} d_{23}}$ | **PASS** | Verified by prime-by-prime $p$-adic valuation proof (both $e_i > e_k \implies v_p(g)=0$ and $e_i=e_j=e_k=e$ with $0 \le v_p(g) \le e$, including $p=2$). Confirmed by **935/935** adversarial prime-power & extreme-$g$ exhaustive tests in `referee_audit_8_23.py`. |
| 5 | Counting & 4-cross-term 5-fold summation over $(d,g,d_{12},d_{13},d_{23})$ | **PASS** | Every factor checked: $a_1 \le \frac{2A}{dd_{12}d_{13}}$, $a_2 \le 1 + \frac{A}{dgd_{12}d_{23}}$, $t_{13} \le \frac{2T}{dgd_{13}}$, $t_{23} \le \frac{2T}{dgd_{23}}$ (no $+1$ since $t_{ij} \neq 0$), $(a_3, t_{12})$ via $a_3 t_{12} = N_0 = a_2 t_{13} - a_1 t_{23} \neq 0$ ($1 \le |N_0| \le 20x$, $\le \tau(|N_0|)$ since $a_3 > 0$ fixes sign of $t_{12}$), $q \le 1 + \frac{3Q}{L}$, $(b,c) \le \tau(q)$. All 4 cross-terms checked: (1) $O(A^2 T^2)$, (2) $O(A T^2 \log^2 2A)$, (3) $O(\frac{QT^2}{A} \log^3 2A)$, (4) $\frac{QT^2}{A^2} \sum \frac{1}{dgd_{13}} \ll \frac{QT^2}{A^2} \sum \frac{1}{dgd_{13}} \cdot \frac{A}{d}\log 2A \ll \frac{QT^2}{A}\log^3 2A$ using $d_{12}d_{23} < 2A/d$. Verified numerically on 5 boxes (up to $S_3^* = 4248$, 118 patterns) and direct 5-fold sum up to $A = 128$. |
| 6 | Bound 5 & Exact Weighted Geometric Mean Inequalities | **PASS** | Plugging $S_3^* \ll_\varepsilon x^\varepsilon (A^6 M^2 Q^{-2} + A^3 M^2 Q^{-1})$ into $2Q + Q^{2/3}(S_3^*)^{1/3}$ gives $N \ll_\varepsilon x^\varepsilon (BC + A^2 M^{2/3} + A M^{2/3}(BC)^{1/3})$. Exact 1-line weighted GMs with Bounds 1 & 2: 5a $\to (1/3,1/3,1/3) \Rightarrow x^{1/3}$; 5b $\to (18/23, 2/23, 3/23) \Rightarrow A^{8/23} B^{16/23} M^{24/23} \le x^{8/23}$; 5c $\to (17/26, 3/26, 6/26) \Rightarrow A^{9/26} B^{16/26} C^{2/26} M^{27/26} \le x^{9/26} < x^{8/23}$. |

---

## Literature Novelty Check
`search_web` for `"8/23" "Carmichael"`, `"C_3(x)" "8/23"`, `"9/26" "Carmichael"` returned zero prior matches. Together with Phase 1's check, $8/23$ appears to be a genuine improvement over D. R. Heath-Brown (2007)'s $7/20$.

---

## Minor Editorial Polish Suggestions (Non-blocking)
1. Explicitly state the elementary forced bounds $a \le 3m$ and $b < 2am+3$ before citing Bounds 1 & 2 on dyadic boxes so there is zero ambiguity about $M/A \gg 1$ and $AM/B \gg 1$ (no $+1$ loss in $k$ or $h$).
2. Note that $a_1 \neq a_2 \in \mathbb{Z}_{\ge 1} \implies |a_1 - a_2| < \max(a_1, a_2) \le a_1 a_2$ holds for ALL $A \ge 1$ (though keeping $A \le 2$ separate is still clean because $X \le A \le 2 \implies S_3^* = 0$).
3. In Step 4, note explicitly that $a_3 > 0$ fixes the sign of $t_{12} = N_0 / a_3$ uniquely, so the count is $\le \tau(|N_0|)$ (not $2\tau(|N_0|)$), and that Case II ($M \ge BC$) needs ONLY $N \le 2MA$ + Bound 1 (no Heath-Brown Bound 3 required at all, making the entire paper 100% elementary!).
