# C20. True fixed-target quadratic endpoint error, its cubic radial onset, and a composite-only check on F12

**Unconditional bounds for the error at each center.** This is a reduction, not a lower bound on the unknown odd mass at each target. Let \(I=[N/3,2N/3]\) for even N, \(L=\log N,\ S=\mathfrak S(N)\). Define
\[
 G_N=\sum_{p\in I,\ p,N-p\ {\rm prime}}\log p,\qquad
 O_N(\gamma)=\sum_{p\in I,\ p\ {\rm prime},\ P=N-p,\ \mu(P)=-1,\ P^-(P)>N^\gamma}\log p .
\]
For \(1/4<\gamma<1/3\), \(O_N-G_N=T_{3,N}(\gamma)\ge0\) for all sufficiently large N: four factors >\(N^\gamma\) cannot fit in P, and μ=−1 allows only one or three distinct factors. All central primes exceed the cutoff. In particular the following endpoint estimates are about **positive composite contamination**, not cancellation or a hypothetical model.

Let \(f_3(u)\) be the ordered simplex mass with every coordinate \(>1/u\) as in C14 (zero if \(u\le3\)). Uniformly for \(.29\le\gamma\le1/3\), for any fixed A,
\[
 T_{3,N}(\gamma)\le (4+o(1))S
       \int_{N/3}^{2N/3} f_3\!\left(\frac{\log m}{\gamma L}\right)\frac{dm}{\log m}
        +O_A(NS L^{-A}). \tag{1}
\]
The multiplier 4 is the proven upper sieve constant for a prime reflected from a three-prime rectangle; it is not a claimed true asymptotic constant. Write \(v=1-3\gamma\). When \(v\downarrow0,\ v\ge L^{-D}\) for fixed D, (1) yields
\[
 0\le O_N(\gamma)-G_N
     \le (9+o(1))v^2 |I|S/L .\tag{2}
\]
The estimate is uniform at all even N; the upper bound holds without GRH or B20. The rounded points in I vs the real length contribute no issue on this relative scale. If across a family of N one could prove an odd rough lower value \((9+c)v^2 |I|S/L\) at these cutoffs, for fixed \(c>0\), then each such sufficiently large N would have a genuine central prime pair. In particular any purported sequence of counterexamples must respect (2) with \(G_N=0\). **No such true all-target lower inequality has been proved.** Removing the 4-sieve loss is a separate issue.

The sharper radial transition when \(t=vL=O(1)\) is:
* If \(t\le t_0=\log(3/2)\), then \(T_{3,N}=0\) exactly, since each three-prime product would be strictly larger than \(N e^{-t}\ge2N/3\).
* If \(t=t_0+\eta,\ \eta\downarrow0,\ \eta\ge L^{-D}\), then unconditionally at each target
\[
      T_{3,N}(\gamma)\le (2+o(1)) NS\,\eta^3/L^3. \tag{3}
\]
The cubic onset is caused by the simultaneous shrinking of the *radial* interval and the two angular variables. These scales concern \(\gamma\) defined with the original N, not with \(\log P\) artificially set equal to L.

