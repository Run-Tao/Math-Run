# C3-124: Independent direct transfer to \(119/348\) without the affine-lattice estimates

**Status:** independently cross-audited unconditional proof candidate, 31 December 2026. This is an alternative global transfer for the same candidate
\[
 C_3(X)\ll_\varepsilon X^{119/348+\varepsilon}=X^{1/3+1/116+\varepsilon}.
\]
It uses only the earlier manuscript's divisor, determinant-moment and switched-modulus square-sieve estimates and the recentered graph-prism method; it does **not** use the old affine-lattice, balanced-subdivision, high-gcd or unproved signed-energy estimates. Thus it independently removes the extended affine-lattice domain as a dependency of C3-123. The earlier analytic inputs are internally reviewed proof candidates, not externally peer-reviewed results; external review of the full chain is pending.

## 1. Analytic inputs and four regions

Use \(X\)-log coordinates \(0\le\alpha\le\beta\le\gamma,\ \mu\ge0,\ V_0=\alpha+\beta+\gamma+3\mu\le1\). We use the same actual complete equation, \(h=ak-m,s=b+c,Q=(a+b)s-b^2\), \(hQ=(1+a^2k)s+a\), and actual ordering/unit conditions of C3-121. The previous divisor estimates \(N\ll_\varepsilon\min(BM,AM^2/B)\,X^\varepsilon\), raw \(MC\), large-\(M\) estimate \(AM\) if \(M\ge BC\), and determinant moment \(BC+A^2M^{2/3}+AM^{2/3}(BC)^{1/3}\) if \(M<BC\) are precisely the earlier V2.1 input estimates (physical variables uppercase here). The large-\(M\) and \(BC\) branches are disposed below \(1/3+\varepsilon\), as in C3-25.

Put \(z=119/348\), \(B_1=\beta+\mu,\ B_2=\alpha-\beta+2\mu,\ U=2\alpha+2\mu/3,\ V=\alpha+(\beta+\gamma+2\mu)/3\). Only \(B_1,B_2\ge z\) and \(U\ge z\) or \(V\ge z\) remain. Write \(F_0=\gamma+\mu,\ E_0=(\alpha-3\beta+5\mu)/2,\ R_s=(2F_0+E_0)/3\). The original switched-modulus square sieve of C3-25, valid under its probe conditions, gives the exponent \(R_s\) when \(F_0\ge E_0\); otherwise the raw exponent \(F_0\) suffices. The exact rational checks below verify \(\alpha>0,\ \beta-\mu<0,\ F_0-E_0-3\alpha<0\) on both base regions, which, together with C3-25's elementary probe argument, ensure its full parameter range here. Thus four compact polytopes remain: for \(O\in\{U,V\}\), \(O\ge z\), append either \(F_0\ge z,E_0\ge F_0\) or \(R_s\ge z,F_0\ge E_0\). No affine-lattice branch restriction is imposed.

All four regions also have \(\mu-\alpha-\beta<0\), so physical \(h=o(a^2)\) uniformly and the fixed-coordinate uniqueness below holds.

## 2. General direct prism

