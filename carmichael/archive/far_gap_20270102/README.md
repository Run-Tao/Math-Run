# Far-gap studies · 2 January 2027

**Research history with corrections. All endpoint claims remain open.** Start with the [revision a47d0fc](a47d0fc/C3-FarGap-Centered-Voronoi-Bilinear-Analysis.md). The two earlier versions are included for comparison. This archive preserves original labels and scripts. The independent checks below govern how to read them. None of the three studies is an input to [the global transfer in PR #14](https://github.com/Run-Tao/Math-Run/pull/14).

| Local source commit | Scope after review |
|---|---|
| [f0c886214a17241783468d86d619988d8b6f4734](f0c8862/C3-FarGap-Balanced-Box-Audit.md) | Gemini study of the balanced far gap. **Superseded in part.** Read [Dot C3-410](https://github.com/Run-Tao/Math-Run/blob/8c4bd3f5e199e767fa9ef8100aaa83a9dfa78215/carmichael/research/2027-01-02/C3-410-gemini-far-gap-balanced-box-audit.md). Keep the balanced sufficient energy estimate as an open condition. Discard the unrestricted uncentered fourth moment, unsupported sharp lower bound, and automatic skew transfer. |
| [3e1d0113e9b8a448cfef6ff33c54e88f902802e5](3e1d011/C3-FarGap-Centered-Voronoi-Bilinear-Analysis.md) | **Superseded.** Corrects the separate skew target. Its divisor truncation and exact zero-mode argument in the moving dual weight require the next revision. |
| [a47d0fcb307c7e28491184286548fb4aad904ff1](a47d0fc/C3-FarGap-Centered-Voronoi-Bilinear-Analysis.md) | Restores the Möbius tail and retains the moving frequency. Compares with [Dot C3-423](https://github.com/Run-Tao/Math-Run/blob/8f967e80a7be4fbb9bc3704ab5293bb9150e8846/carmichael/research/2027-01-02/C3-423-native-centered-radical-reciprocal-bootstrap.md). The coupled signed off-diagonal and spectral estimates remain open. Treat the asymptotic sub-theorems as research claims pending complete review. |

## Later independent review

[Dot C3-428](https://github.com/Run-Tao/Math-Run/blob/5d82118592b6c302fd507baa591a2b72b8201285/carmichael/research/2027-01-02/C3-428-gemini-v2-far-gap-tail-audit.md) accepts the balanced large-divisor tail and the pointwise Poisson bound in a47d0fc. Its assessment of the Voronoi argument is partial. The kernel still depends on a short factor inside the divisor sum. Both factor weights must be separated. The square of the low-divisor sum requires all pairs $d,d'$ with weights $\alpha(d)\overline{\alpha(d')}$, including $d\ne d'$. A single-index estimate does not establish that norm.

## Independent archival review by Codex

At the balanced point $N=T^4$, $L=T^{1+g}$, $5/2<g\le3$, the Cauchy target is $(NL\cdot N^3/L)^{1/2}=N^2$. At $g=3$ the required product-energy gain relative to $N^2 L/A$ is $L^2/(AN)=T$. Cauchy alone gives no such gain. At spectral parameter zero the uncentered positive-divisor sum with an interval bump bounded below on a fixed subinterval is at least a constant times its length. Its fourth power therefore already rules out the first draft's unrestricted $H^2$ budget up to subpower factors.

The second version's formal zero-frequency substitution freezes an amplitude depending on the frequency being integrated. Fourier inversion at zero for a fixed amplitude cannot justify that identity. A second issue is that the Möbius coefficient of any prime $p>D_0\ge1$ is $-1$, so the exact expansion cannot stop at $D_0$. Summing $\sum_{d\mid n}\sum_{m\mid d,\ m\le D_0}\mu(d/m)$ gives the indicator of $n\le D_0$ exactly. The revision retains the missing divisors. For a nonzero gap they are bounded by its size. Its rescaling $M_d=N/d$, $R_d=Ad$ gives $1/(M_dR_d)=1/(AN)$, and the stated tail budget $N^2+N^3/(A D_1^2)$ fits $N^3/L$ for $D_1\ge\sqrt{L/A}$, $L\le N$, given the stated spacing input. This check leaves the small-divisor joint sum untreated. Near spectral parameter zero, estimates using the two zeta pole terms must be taken in their canceling combination. A bound for each pole separately is not uniform there.

All nine source files were compared with their local Git blobs. All three diagnostic scripts were rerun under isolated CPython with exit 0. Run from this directory with UTF-8 output. Each subdirectory holds its original output. The earlier pair of diagnostics retained by the revised branch is stored once, under 3e1d011.

~~~text
python -I -B -X utf8 f0c8862/verify_far_gap_balanced_box.py
python -I -B -X utf8 3e1d011/verify_far_gap_centered_voronoi.py
python -I -B -X utf8 a47d0fc/verify_far_gap_v2_mobius_omega_c423.py
~~~

Finite identities and examples do not establish analytic cancellation. The directory labels denote immutable local source snapshots, not guaranteed remote commit links.
