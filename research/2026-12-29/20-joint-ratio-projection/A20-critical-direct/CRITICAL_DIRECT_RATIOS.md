# A20: A proved critical-scale integrated joint-ratios theorem, and where the parity obstruction begins

**Status (post-GRH).** This is a positive actual ratios estimate, not another isolated reciprocal lower bound. We compute the full integrated **untwisted direct** joint antidiagonal-shift average at the critical arithmetic scale, with fixed numerator shifts and a compact Mellin-zero selector. For prime modulus we also prove that the entire two-term Gou–Wang–Xu direct ratios model has the correct integrated value, with a power-saving error. These assertions require Dirichlet GRH, including RH for zeta, and do not assume a ratios hypothesis. The corresponding reflected-family average needed by parity inversion is not estimated. Neither Goldbach nor the pointwise A16 hypothesis is established. The computational checks are finite algebra, not Lean verification.

## 1. Setup and theorem for the actual all-nonprincipal family

Take integers $N\to\infty$ (in particular even $N$), write $\phi=\varphi(N)$, $L=\log N$, $\sigma=1/2+1/L$. Choose a fixed $\rho=1/100$ and allow complex $w$ throughout $|w|\le\rho$. All character L-functions in this section are those modulo $N$ itself, including the usual omitted Euler factors for induced characters. The principal is denoted $\chi_0$. For $\Re s\ge\sigma$ put
$$ R_\chi(s,w)=L(s+w,\chi)/L(s,\chi).$$
For nonprincipal characters these ratios are holomorphic in $s$ in this strip under GRH and holomorphic in $w$ on the disk.

Let $V\in C_c^\infty((0,1)^2)$ be fixed and set
$$ W(u,v)=-(u\partial_u+v\partial_v+1)V(u,v),\qquad
\widetilde W(s,t)=\int_0^\infty\!\int_0^\infty W(u,v)u^{s-1}v^{t-1}du\,dv.$$
Integration by parts gives $\widetilde W(s,t)=(s+t-1)\widetilde V(s,t)$. Fix $0<\kappa\le1$ and $N^\kappa\le X\le N$. Normalize the direct and parity-weighted joint integrals with the **same** denominator:
$$
I_N^{(e)}(X,w)=
\frac1{X\phi(2\pi i)^2}
\sum_{\chi\ne\chi_0\bmod N}\chi(-1)^e
\int_{(\sigma)}\int_{(\sigma)}
 X^{s+t}\widetilde W(s,t)
 R_\chi(s,w)R_{\bar\chi}(t,-w)\,ds\,dt,\qquad e=0,1.
\tag{20.1}
$$
Here $e=0$ is the ordinary untwisted direct average and $e=1$ its signed parity average; these are not the separate parity probability means. Define
$$
\zeta_N(z)=\zeta(z)\prod_{p\mid N}(1-p^{-z}),\quad
C_N(w)=\frac{(\phi/N)^2}{\zeta_N(1-w)\zeta_N(1+w)},
$$
and
$$
E_N(\lambda,w)=\prod_{p\nmid N}
\left(1+\frac{(p^w+p^{-w}-2)p^{-2\lambda}}
 {(1-p^{-\lambda-w})(1-p^{-\lambda+w})}\right),\qquad
A_N(w)=C_N(w)E_N(1,w).
\tag{20.2}
$$
Values at $w=0$ are given by the reciprocal zeta zeros (in particular $C_N(0)=A_N(0)=0$).

**Theorem 20.1.** Assuming Dirichlet GRH, uniformly on $|w|\le\rho$,
$$\boxed{
 I_N^{(0)}(X,w)
 = A_N(w)\int_0^\infty V(u,u)\,du
  -\frac{X}{\phi}C_N(w)\widetilde V(1-w,1+w)
  + O_{V,\kappa}(N^{-c_\kappa}),
}\tag{20.3}$$
where one can take $c_\kappa=\min(\kappa/8,1/5)$. In particular at the critical scale $X=N$,
$$ I_N^{(0)}(N,w)
 = A_N(w)\int V(u,u)du
 -\frac{\phi}{N}\frac{\widetilde V(1-w,1+w)}
                    {\zeta_N(1-w)\zeta_N(1+w)}
 +O_V(N^{-1/5}).\tag{20.4}$$
