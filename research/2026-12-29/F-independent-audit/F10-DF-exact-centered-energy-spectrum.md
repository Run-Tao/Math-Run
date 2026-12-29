# F10 (D–F): Exact positive half-integer spectrum of the centered angular squared energies

**Joint provenance.** D derived the two-frequency Fourier identity below from F5's angular Laplace lift. F reduced that kernel to a one-dimensional positive density, evaluated its full Dirichlet series, and checked its normalization. This is independent of F8's Legendre recurrence. Not a claim of priority or of uniform prime-arithmetic transfer.

For even $k\ge2$ let $e_k=\int R_{k,1/2}^2\,d\mu_k$. Then
\[
 \boxed{e_k=\frac{2}{\pi^2}\sum_{\ell\ge1}
 \frac{d_\ell}{(\ell+1/2)^{k+1}},\qquad
 d_\ell=\sum_{j=0}^{\ell-1}\frac{\ell-j}{2j+1}
 =(\ell+1/2)\sum_{j=0}^{\ell-1}\frac1{2j+1}-\ell/2 .}
\]
In particular, **for every even order tending to infinity** (not merely a subsequence),
\[
 e_k=\frac{4}{3\pi^2}(2/3)^k+O((2/5)^k).
\]
Odd $k\ge3$ vanish. Separately $e_1=1/4$. All of these are continuum angular energies of signed ramps squared, not statements identifying the positive part or counting actual binary representations.

### 1. The two-frequency identity
Under the unordered orthant lift, $e_k=(1/k!)\int e^{-\sum a}R_k(a)^2\prod da_i/a_i$: the radial integral for degree two is $\Gamma(2)=1$. Squaring the signed sine-product representation in F5 and integrating each coordinate independently gives
\[
 e_k=\frac{1}{4\pi^2 k!}\int_0^\infty\!\!\int_0^\infty
 \left[\log\frac{1+(u+t)^2}{1+(u-t)^2}\right]^k
 \frac{dt\,du}{t^2u^2}.
\]
Indeed $\int_0^\infty e^{-a}\sin(ta)\sin(ua)da/a$ is a quarter of the displayed logarithm by the cosine-difference formula; the square of the coefficient $2^{k-1}/\pi$ cancels all other powers of four. Interchange is legitimate at fixed $k\ge2$: with $J(t)=\int_0^\infty e^{-a}|\sin(ta)|^2 da/a=\frac14\log(1+4t^2)$, Cauchy gives an absolute majorant $\big[\int_0^\infty J(t)^{k/2}\,dt/t^2\big]^2$ up to fixed constants, finite at zero and infinity. No divergent separated cosine integrals are used.

### 2. Pushforward to the logarithmic frequency ratio
Let $v=t+u$, $w=t-u$, so $v>|w|$ and $dt\,du/(t^2u^2)=8\,dv\,dw/(v^2-w^2)^2$. Put
\[
 \lambda=\log\frac{1+v^2}{1+w^2},\quad
 v=\sqrt{e^\lambda(1+w^2)-1},\quad v^2-w^2=(e^\lambda-1)(1+w^2).
\]
For each $w$, $0<\lambda<\infty$ and $dv/d\lambda=e^\lambda(1+w^2)/(2v)$. The $w$-integral is elementary:
\[
 \int_{\mathbb R}\frac{dw}{(1+w^2)\sqrt{e^\lambda(1+w^2)-1}}
 =2\,\operatorname{arsinh}(1/\sqrt{e^\lambda-1})
 =2\,\operatorname{artanh}(e^{-\lambda/2})
\]
by $w=\tan\theta$ followed by $s=\sin\theta$. Thus
\[
 e_k=\frac{2}{\pi^2 k!}\int_0^\infty
 \lambda^k\frac{e^{-\lambda}}{(1-e^{-\lambda})^2}
 \operatorname{artanh}(e^{-\lambda/2})\,d\lambda .
\]
The density apart from $\lambda^k$ is $O(\lambda^{-2}\log(2/\lambda))$ at zero and $O(e^{-3\lambda/2})$ at infinity. Expand its two positive series and apply Tonelli: their coefficients are $m e^{-m\lambda}$, $m\ge1$, and $e^{-(j+1/2)\lambda}/(2j+1)$, $j\ge0$. The gamma integral cancels $k!$. Grouping by $\ell=m+j$ proves the boxed assertion. Since $d_\ell\ll \ell\log(2\ell)$ and $d_1=1$, terms $\ell\ge2$ are $O((2/5)^k)$ uniformly for $k\ge2$, by extracting $(2/5)^{k-2}$ and bounding the remaining convergent cubic series.

