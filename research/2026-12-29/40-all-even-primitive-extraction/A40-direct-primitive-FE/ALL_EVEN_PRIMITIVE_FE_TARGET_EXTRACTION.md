# A40: An all-even-target inverse selector and exact primitive FE norm at physical length N

**Status (post-GRH).** We extend A39's exact alias/ordinary extraction from the special \(2q\) primitive-family probe to **all even \(N\)**. The phase ensemble is now \(N\)-dependent, with a length-\(N\) harmonic selector acting on all integer lattice sums. We do not reuse fixed-test A28 smoothing estimates for this moving kernel. Instead a direct factorization by the **individual primitive functional equation** gives the actual inverse radial integral at scale \(X=N/r\) in each primitive conductor \(r\), with common physical prime length \(Xr=N\). We bound the moving Mellin profiles and endpoint terms, and use the exact ensemble frequency restriction to delete nonunit and proper-prime-power terms by elementary counts, without oscillatory prime bounds. The resulting signed multi-dilation inverse derivative extracts precisely the actual external-prime Goldbach target, up to power-small log losses. This is a structural all-even reduction and a more direct inverse recovery for the chosen separable ensemble; it is **not** a strict lower bound. The PSD trace obstruction of A39 remains.

## 1. A length-N phase selector and the moving reciprocal profiles

Use the fixed real nonnegative compact \(h,g_0,A\), Schwartz probability density \(\rho(t)\), and compact positive-definite \(\phi_*\) from A39 (39.1), with \(A(y)=|\widehat h(y)|^2>0\) on \([0,1]\), \(\phi_*(\xi)>0\) for \(|\xi|<1\), and \(\phi_*(\xi)=0\) for \(|\xi|\ge1\). Choose \(0<\alpha<1/2\) fixed. The change is the independent phase \(\theta\in[0,N]\) with density
\[
 N^{-1}(1+2\alpha\cos(2\pi\theta)).
\]
For every integer \(j\),
\[
 \mathbb E_\theta e^{2\pi i\theta j/N}
  =\begin{cases}1&j=0,\\\alpha&j=\pm N,\\0&\text{otherwise}.\end{cases}
 \tag{40.1}
\]
Choose a fixed integer \(C_0>\operatorname{rad}(\operatorname{supp}g_0)+2\), and put
\(C_N(t)=N\lceil(|t|+C_0)/N\rceil\), \(c=C_N(t)+\theta\). Thus \(C_N(t)\) is a multiple of \(N\). Define
\[
 g_{N,\gamma}(s)=g_0(s-c-t)+g_0(s-c+t),\qquad
 f_{N,\gamma}(u)=g_{N,\gamma}(1/u)/u,\quad
 \gamma=(t,\theta).
\]
Both packets are supported strictly in \((1,\infty)\); their centers are \(\ll N+|t|\). Set
\[
 d\mu_N(\gamma)=\rho(t)\,dt\,N^{-1}(1+2\alpha\cos2\pi\theta)\,d\theta,\quad
 K_N(u,v)=\int f_{N,\gamma}(u)f_{N,\gamma}(v)\,d\mu_N(\gamma).
\]
This \(K_N\) denotes the moving inverse test, not the Ramanujan kernel of A28. It is PSD. Its reciprocal transform is
\[
 F_\gamma(y)=2 e^{-2\pi i c y}A(y)\cos(2\pi t y),
 \qquad F_{\gamma,0}=\Re F_\gamma,\quad F_{\gamma,1}=-\Im F_\gamma.
 \tag{40.2}
\]
We also need the shifted reciprocal factors
\[
 F_{\gamma,e,w}(y)=\int_0^\infty g_{N,\gamma}(s)s^{-w}
                           C_e(2\pi ys)\,ds,\quad C_0=\cos,\ C_1=\sin.
\]
The phase moves the reciprocal support by size \(N\) in addition to \(|t|\); it is therefore not a fixed test in the original compact reciprocal variable.

