# A35: Delete the whole small-divisor covariance, localize the true-prime annulus, and isolate the far shifted pairs

**Post-GRH status.** We work with A34's actual critical \(N^2\)-scale far covariance for all even \(N\). We prove three further actual deletions, uniformly with arbitrarily prescribed additive log-power precision: (i) every small modulus-divisor component of the **whole centered** primitive-family Gram, including its far part after a justified near/diagonal reallocation; (ii) very large smooth multipliers and dual products outside a logarithmic physical annulus, by true-prime GRH estimates and squared-norm comparison, not an independent reciprocal approximation; (iii) all same-external-prime pairs from the retained far congruences. This reduces the unaveraged two-scale difference to distinct-prime shifted products, with modulus \(d=N^{1-o(1)}\), subpolynomial smooth slopes and explicit centered weights. We also calculate the continuous radial-shift cancellation that a genuinely new prime-pair theorem would have to turn into arithmetic cancellation. No such prime-pair theorem, inverse parity estimate, or Goldbach proof is assumed or obtained.

## 1. Retained actual variance and the two scales

Fix \(f\) and \(\lambda>1,\lambda>2\sup\operatorname{supp}f\) as in A31. Define \(F,F_0,F_1\) by its reciprocal Fourier convention, \(V=f\otimes f\), and \(W_\lambda=V-\lambda V(\lambda u,\lambda v)\), with the positive alias-free Goldbach boundary. Put \(T^{(1)}=N^2,\ T^{(0)}=N^2/\lambda,\ L=\log N,\ \ell=\log L\). All statements are as \(N\to\infty\); constants may depend on the fixed test, scale ratio, and desired precision.

Choose a desired log-saving exponent \(B_0>0\), and take \(A>B_0+10\) fixed. A34's long-block version retains primitive conductors \(r\mid N\) with
\[
 R=N/r\le R_*=\exp(A\ell^2),\quad
 P=\prod_{\substack{p\mid N\\p\nmid r}}p,\quad R_0=R/P,\quad
 Y_r=T^{(1)}/R_0,\quad
 Y_r^{(1)}=Y_r,\quad Y_r^{(0)}=Y_r/\lambda.
\]
For large \(N\) every retained \(r>1\). The actual low-conductor true-prime variance deletion has error \(O(L^{-B_0})\), by the conductor moment and A31/A29 argument of A34. In particular none of the following uses a fixed-power estimate with an exponent silently shrinking with \(N\).

By A34 (34.6)–(34.7), for total parity \(e=0,1\) and either scale \(j\in\{0,1\}\), the retained actual contribution is
\[
 \mathcal V_{r,e}(T^{(j)})=
 \frac4{P Y_r^{(j)}\varphi(N)}
     \sum_{\substack{\chi\bmod r\ {\rm primitive}\\\epsilon_\chi=e}}
       |S^j_{r,e}(\chi)|^2,\qquad
 S^j_{r,e}(\chi)=\sum_z b^j_{r,e}(z)\chi(z).
 \tag{35.1}
\]
Here \(z=v l,\ v\in\mathcal S_P,\ l\nmid N\) true prime, and \(b^j_{r,e}(z)=c_P(v)\log l\,F_e(z/Y_r^{(j)})\), zero otherwise; \(\mathcal S_P\) consists of all positive integers supported on primes of \(P\). The product representation is unique and every nonzero \(z\) is a unit modulo every divisor of \(r\). For any \(d\mid r\), we use the same coefficient sum \(S^j_{r,e}(\chi)\) for a character modulo \(d\); its \(r\)-index then refers to the arithmetic weight, not the primitive conductor of \(\chi\).

All subsequent norm bounds are for these actual transformed true-prime sums. In particular the factor \(P Y_r^{(j)}\) in the normalization is essential.

## 2. Uniform transformed true-prime sums, including smooth coefficient tails

### 2.1 A GRH bound at every smooth-multiplier scale

For a nonprincipal character \(\chi\bmod d\), \(d\mid r\), GRH gives the ordinary uniform partial prime sum
\[
 \left|\sum_{\substack{l\le u\\l\nmid N}}\chi(l)\log l\right|
        \ll \sqrt u\,\log^2(2N(2+u))\qquad(u\ge2).
 \tag{35.2}
\]
This is the standard character prime number theorem bound under GRH (cf. A29 §3): remove proper powers from the explicit formula and treat the omitted \(l\mid N\) trivially, their total log mass at most \(\log N\). The character need not be primitive; imprimitive omissions are among those already bounded. There are no prime terms for \(u<2\).

