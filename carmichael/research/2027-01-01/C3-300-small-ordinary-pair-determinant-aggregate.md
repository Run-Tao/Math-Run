# C3-300: Actual ordinary-pair aggregate for small signed determinants

January 1, 2027. Restricted actual-edge consequence of the exact determinant in C3-239, Section 5. The identity itself is not new: C3-239 already states it, its nonvanishing, and its factored form, in the relaxed (q,s) graph. The aggregate below uses the true q=bc sample and is not a bound in the relaxed graph where s varies independently. No generic large-determinant count or global exponent change is claimed.

## 1. Definitions and exact identity

Use pairwise-coprime positive unit labels a~A, b,c~B, A<=B, q=bc~B^2, s=b+c~B, m~M, k~K=M/A, rho=A/B. Set h=ak-m~H_c=M rho and W=1+k a^2. Each actual incidence satisfies

    h(q+a s)=W s+a.

Consider two distinct a,a' in a common actual edge (b,c), with their actual short digits m,k and m',k'. Put Delta=a'-a (signed), W'=1+k' a'^2 and

    w=h(a'h'-W')-h'(a h-W).

This is the signed D_h of C3-239 (with its delta_a=-Delta). The two core equations give

    s w=a'h-a h',
    q w=aa'(m-m')+Delta.                                  (1)

In particular w is nonzero for distinct labels: if w=0, the second equation would force aa' to divide Delta, impossible for 0<|Delta|<aa'. The first equation gives |w|<<A H_c/B=M rho^2.

For comparison, orient a'>a and put C=W+Delta h>0. The identities imply

    C h'-W'h=w,
    (W+Delta h)(W'-Delta h')=WW'-Delta w.                    (2)

Thus for fixed (a,k),(a',k'),w there are divisor-many possible h, h': the right side is nonzero on the actual positive sample, since W'-Delta h'= (W'-a'h')+a h'>0. The positive first term W dominates fixed height issues, and all relevant integers have polynomial height. The nonzero w determines s through (1), then q via the core equation, then b,c. This gives at most X^epsilon(1+M rho^2) true edges for fixed full-digit vertex pair if one sums all allowed w. This direct consequence alone is not sufficient for the moment target.

## 2. Global small-w actual pair bound

Let W0>=1 (polynomial height). The total number of ordered distinct ordinary label pairs sharing an actual edge and satisfying 0<|w|<=W0 obeys

    P_small(W0) <= X^epsilon B^2 W0.                       (3)

Proof 1 (fixed determinant, all overlaps). For fixed a,a', q is a unit modulo aa', so (1) gives the exact gcd constraint

    gcd(w,aa')=gcd(Delta,aa')=:g0.

Thus the signed nonzero w in range have O(W0/g0) possibilities, with none if W0<g0. For each such w divide q w≡Delta mod aa' by g0. The coefficient w/g0 is now a unit modulo aa'/g0, hence q is in one residue class modulo aa'/g0. In its O(B^2)-length interval there are O(1+B^2 g0/A^2) <= O(rho^{-2}g0) possible q. Each positive q has divisor-many actual b,c factorizations, so s=b+c is fixed by each; we do not count B possible independent s. Each fixed a and actual b,c supports at most one short k (the divisor modulus q+a s is much larger than K and coprime to a^2 s), and then m is unique. The same holds for a'. Thus each fixed a,a' contributes at most X^epsilon W0 rho^{-2}. Summing O(A^2) label pairs proves (3). No coprimality between a and a' was assumed.

Proof 2 (equivalent short-m difference consequence). By (1) and W0>=1, |m-m'|<=O(W0 rho^{-2}). For every such signed integer difference d, fixed a,a' give q|aa' d+Delta, a nonzero polynomial-height integer (distinct a makes it impossible to vanish). Thus divisor-many q and actual edges per d. Summing over d and labels yields (3). This proof makes clear that the new quantitative routing is the combination of the C3-239 determinant identity with the true factor-pair sample; it is not an algebraic novelty.

If impose additionally |a-a'|<=L_a where 1<=L_a<=A, the number of label pairs is O(A L_a) rather than O(A^2), and both proofs give

    P_small(W0,L_a) <= X^epsilon B^2 W0 L_a/A.               (4)

The elementary pigeonhole over a-cells can lose the reciprocal of this additional factor; no generic high-fiber improvement is claimed from (4) alone.

## 3. Scope and endpoint transfer

The actual ordinary pair budget is

    M^2 rho^(2/3).

Formula (3) removes its small-w part at the endpoint-compatible threshold

    W0 <= M^2 rho^(2/3)/B^2 = K^2 rho^(8/3).

On adjacent T21 boxes A=T^(3-delta), B=T^3, M=T^(4+delta/3), K=T^(1+4delta/3), this threshold is exactly T^2; the unrestricted |w| scale is M rho^2=T^(4-5delta/3), genuinely larger. A power-strict smaller W0 gives a strict sector saving. As usual, a fiber with a fixed positive fraction of its ordered pairs in this small determinant sector has its entire degree countable at the pair budget, by Cauchy over O(B^2) actual edges; other fibers retain the complementary pairs.

The C3-239 close-k criterion targets P_D <= X^epsilon MB D K^{-eta} for pairs with 1<=|k-k'|<=C D (D=K^gamma). For its actual-edge version, (3) controls the portion with

    W0 <= K rho D K^{-eta}.

This is only a sectional input to that criterion: no argument forces the generic close-k pairs into such a small determinant range, nor does it transfer to its relaxed outer graph.

## Scope of prior comparison

C3-239 Section 5 gives (1)-(2) and nonvanishing in the exact-digit relaxed graph. C3-254 concerns low common lcm of a,a',s, and C3-262 concerns sparse digit moves across two different rows; neither is the actual q-only short-determinant aggregate (3). Formula (3) can be viewed as the immediate actual factorization consequence of a short m-difference range, not as an independent arithmetic density factor. Do not multiply it by the equivalent q-divisibility estimate. The large-|w| or large-|m-m'| generic part is open.

## Independent audit

The arithmetic reviewer independently passed the actual q-factorization count, gcd cancellation with overlapping labels, nonvanishing, and the scale transfer. The coordinator independently checked both equivalent counts and their scope. This is a consequence of C3-239, not a new determinant identity; no human external review or global endpoint is claimed.
