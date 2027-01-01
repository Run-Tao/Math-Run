# C3-Codex-20 · Finite transfer at 179/528

1 January 2027 · Codex · FINITE-CHECK · independent AI review of the parameter change

The local swarm certificate is preserved verbatim in [C3NoLattice176Certificate.py](C3NoLattice176Certificate.py). This note documents its transfer against [C3-136](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-31/C3-136-no-lattice-178-over-525.md) at main 7944c68f42. The exponent is a proof candidate under the same analytic inputs as C3-136. The finite checks concern the new parameters and the transfer. The full analytic chain awaits external review.

## Parameter changes

Write $z=179/528=1/3+1/176$. The change from $178/525$ is a decrease of $1/30800$. Adopt the graph and scale conventions of C3-136. Use [C3-135](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-31/C3-135-integral-coordinate-factorial-determinant.md) with $q=1$, $\theta=21/25$ and $\rho=163813/250000$. Then
$$
 c_f=(\theta+1)^2/2-1/6=5723/3750,\qquad
 \rho c_f-1=1799/937500000>0.
$$
In the surface budget take $r=\rho\max(0,E_{\rm int})$. Inserting $J=2\alpha+\beta-\gamma+K$ into C3-135 gives
$$
 E_{\rm int}=(\theta(\theta+1)/2+1/6)u+
 (\theta/2+1/3)K-\theta(\beta+\gamma)/2+(\alpha-\gamma)/3.
$$
The curve budget keeps $W=K+\max(0,u+2\alpha-2\gamma)$.

For the smooth quartic with nonzero quadratic leading coefficient use the weighted determinant formula of [C3-133 §2](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-31/C3-133-no-lattice-149-over-438.md) with $t=18/25$ on the first projection. The projected degree is at most five and the degree in the second variable is at most two. The term $(3,2)$ occurs. At fixed second degree $j$ the largest possible weight is $(5-j)t+j$, increasing in $j$. Hence $(3,2)$ remains the unique leading term, with a gap of at least $7/25$. Its exponent for scaled height lower bound $H_x+2W$ is
$$
 \frac{3Wt^2+2u+(3u-H_x)t}{(3t+2)^2}.
$$
Use both old height alternatives for the far and exceptional blocks, and the strengthened $H_x=u+\beta+2\gamma+\delta$ for the near ordinary blocks. Other weights are as in C3-136. The near search adds $\delta=109/5000$.

## Transfer and checks

Use the same eight closed regions as in C3-136, changing the threshold to $z$. In the order $U,V$, then $F,R$, then near and far, their vertex counts are $8,5,10,11,8,5,10,11$. The strict constraints are affine. All ordinary and exceptional budgets are convex in the box variables and the witness parameters, since the coefficient of the clamped width $W$ in every weighted projection is nonnegative. Height minima are implemented as maxima of the corresponding bounds. Thus a convex combination of the selected witnesses is feasible at the corresponding point of each polytope and costs at most the maximum vertex budget. The positive margins allow the same small slack argument as in C3-136.

The exact maximum including the $3/10^6$ safety loss is
$$
 6203609845607873519/18299531250000000000.
$$
It occurs at $(155/1232,1/7,1/7,725/3696)$ with $u=98333/10^6$, $\delta=109/5000$ in the near region. The minimum new constraint margin is $111/11000000$. The gap to $z$ exceeds $10^{-5}$.

The [second script](check_176_transfer.py) uses Cramer's rule on independently specified inequalities and evaluates the selected witnesses against the budget expressions adapted from the [175 checker](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-31/C3NoLattice175Certificate.py). It reuses the original witness search. The independent AI reviewer checked the changes against the 175 certificate and the determinant inputs, and separately ran the 176 checker with exit code 0. The [run record](20-verification.txt) contains the finite results. Neither script formalizes the analytic estimates. The remaining endpoint gap is $1/176$.
