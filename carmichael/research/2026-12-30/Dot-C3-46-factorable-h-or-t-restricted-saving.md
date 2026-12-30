# C3-46 — Restricted square-sieve savings for factorable h or t

**Status (2026-12-30):** unconditional restricted-sector estimates at the critical box; internally cross-checked by independent AI mathematical reviewers. External human review pending. No improved global exponent is asserted. This is a refinement of C3-44.

## Setup

Use \(X=T^{35}, A=T^4,B=C=T^5,K=T^3,H=T^6,M=T^7\), with all variables in fixed constant dilates of these scales. The normalized variables satisfy \(t=1+ka^2\asymp T^{11}\), \(s=b+c\), \(Q=bc+as\asymp T^{10}\), \(hQ=ts+a\), and \((t,h)=(t,a)=1\) for actual tuples. The discriminant is \(\Delta=s^2+4as-4Q=(c-b)^2>0\). The raw congruence count is \(W\ll_\varepsilon T^{12+\varepsilon}\) by fixing \(a,k,s\) and counting positive divisors \(h\mid ts+a\). Nonnegative smooth majorants enlarge the dyadic boxes (not just signed terms).

Take auxiliary primes in \([P,2P]\) with \(P=T^\omega\), a small fixed power, and let \(w=\ell r\) denote a product of distinct probes. The square sieve gives \(N\ll_\varepsilon T^\varepsilon(W/P+\max_w |S_w|)\). For the first chart below mask characters when the probe divides \(h\); for the second use \(G=t^2\Delta\) and mask probes dividing \(h\) if convenient. Genuine nonzero squares lose only \(O(\log T/\log P)\) probes. The estimate follows by squaring the sum of probe characters over the whole enlarged candidate multiset. All Poisson dual ranges may be extended by \(T^\varepsilon\) with negligible tails; smooth completion, fixed divisor powers and logarithms cost \(T^\varepsilon\).

## I. Squarefree h with a proper medium divisor

Suppose \(h=h_1h_2\) is squarefree and \((h_1,h_2)=1\), \(h_1\asymp T^\kappa\) with fixed \(\delta\le\kappa\le3-\delta\), \(0<\delta<3/2\). Pick one factorization per eligible \(h\). We show a strict restricted gain \(N_{h,\mathrm{fac}}\ll_{\delta,\varepsilon} T^{12-\delta/100+\varepsilon}\).

On the congruence \(h\mid ts+a\), let \(G_h(s)=hs^2+4(ha-t)s-4a=h\Delta\). Smooth completion in \(s\) modulo \(hw\) gives prefactor \(C/(hw)\asymp1/(Tw)\), dual \(|n|\lesssim Tw\), phase \(e_h(-na\overline{tw})\), and probe coefficient \(C_w(a,k,h;n)=\sum_{v\bmod w}\chi_w(hG_h(v))e_w(n\bar hv)\), periodic in \(a,k\bmod w\), bounded by \(w\). Split \(a,k\) into \(w^2\) residue classes. At \(n=0\), the quadratic discriminant is \(16[(ha-t)^2+ha]\) up to a unit square; at each prime the untwisted quadratic character sum has modulus at most 1 except at discriminant zero, where it is at most \(p\). As a polynomial in \(h\), it has at most 2 roots per prime, and if \(p\mid a\) there are no roots. By CRT and divisor expansion, \(\sum_{h\asymp H}|C_w(0)|\ll_\varepsilon HT^\varepsilon\). The zero-mode total is \(\ll T^{12+\varepsilon}/w\).

For \(n\ne0\), complete the \(a\) progression modulo \(h\). Normalize the complete sum by \(\sqrt h\); the prefactor is \(A\sqrt h/(hw)\asymp T/w\), with dual \(|r|\lesssim T^2w\). (Here the letter \(r\) in a dual pair is independent of the earlier probe notation.) Up to factors independent of \(k\), the normalized complete factor is a CRT product over \(p\mid h\) of
\[
K_p(k;N,R)=p^{-1/2}\sum_{x\bmod p:\,1+kx^2\ne0}e_p\!\left(\frac{Nx}{1+kx^2}+Rx\right),
\quad N=-n\bar w,\quad R=r\bar w
\]
with the usual local unit CRT scalings.

### Generic local correlation

