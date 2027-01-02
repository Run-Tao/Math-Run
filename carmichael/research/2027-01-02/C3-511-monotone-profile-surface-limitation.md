# Variational root-surface limitation for all monotone diagonal-closed profiles

January 2, 2027. Architecture-only diagnostic for the present PR14 surface arithmetic/step-factorial budget. It is not a lower bound for actual Carmichael pairs or a general determinant-method impossibility. It avoids further fitting of the trapezoid parameter.

Work at cap in Z units with full horizontal scale u=13, uncentered R scale J=37, fixed arithmetic modulus exponent D0=64. Consider monomial shapes, after rescaling by vertical degree n, of the form
  S_f={ (h,m): 0<=m<=1, 0<=h<=f(m) },
where f is a nonnegative continuous MONOTONE NONDECREASING 1-Lipschitz function on [0,1]. It is allowed to be identically zero only as the degenerate shape. Use the standard PR14 archimedean coefficient estimate, original diagonal arithmetic factor, and disjoint step-factorial divisor. This profile class includes all original trapezoids f(m)=θ+m and all nonnegative monotone 1-Lipschitz nonaffine variants.

By monotonicity, its integer discretization has consecutive m-powers for each fixed h starting at the earliest level h is allowed; by the 1-Lipschitz condition, lowering both h,m by one from an allowed integer index stays in the support until an axis. Lowering h alone also stays in the support. Thus translating x to the affine Q coordinate and the original Q R arithmetic grouping retain the standard arithmetic exponent sum of min(h,m). The same ordinary step-factorial basis, retaining the initial R-power at fixed h, gives its usual vertical exponent sum m−m_0(h). We are not using extra possible divisibility beyond these budgets.

In the leading n³ integral normalization the arch exponent, arithmetic factor and step-factorial exponent are
  A=∫_0^1 [u f(x)^2/2 + J x f(x)] dx,
  b=∫_0^1 ∫_0^{f(x)} min(h,x) dh dx,
  c_f=∫_0^1 [f(x)^2/2+(1−x)f(x)] dx.                (1)
For the last identity, write x−m0(h)=∫_0^x 1_{h<=f(t)} dt for h<=f(x); monotonicity and Fubini give the vertical sum ∫(1−t)f(t)dt. The horizontal sum is ∫ f²/2. Floors and endpoint boundary terms contribute only O(n²) to all sums for a fixed Lipschitz profile. For nonzero f, c_f>0.

With these budget inputs the surface degree exponent is max(0,(A−D0 b)/c_f). To make the root-dominated local point bound X^{2Rs} fit the Z-one-power fibre requirement at full horizontal scale, one would need
  A−64 b−c_f/2 <=0.                                  (2)
We prove STRICT positivity for every nonzero allowed profile, even nonaffine. This is a limit of these budget formulas, not a claim of actual sharpness of the Hadamard or arithmetic estimates.

Write x for the continuous m-coordinate. Because g(x)=f(x)−x is nonincreasing by 1-Lipschitzness, the region f>=x is an initial interval [0,c], 0<=c<=1, possibly including a zero plateau. If it crosses, continuity gives f(c)=c; if c=1 we allow f(1)>=1. If c=0 then f<=x throughout. On the initial interval set g=f−x>=0, nonincreasing. For fixed x there are two exact arithmetic integrands:
  b_x=x f−x²/2 if f>=x; b_x=f²/2 if f<=x.
On [0,c], the integrand I of A−64b−c_f/2 is therefore
  I(x)=(47/4)x²−x/2+(25/4)g²−(14x+1/2)g.
Chebyshev with x increasing and g nonincreasing gives
  ∫_0^c x g <= (c/2)∫_0^c g.
By Cauchy/Jensen, ∫ g² >= (∫g)²/c if c>0. Completing the scalar square in the mean of g yields the lower bound
  ∫_0^c I >= (47/12)c³−c²/4−c(7c+1/2)²/25.          (3)
It remains valid for c=0 by interpreting the empty integral as zero.

On [c,1], f<=x, so
  I=−(103/4) f² + ((75/2)x−1/2) f
   >= f[(47/4)x−1/2].
(Here −103/4=−25.75.) The last affine multiplier increases; f also increases. Chebyshev on this tail gives
  ∫_c^1 f[(47/4)x−1/2]
  >= (∫_c^1 f)/(1−c) · ∫_c^1 [(47/4)x−1/2]
for c<1. The second integral is strictly positive for c<1, since it equals (1−c)[(47/8)(1+c)−1/2]. If c>0, f>=c on the tail by monotonicity and f(c)=c, so we can further lower bound by
  c[(47/8)(1−c²)−(1/2)(1−c)].                        (4)
For c=1 this is the empty tail, also valid. Crucially this argument does not require the affine multiplier to be pointwise positive near x=0; it uses its positive mean, so covers arbitrarily small crossing c.

Combine (3),(4) when c>0:
 A−64b−c_f/2
   >= (1073/200)c−(3/100)c²−(2351/600)c³
   >= (17/12)c >0
because c<=1 (exact rational arithmetic). If c=0, use the first Chebyshev bound on the whole [0,1]: its positive affine mean and ∫f>0 give strict positivity. This proves (2) impossible under the stated budgets and profile class.

Scope: the obstruction is to obtaining *this root-degree certificate* Rs<=1/2 at full cap a-width and full R scale by replacing θ+x with any monotone diagonal-closed 1-Lipschitz profile while keeping the same arithmetic min factor and usual step-factorial budget. It does not preclude a stronger determinant divisibility, use of actual coefficients or rank sparsity, profile slopes>1 with rederived arithmetic groups, nonconvex shapes, or any different analytic/signed approach. It is not a statement that the true point count must be large. Independent internal Review passed the exact step-factorial normalization, crossing and Chebyshev inequalities. Architecture-only diagnostic; not true incidence lower bound.


Independent internal Review passed the exact step-factorial normalization, crossing and Chebyshev inequalities. Architecture-only diagnostic; not true incidence lower bound.
