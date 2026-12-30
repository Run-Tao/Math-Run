# C3-77 — Pointwise inverse-quotient cancellation with Laurent coefficients

**Status.** The following one-quotient rational-multiplier argument has
been independently reviewed. It extends the polynomial pointwise theorem
to arbitrary nonconstant Laurent coefficients of bounded order.
This is an exponential-sum result, not an estimate for the full
Carmichael high-digit grouped energy.

Let \(p\) be prime and \(x,b=x^{-1}\) denote the canonical
representatives in \([1,p-1]\). Put \(q_x=(xb-1)/p\).
Let \(G,F\in\mathbb F_p[X,X^{-1}]\) have bounded positive and
negative degrees, with \(G\) nonconstant. Uniformly in their coefficients
and for canonical intervals \(I,J\),
\[
\left|\sum_{\substack{x\ne0\\x\in I,\ b\in J}}
     e_p(G(x)q_x+F(x))\right|
\ll_{\deg G,\deg F,\varepsilon}p^{1-\delta+\varepsilon}            \tag{1}
\]
for some \(\delta>0\) depending only on the fixed degree bounds.
The same argument covers a fixed number of interval or progression
masks in the canonical \(x,b\), and bounded-variation interval weights.
No arbitrary \(x\)-dependent phase or weight is admitted.

## 1. Rational-multiplier cocycle

By exchanging \(x,b\) (which leaves \(q_x=q_b\) unchanged),
we can assume the highest Laurent exponent \(d\) of \(G\) is positive.
Write \(e\ge0\) for a bound on the absolute value of its lowest exponent.

For integers \(1\le u\le U,\ 1\le v\le V\), both smaller than \(p\),
let \(z=[x/v]_p\) (canonical nonzero representative) and \(b_z=[z^{-1}]_p\).
Define the carries
\[
0\le \ell_v(x)<v,\quad v\mid x+p\ell_v(x),\qquad
J_v(b)=\lfloor vb/p\rfloor.
\]
Then \(z=(x+p\ell_v)/v\) and \(b_z=vb-pJ_v(b)\).
Applying the usual integer multiplier \(u\) to \(z,b_z\) gives canonical
\[
x'=\frac{ux+pA}{v},\quad b'=\frac{vb+pB}{u},\qquad
A=u\ell_v(x)-vJ_u(z),\quad B=K_u(b_z)-J_v(b),
\]
where \(J_u(z)=\lfloor uz/p\rfloor\) and
\(0\le K_u(b_z)<u,\ b_z+pK_u(b_z)\equiv0\bmod u\).
Exact multiplication, followed by reduction modulo \(p\), yields
\[
q_{(u/v)x}=q_x+(B/v)x+(A/u)x^{-1}\pmod p.                        \tag{2}
\]

## 2. Two groups of additive differences

Every rational multiplier \(u/v\bmod p\) permutes nonzero residues.
As in the polynomial proof, average the sum in (1) over all
\(1\le u\le U,1\le v\le V\) after transporting its two masks.
Write \(r_u=d+1,\ r_v=e+1,\ m_u=2^{r_u},\ m_v=2^{r_v}\),
and \(M=m_u m_v\).
Extend this two-dimensional multiplier box by zero to a product
of cyclic groups of respective lengths
\(\lceil(r_u+2)U\rceil+1,\lceil(r_v+2)V\rceil+1\).

Use the mixed directional Gowers cube average, with \(r_u\) shifts
in the first cyclic subgroup only and \(r_v\) in the second only.
For clarity the normalized cube mean bounds the ordinary mean just
as in the usual Gowers inequality: adding a direction subgroup \(H\)
to an existing \(r\)-fold difference \(f_{\mathbf h}\) produces
\[
\mathbb E_{\mathbf h}\mathbb E_{z,h\in H}
        f_{\mathbf h}(z)\overline{f_{\mathbf h}(z+h)}
=\mathbb E_{\mathbf h}\mathbb E_{\text{cosets of }H}
             |\mathbb E_{z\ {\rm in\ coset}} f_{\mathbf h}(z)|^2
\ge |\mathbb E_{\mathbf h,z}f_{\mathbf h}(z)|^2.
\]
Starting with the analogous one-direction estimate for the mean
proves the required bound by repeated Jensen. Then apply Jensen
in \(x\) and take absolute values on individual cubes **after**
their sum over \(x\), as in the scalar polynomial proof. The
normalizing factors from zero extension are bounded in terms of
\(r_u,r_v\).

All active cubes lift to ordinary integers separately in the two
coordinates (the cyclic lengths exceed the possible ordinary sum
range including the support). Write their vertices
\(u_\omega=u+\omega\cdot h\in[1,U]\),
\(v_\theta=v+\theta\cdot k\in[1,V]\), with alternating signs
\(\epsilon_\omega,\epsilon_\theta\).
For each Laurent monomial \(X^j\) in \(G\) the coefficient of the
common \(q_x\) after (2) is a multiple of
\[
 \left(\sum_\omega\epsilon_\omega u_\omega^j\right)
 \left(\sum_\theta\epsilon_\theta v_\theta^{-j}\right).
\]
It vanishes for \(j\ge0\) by the numerator differences and for
\(j<0\) by the denominator differences. This cancels the entire
Laurent coefficient of \(q_x\).

