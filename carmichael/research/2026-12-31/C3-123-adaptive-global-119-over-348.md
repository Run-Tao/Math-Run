# C3-123: Adaptive graph-prism global transfer to \(1/3+1/116\)

**Unconditional upper-bound proof candidate, 31 December 2026; internally independently reviewed.**
\[
 \boxed{C_3(X)\ll_\varepsilon X^{119/348+\varepsilon}
       =X^{1/3+1/116+\varepsilon}.}
\]
This improves the conservative localized result of C3-122 by transferring the recentered method directly over the relevant logarithmic boxes. It relies on the earlier analytic divisor/moment/sieve and affine-line counting arguments, with their logarithmic domains explicitly rechecked below. No conjectural energy input, RH, GRH, or full new dense-cell subdivision is used. External human peer review of the overall chain is pending.

## 1. Analytic envelope below the prior target

Use \(X\)-log coordinates \(0\le\alpha\le\beta\le\gamma\), \(\mu\ge0\), \(\mathrm{Vol}=\alpha+\beta+\gamma+3\mu\le1\), and the notation of [C3-40](../2026-12-30/Dot-C3-40-wing-parametric-extended-transfer.md):
\[
 B_1=\beta+\mu,\ B_2=\alpha-\beta+2\mu,\ 
 U=2\alpha+2\mu/3,\ V=\alpha+(\beta+\gamma+2\mu)/3,
\quad F=\gamma+\mu,\ R=\alpha/6-\beta/2+2\gamma/3+3\mu/2,
\quad L_1=3\alpha,\ L_2=\alpha+2F/3.
\]
Set \(z=1/3+1/116=119/348\). The earlier divisor and moment estimates remove boxes unless \(B_1,B_2,\max(U,V)\ge z\). The original square-sieve bound \(R\) from C3-25 §1 is valid on this old-live domain for \(z\ge1/3\) (if \(E\ge F\) the raw divisor estimate \(F\le R\) suffices). Its probe cap and range are checked there using the old-live inequalities: \(B_1+B_2\ge2/3\), \(\mu\ge\gamma\), the lower bound on \(\alpha\) on either \(U\)- or \(V\)-branch, and \(F-E\le3\alpha/2\). Thus require \(R\ge z\) too.

For either branch \(U\ge z\) or \(V\ge z\), re-use the earlier affine-line lattice argument (V3.0 companion, §§4, average second minimum and actual points along lines) after explicitly rechecking its numerical hypotheses at the new target. Put \(r=\alpha-F/3,\ (u_1,u_2,u_3)=(\beta-\alpha,\gamma-\alpha,\mu-\beta)\). Use adaptive cutoffs
\[
 G_0=X^{B_2-z+\eta},\quad S_0=X^{2(F-z)+\eta},\quad \eta=1/1000.
\]
The original fixed \((m,h)\) divisor deletion for \((a,s)=(a,m)\mid (m,h)\) gives \(X^{z-\eta+\varepsilon}\), and the square-part deletion after fixing \(a,k,s\) gives \(X^{z-\eta/2+\varepsilon}\). In particular we retain constant-s support exponent
\(\zeta_*=\gamma-B_2-3F+4z-5\eta/2\).

The finite exact [certificate](C3Direct116Certificate.py) enumerates the compact four-dimensional polytopes with all \(B_1,B_2,R\ge z\) and either \(U\ge z\) or \(V\ge z\). On **both** it checks the old affine-line estimates' technical inequalities:
\[
 u_i>0,\quad\alpha-2r-u_i-u_j>0,\quad
 \zeta_*-u_1,\zeta_*-u_2>0,\quad
 \alpha+\beta-\mu>0,\quad z-\mu>0,\quad z-\mu-2r-2u_2>0.
\]
The minimum of all these strict margins is \(7/1392>0\). Also \(F\ge z\). The original second-minimum averaging, line cover, primitive CRT and degenerate strip estimates depend only on these conditions, not separately on the branch \(U\ge z\). This recheck therefore applies even where \(V\ge z\) but \(U<z\); unlike C3-40 we explicitly check that branch. The old estimate
\[
 X^\varepsilon\left[X^z+A_{\rm phys}^3\big(1+(C_{\rm phys}M_{\rm phys}/A_{\rm phys}^3)^{2/3}\big)\right]
\]
follows from the same lattice proof (if the rescaled volume is below one, the constant and second-minimum terms dominate). Its remaining exponents are \(L_1\) and \(L_2\). We need only handle four compact polytopes with an additional \(L_1\ge z\) or \(L_2\ge z\). This uses no extrapolation of C3-38's dense-cell determinant beyond its earlier range.

