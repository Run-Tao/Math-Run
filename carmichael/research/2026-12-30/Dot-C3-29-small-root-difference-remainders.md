# Dot-C3-29 — A power-saving deletion for small remainders of the root difference

2026-12-30. Independently audited local counting lemma. This gives a substantially larger eliminated sector than requiring the prime \(h\) to divide the root difference, but does not cover general residues.

For full integer tuples \(a<b<c\) satisfying the parametrized Korselt equation, write
\[
c-b=hz+e,\qquad z\ne0,\quad |e|\le R,\quad R\ll H,
\]
with \(h\asymp H\), \(a\asymp A\), \(b\asymp B\), \(c\asymp C\), \(m\asymp M\), \(A\le B\le C\). In the critical region \(C\gg B\), \(R\ll C\), we automatically have positive \(z\ll 1+C/H\). For the stated nonzero \(z\) branch,
\[
\boxed{
N_{\rm small\ remainder}\ll_\varepsilon
 X^\varepsilon AB(1+C/H)(1+R)(1+H/A^2).
}
\tag{1}
\]
This counts actual full integer solutions (primality is not needed), not all relaxed discriminants.

## Proof

Write \(c=b+hz+e\). The full equation \(h(bc+a(b+c))=(1+ka^2)(b+c)+a\), reduced modulo \(a^2\), gives
\[
z(a+b)h^2+[\,b(b+2a)+e(a+b)-z\,]h-(2b+e+a)\equiv0\bmod a^2.
\tag{2}
\]
For fixed \(a,b,e,z,h\), the original full equation determines \(k\) uniquely if it exists. We count the possible \(h\) by (2), with \(e,z\) fixed, averaging its roots over \(a,b\).

At an odd prime \(\ell\mid a\), \(b\) is a unit. If \(\ell\mid z\), the leading coefficient vanishes modulo \(\ell\). The linear coefficient is \(b(b+e)\). If it is zero then \(e\equiv-b\bmod\ell\), and the constant coefficient is \(-b\ne0\); there is no root. Otherwise there is a unique simple root and unique Hensel lift. If \(\ell\nmid z\), the leading coefficient is a unit. Its discriminant, viewed as a polynomial in \(b\) and reduced modulo \(\ell\), equals
\[
D_0(b)=(b^2+eb+z)^2+4zb^2
=[b^2+(e+2\sqrt{-z})b+z]\,[b^2+(e-2\sqrt{-z})b+z].
\]
The two factors have no common root over \(\mathbb C\) since \(z\ne0\); the product of their discriminants is \(e^4+64z^2>0\), and their resultant is \(-16z^2\). In particular
\[
S=256z^4(e^4+64z^2)\ne0
\]
is the discriminant of \(D_0\) and is polynomially bounded in \(X\). For \(\ell\nmid S\) any root of the discriminant polynomial modulo \(\ell\) is simple, so each such root lifts uniquely in \(b\), for fixed \(a,e,z\).

The possible 2-adic factor also obeys the needed uniform bound. If \(2\mid a\), then \(b,c\) are odd; \(h\) is even by parity of the full equation, and hence \(e\) is even. When \(z\) is even, (2) has even leading coefficient and odd linear coefficient, giving a simple root modulo 2 and a unique lift. When \(z\) is odd, the leading coefficient is odd; completing the square via \(2Lh+U\) for leading and linear coefficients \(L,U\) bounds the roots modulo \(2^j\) by \(O(2^{j/2})\), using the square-root count modulo \(2^{j+2}\). Thus prime 2 may be included among the bad primes dividing \(S\).

Write \(a=a_{\rm good}a_{\rm bad}\), where \(a_{\rm bad}\) is the part of \(a\) on primes dividing \(S\). For each odd good prime, the square-root bound in (2) gives a factor \(O(\sqrt{(D,a_{\rm good}^2)})\), where \(D\) is the original discriminant in (2), and divisor-type constants are absorbed in \(X^\varepsilon\). For every divisor \(f\mid a_{\rm good}^2\), the discriminant condition \(f\mid D\) has at most \(4^{\omega(f)}\) root classes in \(b\), by the simple-root property. Hence the average of these good square-root factors over \(b\asymp B\) is bounded by
\[
X^\varepsilon\sum_{f\mid a_{\rm good}^2}\sqrt f(B/f+1)
\ll_\varepsilon X^\varepsilon (B+A)\ll X^\varepsilon B.
\]
For bad primes the simple linear case or the generic quadratic square-root bound costs at most \(O(a_{\rm bad})\), with divisor-type constants. We do not assume that the bad discriminant is squarefree.