Let \(Y>0\) with \(Y\le N^2\), and multiply by \(F_e(l/Y)\), with or without restriction of \(l/Y\) to an interval of \((0,\infty)\). Two-sided Abel summation (including the endpoint terms for a sharp interval) and Schwartz derivative bounds yield \(\ll_f\sqrt Y L^2\) uniformly in that interval when it is the full axis or any interval. To check this also for \(Y<1\), after the substitution \(u=Yy\) the derivative integral is bounded by
\[
 \sqrt Y \int_{y\ge 2/Y}
         y^{1/2}\log^2(2N(2+Yy))\,|F'_e(y)|\,dy
       \ll_f \sqrt Y L^2 ;
\]
the same bound applies to the endpoint terms, and no primes are being estimated at \(u<2\). Since \(Y\le N^2\), the logarithmic weight is at most a fixed multiple of \(L+\log(2+y)\); the latter is integrable against every requisite Schwartz tail. For an interval confined to \(0<y\le a_0\le1\), the bound improves to \(O_f(\sqrt Y L^2 a_0^{1/2})\) by the bounded function and derivative at zero. For an interval with \(y\ge b_0\ge1\), it is \(O_{f,J}(\sqrt Y L^2 b_0^{-J})\) for any fixed \(J>0\). These estimates are uniform over \(d\mid N\) and across all smooth multipliers.

We also record the full-interval **principal** bound needed later for even parity:
\[
 \left|\sum_{l\nmid N}\log l\,F_0(l/Y)\right|\ll_f\sqrt Y L^2
                              \qquad(0<Y\le N^2). \tag{35.3}
\]
For \(Y\ge1\), the RH prime number theorem and Abel summation give the main term \(Y\int_0^\infty F_0(y)dy\), with square-root/logarithmic error as above, now using \(\vartheta(u)=u+O(\sqrt u\log^2(2u))\) and the omitted-prime mass. The main term is **exactly zero**. Indeed \(F\) is the Fourier transform of \(g(u)=f(1/u)/u\) on \(u>0\), extended by zero, a real compact smooth function supported away from zero. Fourier inversion gives \(\int_{\mathbb R}F(y)dy=g(0)=0\), and \(F(-y)=\overline{F(y)}\) implies \(2\int_0^\infty F_0(y)dy=0\). The error integral is \(O_f(\sqrt Y L^2)\) since \(Y\ge1\); for \(Y<1\), direct Schwartz summation on integers \(l\ge2\) bounds the whole sum by \(O_{f,J}(Y^J)\). This proves (35.3). It applies to the **untruncated transform** \(F_0\); a physical annulus truncation need not retain its zero integral. The principal character is absent from every odd parity projector.

### 2.2 Exact absolute smooth coefficient Euler product

For \(0\le s\le1/4\),
\[
 \sum_{v\in\mathcal S_P}|c_P(v)|v^{-1/2+s}
    =\prod_{p\mid P}\left(1+\frac{p-1}{p^{1/2-s}-1}\right)
    \le P^{1/2+s}
          \exp\left(O\left(\sum_{p\mid P}p^{-1/2+s}\right)\right).
 \tag{35.4}
\]
The identity is the elementary local tail \(|c_p(1)|=1,\ |c_p(p^a)|=p-1\) for \(a\ge1\). The inequality follows by factoring \(p^{1/2+s}\) at each prime; its remaining factor is bounded by \(1+C p^{-1/2+s}\) with an absolute \(C\), as \(1-p^{-1/2+s}\) is bounded uniformly below. At \(s=0\) the local factor is exactly \(\sqrt p+2\).

Take either \(s=0\) or \(s=1/\ell\) (for large enough \(N\), \(s\le1/4\)). Since \(P\le R_*=\exp(A\ell^2)\), one has the following uniform **polylogarithmic** control, rather than an uncontrolled subpower loss. Split its primes at \(K=\max(2,\log(2P))\). The sum for \(p\le K\) is bounded by the integer sum \(O(K^{1/2+s})\); the remainder uses at most \(\log(2P)/\log 2\) primes each with \(p^{-1/2+s}\le K^{-1/2+s}\), and has the same bound. Thus \(K^{1/2+s}\ll_A \ell\) for \(s=0,1/\ell\). It follows from (35.4) that
\[
 \sum |c_P(v)|v^{-1/2+s}\ll_A \sqrt P\,P^s L^{C_A}.
 \tag{35.5}
\]
Here and below \(C_A\) may be enlarged by an absolute fixed amount; it is independent of \(N,r,d\).

