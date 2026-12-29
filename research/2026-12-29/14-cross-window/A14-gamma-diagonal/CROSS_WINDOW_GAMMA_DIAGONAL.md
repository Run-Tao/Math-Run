# A14. A disjoint-window Gamma diagonal and a parity comparison criterion

**Post-GRH research, 2026-12-29.** Two exact cross-window identities and a geometric sharp constant are proved here. They give a substantially more focused one-sided zero-pair target for binary Goldbach. The crucial signed off-index correlation is **not** bounded in this note. Dirichlet GRH is used with the external verification status recorded in A13. No new Lean compilation is claimed.

## 1. A cross-window projection with no arithmetic diagonal

Fix nonnegative real $f,g\in C_c^\infty((1/3,2/3))$ with $f$ supported strictly left of $1/2$, $g$ supported strictly right of $1/2$. Both are nonzero and bounded by one. We shall usually take $g(v)=f(1-v)$ to ensure that the windows match the additive reflection. Define, for even $N>2$,
\[
 G_{fg}(N)=\frac1N\sum_{\substack{n+m=N\\(nm,N)=1}}
 \Lambda(n)\Lambda(m) f(n/N)g(m/N).
\]
Define
\[
 P_{\chi,w}(N)=N^{-1/2}\sum_n\Lambda(n)\chi(n)w(n/N),
 \quad \Phi_w(v)=\sqrt v\,w(v),\quad
 Z_{\chi,w}(N)=\sum_{\rho_{\chi^*}=1/2+i\gamma}
       N^{i\gamma}\widetilde\Phi_w(i\gamma).
\]
The tilde is the ordinary Mellin transform $\widetilde\Phi(s)=\int_0^\infty\Phi(v)v^{s-1}dv$, and $\chi^*$ is the primitive inducing character of $\chi\bmod N$. Count zero multiplicities. The character parity is unchanged by primitive induction.

