# A39: An exact phase-ensemble inverse selector with no sum aliases or ordinary off-diagonal

**Status (post-GRH).** A38 constructed a compact inverse radial test whose forward original Goldbach boundary is positive and whose other aliases/ordinary correction are arbitrarily small relative to that boundary. Here a new phase-ensemble construction makes those arithmetic alias and ordinary **off-diagonal coefficients exactly zero** at the relevant unshifted lattice lines. The inverse ensemble is a positive-semidefinite kernel with controlled support at the reciprocal endpoint (flat to arbitrary order at zero). We justify its actual reflected recovery and \(w\)-dependent forward differentiation. A fixed signed scale combination also removes the ordinary log-diagonal and constant diagonal exactly at the main-term level. The resulting formula is a precise extraction of a positive weighted Goldbach sum for \(N=2q\), \(q\) prime, from an actual reflected derivative. It is not a proof of strict positivity: the signed scale combination is necessarily indefinite, and the remaining excess is exactly the target prime-pair contribution. We prove a quantitative PSD trace obstruction to eliminating the ordinary log-diagonal by a nonzero positive-semidefinite inverse test. No conjecture is claimed proved.

## 1. A positive phase ensemble with compact reciprocal packet and controlled endpoints

Choose a real even nonnegative \(h\in C_c^\infty(\mathbb R)\), \(\int h=1\), supported in \([-\delta,\delta]\) for a small fixed \(\delta<1/8\). Put \(g_0=h*h^\vee\), \(h^\vee(x)=h(-x)\), and \(A(y)=|\widehat h(y)|^2\) with Fourier convention \(e^{-2\pi ixy}\). Then \(g_0\) is nonnegative compact smooth, \(A\) even nonnegative Schwartz, and \(A(y)>0\) for \(|y|\le1\), since the real part of \(\widehat h(y)\) is bounded below by \(\cos(2\pi\delta)>0\) there.

Choose a real nonnegative smooth bump \(b\) supported in \([-1/2,1/2]\), strictly positive in its interior. Define the independent continuous probability density and its characteristic transform
\[
 \rho(t)=\frac{|\widehat b(t)|^2}{\int b(x)^2dx},\qquad
 \phi_*(\xi)=\int_{\mathbb R}\rho(t)e^{2\pi i t\xi}dt
            =\frac{\int b(x)b(x+\xi)dx}{\int b(x)^2dx}.
 \tag{39.1}
\]
By Plancherel \(\rho\) is nonnegative even Schwartz of integral one. The real even \(\phi_*\) is compact smooth, zero for \(|\xi|\ge1\), and strictly positive for \(|\xi|<1\). The normalization is \(\phi_*(0)=1\). The subscript distinguishes it from Euler's totient.

Independently let \(\theta\in[0,1]\) have probability density \(1+2\alpha\cos(2\pi\theta)\) with \(0<\alpha<1/2\), a fixed constant. For every integer \(k\)
\[
 {\mathbb E}_\theta\cos(2\pi k\theta)=
 \begin{cases}1&k=0,\\\alpha&|k|=1,\\0&|k|\ge2.\end{cases}
\]
The other Fourier moments are zero for sines. Choose integer \(C_0>\operatorname{rad}(\operatorname{supp}g_0)+2\), and set \(C(t)=C_0+\lceil|t|\rceil,\ c=C(t)+\theta\). Define for each parameter pair \(\gamma=(t,\theta)\) the reciprocal density and inverse radial test
\[
 g_\gamma(s)=g_0(s-c-t)+g_0(s-c+t),\qquad
 f_\gamma(u)=g_\gamma(1/u)/u,\quad u>0 .
\]
Both density packets are wholly in \((1,\infty)\) since \(c-|t|\ge C_0\) exceeds their radius. Thus each \(f_\gamma\) is real nonnegative compact smooth on \((0,1)\), with a common upper support \(u\le b_0<1\). Their small-\(u\) supports can approach zero as \(|t|\to\infty\). Its reciprocal Fourier transform is exactly
\[
 F_\gamma(y)=2e^{-2\pi i c y}A(y)\cos(2\pi t y),\qquad
 F_{\gamma,0}=\Re F_\gamma,\quad F_{\gamma,1}=-\Im F_\gamma . \tag{39.2}
\]
Use \(d\mu(\gamma)=\rho(t)\,dt\,(1+2\alpha\cos(2\pi\theta))\,d\theta\), and form the positive-semidefinite kernel
\[
 K(u,v)=\int f_\gamma(u)f_\gamma(v)\,d\mu(\gamma).
 \tag{39.3}
\]
Here and below \(K\) is not compact in the **open** positive quadrant, but it has compact upper support and vanishes to all orders at the axes, a sufficient controlled-tail property.