Here are the uniform estimates we will actually use. Each translated packet has fixed width, fixed smooth derivatives, and its center is between a fixed positive lower bound and \(O(N+|t|)\). For \(|w|\le\rho\) and fixed derivative order \(j\le2\), integration by parts in \(s\) gives
\[
 |\partial_w^j F_{\gamma,e,w}(y)|\ll_{D,j}
       (2+N+|t|)^\rho \log^j(2+N+|t|)(1+|y|)^{-D},
 \tag{40.3}
\]
for arbitrary fixed \(D\); at \(w=0\) the \(N^\rho\)-type factor is absent. Indeed differentiating \(s^{-w}\) in \(s\) costs only bounded inverse powers on \(s>1\), and fixed powers of \(\log s\) in \(w\). Derivatives of the translated \(g_0\) are uniformly bounded. The oscillatory large center does not increase this Fourier magnitude or its \(w\)-derivative, since the differentiation by parts is in the physical reciprocal variable, not in \(y\). Averaging products over the Schwartz density in \(t\) gives the asserted bounds with at most the displayed powers of \(N\) and of \(\log N\).

The Mellin transform \(\widetilde f_{N,\gamma}(s)=\int g_{N,\gamma}(x)x^{-s}dx\) has on each fixed real strip the bound
\[
 |\widetilde f_{N,\gamma}(\sigma+i u)|
 \ll_{\sigma,j} (2+N+|t|)^{j+|\sigma|}(1+|u|)^{-j}.
 \tag{40.4}
\]
To see it, integrate by parts in \(\log x\); each derivative \(x\partial_x\) of the translated fixed packet costs at most a factor \(O(N+|t|)\) on its support. The polynomial \(N\)-dependence is explicit and is **not** treated as a fixed-profile seminorm. In particular the ensemble \(\widetilde K_N\) has rapid polynomial vertical decay for each \(N\), with at most \(N^{j_1+j_2+|\sigma_1|+|\sigma_2|}\) times fixed constants up to Schwartz moments of \(t\). Its Mellin transform and every required endpoint integral exist: for each fixed \(N\), at sufficiently small \(u\) a nonzero packet requires \(|t|\gg1/u\); derivatives of \(f\) cost powers of \(1/u\); the arbitrary Schwartz tail of \(\rho(t)\) then gives all endpoint vanishing orders after averaging, exactly as the fixed-scale construction of A39 (with constants permitted to depend on \(N\)). We will not use that flatness to assert any uniform fixed-test smoothing result.

The trace
\[
 I=\int\!\!\int_0^\infty f_{N,\gamma}(u)^2du\,d\mu_N(\gamma)>0
\]
is independent of \(N\): \(\int f^2=\int g^2\), and the common translation \(c\) in the two reciprocal packets drops out of the latter norm; their separation is \(2t\). Likewise the averaged diagonal Fourier profile is the fixed function
\[
 D(y)=\int |F_\gamma(y)|^2d\mu_N(\gamma)
       =2A(y)^2(1+\phi_*(2y)),\quad 2\int_0^\infty D(y)dy=I. \tag{40.5}
\]

## 2. Exact all-integer-lattice selector

Use the forward and ordinary maps of A38 (38.1) with \(K=K_N\), denoted \(W_{N,w},U_{N,w}\). The Mellin expressions with \(\Gamma(s+w)\Gamma(t-w)\) and cosine sum/difference remain exact for this moving test, because for fixed \(N\) its reciprocal-variable density is Schwartz and (40.4) gives all needed strip decay. At \(w=0\) the forward formulas are \(4\Re\mathbb E F_\gamma(u)F_\gamma(v)\) and \(4\Re\mathbb E F_\gamma(u)\overline{F_\gamma(v)}\). For **integer** lattice indices \(n,m>0,\ u=n/N,v=m/N\), the \(C_N(t)\) phase is a multiple of \(2\pi\) on \(u\pm v\). Formula (40.1) now picks exactly frequency \(\pm1\) among **all** integer-index sums/differences, not just those in a specified prime-modulus residue projector. The independent cosine product \(t\)-average is \(\tfrac12[\phi_*(u-v)+\phi_*(u+v)]\). Therefore
\[
 \boxed{
 \begin{aligned}
 W_{N,0}(n/N,m/N)&=
   1_{n+m=N}\,8\alpha A(n/N)A(m/N)\phi_*((n-m)/N),\\
 U_{N,0}(n/N,m/N)&=0\quad(n\ne m),\\
 U_{N,0}(u,u)&=4D(u).
 \end{aligned}}\tag{40.6}
\]
The ordinary nonzero difference dies even when \(|n-m|=N\), since both \(\phi_*(u-v)\) and \(\phi_*(u+v)\) vanish for this line. The statement is exact on the integer lattice, not an assertion that \(W_{N,0}\) is compact or vanishes on all nearby real lines. On the target line the displayed weight is strictly positive at all two positive prime coordinates.