For \(p>3\) and \(NR(N+R)(N-8R)\not\equiv0\bmod p\), \(K_p\) is pointwise \(O(1)\) and its nonzero-shift completed correlation with arbitrary additive twist is \(O(\sqrt p)\). Here are the geometric checks behind that assertion. On the base change \(k=-u^{-2}\), substitute \(x=uy\) to obtain the Fourier transform of the degree-three rational map \(Ry+Ny/(1-y^2)\). Its derivative numerator is \(Ry^4+(N-2R)y^2+N+R\), with four simple nonzero roots under the stated conditions and none at poles. The critical values are distinct and nonzero: two double preimages of a value would contradict degree three, and opposite critical points both mapping to zero would also do so. The three poles are simple. The geometric monodromy is \(S_3\) by connectedness and the simple transpositions. The trace after removing the constant part is a geometrically irreducible rank-two standard middle-extension sheaf. Its Fourier–Deligne transform is geometrically irreducible and lisse on \(\mathbb G_m\). Stationary phase at the distinct nonzero branch values yields ramification at infinity on the \(u\)-line, hence at \(k=0\) on descent. The tame twofold base change and bounded input degree give bounded conductor. Different nonzero translates have distinct unique finite singularities, even after an additive (linear Artin–Schreier) twist, so the correlation square-root estimate follows from Deligne's bound. At \(k=0\) the generic sum vanishes; individual exceptional evaluation points may be removed at bounded cost. References for the sheaf inputs: Laumon, *Publ. Math. IHÉS* 65 (1987), §2.4; Katz, *Travaux de Laumon*, Séminaire Bourbaki 1987–88, Théorèmes 2(4), 3 ([text](https://www.numdam.org/item/SB_1987-1988__30__105_0.pdf)); Katz, *Exponential Sums and Differential Equations*, §§7.4.2–7.4.4.

For ordinary bad primes (not \(N=R=0\)), classical rational Weil bounds give \(O(1)\) on \(k\ne0\) and at worst a \(\sqrt p\) spike at zero, so their completed correlations cost \(O(p)\). Common-zero primes cost \(O(\sqrt p)\) pointwise and \(O(p^2)\) for a correlation. The primes 2 and 3 contribute only constant factors.

### Shift estimate and averaged bad primes

For generic integer \((n,r)\) with \(n r(r-n)(n+8r)\ne0\), set
\(g=(h,n,r),\ D=(h/g,n r(r-n)(n+8r))\), and write \(g_i,D_i\) for the parts in \(h_i\). By CRT the global pointwise bound is \(T^\varepsilon\sqrt{gD}\); the \(h_2\) completed correlation at nonzero shift \(d\) is
\[
\ll T^\varepsilon \sqrt{h_2}\sqrt{(h_2,d)}\sqrt{D_2}\,g_2^{3/2}.
\]
Apply shifted Cauchy/van der Corput to a \(k\) progression modulo \(w\), of length \(J\asymp T^3/w\), using \(L\asymp J/h_1\) shifts by \(h_1\) in the progression index (shift \(wh_1\) in \(k\)). The \(h_1\) factor is unchanged by these shifts, with its supremum cost \(\ll T^\varepsilon\sqrt{g_1D_1}\). Complete the \(h_2\) shifted correlations and use
\(L^{-1}\sum_{1\le v\le L}\sqrt{(h_2,wh_1v)}\ll T^\varepsilon\)
by divisor expansion. The diagonal costs \(J^2g_2D_2/L\) inside the squared estimate. Thus the progression estimate is
\[
\ll_\varepsilon T^\varepsilon J\sqrt w\, T^{-\zeta}g^{3/4}D^{1/2},\qquad
\zeta=\min((3-\kappa)/2,\kappa/4)\ge\delta/4.
\]
Choose \(\omega=\delta/100\), so \(J/h_1\) grows and all these estimates are uniform.

**Important averaging simplification:** reverse the nonnegative absolute sums over \(h\) and the centered dual pair. Fix any generic pair \((n,r)\) and \(P_*=nr(r-n)(n+8r)\ne0\). Squarefreeness gives coprime \(g,D\) with \(g\mid (n,r)\), \(D\mid P_*\), \(gD\mid h\). Hence
\[
\sum_{h\asymp H} g^{3/4}D^{1/2}
\ll H\sum_{g\mid(n,r),D\mid P_*} g^{-1/4}D^{-1/2}
\ll_\varepsilon HT^\varepsilon.
\]
The selected factorization restriction only reduces the sum. Centered dual bounds \(N_0\asymp Tw\), \(R_0\asymp T^2w\) are uniform in \(h\), so the total generic bad-prime weight is \(\ll H N_0R_0T^\varepsilon\). This avoids a rank-one lattice loss in an estimate for individual \(h\).

