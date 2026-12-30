# Pointwise inverse-quotient estimates with one large prime divisor

**Scope.** Extension of the linear-quotient pointwise theorem to composite
moduli with one large prime divisor. The result is uniform for complete
low-residue sums, with fixed algebraic phase parameters and certain
canonical interval/progression masks. It is not a bound for arbitrary
weights, does not transfer to the sparse middle-cell energy, and makes
no claim about even-modulus normalized high carries.

Let \(a\ge3\), and suppose a prime \(P\mid a\) satisfies
\(P\ge a^\zeta\), with fixed \(\zeta>0\). Denote
\(e_a(z)=\exp(2\pi i z/a)\), and for a unit \(x\bmod a\)
write \(x,b=x^{-1}\) also for their canonical representatives in
\([1,a-1]\). Define the genuine integer \(q_x=(xb-1)/a\).
Laurent polynomials below have coefficients in \(\mathbb Z/a\mathbb Z\),
and their orders are bounded independently of \(a\).

## 1. Statement

For one quotient let \(G,F\) be such Laurent polynomials, and require
that the reduction of \(G\) modulo the selected \(P\) is nonconstant.
Then for some fixed \(\delta>0\) depending only on \(\zeta\) and the
degree bounds,
\[
 \left|\sum_{x\in(\mathbb Z/a)^\times}
               e_a(G(x)q_x+F(x))\right|
 \ll_\varepsilon a^{1-\delta+\varepsilon}.                      \tag{1}
\]
The sum may be restricted by intervals or a fixed number of progression
masks (steps prime to \(a\)) on the two canonical coordinates \(x,b\).
The same holds for bounded-variation interval weights by partial
summation.

For two quotients fix a unit \(\lambda\bmod a\), set \(y=\lambda x\),
\(c=y^{-1}\), canonically as needed, and use the phase
\[
 G(x)q_x+H(x)q_y+F(x).
\]
Require that at least one of \(G,H\) is nonconstant modulo \(P\).
Also impose the good-ratio lattice condition
\[
 \Lambda_\lambda=\{(u,v)\in\mathbb Z^2:
                  u\equiv\lambda v\pmod a\},\quad
 \det\Lambda_\lambda=a,\quad
 \min_{w\in\Lambda_\lambda\setminus0}\|w\|_\infty>H_0
       =a^{1/2-\epsilon_0},
\]
where \(0<\epsilon_0<1/2\) is fixed. Then (1) holds for this
two-quotient phase (with \(\delta\) also depending on the lattice
margin), and canonical interval/progression masks can be imposed on
all four coordinates \(x,y,b,c\).

The number of bad unit ratios is
\(O_\varepsilon(a^{1-2\epsilon_0+\varepsilon})\).
This is only a cardinality estimate; it does not assert a bad-ratio
bound for the grouped high-carry energy.

## 2. Unit multipliers and completion at the selected prime power

For any fixed small \(\eta>0\), the box \([1,R]\), \(R=\lfloor a^\eta\rfloor\),
contains \(R a^{-o(1)}\) units:
\[
\#\{t\le R:(t,a)=1\}
 = R\varphi(a)/a+O(\tau(a)).
\]
This follows by elementary Möbius inversion, using
\(\varphi(a)/a\gg_\varepsilon a^{-\varepsilon}\) and
\(\tau(a)\ll_\varepsilon a^\varepsilon\); choose the auxiliary
\(\varepsilon\) smaller than \(\eta/3\).
Average only over such multipliers, extending the multiplier-box
function by zero on the nonunit positions (as well as outside the
box) in all Gowers inequalities. Normalizing instead by the full
box costs \(a^{o(1)}\) in the final estimate.
All active multiplier vertices are units, hence so are their
least common multiples; the CRT carry phases below are well-defined.
We also choose their sizes smaller than \(P/2\).

For every such integer \(t\), the canonical transforms satisfy
\[
x_t=tx-aJ_t(x),\quad J_t(x)=\lfloor tx/a\rfloor,\qquad
b_t=(b+aK_t(b))/t,\quad 0\le K_t(b)<t,\quad t\mid b+aK_t(b).
\]
Exact multiplication gives the cocycle
\[
q_{tx}=q_x+K_t(b)x-\frac{J_t(x)}t x^{-1}\pmod a.                 \tag{2}
\]
For fixed multiplier carry data, the interval/progression masks
have the same CRT description as over a prime modulus.
Any progression of step prime to \(a\) has normalized Fourier
\(L^1\)-norm \(O(\log(2a))\); completion introduces additive
linear or inverse terms. Transporting a canonical mask and
fixing carries gives another interval and linear congruence
condition:
for example \(tx-aJ\equiv r\bmod v\) or
\(b+aK\equiv tr\bmod tv\). The resulting progression step is
still prime to \(a\) if the original one was. If a step exceeds
\(a\), the canonical progression contains at most one point.

