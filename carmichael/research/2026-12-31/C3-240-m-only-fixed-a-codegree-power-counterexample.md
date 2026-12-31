Independent AI cross-audit: passed on CRT/Hensel construction, actual unit masks and comparable hard boxes, distinct parameter injection and square-parameter extra-k exclusion. This is a counterexample only to a uniform fixed-a common-neighbor claim in the relaxed m-only problem, NOT to the desired total count, centered F4 or full Korselt equation.

# Fixed-smallest-factor multiple codegrees can be power-large in the actual m-only relaxation

This is an explicit counterexample to *uniform* subpower common-neighbor bounds for three (or any fixed number of) prescribed smaller factors in the actual m-only congruence. The product pairs \(q=bc\), their sum \(s=b+c\), and the coprimality masks are genuine. It is **not** a counterexample to a total or averaged moment bound, the desired C3 exponent, or the full Korselt problem: primality and the remaining \(k\)-integrality are not imposed. A square-parameter subfamily explicitly collapses when that extra integrality is imposed.

## 1. Why the conjectural codegree bound would have sufficed

In the balanced box \(a,b,c\asymp A\asymp B\), \(m\asymp M=B^{4/3}\), let an edge join a positive unit \(a\) to an ordered pair \((b,c)\) if the actual m-only congruence
\[
bc\mid (am+1)(b+c)+a
\tag{1}
\]
holds for some \(m\) in the chosen short interval. There is at most one such \(m\) for each fixed \(a,b,c\) for large scales, since the interval is shorter than \(q=bc\) and \((a(b+c),q)=1\).

Write \(N_{bc}(-\bar s)\) for the number of neighbors \(a\). A uniform \(B^{o(1)}\) bound on the number of common product-pair neighbors of any three distinct \(a\)'s would give
\[
\sum_{b,c}\binom{N_{bc}(-\bar s)}3\ll_\varepsilon B^{3+\varepsilon}.
\]
By Hölder and \(O(B^2)\) possible pairs, this would imply the desired \(O_\varepsilon(B^{7/3+\varepsilon})\) total m-only count (the cases \(N\le2\) cost \(O(B^2)\)). The following construction shows why this uniform-codegree approach, without further restrictions, cannot work.

## 2. An explicit actual family with common neighbors of order \(B^{1/3}\)

Choose fixed integers \(r_1=13,r_2=17,r_3=25\). They lie in a common doubling interval, and all their prime divisors are \(1\bmod4\). More generally one may take any fixed number of distinct \(r_i\) with \(r_{\max}<2r_{\min}\) and prime divisors all \(1\bmod4\), excluding the prime 29 used below. Arbitrarily many such fixed \(r_i\) exist: choose positive integers \(u,v\) with \(1<13^u/5^v<2^{1/(r-1)}\) by irrationality of \(\log_5 13\), and take the \(r\) products \(5^{v(r-1-i)}13^{ui}\), \(0\le i<r\).

Choose one fixed positive odd integer \(R\) divisible by all \(r_i\), coprime to 29, and having only prime factors \(1\bmod4\), with enough distinct such prime factors that \(-1\) has more than \(2r_{\max}+2\) roots modulo \(R\). This is possible: each such odd prime-power factor admits exactly two roots by Hensel lifting, the Chinese remainder theorem gives \(2^{\omega(R)}\) roots, and there are infinitely many primes \(1\bmod4\).

Let \(g=29^n\), \(n\to\infty\), and fix
\[
a_i=r_i g,\qquad s=R g.
\]
For each integer \(t\in[g^{1/3},2g^{1/3}]\) with \(t\equiv1\bmod29R\), solve
\[
t b^2\equiv -1\pmod s.
\tag{2}
\]
There are \(\gg_R g^{1/3}\) choices of \(t\). Modulo 29, \(-1\) is a square (e.g. \(12^2\equiv-1\)), and \(t\equiv1\bmod29\); the derivative \(2tb\) is a unit, so a root lifts to \(g\). Fix one such root modulo \(g\). Modulo \(R\), \(t\equiv1\) and there are more than \(2r_{\max}+2\) roots; CRT gives that many distinct representatives \(b\in[0,s)\), all with the same residue modulo \(g\). At most \(r_{\max}+1\) representatives of one residue class modulo \(g\) lie in each of the end intervals \(b\le r_{\max}g\) and \(b\ge s-r_{\max}g\). Hence one root has
\[
r_{\max}g<b<s-r_{\max}g.
\]
Set \(c=s-b\), and interchange \(b,c\) if needed so that \(b<c\). The congruence (2) is preserved by interchange. Each of \(b,c\) is a unit modulo \(s\); thus \((b,c)=1\), and since all \(a_i\mid s\), \((a_i,bc)=1\). Equality \(b=c\) is impossible by coprimality at these large positive scales. In particular each triple satisfies \(a_i<b<c\) and is pairwise coprime. There is no requirement that the \(a_i\)'s belonging to different triples be pairwise coprime with one another.

Put \(q=bc\) and \(D=qt-1\). Since \(q\equiv-b^2\bmod s\), (2) gives \(s\mid D\). Therefore every \(a_i\mid s\) also divides \(D\). Define positive integers
\[
m_i=\frac{D}{s}+\frac{D}{a_i}.
\tag{3}
\]
Then
\[
(a_i m_i+1)s+a_i=(qt-1)(a_i+s)+(a_i+s)=qt(a_i+s),
\]
which proves (1) on the genuine product \(q=bc\). Also \(q\asymp_R g^2\), \(a_i,b,c\asymp_R g\), \(m_i\asymp_R g^{4/3}\), and
\[
\frac{\max_i m_i}{\min_i m_i}
=\frac{1/R+1/r_{\min}}{1/R+1/r_{\max}}
<\frac{r_{\max}}{r_{\min}}<2.
\]
All constants here are fixed as \(n\to\infty\), though some may depend on the chosen fixed \(R,r_i\).