Average \(a_{\rm bad}\) over \(a\asymp A\). Each value \(d=a_{\rm bad}\le2A\) has \(\operatorname{rad}(d)\mid S\), and at most \(O(A/d)\) multiples in the interval. Therefore
\[
\sum_{a\asymp A}a_{\rm bad}
\ll A\,\#\{d\le2A:\operatorname{rad}(d)\mid S\}
\ll_\varepsilon A X^\varepsilon.
\]
For the last inequality, Rankin's argument with any fixed small positive exponent bounds the cardinality by \((2A)^\varepsilon\prod_{\ell\mid S}(1-\ell^{-\varepsilon})^{-1}\), and \(\omega(S)=O(\log X/\log\log X)\), so this product is \(X^{o(1)}\). Renaming epsilon absorbs the finite losses.

There are consequently \(O_\varepsilon(X^\varepsilon AB)\) possible root classes for \(h\bmod a^2\) averaged over \(a,b\). The interval \(h\asymp H\) contributes a lift factor \(1+H/A^2\). Finally sum over the \(O(1+C/H)\) relevant \(z\) and \(O(1+R)\) integers \(e\), proving (1).

## Critical-scale consequence

At \(X=T^{169}\), \(A=T^{18}, B=T^{25}, C=T^{27}, H=T^{26}\), (1) gives \(T^{44+\varepsilon}(1+R)\). Thus the entire sector in which \(c-b\) has remainder within \(T^{14-\delta}\) of a nonzero multiple of \(h\) has a strict power saving below \(T^{58}\), for any fixed \(\delta>0\) and sufficiently small epsilon. This includes the divisibility sector of C3-28, without requiring \(h\) prime or odd.

It is much wider than the exact-zero remainder sector, but it is not automatic for an arbitrary difference \(c-b\) modulo \(h\). The generic far-remainder case, and the global counting exponent, remain unresolved.


## Rational-remainder extension (independently audited)

Let \(n\ge1\), \((n,z)=1\), \(z\ne0\), and instead write
\[
n(c-b)=hz+e,\qquad n\le N_0,\quad |e|\le R\ll H.
\]
Multiplying the full equation by \(n\) and reducing modulo \(a^2\) gives
\[
z(a+b)h^2+[n b(b+2a)+e(a+b)-z]h-[n(2b+a)+e]\equiv0\bmod a^2.
\]
For \(\ell\mid a\) odd with \(\ell\mid z\), \(n\) is a unit and \(nb+e\equiv nc\bmod\ell\) is a unit for actual coprime tuples, so the linear derivative is a unit. For good primes not dividing \(2nz(e^4+64n^2z^2)\), the discriminant reduces to
\((nb^2+eb+z)^2+4nz b^2\), a polynomial with simple roots by the same factorization as above. Treat the primes of that nonzero integer as bad and average their support in \(a\) exactly as in (1). At bad odd primes either a simple linear root or a quadratic with unit leading coefficient applies: if \(\ell\mid n\) then \(\ell\nmid z\). At 2, even \(a\) forces \(b,c\) odd, \(h,e\) even, and if \(z\) is even then \(n\) is odd and the linear coefficient is odd; otherwise the leading coefficient is odd. Thus the same 2-adic bound holds. Each fixed \((n,z,e)\) has at most \(X^\varepsilon AB(1+H/A^2)\) possibilities. Summing \(|z|\ll1+nC/H+R/H\) gives
\[
N_{\rm rational\ remainder}\ll_\varepsilon X^\varepsilon AB(1+C/H)(1+R)N_0^2(1+H/A^2).
\]
At \(T^{169}\) this is \(T^{44+\varepsilon}(1+R)N_0^2\); hence unusually good rational remainders with \((1+R)N_0^2<T^{14-\delta}\) are controllable. Ordinary Dirichlet approximation gives a remainder on the much larger scale \(H/N_0\), which does not suffice: this is a genuinely restricted sector, not a proof that all tuples can be deleted.
