# Actual factor rectangles: integer rank rigidity and a weighted fourth trace

January 2, 2027. Independently internally audited result on the direct C3-448 pair target. This uses the actual physical factor shape \(q=bc\), not independent relaxed \(q\) residues. It gives a new four-edge rigidity and aggregate fourth trace; no endpoint pair count is claimed. The argument holds on the necessary difference graph, so in particular on its subgraph carrying BOTH genuine full-equation anchors and any additional bounded edge masks. The latter inclusion is important: the necessary graph lemma itself does not use the individual \(m_1\) anchor.

## 1. Exact all-r graph and signs

Fix two distinct actual positive label values \(a_1,a_2\asymp A\), and let
\[
 r=(a_1,a_2),\quad P=a_1a_2,\quad
 D=(a_1-a_2)/r,\quad g=(D,P).
\]
Write \(a_i=ru_i\), \((u_1,u_2)=1\), so \((D,u_1u_2)=1\) and \(g\mid r^2\).
For a true pair the difference parameters \(t\neq0, d_m=m_2-m_1\) are both divisible by \(r\), and
\[
 \tau=t/r,\quad \delta=d_m/r,\qquad bc\,\tau=P\delta+D.       \tag{1}
\]
Here \(\tau,\delta\) are SIGNED integers, with \(\tau\neq0\).
Retain \((bc,P)=1\), actual \(b\asymp B,c\asymp C\), and optionally all original factor/anchor masks.

Define a simple bipartite necessary difference graph on physical \(b,c\): an edge is allowed by
\[
 bc\,\tau\equiv D\pmod P,\qquad 0<|\tau|\le T/r,\qquad
 \delta=(bc\tau-D)/P\in\mathbb Z,\quad |\delta|\le M_*/r,
\]
where \(M_*\asymp M\), \(T\asymp A^2M/Q\) with fixed constants, \(Q=BC\).
For a true pair one may use a fixed \(M_*\) larger than the original interval difference bound. Even dropping the last displayed delta cutoff changes \(M_*\) only by a constant on the other fixed dyads, by (1).
Assume the following strict short-scale conditions:
\[
 2(T/r)^2<P,\qquad 4M_*/r<P/g.                         \tag{2}
\]
Then \(2T/r<P\) (for the nontrivial polynomial dyads), so each edge has at most one signed \(\tau\) in the specified interval, because \(bc\) is a unit modulo \(P\); its \(\delta\) is unique. Also \((\tau,P)=g\). The original positive \(m_i,k_i\) may be retained as further edge constraints; they are not automatic in the necessary graph.

These conditions hold, with fixed power margins, at the maximal-G cap \(X=Z^{99}, A=Z^{13}, B=Z^{15}, C=Z^{17}, M=Z^{18}\), \(T\asymp Z^{12}\), throughout \(1\le r<G\lesssim Z^5\). Indeed \(T/r<A\), and \(M r\ll A^2\), sufficient for the second condition since \(g\le r^2\). Elsewhere apply only on boxes satisfying (2).

## 2. Rectangle rigidity

Take a genuine rectangle of four allowed edges \((b_i,c_j)\), \(b_1\neq b_2,c_1\neq c_2\), with their unique signed parameters \(\tau_{ij},\delta_{ij}\).
The actual physical product identity and unit congruences yield
\[
 \tau_{11}\tau_{22}\equiv D^2\overline{b_1b_2c_1c_2}_P
  \equiv\tau_{12}\tau_{21}\pmod P.
\]
By the first condition (2), their integer difference has magnitude strictly smaller than \(P\), so this is EXACT equality, including all signs. Multiplying by the common positive product \(b_1b_2c_1c_2\) in (1) gives
\[
 (P\delta_{11}+D)(P\delta_{22}+D)
  =(P\delta_{12}+D)(P\delta_{21}+D).
\]
Cancel \(D^2\), divide the nonzero integer \(P\), and reduce modulo \(P/g\). Since \(D/g\) is a unit mod \(P/g\), this implies
\[
 \delta_{11}+\delta_{22}\equiv\delta_{12}+\delta_{21}\pmod {P/g}.
\]
The second condition (2) makes this exact equality. The remaining product equality for the \(\delta_{ij}\) is then exact as well. Substituting the sum relation into the product relation gives
\[
 (\delta_{11}-\delta_{12})(\delta_{11}-\delta_{21})=0.    \tag{3}
\]
Consequently every rectangle is either row-constant (\(\delta_{i1}=\delta_{i2}\) for both \(i\)) or column-constant (\(\delta_{1j}=\delta_{2j}\) for both \(j\)), possibly both. A rectangle with both kinds of equality has all four \(\delta\)'s equal; then every edge lies among the divisor-many factorizations of the SAME nonzero integer \(P\delta+D\).

