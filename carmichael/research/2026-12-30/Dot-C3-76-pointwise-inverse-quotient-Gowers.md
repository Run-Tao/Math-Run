# C3-76 — Pointwise power cancellation for genuine inverse-quotient polynomial phases

**Scope.** These polynomial linear-quotient estimates are pointwise (not
merely a transported frequency average). The one- and two-quotient proofs
have been independently checked. Section 3 also records the same argument
for any fixed finite number of good ratio coordinates. They concern complete
low residue sums with fixed phase coefficients, not the extra short
high-digit windows or a global Carmichael count.

## 1. Statement and exact cocycle

Let \(p\) be an odd prime, and for \(x\in\mathbb F_p^\times\) write
\(x,b=x^{-1}\) also for the canonical representatives in \([1,p-1]\).
Define \(q_x=(xb-1)/p\), an integer in \([0,p)\), and
\(e_p(z)=e^{2\pi i z/p}\). For \(1\le t<p\), let
\[
J_t(x)=\lfloor tx/p\rfloor,\qquad
0\le K_t(b)<t,\quad b+pK_t(b)\equiv0\pmod t.
\]
The canonical representatives for \(tx\) and its inverse are
\(x_t=tx-pJ_t(x)\), \(b_t=(b+pK_t(b))/t\). Exact multiplication
establishes
\[
q_{x_t}=q_x+K_t(b)x-J_t(x)b_t,\qquad
q_{tx}=q_x+K_t(b)x-\frac{J_t(x)}{t}x^{-1}\pmod p.                 \tag{1}
\]
The terms \(J_t,K_t\) throughout refer to these actual canonical carries.

**Theorem 1.** Let \(G\in\mathbb F_p[X]\) be nonconstant of degree
\(d\ge1\), and \(F\in\mathbb F_p[X,X^{-1}]\) a Laurent polynomial of
bounded positive and negative degrees. All degrees are fixed, and
\(p\) is sufficiently large in terms of them. Uniformly in the
coefficients (including small nonzero coefficients), and for intervals
\(I,J\subset[1,p-1]\),
\[
\left|\sum_{\substack{x\ne0\\x\in I,\ b\in J}}
e_p(G(x)q_x+F(x))\right|\ll_{d,\deg F,\varepsilon}
p^{1-\delta_d+\varepsilon},\qquad
\delta_d=\frac{1}{2m((m+1)^2+1)},\quad m=2^{d+1}.                 \tag{2}
\]
The same bound holds with product interval weights of bounded total
variation by partial summation. One may also impose a fixed number
of interval or progression masks in the canonical \(x,b\), with
progression steps prime to \(p\). There is no arbitrary complex
nontransported weight assertion. In particular, for \(d=1,2\) the
explicit savings in (2) are \(1/208,1/1312\), respectively.

## 2. Proof of Theorem 1

Put \(r=d+1\), \(m=2^r\), and take
\(R=\lfloor p^\eta\rfloor\) for a small constant \(\eta>0\) to be
chosen. We use additive differences in the **multiplier**, rather
than an additive translation of the residue \(x\).

For each \(x\), define
\[
z_x(t)=1_I(x_t)1_J(b_t)
e_p(G(tx)q_{tx}+F(tx)),\qquad 1\le t\le R.
\]
Every such \(t\) permutes the nonzero residues, so the sum in (2),
denoted \(S\), is exactly
\[
S=R^{-1}\sum_{x\ne0}\sum_{t=1}^R z_x(t).
\]
Extend \(z_x\) by zero to a cyclic group of length
\(L_*=\lceil(r+2)R\rceil+1\). By the Gowers inequality
\(|\mathbb E_t z_x(t)|\le\|z_x\|_{U^r}\) and Jensen in \(x\),
\[
\left(\frac{|S|}{p}\right)^m
\ll_r \mathbb E_{t,h_1,\ldots,h_r\bmod L_*}
  \left|\frac1p\sum_{x\ne0}
    \prod_{\omega\in\{0,1\}^r}\mathcal C^{|\omega|}
                    z_x(t+\omega\cdot h)\right|.                 \tag{3}
\]
Here \(\mathcal C\) denotes complex conjugation. To justify the order
of operations, before the absolute value on the right the average
over \(t,h\) is \(\mathbb E_x\|z_x\|_{U^r}^{m}\), a nonnegative
real number. Only **after** the sum over \(x\) do we take absolute
values cube by cube. This avoids applying a pointwise-in-\(x\)
differencing inequality with a lost oscillatory \(x\)-sum.

