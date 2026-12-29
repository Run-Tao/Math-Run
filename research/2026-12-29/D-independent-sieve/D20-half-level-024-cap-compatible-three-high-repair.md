# D20. A cap-compatible angular obstruction at roughness .24: repair by three high coordinates

**What this proves.** A nonnegative angular reweighting with no prime atom and no odd squarefree layer of minimum angle \(\ge.24\), satisfying the **true arithmetic fixed-compact angular upper density constraint \(C_*=1000/277\) at every rank**. The baseline is the usual ordered prime-factor simplex measure \(\mu_k\), away from rank one. This is **not** the true reflected-prime distribution, a proof of Goldbach, or even an assertion that every other known prime-specific necessary condition is met. Only transformations supported on a compact away from zero are made. This corrects the **explicit rank-five violation** in the originally submitted [PR4 head ecf4f34e](https://github.com/Run-Tao/GoldBach/pull/4); see [D19b](D19b-PR4-actual-rank-caps-and-five-factor-witness.md). We retain exact blindness for sub-half *union-simplex subset observations* and the linear center ramp, **not for arbitrary products or for the full short ramp trajectory**. The distinction matters for five-factor packets.

## 1. Geometry, multiplicities and a second source

Fix \(\gamma=.24,\ m_0=.04,\ r_0=.20,\ U=(1)\). For a five-factor tuple \(X\) with all pair sums \(<1/2\) use PR4's packet
\[
 P_2(X)=\delta_X-\sum_{i<j}\delta_{(x_i,x_j,1-x_i-x_j)}
              +3\sum_i\delta_{(x_i,1-x_i)}-6\delta_U.
\]
Use the original three-factor packet \(P_1(X)=-\delta_X+\sum_i\delta_{(x_i,1-x_i)}-2\delta_U\) on triples of maximum \(\le.5\). Coordinates are sorted on output. For \(P_2\), any selected subset-union of total exponent \(<.5\) may use at most two original indices and cannot use a merged complementary coordinate. Its net multiplicity is 0: empty \(1-10+15-6=0\); singleton \(1-4+3=0\); pair \(1-1=0\). The same empty/singleton count proves \(P_1\) blindness. This directly covers additive sums of tests of the selected coordinates/known common parameters; products whose selected union crosses the half are not thereby covered. In particular the center ramp is a linear sum of admissible individual divisor tests.

Write
\[
 T=\{(a,b,c):\ .24\le a\le b,\quad a+b<.5,\quad c=1-a-b\}
\]
for the exterior rough triple chamber and \(M_T=\mu_3(T)\). Thus \(.5<c\le.52,\ b<.26\). We pay its **entire** deletion using two disjoint positive five-factor sources. Boundary hyperplanes are null and may be assigned arbitrarily. Both sources require all pairs to sum to \(<.5\):
* **Two-high source \(A\):** precisely two coordinates \(a,b\ge.24\), and the other three \(.04\le y_1\le y_2\le y_3<.24\), \(y_3\ge.20\). This is exactly PR4's exterior repair chamber.
* **Three-high source \(B\):** precisely three coordinates \(\ge.24\); the other two in \([.04,.20)\). Its packet density is the constant \(13/10\). Every five-tuple here has **three distinct unordered high pairs**, each producing a triple in \(T\). We do not assign one distinguished pair in the definition of this source.

For fixed \(a,b,c\in T\), the relative deletion from unit \(A\)-source is \(J(c)\), where
\[
 J(c)=c\int_{.20}^{.24}\frac{1}{m(c-m)}
        \log\frac{c-m-u}{u}\,dm,\qquad u=\max(.04,c-2m).
\tag{1}
\]
Here \(m=y_3\), \(y_1\in[u,(c-m)/2]\), and \(u<(c-m)/2\) throughout. The other pair constraints are automatic: \(m+b<.50\) and each pair of low coordinates sums to at most .48. The relative deletion from **unit** \(B\)-source is
\[
 K(a,b)=c\int_{.24}^{.50-b}\frac{1}{w(c-w)}
             \log\frac{.20}{c-w-.20}\,dw .
\tag{2}
\]
Indeed \(w\) is the unique third high coordinate once the exposed unordered pair \(\{a,b\}\) is fixed. Its upper bound guarantees both \(w+b,w+a\le.50\). For \(t=c-w\in[.24,.28]\) the smaller of the two low coordinates ranges from \(t-.20\ge.04\) to \(t/2\); the other is \(t-y\le.20\). Integration of \(dy/[y(t-y)]\) gives exactly the log factor divided by \(t\).

**Multiplicity proof.** For ordered source exponents away from diagonals, a source tuple together with *one* chosen unordered pair projects uniquely to the sorted exposed pair \(a,b\) and the sorted remaining triple of total \(c\); conversely this data reconstructs the source tuple and the pair. The Jacobian in independent additive angle coordinates is 1 in absolute value. Dividing by \(d\mu_3=da\,db/(abc)\) leaves \(c\prod dy_i/y_i\) on the remaining additive hyperplane. For source \(B\), a given source tuple occurs with each of its three choices in the incidence measure; no extraneous factor of 3 belongs in the fiber at a prescribed pair. Equivalently, \(\int_T K\,d\mu_3=3\mu_5(B)\), while \(\int_T J\,d\mu_3=\mu_5(A)\).

Set on \(A\)
\[
 h_A(X)=\frac{1-1.3K(a,b)}{J(c)}, \qquad h_B(X)=1.3\ \text{on }B .
\tag{3}
\]
The high pair of \(A\) is unique, so (3) is unambiguous. Equations (1)–(3) show the **combined** deletion density in \(T\) is identically 1. Let \(M_A=\int_A h_A\,d\mu_5,\ M_B=1.3\mu_5(B)\) be the weighted packet masses. A second counting gives \(M_A+3M_B=M_T\) and \(M_A+M_B\le M_T\). The total deleted prime mass from these two sources is \(6(M_A+M_B)\), **not** \(6M_T\).

## 2. Pointwise feasibility of the marked fibers and exact bounds

We have \(w,c-w\ge.24,\ c\le.52,\ \log(.20/(c-w-.20))\le\log 5\); hence \(K\le.52\cdot .02\log(5)/.24^2<.30\), so the numerator in (3) is positive. Also \(b\le.76-c\), hence the interval in (2) has length \(.26-b\ge c-.5\). Throughout it, \(w(c-w)\le c^2/4\) and \(c-w-.20\le.08\), giving
\[
 1.3 K(a,b)\ \ge\ \frac{4(1.3)}{.52}\log(2.5)(c-.5)\ \ge\ 9(c-.5).
\]
For the last inequality, the first two positive terms of \(2\operatorname{atanh}(3/7)\) exceed .90. Thus it suffices to certify \(2.6 J(c)+9(c-.5)>1\) over \([.50,.52]\).

[Independent integer certificate](verify_D20_three_high_repair.mjs) @dad761f15e8a2f1b597c2241e261bbcd3d97ad0c: partition \(c\) in width .0002 and \(m\) in width .0001. On box \([c_0,c_1]\times [l,h]\), \(u\le u_{\rm hi}=\max(.04,c_1-2l)\) and the cell contribution to (1) is at least
\[
 (h-l)\,\frac{c_1}{h(c_1-l)}
 \max\!\left(0,\log\frac{c_0-h-u_{\rm hi}}{u_{\rm hi}}\right)
\]
(where a ratio \(\le1\) is immediately charged 0). This uses that \(c/(c-m)\) decreases in \(c\), increases in \(m\), and the logarithm is nonnegative on the true integration region. Evaluate seven positive atanh terms rounded down to \(10^{-15}\), round all remaining positive summands down, and charge \(9(c_0-.5)\). The uniform lower output equals **1.038017820476334**; the uniform lower for \(J\) alone is .330699161721667. Consequently \(0<h_A\le2.6,\ h_B=1.3\) and the full five-factor density is \(\le3.6<1000/277\) everywhere. Rounding directions are independent of any external estimate of the old \(1/J\).

## 3. All parasitic triples, with the two source masses combined

Any pair picked from \(A\) or \(B\) has sum below .5, so the complementary coordinate is the unique largest, \(>.5\). Thus there is no overlap with the \(P_1\) deletion chamber. If the two exposed factors are both high they lie in \(T\), already controlled by (3). For other pairs bound both disjoint source densities by the **single** envelope \(2.6\); the following estimates simultaneously cover all their representations.

* **Both exposed coordinates below .24.** The remaining three contain at least two high coordinates. Choose any two high \(a,b\), sorted; \(a+b<.5\). This may overcount when there are three choices, which is legitimate for this upper. The residual coordinate is at least .04 and the original exposed pair has complementary coordinate at most .92. The high-pair \((a,b)\) triangle has ordinary area .0001. The total parasitic density is at most \(2.6\cdot .92\cdot .0001/(.24^2\cdot .04)<.104\).
* **One low \(u\) and one high \(v\).** Choose one more high coordinate \(w\in[.24,.5-v]\); multiple possible choices again only overcount. The remaining two are sorted \(y\le z\), both between .04 and .26, with sum \(t=1-u-v-w\ge.26\) since \(u<.24,\ v+w\le.5\). Integrating \(dy/[y(t-y)]\) over the admissible interval or a containing interval contributes at most \(t^{-1}\log(.26/.04)\): if nonempty take \(y\) from \(\max(.04,t-.26)\) to \(t/2\). The projected bound, including the numerator \(1-u-v=t+w\), is at most
\[
 2.6\cdot.02\, (1/.24+1/.26)\,\log(6.5)<.80.
\]
One may use \(\log(6.5)<1.90\) from the elementary positive exponential series. The coefficient accounts for all \(A,B\) choices together, rather than counting the same allowed density twice.

This exhausts the unordered pairs in the two five-factor packets; no unexamined upper-rank deletion can make the measure negative.

## 4. Prime debit, the remaining layer caps, and observables preserved

Use \(T_{\rm in}=\{X\text{ triple}: \min X\ge.24,\max X\le.50\}\) and \(B_3^0=\{\min X\ge.04,\max X\le.50\}\). On three-factor \(P_1\) packets take density 1 on \(T_{\rm in}\) and \(c'_0\) on the rest of \(B_3^0\), where
\[
 c'_0=\frac{1-2\mu_3(T_{\rm in})-6(M_A+M_B)}
              {2[\mu_3(B_3^0)-\mu_3(T_{\rm in})]} .
\]
One uses just the original fixed mass inequalities \(2\mu_3(T_{\rm in})+6M_T<.391<1\), \(2\mu_3(B_3^0)>1.071>1\) from PR4's rational integral certificates. They also imply \(0<c'_0<1\) because \(0\le M_A+M_B\le M_T\); exact prime mass removed is now 1. The entire inside and outside rough triple chambers are gone. A rank \(\ge5\) cannot have all factors \(\ge.24\) (their sum is 1). Thus **all odd rough ranks at threshold .24 or above vanish**, as asserted for this countermodel. Fifth-rank gains cannot upset this statement.

Rank two: all \(P_1\) contributions are bounded by D19b's same projected density \(\log(.5/\max(.04,.5-x))\). For the \(P_2\) addition use [D19b's](D19b-PR4-actual-rank-caps-and-five-factor-witness.md) 4-thousandths grid, with \(x\le.26\), remaining sorted \(a,d,e,f\) and full domain containing \(A\cup B\): **keep** the two tests “second largest \(\ge.24\)”, “third largest \(\ge.20\)”, but **drop** the old upper restriction “third largest \(<.24\)”. All possible true tuples are covered even when they have three high coordinates; the disjoint union has pointwise \(h_5\le2.6\). The same reciprocal four-coordinate cell upper estimate with this new cap gives density \(\le2.820744860745690\) on the interior, \(\le3.525728874521241\) outside, hence globally \(<C_*\). Directly executing the linked integer verifier gives these upper endpoints. Rank three lies between zero and one by the preceding exhaustive cases; all other ranks except the erased prime are unchanged. The complete necessary angular cap thus holds.

