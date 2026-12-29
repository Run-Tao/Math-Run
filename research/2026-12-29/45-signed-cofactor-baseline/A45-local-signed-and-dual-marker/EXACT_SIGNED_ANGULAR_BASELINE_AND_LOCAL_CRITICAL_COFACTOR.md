# A45. Exact signed angular baseline, actual local cofactor cancellation, and the dual-marker sign geometry

**Status.** This independently proves the exact ordinary angular baseline for **every interior cofactor threshold**, including signed parity, via true *ordinary integer* divisor sums rather than a conjectural prime model. Combining A44's actual absolute conditional tails with F15's local fixed-compact-profile theorem yields actual signed polynomial-critical cofactor cancellation at \(o(N\mathfrak S(N))\) precision outside a sparse exceptional set in **every** window of length at least \(N^{1/3+\epsilon}\) (fixed tolerance). The F12 trade changes the broad marker test by an exact \(-1/2\) in that normalization, so this is an actual distinguishing signed estimate on the good targets. It does not give the sign on a prescribed exceptional target. Finally we identify an exact positive-sign subregion of a genuine F16-type dual marker; its existing lower count is not known to have the requisite triple layer.

## 1. Ordinary signed and unsigned angular integrals

For fixed \(0<s<1\), let \(R_{j,s}(x)\) be the homogeneous normalized ramp of D11 on the ordered simplex \(d\mu_j\), with \(\mu_1\) the unit point \(x=1\), \(R_{1,s}=s\). Then
\[
 \boxed{\quad
  \sum_{j\ge1}\int R_{j,s}(x)d\mu_j=1,\qquad
  \sum_{j\ge1}(-1)^j\int R_{j,s}(x)d\mu_j=0 .
 \quad}\tag{45.1}
\]
Both series are absolutely convergent, locally uniformly in \(s\in(0,1)\), by D11 (2) and the weighted Cauchy argument of A44 (44.1). We prove the values independently below; they are not assumed random-prime-phase laws. In particular (45.1) says the two parity sums each equal \(1/2\) for the *ordinary angular template*, not that every reflected-prime target has this split.

### 1.1 Uniform ordinary coprime Möbius bound

Put \(X\to\infty,\ L_X=\log X,\ell_X=\log L_X\). The classical zeta zero-free region implies \(M(Y)=\sum_{m\le Y}\mu(m)\ll Y e^{-c\sqrt{\log Y}}\). For polynomial moduli \(Q\le X^C\) and \(Y\ge X^\eta\) with fixed \(\eta>0\), we have unconditionally
\[
  \sum_{m\le Y,(m,Q)=1}\mu(m)=O_{A,C,\eta}(Y L_X^{-A})
     \quad\text{for every fixed }A. \tag{45.2}
\]
To see this, the exact Dirichlet convolution is
\(\mu\,1_{(\cdot,Q)=1}=\mu*1_{Q\text{-smooth}}\), where the second factor permits all powers of primes dividing \(Q\) and no other primes. On the convolution indices \(k\le\sqrt Y\), use the Mertens bound at \(Y/k\), and \(\sum_{k\ Q\text{-smooth}}1/k=Q/\phi(Q)\ll_C(1+\ell_X)\). On \(k>\sqrt Y\), use the trivial bound \(|M(Y/k)|\le Y/k\) and Rankin with \(\varepsilon=1/(10\ell_X)\):
\[
 \sum_{k>\sqrt Y,\ Q\text{-smooth}}1/k
 \le Y^{-\varepsilon/2}\prod_{p|Q}(1-p^{-1+\varepsilon})^{-1}.
\]
For \(p\le L_X^2\) the extra factor \(p^\varepsilon\le e^{1/5}\), so the logarithm of this product on small primes is \(O(1+\log\ell_X)\) by Mertens. Above \(L_X^2\) there are \(O_C(L_X/\ell_X)\) primes dividing \(Q\), each contributing \(O(L_X^{-2})\) to the product logarithm. Hence the product is \((1+\ell_X)^{O_C(1)}\), while \(Y^{-\varepsilon/2}\le \exp(-\eta L_X/(20\ell_X))\). This proves (45.2), including differences of two prefixes at comparable polynomial lengths. No Dirichlet GRH is needed.

