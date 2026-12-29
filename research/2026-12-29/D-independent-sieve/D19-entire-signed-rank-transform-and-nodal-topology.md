# D19. The exact fugacity transform and sign topology of every off-center ramp rank

Let \(a_i>0,\ r=\sum a_i\), \(a_J=\sum_{i\in J}a_i\);
\(F_v(\mathbf a)=\sum_J(-1)^{|J|}(v-a_J)_+\), as in D11.
On \(x_i>0,\ \sum x_i=1\) use the unordered symmetric measure
\(d\mu_k=dx_1\cdots dx_{k-1}/(k!\prod_i x_i)\): integrals of symmetric functions are the ordered-simplex integrals of the previous papers. At \(k=1\) the measure is a unit atom. Put \(R_{k,s}=F_s(\mathbf x)\), \(g_k(s)=\int R_{k,s}\,d\mu_k\), \(0<s<1\). These are **signed angular integrals**, not positive parts, not the sign of every individual k-tuple, and not asymptotics for each specified even target.

## 1. A single transform, all thresholds and ranks

With \(\ell_s=\log((1-s)/s)\), the following identities hold:
\[
 G(z,s):=\sum_{k\ge1}z^k g_k(s)
 =\frac{\sin\pi z}{\pi}\int_0^s e^{z\ell_u}du
 = z-\frac{\sin\pi z}{\pi}\int_s^1 e^{z\ell_u}du. \tag{1}
\]
The first integral is used for \(\Re z<1\), the second for \(\Re z>-1\). They agree on the overlap, define an **entire function of \(z\)**, and have no harmful endpoint prescription at \(z=\pm1\). In particular, \(G(m,s)=m\) for every positive integer \(m\), \(G(-m,s)=0\) for every nonnegative integer \(m\). For \(0<s<1\),
\[
 \boxed{\quad
 g'_k(s)=\frac{\Im[(\ell_s+i\pi)^k]}{\pi k!},\qquad
 g_k(s)=\frac1{\pi k!}\int_0^s\Im[(\ell_u+i\pi)^k]\,du.\quad} \tag{2}
\]
The imaginary-part formula uses real \(\ell_s\). For example \(g_1=s\) and \(g_2=-s\log s-(1-s)\log(1-s)\). The exact signed coefficients have superexponential tails at each interior threshold: for every compact \(J\Subset(0,1)\), \(T_J=\sup_{s\in J}(\ell_s^2+\pi^2)^{1/2}\),
\[
 |g_k(s)|\ll_J \sqrt{k}\,T_J^k/k!\qquad(k\ge2,\ s\in J).\tag{3}
\]
This bounds \(\lvert\int R_{k,s}\rvert\), not \(\int\lvert R_{k,s}\rvert\); D10/D11/A44's latter bounds are not replaced.

### Proof without a divergent subset expansion

For fixed rank, \(|R_{k,s}|\le 2^{k-1}\min_i x_i\) on the simplex, by pairing terms containing or omitting a designated smallest coordinate and the Lipschitz property of the positive part. This majorant is integrable: label a smallest and largest coordinate, eliminate the latter (its reciprocal is bounded by \(k\)), and put \(u=x_{\min}\); the other \(k-2\) reciprocal integrals over \([u,1]\) cost at most \(\log(1/u)^{k-2}\), while the factor \(u\) cancels \(du/u\). Thus \(g_k\) is continuous through both endpoints. On \(s\ge1\), \(R_{1,s}=1\); for \(k\ge2\) the affine pieces cancel and \(R_{k,s}=0\).

Fix \(p,q>0\). Integrate the physical ramp against \(e^{-pv-q\sum a_i}\,dv\prod da_i/a_i\), divided by \(k!\). By the same paired majorant and the radial change \(a_i=rx_i,v=rs\), the integral of the absolute ramp is finite: its radial/s contribution is bounded by a rank constant times \(\int_0^\infty(q+ps)^{-2}ds\). For each **fixed positive** \(\mathbf a\), first integrate in \(v\):
\[
 \int_0^\infty e^{-pv}F_v(\mathbf a)\,dv=p^{-2}\prod_i(1-e^{-pa_i}).
\]
Only the *combined* product is now integrated in the \(a_i\); the separate unpaired subsets need not be integrable at the origin. Frullani's identity gives \(\int_0^\infty (1-e^{-pa})e^{-qa}da/a=\log(1+p/q)\) (also integrate \(\int_q^{q+p} e^{-ta}\,dt\) first). The radial change on the original side gives the exact identity
\[
 \int_0^1\frac{g_k(s)}{(q+ps)^2}ds+
 \frac{\mathbf1_{k=1}}{p(q+p)}
 = \frac{\log^k(1+p/q)}{k!\,p^2}. \tag{4}
\]
Here \(d\mathbf a/\prod a_i=(dr/r)d\mathbf x/\prod x_i\) and \(F_{rs}(r\mathbf x)=rR_{k,s}\); the \(s>1\) tail is exactly the displayed rank-one term.

