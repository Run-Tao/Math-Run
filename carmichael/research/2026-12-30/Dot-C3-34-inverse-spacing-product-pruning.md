# Dot-C3-34 — Inverse-spacing product pruning and the congruence multiplicity

2026-12-30. Independently checked exceptional-sector bounds for the critical neighborhood. No new global counting exponent.

## 1. Exact inverse spacing

For fixed \(a,s=b+c\), put \(q_0=a^2s\), \(Q(b)=(a+b)s-b^2\). Restrict to \((Q(b),q_0)=1\), which holds for actual pairwise-coprime triples. Define
\[
f(b)=(s+a)\overline{Q(b)}\pmod{q_0}.
\]
The original equation gives \(h\equiv f(b)\pmod{q_0}\). If \(H\ll q_0\), each \(b\) permits at most one such \(h\) in a suitably short interval, up to fixed dyadic constants, and then \(k=(hQ-s-a)/(a^2s)\) is determined. For each \(a\asymp A,s\asymp C\) let \(V(a,s)\) count ordered pairs of admissible \(b_1,b_2\asymp B\) whose centered residue difference \(e=f(b_1)-f(b_2)\bmod q_0\) has \(|e|\ll H\). The fixed-\((a,s)\) actual solution count squared is bounded by this energy, after enlarging the constant in the \(H\)-window. By Cauchy--Schwarz, \(N\ll (AC\sum V)^{1/2}\). At \(X=T^{169}\), \(\sum V\ll T^{71-\delta}\) would give a strict gain below \(T^{58}\), if uniform in a neighborhood.

## 2. A joint product sector

Assume \(C\gg B\), \(B^2\gg A\) with strict power margins, and \((a,s)\le G_0\) with \(G_0^3 B=o(A^2)\). Write \(d=b_2-b_1\).

If \(d=0\) then \(e=0\); this diagonal costs \(O(ABC)\) globally. If \(e=0,d\ne0\), subtract inverse congruences to get
\[
\frac{a^2s}{(a^2s,s+a)}\mid Q(b_2)-Q(b_1)=d(s-b_1-b_2).
\]
Since \((a^2s,s+a)\le (a,s)^3\), the modulus is much larger than the absolute value \(O(BC)\) of this nonzero difference, a contradiction. The gcd inequality follows by writing \(a=g a', s=g s'\) with \((a',s')=1\); \(a',s'\) are both coprime to \(s'+a'\).

For \(e,d\ne0\), reducing modulo \(s\) gives
\[
s\mid e b_1^2b_2^2+a(b_2^2-b_1^2).
\]
The dividend is nonzero, since its first term has magnitude \(\gg B^4\) and the second is \(O(AB^2)\). Fix \(a,b_1,e,d\); the integer \(b_2=b_1+d\) is fixed and the displayed nonzero dividend has polynomial height. There are at most \(X^\varepsilon\) possibilities for \(s\). The number of signed nonzero \((e,d)\) with \(|ed|\le L\) is \(O(L\log(2L))\). Thus
\[
\boxed{\sum_{a,s} V_{\rm off}(a,s; |ed|\le L) \ll_\varepsilon X^\varepsilon ABL.}
\]
This is a bound for the whole indicated inverse graph, not just actual tuples.

At the critical scale \(A=T^{18},B=T^{25},C=T^{27},H=T^{26}\), one can take \(G_0=T^3\), since \(G_0^3 B=T^{34}<A^2=T^{36}\). The actual sector with \((a,s)>T^3\) costs only \(X^\varepsilon MC/T^3\) (up to an \(X^\varepsilon M\) term), by summing divisor-many \(h\) for fixed \(a,k,s\) and the divisors of \(a\). The diagonal scale is \(T^{70}\); \(ABL=T^{43}L<T^{71}\) by a fixed power when \(L<T^{28-\delta}\). The complementary large-product spacing energy is still open.

## 3. Stronger gcd control for lifting k

For the original candidate equation \(hQ=(1+ka^2)s+a\), set \(g_*=(h,a^2s)\). It divides \(s+a\) and \(a^2s\), hence \(a^3\). For fixed \(a,k\), enumerate divisors \(g_*>R\) of \(a^3\); there are \(O_\varepsilon(X^\varepsilon)\) choices, each requiring \(s\equiv-a\bmod g_*\). Each fixed \(a,k,s\) gives divisor-many \(h\). This proves
\[
\boxed{\#\{g_*>R\}\ll_\varepsilon X^\varepsilon M(1+C/R).}
\]
This applies also to the relaxed candidates and does not require \((a,s)=1\).

In the remaining sector \(g_*\le R\), fixing \(a,s,h\) gives at most \(O(1+KR/H)\) choices of \(k\): the linear congruence \(a^2s\,k\equiv-(s+a)\bmod h\) is either insoluble or fixes \(k\bmod(h/g_*)\). At the critical box take \(R=T^4\); then \(KR/H=T^{-7}\). This permits translating suitable bounds for the raw \((a,s,h)\) tuples into bounds for actual \(k\)-lifts without a spurious factor \(K\).

## 4. Thickened projective lines

The fixed-\(k,\Delta\) positive-anchor line resultant in [C3-30](Dot-C3-30-projective-height-collision-pruning.md) works on any nonempty integer parallel line. For each nonzero primitive integer direction \((u,v)\) of height at most \(D_0\), the condition
\[
|u(s'-s)-v(a'-a)|\le L
\]
allows \(O(1+L)\) distinct parallel lines for the partner \((a',s')\). Fix \(k',\Delta\) and each line; if it has a candidate, choose a positive anchor and invoke the divisor bound. Each line has \(O_\varepsilon(X^\varepsilon)\) candidates. Summing over \(k'\), directions and the first candidates gives the cross-parameter energy bound \(X^\varepsilon MC K D_0^2(1+L)\), strictly below \(T^{89}\) when \(D_0^2(1+L)<T^{14-\delta}\). For the same-\(k\) energy one omits \(K\), giving the corresponding strict saving below \(T^{74}\). This is a union bound over the thickened low-height directions, not a claim that generic pairs belong to these strips.

**Status:** all four elementary reductions and local bounds independently reviewed. The unproved generic spacing/energy estimate is essential; no new global exponent or external peer review asserted.
