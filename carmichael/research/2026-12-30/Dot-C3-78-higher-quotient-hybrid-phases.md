# C3-78 — Higher inverse-quotient degrees and genuine hybrid phases

**Review status.** The filtered higher-quotient, hybrid, and genuine
fixed-high-lift phase arguments below have been independently checked.
They extend the independently checked pointwise polynomial linear-quotient
theorem. No global exponent improvement is claimed.

## 4. Higher powers of the inverse quotient: a filtered induction

The same cube argument can be iterated for a polynomial in the
quotients with special, explicit \(x\)-coefficient divisibilities.
Let \(Q_1,\ldots,Q_J\) be formal variables. Consider
\[
\mathcal P(x,\boldsymbol Q)=
 \sum_{1\le|\boldsymbol \alpha|\le D}
       G_{\boldsymbol\alpha}(x)\boldsymbol Q^{\boldsymbol\alpha},
\quad
G_{\boldsymbol\alpha}\in
                   x^{|\boldsymbol\alpha|-1}\mathbb F_p[x],
\]
and a separate Laurent \(F(x)\). All degrees, \(D\), and \(J\)
are bounded independently of \(p\); the top homogeneous
quotient-degree \(D\) part is nonzero. When \(D=1\) require
some nonconstant \(G_{\boldsymbol\alpha}\). For \(D\ge2\)
the divisibility hypothesis makes the maximum \(x\)-degree of
the top part at least one automatically. Under the same
good-ratio lattice condition, there is some positive uniform
saving in
\[
\sum_{x\ne0}e_p\bigl(\mathcal P(x,(q_{x_j})_j)+F(x)\bigr).         \tag{8}
\]
For \(J=1\) there is no ratio condition.

Indeed choose the cube order greater than the highest
\(x\)-degree of all the coefficient polynomials. Using (1)
for each \(x_j\), the pure terms of each quotient-degree cancel
because their coefficients are polynomials in \(t\). The
remaining polynomial in the common \(q_{x_j}\)'s has degree
at most \(D-1\), with coefficients satisfying the same
divisibility rule: a product of \(|\alpha|-|\gamma|\) cocycle
terms, each a sum of a multiple of \(x\) and \(x^{-1}\),
multiplied by \(x^{|\alpha|-1}\), is divisible by
\(x^{|\gamma|-1}\). The constant term is a bounded Laurent
polynomial.

