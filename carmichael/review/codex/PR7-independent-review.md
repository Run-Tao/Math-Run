# PR #7 · Independent mathematical checks

30 December 2026. Codex compiled this record from the reports of a separate AI reviewer tasked with finding counterexamples and proof gaps. This is an internal review. External peer review remains pending. Notes 01 and 02 were reviewed at commit 74fb0b341bab224386e54b3d868c9e7e25d25849, note 03 in the working copy before submission.

## [01 · Affine collisions](../../research/codex/C3-Codex-01-affine-collisions.md)

No substantive issue found. The reviewer checked positivity even in the relaxed range $q\le0$, the linear and quadratic eliminations, the $Z=0$ case, proportional or cancelled polynomials and the exceptional slope. At that slope the sum over $(4a,D)$ and the lower bound $D\ge C$ matter. Retain primitivity and $K\le Q$ in the bounded-multiplicity argument at fixed $s$. The review also covered the small-square loss, anchor count, Cauchy step and the three budgets.

## [02 · Divisor projection](../../research/codex/C3-Codex-02-divisor-projection.md)

No substantive issue found under the polynomial-height convention. The reviewer checked the lift modulus $\operatorname{lcm}(s,a^2)$, the zero dividend forcing $b^2\mid z$, the fixed-$(a,b,k)$ argument, signed nonzero $z$ in the pooled count, (5), both example scales and the shift budgets.

**Revision made.** State the polynomial bounds on the prescribed data in (3) and the cutoffs in (5) explicitly. A divisor estimate uniform in $X$ cannot be invoked on an unrestricted integer built to be divisible by every admissible sum.

The reviewer reran the Python and Lean checks for both notes and reported additional finite checks of 22,240 relaxed lines and 26,345 polynomial congruences of degrees 0 through 4.

## [03 · Two integers](../../research/codex/C3-Codex-03-two-integer-moment.md)

No missing sign or pruning case found. The reviewer checked both identities in (1), the small-area factorization, the gcd-weighted $LM$ term and the unique possible centered lift when $D_0\ge5M$. On that complement $e=0$ is impossible. If $T/\Gamma^\sigma<1$ the nonzero small-area range is empty. Factoring the recovered $q$ has divisor cost.

The reviewer separately enumerated 6,828 ordered triples in five boxes, including 390 with all three primitive coordinates long at $\sigma=1$ and 24 surviving both prunings. The signed identities, centered lifts and reconstructed $q$ passed. These additional referee samples differ from the submitted reproducible tests in the three verification logs.

**Open.** The short arc is necessary. Its distribution is unproved. Even the conditional saving $N\preccurlyeq P^{58-2\sigma/3}$ at the critical point needs a uniform neighborhood to affect the global exponent. No claim of a better global bound is approved by this review.

## [04 · Conditional exponent transfer](../../research/codex/C3-Codex-04-conditional-arc-transfer.md)

30 December 2026. The same independent reviewer reran the exact certificate and checked V2.1 §§3–6, 9 and C3-25 §1 at 12ff2129a2. The five margins, range of $G$, raw $F$ fallback, exclusion of the $V,L_1$ branches, interpolation weights and equality witness passed. The horizontal margin $3/70$ exceeds the cutoff loss $5/2000$. The witness at $\sigma=1$ is a boundary point. The conclusion remains conditional on a uniform short-arc estimate. The script now refuses optimized Python runs that would skip assertions.

## [05 · Weighted global graph determinant](../../research/codex/C3-Codex-05-global-graph-determinant.md)

30 December 2026. The same independent AI reviewer tested this restricted theorem against 089d90749c, including C3-98, C3-108 and C3-109. The graph saturation, weighted normal monomials, many-prime valuation bound with excluded rows, bounded leaf degrees, Bézout charges when components differ, low-degree pencil and the split at $T^{4.77}$ passed. The revision to §5 spells out the enlargement of the box for both choices of vertex. The reviewer confirmed that this resolved the neighborhood concern.

In addition to rerunning both companion files successfully, the reviewer separately checked 16,332 vertex instances and 60 nonzero denominator-cleared determinants with 256 positive prime-valuation tests, 208 including bad rows and 25 attaining the lower bound. These finite checks support the identities only. The generic small-gcd region remains open.

## [06 · Joint gap divisors](../../research/codex/C3-Codex-06-gap-residue-products.md)

30 December 2026. The independent reviewer found no required correction. The review covered the content exception at (1,2), prime powers including the even case, the affine lift and its weighted average, overlap accounting and the application of 05 to a graph with different weights. Additional independent tests passed on 17,918 tuples, 3,705 prime-power root counts and 48 nonzero graph minors with 203 positive valuation checks. The claimed threshold concerns the gap product in 06. It does not automatically apply to the larger product in C3-103.

Both submitted scripts were also rerun independently and exited 0. The nine Lean statements are finite identities and inequalities.

## [07 · Mixed norm product](../../research/codex/C3-Codex-07-mixed-norm-threshold.md)

