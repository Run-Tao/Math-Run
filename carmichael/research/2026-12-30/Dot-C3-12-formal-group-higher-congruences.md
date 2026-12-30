# Dot-C3-12 — A rational formal-group law generating higher necessary congruences

2026-12-30; independent subagent and root exact algebra. This is an actual **recursive family of algebraic constraints**, not a proven recursive upper bound.

For odd a and gcd(a,bc)=1, work modulo powers of a so all inverses and division by 2 are legal. Let x=(a+b)^{-1}, y=(a+c)^{-1}, s=b+c, q=bc, h=ak-m. The full requirement
\[
h(q+as)=(1+a^2 k)s+a
\]
is equivalent (modulo any chosen power of a) to the exact rational relation
\[
h=(1+a^2k)\frac{x+y-a xy}{1-a^2xy}-\frac{a^3 k xy}{1-a^2xy}.
\tag{1}
\]
Indeed (a+b)(a+c)=q+as+a², so xy is its reciprocal. The ratio (s+a)/(q+as) is \((x+y-a xy)/(1-a²xy)\). Every denominator is a unit modulo a.

## 1. Mod-a³ separated identity

Let L(z)=z+(a/2)z². Set \(F=(x+y-a xy)/(1-a²xy)\), so h≡(1+a²k)F mod a³. Since \(F=x+y-a xy+a²xy(x+y)\bmod a³\), expansion gives
\[
L(F)\equiv L(x)+L(y)\pmod{a^3}.
\]
The cubic cross terms cancel exactly. Hence
\[
\boxed{h+\frac a2 h^2-a^2 k h \equiv
\bar b-\frac a2\bar b^2+\bar c-\frac a2\bar c^2\pmod{a^3}.}
\tag{2}
\]
This retains the new, short coordinate k. The prior mod-a² filter is obtained by reducing (2) mod a²; it is known to be insufficient at the transition. At the 9/26 critical scale a=T³, b,c,h=T⁴, k=T²; the formal uniform-volume main term for all four variables per a is T^5 rather than T^6. This is a SCALE TARGET, not an established count estimate. Independent finite arithmetic enumeration (32,370 small odd-a tuples) confirmed (2), with no failures. The even-a mod-a² formula in C3-11 was checked on 9,605 tuples; do not assert odd-a mod-a³ derivation verbatim in even modulus.

## 2. Genuine all-orders formal addition

The rational law
\[
F_{\alpha,\beta}(x,y)=\frac{x+y-\alpha xy}{1-\beta xy}
\]
is associative and commutative, with identity 0. Associativity follows by expanding \(F(F(x,y),z)\): the numerator is \(x+y+z-\alpha(xy+xz+yz)+(\alpha^2-\beta)xyz\), the denominator \(1-\beta(xy+xz+yz)+\alpha\beta xyz\), both symmetric. Its formal logarithm over rational coefficients satisfies
\[
L'_{\alpha,\beta}(z)=(1-\alpha z+\beta z^2)^{-1},\qquad L_{\alpha,\beta}(0)=0,
\]
and \(L_{\alpha,\beta}(F_{\alpha,\beta}(x,y))=L_{\alpha,\beta}(x)+L_{\alpha,\beta}(y)\). To verify the latter formally, differentiate associativity in the last argument at zero to get the invariant differential relation; differentiating the desired identity in y then gives zero, and y=0 fixes the constant.

For α=a, β=a² the coefficient sequence is particularly simple:
\[
L_{a,a^2}(z)=\sum_{n\ge0}\frac{c_n a^n z^{n+1}}{n+1},
\quad c_0=c_1=1,\quad c_n=c_{n-1}-c_{n-2}.
\]
It repeats (1,1,0,−1,−1,0). The vanished cubic term explains the mod-a³ cancellation above.

More exactly one can absorb k into the formal group: set \(P=1+a²k,\ \alpha'=a+a³k/P,\ \beta=a²\), with P a unit. Then (1) becomes
\[
 h/P=F_{\alpha',\beta}(x,y),\qquad
L_{\alpha',\beta}(h/P)=L_{\alpha',\beta}(x)+L_{\alpha',\beta}(y).
\]
The coefficients of the inverse denominator of L' obey the general recurrence \(c_n=\alpha'c_{n-1}-\beta c_{n-2}\) with c0=1, c1=α'. This is an exact recursive constraint generator in formal series. For finite moduli, denominators \(n+1\) can share factors with a; use appropriate p-adic truncations with a valuation estimate or clear denominators. One must not substitute a field inverse for a nonunit.

## 3. Honest obstacle for Fourier lifting

At a prime p∼T³ and h,k intervals H∼T⁴,K∼T², (2) produces a Fourier sum for h,k of the form
\[
\mathcal H(\ell)=\sum_{h,k}e_{p^3}(\ell(L(h)-p^2kh)).
\]
For \(\ell=\ell_0+\ell_1p+\ell_2p^2,\ 1\le\ell_0<p\), orthogonality over the higher two digits gives
\[
\sum_{\ell_1,\ell_2}|\mathcal H(\ell)|^2
=p^2\sum_{h\sim H}\left|\sum_{k\sim K} e_p(-\ell_0 k h)\right|^2.
\]
Here L mod p² is a bijection and H<p², so only equal h survive. Since H≫p and K<p, the right-hand side is \(\asymp p^2 H K\) by complete periods and ordinary Parseval modulo p. Thus supremum over the higher digits is at least on the order of \(\sqrt{HK}=T^3\) for every unit ℓ0. The simple modulus-p² proof's architecture of taking the absolute supremum in the h-sum before Cauchy in b,c therefore cannot certify the desired saving for this lift; it needs a correlated argument over all three sums or stronger structural cancellation. This is a bound on that specific method, not proof that the mod-a³ filter fails or that 10/29 is impossible.

Status: formal identity and higher necessary congruence proved; a repeatable numerical-exponent improvement still OPEN.
