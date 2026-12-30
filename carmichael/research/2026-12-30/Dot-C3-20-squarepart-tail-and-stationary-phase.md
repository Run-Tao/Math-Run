# Dot-C3-20 — A square-part tail deletion and exact stationary-phase identities

2026-12-30. Independent internal review of the algebraic chart and square-part estimates. These control specific sectors and do not give a new global upper-bound exponent.

Use the notation of [C3-19](Dot-C3-19-square-modulus-hyperbola.md):
\(n=ab,\ r=a+b,\ t=1+ka^2,\ e=nk-rm-1,\ Q=n+rc\).
The exact relation is
\[
N=Qe=k n^2+r^2-n=t b^2+ab+a^2.
\]
For full tuples \(a,b,c\) are pairwise coprime, so \((a,N)=1\) since \(N\equiv b^2\bmod a\).

## 1. Uniform upper bounds for large square parts of N

Write \(N=d v^2\), \(d\) positive squarefree, and \(v\asymp V\). For fixed \(a,k,v\), condition \(v^2\mid N\) and \((a,v)=1\) impose a quadratic congruence in \(b\). Let \(F=4t-1>0\).

For any prime \(p\mid v\) dividing \(2t\), the derivative \(2tb+a\) is a unit modulo \(p\); every root lifts uniquely and there are at most two roots modulo \(p\). For \(p\nmid2t\), completing the square gives
\[
(2tb+a)^2\equiv-a^2F\bmod v^2
\]
locally, and prime-power root counting bounds the number of roots modulo \(p^{2j}\) by \(2p^{\min(v_p(F),2j)/2}\). The divisor bound therefore gives at most \(X^\varepsilon\sqrt{(F,v^2)}\) residue classes, uniformly.

For each divisor \(\delta\mid F\), define
\(u(\delta)=\prod_{p^j\parallel\delta}p^{\lceil j/2\rceil}\ge\sqrt\delta\).
Using \(\sqrt{(F,v^2)}\le\sum_{\delta\mid F,\delta\mid v^2}\sqrt\delta\),
\[
\sum_{v\asymp V}\sqrt{(F,v^2)}
\ll V\sum_{\delta\mid F}\frac{\sqrt\delta}{u(\delta)}
\le V\tau(F).
\]
Here \(\delta\mid v^2\) is equivalent to \(u(\delta)\mid v\); if \(u(\delta)>O(V)\) there are no such \(v\), and otherwise the count is \(O(V/u(\delta))\). Hence with \(b\asymp B\), the number of \((a,b,k,v)\) is
\[
\ll_\varepsilon X^\varepsilon AK(B/V+V).
\tag{1}
\]
Every fixed \(a,b,k\) gives divisor-many \(Q\mid N\), and hence divisor-many full tuples, since \(c=(Q-n)/r,\ e=N/Q,\ m=(ec-r)/n\). All quantities in these divisor estimates are polynomial in \(X\).

For large \(V\), use the real quadratic norm
\[
(2tb+a)^2-4td\,v^2=-a^2 F\ne0.
\]
For fixed \(a,k,d\), there are \(O_\varepsilon(X^\varepsilon)\) solutions of polynomial size: in the quadratic field \(\mathbb Q(\sqrt{td})\), the number of integral ideals of the specified absolute norm is divisor-bounded, and the algebraic integer's two conjugates are polynomially bounded in absolute value and bounded below by inverse powers of \(X\) because their product is nonzero. The logarithmic spacing of real quadratic units is bounded below uniformly, so each ideal has \(O(\log X)\) admissible associates. If \(td\) is a square, use the elementary integer difference-of-squares factorization instead. Since \(d\ll KA^2B^2/V^2\), this yields the alternative bound
\[
\ll_\varepsilon X^\varepsilon AK\cdot KA^2B^2/V^2.
\tag{2}
\]
The same divisor reconstruction applies.

In the hard box \(X=T^{35}\), \(A=T^4,\ B=C=T^5,\ M=T^7,\ K=M/A=T^3\), (1) has exponent \(7+\max(5-\log_T V,\log_T V)\), and (2) exponent \(28-2\log_T V\). Thus both selected sectors
\[
T^{1/3}\le v\le T^{14/3}
\quad\text{or}\quad
v\ge T^{49/6}
\]
contribute \(O_\varepsilon(X^{1/3+\varepsilon})\), after dyadic summation. The gaps between these sectors, including the nearly squarefree part, are not controlled by these estimates. Also, \((Q,e)^2\mid N\); applying the congruence count directly to this common divisor controls its analogous intermediate range, while its very large range implies the large square-part condition above.

## 2. Square-modulus CRT factorization

For the nilpotent chart \(e(c+\alpha)\equiv\beta\bmod n^2\), with \(\alpha=n\bar r,\ \beta=r-\alpha\), one has
\(\alpha\equiv a\bmod a^2,\ \alpha\equiv b\bmod b^2\).
Consequently the full square-modulus congruence is exactly equivalent to the simultaneous pair
\[
e(c+a)\equiv b\bmod a^2,\qquad
e(c+b)\equiv a\bmod b^2,
\]
because \((a,b)=1\). This retains both modulus-square constraints; dropping the second digit modulo either factor weakens the count.

## 3. Fourier chart: the nonzero mixed modes are the remaining task

Put \(q=n^2\); let \(I,J\) be the integer intervals for \(c,e\), respectively, and define
\(\widehat I(u)=\sum_{c\in I}e_q(-uc)\), \(\widehat J(v)=\sum_{e\in J}e_q(-ve)\).
For the modular hyperbola candidates (2) of C3-19, the exact count is
\[
q^{-2}\sum_{u,v\bmod q}\widehat I(u)\widehat J(v)
e_q(-u\alpha)\mathrm{Kl}(u,v\beta;q),
\]
where \(\mathrm{Kl}(u,w;q)=\sum_{x\bmod q}^{*}e_q(ux+w\bar x)\).
Here \(x=c+\alpha\) is a unit, and \(e=\beta\bar x\bmod q\).

The full \(u=0\) axis sums to \(|I|/q\) times the number of units in \(J\); the full \(v=0\) axis sums to \(|J|/q\) times the number of \(c\in I\) with \((c,n)=1\). Subtract their double-counted zero mode. The net axes contribution is \(O(CE/q)\), which sums to \(O(T^7)\) in the hard box. Thus it is the genuinely mixed modes, not the axes, which need further control.

Writing \(x=x_0+ny\) in the square-modulus Kloosterman sum gives the exact identity
\[
\mathrm{Kl}(u,w;n^2)=
n\sum_{\substack{x_0\bmod n,\ (x_0,n)=1\\ ux_0^2\equiv w\bmod n}}
e_{n^2}(ux_0+w\bar x_0).
\]
Choose any lift of \(x_0\) and its inverse modulo \(n^2\) in the phase; the stationary congruence makes the phase independent of the lift. Indeed inversion expands as \((x_0+ny)^{-1}\equiv\bar x_0-ny\bar x_0^2\bmod n^2\), and summing \(y\bmod n\) enforces the congruence. For \(w=v\beta\) this splits modulo \(a,b\) into \(ux_0^2\equiv vb\bmod a\) and \(ux_0^2\equiv va\bmod b\).

These exact expressions suggest a genuinely joint frequency and parameter average. No bound for the required mixed average, and therefore no improvement of the global exponent, is asserted.

