# C3-129: Weighted-height global transfer to \(1/3+1/126\)

**Unconditional upper-bound proof candidate, 31 December 2026; independent internal audit passed.**
\[
 \boxed{C_3(X)\ll_\varepsilon X^{43/126+\varepsilon}
       =X^{1/3+1/126+\varepsilon}.}
\]
This is a further strengthening of [C3-128](C3-128-no-lattice-global-128-over-375.md), again without the old affine-lattice method. The prior analytic divisor, determinant-moment and switched-modulus square-sieve inputs are those in the internally reviewed V2.1 chain. No RH, GRH or unproved energy input is assumed. Human mathematical peer review is pending.

## 1. Retained regions and graph count

Take \(z=43/126\). Use the same four old-live raw/optimized \(U,V\) polytopes, full-modulus fixed-\(Q\) uniqueness and convex recentered graph-prism construction as C3-128. The exact analytic probe margins \((\min\alpha,\max(\beta-\mu),\max(F-E-3\alpha))\) are
\[
 (7/72,-1/42,-155/576),\qquad
 (95/882,-1/42,-40/147)
\]
on the two base regions; all required strict signs hold. The four final polytopes have \(\mu-\alpha-\beta-\gamma<0\); thus the full congruence modulo \(a^2s\) continues to give at most one actual \(h\) for fixed \(Q\) in sufficiently large boxes. No old affine-lattice extension is needed.

For widths \(0<u<\gamma,\ K=\mu-\alpha,\ W=K+\max(0,u+2\alpha-2\gamma),H_F=\beta+\gamma+W\), define the same \(\mathcal E\) and \(r=\lambda\max(0,\mathcal E)\) as in C3-128. This time choose
\[
 \theta=161/200,\qquad \lambda=711477/10^6
\]
uniformly for all four regions. The reciprocal margin is certified by
\[
 \lambda^2(8/9)(\theta+1/2)^3-1
 =1710576233261/10^{18}>0.
\]
Consequently the generic prism bound and the convex interpolation mechanism are unchanged.

## 2. Improve the hard quartic using weighted height

All the persistent terms of C3-128 except the present-\(p_{22}\) quartic terms are retained (including degree five and higher). For a primitive absolutely irreducible quartic with \(y\)-degree two, through the opposite rational basepoint and with nonzero \(x^2y^2\) coefficient, C3-125 establishes scaled Mahler log height at least
\[
 H_0=\min(2(u+K)+\beta+2\alpha-2\gamma,\,u+2K+\gamma)
\]
(up to arbitrary positive exponent loss), using the exact integer congruence at that basepoint. On the present regions \(\gamma>\alpha\) and the evaluated values of \(H_0\) are strictly positive.

Let \(M_w\) be the maximal monomial weight in the actual weights \(u,K\). The weighted-height determinant proved in C3-125 yields curve point-count exponent
\[
 \max(0,uK(2M_w-H_G)/M_w^2)\le uK/H_0.
\]
For clarity, with weights \(\le D\), multiples of \(G\) from weights \(\le D-M_w\) have rank \(D^2/(2uK)+O(D)\). The normal monomial strips have quotient rank \(M_wD/(uK)+O(1)\) and total weight \(M_wD^2/(2uK)+O(D)\). The full-minus-multiplier upper Archimedean logarithmic term is the normal monomial sum plus \(M_w\) times the relation rank, less the scaled Mahler height times that rank. Its leading coefficient is \((2M_w-H_G)/(2uK)\). The one-variable smooth-prime determinant lower coefficient is \(M_w^2/(2u^2K^2)\). Thus the stated ratio follows by the same primitive complementary-minor and bounded smooth-prime-pool arguments. The inequality to \(uK/H_0\) is exactly \((M_w-H_0)^2\ge0\), using \(H_G\ge H_0\).

To preserve convex interpolation, take \(\rho=7/8\) and use the affine-quadratic perspective bound
\[
 p_{4,\mathrm{present}}\le
 \frac{(\rho u+K/\rho)^2}{4H_0}.
\]
This follows from the arithmetic-geometric-mean inequality. Because \(H_0\) is the minimum of two positive affine functions, the right side is the maximum of two convex quadratic-over-positive-affine functions. Convexity holds jointly in \((\alpha,\beta,\gamma,\mu,u)\) on its positive denominator domain. In particular, this bound is valid even when the actual maximal monomial weight exceeds \(2(u+K)\); there is no assumption that \(x^2y^2\) is the weighted-leading term.

Replace the two ordinary quartic forms of C3-128 for the present-\(p_{22}\) case by this one convex perspective bound. Keep the absent-\(p_{22}\) and all other degree terms exactly as before. Then the total box exponent \(S=\alpha+\beta+\gamma-u+r+\max(r,p)\) is jointly convex. The same vertex-width interpolation proves bounds throughout the four polytopes. Strict denominator positivity is also certified at vertices, so by affinity of each denominator branch it holds throughout the interpolated choices.

## 3. Exact global certificate

The standalone, executed [C3NoLattice126Certificate.py](C3NoLattice126Certificate.py) selects rational \(u\) on the \(10^{-6}\) grid below \(\gamma-10^{-5}\), checks all required signs and estimates, and verifies the selected budget is below \(z\) by more than \(10^{-5}\). The four exact vertex counts are \(5,9,5,9\), and the common peak value is
\[
 \max S=\frac{2155047845654929229384313413}
 {6315969648240000000000000000}.
\]
The exact strict margin is
\[
 \frac{402113665070770615686587}{6315969648240000000000000000}
 \approx6.366618\times10^{-5}.
\]
A worst vertex is \((5/42,1/7,1/7,25/126)\) with \(u=104363/10^6\), and the minimum evaluated \(H_0\) is positive. All certificate assertions passed on an independent actual Python Fraction run; other AI reviewers also obtained independent exact global candidates at this same \(z\) with different admissible parameters. The positive margin allows the same fixed \(10^{-6}\) determinant/refinement/curve slacks and all arbitrary \(X^\varepsilon\) divisor and dyadic losses.

This produces the displayed global candidate over all actual dyadic boxes without an auxiliary affine-lattice restriction or a signed-energy conjecture. The finite arithmetic checks do not formalize the analytic proof, and the conjectured \(1/3\) endpoint remains open.

### Additional Lean arithmetic verification

The Std-only [C3Weighted126Certificate.lean](C3Weighted126Certificate.lean) checks the reciprocal normalizer and the 28 selected-vertex budget and strict-margin inequalities using explicit integer-pair rational operations and kernel `decide`. All 29 declarations compiled with Lean 4.19.0, exit 0 with no warnings ([build log](C3-Weighted126-Lean-build.txt)). This does not formalize enumeration completeness, the analytic determinant, or the full theorem; the independent Python Fraction certificate above checks enumeration.