## 2. General recentered prism

On one such box put \(K=\mu-\alpha>0\); the physical \(k\)-length has exponent \(K\) and \(h\)-length exponent \(\alpha+\mu-\beta<2\alpha\). Fix \(a,b\), choose a horizontal interval width \(X^\ell\) with
\[
 \ell>K,\quad \ell<\gamma,\quad \ell+2\alpha-2\gamma>0.
\]
There are \(X^{\alpha+\beta+\gamma-\ell+\varepsilon}\) base intervals. The same shear as [C3-121](C3-121-recentered-generic-critical-prism.md), using \(g'=O(X^{2\alpha-2\gamma})\), gives weights
\[
 w_x=\ell,\quad w_y=K,\quad w_w=K+2\alpha-2\gamma+\ell,
\quad H_{\cal F}=\beta+\gamma+w_w.
\]
The denominator \(Q_c\asymp X^{\beta+\gamma}\) since \(\ell<\gamma\); the scaled Mahler lower bound follows from the coefficient \(Q_c w\). All exact primitive graph equations and uniqueness arguments are unchanged. Use \(\theta=4/5\) in the prism. Its archimedean leading numerator becomes the affine expression
\[
 E_\ell=\frac{133}{150}\ell+\frac{11}{15}(\mu-\gamma)
          -\frac25(\alpha+\beta).
\]
The reciprocal of the bivariate rank coefficient is \(\sqrt{1125/2197}\), strictly less than the rational \(\rho=71559/100000\). Set \(r_\ell=\rho E_\ell\), choose \(R_0=r_\ell+10^{-6}\), and choose a bounded refinement with \(\sigma\le10^{-6}\). All widths, heights, positivity and strict margins are certified at the vertices and hence in the whole box (if varying continuously with the box, compactness and the fixed positive margins allow uniform finite choices of degree and refinement length). The nonpersistent per-base exponent is at most \(2r_\ell+3\cdot10^{-6}\).

## 3. Persistent curve bounds, including wider intervals

Let \(Q=(a+b)x+Q_c,\ v_0=a^2b^2y+\beta_0=QU\) with \(\beta_0=b^2+ab+a^2\). The nonpassing basepoint and fixed-coordinate arguments of C3-121 remain divisor-many. For \(d\ge5\), Pila or the weighted normal-monomial determinant gives at most \(\ell/5\), since \(\ell>K\).

The rational graph \(j=\deg_yG=1\) with nonconstant denominator still gives a fixed resultant; with constant denominator \(d_0\), the basepoint evaluation forces \(a^2b^2\mid d_0\). The root projections for numerator degree at most 4 have step at least \((a^2b^2)^{1/4}\gg X^{(\alpha+\beta)/2}\). It is no longer necessary to impose \(\ell<(\alpha+\beta)/2\): the number of lifts per progression is \(O(1+X^{\ell-(\alpha+\beta)/2})\). Thus include \(\max(0,\ell-(\alpha+\beta)/2)\) as an affine-max persistent term.

For \(j\ge2\) and \(d\le4\), except \(d=4,j=2\), the scaled leading-coefficient height of C3-121 is at least the minimum of
\[
 \beta+\gamma+jK,\quad 2\alpha+2\beta-(\beta+\gamma-\ell)(d-j)+jK.
\]
The second is at least the first: for \(d-j=1\) this uses \(\ell+2\alpha-2\gamma>0\); for \(d-j=0\), use \(2\alpha+\beta-\gamma>0\), which follows from \(\ell+2\alpha-2\gamma>0\) and \(\ell<\gamma\). Therefore the height-sensitive curve exponent is bounded by \((3\ell+K-\beta-\gamma)/9\) for degree 3, \((4\ell+K-\beta-\gamma)/16\) for degree 4 and \(j\ge3\), and \((2\ell-\beta-\gamma)/4\) for degree 2, with zero included. For the degree-four case \(j=2\), the weighted leading-monomial calculation gives at most \(\ell K/[2(\ell+K)]\). Put \(t_0=11/25\); the affine upper bound
\[
 \frac{\ell K}{2(\ell+K)}
 \le \frac12[t_0^2\ell+(1-t_0)^2K]
\]
is exact by the nonnegativity of \((t_0\ell-(1-t_0)K)^2\).

Let \(P_\ell\) be the maximum of zero and these six affine persistent terms:
\[
 \ell/5,\quad \tfrac12[t_0^2\ell+(1-t_0)^2 K],\quad
 (3\ell+K-\beta-\gamma)/9,\quad
 (4\ell+K-\beta-\gamma)/16,\quad
 (2\ell-\beta-\gamma)/4,\quad
 \ell-(\alpha+\beta)/2.
\]
With arbitrarily small but fixed \(10^{-6}\) curve threshold and prism/refinement slack, the per-box bound is controlled by
\[
 \alpha+\beta+\gamma-\ell+\max(2r_\ell,r_\ell+P_\ell)
        +3\cdot10^{-6}. \tag{1}
\]
This formula is a maximum of affine functions of the four box parameters and horizontal-width exponent.

## 4. Exact convex interpolation certificate

For each vertex of the four compact polytopes in §1 choose \(\ell\) in the closed allowed interval
\[
 \max(K,\,2\gamma-2\alpha)+10^{-5}\le\ell\le\gamma-10^{-5},
 \qquad r_\ell\ge2\cdot 10^{-5}.
\]
For fixed vertex, (1) is a convex piecewise-affine function in \(\ell\). It therefore suffices to test endpoints and pairwise intersections of its affine lines and choose the smallest value. For an interior box write its parameter vector as a convex combination of vertices of the relevant polytope and choose \(\ell\) as the same combination of their selected widths. All technical constraints are affine, so persist, and by convexity (1) never exceeds the maximum of the selected vertex budgets. The proof does not assume a smooth optimum or rely on mesh sampling.

The exact Python standard-library Fraction certificate enumerates all four-active-constraint choices, all feasible vertices, and performs the finite one-dimensional minimizations with rational arithmetic. It gives 26 vertices total, with counts \(5,11,5,5\) for \((U,L_1),(U,L_2),(V,L_1),(V,L_2)\), respectively, and
\[
 \min\text{ old technical margins}=7/1392>0,\quad
 \min\text{ new technical margins}=16752221/1403370378>0,
\]
\[
 \max\text{ selected exponent}=
 \frac{559722227798323}{1637265441000000}
 \approx0.3418640703
 <z=\frac{119}{348}.
\]
The strict margin is \(49092150559/545755147000000\). The worst selected vertex is \((95/812,1/7,1/7,485/2436)\) in the \(U,L_1\) branch, with width \(351636115/3274530882\).

Run \(\texttt{python -I -B C3Direct116Certificate.py}\) to reproduce the exact result. This exact rational finite certificate is a check of the numerical optimization, not a machine proof of the analytic arguments. The per-box bound and logarithmic dyadic summation now yield the claimed \(X^{119/348+\varepsilon}\) candidate.

## Scope

The reduction works directly throughout the four live polytopes at \(z=119/348\), with full actual counts in those boxes. The earlier unconditional baseline is still part of the proof chain and external review remains necessary. A larger \(n\) or the endpoint \(1/3\) requires a further uniform estimate or additional certified optimization; no extrapolation in \(n\) is claimed.