Combining the two Poisson prefactors \(w^{-2}\), the \(w^2\) residue classes, the probe coefficient \(w\), progression estimate and the averaged weight gives generic contribution \(\ll T^{12-\zeta+\varepsilon}w^{5/2}\). On the exact exceptional integer lines \(r=0,r=n,n+8r=0,\ n\ne0\), use the bound \(\ll T^\varepsilon \sqrt{(h,n)}\sqrt{(h,k)}\). The sum of \(\sqrt{(h,k)}\) over a \(k\) progression is \(\ll T^\varepsilon(J+\sqrt K)\ll T^\varepsilon J\), by divisor expansion and positive \(k\ll K\); \(\sum_{0<|n|\le N_0}\sqrt{(h,n)}\ll T^\varepsilon N_0\). With the same prefactors the exceptional contribution is \(\ll T^{10+\varepsilon}w\). Since \(w\asymp P^2\) and \(\zeta\ge\delta/4\), these, the zero mode, and \(W/P\) all give the stated strict saving.

## II. Factorable t, irrespective of h

Suppose \(t=t_1t_2,\ (t_1,t_2)=1,\ t_2\) squarefree, \(t_1\asymp T^\kappa\), \(3+\delta\le\kappa\le4-\delta\), \(0<\delta<1/2\). No squarefree assumption on \(t_1\) or \(h\); select one factorization per \(a,k\). We show \(N_{t,\mathrm{fac}}\ll_{\delta,\varepsilon} T^{12-\delta/100+\varepsilon}\).

Complete the \(Q\)-sum instead, using \(hQ\equiv a\bmod t\), \((h,t)=1\), and
\(G=(hQ-a)^2+4at(hQ-a)-4t^2Q=t^2\Delta\).
If a probe divides \(t\), its character of \(G\) is zero on all candidates. For \((t,w)=1\), Poisson modulus \(tw\), prefactor \(Q_0/(tw)\asymp1/(Tw)\), dual \(|n|\lesssim Tw\), phase \(e_t(na\overline{hw})\). The coefficient \(C_w(h)=\sum_{v\bmod w}\chi_w(G(v))e_w(n\bar t v)\) is periodic mod \(w\); mask \(h\) nonunit mod the probes. The zero dual gives the same discriminant-root estimate \(T^{12+\varepsilon}/w\), since its quadratic discriminant is \(16t^2[(t-ha)^2+ha]\). For the others \(|C_w|\le w\) suffices. One can improve to \(O(\sqrt w\sqrt{(n,w)}\,T^\varepsilon)\): when the local twist is nonzero, complete the square and parametrize \(z^2=y^2-d\) by \(y+z=u,\ y-z=d/u\), yielding a Kloosterman sum. If \(d=0\), the twisted quadratic character is 1 except one hole and has modulus 1. CRT then proves the bound.

Split \(h\) into \(w\) classes, progression length \(J\asymp T^6/w\). The inverse phase splits into periodic factors modulo \(t_1,t_2\), zero on nonunits. Shift by \(t_1\) in progression index, \(L\asymp J/t_1\), and remove the periodic \(t_1\) factor by Cauchy. For any prime \(p\mid t_2\), the shifted phase is a linear twist of \(c(1/x-1/(x+d))\) up to units. If \(p\nmid nd\), two distinct simple poles give \(O(\sqrt p)\) by rational Weil; otherwise use \(O(p)\). CRT gives completed correlation \(\ll T^\varepsilon\sqrt{t_2}\sqrt{(n,t_2)}\sqrt{(d,t_2)}\), and the shift average of the last factor is \(T^\varepsilon\), since \((wt_1,t_2)=1\). Diagonal \(J^2/L\) and the correlations yield
\[
\ll T^\varepsilon J\sqrt w T^{-\zeta'}(n,t_2)^{1/4},\quad
\zeta'=\min((6-\kappa)/2,(1+\kappa)/4)\ge1+\delta/4.
\]
Average over nonzero \(n\) by divisor expansion, \(\sum_{0<|n|\le N_0}(n,t_2)^{1/4}(n,w)^{1/2}\ll T^\varepsilon N_0\) because \((t_2,w)=1\). Summing the fixed \(a,k\) choices, \(w\) classes, and dual factors gives \(\ll T^{13-\zeta'+\varepsilon}w\) using the improved probe coefficient (or \(T^{13-\zeta'+\varepsilon} w^{3/2}\) trivially). Set \(P=T^{\delta/100}\) as above.

## Scope

The two results are unconditional, restricted to the stated factorable sectors and critical scales, not global. The complementary sector has no guaranteed balanced divisor of either modulus; it can include rough numbers or small-cofactor times a large prime. For example \(h\) odd forces \(t\) even for actual tuples, but this does not force any medium divisor of \(t\). No power saving for the joint complement is supplied here, and no new exponent below \(12/35\) follows.