### 1.2 Signed ordinary rough ramp mean

Fix \(0<c<d<1\), \(J_X=[cX,dX]\) and \(y=\exp(L_X^\sigma)\), \(0<\sigma<1\) fixed. Use \(F_t(m)=\sum_{v|m}\mu(v)(t-\log v)_+\), \(R_y(m)=1_{m^->y}\). We claim
\[
       \sum_{m\in J_X}\mu(m)R_y(m)F_{s\log m}(m)=O_A(XL_X^{-A})
             \tag{45.3}
\]
for fixed interior \(s\). The squarefree restriction is already automatic through \(\mu(m)\). Expand roughness by adjacent Bonferroni at degree \(k=O_A(\ell_X)\); all retained \(w|\Pi_y\) have size and number \(X^{o(1)}\). The rough omission is arbitrary-log small in this weighted sum, since \(|F_t|\le L_X\tau(m)\); summing multiples of omitted squarefree \(w\) with \(\tau(m)\) costs \(\ll X\tau(w)L_X/w\). The degree factorial tail with \(\tau(w)=2^{\omega(w)}\) is arbitrary log-small after enlarging the cutoff constant. For retained ramp divisor \(v\le X^s\), squarefree by \(\mu(v)\), set \(l=[v,w]\). Then \(m=l j\), \(\mu(m)=\mu(l)\mu(j)\) on \((j,l)=1\), and zero otherwise. The \(j\)-interval lies at length scale \(X/l\ge X^{1-s-o(1)}\), and the ramp weight \((s\log(lj)-\log v)_+\) is monotone, with total variation plus sup \(O(L_X)\). Use (45.2) by partial summation. The error can be summed over all retained \(v,w\) **with reciprocal lcm budget**:
\[
 \sum_{v\le X^s,w|\Pi_y}\frac1{[v,w]}
    \le O(L_X)\sum_{w|\Pi_y}\frac{\tau(w)}w
    \ll L_X^{O(1)} .
\]
Here split \(v=v_1v_2\), \(v_1|w\), \(v_2\perp w\); then \([v,w]=wv_2\). The \(w\)-sum is bounded by the Euler product \(\prod_{p\le y}(1+2/p)\). Do not multiply an absolute log-small bound by the \(X^{o(1)}\) number of \(w\)'s. This proves (45.3).

### 1.3 Unsigned ordinary rough ramp mean

We also prove
\[
       \sum_{m\in J_X}\mu^2(m)R_y(m)F_{s\log m}(m)
             =|J_X|+O_A(XL_X^{-A}), \tag{45.4}
\]
with \(|J_X|=(d-c)X\) interpreted as interval length (integer rounding harmless). Expand the rough mask as above and the squarefree identity \(\mu^2(m)=\sum_{j^2|m}\mu(j)\), truncating \(j\le L_X^{C_A}\) by the fixed divisor-moment tail. The retained moduli \([v,w,j^2]\le X^{s+o(1)}\) and number of indexed terms \(X^{s+o(1)}\) permit the elementary integer progression count with rounding error \(O(1)\), after partial summation against the monotone \(O(L_X)\) ramp. Thus only the interval integrals divided by the lcm remain, with arbitrary-log error. No BV or prime distribution in a progression is used in this ordinary argument.

For squarefree \(l=[v,w]\), the aggregate absolute \(j\)-tail is legitimate because
\[
  1/[j^2,l]=(j,l)/(j^2 l).
\]
Writing \(v=v_1v_2\), \(v_1|w\) and \((v_2,w)=1\), the sum over \(v_2\le X\) of \((j,v_2)/v_2\) is \(O(\tau(j)L_X)\) by the divisor-gcd expansion. The remaining \(w\)-factor sum \(\sum_{w|\Pi_y}\tau(w)(j,w)/w\le3^{\omega(j)}L_X^{O(1)}\). Multiplying the \(O(L_X)\) ramp bound, the absolute \(j\)-tail is a polylog factor times a fixed divisor-moment sum over \(j> L_X^{C_A}\) with weight \(j^{-2}\), converging with a power gain. Extend \(j\) to infinity.

