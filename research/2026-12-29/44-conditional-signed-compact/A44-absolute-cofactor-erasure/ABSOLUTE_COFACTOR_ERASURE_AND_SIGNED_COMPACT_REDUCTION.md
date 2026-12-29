# A44. Actual absolute cofactor small-angle deletion and compact signed critical-layer reduction

**Status.** We complete the separation needed by A43's F12-discriminating signed cofactor test. The main new point is an unconditional **absolute**, all-order cofactor bound at noncentral angular thresholds: D11's weighted Fourier estimate deletes small angles and high factor order, uniformly after polynomial markers. In particular the entire marked part of A43's rough cofactor test (both signs) is \(o(N\mathfrak S(N))\). A separate direct adaptation of F2 deletes small factors on the *original unmarked* support, including nonrough integers; it uses the exact cofactor critical geometry \(u e^{g(P,u)}=\sqrt P\). Under the actual B46/B20/B23 amplified GRH comparison one can also delete the full nonrough marked signed part. Thus the full polynomial-critical signed cofactor problem reduces to finitely many compact genuine almost-prime layers. A43 provides an actual positive unsigned total on exactly these remaining layers, yielding coupled real signed/unsigned constraints. The parity sign of those compact layers is **not** solved.

## 1. Uniform noncentral angular tail and small-angle bound

Use D11 (2) with \(\beta=8/5,\ b=69/100\), valid uniformly for \(s\in[\eta,1-\eta]\):
\[
 \sup_s\sum_{j\ge2} b^j
      \int |R_{j,s}(x)|^2 \sum_{i=1}^j x_i^{-\beta}\,d\mu_j(x)
       \le C_\eta.
\]
Here \(R_{j,s}(x)=\sum_J(-1)^{|J|}(s-\sum_{i\in J}x_i)_+\) on the normalized cofactor simplex and \(x_*=\min x_i\). Recall D10's elementary \(\int x_*^\gamma d\mu_j\le\gamma^{-(j-1)}\) for \(\gamma>0\). Choose \(\beta_0=3/2\). The exact inequalities \(\beta b=138/125>1\), \(\beta_0b=207/200>1\) hold. Weighted Cauchy on the direct sum of angular simplices gives
\[
 \boxed{\begin{aligned}
 \sup_s\sum_{j\ge K}\int |R_{j,s}|d\mu_j &\ll_\eta (\beta b)^{-K/2}
                      &&(K\ge2),\\
 \sup_s\sum_{j\ge2}\int_{x_*\le\varepsilon}|R_{j,s}|d\mu_j
                  &\ll_\eta\varepsilon^{1/20}
                      &&(0<\varepsilon<1).
 \end{aligned}}\tag{44.1}
\]
Indeed the first follows by Cauchy with \(b^j x_*^{-\beta}\) and the resulting geometric \(\sum_{j\ge K} b^{-j}\beta^{-(j-1)}\). For the second, on \(x_*\le\varepsilon\), \(x_*^\beta\le\varepsilon^{\beta-\beta_0}x_*^{\beta_0}\); hence the second Cauchy factor squared is bounded by \(\varepsilon^{1/10}\sum_{j\ge2}b^{-j}\beta_0^{-(j-1)}\). These are **absolute** bounds for all cofactor orders, including the odd orders away from their midpoint; D10's even-center-only argument is not being applied to an arbitrary noncentral ramp. Cofactor order one has single angle \(1\), so it does not enter the small-angle condition for \(\varepsilon<1\).

## 2. Actual rough marker transfer and removal of all marked cofactor mass

Use A43's central \(I\), labeled fixed polynomial tuple product \(u\le N^B\) with \(B<1/2\), unit squarefree \(P=N-n\), \(h=P/u\), \(g=\frac12\log P-\log u\), and bounded marker \(\xi(u)\). Initially \(P\) is \(y\)-rough, \(y=\exp(L^\sigma)\), \(0<\sigma<1\). On the central interval \(\log h=(1-\beta_u)L+O(1)\), \(\beta_u=\log u/L\); thus \(s=g/\log h\) lies in a fixed compact interior interval independently of \(N\).

