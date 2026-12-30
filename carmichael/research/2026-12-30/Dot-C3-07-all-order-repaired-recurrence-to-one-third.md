# Dot-C3-07 — A repaired, all-order exponent recursion to 1/3

2026-12-30. Taoli's proposed exponent sequence is e_k=(7+k)/(20+3k). C3-05's proposed uniform relaxed moment targets fail for k>2 (proved in C3-06). This note gives a **new conditional family valid at every k**, with correct dense scaling and no algebraic 16/47 barrier. Its iterative arithmetic premise remains OPEN.

## The actual recurrence and literature

Starting with e_0=7/20,
\[
e_{k+1}=\frac{4e_k-1}{9e_k-2},\qquad
d_k=e_k-1/3,\qquad d_{k+1}=\frac{d_k}{1+9d_k},\qquad
e_k=\frac{7+k}{20+3k}.
\]
In particular 1/d_{k+1}=1/d_k+9, so d_k=1/(60+9k) and e_k strictly decreases to 1/3. This identity for rational numbers alone proves no new number-theoretic bound.

Nagaraj, "Progress towards a conjecture of S.W. Graham", J. Number Theory (2025), https://www.sciencedirect.com/science/article/abs/pii/S0022314X24001756, records established upper exponents 2/3, 1/2, 2/5, 5/14, 7/20, not one recursive transform. Heath-Brown's original 2007 paper: https://hrj.episciences.org/156. Granville–Pomerance's original conjecture targets order X^{1/3}/log³X: https://math.dartmouth.edu/~carlp/PDF/paper125.pdf. The 2026 census article https://www.mdpi.com/2571-905X/9/6/117 still cites 7/20. No published repeatable C3 iteration to 1/3 was located in this focused literature search (not an exhaustive priority search). There is an analogy to provable exponent-pair A/B transformations, e.g. the exponent-pair database theorem blueprint https://teorth.github.io/expdb/blueprint/exponent-pairs-chapter.html, but none of those transformations by itself establishes the required C3 iteration.

## Setup and a repaired normalization

Let Q=BC, 1≤A≤B≤C, AQM³≤O(X). For M<Q, S3 is the third factorial moment of either the relaxed reciprocal count or of the full-integer count (the latter is enough); the 8/23 proof gives
\[
S_3\ll_\varepsilon X^\varepsilon M^2[(A^3/Q)^2+A^3/Q].
\]
Define
\[
J=\frac{A^3 M^3}{Q^2}=Q(AM/Q)^3,\qquad W=\max(A^3/M,Q/M)\ge 1.
\]
Then current S3 estimate is \(\ll X^\varepsilon JW\), since JR_1=M²(A³/Q)² for R_1=A³/M and JR_2=M²(A³/Q) for R_2=Q/M. (Sum and max differ by at most 2.) In raw dimensions J is the cube of the expected occupancy AM/Q over Q boxes. The proven dense asymptotic (C3-06) gives S3* comparable to J on dense balanced boxes. W normalizes the current overcount factor; in particular near R=A³/Q=1 it need not equal 1, so further improved estimates can save there too.

For each k≥1 propose the **repaired target**:
\[
\mathcal K_k:\quad S_3\ll_{k,\varepsilon} X^\varepsilon
\left[Q+J W^{3/(k+2)}\right].
\]
K_1 is already proved by the 8/23 argument. For k>1 this is unproved. It is not the false uniform H_k=M²R^{2/k} in C3-05. It does not shrink below the dense asymptotic in C3-06 (W≥1, so JW^{3/(k+2)}≥J).

## Conditional theorem (all k≥1)

If K_k holds uniformly on the M<Q boxes, then
\[
\boxed{C_3(X)\ll_{k,\varepsilon}X^{(7+k)/(20+3k)+\varepsilon}.}
\]
The proof follows. N_true denotes the number of full target tuples. For M≥Q the relaxed congruence directly gives N_true≪MA≤X^{1/3}; this uses A²≤Q. For M<Q we combine the two full Korselt divisor bounds BM and M²A/B with
\[
N_{\rm true}\ll_\varepsilon X^\varepsilon\left[Q+
AM W^{1/(k+2)}\right].
\]
The latter follows by Hölder (factorial moment), using K_k; constants and epsilons absorb. The three branches of the sum can be bounded separately in the minimum of the three estimates, since min(U,V,F+G+H)≤min(U,V,F)+min(U,V,G)+min(U,V,H), for nonnegative values.

The Q branch has exact geometric mean (BM·M²A/B·Q)^{1/3}=(AQM³)^{1/3}.

Put D=20+3k, D'=20+6k. The other two monomials are
\[
F_k=A^{1+3/(k+2)}M^{1-1/(k+2)},\qquad
G_k=A M^{1-1/(k+2)}Q^{1/(k+2)}.
\]

For F_k use weights (16+2k,2,k+2)/D, all positive and summing to one. The product is exactly
\[
(BM)^{(16+2k)/D}(M^2A/B)^{2/D}F_k^{(k+2)/D}
=(AQM^3)^{e_k}(B/C)^{e_k}\le O(X^{e_k}).
\]
For G_k use weights (4k+13,3,2k+4)/D', all positive and summing to one; let f_k=(2k+7)/D'. The product is exactly
\[
(BM)^{(4k+13)/D'}(M^2A/B)^{3/D'}G_k^{(2k+4)/D'}
=(AQM^3)^{f_k}(B/C)^{(2k+5)/D'}\le O(X^{f_k}).
\]
Since e_k−f_k=k/[(20+3k)(20+6k)]>0, the F branch controls. Dyadic logs are absorbed by epsilon. QED.

These are exact identities (no numerical LP, no sign problem for large k), and the balanced tight scales of the F branch are precisely
\[
(\alpha,\beta,\gamma,\mu)=
(2+k/2,3+k/2,3+k/2,4+k/2)/(20+3k).
\]
At the C3-05 R=1 unbalanced barrier, W=Q/M=X^{6/47}; this new premise improves the moment even there, unlike H_k, so the earlier structural 16/47 ceiling is removed from the conditional reduction. This does not establish the improved estimate itself.

## The actual missing induction step

At each fixed k, write θ_k=3/(k+2). Show that the true arithmetic bound K_k implies or can be upgraded to K_{k+1}: replace W^{θ_k} by W^{θ_k (k+2)/(k+3)}, retaining addition of Q. A proof for every k (constants allowed to depend on k and ε) would prove C3(X)≪_ε X^{1/3+ε}, simply choose fixed k with e_k−1/3<ε/2 and use K_k with ε/2. It would not prove the sharper logarithmic conjecture, or existence of infinitely many 3-Carmichael integers.

An ordinary interpolation between the existing bound and a **conjectural** ideal bound S3≪X^ε(Q+J) would only restate the problem; it is not a proof of the step. The challenge is to discover a repeatable arithmetic operation improving W-exponent. The newly identified sparse resonances, stronger full-Korselt CRT, and dual-lattice geometry are candidates for its ingredients.

**Status:** exact algebra/conditional implication PROVED, K_1 PROVED, K_k for k≥2 and self-improving induction OPEN.