In the row-constant case put \(c_j=h v_j\) with \(h=(c_1,c_2)\), positive coprime distinct \(v_j\). Since \(c_1\tau_{i1}=c_2\tau_{i2}\), write
\[
 \tau_{i1}=v_2 w_i,\quad \tau_{i2}=v_1 w_i,\quad
 U=h v_1v_2,\quad 0<|w_i|\le T/(r\max(v_1,v_2)).
\]
This proves the first necessary lower bound \(h\gg Cr/T\).
Moreover (1) gives \(b_i U w_i=P\delta_{i1}+D\), with \(U\) a unit modulo \(P\). Hence
\[
 b_1 w_1\equiv b_2 w_2\equiv D\overline U_P\pmod P .
\]
If the rectangle is nonconstant in \(\delta\), then these products are distinct, so their difference has magnitude at least \(P\). Their sizes are \(O(BT/(r\max(v_1,v_2)))\), giving the stronger bound
\[
 \max(v_1,v_2)\ll BT/(rP),\qquad
 (c_1,c_2)\gg C rP/(BT).                              \tag{4}
\]
Symmetrically a nonconstant column-constant rectangle requires
\((b_1,b_2)\gg B rP/(CT)\).
Thus outside these two high physical-factor gcds every genuine rectangle is a single divisor cluster with one constant difference. These gcds are of order \(Z^{16}r\) (c side) and \(Z^{12}r\) (b side) at the cap, rather than just \(Z^5r,Z^3r\). Fixed constants depend only on dyads and bounds. No assertion of coprimality between distinct physical \(b_i\) or \(c_j\) is made.

## 3. Divisor recovery bounds the weighted fourth trace

Let \(E_{a_1,a_2}\) be the number of allowed edges. At fixed b,
\(c\tau\equiv D\overline b_P\pmod P\), with a nonzero signed product of size \(O(CT/r)\). The number of these products is \(O(1+CT/(rP))\), each with divisor-many positive c and signed tau choices. Therefore
\[
 \deg_b\ll_\epsilon X^\epsilon(1+CT/(rP)),\qquad
 \deg_c\ll_\epsilon X^\epsilon(1+BT/(rP)).              \tag{5}
\]
The total edges also satisfy
\[
 E_{a_1,a_2}\ll_\epsilon X^\epsilon M/r.                \tag{6}
\]
Indeed \((\tau,P)=g\), so the number of nonzero tau is \(O(T/(rg))\) with no endpoint loss, and \(q=bc\) occupies a unique class modulo \(P/g\). Count \(O(1+Qg/P)\) choices per tau, factor q divisor-many ways, and use \(Q\gtrsim P\) on \(A\le B\le C\), obtaining \(O_\epsilon(X^\epsilon TQ/(rP))\). This is a uniform fixed-pair count, not the endpoint.

In a row-constant rectangle, fix its first edge \((b_1,c_1)\). The second column \(c_2\) divides the nonzero integer \(c_1\tau_{11}\) by the row-constant identity, so there are divisor-many choices. With \(c_1,c_2\) fixed, and \(v_j,U\) as above, the opposite row must satisfy \(b_2w_2\equiv D\overline U_P\pmod P\). The product \(b_2 w_2\) is nonzero and of magnitude \(O(BT/(r\max(v_1,v_2)))\), so there are \(O(1+BT/(rP\max v_j))\) possible integers. Factoring each recovers \(b_2,w_2\), hence both opposite taus, with divisor-many choices. Thus the number of ordered row-constant genuine rectangles is
\[
 \ll_\epsilon X^\epsilon E_{a_1,a_2}(1+BT/(rP)).
\]
Column-constant rectangles similarly cost \(X^\epsilon E_{a_1,a_2}(1+CT/(rP))\). On the low physical-factor gcd branch of (4) no nonconstant rectangles remain and all four edges lie in a single divisor cluster, costing only \(X^\epsilon E_{a_1,a_2}\) genuine rectangles. Here a chosen rectangle mask can only reduce this count.