The same actual D9 box upper transfer as A43 §3 applies to positive weights \(|F_g(h)|\) restricted by either \(\omega(h)\ge K\) or \(\min_{p|h}\log p/\log h\le\varepsilon\). For clarity the small-angle threshold may vary with \(N\) down to a fixed negative power of \(L\), which is all we need. In every full multiplicative grid box, cofactor prime logs move by \(O(\rho)\), \(\rho=e^{-(\log L)^3}\), and \(\log h\asymp L\). Thus if the box meets the small-angle region it is contained in a region with angle threshold enlarged by \(O(k\rho/L)\), at most \(2\varepsilon\) when \(\varepsilon\) is fixed or at least a fixed negative power of \(L\). The absolute ramp itself has box oscillation \(O(k2^k\rho)\), so D9's super-log grid budget still applies. The high total order \(k>O_A(\log L)\) is deleted by the direct \(L^2\sum 4^{\omega(P)}\) tail, as before; within remaining orders label the fixed marker primes and divide cofactor permutations by \(j!\). Use \(|\xi|\le C\); no angular smoothness of \(\xi\) is needed for the positive upper bound.

In the resulting positive continuous integral condition on the marker log vector \(U_i=\log p_i\) and cofactor radius \(R=\log h\). Then \(s=(R-\sum U_i)/(2R)\) is independent of the cofactor angular variables, and is in the fixed compact range. The cofactor measure is \(e^R dR/R\,d\mu_j\); the degree-one weight contributes \(R|R_{j,s}|\). Apply (44.1) inside this outer integral. The remaining radial integral is \(O(N)\), and \(\prod_i\int_{a_iL}^{b_iL}dU_i/U_i=O(1)\). This proves the actual uniform estimates
\[
 \boxed{\begin{aligned}
 \sum_{\substack{P\ {\rm rough,sqfree},\,n\in I\\u\in\mathcal D,u|P,\ \omega(h)\ge K}}
       \Lambda(n)|\xi(u) F_g(h)|
    &\ll N\mathfrak S(N)(138/125)^{-K/2}+O_A(NL^{-A}),\\
 \sum_{\substack{P\ {\rm rough,sqfree},\,n\in I\\u\in\mathcal D,u|P,\
                       \min_{p|h}\log p/\log h\le\varepsilon}}
       \Lambda(n)|\xi(u) F_g(h)|
    &\ll N\mathfrak S(N)\varepsilon^{1/20}+O_A(NL^{-A}).
 \end{aligned}}\tag{44.2}
\]
Unit and avoidance masks may be added because the summands are genuinely nonnegative. We used the D9 unconditional actual box theorem, not a sum of D7 almost-all asymptotics. The constants are uniform in \(K\) and \(\varepsilon\) in the stated range; \(K\) may increase, since the direct integer tail is uniform as well. We do not claim an arbitrary exponentially tiny angle threshold with a grid error larger than that threshold.

For any original fixed-band marking scheme whose prime factors are at most \(\exp(L^\vartheta)\), \(\vartheta<1\), every marked prime factor lies outside the polynomial marker tuple \(u\) for large \(N\). If \(P\) has at least one such small marked factor, its cofactor has \(x_*\ll L^{\vartheta-1}\). Hence the entire rough marked part of the cofactor test is bounded by
\[
       O(N\mathfrak S(N)L^{-(1-\vartheta)/20})+O_A(NL^{-A})=o(N\mathfrak S(N)).
       \tag{44.3}
\]
This is unconditional and absolute, for marked or unmarked selections and either parity, including the F12-separating \(\mu(h)F_g(h)\) test. It goes beyond D13's center-only small-angle smoothing and does not invoke B20 on this rough support.

