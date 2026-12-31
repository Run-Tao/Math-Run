# Small raw and reduced residuals in the signed mixed reciprocal return

Internal proof appendix, 31 December 2026. The two integer residuals below are different. These are restricted-sector estimates; neither controls the generic near-Korselt residual.

Let \(a\asymp A\le b\asymp B\le c\asymp C\) denote dyadic scales (constant-factor ordering suffices), with \(B\asymp C\), \(k\asymp K\), \(n'\asymp kA\). Put
\[
 P=abc,\quad Q=ab+bc+ca,\quad S=a+b+c,\quad
 G_0=\gcd(P,Q),\quad P/Q=p/q
\]
in lowest terms. Write
\[
 E=kP-n'Q,\qquad r=kp-n'q,\qquad E=G_0r.
\]
The corrected near-Korselt residual is \(E-S\), not \(E\) or \(r\). All parameters have polynomial height in \(X\). Counts below weight each tuple by \(1/k\), as in the reviewed joint stationary expansion.

## 1. Divisor identity for fixed raw residual

Fix any pair \(a,b\), the parameter \(k\), and \(E\). Set \(d=kab-n'(a+b)\). The equation \(kP-n'Q=E\) gives
\[
 dc=n'ab+E,\qquad
 dQ=k a^2b^2+E(a+b). \tag{1}
\]
If the integer on the right of (1) is nonzero, its divisor-many possible signed values of \(d\) determine \(n'\) and \(c\), hence give \(O(X^\varepsilon)\) tuples. The formulas are symmetric in which pair is fixed.

For \(|E|\le L\ll B\), the right side is positive: \(k a^2b^2\) dominates \(|E|(a+b)\) in the endpoint boxes. More generally, for \(|E|\ll B\) this nonvanishing holds for every pair when \(kA^2B^2\gg B^2\), as is certainly true on the adjacent ray. Summing over \(a,b\), \(E\), and \(k\) with weight \(1/k\), one gets
\[
 M_{|E|\le L}\ll_\varepsilon X^\varepsilon (1+L)AB. \tag{2}
\]
The exact homogeneous case \(E=0\) is included. This is an even shorter proof of the exact weighted bound on balanced \(B,C\) than the reduced-denominator moment; the latter is a separate structural theorem.

On the joint stationary support, with \(w=n'/k\), the exact carrier identity is
\[
 \Delta'=(1+1/(kbc\phi_0))\Delta_0-S/(kwP),\qquad
 \Delta_0=1/w-Q/P=E/(kwP).
\]
For \(|E|\le c_1 B\) with sufficiently small fixed \(c_1>0\), since \(S\asymp B\) and \(\phi_0\) is bounded below, it follows that
\[
 |\Delta'|\asymp 1/(kA^2B).
\]
Thus \(H^2|\Delta'|\asymp J_0/B\) on the block \(j\asymp J_0\), \(N\asymp J_0K\), \(H=A\sqrt N\). The stationary radial integration bound and its dyadic endpoint summation are exactly as in the homogeneous appendix:
\[
 \sum_{b_0} b_0^2(1+b_0H^2|\Delta'|)^{-D}\ll_D(1+J_0/B)^{-2}.
\]
The joint stationary prefactor is \(N/J\asymp J_0K/J\). Applying (2), then summing dyadic \(J_0\le J\), bounds the signed contribution of the sector \(|E|\le L\le c_1B\) by
\[
 \ll_\varepsilon X^\varepsilon (1+L)KAB\min(1,B/J). \tag{3}
\]
On the adjacent ray \(X=T^{21}\), \(A=T^{3-\delta}, B\asymp C=T^3, K=T^{1+4\delta/3}, J=T^{3+\delta/2}\), this is
\[
 \ll_\varepsilon X^\varepsilon(1+L)T^{7-\delta/6}.
\]
In particular \(L\le T^{\delta/6-\eta}\) with \(0<\eta<\delta/6\) gives a strict bound. It is not a saving for a generic near-Korselt window of raw width comparable with \(B\).

For comparison, if the corrected residual \(e=E-S\) is fixed, the variant \(d'=kab-n'(a+b)-1\) gives
\[
 d'Q=k a^2b^2+(a+b)(a+b+e)-ab.
\]
The identical fixed-pair divisor count is available when this integer is nonzero, but the phase is not suppressed by \(J_0/B\) when \(E\) is near \(S\). Thus (3) must not be applied to a small corrected residual merely because \(e\) is small.

## 2. Divisibility of the reduction factor

For any fixed pair \(a,b\) one always has
\[
 G_0=\gcd(abc,ab+ac+bc)\mid (ab)^2. \tag{4}
\]
Indeed, at a prime let \(u,v,t\) be the valuations of \(a,b,c\). If \(t>u+v\), then \(v_p(Q)=u+v\), since \(ab\) has that valuation and the term \(c(a+b)\) has greater valuation. If \(t\le u+v\), then \(v_p(P)=u+v+t\le2(u+v)\). In either case \(v_p(G_0)\le2(u+v)\). This includes zero valuations and the prime two.

Consequently, for any fixed pair \(a,b\), and fixed \(k,r\), there are divisor-many possibilities for \(G_0\), each of which fixes \(E=rG_0\). Whenever (1) is nonzero, the remaining variables are again divisor-many. This is useful even if the raw residual has a larger size than the reduced residual.

The gcd decomposition of the reduced-denominator moment gives a second useful inequality. Write \(g=\gcd(a,b,c)\), primitive triple \(a',b',c'\), and \(x=\gcd(a',b'),y=\gcd(b',c'),z=\gcd(c',a')\), \(v=xyz\). As proved there,
\[
 \gcd(P',Q')\le v^2,\qquad G_0=g^2\gcd(gP',Q')\le g^3v^2.
\]
The actual three pairwise gcds are \(gx,gy,gz\). Their maximum \(G_\ast\) therefore satisfies
\[
 G_\ast^6\ge g^6 v^2\ge G_0,
 \quad\text{or}\quad G_\ast\ge G_0^{1/6}. \tag{5}
\]

## 3. Small reduced residual in the potentially resonant raw sector

Restrict now to
\[
 0<|r|\le L,\qquad c_2 B\le |E|\le C_2 B
\]
for positive fixed constants \(c_2,C_2\). This contains the potentially resonant raw sector \(E\asymp S\) of the joint stationary expansion. In the endpoint boxes (1) is nonzero for any choice of the fixed pair, since the term \(k\) times its squared product dominates the \(O(B^2)\) error term.

Since \(E=G_0r\), one has \(G_0\gg B/L\). There is a useful anisotropic refinement of (5). Keep the pair gcd labels \(x=\gcd(a',b'),y=\gcd(b',c'),z=\gcd(c',a')\) and \(v=xyz\) from Section 2's cited decomposition. Since \(G_0\le g^3 v^2\), one has
\[
 g v^{1/3}\ge g^{1/2}G_0^{1/6}\gg (B/L)^{1/6}.
\]
Thus at least one of the three pairs obeys
\[
 \min\left(\frac{AB}{gx},\frac{BC}{gy},\frac{AC}{gz}\right)
 \le \frac{(ABC)^{2/3}}{g v^{1/3}}
 \ll (ABC)^{2/3}(L/B)^{1/6}=:D_1.
\]
Here the minimum is bounded by the geometric mean. For the selected pair \(u\asymp U,v_1\asymp V\), its gcd is at least \(UV/(c D_1)\) for a fixed constant \(c\). The number of such pairs is \(O(D_1)\): sum the common gcd \(d\) with \(d\gg UV/D_1\) using the bound \(O(UV/d^2)\); if \(D_1\gg UV\), simply use the bound \(O(UV)\). Choose the exceptional pair in one of three ways. For each such pair, each \(k\), and each nonzero \(r\) with \(|r|\le L\), enumerate \(G_0\mid (u v_1)^2\) by (4), then use (1) to recover the third variable and \(n'\) in divisor-many ways. The triple choice of which pair to fix only overcounts. Thus
\[
 M_{\rm red,res}\ll_\varepsilon X^\varepsilon (ABC)^{2/3} L^{7/6} B^{-1/6}. \tag{6}
\]
The weighted \(k\)-sum costs \(O(1)\).

For this sector one does not need cancellation or defect suppression at all beyond the stationary expansion already proved. Bound the radial factor by \(b_0^2H\). These dyadic endpoint weights sum to a constant; the dyadic \(J_0\le J\) prefactors \(J_0K/J\) sum to \(O(K)\). Hence (6) contributes at most
\[
 \ll_\varepsilon X^\varepsilon K (ABC)^{2/3} L^{7/6} B^{-1/6}. \tag{7}
\]
On the adjacent ray, for \(L=T^\eta\), this is
\[
 \ll_\varepsilon X^\varepsilon T^{13/2+2\delta/3+7\eta/6}.
\]
It is a strict saving whenever \(\eta<3/7-4\delta/7\), for example \(\eta=2/5\) and \(0<\delta<1/20\). The exponent condition, not any particular numeric example, governs the saving.

## Scope

The raw-small sector (3) includes zero and nonzero raw \(E\) whose magnitude is small enough to be far from the correction \(S\). The reduced-small sector (7) includes nonzero \(r\) in the potentially resonant raw range \(|E|\asymp B\); it can be substantially wider in \(r\), because small reduced residual together with large raw residual forces a large pairwise gcd. They do not jointly cover all small reduced \(r\) if \(|E|\ll B\) but neither \(E\) nor \(r\) is small enough for (3), nor any generic large reduced residual. No endpoint or global claim is made.

Independent audit: PASS of raw and reduced residual arguments; the displayed anisotropic geometric-mean refinement follows from the same pair-gcd count and has been checked separately. External human peer review pending.