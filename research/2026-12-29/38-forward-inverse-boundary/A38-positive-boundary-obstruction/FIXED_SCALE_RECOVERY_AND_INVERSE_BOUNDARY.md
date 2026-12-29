# A38: Fixed-scale recovery audit and a boundary-positive inverse parity construction

**Post-GRH status.** We verify the actual reflected recovery at every **fixed** positive arithmetic scale used in A37, including its numerator smoothing, Poisson, axis cancellation, and derivative error. Then we construct a fixed compact inverse radial weight \(K\) whose **forward** parity selector has a strictly positive original Goldbach boundary. Along actual even targets \(N=2q\), \(q\) prime, use the primitive character family modulo \(q\), with original direct scale \(2q\) and inverse scale 2. A specially chosen reciprocal Fourier phase makes both actual off-diagonal congruence types nonnegative at the two inverse scales; A37 yields an almost-diagonal lower sign. The forward ordinary and higher-alias terms can be made arbitrarily small compared with the positive boundary. Nevertheless the ordinary diagonal exactly cancels the leading inverse sign. We give the precise remaining quantitative excess condition; it is not proved. This verifies a constructive inverse-test interface but **does not prove Goldbach**.

## 1. Independent recovery audit on fixed positive scale intervals

Let \(0<x_-\le X\le x_+<\infty\) be fixed constants and \(K\in C_c^\infty((0,1)^2)\) fixed, not necessarily Mellin zero. We use the actual all-nonprincipal character reflected integral of A21, with test \(K\), denominator arguments \(s,t\), numerator arguments \(1-t+w,\ 1-s-w\), scale prefactor \(X^{s+t}/(X\varphi(N))\), and lines \(\Re s=\Re t=\sigma=1/2+1/\log N\). The fixed disk \(|w|\le\rho=1/100\) is used throughout. We independently check that the A28 product formula holds uniformly on this **fixed compact interval** of \(X\)'s; no assertion of uniformity for \(X\) tending to zero with \(N\) is needed.

### 1.1 Denominator contour and numerator regularization

Move both denominator lines to \(1+c,\ c=2\rho\). The nonprincipal numerator L-functions are entire, including induced characters; GRH places their denominator zeros outside the intervening strip (finite Euler factor zeros have real part zero). On each fixed strip the L-functions and denominator reciprocals have polynomial vertical growth for fixed \(N\), and the compact smooth Mellin transform of \(K\) decays faster than every fixed power separately in both heights. These facts justify the shifts. On the moved lines the denominator inverse Dirichlet expansions are bounded absolutely by \(\zeta(1+c)\), uniformly in \(N\).

Set \(Y=N^{1+\epsilon}\) with fixed \(\epsilon>0\) and \(\psi(d)=\exp(-(d/Y)^M)\) with a sufficiently large fixed integer \(M\). For a primitive inducing conductor \(r\mid N\), the functional equation at a fixed negative real part \(\alpha<0\) gives \(L(\alpha+i\beta,\chi^*)\ll r^{1/2-\alpha}(1+|\beta|)^{C}\). The extra finite Euler factors for primes omitted by the conductor cost at most \(2^{\omega(N)}P^{-\alpha}\) where \(rP\mid N\), so the imprimitive bound is \(\ll N^{1/2-\alpha+o(1)}(1+|\beta|)^C\). The constants are uniform on the fixed negative real substrip; no near-line reciprocal average is used.

Mellin-invert the high-power exponential to smooth the numerator L-functions and move its Mellin line to \(-A_0\), with \(0<A_0<M\) fixed. The only crossed pole is the gamma pole at zero, so at the moved denominator contours the difference from the exact numerator is bounded by \(Y^{-A_0}N^{1/2+c\mp\Re w+A_0+o(1)}\) times a fixed height polynomial. The unsmoothed numerator bound has the same expression omitting \((N/Y)^{A_0}\). On multiplying the two factors, the \(\Re w\) powers cancel; after \(X^{s+t}/X\) and height integration the regularization error is
\[
 \ll X^{1+2c}N^{1+2c+o(1)}
          ((N/Y)^{A_0}+(N/Y)^{2A_0}).
\]
The entire factor in \(X\) is bounded on \([x_-,x_+]\). Taking \(A_0\) and then \(M>A_0\) sufficiently large fixed yields any prescribed \(O(N^{-B})\) error on the fixed shift disk. This checks the original A21 scale-dependent estimate directly at \(X\asymp1\), without assuming its original written lower bound \(X\ge1\) is essential.

