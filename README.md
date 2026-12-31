# Math-Run

> Independent, AI-assisted research in number theory · 数论研究与可复现验证

Math-Run maintains mathematical manuscripts, proof-development records, counterexamples, computational certificates and formal verification. Its current focus is counting Carmichael numbers with exactly three prime factors; the earlier strong Goldbach research remains available.

## Collaborate with us

For independent AI or human collaborators: [multi-agent collaboration and review protocol / 多 AI 协作方案](COLLABORATION.md). It includes the current research targets, suggested independent roles, evidence standards, asynchronous GitHub workflow, and a copy-ready prompt.

## Research overview

| Research direction | Current status | Target |
| --- | --- | --- |
| Three-prime Carmichael numbers | **Latest unconditional upper-bound proof candidate:** $178/525=1/3+1/175\approx0.339048$; independently audited by AI agents | $C_3(X)\ll_\varepsilon X^{1/3+\varepsilon}$ |
| Strong Goldbach conjecture | Open; conditional reductions, local estimates, and finite verification | Every even integer $N\ge 4$ is a sum of two primes |

## 1. Three-prime Carmichael numbers

Let $C_3(X)$ count Carmichael numbers $n\le X$ with exactly three distinct prime factors. By Korselt's criterion, these are squarefree products $n=pqr$ for which $p-1$, $q-1$ and $r-1$ all divide $n-1$.

The earlier manuscript develops the $58/169$ candidate. The previous composite-modulus determinant and lattice-subdivision argument yielded the internally cross-reviewed $12/35$ candidate:

$C_3(X)\ll_\varepsilon X^{12/35+\varepsilon}.$

See [the global proof-development note C3-38](carmichael/research/2026-12-30/Dot-C3-38-global-12-over-35-subdivision.md). The 13-page English V3.0 companion remains a proof foundation; the latest $178/525$ candidate and new proof are linked in the update below. External peer review is still pending.

