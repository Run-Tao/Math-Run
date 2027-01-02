# Baseline Verification & Adversarial Audit: C3-Codex-24, 25, 26 (+ 179/528 Certificate)

- **Auditor**: `referee` (Independent Hostile Mathematical Auditor & Reproducibility Officer)
- **Date**: 2027-01-02
- **Scope**:
  - `carmichael\research\codex\HANDOFF_C3_20270102.md`
  - `C3-Codex-24-mutual-gcd-period.md` (`check_mutual_gcd_period.py`)
  - `C3-Codex-25-wave54-weighted-tail.md` (`check_wave54_tail.py`)
  - `C3-Codex-26-low-gcd-transfer.md` (`check_low_gcd_transfer.py`)
  - `C3NoLattice176Certificate.py` & `check_176_transfer.py`
- **Overall Verdict**: **GREEN / PASS** on all stated claims and reductions (no defects found in Codex 24–26 or the 179/528 finite certificate).

---

## 1. Independent Script Reproduction (`python -I -B`)

All five baseline scripts were re-executed from `carmichael\research\codex` with `python -I -B`. Every script exited with code `0` and matched the recorded verification receipts (`24/25/26/20-verification.txt`) verbatim:

| Script | Exit | Key Output Matched |
|---|---|---|
| `check_mutual_gcd_period.py` | `0` | `Exact solutions / unordered pairs / triples: 13008 12212 9572`; `Pairs with e > 1: 1150`; `Relaxed failure: (5, 7, 2, 14, 4, 23)` |
| `check_wave54_tail.py` | `0` | `HB / restricted HB / v78: 13/30 69/160 23/51`; `Triples / gcd(a,s)>1 / far at H=7 / m in (0,q/2): 6859 3135 4894 474` |
| `check_low_gcd_transfer.py` | `0` | `Dual identities, witness, three benchmark boxes and 101 ray checks: OK`; `Finite neighbor-set checks: 399` |
| `C3NoLattice176Certificate.py` | `0` | `GLOBAL z=179/528`, `PEAK=6203609845607873519/18299531250000000000`, `COUNTS=[8, 5, 10, 11, 8, 5, 10, 11]`, `oldmin=3/176`, `newmin=111/11000000` |
| `check_176_transfer.py` | `0` | `Matched budgets: 68 minimum margin: 111/11000000`, `Slack to 179/528: 208513767126481/18299531250000000000` |

Independent adversarial test script written and executed at `carmichael\review\antigravity_r6\audit_codex24_26.py` (`EXIT=0`).

---

## 2. Line-by-Line Hostile Audit & Edge-Case Findings

### 2.1 C3-Codex-24 (`PASS` — `PROVED` on stated sector)
- **Full congruences & extra period**: Verified $mq \equiv -s \pmod a$ forces $(a, m) = (a, s)$ and $r_{ij} \mid m_j - m_i$ even when $(r_{ij}, s) = 1$, lifting the modulus of $q t_{ij} \equiv a_i - a_j$ to $a_i a_j r_{ij}$.
- **Prime-power valuations of $e_{ij}$**: Verified analytically and on `5,018` prime-power triples (including equal-valuation clusters with $v_p(a_i - a_j) > v_p(a_i)$ at $p = 2, 3, 5$): if $v_p(a_i) \ne v_p(a_j)$ then $v_p(e_{ij}) = 0$; if $v_p(a_i) = v_p(a_j) = v$ then $v_p(e_{ij}) \le 3v - v = 2v$, so $e_{ij} \mid a_i^2, a_j^2$ unconditionally. This justifies summing over exact $e_{13} \mid a_1^2, e_{23} \mid a_2^2$ with divisor loss only and exact cancellation of $e_{13} e_{23}$ in the second term.
- **Boundary $a=1$ and nonvanishing**: For distinct positive $u_1 < u_2$ (even $u_1 = 1$), $u_2 - u_1 < u_1 u_2$; and $|a_1 - a_2| < A \le Q \le q$ forces $v \ne 0$, so $t_{ij} \ne 0$ holds unconditionally (`2,090` full solutions at $a = 1$ checked).
- **Elementary bounds (5) & nonempty box floor**: $k \ge 1$ forces $M/A > 1/9$ on every occupied box, validating $k \ll M/A$ with zero `+1` loss. All three identities (`BM`, `M^2 A/(BD)`, `CM/D`) verified algebraically.
- **Exact 5D polytope check**: Independent vertex enumeration confirms $\max \gamma = 1/39$ on branch $U$ (unique argmax $(9, 11, 13, 15, 2)/78$) and $\max \gamma = 1/42$ on branch $V$ (unique argmax $(5, 6, 7, 8, 1)/42$). First term $Q$ in (4) is harmless since $R_0, R_1, R_2 \implies y + z \le 1/3 - \gamma$.