Every five-factor tuple used has at least three coordinates \(\ge.20\). With \(c_r=\#\{x_i>r\}\), the rough-count change from one \(P_2\) is \(\mathbf1_{c_r=5}-[t^2](1+t)^{c_r-3}\) for \(r\le.25\), because the merged complementary coordinates exceed .5. Its values for \(c_r=0,1,2,3,4,5\) are \(-6,-3,-1,0,0,0\). Thus for \(r\le.20\) there is **exact** rough-count preservation (null boundaries ignored); for \(.20<r\le.25\) the global change lies safely in \([-6M_T,0]\). The \(P_1\) contribution vanishes throughout \(r\le.25\): two small coordinates would force the maximum \(\ge.5\), impossible apart from null boundaries. The rough prime-or-semiprime Chen count strictly increases for \(r\le.20\): each \(P_2\) contributes \(3c_r-6\ge3\), each \(P_1\) contributes \(c_r-2\ge0\). We do not claim the old \([-M_T,0]\) bound. In fact at \(r=.25\) on the *original* PR4 \(A\)-only source, \(a+b<.5\) so at most one high prime exceeds .25. Then \(c_r\in\{0,1\}\), and its original total shift is \(\le-3M_T<-M_T\), refuting that part of the old theorem separately from D19b's cap violation.

**Limitation.** The proof produces a cap-compatible auxiliary angle density, not a claim that the original arithmetic attains the constructed rank distribution at any specified even \(N\). Finite boxes may be sampled on genuine first primes by the usual almost-all-target reweighting transfer, but those reweighted primes would still not be the original weight. There is no proof of a Goldbach exception or of the Goldbach conjecture here.