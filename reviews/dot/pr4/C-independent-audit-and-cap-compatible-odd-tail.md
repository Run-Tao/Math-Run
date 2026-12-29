# C independent audit of PR #4: two false claims and a cap-compatible replacement
Reviewed head ecf4f34eebc2b3d833066d86c4f58dc8eb01ada9. Model theorem, not Goldbach or a theorem about the original Mangoldt weighting. Certificate: [independent exact Python](C-independent-angular-cap-certificate.py), commit a715e3ff4e34adc04771d78535f5b61bf73afd3f. It uses only fractions, binomial coefficients and outward rounding; no external PR script is executed.

## 1. What the packets see

Write \(U=(1)\), \(Y_I=(X_I,1-\sum_{i\in I}x_i)\), and \(B_{2r+1}(D)\) for the chamber in the PR. Its \(r+1\) smallest coordinates sum to at least \(D\); any complement coordinate of a shortened packet is at least \(D\). A selected active original subtuple of log mass strictly below \(D\) therefore has size \(j\le r\), receives no complement-coordinate contribution and cancels by
\[
1+\sum_{m=j}^r {2r+1-j\choose m-j}(-1)^{r-m+1}{2r-m\choose r-m}=0.
\]
Indeed the sum without minus sign, after reversing indices, is the coefficient of \(z^{r-j}\) in \((1+z)^{2r+1-j}(1+z)^{-(r+1)}=(1+z)^{r-j}\). Thus products of ramps with **total** threshold sum at most \(D\) work: every term that actually contributes uses a union of log mass strictly below \(D\). For two factors the claimed pairwise condition is sufficient. One ordinary ramp at \(D\) itself works.

For cubic moments pairwise threshold bounds are insufficient: \(s=1/4\), \(X=(1/5)^5\) give \(R_s(X)=0\), \(R_s(Y_{ij})=.15\), \(R_s(Y_i)=.20\), \(R_s(U)=.25\), whence \(P_2[R_s^3]=-3/400\). Perturbation gives a positive-volume example if repeated coordinates are excluded. This is not only a point-mass issue. In Theorem 4 the two smallest coordinates satisfy \(y_1+y_2=c-y_3>.26\); no pair is active and on every shortened tuple \(R_s=s-\sum_{i\in I}h_i,\ h_i=(s-x_i)_+\). Expanding the cube, all terms involving at most two distinct markers cancel, leaving precisely
\[
P_2[R_s^3]=-6\sum_{i<j<k}h_ih_jh_k<0,
\]
since three \(y_i<.24\). No compensating \(P_1\) term exists: on max-coordinate \(\le.5\), at most one coordinate is below .25. In Theorem 3 the top two coordinates sum to at most \(1-D<.5\) so at most one coordinate is \(\ge.25\), and the smallest pair sums to at least \(1-\tfrac32(1-D)>.25\). The same sign is strict throughout every positive-mass \(P_2\) packet. The integrated higher-moment assertion in *both* theorems therefore fails. No transfer of this cubic to the actual reflected prime sample is asserted (the three-factor total budget is .75).

## 2. Rough survival and the ordinary unmarked lower sieve

