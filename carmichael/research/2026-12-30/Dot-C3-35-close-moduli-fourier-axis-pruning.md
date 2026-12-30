# Dot-C3-35 — Removing the Fourier axes in the close-moduli projection

30 December 2026. Independently reviewed uniform bounds on the zero and axis frequencies, including composite moduli. The mixed-frequency estimate is still open.

## 1. Reducing the nonprimitive sector

As in [C3-32](Dot-C3-32-close-moduli-quadratic-pruning.md), the actual solutions satisfy
\[
hb^2\equiv-a\pmod s,\qquad h F_0(b)\equiv a^3 k\pmod {s+a},
\qquad F_0(b)=a^2+ab+b^2.
\]
Let \(g=(a,s)\), write \(a=g\alpha,\ s=g\sigma,\ s+a=g\rho\). Then \((\alpha,\sigma)=(\sigma,\rho)=(\alpha,\rho)=1\). Since \(b\) is a unit modulo \(s\), the first congruence implies \(g\mid h\). Write \(h=gh'\); the second gives \(h'F_0\equiv g^2\alpha^3k\bmod\rho\). Set \(u_0=(g^2,\rho)\). Because \((F_0,a)=1\) for actual pairwise-coprime triples, \(u_0\mid h'\). We may thus put
\[
h'=u_0j,\quad R=\rho/u_0,\quad c_0=(g^2/u_0)\alpha^3,\quad L=\sigma R,\quad J=H/(gu_0).
\]
Here \((c_0,R)=1\), \((u_0,\sigma)=1\), and \((\sigma,R)=1\). The necessary reduced equations are
\[
u_0j b^2\equiv-\alpha\pmod\sigma,\qquad jF_0(b)\equiv c_0 k\pmod R.
\]
Any first-congruence solution has \(j,b\) units modulo \(\sigma\), whereas \(j\) need not be a unit modulo \(R\). Counting all triples satisfying these conditions is an upper bound; we may drop other constraints after this reduction.

Restrict to \(g\le T^{2+\eta}\) with a sufficiently small fixed \(\eta>0\) in the critical box \(X=T^{169}\), \(A=T^{18},B=T^{25},C=T^{27},H=T^{26},K=T^{15},M=T^{33}\). The removed actual \(g\)-sector has size \(X^\varepsilon M(1+C/T^{2+\eta})\) by enumerating divisors of \(a\), multiples \(s\), and then \(h\mid ts+a\). On the retained sector \(u_0\le g^2,\ B<L,\ K<R,\ J\gg\sqrt R\) with strict powers.

## 2. Smoothed finite Fourier expansion

Use fixed nonnegative smooth bumps majorizing the relevant intervals, supported on positive intervals of lengths \(O(B),O(J),O(K)\). Periodize the \(b,k\) bumps modulo \(L,R\) respectively (write \(W_B,W_K\)); keep \(W_J\) compactly supported. For a periodic bump of interval scale \(D\) and modulus \(L_D\), normalize
\[
\widehat W_D(m)=L_D^{-1}\sum_xW_D(x)e_{L_D}(-mx).
\]
Repeated finite summation by parts gives \(|\widehat W_D(m)|\ll_n (D/L_D)(1+D\|m/L_D\|)^{-n}\), where \(\|\cdot\|\) is distance to the nearest integer. Therefore for \(d\mid L_D\),
\[
\sum_{d\mid m}|\widehat W_D(m)|\ll D/L_D+1/d,\qquad
\sum_{\substack{d\mid m\\m\ne0}}|\widehat W_D(m)|\ll 1/d.
\]
All sums are over residue classes.

With \(e_q(z)=\exp(2\pi i z/q)\), CRT gives the weighted weak-system count exactly as
\[
\sum_{m\bmod L,\ v\bmod R}\widehat W_B(m)\widehat W_K(v)
 \sum_j W_J(j)\,\Gamma_\sigma(j,m)\,G_R(j,m,v),
\]
where
\[
\Gamma_\sigma(j,m)=\sum_{u_0j x^2\equiv-\alpha\bmod\sigma}e_\sigma(m\overline R x),
\quad
G_R(j,m,v)=\sum_{y\bmod R}e_R\big(v\overline{c_0}j F_0(y)+m\overline\sigma y\big).
\]
The unit square-root bound gives \(|\Gamma_\sigma|\ll_\varepsilon X^\varepsilon\), including powers of 2. Ordinary quadratic differencing gives \(|G_R|\le\sqrt{2R(vj,R)}\) for arbitrary even or odd \(R\), without a unit hypothesis on \(vj\).

## 3. Zero k frequency and b-axis frequency bounds

The \(v=0\) term reconstructs the weighted first-congruence graph, times \(\widehat W_K(0)\ll Kgu_0/C\). Fix \(g,u_0\). There are \(O((A/g) B(H/(gu_0)))\) choices of \(a,b,h\) with \(g\mid a,gu_0\mid h\). Each has at most \(X^\varepsilon\) possible \(s\) since \(s\mid hb^2+a>0\). Summing over \(u_0\mid g^2\) and \(g\) yields
\[
\ll_\varepsilon X^\varepsilon ABHK/C=T^{57+\varepsilon}
\]
(with renormalized \(\varepsilon\) in \(T\)-units). This is a rigorous zero-frequency bound, not an asymptotic for the full joint count.

For \(v\ne0\), the gcd factor in the Gauss estimate is at most \((v,R)^{1/2}(j,R)^{1/2}\) after taking square roots. By the Fourier multiples bound and a divisor expansion,
\[
\sum_{v\ne0}|\widehat W_K(v)|(v,R)^{1/2}\ll_\varepsilon X^\varepsilon,\qquad
\sum_{j\asymp J}(j,R)^{1/2}\ll_\varepsilon X^\varepsilon(J+\sqrt R)\ll_\varepsilon X^\varepsilon J .
\]
The union of \(b\)-frequency axes \(m\equiv0\bmod\sigma\) or \(m\equiv0\bmod R\) has Fourier mass \(O(B/L+1/\sigma+1/R)\). Its full \(v\ne0\) contribution for a fixed \(a,s\) is thus bounded in absolute value by
\[
X^\varepsilon J\sqrt R(B/L+1/\sigma+1/R)
\ll_\varepsilon X^\varepsilon\left(
\frac{HB}{C^{3/2}}\sqrt{g/u_0}+
\frac{H}{\sqrt C\sqrt g\,u_0^{3/2}}+
\frac{H}{\sqrt C\sqrt{gu_0}}\right).
\]
The number of pairs \(a,s\) with prescribed gcd \(g\) is \(O(AC/g^2)\). Summing over these and \(u_0\mid g^2\) by the convergent gcd weights gives
\[
\boxed{\ll_\varepsilon X^\varepsilon AC(HB/C^{3/2}+H/\sqrt C)
=T^{55.5+\varepsilon}+T^{57.5+\varepsilon}.}
\]
Since all size comparisons are strict, the same savings (possibly with smaller margins) persist near the critical box.

## 4. Frontier

All \(v=0\) and all \(v\ne0,\ m\equiv0\bmod\sigma\) or \(R\) Fourier terms are now strictly below the existing \(T^{58}\) bound. This holds with no squarefree or prime-modulus assumption. It remains to estimate the genuinely mixed term with \(v\ne0,\ m\not\equiv0\pmod\sigma,\ m\not\equiv0\pmod R\). The current independently checked proof does not bound that term by a strict power saving. No global improvement is claimed.

**Status:** algebra, smoothing normalizations, gcd and summation bounds independently audited; external peer review pending.
