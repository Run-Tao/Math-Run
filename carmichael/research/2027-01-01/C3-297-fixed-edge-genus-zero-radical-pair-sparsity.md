# Fixed-edge genus-zero arithmetic over the large radical, and bidegree-two pair energy

This transfers the rational-image sparsity argument to the **other slicing**, where b,c are fixed and (a,k) vary. It strengthens the weighted first-residue curve estimate behind C3-Codex-16 for rational curves, and consequently for pair relations of low degree in both vertices. Neither a cover by such curves nor a global endpoint is proved.

## 1. Setup and statement

Fix coprime positive \(b,c\), put \(q=bc,\ s=b+c\), and take a variable positive a coprime to q. Consider the signed, centered digit \(k\in(-(q+sa)/2,(q+sa)/2]\) satisfying
\[
      qak\equiv a+s\pmod{q+sa},
      \qquad m=\frac{qak-a-s}{q+sa}\in\mathbb Z.
\]
This is the signed \(u=1\) version of the exact first-residue phase from Codex-16. Because \((qa,q+sa)=1\), there is precisely one centered k for every admissible a. The first-residue positive hard boxes \(k\asymp K\ll q+sa\) agree with this centered lift. No sign condition on m or k is needed for the rational-curve argument. All variables and weights are restricted to polynomial-height ranges.

Fix a degree bound d on the geometric-genus-zero curves considered. There exists a constant cutoff \(p_0=p_0(d)\) such that, writing
\[
 q^\sharp=\prod_{\substack{p\mid q\\p>p_0}}p,
\]
for every such curve in the (a,k)-plane and every a-interval of length \(O(A)\), the number of its actual centered-digit points is
\[
       O_{d,\epsilon}\bigl(X^\epsilon(1+A/q^\sharp)\bigr).
\]
In particular on the good edges \(q^\sharp\ge A\) it is \(O_{d,\epsilon}(X^\epsilon)\). The curve may be chosen differently for each b,c or even for every fixed other vertex of a pair relation. Its original coefficients may be arbitrary. The congruence parameter here is exactly \(u=1\); the same proof works with another integer u using only primes not dividing u, since division by u or nonvanishing of us modulo p would otherwise fail.

## 2. Rational parametrization reduction

For an absolutely irreducible geometric-genus-zero component of bounded degree, if there are only boundedly many lattice points there is nothing to prove. Otherwise recover a primitive integer defining polynomial of polynomial height by the bounded-degree evaluation matrix and Bézout. Singular points cost \(O_d(1)\), and at least three distinct smooth actual rational points give the jointly bounded-height normalization map by the marked-points lemma of the earlier genus-zero fixed-cell result. Thus all smooth actual rational points arise from coprime integer parameter pairs \((v,w)\) in a rational morphism
\[
 [v:w]\longmapsto [F_0(v,w):F_1(v,w):F_2(v,w)]=[1:a:k]
\]
with a common bounded binary degree, polynomial-height integer coefficients, and no common complex projective root. By the same homogeneous resultant identity as in the rational-image lemma, \(F_0(v,w)\) is a nonzero divisor of a fixed nonzero polynomial-height integer R, and \(\max(|v|,|w|)\) is polynomially bounded. This uses only integrality of a,k, not the sign or the divisibility equation on the shape.

If \(F_0\) has an irreducible binary factor of degree at least two over the rationals, the earlier number-field norm count gives divisor-many parameter pairs: the value of this factor divides R, its factor value determines a nonzero norm of \(A v-\theta w\) in a fixed-degree number field, and the principal ideal and bounded log-embedding counts are uniformly subpower. If \(F_0\) has at least two distinct rational linear factors, their signed divisor values fix the two parameters. In these cases all points cost \(O_{d,\epsilon}(X^\epsilon)\), without a radical condition.

The remaining denominator is a rational linear form raised to one power, times a constant. Fix its primitive linear-factor value to one of the nonzero divisors of R. The remaining integer parameter pairs lie on an affine integer line and can be parametrized by one integer t with polynomial-height coefficients (solve the primitive linear equation by Bézout). Both a(t),k(t) are now rational polynomials of bounded degree and polynomial coefficient height. Their expression for m(t) from Section 1 is a rational function. If its reduced denominator is nonconstant, clear scalar denominators and use the fixed nonzero integer resultant: at each actual integer t, this denominator divides the numerator, so takes only divisor-many values, each with bounded multiplicity. Thus assume m(t) is a rational polynomial. All three polynomial degrees, including m, are bounded by a constant depending on d. The exact identity between polynomials is
\[
 q\,a(t)k(t)=(q+s a(t))m(t)+a(t)+s .
\]