Let \(W=(w_{bc})\) be any complex edge matrix, extended by zero on missing edges, with \(|w_{bc}|\le1\). This includes bounded actual full-anchor masks, arbitrary unit phase weights, and other deletions of edges. The fourth trace is
\[
 \operatorname{Tr}((WW^*)^2)=
 \sum_{b,b',c,c'}w_{bc}\overline{w_{b'c}}w_{b'c'}\overline{w_{bc'}}.
\]
It is nonnegative and bounded above by the unweighted ordered rectangle count. Repeated-row/column terms cost \(E_{a_1,a_2}\) times the sum of maximum degrees in (5). Combining with genuine rectangles proves
\[
 \boxed{\operatorname{Tr}((WW^*)^2)
 \ll_\epsilon X^\epsilon E_{a_1,a_2}
      (1+(B+C)T/(rP)).}                             \tag{7}
\]
This is a true weighted fourth trace bound without an independence assumption. It can be applied to any *one fixed pair label* matrix; it is not a statement about the fourth trace of the sum of matrices over different labels.

Summing over all pairs of a labels with exact r in a dyad \(R\le r<2R\) where (2) holds, using \(O(A^2/r^2)\) labels and (6), gives
\[
 \sum_{(a_1,a_2),\,r\asymp R}\operatorname{Tr}((WW^*)^2)
 \ll_\epsilon X^\epsilon\,\frac{A^2 M}{R^2}
              \left(1+\frac{M}{R B}\right).         \tag{8}
\]
At cap \(r\asymp1\), the fixed-pair fourth trace is \(\ll Z^{21+\epsilon}\); the total is \(\ll Z^{47+\epsilon}\).
Bounds (7)–(8) use the exact factor shape AND integer difference. They also bound matrices restricted to both full anchors, but the proof uses only the necessary difference graph. For the direct target \(X^{2/3}/Q=Z^{34}\) the total edge bound in (6) summed over labels is still \(Z^{44}\). Positive Schatten/Cauchy alone does not close this gap: even the per-pair lower trace \(E^4/(B^2 C^2)\) with (7) gives \(E^3\ll B^2 C^2 (1+M/B)\), weaker than \(E\ll M\) at cap. Any useful signed transfer must retain the actual anchor phases and/or establish cross-pair correlations; it cannot claim them from this within-pair trace.

Two independent internal audits passed the signs, all-r content and thresholds, row/column divisor recovery, trace and aggregate exponents.

## 4. Genuine TWO-full-anchor strengthening: exclusion of nonconstant rectangles, and exact C4-free cap branch

In this section only, every edge carries BOTH actual full equations, with the true positive integer \(m_i\asymp M\) at the two fixed anchors. In particular retain all four physical coprimalities \((b_i,c_j)=1\) in a rectangle. Set \(\mathcal L=[a_1,a_2]=P/r\). The conclusions below genuinely use the individual equations, not just (1).

Suppose a rectangle from section 2 is row-constant in \(\delta\). Fix a row b, and write
\[
 H_m=m_1(b,c_1)-m_1(b,c_2)
       =m_2(b,c_1)-m_2(b,c_2),
 \qquad c_j=h v_j,\quad h=(c_1,c_2),\quad (v_1,v_2)=1.
\]
The equality follows from the row-constant \(\delta=d_m/r\) (fixed r).
The full equation at \(a_i\), reduced modulo \(a_i\) and modulo b, respectively, gives exactly
\[
 m_i(b,c)\equiv-\overline b-\overline c\pmod {a_i},
 \qquad m_i(b,c)\equiv-\overline {a_i}-\overline c\pmod b .
\]
Subtract at the two c values. Since the same signed integer \(H_m\) serves both anchors, the compatible congruences combine modulo \(b\mathcal L\), because \((b,\mathcal L)=1\). We obtain
\[
 H_m\equiv-\overline {c_1}+\overline {c_2}\pmod {b\mathcal L},
 \qquad
 H_m h v_1v_2+v_2-v_1\equiv0\pmod{b\mathcal L}.        \tag{9}
\]
For the second congruence multiply by the unit \(c_1c_2\) and divide by h, which is likewise a unit modulo \(b\mathcal L\). The integer on its left is NONZERO: if \(H_m=0\) use \(v_1\ne v_2\), while for nonzero integer \(H_m\), \(|H_m|h v_1v_2>|v_2-v_1|\). Its magnitude is \(O(M C v_{\max})\), since both physical c's are comparable to C and \(H_m=O(M)\). Since b is comparable to B, divisibility by \(b\mathcal L\) gives
\[
 v_{\max}:=\max(v_1,v_2)\gg BP/(r C M).               \tag{10}
\]
This is a new necessary LOWER bound on the reduced physical factor ratio, not a gcd bound from the relaxed q congruence.