### 1. Why the positive true upper bound is uniform on shrinking patches
Use the proved ordinary-BV convolution bound and Selberg quadratic upper sieve in D8 §1, equations (2),(3) (file \`D-independent-sieve/D8-pointwise-unconditional-six-factor-bound.zh.md\`, b4ec45e1f7d706daa944e12b3dce1b85d2636724). More explicitly: for three polynomial-sized prime intervals of endpoints \(\gg N^{.28}\) and upper product \(\ll N\), the unweighted number of tuples for which \(N-\prod q_i\) is a prime above \(N^{1/4}L^{-B}\) is at most \(M_0/G_N(z)+O_H(N L^{-H})\), where \(M_0\) is the product of the ordinary prime counts in the three intervals and \(1/G_N(z)=(4+o(1))S/L\). The error exponent is arbitrary fixed H upon a suitable logarithmic reserve in the sieve level \(\sqrt N L^{-B}\). The notation \(G_N(z)\) here denotes the sieve normalizer in D8 and not our prime count \(G_N\). This rectangle inequality uses genuine incoming reduced residue \(N\bmod d\) uniformly; no exceptional-target or large-level estimate is being inserted.

For the full positive region use all ordered prime triples divided by \(3!\) and enclose it by cells of side ratio \(1+\epsilon_N,\ \epsilon_N=L^{-T}\) with \(T\ge4\) as large as desired at fixed A. Including repeated factors and entire boundary cells only increases the bound. The D8 proof of its rectangle progression estimate uses endpoints and supports of prime sums, never a lower bound on each relative side length; for a fixed T the same \(O_H\) bound applies, or one can read the explicit endpoint estimates there directly. There are \(O(L^{3(T+1)})\) cells; choose H large *after* T. The true prime weight is bounded by L (indeed \(\log p=L+O(1)\) here). An outer cell intersects the central radial range, so \(N-\prod q_i\asymp N\) and is above the sieve detection cut if it is prime. The principal ordinary prime counts are \(\int dt/\log t\) with arbitrary logarithmic relative accuracy at these fixed inverse-log side ratios, by ordinary PNT on endpoints. All factors are polynomially large and \(\gamma\in[.29,1/3]\); thus the extra continuous volume caused by radial edge thickening by \(O(N\epsilon_N)\) and exponent edge thickening by \(O(\epsilon_N/L)\) is \(O(N\epsilon_N/L)\), uniformly in γ. For this statement the angular integrand is bounded since \(x_i>.28\); the symmetric simplex boundary planes have bounded area. Thus using arbitrarily large fixed T and H, all additive costs are \(O_A(NS L^{-A})\), while the multiplicative sieve factor remains \(4+o(1)\).

Finally with \(m=q_1q_2q_3,\ x_i=\log q_i/\log m\), the ordered product measure is \(dm/\log m\,dx_1dx_2/(x_1x_2x_3)\) on the ordered chamber (equivalently over the full chamber divided by 6). The cutoff reads precisely \(x_i>\gamma L/\log m\). This proves (1) and explains why an absolute uniform error is available even at cutoff values with zero main volume.

### 2. Exact geometry, including the varying radius
On the simplex with \(x_i>(1-w)/3\) and \(w\ge0\), translate the lower walls. Its ordered area is \(w^2/(2!3!)\). All \(x_i=1/3+O(w)\), and the first-order variation of \(\prod_i x_i\) vanishes because \(\sum_i(x_i-1/3)=0\). Hence the angular mass is \( (9/4)w^2(1+O(w^2))\) as \(w\to0^+\) (and zero when \(w\le0\)). In (1) write \(m=r N,\ 1/3\le r\le2/3\); the true slack is
\[
   w(r)=\frac{(t+\log r)_+}{L+\log r},\qquad t=(1-3\gamma)L.
\]
Its supremum on the central range is ≤v, since \(r<1\) and \(\gamma>0\). Thus (2) follows by choosing the additive error exponent large compared to \(2D+1\). More precisely, when v→0,
\[
 T_{3,N}\le (9+o(1))NS\int_{1/3}^{2/3}
   \frac{(t+\log r)_+^2}{(L+\log r)^3}\,dr+O_A(NS L^{-A}).
\]
For \(t=t_0+\eta<\log3\) the integral numerator integrated in r is exactly
\[
 \int_{e^{-t}}^{2/3}(t+\log r)^2dr
 =\tfrac23[\eta^2-2\eta+2-2e^{-\eta}]=\tfrac29\eta^3(1+O(\eta)).
\]
The denominator is \(L^3(1+O(1/L))\) uniformly. Taking \(A>3D+4\) proves (3), including the claimed shrinking range without discarding a boundary error of its own order.

### 3. A genuine composite-only separation on almost all centers, or on some neighbors of every center
At \(\gamma=.30\), the angular mass for actual *pure triple* complements satisfies \(f_3(10/3)\ge27(.10)^2/12=.0225\), since \(x_1x_2x_3\le1/27\) on the simplex. Therefore C15 (0c2f014057518d935b812c737918851b36e5f903) unconditionally proves the following *without counting any prime complement*: apart from \(O_A(X/\log^A X)\) even centers in \((X,2X]\), the true normalized number of these balanced three-prime complements, weighted by log p and divided by \(|I|\mathfrak S(N)/L\), is >.02. This exceeds the C19 F12-model \(1/3200\) threshold by a factor >64, based on evidence from rank 3 alone. No such fixed-target bound follows by forgetting the word “apart.”

Furthermore under GRH C16 ensures that in **each** allowed right-hand progression of J neighbors of *every* prescribed even target, a positive fraction of the grid points M have
\[
 T_{3,M}(.30)>.01\,|I_M|\mathfrak S(M)/\log M .
\]
The distinction between the individual full \(\mathfrak S(M)\) and the C16 averaged \(S_W\) is important. To justify it, uniformly in those parameters,
\[
 J^{-1}\sum_{j\le J}\mathfrak S(N+jW)=(1+o(1))S_W .
\]
For primes \(\ell\mid W\) their entire singular factor is already in \(S_W\). Outside W write the other factors as \(\prod_{\ell\nmid W}(1-1/(\ell-1)^2)\prod_{\ell\mid N+jW,\ell\nmid W}(1+1/(\ell-2))\). Only odd primes occur. Primes >\(L^2\) give a uniform \(1+O(1/(L\log L)+1/L^2)\) tail, using the total log-size of \(N+jW\). Expand the remaining product; for each squarefree \(d\) coprime to W there are \(J/d+O(1)\) multiples among the grid points. The total normalized floor error is \(O(J^{-1}\prod_{2<\ell\le L^2}(1+1/(\ell-2)))=O(\log L/J)=o(1)\). The remaining Euler factor for every \(\ell\nmid W\) is exactly \((1-1/(\ell-1)^2)(1+1/[\ell(\ell-2)])=1\). Now C16's average for rank 3, with accuracy .002, exceeds \(.020\,|I|S_W/L\). Subtract the above .01 threshold averaged with its *individual* singular factor. The C16 uniform second-moment upper and Cauchy–Schwarz give a positive fraction of centers with positive difference. This proves a conditional local abundance statement for balanced genuine triples. It is not an all-individual-center contradiction to F12.
