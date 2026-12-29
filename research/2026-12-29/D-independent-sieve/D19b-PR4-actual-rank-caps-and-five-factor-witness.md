# D19b. PR4 head ecf4f34e: physical rank-cap audit

**Scope.** Audit of the explicitly defined two models in [PR4 at its reviewed head](https://github.com/Run-Tao/GoldBach/pull/4). We test a necessary consequence of the actual individual-target arithmetic (D8: compact fixed-rank cap 4; D15/D17: \(C_*=1000/277\)). We do not assume the informal published aggregate density upper bounds are sharp. The limits on angular *relative densities* follow by applying the arithmetic bounds to nonnegative continuous compact subbox tests. Thus a violation on an open set is meaningful but a violation at an isolated point alone would not suffice. This is not a counterexample to PR4's identities as *abstract angular measures*.

## Result

* At \(D=.526\) the **actual specified PR4 model** satisfies the necessary cap on every modified rank. All \(k=2\) densities are \(<3.2100\); \(k=3\) only deletes; on \(k=5\) the actual rescaling \(\lambda_5=(1-2\mu_3)/(6\mu_5)\) is \(<.0323/(6\cdot .00242)<2.225\) by PR4's certified mass lower bounds, so the total \(1+\lambda_5<3.225<C_*\). This is not evidence that all other prime arithmetic constraints hold.
* At \(D=.50,\gamma=.24\) all \(k=2\) densities of PR4's stated construction are \(<3.526<C_*\). But its **rank-five density exceeds 4 on a nonempty open set**, so it fails both the physical cap \(4\) and \(C_*\). No pure angular result of PR4 is thereby invalidated, and no impossibility of a different cap-compatible construction is inferred.

## Positive-measure five-factor witness

Use PR4's two eligible high coordinates \(a,b\ge.24,a+b<.5\), \(c=1-a-b\), and the remaining \(y_1\le y_2\le y_3<.24\) with \(y_1\ge.04,y_3\ge.20\). The pair-removal weight here is **exactly** \(h_5=1/J_3(c)\) in the original construction. Integrate in the largest remaining factor \(m=y_3\) first. Throughout \(c\in(.5199,.51995)\) and \(.20<m<.24\) the allowable \(y_1\) extends from \(u=\max(.04,c-2m)\) to \((c-m)/2\), and therefore
\[
 J_3(c)=c\int_{.20}^{.24}\frac{1}{m(c-m)}
       \log\frac{c-m-u}{u}\,dm .
\]
Here \(u<(c-m)/2\) since \(c<3m\) and \(c-m>.08\). Take \(c_0=.5199\). Then \(u\ge c_0-2m>0\), \(c-m-u\le m\), and \(c/(c-m)\le c_0/(c_0-m)\). On each interval \([l,h]\) in a uniform mesh of step \(10^{-5}\), the contribution is at most
\[
 (h-l)\,\frac{c_0}{l(c_0-h)}\log\frac{h}{c_0-2h}.
\]
The independent BigInt certificate at [4f8aae0](verify_D19b_PR4_physical_caps.mjs) sums these 4000 positive bounds with upward rounding to \(10^{-15}\). It obtains \(J_3\le.332347339648681<1/3\), uniformly on this \(c\)-interval. Hence \(1+h_5>4\) there, not merely at an endpoint. For instance, the strictly ordered exponents \((.124,.169925,.226,.240015,.240060)\) sum to one, have \(c=.519925\), and satisfy every strict support condition. A small relative-open four-dimensional neighborhood remains in the same chamber. A nonzero nonnegative continuous test supported therein sees the excess under the PR4 angular measure. D15's bound does not require fixing these factors as prescribed divisors of an individual integer.

## Rank-two positive pushforward: an independent small finite certificate

In either model write \(L=1-D\) and \(b_0=.052\) or \(.040\) for its full factor cutoff. For the rank-three original packets, the deletion weight is at most one. For given \(x\), project one marked coordinate and integrate the other two \(y\le z=1-x-y\). The new semiprime density increment is at most \(\log(L/m)\) with \(m=\max(b_0,1-L-x)\): indeed the exact unconstrained upper integral after this projection is \(\log((1-x-m)/m)\le\log(L/m)\) whenever nonempty. This includes the variable \(h_3\le1\) of the half-level model.

For projection of \(P_2\) onto a semiprime mark \(x\), write \(a\le d\le e\le f\) for the four remaining coordinates, \(f=1-x-a-d-e\). The relative increment is
\[
 3(1-x)\int h_5(x,a,d,e,f)\frac{da\,dd\,de}{a d e f}.
\]
The constant 3 comes from PR4's packet; the symmetric-to-ordered multiplicities of the marked slot and four unmarked slots cancel exactly. The other factor \(1-x\) is dominant, so each semiprime mark is counted just once. All coordinates exceed \(b_0\); \(e\le L/2\), \(e+f\le L,\ x+f\le L\). For \(D=.526\), use \(h_5\le2.842\) and \(x\le(4L-1)/3<.299\), since the largest of the four other coordinates is at least \((1-x)/4\). For the half-level model, use \(h_5\le3.207,\ x\le.260\); among the five coordinates exactly two are at least .24 and the third largest is \(\ge.20\).

In thousandth-units cover \(x,a,d,e\) by width-4 boxes from \(1000b_0\), truncating only the rightmost \(x\)-interval at the specified maximum. Enumerate ordered grid lower coordinates \(a_0\le d_0\le e_0\le 1000 L/2\); this over-covers even when exact coordinates are in the same cell. On a box \(x\in[x_0,x_1]\) the valid fourth coordinate lies between \(f_0=\max(e_0,1000-x_1-a_0-d_0-e_0-12)\) and \(f_1=1000-x_0-a_0-d_0-e_0\). Discard impossible \(f_0>f_1,e_0+f_0>1000L,x_0+f_0>1000L\). In the half-level case sort the coordinatewise lower and upper endpoint vectors separately; a feasible third-largest coordinate must lie between their third-largest endpoints, and likewise for the second-largest. Discard if the lower third largest \(\ge240\), upper second largest \(<240\), or upper third largest \(<200\). With \(f_0>0\), charge the entire remaining three-dimensional cell by
\[
 (1000-x_0)4^3/(a_0 d_0 e_0 f_0)
\]
times three times the indicated admissible \(h_5\) bound. This is an upper bound **for every marked \(x\) in the corresponding cell**, not just a discrete sample. Sum and add the rank-three logarithm with its upper \(x\) endpoint. Outside, the rank-five increment vanishes, and the rank-three increment is at most \(\log(L/b_0)\). The certifier uses 32 terms of the positive atanh series with a geometric remainder, rounds every entry upward, and gives (interior; exterior) total density ceilings:
\[
 D=.526:\ (2.184290795327468,\ 3.209963605670160),\qquad
 D=.5:\ (3.091527926823461,\ 3.525728874521241).
\]
All summations involving fractions use BigInt. The integer cell products computed before conversion are \(<2^{53}\), so JavaScript integer representation introduces no rounding error. The finite inequalities are separate from any coverage of other sieve or correlation constraints.