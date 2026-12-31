# Review of the unit-form discriminant note in PR #10

31 December 2026 · Codex · Mathematical assessment of [R5 Theorems 2.1–2.3](https://github.com/Run-Tao/Math-Run/blob/646b7091a938ddb56d98acbcd1065e8a2a38cc56/carmichael/research/antigravity_r5/Antigravity-R5-Unit-Form-Discriminant-Sectors.md) at 646b7091a9. Reference tree [6858c7f57c](https://github.com/Run-Tao/Math-Run/tree/6858c7f57c93361a1eabb1d8ee9c3288c579c68e/carmichael). Scope excludes the separate harmonic-cone paper and the reported CSV statistics.

**Verdict.** I found the three sector arguments sound with the good-divisor hypotheses of [C3-174 §1](https://github.com/Run-Tao/Math-Run/blob/6858c7f57c93361a1eabb1d8ee9c3288c579c68e/carmichael/research/2026-12-31/C3-174-W-unit-descent-occupancy-obstruction.md). The [Lean draft](https://github.com/Run-Tao/Math-Run/blob/646b7091a938ddb56d98acbcd1065e8a2a38cc56/carmichael/research/antigravity_r5/AntigravityR5_UnitDiscriminant_DRAFT.lean) needs a small change to compile locally. [Codex 11](../../research/codex/C3-Codex-11-row-strip-counts.md) develops the absolute-discriminant argument further.

## Mathematical checks

1. **Theorem 2.1.** In coordinates $(a,b)$ the two forms have coefficients $[z,x+y+z,y]/x$ and $[z^2,zy,y^2]$. The projection of a saturated basis has determinant $\pm x$, which cancels the denominator after taking the discriminant. Also the lattice index $d$ squares into the discriminant and the division of the form by $d$ cancels it exactly. This uses the actual descent lattice of C3-174 with $p\nmid6\Delta_Q$ and $S=a+b+c$ nonzero as a linear functional modulo every $p\mid d$, in addition to $(k,d)=1$. Positive value $W$ at an actual point and a negative value on a null line of $Q$ imply positive discriminant because $C_1$ is positive definite. The strict norm estimate has a short proof. Write $u=x+z,v=y-z$. Then
$$
 (a+b+c)(x,y,z)=(a u+b(u+v),\,a v+c(u+v),\,c u-b v).
$$
Each of $|u|,|v|,|u+v|$ is at most $2\sqrt{W/3}$ by completing the square. Each coordinate above omits a strictly positive weight.

2. **Theorem 2.2.** This agrees with [C3-179 §2](https://github.com/Run-Tao/Math-Run/blob/6858c7f57c93361a1eabb1d8ee9c3288c579c68e/carmichael/research/2026-12-31/C3-179-pencil-product-kernel-eigenvalue.md) as acknowledged in R5. Put $H=\Delta_Q$, $P=xyz$, $L=Hr+A_0kP$. Fix row and $k$. For $\Delta_F=D t^2$ write $H D=E h^2$ with $E$ squarefree. Then $L^2-E(ht)^2=4W(kP)^2$. For $H\Delta_F=D t^2$ one directly has $L^2-Dt^2=4W(kP)^2$. The norm is nonzero. In the split case use ordinary divisors. Otherwise the principal ideal divides the ideal of the rational norm, giving divisor-many choices. A generator and its conjugate have polynomial upper and inverse-polynomial lower bounds, so only logarithmically many real quadratic unit multiples occur per ideal, uniformly by the absolute gap from one for expanding quadratic units. Each $L$ fixes $r$. Apply [C3-162 §4](https://github.com/Run-Tao/Math-Run/blob/6858c7f57c93361a1eabb1d8ee9c3288c579c68e/carmichael/research/2026-12-31/C3-162-common-triangle-resonance.md) for the representation count and sum over $D,k$ and rows. The two cutoffs for the kernel of $\Delta_F$ and for the kernel of $\Delta_Q$ deal with different conditions.

3. **Theorem 2.3.** The positive root of $\Delta_F$ has derivative $4k|P|\sqrt W$ in the variable $r$. Even for $A_0P<0$ the same lower bound holds above that root. For nonzero row magnitudes of dyadic sizes $I,J,L$, put $T_0=\max(I,J,L)$. Beyond the term $O_\varepsilon(X^\varepsilon K I J L)$, the fixed-$r$ argument costs at most $D/T_0$ up to subpowers for $D=\Delta_*$. The [C3-161](https://github.com/Run-Tao/Math-Run/blob/6858c7f57c93361a1eabb1d8ee9c3288c579c68e/carmichael/research/2026-12-31/C3-161-triangle-row-lattice-resultant.md) count on the complete plane box costs at most $K\sqrt{BC}T_0^{5/2}$ in the same convention, since $\max(A|z|,B|y|,C|x|)\gg A T_0$. Interpolating with weights $5/7,2/7$ proves (6) of R5. The first term also needs $K V\ll M(ABC)^{1/3}$, automatic at $R\ll M$ when $A\gg (ABC)^{1/6}$. Outside this size condition use the full two-term bound before claiming endpoint size.

## Reproduced Lean issue

Lean 4.19.0 with Std, using the standalone file from the pinned PR. Running `lean AntigravityR5_UnitDiscriminant_DRAFT.lean` exited 1. The calls of `omega` on lines 39, 48, 56 and 65 failed. In a temporary copy the only edit was to add the following three simplification lemmas after `Int.sub_mul, Int.mul_sub,` in the macro on line 19.

```lean
Int.neg_mul, Int.mul_neg, Int.neg_neg,
```

The edited copy exited 0 without diagnostics on the same installation. This checks six algebraic identities. The Pell count and the estimates in the paper still require the mathematical proofs. No change was made to PR #10.
