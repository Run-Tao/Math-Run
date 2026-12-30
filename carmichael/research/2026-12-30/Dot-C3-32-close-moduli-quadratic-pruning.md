# Dot-C3-32 — Close-moduli quadratic projection and arithmetic pruning

2026-12-30. Independently checked exact congruences and a power-saving deletion of an exceptional sector. The generic close-moduli estimate remains open.

## 1. Necessary joint congruences

Use the positive integer parameters of [C3-19](Dot-C3-19-square-modulus-hyperbola.md):
\[
a+b+c+m(ab+ac+bc)=kabc,\quad s=b+c,\quad h=ak-m,\quad t=1+a^2k,
\quad Q=bc+as=(a+b)s-b^2.
\]
Then \(hQ=ts+a\). In the primitive sector \((a,s)=1\), write \(R=s+a\). The moduli \(s,R\) are coprime and \(a\) is a unit in each. Reduction gives
\[
\boxed{hb^2\equiv-a\pmod s,\qquad h(a^2+ab+b^2)\equiv a^3k\pmod R.}
\]
These are equivalent to \(hQ-ts-a\equiv0\bmod sR\), not to the original integer equation. In particular \(h,b\) are units modulo \(s\).

More generally, reducing modulo \(s+\ell a\), for any fixed positive integer \(\ell\), gives the necessary congruence
\[
h(b^2+\ell ab+\ell a^2)\equiv \ell a^3k+(\ell-1)a\pmod{s+\ell a}.
\]
At \(\ell=4\) the left polynomial is the square \((b+2a)^2\). The different moduli are not automatically jointly independent.

## 2. An unconditional exceptional-sector bound

Suppose \((a,b)=1\), \(K\ll B\), and set
\[
g=(a^2+ab+b^2,R),\qquad a\asymp A,\ b\asymp B,\ k\asymp K.
\]
For **actual integer solutions of the full equation**, the number with \(g\ge D\) is
\[
\boxed{\ll_\varepsilon X^\varepsilon ABK/D, \qquad D\ge1.}
\]
Since \((a,a^2+ab+b^2)=(a,b^2)=1\), the second congruence implies \(g\mid k\) and \((g,a)=1\), so \(g\ll K\). This does not require \((a,s)=1\); the individual reductions remain valid in that sector. For fixed \(a,g\), the polynomial in \(b/a\bmod g\) is \(u^2+u+1\). At primes other than \(2,3\) its roots are simple (discriminant \(-3\)), giving at most two roots per prime power by Hensel lifting. There are no roots modulo 2. Modulo 3 the unique root is \(u\equiv1\); substituting \(b=a+3v\) gives \(a^2+ab+b^2=3a^2+9av+9v^2\), of 3-adic valuation exactly one, so no roots modulo 9. Thus there are \(O_\varepsilon(X^\varepsilon)\) roots modulo \(g\).

Consequently the number of \(b,k\) for fixed \(a,g\) is \(O_\varepsilon(X^\varepsilon (1+B/g)K/g)\). Since \(K\ll B\) and \(g\ll K\), the \(1\) is absorbed by \(B/g\). For fixed \(a,b,k\), write \(n=ab,r=a+b,e=nk-rm-1>0\). As in C3-19,
\[
e(n+rc)=r^2-n+kn^2>0.
\]
The integer on the right is polynomially bounded in \(X\); each positive divisor \(e\) fixes both \(m\) and \(c\). Hence there are \(O_\varepsilon(X^\varepsilon)\) actual completions. Summing over \(a\) and \(D\le g\ll K\), and absorbing the several divisor losses in \(\varepsilon\), yields the bound since \(\sum_{g\ge D}g^{-2}\ll D^{-1}\).

Without \(K\ll B\) the same proof gives the extra \(O_\varepsilon(X^\varepsilon AK)\) term after absorbing a logarithm; without \((a,b)=1\) the invertibility step also requires modification. The completion argument does not apply to arbitrary triples satisfying just the relaxed two congruences.

## 3. Critical box and the remaining bridge

At the C3-14 critical scale \(X=T^{169}\),
\[
A=T^{18},\ B=T^{25},\ C=T^{27},\ H=T^{26},\ K=T^{15}.
\]
The exceptional-sector bound is \(T^{58+\varepsilon}/D\) (renormalizing \(\varepsilon\)), so any fixed power threshold \(D=T^\delta\) is strictly below the existing counting scale. In the remaining primitive sector the quadratic coefficient shares only a small common divisor with \(R\).

For fixed \(a,s\), the two moduli are comparable to \(C\). Each variable interval is shorter than its modulus but longer than \(C^{1/2}\) at the critical box. The *heuristic* uniform-density volume of the relaxed system is \(BHK/(sR)\asymp T^{12}\) per \((a,s)\), or \(T^{57}\) in total. This is below \(T^{58}\); it is not an established asymptotic or upper bound. To obtain a genuine improvement, it would suffice to prove a power-saving upper estimate for the jointly constrained count in a neighborhood of this box (plus handle excluded sectors), not merely separate estimates for each modulus. The generic signed, anchored cross-modulus discrepancy is the unresolved part.

## 4. Exact multi-shift compatibility

Put \(e=h(a+b)-t\) and \(E=hb^2+a-es\). The left-minus-right residual in the general shifted congruence is \(E+e(s+\ell a)\). Consequently each shifted congruence tests the **same integer** \(E\) modulo \(s+\ell a\). In particular, \(E=0\) is equivalent to the full integer equation \(hQ=ts+a\).

For \(d=(a,s)\), writing \(s=ds',a=da'\) shows that \((s'+ia',s'+ja')\mid |i-j|\) for distinct fixed shifts \(i,j\). Three shifts \(\ell=0,1,4\) therefore have least common multiple \(\gg C^3/d^2\). In the critical box, impose the true scale \(|e|\ll ABM/C\asymp T^{49}\); then \(|E|\ll HB^2+|e|C\ll T^{76}\). If \(d\le T^{2+\eta}\) with fixed \(0<\eta<1/2\), the least common multiple is \(\gg T^{77-2\eta}\), exceeding \(|E|\) for sufficiently large \(T\). Hence the three simultaneous shifted congruences recover the integer equation exactly in this domain. Without the thin \(e\) restriction, \(|E|\ll T^{78}\) and four fixed distinct shifts, with least common multiple \(\gg C^4/d^3\), suffice under the same bound on \(d\). These strict exponent comparisons persist in a sufficiently small neighborhood of the critical box.

This exact reconstruction does not imply that the corresponding congruences have independent densities or that they provide additional independent square tests. The count in the joint short intervals still needs a new estimate; recovering the equation also retains the positivity, coprimality, and primality requirements for Carmichael numbers.

**Status:** exact algebra and the exceptional-sector deletion independently reviewed. No numerical heuristic is used as a proof, no stronger global exponent is claimed, and external peer review remains pending.
