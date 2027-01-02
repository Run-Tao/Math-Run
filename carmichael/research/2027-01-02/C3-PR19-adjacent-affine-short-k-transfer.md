# Symbolic affine improvement of the adjacent short-multiplier window

Independently reviewed refinement of the independently reviewed adjacent extension of PR19 Note 38. Use the exact same graph, genuine masks, height inequalities, exceptions, and dense-fibre transfer in the adjacent proof; only vary the two surface parameters as explained below. This improves the *separation rule*, not the candidate global exponent.

On \(A=T^{3-\delta},B=C=T^3,M=T^{4+\delta/3},0\le\delta\le1/10\), we can choose
\[
 \kappa=\frac{11}{20}+\frac35\delta,\qquad \theta=\frac7{10}
\]
instead of the earlier \(\kappa=1/2,\theta=4/5\). Retain curve shape \(p_*=7/4\), shortest-vector exception \(\Delta=1/5\), extra top-column exception \(\eta_0=1/5\), bounded-degree cut 27.

The genuine total mass is \(T^{7+\delta/3+o(1)}\); hence a sufficient surface-budget condition for strict near-*pair* exponent \(<8\) is \(R_s<1/2-\delta/6\) (with the curve maximum no greater than \(R_s\)). Write \(z=3\theta+1>1\). Using \(u=3-\delta,J=7+4\delta/3,D_0=12,K=1+4\delta/3\), set \(c_x=(\theta^2+\theta+1/3)/2,\ c_D=\theta/2+1/6\). The condition on
\[
 R_s=[c_x u+(c_D+1/6)J-c_D(D_0+K-\kappa)]/(c_x+c_D)
\]
is exactly
\[
 \boxed{\ \kappa<
 \frac{34-5z-47/z}{6}+\delta\,\frac{5z+2-19/z}{18}\ .\ } \tag{1}
\]
Optimizing this surface budget over \(z\) gives the supremum
\[
 \frac{51+\delta-\sqrt{(15-5\delta)(141+19\delta)}}9
\]
at \(z=\sqrt{(141+19\delta)/(15-5\delta)}\). This is the surface-only threshold under the pair-budget condition, not an assertion that curve types or other analytic routes impose no further limitations. Our fixed \(z=31/10\) and affine \(\kappa\) lie strictly below (1) for all \(\delta\) in the range.

Direct rational substitution gives
\[
 R_s=\frac{763}{1534}-\frac{413}{2301}\delta
 <\frac12-\frac{\delta}{6}.
\]
It is \(>1/4\) throughout the line. The new exact finite certificate again tests 12,025 partial-degree types, choosing ONE height lower bound simultaneously at both parameter endpoints; height minima are handled by convex maxima as before. With \(\kappa(0)=.55,\kappa(.1)=.61\), its maximum is \(157/810<1/4\), type \((i,j,r,f)=(2,2,1,1)\); the degree tail is at most \(1/9\). Thus the good block bound is \(T^{2R_s+\epsilon}\).

The first exceptional lattice count per center remains \(T^{6-2\Delta}=T^{28/5}\), since \(\rho=(3+\kappa)/2\) gives \(3+2\rho-2\Delta-\kappa=6-2\Delta\) identically. Its nonzero-vector \(v\) exponent \(\rho-\Delta-\kappa=(3-\kappa)/2-\Delta>0\) remains \(<6\), so the previous nonzero divisor test is unchanged. The second exception costs at most \(T^{3+3\kappa+3\eta_0}\le T^{543/100}<T^{28/5}\); its largest coefficient exponent \(2\kappa+\eta_0\le71/50<6\) still rules out the rational root of denominator \(b^2\). The total exceptional vertex mass exponent after summing centers is at most \(28/5+K\le101/15<7\), and its pair/triple analogues add \(\kappa,2\kappa\le .61,1.22\), remaining \(<8,<9\).

Consequently genuine near pairs and diameter-near triples at cutoff \(T^{11/20+3\delta/5}\) have exponents at most \(7+\delta/3+2R_s<8\) and \(7+\delta/3+4R_s<9\), with uniform strict margins. The dense-fibre transfer from [the preceding fixed-window proof](C3-PR19-adjacent-short-k-transfer.md) applies identically (all good blocks have exponent \(<1\)). The remaining true separated moment is open. No external peer review or new global exponent is claimed.


Independent algebraic review and separate exact finite reruns passed all 12,025 types and both endpoints. The result remains a conditional analytical transfer to the stated boxes using the inherited determinant inputs; no global count or far-moment bound follows.

## Elementary comparison (added after independent review)
The determinant transfer above is valid within its stated inherited inputs, but it is **redundant as a near-k pruning estimate on this adjacent line**. Fixing actual `(b,c,k)`, the exact relation `Q=q+s a | Dk+E` gives divisor-many `a` (and unique `m`). Hence a multiplier-window of width `T^κ` contains `O_ε(T^{κ+ε})` true rows, which is stronger than the displayed determinant block bound for the selected κ. Multiplying by the elementary total mass `T^{7+δ/3+ε}` gives the near-pair exponent `7+δ/3+κ` and diameter-triple exponent `7+δ/3+2κ`. In particular any fixed κ<1−δ/3 is admissible uniformly with a positive margin for both bounds; dense-fibre removal alone can use κ<1 subject to the other edge thresholds. The symbolic determinant width calculation is retained as a method comparison, not a stronger actual pruning result or independent global advance.
