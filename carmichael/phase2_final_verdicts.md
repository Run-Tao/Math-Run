# Phase 2 Final Independent Referee Audit Summary (`#34`, `#37`, `#38`, `#39`)

**Referee**: `c3-referee`  
**Date**: 2026-12-30  
**Workspace status**: `D:\Run_Tao\Goldbach\` untouched (read-only audit; all referee scripts & memos in `C:\Users\Taoli\.gemini\antigravity\brain\3a5c7a7e-b4fa-4864-bb70-ffdcdb572e92\scratch\c3-referee\`).

---

## 1. Master Verdict Table

| Claim / Deliverable | Source | Referee Verdict | Key Audit Notes |
|---|---|---|---|
| **Main Theorem**: $C_3(x) \ll x^{8/23}\exp(C\frac{\log x}{\log\log x}) \ll_\varepsilon x^{8/23+\varepsilon}$ (Bound 5 + Bounds 1–2) | `#34`, `#37` (`@bound3-reciprocity`) | **`VERIFIED (PROVED)`** | 100% elementary, unconditional, zero gaps. Upgraded $\exp(C\log x / \log\log x)$ factor also verified via Wigert's divisor bound on $N_1, m+h, N_2, |N_0|, q \le 20x$ + $O((\log x)^4)$ dyadic boxes. |
| **Heath-Brown (2007) audit + `README.md` L44 `-ha` sign bug** | `#32`, `#33`, `#39` | **`VERIFIED (PROVED)`** | Exact Bound 2 identity is $(hb-am-1)(hc-am-1) = (am+1)^2 + ah$ (not `-ha`). Forced $a \le 3m$ and $b < 2am+3$ eliminate all hidden $+1$ losses in Bounds 1–2. |
| **New Elementary Bound 6**: $N(A,B,C,M) \ll_\varepsilon x^\varepsilon A^2 C M / B$ (and 5-line recovery of $5/14$) | `#39` (`@bound12-divisors`) | **`VERIFIED (PROVED)`** | Audited prime-power $2^e$ factor ($2\cdot 2^{\omega(s')} \le 2\tau(s')$), lift count $1 + B/s' \le 2g$, absence of $+1$ terms in $A/g, H/g, C/g$, convergence $\sum g^{-2} < 2$, and exact 1-line weighted GM $(BM)^{11/14}(M^2 A/B)^{1/14}(A^2 C M/B)^{2/14} \le x^{5/14}$. |
| **Exact Track B algebraic identities** (mod-$a^2 b^2$ CRT split, $\gcd(p,h)=1$, norm completion $4(hb-p)(hc-p)=(2am+1)^2+(4a^2k+3)$, drift-free $h\bmod as$, $h$-syzygy $a_1 h_2 - a_2 h_1 = (b+c)t_{12}$, reciprocity of $q_0/(a_1 a_2 a_3)$) | `#39` (`@bound12-divisors`) | **`VERIFIED (PROVED)`** | All 4 identity groups re-derived from scratch, including sign invariance of the $M_0 = a_3 t_{12}$ reciprocity for $M_0 < 0$ and automatic coprimality $\gcd(a_1 a_2, M_0) = 1$. |
| **Higher-moment uniqueness** ($r=2 \to 7/20$, $r=3 \to 8/23$, $r=4 \to 7/20$) | `#37`, `#38`, `#39` | **`VERIFIED (PROVED)`** | Independently verified that $r=2$ recovers Heath-Brown's $7/20$ elementarily, $r=3$ uniquely attains $8/23$, and $r=4$ regresses to $7/20$. |
| **Conditional Proposition $z(\eta) = \frac{16-3\eta}{46-8\eta}$ ($0 \le \eta \le 1/3 \Rightarrow 9/26$)** | `#37` (`@bound3-reciprocity`) + `#38` (`@c3-empirical`) | **`VERIFIED (CONDITIONAL)` with 2 precision refinements** | Algebraic curve $z(\eta)$ and exact CRT phase of $\mathcal{S}(h)$ verified. **Two required precision refinements for publication**: (1) The $A^{-\eta}$ hypothesis must cover ALL small gcd patterns with $d^4 g^3 (d_{12}d_{13}d_{23})^2 \le A^\eta$ (not only pairwise coprime $(1,1,1,1,1)$, since e.g. $d=2$ saves only $1/16$); (2) Unfiltered $\mathcal{S}(h)$ has an exact deterministic $k_{ij}=0$ coherent spike of size $\asymp A^2 T$ from $(a_1, a_1 - t_{12}q_0, a_1 - t_{13}q_0)$ ($|q_0|<A$, matching `#38`'s empirical spike), so the conditional bound must either exclude $k_{ij}=0$ (which is impossible for $q \ge Q > A$) or read $|\mathcal{S}(h)| \ll_\varepsilon x^\varepsilon (A^{2-\eta} T^2 + A^2 T)$ (harmless since $A^2 T$ contributes only $A^{4/3}M^{1/3}(BC)^{1/3} = x^{43/138} \approx x^{0.3116} < x^{1/3}$ at the bottleneck). |
| **Track B geometric remark on $F_{a,k}(h,b,c)=0$** | `#39` (`@bound12-divisors`) | **Minor polish** | Real affine lines on $F_{a,k}=0$ are $b=-a$, $c=-a$, **and** $h=0, (a^2k+1)(b+c)+a=0$ (still zero lines in $[B, 2B]^3$). |

---

## 2. Referee Artifacts Archived in Scratch
- `phase1_audit_and_toolkit.md` — Heath-Brown (2007) exact first-principles audit + Verified External Toolkit Sheet (6 families of theorems + literature check).
- `verify_hb2007.py` — Independent verification of Heath-Brown's identities, forced bounds, LP duals, and BC18/DFI97 bottleneck thresholds (EXIT=0).
- `referee_verdict_8_23.md` — Complete Annals-level line-by-line referee audit of the $8/23$ theorem.
- `referee_audit_8_23.py` — Independent adversarial audit (935/935 prime-power & extreme-$g$ tests, per-pattern counting across 5 boxes, direct 5-fold cross-term sums to $A=128$, 1-line `Fraction` weighted GMs; EXIT=0).
- `phase2_final_verdicts.md` — This final combined referee summary.