30 December 2026. The independent reviewer passed the threshold $43/20$ on the stated full product. Checks covered the three C3-104 inputs, the use of C3-108 with just $b,c,h$, rational expansions in the lifted lattice, the lower bound on the leading weight, the graph degree between $d$ and $3d$, and all three endpoint margins. The smallest rational margin is $0.00169631372$ before separate deletion losses. Independent additional tests passed on 8,834 actual tuples, including 369 nontrivial derivative gcds and 320 split-edge cases. Both submitted checks were independently rerun and exited 0. These are restricted-sector results. The generic complement remains open.

## [08 · Global modular determinant for mixed pairs](../../research/codex/C3-Codex-08-mixed-pair-separation.md)

31 December 2026. The same independent AI reviewer found no required mathematical correction. The audit checked the signed CRT classes, residual prime powers, factorial and modular divisibility without double counting, polynomial persistence, both cubic and quartic exceptions, first-moment absorption and stability in a neighborhood. It reproduced the eight rational maxima in §4 and the minimum margin $1/168$. Its additional checks covered 3,407 mixed pairs including 665 requiring mixed signs, 1,481 square lifts and 16 nonzero determinants of degrees 3–9.

The submitted Python and Lean files also exited 0 in both runs. The Python categories of 1,476 mixed and 1,496 split-sign pairs can overlap. An initial synthetic test anchor in development failed the unit condition on $Q$ and was replaced by a valid one before the reruns. The seven Lean statements cover finite algebra and inequalities. The separated-moment bound and a global improvement are open.

## [09 · Polynomial single-edge divisors](../../research/codex/C3-Codex-09-polynomial-edge-witnesses.md) and [review of PR #8](PR8-edge-and-energy-audit.md)

31 December 2026. The independent AI reviewer passed the proof including the polynomial-height uniformity, excluded zero resultants, common support in $K(-2a)$ before summing over $k$, the two rank-one cases and the quantitative $T^4$ split for $0<\eta\le2$. Its extra checks used 6,106 tuples and 190,320 modulus cases, including 8,731 simultaneous bad-support cases.

The same reviewer checked the A1 implications and the Theorem 2 repair for PR #8 at 41306cbe53. The least-prime condition now includes equality. The added proof for individual prime powers uses smaller cutoffs, with slack for overlaps and the dual product. Lower bounds for both edge sizes do not follow from upper bounds alone.

The submitted Python and Lean files were rerun independently and exited 0. Python checked 19,420 tuples, 72,580 prime cases and 7,722 prime powers. Lean verified eight finite declarations. These results do not handle the full mixed product at the first-power threshold.

## [10 · Nonlinear mixed threshold](../../research/codex/C3-Codex-10-nonlinear-mixed-threshold.md)

31 December 2026. The independent AI reviewer passed the five overlap and deletion losses, the bad-prime and gap-modulus average, the primitive content bound, the Mahler scaling and the common divisor in the complementary-minor argument. The proof directly handles lines and conics, including zero restriction on $N=0$. The two determinant margins exceed $0.45\delta$ and $0.13$ before separate deletion losses. The critical value $p_*$ is the one identified in Antigravity R3. Equality is open.

Additional reviewer checks covered 6,453 tuples, 2,907 overlaps, 10,954 lattice images and 25,812 conic tests. The submitted Python and Lean files also exited 0 on both runs. They cover 29,559 tuples and seven finite Lean declarations. No new global exponent follows.

## 11 · Thin strips and R5 review · 31 December 2026

An independent AI reviewer attempted to falsify both strip bounds, including the linear restriction of Q, the discriminant on the saturated plane, the sign of the other root, degenerate cyclic references, overlapping labels and the endpoint exponents. The report passed. The note specifies the strict adjacent-ray gain for 0 < δ < 1. The reviewer separately checked 59,268 primitive row incidences and 13,575 line resultants.

Both runs of the submitted Python and Lean checks exited 0 with matching output for 8,027 nonzero reduced rows, 12,400 additional rows, 102 exponent checks and eight Lean declarations. The reviewer also checked [the R5 review](PR10-pencil-review.md), reproduced the four errors in the original Lean draft and compiled the one-line modification. These are restricted estimates. No assertion about generic window occupancy or a new global bound is made.

## 12 · Centered divisor pairs · 31 December 2026

The independent AI review passed the conditional CRT averaging, the arbitrary original-index selections, the reduced-denominator multiplicity, the pointwise removal under $q>t$, and the witness transfer including the cutoff at one. The reviewer separately tested 827 conditional residues, 700 masked products and 10,632 pointwise samples. A second review passed the four-distinct-prime obstruction in §6 after checking aggregation before taking absolute values and the loss from shared primes.

Both runs of the submitted Python and Lean checks exited 0 with matching output. The tests cover 3,074 conditional classes, 2,540 ordered products, 1,025 original-gcd splits and seven Lean declarations. There were 125 retained nonzero projections with $n=L>B$ and six more with $B<n<L$. These checks are finite. The signed estimate for the remainder in (3) is open.

## 13 · Conductor and additive truncation · 31 December 2026