## 3. Direct unconditional deletion of nonrough small factors on the original unmarked support

We now remove the rough restriction **on the original unmarked subset** by adapting F2 rather than implicitly assuming its center-specific result for a cofactor. Suppose the original unit unmarked set is covered by \(L^{o(1)}\) configurations of forbidden primes \(\Pi\), all at most \(\exp(L^\vartheta)\), with \(E(\Pi)=\prod_{p\in\Pi}(1-1/p)\ll L^{-\delta_0}\) for fixed \(\delta_0>0\) (the F2/B28 hypothesis). Choose \(0<\sigma<\min\{\delta_0,1\}\), \(y=e^{L^\sigma}\). We claim
\[
 \sum_{\substack{n\in I,\ P\ {\rm unmarked,unit,sqfree}\\
                        u\in\mathcal D,u|P,\ P^-\le y}}
  \Lambda(n)|\xi(u)F_{g(P,u)}(P/u)|
       \ll N L^{-\min(\delta_0-\sigma,(1-\sigma)/2)+o(1)} .
 \tag{44.4}
\]
Every marker prime exceeds \(y\), so the small prime lies in \(h=P/u\). On central \(P\), \(h\ge cN^{1-B}\); if it has a prime \(\le y=N^{o(1)}\), it is composite. Let \(p<q\) be its two smallest prime factors (distinct by squarefreeness). The marker factors themselves are not used as those two primes.