Choose a cutoff
\[
 V_*=\exp((A+D_v)\ell^2)
\]
with \(D_v>0\) a fixed large constant depending on the precision. With \(s=1/\ell\), the \(v>V_*\) part of the \(s=0\) sum is at most \(V_*^{-s}\) times (35.5), hence
\[
 \sum_{v>V_*,\ v\in\mathcal S_P}\frac{|c_P(v)|}{\sqrt v}
                    \ll_A \sqrt P\,L^{C_A-D_v}. \tag{35.6}
\]
This sharpens the smooth multiplier cutoff from an arbitrarily small fixed power to a truly subpolynomial one, with a specified additive log-power error.

Apply (35.2) in each \(v\)-term with \(Y=Y_r^{(j)}/v\), and Minkowski together with (35.5). For every nonprincipal \(\chi\bmod d\),
\[
 |S^j_{r,e}(\chi)|\ll \sqrt{P Y_r^{(j)}} L^{C_1}, \tag{35.7}
\]
where \(C_1=C_1(A,f,\lambda)\) fixed. The same bound holds with any of our smooth and physical interval cutoffs. For the untruncated even principal character, (35.3) instead of (35.2) proves the identical bound. This last fact is not presumed for the truncated principal sums.

## 3. Actual smooth cutoff and log-scale physical annulus

For common use at the two scales define
\[
 \mathcal B_r=\{z=v l:\ v\in\mathcal S_P,\ v\le V_*,\
     l\nmid N\ {\rm prime},\
     L^{-K_0}\le z/Y_r\le L^{K_0}\},
 \tag{35.8}
\]
where \(K_0\) is another fixed large constant. Both tests use the **same** product-index support \(\mathcal B_r\), anchored at the upper scale \(Y_r=Y_r^{(1)}\); at the lower scale the corresponding physical annulus endpoints are multiplied by the fixed \(\lambda\). Write \(\widetilde b^j=b^j1_{\mathcal B_r}\), \(\widetilde S=\sum\widetilde b^j\chi\). For every nonprincipal character modulo \(d\mid r\), (35.6) and the small-/large-\(y\) refinements of §2.1 give
\[
 |S^j_{r,e}(\chi)-\widetilde S^j_{r,e}(\chi)|
 \ll \sqrt{P Y_r^{(j)}}\left(
       L^{C_1-D_v}+L^{C_1-K_0/2}+L^{C_1-J K_0}\right).
 \tag{35.9}
\]
Choosing \(D_v,K_0,J\) fixed and sufficiently large makes this bound \(\sqrt{P Y_r^{(j)}}L^{-D_0}\) for an arbitrary fixed \(D_0\).

The passage to actual variance is crucial. On the primitive retained character family in (35.1), use the vector with coordinates \(2S^j_{r,e}(\chi)/\sqrt{P Y_r^{(j)}\varphi(N)}\) and its truncated version. The total number of this family's characters over the disjoint conductor strata is at most \(\varphi(N)\). Equation (35.7) bounds the full vector norm by \(O(L^{C_1})\), and (35.9) bounds its difference vector by \(O(L^{-D_0})\). Cauchy-Schwarz for squared norms therefore shows that replacing the actual full variance by its truncated version on (35.8) changes it by \(O(L^{C_1-D_0})\). Taking \(D_0>B_0+C_1+4\) gives the desired \(O(L^{-B_0})\) error. This is an actual true-prime estimate over the primitive high conductor family, not merely a pointwise bound on an oscillatory reciprocal or an assumed ratio truncation.

