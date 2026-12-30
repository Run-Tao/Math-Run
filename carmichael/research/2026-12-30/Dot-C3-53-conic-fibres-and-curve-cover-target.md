# C3-53 — Uniform conic fibres and a possible auxiliary-curve target

**Status (2026-12-30):** unconditional estimates for each specified bounded-degree curve, independently AI cross-reviewed; no auxiliary-curve coverage theorem is proved. The energy estimate C3-50 and any further global exponent remain open.

Use the fixed \(a,\Delta>0\) relaxed fibre of C3-50, with \((q,as)=1,\ Q=q+as>0,\ hQ=(1+ka^2)s+a\), \(Q=(s^2+4as-\Delta)/4\) and \(s\mid h\Delta+4a\). At the critical box \(X=T^{35}\), \(s\asymp C=T^5,\ h\asymp H=T^6,\ k\ll K=T^3\). A specified \(s,h\) determines \(k\); or a specified \(s,k\) determines \(h\).

## 1. General irreducible conics in (s,h)

For an irreducible rational affine conic \(F(s,h)=A_2s^2+B_2sh+C_2h^2+D_1s+E_1h+F_0=0\), with integer coefficients of polynomial height in \(X\), its integer fibre points satisfy
\[
\ll_\varepsilon X^\varepsilon\left(1+\sqrt C+C\sqrt{(4a,\Delta)/\Delta}\right).
\]
Here \(A_2,B_2,C_2\) are polynomial coefficients, not the dyadic lengths.

### Nonparabolic case

Write \(\delta=B_2^2-4A_2 C_2\ne0\). If \(A_2\ne0\) put \(U=2A_2s+B_2h+D_1\), \(L=2B_2D_1-4A_2E_1,\ N_0=D_1^2-4A_2F_0\). The equation gives \(U^2=\delta h^2+Lh+N_0\) and
\[
(2\delta h+L)^2-\delta(2U)^2=L^2-4\delta N_0.
\]
The resulting integer coordinates are of polynomial size and determine \(s,h\). If \(\delta\) is a square, factor into two integers; the right side is nonzero since otherwise the conic is rationally reducible. Divisors count all solutions. If \(\delta=d c^2\) is nonsquare with squarefree \(d\), write the norm equation for \(x+c y\sqrt d\) in the quadratic field. If the fixed norm \(N\) is nonzero, every principal ideal of such an element divides \((N)\); the number of possibilities is at most a fixed divisor power because a rational prime has at most two primes above it. Generators of the same principal ideal differ by a unit. For a real quadratic field the ratio of successive positive units is bounded below by an absolute constant greater than one, and both embeddings of an element of nonzero norm have magnitude between \(X^{-O(1)}\) and \(X^{O(1)}\). Thus each ideal contributes \(O(\log X)\) possibilities. For an imaginary quadratic field there are at most six units. This gives \(O_\varepsilon(X^\varepsilon)\) solutions uniformly without any class-number factor. If the nonsquare norm is zero there is only \(x=y=0\). If \(A_2=0,C_2\ne0\) interchange the coordinates. If both pure quadratic coefficients vanish, the conic is a shifted bilinear product and the same elementary divisor count applies.

### Parabolic case

When \(\delta=0\), the degree-two part is \(\lambda (us+vh)^2\), with coprime integers \(u,v\), nonzero integer \(\lambda\), all of polynomial height. Complete \(x=us+vh\) to unimodular integer coordinates \(y=ws+zh\) using Bézout, so \(s=zx-vy\). The conic becomes \(\lambda x^2+\mu x+\nu y+\xi=0\). If \(\nu=0\), irreducibility implies no integer \(x\), or the form factors and is not an irreducible conic. Otherwise write \(y=P(x)/d\) with a primitive common denominator \(d>0\), \(P\) quadratic. By C3-52 the congruence \(P(x)\equiv0\bmod d\) occupies at most \(2^{\omega(d)}\) classes modulo a modulus \(D\ge\sqrt d\). If \(v\ne0\), on each class \(x=x_0+Dj\), the expression \(s=zx-vP(x)/d\) is a quadratic in the integer \(j\) with leading coefficient of absolute value \(|v\,p_2|D^2/d\ge1\), where \(p_2\) is the leading coefficient of \(P\). Completion of the square shows that lying in an interval of length \(O(C)\) allows \(O(1+\sqrt C)\) values of \(j\). The number of classes is \(X^\varepsilon\). If \(v=0\), then \(s=\pm x\) and \(h\) is a quadratic rational polynomial in \(s\); the specified-graph bound of C3-52 gives \(O_\varepsilon(X^\varepsilon(1+C\sqrt{(4a,\Delta)/\Delta}))\).

