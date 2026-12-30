# C3-49 — Removing the high-gcd Fourier sector in the full inverse chart

**Status (2026-12-30):** unconditional restricted Fourier-sector estimate, independently cross-checked by AI mathematical reviewers. This is not a bound for the entire inverse-chart count; the generic frequencies and external human review remain open.

At \(X=T^{35}\), use the critical scales \(A=T^4,B=C=T^5,M=T^7,H=T^6,K=T^3\). With the standard normalization let \(a,b,c\) be pairwise coprime, \(s=b+c,\ q=bc,\ Q=q+as,\ t=1+ka^2,\ hQ=ts+a\). In particular \((Q,a s)=1\) and \(s\mid hb^2+a\).

## Uniform reduction including nonprimitive (a,s)

For each fixed pair \(a,s\), put \(g=(a,s)\), \(\sigma=s/g,\ \alpha=a/g\). Then \(g\mid h\) by the divisibility \(s\mid hb^2+a\) and \((b,s)=1\). Let \(h'=h/g\). Define
\[
u=\prod_{p\mid \sigma}p^{v_p(a)},\quad a_0=a/u,\quad L=a_0^2\sigma.
\]
If \(p\mid\sigma\) and \(p\mid a\), the entire \(p\)-power of \(a\) divides \(g\), so \(u\mid g\); thus \(a_0\ge a/g\) and \((a_0,\sigma)=1\). Since \(t=1+ka^2\), one has \(h'Q=t\sigma+\alpha\equiv\sigma+\alpha\bmod L\); \(Q=(a+b)s-b^2\) is a unit. Consequently every actual tuple contributes to the relaxed positive smooth count of \(b\asymp B\) and \(h'\asymp H/g\) satisfying
\[
h'\equiv f(b):=(\sigma+\alpha)\overline{Q(b)}\pmod L.
\]
Use the unit masks \((b,s-b)=1\) primewise with the modulus as necessary for this chart, i.e. restrict to invertibility of \(b\) modulo \(\sigma\) and of both \(b,s-b\) modulo \(a_0\); these are conditions all actual tuples satisfy. Dropping other restrictions only increases the nonnegative count, not its individual signed frequency sums. For fixed \(a,s,b,h'\) an actual tuple is determined: \(c=s-b,\ h=gh'\), and \(t=(hQ-a)/s\) determines \(k\), then \(m=ak-h\). Thus no multiplicity is lost in the upper count.

Choose nonnegative smooth majorants of the two intervals, periodized modulo \(L\). Their normalized discrete Fourier coefficients satisfy
\[
|\widehat W_J(v)|\ll_r(J/L)(1+J\|v/L\|)^{-r}
\]
with arbitrary fixed decay \(r\) and scale \(J\) (allow periodization even if the interval crosses or exceeds \(L\)). The Fourier expansion in \(h'\) has modes \(\nu\bmod L\); completion in \(b\) gives additive modes \(m\bmod L\). CRT splits each complete sum into \(a_0^2\) and \(\sigma\) factors with the corresponding unit masks.

## Lower conductor in a0²

For a nonzero \(\nu\bmod L\), let \(d=(\nu,a_0^2)\). The \(a_0^2\)-component of the phase is periodic modulo
\(\ell=\operatorname{lcm}(a_0^2/d,\operatorname{rad}(a_0))\le a_0^2/\sqrt d\),
because the rational phase modulo \(a_0^2/d\) and the masks depending on \(\operatorname{rad}(a_0)\) are periodic there. The inequality follows primewise: for \(p^e\parallel a_0\), \(p^f\parallel d\), \(\max(2e-f,1)\le 2e-f/2\).

Write \(S_a(\nu,m)\) for this complete transform on \(a_0^2\). It vanishes unless the frequency \(m\) is divisible by \(a_0^2/\ell\) (local unit CRT scalings preserve this); there it is \(a_0^2/\ell\) times the transform on \(\ell\). By Parseval and Cauchy,
\[
\frac1{a_0^2}\sum_{m\bmod a_0^2}|S_a(\nu,m)|
=\frac1\ell\sum_{r\bmod\ell}|S_\ell(r)|\le\sqrt\ell\le a_0/d^{1/4}.
\]
This uses no prime-power Weil estimate. The \(b\)-weight mass in each \(m\)-residue class modulo \(a_0^2\) is
\[
\ll (B/L)(1+L/(Ba_0^2))\ll g/a_0^2,
\]
because \(B\asymp C\asymp g\sigma\). Thus the weighted average cost of the \(a_0^2\) complete sum is \(\ll g a_0/d^{1/4}\).

## Complementary σ-estimate and averaging ν

Modulo \(\sigma\), the unit rational phase is \(-\nu\alpha\bar b^2\) up to CRT unit scalars, with the linear completion twist. Since \((\alpha,\sigma)=1\), at a prime \(p>3\), \(p\parallel\sigma\), \(p\nmid\nu\), the pole has order two not divisible by \(p\); the classical rational Weil bound is \(O(\sqrt p)\). Otherwise use the trivial complete bound. Define \(D_\sigma\) to be the full repeated-prime-power part of \(\sigma\) together with its full prime powers at 2,3, and \(j=\sigma/D_\sigma\). By CRT the completed \(\sigma\) factor is
\[
\ll_\varepsilon X^\varepsilon\sqrt{\sigma D_\sigma}\sqrt{(\nu,j)}.
\]
Expand the last square root by divisors \(e\mid j,\ e\mid\nu\) with weight \(\sqrt e\). The smooth Fourier \(h'\)-weight mass at nonzero multiples of \(de\) is \(O(1/(de))\) by the displayed decay, even if \(de\) exceeds the effective dual range. Here \((d,e)=1\). Consequently the absolute sum of the sector \(d\ge D\) at fixed \(a,s\) is
\[
\ll_\varepsilon X^\varepsilon g a_0\sqrt{\sigma D_\sigma}
\sum_{d\mid a_0^2,d\ge D}d^{-5/4}
\sum_{e\mid j}e^{-1/2}
\ll_\varepsilon X^\varepsilon g a_0\sqrt{\sigma D_\sigma}D^{-5/4}.
\]

Sum over \(a,s\). For \(\sigma\asymp C/g\), the sum of \(\sqrt{D_\sigma}\) is \(\ll_\varepsilon X^\varepsilon C/g\), by expressing powerful integers as a square times a cube of a squarefree integer, and including the bounded small-prime factors. There are \(O(A/g)\) possible \(a\) divisible by \(g\), and \(a_0\ll A\). Thus the total nonzero-sector bound is
\[
\ll_\varepsilon X^\varepsilon A^2 C^{3/2}D^{-5/4}\sum_{g\ge1}g^{-3/2}
\ll_\varepsilon X^\varepsilon A^2 C^{3/2}D^{-5/4}.
\]
At the critical scale this is \(T^{31/2+\varepsilon}D^{-5/4}\), strictly smaller than \(T^{12}\) when \(D\ge T^{14/5+\delta}\) for a fixed \(\delta>0\). This is a Fourier-sector bound, not a count of tuples in that sector.

The zero mode in the primitive case \(g=1\) is \(O(BH/A)\) after summing the fixed \(a,s\) pairs. More generally \(g\le G\) contributes at most \(\ll_\varepsilon X^\varepsilon BHG/A\): for fixed \(a,s\), the zero term is at most \(O(B(H/g)/L)\); use \(a_0\ge a/g\) and the count \(O(AC/g^2)\) for the pairs. Actual tuples with \(g>G\) are bounded by \(\ll_\varepsilon X^\varepsilon MC/G\) by fixing \(a,k,s\) and counting divisors \(h\mid ts+a\). These statements give further pruning but no control of the generic \(d<D\) frequencies.

## Direct spacing criterion (open)

In the primitive case \(L=a^2 s\), for each \(a,s\) define \(F(b)=(s+a)\overline{Q(b)}\bmod L\) on the permitted \(b\)-interval and unit mask. Since \(L\gg H\), every actual \(b\) corresponds to at most one \(h\) in its allowed interval. Let \(E_{a,s}\) count pairs of permitted \(b,b'\) with cyclic residue difference \(|F(b)-F(b')|_L\ll H\). Every pair from actual admissible \(b\)'s satisfies this condition, so Cauchy yields \(N^2\ll AC\sum_{a,s}E_{a,s}\). In particular an averaged bound \(\sum E_{a,s}\ll T^{15-\delta+\varepsilon}\) would give strict saving in the primitive critical box. This is an **unproved** sufficient condition. The exact pair congruence for \(d_0=F(b)-F(b')\) is
\[
d_0 Q(b)Q(b')\equiv (s+a)(b'-b)(s-b-b')\pmod{L}.
\]
It incorporates the missing high-digit constraint; neither this identity nor the lower-conductor pruning proves the required generic spacing estimate.
