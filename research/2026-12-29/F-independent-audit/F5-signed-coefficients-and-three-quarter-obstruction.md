# F5: Exact signed angular coefficients, an unconditional 3/4 obstruction, and the quartic closed form

**Result.** The actual B29 sufficient budget cannot hold with margin $\eta\ge1/4$. In fact its real dyadic arithmetic mean normalized by $\sum N\mathfrak S(N)$ has liminf at least **$7524378417/10^{10}=0.7524378417$**. This statement does **not** rule out a smaller margin, prove failure at 1, give a pointwise lower bound at every even integer, or prove Goldbach. The bound comes from orders 2,6,8,10,12 alone. The fixed-order favorable $k=4$ continuum coefficient moreover has the exact closed form $\pi^2\log 2/6-3\zeta(3)/4$. All statements in this note are unconditional.

### 1. Homogeneity, angular Laplace lift and Fourier signs
Use the definitions of $c_k^+$ and $R_k$ in [F4](F4-real-mean-obstruction-test.md); put $s_k$ for the same ordered simplex integral with $R_k$ in place of $(R_k)_+$ and $b_k$ with $|R_k|$. Then $c_k^+=(s_k+b_k)/2$. Under $a_i=rx_i$, $\sum x_i=1$, the full ordered/unordered simplex Jacobian gives
\[
 s_k=\frac1{k!}\int_{(0,\infty)^k} e^{-\sum a_i}R_k(a)\prod_i\frac{da_i}{a_i},
\]
and likewise for $b_k,c_k^+$. This works because $R_k$ is degree one and $\int_0^\infty e^{-r}\,dr=1$; the $1/k!$ belongs to the **unordered orthant**, not the ordered chamber. Absolute integrability also follows from F4's bounded cube integrand.

For even $k\ge2$, the affine part of $x_+=(x+|x|)/2$ cancels under the $k$ alternating differences. Use $|x|=(2/\pi)\int_0^\infty(1-\cos(ux))\,du/u^2$ and the sign product $\prod(e^{iu a_i/2}-e^{-iu a_i/2})$. With the change $u=2t$ one obtains
\[
 R_k(a)=(-1)^{k/2+1}\frac{2^{k-1}}{\pi}\int_0^\infty
 \prod_{i=1}^k\sin(ta_i)\,\frac{dt}{t^2}.
\]
For fixed $k$, the Fubini majorant is integrable because $\int_0^\infty e^{-a}|\sin(ta)|da/a\ll\min(t,\,1+\log(1+t))$. Differentiating in $t$ gives $\int_0^\infty e^{-a}\sin(ta)da/a=\arctan t$. Hence
\[
 s_k=(-1)^{k/2+1}\frac{2^{k-1}}{\pi k!}\int_0^\infty(\arctan t)^k\,dt/t^2.
\]
The alternating signs of the **signed means** do not give a pointwise sign at orders $k\ge6$. These means are absolutely summable: after taking $|s_k|$, their generating function in the integrand is bounded near zero by $O(t^2)$ and is bounded at infinity because $\arctan t\le\pi/2$. Therefore
\[
 \sum_{k\ge2,\ {\rm even}}s_k=\frac1{2\pi}\int_0^\infty
 \frac{1-\cos(2\arctan t)}{t^2}dt=\frac12 .
\]
This sums the explicitly evaluated **fixed-order signed coefficients only**. It neither interchanges an unbounded number of arithmetic sectors with the actual $X$ limit nor establishes convergence of $\sum_k b_k$ or $\sum_k c_k^+$.

