# C3 Research Swarm — Round 4 (2026-12-30)

Goal: prove a repeatable method toward C3(X) = O_epsilon(X^(1/3+epsilon)), not fit a specified fraction sequence.

## Verified baseline

- Antigravity Round 1: 8/23 elementary third moment, internally audited.
- Dot Round 2: 9/26 full affine lattice, two independent audits.
- Dot Round 3: 58/169 uniform square sieve, independent blind audit, precise arithmetic certificate. The strongest theorem remains an internal candidate pending external review. See [C3-14](Dot-C3-14-uniform-square-sieve-58-over-169.md).
- English working paper: v1 (9/26) delivered; v2 (58/169) in production. No public release.

## Parallel work

| Role | Assignment | Current checkpoint |
|---|---|---|
| Leader / integration | Validate claims, combine bounds, update manuscript and repository | 58/169 proof integrated; new candidate branches must beat it globally |
| Moduli-mean analyst | Average h,k jointly; near-collisions and Kloosterman fractions | Exact nonzero difference gives a divisor bound; positive Fejér zero-mode still too large |
| Joint square-sieve analyst | Complete joint Fourier, mixed h/k/s, probe costs | Prime-modulus O(p) complete transform; no global saving yet |
| Iteration/geometric analyst | New projections, recursive full equation, noncircular limit mechanism | Imaginary quadratic product identity; counting gain open |
| Formal verifier | Lean exact integer-scaled exponent inequalities and duals | Working, no claim to formalize analytic proof |
| Research writer | English paper v2, self-contained proof and reproducible exact appendix | Compiling and checking |

All research roles should share verified lemmas directly, critique one another's key assumptions, and avoid duplicated work. The leader labels results PROVED (internal), CONDITIONAL, FINITE or OPEN. The proof of any stronger exponent needs an independent adversarial check, then an exact global parameter check; no unsupported extrapolation or public priority claim.

## Current mathematical obstacle

At A=T^4, B=C=T^5, M=T^7, H=T^6, K=T^3, X=T^35, the candidate density per fixed h,k and the complete inverse-sum error are both T^3. Even zero auxiliary probe cost leaves T^12, exponent 12/35. Joint cancellation across the moduli, or a new arithmetic projection exploiting the full equation, is necessary. No claim to an induction yet.

A useful test of an iterative proposal is that it must improve this bottleneck while controlling all other feasible dyadic boxes. An arbitrary decreasing sequence of rational numbers does not establish a sequence of theorems.