For integer scale \(s\ge1\) the normalized dilation \(\mathcal D_sK_N(u,v)=sK_N(su,sv)\) has forward transforms \(s W_{N,0}(su,sv)\) and \(s U_{N,0}(su,sv)\) at zero. The ordinary nonzero difference still dies; the forward selector can be nonzero only when \(s(n+m)=N\). In an actual original all-character **unit** negative congruence \(n+m\equiv0\bmod N\), this is impossible for \(s\ge2\); contributions of nonunit primes at that line will be bounded separately. The same harmonic computation on the individual parity product \(F_{\gamma,e}(s n/N)F_{\gamma,e}(s m/N)\) at zero gives the support condition
\[
       s(n-m)\in\{0,\pm N\}\quad\text{or}\quad s(n+m)\in\{\pm N\}.
 \tag{40.7}
\]
This latter restriction, before any character sum, is useful in deleting actual endpoint, proper-power and omitted-prime terms in the inverse expansion below.

## 3. Direct primitive functional equation gives the exact inverse product, without moving-test smoothing

All characters modulo \(N\) are uniquely induced from primitive conductors \(r\mid N\). We omit the unique principal conductor 1 character, and write the direct aggregate using each inducing **primitive** L-function \(L(s,\chi)\), not an imprimitive FE. This omits (r=1) before any contour shift: the conductor-one zeta function is never subjected to the reflected FE, no zeta pole or residue is crossed, and the principal correction is instead the exact arithmetic principal-orthogonality subtraction handled below. For an actual primitive nonprincipal \(\chi\bmod r\), put \(\sigma=1/2+1/\log N\) and for a separable real \(f=f_{N,\gamma}\) define the single inverse factor
\[
 A_\chi(X,w;f)=\frac1{2\pi i}\int_{(\sigma)}
        X^s\widetilde f(s)\frac{L(1-s+w,\bar\chi)}{L(s,\chi)}\,ds .
\]
GRH and (40.4) justify moving to a fixed line \(\Re s=2\) for each fixed \(N\). No uniform bound on that integral using fixed-test seminorms is used; we evaluate it exactly there. The primitive FE gives
\[
 L(1-s+w,\bar\chi)=\overline{\epsilon_\chi}\,
  2 r^{s-w-1/2}(2\pi)^{-(s-w)}
       \Gamma(s-w)C_e(\pi(s-w)/2)\,L(s-w,\chi),
\]
where \(e\) is the parity and \(|\epsilon_\chi|=1\). In the absolutely convergent right half-plane expand \(L(s-w,\chi)/L(s,\chi)=\sum_{n\ge1}a_{-w}(n)\chi(n)n^{-s}\), \(a_v(n)=\sum_{d\mid n}\mu(n/d)d^{-v}\). Substitute \(s'=s-w\) in each Mellin integral and use the cosine/sine gamma Mellin identity (A31/A38). Its integral is the shifted reciprocal transform \(F_{e,w}\) defined above. Since \(a_{-w}(n)n^{-w}=\sum_{k\mid n}\mu(k)k^{-w}=b_w(n)\), the exact result is
\[
 \boxed{\ A_\chi(X,w;f)
     =2\overline{\epsilon_\chi} r^{-1/2}X^w
                 \sum_{n\ge1} b_w(n)\chi(n)F_{e,w}(n/(Xr)).\ } \tag{40.8}
\]
Here \(b_w(1)=1,\ b_w(n)=\prod_{p\mid n}(1-p^{-w})\). The Mellin identity uses the compact support of individual \(g_{N,\gamma}\); Abel regularization justifies the gamma integral, and (40.3) ensures absolute convergence of the resulting \(n\)-series at fixed \(N,w\). Interchange of the right-line Dirichlet expansion and its Mellin integral follows from absolute convergence and (40.4). Thus this step bypasses numerator smoothing and Poisson entirely, including for the moving ensemble.

For real \(w\) the reflected separable integral for the individual character equals \(A_\chi(X,-w)\overline{A_\chi(X,w)}/X\). The root number and \(X^{\pm w}\) cancel. Analytic continuation on the fixed shift disk, or direct evaluation of the conjugate factor, gives its exact product
\[
 \frac4{Xr}\sum_{n,m\ge1} b_{-w}(n)b_w(m)\chi(n)\bar\chi(m)
                  F_{e,-w}(n/(Xr))F_{e,w}(m/(Xr)).
 \tag{40.9}
\]
The holomorphic expression on the right has absolute convergence by (40.3) and \(|b_w(n)|\ll_\rho \tau(n)n^\rho\). Since \(t\) is averaged with a Schwartz density and \(\theta\) ranges over the finite interval \([0,N]\), these same log/power bounds justify averaging and differentiating at fixed \(N\). In particular (40.9) is not an asymptotic with unknown growing-Mellin-constant errors.

Define the actual primitive aggregate \(\mathcal J_N(K_N,w)\) by summing the reflected primitive-character integrals over \(r\mid N,r>1\), with primitive-family normalization \(1/(X\varphi(r))\), weight \(\varphi(r)/\varphi(N)\), and \(X=N/r\) in that stratum. Then **every conductor has the same physical product length \(Xr=N\)**. By (40.9), this aggregate is exactly
\[
 \frac4{N\varphi(N)}
 \sum_{\substack{r\mid N,\ r>1\\ \chi\bmod r\ {\rm primitive}}}
       \sum_{n,m\ge1} b_{-w}(n)b_w(m)\chi(n)\bar\chi(m)
       \int F_{\gamma,e,-w}(n/N)F_{\gamma,e,w}(m/N)d\mu_N(\gamma).
 \tag{40.10}
\]
This exact identity is the key analytic shortcut: we do not need to estimate general unweighted reflected ratios at physical \(N^2\) or reuse their A28 smoothing controls with an \(N\)-dependent test. For the normalized dilation \(\mathcal D_sK_N(u,v)=sK_N(su,sv)\), exact scale change gives (40.10) at common physical length \(N/s\) with prefactor \(4/((N/s)\varphi(N))\). We will use only the fixed integers \(s=1,2,4\); any bounds in \(N\) are explicit.

## 4. Actual derivative: elementary deletions with the exact phase selector

At \(w=0,\ b_0(n)=1_{n=1}\), \(\partial_w b_w(n)|_0=\Lambda(n)\); the second derivative vanishes if there are at least three distinct prime bases and in all cases is \(O(\log^2(2n))\). In (40.10), for \(n,m>1\) the second derivative is exactly the mixed product \(-2\Lambda(n)\Lambda(m)\) multiplying the unshifted parity transform product; weight derivatives do not contribute. In what follows use \(T=N/s\) for the scale \(s\in\{1,2,4\}\).

First remove the endpoint terms with \(n=1\) or \(m=1\). The terms involving \(b''(m)\) multiply unshifted \(F_e(1/T)F_e(m/T)\). By (40.7), for \(m>1\) this vanishes except possibly \(m=N/s-1\) or \(N/s+1\) when integers. Only a bounded number of indices is involved, each weighted \(O(\log^C N)\) and character sum at most \(\varphi(N)\). Normalization \(1/(T\varphi(N))\) gives \(O(\log^C N/N)\). Terms with \(b'_0(m)=\Lambda(m)\) times transform derivatives need no such harmonic vanishing. For \(m\) coprime to \(N\), aggregate all primitive inducing characters at each parity: they are exactly all induced characters modulo \(N\) except the principal. The parity projector on \(m\) and 1 is
\[
 \frac{\varphi(N)}2\{1_{m\equiv1\bmod N}
                     +(-1)^e1_{m\equiv-1\bmod N}\}-1_{e=0}.
\]
By (40.3) at \(w=0\), the spectral-weight derivatives in these terms cost \(O(\log^C N)\) with arbitrary decay in \(m/T\); the two unit residue classes give only \(O(\log^C N)\) raw terms in the dyadic weighted count, and the principal part costs \(O(\log^C N/\varphi(N))\) after normalization. For \(m\) nonunit modulo \(N\), a nonzero \(\Lambda(m)\) is a power of some prime dividing \(N\), of which there are \(O(\log^2 N)\) up to any fixed polynomial range, with negligible Schwartz tail. Bounding the character count absolutely then gives \(O(\log^C N/N)\). The \(n=m=1\) term is similarly small. This checks the moving-weight endpoints without falsely applying (40.7) to its differentiated transforms.

For the mixed term \(n,m>1\), the unshifted expectation has exact support (40.7): for each \(n\) there are at most a fixed number of possible partners \(m\), namely the diagonal and \(m=n\pm N/s,\ N/s-n\) when positive integers. With the uniformly Schwartz bound \(2A(\cdot)\) from (40.2), the total mixed raw mass of one proper-prime-power side is \(O(\sqrt N\log^C N)\) by elementary counting of \(p^a,a\ge2\) and dyadic decay; here the other logarithm is bounded by \(O(\log(2N)+\log(2+n/T))\) as its index differs by at most \(N\) or is \(\le N\). With at most \(\varphi(N)\) primitive inducing characters and normalization \(1/(T\varphi(N))\), this is \(O(N^{-1/2}\log^C N)\) in absolute value. If one base divides \(N\), the same argument with its \(O(\log^2 N)\) base-power count and Schwartz tail gives \(O(N^{-1}\log^C N)\). This elementary deletion avoids trying to apply a fixed-profile GRH weighted prime bound to the high oscillating reciprocal center of size \(N\).

After these removals, all indices are true external primes coprime to \(N\), so the primitive inducing characters can be identified with the corresponding induced characters modulo \(N\) exactly. It follows that the actual primitive aggregate derivative for the dilation is
\[
 \boxed{\ \partial_w^2\mathcal J_N(\mathcal D_s K_N,0)
      =-2\mathcal Q_N(s)+o(1),\quad
 \mathcal Q_N(s)=\frac4{T\varphi(N)}
  \sum_{\chi\bmod N,\chi\ne\chi_0}\int
      \left|\sum_{p\nmid N}(\log p)\chi(p)F_{\gamma,\epsilon_\chi}(p/T)\right|^2d\mu_N,\ T=N/s .
 }\tag{40.11}
\]
All error terms just proved have a power saving up to fixed log factors. The diagonal prime-power removals and endpoint bounds used the phase selector, not unproved cancellations in \(N\)-dependent spectral sums. This gives a direct analytic leverage point: for the chosen forward/inverse radial pair, the actual primitive inverse norm has physical prime length \(N\) at \(s=1\) for **all** conductors simultaneously, without the unweighted reflected \(N^2\)-scale Poisson problem of A28/A34.

## 5. Exact extraction and diagonal cancellation in the simple actual norm

Because all surviving primes are units modulo \(N\), the ordinary full-character parity orthogonality applies to (40.11). Summing the parity groups gives kernels
\(\Re\mathbb E F_\gamma(x)\overline{F_\gamma(y)}\) on the positive difference congruence and \(\Re\mathbb E F_\gamma(x)F_\gamma(y)\) on the negative sum congruence, with common normalization \(2/T\), minus the even principal term normalized by \(4/(T\varphi(N))\).

For \(s=1\), \(T=N\), (40.6) implies that the positive nonzero difference congruences contribute zero, and the negative sum congruences are **exactly** the original target \(p+p'=N\). In other words define
\[
 \mathcal G_N=\frac1N\sum_{\substack{p+p'=N\\p,p'\nmid N\\p,p'\ {\rm prime}}}
         (\log p)(\log p')\,8\alpha A(p/N)A(p'/N)\phi_*((p-p')/N).
 \tag{40.12}
\]
The negative component of (40.11) is \(\mathcal G_N/2\), with precisely this factor because \(W_{N,0}=4\Re\mathbb E F_\gamma F_\gamma\). For \(s=2,4\), any nonzero congruence sum or difference has \(s(n\pm m)\) a nonzero multiple of \(sN\), hence cannot hit \(\pm N\), so all such components vanish after the phase average. The ordinary diagonal remains.

The even principal term is \(o(1)\) here without requiring a transformed prime number theorem with a moving phase. The averaged product \(F_{\gamma,0}(p/T)F_{\gamma,0}(p'/T)\) has the same exact support (40.7) and bounded Schwartz envelope. Every \(p\) has at most a bounded number of possible \(p'\) partners (diagonal or fixed shifted/sum lines). Hence its whole raw squared-average sum is \(O(T\log^C N)\) by elementary integer counts, and division by \(T\varphi(N)\) makes it \(O(\log^C N/\varphi(N))=o(1)\).

The diagonal involves the **fixed** function \(D\) of (40.5), not a test whose derivatives grow with \(N\). Thus the ordinary weighted prime-square theorem under RH, with the finitely/by-log many omitted prime bases, yields
\[
 \frac2T\sum_{p\nmid N}\log^2 p\,D(p/T)
   =(\log T)I+B+o(1),\qquad B=2\int_0^\infty\log y\,D(y)dy .
\]
Here \(T=N/s\) with \(s\) fixed, \(2\int D=I\), and the excluded primes cost \(o(1)\) because their total log mass is at most \(\log N\). Combining these identities,
\[
 \boxed{
 \begin{aligned}
 \mathcal Q_N(1)&=(\log N)I+B+\tfrac12\mathcal G_N+o(1),\\
 \mathcal Q_N(s)&=(\log(N/s))I+B+o(1)\qquad(s=2,4).
 \end{aligned}}\tag{40.13}
\]
In particular the signed scale combination \(K_{\rm comb,N}=K_N-2\mathcal D_2K_N+\mathcal D_4K_N\) cancels both the logarithmic and constant diagonal values. By exact scaling in (40.11),
\[
 \boxed{\quad
    \partial_w^2\mathcal J_N(K_{\rm comb,N},0)=-\mathcal G_N+o(1)
        \quad\text{for all even }N. \quad} \tag{40.14}
\]
The \(o(1)\) includes the explicit power-small errors up to log factors in §4. The weight in (40.12) is positive for each positive pair summing to \(N\). For even \(N\) not twice a prime, excluding prime bases dividing \(N\) loses no true Goldbach pair: if \(p\mid N\) and \(N-p\) is prime, then it is divisible by \(p\), hence equals \(p\), giving \(N=2p\). These exceptional targets are already trivially represented. Thus strict positivity of (40.12) on the unresolved even targets would imply the conjecture, but (40.14) is an identity requiring precisely that sign, not a proof of it.

## 6. Exact forward FE link and direct arithmetic checks on all conductors

Finally verify that the primitive aggregate really corresponds to the all-even original **forward** parity selector, not just an unrelated norm. For any one of these moving kernels \(K=K_N,\mathcal D_sK_N,K_{\rm comb,N}\), use the forward maps \(W_w,U_w\) of A38 (38.1) with \(K\). Their Mellin transforms are the common Gamma factor and cosine sum/difference as proved there; (40.3)–(40.4) supply the polynomial \(N\)-dependent constants, and \(K\) is PSD or a fixed signed sum thereof, with rapid reciprocal tails for each fixed \(N\). In each primitive conductor \(r\) the exact A30 parity identity holds with its own \(h_{r,e}\) and inverse weight \(r K(ru,rv)\). At common original scale \(X=N\), the inverse scale is exactly \(N/r\). Multiplying each family average by \(\varphi(r)/\varphi(N)\) and summing gives the exact primitive-family direct identity
\[
 \mathcal I_N^{(1)}(N,W_w,w)=2\mathcal J_N(K,w)-\mathcal I_N^{(0)}(N,U_w,w). \tag{40.15}
\]
Here \(\mathcal I_N^{(e')}\) is explicitly the original direct aggregate of the **primitive inducing** L-functions of every nonprincipal character modulo \(N\), with overall denominator \(N\varphi(N)\), and weight \(\chi(-1)^{e'}\). This uses no imprimitive FE; the \(N\)-character arithmetic interpretation is checked next.

The same double Mellin contour shift of the direct ratio integrals to 2 is legitimate for each fixed \(N\) by (40.4) and the Gamma/cosine product bounds; the direct coefficient series in \(a_w(n)\) is then absolutely convergent. Forward weight derivatives at zero satisfy
\[
 |\partial_w^j W_w(u,v)|_0+|\partial_w^j U_w(u,v)|_0
 \ll_{D,j}(L+|\log u|+|\log v|+1)^j(1+u)^{-D}(1+v)^{-D},\quad j\le2.
\]
This follows from the reciprocal integrals as in (40.3) and the exterior powers \(u^wv^{-w}\); it is an explicit logarithmic bound for the moving center in the differentiated forward weights. For \(n,m>1\) derivatives of these weights do not contribute at order two because the ratio coefficient \(a_w(n)a_{-w}(m)\) already vanishes to at least second order. The mixed term is \(-2\Lambda(n)\Lambda(m)\).

At \(w=0\) the exact integer-line selector (40.6) gives at most one partner in the positive sum term and only ordinary diagonal for the difference term. Under the lower dilations the potential sum line is \(n+m=N/s\), if integral, and the ordinary nonzero difference is still identically zero; for unit indices that sum line cannot satisfy the original signed congruence modulo \(N\). Thus all mixed terms involving prime powers or bases dividing \(N\) are negligible by the same elementary power counts as §4, **even if nonunit values of an inducing primitive character differ from the induced character modulo \(N\)**. This checks the imprimitive Euler omission issue at the actual derivative without a false imprimitive FE. For unit mixed terms, orthogonality of the complete induced family is exact, with principal subtraction. Its principal weight is negligible since the support of the unshifted sum selector (including each finite lower dilation) is a single integer sum line, and that of the ordinary selector a single diagonal line; their absolute raw weighted counts are \(O(N\log^C N)\), divided by \(N\varphi(N)\).

For the direct \(n=1\) or \(m=1\) terms, \(a''_0(n)=O(\log^2(2n))\), and when multiplied by the unshifted forward sum selector only \(n=N/s-1\) can contribute (finite lower dilations); the ordinary selector has no off-diagonal. Their normalized endpoint cost is \(O(\log^C N/N)\) even if the lower line index is nonunit. The \(a'_0(n)\) terms multiplying weight derivatives are supported on individual prime powers. For the unit ones, aggregate the complete inducing-character family with its exact original congruence to 1 or \(-1\) modulo \(N\); the dyadic weighted row costs \(O(\log^C N)\), plus the harmless principal part \(O(N\log^C N/\varphi(N))\). Nonunit bases cost only logarithmically many powers with rapid tail, and \(n=m=1\) fits the same bound. These are the same endpoint checks as the inverse derivative; no weight derivative was assumed to vanish merely because its unshifted value does.

For \(K_{\rm comb,N}\), (40.6) and the scale factors show the signed direct true-prime contribution is precisely \(-2\mathcal G_N+o(1)\), including all original aliases and the negligible principal term. The ordinary nonzero differences are exactly zero. Its diagonal forward coefficient is
\(4D(u)-16D(2u)+16D(4u)\) (normalized scalings with coefficients \(1,-2,+1\)). Both its integral and its logarithmic first moment vanish, by the \(1-2+1\) sum and the \(-2\log2+\log4\) moment. Weighted RH prime-square evaluation gives ordinary differentiated term \(o(1)\), including the principal and previously bounded endpoints. Equation (40.15) therefore reproduces (40.14); the inverse expression and the direct extraction are independently consistent. The identity explicitly addresses the original target \(N\) rather than a special prime-modulus subsequence.

## 7. Scope and why this still does not prove the conjecture

Equation (40.13) is an actual primitive-FE variance identity at common physical length \(N\), not A34's critical unweighted reflected norm at length \(N^2\). The price is the \(N\)-dependent inverse ensemble and its exact lattice selector. Here its growth was handled by the explicit primitive factorization (40.8), moving Mellin estimates (40.4), and the exact phase support (40.7), not by assuming fixed-window direct or dual Poisson error constants. This is an analytic simplification for this particular separable ensemble.

The positive PSD ensemble \(K_N\) has inverse derivative a negative squared norm, but its original ordinary diagonal coefficient is positive: \(U_{N,0}(u,u)=4D(u)\). The linear combination \(K_{\rm comb,N}\) has trace \(\int K_{\rm comb,N}(u,u)du=0\) (normalized dilation preserves the trace), and nonzero strictly positive forward target boundary. Therefore it is necessarily indefinite by the A39 PSD trace argument; no elementary Gram positivity implies a strict negative sign for its derivative. The quantitative inequality (39.13) still applies to PSD mixtures pointwise even with \(N\)-dependent profiles. It explains why a nonzero positive normalized boundary mass cannot have zero ordinary diagonal integral under a PSD inverse detector alone.

The conclusion (40.14) is an additive-precision exact target extraction for all even \(N\) and a direct primitive FE representation, **not a strict lower bound**. In fact its missing strict sign is precisely the original positive weighted prime-pair contribution. Neither the PSD proof for each unsigned scale, nor nonnegativity of \(\mathcal G_N\), gives a positive excess after the signed diagonal cancellation. A new actual lower bound or another nontrivial arithmetic input is necessary. No proof of Goldbach is asserted.

## Verification

The companion exact JS checks the length-N integer harmonic selector, exact primitive FE coefficient relation \(a_{-w}(n)n^{-w}=b_w(n)\) via derivative algebra at zero, phase support on both sum/difference lattice lines and their dilations, complete induced conductor/parity partition, nonunit prime support logic, and diagonal normalization/cancellation. It is finite arithmetic, not verification of the analytic functional equation or a strict target inequality.

Actual V8 execution: `PASS exact A40 checks: 1478625`.
