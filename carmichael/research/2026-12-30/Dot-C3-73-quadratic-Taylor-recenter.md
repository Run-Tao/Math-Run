# C3-73 — Quadratic Taylor recentering of the mixed cell variable

**Scope (independently reconstructed and cross-audited by AI mathematical reviewers).** Extension of the independently reviewed
[C3-72](Dot-C3-72-factorable-a-full-mixed-determinant.md) (full mixed-modulus determinant
and Salberger covering). The new recentering idea is due to the
finite-certificate worker, with independent analytic checks.
It strengthens the **restricted factorable-\(a\)** count at the critical
box; it does not change the global \(12/35\) result.

## Theorem
At \(X=T^{35}\), in the box
\((A,B,C,M,H,K)=(T^4,T^5,T^5,T^7,T^6,T^3)\),
fix
\[
0<\delta\le\Delta_0<
\frac{190975769290}{381521580477}
=0.5005634780901024\ldots .
\]
There is \(c=c(\delta,\Delta_0)>0\) such that actual three-prime tuples
with some divisor \(e\mid a\) in \([T^\delta,T^{\Delta_0}]\) number
\(O_{\delta,\Delta_0,\varepsilon}(T^{12-c+\varepsilon})\).
The strict estimate persists in a sufficiently small neighborhood
of the critical ordered exponent box.

As in the preceding proof, choose \(e\asymp T^\Delta\) by dyadic grouping,
write \(a=de\), \(e=e_0e_b\) with \(e_b\) supported on primes of \(d\),
and discard the large \((a,s)\), large squarepart of \(s\), large squarepart
of \(a\) sectors at cost
\(O_\varepsilon(T^{12-\min(\eta,\eta_a)+\varepsilon})\).
Then
\[
 g_d=(d,s_0)\le T^\eta,\quad d'=d/g_d,\quad
 e_b\le T^{3\eta_a},\quad (e_0,d)=1,\quad
 e_0\gg T^{\Delta-3\eta_a}.
\]
All previous shortest-vector/line, grid, coprime determinant-factor
and Salberger-cover arguments are used without a change in their
hypotheses. We improve only the archimedean size of the mixed variable.

## 1. Rectangular first subdivision

Let \(Y=g_d e_b^2 k\), \(S_0=s/g_d\),
\(R_0=(hQ-s-a)/d^2\), \(Q=(a+b)s-b^2\);
thus \(YS_0=R_0/e_0^2\).
In a full-rank balanced carry-lattice shell, the reduced basis has physical
normalized lengths \(O(\lambda_i)\), the coordinates of occupied points
have widths \(O(R_i)\), \(R_i=\lambda_i^{-1}\), and
\[
 \lambda_1\asymp T^{-4\Delta/3-\beta},
 \qquad 0\le\beta\le2\Delta/9
 \quad\text{up to constant dyadic factors.}
\]
The cell count in the shell is
\(O_\varepsilon(T^{12-2\Delta-3\beta+\varepsilon})\).
Cells with third minimum exceeding the scaled box diameter, and unbalanced cells were already
handled by the arithmetic line cover; no lower bound on the individual
\(\lambda_i\) beyond the established reduced-basis geometry is imposed.

Fix \(u=271/250\), and put
\[
 \zeta=\frac43\Delta+\beta-u\Delta>0,\qquad L_1=T^{u\Delta}.
\]
Subdivide each of the three *coordinate* intervals of width \(O(R_i)\)
into integer-coordinate subintervals of length
\(O(R_i T^{-\zeta})\) if \(R_i T^{-\zeta}\ge1\);
otherwise place each integer coordinate in its own singleton.
There are \(O(T^\zeta)\) intervals in either case, with uniform constants.
Hence the total number of resulting rectangular cells in a shell is
\[
 O_\varepsilon(T^{12-2\Delta-3\beta+3\zeta+\varepsilon})
 =O_\varepsilon(T^{12+2\Delta-3u\Delta+\varepsilon}),
\]
exactly the count budget of the preceding subdivision.
Choose an actual point in each occupied rectangle as anchor.
The integer offsets \(\xi\) from the anchor have
\(|\xi_i|\ll 1+R_iT^{-\zeta}\ll L_1\); singleton directions have
offset zero. More importantly, the total variation in the normalized
physical coordinates \((b/B,s/C,h/H)\) is \(O(T^{-\zeta})\).
Indeed each non-singleton coordinate varies by at most
\(O(R_iT^{-\zeta})\) times a reduced-basis vector of normalized length
\(O(\lambda_i)\), and \(R_i\lambda_i=1\).
This verifies the physical variation claim even for very unequal
successive minima within the retained shells.

## 2. Quadratic integer Taylor polynomial

For fixed \(a,d,e\), view \(Y\) as the smooth rational function
\[
 {\cal Y}(b,s,h)=g_d e_b^2
           \frac{h((a+b)s-b^2)-s-a}{a^2 s}.
\]
Its value at each actual point is the integer \(Y\).
In normalized physical coordinates on the dyadic ranges, \(s/C\)
is bounded away from zero, and this function and all partial derivatives
through order three are uniformly
\[
 O(K_Y), \qquad K_Y=T^{3+\eta+6\eta_a}.
\]
For example, \(hQ/(a^2s)\) has exponent \(6+10-8-5=3\),
and the other terms are smaller; differentiation with respect to
\(b/B,s/C,h/H\) changes only bounded factors and powers of a positive
normalized denominator.