A cube can contribute only if all its vertices lie in the zero
extension's support \([1,R]\). For such a cube take the ordinary
representative \(t\in[1,R]\), and each ordinary difference
\(h_j=t_{e_j}-t\in[-R+1,R-1]\). All integers
\(t+\omega\cdot h\) lie between \(-rR\) and \((r+1)R\).
As \(L_*>(r+1)R\), congruence to a vertex of \([1,R]\) forces the
ordinary equality \(t_\omega=t+\omega\cdot h\in[1,R]\); no cyclic
wrap is possible. Put \(\epsilon_\omega=(-1)^{|\omega|}\).
The ordinary \(r\)-fold difference of \(G(t_\omega x)\) vanishes
since its degree in \(t_\omega\) is less than \(r\).
Using (1), the common \(q_x\) coefficient therefore cancels exactly.
The remaining phase modulo \(p\) is
\[
\sum_\omega\epsilon_\omega\left[
G(t_\omega x)\{K_{t_\omega}(b)x-
                    (J_{t_\omega}(x)/t_\omega)x^{-1}\}
 +F(t_\omega x)\right].                                         \tag{4}
\]

For fixed cube, partition \(x\) at the breakpoints of all its
\(J_{t_\omega}(x)\). The total number of intervals is \(O_r(R)\).
Partition \(b\) by its classes modulo
\(l=\mathrm{lcm}_\omega(t_\omega)\le R^m\), fixing all the \(K\)'s.
Each active mask is an interval or progression condition on \(x,b\).
Indeed the initially transported interval \(x_{t_\omega}\in I\)
becomes an interval in \(x\) once \(J_{t_\omega}\) is fixed, and
\(b_{t_\omega}\in J\) becomes an interval in \(b\) once
\(K_{t_\omega}\) is fixed. Transported progression restrictions
become ordinary congruences: \(t x-pJ\equiv a\bmod v\) on the
\(x\)-side, and \(b+pK\equiv ta\bmod tv\) on the \(b\)-side.
Intersecting congruences gives one progression or the empty set.
We may always complete an intersected progression with Fourier
\(L^1\)-norm \(O(\log p)\); if its resulting step exceeds \(p\) it
has at most one point in the canonical interval.

Writing \(g_d\ne0\) for the leading coefficient of \(G\), the
coefficient of \(x^{d+1}\) in (4) is
\[
g_d\sum_\omega\epsilon_\omega t_\omega^d K_{t_\omega}(b)+c,       \tag{5}
\]
where \(c\) is the contribution from \(F\), independent of all \(K\)'s.
On a mask with (5) nonzero, the rational phase has a pole at infinity
of some order at least \(d+1\ge2\) and at most a fixed bound less than
\(p\). Completing the two masks adds only a linear and an inverse
term. The pole of order at least two persists, and its order is
prime to \(p\), excluding Artin--Schreier degeneracy. Weil's
rational-function bound gives \(O(\sqrt p\log^2(2p))\) for this
mask. There are \(O(R^{m+1})\) masks, uniformly even when some
progression intersections are empty.

It remains to estimate the masks where (5) vanishes. Define
\(\xi=1/(m+1)\), \(\beta=m/(m+1)\).
Call a cube good if all its vertices are distinct,
\(t\ge R^\beta\), and
\[
(t,\omega\cdot h)\le R^\xi\quad(\omega\ne0).
\]
The number of bad integer cubes is \(O_r(R^{r+1-\xi})\):
small \(t\) contributes \(O(R^{r+\beta})\), repeated vertices
lie on one of finitely many linear hyperplanes, and for every
\(g\in[R^\xi,R]\) and fixed \(\omega\ne0\), imposing
\(g\mid t,\,g\mid\omega\cdot h\) gives
\(O((R/g)^2R^{r-1})\) choices. The second factor \(R/g\)
comes from fixing all except one shift with coefficient \(1\).
Summing \(g^{-2}\) gives the claimed bound.

On a good cube put \(l_0=\mathrm{lcm}_{\omega\ne0}(t_\omega)\).
Then
\[
(t,l_0)\le\prod_{\omega\ne0}(t,t_\omega)
 =\prod_{\omega\ne0}(t,\omega\cdot h)
 \le R^{(m-1)\xi},\qquad
(t,l_0)/t\le R^{-\xi}.                                          \tag{6}
\]
Fix \(b\bmod l_0\). All the terms in (5) other than the base
\(K_t(b)\) are now determined. The coefficient of \(K_t(b)\)
is nonzero modulo \(p\), and \(0\le K_t(b)<t<p\).
Consequently there is at most one compatible integer \(K_t(b)\)
and hence at most one class \(b\bmod\mathrm{lcm}(t,l_0)=l\)
for each of the \(l_0\) classes. Since \(l\le R^m<p\),
the total number of degenerate denominators in \([1,p-1]\)
is at most \(2p l_0/l=2p(t,l_0)/t\le2pR^{-\xi}\).
Each denominator determines exactly one numerator \(x\).
All additional masks can only decrease this bound.