For detail, the smaller of \(c\pm t\) stays in a fixed bounded interval independent of \(t\), and the larger is \(O(1+|t|)\). Derivatives \(\partial_u^j f_\gamma(u)\) are bounded by \(C_j u^{-2j-1}\) on the common interval, by the reciprocal substitution and uniform bounds on derivatives of the fixed translated \(g_0\). If \(u\) is sufficiently small and the function or derivative does not vanish, the packet must be the large-center one, so \(|t|\gg1/u\). Likewise for \(v\). Since \(\rho(t)\) is Schwartz, integration over \(|t|\) larger than the maximum of the necessary reciprocal thresholds gives arbitrary powers of \(\min(u,v)\) if both are small, or powers of the small variable alone. This absorbs the derivative poles. Thus for every finite pair of derivative orders and every \(D>0\),
\[
 |\partial_u^i\partial_v^j K(u,v)|\ll_{i,j,D}u^D v^D
\]
near the axes, with the obvious interpretation when one coordinate is bounded away from zero; the constants may be enlarged to cover the whole common compact upper rectangle. Differentiation under the integral is justified by domination locally and then by these uniform tail estimates at the axes. The jumps of the integer-valued \(C(t)\) do not require differentiating it: only derivatives in \(u,v\) are used. Consequently \(K\) extends by zero through the axes as a smooth function with arbitrary vanishing orders, and its Mellin transform is entire with arbitrary polynomial vertical decay on every fixed pair of real strips by Mellin integration by parts. Its reciprocal-coordinate density is Schwartz with support away from the reciprocal coordinate axes.

The finite positive quantity
\[
 I_K=\int\!\!\int f_\gamma(u)^2du\,d\mu(\gamma)>0
\]
equals \(\int K(u,u)du\); each inner integral equals \(\int g_\gamma(t_0)^2dt_0\) by the reciprocal substitution, and is uniformly bounded by \(4\int g_0^2\). This records the trace of the PSD inverse ensemble.

## 2. Exact forward detector and ordinary-projector geometry

Use A38's forward definitions with this kernel:
\[
 \begin{aligned}
 W_{K,w}(u,v)&=4u^w v^{-w}\int K(a,b)a^{-1-w}b^{-1+w}
                           \cos(2\pi(u/a+v/b))\,da\,db,\\
 U_{K,w}(u,v)&=4u^w v^{-w}\int K(a,b)a^{-1-w}b^{-1+w}
                           \cos(2\pi(u/a-v/b))\,da\,db .
 \end{aligned}\tag{39.4}
\]
At \(w=0\), Fubini gives \(W_{K,0}=4\Re\int F_\gamma(u)F_\gamma(v)d\mu\) and \(U_{K,0}=4\Re\int F_\gamma(u)\overline{F_\gamma(v)}d\mu\). The Fourier transforms are bounded by \(2A(y)\) uniformly, which in particular justifies these integrals.

Suppose \(u,v>0\) and \(u+v=k\in\mathbb Z_{\ge1}\). Then the integer part \(C(t)\) of the center drops out of \(e^{-2\pi i c k}\). The independent \(\theta\)-density picks exactly harmonic \(k=1\), and the \(t\)-average of the two cosine packet factors is
\[
 \int\cos(2\pi t u)\cos(2\pi t v)\rho(t)dt
             =\tfrac12\{\phi_*(u-v)+\phi_*(u+v)\}.
\]
Since \(\phi_*(k)=0\) for \(k\ge1\), this proves the exact sum-line identity
\[
 \boxed{
 W_{K,0}(u,v)=
 \begin{cases}
     8\alpha A(u)A(v)\phi_*(u-v),&u+v=1,\\
     0,&u+v=k,\ k=2,3,\ldots .
 \end{cases}} \tag{39.5}
\]
The boundary weight is **strictly positive for every** \(0<u<1,\ v=1-u\), because \(A(u),A(v)>0\) on \([0,1]\) and \(|u-v|<1\). It may tend to zero near the two endpoints from \(\phi_*\), which is harmless for positive prime indices. On any fixed central interval the weight has a strictly positive lower bound. No Gaussian tail or upper sieve is required for the exact alias zeros.