For a fixed two-dimensional cube, set
\(l_u=\mathrm{lcm}_\omega(u_\omega)\le U^{m_u}\) and
\(l_v=\mathrm{lcm}_\theta(v_\theta)\le V^{m_v}\).
Partition \(x\) by residues modulo \(l_v\), fixing all
\(\ell_v(x)\). On each class the floor functions \(J_u(z)\)
for all cube pairs give \(O(U)\) intervals (all numbers of
vertices are fixed). Partition \(b\) by the \(J_v(b)\) floors
into \(O(V)\) intervals and by residues modulo \(l_u\), fixing
all \(K_u(b_z)\). Thus there are
\(O(U^{m_u+1}V^{m_v+1})\) masks, each a pair of interval/progression
conditions on \(x,b\). Additional transported masks intersect
these with further intervals or progression conditions.

Modulo \(p\), on each such mask the rational phase after cube
differencing has \(x^{d+1}\) coefficient
\[
g_d\sum_{\omega,\theta}\epsilon_\omega\epsilon_\theta
  u_\omega^d v_\theta^{-(d+1)} K_{u_\omega}(b_{z,\theta})+c,        \tag{3}
\]
where \(g_d\ne0\) is the highest coefficient of \(G\),
\(b_{z,\theta}=v_\theta b-pJ_{v_\theta}(b)\),
and \(c\) is the contribution from \(F\), independent of the
denominator carries. The \(J_v(b)\) term in \(B\) from (2)
cancels in (3) by the numerator differences.
As before, every mask with (3) nonzero gives a rational phase
having pole order at least \(d+1\ge2\) at infinity.
All degrees are bounded and less than \(p\); completing the masks
adds only a linear and an inverse phase. Weil's bound gives
\(O(\sqrt p\log^2(2p))\) on each such mask.

## 3. Degenerate coefficient count with short denominator cubes

Put \(\xi=1/(m_u+1)\). Use the same good-numerator-cube condition
as in the polynomial theorem: all numerator vertices distinct,
the base \(u_0=u\ge U^{m_u/(m_u+1)}\), and
\((u_0,\omega\cdot h)\le U^\xi\) for nonzero \(\omega\).
Bad cubes have proportion \(O(U^{-\xi})\), by the same elementary
sum of \(g^{-2}\) congruence counts. If
\(l_0=\mathrm{lcm}_{\omega\ne0}(u_\omega)\), then on good cubes
\[
 l_0/l_u=(u_0,l_0)/u_0\le U^{-\xi}.
\]
Require also each denominator shift \(k_j\ne0\), costing only
proportion \(O(1/V)\).

Fix one interval of \(b\)'s on which all \(J_{v_\theta}(b)\) are
constant, and fix a residue of \(b\bmod l_0\). All terms of (3)
except the base-numerator terms (\(\omega=0\)) are now determined.
Put \(C=[-p^{-1} b]_{u_0}\in[0,u_0)\), where this inverse is modulo
\(u_0\). The base carry for each denominator vertex is
\[
K_{u_0}(b_{z,\theta})
 =[v_\theta C+J_{v_\theta}(b)]_{u_0}.
\]
As \(C\) varies, their simultaneous graph splits into \(O(V)\)
ordinary intervals on each of which every such carry is an affine
function of \(C\) of slope \(v_\theta\). Indeed each sawtooth
has \(O(v_\theta+1)\) breaks.

The slope of (3) in \(C\) on each interval is therefore
\[
g_d u_0^d\sum_\theta\epsilon_\theta v_\theta^{-d}.                 \tag{4}
\]
It is nonzero modulo \(p\) provided the small denominator scale
satisfies \(C_{d,m_v}V^{d m_v}<p\).
In fact the sum in (4) is a nonzero rational number: it is an
\(r_v\)-fold finite difference of the real function \(s^{-d}\)
at positive vertices, with all shifts nonzero. Repeated
integration of its derivative expresses it as the product of
the shifts times an integral over a unit cube of the
\(r_v\)-th derivative at convex combinations of those vertices.
That derivative has a constant nonzero sign. Clearing
denominators gives a nonzero integer numerator of absolute size
\(O_{d,m_v}(V^{d m_v})<p\), while all denominators are prime to \(p\).

Thus at most one integer \(C\) in each interval, and \(O(V)\)
values of \(C\bmod u_0\) in all, can make (3) vanish.
For a specified \(C\), the prior class of \(b\bmod l_0\)
has at most one compatible class modulo \(l_u\), by CRT.
If the fixed \(b\)-interval has length \(L_I\), the count is
\[
O(V l_0(L_I/l_u+1)).
\]
Sum over all intervals (total length at most \(p\), number \(O(V)\)):
the degeneracy population is
\[
O(V l_0(p/l_u+V))
 \ll p V U^{-\xi}
\]
provided \(V l_u\le p\). Each denominator determines one \(x\).
Additional active masks can only reduce this estimate.

## 4. Parameter choice

Take \(U=\lfloor p^{\eta}\rfloor,\ V=\lfloor U^{\xi/2}\rfloor\),
with \(\eta>0\) so small that all the following strict inequalities
hold:
\[
\eta(m_u+1)+\eta\xi(m_v+1)/2<1/2,\qquad
\eta\xi d m_v/2<1,\qquad
\eta(m_u+\xi/2)<1.
\]
The mixed cube argument now bounds \((|S|/p)^M\) by
\[
O\!\left(U^{-\xi}+V^{-1}+ V U^{-\xi}
  +p^{-1/2}U^{m_u+1}V^{m_v+1}\log^2(2p)\right).
\]
Every term saves a fixed positive power of \(p\). Taking the
\(M\)-th root proves (1).

**Limits.** The frequency is pointwise, and both positive and negative
power monomials of \(G\) are allowed. The result still requires a
nonconstant \(G\). It does not handle an arbitrary high-lift offset
or arbitrary low-cell weight. Passing to several Laurent quotient
coordinates simultaneously or to arbitrary higher-degree Laurent
quotient polynomials requires a separate induction/degeneracy review.
