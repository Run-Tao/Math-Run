# A Dirichlet-coordinate local square-sieve criterion at the \(12/35\) boundary

30 December 2026 — research note; conditional reduction, not a proof of a smaller exponent.

## 1. Scale and relaxed candidates

Put \(X=T^{35}\) and consider the critical scales
\[
 A=T^4,\quad B=C=T^5,\quad M=T^7,\quad H=T^6,\quad K=T^3.
\]
The argument is stated at these scales, with fixed absolute factors in every interval. To use it for a global improvement, one must prove the corresponding estimates uniformly in a neighborhood of this box and control all other boxes at the proposed target exponent.

Use the full Korselt parameters
\[
 s=b+c,\quad q=bc,\quad h=ak-m,\quad t=1+a^2k,
 \qquad h(q+as)=ts+a.
\]
Let \(\mathcal W\) consist of integer tuples \((a,k,h,s)\) in the indicated ranges \(a\asymp A,\ 1\le k\ll K,\ h\asymp H,\ s\asymp C\), with \(h\mid(ts+a)\), and such that
\[
 q=(ts+a)/h-as>0,\qquad q\asymp BC,\qquad m=ak-h\asymp M,\qquad (a,q)=(s,q)=1.
\]
This set contains every actual tuple. The relaxed integer \(q\) is *not* assumed to have integer roots \(b,c\); nevertheless the inversions below exist by the stated coprimalities. The positive divisor \(h\) is recovered from \(ts+a\), so fixing \(a,k,s\) gives
\[
 |\mathcal W|\ll_\varepsilon X^\varepsilon AKC
 \asymp X^\varepsilon T^{12}.
\]
This raw estimate is already known. It is not itself an improvement.

## 2. Dirichlet coordinates and multiplicity

For a member of \(\mathcal W\), take \(u=\bar s\) represented in \([1,q)\) and put
\[
 P_0=\frac{su-1}{q},\qquad j=\frac{a(m+u)+1}{q}.
\]
Both are integers. Indeed \(hq=(am+1)s+a\) gives \(m\equiv-\bar a-\bar s\bmod q\). The defining equations give \((P_0,s)=(j,a)=1\).

Set \(V=T^{3/2}\). For every reduced approximation \(v/d\) with
\[
 1\le d\le V,\qquad |du-vq|\le q/V,\qquad (v,d)=1,
\]
adjoin one marked copy of the candidate. Dirichlet's principle gives at least one such approximation (with a harmless adjustment of floor conventions). This prescription does not select a unique canonical approximation.

