# C₃ handoff · 2 January 2027 · integral curve transfer

**Start with [the global proof](C3-Codex-29-global-transfer.md) and [the local determinant](C3-Codex-28-integral-curve-quotient.md).** This is [draft PR #14](https://github.com/Run-Tao/Math-Run/pull/14), starting from main 7944c68f42. The proof and executable checks are pinned at [d26cdc87c6](https://github.com/Run-Tao/Math-Run/commit/d26cdc87c66c5d310f7da3adf34d004b37a55105). The branch is for review. No change to main and no external peer review.

## What changed

The whole-box proof candidate gives $29/86=1/3+1/258$ with strict finite margins. The limiting certificate gives $104208155/309034224$ with arbitrary $X^\epsilon$ losses. Compared with [PR #11](https://github.com/Run-Tao/Math-Run/pull/11), the first gain is $41/22704$. Both certificates remain valid with the C3-411 cut switched off. [Note 27](C3-Codex-27-signed-sieve-audit.md) gives the independent sieve proof and old-budget audit. In original box logs the new estimate is $2\mu+5(\alpha-\beta)/4+\max(0,\gamma-\alpha-\mu+\beta)$. Never transfer its HB or $v_{78}$ values as a global bound.

The key new step is to use the $x,R$ basis on a **curve** as well as on the surface. In Note 28 §2, omitting the normalization by $D^j$ on the entire subspace of relations would overcount the arithmetic gain. At primes dividing $D$ the Laurent reduction is injective. Check this and the induction on $P_j$ in §4 first. For the global transfer use $K=\mu-\alpha$ for the **log** of $k$, and explicitly pay $\max(0,K-\beta)$ on the rational graph branch. Each chosen height lower bound must hold across the entire polytope for its type.

## Where to continue

1. At $v(z)=(1/7-3(z-1/3),1/7,1/7,z-1/7)$, the doubled surface and the type $(i,j,r,f,n_0)=(6,3,3,3,6)$ both bind at $z_*$. The active input is $H=3K+6u+\beta-6(\gamma-\alpha)$, the case where $\zeta$ differs from the leading coefficient. Look for another congruence from the lower coefficients of $G$, or a count of centers admitting these low heights. Merely moving the width cannot beat the two opposite slopes.
2. For $1/3$ there is a separate nonpersistent surface obstruction. Reopen [Note 26 (2)](https://github.com/Run-Tao/Math-Run/blob/44010337bf3b9ddeb041867914746d82f9b17d6b/carmichael/research/codex/C3-Codex-26-low-gcd-transfer.md) after [Antigravity R6](https://github.com/Run-Tao/Math-Run/pull/13) removes collinear triples. Seek $L(G)\ll_\epsilon X^{1+\epsilon}/(BC)^2$ for the noncollinear genuine completions with the box-dependent cutoff. Retain all three $m_i bc\equiv-(b+c)\bmod a_i$. Bounding the number of single completions does not give this factorial moment.
3. [Dot C3-425](https://github.com/Run-Tao/Math-Run/blob/5d82118592b6c302fd507baa591a2b72b8201285/carmichael/research/2027-01-02/C3-425-worst-vertex-quartic-second-root-projection.md) improves parts of the earlier smooth quartic analysis. Its middle-root exception is separate from the new multiplicity-three obstruction. [C3-427](https://github.com/Run-Tao/Math-Run/blob/5d82118592b6c302fd507baa591a2b72b8201285/carmichael/research/2027-01-02/C3-427-reciprocal-Farey-cell-contraction.md) leaves a signed off-diagonal on distinct cells.
4. [Gemini and local archives](https://github.com/Run-Tao/Math-Run/pull/12) include historical labels. Read [C3-410](https://github.com/Run-Tao/Math-Run/blob/8c4bd3f5e199e767fa9ef8100aaa83a9dfa78215/carmichael/research/2027-01-02/C3-410-gemini-far-gap-balanced-box-audit.md) for f0c8862, and [C3-428](https://github.com/Run-Tao/Math-Run/blob/5d82118592b6c302fd507baa591a2b72b8201285/carmichael/research/2027-01-02/C3-428-gemini-v2-far-gap-tail-audit.md) for a47d0fc, which supersedes 3e1d011. At balance the large-divisor tail fits for $D_1\ge\max(D_0,\sqrt{L/A})$. For the low divisors separate both factor weights by Mellin inversion. In a squared sum retain all $d,d'$ with $\alpha(d)\overline{\alpha(d')}$, or pay for Minkowski. The exact frequency substitution does not prove the full moving-amplitude Voronoi transfer.

## Reproduction and review status

From this directory, the first two programs reproduce the local algebra and PR #11 recut. The next two check the new global transfer independently. The last command covers only selected integer equalities and inequalities.

~~~text
python -I -B check_signed_box.py
python -I -B check_pr11_recut.py
python -I -B check_integral_transfer.py
python -I -B check_curve_quotient.py
lean C3IntegralQuotient.lean
~~~

[Local and legacy checks](27-verification.txt) · [New transfer and Lean](29-verification.txt). Independent AI review passed on the two proof steps and the three principal Python programs. The second global check clips two larger regions, takes finite differences of the original dimension polynomials and tests 27 explicit quotient determinants. There is no Lean formalization of the analytic proof. The unconditional $1/3$ problem remains open.