Construct the right side of (1) first on \(-1<\Re z<1\); its full integral over \(0<u<1\) equals \(z\) by Euler beta/reflection, including \(z=0\) by continuity. Integrating by parts in \(s\) using \(G(0\text{ threshold})=0,G(1\text{ threshold})=z\), its Stieltjes test is
\[
 \int_0^1\frac{G(z,s)}{(q+ps)^2}ds+\frac{z}{p(q+p)}
 =\frac{(1+p/q)^z-1}{p^2}.
\]
Indeed substitute \(t=(1-s)/s\) in \(\int G_s'(z,s)/(q+ps)\,ds\). The integrand without its sine prefactor becomes
\(p^{-1} t^z[(1+t)^{-1}-(1+p/q+t)^{-1}]dt\).
Represent the bracket by \(\int_1^{1+p/q}(v+t)^{-2}dv\) and use the convergent beta integral
\(\int_0^\infty t^z(v+t)^{-2}dt=v^{z-1}\pi z/\sin(\pi z)\). The stated transform follows also at \(z=0\) by analytic continuation. Compare Taylor coefficients near zero: differentiation under \(\int_0^1ds\) is valid locally, using any fixed \(|z|\le a<1\) and the integrable endpoint majorant on \(\int_0^1 e^{z\ell_u}du\) in absolute value. By (4) the difference in each coefficient has zero Stieltjes test for all \(p>0,q=1\). Expanding at \(p=0\) gives all polynomial moments zero; continuity and polynomial density imply the difference is zero. This argument never prematurely sums the absolute individual subset integrals or an unverified infinite arithmetic sequence.

The two half-plane integral forms glue by the beta identity and prove the entire extension, hence its Taylor series is exactly the claimed series for all \(z\). Differentiate near \(z=0\) in \(s\), expand \(e^{z\ell_s}\sin(\pi z)/\pi\), and integrate from zero; for each finite \(k\), endpoint logarithm powers are integrable. This proves (2). For (3), use the first form when \(\Re z\le0\) and the second when \(\Re z\ge0\); monotonicity of \(\ell_s\) gives \(|G(z,s)|\le |z|+\pi^{-1}e^{|\ell_s||\Re z|+\pi|\Im z|}\le |z|+\pi^{-1}e^{T_J |z|}\). Cauchy's estimate on \(|z|=k/T_J\) and Stirling give (3).

## 2. Every nodal interval, with no numerical sign guess

For \(k\ge2\), \(g_k(0)=g_k(1)=0\). Its derivative has exactly \(k-1\) interior *simple* zeros, namely
\[
 s_j=\frac1{1+\exp(\pi\cot(j\pi/k))},\qquad 1\le j<k ,
\]
in strictly increasing order. In fact \(\arg(\ell_s+i\pi)\) increases strictly from 0 to \(\pi\); (2) gives the sign of \(\sin(k\arg(\ell_s+i\pi))\). In particular the first slope is positive. Furthermore
\[
 \int_0^1 s^m\partial_s G(z,s)ds
 =\frac{z(1-z)(2-z)\cdots(m-z)}{(m+1)!}
 \quad(m=0,1,\ldots), \tag{5}
\]
first on the beta strip, where the expression follows by evaluating \(B(m+1-z,1+z)\). Empty product gives \(z\). Comparing Taylor coefficients and integrating by parts shows
\(\int_0^1 s^m g_k(s)ds=0\) for \(0\le m\le k-3\).

If \(g_k\) had fewer than \(k-2\) interior sign changes, multiplying it by the product of \(s-a\) over those changes would produce a constant-sign nonzero function with nonzero integral, contrary to this orthogonality. Its derivative already shows it has finitely many changes. Including the endpoint zeros and applying Rolle gives at most \(k-2\) interior zeros; any multiple interior zero would supply an additional derivative zero beyond those already forced in the intervening open gaps. Hence it has **exactly \(k-2\) simple interior zeros**, one between each successive pair \(s_j,s_{j+1}\), with strictly alternating signs starting positive. When \(k=2\) the interior zero set is empty. Reflection gives \(g_k(1-s)=(-1)^k g_k(s)\) for \(k\ge2\) by complementary subsets (or (2)). Thus e.g. the odd ranks \(k\ge3\) vanish at half, and the sign of the even rank at half is \((-1)^{k/2+1}\). Finite zero brackets, not necessarily elementary closed forms for the roots themselves, are asserted.

As an independent cross-check, the low-polynomial orthogonality holds **before angular integration**: for any fixed \(k\ge2\) coordinates,
\[
 \int_0^1 s^m R_{k,s}(\mathbf x)ds
 =\frac{\sum_J(-1)^{|J|}x_J^{m+2}}{(m+1)(m+2)} .
\]
Integrate each affine piece explicitly; the constant and linear endpoint terms cancel. The right side vanishes for \(m<k-2\), equals \((-1)^k (k-2)!\prod x_i\) for \(m=k-2\), and has weak sign \((-1)^k\) for \(m\ge k-2\) by the forward-difference integral of the nonnegative \(k\)-th derivative. This check does not give the nodal count of each individual tuple; some have whole zero subintervals.

## 3. D18: actual arithmetic scope and scale check

For a fixed macro central interval \(I\) of input primes use D18's mark \(N^{.21}\le r\le N^{.49}\) and all its unit/rough conventions. D18 shows for each even \(N\) that the prime-cofactor component is \(-D_I |I|\mathfrak S(N)\); the remaining **unsigned-in-parity** cofactor mass is \((\log(.49/.21)-D_I+o(1))|I|\mathfrak S(N)\). D17's compact upper for the actual semiprime degree-one angular weight gives
\[
 D_I\le C_*\int_{.21}^{.49}\frac{.5-x}{x(1-x)}dx+o(1)
 =\frac{C_*}{2}\log\frac{.49\cdot.51}{.21\cdot.79}+o(1),
 \qquad C_*=1000/277 .
\]
The integrand uses the **smaller** factor only; there is no factor 2. D18's fixed-macro conversion between \(\log r/\log P\) and \(\log r/\log N\) applies exactly here. Thus on *every* sufficiently large target the normalized composite cofactor ramp after omitting \(\mu(h)\) is at least
\[
 \log(7/3)-\frac{500}{277}\log(2499/1659)+o(1)=.1078111\ldots+o(1).
\]
This does not assert the same lower bound **with** \(\mu(h)\). More locally any nonnegative fixed bounded continuous weight supported inside \(x\in(.21,.49)\) inherits the lower density \([1-C_*(.5-x)/(1-x)]dx/x\) by the A43 first moment and D17. It is positive on \(x>223/723=(C_*/2-1)/(C_*-1)\).

In the actual A45/F15 short-window density-one theorem, the signed composite compensation has asymptotic \(D_I+o(1)\) in normalized units (fixed requested tolerance, outside \(O_A(\mathcal H/\log^A X)\) exceptional targets, \(\mathcal H\ge X^{1/3+\epsilon}\), with the same upper ranges as A45). F15 on the one fixed rank-two compact profile simultaneously gives \(D_I=\frac12\log(2499/1659)+o(1)=.2048378\ldots+o(1)\) in this tolerance sense. Hence an all-target signed composite cap below D18's .01464 would actually be **false** without adding an input such as the no-prime-pair condition. For a fixed cofactor rank \(k\) at any fixed interior critical mark \(x\), the corresponding continuum *density* in \(dx/x\) is now explicitly \((-1)^k g_k((.5-x)/(1-x))\), by the exact marked Jacobian of A45. Integrate over a fixed positive width marker interval or continuous marker weight, and use A44's absolute small-factor deletion and F15's fixed compact profile transfer. This yields genuine typical aggregate signs in those nodal intervals. Neither F15 nor (1) evaluates this signed density at an exceptional specified target. We have not proved that a no-Goldbach target cannot furnish D18's required positive composite compensation.