The ordinary positive diagonal baseline of A34 is also preserved by this truncation. To see it independently, the unweighted prime-square bound
\[
 \sum_{l}(\log l)^2 F_e(l/Y)^2\ll_f Y L^2,\quad 0<Y\le N^2
\]
holds by trivial integer summation and Schwartz decay (for \(Y<1\) use a high decay order). On \(l/Y\le a_0\) it is \(O_f(YL^2 a_0)\), and on \(l/Y\ge b_0\) it is \(O_{f,J}(YL^2 b_0^{-J})\), by the same elementary weighted counts. The diagonal weights satisfy \(\sum_{v\in\mathcal S_P} c_P(v)^2/v=P\) exactly by A34. Moreover
\[
 \frac1P\sum_{v>V_*}\frac{c_P(v)^2}{v}
 \le \frac1P\left(\sum_{v>V_*}|c_P(v)|/\sqrt v\right)^2
           \ll_A L^{2(C_A-D_v)}
\]
from (35.6). These bounds show that the normalized omitted diagonal summands are \(O(L^{-B_0})\) after summing strata with their weights \(\varphi^*(r)/\varphi(N)\), by the same large fixed choices of \(D_v,K_0,J\). Thus the explicit baseline
\[
 D_{N,e}(T^{(j)})=2(\log T^{(j)}-K_N^{\rm loc})I_{e,0}+2I_{e,1}
\]
proved in A34 remains the appropriate additive-precision baseline of the truncated weights.

## 4. Whole small-divisor deletion with exact principal centering

For each retained \(r>1\), extend the parity primitive projector by Möbius inversion over all divisors \(d\mid r\). For any coefficient array \(b\) on units modulo \(r\) (the full or truncated arrays above) the primitive even family equals the sum with weights \(\mu(r/d)\) of the complete even families modulo \(d\); this follows by induction on the conductor, and parity is preserved. Each complete even family includes its principal character with the same value \(S_0=\sum_z b(z)\), independent of \(d\), **because every nonzero \(z\) is a unit modulo every \(d\mid r\)**. Its total contribution to the weighted Möbius sum is exactly zero since \(\sum_{d\mid r}\mu(r/d)=0\) for \(r>1\). The complete odd parity family has no principal character, including the degenerate moduli 1 and 2 whose odd families are empty. Thus for either scale and using either coefficient choice the primitive norm has the exact identity
\[
 \boxed{
 \sum_{\substack{\chi\bmod r\ {\rm primitive}\\\epsilon_\chi=e}}|S(\chi)|^2
     =\sum_{d\mid r}\mu(r/d)
          \sum_{\substack{\chi\bmod d,\ \epsilon_\chi=e\\\chi\ne\chi_{0,d}}}
                        |S(\chi)|^2 .
 }\tag{35.10}
\]
This is an exact **centering before small-divisor estimation**, not a claim that every separate raw positive or negative arithmetic congruence projector is small.

Choose a fixed large exponent \(B_D>B_0+2C_1+10\) and let
\[
 D_*=\left\lfloor\frac{\varphi(N)}{\tau(N)^2 L^{B_D}}\right\rfloor.
 \tag{35.11}
\]
This tends to infinity and equals \(N^{1-o(1)}\). By (35.7) for nonprincipal \(\chi\bmod d\), multiplying each term in (35.10) by the original normalization \(4/(P Y_r^{(j)}\varphi(N))\), the total absolute weighted contribution of all divisor components with \(d\le D_*\) over all retained strata is bounded by
\[
 \ll \frac{L^{2C_1}}{\varphi(N)}
          \sum_{r\ {\rm retained}}\sum_{\substack{d\mid r\\d\le D_*}} d
 \le \frac{L^{2C_1}D_*\tau(N)^2}{\varphi(N)}
       \ll L^{-B_0-2}. \tag{35.12}
\]
The factor \(P\) from the smooth absolute sum has been canceled by the **actual** stratum denominator \(P Y_r^{(j)}\), not thrown away as a large loss. This removes these small-modulus divisor components across the **whole** covariance, including their genuine far pairs. It does not require knowing any shifted prime-pair asymptotic.

For clarity, the centered arithmetic projector equivalent to (35.10) is
\[
 \tfrac12\Big\{\varphi(d)
       [1_{d\mid z-z'}+(-1)^e1_{d\mid z+z'}]-2\,1_{e=0}\Big\}.
 \tag{35.13}
\]
The formula is valid also for \(d=1,2\); there it is identically zero on the odd family and on the centered even one. This is the centered projector we will retain, especially after the annulus truncation.

## 5. Compatibility of the modulus and near deletions; precise diagonal reallocation

We now reconstruct the actual sharp far contribution after §§3–4, rather than simply dropping near pieces of a deleted whole component. Let
\[
 H=\left\lfloor\frac{\varphi(N)}
     {R_*\,\tau(N)^2 L^{B_H}}\right\rfloor,\qquad B_H>B_0+10 .
 \tag{35.14}
\]
This is A34's long-block width and \(H\ll D_*\) eventually because \(R_*=\exp(A\ell^2)\) dominates every fixed power of \(L\). Both are \(N^{1-o(1)}\); their different exact definitions matter.

