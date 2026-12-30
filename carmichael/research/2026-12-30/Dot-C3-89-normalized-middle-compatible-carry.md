# Normalized genuine carry: pointwise cancellation on a middle-compatible slice

**Review status.** The two-quotient Laurent hybrid estimate, extra canonical
triangle mask, and normalized outer phase algebra below have been
independently audited. They prove a fixed-high-label statement, including
the actual middle congruence and the normalized high digit. They do not
control the sum over the physical short high-label windows.

## 1. Two-quotient Laurent hybrid lemma

Let \(p\) be prime. Fix \(\lambda\in\mathbb F_p^\times\setminus\{-1\}\),
and set \(y=\lambda x,\ h=(1+\lambda)x\bmod p\), with all three low
residues written canonically in \([1,p-1]\) when integer quantities
are used. Let \(b=x^{-1},c=y^{-1}\) be canonical inverses, and
\(q_x=(xb-1)/p,\ q_y=(yc-1)/p\).
Assume a good ratio lattice: for
\[
\Lambda_\lambda=\{(u,v)\in\mathbb Z^2:u\equiv\lambda v\pmod p\}
\]
of determinant \(p\), no nonzero vector has sup-norm
\(\le H_0=p^{1/2-\epsilon_0}\), with a fixed \(0<\epsilon_0<1/2\).
In particular, for progression classes of common step \(l\le H_0\),
the number of \(b,c\in[1,p-1]\) in those classes with
\(b\equiv\lambda c\bmod p\) is \(O(p/l^2)\), by the
two-dimensional affine lattice-point bound. More generally a
dual-good lattice hypothesis that directly gives this same
bound for the fixed small progression steps suffices.

Let \(G,H,F\) be finite-field Laurent polynomials in the common
variable \(x\), of bounded orders. Write \(d\ge1\) for the
largest positive exponent in \(G,H\), and assume at least one
coefficient of \(X^d\) is nonzero. Let \(P\) be a Laurent
polynomial (coefficients in the localization at \(p\), reduced
modulo \(p^2\)) in the **canonical unit variables** \(x,y,h\).
Its monomials have bounded total scaling degree, meaning that
\(X^iY^jH^\ell\) has degree \(i+j+\ell\), which may be negative.
Assume that the highest such degree is at most \(d+1\).

There is then a fixed \(\delta>0\) (depending only on the degree
bounds and the ratio-lattice margins) with
\[
\left|\sum_{x\ne0}
 e_{p^2}(P(x,y,h))e_p(G(x)q_x+H(x)q_y+F(x))\right|
\ll_\varepsilon p^{1-\delta+\varepsilon}.                        \tag{1}
\]
One may impose a bounded number of interval or arithmetic
progression masks on the canonical \(x,y,h,b,c\), and also
boundedly many triangle masks \(x+y\le T\) or their complements.
All coefficients remain fixed in a given application of (1).
The theorem is not a bound for arbitrary \(x\)-dependent weights.

### Mixed multiplier cubes

