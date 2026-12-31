# Genus-zero auxiliary curves and a genuine smooth cubic obstruction

Addendum to [C3-176](C3-176-persistent-plane-curves-quartic-basepoints.md), 31 December 2026. Independent AI-assisted mathematical reviewer and root reviewer verified this proof; external human peer review pending. Fix the same primitive row, k, nonsplit binary quadratic Q, positive W, and J=k C1+W. Actual points are primitive integer (s,t) of polynomial height with Q>0 and r=J/Q a positive integer. The fixed-r binary norm estimate of the companion note applies.

## 1. Any bounded-height rational parametrization

Suppose an absolutely irreducible auxiliary curve of fixed degree admits a birational parametrization from the projective line over Q by homogeneous integer forms F(u,v),G(u,v),H(u,v), all of the same bounded positive degree and polynomial height, with no common projective zero. Assume the inverse parameters at nonsingular actual points have polynomial height. Singular or exceptional points of a birational parametrization are finite in bounded degree and may be omitted. The image is
 s=F(u,v)/H(u,v), t=G(u,v)/H(u,v).
Choose primitive integer u,v. At integral points H≠0 and H divides F,G. The projective Bezout identity for three forms in two variables with no common projective zero gives
 R u^N, R v^N ∈ (F,G,H)
with integer nonzero R of polynomial height and N bounded in terms of degree. For example, take sufficiently large fixed-degree homogeneous multiples, solve the finite coefficient system over Q and clear denominators. Thus H(u,v)|R because gcd(u,v)=1. There are divisor-many possible H values.

If H has at least two distinct complex linear factors, there are divisor-many (u,v) per fixed nonzero value. Factor H over Q, clear the primitive factors' contents, and fix each factor's nonzero integer value among divisors. If a factor is irreducible of degree d≥2, write f(u,v)=a_d product_i (u-α_i v), and β=a_d α is an algebraic integer. Then
 Norm(a_d u-β v)=a_d^(d-1) f(u,v).
The fixed nonzero integer norm has divisor-many ideal divisors in a field of bounded degree, and thus divisor-many principal ideals. All actual generators have polynomially bounded embeddings and, by their nonzero norm, logarithmic archimedean size bounded in both directions. Per ideal there are O((log X)^O(1)) units uniformly in the field of bounded degree. Indeed distinct unit log vectors are separated by a positive constant depending only on the degree: algebraic integer units with all archimedean logarithms sufficiently close to zero have uniformly bounded minimal-polynomial coefficients, a finite list, and the zero log vector corresponds to a root of unity. A packing bound in the fixed-dimensional logarithmic embedding proves the asserted count. The norm map from integer (u,v) is injective since α is not rational. If every factor is rational linear and at least two are distinct, fixing the values of two independent linear factors determines (u,v) immediately. This proves the subpower estimate in the multiple-infinity case.

If H has only one distinct complex linear factor, then H=c L^d for a primitive rational (integral) linear form L. The divisor-many H values fix L(u,v) in divisor-many ways. Extend L to an integral unimodular coordinate system; for each fixed nonzero L value, the other parameter w varies through integers, and s(w),t(w) are rational polynomials of max degree exactly d (at least one leading coefficient nonzero because F,G,H have no common projective zero). They have polynomial height. Since Q is anisotropic on nonzero rational vectors, q(w)=Q(s(w),t(w)) has degree 2d, while j(w)=J(s(w),t(w)) has degree at most 2d. Cancel their polynomial gcd over Q. If the residual denominator q0(w) is nonconstant, write j/q=(C_num/C_den) j0(w)/q0(w) with coprime integer polynomials j0,q0 of bounded degree and polynomial height. The resultant Bezout identity then implies q0(w)|C_num R0 at every actual point r=j/q∈Z, where R0≠0 is a fixed polynomial-height integer. Hence divisor-many possible q0(w) values and O(d) roots per value. Otherwise q divides j over Q, and their degrees force r to be constant. The fixed-r binary norm estimate gives subpower-many actual points in this case too.

This proves: **any such bounded-height rational auxiliary curve contains only O_epsilon(X^epsilon) actual points on a nonsplit row**. The proof does not require the curve to pass the four nonreal basepoints, and does not assert a uniform parametrization theorem for arbitrary higher-degree rational curves.

## 2. Unconditional application to singular cubics

An absolutely irreducible singular projective plane cubic over Q has a unique singular point (a line through two singular points would meet the cubic with multiplicity at least four and hence be a component). The point is rational by Galois invariance and has polynomial height for polynomial-height cubic coefficients, by fixed-degree algebraic elimination of the partial derivatives. Move it to [0:0:1] with a rational projective matrix of polynomial height. The equation is
 Z F2(X,Y)+F3(X,Y)=0
where F2 and F3 are homogeneous binary forms of degrees two and three. F2≠0 (otherwise the cubic splits over the algebraic closure), and F2,F3 have no common projective zero (a common linear factor would factor the cubic). Projection from the singular point parametrizes it by
 [X:Y:Z]=[u F2(u,v):v F2(u,v):-F3(u,v)].
These homogeneous cubics have no common projective zero. Undo the projective transformation and clear denominators to get the forms from Section 1. The inverse parameter is the direction of the line from the singularity to the point, so at any nonsingular polynomial-height point its primitive coordinates have polynomial height. The singular point itself contributes at most one.

Thus **every absolutely irreducible singular cubic has subpower-many actual points**. A rationally irreducible curve splitting over the algebraic closure has only finitely many rational points in bounded degree, because every rational point lies on intersections of Galois-conjugate components. Lines and conics were already treated by the previous note. The only degree-three case not covered is a nonsingular genus-one cubic.

## 3. A concrete smooth affine-constant cubic is genuinely possible

The normalized tuple a=1,b=5,c=8,m=2,k=3 corresponds to Carmichael number 561 and satisfies kP-S=mQ. The primitive row x=y=1,z=3 has c=3a+b and Δ_Q=13, nonsquare. In the affine-constant m=2 case, the projective cubic is
 F(a,b,Z)=-9a²b-3ab²+2Z(3a²+5ab+b²)+Z²(4a+2b)=0.
It contains the actual point (a,b)=(1,5). It is nonsingular over Q, as shown by the following exact reduction modulo five.

At Z=0 the partial derivatives give F_b=a(a-b), F_Z=a²+2b², forcing a=b=0. This is not a projective point. Therefore any singular point over the algebraic closure of F_5 would have Z≠0; set Z=1. The partial derivative F_a divided by two becomes
 a(b+1)+b²+2=0.
The value b=-1 is impossible. Substituting a=-(b²+2)/(b+1) into F_b and F_Z and multiplying by (b+1)² gives
 f(b)=2b⁴+b²+1,
 g(b)=-2b⁴+b²-2b-2.
They are coprime, with the exact identity over F_5
 (-2b²-2b-2) f(b)+(-2b²-2b+1) g(b)=1.
Thus no geometric singular point exists modulo five, and the characteristic-zero projective cubic is smooth. It is a genuine genus-one case, not just a hypothetical degree-three obstruction.

This example is a single exact tuple, not a counterexample to a uniform subpower estimate or to the C3 endpoint. It shows that a proof covering all affine-constant cubics must address smooth genus-one curves rather than assume a rational parametrization.