If the rectangle is row-constant but globally nonconstant in \(\delta\), the upper bound (4) combines with (10) to force
\[
 P^2\ll C M T,\quad\text{hence}\quad P B\ll M^2,       \tag{11}
\]
using \(T\asymp A^2M/Q\), \(P\asymp A^2\). Similarly a nonconstant column-constant rectangle forces \(P C\ll M^2\). Thus on any scales with \(M^2\ll P B\) by a fixed margin (using C≥B), there are NO nonconstant full-anchor genuine rectangles. The exact constant sufficient for exclusion can be chosen smaller than the reciprocal of the fixed dyad constants in (10) and (4). At cap \(M^2=Z^{36}\), \(PB\asymp Z^{41}\), so this is uniform with a strict power margin.

For a globally constant rectangle, apply (9)–(10) along BOTH types of axis. Let \(b_i=g_b w_i,\ c_j=g_c v_j\) with the respective coprime positive reduced pairs, and let \(w_{\max},v_{\max}\) be their maxima. The two full-anchor congruences give
\[
 v_{\max}\gg BP/(r C M),\qquad
 w_{\max}\gg CP/(r B M).                             \tag{12}
\]
Each of the four NONZERO integers \(bc\tau\) now equals the same signed \(N_0=P\delta+D\). Every \(b_i,c_j\) divides \(N_0\), and their two lcms \(U_b,U_c\) are coprime to each other because \((b_i,c_j)=1\) for all four pairs. Thus \(U_b U_c\mid |N_0|\). Also \(U_b=g_b w_1w_2\asymp B w_{\max}\), \(U_c\asymp C v_{\max}\); on the original t-window, \(|N_0|\ll Q T/r\). Hence
\[
 w_{\max}v_{\max}\ll T/r.
\]
Together with (12), this forces
\[
 P^2\ll r M^2 T,\qquad\text{equivalently}\qquad P Q\ll r M^3. \tag{13}
\]
These are necessary conditions for a globally constant full-anchor rectangle.

Consequently, under (2) and the two strict power margins
\[
 M^2\ll P B,\qquad r M^3\ll P Q,                      \tag{14}
\]
there is **NO genuine rectangle at all in the actual two-full-anchor pair graph**. This assertion also holds with every further necessary edge mask. The necessary difference graph need not be rectangle-free, and the transfer from it to (14) crucially used the equal integer difference of the two actual full anchors and their full mod-a_i congruences.

At cap \(P Q=Z^{58}\), \(M^3=Z^{54}\), conditions (2) and the first margin of (14) hold for all \(r<G\lesssim Z^5\). The second holds on \(r\le Z^{4-\eta}\) for any fixed \(\eta>0\). Hence the actual full pair graph is C4-free throughout that large selected low-r branch.

For arbitrary complex phase/mask edge weights \(|w_{bc}|\le1\) on this actual subgraph, there is now the sharper exact fourth-trace formula with NO distinct-row/distinct-column terms:
\[
 \operatorname{Tr}((WW^*)^2)=
 \sum_b\left(\sum_c|w_{bc}|^2\right)^2+
 \sum_c\left(\sum_b|w_{bc}|^2\right)^2-
 \sum_{b,c}|w_{bc}|^4.                               \tag{15}
\]
It follows directly by expanding the trace and separating the two repeated-coordinate cases; their intersection has been counted twice. In particular there is genuine phase-independent orthogonality between different row cross-products supported on a common column: any two distinct rows have at most one common nonzero column, and similarly with rows and columns reversed. If only the first margin of (14) is imposed, all genuine rectangles are still single constant-\(\delta\) divisor clusters; by section 2 their aggregate absolute contribution is \(O_\epsilon(X^\epsilon E)\).

