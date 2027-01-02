# Round 9: Independent audit of Gauss lattice fibre recovery, curvature and the completed diagonal

Source: local Gemini Round 9, commit eb4ac1d (2027-01-02). This is the repaired and scoped derivative, not approval of the raw report. Independent Geometry and Energy audits and the root finite rerun checked the identities. No new global exponent or proof of the 1/3 endpoint is claimed.

## 1. Gauss lattice divisor recovery (valid in the stated coprime live boxes)

### 2.2 Theorem `ST-33` (Uniform Pointwise Fiber Bound & Global $L_2(G)$ Bound) [`PROVED`]

**Theorem (`ST-33`).** Let $b, c \ge 1$ be coprime integers with $q = bc \sim Q$ and $s = b + c$. Fix positive scales $A, M \ge 1$ satisfying
$$\left(\frac{4}{3}\right)^{1/4}\sqrt{M q} < q \qquad \text{and} \qquad \left(\frac{4}{3}\right)^{1/4}\sqrt{\frac{q}{M}} < q,$$
and set $W = AM$, $T = A^2 M / Q$. Let $r(b, c)$ denote the number of integer triples $(a, m, k)$ with $a \in [A, 2A]$, $m \in [M, 2M]$, $k \ge 1$, $\gcd(a, q) = 1$, satisfying $k a q = m(q + a s) + a + s$. Then, uniformly in $(b, c)$,
$$r(b, c) \ll_\varepsilon (Mq)^\varepsilon \big(1 + T^{1/2}\big).$$
Consequently, pairing with $L_1(G) = \sum_{b,c} r(b,c) \ll \min(B M, A^2 M)$ (where $L_1(G) \ll B M$ is recorded in `C3-477`),
$$L_2(G) = \sum_{b,c} r(b,c)^2 \le \left(\max_{b,c} r(b,c)\right) L_1(G) \ll_\varepsilon X^\varepsilon \big(1 + T^{1/2}\big) L_1(G).$$

**Proof.**
1. **Lattice formulation:** Set $w = am + 1 \in [W+1, 4W+1]$ and $u = ak - m > 0$. The row equation $k a q = m(q + a s) + a + s$ is equivalent to $u q - w s = a \in [A, 2A]$. Define $\Phi_{b,c} : \mathbb{R}^2 \to \mathbb{R}^2$ by
   $$\Phi_{b,c}(w, u) = \left(\frac{w}{W},\; \frac{u q - w s}{A}\right), \qquad \Lambda_{b,c} = \Phi_{b,c}(\mathbb{Z}^2).$$
   Then $\det(\Lambda_{b,c}) = \frac{q}{WA} = \frac{q}{A^2 M} \asymp T^{-1}$, and every valid row maps to $z = \Phi_{b,c}(w, u) \in \Lambda_{b,c}$ with $\|z\|_2 \le \sqrt{5^2 + 2^2} = \sqrt{29}$.
2. **2D Gauss basis reduction:** Let $(\tilde{e}_1, \tilde{e}_2)$ be a Gauss-reduced basis of $\Lambda_{b,c}$ with respect to $\|\cdot\|_2$, corresponding to a $\mathbb{Z}^2$-basis $(w_1^*, u_1^*), (w_2^*, u_2^*)$ with $u_1^* w_2^* - u_2^* w_1^* = \sigma \in \{+1, -1\}$. Setting $a_j^* = u_j^* q - w_j^* s$, we obtain the exact determinant identity:
   $$a_1^* w_2^* - a_2^* w_1^* = (u_1^* q - w_1^* s) w_2^* - (u_2^* q - w_2^* s) w_1^* = \sigma q.$$
   Since $\|\tilde{e}_1\|_2 \le \|\tilde{e}_2\|_2$ and the angle $\theta$ between them satisfies $\sin\theta \ge \sqrt{3}/2$,
   $$\|\tilde{e}_1\|_2 \le \left(\frac{4}{3}\right)^{1/4}\sqrt{\det(\Lambda_{b,c})} = \left(\frac{4}{3}\right)^{1/4}\sqrt{\frac{q}{A^2 M}}, \qquad \|\tilde{e}_2\|_2 \ge \sqrt{\det(\Lambda_{b,c})} = \sqrt{\frac{q}{A^2 M}}.$$
3. **Uniform bound on the second coordinate $y$:** Write $z = x \tilde{e}_1 + y \tilde{e}_2$ ($x, y \in \mathbb{Z}$), so $w = x w_1^* + y w_2^*$ and $a = x a_1^* + y a_2^*$. By Cramer's rule,
   $$|y| = \frac{|\det(\tilde{e}_1, z)|}{\det(\Lambda_{b,c})} \le \frac{\|\tilde{e}_1\|_2 \|z\|_2}{(\sqrt{3}/2)\|\tilde{e}_1\|_2 \|\tilde{e}_2\|_2} \le \frac{2\sqrt{29}}{\sqrt{3}}\cdot \frac{1}{\|\tilde{e}_2\|_2} \le \frac{2\sqrt{29}}{\sqrt{3}}\sqrt{\frac{A^2 M}{q}} \ll T^{1/2}.$$