### 2.2 C3-Codex-25 (`PASS` — `PROVED` for stated relaxed majorant)
- **Exact relaxed period formula**: Prime-by-prime case analysis across all four orderings of $(v_p(a_1), v_p(a_2), v_p(a_3))$ and adversarial checks across `10,013` prime-power triples confirm exact equality $\operatorname{lcm}(L_{12}, L_{13}, L_{23}) = \frac{a_1 a_2 a_3}{d^2 f i_0 j_0 k_0}$, with $(f, i_0 j_0 k_0) = 1$, $d f j_0 \mid t_{13}$, and $d f k_0 \mid t_{23}$.
- **Summation over $(d, f, i_0, j_0, k_0)$**: All four expanded terms verified; Term 1 ($A T^2 / D^2$) is absorbed into $A^2 T^2 / D^3$ via $D \le 2A$ on nonempty boxes, and Term 3 uses $\sum_{i_0 k_0 \le 2A/d} 1 \preceq A/d$ to yield $Q T^2/(AD)$ cleanly.
- **Edge cases ($u = 0$, $(a, s) > 1$)**: At most one $a_i$ per fiber can have $u_i = 0$ (since $0 < |a_1 - a_2| < A \le q$), so $m_j \ne m_i$ and $t_{ij} \ne 0$ always hold. Reciprocity identity $e(-n\bar q_a/a) e(n\overline{b^2}_s/s) = e(nu/q - n(a+s)/(asq))$ requires only $(as, q) = 1$ and holds identically at $a = 1$, $u = 0$, and $(a, s) > 1$.
- **Benchmark budgets & tail**: Confirmed $v_{78}$ hits $23/51$ unconditionally at $D = 1$, and HB hits $13/30 = 69/160 + 1/480$ with the surviving deficit strictly localized to $63/320 < \log_X |u| < 33/160$ and $g < X^{1/160}$. Bounded-variation hypothesis on the $n$-weights is genuinely required (and correctly flagged).

### 2.3 C3-Codex-26 (`PASS` — `PROVED` reduction; eq. (2) `OPEN`)
- **Fiber splitting & $G = 1$ boundary**: Verified across `360` adversarial neighbor configurations (`n = 6..14`, `G = 1..100`). At $G = 1$, $H = n(n-1) \ge \frac{5}{6} n^2 > n^2/20$ for every $n \ge 6$, so all fibers with $n \ge 6$ enter the heavy branch with $L(1) = 0$; since $G = \max(1, \min(G_2, G_3)) = 1$ implies $\min(G_2, G_3) \le 1$, either the pair bound ($G_2 \le 1$) or triple concentration bound ($G_3 \le 1$, $P = G^3 = 1$) closes the fiber cleanly. On light fibers ($H < n^2/20, n \ge 6$), surviving low-gcd ordered triples are $\ge (\frac{5}{9} - \frac{3}{20}) n^3 = \frac{73}{180} n^3$.
- **C3-25 §1 square-sieve domain verification**: Independent exact vertex enumeration over all `11` vertices of the pre-square-sieve $M \le Q$ surviving polytope ($V_0 \le 1, B_1 \ge 1/3, B_2 \ge 1/3, \max(U, V) \ge 1/3, w \le y + z$) confirms:
  - $\min x = 1/11 > 1/12$, $\min w = 1/6$, $\min(w - z) = 0$ (hence $M \ge C \ge B \ge A$, so $K = M/A \ge 1$ and $H = AM/B \ge A$ everywhere),
  - $\max(y + z) = 1/3$ (so $Q \le X^{1/3}$ holds automatically on the surviving domain),
  - $\min(3x - (F - E_0)) = 3/14 > 0$ (so $P_0 = \max((\log X)^3, X^{(F-E_0)/3}) \le A \cdot X^{-1/14}$ everywhere; when $F \le E_0$, the elementary bound $N \preceq X^F \le X^R$ takes over).
  - *Cross-check note*: `min(K - log_X P_0) = -1/36 < 0`, which is harmless because `V2.1 §8` / `C3-25 §1` only requires $P_0 \in [(\log X)^3, A]$, $K \ge 1$, and $A \ll H$ (summing over $a \sim A$ for fixed $h, k$).
- **Exact piecewise-linear optimization of $\gamma = \log_X G$**: Splitting the post-square-sieve polytope ($R \ge 1/3$) along the switching hyperplanes $g_2 = g_{3a}$ and $g_2 = g_{3b}$ and enumerating all exact rational vertices confirms $\max \gamma = 5/99$, attained uniquely at $(x, y, z, w) = (13, 15, 17, 18)/99$.

---

## 3. Guardrails for Round 6 Tracks (Phase 2 Audit Checklist)

1. **Sample separation**: Never insert Codex 24's $mq \equiv -s \pmod a$ or $r_{ij} \mid m_j - m_i$ into Codex 25's relaxed majorant $\Sigma_D$; conversely, do not apply coprime CRT modulo $as$ when $(a, s) > 1$.
2. **Weights & transfer**: Codex 25's $\Sigma_D$ majorant requires $n$-weights of uniformly bounded variation over intervals of length $O(H)$ ($H \le Q$).
3. **Local vs global**: Clearing HB or $v_{78}$ does not imply global transfer without checking the full surviving polytope.
4. **Finite vs asymptotic**: Finite Python/C statistics cannot prove asymptotic power savings.