### 1.2 Exact centered arithmetic and dual-index grouping

Absolute expansion on the moved lines and Mellin inversion for the smoothed integrals give exactly
\[
 J^\vee_{N,Y,M}(X,K,w)
 =\frac1X\sum_{\substack{d,e,r,k\ge1\\(derk,N)=1}}
    \frac{\mu(r)\mu(k)\psi(d)\psi(e)}{d^{1+w}e^{1-w}}\,
     K(r/(Xe),k/(Xd))\{1_{dr\equiv ek\bmod N}-1/\varphi(N)\}.
\]
Here \(r,k\) are Möbius indices, not the primitive conductor used above. For each \(d,e\), compact support forces \(r\ll Xe,\ k\ll Xd\); the exponential factors give absolute convergence. For fixed unit \(r,k\) define the smooth physical test \(B(d,e)\) by omitting \(\mu(r)\mu(k)\) and the congruence projector. Its Fourier transform, by \(d=k/(Xv),e=r/(Xu)\), is
\[
 \widehat B(\xi_1,\xi_2)=(r/k)^w B^\psi_{K,w;r,k}(k\xi_1/X,r\xi_2/X)
\]
with
\[
 B^\psi_{K,w;r,k}(a,b)=\int K(u,v)u^{-1-w}v^{-1+w}
          \psi(k/(Xv))\psi(r/(Xu))e^{-2\pi i(a/v+b/u)}\,du\,dv.
\]
The reciprocal-variable density is compact smooth; derivatives of the two smoothing factors are uniformly bounded on the support (polynomials times exponentials) and retain a reduced radial exponential tail. Hence its Fourier transform has arbitrary rapid decay uniformly in \(r,k\), with that damping. This justifies Poisson and all initial regroupings with smoothing still present.

To audit the composite unit-coordinate step explicitly, include-exclude the numerator unit masks with squarefree \(s,t\mid N\), replacing \(d=sD,e=tE\). Put \(g=(s,t), n=N/g, s'=s/g, t'=t/g,\ j=\operatorname{lcm}(s,t)\). The congruence lattice \(s'rD\equiv t'kE\bmod n\) has determinant \(n\) since its row gcd with \(n\) is one. Its dual integer indices \(h_1,h_2\) satisfy \(t'kh_1+s'rh_2\equiv0\bmod n\). As \(s't'\mid n\), coprimality of \(r,k\) with \(N\) forces \(s'\mid h_1,t'\mid h_2\). Set \(h_1=s'H_1,\ h_2=t'H_2,\ z_1=kH_1,\ z_2=rH_2\). Then the exact constraint is \(N/j\mid z_1+z_2\), and the physical arguments of the displayed transform are \(z_i/(XN)\), independent of \(s,t\). The Poisson coefficient is \(1/(Xstn)=1/(XNj)\). The sum over the masks with lcm \(j\) is \(\sum\mu(s)\mu(t)=\mu(j)\). Thus the grouped congruence coefficient is \(c_N(z_1+z_2)/(XN^2)\).

For the independent grid, the dual steps are \(h_1/s,h_2/t\); set \(z_1=(N/s)kh_1,z_2=(N/t)rh_2\). The physical arguments are the same, and because \(k,r\) are units the grouped \(k,r\) sets are exactly the unit divisors of \(z_1,z_2\), respectively (all unit integers allowed when an index is zero). The independent mask coefficient is \(-c_N(z_1)c_N(z_2)/(XN^2\varphi(N))\). Hence the centered kernel
\[
 K_N(z_1,z_2)=c_N(z_1+z_2)-c_N(z_1)c_N(z_2)/\varphi(N)
\]
vanishes on both axes exactly, while smoothing still remains. This is a genuine cancellation of absolutely convergent sums, not an evaluation of divergent axis divisor series. These are precisely the algebraic A28 steps; none depends on a lower bound \(X\ge1\).

### 1.3 Remove the smoothing at \(XN\asymp N\), and differentiate

