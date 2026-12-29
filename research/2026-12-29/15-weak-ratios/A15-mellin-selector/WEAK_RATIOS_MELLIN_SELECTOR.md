# A15. A Mellin-zero selector for the parity inversion of the Dirichlet ratios method

**2026-12-29, post-GRH.** The strong integer ratios hypothesis of Gou--Wang--Xu (GWX) already implies binary Goldbach with a power-saving error. This note proves a conditional alternative requiring only a logarithmic saving in a moving, near-critical-line two-ratio estimate. Its novel ingredient is an exact-target weight with a prescribed Mellin zero that cancels the parity inversion's antidiagonal singularity. The needed ratio estimate is not proved here. No new Lean certification is claimed.

## 1. Source and exact reduced hypothesis

The source is H. Gou, V. Y. Wang and M. W. Xu, [Landau's problems through ratios of L-functions, arXiv:2611.18825v1](https://arxiv.org/abs/2611.18825), [full text](https://arxiv.org/html/2611.18825v1), particularly §2.1–2.2, §3.1–3.4, Appendix A. Their Theorem 1.1 assumes a uniform positive-power saving $\mathrm{RC}_D(\omega_D)$, $\omega_D>0$, and GRH. They derive the parity twist by functional equations and note its exponential inversion loss. Appendix A gives qualitative moving-line weakenings for other families/problems, but explicitly retains a positive-power saving for the Dirichlet-character Goldbach proof.

We use the **same** untwisted primitive-character ratio sum and arithmetic main terms as GWX. Write
\[
 R_q(a,b;s,t)=\sum_{\chi\bmod q}^{*}
 \frac{L(a,\chi)L(b,\bar\chi)}{L(s,\chi)L(t,\bar\chi)}.
\]
With $M_e(q)$ the number of primitive characters of parity $e$, let $\varphi^*(q)=M_0(q)+M_1(q)$, and
\[
 X_{q,e}(w)=(q/\pi)^{1/2-w}
               \frac{\Gamma((1-w+e)/2)}{\Gamma((w+e)/2)}.
\]
Use $Z_q(a,b;c,d)$ of their (2.1)–(2.2). Define
\[
 \mathcal M_q(a,b;s,t)=\varphi^*(q)Z_q(a,b;s,t)
 +\left(\sum_{e=0,1}M_e(q)X_{q,e}(a)X_{q,e}(b)\right)
       Z_q(1-b,1-a;s,t).
\]
The paired main terms are taken together at removable singularities as in the source.

Here is the specific **unproved** input used in this note, denoted $(\mathrm{RL})$:

For every sufficiently large $q>1$ with $\varphi^*(q)>0$, and
\[
 \frac1{2\log(2q)}\le\eta\le\frac1{\log(2q)},\quad
 s=1/2+\eta+ix,\quad t=1/2+\eta+iy,\quad
 |x|,|y|\le100\log\log(3q),
 \qquad |u|,|v|\le\eta/4,
\]
assume the ratio error $E=R_q-\mathcal M_q$ satisfies
\[
 |E(a,b;s,t)|\le
 \varphi^*(q)\epsilon(q)(1+|x|+|y|)^B, \qquad
        (\log(2q))^2\epsilon(q)\longrightarrow0,             \tag{15.1}
\]
for both $(a,b)=(s+u,t+v)$ and $(a,b)=(1-t-v,1-s-u)$, with a fixed $B$. Require the corresponding errors to be holomorphic on a neighborhood of these numerator disks. The denominator points are to the right of the critical line. If no primitive characters exist, both actual and model contributions vanish.

The same proof needs still less shift information: keep holomorphy of the errors used in (15.3) on the two numerator paths $(u,v)=(w,w)$ and $(w,-w)$, and replace the full bidisk error bound by the circle-average absolute-error bound of (15.1) on $|w|=\eta/4$ along each path, for direct and reflected ratios. In fact for any analytic function of two variables, $4\partial_u\partial_v R(0,0)=[d^2/dw^2\,R(w,w)-d^2/dw^2\,R(w,-w)]_{w=0}$. The one-dimensional Cauchy second derivative costs $2/r^2$ times the circle-average bound. Since $|z'-z|\le\eta/2$ on both circles, (15.4)–(15.8) are uniform there, so all the following estimates also hold with this two-circle version. This is a further precise sufficient input; no bound on the whole bidisk is required for that variant.

**Conditional theorem.** Under the externally verified Dirichlet GRH (see A13) and $(\mathrm{RL})$, for every fixed nonnegative real smooth $f,g$ with compact support in $(1/3,2/3)$ and $\int_0^1 f(u)g(1-u)\,du>0$,
\[
 \frac1N\sum_{n+m=N}\Lambda(n)\Lambda(m)f(n/N)g(m/N)
 =\mathfrak S(N)\int_0^1 f(u)g(1-u)\,du+o_{f,g}(\mathfrak S(N))       \tag{15.2}
\]
as $N\to\infty$ through even integers. In particular true ordered prime pairs in that central interval exist for each sufficiently large even $N$, in number $\gg_{f,g}N\mathfrak S(N)/\log^2N$.

The new assumed error is only $o(\varphi^*(q)/\log^2q)$ on logarithmic numerator disks and **double-logarithmic** heights. If the error is written using $q$ in place of $\varphi^*(q)$, it suffices to assume $\epsilon(q)=o((\log q)^{-2}(\log\log q)^{-2})$, as shown below. Compared with the published GWX $\mathrm{RC}_D(\omega_D)$ this is much weaker error precision and a narrower height range, but it explicitly requests new uniformity as the denominator line approaches $1/2$. Their fixed-$\eta$ hypothesis with $\eta$-dependent constants is not asserted here to imply (15.1). It is not a formal logical weakening unless this moving-line uniformity is also available. No conjectured ratio estimate is promoted to an established theorem.

## 2. Parity inversion and its exact cost

Use the source's functional equation calculation (3.3)–(3.4). Put $z'=a+b-1$, $h_e=X_{q,e}(1-b)X_{q,e}(1-a)$. For the parity-signed ratio, the error from the two untwisted predictions is exactly
\[
 \mathcal E_q(u,v)=
     \frac{2E^\vee-(h_0+h_1)E}{h_0-h_1}.                    \tag{15.3}
\]
The Gamma identities in GWX give
\[
 h_0-h_1=-4q^{z'}(2\pi)^{-z'-1}\Gamma(a)\Gamma(b)
                     \sin(\pi z'/2),\qquad
 \frac{h_0+h_1}{h_0-h_1}=
       -\frac{\cos(\pi(a-b)/2)}{\sin(\pi z'/2)}.
\]
Write $z=s+t-1=2\eta+i(x+y)$ for the **base** Mellin variable. Throughout both Cauchy disks $|u|,|v|\le\eta/4$, $z'=z+u+v$ has $\Re z'\ge3\eta/2$ and $|\Im z'-(x+y)|\le\eta/2$. For sufficiently small $\eta$ it follows from
$|\sin(A+iB)|^2=\sin^2 A+\sinh^2 B$ that
\[
 |\sin(\pi z'/2)|^{-1}\ll
 \frac{\exp(-\pi |x+y|/2)}
      {\min(1,\eta+|x+y|)}.                                 \tag{15.4}
\]
Indeed for $|x+y|\le\eta$ the real part of $z'$ gives a lower bound $\gg\eta$; for $\eta<|x+y|\le1$ the imaginary part gives $\gg|x+y|$; outside this range the hyperbolic sine bound applies. Constants are uniform on the disks. In particular the numerator circles do not pass through a singularity.

Stirling's formula in compact real-part strips, including bounded heights by continuity, gives
\[
 \begin{aligned}
 |(h_0-h_1)^{-1}|&\ll
 q^{-\Re z'}\,\frac{(1+|x|+|y|)^C
     e^{\pi(|x|+|y|-|x+y|)/2}}{\min(1,\eta+|x+y|)},\\
 |(h_0+h_1)/(h_0-h_1)|&\ll
 \frac{e^{\pi(|x-y|-|x+y|)/2}}{\min(1,\eta+|x+y|)} .
 \end{aligned}                                             \tag{15.5}
\]
For example at $x=T,y=-T,u=v=0$ the second is exactly $\cosh(\pi T)/|\sin(\pi\eta)|$ in absolute value. Thus independent untwisted error magnitudes can be amplified exponentially in opposite heights. Rapid polynomial decay alone is not sufficient to offset them over all heights.

For fixed rational functions of the GWX class
\[
 f_j(\xi)=\xi^j(1+\xi)^{-A-j},\qquad j=0,1,\dots,
\]
the transform is $\widetilde f_j(s)=\Gamma(s+j)\Gamma(A-s)/\Gamma(A+j)$, and similar formulae apply after multiplying by $\xi$ when $A$ is large. Their transforms decay as a fixed polynomial times $e^{-\pi|\Im s|}$ on the moving line. Thus for a generic product rational weight the error integrated against its double Mellin transform, after Cauchy differentiation, is bounded by
\[
 O_{f,g}\big(\varphi^*(q)\epsilon(q)\eta^{-2}
                              (1+\log(1/\eta))\big).         \tag{15.6}
\]
Indeed $q^{-\Re z'}\le1$; the exponential factor from the weights leaves at least $e^{-\pi(|x|+|y|)/2}$ and polynomial growth. The remaining singularity $1/(\eta+|x+y|)$ near zero is integrable with a logarithmic loss after the change to sum and difference variables. Each Cauchy derivative costs a factor $4/\eta$, giving $\eta^{-2}$ for two. This already improves the crude pointwise loss $\eta^{-3}$, but the next construction eliminates even the logarithmic factor.

## 3. An exact-target selector with a Mellin zero

Let $V(u,v)$ be a finite sum of products of rational functions in the preceding class, allowing multiplication of a factor by $u$ or $v$. Choose exponents sufficiently large so all weights and derivatives decay in each coordinate and are bounded at the origin. Define
\[
 W(u,v)=-(u\partial_u+v\partial_v+1)V(u,v).
\]
Integration by parts in the Mellin transform gives the exact identity
\[
            \widetilde W(s,t)= (s+t-1)\widetilde V(s,t)=z\widetilde V(s,t).
                                                                    \tag{15.7}
\]
Boundary terms vanish for positive real Mellin parts in a fixed bounded strip, by boundedness at zero and the rational tails. Notice this vanishing factor is the **base** $z$, independent of numerator perturbations on the Cauchy circles. The required cancellation on the full circles holds because
\[
 \frac{|z|}{\min(1,\eta+|x+y|)}\ll 1+|x+y|,\qquad
       \Re z'\ge 3\eta/2.
\]
This verifies that using $z$ rather than variable $z'$ causes no loss in (15.5).

Combining (15.1), (15.3)–(15.5) and (15.7), the Mellin-weighted error after taking the mixed numerator derivative obeys, uniformly on the ratio-height box,
\[
 |\widetilde W(s,t)\partial_u\partial_v\mathcal E_q(0,0)|
 \ll_W \varphi^*(q)\epsilon(q)\eta^{-2}
           (1+|x|+|y|)^C e^{-\pi(|x|+|y|)/2}.               \tag{15.8}
\]
This follows by the two-variable Cauchy formula on radii $\eta/4$; the bounds on its boundary just proved are integrable in $x,y$, uniformly in $\eta$. In particular the logarithmic loss of (15.6) has disappeared. For arbitrary holomorphic errors bounded only on shrinking disks, Cauchy's $\eta^{-2}$ factor cannot generally be improved (the example $uv/r^2$ has unit boundary size on radius $r$ and mixed derivative $r^{-2}$). This statement does not claim that structured true ratios errors have no additional cancellation. Nor does it establish global optimality of this particular sufficient input.

The weight is compatible with a Goldbach lower bound, despite the sign-changing radial derivative. Choose compact smooth $f,g$ as in (15.2), set
\[
 V_0(u,v)=(1-u-v)f(u)g(v),\qquad
 W_0=-(u\partial_u+v\partial_v+1)V_0 .
\]
Then on the line $u+v=1$,
\[
             W_0(u,v)=f(u)g(v)\ge0.                         \tag{15.9}
\]
Off that line $W_0$ may change sign; this is deliberate. Its support is contained in $(1/3,2/3)^2$, so the only positive integer sum in its support is $1$. In particular the normalized sum over $N\mid n+m$ for this weight is exactly the desired weighted Goldbach sum. The compact smooth $V_0$ has been introduced only as a limit of rational functions, not for claiming that its own Fourier decay offsets the inverted ratios. 

## 4. Moving-line analytic bounds, conductor truncation and main-term evaluation

Take $L=\log(2N)$, $\eta_N=1/L$. For the large conductors $q\mid N$, $q>\sqrt N$, the line $\eta_N$ lies in the interval specified in $(\mathrm{RL})$. Errors after summing (15.8), dividing by $\varphi(N)$ and using the normalized coefficient factor $N^{2\sigma-1}$ satisfy
\[
 \frac{N^{2\eta_N}}{\varphi(N)}
       \sum_{\substack{q\mid N\\q>\sqrt N}}
       O_W(\varphi^*(q)\epsilon(q)L^2)=o_W(1),               \tag{15.10}
\]
because $\sum_{q\mid N}\varphi^*(q)=\varphi(N)$ and
$\log(2q)\ge L/2$ for those conductors, so $\sup_{q>\sqrt N}L^2\epsilon(q)\to0$. If the numerator error in (15.1) is proportional instead to $q$, then $\sum_{q\mid N}q/\varphi(N)\le(N/\varphi(N))^2\ll(\log\log N)^2$ accounts for the claimed extra loglog factor.

Here we justify the moving-line estimates needed to handle the remaining integral and conductor ranges. The source uses arithmetic kernels in (2.3)–(2.7):
\[
 \begin{split}
 F_p(z)&=(1-2/p+p^{-1-z})/(1-1/p)^2,\\
 D_q(z)&=(q/\varphi(q))^2\zeta(z)\prod_{p\nmid q}F_p(z)
                                      \prod_{p\mid q}(1-p^{z-1}),\\
 C_q(z)&=\zeta(1-z)(q/\varphi(q))^2
                   \prod_{p\nmid q}F_p(z)\prod_{p\mid q}(1-p^{z-1}),\\
 P_q(z)&=\sum_{(n,q)=1}\Lambda(n)^2 n^{-1-z}.
 \end{split}
\]
On $\Re z=2/L$, $P_q(z)=O(L^3)$ by comparison with $\sum(\log n)^2n^{-1-2/L}$. More sharply than using an unspecified $q^\varepsilon$, the product $\prod_{p\nmid q}|F_p(z)|\ll\zeta(1+2/L)\ll L$ uniformly: its local factor is bounded by $1+p^{-1-2/L}+O(p^{-2})$. The finite factor satisfies
\[
 \prod_{p\mid q}|1-p^{z-1}|
 \le\prod_{p\mid q}(1+e^2/p)\le(q/\varphi(q))^{e^2}
 \ll(\log\log(3N))^{e^2}
\]
since $q\le N$. For $\zeta(1-z)$, the elementary Euler summation formula in $\Re w\ge1/2$ bounds it by $O(1+|w|+1/|w-1|)=O(L+|\Im z|+1)$ here. Thus $C_q(z)$ is bounded by $O(L^{20}(1+|\Im z|)^C)$, a deliberately loose fixed log power. The same logarithmic-polynomial type holds for Gamma products $X_{q,e}(s)X_{q,e}(t)$, by Stirling, with $q^{-2\eta_N}\le1$.

Under GRH the local log-derivative expansion gives on $\Re s=1/2+\eta_N$, for every primitive nonprincipal character,
\[
 L'/L(s,\chi)\ll L\log^2(3q+|x|).
\]
Indeed nearby zeros are a distance at least $\eta_N$ from the contour and there are $O(\log(2q(2+|x|)))$ per unit neighborhood; the remaining local expansion and gamma factors are bounded by polynomial logarithms. The primitive zeta pole at 1 is away from this contour; its contribution is treated separately below. The bound is uniform for unbounded $x$ in the stated height-polynomial sense.

These estimates show that the actual parity-weighted derivative sum and its proposed model (3.10) on the moving line are each
\[
 O\big(\varphi^*(q)L^{20}(1+|x|+|y|)^C\big)
\]
for $q>1$ with $\varphi^*(q)>0$, enlarging harmless constants if needed. The tail outside the ratio-height box $|x|,|y|\le100\log\log(3q)$ at $q>\sqrt N$ is consequently negligible after the Mellin integration: exponential decay of the fixed rational weights absorbs the polynomial height factor and the fixed log power. More explicitly leaving half the decay exponent $e^{-\pi(|x|+|y|)/2}$ costs only a fixed weight-dependent constant and gives tail smaller than $L^{-100}$ after the log-power budget above. No ratio-error estimate is required there.

For $1<q\le\sqrt N$, the entire actual derivative sum and its model have those same crude bounds and integrable weight. Their normalized total is $O_W(L^{20}\sqrt N\,\tau(N)/\varphi(N))=N^{-1/2+o(1)}$, since $\varphi^*(q)\le q$. So neither a ratios assumption at low conductors nor a growing implicit constant from a fixed-line conjecture is used.

**Reduction from characters modulo N.** Mellin invert the finite product rational sum with the true characters mod $N$ on a line of absolute convergence. For primitive nonprincipal inducing characters shift to $1/2+\eta_N$ using GRH; trivial zeros are left of the contour. For the primitive principal zeta use the pole residue and the remaining contour. The imprimitive correction can also be bounded directly in the prime sums: each rational weight in question is bounded at zero and rapidly decreasing, so the total correction at powers of primes dividing $N$ is $O_W(L^2)$ (split powers below and above $N$). Each nonprincipal primitive weighted prime sum is $O_W(\sqrt N L^C)$ by the shifted Mellin line. Hence their product corrections are $o(1)$ after division by $N$ and character averaging. For the one principal character use the $O(N)$ weighted sum and its extra $1/\varphi(N)$ normalization, again giving $o(1)$. Pairs with $(mn,N)>1$ and $N\mid m+n$ are supported on powers of a common $p\mid N$; their total logarithmic product with a bounded decaying rational test is $O_W(L^3)$ before division by $N$ and hence negligible. These arguments work termwise for a finite sum of rational product weights.

**Main terms.** We use the exact analytic and Euler identities of GWX (3.10)–(3.13) and Proposition 2.1, not the conclusion of their power-saving theorem. Combining the two exact parity inversion main terms and differentiating gives their model
\[
 \Delta(q)P_q(z)+
 [M_0(q)X_{q,0}(s)X_{q,0}(t)
  -M_1(q)X_{q,1}(s)X_{q,1}(t)] C_q(z),\quad
       \Delta(q)=M_0(q)-M_1(q),\quad |\Delta(q)|\le2.
\]
All terms proportional to $\Delta(q)$ contribute $O_W(N^{-1+o(1)})$ after our normalization, by the log-power bounds and the $\tau(N)$ possible conductors. The remaining Gamma difference uses their duplication identity
\[
 \tfrac12(X_{q,0}(s)X_{q,0}(t)-X_{q,1}(s)X_{q,1}(t))\,\Xi(z)
    =q^{-z}\frac{\Gamma(1-s)\Gamma(1-t)}{\Gamma(1-z)},
\quad \Xi(z)=2(2\pi)^{-z}\Gamma(z)\cos(\pi z/2).
\]
With $F_W(x)=\int_0^x W(u,x-u)\,du$, their Mellin--Barnes identity gives
\[
 \frac1{2\pi i}\int_{(\sigma)}
  \widetilde W(s,1+z-s)
    \frac{\Gamma(1-s)\Gamma(s-z)}{\Gamma(1-z)}\,ds
                    =\widetilde F_W(z),\qquad \Re z=2\eta_N .
\]
The conditions $0<\Re z<\sigma<1$ hold eventually and the interchange is absolute (rapidly decaying rational tests). The additive convolution $F_W$ has smooth Mellin decay on the closed strip from near zero to $3/2$: every fixed derivative under $x\,d/dx$ is $O_W(x)$ at zero and decays by a fixed high power at infinity, by splitting the integral at $x/2$, just as in §3.3–3.4 of GWX. Hence contour shifts of the individual finite conductor terms are justified. No error estimate for the ratio family is used on the shifted $z$ contours, which contain only the exactly specified main terms.

For $q>1$, $D_q$ has no pole at $z=1$: the finite product has a cancelling zero. Move its integral from $\Re z=2\eta_N$ to $3/2$. Add the $q=1$ term and subtract it again; the full sum over $q\mid N$ gives the exact Euler identity of their Proposition 2.1,
\[
 \frac1{\varphi(N)}\sum_{q\mid N}\varphi^*(q)q^{-z}D_q(z)
        =\sum_{N\mid h}\mathfrak S(h)h^{-z}\qquad(\Re z>1).
\]
The subtracted $q=1$ integral can be shifted to $1/4$, producing from the simple pole at $1$ precisely $N\widetilde F_W(1)/\varphi(N)=N\widetilde W(1,1)/\varphi(N)$, which cancels the normalized principal pole term of the original character product. Its residual integral is $O_W(N^{1/4}/\varphi(N))=o(1)$. These exact algebraic contour operations are the same as the source; only the weak error estimate and the new Mellin-zero tests differ. This proves, from (15.8)–(15.10), 
\[
 \boxed{\quad
 N^{-1}\!\!\sum_{N\mid n+m}\Lambda(n)\Lambda(m)W(n/N,m/N)
 =\sum_{k\ge1}\mathfrak S(kN) F_W(k)+o_W(1)
 \quad}                                                     \tag{15.11}
\]
for every fixed rational Mellin-zero weight as in §3. The $\mathfrak S(kN)$ sum converges absolutely by polynomial tail decay. This is a weighted all-multiples asymptotic; it has not assumed or proved any stronger error on the sharp unweighted sum.

## 5. Compact central test by weighted C¹ approximation, with unconditional comparison

It remains to compare the rational Mellin-zero weights with $W_0$ from (15.9), without reviving a stronger ratios hypothesis for the comparison majorant.

Fix an integer $A>3$ and $w_A(u)=(1+u)^{-A}$. The classical dimension-two upper-bound sieve applied to $n(M-n)$ gives, uniformly for even $M\ge4$, $\#\{p,M-p\text{ prime}\}\ll M\mathfrak S(M)/\log^2M$. This standard result counts roots modulo $p$ equal to one when $p\mid M$ and two otherwise; choosing sieve primes up to a sufficiently small fixed power of $M$ gives the dimension-two product with the same singular series and bounded remainder, and pairs containing a small prime cost less. See [Selberg's 1950 ICM exposition](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1950.1/ICM1950.1.ocr.pdf) and [Tao, sieve theory lecture, Goldbach exercise 25](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/). We require only the usual absolute-constant order bound. Counting proper prime powers adds $O(\sqrt M\log^2M)$ in von Mangoldt weights, so
\[
 R(M)=\sum_{n+m=M}\Lambda(n)\Lambda(m)\ll M\mathfrak S(M).
\]
Therefore for even $N$,
\[
 \begin{split}
 \sum_{N\mid n+m}\Lambda(n)\Lambda(m)w_A(n/N)w_A(m/N)
 &\ll\sum_{k\ge1}(1+k/2)^{-A}R(kN)\\
 &\ll_A N\mathfrak S(N).
 \end{split}                                                \tag{15.12}
\]
Use $\mathfrak S(kN)\le\tau(k)\mathfrak S(N)$ and convergence of $\sum k(1+k)^{-A}\tau(k)$. For the analogous main-term comparison, $(w_A*w_A)(k)\ll_A(1+k)^{-A}$ follows by splitting at $k/2$. These are unconditional upper bounds; GWX use a stronger ratios theorem to obtain their comparison (3.16), but the order-of-magnitude bound alone suffices here.

Choose $B_0=A+2$. The smooth function
\[
 F(x)=(1-x)^{-B_0} f(x/(1-x))
\]
extends smoothly by zero near $x=0$ and $x=1$. Approximate $F$ in $C^1([0,1])$ by a polynomial $P$: approximate the continuous derivative uniformly by a polynomial, integrate it, and match the value at zero. For any prescribed $\varepsilon>0$, the resulting $f_R(u)=w_{B_0}(u)P(u/(1+u))$ is in the rational class and obeys
\[
 |f_R-f|+|u(f_R-f)'|\ll_{B_0}\varepsilon w_{B_0}(u).
\]
Indeed $u\,\partial_u$ differentiating the approximant in $x=u/(1+u)$ produces a bounded multiplier $u/(1+u)^2$, and differentiating the common weight produces $-B_0u/(1+u)$. Construct $g_R$ similarly. Set $V_R=(1-u-v)f_R(u)g_R(v)$ and $W_R=-(u\partial_u+v\partial_v+1)V_R$. This is an allowed finite rational sum with the Mellin-zero factor. The weighted $C^1$ bounds and $1+u+v\le(1+u)(1+v)$ give everywhere
\[
             |W_R-W_0|\ll_{f,g,A}\varepsilon\, w_A(u)w_A(v).
\]
Apply (15.11) to the fixed rational approximants, then (15.12) and the analogous main-term estimate to replace $W_R$ by $W_0$, paying at most $O(\varepsilon\mathfrak S(N))$ on each side after normalization. Since $\mathfrak S(N)$ is bounded below on even $N$, the $o_{W_R}(1)$ ratio error is $o(\mathfrak S(N))$ for each fixed $\varepsilon$. Let $N\to\infty$ first and then $\varepsilon\downarrow0$; the constants of approximation in the $o(1)$ are not assumed uniform as the approximants vary. By (15.9) and the support restriction, this proves (15.2). The normalized contribution from proper prime powers is $O(N^{-1/2}\log^2 N)=o(1)$, proving the stated sufficient asymptotic for genuine prime pairs.

## 6. Scope, alternatives, and remaining obstruction

*Without the Mellin zero*, the exact same moving-line argument yields the general rational test estimate (15.11) from the slightly stronger relative ratio error $o(\varphi^*(q)/((\log q)^2\log\log q))$, by (15.6). The selector gains the loglog factor, while the GRH contour at distance $\asymp1/\log N$ has eliminated any need for a fixed power saving. Within the simple arbitrary-holomorphic-error/disk-supremum technique the double differentiation costs two powers of this distance. Offloading that cost requires further structure or an actual logarithmic-derivative hypothesis. The log-saving exponent here is not claimed optimal among all ratio arguments.

*Direct compact target at additive precision.* A different, stronger subpower-saving hypothesis on a larger box would permit direct work with A14's compact windows instead of the rational approximation. To make the scaling explicit, take fixed Gevrey order $p>1$ for $f,g$ as functions in the log variable, so repeated integration by parts and the derivative bounds give transforms $\ll e^{-b|t|^{1/p}}$ uniformly on the moving real strip, for some fixed $b>0$. Choose $T=C(\log\log q)^p$, with $C$ large enough for the analytic tails to dominate fixed powers of $\log N$. On the ratio box the exponential loss (15.5) is at worst $e^{\pi T}$ up to powers of $T,\eta^{-1}$. With the same Mellin-zero construction this is compensated by a raw relative error $\ll\exp[-C'(\log\log q)^p]$ for $C'>\pi C$ sufficiently large. The low-conductor argument, model evaluation and principal terms of §4 then give a direct additive $o(1)$ error for the normalized compact test, and hence the fixed-gap A14 conclusion. This is still a subpower conductor saving, but stronger in precision/height than $(\mathrm{RL})$. It is not needed for the relative positive result (15.2). 

A nonzero compactly supported smooth function cannot itself have uniform exponential decay of its Fourier transform: exponential decay would make the inverse Fourier function analytic in a nonempty strip, where its open interval of zeros forces it identically zero. Applied in the log variable, the same argument excludes uniform pointwise exponential compensation on the exact antidiagonal for a nonnegative disjoint pair: the product $\tilde f(\sigma+ix)\tilde g(\sigma-ix)$ is the Fourier transform of a nonzero compactly supported cross-correlation. Thus merely saying "smooth cutoff has rapid decay" cannot compensate the $e^{\pi T}$ parity inverse uniformly to arbitrarily large $T$. This is a pointwise domination obstruction, not an impossibility theorem for more subtle signed or averaged error cancellation.

The important remaining input is the actual raw primitive-family ratio estimate (15.1), uniform near the critical line for composite and prime conductors, both numerator configurations and holomorphic disks. It is not a restatement of a prime-pair correlation or a required Goldbach lower bound: it concerns standard analytic ratio averages and the independently specified Euler-product main terms on a specified low-height region. Neither GRH nor the existing published GWX conditional implication proves (15.1). Our derivation establishes a simpler sufficient hypothesis, not its truth.

The final $N\to\infty$ conclusion has no explicit numerical threshold from the qualitative ratio rate, so a separate effective proof and finite verification would be required to conclude Goldbach for every even $N\ge4$.

**Verification:** companion verify.mjs executed 961 exact rational/integer comparisons for the selector and radial derivative identities on finite examples, divisor/primitive-count normalization, and a log-power budget. These checks are not an analytic proof of the assumed ratios estimates or a Lean formalization.