The full normalized primitive variance is first replaced by the truncated one from §3, then the **whole centered** small-\(d\) contribution of (35.12) is removed. We separate the remaining \(d>D_*\) centered projectors (35.13) into the ordinary positive diagonal \(z=z'\), the remaining near terms \(|z-z'|\le H\), and the far terms. The following error accounting shows that one can use the same explicit diagonal as in A34.

* The coefficient of the ordinary positive diagonal using only \(d>D_*\) is \(\tfrac12\sum_{d\mid r,d>D_*}\mu(r/d)\varphi(d)\) instead of \(\varphi^*(r)/2\). The difference in modulus is bounded by \(\tau(r)D_*/2\). The diagonal mass for either array obeys \(\sum_z b(z)^2\ll P Y_r^{(j)}L^2\) by the elementary weighted prime-square bound of §3 and the exact Euler square mass \(P\). Thus the discrepancy in replacing this restricted coefficient by the full coefficient is at most \(O(D_*\tau(N)^2 L^2/\varphi(N))=O(L^{-B_0-2})\) in total. The cutoff in the coefficient weights themselves changes that full positive diagonal by only \(O(L^{-B_0})\) as shown in §3.
* On the remaining near region after the positive diagonal, A34 (34.10)–(34.12) bounds the absolute expanded positive/negative arithmetic-projector contributions by \(O(R_*\tau(N)^2 (H+1)L^2/\varphi(N))=O(L^{-B_0-2})\). Its proof uses the same elementary upper bound on \(|b(z)|\), so holds under restrictions on divisors, multipliers or physical coordinates and for either scale. Here positive off-diagonal congruences at \(d>D_*>2H\) are in fact impossible. Negative near pairs obey the A34 exceptional-residue count.
* The **centered principal** term of (35.13) in the near region has also to be removed, including its potential diagonal part. Its absolute product-weighted pair sum for fixed \(r\) is \(\ll P^2 Y_r^{(j)}(H+1)L^2\): each \(z\) has at most \(2H+1\) nearby \(z'\), and the Schwartz dyadic counts from A34 apply. After \(1/(P Y_r^{(j)}\varphi(N))\) normalization, and summing over at most \(\tau(N)^2\) stratum/divisor pairs, it is within the same bound \(O(R_*\tau(N)^2(H+1)L^2/\varphi(N))\). This argument does not require the truncated even principal mean to cancel.

These estimates rigorously combine the whole-divisor deletion with the near/diagonal reallocation. In particular, if desired they also prove the **far centered** small-\(d\) contribution is small independently: subtract its near part and ordinary positive diagonal from the already bounded whole centered contribution (35.12); both subtracted parts have the bounds just given for any divisor subset. We have not inferred that small whole terms automatically have small separately signed far terms.

Thus the remaining far covariance consists entirely of **centered** projectors at \(d>D_*\), with \(|z-z'|>H\), using the explicit original diagonal baseline with an \(O(L^{-B_0})\) error. The low-conductor actual deletion from A34 is already included.

For the **untruncated** kernel there is an optional further simplification, not used for the finite formula below. By (35.3) and (35.5), the full even principal sum satisfies \(S_0=O(\sqrt{P Y_r^{(j)}}L^{C_1})\), so its squared full contribution at any divisor after normalization is \(O(L^{2C_1}/\varphi(N))\). Summed over \(\tau(N)^2\) divisor/stratum choices this is power-small. Its far part differs from the full by the near principal part already bounded above; hence for the full weights one can omit the retained far principal correction with an \(O(L^{-B_0})\) error. For the **truncated** physical annulus the identity \(\int F_0=0\) need no longer hold; we therefore deliberately keep the exact centered correction in (35.13) below. Omitting it from the finite test could create an uncontrolled principal term at length \(Y_r^{(j)}\).

## 6. Exact deletion of same-external-prime pairs and the retained shifted products

In the finite retained far sum write \(z=v l,\ z'=w l'\) as in \(\mathcal B_r\). Suppose \(l=l'\), a true external prime. Since \(l\nmid N\), it is a unit modulo \(d\mid r\). A positive congruence would then require \(d\mid v-w\), and a negative one \(d\mid v+w\). But \(v,w\le V_*=\exp(O(\ell^2))=N^{o(1)}\) and \(d>D_*=N^{1-o(1)}\); for all sufficiently large \(N\), \(2V_*<D_*\). Therefore the negative congruence is impossible and the positive one forces \(v=w\), hence \(z=z'\), already excluded in the far region. This proves same-external-prime pairs make exactly zero contribution to the positive and negative retained congruence projectors.

The remaining centered even correction restricted to \(l=l'\) is also negligible, rather than forgotten. Indeed for any fixed stratum and scale, Cauchy in the prime variable gives
\[
 \begin{aligned}
 &\sum_{v,w\le V_*}|c_P(v)c_P(w)|
     \sum_{l\nmid N}(\log l)^2
       |F_e(vl/Y_r^{(j)})F_e(wl/Y_r^{(j)})|\\
 &\quad\ll Y_r^{(j)} L^2
       \left(\sum_{v\in\mathcal S_P}|c_P(v)|/\sqrt v\right)^2
       \ll P Y_r^{(j)} L^{C_2}
 \end{aligned}
\]
using the elementary prime-square bound of §3 and (35.5). All additional restrictions can only reduce this absolute estimate. The normalization \(1/(P Y_r^{(j)}\varphi(N))\) leaves \(L^{C_2}/\varphi(N)\); summed over at most \(\tau(N)^2\) stratum/divisor pairs it is \(N^{-1+o(1)}\). Thus we can impose \(l\ne l'\) on **all** terms of the retained centered far expression, with negligible error. This is a genuine far-region deletion of actual repeated prime bases with different smooth multipliers, not simply the ordinary \(z=z'\) diagonal already removed.

For the two-scale difference define the real Schwartz product difference
\[
 \mathcal W_{e,\lambda}(x,y)
    =F_e(x)F_e(y)-\lambda F_e(\lambda x)F_e(\lambda y).
 \tag{35.15}
\]
Use the common product support \(\mathcal B_r\) at both scales and \(Y_r=Y_r^{(1)}\); the factor \(\lambda\) comes from \(1/Y_r^{(0)}=\lambda/Y_r\). Combining all preceding actual estimates, we obtain
\[
 \boxed{
 \begin{aligned}
 &\mathcal V_N(N;f)-\mathcal V_N(N/\lambda;f)
       =(\log\lambda)\int f^2+\mathfrak F_N(f,\lambda)+O_{B_0,f,\lambda}(L^{-B_0}),\\
 &\mathfrak F_N(f,\lambda)=
  \sum_{r\ {\rm retained}}\sum_{e=0,1}
      \frac{2}{P Y_r\varphi(N)}
      \sum_{\substack{d\mid r\\d>D_*}}\mu(r/d)
      \sum_{\substack{z=v l,\ z'=w l'\in\mathcal B_r\\
                       l\ne l',\ |z-z'|>H}}
           c_P(v)c_P(w)\log l\log l'\,
              \mathcal W_{e,\lambda}(z/Y_r,z'/Y_r)\\
 &\hspace{40mm}\cdot
       \big\{\varphi(d)[1_{d\mid z-z'}+(-1)^e1_{d\mid z+z'}]
                      -2\,1_{e=0}\big\}.
 \end{aligned} }\tag{35.16}
\]
All inner product indices in this representation form finite sets. The leading term and every error have been justified from the actual A31/A34 variance and cutoff estimates. In particular the ordinary diagonal from both scales has been explicitly reallocated; \(\mathfrak F_N\) is not an unnormalized missing-principal correlation.

By (35.8), retained nonzero congruences correspond to the concrete shifted prime products
\[
 v l-w l'=k d\ (k\ne0),\qquad
 v l+w l'=k d\ (k\ge1),
\]
with \(v,w\le V_*=N^{o(1)}\), both external primes distinct, \(d>D_*=N^{1-o(1)}\), and \(z,z'\asymp Y_r\) within the explicit logarithmic annulus. Because all primes dividing \(v,w\) are in \(P\) and hence coprime to \(d\), their common gcd \(g=(v,w)\) must divide \(k\), so one can divide the slopes by \(g\) and use coprime linear forms. In either congruence one has \(|k|\le2Y_r L^{K_0}/d=N^{1+o(1)}\). For the negative/sum congruence specifically,
\[
 k\ge2Y_r L^{-K_0}/d\ge 2N/(R_* L^{K_0})=N^{1-o(1)}
\]
at the upper scale. Thus extremely short negative shifts are absent in the retained annulus; small nonzero positive shifts remain genuinely possible. The constant centered term in (35.16) is retained for all permitted far pairs, not only the two congruences. This term is necessary under the chosen physical cutoffs, as explained in §5.

## 7. Continuous radial cancellation and the remaining arithmetic gap

There is a simple exact radial feature of the **two-scale** test that narrows the difficulty for small *positive* shifts. Write \(h=k d/Y_r\). The continuous radial integral of (35.15) on \(y=x+h\), restricted to positive coordinates, is exactly
\[
 \int_{\max(0,-h)}^\infty\mathcal W_{e,\lambda}(x,x+h)\,dx
        =G_e(h)-G_e(\lambda h),\quad
 G_e(h)=\int_{\max(0,-h)}^\infty F_e(x)F_e(x+h)dx .\tag{35.17}
\]
The equality follows by scaling the second integral by \(\lambda\); this is the untruncated continuous weight for clarity. \(G_e\) is even in \(h\) by changing variables. On \(h\ge0\), differentiation at zero gives \(G_e'(0+)=-F_e(0)^2/2\) by integration by parts; the second derivative on a fixed half-neighborhood is bounded by the smooth rapidly decreasing function and its derivatives. Consequently
\[
 G_e(h)-G_e(\lambda h)
       =\tfrac12(\lambda-1)F_e(0)^2|h|+O_{f,\lambda}(h^2).
 \tag{35.18}
\]
In particular \(F_1(0)=0\) gives quadratic cancellation for the sine-weighted positive shift, whereas the cosine has at most a linear small-shift term. At exact radial equality the integrated two-scale weight vanishes completely. The analogous sum-line integral for \(x+y=h>0\) is \(J_e(h)-J_e(\lambda h)\), \(J_e(h)=\int_0^h F_e(x)F_e(h-x)dx\), with \(J_0(h)=F_0(0)^2 h+O(h^3)\) and \(J_1(h)=F_1'(0)^2h^3/6+O(h^5)\) as \(h\downarrow0\). These are ordinary continuous identities; their use on the retained negative shift scale is not assumed.

This radial cancellation explains what would suffice to make a family of short positive shifts negligible: a provable replacement of the actual *shifted distinct-prime product measure* along these lines by a sufficiently constant radial mass, with a signed weighted discrepancy \(o(1)\) after the normalization and sums in (35.16). On the continuous constant-density part, (35.18) gives the additional factor \(|k|d/Y_r\) (quadratic for the odd part). The actual radial distribution of solutions of
\(v l-w l'=k d\), with growing \(d\) and two distinct primes, is not proved to have such a signed discrepancy. Even a sieve upper bound for a nonnegative pair measure would not imply cancellation against this sign-changing weight just because its integral is zero: the upper-bound measure could put its mass in the positive rather than the negative region. This is why we have *not* deleted even the fixed small nonzero \(k\) positive-congruence range by replacing (35.17) with a prime-pair asymptotic.

What is now isolated is a fixed-modulus, distinct-prime, macro-scale arithmetic correlation with exact local Euler/Gauss coefficients, all low conductor tails controlled, all small divisor covariance centered and removed, smooth multipliers and physical endpoints restricted at log-power accuracy, same external prime removed, and the long actual near physical region removed. Its unknown far difference is exactly the finite test (35.16), not a speculative spectral independence assumption. The proved explicit diagonal contribution is positive; to conclude the corresponding upper sign for the actual compact reflected derivative one still needs \(\mathfrak F_N(f,\lambda)\ge-(\log\lambda)\int f^2-o(1)\). To obtain compact reflected stationarity one needs equality to additive \(o(1)\). A31 then relates that derivative to its fixed positive Goldbach boundary detector, but A30's inverse-parity correction remains noncompact and is not controlled by (35.16) alone. No implication of a Goldbach proof is claimed.

## Verification

The accompanying exact JS checks the principal centering under Möbius inversion, the modulus-cut diagonal/near/far accounting on finite arrays, the absolute Ramanujan local Euler product, the same-prime congruence exclusion and coprime slope reduction, and the exact two-scale dilation/complementary weight algebra for rational polynomial tests. The executed output was `PASS exact A35 checks: 7239190`. It is finite arithmetic verification, not verification of GRH, prime-pair cancellation or a Lean compilation.