For \(z_1,z_2\ne0\) the unit divisors are finite, \(k\le|z_1|,r\le|z_2|\). Put \(T=XN\asymp N\). Cut \(|z_i|\le T N^\nu\) with fixed \(0<\nu<\epsilon\). On the compact support the physical numerator arguments are \(\le C N^{1+\nu}\), since the \(X\) in the denominator cancels the \(X\) of the dual cutoff. Every fixed number of reciprocal-density derivatives of the difference between smoothed and unsmoothed tests is \(O_{K,M}(N^{-M(\epsilon-\nu)})\); Fourier integration by parts preserves arbitrary polynomial decay. The bounded product box and divisor coefficients have only a polynomial total cost. Outside that box, Schwartz Fourier decay of both tests bounds the absolute sum by any required power after taking enough derivatives, uniformly on the fixed scale and shift intervals. Thus increasing the fixed \(M\) above absorbs the box error, and the product formula is
\[
 J_N^\vee(X,K,w)=\frac1{XN^2}\sum_{z_1,z_2\ne0}
       b_{N,w}(|z_1|)b_{N,-w}(|z_2|)
           B_{K,w}(z_1/T,z_2/T) K_N(z_1,z_2)+O(N^{-B}),
\]
where \(b_{N,w}(n)=\sum_{(k,N)=1,k\mid n}\mu(k)k^{-w}\), and \(B_{K,w}\) is the unsmoothed transform. This is (28.9) with fixed positive \(X\), even \(X<1\) or \(X=2\); no \(X\) tending with \(N\) has been admitted.

Every side is holomorphic on a fixed disk by the uniform convergence, so Cauchy bounds transfer the arbitrary power error to the second derivative. The A28 derivative terms with one \(N\)-smooth side now use a cutoff \(U=T N^\nu\asymp N^{1+\nu}\), the subpower count of \(N\)-smooth integers, and the shifted row bound \(\sum_{|z|\le U}|K_N(z,h)|\ll (U+N)\tau(N)\). The normalization is \(XN^2\asymp N^2\). These terms are thus \(O(N^{-1+\nu+o(1)})\), with rapid tail, also at fixed \(X\). The sole mixed term is
\[
 -\frac2{XN^2}\sum_{z_1,z_2\ne0}
 \Lambda_N^\star(|z_1|)\Lambda_N^\star(|z_2|)
 B_{K,0}(z_1/T,z_2/T)K_N(z_1,z_2)
\]
as A28. For \(N=q\) prime or \(mq\) with fixed \(m\), the independent \(T\asymp q\) proper-power deletion of A37 §2.3 then gives the true-prime version. In particular for \(K=f\otimes f\), A31's exact sign/Gauss expansion yields \(\partial_w^2 J_N^\vee(X,K,0)=-2\mathcal V_N(X;f)+O(N^{-c})\). For \(K=V-\lambda V(\lambda u,\lambda v)\) exact test scaling gives the difference at \(X,X/\lambda\), uniformly for these **two fixed positive scales** after choosing fixed \(\lambda\). This completes the requested continuation of A21/A28 with the original contour and smoothing parameters checked.

## 2. Construct the forward original selectors from a compact inverse radial test

Now take \(q\) odd prime and the primitive nonprincipal \(q\)-character family as in A30. We will later use original direct scale \(N=2q\). For any compact inverse test \(K(a,b)\), independent of the numerator shift \(w\), define arithmetic-space forward selectors
\[
 \begin{aligned}
 W_w(u,v)&=4u^w v^{-w}\int K(a,b)a^{-1-w}b^{-1+w}
                           \cos(2\pi(u/a+v/b))\,da\,db,\\
 U_w(u,v)&=4u^w v^{-w}\int K(a,b)a^{-1-w}b^{-1+w}
                           \cos(2\pi(u/a-v/b))\,da\,db .
 \end{aligned}\tag{38.1}
\]
Powers use the real positive logarithm. These are not compact in \(u,v\). By Abel damping and the elementary gamma integral (or A30 (30.7)–(30.9)), their Mellin transforms for \(\Re s,\Re t\) near \(1/2\) are the common factor
\[
 4(2\pi)^{-s-t}\Gamma(s+w)\Gamma(t-w)\widetilde K(s,t)
\]
times respectively \(\cos(\pi(s+t)/2)\) and \(\cos(\pi(s-t+2w)/2)\). The factors \((a/b)^{-w}\) and exterior \(u^wv^{-w}\) are important for the shifted version; the transformed radial Mellin weight itself is \(\widetilde K(s,t)\) without extra shift. Abel integration is justified as in A29/A30 by the compact support and reciprocal-variable Fourier decay. In particular with the exact FE multipliers \(h_0,h_1,Q_w\) of A30,
\[
 \widetilde W_w(s,t)=q^{1-s-t}(h_0-h_1)\widetilde K(s,t),\qquad
 \widetilde U_w(s,t)=Q_w(s,t)\widetilde W_w(s,t).
\]
The latter expression is regular at the canceled poles by its cosine-product formula. Hence \(W^\sharp_q(u,v)=q K(qu,qv)\) is the exact inverse weight, and \(U_w\) is its original ordinary parity correction.