No direct pair bound at \(X^{2/3}/Q\) follows from positive C4-free extremal bounds alone. Formula (15), however, is an exact full-anchor matrix identity rather than an artificial bounded-coefficient or relaxed residue model. A signed cross-label/phase transfer remains to be established. Two independent internal audits passed (9)–(15), including common integer m differences, division by the physical gcd, constant rectangle lcm-product divisibility, and all-r exponents.


## 5. Partial second-anchor version (a possible signed transfer interface)

The proof of section 4 needs only the two congruences used in (9), rather than both full equations in their entirety. A useful intermediate positive graph retains one genuine full integer neighbour \(m_1=O(M)\) at \(a_1\), sets \(m_2=m_1+r\delta=O(M)\) from the necessary difference, retains its true mod-q residue (automatic by the difference congruence and the first mod-q anchor), and imposes just
\[
 m_2 q+s\equiv0\pmod J,\qquad J\mid a_2.
\]
Here J is one fixed divisor for the fixed pair-label dyad under consideration; \(m_2\) need not be positive in the enlarged graph. Its remaining mod-\(a_2\) congruence is NOT assumed. Put \(L_J=[a_1,J]\), which divides \(P/r\). The same row-constant common integer difference \(H_m\) satisfies
\(H_m\equiv-\overline{c_1}+\overline{c_2}\pmod {bL_J}\),
using the first full mod-a_1 condition, second mod-J condition, and both mod-b conditions. All divisions by the physical gcd remain valid. Consequently the lower bounds in (10) and (12) become
\[
 v_{\max}\gg B L_J/(CM),\qquad w_{\max}\gg C L_J/(BM).
\]
The necessary-graph upper bounds are unchanged. A nonconstant row rectangle now requires
\(r P L_J\ll CM T\), equivalently \(rB L_J\ll M^2\);
for a column rectangle substitute C for B. A globally constant rectangle requires
\(L_J^2\ll M^2 T/r\), equivalently
\(r Q L_J^2\ll P M^3\).
Thus this enlarged partial second-anchor graph is C4-free whenever (2) holds and, with fixed power margins,
\[
 M^2\ll r B L_J,\qquad P M^3\ll r Q L_J^2.           \tag{16}
\]
For cap r=1 with a_2 admitting a divisor \(J\ge Z^{11+\eta}\) and \(a_2\asymp Z^{13}\), both margins hold: \(L_J=a_1J\), the first requires \(J\gg Z^8\), the second \(J\gg Z^{11}\). A prime label J=a_2 is the full case, but composite labels with cofactor \(a_2/J\le Z^{2-\eta}\) admit the same C4-free graph before imposing that remaining second congruence. The support of a full signed Fourier expansion of this cofactor can therefore retain this graph (the one full anchor and mod-J condition must be enforced positively before signing). This is a scoped interface for a future signed small-cofactor estimate, not a bound of that estimate.

For reference, on r=1 the partial second residue has an exact short one-full-row form. Fix \(R=a_1,b,c,m_1\), with q,s actual and positive first full anchor, and write \(P_2=a_2\) (to distinguish from product P). Set \(j=R(m_2-m_1)-1\). The necessary difference is
\[
 P_2 j=q t-R,\qquad
 \mathcal C= R(qm_1+s)+q .
\]
Then for \(J\mid P_2\), \((R,P_2)=(q,P_2)=1\), imposing the second mod-J condition is exactly
\[
 qj+\mathcal C\equiv0\pmod J
 \quad\Longleftrightarrow\quad q^2t-qR+\mathcal C P_2\equiv0\pmod{P_2J}.
\]
This follows by multiplying the second row by R, and then substituting \(P_2j=q t-R\); no right-hand residue is free or averaged independently. At J=P_2 this is a genuine square-divisor condition on a linear polynomial in t,P_2 with coefficients fixed by the actual first anchor. This reduction is presented to identify a coupled arithmetic target, not to claim divisor-many solutions over variable P_2.

## Audit scope

Sections 1–5 passed independent internal mathematical review within the stated short-scale, strict-margin and actual mask assumptions. The absence of a four-cycle is a fixed-pair-label result for the actual integer graph, not an assertion about all tuples, independent relaxed congruences, or an unmasked signed Fourier expansion. The aggregate cross-label count remains open. No external human review or endpoint proof is asserted.