The elementary upper-sieve estimates F2 §1 extend verbatim to both a \(\mathcal D'\)-free dyadic integer variable \(D\ge N^\kappa\) and the reflected progression \(n=N-Aj\), \(j\le J=N/A\ge N^\kappa\), where \(\kappa>0\) is any fixed constant, \(A\le N^{O(1)},(A,N)=1\). The only needed changes in F2's hypotheses are these positive-power lengths, so its proof uses sieve level \(J^{1/100}\), primes up to \(J^{1/800}\) (or the analogous \(D\)), still exceeding every prime in the subpower forbidden set \(\mathcal D'\); \(\log J,\log D\asymp_\kappa L\). Omitting primes dividing \(AN\) costs only fixed powers of \((1+\log L)\); the error \(J^{2/100}L^{O(1)}\) is negligible. In particular the actual weighted prime sum in \(j\), with \(j\) avoiding \(\mathcal D'\), is \(\ll (N/A)L^{o(1)}E(\mathcal D')\), and the harmonic count of \(\mathcal D'\)-free \(d\) in any such dyad is \(\ll E(\mathcal D')\). These are sieve bounds, not AP asymptotics beyond level \(1/2\).

Set \(\beta_1=(3+\sigma)/4<1,\ z_0=\exp(L^{\beta_1})\). If \(q\le z_0\), use \(h=pq m\) and pair the two smallest factors in the cofactor ramp:
\[
 F_g(h)=\sum_{d|m}\mu(d)K_{\log p,\log q}(g-\log d),\quad
 K_{a,b}(x)=x_+-(x-a)_+-(x-b)_++(x-a-b)_+.
\]
As in F2 this tent is supported on \(0\le x\le a+b\) and bounded by \(a\) when \(a\le b\). Here its divisor support is
\[
 e^g/(pq)\le d\le e^g=\sqrt P/u,\qquad
 A=u p qd=N^{1/2+o(1)},\quad
 d\ge N^{1/2-B-o(1)} .
\]
Both sieve lengths remain fixed positive powers since \(B<1/2\). This exact identity \(u e^g=\sqrt P\) is why the F2 two-factor geometry works despite the noncentral cofactor threshold.

For one forbidden-band configuration, split \(q\) into log-dyadic bins \(B_0\le\log q<2B_0\). The remaining \(m\) and both factors \(d,j=m/d\) avoid \(\mathcal D'=\Pi\cup\{r<e^{B_0}:r\ \text{prime}\}\); \(E(\mathcal D')\ll\min(L^{-\delta_0},(1+B_0)^{-1})\), not the product of those two dependent bounds. The range of \(d\) has \(O(1+B_0+\log L)\) dyads (central \(P\) has bounded log-width and \(u\) is fixed in the inner sum). For each \(u,p,q,d\), the actual reflected \(j\)-sieve gives \(N/(u p q d)L^{o(1)} E(\mathcal D')\); counting \(d\)'s superset in the dyads gives a second \(E(\mathcal D')\) factor, and tent weight at most \(\log p\). Summing over \(u\) costs only \(\sum_{u\in\mathcal D}1/u\ll1\), since fixed polynomial prime boxes have bounded harmonic masses. The sums over \(p,q\) are bounded by \(\sum_{p\le y}\log p/p\ll L^\sigma\), \(\sum_{B_0\le\log q<2B_0}1/q\ll1\). Thus the result per bin and configuration is
\[
  N L^{\sigma+o(1)}(1+B_0+\log L)
      \min(L^{-2\delta_0},(1+B_0)^{-2})
      \ll N L^{\sigma-\delta_0+o(1)}.
\]
All bins and forbidden configurations cost \(L^{o(1)}\). This estimate used the smallest pair in the cofactor to obtain the automatic roughness of \(d,j\), not arbitrary marker factors.

If \(q>z_0\), write \(h=p m\) with \(m\) \(z_0\)-rough. The single-pair difference gives \(|F_g(h)|\le(\log p)\tau(m)\) for **any** real \(g\); use the hyperbola \(m=dj,\ d\le\sqrt m\), losing factor at most 2. The effective modulus is
\[
 A=u p d\le\sqrt{u p P}\le N^{(1+B)/2+o(1)},\qquad J=N/A\ge N^{(1-B)/2-o(1)},
\]
still a fixed positive power. Drop forbidden-band restrictions for this upper bound. The same elementary sieve with all primes at most \(z_0\) excluded from \(j\) gives \(N/(u p d)L^{o(1)}/\log z_0\). The harmonic mass of all possible \(z_0\)-rough \(d\le\sqrt N\) is at most \(O(L/\log z_0)\) by the Mertens product. Summing the bounded marker harmonic mass and \(\log p/p\) yields \(N L^{1+\sigma-2\beta_1+o(1)}=N L^{-(1-\sigma)/2+o(1)}\). Proper first prime powers are negligible with fixed divisor moments; central restriction already imposed. This proves (44.4) on the actual unmarked set, unconditionally, including either sign of the cofactor ramp and any weight \(\mu(h)\).

## 4. Full nonrough marked signed comparison under GRH

For the complete signed cofactor test without a rough restriction, its original **marked** part can be deleted separately by B46's actual amplified comparison (GRH). We record the exact variable-threshold/marker adaptation; it cannot be replaced by the rough argument (44.3) on arbitrary nonrough marked products.

Use B46 admissible fixed bands \(0<\kappa<\vartheta<1/2,\ 2\vartheta+3\kappa<1\), band lower end \(f=e^{L^\kappa}\), and sufficiently large fixed \(K_0\). On the marked set the actual amplifier is the B21/B46 sum over \(A H'=P\), where \(A\) selects one prime per chosen \(K_0\) bands, with cofactor weight \(\rho_T(H')\) and exactness on the good squarefree band support. To avoid conflict with A43's shift \(H\), we label this amplified cofactor \(H'\). Every polynomial marker product \(u\) dividing squarefree \(P\) lies wholly in \(H'\), so \(h=P/u=A(H'/u)\). On squarefree \(P\), \(\mu(h)=\mu(A)\mu(H'/u)\); enforce \(\mu^2(H')\) on the cofactor side. Split each cofactor divisor into \(d=d_A d_{H'}\), \(d_A|A,\ d_{H'}|H'/u\). The critical log argument is
\[
 g(P,u)-\log d
   =\tfrac12\log A-\log d_A
       +\tfrac12\log H'-\log u-\log d_{H'} .
\]
Apply B46 §3.1's compact Fourier ramp expansion on the whole bounded-\(O(L)\) argument range, truncated at frequency \(N^5\), with \(L^1\)-norm \(O(L)\) and negligible uniform remainder. At each frequency \(\nu\) and each subset specifying \(d_A\), the prime-band side weight is
\(\mu(A)\mu(d_A)A^{i\nu/2}d_A^{-i\nu}\), multiplicative in selected primes, modulus at most one. The other factor, from the marker and cofactor side, is
\[
 \mu^2(H')\,\rho_T(H')\,1_{(H',N)=1}
    \sum_{u\in\mathcal D,u|H'}\xi(u)\mu(H'/u)
       (H'^{1/2}/u)^{i\nu}
         \sum_{d_{H'}|H'/u}\mu(d_{H'})d_{H'}^{-i\nu}.
\]
Its magnitude is \(O(\tau(H'))\) uniformly in frequency because the marker count is bounded. A rough mask, if wanted, splits multiplicatively between \(A,H'\) and does not change the bound. Cap the cofactor expression at \(L^D\) and divide by this fixed power so B20/B23's comparison applies to genuinely bounded arbitrary cofactors. The cap tail is paid by fixed divisor moments, as in B46; multiply later by \(L^D\), Fourier \(O(L)\), the fixed subset count and the polylog choices of \(T\), starting with arbitrary target negative log accuracy. Bad band squares (where the amplifier decomposition might share primes) cost \(O(N/f+N^{o(1)})\) objects, since \(A\) and \(H'\) can overlap only at such a band prime; \(\sum_{A,T}\rho_T(H')\le1\), and their \(\tau(P)\)-weighted mass is arbitrary-log small by Cauchy and divisor moments. No false squarefree identity is used on the bad support. Thus the real \(\Lambda(n)-\Lambda_w(n)\) marked signed cofactor sum is \(O_A(NL^{-A})\), uniformly on central \(I\).

The remaining signed Cramér model is also arbitrary-log small, both full and exact unmarked. In the original squarefree unit sum \(\mu^2(P)\mu(h)=(-1)^r\mu(P)\); one may replace that product by \((-1)^r\mu(P)\) identically when \(u|P\), and keep \((d,u)=1\) (non-squarefree contributions are then zero). Expand one actual cofactor \(F_g\) divisor with \(ud\le\sqrt P\), one optional unmarked/rough avoidance divisor \(v=N^{o(1)}\) using B46's exact occupancy inclusion-exclusion and Bonferroni truncation, and one Cramér divisor \(e_0\le N^{.01}\). Set \(l=[u,d,v]\le N^{1/2+o(1)}\), \(P=l j\), all \(l\perp N\). If \(e_0\) shares a prime with \(l\), no solutions; otherwise \(j\equiv Nl^{-1}\bmod e_0\). Squarefree parity becomes a bounded constant sign times \(\mu(j)1_{(j,lN)=1}\). The B46/B17 reciprocal GRH Möbius prefix bound is \((N/l)^{3/4}N^{.01}\) via the normalized character average of conductor \(\le e_0lN\le N^{1.51+o(1)}\). The variable ramp log is monotone in \(j\), bounded with total variation \(O(L)\), so partial summation applies. Summing combined marker-divisor products gives the safe aggregate
\[
 \sum_{u,d:\ ud\le\sqrt N}(N/(ud))^{3/4}
 \ll N^{3/4}\sum_{m\le\sqrt N}\tau(m)^r m^{-3/4}
 \ll N^{7/8+o(1)} .
\]
Here each \(m=ud\) has at most a fixed divisor-power number of labeled marker tuples; no separate factor \(N^B\) is inserted. Since \(v\) and its count are \(N^{o(1)}\), \(e_0\) count is \(N^{.01}\), and GRH loss \(N^{.01}\), the finite model sum has exponent at most \(7/8+.02+o(1)<1\). Large \(e_0\) tails are paid before the \(v\)-expansion by B46's smooth-part Rankin plus fixed divisor-moment bounds (ramp \(O(L\tau(P))\), fixed marker multiplicity). The avoidance truncation error is likewise paid globally by reciprocal factorial tails with fixed divisor moments, not multiplied by \(N^{o(1)}\) per \(v\)-tail. Hence the full model and its exact unmarked restriction are both \(O_A(NL^{-A})\), and so is their difference, the marked model.

Combining amplified comparison and model cancellation gives
\[
 \boxed{\quad
 \sum_{\substack{n\in I,\ P\ {\rm marked,unit}}}
     \Lambda(n)\mu^2(P)
       \sum_{u\in\mathcal D,u|P}\xi(u)\mu(P/u)F_g(P/u)
       =O_A(NL^{-A})
       \quad\text{under B46/B20/B23 GRH input} .
 \quad}\tag{44.5}
\]
Unlike (44.3), this covers even nonrough signed marked products, but is not unconditional or an absolute-value deletion. We do not infer the unsigned full nonrough marked estimate from (44.5).

## 5. Actual finite compact constraint for the F12-separating signed test

Write \(\mathcal C_{\varepsilon,K}\) for the actual original unmarked unit squarefree marker sample in the central interval with cofactor \(1\le j=\omega(h)<K\) and all normalized cofactor angles \(x_l\ge\varepsilon\). (For \(j=1\) this condition is automatic.) Let
\[
 U_j=\sum_{\mathcal C_{\varepsilon,K},\,\omega(h)=j}
                   \Lambda(n)\xi(u)F_g(h),\qquad
 E=\sum_{j\ {\rm even}}U_j,\quad O=\sum_{j\ {\rm odd}}U_j.
\]
On every such object \(\mu(h)=(-1)^j\). Combining (44.4), (44.2) (after restricting to rough), and (44.5), the full true signed test in §4 without the marked condition becomes
\[
 V_{\rm true}=E-O+
  O\!\big(N\mathfrak S(N)[\,\varepsilon^{1/20}+(138/125)^{-K/2}+L^{-c}\,]\big)
 \tag{44.6}
\]
under the indicated GRH marked comparison, where \(c>0\) is any fixed sufficiently small exponent allowed by (44.4), with arbitrary log errors absorbed. If only the full rough signed test is considered, (44.3) suffices in place of (44.5), hence the same compact reduction is unconditional. The compact sample above can equivalently omit the explicit rough mask for fixed \(\varepsilon>0\): all cofactor angles at least \(\varepsilon\), cofactor radius \(\asymp L\), and all marker primes polynomial, so \(P\) is automatically rough for large \(N\). Take \(K\) large and \(\varepsilon\) small *after* fixed accuracy; no illicit uniform convergence in infinitely many arbitrary prefix exceptions.

The same unconditional absolute deletions apply to the unsigned cofactor test on the unmarked support. The actual A43 main on rough+unmarked (or equivalently full rough followed by (44.3)) is explicit; thus
\[
 \boxed{\quad E+O=|I|\mathfrak S(N)\sum_{u\in\mathcal D}\xi(u)h_*(u)
    +O\!\big(N\mathfrak S(N)[\,\varepsilon^{1/20}+(138/125)^{-K/2}+L^{-c'}\,]\big).
 \quad}\tag{44.7}
\]
Here \(c'>0\) may also depend on the boundary smoothing in A43, \(c'<(1-\tau)/16\). This holds for the same actual compact unmarked sample, not a changed parity model. Equations (44.6)–(44.7) couple the finite true signed parity target to an explicit actual unsigned total at constant precision. In particular even and odd cofactor layers cannot vary independently in a putative exceptional sequence; their sum is fixed up to arbitrary prescribed error, and the F12-separating difference is the remaining unknown.

There are also explicit sign-part caps on every compact layer, not only a bound on the signed sum. For fixed nonnegative continuous marker test \(\Xi(\boldsymbol\beta)\), fixed \(\varepsilon,K\), and fixed macroscopic \(I\), put \(s(\boldsymbol\beta)=(1/2-\sum\beta_i)/(1-\sum\beta_i)\),
\[
 C_j^\pm=\int_{\prod[a_i,b_i]}\Xi(\boldsymbol\beta)
        \int_{x_*\ge\varepsilon}
              (\pm R_{j,s(\boldsymbol\beta)}(\mathbf x))_+\,d\mu_j
          \prod_i\frac{d\beta_i}{\beta_i}.
\]
Use D9 positive box transfer on either part of the ramp, label the marker tuple as in A43 and take angular regions compact. The log radius of \(P\) equals \(L+O(1)\) on \(I\), so the actual \(s\) differs uniformly by \(O(1/L)\) from \(s(\boldsymbol\beta)\); D11 or direct compact continuity controls this error. The radial measure integral over the physical central interval is \(|I|+o(N)\), since full boxes enlarge its endpoints by \(O(k\rho N)\), and marker grid boundaries by \(o(1)\) in log coordinates. Thus the true positive and negative contributions defining \(U_j\) are each at most \(4|I|\mathfrak S(N) C_j^\pm+o(N\mathfrak S(N))\). Dropping unmarked restrictions only increases this bound. Define \(C_{\rm e}^\pm=\sum_{j<K,\ j\text{ even}}C_j^\pm\), \(C_{\rm o}^\pm\) similarly, and \(c_\Xi=\int\Xi\prod d\beta_i/\beta_i\). On a fixed macroscopic \(I\), writing \(e=E/(|I|\mathfrak S(N))\), equations (44.7) and these caps give the actual finite-layer interval, up to \(O_{I}(\varepsilon^{1/20}+(138/125)^{-K/2})+o(1)\),
\[
 e\in [-4C_{\rm e}^-,\,4C_{\rm e}^+]
       \ \cap\
       [c_\Xi-4C_{\rm o}^+,\,c_\Xi+4C_{\rm o}^-],
 \qquad V_{\rm true}/(|I|\mathfrak S(N))=2e-c_\Xi+\text{same errors}.
 \tag{44.8}
\]
This is a non-tautological set of actual conditional signed/unsigned constraints at the critical marker level, with explicitly computable compact angular constants, though we do **not** assert this interval excludes zero or the F12 discrepancy. The cap factor 4 remains an upper sieve, never an asymptotic lower.

F12's balanced-triple trade changes the signed cofactor test at every singleton marker in its altered compact support: the triple's complementary two-factor cofactor has parity \(+1\), the added semiprime cofactor parity \(-1\), and the ramp on each is the same positive \(.5-x_i\). Thus for a nonnegative marker window of positive trade mass the signed angular change has fixed nonzero size. Equations (44.6)–(44.7) transfer this **actual test** to finitely many genuine compact unmarked layers with arbitrarily small fixed additive error before \(N\to\infty\); no marked ocean or arbitrarily many factors can hide an order-\(N\mathfrak S(N)\) discrepancy. The remaining needed estimate is a genuine signed constraint at that compact precision, not another leading unsigned angular moment. The F12 model only changes unmarked polynomial low-factor layers, so the marked cancellation itself cannot distinguish it. We have not proved that compact parity sign or Goldbach.

## Verification

The companion finite algebra tests check the two cofactor pairing geometry at exact integer log scale, the conditional hyperbola bounds in squared rational/integer form, the exact weighted-tail parameter margins, the amplified factorization of the formal Möbius/divisor algebra, and the signed layer interval arithmetic. They do not prove D9/D11 analytic estimates, GRH, or the remaining prime-pair inequality.

Actual V8 execution: `PASS exact A44 checks: 171818`.