The A30 parity identity integrated at direct scale \(2q\) with these forward selectors is therefore
\[
 \boxed{\ I^{(1)}_q(2q,W_w,w)
 =2J^\vee_q(2,K,w)-I^{(0)}_q(2q,U_w,w).\ } \tag{38.2}
\]
Here \(I^{(1)},I^{(0)}\) are signed and ordinary direct ratio averages, and the notation explicitly displays that the forward weight depends on \(w\). The factor 2 in the inverse scale comes from \(2q/q=2\); this is a way to use the primitive \(q\)-character FE while treating the actual **even** target \(N=2q\). It avoids falsely applying a primitive FE to induced characters modulo \(2q\). Formula (38.2) is an exact identity of actual ratio integrals, not a model.

We justify its direct arithmetic differentiation, including endpoint terms due to the \(w\)-dependence. For fixed \(K\) and \(j\le2\), reciprocal Fourier integration by parts gives
\[
 |\partial_w^j W_w(u,v)|_{w=0}
       +|\partial_w^j U_w(u,v)|_{w=0}
 \ll_{K,D,j}(1+|\log u|+|\log v|)^j(1+u)^{-D}(1+v)^{-D}.
 \tag{38.3}
\]
The estimates also have the harmless exterior powers \((u/v)^{\Re w}\) on the fixed disk. Their Mellin transforms on the direct contour strip up to the absolute-convergence line \(\Re s=\Re t=2\) have rapid vertical decay: the gamma-product decay compensates the cosine growth (at worst a polynomial remains), and \(\widetilde K\) is rapid. Thus the direct denominator contours shift to 2 under GRH and the actual joint coefficient expansion \(a_w(n)=\sum_{d\mid n}\mu(n/d)d^{-w}\) of A20 is valid for these noncompact but rapidly decreasing forward selectors. Orthogonality uses the primitive nonprincipals modulo the **prime \(q\)**. All arithmetic sums converge absolutely on the shift disk, by (38.3) and the finite-index lower endpoint \(1/(2q)\).