The complete rational phase estimate we use is the following.
Suppose the residual rational function of the common \(x\),
with poles only at zero and infinity, has a nonzero positive
coefficient of degree at least two modulo \(P\) (locally all
degrees are bounded, and \(P\) is sufficiently large).
Completion adds only a linear and an inverse function, so
this condition persists. Factor \(a=P^e a_0\), \((a_0,P)=1\).
The CRT local additive character at \(P^e\) multiplies all
coefficients by an invertible scalar modulo \(P^e\); it cannot
remove the indicated pole modulo \(P\).
For \(e=1\), Weil's bound on the \(P\)-component is
\(O_D(P^{1/2})\).
For \(e\ge2\) the unit \(x\bmod P^e\) can be written
\(x=x_0+P^{e-1}u\), with \(x_0\) a unit modulo \(P^{e-1}\).
Taylor expansion on units gives
\[
f(x_0+P^{e-1}u)
   \equiv f(x_0)+P^{e-1}u f'(x_0)\pmod {P^e}.
\]
The \(u\bmod P\) sum vanishes unless \(f'(x_0)\equiv0\bmod P\).
The reduction of the derivative is a nonzero rational function:
the nonzero pole order at infinity of the phase is at least two
but less than \(P\), so its derivative has a nonzero highest-term
coefficient. There are \(O_D(1)\) unit roots modulo \(P\), and
hence \(O_D(P^{e-2})\) possible \(x_0\); the sum has magnitude
at most \(O_D(P^{e-1})\).
Bounding all other CRT factors trivially, in either case the
complete sum over the units modulo \(a\) is
\[
 O_D(a P^{-1/2}) \ll a^{1-\zeta/2}.                             \tag{3}
\]

## 3. Polynomial-coefficient proof

First let \(G,H\) be polynomial coefficients (omit \(H\) for
one quotient). Select the largest degree \(d\ge1\) appearing
with nonzero coefficient in the reduction modulo \(P\) of
these coefficients. Choose an additive multiplier-cube order
\(r\) greater than their **full** polynomial degrees modulo \(a\);
write \(m=2^r\). Then an ordinary \(r\)-fold additive difference
of each coefficient in the multiplier \(t\) is zero modulo \(a\),
not just modulo \(P\).

Average the permuted sum over the unit \(t\le R\), extend by
zero to a cyclic multiplier group of length \(>(r+1)R\), and
apply Jensen combined with the usual \(U^r\) inequality.
All active cubes have vertices \(t_\omega=t+\omega\cdot h\)
in \([1,R]\) and lift to ordinary integer cubes: choosing
\(h_i=t_{e_i}-t\) gives their ordinary integer ranges within
\([-rR,(r+1)R]\), which cannot wrap back to the support.
The common quotient terms cancel using (2).
As in the prime proof, the absolute values of the cube sums
are taken only after summing the common low \(x\).

Fix a cube and partition the canonical numerator coordinates
by all \(J_{t_\omega}\) floors, the inverse denominator
coordinates by residues modulo
\(l=\mathrm{lcm}_\omega t_\omega\le R^m\).
For one quotient there are \(O(R^{m+1})\) masks, and for
two \(O(R^{2m+2})\).
The coefficient of \(x^{d+1}\) in the residual phase **modulo P**
is
\[
 g_d\sum_\omega\epsilon_\omega t_\omega^d K_{t_\omega}(b)
 +\lambda h_d\sum_\omega\epsilon_\omega
                         t_\omega^d K_{t_\omega}(c)+C_F,
\quad \epsilon_\omega=(-1)^{|\omega|},
\]
where the second term is omitted for one quotient and at least
one active leading coefficient is nonzero modulo \(P\).
Any higher-degree terms of \(G,H\) with coefficients divisible by
\(P\) disappear in this test. The \(F\)-contribution \(C_F\)
is independent of the inverse denominator carries.
When the displayed coefficient is nonzero modulo \(P\),
complete the masks and apply (3); the loss is a fixed power of
\(\log(2a)\) times \(aP^{-1/2}\).

For the degenerate masks, put \(\xi=1/(m+1)\).
Good integer cubes are those with distinct vertices,
base \(t\ge R^{m/(m+1)}\), and
\((t,\omega\cdot h)\le R^\xi\) for \(\omega\ne0\).
The count of bad integer cubes is \(O(R^{r+1-\xi})\), by
summing \(O(R^{r+1}/g^2)\) for common divisors
\(g\ge R^\xi\) in the two conditions \(g\mid t,\,
g\mid\omega\cdot h\), and counting the finitely many repeated
vertex hyperplanes. Restricting active vertices to units cannot
increase this number.

Set \(l_0=\mathrm{lcm}_{\omega\ne0}t_\omega\).
On a good cube \((t,l_0)/t\le R^{-\xi}\).
For one quotient, fixing \(b\bmod l_0\) fixes all non-base carries;
the vanishing of the tested coefficient modulo \(P\) determines
at most one \(K_t(b)\in[0,t)\), because its coefficient is
nonzero modulo \(P\) and \(t<P\).
Thus at most \(l_0\) classes modulo \(l\) can be degenerate, with
total population \(O(a l_0/l)\ll a R^{-\xi}\) if \(l<a\).

For two quotients, fix the inactive denominator modulo \(l\)
and the active denominator modulo \(l_0\).
Again at most one class of the active denominator modulo \(l\)
satisfies the vanishing test modulo \(P\).
There are at most \(l\,l_0\) such residue pairs.
For each pair the actual inverse denominator population
\(b\equiv\lambda c\bmod a\) is an affine lattice in the two
progression parameters with determinant \(a\).
As their box has side \(O(a/l)\), the good-lattice assumption
gives \(O(a/l^2)\) points when \(l\le H_0\), by the standard
two-dimensional bound \(O(1+a/(lH_0)+a/l^2)\).
Hence the total degenerate population is again
\(O(a R^{-\xi})\).

The normalized cube average is now
\[
 \ll_\varepsilon a^\varepsilon
   \left(R^{-\xi}+P^{-1/2}R^{J(m+1)}\log^{2J}(2a)\right),
\quad J=1\text{ or }2 .
\]
Take \(R=a^\eta\) with \(\eta>0\) sufficiently small that
\(R<P/2\), \(R^m<a\) (or \(R^m\le H_0\) for two quotients),
and \(J(m+1)\eta<\zeta/2\).
Both terms save a positive power of \(a\). Taking the
\(m\)-th root and absorbing the unit-density loss proves (1)
for polynomial coefficients.

## 4. Bad-ratio count

If a short nonzero vector \(u,v\) witnesses a bad ratio, neither
coordinate is zero (a zero coordinate forces both to vanish
modulo \(a\), impossible below \(a\)). Put \(g=(v,a)\).
The congruence \(u\equiv\lambda v\pmod a\) implies \(g\mid u\).
The number of such pairs with both coordinates nonzero and
of absolute value at most \(H_0\) is, for each \(g\mid a\)
with \(g\le H_0\), \(O((H_0/g)^2)\).
For each pair there are at most \(g\) possible residues
\(\lambda\bmod a\), even before requiring \(\lambda\) to be a unit.
Summation gives \(O(H_0^2\sum_{g\mid a}1/g)
\ll_\varepsilon H_0^2a^\varepsilon\), proving the stated count.

## 5. Laurent coefficient extension

Assume now Laurent \(G,H\). If necessary replace \(x\) by its
canonical inverse and exchange the corresponding numerator
and denominator roles (for the second coordinate replace
\(\lambda\) by \(\lambda^{-1}\)); this does not change the
quotients themselves, and the good-ratio lattice condition
is invariant under swapping coordinates.
We may then assume the highest exponent in their reductions
modulo \(P\) is \(d\ge1\).

Use rational multipliers \(u/v\), averaging over unit
\(u\le U,v\le V\). Both multiplier-box densities are
\(a^{-o(1)}\) when \(U,V\) are fixed positive powers of \(a\).
The canonical transform of a numerator \(X\) and its inverse
\(B\) is
\[
z=(X+a\ell_v(X))/v,\quad B_z=vB-aJ_v(B),\quad
X'=(uX+aA_X)/v,\quad B'=(vB+aB_X)/u,
\]
\[
A_X=u\ell_v(X)-vJ_u(z),\qquad
B_X=K_u(B_z)-J_v(B),
\]
with \(\ell_v\) chosen by divisibility as in the prime Laurent proof.
Exact multiplication gives
\(q_{X'}=q_X+(B_X/v)X+(A_X/u)X^{-1}\pmod a\).
Use directional cubes of orders \(r_u,r_v\) exceeding respectively
all positive and absolute negative Laurent exponents of
\(G,H\) modulo \(a\). Let \(m_u=2^{r_u},m_v=2^{r_v}\).
The same zero extension and repeated coset Jensen show that
this mixed cube average bounds the normalized sum.
The Laurent coefficient of each common quotient cancels because
for every exponent \(j\) it factors as
\[
 (\sum_\omega\epsilon_\omega u_\omega^j)
 (\sum_\theta\epsilon_\theta v_\theta^{-j});
\]
at least one of the two factors vanishes modulo \(a\).

Write \(l_u=\mathrm{lcm}_\omega u_\omega\le U^{m_u}\),
\(l_v=\mathrm{lcm}_\theta v_\theta\le V^{m_v}\).
For each numerator coordinate fix its residue mod \(l_v\),
then partition the remaining \(J_u(z)\) floors into \(O(U)\)
intervals. For each inverse denominator coordinate partition
the \(J_v(B)\) floors into \(O(V)\) intervals and residues
modulo \(l_u\). Thus there are
\(O(U^{J(m_u+1)}V^{J(m_v+1)})\) masks.
The leading coefficient \(x^{d+1}\) modulo \(P\) is
\[
 \sum_{\omega,\theta}\epsilon_\omega\epsilon_\theta
   u_\omega^d v_\theta^{-d-1}
   \{g_d K_{u_\omega}(b_{z,\theta})
             +\lambda h_d K_{u_\omega}(c_{z,\theta})\}
  +C_F .
\]
Here \(J_v\)-terms have canceled by the numerator cube,
and the second term is omitted for one quotient.
Nonzero masks are bounded by (3) after completion.

Put \(\xi=1/(m_u+1)\), use a good numerator cube with base
\(u_0\) and \(l_0=\mathrm{lcm}_{\omega\ne0}u_\omega\),
so \(l_0/l_u\le U^{-\xi}\); also require all denominator shifts
nonzero (proportion of failures \(O(1/V)\)).
Fix the active denominator's residue modulo \(l_0\)
and its \(J_v\) floor interval choices.
For the two-quotient case fix in addition the inactive
denominator modulo \(l_u\) and its floor interval choices.
The unknown base carries depend on
\(C_*=[-a^{-1}B]_{u_0}\) for the active denominator \(B\)
via \(K_{u_0}(B_z)=[v_\theta C_*+J_{v_\theta}(B)]_{u_0}\);
the inverse of \(a\) exists modulo unit multiplier \(u_0\).
They are affine on \(O(V)\) ordinary intervals of \(C_*\).
The slope of the tested coefficient in each such interval,
modulo \(P\), is a nonzero active leading coefficient times
\[
 u_0^d\sum_\theta\epsilon_\theta v_\theta^{-d}.
\]
The inverse-power finite difference is nonzero over
\(\mathbb Q\) by the fixed-sign derivative of \(x^{-d}\)
at positive vertices and all shifts nonzero.
Clearing denominators gives a nonzero integer of absolute size
\(O_{d,m_v}(V^{d m_v})<P\), if \(V\) is chosen small enough;
all denominators are prime to \(P\).
Thus there is at most one value \(C_*<u_0<P\) in each interval,
or \(O(V)\) values in total.

For one quotient, summing over the floor intervals using
their actual lengths gives total degenerate population
\[
 O(Vl_0(a/l_u+V))\ll a V U^{-\xi},
 \qquad V l_u\le a .
\]
For two quotients, the \(O(V^2)\) floor interval pairs and
at most \(O(V l_u l_0)\) residue pairs in each give, by the
affine lattice estimate \(O(a/l_u^2)\),
\[
 O(a V^3 l_0/l_u)\ll a V^3 U^{-\xi},
 \qquad l_u\le H_0 .
\]
Choose \(V=U^{\xi/4}\) (integer parts) and \(U=a^\eta\)
with \(\eta>0\) so small that
\[
 C_{d,m_v}V^{d m_v}<P,\quad U^{m_u}\le H_0
    \ \ (\text{two quotients}),\quad V U^{m_u}<a,
 \quad U^{J(m_u+1)}V^{J(m_v+1)}<a^{\zeta/2-\epsilon'}
\]
for a fixed \(\epsilon'>0\). All these hold for sufficiently
small fixed \(\eta\). Bad cubes, degenerate masks and completed
nondegenerate masks give the normalized mixed cube bound
\[
\ll_\varepsilon a^\varepsilon\left(
 U^{-\xi}+V^{-1}+V^3U^{-\xi}
 +P^{-1/2}U^{J(m_u+1)}V^{J(m_v+1)}\log^{2J}(2a)
\right).
\]
This has a positive fixed power saving; taking the
\(2^{r_u+r_v}\)-th root proves the asserted Laurent extension.

**Limit.** The nonconstant reduction at a selected large prime
is essential to this proof. It is not a uniform assertion when all
large-prime reductions of the quotient coefficients are constant.
Nor do these estimates automatically extend to arbitrary nonlinear
quotient phases or to unnormalized or normalized sparse high-carry
energy on composite moduli; those require separate algebra and
weight analyses.

## 6. Conditional-degree extensions of the same pointwise argument

The following qualifications are necessary for an induction on the
quotient degree. They also explain why the linear theorem cannot
be cited indiscriminately for higher inverse-quotient phases.

For a fixed bounded quotient-degree \(D\), suppose the phase is
\[
 \sum_{1\le|\boldsymbol\alpha|\le D}
        G_{\boldsymbol\alpha}(x)\boldsymbol q^{\boldsymbol\alpha}
       +F(x),\qquad
 G_{\boldsymbol\alpha}\in
            x^{|\boldsymbol\alpha|-1}(\mathbb Z/a\mathbb Z)[x]
\]
for one or two quotient coordinates. Require that the **global**
top homogeneous quotient-degree \(D\) part is nonzero after
reduction modulo the selected large prime \(P\); for \(D=1\)
require as usual a nonconstant coefficient modulo \(P\).
The filtered pointwise induction then works with the same unit
multiplier convention. Indeed choose the cube order exceeding
the full global degrees of *all* coefficient polynomials, so
every pure quotient coefficient cancels modulo \(a\). The
remaining quotient-degree drops to at most \(D-1\). A cocycle
factor has lowest Laurent power \(-1\), so the coefficient
divisibility rule \(x^{|\boldsymbol\alpha|-1}\) persists.
If \(d\) is the highest \(x\)-degree of the reduction of the
global \(D\)-degree part modulo \(P\), its coefficient is a
nonzero homogeneous form \(A(\boldsymbol q)\) of degree \(D\).
For \(D\ge2\), \(d\ge1\). The new highest \(x^{d+1}\) coefficient
of quotient degree \(D-1\), tested modulo \(P\), is
\[
 \sum_j \frac{\partial A}{\partial q_j}\lambda_j
       \sum_\omega\epsilon_\omega
                    t_\omega^d K_{t_\omega}(b_j).
\]
Because \(D<P\), a coefficient of this form is a nonzero
linear form in the carry sums. Its degeneracy is covered by
one-active-denominator counting modulo \(P\), as above.
On all other masks the new **global** top degree is \(D-1\),
and its reduction modulo \(P\) has a nonconstant coefficient.
The induction hypotheses are therefore inherited, including
the local nonvanishing condition. Shrinking the outer multiplier
box sufficiently relative to the preceding fixed inductive
saving proves a positive pointwise bound, after finitely
many steps. If only a *lower* quotient degree survives
modulo \(P\), this induction does not apply automatically.

Similarly, in the linear-quotient theorem a hybrid phase
\(e_{a^2}(P_2((X_j)_j))\) can be included under explicit
degree/unit conditions: all additional canonical \(X_j\) must
be fixed **unit** multiples of the common \(x\bmod a\);
\(P_2\) is a bounded Laurent polynomial in these variables;
and its maximum positive homogeneous scaling degree **after
reduction modulo \(P\)** is at most \(d_{\rm loc}+1\), where
\(d_{\rm loc}\) is the leading positive quotient coefficient
degree tested modulo \(P\).
Choose the numerator and denominator cube orders to cancel
the *global* Laurent scaling degrees modulo \(a^2\).
For a canonical rational multiplier lift \(tX_j+aA_j/v\),
the exact Taylor expansion modulo \(a^2\) is
\[
 P_2((tX_j+aA_j/v)_j)
  =P_2((tX_j)_j)+a\sum_j (A_j/v)\partial_jP_2((tX_i)_i).
\]
The pure scaling part cancels on the mixed cube,
and reducing the derivative phase modulo the selected prime
lowers the homogeneous degree by one, so it cannot cancel
the nondegeneracy test of positive order \(d_{\rm loc}+1\).
Additional canonical unit coordinates only change the fixed
power of the mask count; choose smaller multiplier boxes
accordingly. The same CRT degenerate and complete estimates
prove pointwise saving. These conditional-degree arguments
do not by themselves verify that a particular composite
modulus high-carry phase meets their hypotheses. In particular
no normalized \(h_0^{-1}\) assertion is made for an even
modulus where the low sum is nonunit.
