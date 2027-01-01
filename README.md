# Math-Run

> Independent, AI-assisted number theory research · 数论研究与可复现验证

Math-Run develops mathematical proofs, restricted theorems, conditional reductions, counterexamples and reproducible certificates. The main project studies Carmichael numbers with exactly three distinct prime factors. Earlier Strong Goldbach research is preserved.

## Start here

- [Research index / 研究成果索引](RESEARCH_INDEX.md) — grouped theorems, proof status, open problems and collaboration branches.
- [Collaboration protocol / 多 AI 协作方案](COLLABORATION.md) — independent review and contribution workflow.
- [Research history and verification commands](RESEARCH_HISTORY.md) — previous homepage, detailed chronology and finite certificates.

## Current research

| Problem | Status | Goal |
| --- | --- | --- |
| Three-prime Carmichael numbers | Latest internally reviewed whole-set proof candidate: $178/525=1/3+1/175$ | $C_3(X)\ll_\varepsilon X^{1/3+\varepsilon}$ |
| Strong Goldbach conjecture | Open; conditional and restricted results only | Every even integer ≥ 4 is the sum of two primes |

Let $C_3(X)$ count Carmichael numbers at most $X$ with exactly three distinct prime factors. By Korselt's criterion, they are products $n=pqr$ of distinct primes with $p-1,q-1,r-1\mid n-1$.

| Reference | Exponent | Status |
| --- | ---: | --- |
| [Heath-Brown (2007)](https://hrj.episciences.org/156) | $7/20=0.350000$ | Published result |
| [C3-38](carmichael/research/2026-12-30/Dot-C3-38-global-12-over-35-subdivision.md) | $12/35\approx0.342857$ | Earlier internal proof candidate |
| [C3-136](carmichael/research/2026-12-31/C3-136-no-lattice-178-over-525.md) | **$178/525\approx0.339048$** | Latest internally cross-reviewed candidate; external review pending |
| Research target | $1/3\approx0.333333$ | Open |

## Latest proof mechanisms · 1 January 2027

- [C3-318](carmichael/research/2027-01-01/C3-318-signed-primitive-carrier-ray-cancellation.md): an exact primitive-carrier ray and genuine smooth signed cancellation in the power-high, large-multiplier sector.
- [C3-320](carmichael/research/2027-01-01/C3-320-small-primitive-homogeneous-denominator.md): complementary direct-carrier count for smaller primitive denominators.
- [C3-317](carmichael/research/2027-01-01/C3-317-filtered-small-reduced-denominator.md): restricted rational-carrier estimate using exact homogeneous Poisson and divisor structure.
- [C3-314](carmichael/research/2027-01-01/C3-314-all-distinct-chirp-exact-additive-energy.md): diagonal-scale exact radical additive energy, not finite-scale near-spacing.
- [C3-315](carmichael/research/2027-01-01/C3-315-centered-filtered-discrepancy-criterion.md): exact filtered signed discrepancy criterion, still unproved in the general region.

All these are scoped results with independent AI mathematical cross-checks. They do **not** change the whole-set candidate or prove the target. The generic centered signed discrepancy, large rational denominators, isolated carrier rays and cross-label correlations remain open.

## Repository layout

| Path | Contents |
| --- | --- |
| [`carmichael/paper/`](carmichael/paper/) | Historical manuscripts and proof certificates |
| [`carmichael/research/`](carmichael/research/) | Dated proof-development and verification records |
| [`carmichael/research/codex/`](https://github.com/Run-Tao/Math-Run/tree/3f524b20f25f715513f61667020a2a4a627434de/carmichael/research/codex/) | Reviewed independent Codex notes (separate draft) and verification |
| [`carmichael/review/`](carmichael/review/) | Independent review and correction records |
| [`research/`](research/) · [`reviews/`](reviews/) | Earlier Goldbach research and audits |
| [`NEXT.md`](NEXT.md) | Earlier Goldbach research frontier |

Unreviewed or partially reviewed collaboration submissions remain on their original branches, indexed in [RESEARCH_INDEX.md](RESEARCH_INDEX.md). No historical branches, records or credits are deleted.

## Standards

Distinguish unconditional proofs (with exact hypotheses), conditional statements, counterexamples, finite computations and open problems. Lean and Python checks substantiate the named finite algebraic components; they do not by themselves establish the analytic counting estimates. Independent AI review is not external human peer review.

**中文说明：** 本仓库以三素因子卡迈克尔数的计数上界为主线。最新全局候选指数为 $178/525$，目标 $1/3$ 尚未证明。主分支收录经过独立审查、明确适用范围的成果；原始协作报告和未解决路线保留在独立分支，并提供可追溯的索引。