Similarly if \(u-v=k\in\mathbb Z\setminus\{0\}\), the \(\theta\)-average selects at most \(|k|=1\). But both \(\phi_*(u-v)\) and \(\phi_*(u+v)\) then vanish: \(u+v>|u-v|\ge1\). Thus
\[
 \boxed{ U_{K,0}(u,v)=0\quad(u,v>0,\ u-v\in\mathbb Z\setminus\{0\}).\ }\tag{39.6}
\]
On the ordinary diagonal we have
\[
 U_{K,0}(u,u)=4\int |F_\gamma(u)|^2 d\mu(\gamma)
            =8 A(u)^2(1+\phi_*(2u)).
 \tag{39.7}
\]
This is a real positive smooth rapidly decreasing function. The diagonal is **not** zero, and its integral is \(2 I_K\) by Plancherel on the positive Fourier half-axis.

Choose the fixed integer dilation operator \((\mathcal D_\lambda K)(u,v)=\lambda K(\lambda u,\lambda v)\). The forward maps commute with this normalized dilation in the sense that \(W_{\mathcal D_\lambda K,0}(u,v)=\lambda W_{K,0}(\lambda u,\lambda v)\), and likewise for \(U\). For every integer \(\lambda\ge2\), (39.5)–(39.6) show that \(\mathcal D_\lambda K\) contributes zero to **all** original positive integer sum aliases and nonzero integer difference lines. Hence either of the signed kernels
\[
 K_1=K-\mathcal D_2 K,\qquad K_2=K-2\mathcal D_2 K+\mathcal D_4 K
 \tag{39.8}
\]
has exactly the same target boundary (39.5), zero higher sum aliases, and zero ordinary nonzero difference coefficients. Both are fixed shape functions independent of \(q\). Their diagonal integrals are zero by the dilation normalization; \(K_2\) also has zero first logarithmic diagonal moment because \(1-2+1=0\) and \(-2\log2+\log4=0\). These operations preserve the upper compact/axis-flat endpoint control.

This is an **exact** arithmetic boundary/alias selection at \(w=0\); we next check the differentiated identity, so that no misleading inference from zeroth-order cancellation is made.

## 3. Controlled-tail actual recovery and \(w\)-derivative terms

Our K is slightly outside the compact-open support assumption of A38 §1, but has stronger-than-polynomial vanishing at zero and a compact upper bound. Here is the direct extension needed.