The independent AI reviewer passed the full unit masks, fixed multiplier t, witness multiplicities after dropping z, the two weight cancellations, mixed projections and absorption of large original gcds. The text now spells out why the cutoff in (4) includes conductor one in the retained range. The optional estimate on separate conductor squares is only sufficient. The reviewer's independent finite checks covered 1,386 quotient projections, 4,158 orthogonality tests and 6,625 weight inequalities.

Both runs of the submitted checks exited 0 with matching output for 2,533 projector entries, 6,510 inversions, 55,037 normalization tests and seven Lean declarations. The reduction leaves a signed residual sum whose sampled bound remains unproved.

## 14 · Full-k curve occupancy · 1 January 2027

The independent AI reviewer passed the uniform $K^{3/8}$ result, the $K^{1/3}$ estimate off the exceptional set, and the geometrically rational case. The review covered the applicability of the weighted determinant and normalization arguments, the content bound in characteristic two, equal valuations and the margin of $1/250$ in the last projection. The note now explicitly takes the input equation primitive and lists all three top monomials at weights $(2,1)$.

Independent stress tests covered 27,742 primitive projections including 4,984 even contents and 1,009 valuation ties, 130,438 residue counts and 2,702 interpolation tests. Both runs of the submitted Python and Lean files exited 0 with matching output. The scripts include 6,454 primitive cubic tests, 1,118 actual factor-pair incidences and nine finite Lean identities or inequalities. Constructing an adequately small curve cover remains open.

## 15 · Harmonic cone windows · 1 January 2027

**PASS for the six restricted absolute estimates.** The independent mathematical AI reviewer checked the comparison with Antigravity R5, both ranges of the shared factor, positivity before dropping masks, aggregation of $d=gq_i$ with divisor multiplicity, the two Fourier regimes, the mixed pair energy and the square degeneracies. The analytic reduction and ordinary fourth moment are inputs from C3-171 and C3-177.

A separate second pass covered §7, in particular the completion with a real linear phase in (5), the order of the two thresholds, taking minima of whole count bounds and the interpolation at small $N$. The reviewer confirmed the stronger full-product cutoff $T^{32/11-20\delta/33-\eta}$ for the stated range of parameters.

The initial Python and Lean runs matched the record independently. After §7 the expanded Python script again matched, including 192 endpoint inequalities and 42,540 hits in 147,456 simultaneous tests. The Lean source stayed unchanged with nine finite results. The simultaneous tests check necessary conditions only. Neither the analytic estimates nor the signed complement have been formally verified. The signed complement remains open.

## 16 · First-residue pair surfaces · 1 January 2027

**PASS for the single term and the polynomially restricted pair energies.** The independent mathematical AI reviewer checked the sign and lifts, the use of the same multiplier throughout, the two orders of summation, the determinant argument, both basepoint tests and the replacement of real coefficients by small integral coefficients. The estimate allowing outer-label dependence reaches the specified pair budget at $d=1/2$.

The Python and Lean runs independently exited 0 with matching output, including 12 finite Lean results. Additional independent tests checked 180 determinants for the asserted divisibility. Of these, 70 attained the valuation lower bound and one vanished. The checks do not formalize the energy proof. A cover of generic unequal pairs is missing, and a common-frequency mask cannot be inserted before separating the two sums.

## 17 · Conics and moving sections · 1 January 2027

**PASS after specifying the coordinates for the height estimate.** The first-residue $1/4$ and $2/7$ estimates reproduce C3-289. The independent AI reviewer passed the alternative conic proof by the divisor $h$, signed factor recovery, and the height and complementary-minor estimates for moving sections. The reviewer flagged the ambiguity of a box specified only by side lengths in (11). The statement now explicitly uses $|b|,|c|\ll B$, as required by the proof, and gives the translated-parabola counterexample. The applications already meet the restriction.

Both verification programs independently exited 0 with matching output. The 12 finite Lean results include the corrected sign in the fixed-minimum identity. Neither the determinant argument nor any sufficient covering theorem is formally verified.

## 18 · Proper loci on the integer equation · 1 January 2027

**PASS with the explicit proper-locus hypothesis.** The independent AI reviewer checked the real-coefficient substitution and whole levels, the change between the two integer parameters, the classification of the constant and quadratic graphs, and the two scale bounds. The gcd loss from a nonunit multiplier is retained. The $2/7$ bound covers the stated regular first residues and fixed minima. Whole levels and complete lifts are included in the $1/3$ bound on a proper locus.

The independent Python and Lean runs exited 0 and matched the submitted record. All three enumeration orders recovered the same 1,146 full tuples. The 12 finite Lean results do not formalize the counting proof. The full unrestricted endpoint does not follow.

## 19 · Center determinant lists · 1 January 2027

**PASS for the actual scale and restricted near-pair counts.** The independent AI reviewer passed the stronger actual first moment, anchor multiplicities, the common rational approximation at each determinant, the short-product argument and all three dyadic estimates in (9). Only the common-window term $1/D+\rho$ uses Dot C3-290. The final range comparison now specifies the adjacent ray and its variance budget.

Independent Python and Lean runs exited 0 with matched output, including 13 finite Lean results. The finite checks do not establish asymptotic counts. A bound for the remaining centered variance is missing.
