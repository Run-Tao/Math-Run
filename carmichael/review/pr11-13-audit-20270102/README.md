# Independent review of PR #11, #12 and #13 (2 January 2027)

This directory contains an independent, AI-assisted review of the three draft research pull requests opened on `Run-Tao/Math-Run` on 2 January 2027:

- **PR #11** — `codex/c3-finite-transfer-176` @ `44010337`: finite-transfer candidate $179/528$, mixed root gap estimates, and low-GCD reductions;
- **PR #12** — `codex/c3-local-archive-20270101` @ `4c970a69`: Gemini Waves 1–54 and historical C3 archive;
- **PR #13** — `antigravity/c3-round06-low-gcd-bilinear-st-quad` @ `64dfb8e8`: Antigravity Round 6 results and hostile-referee audit.

Baseline: `main` @ `7944c68f421e2f72cce698b8b11d8d4e66c6ce9a`.

The review only adds these review documents and finite-run receipts; it does not modify the repository's main branch, the reviewed PR branches, or any mathematical source. The finite checks are not a proof of the analytical arguments, and all `PASS`/`exit 0` statements are internal checks, not external human peer review. The global target $C_3(X)\ll_\varepsilon X^{1/3+\varepsilon}$ remains open.

## Start here

- [SUMMARY.md](SUMMARY.md) — consolidated findings, verification totals and merge recommendations for all three PRs.
- [pr11.md](pr11.md) — detailed PR #11 review: $179/528$ certificate, 68 witnesses, mixed-gap notes and low-GCD reduction.
- [pr12.md](pr12.md) — detailed PR #12 review: archive contents, Wave 26 retraction, broken links, superseded old drafts and path-sanitization issues.
- [pr13.md](pr13.md) — detailed PR #13 review: five Round 6 suites, 33-check reproduction, Lean result, scope limitations and the $e=0$ sample-coverage issue.

## Headline findings

- **No confirmed fatal mathematical error** was found in the reviewed material, and no PR claims an improvement of the global endpoint beyond $178/525$ or $179/528$.
- PR #11's finite arithmetic is reproducible: 68 witnesses, peak $6203609845607873519/18299531250000000000$, margin $\approx1.13945\times10^{-5}$. It is a **finite-transfer candidate conditional on the C3-136 analytic inputs**, not a new analytic theorem.
- PR #12 is technically safe as an archive, but its R2 copies retain superseded `PROVED` labels without a clear "superseded" notice, has six broken relative links, an incomplete inventory, one stale numerical output line, and four local absolute paths in one handoff file. Documentation fixes should precede merging.
- PR #13's 27 new Python scripts all exit 0, and the six Lean declarations pass Lean 4.19.0 (the five `TrackBIdentities` claims use `[propext, Quot.sound]`; `jensen_cube_floor` uses `[propext]`). Its `33/33` total also includes five baseline scripts from PR #11. The finite `e=0` enumeration labelled "ALL" only covered $m<q$; extending to $m<2q$ finds more dyadic instances (while the analytic theorem itself is not refuted).
- Suggested merge order: **PR #11 → PR #13** after the noted scope/documentation fixes; PR #12 after its archive README and link/path fixes.

## Receipts

The `*_out.txt` files are stdout receipts from rerunning the finite checkers with the bundled Python 3.12.14 environment, plus the Lean 4.19.0 output for `TrackBIdentities.lean`. They support reproducibility of finite computations only; see the detailed reports for what each script does and does not cover.