* The Mellin rapid-strip decay established in §1 justifies the A38/A21 contour shifts with the same actual nonprincipal ratios and numerator regularization at each fixed positive \(X\). Its support upper bound forces \(r\ll Xe,\ k\ll Xd\) in the smoothed arithmetic expansion (notation as A21), so its convergence with exponential numerator cutoffs is unchanged. For fixed unit Möbius indices its physical test is smooth, vanishes near the coordinate axes where the inverse argument exceeds the upper support, and has rapid decay at infinity before smoothing from axis flatness, hence Poisson is legitimate.
* In the reciprocal-coordinate Fourier transform of A28 the density \(K(1/x,1/y)\) times the Mellin powers \(x^{-1\pm w},y^{-1\mp w}\) is Schwartz on a region bounded away from the reciprocal axes. All derivatives of the numerator smoothing factors there remain uniformly bounded: derivatives can be written as \(x^{-j}\) times a polynomial in \(kx/(XY)\) times its exponential, with \(x^{-j}\) bounded; similarly for \(y\). They also retain a reduced radial damping because \(x,y\) have a fixed positive lower bound. Thus the initial Poisson grouping and exact centered-axis cancellation are unchanged.
* Off the axes, after the usual product cutoff \(|z_i|\le XN N^\nu\), one has \(k,r\le XN N^\nu\). In the reciprocal Fourier density, additionally cut \(x,y\le N^\eta\) with \(\eta+\nu<\epsilon\) (use smooth cutoffs). On that part the numerator arguments divided by \(Y=N^{1+\epsilon}\) are \(O(N^{\eta+\nu-\epsilon})\); their smoothing difference and any fixed derivatives are power-small of arbitrarily high prescribed order by choosing the fixed exponential power large. On the complementary reciprocal tails, all Fourier-density derivatives are arbitrarily power-small by axis flatness and Schwartz decay, while the smoothed derivatives are uniformly bounded relative to those. This gives the same Fourier error estimates as A38; integrate by parts for the outer large-product tails. Thus smoothing is removed with any prescribed \(O(N^{-B})\) error uniform on the fixed positive scale interval and shift disk, including the finitely many scales \(2,1,1/2\).
* Differentiation by Cauchy and the one-smooth-side sparse count in A38 still apply: logarithmic insertions only multiply the Schwartz reciprocal density by controlled log powers, and \(XN\asymp N\) at each used scale. The result is the exact centered full-external-prime-power bilinear kernel at the second derivative.

For the prime modulus \(q\), Fubini turns this full-prime-power result with \(K\) into the average of the corresponding variances of \(f_\gamma\): (39.2) gives \(|F_{\gamma,e}(y)|\le2A(y)\) uniformly, ensuring absolute convergence of transformed product sums; the finite character orthogonality is linear in \(K\). Every required fixed-order derivative of \(F_{\gamma,e}\) on the physical line is bounded by a Schwartz envelope times a polynomial in \(1+|t|\) (differentiate (39.2), using \(c=O(1+|t|)\)). Thus the A37 fixed-scale GRH prime-power replacement has the same power errors after averaging, since all polynomial moments of \(\rho\) are finite. More explicitly the \(a\ge3\) contribution is bounded uniformly using \(|F_{\gamma,e}|\le2A\), the square contribution for nonprincipal \(\chi^2\) uses Abel with a derivative constant polynomial in \(|t|\), and the finitely many exceptional characters have the elementary square count. Squared norms and their cross terms are controlled as in A37 before averaging. The single external prime 2 is negligible by the same finite-coordinate norm bound as A38 with uniform Schwartz envelope. Hence, writing
\(\overline{\mathcal V}_q(X)=\int\mathcal V_q(X;f_\gamma)d\mu(\gamma)\),
\[
 \partial_w^2 J_q^\vee(X,K,0)=-2\overline{\mathcal V}_q(X)+o(1)
\]
for each fixed used \(X\); signed dilations obey exact scale identities and the corresponding linear combination of these derivatives.

The forward Mellin identities (38.1)–(38.2) also hold for this K and its dilations: use the entire rapid Mellin decay above, Abel gamma integration in the reciprocal Fourier formula, with Schwartz tails justifying the limits. The cosine Gamma factors have at worst polynomial vertical growth on the used direct contour strips. The forward weights \(W_{K,w},U_{K,w}\) have rapid decay for large positive \(u,v\) with the same logs/powers at zero as A38 (reciprocal-density Schwartz derivatives persist after multiplication by fixed log powers). Therefore the original direct ratio contour shift to absolute convergence and differentiation at \(w=0\) are justified exactly as in A38. In particular the \(w\)-dependent weight derivatives vanish in the mixed term for \(n,m>1\), since \(a_0(n)=a_0(m)=0\) there. The terms with one index 1, including its possible \(w\)-weight derivatives, are \(O(q^{-1}(\log q)^C)\) by the same residue count and principal subtraction; the direct proper prime powers and single prime 2 are negligible by the A38 short-residue bound. Thus the exact lattice cancellation proved at \(w=0\) in §2 is legitimately inherited by the **differentiated weighted true-prime correlation** up to these explicit vanishing errors, not presumed to hold at arbitrary \(w\).

## 4. The exact target extraction at the even direct scale \(N=2q\)