For complementary disjoint windows $V$ the diagonal term vanishes identically. The theorem estimates an actual integral of the joint ratios, not an approximation substituting short reciprocal polynomials.

The parity integral obeys the separate exact-arithmetic formula of §4 below. When the support satisfies $m+n<N$ for all contributing indices (e.g. $X\le N/2$), the full all-character parity coefficient is zero and the nonprincipal parity integral equals the negative principal contribution; at complementary critical windows there is a real arithmetic obstruction.

### 1.1 Joint Dirichlet coefficients and the contour

Define the multiplicative coefficients
$$a_w(n)=\sum_{d\mid n}\mu(n/d)d^{-w}.$$
Then at $\Re s=2$ the joint expansion
$$R_\chi(s,w)=\sum_{n\ge1}a_w(n)\chi(n)n^{-s}$$
is absolutely convergent, uniformly for bounded $w$ as here. No separate short approximation for $1/L$ is made. Both $s,t$ contours in (20.1) can be moved to 2: nonprincipal L-functions, including imprimitive ones, have no denominator zeros in $\Re\ge\sigma$ under GRH; A19 §3.1 provides the required inverse growth bound. Numerators are analytic there even if $\Re(s+w)$ on the original line is just left of $1/2$ (it is still positive). Partial summation of nonprincipal characters or the functional equation gives polynomial vertical growth. For fixed $N$ the compact smooth Mellin transform decreases faster than any power separately in both height variables, uniformly in fixed real strips; choose its integration-by-parts order larger than the fixed-$N$ polynomial growth exponents. This justifies the contour shifts and absolute integrability without asserting a uniform double-logarithmic height truncation.

On the new contours, termwise Mellin inversion gives the joint weighted coefficient sum exactly. Since $W$ is supported in a compact subset of $(0,1)^2$ and $X\le N$, its indices $m,n$ are strictly below $N$. All nonunits vanish. The normalized complete-character projector is $1_{m\equiv n\bmod N}$, while removing the principal subtracts $1/\phi$ on units. Thus, denoting
$$\begin{aligned}
D_N(X,w)&=X^{-1}\!\!\sum_{(n,N)=1}a_w(n)a_{-w}(n)W(n/X,n/X),\\
P_N(X,w)&=X^{-1}\!\!\sum_{(mn,N)=1}a_w(n)a_{-w}(m)W(n/X,m/X),
\end{aligned}$$
we have the exact identity
$$ I_N^{(0)}(X,w)=D_N(X,w)-P_N(X,w)/\phi. \tag{20.5}$$
This uses the actual all-nonprincipal family, not primitive characters standing in for induced ones. At a prime $q=N$, the two are the same family, but the normalization in (20.1) is still $1/(X\phi(q))$.

### 1.2 Diagonal evaluation: Mellin zero removes both logarithmic terms

For prime powers $p^k$ with $k\ge1$,
$$ a_w(p^k)=p^{-kw}-p^{-(k-1)w},\quad
a_w(p^k)a_{-w}(p^k)=2-p^w-p^{-w}.$$
Thus the coefficient Dirichlet series, initially for $\Re\lambda>1+\rho$, is exactly
$$
\mathcal D_N(\lambda,w)=\sum_{(n,N)=1}a_w(n)a_{-w}(n)n^{-\lambda}
 =\frac{\zeta_N(\lambda)^2}{\zeta_N(\lambda-w)\zeta_N(\lambda+w)}
                   E_N(\lambda,w).\tag{20.6}
$$
Indeed the local factor on the left is
$(1+(1-p^w-p^{-w})p^{-\lambda})/(1-p^{-\lambda})$.
After multiplication by the two reciprocal-zeta local factors, the correction is exactly (20.2). This also shows that the GWX direct Euler kernel in their (2.1)–(2.2) at $a=s+w,b=t-w,c=s,d=t$ is $\mathcal D_N(s+t,w)$ whenever the indicated set of omitted primes is used. We are not claiming that Euler kernel as new.