Let \(d\) be the maximum \(x\)-degree in the top quotient-degree
\(D\) part, and \(A(\boldsymbol Q)\ne0\) its homogeneous
coefficient at \(x^d\). The top coefficient of degree \(D-1\)
in the new quotient polynomial at \(x^{d+1}\) is the form
\[
\sum_{j=1}^J
  \frac{\partial A}{\partial Q_j}
       \lambda_j\sum_\omega\epsilon_\omega
                                  t_\omega^d K_{t_\omega}(b_j).
\]
As \(D<p\), at least one derivative is nonzero.
Choose a coefficient of a monomial in the displayed form
which is a nonzero linear form of the carry sums. Its vanishing
is controlled by precisely the same one-active-denominator
CRT argument as in Section 3. On all other masks the new
polynomial has degree \(D-1\) in the quotients, and the top
coefficient has positive \(x\)-degree. Apply the induction
hypothesis, with the carry masks included. The quotient
polynomial coefficient degrees remain bounded at each of the
fixed number of induction steps. Choose the outer \(\eta\)
small enough that the number of masks times the inner
power-saving bound remains \(O(p^{1-\delta'})\).
The bad-cube and degeneracy terms also give positive savings,
completing the finite induction. The case \(D=1\) is Sections 2--3.

For example, \(xq_x^2+H(x)q_x+F(x)\) with polynomial \(H\)
is covered. There is no arbitrary-constant-offset high-digit
assumption. In particular the degree-one uniform theorem does not
apply to the constant-coefficient phase \(Aq_x\), whose actual
small-\(A\) resonance is already established.

## 5. Hybrid \(p^2\)-phase lemma

The base linear-quotient argument admits an additional specific
integer-lift phase. In the setting of Section 3, let
\(P\) be an integer polynomial in the canonical \(x_1,\ldots,x_J\)
with total degree at most \(d+1\), coefficients taken modulo
\(p^2\). Multiply the summand by
\(e_{p^2}(P(x_1,\ldots,x_J))\). There remains a uniform positive
power saving.

To prove this, take the cube order greater than both \(d\) and
the degree of \(P\). The canonical lift substitution
\[
P((t x_j-pJ_t(x_j))_j)
=P((t x_j)_j)-p\sum_j J_t(x_j)\partial_jP((t x_i)_i)
                                                       \pmod {p^2}
\]
has a pure part polynomial in \(t\), which cancels on the cube.
The derivative part contributes a finite-field phase of degree at
most \(d\) in the common variable \(x\) once the \(J\)'s are fixed
and \(x_j=\lambda_jx\bmod p\) is substituted. It cannot cancel the
\(x^{d+1}\) coefficient used in the preceding proof. The rest is
unchanged, with the adjusted cube size and a sufficiently small
choice of \(R\).

The restriction on \(P\) is material. This claim is not uniform for
arbitrary polynomial phases in the canonical denominators as well:
\(q_x=(xb-1)/p\) allows an adversarial \(p^2\)-phase involving both
\(x,b\) to cancel a degree-one-in-\(q_x\) summand exactly.

## 6. Application to a fixed genuine high-lift phase

This is a restricted low-residue exponential-sum statement, not
a count after summing all frequencies and high coordinates. Work
with odd prime \(a=p\), good ratio \(y=\lambda x\), and assume
\(\lambda\ne-1\), so \(h_0=[x+y]_p\ne0\). Let
\(b=b_0+pi,\ c=c_0+pj,\ h=h_0+pv\), where the lower residues
\(b_0=x^{-1},c_0=y^{-1}\) are canonical and \(i,j,v,k\) are fixed
integers. Put
\[
\psi(b)=b^{-1}-\frac p2 b^{-2},\quad
\phi(h,k)=h+\frac p2h^2-p^2kh,
\]
computed modulo \(p^3\) in the localized integer ring at \(p\).
The numerator \(\psi(b)+\psi(c)-\phi(h,k)\) is divisible by \(p\)
in that ring; let \(P_0\) denote its quotient modulo \(p^2\).
For every unit \(\nu\bmod p^2\), the genuine phase sum
\[
\sum_{x\ne0}e_{p^2}(\nu P_0)
\]
admits a positive uniform power saving over \(p\).

Here is the orbit reduction. Put \(r_x=q_x+i x\), \(r_y=q_y+j y\).
The exact expansion modulo \(p^3\) is
\[
\psi(b)=x-p(xr_x+x^2/2)+p^2(xr_x^2+x^2r_x).
\]
With \(c_0^*=(x+y-h_0)/p\), this gives
\[
P_0=c_0^*- xr_x-yr_y-(x^2+y^2+h_0^2)/2-v
 +p(xr_x^2+yr_y^2+x^2r_x+y^2r_y-h_0v+kh_0).
\]
Transport \(x,y,h_0\) to their canonical multiples by \(t\),
leaving \(i,j,v,k\) fixed. Write \(J_x,J_y,J_h\) for the three
small-multiplier floor carries and \(K_x,K_y\) for the inverse
denominator carries. The transported inverse quotient gives
\[
x_t r_{x,t}=t xq_x+t(K_x+ti)x^2-J_x
 -p\{2J_xq_x+2J_x(K_x+ti)x-J_x^2 b_t\}\pmod {p^2}.
\]
In the transported reduced phase, the pure quotient terms are
\(-t x q_x,\ p t x q_x^2\), and
\(p[2tK_x+(2i+1)t^2]x^2q_x\).
The terms linear in \(J_xq_x\) cancel between the middle
term and the high square term. The analogous statement holds
for \(y\). The ordinary lower-sum carry transforms as
\(c_t^*=t c_0^*-J_x-J_y+J_h\), cancelling the constant
\(J_x+J_y\) from the two middle terms.
Use an additive multiplier cube of order \(3\). All pure
\(t,t^2\) terms vanish, leaving modulo \(p^2\)
\[
-A_xx^2-A_yy^2+A_h
+p\{2A_xx^2q_x+2A_yy^2q_y+F(x)\},\quad
A_x=\sum_\omega\epsilon_\omega t_\omega K_x,\
A_y=\sum_\omega\epsilon_\omega t_\omega K_y,\
A_h=\sum_\omega\epsilon_\omega J_h .
\]
On a carry mask \(F\) is a bounded Laurent polynomial in the
common \(x\) (all remaining low rational coordinates are
substituted modulo \(p\)); the \(J_h\)'s add at most one extra
family of interval partitions. The extra coordinate \(h_0=(1+\lambda)x\bmod p\)
is canonical and linear modulo \(p\); its transported masks complete
with only linear Fourier terms, so no additional denominator lattice
hypothesis is needed. The \(p^2\)-part is a fixed
quadratic in the canonical \(x,y\) and constant \(A_h\).
If both \(A_x,A_y\) vanish, use the one-denominator degeneracy
count for \(A_x=0\). Otherwise the finite-field linear quotient
coefficient has degree two, and Section 5 applies, with the
extra \(p^2\)-phase quadratic. This is the inner power-saving
bound on each nondegenerate outer mask. Shrink the outer
\(R=p^\eta\) sufficiently and use (3), proving the assertion.

This argument uses the actual inverse quotient and its forced
high lift. It does not replace the middle congruence/short high
coordinate weights by arbitrary transported windows. Applying
the fixed-phase estimate term by term to all
\((i,j,v,k,\nu,\lambda)\) would be too costly at the critical
wing; the density and grouped carry energy still require
additional work.