4. **Non-degeneracy ($a_1^* \ne 0$):** If $a_1^* = 0$, then $u_1^* q = w_1^* s$. Since $\gcd(q, s) = 1$ (from $\gcd(b,c)=1$) and $(w_1^*, u_1^*) \ne (0,0)$, we have $q \mid w_1^*$ and hence $|w_1^*| \ge q$. Yet
   $$|w_1^*| \le W \|\tilde{e}_1\|_2 \le \left(\frac{4}{3}\right)^{1/4}\sqrt{M q} < q,$$
   a contradiction. Hence $a_1^* \ne 0$.
5. **Exact integrality collapse & divisor bound:** Since $a \mid w - 1$,
   $$a \mid a_1^*(w - 1) - w_1^* a = y(a_1^* w_2^* - a_2^* w_1^*) - a_1^* = \sigma q y - a_1^* =: N_y.$$
   - **Case $y = 0$:** Here $a = x a_1^*$ and $w = x w_1^*$, so $x \mid a \mid x w_1^* - 1 \implies x \mid 1 \implies x = \pm 1$. At most **1** positive solution $a = |a_1^*|$.
   - **Case $y \ne 0$:** Since $|a_1^*| \le A \|\tilde{e}_1\|_2 \le (4/3)^{1/4}\sqrt{q/M} < q \le |\sigma q y|$, we have $N_y \ne 0$ for every $y \ne 0$, with $|N_y| \le q|y| + |a_1^*| \ll q(1 + T^{1/2})$. For each fixed $y \ne 0$, there are at most $\tau(|N_y|) \ll_\varepsilon (Mq)^\varepsilon$ choices for $a$. Because $a_1^* \ne 0$, each pair $(y, a)$ uniquely determines $x = (a - y a_2^*)/a_1^*$, hence $w, u, m = (w-1)/a, k = (u+m)/a$.
6. Summing over $|y| \ll T^{1/2}$ gives $r(b, c) \le 1 + \sum_{1 \le |y| \ll T^{1/2}} \tau(|N_y|) \ll_\varepsilon (Mq)^\varepsilon (1 + T^{1/2})$. $\blacksquare$





The non-coprime extension is not needed: under gcd(a,q)=1, any common prime of b,c gives q|ws+a, impossible modulo that prime. The relevant degeneracy threshold in an unrestricted lattice would use q/gcd(q,s), not q/gcd(b,c). Polynomial height for the divisor bound follows in the live boxes (A≤sqrt(q), M and q bounded by X); alternatively a≤mq+s when a row exists.

**Comparison with the older actual fibre cap.** Fixed k gives
$$ q+as\mid s(kaq-a-s)\equiv -kq^2+q-s^2\pmod{q+as}. $$
The integer is nonzero for k≥1. Each divisor determines at most one a and hence m. For a≤b<c, k≪1+M/A, giving r(b,c)≪X^ε(1+K). At the maximal box X=Z^99, (A,B,C,M,Q,K)=(Z^13,Z^15,Z^17,Z^18,Z^32,Z^5), the Gauss fibre bound √T=Z^6 is weaker than K=Z^5; multiplying by BM=Z^33 gives Z^39 versus existing Z^38. The balance case likewise has K≍1. The Gauss basis is still a useful reduced-coordinate parameterization; no global improvement follows.

In these coordinates retain **both** divisibility requirements: writing N_y=σqy−a_1^*, d=N_y/a, one has a_1^*m=w_1^*+d. The full row requires a|qm+s, hence aa_1^*|q(w_1^*+d)+a_1^*s. Any useful next estimate must retain the exact physical q=bc and actual windows. Saving over a benchmark in one dyad does not prove a uniform endpoint.

## 2. Curvature scope (ST34)

For fixed a_i,k_i, the near-pair rational curve f(y)=L_2 y/(L_1−d_a y), |e|≤T/|L_1−d_a y|, has f''(y)=2L_1L_2 d_a/(L_1−d_a y)^3. In a live dyad where denominators are comparable to AM, a 3-point determinant bound is O((|d_a|/(AM))L_0³ +(T/(AM))L_0), with L_0 a sufficiently small constant multiple of (A² K/|d_a|)^(1/3). When this determinant is <1 it vanishes; a collinear triple then has gap product O(T/|d_a|) by the secant deviation lower bound from inf |f''|. Thus at most two integer points in such an interval **only when |d_a|≫T with a sufficiently large constant** (and the real dyadic denominator/scale hypotheses). At the generic maximal dyad, D_a≈A≫T, the corresponding cap A D_a K²(1+H(D_a/(A² K))^(1/3)) has exponent 46, weaker than the raw 44. The raw claim that D_a≤Z^4 meets the endpoint uses the result outside its hypotheses (T=Z^12), and is withdrawn.