Take \(q\) prime odd, using its primitive nonprincipal family, original scale \(2q\) and inverse scale 2. The forward FE identity of A38 applies also to \(K_1,K_2\) from (39.8). All surviving direct primes are odd and different from \(q\); their sum/difference divisible by \(q\) is thus a multiple of \(2q=N\). By (39.5)–(39.8), the signed direct true-prime sum with either forward selector \(W\) has **only** the actual target \(p+p'=N\) with weight
\[
 \mathcal G_N=\frac1N\sum_{\substack{p+p'=N\\p,p'\ {\rm odd\ primes}\ne q}}
               (\log p)(\log p')\,8\alpha A(p/N)A(p'/N)
                           \phi_*((p-p')/N). \tag{39.9}
\]
The weight is strictly positive for all positive target-coordinate pairs; \(\mathcal G_N>0\) is exactly existence of such an ordered pair (the easily checked diagonal \(p=p'=q\) is excluded by the \(q\)-character method). All higher sum aliases genuinely vanish at the lattice lines, and the ordinary nonzero-difference sum vanishes exactly. Even the case \(N=2q\) already has the trivial pair \(q+q\) for prime \(q\); our extraction intentionally concerns the **distinct-from-\(q\)** target pairs, not a proof needed for this special Goldbach subsequence. The structural inverse issue is the point of this arithmetic probe.

For the principal correction, \(W_{K,0}+U_{K,0}=8\int F_{\gamma,0}(u)F_{\gamma,0}(v)d\mu\). Each \(g_\gamma\) is supported away from zero, so Fourier inversion gives \(\int_0^\infty F_{\gamma,0}=0\). The RH weighted principal prime sum at scale \(N\), with \(F_{\gamma,0}\), is therefore \(O(\sqrt N L^2)\) times a polynomial in \((1+|t|)\), by the same Abel argument as A38. Its squared normalized average is \(o(1)\) since \(\rho\) has all moments. This holds under each fixed dilation. The combined even principal weight of the forward and ordinary direct projectors is consequently \(o(1)\), not an unestimated dense correction.

Let us explicitly evaluate the inverse ensemble norm, independently of the FE sign. For physical \(T=N=2q\), the complete parity orthogonality in A38 gives its inverse norm as the sum of the ordinary positive diagonal, the off-diagonal positive difference and negative sum congruences averaged over \(\gamma\), and the subtracted even principal term \(o(1)\). The congruence phases are exactly those in §2. Therefore the inverse positive-difference off-diagonal contribution vanishes, the negative sum contribution is exactly \(\mathcal G_N/2\), and all aliases are zero. The factor \(1/2\) comes from the \(2/T\) summed parity coefficient of A38 (38.9) versus the \(4\) in the forward weight (39.4). At the lower fixed inverse scales \(X=1,1/2\) (physical \(T=q,q/2\)), every nonzero sum/difference congruence has normalized integer magnitude \(2k\) or \(4k\). Its \(\theta\) coefficient is zero. Thus **all** off-diagonal inverse terms vanish exactly there after averaging. There is no lower-bound reliance on generic prime-pair counts for these statements.

The average diagonal inverse radial function is
\[
 D(y)=\int |F_\gamma(y)|^2d\mu=2A(y)^2(1+\phi_*(2y)),
\]
a fixed Schwartz function. Its prime-square diagonal \(2/T\sum_p(\log p)^2D(p/T)\) is by RH
\((\log T)I_K+C_K+o(1)\) at each of the fixed scales, where \(C_K=2\int\log y D(y)dy\) and \(2\int D=I_K\) by Plancherel. The omitted prime bases contribute \(o(1)\). This yields the actual ensemble two-scale difference
\[
 \overline{\mathcal V}_q(2)-\overline{\mathcal V}_q(1)
       =(\log2) I_K+\tfrac12\mathcal G_N+o(1), \tag{39.10}
\]
and using the coefficients \(1,-2,+1\) at \(X=2,1,1/2\),
\[
 \overline{\mathcal V}_q(2)-2\overline{\mathcal V}_q(1)
                           +\overline{\mathcal V}_q(1/2)
       =\tfrac12\mathcal G_N+o(1). \tag{39.11}
\]
The latter cancels both the log and constant baseline exactly because the scales are geometric and the coefficients have zero sum and zero log moment. Hence with the fixed signed inverse kernel \(K_2\) of (39.8) the actual reflected derivative is
\[
 \boxed{\ \partial_w^2 J^\vee_q(2,K_2,0)=-\mathcal G_N+o(1).\ } \tag{39.12}
\]
The direct ordinary correction for \(K_2\) is consistent with this: its nonzero difference coefficients are exactly zero, and its diagonal \(U_{K_2,0}(u,u)=U_{K,0}(u,u)-4U_{K,0}(2u,2u)+4U_{K,0}(4u,4u)\) has both integral and logarithmic moment zero. RH weighted prime-square evaluation then makes it \(o(1)\) at scale \(N\). Together with all principal and endpoint terms estimated above, the FE parity identity reproduces (39.12) with precisely the target and no aliases. This is a structural **exact lattice selector and additive-precision actual identity**, not an evaluation of the right side or a proof it is positive.

## 5. A quantitative PSD obstruction to obtaining the missing sign this way

One might hope that positivity of the inverse kernel gives \(\partial_w^2J^\vee_q(2,K,0)\le0\), and try to transfer this to the original target after removing the ordinary diagonal. There is a precise obstacle. For any real PSD mixture \(V=\int f_\gamma\otimes f_\gamma d\mu(\gamma)\) with the required convergence, its forward transforms at zero satisfy
\[
 W_{V,0}(u,v)=4\Re\int F_\gamma(u)F_\gamma(v)d\mu,\quad
 U_{V,0}(u,u)=4\int |F_\gamma(u)|^2d\mu\ge0 .
\]
By Cauchy-Schwarz,
\[
 |W_{V,0}(u,1-u)|\le
      \sqrt{U_{V,0}(u,u)U_{V,0}(1-u,1-u)}
\]
and consequently
\[
 \boxed{\quad
 \int_0^1 W_{V,0}(u,1-u)du
         \le\int_0^1 U_{V,0}(u,u)du
         \le\int_0^\infty U_{V,0}(u,u)du.
 \quad}\tag{39.13}
\]
In particular a normalized positive boundary of nonzero integral forces a nonzero ordinary log-diagonal coefficient on every such PSD inverse test. A proof based solely on its norm sign cannot simply declare that diagonal weight zero. This inequality is about the actual transform kernels; using it for \(N\)-dependent tests in an asymptotic would still require uniform arithmetic estimates.

More strongly, the signed scale combination \(K_2\) in (39.8) is **necessarily not PSD**. Its trace \(\int_0^\infty K_2(u,u)du\) is zero by the normalized dilations and coefficient sum. If it were PSD as a continuous kernel, its diagonal would be nonnegative; the zero trace would force every diagonal value to vanish. The PSD two-point inequality would then force \(K_2(u,v)=0\) everywhere. This contradicts its strictly positive forward boundary (39.5). The same issue affects \(K_1\). Thus exact elimination of the leading inverse/ordinary trace and log-moment terms here comes at the cost of a genuinely indefinite inverse weight, to which the elementary squared-norm sign theorem does **not** apply.

Equation (39.12) makes the residual particularly transparent. The phase ensemble can exactly isolate the target negative congruence, eliminate every ordinary nonzero difference and alias, and cancel the entire logarithmic/constant diagonal. But a proved strict negative value for that indefinite inverse derivative (with errors dominated relative to the target) would now be precisely a strictly positive actual target-weighted prime-pair statement. It has not been proved here. No unaveraged critical-scale residual is controlled by this ensemble, and no general all-even-modulus inverse parity argument or proof of Goldbach is asserted.

## Verification

The companion exact JS checks the integer Fourier harmonic selector on sums and differences, the parity packet-product identities, primitive congruence scaling at the actual even target, the exact zero ordinary diagonal moments under signed dilations, and the PSD trace boundary algebra. The executed output was `PASS exact A39 checks: 1415920`. These are finite algebra, not an analytic Mellin recovery, prime pair lower bound, or Lean certificate.
