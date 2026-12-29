# A34: All-modulus critical diagonal law and actual long near-separation deletion

**Post-GRH status.** The fixed-power divisor restriction of A33 can be removed. We prove for **all even moduli \(N\)** (in fact the variance statement is valid for all integers \(N\to\infty\)) an additive-precision critical-scale diagonal/incoherent Gram baseline, and an independent actual **near-separation deletion** in the untwisted true-prime covariance: all terms with physical dual-product indices at distance at most \(H=N^{1-\varepsilon}\), except the explicit ordinary positive-congruence diagonal, have a power-small total. A second version gives \(H=N^{1-o(1)}\) with arbitrarily prescribed log-power small error. The key is an exact general primitive-conductor Gauss factorization whose missing-prime multiplier is a Ramanujan coefficient, not a single forced valuation. Its square has an exact Euler mass and logarithmic first moment. The remaining far-separation covariance is still unknown; this is not a pointwise ratios theorem, a relative covariance cancellation, or Goldbach.

## 1. Setup and theorem

Assume Dirichlet GRH, with the actual reflected-integral recovery and true-prime reduction of A28–A31. Fix real nonnegative nonzero \(f\in C_c^\infty((0,1))\) positive near \(1/2\), and \(C>1\). For \(N/C\le X\le N\), put \(T=XN\). Let \(F,F_0,F_1\) be A31's reciprocal Fourier, cosine and sine transforms, \(e_N(t)=\exp(2\pi i t/N)\), and
\[
 I_{e,0}=\int_0^\infty F_e(y)^2dy,\qquad
 I_{e,1}=\int_0^\infty(\log y)F_e(y)^2dy,\qquad
 K_N^{\rm loc}=\sum_{p\mid N}\frac{\log p}{p-1}.
\]
The scalar \(K_N^{\rm loc}\) is not the centered Ramanujan two-variable kernel of A28. Let \(\mathcal V_{N,e}(X;f)\) be the actual true-prime variance of A31 restricted to total parity \(e\in\{0,1\}\), retaining the full-family normalization; \(\mathcal V_N=\mathcal V_{N,0}+\mathcal V_{N,1}\).

The exact retained-conductor coefficients and the real far covariance \(\mathcal R_{N,e}^{\rm far}(T;H)\) are defined in §§2–3. We prove two versions.