The right-hand side of (3) is now
\[
\ll_{d,\deg F} R^{-\xi}
    +p^{-1/2}R^{m+1}\log^2(2p).
\]
Take \(\eta=1/[2(m+1+\xi)]\), which also gives \(R^m<p\).
The two powers agree at \(p^{-\eta\xi}\), and
\(\eta\xi/m=1/[2m((m+1)^2+1)]\), proving (2).

## 3. Several genuine inverse quotients

Fix \(J\ge2\), and nonzero ratios
\(\lambda_1=1,\lambda_2,\ldots,\lambda_J\in\mathbb F_p^\times\).
Write \(x_j=\lambda_j x\), \(b_j=x_j^{-1}\), canonically when
integer operations are used. Define the lattice
\[
\Lambda=\{(z_1,\ldots,z_J)\in\mathbb Z^J:
                 z_j\equiv \lambda_j^{-1}z_1\pmod p\},
\qquad \det\Lambda=p^{J-1}.
\]
For a fixed \(0<\epsilon_0<1/(J(J-1))\) say the ratios are good
when no nonzero lattice vector has sup-norm at most
\(H_0=p^{(J-1)/J-\epsilon_0}\). The number of bad ratio tuples
is \(O_J(H_0^J)=O_J(p^{J-1-J\epsilon_0})\): a short nonzero
vector has every coordinate nonzero modulo \(p\) and determines
all ratios.

Let \(G_j\in\mathbb F_p[X]\) be polynomials whose largest degree
is \(d\ge1\) (we express them as polynomials in the common variable
\(x\)). With good ratios, the same method gives
\[
\left|\sum_{x\ne0}
e_p\left(\sum_{j=1}^J G_j(x)q_{x_j}+F(x)\right)\right|
\ll_{J,d,\deg F,\varepsilon}p^{1-\delta+\varepsilon},             \tag{7}
\]
where \(\delta>0\) depends only on the fixed parameters. All the
canonical ratio-coordinate numerators and denominators may carry
interval masks or a bounded number of progression masks, by the
same argument as for Theorem 1.

Here is the adjustment. The cancellation of the common quotient
terms holds for each \(j\); the coefficient of \(x^{d+1}\) becomes
\[
\sum_{j=1}^J \lambda_j g_{j,d}
        \sum_\omega\epsilon_\omega t_\omega^d K_{t_\omega}(b_j)+c.
\]
Choose a \(j\) having \(g_{j,d}\ne0\). Fix every other denominator
modulo \(l\), and the active denominator modulo \(l_0\).
At most one \(K_t\) and hence one class of that denominator
modulo \(l\) can make the coefficient zero. There are at most
\(l^{J-1}l_0\) such class tuples.

For each class tuple, write \(b_j=c_j+l z_j\).
The vectors \(z_j\) lie in an affine translate of \(\Lambda\),
in a cube of side \(O(p/l)\), since \(l\) is prime to \(p\).
By Minkowski's second theorem, the smallest successive minimum
is at least \(H_0\) and the largest is
\(O_J(p^{(J-1)/J+(J-1)\epsilon_0})\). Thus when
\(l\le p^{1/J-(J-1)\epsilon_0}\), the side of the cube dominates
all minima, and the lattice-point bound is \(O_J(p/l^J)\).
It follows that the degeneracy population is
\(O_J(p l_0/l)=O_J(pR^{-\xi})\) on a good cube. For \(J=2\)
one can equally use the elementary bound
\(O(1+p/(lH_0)+p/l^2)\), requiring just \(l\le H_0\).

The number of nondegenerate masks is \(O_J(R^{J(m+1)})\).
Fourier completion of the \(2J\) ratio-coordinate masks adds
only linear and inverse terms, with \(L^1\)-cost
\(O_J(\log^{2J}(2p))\); apply Weil as before.
Take \(R=p^\eta\) with \(\eta>0\) sufficiently small that
\(m\eta\le1/J-(J-1)\epsilon_0\) and
\(J(m+1)\eta<1/2\). Then
\[
\delta=\frac1m\min\{\xi\eta,\ 1/2-J(m+1)\eta\}>0.
\]
This proves (7). The \(J=2\) version requires only the same good-ratio
lattice used in the transported two-quotient theorem.

The bad-ratio estimate is a cardinality estimate, not a statement
about high-carry grouped energy. For the \(J=2\) Carmichael low-cell
graph the previously established \(\sum n(x,y)^2\ll p^{2+\varepsilon}\)
converts it to a bound on middle mass
\(\ll p^{2-\epsilon_0+\varepsilon}\), by Cauchy--Schwarz.