## 3. Corrected pure diagonal after high-character grouping (ST35)

In C3-470's exact completed far mean, coefficient M/q and Δ-range H=Q/M (up to X^ε). For fixed pair and weak u group, the projected kernel I_H(qu)=φ(Λ)^−1 Σ_{χ high} χ(qu) overline(χ(d0)) has complete squared mass ≤1 by orthogonality. The physical q=bc has divisor-many representations, Q≥A²≥Λ, giving squared mass over q∼Q bounded by X^ε Q/Λ. The u length T/(rg), Λ≈A²/(rg), and r-label count O(A²/r²) yield total diagonal group count O(X^ε QT)=O(X^ε A²M). Summing Δ contributes H. The Cauchy factor M/√Q gives a pure diagonal bound X^ε AM; on the inherited surviving scale M≥X^(1/6), AMQ≤X^(2/3). Off-diagonal absolute Δ count gives A√(MQ), a bound, **not** a lower obstruction or a signed covariance estimate. No free estimate follows for the actual high projection.

## 4. Reproducibility scope

Root reran the supplied local Python script: exit 0, 500 Gauss basis checks, 10 exact integer rows, 200 random algebra checks and exact rational exponent ledger. The Gauss reduction routine used floating coordinates, not exact arithmetic; no finite test constitutes the asymptotic proof. The raw report and checker remain with the local source branch; this independent audit does not promote the unreviewed claims.

## 5. Missing congruence-divisor lemma is sufficient, but a stronger relaxed count

Their proposed sum uses
\[
 S(q,s)=\sum_{1\le |y|\ll\sqrt T}
 \sum_{\substack{a\asymp A,\ a\mid\sigma qy-a_1^*\\
 a\equiv y a_2^*\pmod {a_1^*}}}1 .
\]
Actual neighbours are bounded by \(1+S\); consequently a proof of \(\sum_{b,c}S(bc,b+c)^2\ll X^\epsilon X^{2/3}/Q\) with all actual physical masks is SUFFICIENT for the direct target because the missing y=0 contribution costs \(O(Q)\), and \(Q^2\le X^{2/3}\) on the live boxes. It is not evidently an equivalent or minimal problem. In addition to actual positive m,k support it drops the exact shortest-vector Cramer y-range, and \(a\mid a_1^*(w-1)\) does not imply \(a\mid w-1\) without the appropriate gcd division. These relaxations matter.

Here is an exact countermodel for the same **raw relaxed q,s** lemma with independent q and s in their dyads and \((q,s)=1\), not the physical factor shape. At cap \(A=Z^{13},B=Z^{15},C=Z^{17},M=Z^{18},Q=Z^{32}\), choose independent integers \(s\asymp C,w_0\asymp B\) and set
\[
 q=s w_0+1\asymp Q.
\]
Every such row has \((s,q)=1\), and the Gauss shortest vector is uniquely up to sign \((w_0,1)\) with \(a_1^*=\pm1\): its norm is \((1+o(1))/A<2/A\), any \(|a|\ge2\) gives norm \(\ge2/A\), a nonzero vector with \(a=0\) has |w|≥q and norm≥q/(AM), and other vectors with \(a=\pm1\) shift w by a nonzero multiple of q. Thus the congruence mod \(a_1^*\) is vacuous. In fact actual y on the original compact scaled box satisfies \(|y|\ll(AM+w_0 A)/q=o(1)\), so there are NO physical rows with y≠0. The proposed relaxed missing lemma nonetheless counts all \(y\le c\sqrt T\) in magnitude for any fixed \(c>0\).

For each prime \(p\asymp A\) and integer \(2\le y\le c\sqrt T\), \(p>y\), \(p\mid q y-1\) is equivalent to
\(s w_0 y\equiv1-y\pmod p\).
Both s,w_0 intervals are much longer than p, so there are \(\gg BC/p\) solutions (take every nonzero s class, one w_0 class). For either sign convention of the shortest basis and \(\sigma\), choose the sign of y in the sum so the divisor condition becomes \(p\mid q y-1\). Prime count in a fixed A dyad and summation give
\[
 \sum_{s,w_0}S(s w_0+1,s)\gg Q\sqrt T/\log A .
\]
These are distinct relaxed (q,s) rows, of number \(\asymp Q\). Cauchy yields
\[
 \sum_{s,w_0}S(s w_0+1,s)^2
   \gg Q T/(\log A)^2
   \asymp A^2 M/(\log A)^2
   =Z^{44}/\operatorname{polylog} Z,
\]
far above \(Z^{34}\). This is NOT a counterexample for the actual \((b,c)\) lemma, where \(q=bc,s=b+c\); it demonstrates both the necessity of retaining that true factor shape and the failure of any assertion based only on relaxed sizes, coprimality and these two lattice congruences. In particular the uniform Cramer bound is badly wasteful on these extreme short-vector rows. The actual proper y cutoff would remove every spurious term in the example.


Independent internal audit PASS for this countermodel; no statement of failure on the actual factor sample.