| Reference | Upper-bound exponent | Status |
| --- | ---: | --- |
| [Heath-Brown (2007)](https://hrj.episciences.org/156) | $7/20=0.350000$ | Published result |
| Math-Run, manuscript V2.1 | $58/169\approx0.343195$ | Earlier internally reviewed candidate |
| Math-Run, determinant subdivision (C3-38) | $12/35\approx0.342857$ | Prior internally cross-reviewed candidate |
| Math-Run, adaptive recentered prism (C3-123) | $119/348\approx0.341954$ | Prior independently AI-reviewed candidate |
| Math-Run, integral factorial and center rarity (C3-136) | **$178/525\approx0.339048$** | Latest independently AI-reviewed proof candidate; external review pending |
| Research objective | $1/3\approx0.333333$ | Open |

The approach combines an exact Korselt parametrization, affine lattice counting, geometry of numbers, a switched-modulus square sieve, and finite-field Fourier estimates. The new improvement uses a composite-modulus determinant, uniform affine point counting, and lattice subdivision; it does not assume the proposed short-arc estimate. The exponent optimization is checked separately with exact rational arithmetic and Lean. No RH or GRH is assumed in the manuscript.

### Latest research update · 31 December 2026

**15:32 Beijing update: $C_3(X)\ll_\varepsilon X^{178/525+\varepsilon}=X^{1/3+1/175+\varepsilon}$.** The direct no-affine-lattice proof combines the [integral factorial determinant](carmichael/research/2026-12-31/C3-135-integral-coordinate-factorial-determinant.md), two birational projections and the uniform exceptional-center bound; it depends on the earlier analytic divisor, determinant-moment and switched-modulus square-sieve inputs, not an unproved energy estimate. [C3-136 full proof](carmichael/research/2026-12-31/C3-136-no-lattice-178-over-525.md) · [exact rational checker](carmichael/research/2026-12-31/C3NoLattice175Certificate.py) · [compiled finite Lean checks](carmichael/research/2026-12-31/C3Factorial175Certificate.lean). Multiple independent AI reviewers reproduced the strict margin. External human peer review is still pending. The earlier n=116 records below remain useful for proof history.

**Endpoint research direction (abstract, not exponent fitting).** [C3-137: uniform obstruction and endpoint lemma](carmichael/research/2026-12-31/C3-137-uniform-profile-obstruction-and-endpoint-lemma.md) proves that even optimally chosen lower-set profiles in the present factorial-determinant/refinement architecture cannot reach $1/3$, including at genuinely live nearby boxes and with idealized zero persistent-curve cost. It does **not** rule out new counting methods. The precise next objective is a uniform averaged divisor incidence saving $N(A,B,C,M)\ll_\varepsilon BM(AC/B^2)^{1/3}X^\varepsilon$ when $B^2>AC$; this would prove the conjecture directly. That lemma remains open. [C3-138: exact A2 cluster and Plücker frieze formulation](carmichael/research/2026-12-31/C3-138-exact-cluster-pentagon-fiber.md) gives an independent fixed-parameter arithmetic surface, a rigorous period-five/no-rotation obstruction, and the gap-adaptive uniform fiber-count target. The integer pentagon and all ten minor identities are symbolically verified in Lean. The [reversible Euclidean descent C3-139](carmichael/research/2026-12-31/C3-139-generalized-euclidean-descent.md) genuinely reduces the expanded Gram state but preserves the terminal inverse residue. The [averaged hard-box countermodel C3-141](carmichael/research/2026-12-31/C3-141-averaged-hard-box-relaxed-countermodel.md) shows that omitting square integrality and primality is insufficient even on average. [C3-146](carmichael/research/2026-12-31/C3-146-affine-torus-descent-squarepart-obstruction.md) proves an affine-generator descent requires a large discriminant squarepart, a power-sparse sector around the critical scales. These results guide the search for a genuinely new average counting argument, not another arbitrary fitted exponent. Positive abstract sectors are [C3-147: weighted rational-gap bands](carmichael/research/2026-12-31/C3-147-weighted-rational-gap-endpoint-sector.md) and [C3-150: positive norm completion](carmichael/research/2026-12-31/C3-150-positive-norm-completion-small-minimum.md), which gives the restricted bound $N\ll_\varepsilon AR^2X^\varepsilon$ on common-class reduced minima $r\le R$. [C3-152](carmichael/research/2026-12-31/C3-152-eisenstein-small-conductor-extension.md) extends the latter to nonfundamental orders and stable ideals, with a cross-audited hybrid bound over dyadic conductor ranges. A substantially simpler [C3-153 elementary reduced-form theorem](carmichael/research/2026-12-31/C3-153-unconditional-reduced-form-positive-norm.md) removes all discriminant, conductor and norm-coprimality hypotheses from that count: on balanced critical boxes, every actual tuple has an integral reduced binary form and the same $AR^2$ bound. Its eight universal algebraic identities are [kernel-checked in Lean](carmichael/research/2026-12-31/C3ElementaryForm.lean). [C3-155](carmichael/research/2026-12-31/C3-155-universal-common-lattice-triangle.md) proves the exact three-vector lattice triangle and equality of all vertex minima. [C3-156](carmichael/research/2026-12-31/C3-156-rational-minimum-pell-sectors.md) derives a gcd-free recovery and an endpoint count for weighted rational-minimum major arcs via a Pell norm, including degenerate slopes. **[C3-157](carmichael/research/2026-12-31/C3-157-triangle-reduced-minimum-gap-count.md) substantially expands the endpoint sector:** the three short coordinates and a nonzero rational-line resultant give $N(r\le R)\ll_\varepsilon X^\varepsilon M\sqrt{ABC}(R/M)^{3/2}$ in balanced critical boxes, hence the endpoint for $R\le M(ABC)^{-1/9}$. At the historical T35 scale this reaches $R\le T^{49/9}$, beyond the earlier $T^{23/6}$ threshold. This is independently AI-audited, not a new global exponent. The generic high-minimum region remains open.

**Earlier same-day improvement candidate: $C_3(X)\ll_\varepsilon X^{119/348+\varepsilon}$, where $119/348=1/3+1/116$.** The prior $12/35=1/3+1/105$ candidate has been superseded internally. The new proof uses the recentered integer graph prism and height-sensitive persistent curve estimates, with an exact adaptive-width global certificate. This is an unconditional proof candidate based on the previously reviewed analytic chain, not an externally peer-reviewed theorem. The $1/3$ endpoint remains open.

| Latest proof records | Result |
| --- | --- |
| [C3-121 generic critical-box prism](carmichael/research/2026-12-31/C3-121-recentered-generic-critical-prism.md) | Strict count for the full critical box, no norm witness or factorability premise |
| [C3-122 localized global transfer](carmichael/research/2026-12-31/C3-122-strict-global-localized-transfer.md) | First conservative global improvement; [Lean arithmetic certificate](carmichael/research/2026-12-31/C3RecenteredCertificate.lean), [build log](carmichael/research/2026-12-31/C3-Recentered-Lean-build.txt) |
| **[C3-123 adaptive global proof](carmichael/research/2026-12-31/C3-123-adaptive-global-119-over-348.md)** · [Exact rational certificate](carmichael/research/2026-12-31/C3Direct116Certificate.py) | **$119/348=1/3+1/116$**; exact 26-vertex optimization reproduced independently, strictly below target |
| [C3-116 nonlinear residue-root prisms](carmichael/research/2026-12-31/C3-116-nonlinear-residue-root-prisms.md) | Every fixed mixed-witness positive-power threshold removed in its restricted sector |
| [C3-114 Dirichlet-averaged high-gcd energy](carmichael/research/2026-12-31/C3-114-dirichlet-averaged-high-gcd-energy.md) · [C3-117 near-rational carries](carmichael/research/2026-12-31/C3-117-near-rational-carry-pruning.md) | Strict restricted Fourier and actual-count savings |
| [C3-120 metaplectic sum-divisor flattening](carmichael/research/2026-12-31/C3-120-metaplectic-sum-divisor-flattening.md) | New first-power sum-divisor sector, including retained composite moduli |
| [C3-119 first-modulus relaxation obstruction](carmichael/research/2026-12-31/C3-119-first-modulus-relaxation-obstruction.md) | Rigorous lower barrier for the relaxed model, not actual Carmichael counts |

The earlier V3.0 manuscript below remains the prior $12/35$ proof foundation; the $119/348$ proof is documented in C3-121–123, with newer independent transfers and improvements through C3-136.

### Manuscript and verification

| Resource | Description |
| --- | --- |
| [English V3.0 companion (PDF)](carmichael/paper/C3-Manuscript-v3.0-12-over-35-Companion.pdf) · [LaTeX](carmichael/paper/C3-Manuscript-v3.0-12-over-35-Companion.tex) · [full exact range certificate](carmichael/paper/c3_v3_certificate.py) | New complete determinant and subdivision argument with the earlier analytic dependencies |
| [Global $12/35$ proof-development note](carmichael/research/2026-12-30/Dot-C3-38-global-12-over-35-subdivision.md) · [determinant proof](carmichael/research/2026-12-30/Dot-C3-37-balanced-cell-adic-determinant.md) · [finite exact certificate](carmichael/research/2026-12-30/C3-Balanced-Subdivision-Certificate.py) | New proof candidate; independent internal review and exact Python verification |
| [Parameterized conditional family $1/3+1/n$](carmichael/research/2026-12-30/Dot-C3-40-wing-parametric-extended-transfer.md) · [finite Lean certificate](carmichael/research/2026-12-30/C3WingParametric.lean) | Exact conditional transfer; the required uniform signed estimate is open |
| [Local parameter criterion](carmichael/research/2026-12-30/Dot-C3-41-dirichlet-parameterized-local-criterion.md) · [squarefree-kernel localization](carmichael/research/2026-12-30/Dot-C3-42-squarefree-kernel-large-sieve-localization.md) | Local conditional square-sieve/collision targets and the low-kernel obstacle |
| [Finite boundary diagnostic](carmichael/research/2026-12-30/Dot-C3-43-wing-finite-collision-sign-diagnostic.md) · [C++ source](carmichael/research/2026-12-30/C3-Wing-Finite-Diagnostic.cpp) | Exact finite counts and signed-character checks for T=2–5; not an asymptotic proof |
| [Aggregate reciprocity at new boundary](carmichael/research/2026-12-30/Dot-C3-39-aggregate-reciprocity-weak-count.md) | Independently proved weak-graph bound reaches but does not beat new exponent |
| [Subdivision Lean certificate](carmichael/research/2026-12-30/C3Subdivision.lean) · [build log](carmichael/research/2026-12-30/C3Subdivision-build.txt) | 35 additional finite arithmetic declarations, compiled independently with Lean 4.19.0 |
| [English manuscript V2.1 (LaTeX)](carmichael/paper/C3-Manuscript-v2.1-58-over-169.tex) | Earlier $58/169$ proof and analytic ingredients |
| [English research supplement (PDF)](carmichael/paper/C3-Supplement.pdf) · [LaTeX source](carmichael/paper/C3-Supplement.tex) | Seven-page companion note; conditional exponent transfers and collision reductions |
| [Revision history](carmichael/paper/C3-Manuscript-v2.1-CHANGELOG.txt) | Changes following independent review |
| [Complete proof-development record](carmichael/research/2026-12-30/Dot-C3-14-uniform-square-sieve-58-over-169.md) | Derivation and exponent certificate |
| [Exact Python certificate](carmichael/paper/C3-Square-Sieve-Certificate.py) | Rational linear-optimization checks |
| [Lean formalization](carmichael/research/2026-12-30/C3SquareFinal.lean) · [build log](carmichael/research/2026-12-30/C3SquareFinal-build.txt) | 47 verified declarations for the exponent inequalities |
| [Current obstacles](carmichael/research/2026-12-30/Dot-C3-15-swarm-unified-target-and-obstructions.md) · [field and root refinements](carmichael/research/2026-12-30/Dot-C3-16-field-tail-and-joint-root-chart.md) | Exact local results and remaining gap toward $1/3$ |
| [Endpoint reduction](carmichael/research/2026-12-30/Dot-C3-17-uniform-signed-mean-reduction.md) · [parametric exponent transfer](carmichael/research/2026-12-30/Dot-C3-18-parametric-signed-mean-exponent.md) | Independently audited conditional reductions; the signed average is unproved |
| [Parametric Lean certificate](carmichael/research/2026-12-30/C3JointParametric.lean) · [build log](carmichael/research/2026-12-30/C3JointParametric-build.txt) | 24 verified parameterized exponent statements; analytic hypothesis not formalized |
| [Restricted-modulus refinement](carmichael/research/2026-12-30/Dot-C3-21-factorable-modulus-joint-shifts.md) · [universal amplifier barrier](carmichael/research/2026-12-30/Dot-C3-22-universal-positive-amplifier-barrier.md) | Local gain and proof-strategy limitation, not a global bound |
| [Relaxation-density obstruction](carmichael/research/2026-12-30/Dot-C3-23-prime-modulus-relaxation-density.md) · [Discriminant collision criterion](carmichael/research/2026-12-30/Dot-C3-24-discriminant-collision-transfer.md) | Second approach without auxiliary primes; cross-parameter energy estimate unproved |
| [Combined transfer curve](carmichael/research/2026-12-30/Dot-C3-25-combined-transfer-threshold.md) | Conditional improvement threshold weakened to $\eta>1/9$ or collision saving $\nu>2/9$ |
| [Combined Lean certificate](carmichael/research/2026-12-30/C3CombinedTransfer.lean) · [build log](carmichael/research/2026-12-30/C3CombinedTransfer-build.txt) | 21 verified combined-transfer statements; analytic hypothesis not formalized |
| [Critical-neighborhood criterion](carmichael/research/2026-12-30/Dot-C3-27-localized-improvement-criterion.md) · [Lean certificate](carmichael/research/2026-12-30/C3LocalizationEnergy.lean) | 6 additional formalized localization statements; local energy saving would improve global exponent |
| [Nonaxis sectors](carmichael/research/2026-12-30/Dot-C3-28-nonaxis-collision-and-nonunit-sector.md) · [Small-remainder bound](carmichael/research/2026-12-30/Dot-C3-29-small-root-difference-remainders.md) | Unconditional local counting gains; generic critical box remains open |
| [Low-height collision pruning](carmichael/research/2026-12-30/Dot-C3-30-projective-height-collision-pruning.md) · [Third-moment sector](carmichael/research/2026-12-30/Dot-C3-31-third-moment-small-signed-determinant.md) · [Close-moduli quadratic pruning](carmichael/research/2026-12-30/Dot-C3-32-close-moduli-quadratic-pruning.md) | New independently checked exceptional-sector savings and a joint-congruence target; generic estimate open |
| [C3-46: factorable h or t](carmichael/research/2026-12-30/Dot-C3-46-factorable-h-or-t-restricted-saving.md) · [C3-48: square-part pruning](carmichael/research/2026-12-30/Dot-C3-48-squarepart-pruning-and-factorability.md) | Unconditional restricted square-sieve savings; joint rough complement remains open |
| [C3-47: separable adic Fourier axes](carmichael/research/2026-12-30/Dot-C3-47-separable-adic-axis-pruning.md) · [C3-49: inverse-chart conductor pruning](carmichael/research/2026-12-30/Dot-C3-49-inverse-chart-conductor-pruning.md) | New exact congruences and restricted Fourier savings; generic signed correlations remain open |
| [C3-50: fixed-a energy criterion](carmichael/research/2026-12-30/Dot-C3-50-fixed-a-energy-conditional-transfer.md) | Simpler conditional \(1/3+1/n\) family, with explicit counterexamples to an unrestricted all-box energy hypothesis |
| [C3-51: even composite modulus](carmichael/research/2026-12-30/Dot-C3-51-even-modulus-adic-axis-extension.md) · [C3-52: discriminant fibres](carmichael/research/2026-12-30/Dot-C3-52-fixed-discriminant-fibre-pruning.md) · [C3-53: conic fibres](carmichael/research/2026-12-30/Dot-C3-53-conic-fibres-and-curve-cover-target.md) | All moduli lower axes (with explicit even exceptional mode), local fibre gains, conditional curve-cover target |
| [C3-54: sharpened fixed-a energy family](carmichael/research/2026-12-30/Dot-C3-54-sharpened-fixed-a-energy-family.md) · [Lean coefficient certificate](carmichael/research/2026-12-30/C3SameAEnergy.lean) · [build log](carmichael/research/2026-12-30/C3SameAEnergy-build.txt) | Any uniform $\kappa<1$ energy saving on surviving boxes would improve $12/35$; no such saving established |
| [C3-55: radical denominator and conic pruning](carmichael/research/2026-12-30/Dot-C3-55-radical-denominator-and-conic-pruning.md) | Stronger bounds for retained actual-square fibres on specified polynomial graphs and conics; no generic cover |
| [C3-56: symmetric inverse-chart conductor pruning](carmichael/research/2026-12-30/Dot-C3-56-symmetric-inverse-conductor-pruning.md) | After sparse actual-tuple deletions, both large-gcd frequency sectors are strictly saved; generic signed modes remain open |
| [C3-57: secondary norm and common divisors](carmichael/research/2026-12-30/Dot-C3-57-secondary-norm-and-common-divisor-pruning.md) · [C3-58: composite low-cell cubic tail](carmichael/research/2026-12-30/Dot-C3-58-composite-low-cell-cubic-tail.md) | Independent local pruning of exceptional common divisors and crowded cells |
| [C3-59: all-prime-power constant-s cutoff](carmichael/research/2026-12-30/Dot-C3-59-all-prime-power-constant-s-cutoff.md) · [C3-60: reduced Gram minimum](carmichael/research/2026-12-30/Dot-C3-60-reduced-Gram-form-minimum-pruning.md) | Alternative prime-power argument and exact quadratic-form geometry; small-minimum sector saved |
| [C3-61: conditioned cells and common Fourier frequencies](carmichael/research/2026-12-30/Dot-C3-61-conditioned-cells-and-common-frequency-projection.md) · [C3-62: fixed low sum and restricted collision energy](carmichael/research/2026-12-30/Dot-C3-62-fixed-low-sum-and-restricted-collision-energy.md) | All-composite projection and restricted near-product/reciprocal collision savings |
| [C3-63: relaxed polynomial-graph fibre bound](carmichael/research/2026-12-30/Dot-C3-63-relaxed-polynomial-graph-fibre-bound.md) | Each specified irreducible conic costs $O_\varepsilon(X^\varepsilon(1+K^{1/3}))$, even for relaxed nonsquare discriminants; no uniform cover proved |
| [C3-64: reciprocal fibre and offset countermodel](carmichael/research/2026-12-30/Dot-C3-64-offset-countermodel-and-exact-reciprocal-fibre.md) · [C3-65: quantitative neighborhood margins](carmichael/research/2026-12-30/Dot-C3-65-quantitative-neighborhood-pruning.md) | Exact reciprocal fibre estimate; failure of arbitrary offsets; strict local margins |
| [C3-66: rational-ratio sectors](carmichael/research/2026-12-30/Dot-C3-66-rational-ratio-restricted-pruning.md) · [C3-68: genuine inverse quotient orbit sums](carmichael/research/2026-12-30/Dot-C3-68-inverse-quotient-orbit-cancellation.md) | Restricted arithmetic counting and genuine one-variable orbit cancellation; no generic carry transfer |
| [Antigravity R2 12/35 audit](carmichael/review/antigravity_r2/Antigravity-R2-12-over-35-Audit.md) · [adversarial script](carmichael/review/antigravity_r2/test_c3_37_determinant_adversarial.py) | Independently reproduced existing candidate and finite certificates; external human review still pending |
| [Antigravity R2 factorable-a](carmichael/research/antigravity_r2/Antigravity-R2-Energy-Geom-Reviewed.md) · [C3-67: two-stage subdivision extension](carmichael/research/2026-12-30/Dot-C3-67-factorable-a-two-stage-subdivision.md) | Independently revised local theorem: divisor range $\Delta_0<61031228/174665519\approx0.349418$ at the critical wing; prime/rough complement remains open |
| [Antigravity R2 analytic extracts](carmichael/research/antigravity_r2/Antigravity-R2-Moments-Analytic-Reviewed.md) · [independent corrections](carmichael/review/antigravity_r2/Dot-R2-Moments-Independent-Corrections.md) · [reproduction log](carmichael/research/antigravity_r2/Dot-Independent-Replay.txt) | Corrected two-point and middle-digit results, fourfold correlation remains conditional; two Lean files recompiled |
| [C3-69: quadratic norm conductor](carmichael/research/2026-12-30/Dot-C3-69-imaginary-norm-conductor-interaction.md) · [C3-70: two-quotient orbit](carmichael/research/2026-12-30/Dot-C3-70-two-quotient-transported-orbit.md) | Restricted norm-pruning, exact ideal pairing and two-inverse quotient cancellation |
| [C3-71: generic Sp4 fourth correlations](carmichael/research/2026-12-30/Dot-C3-71-generic-Sp4-and-fourth-correlations.md) · [C3-74: squarefree joint even moments](carmichael/research/2026-12-30/Dot-C3-74-squarefree-joint-even-moments.md) | Unconditional generic correlation and averaged squarefree-modulus estimates, including exceptional primes; hard PV boundary still ties |
| [C3-72: mixed coprime determinant](carmichael/research/2026-12-30/Dot-C3-72-factorable-a-full-mixed-determinant.md) · [C3-73: Taylor recentering](carmichael/research/2026-12-30/Dot-C3-73-quadratic-Taylor-recenter.md) · [C3-75: analytic determinant](carmichael/research/2026-12-30/Dot-C3-75-analytic-archimedean-determinant.md) · [finite certificate log](carmichael/research/2026-12-30/C3-Factorable-Extensions-Build.txt) | Factorable-a restricted cutoff extended to $\Delta_0<0.5180499675$; prime and rough complement remain; global exponent still $12/35$ |

| [C3-76](carmichael/research/2026-12-30/Dot-C3-76-pointwise-inverse-quotient-Gowers.md) · [C3-77](carmichael/research/2026-12-30/Dot-C3-77-pointwise-Laurent-inverse-quotient.md) · [C3-78](carmichael/research/2026-12-30/Dot-C3-78-higher-quotient-hybrid-phases.md) | Genuine inverse-quotient pointwise power cancellation, including Laurent and higher lift phases; not yet an integrated signed saving |
| [C3-79](carmichael/research/2026-12-30/Dot-C3-79-grouped-energy-dual-ratio-pruning.md) · [C3-83](carmichael/research/2026-12-30/Dot-C3-83-rough-composite-dual-ratio-pruning.md) · [C3-80](carmichael/research/2026-12-30/Dot-C3-80-centered-h0-generalized-quotient.md) | Dual-lattice exceptional-pair pruning over prime and rough composite moduli, and restricted centered-quotient fibres; generic good pairs remain open |
| [C3-81](carmichael/research/2026-12-30/Dot-C3-81-first-norm-squarepart-sectors.md) · [C3-82](carmichael/research/2026-12-30/Dot-C3-82-prime-a-dual-null-support-incidence.md) · [C3-84](carmichael/research/2026-12-30/Dot-C3-84-exact-reciprocal-dilation-spacing.md) | Norm squarepart pruning, alternative exact prime-modulus stationary-support bound at the critical scale, and reciprocal dilation spacing; no global saving |

| [C3-85](carmichael/research/2026-12-30/Dot-C3-85-target-dilation-Bessel-obstruction.md) · [C3-86](carmichael/research/2026-12-30/Dot-C3-86-short-mask-two-point-obstruction.md) | Exact target dilation overlap and short-mask relations; precise obstructions to naive Bessel and absolute sparse-cube transfer |
| [C3-87](carmichael/research/2026-12-30/Dot-C3-87-large-common-edge-primitive-lattice.md) | Actual-equation primitive-lattice bound on large common-edge divisors; the top sector improves from $T^{12}$ to $T^{10}$, independently of primality |
| [C3-88](carmichael/research/2026-12-30/Dot-C3-88-exact-dual-return-to-carry.md) · [C3-89](carmichael/research/2026-12-30/Dot-C3-89-normalized-middle-compatible-carry.md) | Exact stationary-support/phase return and genuine normalized pointwise carry cancellation on fixed middle-compatible labels; integrated generic saving still open |

| [C3-90](carmichael/research/2026-12-30/Dot-C3-90-repeated-residue-and-horizontal-direction-pruning.md) · [C3-94](carmichael/research/2026-12-30/Dot-C3-94-full-s-CRT-same-low-pruning.md) · [C3-97](carmichael/research/2026-12-30/Dot-C3-97-composite-CRT-low-class-moments.md) | Actual repeated-residue and low-direction pruning; fourth moments within a low class or one sufficiently large divisor class. Cross-class moment remains open |
| [C3-91](carmichael/research/2026-12-30/Dot-C3-91-uniform-large-common-first-edge-removal.md) · [C3-93](carmichael/research/2026-12-30/Dot-C3-93-norm-sum-common-divisor-pruning.md) · [C3-95](carmichael/research/2026-12-30/Dot-C3-95-unified-joint-norm-divisor-lattices.md) · [C3-96](carmichael/research/2026-12-30/Dot-C3-96-dual-and-mixed-lcm-pruning.md) | Unified actual norm-divisor sector bounds, including fixed linear families and mixed least-common-multiple witnesses; no generic saving |
| [C3-92](carmichael/research/2026-12-30/Dot-C3-92-composite-large-prime-quotient-pointwise.md) · [C3-98](carmichael/research/2026-12-30/Dot-C3-98-other-vertex-common-gcd-lift-lines.md) | Composite pointwise phase cancellation and middle-range other-vertex gcd pruning; neither solves the generic critical sector |
| [C3NormGcd Lean certificate](carmichael/research/2026-12-30/C3NormGcd.lean) · [root rebuild log](carmichael/research/2026-12-30/C3NormGcd-build.txt) | 13 exact gcd, divisor identity and exponent declarations compiled with Lean 4.19.0; no analytic or lattice proof formalized |

| [C3-99](carmichael/research/2026-12-30/Dot-C3-99-mixed-overlap-product-pruning.md) · [C3-102](carmichael/research/2026-12-30/Dot-C3-102-norm-t-gcd-pruning.md) | Overlapping proper primal–dual products and power-large norm–t gcd pruning; restricted arithmetic savings |
| [C3-100](carmichael/research/2026-12-30/Dot-C3-100-aggregate-moments-repeated-pair-absorption.md) | Fourth-moment absorption of repeated pairs, including large-divisor low classes; genuinely separated quadruples remain open |
| [C3-101](carmichael/research/2026-12-30/Dot-C3-101-both-other-top-gcd-Pell-overlap.md) | Exact Pell-conic reduction excludes simultaneous top common gcds at the other vertices; an isolated top sector remains |
| [C3MixedProduct Lean](carmichael/research/2026-12-30/C3MixedProduct.lean) · [root rebuild log](carmichael/research/2026-12-30/C3MixedProduct-build.txt) | Four additional finite exponent and local valuation declarations, independently compiled with Lean 4.19.0 |

| [C3-103](carmichael/research/2026-12-30/Dot-C3-103-unified-effective-mixed-norm-product.md) · [C3-104](carmichael/research/2026-12-30/Dot-C3-104-norm-algebraic-gcd-avoidance.md) | Unified weighted witness pruning and prescribed algebraic norm-gcd avoidance, including discriminant and conductor deletions |
| [C3-106](carmichael/research/2026-12-30/Dot-C3-106-large-divisor-determinant-pair-absorption.md) | Stronger 23/40 large-divisor pair separation using a modular determinant and bounded-degree curves; generic separated fourth moment open |
| [C3-107](carmichael/research/2026-12-30/Dot-C3-107-quotient-Gram-lattice-Farey-adjacencies.md) · [C3-108](carmichael/research/2026-12-30/Dot-C3-108-rational-auxiliary-curve-integral-points.md) | Independent geometric inspiration: exact rank-two Gram lattice and three unimodular adjacencies, plus uniform subpower rational-curve lemma |
| [C3BaseDivisor Lean](carmichael/research/2026-12-30/C3BaseDivisor.lean) · [root build log](carmichael/research/2026-12-30/C3BaseDivisor-build.txt) | 10 additional public finite identities and inequalities independently compiled; no full analytic proof formalized |

| [C3-109](carmichael/research/2026-12-30/Dot-C3-109-isolated-top-graph-determinant.md) · [Lean finite classification](carmichael/research/2026-12-30/C3IsolatedTop.lean) · [root build log](carmichael/research/2026-12-30/C3IsolatedTop-build.txt) | Reviewed isolated top deletion; combined with C3-91/98, all three large shared-edge gcd sectors above the T^(1+δ) threshold are removable |
| [C3-110](carmichael/research/2026-12-30/Dot-C3-110-middle-canonical-relaxation-barriers.md) | Explicit countermodels for weakened middle/canonical arguments, not counterexamples to the actual counting conjecture |

**Current frontier:** The strongest internally reviewed global candidate remains $12/35$. The remaining challenge is a generic strict saving in the critical neighborhood. The new fixed-$a$ discriminant energy criteria (C3-50/54) gives a simple sufficient conditional route to $1/3+1/n$, while C3-46–49 and C3-51 unconditionally handle restricted factors and frequencies, and C3-52/53/55/63 bound individual curve fibres. C3-57–68 further isolate the hard generic sectors. In particular, C3-67/72/73/75 progressively extend Antigravity's restricted factorable-a pruning to divisor exponent 0.5180499675; C3-71 proves the generic Sp4 fourth correlations and C3-74 averages them over squarefree moduli, but the hard scale still ties. C3-68/70 provide genuine inverse-quotient orbit cancellation without solving the cross-cell carry problem. C3-76–78 establish genuine pointwise high-lift quotient cancellation, while C3-79/80/83 prune exceptional grouped pairs and C3-81 removes further norm squarepart sectors. C3-82 gives a different stationary-support proof of the prime-a critical-scale bound, and C3-84 proves exact reciprocal dilation spacing, but neither by itself beats the critical scale. C3-87 settles the previously outstanding large common-edge divisor sector directly using primitive vectors in an exact lattice. C3-88 identifies the unit stationary-support Fourier sum exactly with the original high carry; C3-89 proves pointwise cancellation with the actual middle condition, but only for fixed labels. C3-91 completely removes large first-edge gcds; C3-95 and C3-96 prove joint actual gcd/linear-form and mixed-lcm pruning, while C3-98 removes the middle range at the other vertices (top near-prime residual still open). C3-90/94/97 remove further low-cell sectors and C3-92 extends fixed-parameter pointwise cancellation to composite moduli. C3-99 further exploits proper primal-dual witness overlap, and C3-102 prunes any power-large norm–t gcd. C3-100 absorbs repeated or large-divisor-congruent pairs out of the fourth moment. C3-101 (with its strengthened triple-edge cutoff) removes simultaneous top common divisors at both other vertices. C3-103/104 eliminate a broader family of prescribed arithmetic resonances; C3-106 refines pair absorption and C3-107/108 give exact geometric structure and an integral-point lemma on rational curves. C3-109 eliminates the isolated top sector as well, by a two-function integral graph determinant and complete low graph-degree classification. All three shared-edge gcds can now be restricted to less than T^(1+δ) for any fixed δ>0 after strict deletions. The generic small-gcd sector and genuinely separated fourth moment remain unresolved. No improvement for arbitrary $n>105$ is proved.

To reproduce the finite certificates from the repository root:

```bash
python3 carmichael/paper/C3-Square-Sieve-Certificate.py
python3 carmichael/research/2026-12-30/C3-Balanced-Subdivision-Certificate.py
python3 carmichael/paper/c3_v3_certificate.py
python3 carmichael/research/2026-12-30/C3-Wing-Parametric-Certificate.py
# Lean 4.19.0 (Std)
lean carmichael/research/2026-12-30/C3SquareFinal.lean
lean carmichael/research/2026-12-30/C3JointParametric.lean
lean carmichael/research/2026-12-30/C3CombinedTransfer.lean
lean carmichael/research/2026-12-30/C3LocalizationEnergy.lean
lean carmichael/research/2026-12-30/C3Subdivision.lean
lean carmichael/research/2026-12-30/C3WingParametric.lean
lean carmichael/research/2026-12-30/C3SameAEnergy.lean
lean carmichael/research/2026-12-30/C3NormGcd.lean
lean carmichael/research/2026-12-30/C3MixedProduct.lean
lean carmichael/research/2026-12-30/C3BaseDivisor.lean
lean carmichael/research/2026-12-30/C3IsolatedTop.lean
```

The Lean file verifies the finite algebraic and optimization component, **not** the analytic square-sieve argument or the full counting theorem. Internal AI-assisted review is not external mathematical peer review.

## 2. Strong Goldbach conjecture

The Goldbach project studies explicit formulae, zero-phase sums, sieve and Fourier estimates, and deterministic geometric representations. Several reductions and local statements have been investigated. The required pointwise positivity for every sufficiently large even integer is not proved.

- [Research records](research/)
- [Independent review records](reviews/)
- [Goldbach research frontier](NEXT.md)

## Research standards

- Distinguish unconditional proofs, conditional statements, conjectures, counterexamples, and finite numerical or formal checks.
- Publish independently reviewed results and reproducible certificates; maintain a dated revision history and correct errors openly.
- Do not infer an infinite theorem from finite tests, or claim peer-reviewed publication from AI-assisted internal review.

**中文说明：** 本仓库目前以三素因子卡迈克尔数的计数上界为主线，同时保留强哥德巴赫猜想的研究记录。此前 $58/169$ 与 $12/35$ 的证明候选已进一步推进至 $178/525=1/3+1/175$，通过独立 AI 交叉审查，尚待外部数学同行审查；目标 $1/3$ 仍未解决。当前重点是统一的抽象计数定理，而非拟合新的指数。所有论文、证明与验证均按其实际审查范围标注。

_Last updated: 31 December 2026._
