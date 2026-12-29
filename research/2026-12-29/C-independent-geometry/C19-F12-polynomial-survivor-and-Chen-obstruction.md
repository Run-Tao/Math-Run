# C19. Exact polynomial-survivor and Chen tracer test of the F12 angular countermodel

**Result type:** certified obstruction and a quantitative target for *one specific* hypothetical angular countermodel, not a sign bound for actual primes. Use F12, \`F-independent-audit/F12-three-to-two-no-prime-angular-trade.md\` (88112e267af369dafc3723eff0ab4d8fcbda9f1a). In the ordered simplex \(\mu_k=dx_1\cdots dx_{k-1}/\prod x_i\), the F12 packet deletes two prime atoms of weight one per unit packet and one triple \(x_1+x_2+x_3=1,\ x_i\le A=.476\); it creates the three pairs \((x_i,1-x_i)\). The packet measure is \(h\,1_Bd\mu_3\), \(B=\{\max x_i\le A\},\ h=1/(2\mu_3(B))\), so the integrated mass of packets is \(1/2\), deleting the full unit prime atom. The conclusions below refer to this precise weighting.

### 1. All conventional untagged polynomial-rough survivors in the useful lower-sieve range are invisible
For a threshold \(0\le\gamma<1/2\), let the rough observable require every coordinate \(>\gamma\). Put \(c_\gamma(x)=\#\{i:x_i>\gamma\}\). All partner coordinates \(1-x_i\ge .524\) exceed γ. Thus the packet changes the total unsigned survivor by
\[
 \Delta U_\gamma=c_\gamma-1_{\{c_\gamma=3\}}-2.
\]
As every two triple coordinates sum to ≥.524, if \(\gamma<.262\) then at most one coordinate may fail the cutoff. At equality the only issue is a zero-measure boundary pair \((.262,.262)\) with third coordinate .476. Consequently **every integrated cutoff \(\gamma\le.262\)** is exactly invariant. This strictly includes \(\gamma<1/4\), where the level-1/2 linear sieve for the true prime sample yields a positive generic rough lower bound (\(s=(1/2-o(1))/\gamma>2\)). For \(.262<\gamma<1/2\) the change is nonpositive, so a valid positive upper bound cannot be broken by this change alone. No extrapolation of a generic lower sieve into \(s<2\) is legitimate.

For the rough *Chen* observable retaining only rank one or two, the change is instead \(\Delta C_\gamma=c_\gamma-2\). On the same range this equals \(1_{\{c_\gamma=3\}}\ge0\) almost everywhere. Thus a genuine **lower** bound counting \(p+\text{prime-or-semiprime}\) pairs whose complement factors exceed \(N^{1/8}\) does not separate F12 from the base law: the modified value increases rather than decreases. The same is true for any nonnegative combination of these cutoff Chen lower bounds up to .262. This comparison does not claim that any fixed finite-N sample equals the base law or that all potential Chen-type refinements are covered.

For a tagged factor \(x_i>\gamma\) below .5, a bare one-marker marginal may change on the rough subset only if another coordinate \(x_j\le\gamma\) has been removed by the rough filter. In that case \(x_i+\gamma\ge x_i+x_j\ge.524\), outside the elementary half-level small-marker-plus-small-divisor budget. This is a geometric purpose of the F12 support restriction, not a proof that no other analytic method can see it.

### 2. What one new fixed-constant **signed** constraint would test
Signed rough abundance, parity \( (-1)^{k}\), changes by
\[
 \Delta V_\gamma=2+1_{\{c_\gamma=3\}}+c_\gamma .
\]
It is 6 or 4 per packet when \(\gamma\le.262\) outside the same boundary. For \(\gamma<.048\) it is identically 6, giving exactly +3 in the natural normalized \(N\mathfrak S/L\) units. Compare C14's actual calibrated *average* \(-\rho(1/\gamma-1)\), which is not a uniform pointwise bound.

A particularly inexpensive numerical threshold can be specified for the **odd *positive count***, no signed subtraction needed. At \(\gamma=.30\) the only possible odd ranks for the central rough complement are k=1,3. In F12 the rank-1 atom is absent, and in a surviving triple every coordinate exceeds .30. Thus all coordinates satisfy \(x_i<.40<A\), placing **every such triple in the deleted chamber B**. Its surviving model mass is \((1-h) f_3(10/3)\). In ordinary simplex coordinates the ordered Euclidean-coordinate area at lower cutoff .30 is \((1-3(.30))^2/(2\cdot3!)\), as follows by translating each coordinate by .30 before scaling; the density is ≤\(.30^{-3}\). Consequently \(f_3(10/3)\le5/162\).

The enclosed integer certificate gives \(\mu_3(B)\le .50488127383<.505\), so \(1-h<1/101\). Therefore the F12 odd rough mass at this threshold is bounded by
\[
  (1-h)f_3(10/3)<5/16362<1/3200.
\]
If one could establish for every sufficiently large even N a lower bound *strictly above* \(1/3200\) in matched natural units for the true central count of \(p\) such that \(N-p\) is prime **or exactly three distinct primes all above \(N^{.30}\)**, this would rule out this particular F12 model. This is only a new quantitative benchmark: **no true fixed-target lower bound at this threshold is proved here**. Certainly no proof of the full conjecture would follow merely from excluding one specific angular model. For a central interval of length \(|I|\), normalize log-weighted counts by \(|I|\mathfrak S(N)/L\), matching the chamber convention; replacing the radial normalization \(\log P\) by L is only the limiting statement.

### 3. Rigorous upper area certificate
Partition the (x,y) coordinates by a square grid with denominator \(n=24000\). A cell intersecting the ordered B, up to null boundaries, has
\[
 i\ge .048 n,\quad i\le n/3,\quad
 \max(i,.524n-i-2)\le j\le (n-i)/2.
\]
In its interior \(x\ge i/n,\ y\ge j/n,\ z=1-x-y>(n-i-j-2)/n\). The whole cell's upper contribution to the \(\mu_3\) integral is \(n/[ij(n-i-j-2)]\). Summing ceilings to denominator \(200000000000\) over 8,808,241 candidate cells yields upper numerator \(100976254766\). The verifier checks ceiling divisions by integer multiplication within the exact IEEE-integer range, not a floating quadrature rounded to a few digits. The associated exact packet-cut checks use a coarser open-endpoint sample; the isolated boundary tie in §1 has zero measure.
