# Dot-C3-19 — A square-modulus hyperbola chart and a short-box obstruction

2026-12-30. Exact algebraic transformation and an independently audited application of Pascadi's short-box bound. No new global counting exponent is claimed.

## 1. An equivalent congruence in two variables

For positive pairwise coprime integers \(a,b,c\), use the full Korselt equation
\[
a+b+c+m(ab+ac+bc)=kabc.
\]
Fix \(a,b\) and write
\[
n=ab,\quad r=a+b,\quad e=nk-rm-1=h(a+b)-t,
\quad h=ak-m,\quad t=1+ka^2.
\]
The full equation is precisely \(ec=nm+r\), so \(e>0\) for positive \(m\). It implies
\[
e(n+rc)=r^2-n+kn^2.
\tag{1}
\]
Since \((n,r)=1\), define \(\alpha=n\bar r\bmod n^2\), \(\beta=r-\alpha\bmod n^2\).
Then \(\alpha^2\equiv0\bmod n^2\), \(\beta\) is a unit and (1) gives
\[
\boxed{e(c+\alpha)\equiv\beta\pmod{n^2}.}
\tag{2}
\]
Equivalently, for \(c\) coprime to \(n\), nilpotence of the shift gives
\[
e\equiv r\bar c-n\bar c^2-\alpha\bar c\pmod{n^2}.
\tag{3}
\]
The inverse expansion follows by multiplying \((r-\alpha)(\bar c-\alpha\bar c^2)\) and using \(r\alpha\equiv n\).

Conversely, a pair \(c,e\) satisfying (2) gives
\[
m=(ec-r)/n,\qquad
k=(e(n+rc)-r^2+n)/n^2,
\]
both integers. The identity \(e=nk-rm-1\) then follows, and consequently so does the full equation. Positivity of \(m,k,h\), the original size constraints, ordering, and primality of \(ma+1,mb+1,mc+1\) must still be imposed for actual Carmichael tuples. No primality property has been inferred from (2) alone.

The inverse reconstruction and nilpotent expansion were also checked in 16,099 finite coprime cases, as an arithmetic diagnostic rather than an asymptotic proof.

## 2. Exact obstruction to generic rational rescaling at the hard box

Use the difficult scale \(X=T^{35}\), \(A=T^4,\ B=C=T^5,\ M=T^7\) (dyadic comparability constants suppressed). Thus \(n\asymp T^9,\ r\asymp T^5,\ e\asymp E=nM/C\asymp T^{11}\).

Pascadi, *Large sieve inequalities for exceptional Maass forms and the greatest prime factor of \(n^2+1\)*, Forum of Mathematics, Pi (2026), [Lemma 4.4](https://doi.org/10.1017/fmp.2026.10025), gives the short-interval modular-hyperbola bound
\[
\ll_\varepsilon q^\varepsilon\left[
\frac{XY}{q}\min_{j\ge1}\big(j+(q/X)\|j\theta\|+(q/Y)\|j\phi\|\big)+(\lambda,q)\right]
\]
for \(xy\equiv\lambda\bmod q\) in intervals of lengths \(X,Y\ll q\) containing centers \(q\theta,q\phi\). The lemma permits composite moduli including squares. This notation uses \(X,Y\) only as interval lengths in the displayed lemma.

Apply it to (2) with modulus \(q=n^2\), intervals of lengths comparable to \(C,E\), extended to contain centers \(\alpha,0\), and \(\lambda=\beta\) a unit. Write \(j_0=\bar r\bmod n\) with \(\alpha/n^2=j_0/n\bmod1\). The rescaling factor is
\[
\mathcal T=\min_{j\ge1}\left(j+\frac{n^2}{C}\left\|\frac{jj_0}{n}\right\|\right).
\]
Taking \(j=r\) gives \(\mathcal T\ll r+n/C\asymp r\).
For \(j\ge r\) the first term is already at least \(r\). For \(0<j<r\), take the centered representative \(x\equiv jj_0\bmod n\). Then \(n\mid rx-j\) and \(rx-j\ne0\) because \(j\) is not a positive multiple of \(r\). Hence
\[
|x|\ge(n-j)/r,\qquad
\frac{n^2}{C}\|jj_0/n\|\ge\frac{n(n-r)}{Cr}\asymp T^8.
\]
It follows that \(\mathcal T\asymp r\). Moving the centers by the respective short interval lengths does not improve this order, by Pascadi's Lemma 4.2. This shows that optimizing the general lemma for this particular congruence gives a bound of order
\[
X^{o(1)}\left(CEr/n^2+1\right)
=X^{o(1)}K,\qquad K=M/A\asymp T^3,
\]
per fixed pair \(a,b\). Summing \(O(AB)\) pairs returns the old \(BM\) scale \(T^{12}\), above the target \(T^{35/3}\).

This is an obstruction to improving the exponent **solely by this generic rational-rescaling estimate**. It is not a lower bound on the actual solution count and it does not exclude gains from the special nilpotent shift, correlations across the varying pairs \((a,b)\), or other arithmetic information.

## 3. Status

The exact chart, converse, applicability of the cited lemma, and minimizer-scale argument were independently reviewed. The hard-box count remains unresolved. No new global exponent, conditional theorem about prime distribution, or external peer review is asserted.
