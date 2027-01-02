# Exact Sidon behavior in a small original (c,k) rectangle

Internally independently cross-checked local result; no power gain in the global point count is claimed. With the actual graph prerequisites from the shift-label note, separate vertical graph values are unique at each c. Suppose four actual points have positions (c,k),(c+r,k+z),(c+s,k+w),(c+r+s,k+z+w). In a nondegenerate additive collision r and s are both nonzero, by uniqueness at fixed c, including the possibility of a repeated midpoint. All four c positions are positive. The exact normalized equation gives
 m(c,k)=phi(c)k-psi(c),    phi(c)=vc/Q(c), psi(c)=(L+c)/Q(c).
In addition m is integral and modulo v it equals -1/L-1/c. This follows by multiplying by Q, which modulo v equals Lc and is a unit.

Let q0 be the minimum of Q(x) over the convex hull of the four c positions; since Q is positive affine it is already attained among them. Put K0=|k| for the chosen anchor, or bound it by the dyadic maximum. The integer h=m00+m11-m10-m01 obeys
 |h| <= (D/q0²)(|z s|+|w r|) + [2L(D K0+E)/q0³] |rs|.
Indeed the k contribution splits into k times the mixed difference of phi, plus z(phi(c+r+s)-phi(c+r)) and w(phi(c+r+s)-phi(c+s)). Bound the first and mixed differences by their derivative on the interval and the two-variable fundamental theorem of calculus. Here phi'=D/Q², phi''=-2LD/Q³ and psi''=2LE/Q³. No differentiability of the integer point set is assumed; only these explicit rational functions are differentiated.

If this upper bound is strictly less than one, h=0 by integrality. The reciprocal mod v identity then implies v|rs(2c+r+s) after multiplying by the four unit denominators. The last factor is c+(c+r+s)>0. In particular no such collision can occur if |rs|(2c+r+s)<v. A rectangular set of points satisfying these two strict comparisons for all its possible edges is thus Sidon in the original (c,k)-plane without an X^epsilon multiplicity loss. A sufficient asymptotic choice, with any fixed margin eta>0, is horizontal and vertical widths T_c,T_k fulfilling
 T_c T_k <= X^{2(gamma-alpha)-eta},
 T_c² <= X^{gamma+2(gamma-alpha)-K-eta},
 T_c² <= X^{alpha+beta-gamma-eta}.
Here c~X^gamma, Q~X^{beta+gamma}, K is the exponent of the physical k range, and D K0 dominates or bounds E at the claimed scales. This is not claimed for whole dyads or at equality without a constant check. The absence of additive collisions still needs another ingredient to constrain the total point count.