For completeness these common neighbors can be placed into simultaneous dyadic-width boxes. All \(a_i\) lie in \([r_{\min}g,2r_{\min}g)\). Because the ratio of the largest to the smallest \(m_i\) is bounded by a constant \(\rho<2\), choose a fixed mesh ratio \(1<\kappa<2/\rho\). A finite collection of intervals \([M_j,2M_j)\), with endpoints \(M_j\) proportional to \(\kappa^j g^{4/3}\), covers every whole set of \(m_i\)'s: choose \(M_j\le\min_i m_i<\kappa M_j\). The compact comparable ranges for \(b/g,c/g\) can likewise be partitioned into finitely many dyadic-width intervals. Pigeonholing these finitely many choices retains \(\gg_{R,r_i}g^{1/3}\) edges with all \(m_i\) in one common interval and \(b,c\) in fixed comparable dyadic-width boxes. If desired a subsequence of \(n\) makes the mesh indices the same throughout. Thus the construction is at the actual balanced logarithmic hard scales, not an easy \(M\gtrsim BC\) sector.

Different \(t\)'s produce different \((b,c)\): for a fixed resulting pair, \(qt\equiv1\bmod s\) has only one class modulo \(s\), and all the selected \(t\)'s are in \((0,s)\). Consequently for every large \(n\), three prescribed \(a_i\) (or any prescribed fixed number in this construction) have \(\gg g^{1/3}\) common actual m-only neighbors in one comparable box. This disproves the proposed uniform subpower codegree. Even though the three fixed \(a_i\)'s have a large mutual gcd, that is allowed: the original pairwise coprimality is within each individual triple. An average estimate over \(a_i\), or a codegree estimate after removing large mutual gcd, is not disproved.

## 3. The extra k-integrality prunes the square-parameter subfamily

In the full problem define \(h_i=((a_i m_i+1)s+a_i)/q\), so here \(h_i=t(a_i+s)\), and the additional condition is \(a_i\mid m_i+h_i\) (i.e. \(k=(m_i+h_i)/a_i\) is an integer). Set \(n_0=D/(Rg)=D/s\). Formula (3) gives
\[
m_i+h_i=(1+R/r_i)n_0+t(r_i+R)g.
\]
Let \(v_i=v_{29}(1+R/r_i)\), a fixed nonnegative integer, and \(v_*=\max_i v_i\). If \(a_i\mid m_i+h_i\), then for large \(n\)
\[
29^{n-v_i}\mid n_0,\qquad 29^{2n-v_i}\mid D=qt-1.
\tag{4}
\]
In the second implication \(29\nmid R\). Thus the m-only construction forces only the first \(g\)-level congruence, whereas integrality demands almost a full second \(g\)-level. No assertion that every nonsquare \(t\) fails (4) is made.

There is a precise separation on a square-parameter subfamily. Instead of the general \(t\)'s above, use
\[
t=j^2,\qquad g^{1/6}\le j\le \sqrt2\,g^{1/6},\qquad (j,29R)=1.
\]
There are \(\gg_R g^{1/6}\) such \(j\)'s. Congruence (2) again has a root modulo \(g\) and more than \(2r_{\max}+2\) modulo \(R\), now by multiplying ordinary roots of \(-1\) by \(j^{-1}\). Thus all the preceding m-only conclusions apply with lower count \(c g^{1/6}\).

If any selected triple additionally satisfies (4), write \(z=j(2b-s)\). Since \(s^2-4q=(2b-s)^2\) and \(g\mid s\), one gets
\[
z^2=t(s^2-4q)\equiv-4\pmod{29^{2n-v_*}},
\qquad 0<|z|\ll_R g^{7/6}.
\tag{5}
\]
Here \(z\ne0\) because \(b\ne c\). For every large \(n\), (5) has at most two residue classes modulo \(29^{2n-v_*}\), by Hensel lifting of the two unit roots modulo 29. Its allowed signed interval is shorter than the modulus, so there are \(O(1)\) integers \(z\). For each such \(z\), \(j\mid z\) and \(b=(s+z/j)/2\); there are only \(g^{o(1)}\) possible \(j,b\) by the divisor bound. Summing over the fixed indices \(i\) does not change this. Thus the power-large square-parameter codegree collapses to a subpower-sized set on imposing even one of the additional \(k\)-integrality conditions.

There is also an elementary infinite-subsequence sharpening: for any fixed \(C>0\), infinitely many \(n\) have no integer root of \(z^2\equiv-4\bmod29^{2n-v_*}\) with \(|z|\le C29^{7n/6}\). Otherwise choose such a root \(z_n\) for every sufficiently large \(n\). The next root reduces to one of the same two opposite roots modulo \(29^{2n-v_*}\), so \(z_{n+1}\equiv\pm z_n\) there. The sum of their size bounds is eventually strictly smaller than this modulus (since \(7/6<2\)); hence \(z_{n+1}=\pm z_n\). This would make the fixed positive integer \(z_n^2+4\) divisible by arbitrarily high powers of 29, a contradiction. Taking \(C\) large enough in (5), along these infinitely many \(n\) none of the square-parameter edges satisfies any of the extra integrality conditions.

The general nonsquare-\(t\) m-only counterexample has larger common-neighbor count but its \(k\)-integral portion is not resolved. This is motivation to preserve the actual higher congruence, not a proof of a global saving. No primality or complete Korselt property is claimed.