Odd-character orthogonality gives for units $n,m$ modulo $N$
\[
 \frac2{\varphi(N)}\sum_{\chi(-1)=-1}\chi(n)\overline{\chi(m)}
 ={\bf1}_{n=m\bmod N}-{\bf1}_{n=-m\bmod N}.
\]
For the disjoint supports the first term never occurs; the second requires $n+m=N$. Consequently the **exact** finite prime-power identity is
\[
 \frac2{\varphi(N)}\sum_{\rm odd} P_{\chi,f}\overline{P_{\chi,g}}
 =-G_{fg}(N).                                               \tag{14.1}
\]
The same even-character average is $+G_{fg}(N)$ and includes the principal character. This is just the polarized projection mechanism of Li--Liu ([Hexagon 10 December version, eq. (2.2), §8](https://hexagonmath.org/pdf/2612.01076v1)); the new content below is the exact evaluation of a zero-index diagonal and the resulting narrowed target. 

Under GRH the usual smooth explicit formula supplies, uniformly over nonprincipal $\chi\bmod N$,
\[
 P_{\chi,w}=-Z_{\chi,w}+O_w(N^{-1/2}\log(2N)).
\]
Indeed the primitive explicit formula has the nontrivial zero residues $-Z$; its trivial-zero correction is $O_w(N^{-1/2})$ even for parity zero, while prime powers affected by the imprimitive Euler factors have total von Mangoldt weight $O_w(\log N)$ on a fixed relative support interval. The local zero count $\ll\log(2d_\chi(|\gamma|+2))$ per unit-height bin and rapid Mellin decay give $|Z_{\chi,w}|\ll_w\log(2N)$. Thus the normalized odd cross moment of the zero sums satisfies
\[
 C_{fg}^-:=\frac2{\varphi(N)}\sum_{\rm odd}
              Z_{\chi,f}\overline{Z_{\chi,g}}
 =-G_{fg}(N)+O_{f,g}(N^{-1/2}(\log N)^2).                    \tag{14.2}
\]
This error includes the absolute cross terms of the approximation, not just its square. The average is real (characters can be paired with their complex conjugates); taking the real part throughout gives the same conclusion, without presuming the individual character spectrum is symmetric.

## 2. Exact negative contribution of the single-zero index

For a fixed primitive nonprincipal character of parity $a\in\{0,1\}$, write $m(\gamma)$ for each ordinate's root multiplicity, and consider the diagonal
\[
 \mathcal D_a(f,g)=\sum_\gamma m(\gamma)
      \widetilde\Phi_f(i\gamma)\overline{\widetilde\Phi_g(i\gamma)}.
\]
This is the portion of a squared or crossed double sum in which the **same indexed zero** is used twice, not the full equal-ordinate contribution $m(\gamma)^2$. If a zero is repeated, the additional $m(\gamma)(m(\gamma)-1)$ terms will remain in the off-index statistic.

The following formula is independent of conductor and the particular character:
\[
 \boxed{\ \mathcal D_1(f,g)=-\kappa_o,\qquad
         \mathcal D_0(f,g)=-\kappa_e,\ }                      \tag{14.3}
\]
where
\[
 \kappa_o=\int\!\!\int f(u)g(v)\frac{u}{v^2-u^2}\,du\,dv,\qquad
 \kappa_e=\int\!\!\int f(u)g(v)\frac{v}{v^2-u^2}\,du\,dv .    \tag{14.4}
\]
The integrals are over the support product, $u<1/2<v$. Both constants are finite and strictly positive. The distinction in (14.3) is between **primitive nonprincipal** odd and even characters. The zeta pole means that the principal character must be handled separately.

### 2.1 Proof of (14.3), including normalization

Put $F(x)=e^{x/2}f(e^x)$, $J(x)=e^{x/2}g(e^x)$, and
\[
 k(s)=\int_\mathbb R F(x)J(x-s)\,dx,\qquad
 h(t)=\int_\mathbb R k(s)e^{its}\,ds .
\]
Then for real $t$, $h(t)=\widetilde\Phi_f(it)\overline{\widetilde\Phi_g(it)}$; extend the product holomorphically by using $\widetilde\Phi_g(-it)$ in place of conjugation. Since the support of $F$ lies strictly to the left of that of $J$, $k$ is nonnegative, smooth, compactly supported within $(-\log2,0)$ and is zero near zero. Consequently $k(0)=0$ and $k(\pm\log n)=0$ for every integer $n\ge2$. The entire $h$ is rapidly decaying on horizontal strips. For real backgrounds $h(-t)=\overline{h(t)}$, not necessarily $h(-t)=h(t)$.

Use the Fourier inversion normalization $(2\pi)^{-1}\int h(t)e^{-its}dt=k(s)$. The classical Weil explicit formula for a primitive nonprincipal Dirichlet character of conductor $r$, written in this convention, gives
\[
 \sum_\gamma m(\gamma) h(\gamma)
 =\frac{\log(r/\pi)}{2\pi}\int_{\mathbb R}h(t)\,dt
 +\frac1{2\pi}\int_{\mathbb R}h(t)
       \Re\psi\big((1/2+a+it)/2\big)\,dt
 -\sum_{n\ge2}\frac{\Lambda(n)}{\sqrt n}
       [\chi(n)k(\log n)+\overline{\chi(n)}k(-\log n)].
                                                                    \tag{14.5}
\]
Here $\psi=\Gamma'/\Gamma$. For clarity, the term $\log(r/\pi)$ and all prime terms vanish exactly for our test; no zero independence is used. A version of the Fourier-transformed Gamma kernel can be found in [Andrew Booker, Bristol 2018 lecture, pp. 7–8](https://aimath.org/wp-content/uploads/bristol-2018-slides/Booker-talk.pdf); that displayed even real-test formula is not used directly for the odd complex-test case. We detail the normalization for our case.

Define $H(s)=h(-i(s-1/2))$ and apply residues to the logarithmic derivative of the completed primitive Dirichlet function $\Lambda_\chi(s)=(r/\pi)^{(s+a)/2}\Gamma((s+a)/2)L(s,\chi)$, times $H(s)$, on the two lines $c>1$ and $1-c$. For a nonprincipal primitive character the completion is entire; its zeros are precisely the nontrivial zeros. The standard contour argument uses heights avoiding zeros; by the local zero count in a unit interval $O(\log(r(|t|+2)))$ one can choose horizontal heights at distance $\gg1/\log(r(|t|+2))$ from all nearby ordinates, and the completed log-derivative bound from its Hadamard expansion is polynomial on those horizontal segments. Rapid decay of $H$ makes the horizontal integrals vanish. GRH identifies $H(\rho)=h(\gamma)$. The completed functional equation changes the left integral into the right integral for $\bar\chi$ and $H(1-s)$, with a plus sign in the resulting sum of right integrals.

Expanding each completed log derivative on the right line gives the conductor constant divided by two, Gamma log derivative divided by two, and the absolutely convergent $L'/L$ series. Fourier inversion of the series terms gives $n^{-1/2}k(\log n)$ and $n^{-1/2}k(-\log n)$ respectively. The Gamma terms can be moved to the line $1/2$ without hitting poles. There $H(1/2+it)=h(t)$, $H(1/2-it)=h(-t)$; changing $t$ to $-t$ in the latter Gamma term gives the real-part factor in (14.5) with coefficient $1/(2\pi)$. This proves the stated signs and avoids any erroneous assumption of symmetry for zeros within an individual complex character.

It remains to calculate the Gamma integral. The digamma identity for $\Re z>0$ is
\[
 \psi(z)=-\gamma_E+\int_0^\infty
              \frac{e^{-w}-e^{-zw}}{1-e^{-w}}\,dw .
\]
Since $\int h/(2\pi)=k(0)=0$, the constant terms disappear. Substitute $z=(1/2+a+it)/2$, take real parts within the digamma integrand, and use
\[
 \frac1{2\pi}\int_\mathbb R h(t)\cos(tw/2)\,dt
        =\tfrac12(k(w/2)+k(-w/2)).
\]
The interchange is legitimate: near $w=0$, the difference numerator divided by $1-e^{-w}$ is bounded by $C(1+|t|)$, integrable against the Schwartz function $h$; above $w=1$ both exponentials decay. With $v=w/2$ the factor $1/2$ from the cosine inversion cancels the factor $2$ from $dw$. We obtain
\[
 \mathcal D_a(f,g)=
 -\int_0^\infty\frac{e^{-(a+1/2)v}}{1-e^{-2v}}\,
            (k(v)+k(-v))\,dv .                              \tag{14.6}
\]
There is no extra factor two or $\pi$. As $k(v)=0$ for $v\ge0$, substitute $u=e^x$, $w=e^y$ with $y-x=v>0$. The weight from $F(x)J(y)\,dxdy$ is $f(u)g(w)\,du\,dw/\sqrt{uw}$. For $a=1$ the remaining kernel is
\[
 \frac1{\sqrt{uw}}\frac{(u/w)^{3/2}}{1-u^2/w^2}
       =\frac{u}{w^2-u^2},
\]
and for $a=0$ it is $w/(w^2-u^2)$. This proves (14.3)–(14.4). In particular it is a **negative** real diagonal even for complex characters without individual conjugation symmetry.

## 3. The narrowed off-index criterion, including truncation

Define $O^-(N)$ to be the average over odd characters, with the same factor $2/\varphi(N)$, of
\[
 \sum_{\substack{i,j\text{ indexed nontrivial zeros of }\chi^*\\i\ne j}}
       N^{i(\gamma_i-\gamma_j)}
       \widetilde\Phi_f(i\gamma_i)
       \overline{\widetilde\Phi_g(i\gamma_j)}.                \tag{14.7}
\]
The italicized indexing is essential: zeros of the same ordinate may have distinct indices, and those cross terms **remain**. All double sums converge absolutely for each character and N because the Mellin windows are smooth. Exactly half the characters modulo $N>2$ are odd. Therefore (14.2) and (14.3) yield
\[
 \boxed{\ G_{fg}(N)=\kappa_o-\Re O^-(N)
                  +O_{f,g}(N^{-1/2}(\log N)^2).\ }          \tag{14.8}
\]
This is a zero-pair reformulation of a central Goldbach correlation, not an independent proof of its lower bound. Its new feature is the *explicit negative Gamma diagonal*; it has removed the $\log N$-sized diagonal subtraction without approximating it. The remaining verification is a signed bounded-scale off-index estimate.

For a concrete fixed window choose the smooth cutoffs so $f=1$ on $[11/32,15/32]$, supported in $[27/80,19/40]\subset(1/3,1/2)$, with $0\le f\le1$, and $g(v)=f(1-v)$. Such a cutoff is readily constructed from a smooth step on each transition interval (each has width $1/160$). On the plateau product, $u\ge11/32$, $v\le21/32$. The kernel $u/(v^2-u^2)$ increases with $u$ and decreases with $v$, so is at least
\[
 (11/32)/((21/32)^2-(11/32)^2)=11/10 .
\]
Each plateau has length $1/8$, giving the exact lower bound
\[
 \kappa_o\ge11/640.                                         \tag{14.9}
\]
For **every** sufficiently large even $N$, a sufficient unproved condition is thus $\Re O^-(N)\le11/1280$, or in general $\Re O^-(N)\le\kappa_o-\epsilon$ for a fixed $\epsilon>0$. By (14.8) the central normalized correlation is then bounded below by a positive constant. Terms with a proper prime power contribute $O(N^{-1/2}\log^2 N)$ to this count, so true ordered central prime pairs have logarithmic weight $\gg N$ and hence number $\gg N/\log^2 N$. Positivity at only a density-one set of $N$ would not suffice.

### 3.1 A bounded-scale test on the high conductors and low physical heights

Define $O^-_{\mathrm{high},H}$ by retaining in (14.7) only $\chi$ with inducing conductor $d_\chi>N/D$, and only pairs with both $|\gamma_i|,|\gamma_j|\le H$. In A13 take $D=\exp(K(\log\log N)^2)$, $H=(\log N)^c$, fixed $c>0$. Given any fixed $A>0$, one can choose $K=K(A)$ so
\[
 O^-_{\mathrm{high},H}(N)
       =O^-(N)+O_{f,g,A,c}((\log N)^{-A}).                   \tag{14.10}
\]
To see this, write the off-index sum as $Z_f\overline Z_g$ minus the single-index diagonal. The uniform bounds $Z_w=O_w(\log N)$ and $Z_{w,|\gamma|>H}=O_{w,B}(\log N H^{-B})$ give an absolute product truncation error $O_{f,g,B}(\log^2 N H^{-B})$, while the single-index tail is $O_{f,g,B}(\log N H^{-B})$ by the same local zero count and the decay of the product Mellin test. The low-conductor discarded fraction in the odd average is bounded by $2(N/\varphi(N))\sum_{k\mid N,k\ge D}1/k$. Its log-power Rankin bound was proved in A13; multiply by the worst-case $O(\log^2 N)$ energy per character. Thus both height and conductor tails are controlled, including the cross terms. The fixed-gap condition can be imposed on the truncated statistic.

### 3.2 A polynomially decreasing gap (tradeoff)

If a fixed positive gap is too strong, fix $0<\eta<1/2$, choose $\eta<\delta<1$ and any fixed $c>0$, and instead use $D=N^\delta$, $H=N^c$. A uniform bound on the normalized omitted conductor fraction is $O(N^{-\delta+o(1)})$, even including parity normalization: the number of characters whose conductor divides $N/k$ is $\varphi(N/k)\le N/k$, and use $\tau(N)=N^{o(1)}$, $N/\varphi(N)=N^{o(1)}$. Multiplying by the $O(\log^2N)$ cross-energy bound gives $o(N^{-\eta})$. Rapid Mellin decay with a sufficiently large fixed decay exponent gives the same accuracy for the height and diagonal tails. Therefore the weaker conjectural input
\[
 \Re O^-_{\mathrm{high},H}(N)\le\kappa_o-N^{-\eta}
\]
still implies $G_{fg}(N)\ge(1-o(1))N^{-\eta}$, since the explicit-formula error in (14.8) and the prime-power contribution are also $o(N^{-\eta})$. This yields $\gg N^{1-\eta}/\log^2N$ genuine ordered central prime pairs. The restriction $\eta<1/2$ here is for this specific error budget and ordinary prime-power removal, not an intrinsic necessary barrier of the method.

## 4. Exact even/odd sum rule and a second one-sided parity criterion

The even characters include $\chi_0$, whose prime-sum term is not negligible. Let $O^+(N)$ denote the analogous off-index average over **even nonprincipal** $\chi\bmod N$, still with coefficient $2/\varphi(N)$ rather than renormalizing the reduced family. Write $I_f=\int f$, $I_g=\int g$. By RH and smooth explicit formula,
\[
 P_{\chi_0,w}=\sqrt N I_w+O_w(\log N);
\]
the imprimitive removed Euler factors contribute even less. Hence
\[
 \frac2{\varphi(N)}P_{\chi_0,f}\overline{P_{\chi_0,g}}
 =\frac{2N}{\varphi(N)}I_fI_g+o_{f,g}(1).
\]
The even nonprincipal twisted prime cross moment therefore equals $G_{fg}(N)-2NI_fI_g/\varphi(N)+o(1)$. Ordinary primitive GRH explicit formula applies to all this nonprincipal family. The even nonprincipal diagonal has weight exactly $1-2/\varphi(N)$ times $-\kappa_e$, since there are $\varphi(N)/2-1$ such characters. Thus
\[
 \begin{split}
 \Re O^-&=\kappa_o-G_{fg}(N)+o(1),\\
 \Re O^+&=(1-2/\varphi(N))\kappa_e
       +G_{fg}(N)-\frac{2N}{\varphi(N)}I_fI_g+o(1).
 \end{split}
\]
In particular
\[
 \begin{split}
 \Re(O^-+O^+)
   &=\kappa_o+\kappa_e-\frac{2N}{\varphi(N)}I_fI_g+o(1),\\
 \Re(O^--O^+)
   &=\kappa_o-\kappa_e+\frac{2N}{\varphi(N)}I_fI_g-2G_{fg}(N)+o(1).
 \end{split}                                                \tag{14.11}
\]
The first identity has **no Goldbach term at all**, while the second contains the entire reflected correlation. This explains concretely why merely proving an untwisted total off-index cross-pair average cannot by itself recover the required odd-character one-sided bound. Other analytic identities, such as a parity extraction from a sufficiently strong ratios formula, are not ruled out.

By (14.4),
\[
 \kappa_e-\kappa_o=\int\!\!\int\frac{f(u)g(v)}{u+v}\,du\,dv
                  \le\frac32 I_f I_g .
\]
For even $N$, $N/\varphi(N)\ge2$. A second, independent **sufficient but unproved** target is the one-sided parity comparison
\[
             \Re(O^--O^+)\le o(1)
        \quad\text{for every sufficiently large even }N .
\]
Equation (14.11) then gives $G_{fg}(N)\ge(2-3/4)I_fI_g-o(1)>0$. More generally a fixed tolerance smaller than $(5/2)I_f I_g$ still suffices. This makes the additional arithmetic distinction very explicit: we need an upper bound on the odd relative to the even same-function off-index correlation at the target phase. Classical parity-insensitive relative asymptotics cannot be silently substituted for this additive accuracy.

## 5. Sharp geometric upper bound for the Gamma diagonal

For the fixed windows, the kernel admits the elementary partial fraction identity
\[
 \frac{u}{v^2-u^2}=\frac12\left(\frac1{v-u}-\frac1{v+u}\right).
\]
Write $u=1/2-x$, $v=1/2+y$ with $x,y>0$ and put $p(x)=f(1/2-x)$, $q(y)=g(1/2+y)$. Then the leading positive kernel is $1/[2(x+y)]$, and the subtracted kernel $1/[2(1+y-x)]$ is positive and nonsingular on these supports. On $L^2(0,\infty)$ the Carleman integral kernel $1/(x+y)$ has norm $\pi$. For a direct upper-bound proof take the positive Schur weight $x^{-1/2}$:
\[
 \int_0^\infty\frac{y^{-1/2}}{x+y}\,dy=\pi x^{-1/2}
\]
by substituting $y=xt$ and using the elementary arctangent integral after $t=z^2$. Weighted Cauchy--Schwarz in the positive kernel proves the norm bound: insert reciprocal weight ratios $w(y)/w(x)$ and $w(x)/w(y)$ into the two square terms, and each Schur integral gives $\pi$ times the corresponding squared $L^2$ norm. Hence
\[
                       \kappa_o\le\frac\pi2\|f\|_2\|g\|_2 .
                                                                    \tag{14.12}
\]

This constant is optimal as a supremum within the allowed fixed reflected separated windows. Indeed fix $0<b<1/6$, choose $\epsilon=b e^{-M}$, and consider the prototypes $p=q=x^{-1/2}{\bf1}_{[\epsilon,b]}$ of squared norm $M$. In logarithmic coordinates $x=e^s,y=e^t$, the Carleman bilinear integral divided by $M$ is
\[
 \int_{-M}^M (1-|z|/M)\frac{dz}{2\cosh(z/2)}
       \longrightarrow \pi
\]
by dominated convergence and $\int_{\mathbb R}(2\cosh(z/2))^{-1}dz=\pi$. Meanwhile the absolute contribution of the subtracted kernel is $O_b((\int_\epsilon^b x^{-1/2}dx)^2)=O_b(1)$, hence vanishes after division by $M$. For each fixed $M$, approximate the bounded prototype in $L^2$ by smooth functions supported in a compact subinterval of $(0,1/6)$ separated from zero, chosen nonnegative. The Carleman bound and bounded second kernel give convergence of the bilinear quotient. Finally scale each prototype by a positive constant to meet the $f,g\le1$ condition; the quotient by $\|f\|_2\|g\|_2$ is unchanged. Reflect to get allowed windows and let $M\to\infty$ as an optimization over windows. This proves sharpness of $\pi/2$ in (14.12), not an attained optimum for a single smooth window. In actual application a window must be fixed before $N$ grows; letting the cutoff shrink with $N$ would require new uniform Mellin and prime-power error analysis.

## 6. Why known ensemble correlation statements are not enough

I checked the primary published accounts of [Özlük, 1996, q-analogue](https://www.sciencedirect.com/science/article/pii/S0022314X96901018) and [Chandee--Lee--Liu--Radziwiłł, 2014](https://arxiv.org/abs/1211.6725) (also [author PDF](https://www.math.mcgill.ca/radziwill/simple.pdf)). The latter Theorem 2, Proposition 1, eq. (1.3) use a smooth modulus average over primitive characters, with $q$ in a dyadic range comparable to $Q$ and phase parameter $X=Q^\alpha$, giving a normalized relative asymptotic for $|\alpha|<2$ with a fixed margin. That range does include $\alpha$ near 1, but the theorem averages over **different moduli**, and its leading precision is on the scale of the full logarithmic second moment. It supplies neither an individual even target modulus $N$, nor the parity-selective signed cross pairing after subtraction at additive constant precision. Polarizing an averaged theorem does not delete either limitation. Its simple-zero conclusions are proportions in a family, not simplicity of the full target spectrum.

For fixed-modulus correlations of Yıldırım, see [original 1991 paper](https://geodesic.mathdoc.fr/item/MM2_1991__72_1_155646/) and the 2026 [Kandhil et al. published exposition, Theorem 1 and Conjecture 1](https://link.springer.com/article/10.1007/s00208-026-03383-y). The cited proven range has modulus $q\le\sqrt{x}/\log^3x$, and height $T\ge(x/q)\log x$; their conjectural shorter-height range still imposes a square-root modulus restriction and fixed positive-power lower height. The A14 target modulus is $q=N$, physical support $x\asymp N$, and can be narrowed to polylogarithmic heights; $\log x/\log q=1+O(1/\log N)$ from below in the left/right support windows. Neither of these regimes supplies the needed pointwise constant error here. 

The recent [Gou--Wang--Xu arXiv:2611.18825, Theorem 1.1 and §3](https://arxiv.org/html/2611.18825v1) proves a power-saving sharp Goldbach asymptotic under GRH **and** a uniform Dirichlet ratios hypothesis $RC_D(\omega_D)$, $\omega_D>0$. Importantly their §3 extracts the parity-weighted average by the functional equation from two more informative untwisted ratios averages; this is not contradicted by the sum rule (14.11), which only concerns one particular untwisted second cross moment. The new inputs in that ratios route are not presently established by the above pair-correlation theorems. We therefore do not portray the parity issue as unapproachable, only separate the actual missing input from routine GRH/averaged results.

**Conclusion.** The exact negative Gamma diagonal, the explicit fixed-window lower bound and the parity sum rule isolate an off-index test replacing A13's large leading logarithm subtraction. However an upper bound on the relevant real off-index correlation for every even modulus at its exact phase is still required. The equations establish a sufficient route, not the condition itself or a solution to Goldbach. An effective all-range threshold would also have to be reconciled with any finite verification.

**Verification:** companion verify.mjs was run and passed 4,721 exact rational/integer checks of the kernel identities, rational plateau lower bound, reflection support and polynomial-gap example. These finite checks do not prove the complex-analytic contour argument, GRH, or the conjectural correlation estimate.
