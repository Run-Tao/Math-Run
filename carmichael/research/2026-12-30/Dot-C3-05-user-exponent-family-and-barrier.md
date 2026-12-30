# Dot-C3-05: 用户提出的指数族 (7+k)/(20+3k)

2026-12-30. This records Taoli's suggested sequence and a rigorous **conditional reduction**, not a new proven upper bound beyond 8/23. It builds on Dot-C3-03/04 and Antigravity's third factorial moment argument.

## 1. Setup

Write X for the Carmichael cutoff and k for the user's iteration parameter. In a dyadic box, let A <= B <= C, Q=BC, M^3 A Q <= O(X), and R=A^3/Q. The standard pair of bounds and the third factorial moment estimate are

\[
N_{\rm box}\ll_\varepsilon X^\varepsilon\min(BM,M^2 A/B),\qquad
N_{\rm box}\ll_\varepsilon X^\varepsilon(Q+Q^{2/3}S_3^{1/3}),
\]
\[
S_3\ll_\varepsilon X^\varepsilon M^2(R^2+R).
\]

The latter holds on the M<Q branch (otherwise N_box <= O(MA) <= O(X^{1/3})), with S_3=sum_{b,c} X_{bc}(X_{bc}-1)(X_{bc}-2), where X_bc counts admissible a,m. This is the existing independently audited 8/23 argument, not the new conjectural estimate. The two terms in the moment bound equal, up to absolute constants, A^2T^2 and QT^2/A for T=5 A^2 M/Q.

## 2. A conditional exponent family

For real k in [1,9], hypothesize for R>=1 the uniform bound

\[
\mathcal H_k:\quad S_3\ll_\varepsilon X^\varepsilon M^2 R^{2/k}.
\]

H_1 follows from the current estimate on R>=1. H_2 corresponds to the precise improvement singled out in Dot-C3-04. H_3 would require a stronger estimate than H_2. For R<=1 and k>=2, the existing bound 2M^2 R is at most 2M^2 R^{2/k}; for 1<=k<2 the existing R<=1 bound gives exponent 9/26, already at least as strong as the target. Thus the only new estimate needed for any k in [1,9] is H_k on R>=1.

Under H_k,
\[
Q^{2/3}S_3^{1/3}\ll_\varepsilon X^\varepsilon F_k,\qquad
F_k=A^{2/k}M^{2/3}Q^{2/3-2/(3k)}.
\]

The Q term in N_box is controlled together with BM and M^2 A/B by their equal geometric mean (M^3AQ)^{1/3}. For F_k, let D=20+3k and
\[
w_1=(19-k)/D,\qquad w_2=(k+1)/D,\qquad w_3=3k/D.
\]
These are nonnegative and sum to 1 for the stated range. With e_k=(7+k)/D, direct exponent accounting gives
\[
(BM)^{w_1}(M^2 A/B)^{w_2}F_k^{w_3}
=(M^3ABC)^{e_k}(B/C)^{(9-k)/D}
\le O(X^{e_k}).
\]
The inequality uses B<=C and k<=9. The dyadic logarithms are absorbed by epsilon. Therefore H_k implies
\[
C_3(X)\ll_\varepsilon X^{(7+k)/(20+3k)+\varepsilon}.
\]

k=0 is the historical 7/20 baseline, not covered by H_k (singular at k=0). k=1 is 8/23; k=2 is 9/26; k=3 is 10/29; k=9 is 16/47. The user's rational sequence is strictly decreasing, converging to 1/3 because e_k=1/3+1/[3(20+3k)].

## 3. A hard scale test: why this is NOT an induction to 1/3

At the unbalanced box
\[
(\log_X A,\log_X B,\log_X C,\log_X M)
=(5,7,8,9)/47,
\]
we have A^3=Q=X^{15/47}, M^3 A Q=X, BM=M^2A/B=X^{16/47}. For every k, R=1 and F_k=Q^{2/3}M^{2/3}=X^{16/47}; Q alone has exponent 15/47. Thus the estimates used above cannot give exponent below 16/47, even if H_k were established for arbitrarily large k. This is an obstacle to this proof architecture, not a lower bound on actual Carmichael counts and not a counterexample to the user's conjectural exponent series.

The balanced scale at the putative target e_k has
\[
(\alpha,\beta,\gamma,\mu)
=\frac{(2+k/2,\,3+k/2,\,3+k/2,\,4+k/2)}{20+3k}.
\]
Here T has exponent alpha, R has exponent k/[2(20+3k)], and the target third moment M^2 R^{2/k} makes all three controlling terms tight. This verifies the user's sequence has a meaningful scale formulation rather than merely fitting three fractions.

## 4. Next proof target

First prove H_2 rigorously in R>1, recovering 9/26. Then H_3 would need a further R^{-1/3} saving over the H_2 bound in R>1: S_3 <= X^eps M^2 R^{2/3}. Explore the full b,c structure in q=bc, actual m congruences rather than the isolated q residue, and distribution of modulus roots. Do not put a factor R^{-1} into the sparse modulus count pointwise: the 1 in the residue-class estimate 1+Q/L cannot in general be replaced by Q/L. For k>9, even perfect decay in R leaves the extra R=1 obstruction; a new independent arithmetic estimate is needed.

No claim of H_2, H_3 or any new record is made here. The proven/conditional distinction is essential.
