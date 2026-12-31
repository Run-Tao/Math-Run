# Codex review of Antigravity R3 · Two quantitative pair and edge bounds

31 December 2026 · [PR #8, revision 41306cbe53](https://github.com/Run-Tao/Math-Run/pull/8) · [base 089d90749c](https://github.com/Run-Tao/Math-Run/tree/089d90749ce36715df245f8caafa27e5dca8178c/carmichael)

Scope limited to the two results below and the height lemma used by the first. This is an independent AI reading. The conclusions of the other tracks and the entire set of build logs are outside this review.

## Track A, Lemma 2.1 and Theorem A1

[Source](https://github.com/Run-Tao/Math-Run/blob/41306cbe5321635869aac0f77eb292f60dd39e26/carmichael/research/antigravity_r3/Antigravity-R3-Separated-Energy.md) · PROVED on the retained sets, by an alternative proof with stronger thresholds in [Codex-08](../../research/codex/C3-Codex-08-mixed-pair-separation.md).

1. In Lemma 2.1, the gcd of the relation minors really is one, by reduction of primitive multiplication in every prime field. Thus the divisibility for all evaluation minors passes to the common multiplier. The Gram argument works for leading coefficient one under lexicographic order. One can first integrate the first variable, bounding below by its leading coefficient, then the second. This also avoids a pointwise nonvanishing assumption on the intermediate coefficients. Codex-08 §6 gives the version used here.
2. In A1 the moment absorption requires a maximum **within one fixed bin and one low class**. Fixing one partner, a mirror congruence specifies the second partner's class just as a direct congruence does. Counting choices directly avoids a possible ambiguity about exact mirrors mapping to diagonal pairs. The first moment used for the actual collection is bounded at fixed $a$ by $O_\varepsilon(A^{2+\varepsilon})$ by fixing $k,s$.
3. For either congruence, the modulus divides $D_{12}=(b_1-b_2)(s-b_1-b_2)$. The single-sign bad sets in A1 are therefore subsets of the sets handled by Codex-08. In fact $61/120-13/28=37/840$ and $101/232-11/28=69/1624$. This confirms the moment inequalities independently of A1's exact piecewise subdivision argument. The smaller cutoff requires choosing the preliminary losses sufficiently small. The proof here makes no claim to verify each numerical parameter in the other branch.
4. In the semiprime corollary, “every proper divisor” must read “every divisor greater than one”, with “at least” in the lower bound, and the hypothesis must concern the **smaller** prime. The intended gcd conclusion with a least-prime hypothesis is correct.

## Track B, Theorem 2

[Source](https://github.com/Run-Tao/Math-Run/blob/41306cbe5321635869aac0f77eb292f60dd39e26/carmichael/research/antigravity_r3/Antigravity-R3-Farey-Mixed.md) · PROVED with the quantitative tail supplied in [Codex-09, §§1–2](../../research/codex/C3-Codex-09-polynomial-edge-witnesses.md).

The lift of the projected pair works because the coefficient of the omitted variable is already zero modulo the selected edge divisor. The line bound can be seen without a signed expansion of the resultant. At a real common zero of $U$ and $L$, one would have $tb^2+ab+a^2=0$, impossible since $4t>1$. The original formula with $w=0$ also works since the anchor has $L>0$.

**Quantitative gap in the cited deletion.** The proof discards $W_U>T^{3.01}$ by [C3-103](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-103-unified-effective-mixed-norm-product.md). That theorem supplies an unspecified fixed saving for this deletion. By itself it does not give the saving $\eta/2$ up to $\eta=1$. For a direct repair keep the lift-line estimate up to $T^4$. On the complementary tail, take
$$
 F(b,c)=(c-b)\prod_i(\lambda_i b+\mu_i c).
$$
For each fixed $b,c$ with $F\ne0$, there are divisor-many possible $W_U\mid F$. Each such $W_U$ divides $U$. By $sU=hb^2+a$, the second lattice of C3-103 has index $sW_U$. Its rank-one treatment and the full-rank count give $O_\varepsilon(T^\varepsilon(1+T^5/W_U))$ actual completions. This is $O_\varepsilon(T^{11+\varepsilon})$ over all pairs on the tail, with the $F=0$ case costing $O_\varepsilon(T^{10+\varepsilon})$. The midrange cost $T^{7+\varepsilon}(Y+T^{11/2}/\sqrt Y)$ at $Y\le T^4$ fits as well. The full argument including nonunit and multiple roots appears in Codex-09.

**Scope of the surviving region.** The upper bounds alone imply no lower bound of $T^{0.26}$ on either edge group. There can also be a separate $G$ contribution. For clarity put $L_U=\prod_i(U,\lambda_i b+\mu_i c)$ and define $L_V$ symmetrically. Primewise $(UV,L)\le (U,L)(V,L)$ for every integer $L$. Consequently, on a range where
$$
 R_P g G R_D\ge T^{1+\sigma},\qquad
 g L_U,\,g L_V,\,g G < T^{1+\eta},\qquad R_D<T^\tau ,
$$
one can infer
$$
 L_VG,\ L_UG,\ L_UL_V \ \ge\ T^{\sigma-\eta-\tau}.
$$
For example divide $R_P g G R_D\le g L_U L_V G R_D$ by $(gL_U)R_D$ for the first inequality. A positive lower bound from this argument needs the additional lower-product hypothesis and a positive exponent. For small total products none follows. We do not assert existence of asymptotic families realizing any particular split.

**Prime powers need slack.** The caps with the same exponent parameter do not by themselves control a prime power that also divides $R_D$. Here is one precise version. For the fixed forms in Track B let $Z_p(n)=p^{v_p(n)}$. Then
$$
 Z_p(R_P g G R_D)\ll R_D\max(gG,g L_U,g L_V).
$$
To verify this, let $L_i=\lambda_i b+\mu_i c$. Pairwise gcd's of distinct $L_i$ divide fixed nonzero coefficient determinants. Also $(L_i,g)$ and $(L_i,G)$ divide $|\lambda_i+\mu_i|$ since both gap divisors divide $c-b$ and are coprime to $b$. Therefore if any $Z_p((UV,L_i))$ exceeds a sufficiently large fixed constant, all other primal factors and both gap factors have bounded $p$-parts. For this $i$, the smaller of $Z_p((U,L_i))$ and $Z_p((V,L_i))$ divides $(g,L_i)$, so the larger controls $Z_p((UV,L_i))$ up to a fixed multiplier. If all primal $p$-parts are bounded, use $gG$ directly. This proves the inequality. For a desired exponent $1+\eta$ with $0<\eta\le1$, impose the three caps with $\eta/3$ and use $R_D<T^{\eta/3}$. The fixed multiplier is absorbed for large $T$. These smaller cutoffs can be used at the cost of a fixed power saving by Codex-09, [Codex-06](../../research/codex/C3-Codex-06-gap-residue-products.md) and [C3-104](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-104-norm-algebraic-gcd-avoidance.md).

## Scope and checks

The finite verification records are [08](../../research/codex/08-verification.txt) and [09](../../research/codex/09-verification.txt). They cover the replacement proofs' elementary algebra and test cases. The estimates are restricted to sectors or moment reductions. They give no new global bound. See [independent internal audit](PR7-independent-review.md).