The $E_N$ product converges absolutely and locally uniformly for $\Re\lambda>(1+\rho)/2$; on the strip $\Re\lambda\ge3/4$ it is uniformly bounded in $N,w$ and height, by its local $O(p^{-2\Re\lambda+\rho})$ correction. For any fixed $\gamma>0$, finite Euler factors
$\prod_{p\mid N}(1-p^{-z})^{\pm1}$ in $\Re z\ge\gamma$ are $N^{o(1)}$ uniformly in height. To see the uniform subpower bound, $\sum_{p\mid N}p^{-\gamma}=o(\log N)$: split at an arbitrarily large fixed prime cutoff $M$, bounding its upper part by $M^{-\gamma}\omega(N)\le M^{-\gamma}\log N/\log2$, and let $M$ grow after taking the upper limit. On $\Re\lambda=3/4$, RH puts the two reciprocal zeta functions a fixed distance to the right of the zero line, and the ordinary fixed-distance log-derivative bound integrated from $\Re=2$ controls them polynomially in height. For bounded heights the inverse is holomorphic and bounded, with a zero (not a pole) at the zeta pole. These facts and the finite Euler factor bound justify all shifts below, with error $N^{o(1)}$ times fixed polynomial height growth.

Write $h(u)=W(u,u)$. Then $h(u)=-(u\frac{d}{du}+1)V(u,u)$, hence
$$\widetilde h(1)=0,\qquad \widetilde h'(1)=\int V(u,u)\,du.$$
Mellin inversion gives $D_N(X,w)=X^{-1}(2\pi i)^{-1}
\int_{(2)}X^\lambda\widetilde h(\lambda)\mathcal D_N(\lambda,w)d\lambda$.
Move to $\Re\lambda=3/4$. The only possible pole crossed is at $\lambda=1$, of order at most two. Its double-pole coefficient is exactly $A_N(w)$; the residue of $\zeta_N$ at 1 is $\phi/N$. If $w=0$, the ratio (20.6) is 1 and the pole is entirely canceled. The Laurent coefficient and residue calculation remain uniform on the disk by using reciprocal zeta functions, holomorphic across their zeros at 1. Because $\widetilde h(1)=0$, both the usual $\log X$ term and the simple-pole coefficient vanish, leaving only $A_N(w)\widetilde h'(1)$. Thus
$$D_N(X,w)=A_N(w)\int V(u,u)du+O_V(X^{-1/4}N^{o(1)}).\tag{20.7}$$

### 1.3 Principal subtraction, at the correct scale

For the principal character the coefficient Dirichlet series, with the unit restriction, is $\zeta_N(s+w)/\zeta_N(s)$. The raw unnormalized double weighted sum in $P_N$ (before division by $X$) is
$$\frac1{(2\pi i)^2}\int_{(2)}\int_{(2)}
 X^{s+t}\widetilde W(s,t)
 \frac{\zeta_N(s+w)}{\zeta_N(s)}
 \frac{\zeta_N(t-w)}{\zeta_N(t)}\,ds\,dt.$$
Shift both lines to $3/4$ using the uniform bounds of §1.2. The poles crossed are $s=1-w$ and $t=1+w$, each with residues $(\phi/N)/\zeta_N(1-w)$ and $(\phi/N)/\zeta_N(1+w)$ respectively. At $w=0$ both numerator poles cancel against their denominators; the reciprocal factors give zero residues, so this case is included. The double residue is
$$ X^2 C_N(w)\widetilde W(1-w,1+w)=X^2 C_N(w)\widetilde V(1-w,1+w),$$
where the last multiplier $s+t-1$ equals 1. Single-residue integrals are $O_V(X^{1+3/4+\rho}N^{o(1)})$, and the doubly shifted integral is $O_V(X^{3/2}N^{o(1)})$. After dividing by $X$,
$$P_N(X,w)=X C_N(w)\widetilde V(1-w,1+w)
 +O_V(X^{3/4+\rho}N^{o(1)}). \tag{20.8}$$
The extra division by $\phi$ in (20.5) is essential. At $X=N$ the leading factor $X(\phi/N)^2/\phi$ equals $\phi/N$, not $N$ or 1 unless $N$ is asymptotically prime-like. As $\phi=N^{1-o(1)}$, combining (20.7)–(20.8) proves (20.3) with the stated power saving.

## 2. Full integrated two-term direct ratios model at prime modulus