### 2. Exact favorable quartic coefficient
Integration by parts gives $\int_0^\infty (\arctan t)^4 dt/t^2=4\int_0^{B}\theta^3\cot\theta\,d\theta$, $B=\pi/2$. Integrate by parts again: the last integral is $-3\int_0^B\theta^2\log(\sin\theta)d\theta$. The Fourier series for $\log(2\sin\theta)$, or its Abel regularization, gives
\[
 \int_0^{B}\theta^3\cot\theta\,d\theta
 =B^3\log2-\frac{9B}{8}\zeta(3),
\]
since $\int_0^B\theta^2\cos(2m\theta)d\theta=B(-1)^m/(2m^2)$. The Abel limiting step is legitimate by domination by $O(1+|\log\theta|)$ on $(0,B)$ and convergence of the resulting cubic series. B25's pointwise $R_4\le0$ thus gives
\[
 b_4=-s_4=\frac{\pi^2\log 2}{6}-\frac34\zeta(3).
\]
In particular F4's same compact-prime argument applied to $-R_4$ yields this exact constant as a lower bound for the liminf of the true normalized mean of the favorable $k=4$ sector. This is not itself a pointwise theorem. At orders 6 and above $b_k$ is not $|s_k|$.

### 3. One-dimensional witnesses for the positive coefficients
For any real measurable $|h|\le1$, multiply the Laplace integrand by $\prod h(a_i)$, integrate, and take absolute value. For even $k$, the resulting inner $k$-th power is nonnegative. This gives
\[
 b_k\ge\frac{2^{k-1}}{\pi k!}\int_0^\infty
       \left(\int_0^\infty e^{-a}h(a)\sin(ta)\frac{da}{a}\right)^k\frac{dt}{t^2}.
\]
Choose $h(a)=\operatorname{sgn}\sin(Ta)$. Its Poisson-regularized odd sine series converges a.e. bounded by 1; for a regulator $\rho<1$ the inner integral permits termwise integration by absolute convergence, then $\rho\uparrow1$ by domination and monotone convergence of the positive log series (for $t,T>0$). The elementary exponentially damped cosine-difference integral gives the kernel
\[
 f_T(t)=\frac1\pi\sum_{\ell\ge1,\ {\rm odd}}
 \frac1\ell\log\frac{1+(\ell T+t)^2}{1+(\ell T-t)^2}.
\]
Every summand is positive. Retain $\ell\le15$ and integrate only over $T/2\le t\le3T/2$. The table lists certified lower bounds $w_k\le b_k$ from [check-F5.py](check-F5.py), *not* estimates of $b_k$ itself.

|$k$|$T$|$w_k$ lower|$\lvert s_k\rvert$ lower|$\lvert s_k\rvert$ upper|
|---|---:|---:|---:|---:|
|6|not required|not required|.0516568027|.0519404184|
|8|32|.0143554936|.0068532993|.0069022699|
|10|64|.0052343314|.0006044931|.0006098453|
|12|256|.0020139239|.0000378523|.0000382523|

At order 6 use $c_6^+\ge s_6$; at orders 8,10,12 use $c_k^+\ge(s_k+w_k)/2$, remembering the signed means are respectively negative, positive, negative. The $\log2$ term is minorized directly in the checker. Summing the displayed finite lower bounds with the unrounded $\log 2$ lower bound gives
\[
 \log2+c_6^++c_8^++c_{10}^++c_{12}^+
 \ge \frac{7524378417}{10000000000}.
\]
F4's prime mean theorem transfers this analytic bound to actual $Q+V$. In particular infinitely many large even $N$ have $(Q+V)/(N\mathfrak S(N))>3/4$. No assumption of random primes, independent prime exponents or GRH occurs.

**Verification.** [check-F5.py](check-F5.py) uses only Python integers and rational arithmetic for all bounds. The optional decimal display is not used in any check. Signed magnitudes use $t=1/u$ on $[1,\infty)$, a uniform mesh of $[0,1]$ with monotone numerator/denominator envelopes, and the alternating arctangent series after reducing its argument to $[-1/2,1/2]$. Machin's formula brackets $\pi$. Log witness integration is on the compact indicated cells of length 1/8; take numerator minimum and denominator maximum as separate rational bounds; for $\log$ extract powers of two and use a finite positive $\operatorname{arctanh}$ series at arguments at most $1/3$. [Receipt](F5-check-output.txt). This is a certificate for $0.7524378417$, **not** for crossing $1$.
