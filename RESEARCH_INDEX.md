# Research index / 研究成果索引
Updated 2 January 2027. This index distinguishes proof candidates, restricted unconditional lemmas, conditional reductions, finite checks, and unreviewed collaboration submissions. AI cross-review does not imply external human peer review. All original branches, commits and historical files are retained.

## 1. Global result and target
- [PR #19 joint leading-column reconstruction](https://github.com/Run-Tao/Math-Run/pull/19) (Notes 35–36): **`94/279 + ε = 1/3 + 1/279 + ε`**, strict candidate relative to earlier analytical inputs; fixed-budget limiting candidate `18612027353/55242899068`. Both highest columns jointly recover labels and centers; the [independent scoped audit](carmichael/review/codex/PR19-joint-center-scoped-audit.md) includes actual reruns of the finite certificates for 29,155 types and checks of the restricted progression and short-k triple reducers. The draft is preserved, not merged into main. External review and the endpoint remain incomplete.
- [Previous dyadic sparse odd-center transfer](carmichael/research/2027-01-02/C3-sparse-odd-center-dyadic-281-over-834.md): **`281/834 + ε = 1/3 + 1/278 + ε`**, conditional on inherited analytical inputs. The sharpened count of exceptional centers is `O(X^{2κ})` per physical pair; the [exact Python certificate](carmichael/research/2027-01-02/check_sparse_center_281_834.py) and [independent BigInt certificate](carmichael/review/codex/check_sparse_center_281_834_independent.cjs) pass 24,464 types on the original four-region cover. [Scoped internal audit](carmichael/review/codex/sparse-center-281-834-audit.md). Neither external review nor the 1/3 endpoint is complete; no new Lean verification claimed.
- [Previous sparse odd-center height and global transfer](carmichael/research/2027-01-02/C3-sparse-odd-center-278-over-825.md): **`278/825 + ε = 1/3 + 1/275 + ε`**, conditional on inherited PR14/PR16 analytical inputs. Low-height leading columns of odd degrees 7 and 9 force a sparse set of short-window centers; the [exact Python certificate](carmichael/research/2027-01-02/check_sparse_center_278_825.py) and [independent BigInt certificate](carmichael/review/codex/check_sparse_center_278_825_independent.cjs) pass all 24,464 types on the original four-region cover. [Scoped internal audit](carmichael/review/codex/sparse-center-278-825-audit.md); external review and the endpoint remain open. No new Lean verification claimed.
- [PR #16 previous two-jet global candidate](https://github.com/Run-Tao/Math-Run/pull/16) (Codex Notes 30 and 34), [independent scoped audit](carmichael/review/codex/PR16-scoped-lattice-two-jet-transfer-audit.md), [independent finite clipping reproduction](carmichael/review/codex/check_pr16_two_jet_clipping.py): **`277/822 + ε = 1/3 + 1/274 + ε`**, indicated fixed-budget limit `4000870140/11872675367 + ε`, conditional on inherited PR14 analytical inputs. New local height algebra and exact arithmetic independently reproduced; external human review and endpoint remain open. Original PR retained; not merged into main.
- [PR #14 previous integral-quotient proof candidate](https://github.com/Run-Tao/Math-Run/pull/14) with [independent internal review](carmichael/review/codex/PR14-independent-global-transfer-audit.md): `29/86 + ε`, fixed-budget limiting candidate `104208155/309034224 + ε`; external mathematical review pending. The target `1/3 + ε` remains open.
- [C3-136: 178/525 earlier proof candidate](carmichael/research/2026-12-31/C3-136-no-lattice-178-over-525.md).
- [C3-448: direct distinct-pair endpoint reduction](carmichael/research/2027-01-02/C3-448-direct-light-fiber-pair-transfer.md); the high-conductor signed pair mean is unproved.
- [C3-446: degree-linear Mahler height](carmichael/research/2027-01-02/C3-446-linear-degree-projective-mahler-height.md) and [C3-450: weighted auxiliary kernel height](carmichael/research/2027-01-02/C3-450-weighted-integral-auxiliary-kernel-height.md): new structural mechanisms, not global-count claims.
- [C3-38: 12/35 earlier candidate](carmichael/research/2026-12-30/Dot-C3-38-global-12-over-35-subdivision.md).
- [Detailed earlier chronology and certificate commands](RESEARCH_HISTORY.md).

## 2. Reviewed current research, grouped by mechanism
All entries below have independent AI mathematical cross-checks. Each result is valid only within its stated scope. The additional global candidate is separately identified above; the restricted mechanisms do not independently prove the global bound.

| Theme | Results | Remaining obstruction |
| --- | --- | --- |
| Actual geometry and divisor incidence | [C3-289](carmichael/research/2027-01-01/C3-289-quadratic-base-pair-arbitrary-shape-surfaces.md), [C3-290](carmichael/research/2027-01-01/C3-290-gemini-primitive-center-near-pairs.md), [C3-291](carmichael/research/2027-01-01/C3-291-genus-zero-cell-sparsity.md), [C3-292](carmichael/research/2027-01-01/C3-292-short-image-lattice-small-norm-sectors.md), [C3-297](carmichael/research/2027-01-01/C3-297-fixed-edge-genus-zero-radical-pair-sparsity.md), [C3-299](carmichael/research/2027-01-01/C3-299-simultaneous-binary-forms.md), [C3-300](carmichael/research/2027-01-01/C3-300-small-ordinary-pair-determinant-aggregate.md), [C3-301](carmichael/research/2027-01-01/C3-301-small-simultaneous-form-minimum-aggregate.md), [C3-305](carmichael/research/2027-01-01/C3-305-local-all-k-cycle-balance-c4.md), [C3-306](carmichael/research/2027-01-01/C3-306-small-discriminant-inverse-class-divisor.md) | Generic large forms, separated incidences, and centered variance |
| Exact torus and Fourier reductions | [C3-293](carmichael/research/2027-01-01/C3-293-additive-quadratic-digit-low-s-frequencies.md), [C3-294](carmichael/research/2027-01-01/C3-294-gemini-small-u-hyperbola-energy-improvement.md), [C3-295](carmichael/research/2027-01-01/C3-295-exact-small-discriminant-ideal-torus-chart.md), [C3-296](carmichael/research/2027-01-01/C3-296-exact-fourth-digit-low-order-k-frequencies.md), [C3-298](carmichael/research/2027-01-01/C3-298-full-torus-pair-energy.md), [C3-302](carmichael/research/2027-01-01/C3-302-continuous-large-sieve-center-frequency-diagonal.md), [C3-303](carmichael/research/2027-01-01/C3-303-torus-h-center-additive-energy.md), [C3-304](carmichael/research/2027-01-01/C3-304-exact-core-low-frequency-poisson.md) | Signed off-diagonal transfer, generic carry |
| Radical phase and arithmetic deletion | [C3-307](carmichael/research/2027-01-01/C3-307-high-dual-radical-chirp-squareclasses.md), [C3-308](carmichael/research/2027-01-01/C3-308-high-dual-small-distinct-squarefree-kernels.md), [C3-309](carmichael/research/2027-01-01/C3-309-high-dual-one-small-squarefree-kernel.md), [C3-310](carmichael/research/2027-01-01/C3-310-high-dual-four-radical-squareclass-rank.md), [C3-312](carmichael/research/2027-01-01/C3-312-high-dual-small-four-product-kernel.md), [C3-314](carmichael/research/2027-01-01/C3-314-all-distinct-chirp-exact-additive-energy.md), [C3-316](carmichael/research/2027-01-01/C3-316-high-dual-large-pair-product-gcd.md) | Large independent squareclasses, finite near-collisions |
| Smooth signed carrier and discrepancy | [C3-311](carmichael/research/2027-01-01/C3-311-homogeneous-triple-transform-carrier-sparsity.md), [C3-313](carmichael/research/2027-01-01/C3-313-joint-rk-centered-short-product-transform.md), [C3-315](carmichael/research/2027-01-01/C3-315-centered-filtered-discrepancy-criterion.md), [C3-317](carmichael/research/2027-01-01/C3-317-filtered-small-reduced-denominator.md), [C3-318](carmichael/research/2027-01-01/C3-318-signed-primitive-carrier-ray-cancellation.md), [C3-319](carmichael/research/2027-01-01/C3-319-radial-d-minus-one-gcd.md), [C3-320](carmichael/research/2027-01-01/C3-320-small-primitive-homogeneous-denominator.md), [C3-321](carmichael/research/2027-01-01/C3-321-h-first-dual-fixed-s-spacing.md) | Generic centered discrepancy, isolated primitive rays, inter-s spacing |

### Selected newest mechanisms
- [Full-modulus joint phase and one-angle alternative](carmichael/research/2027-01-02/C3-full-modulus-joint-phase-reduction.md): exact all-alias reduction retaining both physical factors, uniform live-domain exact collision `O(Ap X^ε)` per p, actual high-content deletion and rare-rotation anchor bound; [independent arithmetic checks](carmichael/research/2027-01-02/check_full_modulus_joint_phase.py). Full near energy remains unproved.
- [Actual pair sectors and third-digit separability](carmichael/research/2027-01-02/C3-actual-pair-sectors-third-digit.md): exact odd/even composite modulus separation and restricted actual pair counts; [finite arithmetic checks](carmichael/research/2027-01-02/check_full_third_digit.py). Neither the high-frequency product sum nor all actual pairs are bounded.
- [Swarm quantitative surface bridge](carmichael/research/2027-01-02/C3-surface-swarm-quantitative-bridge.md) and [full-k joint thin-strip fiber pruning](carmichael/research/2027-01-02/C3-full-k-joint-thin-strip-fiber.md): m-coordinate cheap labels, offset-free mixed-area divisor constraints, min(U,K) roughness cutoff, actual projective-line local occupancy and rigorous limits of the unmasked covering argument; [scale certificate](carmichael/research/2027-01-02/check_joint_strip_scale.py). Generic nonpersistent coverage remains open.
- [Small-discriminant short-vector compression](carmichael/research/2027-01-02/C3-small-discriminant-short-vector-compression.md): exact divisor recovery from bounded integral vector labels, expanding restricted small-minimum sectors for both the small-discriminant and simultaneous forms; [finite regression](carmichael/research/2027-01-02/check_small_discriminant_short_vector.py). Generic large minima remain open.
- [Cross-fiber cheap labels and thin clusters](carmichael/research/2027-01-02/C3-cross-fiber-cheap-labels-thin-clusters.md): uniform actual AC cost per fixed offset/weighted difference, and a prescribed thin polynomial-cluster bound using integer Vandermonde labels. Forcing all critical points into such clusters is unproved.
- [Short original (c,k) rectangles](carmichael/research/2027-01-02/C3-physical-ck-no-parallelogram.md) and [large-prime component sieve](carmichael/research/2027-01-02/C3-large-prime-component-discriminant-sieve.md): exact reciprocal/derivative restriction and discriminant divisibility with coordinate-content caveat, not an aggregate nonpersistent bound.
- [Rough-Q and tangent pruning](carmichael/research/2027-01-02/C3-rough-Q-tangent-pruning.md): low-height global root construction and selected large-prime-power divisor assignment, with conditional coprime-tangent extension and exact live-box saving. Smooth Q and shared tangents remain open.
- [Exact Omega collision bound](carmichael/research/2027-01-02/C3-principal-unit-exact-omega-collision.md): a Dirichlet-approximation/divisor argument valid for composite moduli, plus explicit information-loss example and [finite verification](carmichael/research/2027-01-02/check_exact_omega_collision.py). No general near-window bound.
- [Cauchy kernel and separate-leg bin moment](carmichael/research/2027-01-02/C3-Cauchy-height-bin-moment.md): exact rank/precision and local Smith exponents of unmasked rectangles, large projective-height obstruction and a scoped actual bin fourth-moment bound; [finite checks](carmichael/research/2027-01-02/check_Cauchy_height_bin_moment.py). General bin occupation remains unbounded.
- [Short-window low-degree incidence and barrier](carmichael/research/2027-01-02/C3-short-hyperbola-low-degree-barrier.md): actual lines and conics pruned under their explicit width/modulus conditions, plus an abstract countermodel showing why all fixed-degree occupancy bounds alone cannot replace quadratic Bézout.
- [Second mixed-difference fibers](carmichael/research/2027-01-02/C3-short-hyperbola-mixed-difference.md): exact congruence and root-class proof in actual short windows, including even moduli. No global point-count gain follows.
- [Principal-unit shear and tensor structure](carmichael/research/2027-01-02/C3-principal-unit-shear-tensor-structure.md): exact local group law and parity-safe shear with [finite modular verification](carmichael/research/2027-01-02/check_C3_ATG_principal_unit_shear.py); the combined-row tensor cannot capture bin multiplicities, and the moving denominators remain essential. No unverified external theorem assumed.
- [Surface budget floor](carmichael/research/2027-01-02/C3-surface-model-floor-2520.md): a uniform obstruction at `1/3+1/2520` to the specified lower-set/slice/refinement proof architecture on a live box; not a lower bound for the actual count nor an obstruction to other methods.
- [Short modular-hyperbola fiber](carmichael/research/2027-01-02/C3-short-hyperbola-fiber-sidon.md): actual arithmetic near-Sidon differences and exact repeated-step filter on the short mesh; no automatic nonpersistent Bézout gain.
- [Complementary weak-phase energy](carmichael/research/2027-01-02/C3-complementary-weak-phase-structured-energy.md): exact positive complement identity, uniform same-label deletion, restricted label-graph and mixed joint-divisor sectors, plus a finite exact [verification script](carmichael/research/2027-01-02/check_complementary_weak_phases.py). Generic distinct-label joint occupancy and the endpoint remain open.
- [C3-318 · primitive-ray signed cancellation](carmichael/research/2027-01-01/C3-318-signed-primitive-carrier-ray-cancellation.md): exact integer determinant forces one ray per fixed cell; for power-high R/B and large primitive multipliers, smooth Poisson summation produces rapid decay. The small-multiplier and near-balance regions remain open.
- [C3-320 · small primitive denominators](carmichael/research/2027-01-01/C3-320-small-primitive-homogeneous-denominator.md): a direct primary-chart count on the small-multiplier complement, without conflating transformed masks.
- [C3-317 · small rational denominators](carmichael/research/2027-01-01/C3-317-filtered-small-reduced-denominator.md): a smooth, support-preserving estimate in the transformed carrier chart. Do not automatically combine it with primary-domain masks.
- [C3-314 · exact additive energy](carmichael/research/2027-01-01/C3-314-all-distinct-chirp-exact-additive-energy.md): at diagonal scale for exact radical-frequency collisions; no approximate spacing theorem follows.
- [C3-315 · filtered discrepancy](carmichael/research/2027-01-01/C3-315-centered-filtered-discrepancy-criterion.md): exact signed reduction and explicit excluded resonance; the needed estimate is conditional.
- [C3-321 · corrected fixed-s energy](carmichael/research/2027-01-01/C3-321-h-first-dual-fixed-s-spacing.md): only the named fixed-s top-frequency sector; no inter-s transfer.

### New reviewed branch results · after the main consolidation

- [C3-322](carmichael/research/2027-01-01/C3-322-radial-mixed-shifted-gcd-lattice.md): fixed-family shifted gcd lattice and resonant-line deletion.
- [C3-323](carmichael/research/2027-01-01/C3-323-centered-bilinear-transfer-y-variance.md): centered bilinear transfer with the y-side variance unconditionally bounded; the weighted x variance is the precise remaining hypothesis.
- [C3-324](carmichael/research/2027-01-01/C3-324-variable-offset-radial-carrier-deletion.md): growing-offset exact divisor sector.
- [C3-325](carmichael/research/2027-01-01/C3-325-dual-x-center-diagonal-pair-sectors.md): equal, same-label, close-label and tiny rational target x-center pair bounds; no full centered estimate.
- [C3-326](carmichael/research/2027-01-01/C3-326-radial-small-slope-denominator.md): adaptive exact slope denominator count.

- [C3-327](carmichael/research/2027-01-01/C3-327-dual-x-spectral-gap-near-m-covariance.md): unconditional smooth x spectral gap and near-dual-index covariance at the target scale; generic separated covariance unproved.

- [C3-328](carmichael/research/2027-01-01/C3-328-centered-x-small-a-gap-fourier-covariance.md): centered x near-label Fourier covariance and all-gap small Fourier product-kernel pairs.
- [C3-329](carmichael/research/2027-01-01/C3-329-dual-x-low-t-integral-resonance.md): low-t exact integral resonance.
- [C3-330](carmichael/research/2027-01-01/C3-330-dual-x-far-m-small-reconstructed-denominator.md): far-m shared-residual small-denominator sector.
- [C3-331](carmichael/research/2027-01-01/C3-331-centered-x-signed-quadratic-a-gap.md): signed quadratic averaging extends the controlled a-gap.
- [C3-332](carmichael/research/2027-01-01/C3-332-x-rational-fourier-comb-covariance.md): exact dual-frequency coincidences and nonresonant signed progressions.
- [C3-333](carmichael/research/2027-01-01/C3-333-actual-x-major-arc-peak.md): genuine pointwise coherent peaks; no obstruction to the integrated variance.

- [C3-334](carmichael/research/2027-01-01/C3-334-far-m-centered-common-residual-kernel.md): exact separated covariance reduction to a common-residual zero-integral kernel with product congruences retained.
- [C3-335](carmichael/research/2027-01-01/C3-335-x-rational-fourier-major-arcs.md): integrated control of rational Fourier major arcs, including integer spikes.
- [C3-336](carmichael/research/2027-01-01/C3-336-centered-x-signed-joint-denominator-average.md): joint homogeneous Poisson and divisor averaging extends the signed centered x gap sector to scale T^(5/3) at balance.

- [C3-337](carmichael/research/2027-01-01/C3-337-x-outer-determinant-large-common-divisor-cancellation.md): signed outer determinant cancellation in coherent long inner progressions.
- [C3-338](carmichael/research/2027-01-01/C3-338-weighted-root-short-divisor-fourth-moment-chart.md): centered rectangular divisor moment equivalence and exact fourth-frequency diagonal; near unequal sums open.
- [C3-339](carmichael/research/2027-01-01/C3-339-centered-x-all-gap-lower-product-dyads.md): all-gap covariance in lower product dyads.
- [C3-340](carmichael/research/2027-01-01/C3-340-far-quadratic-rational-carrier-energy.md): exact far quadratic carrier transform and unconditional reciprocal-side energy.
- [C3-341](carmichael/research/2027-01-01/C3-341-x-affine-hecke-joining-obstruction.md): affine Hecke joining, cover and arbitrary-test mixing obstruction, not a specific-test counterexample.
- [C3-342](carmichael/research/2027-01-01/C3-342-x-homogeneous-diagonal-small-pair-squareclass.md): homogeneous exact center and small pair squareclass sectors.

- [C3-343](carmichael/research/2027-01-01/C3-343-centered-x-far-gap-mixed-radical-fourth.md): lower product dyads of the mixed far-gap fourth moment; generic weighted fourth moment open.
- [C3-344](carmichael/research/2027-01-01/C3-344-affine-x-joining-exact-haar-mean.md): exact all-gcd Haar covariance mean, not the finite horocycle-to-Haar transfer.
- [C3-345](carmichael/research/2027-01-01/C3-345-product-radical-y-low-mid-variance.md): unconditional product-radical low/intermediate centered Fourier variance.
- [C3-346](carmichael/research/2027-01-01/C3-346-x-quartic-weil-narrow-rational-arcs.md): signed quartic-Weil cancellation on selected narrow rational arcs.
- [C3-347](carmichael/research/2027-01-01/C3-347-x-center-small-primitive-denominator-ratio.md): direct centered large denominator gcd sector, restricted nonzero residuals and exact center equality.
- [C3-348](carmichael/research/2027-01-01/C3-348-thin-siegel-zero-frequency-gap-character.md): actual thin Siegel exact Fourier resonance, inverse-square trace character; nonzero near gaps open.

- [C3-349](carmichael/research/2027-01-01/C3-349-x-quartic-weil-prime-powers-four.md): averaged quartic completion at prime-power exponents at most four.
- [C3-350](carmichael/research/2027-01-01/C3-350-weighted-short-product-distinct-shift-trace.md): exact repeated-shift deletion and conditional four-distinct-shift trace, with relaxed-input obstruction.
- [C3-351](carmichael/research/2027-01-01/C3-351-x-modular-frame-shear-discrepancy.md): individual modular shear discrepancy and its joint-constraint limitation.
- [C3-352](carmichael/research/2027-01-01/C3-352-x-kloosterman-sheaf-squarefree-natural-arcs.md): four-variable Kloosterman sheaf cancellation, strict saving on all squarefree natural-width arcs without gcd masks.
- [C3-353](carmichael/research/2027-01-01/C3-353-thin-siegel-determinant-hecke-disjoint-lifts.md): exact determinant-level Hecke lift factorization and disjoint support norm, not a short-path restriction theorem.

- [C3-354](carmichael/research/2027-01-01/C3-354-polynomial-prime-power-linear-twist-average.md): fixed-degree stationary-tree average of additive linear twists at arbitrary prime powers.
- [C3-355](carmichael/research/2027-01-01/C3-355-x-all-denominator-broadened-sheaf-arcs.md): all denominator and label masks removed, with integrated submersion power widening of sharp rational arcs.
- [C3-356](carmichael/research/2027-01-01/C3-356-product-y-mixed-moment-equivalence.md): two-sided Fresnel equivalence to a separated mixed root moment, not a bound for that moment.
- [C3-357](carmichael/research/2027-01-01/C3-357-x-sharp-cone-broadened-arcs.md): conic homogeneity and modulated tangent patches widen sharp and smooth rational arcs by up to T^(1/2−2δ/3) over natural width, still far from full Dirichlet width.

- [C3-358](carmichael/research/2027-01-01/C3-358-x-centered-determinant-zero-arc.md): exact common centered determinant-frequency partition and negligible zero arc.
- [C3-359](carmichael/research/2027-01-01/C3-359-mixed-short-product-crt-centered-pairs.md): per-displacement zero mean and exact mixed CRT pair-train correlation.
- [C3-360](carmichael/research/2027-01-01/C3-360-thin-affine-determinant-spectral-twist.md): exact geometric determinant twist, uniform Haar Riemann formula for selected frequency masks.
- [C3-361](carmichael/research/2027-01-01/C3-361-product-y-exact-reduced-farey-diagonal.md): full-period reduced-Farey fourth diagonal for actual weighted rational combs.
- [C3-362](carmichael/research/2027-01-01/C3-362-x-cone-fourier-l1-sharpness.md): sharpness of the absolute conormal Fourier norm loss for admissible weights; no arithmetic counterexample.

- [C3-363](carmichael/research/2027-01-01/C3-363-x-small-d-determinant-t-sparse-k-resonance.md): selected small-gap determinant frequency estimates from sparse k resonances.
- [C3-364](carmichael/research/2027-01-01/C3-364-x-intermediate-joint-quadratic-poisson.md): joint four-variable quadratic Poisson and signed removal of the dual near-pair density, controlling a wider intermediate band.
- [C3-365](carmichael/research/2027-01-01/C3-365-x-finite-field-parabolic-shear-trace.md): exact modular parabolic shear correlations and complete graph-line cancellation for all linear twists except one explicit possible degeneracy via Salié curve; real conormal graph transfer unproved.
- [C3-366](carmichael/research/2027-01-01/C3-366-x-low-determinant-frequency-signed-t-stationary.md): uniform off-diagonal low determinant frequency signed t integration.
- [C3-367](carmichael/research/2027-01-01/C3-367-x-larger-denominator-selected-arcs.md): selected larger-denominator arcs and the absolute-completion coverage limitation.

- [C3-368](carmichael/research/2027-01-01/C3-368-x-intermediate-self-dual-transfer.md): verified exact smooth intermediate self-duality and weight transfer; all-gap U≤T^(5/2−2δ), larger far-gap scale; generic highest-frequency covariance remains open.
- [C3-369](carmichael/research/2027-01-01/C3-369-strong-shared-crt-fourth-finite-period-sector.md): finite-interval mixed fourth bound under strong singleton shared-modulus conditions, not a weak-cut bound.

- [C3-370](carmichael/research/2027-01-01/C3-370-x-affine-shear-all-linear-twist.md): uniform modular affine shear correlation for nonzero linear twists.
- [C3-371](carmichael/research/2027-01-01/C3-371-weighted-root-pair-sum-small-denominator-near-sector.md): divisor completion of selected near-frequency rational pair sums, including small raw numerator at large reduced denominator.
- [C3-372](carmichael/research/2027-01-01/C3-372-localized-mixed-radical-spacing.md): localized aggregate spacing and ordinary B-process at smaller gap dyads; extends the far-gap product cutoff to a specified small-gap band, refined using asymmetric and phase-compatible subblocks.

- [C3-373](carmichael/research/2027-01-01/C3-373-one-weak-singleton-signed-average.md): signed finite-progression average of one weak shared modulus, uniform in its size in the top sector.
- [C3-374](carmichael/research/2027-01-01/C3-374-short-product-large-pair-gcd-signed-finite-sector.md): signed large-pair gcd sector controlled by a divisor-averaged second moment, with actual finite interval retained.

- [C3-375](carmichael/research/2027-01-01/C3-375-x-real-conormal-signed-carrier-averages.md): signed real-parabola double carrier-stationary transform, strict selected broad-branch saving.
- [C3-376](carmichael/research/2027-01-01/C3-376-x-shared-k-gcd-carrier-bessel.md): integer carrier shift and real quadratic chirp Gram estimate for the large shared-k gcd sector.

- [C3-377](carmichael/research/2027-01-01/C3-377-global-base-gap-all-gap-bridge.md): global base/difference separation and refined self-dual weights expand the smooth intermediate all-gap band to T^(8/3) at balance.
- [C3-378](carmichael/research/2027-01-01/C3-378-rational-reversal-actual-radial-resonance.md): exact actual-factor radial-zero resonance and reviewed weighted nonzero repair on a restricted composite-denominator sector; generic residual remains open.
- [C3-379](carmichael/research/2027-01-01/C3-379-short-product-paired-shared-divisor-sector.md): retained shared divisors and scaled second moments control all configurations with at least two strong singleton shares at the top sector.

- [C3-380](carmichael/research/2027-01-01/C3-380-mixed-root-comb-seminorm-sector-transfer.md): actual weighted mixed root stationary transfer for selected rational sectors with growing modulation seminorms.
- [C3-381](carmichael/research/2027-01-01/C3-381-local-congruence-cover-obstruction.md): obstruction to economical covers of relaxed row-adaptive congruence survivors; not an obstruction to covering exact solutions.

- [C3-382](carmichael/research/2027-01-01/C3-382-two-disjoint-medium-pair-gcds-period-average.md): actual finite signed period average controls selected all-weak configurations with two medium disjoint pair gcds; reciprocal-denominator mean removes the upper frequency side condition.
- [C3-383](carmichael/research/2027-01-01/C3-383-shifted-reciprocal-spacing-all-gap.md): uniform common real shift reciprocal four-spacing via ordinary root spacing, removing the additional gap-bridge restriction.

- [C3-384](carmichael/research/2027-01-01/C3-384-x-cross-q-reciprocal-carrier-stationary.md): exact reciprocal completion and signed average over the actual smooth q dyad, obtaining a further broad separated-sector gain via q-Gaussian and two-dimensional dual-carrier stationary differences.

- [C3-385](carmichael/research/2027-01-01/C3-385-x-cross-q-nonunit-d-extension.md): exact nonunit d congruence-lattice completion, cancelling the trace multiplicity and preserving the selected signed bound.
- [C3-386](carmichael/research/2027-01-01/C3-386-mixed-ordinary-product-two-pair-period-average.md): forward/reverse selected mixed period estimates and integrated compatible derivative mass by sampled Parseval; corrected actual moderate-gap extension with true product modulation cost.
- [C3-387](carmichael/research/2027-01-01/C3-387-comb-near-quotient-rotation-sector.md): weighted rational shift rotation controls selected mixed reciprocal near-quotient sectors with true adjacent seminorm costs.
- [C3-388](carmichael/research/2027-01-01/C3-388-symmetric-jet-cover-obstruction.md): exhaustive rectangular downward-jet budget obstruction in the exact symmetric chart; not an obstruction to economical occupied-cell or other methods.

- [C3-389](carmichael/research/2027-01-01/C3-389-square-character-local-l1-sharpness.md): exact local square-character Kloosterman pullback, sharp Fourier L1 and complete shift autocorrelation; signed mixed-modulus correlation still open.
- [C3-390](carmichael/research/2027-01-01/C3-390-x-zero-q-mode-outer-ad-divisor-average.md): independent actual a,d divisor mean in the zero q-Poisson mode, relative T^-3 saving on that selected mode only.

- [C3-391](carmichael/research/2027-01-01/C3-391-x-all-gcd-union-general-q-mode-ad-average.md): exact gcd-class union and signed independent a,d mean for every fixed q-Poisson mode, actual separated broad sector only.
- [C3-392](carmichael/research/2027-01-01/C3-392-real-conormal-carrier-averaged-shear.md): modular coefficient relation and signed carrier-averaged real strip lemma under joint smoothness hypotheses.
- [C3-393](carmichael/research/2027-01-01/C3-393-continuous-gap-modulation-diagonal-mixed-fourth.md): actual continuous gap Fourier modulation and two-coordinate spacing give diagonal mixed root bound, reaching the highest product scale on small-gap balanced dyads; reciprocal curvature refines the gap bound.

- [C3-394](carmichael/research/2027-01-01/C3-394-global-gap-pair-spacing-top-medium.md): global comparable-gap pair spacing and direct radial-shell transfer reaches the highest product scale through G≤K² at balance and the stated uniform adjacent gap sector; explicit positive-density obstruction beyond the natural balanced boundary.

- [C3-395](carmichael/research/2027-01-01/C3-395-gap-retained-product-pair-l2.md): independent alias-free retained-gap Fourier pair L2 and reciprocal curvature proof, matching the balance range but weaker than C3-394 on skew rays.

- [C3-396](carmichael/research/2027-01-01/C3-396-x-cross-q-all-positive-d-scales.md): all positive nonzero d-scales in the selected smooth separated broad branch, retaining the signed stationary improvement.
- [C3-397](carmichael/research/2027-01-01/C3-397-x-cross-q-all-separated-signs.md): exact sign orientations of the reviewed nonzero d branch, including the potentially resonant short-d deletion.
- [C3-398](carmichael/research/2027-01-01/C3-398-x-cross-q-shrinking-conormal-angle.md): actual compressed normal patch extends to shrinking separation θ≥T^(-1/2), still excluding the remaining angular degeneration.
- [C3-399](carmichael/research/2027-01-01/C3-399-x-outer-single-approximant-mean.md): one rational approximant per d provides stronger selected top-d all-mode arithmetic averaging.

- [C3-400](carmichael/research/2027-01-01/C3-400-x-swapped-normal-all-angle-broad.md): nonsingular swapped-normal chart controls all matched conormal angles at the stated broad height; exact d=0 endpoint branch.
- [C3-401](carmichael/research/2027-01-02/C3-401-actual-center-exceptional-dirichlet-arcs.md): true inverse-square centers and restricted determinant Hölder average remove the exceptional approximation rows in the narrow HB residual; generic well-conditioned centers remain open.
- [C3-402](carmichael/research/2027-01-02/C3-402-actual-broad-conormal-height-transport.md): actual common carrier height transport with exact smaller physical amplitude / larger q-mode compensation; upper heights only.
- [C3-403](carmichael/research/2027-01-02/C3-403-positive-center-broad-arc-all-height.md): all-frequency exhaustion and moving approximant cutoff give T^(120/11+2δ/3+ε) for the entire fixed smooth positive-center broad rational-arc discrete–discrete term, including d=0; still above T^8 and not the full covariance.

- [C3-404](carmichael/research/2027-01-02/C3-404-direct-whole-band-curved-strip-benchmark.md): direct curved thin-strip discrepancy gives T^(32/3−δ/9+ε)/C₀ for the smoothly unmasked full t ≍ 1/H band; not transferable to arbitrary selected rational arc weights.
- [C3-405](carmichael/research/2027-01-02/C3-405-additive-conductor-primitive-gap-signed.md): exact short-factor additive-frequency conductor fibres and shifted root vector estimate, with separate Möbius and finite Fourier inversion allowing sharp primitive-gap and content masks on selected harmonics; generic dense harmonic sector remains open.

- [C3-406](carmichael/research/2027-01-02/C3-406-HB-signed-top-frequency-equivalence.md): exact two-sided Fejér-stack and smooth lowpass reduce the HB positive majorant to one fixed weighted signed high-frequency real-part sum J<n≤H, J=X^(3/32); no estimate for that remaining sum.
- [C3-407](carmichael/research/2027-01-02/C3-407-mixed-bilinear-rescaled-rational-arcs.md): exact product-denominator rescaling and signed bilinear completion control the natural rational arcs with denominator through K^(5/2) at balance; full unmasked denominator sums, not isolated conductor-one or the complementary arcs.
- [C3-408](carmichael/research/2027-01-02/C3-408-residue-star-rational-and-conic-rigidity.md): true enlarged residue-star divisor labels on fixed rational graphs, integer-parametric families and conics, with prime-power rigidity appendix; no small curve cover or bound for the physical zero-residue star.

- [C3-409](carmichael/research/2027-01-02/C3-409-physical-zero-star-square-sieve-completion.md): physical nonzero-square discriminant with Gauss/Salié and reciprocal graph completion; pointwise unit modulus and aggregate all-gcd square sieve (HB 41/120), not global.
- [C3-410](carmichael/research/2027-01-02/C3-410-gemini-far-gap-balanced-box-audit.md): independent partial audit of the local Gemini far-gap handoff, valid balanced sufficient L² lemma and precise corrections to unproved mixed sharpness, uncentered Voronoi, numerical and skew scopes; original local branch not merged.
- [C3-411](carmichael/research/2027-01-02/C3-411-signed-a-square-sieve-all-gcd.md): signed outer-a three-dimensional CRT completion and square sieve across all gcd classes, with primary curve and toric inputs; HB 27/80 and v78 23/68 locally below the 179/528 candidate, no general box or global improvement.

- [C3-412](carmichael/research/2027-01-02/C3-412-native-reciprocal-radical-double-sieve.md): exact native-band reciprocal and radical double-sieve, weighted coefficient-family estimate T^(17/2+7δ/3), intermediate range U≤T^(8/3−11δ/9) uniformly, and improved retained skew gap cutoff G≤T^(2−19δ/9); remaining larger-gap centered energy open.
- [C3-413](carmichael/research/2027-01-02/C3-413-factorized-conductor-signed-differencing.md): signed differencing and frequency averages on specified factorized/squarefree conductor sectors; improves broader bounded-frequency-weight completion, not existing positive majorant or endpoint.
- [C3-414](carmichael/research/2027-01-02/C3-414-prime-prime-shared-harmonic-covariance.md): exact shared dual integer harmonic and complete twisted prime/prime covariance using actual local curves; incomplete joint signed average remains.

- [C3-415](carmichael/research/2027-01-02/C3-415-signed-denominator-reciprocal-progression.md): third actual signed average on smooth high-detuning reciprocal denominator progressions, fixed power contraction even on wider denominator dyads; generic complement open.
- [C3-416](carmichael/research/2027-01-02/C3-416-stationary-H-hybrid-gram.md): true real stationary-action spacing plus selected modular-gcd and generic near/medium action-difference Gram sector; very far differences remain unresolved.
- [C3-417](carmichael/research/2027-01-02/C3-417-dense-harmonic-cell-energy.md): diagonal-size one- and two-cell dense harmonic envelope energies at balance, plus artificial coefficient/shift diagnostics that preclude norm-only cross-cell transfer.
- [C3-418](carmichael/research/2027-01-02/C3-418-signed-cross-cell-crt-product-fourth.md): signed actual product-reciprocal fourth in selected coprime raw/dual labels through internal gap H≤K² and selected large near-equal gaps HΔ≤K⁴ via joint stationary CRT and curved-strip averaging; not mixed covariance or physical gap G.
- [C3-419](carmichael/research/2027-01-02/C3-419-auxiliary-local-t-frequency-transform.md): exact local auxiliary four-dimensional square-character transform off explicit exceptional Newton face; no justified transfer to the moving physical modulus.

- [C3-420](carmichael/research/2027-01-02/C3-420-cross-s-cubic-conductor-switch.md): actual shared-harmonic cross-s CRT congruence with cubic center and exact reverse completion to the original trace pair; no automatic short-rectangle cancellation.
- [C3-421](carmichael/research/2027-01-02/C3-421-prime-square-quartic-local-correlations.md): dominant prime-square quartic complete parameter-shift correlations and genuine isolated incomplete parameter average, with exact complementary-CRT cancellation caveat; full coupled real phase remains open.

- [C3-422](carmichael/research/2027-01-02/C3-422-swapped-x-modulus-Kloosterman-mean.md): exact physical swapped-modulus graph and sufficient signed weighted Kloosterman mean; actual varying-modulus mean remains unproved.
- [C3-423](carmichael/research/2027-01-02/C3-423-native-centered-radical-reciprocal-bootstrap.md): exact forward conditional centered bootstrap, unconditional reverse centered reciprocal energy A²K⁵ at balance (diagonal A²K⁴ for G≤K²), and exact two-way smooth gap-retained comb kernel equivalence. The generic high-gap factor K is open; no global exponent improvement.

- [C3-424](carmichael/research/2027-01-02/C3-424-hybrid-modular-real-denominator-differencing.md): true coupled modular/real fixed-order d differences with exact gcd and powerful numerator averages, K^(-3/8+ε) gain near Q and selected smooth low-denominator extension; no full outer diagonal or arbitrary overlap-normalized partition.
- [C3-425](carmichael/research/2027-01-02/C3-425-worst-vertex-quartic-second-root-projection.md): actual low-height quartic cubic-coefficient rarity and primitive second-rational-root projection at the n176 worst vertex, under inherited determinant/rare-center inputs; selected large-root branch only, small root and global transfer open.

- [C3-426](carmichael/research/2027-01-02/C3-426-sparse-rational-dispersion-cross-s-conic.md): true sparse-rational dispersion, same-s deletion and deterministic centered conic-degeneracy removal, exact hyperbola spectrum; generic actual distinct-s highpass remains.
- [C3-427](carmichael/research/2027-01-02/C3-427-reciprocal-Farey-cell-contraction.md): true averaged Farey-cell square function, repeated-cell square-root contraction; four distinct cells remain open, no full recurrence.
- [C3-428](carmichael/research/2027-01-02/C3-428-gemini-v2-far-gap-tail-audit.md): independent partial Gemini V2 audit; genuine balanced large-divisor Möbius tail and pointwise b-Poisson bounds, unresolved factor-dependent Mellin and missing cross-divisor terms.

- [C3-429](carmichael/research/2027-01-02/C3-429-pair-anchor-true-center-density.md): actual prime-pair anchor, true center cube CRT, repeated-label and small/large shift dyad deletion; middle tau density target not proved.
- [C3-430](carmichael/research/2027-01-02/C3-430-d-dual-root-carrier-trace-recursion.md): actual denominator B-process to rank-two Kloosterman trace, selected medium ordinary gap and recursive prime-unit very-far kernel contraction; full coupled Gram not proved.

- [C3-431](carmichael/research/2027-01-02/C3-431-critical-leading-discriminant-rarity.md): actual repeated-leading-root rarity for the critical cubic family; local structural gain.
- [C3-432](carmichael/research/2027-01-02/C3-432-gemini-swarm-selected-cell-audit.md): scoped independent Gemini R1–3 audit.
- [C3-433](carmichael/research/2027-01-02/C3-433-averaged-reciprocal-modulation-cell-twist.md): actual affine cell contractions after average twist; no fixed zero-twist conclusion.
- [C3-434](carmichael/research/2027-01-02/C3-434-general-projective-leading-discriminant-rarity.md): uniform full-multiplicity curve height rarity.
- [C3-435](carmichael/research/2027-01-02/C3-435-projective-subdiscriminant-taper-rarity.md): exact projective taper, subdiscriminant valuations, degree-growing uniform height in stated regimes.
- [C3-436](carmichael/research/2027-01-02/C3-436-determinant-content-product-crt.md): actual determinant-content product CRT and large-content deletion.
- [C3-437](carmichael/research/2027-01-02/C3-437-anchor-two-label-excess.md): enlarged low raw anchor frequency removal, two genuine excess labels required.
- [C3-438](carmichael/research/2027-01-02/C3-438-full-joint-anchor-conductor.md): one joint full-equation qL window, exact phases and adaptive total/raw q conductor cutoffs.
- [C3-439](carmichael/research/2027-01-02/C3-439-lifted-hyperbola-trace.md): actual non-anchor prime-power lifts, flat local Fourier hyperbola trace; coupled signed mean remains.
- [C3-440](carmichael/research/2027-01-02/C3-440-common-binary-form-affine-rigidity.md): common positive binary pencil, uniform singular-prime affine-line fibers, no overall label average.
- [C3-441](carmichael/research/2027-01-02/C3-441-complementary-D-taper-rarity.md): complementary dual taper and all-center repeated-linear rarity.
- [C3-442](carmichael/research/2027-01-02/C3-442-surface-local-saturation-shear.md): purely local determinant saturation and exact shear limitation, not an actual short-box lower bound.
- [C3-443](carmichael/research/2027-01-02/C3-443-gemini-round4-independent-audit.md): audited valid parts and explicit exact-graph counterexample to a CRT claim, plus moving-gap and phase corrections.
- [C3-444](carmichael/research/2027-01-02/C3-444-full-triple-local-conductor-pruning.md): exact full-window modular conductor and one-pivot relative conductor removal; high-conductor correlation open.
- [C3-445](carmichael/research/2027-01-02/C3-445-noncollinear-primitive-content-height.md): exact noncollinear primitive content D²|E³, area fibers and matrix gap divisibility; [Lean algebra](carmichael/research/2027-01-02/C3NoncollinearContentAlgebra.lean) kernel-checked.
- [C3-446](carmichael/research/2027-01-02/C3-446-linear-degree-projective-mahler-height.md): degree-linear height gain using exact Mahler measure and factor deficit allocation, no repeated-root requirement in stated regimes; nonpersistent surface still open.
- [C3-447](carmichael/research/2027-01-02/C3-447-shared-s-and-product-conductor-pruning.md): exact auxiliary shared-s and product raw conductor removal with all phase masks; high joint signed mean open.
- [C3-448](carmichael/research/2027-01-02/C3-448-direct-light-fiber-pair-transfer.md): direct light-fiber pair endpoint transfer with both raw q/local labels on residual.
- [C3-449](carmichael/research/2027-01-02/C3-449-high-anchor-absolute-obstruction.md): independently reviewed relaxed absolute high anchor obstacle, not an actual pair lower bound.
- [C3-450](carmichael/research/2027-01-02/C3-450-weighted-integral-auxiliary-kernel-height.md): exact saturated auxiliary coefficient/image lattice and degree-uniform weighted Siegel height; no nonpersistent count.
- [C3-451](carmichael/research/2027-01-02/C3-451-direct-pair-universal-gcd-clip.md): simultaneous raw gcd clip with both actual reciprocal lifted traces on coprime-s branch.
- [C3-452](carmichael/research/2027-01-02/C3-452-prime-pair-cubic-flat-trace.md): exact prime-pair cubic harmonic support and bounded difference-label recovery; signed coupling remains open.
- [C3-453](carmichael/research/2027-01-02/C3-453-direct-pair-near-label-pruning.md): actual sparse-fiber near labels and lift-independent gap selectors.
- [C3-454](carmichael/research/2027-01-02/C3-454-distinct-pair-square-chart-conic.md): exact pair short chart and conic converse under stated masks.
- [C3-455](carmichael/research/2027-01-02/C3-455-direct-pair-low-character-conductor.md): genuine signed grouped low multiplicative-conductor t–n average on selected coprime branch.
- [C3-456](carmichael/research/2027-01-02/C3-456-unconditional-dual-height-and-root-rigidity.md): unconditional complementary height and uniqueness of cheap projective roots; no exceptional pair set for the stated dual increment.
- [C3-457](carmichael/research/2027-01-02/C3-457-short-k-anchored-symmetric-traces.md): alternative exact short-k reciprocal two-label trace, no coupled mean.
- [C3-458](carmichael/research/2027-01-02/C3-458-prime-pair-spectral-shift-covariance.md): signed local spectral shift covariance and exact enlarged degeneracies.
- [C3-459](carmichael/research/2027-01-02/C3-459-joint-nt-local-fourier-and-fixed-s-pooling.md): exact joint n,t local transform and fixed-s quartic pooling; actual signed global transfer open.
- [C3-460](carmichael/research/2027-01-02/C3-460-gemini-round5-6-independent-audit.md): independently reviewed R5/R6 valid parts and explicit counterexamples/local trace corrections.
- [C3-461](carmichael/research/2027-01-02/C3-461-one-full-anchor-character-family-pruning.md): one genuine full anchor, signed low nonanchor character-family deletion.
- [C3-462](carmichael/research/2027-01-02/C3-462-fixed-s-prime-pair-spectral-covariance.md): complete local fixed-s spectral covariance including singular roots.
- [C3-463](carmichael/research/2027-01-02/C3-463-short-k-dual-h-gap-involution.md): exact short-k dual h-gap reparameterization, no independent saving.
- [C3-464](carmichael/research/2027-01-02/C3-464-cheap-leading-root-infinity-counterexample.md): exact cheap-leading-root counterexample to inferring projective multiplicity from the top coefficient alone.
- [C3-465](carmichael/research/2027-01-02/C3-465-noncollinear-local-full-factor-trace.md): local good-prime skeleton trace including the true factor equation, no short-interval global transfer.
- [C3-466](carmichael/research/2027-01-02/C3-466-cap-raw-rank-one-rich-strip.md): actual rich-vertex deletion in the critical cap geometry.
- [C3-467](carmichael/research/2027-01-02/C3-467-cap-raw-short-gap-spacing.md): cap short denominator and short-a raw spacing at target, other gaps open.
- [C3-468](carmichael/research/2027-01-02/C3-468-actual-q-numerator-gcd-pruning.md): quadratic divisor recovery for actual q-phase numerator gcds; whole physical-factor cancellations removable before pair transfer.
- [C3-469](carmichael/research/2027-01-02/C3-469-q-only-distinct-cross-autocorrelation-repair.md): exact signed same-frequency and small harmonic-gap removal, repairing the invalid Pólya–Vinogradov inference; large cross-frequency mean open.
- [C3-470](carmichael/research/2027-01-02/C3-470-autocorrelation-all-r-character-family.md): exact central-h modulated autocorrelation with all mutual gcds and grouped low multiplicative-conductor deletion.
- [C3-471](carmichael/research/2027-01-02/C3-471-gemini-round7-independent-audit.md): corrected nonvanishing proof, exact conic identities and restricted weighted resultant statements; raw R7 not published.

- [C3-472](carmichael/research/2027-01-02/C3-472-joint-short-k-all-gcd-phase-cancellation.md): exact joint short-gap phase cancellation for all mutual gcds on the coprime branch, with overlapping prime-power description; no high mean bound.
- [C3-473](carmichael/research/2027-01-02/C3-473-raw-cap-gcd-curvature-quadratic-norm-sectors.md): structured cap near-pair counts via gcd, curvature, and uniform quadratic norm recovery; generic spacing open.

- [C3-474](carmichael/research/2027-01-02/C3-474-exact-rational-lift-involution-and-integral-window.md): exact rational-lift denominator and integral gap period, physical affine window and selected two-carrier Fourier involution; proves coordinate equivalence, not a signed gain.

- [C3-475](carmichael/research/2027-01-02/C3-475-all-r-relative-character-family-full-anchor.md): all-r relative conductor grouping with genuine full first anchor; high mixed mean open.
- [C3-476](carmichael/research/2027-01-02/C3-476-quotient-point-count-prime-pool-repair.md): explicit pointwise prime-pool proof following blind-review objection, preserving the proposed 29/86 exponent.
- [C3-477](carmichael/research/2027-01-02/C3-477-gemini-round8-independent-audit.md): shifted-product pair identity and audited scope, not a global gain.
- C3-478: independently tested [complementary-minor extraction](carmichael/research/2027-01-02/C3-478-quotient-complementary-minor-check.py) and [transition arithmetic](carmichael/research/2027-01-02/C3-478-quotient-transition-check.py), including tight examples of the arithmetic divisor. Finite checks only.

- [C3-479](carmichael/research/2027-01-02/C3-479-actual-factor-rectangle-rigidity.md): exact actual-factor rectangle rigidity, genuine both-anchor C4-free graph on a strict low-r branch, weighted trace identity and partial-anchor interface; cross-label gain open.

- [C3-480](carmichael/research/2027-01-02/C3-480-actual-conic-gram-and-inverse-square-h-projection.md): all-composite conic incidence Gram and actual inverse-square h-window projection, with common-vector and low-frequency scopes; varying high t masks remain open.
- [C3-481](carmichael/research/2027-01-02/C3-481-uniform-shifted-full-graph-and-local-harmonic.md): uniform shifted graph transfer of the existing candidate bounds, exact high inverse phase at square modulus; no signed gain.
- [C3-482](carmichael/research/2027-01-02/C3-482-gemini-round9-independent-audit.md): valid Gauss lattice recovery, restricted curvature and repaired pure diagonal; the former does not beat the existing fixed-k fibre bound.

- [C3-483](carmichael/research/2027-01-02/C3-483-partial-c-joint-kloosterman.tex): exact coupled partial c-anchor transform into pure Kloosterman factors; no full signed estimate.
- [C3-484](carmichael/research/2027-01-02/C3-484-inverse-linear-small-box-cross-trace.md): arbitrary-composite small-box modular inverse-linear spacing and all-gcd local cross trace; outer diagonal budget remains open.

- [C3-485](carmichael/research/2027-01-02/C3-485-Eisenstein-lattice-stabilizer-duality-CM.md): exact universal Eisenstein lattice stabilizer, dual index exchange abc→a+b+c and uniform CM hyperbolic proximity; no counting theorem.
- [C3-486](carmichael/research/2027-01-02/C3-486-physical-short-basis-axis-population.md): actual factor-shape restriction and selected cap short-axis pruning; generic and largest-axis sector open.

- [C3-487](carmichael/research/2027-01-02/C3-487-transposed-fixed-row-integral-quotient-fibre.md): exact transposed full graph and asymmetric quotient height transfer; actual maximal-box fibre Z^(335/109), improving the elementary Z^5 bound, pair Z^(3932/109), still above target Z^34; local block controls all genuine |Δa|≲Z^10 at Z^(34−7/176). Uses inherited PR14 analytical proof chain.

- [C3-488](carmichael/research/2027-01-02/C3-488-gemini-round10-independent-audit.md): repaired Gemini Round 10 double-divisibility equivalence, strict-window relaxed counterexample, actual-graph scope and corrected simplex exponent; no stronger cap.
- [C3-489](carmichael/research/2027-01-02/C3-489-total-sum-square-modulus-low-order-and-prime-completion.md): small total-sum modulus S², all-gcd low-order sector at Z33 and exact prime second-digit carry; high-order aggregate open.
- [C3-490](carmichael/research/2027-01-02/C3-490-single-anchor-coloured-rectangle-and-codegree.md): genuine single-colour rectangle exclusion, cross-colour ordering, and nearby-k actual codegree; no full pair cap.
- [C3-491](carmichael/research/2027-01-02/C3-491-transposed-general-profile-surface-architecture-barrier.md): structural limitation of the transposed contiguous-profile determinant cost, not a lower bound for actual fibres.

- [C3-492](carmichael/research/2027-01-02/C3-492-prime-total-sum-carrier-second-fourth-moments.md): exact complete near-diagonal second moment and persistent fourth-moment count, with cubic-character centered obstruction; no full positive or signed transfer.

- [C3-493](carmichael/research/2027-01-02/C3-493-transposed-joint-a-k-band-quotient-centering.md): centered integral quotient gives actual joint near-gap |Δa|≲Z^12 and |Δk|≲Z^3 at Z^(34−63/2725), inherited PR14 chain; generic far complement open.

- [C3-494](carmichael/research/2027-01-02/C3-494-primitive-lattice-two-jet-height-rarity.md): exact two-jet persistence at a rational lattice basepoint, q² leading divisibility and physically rare low-height curve sectors; uniform curve cover still absent.
- [C3-495](carmichael/research/2027-01-02/C3-495-multiplicative-centering-transposed-quotient.md): exact determinant-one multiplicative center eliminates horizontal spill, proving actual pairs over all a gaps with |Δk|≲Z at Z^(34−71/436), extended by reciprocal shifted-height to |Δk|≲Z² at Z^(34−5/218); inherited PR14 chain.

- [C3-496](carmichael/research/2027-01-02/C3-496-exact-k-wedge-and-shifted-numerator-height.md): independent coefficient-wedge normalization and shifted basepoint numerator divisibility, alternative all-degree proof of unilateral near-k Z² deletion; generic far-k remains open.

- [C3-497](carmichael/research/2027-01-02/C3-497-generic-three-variable-total-sum-root-count-completion.md): generic complete p^1.5 centered-root Fourier transform under nondegenerate Laurent-sum input, with explicit exceptional frequencies; weighted transfer open.
- [C3-498](carmichael/research/2027-01-02/C3-498-far-gap-h-progression-hyperbola-cell-collapse.md): actual primitive h-progression and modular hyperbola small-cell collapse at far physical gap, no aggregate saving.
- [C3-499](carmichael/research/2027-01-02/C3-499-graph-only-rectangle-codegree-countermodel.md): graph-only diagnostic meets updated fibre and rectangle-codegree constraints but omits full arithmetic; not a counterexample to the endpoint conjecture.

- [C3-500](carmichael/research/2027-01-02/C3-500-m-centered-content-sensitive-transposed-quotient.md): m-centered exact prime-content-sensitive quotient scalar and content-to-height jet mechanism; all-a |Δm|≲Z^15 actual pair sector reaches Z^(34−1027/125568) under inherited PR14, including far k; generic complement open.
- [C3-501](carmichael/research/2027-01-02/C3-501-weighted-jet-row-factorial-overlap.md): simultaneous weighted row-jet and universal classwise divisibility without prime overlap; bounded-degree factorial term alone is not a power saving.

- [C3-502](carmichael/research/2027-01-02/C3-502-prime-averaged-natural-fourth-total-sum-carrier.md): natural complete fourth moment averaged over prime total sums, including joint carry completion, all denominator gcds and exceptional Fourier/tuple strata under standard cited local Fourier inputs. Actual weighted H_p transfer and composite-S branch open.

- [C3-503](carmichael/research/2027-01-02/C3-503-fixed-first-normalized-short-t-q-square-trace.md): exact all-r genuine-first short-t square-modulus projection and weighted first-center phase; local complete trace and Farey central diagnostic, no weighted high mean.

- [C3-504](carmichael/research/2027-01-02/C3-504-observable-directional-centering.md): exact primitive linear observable centering for a q-unit k coefficient, signed scale and height hypotheses; no uniform directional aggregate.

- [C3-505](carmichael/research/2027-01-02/C3-505-physical-high-digit-affine-line-discrepancy.md): exact all-gcd positive high-digit line chart, strict prime low contribution and actual rich directions; generic singleton incidence remains open.
- [C3-506](carmichael/research/2027-01-02/C3-506-transposed-near-R-shear-quotient.md): actual all-a near-R |ΔR|≲Z^33 pair at Z^(34−161/654), extended to |ΔR|≲Z^34 at Z^(34−5/218), using only archimedean inverse shear on unchanged integer quotient; includes diagonal far m/k.
- [C3-507](carmichael/research/2027-01-02/C3-507-gemini-round11-independent-audit.md): corrected Round 11 true full-row recovery, far region and restricted cell scope, covering-cost (not universal lower-bound) diagnostics, total-sum counterexample.
- [C3-508](carmichael/research/2027-01-02/C3-508-actual-full-difference-resultant-rigidity.md): exact actual full-difference resultant and physical row recovery, restricted multiplicity; no aggregate endpoint.
- [C3-509](carmichael/research/2027-01-02/C3-509-prime-high-kernel-exact-second-norm.md): physical prime high kernel exact norm and artificial phase-aligned norm-only limitation, not a Carmichael countermodel.

- [C3-510](carmichael/research/2027-01-02/C3-510-dual-Sylvester-index-row-gcd-obstruction.md): exact dual Sylvester determinant k², noncanonical matrix counterfamily and extreme actual gcd sector; no free integer descent.
- [C3-511](carmichael/research/2027-01-02/C3-511-monotone-profile-surface-limitation.md): variational root budget for monotone diagonal-closed 1-Lipschitz profiles; architecture restriction only.
- [C3-512](carmichael/research/2027-01-02/C3-512-primitive-weighted-jet-dual-lattice-diagnostic.md): exact weighted primitive jet dual q-saturation and specific auxiliary-cover cost limitation, not a global obstruction.

- [C3-513](carmichael/research/2027-01-02/C3-513-fixed-first-ab-short-t-affine-lift-resultant.md): genuine fixed-first affine lift line and nonzero resultant, selected unit branch; no aggregate high mean.
- [C3-514](carmichael/research/2027-01-02/C3-514-mixed-shifted-inverse-combined-numerator-conductor.md): actual static inverse-gap support and mixed local ν-affine conductor clipping; combined nonunits removed on prime physical-factor branch, high mean open.
- [C3-515](carmichael/research/2027-01-02/C3-515-cyclic-row-singleton-reconstruction.md): exact cyclic primitive row identities and finite actual singleton reconstruction, no aggregate matrix/ideal count.

- [C3-516](carmichael/research/2027-01-02/C3-516-far-direction-content-compression.md): actual first-row directional divisor compression and large common-R gcd deletion at cap Z^4; generic small-content far mean open.

- [C3-517](carmichael/research/2027-01-02/C3-517-direct-pair-large-P-anchor-exact-weak-integrality.md): exact single-window large pair modulus full-integrality test on genuine coprime weak lifts, zero term Z31, explicit finite residue covariance; signed collision mean open.

- [C3-518](carmichael/research/2027-01-02/C3-518-projective-first-digit-ray-lattice-cylinder.md): exact projective low ray and high rank-two inverse-square cylinder, prime and composite all-gcd local transforms; actual weighted average open.
- [C3-519](carmichael/research/2027-01-02/C3-519-modular-only-full-weak-anchor.md): pure modular short-Y integrality equivalence on genuine weak pairs even L,s overlap; factorial off-diagonal collision suffices, same-q sector divisor-small, distinct-q covariance open.
- [C3-520](carmichael/research/2027-01-02/C3-520-weak-pair-same-t-residue-collision-rigidity.md): exact fixed-(s,t,h) two-point rigidity by short lattice determinants and grouped same-t, same-s-residue energy; cross-group covariance remains open.
- [C3-521](carmichael/research/2027-01-02/C3-521-shared-norm-E0-square-h-reciprocity-collision.md): shared physical norm-square shifted inverse; unit mixed complete collision cap Z42, exact fixed-k diagonal; actual short signed h mean unproved.
- [C3-522](carmichael/research/2027-01-02/C3-522-full-ak-conic-boundary-rigidity.md): actual matching-coordinate conic/sparse cubic exclusion via rational boundary and primitive cofactor; no auxiliary cover or aggregate count.
- [C3-523](carmichael/research/2027-01-02/C3-523-weak-residue-cross-plane-zero-sector.md): exact distinct-physical cross-plane, complete zero-cross off-diagonal sector bounded by Z^(73/2) at cap; nonzero cross determinant open.
- [C3-524](carmichael/research/2027-01-02/C3-524-distinct-q-short-cross-plane-determinant.md): exact simultaneous distinct-q short determinant and second physical plane, including primitive/saturation content; no aggregate bound.
- [C3-525](carmichael/research/2027-01-02/C3-525-shared-norm-E0-square-physical-mixed-collision-average.md): actual physical mixed complete collision mean Q·Z^(197/5) vs Q·Z^42 through exact recovery and genuine outer second-derivative discrepancy; short signed transfer open.
- [C3-526](carmichael/research/2027-01-02/C3-526-shared-norm-high-digit-integer-arch-absorption.md): exact high-digit phase descent from E² to E with integer real-phase absorption and rigorous one/two-window Taylor remainders; coupled high digits and signed mean open.
- [C3-527](carmichael/research/2027-01-02/C3-527-cross-modulus-weak-covariance-anchor.md): actual nonzero cross covariance weak-positive qq′L projection with zero budget Z34, exact stronger first weak lift; signed high modes unresolved.
- [C3-528](carmichael/research/2027-01-02/C3-528-actual-full-high-g-factorial-translation-bound.md): complete actual full h=0 high shared q-gcd g≳Q/T factorial branch, including entire same-w despite nonzero cross determinant, by physical translation and composite weighted inverse spacing; generic low gcd open.
- [C3-529](carmichael/research/2027-01-02/C3-529-two-physical-probe-individual-signed-axes.md): actual individual two-probe positive enlargement; signed axes Z29/Z28, diagonal BM, selected prime offdiag local gain only, global offdiag open.
- [C3-530](carmichael/research/2027-01-02/C3-530-prime-square-multiplicative-total-sum-character.md): exact prime-square primitive ordinary character chart, shifted-k fourth diagonal and physical ratio moment structure; nonpersistent signed mixed transfer open.
- [C3-531](carmichael/research/2027-01-02/C3-531-actual-full-second-cross-zero-deletion.md): actual full D_c=0 retained sector, uniform divisor-bounded primitive-u direction and fixed (s,τ,g) cell occupancy; general-box fiber and all overlaps; occupied-cell sum open.
- [C3-532](carmichael/research/2027-01-02/C3-532-physical-nonzero-two-plane-conic-rigidity.md): exact nondegenerate physical residual two-plane conic, divisor-many c,c′ at fixed huge parameter tuple; occupied tuple count open.
- [C3-533](carmichael/research/2027-01-02/C3-533-actual-off-factorial-self-consistent-bootstrap.md): self-consistent true full off-covariance bootstrap absorbs Z^8 S selected sectors (near δ and H, high first/second wedge contents) without old S cap; generic low-content residual open.
- [C3-534](carmichael/research/2027-01-02/C3-534-prime-total-sum-rational-t-chart-weighted-h-completion.md): exact prime total-sum rational t chart with actual interval weights; signed one-variable completion Kp^(3/2) logs, no full mixed transfer.
- [C3-535](carmichael/research/2027-01-02/C3-535-pure-physical-full-h0-cross-modulus-anchor.md): pure both-lift-omitted h0 short cross projection, same symplectic phase as full-anchor ξ′=0, raw zero Z34; high signed mean unproved.
- [C3-536](carmichael/research/2027-01-02/C3-536-actual-low-g-common-H-anchor-factorial-energy.md): actual shared-q-gcd H projection factors into physical L² minus diagonal; zero fits selected range, nonzero mean open.
- [C3-537](carmichael/research/2027-01-02/C3-537-actual-h0-anchored-gcd-bootstrap.md): simpler direct all-r anchored shared gcd divisor recovery; self-consistent g≥Z10 absorption at cap, already implied in coprime case by C3-533.
- [C3-538](carmichael/research/2027-01-02/C3-538-prime-total-sum-dual-mismatch-divisor-trace.md): exact Hensel dual mismatch trace and short divisor mask, moving Fourier weights block complete ν transfer.
- [C3-539](carmichael/research/2027-01-02/C3-539-two-probe-finite-field-high-digit-sampling-contraction.md): selected prime physical-label sum-filter Gram and corrected multilevel sampling, Σ_c mass² ≤Z^(143/5), individual ≤Z^(179/5), short of target.
- [C3-540](carmichael/research/2027-01-02/C3-540-fixed-full-anchor-Dc-polynomial-projection.md): fixed full-anchor polynomial zero Z7 with Z8 row target, direct partial-u and exact joint one-physical-factor reconstruction; generic signed/positive mean open.
- [C3-541](carmichael/research/2027-01-02/C3-541-single-physical-factor-k-gap-projection.md): exact b-only/c-only k-gap necessary projections, zero Z8/Z6 per a pair and correct short harmonic phase; nonzero mean unproved.
- [C3-542](carmichael/research/2027-01-02/C3-542-fixed-physical-second-cross-local-polynomial-trace.md): exact selected prime-square local cubic trace and composite single-label q² partial-u anchor; no absolute completion gain.
- [C3-543](carmichael/research/2027-01-02/C3-543-c-local-shifted-reciprocal-centered-square-axes.md): exact c-local centered reciprocal square and both signed axes Z32/Z34; all-r and composite masks retained, double nonzero open.
- [C3-544](carmichael/research/2027-01-02/C3-544-label-weighted-bootstrap-shifted-product-singular-sector.md): label-weighted and gap-adaptive bootstrap, prime d singular and selected large composite shifted-factor deletions; balanced composite split and nonsingular remain in this note.
- [C3-545](carmichael/research/2027-01-02/C3-545-restricted-quadratic-fourier-weil-shear-flattening.md): strict local selected prime restricted quadratic Fourier power gain via exact Weil shears and Bourgain–Gamburd flattening with explicit subgroup escape; coupled other-label mask unresolved.
- [C3-546](carmichael/research/2027-01-02/C3-546-gemini-round12-corrected-restricted-audit.md): reviewed R12 arithmetic, half-open gcd window, actual short-coordinate Layer 1 repair via unit t-difference congruence; later density assumptions unproved, Python rerun not Lean.
- [C3-547](carmichael/research/2027-01-02/C3-547-composite-singular-shifted-product-anisotropic-dirichlet.md): entire top a-gap composite singular shifted-product sector including nonunit t and selected near-singular cofactor via anisotropic Dirichlet/CRT and complementary resultant, direct Z34 at cap; generic nonsingular open.
- [C3-548](carmichael/research/2027-01-02/C3-548-weil-heisenberg-relative-flattening-other-factor.md): relative product-group Weil–Heisenberg flattening gives strict local generic slice gain retaining both physical mask digits; absolute sum over frequencies still above target.
- [C3-549](carmichael/research/2027-01-02/C3-549-single-factor-projection-line-rigidity.md): every fixed rational line in fixed-label,t,u c-local physical projection has divisor-many points, including zero resultant; no line cover established.
- [C3-550](carmichael/research/2027-01-02/C3-550-single-row-square-factor-projection-and-axes.md): direct single-row square-factor projection, all six factor roles and composite signed axes within Z33; double nonzero requires Z12 weighted saving, neighboring transfer open.
- [C3-551](carmichael/research/2027-01-02/C3-551-single-factor-boundary-scaled-Mahler-rigidity.md): physical fixed-curve scaled Mahler boundary criterion even rational factors, no low-cost cover established.
- [C3-552](carmichael/research/2027-01-02/C3-552-joint-first-h-other-label-integral-residue.md): true joint first-h projection mod p²p′ retaining separable other-label lifted phase, zero per labels Z^-5; no high signed estimate.
- [C3-553](carmichael/research/2027-01-02/C3-553-one-factor-integer-graph-weighted-hilbert-diagnostic.md): exact weighted Gröbner/Hilbert multiplicity1956, limitation of ordinary dense archimedean full-monomial certification only; no arithmetic cover barrier.
- [C3-554](carmichael/research/2027-01-02/C3-554-largest-square-clamped-defect-and-joint-hk-fourier.md): largest-square defect eliminated by true h window; exact correlated h,k Fourier and improved axes, generic high open.
- [C3-555](carmichael/research/2027-01-02/C3-555-single-row-projection-defect-divisor-bound.md): actual positive defect family divisor bound ABK(1+Zdef), unconditional nonzero resultant including negative defects; cap projection Z34, no full-box transfer.
- [C3-556](carmichael/research/2027-01-02/C3-556-single-row-actual-h-window-square-projection.md): narrow h-window small-square exact Fourier and both signed axes; generic double nonzero still needs Z12.
- [C3-557](carmichael/research/2027-01-02/C3-557-fixed-short-tuple-arc-weak-occupancy-equivalence.md): fixed short coordinate and narrow physical arc recover weak lifts, rigorous dependency not independent density; actual h0 count open.
- [C3-558](carmichael/research/2027-01-02/C3-558-joint-first-h-CRT-low-fourier-deletions.md): exact elementary low CRT Fourier band deletions for joint h projection, generic high remains.
- [C3-559](carmichael/research/2027-01-02/C3-559-single-row-sheared-u-c-only-differencing.md): exact correlated clamped symbol smooth in c and all-composite two-shift signed attenuation by Z^(3/4) at cap; far above direct target.
- [C3-560](carmichael/research/2027-01-02/C3-560-sheared-double-difference-joint-frequency-average.md): actual joint-frequency averaged double-difference signed c contraction Z^-1 at cap, still above direct target.
- [C3-561](carmichael/research/2027-01-02/C3-561-full-integer-graph-shear-determinant-arithmetic.md): exact shear-stable integer determinant divisibility by all prime powers of label α with effective reduced m/u heights, filtered profile limitations; no generic cover.
- [C3-562](carmichael/research/2027-01-02/C3-562-direct-joint-nu-before-absolute-vdc.md): actual all-composite joint-frequency van der Corput, stronger largest-square BOTH j,ν before absolute divisor recovery gives normalized Z45→Z39 at cap; six powers above Z33, no neighboring transfer.
- [C3-563](carmichael/research/2027-01-02/C3-563-squarefree-rough-Weil-shear-and-relative-tensor-contraction.md): strict local Weil/shear and relative tensor contraction extends to odd rough squarefree modulus with bounded prime-factor count; generic masked frequency average remains open.
- [C3-564](carmichael/research/2027-01-02/C3-564-clamped-single-shifted-inverse-c-completion.md): clamped single shifted-inverse completion exactly returns full equation, limited one-multiplier envelope diagnostic; no density saving.
- [C3-565](carmichael/research/2027-01-02/C3-565-defect-progression-boundary-Mahler-rigidity.md): direct defect progression fixed low-boundary-height curve and uniform affine-line rigidity, no low-cost curve cover.
- [C3-566](carmichael/research/2027-01-02/C3-566-direct-square-factor-joint-nu-bin-gram.md): independent actual ν-bin Gram contraction, cap Z41 at smallest square; weaker than C3-562 Z39, no independence or stackable savings.
- [C3-567](carmichael/research/2027-01-02/C3-567-centered-h-energy-same-low-digit-aggregate.md): actual per-first-label centered h energy for same low b,c residues, off-high Z40 and identical Z37 under Z42 target; generic differing-low open.
- [C3-568](carmichael/research/2027-01-02/C3-568-single-row-largest-square-joint-positive-spacing-target.md): exact direct largest-square Cauchy reduction to weighted actual joint phase near-pair sum ≤Z49 (average Z32 per squared factor), target not proved.

- [Symmetric two-square reciprocity and full-gcd signed pruning](carmichael/research/2027-01-02/C3-pure-signed-reciprocity-full-gcd-pruning.md): exact nilpotent-shift reciprocal, symmetric harmonic gcd deletion at endpoint budget and coupled high digit; 5,855 actual coprime-label finite checks rerun, remaining signed mean open, no global exponent change.

- [PR19 Note 38 adjacent short-k transfer](carmichael/research/2027-01-02/C3-PR19-adjacent-short-k-transfer.md): true fixed-(b,c) near-pair/diameter-triple counts at short k scale on the entire adjacent δ∈[0,1/10] line, strict margins and 12,025 exact degree types verified. Inherits determinant inputs; subsequent elementary comparison supersedes this near-k bound on the stated line; remaining separated moment open.

- [Mixed rectangle and central rank-one obstruction](carmichael/research/2027-01-02/C3-mixed-rectangle-central-rank-one-obstruction.md): exact coupled two-coordinate difference, 2,781 composite/signed checks; all three rotation lattices of every genuine central anchor are rank one on hard small-K boxes, so generic rank-two positive spacing cannot control those true pairs. Remaining signed mean open.

- [Affine adjacent short-k width refinement](carmichael/research/2027-01-02/C3-PR19-adjacent-affine-short-k-transfer.md): symbolic optimization of the surface-width budget, κ=11/20+3δ/5 for δ∈[0,1/10] verified over 12,025 types. Valid determinant method comparison; elementary fixed-k divisor bound is stronger on this line. No full far-moment bound.

- [High-contact second pencil and prime-pool limitation](carmichael/research/2027-01-02/C3-high-contact-second-pencil-and-prime-pool.md): conditional fixed-pool/label good-prime counting via two-level arithmetic lattice, with exact repeated-jet and bad-content safeguards. Relaxed high-contact model's quadratic prime-pool requirement uses oversized k,m; not a counterexample to actual C3. Generic coverage unresolved.

- [Adjacent progression pruning](carmichael/research/2027-01-02/C3-PR19-adjacent-progression-pruning.md): strict adjacent true-fibre progression and gcd edge exclusions via maximum-block sum, 331,721 exact types independently rerun. Inherits determinant estimates; high-separation triple moment open.

- [Actual Q large-squarepart deletion](carmichael/research/2027-01-02/C3-actual-Q-large-squarepart-deletion.md): adapted exact discriminant compression and transposed divisor completion uniformly remove all large Q squareparts in stated hard adjacent dyads. Exhaustive local regression over 1,424,394 residues passed; generic squarefree high-correlation complement remains.

[PR #14 independent global transfer audit](carmichael/review/codex/PR14-independent-global-transfer-audit.md): new internally cross-checked proposed full-box upper exponent 29/86 and fixed-budget limit 104208155/309034224, under the inherited analytic inputs. Finite Python/Lean checks do not formalize the analytic proof. The 1/3 endpoint remains open.

All these additions received independent internal mathematical cross-checks, restricted to their stated scopes. The newest global proof candidate is not externally peer-reviewed.

## 3. Codex collaboration (PR #7, merged reviewed archive)
- [PR #7](https://github.com/Run-Tao/Math-Run/pull/7), reviewed snapshot `3f524b20f25f715513f61667020a2a4a627434de`.
- [Independent AI review record](carmichael/review/codex/PR7-independent-review.md) describes the review of all nineteen notes. [Research notes and finite verification files](carmichael/research/codex/) retain original filenames and provenance. Note 04 is explicitly conditional; all other restricted conclusions retain their hypotheses. Note 19 does not prove the full centered variance. Merged into main on 1 January 2027; original commits and independent review record preserved.
- [PR #8 audit](carmichael/review/codex/PR8-edge-and-energy-audit.md); [PR #10 audit](carmichael/review/codex/PR10-pencil-review.md). These are review records, not approvals of all original PR claims.

## 4. Preserved collaboration submissions and research backlog
| Branch / submission | Status and disposition |
| --- | --- |
| [Gemini Waves 1–16](https://github.com/Run-Tao/Math-Run/tree/gemini/c3-true-one-third-waves1-16-20270101/carmichael/research/gemini_20270101) | Raw handoff kept intact; reviewed restricted derivatives appear in C3-290, 294 and subsequent notes. Do not treat the full submission as certified. |
| [Antigravity C3 Round 3 / PR #8](https://github.com/Run-Tao/Math-Run/pull/8) | Partial review; mixed-pair and edge restrictions useful, but original implications require corrections. Retain source and audit separately. |
| [Antigravity C3 Round 4 / PR #9](https://github.com/Run-Tao/Math-Run/pull/9) | Restricted CRT and short-vector claims useful; pointwise and rough-modulus claims need scope repairs. Retain original separately. |
| [Antigravity C3 Round 5 / PR #10](https://github.com/Run-Tao/Math-Run/pull/10) | Harmonic windows and unit-form geometry useful with restricted hypotheses; Lean draft and full complement need further work. Retain original separately. |
| [Goldbach PR #1](https://github.com/Run-Tao/Math-Run/pull/1) · [#2](https://github.com/Run-Tao/Math-Run/pull/2) · [#3](https://github.com/Run-Tao/Math-Run/pull/3) · [#4](https://github.com/Run-Tao/Math-Run/pull/4) · [#5](https://github.com/Run-Tao/Math-Run/pull/5) · [#6](https://github.com/Run-Tao/Math-Run/pull/6) | Historical separate Goldbach tracks; do not conflate their conditional claims with the C3 project. Original PRs retained. |
| [All branches](https://github.com/Run-Tao/Math-Run/branches) | No branches or older commits deleted; independent work can continue and be reviewed before integration. |

## 5. Strong Goldbach
- [Research](research/), [reviews](reviews/), and [frontier](NEXT.md). Strong Goldbach remains unproved by this project.

## 6. Contribution workflow
New work should start on a topic branch. Label each claim PROVED (with exact scope), CONDITIONAL, NUMERICAL, REFUTED, or OPEN. Preserve source provenance, independent review records and reproducibility details. Integrate reviewed useful results into main; keep unreviewed or failed routes indexed on their branches. Never infer asymptotic proofs from a finite test. See [COLLABORATION.md](COLLABORATION.md).