Take its Taylor polynomial of degree two at the selected anchor in the
integer lattice coordinates \(\xi\). Because the physical coordinates
depend affinely on \(\xi\), this is a real quadratic polynomial in
\(\xi\) whose Taylor error on retained points is
\(O(K_Y T^{-3\zeta})\).
Its constant coefficient is exactly the integer \(Y_{\rm anc}\).
Round each remaining coefficient independently to a nearest integer.
Denote the resulting integer polynomial by \(P_2(\xi)\).
The rounding error, using \(|\xi_i|\ll L_1\), is \(O(1+L_1^2)\).
Set
\[
 Y^\sharp=Y-P_2(\xi)\in\mathbf Z .
\]
Then uniformly on the actual points of that rectangle,
\[
 |Y^\sharp|\ll K_Y T^{-3\zeta}+1+L_1^2
 \ll T^{\,3+\eta+6\eta_a-(4-3u)\Delta}.\tag{1}
\]
Here \(\zeta\ge(4/3-u)\Delta\) (bounded dyadic endpoint factors are
harmless), and the rounding term's exponent \(2u\Delta\) is smaller
than \(3-(4-3u)\Delta\) throughout the asserted range:
\((4-u)\Delta<3\) holds with a large margin.
Coefficients of \(P_2\) have polynomial height: the Taylor derivative
bounds, affine basis increments of polynomial size, and integer
rounding give this directly. No approximation was substituted into the
Korselt equation; we have made an exact integer change of variable.

## 3. Determinant hypotheses survive the change