Here take $N=q$ an odd prime, and $q^\kappa\le X\le q$. The family of nonprincipal characters is precisely the primitive family. Write $\phi^*(q)=q-2$, let $M_e(q)$ count primitive characters of parity $e=0,1$, and $\Delta=M_0-M_1=-1$. Use the precise two-term **untwisted** model of [Gou–Wang–Xu, Landau's problems through ratios of L-functions, arXiv:2611.18825v1](https://arxiv.org/html/2611.18825v1), §2.1 and §3.1:
$$\begin{aligned}
\mathcal M_q(s+w,t-w;s,t)
={}&\phi^*(q)Z_q(s+w,t-w;s,t)\\
 &+\sum_{e=0,1}M_e(q)X_{q,e}(s+w)X_{q,e}(t-w)
                    Z_q(1-t+w,1-s-w;s,t),
\end{aligned}$$
where $X_{q,e}(a)=(q/\pi)^{1/2-a}\Gamma((1-a+e)/2)/\Gamma((a+e)/2)$.
Denote by $I_q^{\rm model}(X,w)$ the integral (20.1) for $e=0$ with the actual primitive ratio sum replaced by this $\mathcal M_q$, and the same $1/(X\phi(q))$ normalization.

**Theorem 20.2.** Under Dirichlet GRH, for the preceding compact $V,W$,
$$ \boxed{I_q^{(0)}(X,w)-I_q^{\rm model}(X,w)=O_{V,\kappa}(q^{-1/5})} \tag{20.9}$$
uniformly on the fixed $|w|\le\rho$. In particular an actual weighted direct ratios estimate to fixed-constant absolute accuracy holds at the critical arithmetic scale $X=q$, without assuming the GWX ratios hypothesis. The test is compact in the arithmetic variables and integrated over the complete Mellin lines; it does not provide a pointwise error.

### 2.1 Direct term and the reflected arithmetic factor

The first model term is exact after integration except for its count: as noted in §1.2, $Z_q(s+w,t-w;s,t)=\mathcal D_q(s+t,w)$. Although absolute convergence may fail on $s=t=\sigma$ at fixed $\Re w$, the meromorphic continuation (20.6) is analytic for $\Re(s+t)>1$ under RH, with vertical growth as above. Shift both contours to 2 without residues and invert. The resulting normalized first model term is $(\phi^*(q)/\phi(q))D_q(X,w)$, where $D_q(X,w)$ here is the actual diagonal weighted coefficient sum of (20.5), **not** the singular-series function denoted $D_q(z)$ by GWX.

For the reflected main term put $a=s+w,b=t-w,z=s+t-1=a+b-1$. From the same local factors in GWX (2.1)–(2.2), its kernel is
$$
 Z_q(1-b,1-a;s,t)=\Xi(z)\,\mathcal B_{q,w}(z),\qquad
 \Xi(z)=2(2\pi)^{-z}\Gamma(z)\cos(\pi z/2),
$$
where
$$\begin{aligned}
\mathcal B_{q,w}(z)
 &= \frac{\zeta(z)(1-q^{z-1})}{\zeta_q(1-w)\zeta_q(1+w)}
                      \prod_{p\ne q}G_{p,w}(z),\\
G_{p,w}(z)
 &=\frac{1-p^{-1-w}-p^{-1+w}+p^{-1-z}}
               {(1-p^{-1-w})(1-p^{-1+w})}
 =1+\frac{p^{-1-z}-p^{-2}}
               {(1-p^{-1-w})(1-p^{-1+w})}. 
\end{aligned}\tag{20.10}
$$
This follows since the numerator zeta factor is $\zeta_q(1-z)=\Xi(z)\zeta(z)(1-q^{z-1})$, and the remaining quotient is precisely the absolutely convergent $G_{p,w}$ product for $\Re z>0$. At $z=1$, each $G_{p,w}(1)=1$. At $w=0$ the reciprocal-zeta factor in (20.10) vanishes, as appropriate for the reflected numerator axes.

The parity imbalance contribution with coefficient $\Delta/2$ instead of $\phi^*/2$ in the gamma product combination is negligible. On the original line $\Re z=2/L$, $\prod_{p\ne q}|G_{p,w}(z)|\ll \zeta(1+2/L)\ll L$, by bounding each factor by $1+p^{-1-2/L}+O(p^{-2+\rho})$. Use the original $\zeta_q(1-z)$ expression for the reflected kernel, bounded polynomially in height and $L$ (the possible zeta pole is separated by $2/L$). The reciprocal zeta factors at $1\pm w$ are uniformly bounded on the fixed shift disk, including their zeros. Stirling controls the gamma products by $q^{-2/L}$ times a fixed polynomial in heights. Compact smooth Mellin decay gives an $O(q^{-1}L^{C})$ normalized imbalance contribution, since $|\Delta|=1$ and $X^{2/L}\ll1$.

### 2.2 Sum-of-gamma-products Mellin–Barnes formula gives a difference kernel

The dominant untwisted gamma coefficient is the **sum** of even and odd factors, unlike the signed parity formula. Duplication and reflection give
$$
\frac{X_{q,0}(a)X_{q,0}(b)+X_{q,1}(a)X_{q,1}(b)}2\Xi(z)
 =q^{-z}\frac{\Gamma(1-a)\Gamma(1-b)}{\Gamma(1-z)}
     \frac{\cos(\pi(a-b)/2)}{\sin(\pi z/2)}. \tag{20.11}
$$
Indeed $X_{q,e}(a)=2q^{1/2-a}(2\pi)^{a-1}
\Gamma(1-a)\sin(\pi(a+e)/2)$; summing the two products of sines gives $\cos(\pi(a-b)/2)$, and $\Gamma(z)\sin(\pi z)=\pi/\Gamma(1-z)$ completes the calculation.

The last factor in (20.11), including the gamma quotient, is the Mellin–Barnes kernel for the **absolute difference** rather than the sum. To verify, for $0<\Re z<1$ and $0<\Re(1-a)<1-\Re z$,
$$\begin{aligned}
 \int_0^\infty|1-x|^{z-1}x^{-a}dx
 &= B(1-a,z)+B(a-z,z)\\
 &=\frac{\Gamma(1-a)\Gamma(a-z)}{\Gamma(1-z)}
       \frac{\cos(\pi(a-b)/2)}{\sin(\pi z/2)},\qquad b=1+z-a .
\end{aligned} \tag{20.12}$$
The first equality splits $x<1$ and $x>1$, changing $x\mapsto1/x$ in the second integral. For the second, write the beta functions in gamma form and reflect the denominators; the sum of the sine factors is $2\sin(\pi(a-z/2))\cos(\pi z/2)$. This yields the desired identity. Inversion is legitimate when paired with a smooth compact test: the input is locally integrable at $x=1$, and integrable in the corresponding Mellin weighted measure at 0 and infinity. It can equally be interpreted as Fourier inversion after logarithmic change of variable. The beta transform has polynomial growth in height on the contours in use, also by (20.11) and Stirling; compact smooth Mellin decay justifies the paired integrals absolutely.

For $x\ge0$, define
$$F_{-,w}(x)=\int_0^\infty
 \left[W(u,u+x)\left(\frac{u+x}{u}\right)^w
       +W(u+x,u)\left(\frac{u}{u+x}\right)^w\right]du.$$
Since the support of $W$ is fixed compact in $(0,1)^2$, $F_{-,w}$ is smooth up to $x=0$, satisfies $F_{-,w}(0)=2\int W(u,u)du=0$ by the diagonal Mellin-zero identity, vanishes for $x$ near and above 1, and has rapid Mellin decay on any fixed closed positive real strip, uniformly in the shift disk. The factors $(v/u)^w$ are smooth on the support, using the real logarithm of positive ratios. Equation (20.12), with $a=s+w,b=1+z-a$, now proves
$$\frac1{2\pi i}\int_{(\sigma)}
   \widetilde W(s,1+z-s)
   \frac{\Gamma(1-a)\Gamma(a-z)}{\Gamma(1-z)}
     \frac{\cos(\pi(a-b)/2)}{\sin(\pi z/2)}\,ds
 =\widetilde F_{-,w}(z). \tag{20.13}$$
In fact the inverse kernel weights $W(u,v)(v/u)^w|u-v|^{z-1}$; its integral over $u,v$ is exactly the displayed Mellin transform. The contour conditions hold for large $q$ since $\Re z=2/L$ and $\Re a$ is close to $1/2$.

Use the change $t=1+z-s$ in the double integral. The dominant reflected model contribution, after normalization, is therefore
$$ \frac{\phi^*(q)}{\phi(q)}
     \frac1{2\pi i}\int_{(2/L)}
       (X/q)^z\mathcal B_{q,w}(z)\widetilde F_{-,w}(z)\,dz. \tag{20.14}$$
This explicitly retains the joint reflection coefficient; no isolated reciprocal AFE replacement is used.

### 2.3 Evaluate the reflected model at the critical and subcritical scales

Set $U_{q,w}(z)=\zeta(z)\prod_{p\ne q}G_{p,w}(z)$ and $\lambda=X/q\le1$. The product is holomorphic on $\Re z>0$; $U_{q,w}$ has only the simple pole at $z=1$, with residue exactly 1. It has a convergent Dirichlet series on $\Re z>1$: each local factor is a polynomial of degree one in $p^{-z}$ with constant term $1+O(p^{-2})$ uniformly and coefficient $O(p^{-1})$. Thus the product converges in the absolutely summable Dirichlet-series coefficient norm on that line, since the sum of these weighted local corrections is finite. No division by an individual constant term is needed (the one at $p=2$ can vanish). On any fixed strip bounded away from $\Re z=0$ the Euler product is uniformly bounded in $q,w$.

The integral in (20.14), without the count factor, is the difference
$$
\frac1{\zeta_q(1-w)\zeta_q(1+w)}
\left[\frac1{2\pi i}\int_{(2/L)}\lambda^z U_{q,w}(z)\widetilde F_{-,w}(z)\,dz
-\frac1q\frac1{2\pi i}\int_{(2/L)}X^z U_{q,w}(z)\widetilde F_{-,w}(z)\,dz\right].
$$
Move the first contour right to $\Re z=3/2$. The Dirichlet series on that line gives a weighted sum at $n/\lambda\ge1$, identically zero by the strict support bound on $F_{-,w}$. Crossing the pole from left to right gives the **negative** residue $-\lambda\widetilde F_{-,w}(1)$. In the second contour move to $\Re z=1/4$, crossing no pole, so its normalized size is $O(X^{1/4}/q)=O(q^{-3/4})$. Uniformity follows by the fixed-line bounds and smooth compact test. Observe $\widetilde F_{-,w}(1)=\widetilde W(1-w,1+w)=\widetilde V(1-w,1+w)$.

Consequently the integrated reflected model, including the negligible imbalance, is
$$
-\frac{\phi^*(q)}{\phi(q)}\frac Xq
  \frac{\widetilde V(1-w,1+w)}{\zeta_q(1-w)\zeta_q(1+w)}
 +O_V(q^{-3/4}+q^{-1}L^C). \tag{20.15}
$$
This is exactly the shape of the actual removed principal term. In (20.8) its prefactor after division by $\phi(q)$ is
$X(\phi(q)/q)^2/\phi(q)=(X/q)(\phi(q)/q)$.
The difference between $\phi(q)/q$ and $\phi^*(q)/\phi(q)$ is $1/[q(q-1)]$. The direct diagonal prefactors in the actual and model averages differ by $1/\phi(q)$; (20.7) and the uniform coefficient bounds give $D_q(X,w)=q^{o(1)}$. The principal evaluation error in (20.8) after division by $\phi(q)$ is $O(q^{-1/4+\rho+o(1)})$. These facts prove (20.9).

This theorem deliberately validates an **integrated** direct-model identity on a particular compact arithmetic test at prime modulus. The literature formula, its kernels, and the prior GWX conditional theorem are not claimed as new; the result here is a direct check of the actual ratio average on this test using exact orthogonality and joint coefficients, rather than assuming the ratio asymptotic.

## 3. Why this is compatible with the unresolved inverse problem

The ratio average $R_q^\vee$ with numerator arguments $(1-t+w,1-s-w)$ is **not** the reflected main term inside the direct model. To estimate the actual reflected ratio average by the same coefficient method one would need both numerator and denominator arguments to have real parts $>1$ in an absolute-convergence expansion. Moving $s,t$ right for the denominators moves $1-t+w,1-s-w$ left for the numerators. There is no common strip giving that simultaneous expansion. The functional equations return precisely the parity-dependent data in A16. In Theorem 20.2 only the explicit reflected **main-term kernel** of the direct ratios model was evaluated.

Moreover, A16 uses a parity-inversion multiplier containing
$\cos(\pi(a-b)/2)/\sin(\pi z/2)$ (and the gamma inverse for the other error). Before multiplication by gamma products this grows exponentially on nearly opposite heights $x\approx-y$. A generic compact smooth $W$ has only rapid polynomial vertical decay, not necessarily the exponential decay required to absorb that multiplier. Our full-line compact-weight direct estimate therefore cannot simply be inserted into A16's error formula. A16's rational weights were introduced to handle this amplification; they do not have strict arithmetic support below the modulus, so the positive congruence $n-m=kN$ with $k\ne0$ can then appear. The proof above does not give the actual inverse-weighted error on these tests, nor does it automatically justify discarding full-line tails outside the double-logarithmic height box. These are genuine limitations, not hidden uses of the ratios hypothesis.

## 4. Exact parity boundary and the remaining arithmetic problem

For unit indices $m,n<N$, normalized all-character signed orthogonality gives
$\phi^{-1}\sum_{\chi\bmod N}\chi(-1)\chi(n)\overline{\chi(m)}
=1_{m+n\equiv0\bmod N}$. Because $m+n<2N$, only $m+n=N$ contributes (strict arithmetic support excludes $2N$). Removing the principal subtracts the same $P_N/\phi$ as above. Thus (20.1) gives the exact equality
$$ I_N^{(1)}(X,w)=T_N(X,w)-P_N(X,w)/\phi,\qquad
 T_N(X,w)=X^{-1}\sum_{\substack{m+n=N\\(mn,N)=1}}
       a_w(n)a_{-w}(m)W(n/X,m/X).\tag{20.16}$$
For $X\le N/2$, or indeed any support forcing $m+n<N$, $T_N=0$. The nonprincipal signed integral is then **not** zero, but $-P_N/\phi$ with the proved asymptotic (20.8). Adding the principal back yields the exact zero for the full all-character signed average. The respective normalized odd and nonprincipal even sums (using the $2/(X\phi)$ probability-scale convention) are
$$I_N^{(0)}-I_N^{(1)}=D_N-T_N,\qquad
 I_N^{(0)}+I_N^{(1)}=D_N+T_N-2P_N/\phi.$$
These equalities make all normalization and subtraction conventions explicit.

At $X=N$ and complementary windows, $T_N$ is a genuine joint additive correlation. The known direct asymptotic cannot determine it. For example $a_0(n)=1_{n=1}$ and $\partial_wa_w(n)|_{0}=-\Lambda(n)$, as follows by differentiating the ratio of Dirichlet series or the prime-power factors. Since the compact support excludes index 1 for large $N$, pure second derivatives at $w=0$ vanish in (20.16), whereas the mixed product yields exactly
$$
T_N''(N,0)
=-\frac2N\sum_{\substack{m+n=N\\(mn,N)=1}}
       \Lambda(n)\Lambda(m)W(n/N,m/N). \tag{20.17}
$$
For $V=(1-u-v)f(u)g(v)$ with compact complementary windows, the Mellin-zero $W$ satisfies $W(u,1-u)=f(u)g(1-u)$. When $N$ is even, the omitted nonunit von Mangoldt pairs in (20.17) contribute $o(1)$ after division by $N$: a nonunit prime power must have a prime base dividing $N$, and their total number is at most $O((\log N)^2)$, while individual weights are $O((\log N)^2)$. Thus this exact boundary is the actual weighted Goldbach correlation, not an artifact of prime moduli.

The positive result is that both isolated reciprocal replacement and an unproved ratios estimate can be eliminated for the **untwisted direct** integrated compact test, with explicit residues and uniform fixed-numerator-shift precision; the prime-modulus two-term model passes that test with a power saving. The missing direction remains a nontrivial theorem for the signed joint correlation $T_N$ or the actual reflected-family / inversion-weighted ratios data. The joint coefficients are preserved exactly rather than reduced prematurely to short independent mollifiers. This identifies the precise new arithmetic scale: positive congruences are diagonal while indices are strictly below the modulus; negative congruences first become possible when their sum reaches the modulus, exactly where the additive Goldbach structure enters. No positivity of this signed complex correlation, and no cancellation of its long congruences beyond the stated compact support, has been assumed.

## 5. Reproducibility

The accompanying JS checks exact prime-power coefficient products, Euler-factor quotient identities, the diagonal Mellin-zero/first-derivative identities in polynomial tests with rational moments, and the positive/negative congruence projectors below the modulus. These finite checks do not certify the analytic estimates or a theorem for actual zeros in Lean. No actual ratios numerical experiment or Lean compilation is claimed.