Fix \(a,b\); split \(s\) into integer-centered intervals of width \(X^u\), where \(0<u\le\gamma,\ u<(\alpha+\beta)/2\). Set \(K=\mu-\alpha>0\), \(W=K+\max(0,u+2\alpha-2\gamma)\), \(H_F=\beta+\gamma+W\). The same \(x=s-s_c,y=k,w=h-\operatorname{round}(a^2s_c/Q_c)k\) shear of [C3-121](C3-121-recentered-generic-critical-prism.md) gives weights \(u,K,W\). Use a sufficiently small absolute multiple of width when \(u=\gamma\); for all occupied intervals \(Q_c=(a+b)s_c-b^2\asymp BC\) and the line segment between \(s_c\) and actual \(s\) remains in a uniformly comparable positive range. The bound \(g'=-a^2b^2/Q^2\ll X^{2\alpha-2\gamma}\) gives the stated \(W\). There are \(O(X^{\alpha+\beta+\gamma-u})\) base intervals.

The primitive bidegree-\((1,1)\) polynomial
\[
 (Q_c+(a+b)x)w+
 [L(Q_c+(a+b)x)-a^2(s_c+x)]y-s_c-x-a
\]
has coprime rational graph numerator/denominator and scaled Mahler height at least \(X^{H_F}\) up to a fixed constant, from \(Q_cw\). Here \(L\) is the chosen integer shear coefficient. The graph determines actual \(h\), and fixed \(Q\) determines \(c,h,k\) uniquely since \((Q,a^2)=1\) and actual \(h=o(a^2)\).

The general \(\theta>0\) prism calculation is exactly C3-121 §§2–3 with \(\lfloor\theta D\rfloor\) horizontal degree and total degree \(D\) in the other two variables. Its quotient rank is \((\theta+1/2)D^2+O(D)\), relation rank \(\theta D^3/2+O(D^2)\); the weighted monomial exponent differences are \(\theta(\theta+1)D^3/2\) for \(x\), \((1+3\theta)D^3/6\) for \(w,y\). Define
\[
 {\cal E}=\theta(\theta+1)u/2+(1+3\theta)(K+W)/6-\theta H_F/2,\quad
 r=\lambda\max(0,{\cal E}),
\]
where \(\lambda^2(8/9)(\theta+1/2)^3>1\). Primitive complementary minors, graph Taylor divisibility at refinement and small primes, and scaled Mahler Gram volume give nonpersistent count per base \(X^{2r+o(1)}\) plus at most \(X^{r+o(1)}\) persistent bounded-degree plane factors of polynomial height, with arbitrary small fixed determinant/refinement slack. For completeness, the reason the general weights change nothing analytic is that \(\log|\kappa|\) is bounded above by \({\cal E}D^3\log X+O(D^2\log X+D^3+n\log n)\), below by
\[
 (2\sqrt2/3)n^{3/2}(\log M_0+\log D)
 -O(n^{3/2}\log\log X+nD+n\log M_0),
\]
where \(M_0\) is the product of bounded-many good refinement primes selected from a fixed pool per point. The positive reciprocal margin gives rank deficiency at \(DM_0\gg X^{r+\delta}\) for any fixed \(\delta>0\); the successive parent–child Bézout charges are \(O(X^{2(r+\delta)+\sigma})\) with \(\sigma\) arbitrarily small. All polynomial-height and low-degree rational/nonrational factor treatments are as in C3-121. They apply uniformly on bounded exponent ranges and fixed strict margins.

## 3. Persistent factors at arbitrary admissible weights

At the opposite rational basepoint \(x_*=-Q_c/(a+b), y_*=-\beta_N/\alpha_N\), where \(\alpha_N=a^2b^2,\ \beta_N=a^2+ab+b^2\), the same exact identity \(QU=\alpha_N y+\beta_N\) and pairwise coprimality apply.

If a factor does not pass through the basepoint, transform to \(Q,\alpha_N y+\beta_N\) and use \(Q\mid\alpha_N y+\beta_N\) to count divisor-many \(Q\). For degree \(\le4,j=\deg_y=1\), the resultant or constant-denominator projection argument of C3-121 gives divisor-many points: if constant denominator, its modulus is divisible by \(\alpha_N\), and the projection step for degree at most four is at least \(X^{(\alpha+\beta)/2}>X^u\). Fixed coordinate factors are immediate. Degree \(\ge5\) costs exponent at most \(\max(u,K)/5\) by the uniform Pila theorem (or weighted normal-monomial determinant).

For \(2\le d\le4,\ 2\le j\le d,\ (d,j)\ne(4,2)\), the leading coefficient evaluation at the basepoint gives scaled Mahler exponent at least
\[
 h_{dj}=\min\{\beta+\gamma+jK,\ 2\alpha+2\beta-(\beta+\gamma-u)(d-j)+jK\}.
\]
This is the same two cases (vanishes at \(x_*\), or nonzero value with rational-root theorem) proved in C3-121 §4; here \(u\le\gamma\) ensures the denominator inflation \(\max(a+b,Q_c/X^u)\ll X^{\beta+\gamma-u}\). The height-sensitive plane determinant gives exponent at most \(\max(0,[d(u+K)-h_{dj}]/d^2)\). It uses the exact same smooth-prime classes and fixed prime pool from C3-121 §5 with these radii.

For \(d=4,j=2\), maximum weighted monomial weight \(M_w\ge\min(4u,3u+K,2u+2K)\), and weighted normal monomials give exponent at most \(uK/M_w\). If \(u\ge K\) this is bounded by \(uK/[2(u+K)]\le 8u/81+25K/162\), the affine tangent at \(u/K=5/4\); if \(u<K\), use \(K/4\). Thus the persistent exponent is bounded by the convex function
\[
 p=\max\left\{\max(u,K)/5,\ K/4,\ 8u/81+25K/162,\
  \max_{\substack{2\le d\le4,\,2\le j\le d\\(d,j)\ne(4,2)}}
   \max\!\left(0,\frac{d(u+K)-h_{dj}}{d^2}\right)\right\}.
\]
Consequently the total exponent is bounded by
\[
 S(\alpha,\beta,\gamma,\mu,u;\theta,\lambda)
      =\alpha+\beta+\gamma-u+r+\max(r,p)
\]
plus an arbitrarily small fixed budget for determinant/refinement/curve thresholds and arbitrary \(X^\varepsilon\) losses.

## 4. Independent exact convex certificate

For fixed \(\theta,\lambda\), \(S\) is convex piecewise-linear in the parameters and \(u\): \(W\) is a maximum of two affine forms and its coefficient in \({\cal E}\) after substituting \(H_F\) is \(1/6>0\); \(p\) is a maximum of affine forms. Choose \(u\) at each exact vertex of each compact polytope, and interpolate widths by the same convex combination as the base parameters. The admissible inequalities are affine and remain strict uniformly. Convexity bounds every interior box by the maximum of its chosen vertices.

The standalone [exact Python Fraction certificate](C3NoLattice116Certificate.py) uses \((\theta,\lambda)=(4/5,357793/500000)\) on three regions and \((19/25,74993/100000)\) on the \(U\)-optimized region. It enumerates all feasible vertices exactly and selects an admissible \(u\) on the \(10^{-6}\) grid, with \(u\le\min(\gamma,(\alpha+\beta)/2-10^{-5})\). Exact adjacent-value comparisons merely locate the feasible witness; the subsequent assertions, not the search optimality, certify the bound.

The two analytic base polytopes have lower \(\alpha\) margins \(137/1392,265/2436\), upper \(\beta-\mu=-3/116\) in both, and upper \(F_0-E_0-3\alpha=-3025/11136,-225/812\), all strictly signed as needed. Four final polytope vertex counts are \(5,9,5,6\). Exact maxima:
\[
 \frac{421596196827166033}{1233225000000000000}
 \quad\text{(three regions)},\qquad
 \frac{557784181609193}{1631250000000000}
 \quad\text{(\(U\)-optimized)}.
\]
The global strict margin to \(z=119/348\) is exactly
\[
 \frac{28318390807}{1631250000000000}
   \approx 1.73599\cdot10^{-5}>10^{-5}.
\]
The exact script was independently rerun successfully with Python standard-library Fraction; all assertions passed. Choose graph, refinement, and curve-prime slacks each at most \(10^{-6}\), which fit inside this certified gap. (All dyadic, finite-degree, height and divisor losses are absorbed in arbitrary \(\varepsilon>0\).)

This proves the candidate by summing logarithmically many boxes, relying on the earlier analytic divisor/moment/square-sieve estimates but **not** on the affine-lattice analytic range. The alternative proof has received independent analytic and exact-arithmetic AI audit. The finite certificate does not formalize the analytic determinants or old analytic inputs, and the conjectured \(1/3\) endpoint is not established.
