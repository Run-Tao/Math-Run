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
| Three-prime Carmichael numbers | Latest internally reviewed whole-set proof candidate: $29/86=1/3+1/258$ | $C_3(X)\ll_\varepsilon X^{1/3+\varepsilon}$ |
| Strong Goldbach conjecture | Open; conditional and restricted results only | Every even integer ≥ 4 is the sum of two primes |

Let $C_3(X)$ count Carmichael numbers at most $X$ with exactly three distinct prime factors. By Korselt's criterion, they are products $n=pqr$ of distinct primes with $p-1,q-1,r-1\mid n-1$.

| Reference | Exponent | Status |
| --- | ---: | --- |
| [Heath-Brown (2007)](https://hrj.episciences.org/156) | $7/20=0.350000$ | Published result |
| [C3-38](carmichael/research/2026-12-30/Dot-C3-38-global-12-over-35-subdivision.md) | $12/35\approx0.342857$ | Earlier internal proof candidate |
| [C3-136](carmichael/research/2026-12-31/C3-136-no-lattice-178-over-525.md) | $178/525\approx0.339048$ | Earlier internally cross-reviewed candidate |
| [PR #14 integral quotient](https://github.com/Run-Tao/Math-Run/pull/14) ([independent audit](carmichael/review/codex/PR14-independent-global-transfer-audit.md)) | **$29/86\approx0.337209$** | Current internally cross-reviewed proof candidate; external review pending |
| Research target | $1/3\approx0.333333$ | Open |

## Latest proof mechanisms · 2 January 2027

- **Global proof candidate:** [PR #14 independent audit](carmichael/review/codex/PR14-independent-global-transfer-audit.md) checks the new integral curve quotient determinant and complete finite parameter transfer under the inherited analytic inputs. Its fixed-budget limiting candidate is $104208155/309034224\approx0.337206$. Neither finite computation nor AI review alone certifies the analytic chain.
- **Uniform height, not fraction tuning:** [C3-446](carmichael/research/2027-01-02/C3-446-linear-degree-projective-mahler-height.md) establishes a degree-linear projective Mahler-height gain in the specified taper regimes, including simple roots. [C3-450](carmichael/research/2027-01-02/C3-450-weighted-integral-auxiliary-kernel-height.md) supplies an exact weighted auxiliary kernel height and rank mechanism; the nonpersistent surface count still needs additional information.
- **Direct endpoint reduction:** [C3-448](carmichael/research/2027-01-02/C3-448-direct-light-fiber-pair-transfer.md) reduces the target to an actual low-mutual-gcd distinct-pair bound $L_2(G)\ll_\varepsilon X^{2/3+\varepsilon}/Q$, with the established high-gcd fiber deletions. The remaining high-conductor signed pair mean is **open**. This route avoids the previous additional triple-moment loss.
- **Actual local structure:** [C3-445](carmichael/research/2027-01-02/C3-445-noncollinear-primitive-content-height.md) proves exact primitive normal-content and affine-area identities, with a [Lean-checked algebraic component](carmichael/research/2027-01-02/C3NoncollinearContentAlgebra.lean). [C3-438](carmichael/research/2027-01-02/C3-438-full-joint-anchor-conductor.md), [C3-439](carmichael/research/2027-01-02/C3-439-lifted-hyperbola-trace.md) and [C3-447](carmichael/research/2027-01-02/C3-447-shared-s-and-product-conductor-pruning.md) preserve complete integer anchors and give exact local Fourier restrictions.
- **Independent corrections and obstructions:** [C3-443](carmichael/research/2027-01-02/C3-443-gemini-round4-independent-audit.md) includes a concrete full-integer counterexample to a claimed CRT period and identifies the remaining analytic gaps. [C3-449](carmichael/research/2027-01-02/C3-449-high-anchor-absolute-obstruction.md) explains why absolute-value methods on enlarged difference data alone cannot close the direct pair estimate.

All linked advances distinguish proved restricted statements from conditional reductions and unresolved estimates. The final exponent $1/3$ is **not proved**. The current candidate has internal AI cross-audit only, not external human peer review.

## Repository layout

| Path | Contents |
| --- | --- |
| [`carmichael/paper/`](carmichael/paper/) | Historical manuscripts and proof certificates |
| [`carmichael/research/`](carmichael/research/) | Dated proof-development and verification records |
| [`carmichael/research/codex/`](carmichael/research/codex/) | Reviewed independent Codex notes and verification |
| [`carmichael/review/`](carmichael/review/) | Independent review and correction records |
| [`research/`](research/) · [`reviews/`](reviews/) | Earlier Goldbach research and audits |
| [`NEXT.md`](NEXT.md) | Earlier Goldbach research frontier |

Unreviewed or partially reviewed collaboration submissions remain on their original branches, indexed in [RESEARCH_INDEX.md](RESEARCH_INDEX.md). No historical branches, records or credits are deleted.

## Standards

Distinguish unconditional proofs (with exact hypotheses), conditional statements, counterexamples, finite computations and open problems. Lean and Python checks substantiate the named finite algebraic components; they do not by themselves establish the analytic counting estimates. Independent AI review is not external human peer review.

**中文说明：** 本仓库以三素因子卡迈克尔数的计数上界为主线。最新经内部交叉审查的全局候选指数为 $29/86$，目标 $1/3$ 尚未证明。最新统一结构进展为线性次数高度定理及实际二元组直接端点归约；高频有符号联合平均仍待证明。主分支收录经过独立审查、明确适用范围的成果；原始协作报告和未解决路线保留在独立分支，并提供可追溯的索引。