These cases prove the claimed bound. At the critical box with \(\Delta\asymp T^{10}\), it is \(O_\varepsilon(T^{5/2+\varepsilon})\), strictly smaller than the trivial \(K=T^3\) fixed-\((a,\Delta)\) fibre cap. Polynomial coefficient height can also be obtained from bounded integer points if the conic has at least five distinct such points: in that case it is absolutely irreducible (otherwise rational points lie on intersections of distinct conjugate lines), and Bézout forces uniqueness of the coefficient vector up to scale. Bounded integer minors give a polynomial-height representative. With at most four points the assertion is immediate.

## 2. Curves in (s,k): a simpler target

For any specified rational affine nonvertical line \(u k=v s+w,\ u>0\), coefficients of polynomial height, the integer equation yields
\[
(u h-4a^2v)Q=L_*s+R_*,\quad
L_*=u+a^2w-4a^3v,\quad R_*=ua+a^2v\Delta.
\]
If both constants vanished, \(v/u=-1/(a\Delta)\) and \(w/u=-4/\Delta-1/a^2\), so \(k<0\), impossible. If the linear polynomial and the monic quadratic \(4Q=s^2+4as-\Delta\) have nonzero resultant, the congruence \(Q\mid L_*s+R_*\) implies \(Q\) divides a nonzero integer of polynomial size and gives \(O_\varepsilon(X^\varepsilon)\) possibilities. If the resultant vanishes, the common rational root of the monic quadratic is an integer \(r\). For \(r'\) the other root, cancel \(s-r\ne0\) (since \(Q>0\)) from \((s-r)(s-r')\mid4L_*(s-r)\). Then \(s-r'\mid4L_*\ne0\); again the divisor bound applies. A vertical \(s\)-constant line also has \(O(1)\) candidates, since \((a^2s,Q)=1\) and \(k\) lies in a single class mod \(Q\asymp T^{10}\), with \(K=T^3\).

For a specified nonlinear irreducible curve of bounded degree \(d\ge2\) in the coordinates \((s,k)\), both coordinates lie in a square of side \(O(C)\). The uniform Bombieri–Pila integer-point theorem gives \(O_{d,\varepsilon}(C^{1/d+\varepsilon})\) points for absolutely irreducible curves; in the not-absolutely-irreducible case rational points are confined to bounded intersections of conjugate components. Reference: E. Bombieri and J. Pila, *The number of integral points on arcs and ovals*, Duke Math. J. 59 (1989), 337–357, [authors' paper](https://people.maths.ox.ac.uk/pila/Ovals.pdf).

Hence **if** all fixed-\((a,\Delta)\) candidates could uniformly be covered by \(O(T^{1/2-\theta})\) bounded-degree irreducible curves in \((s,k)\) for any fixed \(\theta>0\), the fibre bound would be \(O_\varepsilon(T^{3-\theta+\varepsilon})\). A similarly small cover in \((s,h)\) works by the conic lemma, C3-52 for lines or rational graphs as applicable, and Bombieri–Pila for higher-degree curves in a square of side \(O(H)\). These are possible targets for an auxiliary determinant, not an existing cover. In particular the argument does not establish a bound for arbitrary collections of isolated curves without controlling their number.

The strict saving in fixed-a fibres would reduce the collision energy; for an actual global improvement one must prove the required counting/energy estimate uniformly in the relevant critical neighborhood as in C3-45/50. No such cover, generic estimate, or new unconditional exponent is claimed.