Use the rational multiplier \(u/v\bmod p\), with
\(1\le u\le U,\ 1\le v\le V\ll U\), simultaneously on all
three numerator coordinates. The exact cocycle for one
coordinate \(X\), inverse \(B\), is as follows:
\[
z=(X+p\ell_v(X))/v,\quad B_z=vB-pJ_v(B),
\]
where \(\ell_v(X)\in[0,v)\) is chosen to make the numerator
divisible by \(v\), and \(J_v(B)=\lfloor vB/p\rfloor\). Put
\[
X'=(uX+pA_X)/v,\quad B'=(vB+pB_X)/u,
\]
\[
A_X=u\ell_v(X)-vJ_u(z),\quad
B_X=K_u(B_z)-J_v(B),\quad
0\le K_u(B_z)<u,\quad B_z+pK_u(B_z)\equiv0\pmod u.
\]
Then exact multiplication gives
\[
q_{X'}=q_X+(B_X/v)X+(A_X/u)X^{-1}\pmod p.                       \tag{2}
\]
This is applied to \(X=x,y\); the canonical transform for \(h\)
has the same numerator formula and needs no associated inverse.

Choose additive cube orders \(r_u,r_v\) respectively exceeding
all positive and absolute negative exponents of \(G,H\)
and the positive/negative total scaling degrees of \(P\).
Let \(m_u=2^{r_u},m_v=2^{r_v},m=m_um_v\).
Average the permuted sum over the multiplier box and extend by
zero to cyclic groups long enough to avoid wrap of active
cubes, as in the reviewed one-quotient Laurent theorem.
The directional Gowers inequality and Jensen in \(x\) bound
the \(m\)-th power of the normalized sum by the average
absolute \(x\)-sum of cube products. The numerator differences
and denominator differences are taken along their separate
coordinate subgroups; the cosine-free coset Jensen proof of
the mixed cube inequality is the same as in the one-quotient
case. Absolute values are taken after the complete low-variable
sum, not before it.

On a multiplier cube \(u_\omega,v_\theta\) the common quotient
coefficients cancel, since
\(\sum_\omega\pm u_\omega^j\sum_\theta\pm v_\theta^{-j}=0\)
for every Laurent monomial exponent \(j\) in \(G,H\).
For the extra phase, Taylor expansion in the localized ring
at \(p\) gives exactly modulo \(p^2\)
\[
P((uX_j+pA_j)/v)_j
=P((u/v)X_j)_j
 +p\sum_j (A_j/v)\partial_jP((u/v)X_i)_i .
\]
The pure Laurent scaling terms cancel on the cube by the same
factorization of their powers. Derivatives lower the total
scaling degree by one. After reducing the derivative phase
modulo \(p\) and substituting the ratio coordinates, its
positive degree in \(x\) is therefore at most \(d\).

Write \(l_u=\mathrm{lcm}_\omega u_\omega\le U^{m_u}\),
\(l_v=\mathrm{lcm}_\theta v_\theta\le V^{m_v}\).
For each of the three canonical numerator coordinates partition
by its residues modulo \(l_v\), fixing all \(\ell_v\); then
the remaining \(J_u(z)\) floors give \(O(U)\) intervals.
For each of the two inverse denominator coordinates partition
by the \(J_v(B)\) floors (giving \(O(V)\) intervals) and
residues modulo \(l_u\), fixing \(K_u(B_z)\).
The total masks number
\[
 O(U^{2m_u+3}V^{3m_v+2}).                                      \tag{3}
\]
Transported interval/progression restrictions stay of those
types once the small carries are fixed. A triangle condition
on transformed canonical numerators becomes a threshold
condition on the original \(x+y\) because the transform
is the same positive rational multiplier plus fixed additive
carry terms.

For use in Fourier completion, a canonical triangle mask
\(1_{x+y\le T}\) on the two-dimensional torus has normalized
Fourier \(L^1\)-norm \(O(\log^2(2p))\), uniformly in \(T\).
Indeed for nonzero second Fourier frequency \(n\) sum over
\(y\) geometrically: on the partial interval of first
coordinates, this gives a difference of two ordinary
first-coordinate interval Fourier sums divided by
\(1-e_p(n)\), with all other pieces constant or zero.
The sum of the absolute values of the interval sums over the
first frequency is \(O(p\log p)\), and
\(\sum_{n\ne0}|1-e_p(n)|^{-1}=O(p\log p)\).
Dividing by \(p^2\) gives the bound. For \(n=0\) the inner
length is a piecewise linear function of total variation
\(O(p)\); partial summation gives \(O(\log p)\) after normalization.
Thresholds above \(p\), complements, and restricted canonical
intervals are handled by the same intervals or a complementary
triangle. Products of a fixed number of masks multiply their
Fourier \(L^1\) losses. The completed triangle and numerator
masks add only a linear term in \(x\); completed inverse
denominator masks add only an inverse term.

On each mask, the coefficient of \(x^{d+1}\) in the residual
finite-field phase is of the form
\[
\sum_{\omega,\theta}\epsilon_\omega\epsilon_\theta
 u_\omega^d v_\theta^{-d-1}
 \{g_d K_{u_\omega}(b_{z,\theta})
       +\lambda h_d K_{u_\omega}(c_{z,\theta})\}+C_F.             \tag{4}
\]
The \(J_v\)-parts of (2) vanish by the \(u\)-cube differences,
and \(C_F\) is fixed by the Laurent \(F\)-term, independent
of the inverse denominator carries. The additional \(p^2\)
derivative phase above has degree at most \(d\), so cannot
cancel (4). When (4) is nonzero, a pole at infinity of
order at least \(d+1\ge2\), bounded and less than \(p\),
persists through completion. Weil gives a bound
\(O(\sqrt p\log^C(2p))\) for that mask.

### Degenerate leading coefficient

Put \(\xi=1/(m_u+1)\). Good numerator cubes, exactly as in
the polynomial theorem, have distinct vertices, base
\(u_0\ge U^{m_u/(m_u+1)}\), and
\((u_0,l_0)/u_0\le U^{-\xi}\), where
\(l_0=\mathrm{lcm}_{\omega\ne0}u_\omega\).
The failure proportion is \(O(U^{-\xi})\), by counting
\((u_0,\omega\cdot h)\ge U^\xi\) through
\(\sum_{g\ge U^\xi}O(U^{r_u+1}/g^2)\).
Require all denominator shifts nonzero (failure proportion \(O(1/V)\)).

Suppose for example \(h_d\ne0\) in (4).
Fix the other denominator \(b\bmod l_u\) and the active
denominator \(c\bmod l_0\), and fix both denominators'
\(J_v\)-floor interval choices. All active-denominator terms
except the base-numerator carries are determined.
With \(C_0=[-p^{-1}c]_{u_0}\), those base carries equal
\([v_\theta C_0+J_{v_\theta}(c)]_{u_0}\).
There are \(O(V)\) ordinary intervals of \(C_0\) on which
all these functions are affine. The slope of (4) on each
one is
\[
 \lambda h_d u_0^d
             \sum_\theta\epsilon_\theta v_\theta^{-d}.
\]
It is nonzero modulo \(p\) when
\(C_{d,m_v}V^{d m_v}<p\): the displayed inverse-power
finite difference is a nonzero rational number by iterated
integration of the fixed-sign derivative of \(z^{-d}\)
at positive vertices and nonzero shifts, and clearing
denominators gives a polynomial-sized nonzero numerator
of size \(O(V^{d m_v})\).
Each interval thus has at most one integer \(C_0\)
satisfying the degenerate equation (4), giving \(O(V)\)
possible classes of \(c\bmod l_u\) for the fixed
\(c\bmod l_0\). If \(g_d\ne0\) instead, reverse the roles.

There are \(O(V^2)\) two-denominator floor interval pairs
and at most \(O(V l_u l_0)\) class pairs per floor pair.
For each class pair the affine lattice estimate gives
\(O(p/l_u^2)\) points, provided \(l_u\le H_0\).
The total degenerate population is therefore
\[
 O(p V^3 l_0/l_u)\ll p V^3 U^{-\xi}.                           \tag{5}
\]
Extra masks only reduce it.

Take \(U=p^\eta,\ V=U^{\xi/4}\) (integer parts), with \(\eta>0\)
small in terms of the fixed degrees, such that
\(U^{m_u}\le H_0\), \(C_{d,m_v}V^{d m_v}<p\), and
\(U^{2m_u+3}V^{3m_v+2}<p^{1/2-\epsilon'}\) for a fixed
\(\epsilon'>0\). The normalized \(m\)-th moment bound in
the mixed cube argument is then
\[
 O\left(U^{-\xi}+V^{-1}+V^3 U^{-\xi}
  +p^{-1/2}U^{2m_u+3}V^{3m_v+2}\log^C(2p)\right),
\]
which saves a positive power and proves (1).
This is the same argument as the reviewed Laurent one-quotient
proof, with the one-active-denominator CRT and affine lattice
bound accounting for the extra quotient.

## 2. Actual normalized middle/high carry

Use the same \(x,y,h\) (here \(h=h_0\)) and fix the physical
high indices \(i,j,v\). Write
\[
b_{\rm full}=b+pi,\quad c_{\rm full}=c+pj,\quad
h_{\rm full}=h+p v,\quad
\psi(z)=z^{-1}-\tfrac p2 z^{-2},\quad
\phi_0(z)=z+\tfrac p2 z^2
\]
modulo \(p^3\). The exact reduced phase
\[
P_0=\{\psi(b_{\rm full})+\psi(c_{\rm full})
                         -\phi_0(h_{\rm full})\}/p\bmod p^2
\]
is well-defined because \(x+y\equiv h\bmod p\).
On \(P_0\equiv0\bmod p\), define the normalized high carry
\(\kappa=P_0/(ph)\bmod p\) (the opposite sign is equally
acceptable for the applications).

**Theorem.** For every \(r\in\mathbb F_p^\times\), every fixed
\(i,j,v\), and every good ratio as above,
\[
\left|\sum_{\substack{x\ne0\\P_0\equiv0\bmod p}}e_p(r\kappa)\right|
\ll_\varepsilon p^{1-\delta+\varepsilon},                        \tag{7}
\]
uniformly in the high labels. Interval or progression masks
on the low canonical coordinates may be imposed.
The saving \(\delta>0\) depends only on the fixed ratio-lattice
margin and absolute polynomial orders.

To prove (7) it suffices to bound uniformly, for every
\(\ell\in\mathbb F_p\),
\[
S_\ell=\sum_{x\ne0} e_{p^2}(r h^{-1}P_0)e_p(\ell P_0),           \tag{8}
\]
using the inverse \(h^{-1}\bmod p^2\).
Averaging (8) over \(\ell\) forces the exact middle congruence.
On that support its remaining phase equals \(e_p(r\kappa)\).

Here is the canonical outer reduction of (8).
Put \(c_*=(x+y-h)/p\in\{0,1\}\),
\(S_q=xq_x+yq_y\),
\(A_2=(i+1/2)x^2+(j+1/2)y^2+h^2/2\).
For a positive integer multiplier \(t<p\) write
\(J_x,J_y,J_h\) for its three numerator floor carries,
\(K_x,K_y\) for the two inverse denominator carries, and
\(L_K=K_xx^2+K_yy^2\).
Transport all low coordinates by \(t\) and hold \(i,j,v\) fixed.
The exact inverse expansion modulo \(p^3\), divided by \(p\),
gives for the transported reduced phase
\[
\begin{split}
P_t\equiv&
 -t S_q-tL_K-t^2 A_2+t c_*+J_h-v\\
 &+p\bigl[
 t(xq_x^2+yq_y^2)
 +(2tK_x+t^2(2i+1))x^2q_x
 +(2tK_y+t^2(2j+1))y^2q_y\\
 &\hspace{39mm}+F_3+tJ_h h-t h v
 \bigr]\pmod{p^2},                                             \tag{9}\\
F_3={}&
 [tK_x^2+t^2(2i+1)K_x+t^3i(i+1)]x^3\\
 &+[tK_y^2+t^2(2j+1)K_y+t^3j(j+1)]y^3.
\end{split}
\]
For verification, the \(x\)-part before adding the lower-sum
and \(h\)-terms can be expanded directly from
\(x_t=tx-pJ_x\) and the quotient cocycle, with
\(R_t=q_{x_t}+i x_t\):
\[
\begin{split}
-x_t R_t-x_t^2/2+p(x_t R_t^2+x_t^2R_t)
\equiv&-txq_x-tK_xx^2-t^2(i+1/2)x^2+J_x\\
&+p\{t xq_x^2+[2tK_x+t^2(2i+1)]x^2q_x\\
&\quad+[tK_x^2+t^2(2i+1)K_x+t^3i(i+1)]x^3\}
                                                   \pmod{p^2}.
\end{split}
\]
In obtaining this identity, the low term contributes
\(2pJ_xq_x\) while the high square contributes \(-2pJ_xq_x\);
the other \(J_x\)-terms likewise cancel using \(b_t\equiv b/t\bmod p\).
The lower-sum carry equals
\(c_{*,t}=t c_*-J_x-J_y+J_h\), cancelling \(J_x+J_y\) from the
two low parts. This proves (9).

Write \(\Theta_t=P_t/h_t\pmod{p^2}\),
\(h_t=th-pJ_h\), so
\(h_t^{-1}=(th)^{-1}+pJ_h/(t^2h^2)\pmod{p^2}\).
For two multipliers \(t,s\), let \(\Delta\) denote their
ordinary difference in all carry-dependent expressions.
In \(\Theta_t-\Theta_s\) the pure terms
\[
-S_q/h+c_*/h,\qquad p(xq_x^2+yq_y^2)/h
\]
cancel, as they are independent of the multiplier.
Consequently the difference of the phases in (8) is
\[
 e_{p^2}(r P_{ts})\,
 e_p\bigl(G_{ts}(x)q_x+H_{ts}(x)q_y+F_{ts}(x)\bigr),             \tag{10}
\]
where the \(p^2\)-phase is the canonical Laurent expression
\[
P_{ts}=
-\Delta L_K/h-\Delta t\, A_2/h
+\frac{\Delta(J_h/t)-v\Delta(1/t)}h .
\]
Its total homogeneous scaling degrees are \(+1,-1\).
The exact finite-field coefficient of \(q_x\) is
\[
G_{ts}(x)=r\left[
  \{2\Delta K_x+(2i+1)\Delta t\}\frac{x^2}{h}
       -\Delta(J_h/t)\frac{x}{h^2}
 \right]-\ell\Delta t\,x,                                       \tag{11}
\]
and the coefficient of \(q_y\) is the analogous expression
with \(j,y,K_y\).
The remaining \(F_{ts}\) is a bounded Laurent polynomial
after all carry values, including \(c_*\), are fixed:
(9) has only the displayed square/polynomial terms, and
division by \(h_t\) introduces at most bounded powers of \(h^{-1}\).
Reducing modulo \(p\) substitutes \(y=\lambda x,h=(1+\lambda)x\).
Thus \(G_{ts},H_{ts}\) have Laurent exponents in \(\{1,-1\}\).

Finally average the permuted sum (8) over \(1\le t\le R\)
and apply Cauchy--Schwarz in \(x\).
For each pair \(t,s\), partition the three numerator floor
coordinate pairs and the two inverse denominator carry pairs.
There are \(O(R^3R^4)=O(R^7)\) masks, plus a split by
\(c_*=0,1\), the canonical triangle condition \(x+y<p\)
or its complement (the case \(x+y=p\) is excluded by \(h\ne0\)).

If both positive-degree coefficients in (11) and its
\(q_y\) analogue vanish, the first equation fixes the
integer \(\Delta K_x\) uniquely modulo \(p\), since
\(2r/(1+\lambda)\ne0\). The two compatible carry values
\(K_t(b),K_s(b)\) with fixed difference allow at most
\(\min(t,s)\) denominator classes modulo \(\mathrm{lcm}(t,s)\).
Exactly as in the earlier orbit proof, their population
is \(O(p(t,s)/\max(t,s))\); summing over pairs gives
\(O(pR\log(2R))\).

Otherwise the leading positive Laurent exponent of the
quotient coefficients in (10) is \(d=1\).
Apply the independently established inner Laurent hybrid
lemma (1), including all these masks, to bound each residual
sum by \(O(p^{1-\delta_1+\varepsilon})\).
Taking \(R=p^\eta\) with fixed
\(0<7\eta<\delta_1\), Cauchy--Schwarz gives
\[
 |S_\ell|^2\ll_\varepsilon
 \frac{p^2\log(2R)}R+p^{2-\delta_1+\varepsilon}R^7 .
\]
This saves a positive power uniformly in \(\ell\), proving
(7) by the exact middle-detection average.

**Limit in the Carmichael application.** In the hard wing the
ranges of the still-fixed \(i,j,v\) are
\(p^{1/4},p^{1/4},p^{1/2}\). The raw sum over these labels
and frequency/ratio parameters is too large to infer the
needed global grouped high-carry estimate from (7). This
theorem does not assume the high label windows are transported
by the multipliers; all are fixed in each pointwise application.
The missing step is a signed aggregate retaining the sparse
middle-cell occupancy weights.
