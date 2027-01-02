# Independent audit: Codex PR 14 integral persistent-curve determinant and global exponent transfer

2 January 2027. This record audits the pinned [PR 14 proof snapshot](https://github.com/Run-Tao/Math-Run/commit/d26cdc87c66c5d310f7da3adf34d004b37a55105), not an unversioned draft or an endorsement of external peer review. Original source remains in its separate collaboration branch. Main was not modified.

## Result and status

Under the inherited normalization, divisor bounds, relaxed third-moment estimate, and legacy square-sieve inputs explicitly listed in Codex 27–29, the newly derived persistent-curve estimate and finite global transfer internally support
[
 C_3(X)\ll_\varepsilon X^{29/86+\varepsilon},\quad 29/86=1/3+1/258,
]
and the fixed-budget limiting exponent (104208155/309034224\approx0.337205872059), with arbitrary epsilon losses. The prior PR 11 candidate was (179/528=1/3+1/176). The strict-margin exponent gain is (41/22704). These are internal proof candidates requiring external mathematical peer review; the 1/3 endpoint remains open.

## Independently checked analytic delta

- Codex 28: the exact integral substitution (QR=Dy+E), removing exactly the multiplicity power (Q^r), preserves primitivity as specified and absolute irreducibility after localization. The scaled substitution gives the stated transformed coefficient-height lower bound. For primes dividing (D), the grouped local basis is saturated via its distinct Laurent monomials modulo the prime; the relation-space basis also requires the scalar (D^{-j}). The exterior complement identity gives the resulting divisor (D^{b(d,n)-b(d-l,n-j)-jb'}), at least (D^{ln(n+1)/2}) by telescoping, with no spurious double count of the arithmetic gain. The archimedean complementary minors, ordinary smooth-class prime determinant and bounded-degree Bezout step yield the local exponent. The repeated rational-root height induction, including the equality case of the leading coefficient, preserves all required derivative divisibilities.
- Codex 29: normalization, third-moment union, raw and optimized legacy sieve domain, signed sieve applicability and exact regions were checked against the inherited notes. The new result does not rely on C3-411, which improves some local estimates but leaves the binding corner. Surface refinement counts nonpersistent intersections at the stated budget and persistent bounded-degree rational factors at the stated root-factor multiplicity. The fixed x/y, non-basepoint, rational graph and bounded-degree cases are genuinely covered, including the positive part of the (K-\beta) cost. 
- For each of 6,370 curve types, the finite program selects a valid common affine height lower bound across all vertices; its interpolation acts on the width, not on an unjustified pointwise minimum. The independent uncut-region checker tests the same conditions from finite differences of dimension polynomials and explicitly samples quotient minors. At 29/86 the finite inequalities have strict margin; at the limiting target, epsilon permits arbitrary small determinant losses.

The independent analytic reviewer and root found no fatal error in the new analytic delta under these stated inputs. This is a mathematical cross-check by AI, not a human referee report. It is not a complete Lean formalization of the analytic proof.

## Reproduction

The following four programs were rerun independently on the local source, whose git object hashes were matched to the pinned public snapshot, and each returned exit code 0:

- `check_signed_box.py`
- `check_pr11_recut.py`
- `check_integral_transfer.py`
- `check_curve_quotient.py`

The two finite transfer programs cover 6,370 types independently. The first reports 6,487 checked refinements and surface/large-degree slacks, with or without C3-411; the second uses 14 vertices in its uncut union and checks 27 explicit quotient determinant examples. The maximum curve-minus-budget at 29/86 is strictly negative, and equals zero at the fixed-budget limit. Lean 4.19.0 was also rerun on `C3IntegralQuotient.lean`; the declarations `first`, `limiting`, `opposite_slopes` and `examples` reported no axioms and exit code 0. This certifies only those finite statements.

See [Codex 28](https://github.com/Run-Tao/Math-Run/blob/d26cdc87c66c5d310f7da3adf34d004b37a55105/carmichael/research/codex/C3-Codex-28-integral-curve-quotient.md), [Codex 29](https://github.com/Run-Tao/Math-Run/blob/d26cdc87c66c5d310f7da3adf34d004b37a55105/carmichael/research/codex/C3-Codex-29-global-transfer.md), and [the pinned reproduction record](https://github.com/Run-Tao/Math-Run/blob/d26cdc87c66c5d310f7da3adf34d004b37a55105/carmichael/research/codex/29-verification.txt).

## Remaining endpoint

The fixed-budget limiting corner has the critical multiplicity-three type (6,3,3,3,6). A new lower-height or coefficient rarity mechanism would be needed for additional improvement. Separately the nonpersistent surface near balance requires an actual noncollinear low-gcd factorial triple estimate (L(G)\ll_\varepsilon X^{1+\varepsilon}/(BC)^2), with the complete integer congruences retained. Neither follows from the certified finite transfer. No proof of (1/3) is claimed.