This remains valid when a or k is constant; in particular a constant a already supports only one centered k. The following argument uses no assumption of integrality of the rational polynomial coefficients before restricting the parameter.

## 3. Integer-valued p-adic balls

We use the elementary univariate observation that for any rational polynomial f of fixed degree \(r\), the set
\[
  \{t\in\mathbb Z_p:f(t)\in\mathbb Z_p\}
\]
is a union of at most \(O_r(1)\) p-adic balls (and at most a bounded number of singletons, which are harmless when counting integer parameters). To see this, handle a constant polynomial separately. Factor a nonconstant f into its leading coefficient times linear factors over an algebraic closure of \(\mathbb Q_p\) with its extended valuation. For each integral-value t choose a root \(\alpha\) maximizing \(w=v_p(t-\alpha)\). If w is finite, the ball with center t and exponent \(\max(0,\lceil w\rceil)\) is an integral-value ball: the valuations of all linear root distances cannot decrease there. If two centers choose the same \(\alpha\), their balls are nested, since \(v_p(t-t')\ge\min(v_p(t-\alpha),v_p(t'-\alpha))\), and the distance valuation for rational p-adic centers is integral. The exponents of such nonempty balls are nonnegative integers and therefore have a minimum; there is one largest ball per assigned root. Centers exactly equal to their chosen root give only the indicated possible singleton cases, or belong already to a larger ball. This proves the observation. Intersect finitely many such lists for a,k,m; intersections are balls or empty (or singletons), and there remain \(O_d(1)\) pieces.

Fix \(p\mid q,\ p>p_0(d)\), with the cutoff larger than the three polynomial degrees in Section 2. On any nonsingleton integral-value ball, write \(t=t_0+p^r z,\ z\in\mathbb Z_p\), choosing the integer representative \(t_0\) of the ball. Each of the three transformed rational polynomials takes values in \(\mathbb Z_p\) for all z. Its coefficients are thus p-adically integral: use the evaluation Vandermonde matrix at \(0,\ldots,\deg f\) with determinant a p-adic unit. Reducing the exact polynomial identity modulo p gives
\[
                a(t_0+p^r z)\,[s\,m(t_0+p^r z)+1]+s=0
                \quad\text{in }\mathbb F_p[z].
\]
Here p divides q and does not divide s. The product of these two polynomials is the nonzero constant \(-s\). The unit group of \(\mathbb F_p[z]\) consists of the nonzero constants, so the transformed a polynomial is constant modulo p. All eligible a values in this ball therefore occupy one class modulo p. A singleton parameter gives at most one residue class as well. There are at most \(O_d(1)\) such a classes for each large prime p dividing q.

By CRT the admissible a values are confined to \(O_d(1)^{\omega(q)}=O_{d,\epsilon}(X^\epsilon)\) classes modulo \(q^\sharp\). The interval of length \(O(A)\) contains \(O(1+A/q^\sharp)\) integers per such class. Each determines its centered signed k uniquely. Sum over the subpower list of linear-factor values and over boundedly many components to prove Section 1.

This proof handles curves of degree two as a special case under the radical condition. It does not presume a rational parametrization of positive-genus curves. If a curve has components not meeting the rational lattice densely, coefficient recovery bounds them by Bézout before using the genus-zero reduction.

## 4. Removing the exceptional radical edges at pair-energy scale