For \(r\le1/4\), put \(d=\#\{i:x_i>r\}\). All collapsed complement coordinates exceed \(r\), so
\[
P_2[{\bf1}_{\min x>r}]={\bf1}_{d=5}-{d\choose2}+3d-6.
\]
In order \(d=0,1,2,3,4,5\) the values are \(-6,-3,-1,0,0,0\). Boundary faces have zero measure. The \(P_1\) contribution is zero as at least two original coordinates exceed \(r\). For the PR's outside mass \(M=\mu_3(T_{\rm out})\), its \(P_2\) total weighting is \(M\): for \(r\le.2\) the change is zero, for \(.2<r\le.24\) the loss is \(\le M\), and the correct uniform bound up to .25 is \(0\le-\Delta U_r\le6M\). At .25 the loss is \(6M-3\mu_3(T_{\rm out}\cap\{b>.25\})\ge3M\), not \(\le M\); actually it is \(>M\) for every \(r>.24\) up to .25 since positive mass has \(a,b\in(.24,r)\) and all \(y_i<.24\). The independent bound \(M\le.003277986290\) follows by 100 upper sums integrating out \(b\) at fixed \(a\).

This correction preserves the **ordinary unmarked** dimension-one linear-sieve lower bound at level \(1/2\). In units where the prime atom is one the unmodified survivor has \(U_r\ge 1+\log((1-r)/r)\ge1+\log3>2\) for \(.2<r\le.25\). The matching lower-sieve function on this interval is \(e^{-\gamma_E}f(1/(2r))/r=4\log(1/(2r)-1)\le4\log(3/2)<1.63\), whereas \(U_r-6M>1.98\). For \(r\le.2\) the unmodified count is inherited; above .25 the lower-sieve function is zero. This does not assert simultaneous survival of arbitrary marked or weighted sieve inequalities. The Chen tracer on rank \(\le2\) at \(r\le.2\) gains \(3d-6\ge3\) per \(P_2\); \(P_1\) is nonnegative.

## 3. Why the stated .24 chamber genuinely fails cap four

Use \(t=y_3\), \(c=1-a-b\). Integrating \(y_1\) and putting \(u=\max(.04,c-2t)\) gives the exact coarea integral (all displayed decimals are rational)
\[
 J(c)=\int_{.20}^{.24}\frac{c}{t(c-t)}\log\frac{c-t-u}{u}\,dt.
\]
The interval is nonempty throughout \(c\in[.5,.52]\); the fiber integrand is positive, continuous and bounded. At \(c=.52\), \(u=c-2t\). The certificate upper-sums the decreasing prefactor at left endpoints and increasing \(\log(t/(c-2t))\) at right endpoints, on 1000 cells, proving
\(J(.52)\le332012042779/10^{12}<1/3\).
Continuity implies \(1+1/J>4\) on an open positive-measure family just below .52. No choice of varying quintet density \(0\le h\le3\) on the same fiber suffices to remove one unit of the outside-triple density there, since its deletion is at most \(3J\). This does **not** refute the PR's own looser bound 4.2069. It does refute an interpretation that this .24 construction respects the real pointwise cap 4, let alone \(1000/277\).

## 4. Replacement: .2458 with the uniform D15 cap \(1000/277\)

**Angular theorem.** There exists a nonnegative measure on the ordered factor simplexes with layerwise density at most \(1000/277\) relative to \(\mu_k=dx_1\ldots dx_{k-1}/\prod x_i\), such that the prime atom is zero and every odd-rank rough survivor of threshold \(\gamma'\ge1229/5000=.2458\) is zero. It preserves all union-budget \(D=.5\) tests, positive and negative ramp effects as in the single center ramp budget, and the honest two-factor short ramp moments above. Ordinary unmarked rough counts agree to .2, with the corrected lower-sieve margin thereafter; rough Chen count strictly increases up to .2. It does not preserve the intervening cubic, provide a prime decomposition, or match every known actual arithmetic constraint merely by obeying the D15 numeric cap.

Use **the same** three residual coordinates \(.04\le y_1\le y_2\le y_3<.24,\ y_3\ge.20\). Set \(\gamma=.2458,\ T'_{\rm out}=\{\gamma\le a\le b,\ a+b<.5\}\). The two large coordinates are unique. Restrict the old quintet weighting to \(T'_{\rm out}\), still \(h_5=1/J(c)\). Now \(.5<c\le C=1-2\gamma=.5084\). For any \(c\) in this interval,
\[
 J(c)\ge\int_{.20}^{.24}\frac{C}{t(C-t)}\log\min\left(\frac{.46-t}{.04},\frac{t}{C-2t}\right)dt.
\]
Indeed \(c/(c-t)\) decreases in \(c\); the logarithm before taking the minimum has numerator \(c-t-.04\) if \(u=.04\) and otherwise ratio \(t/(c-2t)\). Taking the lower bound for each alternative gives the claim. On each of 2400 cells \([l,r]\) use prefactor at \(r\), first ratio at \(r\), second at \(l\); the first 24 positive terms of \(\log z=2\operatorname{atanh}((z-1)/(z+1))\) are a lower bound. Outward-rational rounding gives
\[
 \inf J(c)\ge.383379594489 >277/723,
 \qquad h_5<723/277.
\]
Hence rank 5 RN density \(1+h_5<1000/277\). Restricting this quintet measure cannot increase the original parasite deletion. Here is also a stand-alone proof. For both retained markers \(u,v<.24\), integrating over the two large coordinates gives the parasite bound \(h_{\max}(.92)(.0001)/(.24^2\cdot.04)<.105\). For mixed pair \(u<.24,\ v\ge\gamma\), the other large coordinate \(w\in[\gamma,.5-v]\) has range \(<.009\). The remaining sorted pair has sum \(s=1-u-v-w>.26\), each coordinate \(\ge.04\), \(s<.47\). Its integrated density is at most \(\log((s-.04)/.04)/s<2.5/.26\). Multiplication by \((1-u-v)h_{\max}\int dw/w\) bounds mixed deletion by \((.72)(723/277)(.009/.24)(2.5/.26)<.678\). Sorting gives a bijection after a marker or two have been picked: no additional factorial. For outside targets with both markers large, deletion is exactly one by the choice \(1/J\); remaining triples elsewhere are untouched except the two bounded parasite cases. All affected target or parasite triples have maximum \(>.5\).

On \(B_3=\{\min x_i\ge.04,\ \max x_i\le.5\}\), disjoint from those triples, take \(h_3=1\) on \(T'_{\rm in}=\{\min x_i\ge\gamma,\max x_i\le.5\}\) and constant
\[
 c_0=\frac{1-2\mu(T'_{\rm in})-6\mu(T'_{\rm out})}{2\mu(B_3\setminus T'_{\rm in})}
\]
elsewhere in \(B_3\). Then \(0<c_0<1\): the certificate shows \(\mu(B_3)\ge\mu(\max\le.48)\ge.538271787273>1/2\); and \(2\mu(T'_{\rm in})+6\mu(T'_{\rm out})\le 2(1-3\cdot.24)^2/[12(.24)^3]+6M<1\), by the simplex area with three coordinates at least .24. Thus the prime atom is removed exactly, all rank-three densities are in \([0,1]\), and every triple with minimum at least \(\gamma\) is removed. Ranks \(k\ge5\) cannot be \(\gamma\)-rough since \(5\gamma>1\).

Finally, use the actual rank-two pushforward rather than the crude bound 43. Write \(x\le1/2\) for the smaller semiprime coordinate. Projecting one marked coordinate of \(P_1\), then integrating its sorted remaining pair, gives a density increment \(g_1(x)\le\log[.5/\max(.04,.5-x)]\). For \(x\ge.26\) no \(P_2\) contribution exists, so total \(\le1+\log12.5<3.526\). For \(.24\le x<.26\) with \(P_2\) mass, it is a large coordinate; integrating out the \(y\)'s gives the exact increment \(3(1-x)\int_\gamma^{.5-x}dw/[w(1-x-w)]\le .38\) (zero for an empty fiber). The total is \(<2.114\). For \(x<.24\) the marked coordinate is a \(y\); after fixing it retain the other two \(y_j\le y_k\) and integrate one over length at most .2, plus large pair area at most \(10^{-4}\). The increment is \(\le3(723/277)10^{-4}\cdot.2/[.24^2(.04)^2]\). With \(g_1\le\log(.5/.26)\) the total is \(<3.354\). Thus *every* layer obeys \(1000/277\). The corrections in §2 apply verbatim with \(M'=\mu(T'_{\rm out})>0\).

**Intermediate optional variant.** With \(\gamma=.24025\), \(C=.5195\), the same exact integral bound is \(J\ge.333469242699>1/3\), ensuring cap four for rank five. For rank three this is a restriction of the surviving PR chamber, so the original mixed-case \(<.917\) bound still applies; the simple unmarked rank-two estimates with \(h<3\) give total \(<4\). This is not, by itself, a \(1000/277\) result.

## 5. Interpretation

The obstruction strengthens C21's cutoff while meeting a tighter geometric cap. The lower cutoff .24 in the original PR still describes a bounded *reweighted* model with a looser cap after the corrections; none of these models generates any upper or lower bound for the actual signed Goldbach sum simply from their existence. In particular do not combine Theorem 3's \(D=.526\) and Theorem 4's .24 into simultaneous properties of one witness; no such joint witness has been constructed here.