**Fixed-power version.** For every fixed \(0<\varepsilon<1\), take \(H=\lfloor N^{1-\varepsilon}\rfloor\), retaining primitive conductors \(r\ge N^{1-\delta}\) with \(\delta=\varepsilon/16\). There is \(c=c(\varepsilon)>0\) such that, uniformly \(N/C\le X\le N\),
\[
 \boxed{\ \mathcal V_{N,e}(X;f)
    =2(\log T-K_N^{\rm loc}) I_{e,0}+2I_{e,1}
           +\mathcal R_{N,e}^{\rm far}(T;H)+O_{\varepsilon,f,C}(N^{-c}).\ } \tag{34.1}
\]
Here the far term includes only actual dual pairs with \(|z-z'|>H\) in the respective conductor's effective physical scale; the near contribution after extracting the positive diagonal is itself \(O(N^{-c})\), not merely dropped from a phase average.

**Long-block log-power version.** Fix any target \(B_0>0\). Set \(L=\log N\), for sufficiently large \(N\) set
\[
 R_*=\exp(A(\log L)^2),\qquad
 H_N=\left\lfloor\frac{\varphi(N)}
                    {R_*\,\tau(N)^2 L^B}\right\rfloor,\qquad
 A,B>B_0+4 .
 \tag{34.2}
\]
Retain \(r\) with \(N/r\le R_*\). Then (34.1) holds with \(H=H_N\) and additive error \(O_{B_0,f,C}(L^{-B_0})\). In particular \(H_N=N^{1-o(1)}\); the exact definition (34.2), including the \(R_*\), divisor and totient factors, matters. It is **not** an assertion that \(H_N\asymp N/L^B\).

In both versions the associated auxiliary phase-averaged block Gram \(\mathcal D_{N,e}(T;H)\) is also evaluated:
\[
 \boxed{\ \mathcal D_{N,e}(T;H)=2(\log T-K_N^{\rm loc})I_{e,0}
                           +2I_{e,1}+O(\mathcal E_N),\ } \tag{34.3}
\]
where \(\mathcal E_N\) denotes the corresponding power or log-power error. The even/odd diagonal baseline gap is the explicit negative constant of A32, and the two-scale baseline difference is explicitly positive. The far covariance in (34.1) is not estimated.

## 2. Exact local Gauss factor for an arbitrary primitive conductor

A31's actual true-prime norm has the full-family expression
\[
 \mathcal V_{N,e}(X;f)=\frac4{XN^2\varphi(N)}
 \sum_{\substack{\chi\bmod N,\ \chi\ne\chi_0\\\epsilon_\chi=e}}
 \left|\sum_{M\in\mathcal S_N}\sum_{\substack{l\nmid N\\l\ {\rm prime}}}
      G_N(M,\bar\chi)\chi(l)\log l\,F_e(Ml/T)\right|^2. \tag{34.4}
\]
The notation \(\mathcal S_N\) means integers supported only on primes dividing \(N\), including 1; \(l\) is an external prime. Schwartz decay gives ordinary absolute convergence. Every \(\chi\) in (34.4) is uniquely induced from a primitive \(\chi^*\bmod r\), \(r\mid N,\ r>1\). Put
\[
 R=N/r,\quad P=\prod_{\ell\mid N,\ \ell\nmid r}\ell,\quad R_0=R/P,
                          \quad T_r=T/R_0.
\]
The empty product is 1. \(P\) is squarefree, \((P,r)=1\), and \(R_0\) is an integer. The unit mask in the Gauss sum is imposed by inclusion-exclusion over \(d\mid P\), since \(\chi^*\) vanishes on nonunits modulo \(r\). On substituting \(a=db\), the complete inner character sum modulo \(N/d\) has \(R/d\) lifts of each residue modulo \(r\). Its geometric sum is zero unless \(R/d\mid M\); otherwise primitive Gauss evaluation gives
\[
 G_N(M,\bar\chi)
 =\tau(\bar\chi^*)\sum_{\substack{d\mid P\\ R/d\mid M}}
          \mu(d)\overline{\chi^*(d)}(R/d)\chi^*(Md/R). \tag{34.5}
\]
This is the same exact inclusion-exclusion as A31 (31.8), prior to its Dirichlet series summation.

Now analyze the coefficient for a fixed \(M\in\mathcal S_N\). For every prime dividing \(r\), \(d\) is a unit at that prime, and a nonzero summand requires its exponent in \(M\) to be exactly its exponent in \(R\): divisibility forces at least that exponent, and \(\chi^*(Md/R)\) forces the remaining factor to be unit. At any prime of \(P\), its exponent in \(R/d\) is either the full exponent in \(N\), or one less. Consequently the only possibly nonzero multipliers are precisely \(M=R_0 v,\ v\in\mathcal S_P\) (where \(\mathcal S_1=\{1\}\)). For these, \(R/d\mid M\) is equivalent to \(P/d\mid v\). Moreover \(\overline{\chi^*(d)}\chi^*(Md/R)=\chi^*(vP^{-1})\), since \(v,d,P\) are all units modulo \(r\). Thus the common factor pulls out of the finite sum and gives
\[
 \boxed{
 G_N(R_0v,\bar\chi)
   =R_0\tau(\bar\chi^*)\chi^*(vP^{-1})\, c_P(v),\qquad
 c_P(v)=\sum_{\substack{a\mid P\\a\mid v}}a\mu(P/a).
 }\tag{34.6}
\]
This proves the exact missing-prime **Ramanujan tail**, rather than forcing a fixed valuation at primes not dividing \(r\). Formula (34.6) includes \(P=1\), with \(c_1(1)=1\). At a prime \(\ell\mid P\) its local factor is \(-1\) when \(\ell\nmid v\) and \(\ell-1\) when \(\ell\mid v\), independent of exponent beyond the first. Consequently it is never zero on this support. In particular \(|c_P(v)|\le\varphi(P)\le P\).

For \(z=v l,\ v\in\mathcal S_P,\ l\nmid N\) prime (unique factorization), define
\[
 b_{r,e}(z)=c_P(v)\log l\,F_e(z/T_r)
\]
and zero on all other positive integers. These coefficients are real and supported on units modulo \(r\). The inner sum of (34.4) factors as
\(R_0\tau(\bar\chi^*)\chi^*(P^{-1})\sum_z b_{r,e}(z)\chi^*(z)\).
Since \(|\tau(\bar\chi^*)|^2=r\), \(N=rPR_0\), and \(XN^2=NT\), the actual normalized variance stratum is exactly
\[
 \boxed{\ \mathcal V_{r,e}(T)
  =\frac4{P T_r\varphi(N)}
      \sum_{\substack{\chi^*\bmod r\ {\rm primitive}\\\epsilon_{\chi^*}=e}}
                    \left|\sum_{z\ge1}b_{r,e}(z)\chi^*(z)\right|^2.\ } \tag{34.7}
\]
No primitive character has been given the full-family weight twice: conductor strata partition all characters, and the denominator remains \(\varphi(N)\). Each stratum is nonnegative. The factors \(P,T_r\) are **stratum-specific** and cannot be replaced by a single normalized variance without tracking them.

## 3. Actual untwisted near-separation deletion, with a quantitative bound

For units \(z,z'\) modulo \(r\), ordinary Möbius inversion over induced conductor divisors, with the parity projector \((1+(-1)^e\chi(-1))/2\), gives
\[
 \sum_{\substack{\chi^*\bmod r\ {\rm primitive}\\\epsilon_{\chi^*}=e}}
       \chi^*(z)\overline{\chi^*(z')}
   =\frac12\sum_{d\mid r}\mu(r/d)\varphi(d)
                  \{1_{d\mid z-z'}+(-1)^e1_{d\mid z+z'}\}. \tag{34.8}
\]
This formula includes \(d=1,2\) without any claim of equal parity-cardinality for those groups: on such groups \(1_{z\equiv z'}\) and \(1_{z\equiv-z'}\) coincide, and the formula correctly gives zero odd contribution. Thus a potentially nonzero primitive parity imbalance is already in the negative projector terms; no approximation of primitive parity counts has been made.

Extract the ordinary positive-congruence diagonal \(z=z'\), summed over **all** divisors including small ones. Its coefficient in (34.8) is \(\varphi^*(r)/2\), where \(\varphi^*(r)=\sum_{d\mid r}\mu(r/d)\varphi(d)\). Its normalized contribution to (34.7) is
\[
 \mathcal D_{r,e}^{+}(T)=\frac{2\varphi^*(r)}{P T_r\varphi(N)}
                                  \sum_z b_{r,e}(z)^2. \tag{34.9}
\]
The exact full character diagonal in a parity subfamily may differ from this ordinary part, but the difference consists of the negative-projector diagonal contributions and is included in the following near-error estimate.

Let \(1\le H\le N\) be an integer, with \(T_r\gg N\). Consider all actual pairs of positive integers with \(|z-z'|\le H\), after removing (34.9) from the positive term. We prove the stratum estimate
\[
 \boxed{\quad
 \big|\text{all remaining near terms of }\mathcal V_{r,e}(T)\big|
        \ll_f \frac{P\,\tau(r)(H+1)L^2}{\varphi(N)}
       \quad (T_r\asymp\text{ any scale between }N^{1+\eta}\text{ and }N^2)
 \quad} \tag{34.10}
\]
for any fixed \(\eta>0\) in this range; the constants may also depend on the scale lower constant. In the retained ranges here \(T_r\ge N^{2-\delta}/C\) or \(N^{2-o(1)}/C\), so this condition certainly holds. The same bound controls the sum of **absolute** expanded divisor contributions on any subset of the near region, with the ordinary positive diagonal excluded. This is useful also for cross-block near pairs.

Here are the elementary geometric counts with all weights included. The coefficient bound is
\[
 |b_{r,e}(z)|\ll_{f,D} P\log(2z)(1+z/T_r)^{-D}
\]
for every fixed \(D\), because the prime index \(l\le z\) and \(F_e\) is Schwartz. For \(z'\) with \(|z-z'|\le H\le N\ll T_r\), their decay scales are comparable: split \(z\le2T_r\) and the dyadic \(z\asymp 2^j T_r\), \(j\ge1\), where \(z'\) lies in a bounded enlargement of the same interval. In the first group both weights have logarithmic factors \(O(L)\); in a high group the product is \(O(P^2(L+j)^2(1+2^j)^{-2D})\) after enlarging a constant. We use counts on each dyad and sum with a fixed sufficiently large \(D\). This avoids a Fourier cutoff losing an extra positive power at the long-block scale.

For a divisor \(d\le2H\), each \(z\) has at most \(2H/d+1\) possible \(z'\) in either congruence class inside the near interval, up to an absolute harmless endpoint constant. Hence the product-weighted count for either sign is \(\ll P^2 T_r L^2(H/d+1)\). Multiplying by \(\varphi(d)\le d\) gives \(\ll P^2 T_r L^2(H+d)\ll P^2 T_r L^2(H+1)\). Here we take absolute values of the small-divisor contributions, including the negative terms where necessary; there is no invocation of Möbius sign cancellation.

For \(d>2H\), the positive congruence has no off-diagonal pair in this region. For the negative congruence there is at most one \(z'\) per \(z\) in its interval of length \(2H<d\). Moreover \(d\mid z+z'\) implies \(\operatorname{dist}(2z,d\mathbb Z)\le H\). On any initial interval \(z\le U\) or dyadic interval of length comparable to \(U\), the number of such \(z\) is \(O((U/d+1)(H+1))\): there are \(O(U/d+1)\) candidate multiples, and each permits \(O(H+1)\) successive integers \(z\). In our weight groups \(U\gg T_r\gg N\ge d\) (the first group takes \(U=2T_r\)), so the weighted dyadic sum gives \(\ll P^2 T_r L^2(H+1)/d\). Multiplication by \(\varphi(d)\le d\) again costs \(\ll P^2 T_r L^2(H+1)\). This estimate also covers any negative diagonal terms, even though \(d>2H\) cannot actually divide \(2z\) for a unit \(z\) here.

Sum these bounds over at most \(\tau(r)\) divisors and multiply the normalized coefficient \(2/(P T_r\varphi(N))\) from (34.7)–(34.8). The square of the local Gauss amplitude thus costs only the **single** factor \(P\) after normalization. This proves (34.10) with no conductor count or prime distribution input beyond the elementary coefficient bound.

Define the exact far covariance of the retained strata by
\[
 \mathcal R_{N,e}^{\rm far}(T;H)=
 \sum_{r\ {\rm retained}}\frac2{P T_r\varphi(N)}
 \sum_{d\mid r}\mu(r/d)\varphi(d)
 \sum_{\substack{z,z'\ge1\\|z-z'|>H}}
     b_{r,e}(z)b_{r,e}(z')
     \{1_{d\mid z-z'}+(-1)^e1_{d\mid z+z'}\}. \tag{34.11}
\]
The parameters \(P,T_r\) depend on \(r\). This is a genuine actual real quantity, with absolutely convergent product sums for each fixed modulus and scale; no far term is assumed to be small. In particular (34.10) does not merely estimate arithmetic contributions within a convenient block partition. It deletes the whole near-product region from the actual untwisted variance, including near pairs straddling block boundaries.

For any cutoff \(R=N/r\le R_{\max}\), one has \(P\le R_{\max}\) and at most \(\tau(N)\) strata. Hence the total retained error in (34.10) is bounded by
\[
 \ll_f \frac{R_{\max}\,\tau(N)^2(H+1)L^2}{\varphi(N)}. \tag{34.12}
\]
This explicit bound is the reason blocks and near-separation widths can be taken almost as large as the modulus. For the fixed-power version in §1, \(R_{\max}=N^\delta\), \(\varphi(N)=N^{1-o(1)}\), \(\tau(N)=N^{o(1)}\), so the right side is \(N^{\delta-\varepsilon+o(1)}\), power-small. No uniformly small Fourier cutoff or large fixed \(d\) alignment is required; the elementary exceptional-residue count suffices.

## 4. Very high conductors carry the actual mass: fixed-power and log-scale cutoffs

For the fixed-power version, all omitted conductors have \(r<N^{1-\delta}\). The A29 §5 low-conductor estimate on (34.4), with \(\Delta=\delta\) and its Fourier cutoff exponent sufficiently small, makes their actual normalized true-prime contribution power-small. This applies to each total parity by subset restriction of the absolute coefficient bounds. Their explicit conductor-count mass is \(\le N^{1-\delta}\tau(N)/\varphi(N)=N^{-\delta+o(1)}\). High retained strata have \(T_r\ge T/R\ge N^{2-\delta}/C\), as used in §3.

For the long-block version, we need a sharper uniform conductor tail, not an unjustified \(N\)-dependent use of the fixed-\(\delta\) A29 lemma. Choose a character uniformly from **all** characters modulo \(N\), and let \(r\) be its primitive conductor. Its local conductor exponents are independent by CRT. If \(\ell^a\parallel N\), write \(k=a-b\) for the local exponent of \(N/r\). For \(1\le j\le a\) the exact tail probability is
\[
 {\mathbb P}(k\ge j)=\varphi(\ell^{a-j})/\varphi(\ell^a)\le2\ell^{-j}
\]
because induction from that modulus gives exactly its complete character family (including conductor 1). Thus for \(0<s<1\),
\[
 {\mathbb E}\,\ell^{s k}
 =1+\sum_{j=1}^a(\ell^{sj}-\ell^{s(j-1)}){\mathbb P}(k\ge j)
 \le1+\frac{2(\ell^s-1)}{\ell(1-\ell^{s-1})}.
\]
Set \(s=(\log L)^{-1}\) for \(L=\log N\) sufficiently large, so \(s<1/2\). Taking logs and splitting \(\ell\le L^2\) versus larger ones proves an absolute bound
\[
 {\mathbb E}R^s\ll1. \tag{34.13}
\]
Indeed on the small primes \(\ell^s\le e^2\), hence \(\ell^s-1\le e^2 s\log\ell\); the denominators \(1-\ell^{s-1}\) are bounded uniformly below. The sum is \(O(s\sum_{\ell\le L^2,\ell\ {\rm prime}}\log\ell/\ell)=O(1)\), by the elementary Chebyshev/Mertens bound for that sum (partial summation of \(\vartheta(x)\ll x\) suffices). For the larger primes each \(\ell^{s-1}\le e^2/L^2\), and there are at most \(L/\log2\) prime factors of \(N\). Their contribution is \(O(1/L)\). These estimates prove (34.13) uniformly, not by assuming independent random zero phases; only local character group independence is used.

With \(R_*=\exp(A(\log L)^2)\),
\[
 {\mathbb P}(R>R_*)\ll R_*^{-s}=L^{-A}. \tag{34.14}
\]
We translate this into the **actual prime variance**, not just conductor count. A31 (31.13) gives for the full external prime-power aggregate \(P_{\chi,\Lambda}(X)\), individually and uniformly over all nonprincipal \(\chi\bmod N\),
\[
 \frac{2P_{\chi,\Lambda}(X)}{\sqrt X\,N}
   =-\sum_{\rho_\chi}\widetilde f(\rho_\chi)U_\chi(\rho_\chi)(Xr)^{i\gamma_\chi}
     +O_f((Xr)^{-1/4}N^{o(1)}),\qquad |U_\chi(\rho_\chi)|=1 .
\]
Its rapidly decaying test and local zero-count bound give an absolute \(O_f(L)\) zero sum for every conductor, with both signs and multiplicities; the line-shift remainder is uniform since \(X\ge N/C\) and \(r\ge1\). No zero truncation depending on the low subgroup is needed. Thus the full prime-power normalized square norm contributed by \(R>R_*\) is \(O_f(L^2\,{\mathbb P}(R>R_*))=O_f(L^{2-A})\).

For the true-prime restriction, one may use the nonnegative squared norm of the difference vector consisting of proper external prime powers. A29's proper-power estimates, on the fixed test also as used in A31, bound its total normalized squared norm by \(O(N^{-c_0})\): this is just the case of both exponent indices at least 2, with its absolute Gauss-coefficient bounds. Restricting a nonnegative squared norm to any subfamily costs no enlargement. Consequently the true-prime norm in this low subgroup is bounded by the triangle inequality in squared-norm form, at most twice its full prime-power norm plus twice the proper-power difference norm. This yields
\[
 \sum_{\substack{\chi\ne\chi_0\\R>R_*}}
       \text{actual normalized true-prime squared-norm term}
          \ll_f L^{2-A}+N^{-c_0}. \tag{34.15}
\]
In particular the log-tail argument is valid for arbitrary parity subsets and does not use a global signed prime-power cross-term cancellation.

For the retained set \(R\le R_*\), \(P\le R_*\), \(T_r\ge T/R_*=N^{2-o(1)}\). The exact \(H_N\) in (34.2) tends to infinity, is \(\le N\), and is \(N^{1-o(1)}\) because \(R_*=\exp(O((\log\log N)^2))=N^{o(1)}\), the usual divisor bound \(\tau(N)=N^{o(1)}\), and \(\varphi(N)=N^{1-o(1)}\). Substitution into (34.12) gives \(O_f(L^{2-B})\), using \(H_N+1\le2H_N\) for large \(N\). Together with (34.15), this proves the arbitrary log-power actual near-separation bound promised in §1. In particular we did not silently replace \(H_N\) by \(N/L^B\), which would not absorb the subpower conductor and divisor factors.

## 5. Uniform diagonal Euler baseline for every retained general conductor

We evaluate (34.9) uniformly in either retained range. The relevant effective scale \(T_r\) lies between \(N^{2-\delta}/C\) and \(N^2\) (even better for the log version); \(P\le N^\delta\) or \(P=N^{o(1)}\). With \(Q_e(y)=F_e(y)^2\), RH gives the weighted prime theorem as in A32:
\[
 \frac1Y\sum_{l\ {\rm prime}}(\log l)^2Q_e(l/Y)
       =(\log Y)I_{e,0}+I_{e,1}
                    +O_f(Y^{-1/2}\log^C(2Y))\qquad (Y\ge2).
\]
It follows by integrating \(\log x\,Q_e(x/Y)\) against \(d\vartheta(x)\) and the RH prime number theorem, with Schwartz decay and a locally integrable logarithm at zero. For fixed positive \(\alpha\), the uniform smooth series \(\sum_{v\in\mathcal S_P}v^{-\alpha}=N^{o(1)}\) is proved by splitting primes as in A33 (33.14). We can first sum \(v\le N\), where \(Y=T_r/v\gg N^{1-\delta}\). The weighted prime theorem errors, after \(1/(P T_r)\) normalization and using \(|c_P(v)|\le P\), sum to \(O(P T_r^{-1/2}N^{o(1)})\), power-small uniformly (\(\delta\le1/16\)). Omitting \(l\mid N\) costs \(\sum_{l\mid N}\log^2l=O(L^2)\) per \(v\); the count of \(v\le N\) is \(N^{o(1)}\), so normalized error is \(O(P T_r^{-1}N^{o(1)})\).

For \(v>N\) the elementary Schwartz bound \(\sum_l(\log l)^2Q_e(l/Y)\ll_f Y\log^C(2+Y)\) holds also at \(0<Y<1\). After normalization the tail is bounded by \(P N^{o(1)}\sum_{v>N}v^{-1}\le P N^{-1/2+o(1)}\) by Rankin. The prospective main Euler tails including \(\log v\) cost at most \(P N^{-1/4+o(1)}\) after using \((\log v)v^{-1}\le C v^{-3/4}\) and Rankin. These are power-small in both retained regimes. Thus the infinite diagonal Euler sums may be recovered rigorously.

Their **exact** local values are
\[
 \sum_{v\in\mathcal S_P}\frac{c_P(v)^2}{v}
 =\prod_{\ell\mid P}\{1+(\ell-1)^2\sum_{j\ge1}\ell^{-j}\}=P,
\qquad
 \sum_{v\in\mathcal S_P}\frac{c_P(v)^2\log v}{v}=P\log P. \tag{34.16}
\]
For the second identity the local exponent first moment is \((\ell-1)^2\sum_{j\ge1}j\ell^{-j}=\ell\), divided by its local mass \(\ell\), yielding \(\log\ell\) per prime. This is also correct for \(P=1\). Substituting (34.16) and the prime theorem into (34.9) gives
\[
 \mathcal D_{r,e}^{+}(T)
 =2\frac{\varphi^*(r)}{\varphi(N)}
       \{(\log T_r-\log P)I_{e,0}+I_{e,1}\}
       +\frac{\varphi^*(r)}{\varphi(N)}O_f(N^{-c_1}).
 \tag{34.17}
\]
Here \(T_r=T/R_0\), so \(\log T_r-\log P=\log T-\log(N/r)\) exactly. The uniform power error is multiplied by the primitive conductor probability, hence summing causes no blowup. The formula uses the Ramanujan **square** mass, not the zero signed mass of a previous principal local block.

## 6. Exact conductor-average logarithm

For each \(\ell^a\parallel N\), the local distribution of primitive conductor exponents \(b\) among all characters modulo \(\ell^a\) has weight \(\varphi^*(\ell^b)/\varphi(\ell^a)\) with \(\varphi^*(1)=1\). Its expected loss (as in A33) is exactly
\[
 {\mathbb E}(a-b)=\sum_{j=1}^a\frac{\varphi(\ell^{a-j})}{\varphi(\ell^a)}
     =\sum_{j=1}^{a-1}\ell^{-j}+\frac{\ell^{-(a-1)}}{\ell-1}
     =\frac1{\ell-1}.
\]
The conductor counts factor by CRT, so
\[
 \sum_{r\mid N}\frac{\varphi^*(r)}{\varphi(N)}=1,\qquad
 \sum_{r\mid N}\frac{\varphi^*(r)}{\varphi(N)}\log(N/r)=K_N^{\rm loc}.
 \tag{34.18}
\]
This identity is valid for arbitrary \(N\), including all smooth and nonsquarefree cases. Adding the explicit baselines for those \(r\) not retained in (34.17) costs \(O(N^{-\delta+o(1)}L)\) for the fixed-power case and \(O(L^{1-A})\) for the log case, by their conductor mass bounds and the elementary maximum \(O(L)\) of the braces in (34.17). This is a separate scalar comparison: the actual low conductor norm was already deleted in §4. Consequently summing (34.17) over the retained strata, using (34.18), gives the main term in (34.1). Combining with the actual near deletion (34.10)–(34.12) and the original exact high stratum expansion (34.7)–(34.8) proves (34.1) with its stated far covariance and the two error versions.

## 7. Incoherent phase probe and explicit parity gap

For each retained \(r\), use common real half-open block intervals \(J_j=[jH,(j+1)H)\), \(j\ge0\), with the chosen integer \(H\). Define
\[
 A_{r,\chi,j}(T)=\sum_{z\in J_j,\ z>0} b_{r,\epsilon_\chi}(z)\chi^*(z),
 \quad
 \mathcal V_{N,e}^{\rm hi}(T,\theta)=
     \sum_{r\ {\rm retained}}\frac4{P T_r\varphi(N)}
          \sum_{\substack{\chi^*\bmod r\ {\rm primitive}\\\epsilon_\chi=e}}
           \left|\sum_{j\ge0} e^{ij\theta} A_{r,\chi,j}(T)\right|^2 .
\]
The block index phase \(\theta\) is auxiliary; its full average deletes distinct-block terms exactly, and \(\theta=0\) gives the actual high conductor part. All expansions are absolutely convergent, so the average is ordinary integration of squared norms over a fixed circle. Since every common-block pair has \(|z-z'|<H\), (34.10) proves that the incoherent block average differs from the extracted diagonal by at most the same quantitative near error. This proves (34.3) independently of any far-pair assumptions. In contrast, *all* near pairs, including those in adjacent blocks, were deleted in (34.1); restricting to within blocks was not needed for the estimate.

Cosine/sine Plancherel gives \(I_{0,0}=I_{1,0}=\frac14\int f^2\). The explicit A32 Abel log-cosine identity (32.15) gives
\[
 2(I_{0,1}-I_{1,1})
     =-\tfrac12\int_0^\infty\!\!\int_0^\infty
                       \frac{f(u)f(v)}{u+v}du\,dv.
\]
The Abel argument differentiates \(\Gamma(s)(2\pi c)^{-s}\cos(\pi s/2)\) at \(s=1\) with \(c=1/u+1/v>0\), giving \(-1/(4c)\); positivity and compactness of the reciprocal support and Schwartz decay justify the limits as in A32. Thus the baseline has the strictly negative additive-constant even-minus-odd gap, with either error \(\mathcal E_N\). This is an **incoherent**/diagonal gap, not the full parity gap of the actual norms, because the far terms remain.

For fixed \(\lambda>1\), \(\lambda>2\sup\operatorname{supp}f\), put \(T_1=N^2,\ T_0=N^2/\lambda\). Use the same retained strata and blocks for both scales. The exact phase average of the full-parity difference is
\[
 \frac1{2\pi}\int_0^{2\pi}
      \{\mathcal V_N^{\rm hi}(T_1,\theta)-\mathcal V_N^{\rm hi}(T_0,\theta)\}
          d\theta
     =(\log\lambda)\int f^2+O(\mathcal E_N)>0
\]
for large \(N\). This is an actual same-modulus phase-averaged calculation on the dual scale, not an evaluation at the untwisted angle.

At the actual angle, inserting (34.1) into A31's exact compact reflected two-scale detector \(W_\lambda=V-\lambda V(\lambda u,\lambda v)\) gives the stronger **near-deleted** unaveraged statement
\[
 \begin{aligned}
 \partial_w^2 J_N^\vee(N,W_\lambda,0)
     ={}&-2(\log\lambda)\int f^2\\
        &-2\sum_{e=0,1}
            \{\mathcal R_{N,e}^{\rm far}(T_1;H)
                          -\mathcal R_{N,e}^{\rm far}(T_0;H)\}
             +O(\mathcal E_N).
 \end{aligned}\tag{34.19}
\]
The detector has the positive alias-free Goldbach boundary of A31. The near region in (34.19) is the genuine physical dual-product difference \(|z-z'|\le H\) in the stratum coordinates, and the remaining sums are explicitly far by (34.11). This does not bound their signed combination. A stationarity estimate must show that the far contribution cancels the known baseline to additive \(o(1)\), or obtain the corresponding one-sided bound. Neither the positive-semidefinite Gram structure nor the auxiliary phase average implies that.

There is also a scale limitation to emphasize: the block widths here can approach \(N\) by subpower factors, and the actual near region is larger than a trivial single-index diagonal. Nevertheless the full dual product length is \(T_r\asymp N^{2-o(1)}\) on the long-block retained range. Thus near-pair deletion does not show the remaining **relative** far-pair covariance space is small. In particular taking \(H=1\) would make the incoherent diagonal calculation almost immediate; the substantive strength here is the unified local missing-prime law and actual near deletion for almost modulus-sized widths, with controlled error on **all** even \(N\). It is not a proof of a relative covariance-saving or a conjecture about the distribution of actual zeros.

We have not controlled A30's noncompact inverse-parity weights, the far covariance, or the original signed direct Goldbach sum. No implication of Goldbach from these proved diagonal identities or phase averages is asserted.

## Verification

The exact finite JS companion checks the conductor-local multiplier support and Ramanujan coefficient factorization, cyclotomic Gauss-lift identities on actual small characters, primitive parity Möbius projectors including moduli 1 and 2, the elementary near-congruence geometry, local Euler square moments, and the exact conductor expectation for general composite moduli. The executed output was `PASS exact A34 checks: 818242`. It is finite algebra, not a Lean or analytic covariance proof.