The exact ordinary local squarefree Euler identity is
\[
 \sum_j\frac{\mu(j)}{[j^2,l]}
    =C_0 a_o(l),\quad C_0=\prod_p(1-p^{-2}),\quad a_o(p)=1/(p+1)
\]
on squarefree \(l\). Indeed for \(p\mid l\) the local factor is \(1/p-1/p^2\), ratio \(1/(p+1)\) to \(1-1/p^2\). For fixed \(w\) separate \(v=v_1v_2\), \(v_1\mid w,\ (v_2,w)=1\). The integral main equals
\[
 C_0\sum_{w\ {\rm retained}}\mu(w)a_o(w)
       \int_{J_X}\sum_{v_1|w}\mu(v_1)
                T^o_w(e^{s\log x}/v_1)\,dx ,
 \quad
 T^o_Q(z)=\sum_{v\le z,(v,Q)=1}\mu(v)a_o(v)\log(z/v).
\]
For \(Q\le X^C,\ z\ge X^{\eta}\) the ordinary variant of B42's integrated Mertens lemma gives
\[
   T^o_Q(z)=H^o_Q(0)+O_{A,C,\eta}(L_X^{-A}),\qquad
 \prod_{p\nmid Q}(1-a_o(p)p^{-w})=\zeta(1+w)^{-1}H^o_Q(w).
\]
Here the local \(H^o\) coefficient at \(p^r,\ r\ge1\) is \(p^{-r}\) if \(p|Q\), and \(p^{-(r-1)}/[p(p+1)]\) otherwise, all nonnegative. Its sum at zero is \(O_C(1+\ell_X)\); at \(w=-1/(10\ell_X)\) it is \((1+\ell_X)^{O_C(1)}\), by precisely the small/large divisor-prime split in (45.2) and absolute convergence of the other factors. The classical base integrated Mertens
\[
 T_0(z)=\sum_{n\le z}\frac{\mu(n)}n\log(z/n)
       =1+O(e^{-c'\sqrt{\log z}})
\]
follows from the zeta zero-free Mertens bound by partial summation (B42 §3): \(\sum_{n≤z}\mu(n)/n\to0\) with exponential-square-root decay; integrating \(dz/z\) gives limit \(\lim_{w\downarrow0}1/(w\zeta(1+w))=1\). Convolve \(T_0(z/n)\) with \(H^o_Q\) coefficients, splitting at \(\sqrt z\) and using the above Rankin tail; this proves the displayed uniform lemma. Here all \(e^{s\log x}/v_1\ge X^{s-o(1)}\), and each \(w\) is subpower. For \(w\ne1\) the common constant cancels by \(\sum_{v_1|w}\mu(v_1)=0\), with errors paid by \(\sum_w a_o(w)\tau(w)\ll L_X^{O(1)}\). The empty \(w\) coefficient is \(C_0 H^o_1(0)=1\), because the ordinary local factors of \(H^o_1(0)\) are \(p^2/(p^2-1)\). This proves (45.4).

### 1.4 Pass to the angular integrals

For a fixed cofactor order \(j\) and fixed compact normalized simplex region \(x_i\ge\varepsilon>0\), the ordinary prime-factor radial PNT gives
\[
 \sum_{\substack{m\in J_X,\ \mu^2(m)=1\\\omega(m)=j,\ x_i\ge\varepsilon}}
           F_{s\log m}(m)
     = |J_X|\int_{x_*\ge\varepsilon}R_{j,s}\,d\mu_j+o(X).
\]
All these objects are automatically \(y\)-rough for large \(X\). To justify the ordinary PNT transfer independently, use full multiplicative cells of ratio \(1+\rho\), \(\rho=e^{-\ell_X^3}\). Every factor on this compact region is at least \(X^{\varepsilon/2}\); the ordinary zero-free PNT asymptotic for each cell is uniform with relative error \(O(\rho^{-1}L_X^C e^{-c_\varepsilon\sqrt{L_X}})\), simultaneously over the \(\exp(O_j(\ell_X^3))\) cells. The continuous measure is \((1/j!)\prod dp_i/\log p_i=e^r dr/r\,d\mu_j\), \(r=\log m\). The degree-one ramp contributes \(r R_{j,s}\). Integrate \(e^rdr\) over the physical interval, giving \(|J_X|\); box boundaries are null in the angular Lebesgue measure and may be approximated by finite inner/outer cells. Ordered tuples divided by \(j!\) match squarefree integers; repeated polynomial-sized primes cost \(O(XL_X/X^{\varepsilon/2})\) at fixed \(j\) since \(p^2|m\) and the divisor tuple multiplicity is bounded by \(j!\). A fixed compact sign factor \((-1)^j\) stays constant.

To remove the compact cutoff and fixed-order restriction use the **ordinary analogue of A44 (44.1)**. The positive arithmetic grid transfer now uses plain PNT products (no reflected-prime sieve or singular series), so it is even simpler than D9/D11: high actual \(j>C_A\ell_X\) is deleted directly via \(|F|\le L_X2^j\) and \(\sum_{m\le X}4^{\omega(m)}\ll X L_X^3\); retained positive whole-cell weights use the same Lipschitz oscillation and ordinary product integrals as D11. For genuine rough factors at least \(y\), PNT is uniform on the above grid since \(y=e^{L_X^\sigma}\) and \(\rho^{-1}=e^{\ell_X^3}\). In the upper estimate repeated factors may be allowed, as it is a positive sum. The resulting true ordinary absolute error from \(j\ge K\) or \(x_*\le\varepsilon\) is
\(O(X[(138/125)^{-K/2}+\varepsilon^{1/20}])+O_A(XL_X^{-A})\), by A44 (44.1); the same bound holds on the angular side. Choose large fixed \(K\), small fixed \(\varepsilon\), then let \(X\to\infty\), followed by arbitrarily small fixed tail tolerance. Apply (45.3) and (45.4), with these actual and continuous tail bounds, to prove (45.1). In particular no summation of uncontrolled fixed-\(j\) asymptotics was used. The signed result follows from true ordinary Möbius cancellation, not from an assertion that the F7 \(L^2\) isometry alone implies an \(L^1\) identity.

## 2. Actual local signed critical cofactor cancellation

Let \(V(M)\) be the A44 polynomial-marker signed critical cofactor sum with fixed bounded continuous marker test \(\Xi(\log p_1/\log M,\ldots,\log p_r/\log M)\), fixed exponent boxes of total upper sum \(B<1/2\), and fixed central radial interval \(I_M=[c_1 M,d_1 M]\). Initially restrict \(P=M-n\) to the true unit squarefree rough support \(P^->\exp((\log M)^\sigma)\). The signed factor is \(\mu(h)\) with \(h=P/u\) and ramp \(F_{\frac12\log P-\log u}(h)\). The original rough unmarked version differs only by \(o(M\mathfrak S(M))\) pointwise by the absolute marked deletion (44.3).

For any fixed cofactor order \(j\) and compact factor geometry \(x_*\ge\varepsilon\), the normalized physical weight in the sum (after removing \(\log n\,\log P\)) is a fixed bounded Riemann-integrable angular profile:
\[
 (-1)^j\sum_{\text{labeled marker choices}}
    \Xi(\boldsymbol\beta)\,(1-\textstyle\sum\beta_i)
       R_{j,s(\boldsymbol\beta)}(\text{cofactor angles}),\qquad
 s(\boldsymbol\beta)=\frac{1/2-\sum\beta_i}{1-\sum\beta_i}.
\]
For finite \(j\) every full factor angle is bounded below on this profile, since the marker exponents have fixed positive lower endpoints and the cofactor has fraction at least \(1-B\) of the total log. Marker coordinates \(\log p/\log M\) can be replaced in compact angular tests by \(\log p/\log P\); their differences are \(O(1/\log M)\) in the central radial interval. Enlarge or shrink fixed marker box boundaries by arbitrarily small neighborhoods and use the compact inner/outer step tests, or fixed continuous \(\Xi\) by uniform continuity. The only discontinuity surfaces of our cutoffs have angular measure zero.

F15's actual local fixed-compact-profile theorem therefore applies to every such finite test simultaneously on a common good subset of any window
\[
          X<M\le X+\mathcal H,\quad X^{1/3+\epsilon_0}\le\mathcal H\le X^{.9}.
\]
A fixed central radial cut in \(n/M\) causes no change: in F15's companion \(P\)-sum one may restrict the physical \(P\)-interval, replacing its endpoints \(M\) by \(X\) at the outset at a uniform cost \(O(\mathcal H\log^2 X)=o(X)\) (only \(O(\mathcal H)\) boundary integers, bounded fixed compact profile). Its model radial integral then has length \(|I_M|+o(M)\). The dyadic prime-side truncations and arbitrary companion transfer remain the F15 proof. For each fixed tolerance, the exceptional even targets number \(O_A(\mathcal H/(\log X)^A)\), with dependence on that tolerance and the finite fixed profiles.

In its angular model main, label the \(r\) marker exponents \(\beta_i\) and split the cofactor angles by remaining mass \(1-\sum\beta_i\). The angular Jacobian on the cofactor equals \(1/(1-\sum\beta_i)\) (the \(j-1\) simplex independent coordinates scale by this mass while the product denominator uses \(j\) factors); the ramp weight \(1-\sum\beta_i\) cancels it. The labeled-marker multiplicity leaves the ordinary ordered cofactor measure \(d\mu_j\), since total ordered measure equals the fully symmetric measure divided by \((r+j)!\), followed by the \((r+j)_r\) marker-slot choices. The continuum integral of the finite profile is therefore
\[
 \int_{\prod[a_i,b_i]}\Xi(\boldsymbol\beta)
      \sum_{1\le j<K}(-1)^j
       \int_{x_*\ge\varepsilon} R_{j,s(\boldsymbol\beta)}\,d\mu_j
            \prod_i \frac{d\beta_i}{\beta_i}.
\]
By (45.1) the full series is zero at every such \(s\), and A44's uniform angular tails show that its finite-compact truncation tends to zero as \(\varepsilon\downarrow0,\ K\uparrow\infty\). Meanwhile (44.2) gives the same arbitrary fixed tolerance for the actual reflected-prime remainder **at every** target, independently of the local exceptional set. Choose \(K,\varepsilon\) for the prescribed tolerance, then apply the finite F15 collection on the common good targets. This proves the precise true signed statement:
\[
 \boxed{\quad
 |V(M)|\le \eta\,M\mathfrak S(M)
 \quad\text{for every even }M\in(X,X+\mathcal H]
       \text{ except }O_{\eta,A,\epsilon_0,\Xi}(\mathcal H/(\log X)^A)
 \quad}\tag{45.5}
\]
for each fixed \(\eta>0\), arbitrary \(A>0\), and all sufficiently large \(X\). (45.5) is unconditional on the rough (or rough+unmarked) support, by F15/A44. It does not assert an exceptional set uniformly over \(\eta\to0\) or every \(N\)-dependent profile. On the original full unmarked support, add A44 (44.4)'s absolute cofactor small-factor deletion; on the unrestricted full signed sample, add A44 (44.5)'s GRH amplified actual marked comparison. In particular these extensions do not silently make a GRH-free claim for the full nonrough marked signed sample.

The test directly distinguishes F12, with a sharp constant. Use \(r=1\) and the broad marker box
\[
        p\in[N^{1/25},N^{12/25}]=[N^{.04},N^{.48}],\qquad \Xi=1.
\]
It covers every altered F12 triple coordinate \(x_i\in[.048,.476]\), but **not** the semiprime complementary coordinate \(1-x_i\ge.524\), nor the removed prime atom at 1. In the balanced triple, the singleton marker's cofactor has two factors and parity \(+1\); in its semiprime image parity is \(-1\). Its conditional ramp in both is \(.5-x_i>0\), since the other factors cannot enter the active divisor threshold. Thus the signed marker-cofactor change per F12 transaction is exactly
\[
        -2\sum_{i=1}^3(\tfrac12-x_i)=-1 .
\]
F12's removed triple measure has mass \(1/2\), so the exact angular change is \(-1/2\), while the baseline is zero by (45.1). By (45.5) the corresponding **true** signed test on good targets is within arbitrarily small fixed tolerance of zero, at its real scale \(|I_M|\mathfrak S(M)\); the F12 reweighting of those objects produces an order-one negative change in the normalized signed moment (with the same central radial factor). This is an actual signed distinguishing estimate, not merely the algebraic trade. The modified model is not the true prime weight. The exceptional set can still contain every counterexample: no assertion of (45.5) at an adversarially chosen target follows from overlapping windows.

## 3. Exact large dual-marker sign geometry and the present F16 scope

There is a useful conditional arithmetic connection to F16's actual polynomial-rough two-marker counts. Let \(P=r q k\) be squarefree central, \(r,q\) distinct prime markers, \((r,P/r)\) coprime, with \(r\le N^{a_1}\), \(rq>N^D\), \(D>1/2\). Suppose \(k>1\) (the semiprime case excluded). Again the critical cofactor threshold is \(g=\frac12\log P-\log r\). Since \(\log(rq)> D\log N>\frac12\log P\), every divisor of \(P/r=qk\) containing \(q\) is too large to enter the ramp. Thus the exact signed contribution on this region is
\[
    \mu(P/r) F_g(P/r)=-\mu(k)F_g(k). \tag{45.6}
\]
If the stronger \(D>1/2+a_1\) holds, then \(\log k=\log P-\log(rq)<g\) uniformly, since
\(\frac12\log P+\log r\le(1/2+a_1)\log N<D\log N\).
For all divisors \(d|k\) the ramp is now affine, so \(F_g(k)=\sum_{d|k}\mu(d)(g-\log d)\). For squarefree prime \(k\) it is \(\log k\); for \(k\) with at least two distinct primes the affine Möbius sum vanishes. Therefore on this genuine super-half dual-marker region
\[
 \boxed{\quad \mu(P/r)F_g(P/r)=
         (\log k)\,1_{k\ {\rm prime}}\ge0
           \qquad(k>1,\ D>1/2+a_1).
 \quad}\tag{45.7}
\]
For the semiprime \(k=1\) the value would instead be \(-g\), so excluding that case is essential. The indicator \(1_{k\ {\rm prime}}\) here is exact, not a parity heuristic. If one could show an actual triple-layer lower count in this region, it would directly give a nonnegative and quantitatively positive component of the F12-separating signed test. For example the real condition that all prime factors of \(P\) are \(\ge N^\gamma\) and \(1-D<2\gamma\) would force \(k>1\) to be prime (because \(k<N^{1-D}\)), and such a lower count would suffice. If a lower count merely gives arbitrary factor multiplicity \(k\) composite, its contribution to (45.7) is zero, **not** a signed gain.

F16's actual forthcoming positive count as communicated by its author has polynomial roughness \(\gamma=1/60\), marker \(r\in[N^{.190},N^{.192}]\), \(rq>N^{.530}\), and \(P\) squarefree with \(3\le\Omega(P)\le30\); the more general product interval has width \(>3/8\). It makes (45.6) available for its actual sample, but neither \(D>1/2+a_1\) in the explicit window nor a one-prime assertion about the remainder \(k\) is provided. In a general eligible width window, (45.7) would apply if \(a_1<1/8\) and \(1/2+a_1<D<5/8\) (and if F16's other parameters are verified at that choice). This geometry alone cannot force the actual lower count to reside in the triple sublayer; \(1-D<2\gamma\) fails at the presently small \(\gamma\). Thus there is no asserted F16 strict signed gain. It identifies precisely the additional real factor information needed to turn a super-half dual-marker positive *count* into a favorable signed contribution, without treating higher cofactor orders as triples.

## Boundaries

We have proved a true local signed critical theorem and a sharp separating angular constant, and isolated a positive-sign coupling geometry for a possible actual dual-marker lower count. The pointwise signed estimate at an arbitrary exceptional target remains missing. Neither the ordinary Möbius identity (45.1), nor the strong local density of good targets (45.5), nor a dual-marker count which may lie entirely in higher orders proves the sign of the remaining Goldbach target.

## Machine scope

The finite exact companion checks the ordinary squarefree Euler ratios, coprime Möbius convolution identity, F12 signed difference constant with integer surrogate exponents, and the dual-marker parity truncation identity. It does not certify the classical zero-free inputs or F15/D11 estimates.

Actual V8 execution: `PASS exact A45 checks: 132705`.