There are \(O(1+\log T)\) admissible reduced approximations per member of \(\mathcal W\): for \(d\asymp D_0\le V\), the fractions lie in an interval of length \(O((D_0V)^{-1})\), with distinct fractions separated by \(\gg D_0^{-2}\). Thus there are \(O(1)\) in each dyadic denominator interval. In particular the marked set \(\mathcal W^\#\) has
\[
 |\mathcal W^\#|\ll_\varepsilon X^\varepsilon T^{12}.
\]
The stronger bounded multiplicity also follows from the normalized approximation lattice of covolume one and primitivity, but is not needed.

Define
\[
 r=dP_0-vs,\qquad D=dj-va,\qquad
 j_0=\frac{qr+d}{s}=du-vq,\qquad x=j_0+ar.
\]
Then
\[
 0<|r|\ll T^{7/2},\qquad 0<|D|\ll T^{5/2},
 \qquad |x|\ll T^{17/2}.
\]
The bounds follow from
\[
 r=\frac{s(du-vq)-d}{q},\qquad
 D=\frac{a(dm+du-vq)+d}{q}.
\]
The non-vanishing follows from the reduced denominators \(s\) and \(a\) of \(P_0/s\) and \(j/a\), respectively: both exceed \(V\) for sufficiently large \(T\), so neither equals \(v/d\). The signs of \(r\) and \(D\) are unrestricted.

Direct substitution gives two exact identities:
\[
 dh=sD-ar,\qquad h x=D+r+a^2r k.
\tag{1}
\]
Consequently every marked candidate belongs to a chart indexed by \(I=(a,d,r,D)\). The number of possible indices is
\[
 O(T^{4+3/2+7/2+5/2})=O(T^{23/2}).
\]

## 3. Exact recovery and square test

In a chart retain the image of the marked relaxed candidates, rather than an unrestricted pair of hyperbola congruences. The data \((I,h,x)\) recover the old parameters by
\[
 s=\frac{dh+ar}{D},\qquad
 q=\frac{s(x-ar)-d}{r},\qquad
 k=\frac{hx-D-r}{a^2r},\qquad m=ak-h.
\tag{2}
\]
Recover \(u,P_0,j\) as before and then \(v=(dP_0-r)/s\). Thus the marked set is in bijection with its image under the chart map. Conversely impose (2), the original \(\mathcal W\) conditions, and that this recovered \(v\) is an integer satisfying the same reduced approximation conditions. Then \(du-vq=x-ar\), and \(Dq=d+a(dm+x-ar)\) follows from (1) and the recovered full congruence, giving \(D=dj-va\). This reconstructs the marked candidate. In particular the original full congruence is not lost: (1) and (2) imply
\[
 h(q+as)=\frac{h(sx-d)}r
 =\frac{s(D+r+a^2rk)-dh}r=(1+a^2k)s+a.
\]
For generic coprime parameters the chart may be viewed as a shifted modular hyperbola, with
\[
 dh\equiv-ar\pmod{|D|},\qquad hx\equiv D+r\pmod{a^2|r|}.
\]
These congruences by themselves are not claimed to describe the retained image.

Put \(\Delta=s^2-4q\) and use the exact integral polynomial
\[
 G_I(h,x)=r^2(dh+ar)^2-4rD(dh+ar)(x-ar)+4rdD^2
          =(rD)^2\Delta .
\tag{3}
\]
Every actual solution has \(\Delta=(c-b)^2>0\), hence \(G_I(h,x)\) is a positive nonzero square. This holds for every admissible approximation of that solution. Conversely the counting argument needs only this necessary square condition; it need not identify every spurious square candidate. All negative and zero values of \(G_I\) are retained inside the character moment below.

## 4. A parameterized sufficient estimate

Fix an integer \(n>105\) and set
\[
 f_n=\frac16+\frac{35}{n},\qquad p_n=\frac13-\frac{35}{n}>0 .
\]
Let \(P=T^p\), where \(p_n\le p\le4\) is any fixed exponent, and let \(\mathcal L\) be the odd primes in \([P,2P]\). For \(\ell\ne\ell'\) write \(\chi_{\ell\ell'}\) for the product of their quadratic characters, taking value zero at nonunits. Define
\[
 \mathcal S(P)=\frac{1}{|\mathcal L|^2}
 \sum_{\substack{\ell,\ell'\in\mathcal L\\\ell\ne\ell'}}
 \left|\sum_{I}\ \sum_{(h,x)\in\mathcal W^\#_I}
 \chi_{\ell\ell'}(G_I(h,x))\right|.
\tag{4}
\]
The following is a sufficient **unproved** local hypothesis:
\[
 \boxed{\quad
  \mathcal S(P)\ll_\varepsilon X^\varepsilon T^{23/2+f_n}.
 \quad}
\tag{H_n}
\]
A stronger hypothesis would take absolute values separately in each chart before summation. Since there are \(O(T^{23/2})\) charts, this can be understood as an average chart-character estimate of size \(T^{f_n}\) (with the normalization in (4)), not as a pointwise assertion for every chart.

Every positive nonzero square \(G_I\) has size \(X^{O(1)}\), so only \(O(\log X/\log P)\) probes divide it. The standard square-sieve argument, applied to the full marked set, consequently gives
\[
 N\ll_\varepsilon X^\varepsilon
 \left(\frac{|\mathcal W^\#|}{P}+\mathcal S(P)\right).
\]
Indeed at a nonzero square the sum of the single-prime quadratic characters is comparable to \(|\mathcal L|\); on other candidates its square is still nonnegative, and the diagonal is bounded by the raw marked count times the number of probes. No positivity truncation is made in the off-diagonal sum. Since \(p\ge p_n\),
\[
 \frac{|\mathcal W^\#|}{P}\ll_\varepsilon
 X^\varepsilon T^{12-p_n}
 =X^\varepsilon T^{35/3+35/n}.
\]
Hypothesis \((H_n)\) bounds the other term by the same quantity. Thus it would imply the local estimate \(N\ll_\varepsilon X^{1/3+1/n+\varepsilon}\). For \(n\le105\), the already established working candidate \(12/35=1/3+1/105\) is at least as strong as the proposed exponent.

One may state a flexible uniform sufficient condition \(\mathcal S(P)\ll_\varepsilon X^\varepsilon T^{12}P^{-\eta}\) with \(\eta p\ge p_n\). At \(p=4\) this requires \(\eta\ge1/12-35/(4n)\); a larger probe range also makes the analytic correlation estimate more demanding.

## 5. What remains

In generic coprime charts with \(|D|\asymp T^{5/2}\), \(h\) lies in one arithmetic progression of modulus \(|D|\) and the second congruence above is modulo \(a^2|r|\). The resulting rectangle has expected raw hyperbola density
\[
 \frac{(H/|D|)(|r|B)}{a^2|r|}=\frac{K}{|D|}\asymp T^{1/2}.
\]
This is a scale calculation, not an established point count; in particular it does not prove a saving below \(12/35\). The actual square condition (3) is the remaining source of possible cancellation. At \(n\to\infty\), the target average chart exponent in \((H_n)\) tends to \(1/6\), strictly smaller than the raw heuristic \(1/2\).

Changing the reduced approximation only multiplies \(\Delta\) by the square \((rD)^2\) in (3), so the associated quadratic signs are not independent. The use of all approximations preserves the raw mass up to a harmless factor and supplies a different coordinate system; it does not itself prove any new cancellation. Establishing \((H_n)\), or another genuinely power-saving estimate for actual squares, remains the arithmetic problem. No \(n>105\) bound or endpoint \(1/3\) is proved here.


## 6. Alternative local condition: discriminant collision energy

The same \(n\)-dependent target admits a simpler formulation without the auxiliary Dirichlet coordinates. Retain just the members of \(\mathcal W\) with \(\Delta=s^2-4q>0\), and let \(w(D)\) count those with \(\Delta=D\). Here \(D\) denotes the positive discriminant, not the Dirichlet coordinate of Section 2.

For fixed \(a,k,D\), put \(P(s)=s^2+4as-D=4Q>0\). We have \(P(s)\mid 4(ts+a)\). The nonzero integer \(16t^2 P(-a/t)\) is divisible by \(P(s)\), by polynomial substitution using \(4ts\equiv-4a\bmod P(s)\). It cannot vanish because \(t>1,D>0\) and
\[
 P(-a/t)=a^2/t^2-4a^2/t-D<0.
\]
Thus divisor-many \(s\) are possible, each determining \(h\). It follows that \(w(D)\ll_\varepsilon X^\varepsilon AK\ll X^\varepsilon M\). Since the raw count is \(\ll_\varepsilon X^\varepsilon MC\),
\[
 \sum_{D>0}w(D)^2\ll_\varepsilon X^\varepsilon M^2C
 \asymp X^\varepsilon T^{19}.
\tag{5}
\]
Every actual discriminant is a positive square, and \(D\le s^2\ll C^2\). Consequently
\[
 N\le\sum_{v\ge1}w(v^2)
 \ll \left(C\sum_{D>0}w(D)^2\right)^{1/2}.
\tag{6}
\]

For a fixed \(n>105\), an alternative sufficient **unproved** local condition is
\[
 \boxed{\quad
 \sum_{D>0}w(D)^2\ll_\varepsilon X^\varepsilon
 \frac{M^2C}{A^{\nu_n}},\qquad
 \nu_n=\frac16-\frac{35}{2n}>0.
 \quad}
\tag{E_n}
\]
At the boundary scales (6) then gives
\[
 N\ll_\varepsilon X^\varepsilon T^{12-2\nu_n}
             =X^{1/3+1/n+\varepsilon}.
\]
The target collision saving is zero at \(n=105\) and tends to \(1/6\) as \(n\) grows. The earlier \(58/169\) critical-box calculation had a different threshold (\(\nu>2/9\) for that box); the lower requirement here comes from the new boundary scales, not from a proved improvement in generic collision control.

For comparison, two exact diagonal sectors can be counted much more strongly. The preceding fixed-\((a,k,D)\) divisor bound gives \(w_a(D)\ll_\varepsilon X^\varepsilon K\). For fixed \(s,k,D\) the integer \(q=(s^2-D)/4>0\) is determined, and \(Q=q+as\) divides the positive integer \(kq^2+s^2-q\): multiply \(hQ=ts+a\) by \(s\), and reduce using \(as\equiv-q\bmod Q\). A divisor \(Q\) recovers \(a,h\), so \(w_s(D)\ll_\varepsilon X^\varepsilon K\) as well. Consequently either same-\(a\) or same-\(s\) ordered collision energy is bounded by
\[
 \ll_\varepsilon X^\varepsilon K\sum_D w(D)
 \ll_\varepsilon X^\varepsilon M^2C/A
 \asymp X^\varepsilon T^{15}.
\]
These diagonal results do not bound collisions with both \(a\) and \(s\) different; that generic energy is the missing estimate in \((E_n)\). Conditions \((E_n)\) and \((H_n)\) are alternative sufficient statements, not proved equivalent estimates and not established improvements. Like the Dirichlet-coordinate criterion, this argument is only local until uniformity and the remaining exponent regions have been controlled.


**Internal review:** exact reconstruction, approximation multiplicity, all sign/zero cases, and the local exponent comparisons have been independently checked. This is a local conditional criterion; see [C3-40](Dot-C3-40-wing-parametric-extended-transfer.md) for a separate global conditional transfer.