Use the adjacent ray \(X=T^{21}\),
\[
 A=T^{3-\delta},\quad B=C=T^3,\quad M=T^{4+\delta/3},\quad
 K=M/A,\quad \rho=A/B=T^{-\delta},\quad 0\le\delta\le1/2.
\]
Every edge \(q=bc\) is of order \(B^2\). If \(q^\sharp<A\), then its full radical is \(O_d(A)\) because only the finitely many small primes were removed. Since the largest square divisor \(r^2\) of q satisfies \(r^2\ge q/\operatorname{rad}(q)\), one has \(r^2\gg_d B/\rho\). Summing over all such square divisors bounds the number of possible q by
\[
 \sum_{r\gg_d \sqrt{B/\rho}}\ \sum_{\substack{q\ll B^2\\r^2\mid q}}1
      \ll_d B^{3/2}\rho^{1/2}.
\]
Each q has divisor-many pairs b,c. By the elementary fixed-(b,c,k) completion and dyadic summation with the centered signed weight as in Codex-16, the total weight \(N_{bc}\) of an edge is \(O_\epsilon(X^\epsilon K)\), for the near-phase indicator or separately smoothed full-frequency sum in that theorem. (For actual positive first residues, this is just the number of short digits times divisor-many completions.) Thus the whole bad-edge pair energy, regardless of a cover, is
\[
 \ll_{d,\epsilon}X^\epsilon B^{3/2}\rho^{1/2}K^2
 =X^\epsilon T^{13/2+13\delta/6}=o(T^8)
\]
in exponent for the entire displayed delta range. This contribution is paid *once*, not multiplied by a cover size.

## 5. Bidegree-two pair relations

Let \(L_i=(a_i,k_i)\), and let \(W_i\) denote the nonnegative centered signed weights from Codex-16 with \(u=1\); for the actual hard set one can take the indicator. Use the established first-moment bounds
\[
 \sum_{b,c}N_{bc}\ll_\epsilon X^\epsilon ABK,\qquad
 N_{bc}\ll_\epsilon X^\epsilon K,\qquad W_i\ll1.
\]
For any nonzero real polynomial \(F(b,c,L_1,L_2)\) of bounded total degree and of degree at most two **separately in each vertex pair**, the good-edge restricted pair energy obeys
\[
 \sum_{b,c\ {\rm good}}\ \sum_{F(b,c,L_1,L_2)=0} W_1W_2
      \ll_{d,\epsilon} X^\epsilon ABK .
\]
Here a degree-two specialization can be reducible; all its positive-dimensional complex components are lines or geometric-genus-zero conics. At each edge with nonzero specialized F, select a nonzero coefficient polynomial G(L_1) after expansion in \(L_2\). On its zero locus the first-vertex occupancy is \(O_{d,\epsilon}(X^\epsilon)\) by the curve lemma, and we can sum arbitrary second vertices, costing \(X^\epsilon N_{bc}\). Otherwise the specialized second-vertex polynomial is nonzero, again containing at most divisor-many eligible points in the radical sense just proved; sum arbitrary first vertices for the same cost. A nonzero constant specialization contributes no points. If F specializes to the zero polynomial on whole pairs of outer labels b,c, there are at most \(O_d(B)\) such pairs, by the grid zero bound applied to one nonzero coefficient polynomial in these outer labels. Their total contribution is \(\ll X^\epsilon BK^2\ll X^\epsilon ABK\) on this ray. This argument works for arbitrary real coefficients without any uniform height for F itself: the curve lemma uses the bounded-height integer recovery on each occupied nonconstant slice separately.

The same reasoning applies to higher-degree pair relations if all relevant specialized components (including a coefficient locus covering exceptional first vertices) are geometric-genus-zero curves or curves missing the exact basepoint of Codex-16; the latter already have a divisor bound. That explicit additional hypothesis is not automatic for a general polynomial pair relation.

As \(ABK=T^{7+\delta/3}\), it follows that a cover of the good-edge ordered pairs by at most \(T^{1-\delta/3+o(1)}\) bidegree-two pair relations, together with a residual count of at most \(T^{8+o(1)}\), would complete the pair-energy endpoint transfer. The bad edges are already harmless by Section 4. This budget is larger than the earlier general polynomial-relation budget and the earlier basepoint-dependent budget. No such cover has been constructed, and no unrestricted pair moment or generic signed cancellation follows from the theorem.

Only the \(u=1\) centered first-residue phase is asserted here. The auxiliary signed frequency parameters of different weights are not coupled before their separate sums; this does not supply a result about two distinct inner edges or a generic same-frequency correlation.

Independent mathematical review PASS (arithmetic and review14, coordinating proof check) for p-adic balls, rational parametrization, bad-radical energy and bidegree-two good-edge specialization. No generic pair cover or global exponent claim.