In translated integer coordinates,
\[
 Y^\sharp S_0=R^\sharp,\qquad
 R^\sharp=R_0/e_0^2-P_2 S_0.
\]
The right side has degree at most three with coefficients in
\(\mathbf Z_{(d')}\). Every degree-three coefficient of \(P_2S_0\)
contains a linear factor coefficient of \(S_0=c_0+d'L\), hence is
divisible by \(d'\); the corresponding property for \(R_0/e_0^2\)
is unchanged. Also \(R^\sharp|_{S_0=0}=R_0/e_0^2|_{S_0=0}\),
the nonzero irreducible cubic in the physical \((b,h)\) plane.
Thus all three-dimensional, varying-plane and quadric \(d'\)-adic
independence/expansion arguments remain valid with \(Y^\sharp\).
Its archimedean exponent is now
\[
 \kappa^\sharp=3+\eta+6\eta_a-(4-3u)\Delta.
\]

The coprime full mixed-column enhancement remains valid as well:
put \(Z^\sharp=e_0^2Y^\sharp\). The relation used to reduce the
scaled mixed columns is now
\[
 Z^\sharp s=g_dR_0-e_0^2P_2s.
\]
The right side is still a degree-at-most-three polynomial in physical
coordinates with \(p\)-integral coefficients for every \(p\mid e_0\)
(the inverse physical affine map is a \(p\)-adic unit).
Hence \(Z^\sharp s\)-reduction strictly lowers \(Z^\sharp\)-degree
without increasing weighted degree \(w_0j+|\alpha|\), \(w_0=5/2\).
The arithmetic polynomial \({\cal F}=hb^2-h(a+b)s+s+a=-a^2 k s\)
is **unchanged**: \(Z^\sharp\) and \({\cal F}\) are both divisible by
\(e_0^2\) at the actual points. The canonical pure and mixed block
triangular replacement proof therefore gives precisely the same
\(e_0^{2E_3^{\rm full}}\) factor of the new integer determinant as before.
The pure plane and quadric factors likewise use only \({\cal F}\),
the saturated coordinate map and the same filtered quotients;
they are unaffected.

When restricting to auxiliary planes, the saturated integer parametrization
is unchanged and the bound (1) remains true for all points on the plane.
When subdividing a quadric further into grid cubes of side
\(L_2=T^{v\Delta}\), \(v>2-u\), retain the same \(Y^\sharp\) (with
\(P_2\) translated as a polynomial if reanchoring).
Integer translations preserve all cubic-coefficient divisibilities,
the degree bound and the archimedean bound (1).
This does not require a second Taylor approximation.
The boxes of side \(O(L_1)\) from §1 may be enlarged to cubes for the
auxiliary covering and quadratic grid lemma; the actual points counted
remain in their original rectangle and satisfy (1).

## 4. Exact new margins

The previous determinant inequality is replaced by
\[
 (4-\Delta-\eta)V_0 +2(\Delta-3\eta_a)E
 >
 w\Delta S+
 \bigl(3+\eta+6\eta_a-(4-3u)\Delta\bigr)J_1 .
\]
Here \(w=u=271/250\) for the 3D and varying-plane branches, and
\(w=v\) for the quadrics. The count of subrectangles and all
surface/line/grid exponents are exactly as in the previous theorem;
in particular \(u>2/(3-2/\sqrt3)\), \(u+v>2\).
At the limiting comparison \(\eta=\eta_a=0\), \(v=229/250\),
we require
\[
 \Delta<
 \frac{4V_0-3J_1}{V_0+wS-2E-(4-3u)J_1},
 \qquad 4-3u=\frac{187}{250}.
\]
The exact finite comparisons (all weight \(5/2\)) are
\[
\begin{array}{c|r|r|r|r|c}
 \text{branch}&S&J_1&V_0&E&\Delta_{\max}\\ \hline
 3D,\ D=1000&
 159017809350&6700013200&24122586829&19438825050&
 190975769290/381521580477\\
 3D,\ D=200&
 258845870&10933840&38715994&31064121&
 3051561400/6224954069\\
 \text{varying plane},D=10&
 486&33&92&54&13450/24307\\
 \text{quadric }\widetilde d=1,D_q=100&
 746410&27270&89225&109428&1375450/2668413\\
 \text{quadric }\widetilde d=2,D_q=100&
 811070&53720&193109&109428&3820475/4231316
\end{array}
\]
The decimals are respectively
\(0.50056347809,\ 0.49021428370,\ 0.55333854445,\
0.51545619063,\ 0.90290467552\).
Thus the D1000 determinant remains bottleneck. The constant-\(s\)
plane condition \(54(5-4\eta)>440u\Delta\) is unchanged and has a
strict margin since at \(\eta=0\) its threshold is \(270/(440u)>0.56\).
Likewise the line and minor margins remain strict
(e.g. \(r_0^2 ZV=T^{3-2\Delta/3}\ll T^{4-\Delta}\),
the squarefree \(s_*\gg T^{5-4\eta}\gg T^{1+\Delta}\),
and the Salberger degenerate multi-point line deletion
\(O_\varepsilon(T^{9+2\Delta+\varepsilon})\) is far below \(T^{12}\)).

For any fixed \(\Delta_0\) below the D1000 threshold, take positive
\(v-229/250,\eta,\eta_a\) sufficiently small to preserve all these
strict inequalities uniformly on the compact \(\Delta\)-interval.
The same predeletion powers and the strictly positive
\(u(3-2/\sqrt3)-2,\ u+v-2,\ 2u-2\) ensure a common power saving
\(c(\delta,\Delta_0)>0\). All conditions, including the normalized
Taylor sizes and rounding comparison, retain strict margins in a
sufficiently small neighboring exponent box by continuity.
This proves the theorem.

A slightly larger fixed three-dimensional cutoff or changed monomial
weight can improve the decimal threshold somewhat; the displayed
proof deliberately uses the already certified D1000 weight-\(5/2\)
constants. The threshold crossing \(1/2\) is for the size exponent
of a usable *divisor of \(a\) in this critical box*, not the exponent
of \(C_3(X)\). Prime and jointly rough parameters remain open.


## 5. Optional larger fixed certificate, \(\Delta_0<0.503295591495\)

The identical proof allows the larger fixed 3D cutoff \(D=10000\), monomial weight \(w_0=121/50>2\). This satisfies the same reduction budget \(w_0+1>3\). The other branches can retain the existing cutoffs (and even the first Taylor shift alone). The independently recalculated exact integers are
\[
\begin{aligned}
N&=235633073274,\quad S=1595006314329272,\quad
J_1=71175977886796,\\
B_0&=1983121317270978,\quad V_0=245763047168114,\\
E_{\rm pure}&=138916659721389,\quad
E_{\rm mixed}=57353078598722,\quad E=196269738320111.
\end{aligned}
\]
With \(u=271/250\) the 3D inequality now has threshold
\[
 \frac{4V_0-3J_1}{V_0+uS-2E-(4-3u)J_1}
 =\frac{9619053187650850}{19112134797518743}
 =0.503295591495\ldots .
\]
At \(\Delta=503/1000\) the exact positive 3D margin before small \(\eta,\eta_a\) losses is \(5649384498922271/12500\). The unchanged varying-plane and quadric first-shift thresholds \(0.5533385\), \(0.5154562\), \(0.9029047\) are all larger; take \(v>229/250\) sufficiently close to this value. The same rounding, line and minor inequalities are strict throughout this slightly larger divisor range. Consequently the theorem holds with the larger displayed fixed threshold. This is exact degree-count arithmetic, not construction of an enormous numerical determinant.

One consequence is that if \(1/2<\Delta_0<0.503295591495\), take fixed \(0<2\delta\le\Delta_0\). A surviving \(a\asymp T^4\) outside this factorable sector has small-prime part \(u<T^\delta\) (otherwise greedily multiplying primes below \(T^\delta\) produces a qualifying divisor), and all remaining primes exceed \(T^{\Delta_0}\). The remaining part has **at most seven** prime factors counted with multiplicity, since eight such factors would exceed \(T^{8\Delta_0}\gg T^4\). This is a restricted structural reduction only, not a cardinality saving for that rough complement.