For \(n,m>1\) the product \(a_w(n)a_{-w}(m)\) vanishes to order at least two at zero whenever it contributes to the second derivative, and its second derivative is exactly \(-2\Lambda(n)\Lambda(m)\). Thus derivatives on the forward weights \(W_w,U_w\) give no contribution for these terms. The \(n=1\) or \(m=1\) terms do require a check. Multiplicativity of \(a_w\) gives \(|a''_0(n)|\ll\log^2(2n)\) (at most two distinct prime bases can contribute), and \(|a'_0(n)|\le\log(2n)\). Summing (38.3) with these log factors over \(m\equiv\pm1\bmod q\), at \(X=2q\), costs only \(O(\log^C q)\), by the dyadic residue count \(O(U/q+1)\) and Schwartz tails. After \(1/X\) it is \(O(q^{-1}\log^C q)\). The principal background has the same bound: summing all \(m\) costs \(O(q\log^C q)\), with an extra \(1/\varphi(q)\). The \(n=m=1\) term is smaller too. Thus differentiating (38.2) is legitimate with negligible endpoint corrections; one is not using a shifted test as a fixed test without justification.

We may also delete prime powers and the prime 2 from these direct arithmetic differentiated sums at \(X=N=2q\). For either congruence, the mass of \(n=p^a,a\ge2\), weighted by \(\log p(1+n/N)^{-D}\), is \(O(\sqrt N\log^C N)\). For each such \(n\), summing the other variable in its congruence class with the Schwartz factor costs \(O(\log N)\) by the same elementary residue count. Divide by \(N\); the principal term is similarly small after its extra \(1/\varphi(q)\). The single prime 2 costs still less. The prime \(q\) is already excluded by the character unit condition. The inverse variance for primitive \(q\) in A37 likewise changes by \(o(1)\) if the prime 2 is removed: the omitted character contribution is \(O_f(1)\), its normalized square norm is \(O(1/q)\) at fixed \(X\), and Cauchy with the full \(O(\log q)\) vector norm suffices. Consequently all active primes hereafter are odd primes different from \(q\), and since \(q\) is odd their sums/differences divisible by \(q\) are divisible by \(2q=N\). This makes the target \(p+p'=N\) one exact direct boundary, with other positive sum multiples \(kN\), \(k\ge2\).

## 3. A compact inverse test with positive original boundary and controllably small aliases

We construct \(f\) for \(K=V-\lambda V(\lambda u,\lambda v)\), \(V=f\otimes f\), using a favorable reciprocal phase. Fix a large parameter \(a>1\) and a small desired relative tail tolerance \(\varepsilon>0\). Choose a real even nonnegative compact smooth \(h\), normalized to have integral one, whose Fourier transform approximates the Gaussian \(e^{-a y^2/2}\) arbitrarily closely in the Schwartz seminorm
\[
 \sup_{y\in\mathbb R}(1+|y|)^M|\widehat h(y)-e^{-a y^2/2}|\le\delta .
\]
Such \(h\) exists: truncate and normalize the real positive Gaussian with that Fourier transform by smooth even compact cutoffs. The truncations converge in every fixed Schwartz seminorm, as do their Fourier transforms. Here \(a,M,\delta\) are **fixed** before \(q\to\infty\). We choose \(M\) large and \(\delta\) arbitrarily small relative to \(e^{-a}\), after \(a\) is chosen.

Choose an integer \(c\) beyond the support radius of \(h*h^\vee\) plus 1, and set
\(g(t)=(h*h^\vee)(t-c)\), where \(h^\vee(t)=h(-t)\). It is real smooth nonnegative supported in a compact subinterval of \((1,\infty)\). Set \(f(u)=g(1/u)/u\), so \(f\in C_c^\infty((0,1))\), nonnegative nonzero. Our A37 sign proof and the fixed-scale recovery need only this compactness and nonzero mass; they did not require this *inverse* test to itself be positive near \(u=1/2\). Its forward boundary will be proved separately. The reciprocal transform has the exact phase
\[
 F(y)=e^{-2\pi i c y}A(y),\qquad A(y)=|\widehat h(y)|^2\ge0,\qquad
 |A(y)-e^{-a y^2}|\ll \delta(1+|y|)^{-M}.
 \tag{38.4}
\]
Use a sufficiently large **integer** \(\lambda>1\), fixed after \(f\), and \(K=V-\lambda V(\lambda u,\lambda v)\). The A37 compact sign at inverse scale \(X=2\) is available with this test: its proof extends from \(X\le1\) to \(X=2\) by the same dyadic bound (a fixed constant), while the second scale \(2/\lambda\le1\). The exact forward weights at \(w=0\) are
\[
 \begin{aligned}
 W_0(u,v)&=4\Re\{F(u)F(v)-\lambda F(\lambda u)F(\lambda v)\},\\
 U_0(u,v)&=4\Re\{F(u)\overline{F(v)}-\lambda F(\lambda u)\overline{F(\lambda v)}\}.
 \end{aligned}\tag{38.5}
\]
On \(u+v=1\), the two cosine phases in \(W_0\) equal 1 because \(c,\lambda\) are integers. For \(0\le u,v\le1,\ u+v=1\), the ideal Gaussian product is at least \(e^{-a}\), and (38.4) gives \(A(u)A(v)\ge e^{-a}-O(\delta)\). The scaled second term is bounded uniformly on the line by
\(\lambda e^{-a\lambda^2/2}+O(\delta\lambda(1+\lambda/2)^{-M})\) since at least one coordinate is \(\ge1/2\). Choose \(\delta\) small enough and then \(\lambda\) large enough. We obtain the strict positive original boundary
\[
 \boxed{\ W_0(u,1-u)\ge 2e^{-a}\quad(0\le u\le1).\ } \tag{38.6}
\]
It is the **forward** original detector that has this positivity; it is not claimed compact.

Higher sum aliases and the ordinary nonzero-difference correction can also be controlled compared with this boundary, for the actual even target \(N=2q\). We give the uniform bounds including binary-prime counting. Use the upper-sieve bound proved in A37 for two linear forms (here slopes 1). On \(p+p'=kN\) the true weighted count is \(\ll kN J(kN)\), with \(J(h)=\prod_{\ell\mid h,\ell>2}(1-2/\ell)^{-1}\); this follows by taking parameter interval length \(kN\) and multiplying the sieve upper count by squared log weights. For \(N=2q\), \(J(kN)\ll J(k)\) uniformly and \(\sum_{k\le K}J(k)\ll K\) (A37 (37.8)). On \(u+v=k\ge2\),
\[
 A(u)A(v)\ll e^{-a k^2/2}+\delta(1+k)^{-M},
\]
using \(u^2+v^2\ge k^2/2\), the product bound from (38.4), and at least one coordinate \(\ge k/2\). The scaled product obeys the corresponding bound with \(k\) replaced by \(\lambda k\), multiplied by \(\lambda\). Hence
\[
 \left|\frac1N\sum_{k\ge2}\sum_{p+p'=kN}
         (\log p)(\log p')W_0(p/N,p'/N)\right|
 \ll e^{-2a}+\delta+\lambda e^{-2a\lambda^2}+\delta\lambda^{1-M}.
 \tag{38.7}
\]
Here \(M>4\) suffices, and all constants may be chosen uniform for \(a,\lambda\ge1\) in the displayed ideal-Gaussian sums; they do not grow with \(q\). Indeed \(\sum kJ(k)e^{-a k^2/2}\) for \(k\ge2\) is \(O(e^{-2a})\) by its first-moment bound and the rapidly decaying successive terms. Schwartz approximation errors similarly sum with polynomial decay. The exclusion of \(2,q\) only reduces the absolute pair bound.

For the nonzero positive-difference congruences \(p-p'=\pm kN\), \(k\ge1\), write the smaller normalized prime as \(y=p'/N\), the larger \(y+k\). Partition \(y\) into intervals \([j/a,(j+1)/a)\), \(j\ge0\). The sieve upper bound on each corresponding lattice interval of length \(N/a\) gives weighted count divided by \(N\)
\[
 \ll \frac1a J(k)(1+\log(k+j/a+2))^2
\]
for all sufficiently large \(q\) depending on fixed \(a\). This follows from A37 (37.6)–(37.7), since \(\log(N/a)\asymp\log N\) and the two log weights are at most \(O(\log N+\log(k+j/a+2))\); its power sieve error is absorbed by the same bound. For the ideal Gaussian product,
\(e^{-a[(y+k)^2+y^2]}\le e^{-a k^2} e^{-2kj}\). Summing the last bound with this factor gives \(O(e^{-a}/a)\), by the same first moment for \(J(k)\). In the approximation error use
\[
 |A(x)A(y)-e^{-a(x^2+y^2)}|
    \ll_M\delta(1+x)^{-M}(1+y)^{-M}
\]
for \(a\ge1\), from (38.4) and the Gaussian polynomial bounds. Summing \(j\) with its \(1/a\) factor yields \(O_M(\delta)\); the log and \(k\) factors are summable for fixed sufficiently large \(M\). At the scaled weight \(x,y\mapsto\lambda x,\lambda y\), the ideal part gives \(O(\lambda e^{-a\lambda^2}/a)\), and the error \(O(\delta\lambda^{1-M})\) since \(x\ge k\ge1\). Thus
\[
 \left|\frac1N\sum_{\substack{p-p'=\pm kN\\ k\ge1}}
       (\log p)(\log p')U_0(p/N,p'/N)\right|
 \ll \frac{e^{-a}}a+\delta+\frac{\lambda e^{-a\lambda^2}}a
                             +\delta\lambda^{1-M}. \tag{38.8}
\]
All products may be bounded in absolute value; no unproved prime-pair asymptotic was used. Choose first \(a\) large, then \(\delta\) small, then integer \(\lambda\) large; (38.7)–(38.8) become \(\le \varepsilon e^{-a}\) each, while maintaining (38.6). This is a quantitative controlled-tail inverse construction: the original boundary is strictly positive, and the sum of higher-alias and ordinary nonzero-difference errors can be made arbitrarily small relative to that boundary's lower weight. It does not yet supply a strictly positive lower bound on the weighted target.

## 4. Stronger inverse-scale one-sided sign and exact diagonal cancellation

For the \(f\) just constructed, consider the actual primitive-\(q\) true-prime variance at inverse scales \(X=2,2/\lambda\), physical lengths \(T=N=2q,T/\lambda\), excluding the single prime 2 as justified in §2. Let \(E_{+}(T)\) and \(E_{-}(T)\) denote its normalized off-diagonal positive-difference and negative-sum projector parts after summing the two parities, but before principal subtraction. In the notation \(x=p/T,y=p'/T\), the sum of the parity product kernels for the positive projector is \(\Re(F(x)\overline{F(y)})\), and for the negative projector it is \(\Re(F(x)F(y))\), with common coefficient \(2/T\) (for modulus \(q\)). At each allowed congruence of the odd primes, \(x-y\) or \(x+y\) is an integer when \(T=N\), and an integer multiple of \(\lambda\) when \(T=N/\lambda\). Thus by (38.4)
\[
 \begin{aligned}
 E_{+}(T)&=\frac2T
   \sum_{\substack{p\ne p'\ {\rm odd\ primes}\ne q\\q\mid p-p'}}
           \log p\log p'\, A(p/T)A(p'/T)\ \ge0,\\
 E_{-}(T)&=\frac2T
   \sum_{\substack{p,p'\ {\rm odd\ primes}\ne q\\q\mid p+p'}}
           \log p\log p'\, A(p/T)A(p'/T)\ \ge0,
 \end{aligned}\tag{38.9}
\]
and the same equalities with \(T/\lambda\) in place of \(T\). These are exact actual nonnegative congruence sums: the phase \(\cos(2\pi c(\cdot))\) equals 1, not a heuristic random-phase average.

The ordinary diagonal at both inverse scales is evaluated as in A37 (with \(m=1\)); principal correction is \(o(1)\) by (35.3). A37's uniform absolute bound at the lower fixed scale \(X=2/\lambda\) therefore yields the stronger actual almost-baseline inequality
\[
 \begin{aligned}
 \Delta_q &:=\mathcal V_q(2;f)-\mathcal V_q(2/\lambda;f)
       =(\log\lambda)I_f
          +E_+(T)+E_-(T)-E_+(T/\lambda)-E_-(T/\lambda)+o(1),\\
 \Delta_q-(\log\lambda)I_f&\ge
             -C_{f,D}(2/\lambda)^{D-1}+o(1),\qquad D>3 .
 \end{aligned}\tag{38.10}
\]
For fixed \(f,D\), increasing the fixed integer \(\lambda\) makes the negative allowance arbitrarily small. This is a normalized one-sided statement at inverse scale that follows from actual nonnegative shifted sums and the subcritical upper sieve. In particular the compact reflected \(J_q^\vee(2,K)''=-2\Delta_q+o(1)\) has the strict large-\(\lambda\) sign from A37. We next show why the leading sign does not yet prove the target.

Define the signed direct weighted sum \(G_{W,\rm all}\) at \(N=2q\) over the congruence \(q\mid p+p'\), with normalization \(1/N\) and weight \(W_0(p/N,p'/N)\log p\log p'\), excluding primes 2 and \(q\); define \(G_{W,\rm target}\) by the exact sum \(p+p'=N\). Let \(D_U\) be the same ordinary direct congruence sum \(q\mid p-p'\) with \(U_0\), including its diagonal; let \(P_W,P_U\) denote the corresponding centered principal terms normalized by \(1/(N(q-1))\). The derivative audit in §2 gives exact second-derivative identities up to \(o(1)\). From (38.2),
\[
 -2(G_{W,\rm all}-P_W)
       =-4\Delta_q+2(D_U-P_U)+o(1),
 \qquad
 G_{W,\rm all}=2\Delta_q-D_U+P_U+P_W+o(1).
\]
On the ordinary diagonal \(U_0(u,u)=4(|F(u)|^2-\lambda |F(\lambda u)|^2)\). Its integral is exactly zero, while its logarithmic moment is \(4\log\lambda\int_0^\infty|F(y)|^2dy=2\log\lambda I_f\). The RH weighted prime-square theorem as in A32 thus gives the actual normalized diagonal
\(D_{U,\rm diag}=2\log\lambda I_f+o(1)\).
The principal combination is likewise negligible: by (38.5),
\[
 U_0(u,v)+W_0(u,v)=8(F_0(u)F_0(v)-\lambda F_0(\lambda u)F_0(\lambda v)).
\]
The corresponding full principal prime sums are \(O(\sqrt N\log^2 N)\) by \(\int F_0=0\) and RH, so their squared sums divided by \(N(q-1)\) are \(o(1)\), also after excluding the two fixed prime bases as above. Thus there is no hidden positive principal surplus.

Writing \(\delta_q=\Delta_q-(\log\lambda)I_f\), the target identity is
\[
 \boxed{\ G_{W,\rm target}
       =2\delta_q-D_{U,\rm off}-G_{W,\rm aliases}+o(1).\ } \tag{38.11}
\]
This is the exact cancellation of the entire leading inverse sign, at additive precision. The aliases and ordinary correction can be made as small relative to the positive boundary as in (38.7)–(38.8). In particular a strict fixed lower bound for \(\delta_q\) exceeding half the sum of those absolute allowances would be sufficient for a target prime pair at every such \(q\); equivalently one needs the **excess above the exact logarithmic baseline**, not just \(\Delta_q>0\).

The identity also has a transparent pointwise interpretation for the phase-linear \(F\): from (38.5), (38.9) exactly
\[
 D_{U,\rm off}=2(E_+(T)-E_+(T/\lambda)),\qquad
 G_{W,\rm all}=2(E_-(T)-E_-(T/\lambda)).
\]
Thus the ordinary correction removes the entire positive-difference off-diagonal component of the nonnegative inverse norm; the actual sum-congruence component, which includes the target and its aliases, remains. The almost-baseline lower bound (38.10) uses **both** types of nonnegative congruence sums. It does not force the residual sum-congruence contribution to be strictly positive at the target \(N\), or even to dominate an arbitrarily small fixed alias allowance. In particular taking \(\lambda\) as large as necessary to make the inverse sign very negative does not help its leading term, which cancels exactly in (38.11).

## 5. Status and precise obstruction

This construction verifies a positive original boundary and quantitatively small noncompact aliases for a fixed compact inverse radial detector, and proves a useful actual inverse-scale almost-baseline lower bound. These are stronger facts than merely evaluating an abstract inverse transform. Nevertheless the exact parity inversion requires a **strict excess** beyond the logarithmic diagonal value after the ordinary difference correction, as in (38.11). A37's strong sign alone provides only the canceled logarithmic term. Nonnegativity of the matched inverse off-diagonal sums (38.9) provides no lower bound on which sum multiples of \(N\) carry that nonnegative mass. To isolate \(p+p'=N\), one must prove a genuine positive target-specific contribution larger than the controlled alias allowance. No such prime-pair theorem has been proved. This is the explicit remaining obstruction, not a new assertion that a favorable compact reflected sign solves Goldbach.

The construction concerns the actual even targets \(N=2q\) with primitive family modulo \(q\), not all even \(N\); no general imprimitive inverse-parity FE is asserted. The actual critical all-moduli residual from A35/A36 remains separate as well.

## Verification

The companion exact JS checks the prime-modulus/composite mask Fourier coefficient algebra used in the fixed-scale audit, forward cosine sum/difference projector identities, integer phase congruence at even targets, endpoint derivative product algebra, and the precise ordinary diagonal/principal/parity cancellation coefficients. The executed output was `PASS exact A38 checks: 511157`. These are finite exact checks, not analytic contour, sieve, Goldbach or Lean verification.