### 3. Meromorphic generating function and independent normalization
The even generating function has the analytic continuation
\[
 \sum_{k\ge2,\ {\rm even}} e_k z^k
 =\frac2{\pi^2}\sum_{\ell\ge1}
 \frac{d_\ell z^2}{(\ell+1/2)((\ell+1/2)^2-z^2)} .
\]
The series of rational functions is locally normally convergent off its poles, by $d_\ell\ll\ell\log(2\ell)$. The poles are exactly the half-integers $\pm(\ell+1/2)$, $\ell\ge1$, all simple; the residue at $+\ell+1/2$ is $-d_\ell/\pi^2$. The original Taylor expansion is valid for $|z|<3/2$, agreeing with F8.

At $z=1$ one can evaluate independently of F7: $[a(a^2-1)]^{-1}=\tfrac12((a-1)^{-1}-2a^{-1}+(a+1)^{-1})$. For $a=m+j+1/2$, summing this second difference against $m$ from 1 to infinity telescopes to $1/(2(j+1/2))$; the terminal boundary tends to zero. The remaining positive sum is $\sum_{j\ge0}(2j+1)^{-2}=\pi^2/8$. Hence $\sum_{k\ge2,\ {\rm even}}e_k=1/4$ exactly. Adding $e_1=1/4$ gives the full energy $1/2$, not a second factor of two for the even strata.

In fact the higher-order total admits a classical-constant closed form. Write $t(s)=\sum_{n\ \mathrm{odd}}n^{-s}$ and $t(k,1)=\sum_{n>j\ge1,\ n,j\ {\rm odd}}n^{-k}j^{-1}$. Setting $n=2\ell+1$ in the explicit series gives
\[
 e_k=\frac{2^{k+1}}{\pi^2}\big[t(k,1)-t(k)/2+t(k+1)/2\big].
\]
The weight-five reduction in [Hoffman, *An odd variant of multiple zeta values*, Appendix A](https://archive.intlpress.com/site/pub/files/_fulltext/journals/cntp/2019/0013/0003/CNTP-2019-0013-0003-a002.pdf#page=29) is $t(4,1)=-t(5)/2-t(2)t(3)/7+t(4)\log2$. Substituting the single odd zeta values yields
\[
 e_4=\frac{\pi^2}{3}(\log2-1/2)-\frac{\zeta(3)}2,\qquad
 \sum_{k\ge6,\ {\rm even}}e_k
 =\frac34-\log2-\frac{\pi^2}{3}(\log2-1/2)+\frac{\zeta(3)}2
 =0.02245251658237\ldots .
\]
The simpler positive series above already determines both constants even without this external special-value identity.

The known $e_2=\log2-1/2$ lies in the independently computed enclosure. [Exact-rational checker](check-F10-spectrum.py) further gives $0.034400302\le e_4\le0.034400303$ and $0.012803944\le e_6\le0.012803945$. It computes finite positive sums with directed integer flooring/ceiling, an explicit geometric-series dyadic tail using $\sum_{j<\ell}1/(2j+1)\le q+i+2$ for $2^{q+i}\le\ell<2^{q+i+1}$, and certified Machin brackets for $\pi$. [Receipt](F10-verification.txt). The asymptotic is proved algebraically, not fitted to these numbers.
