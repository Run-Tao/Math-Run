# F8: Order-resolved Sobolev isometry, Legendre diagonalization and the sharp 3/2 energy radius

**Main conclusion.** For the *continuum angular simplex coefficients*, let $e_k=\int R_{k,1/2}^2\,d\mu_k$ as in F7. Then
\[
 \sum_{k\ge1}\rho^k e_k <\infty\quad\Longleftrightarrow\quad 0<\rho<3/2
 \qquad(\rho>0).
\]
Thus $\sum_{k>K}e_k\ll_\rho \rho^{-K}$ for every $1<\rho<3/2$, and $\limsup e_k^{1/k}=2/3$. This is an exact statement about **square energy**, not positive first moments, an arithmetic rate for unbounded factor counts, or a proof of Goldbach. No new classical orthogonal polynomial or priority claim is made.

### 1. A short independent proof of F7
For $h\in H^1[0,1]$ take its absolutely continuous representative and put $D_k h(x)=\sum_{J\subset[k]}(-1)^{|J|}h(x_J)$. Then
\[
 \sum_{k\ge1}\int |D_kh|^2\,d\mu_k=\int_0^1 |h'(t)|^2\,dt .
\]
In particular $h(t)=(s-t)_+$ recovers F7 by polarization. Unlike F7's permutation proof, the proof here begins with deterministic finite polynomial identities.

For monomials $t^m,t^n$, $m,n\ge1$, expand $D_k(t^m)=(-1)^k\sum_{r_i\ge1,\sum r_i=m}m!\prod x_i^{r_i}/r_i!$. The full unordered simplex beta integral including $1/k!$ gives the cross energy summed with a formal order weight $z^k$ as
\[
 \frac{m!n!}{(m+n-1)!}[u^m v^n]\exp(zA(u,v)),\quad
 A=\sum_{r,s\ge1}\frac{(r+s-1)!}{r!s!}u^rv^s
 =\log\frac{(1-u)(1-v)}{1-u-v}.
\]
At $z=1$ its exponential is $1+uv/(1-u-v)$, hence the result is $mn/(m+n-1)=\int_0^1(t^m)'(t^n)'$. Constants vanish on both sides. Only finitely many orders occur for polynomials. Extend by density of polynomial derivatives: choose $h_j(0)=h(0)$ and $h_j'\to h'$ in $L^2$, whence $h_j\to h$ uniformly. The isometry makes $(D_kh_j)_k$ Cauchy in the Hilbert direct sum; in each coordinate its $L^2$ limit equals the pointwise finite difference $D_k h$ by passage to an a.e. convergent subsequence. No unjustified dominated convergence against the infinite simplex measure is needed.

### 2. Every order is diagonal in the same mode basis
Let $p_n(t)=\sqrt{2n+1}P_n(2t-1)$ be the orthonormal shifted Legendre basis and $a_n=\langle h',p_n\rangle$. For every real $z>0$ there is an identity of nonnegative extended-real sums
\[
 \boxed{\quad \sum_{k\ge1} z^k\int |D_kh|^2\,d\mu_k
 =\sum_{n\ge0}|a_n|^2 W_n(z),\qquad
 W_n(z)=\sum_{r=0}^n {z\choose r+1}{n\choose r}{n+r\choose r}.\quad}
\]
Indeed, expand $\exp(zA)=(1+uv/(1-u-v))^z$ using the generalized binomial coefficients. For polynomials $h,g$ this gives
\[
 \sum_{k\ge1}z^k\int D_kh\,D_kg\,d\mu_k
 =\sum_{r\ge0}\frac{\binom z{r+1}}{(r!)^2}
   \int_0^1 [t(1-t)]^r h^{(r+1)}(t)g^{(r+1)}(t)\,dt .
\]
To check the coefficient, put $h=t^m,g=t^n$ and use the beta integral
$\int_0^1 t^{m+n-r-2}(1-t)^r\,dt=(m+n-r-2)!\,r!/(m+n-1)!$
when the derivatives are nonzero. This matches the coefficient of $(uv/(1-u-v))^{r+1}$ above. All sums on polynomials are finite, regardless of signs among individual generalized binomial coefficients.

The Legendre derivative identity is
\[
 \int_0^1 [t(1-t)]^r p_n^{(r)}p_m^{(r)}\,dt
 =\mathbf1_{n=m}\frac{(n+r)!}{(n-r)!}\quad(n\ge r),
\]
and zero if either degree is below $r$. One direct check: differentiating the shifted Legendre eigen-equation $(w p_n')'=-n(n+1)p_n$, $w=t(1-t)$, $r$ times gives
$(w^{r+1}(p_n^{(r)})')'=-(n-r)(n+r+1)w^r p_n^{(r)}$. Integration by parts (the boundary term vanishes) iterates the standard $r=0$ orthogonality. Substituting primitives of the $p_n$ proves the claimed multiplier and orthogonality for every polynomial order coefficient. In particular $w_{n,k}=[z^k]W_n(z)\ge0$ because it is a squared angular norm; $W_n(1)=1$. For fixed $k$, convergence of polynomial Legendre partial sums in the F7 isometry yields $\int |D_kh|^2=\sum_n |a_n|^2 w_{n,k}$. Tonelli then gives the displayed formula for every $z>0$ even if its value is infinite. Mere density without this step would not justify $z>1$.

### 3. An explicit positive recurrence and its growth
$W_0=z$, $W_1=z^2$ and for $n\ge1$,
\[
 (n+1)(n+2)W_{n+1}(z)=2(2n+1)zW_n(z)+n(n-1)W_{n-1}(z).
\]
To verify, set $A_{n,r}=\binom nr\binom{n+r}r$ (zero off its support), use $z\binom z{r+1}=(r+1)\binom z{r+1}+(r+2)\binom z{r+2}$ and compare coefficients. The required integer identity is
\[
 (n+1)(n+2)A_{n+1,r}-n(n-1)A_{n-1,r}
 =2(2n+1)(r+1)(A_{n,r}+A_{n,r-1}).
\]
For $0\le r\le n$ divide by $A_{n,r}$ and use the ratios $(n+r+1)/(n+1-r)$, $(n-r)/(n+r)$, and $r^2/[(n+r)(n+1-r)]$ on the three neighboring terms. Multiplication by the denominators gives the identity. At $r=n+1$ it follows from $\binom{2n+2}{n+1}/\binom{2n}n=2(2n+1)/(n+1)$; coefficients outside all supports vanish. In particular only $k\equiv n+1\bmod 2$ occur. The signed generalized-binomial formula is not being used termwise as a positive sum.

For fixed $z>0$ and $\gamma=2(z-1)$ let $u_n=W_n(z)/(n+1)^\gamma$. The positive two-term recurrence for $u_{n+1}$ has coefficient sum
\[
 B_n=a_n^* z\left(\frac{n+1}{n+2}\right)^\gamma
 +(1-a_n^*)\left(\frac{n}{n+2}\right)^\gamma
 =1+O_z(n^{-2}),\quad a_n^*=\frac{2(2n+1)}{(n+1)(n+2)}=\frac4n+O(n^{-2}).
\]
The $1/n$ coefficient is $4(z-1)-2\gamma=0$. Since the recurrence coefficients are nonnegative and both initial values positive, iterating between neighboring minima and maxima bounds all normalized $u_n$ above and below by positive constants times the convergent products of $\max(1,B_n)$ and $\min(1,B_n)$, respectively, starting at any sufficiently large index. Thus
\[
 W_n(z)\asymp_z (n+1)^{2(z-1)}.
\]
This is comparability, not an assertion of a leading asymptotic constant.

### 4. The center threshold and a secondary elementary tail check
For $h(t)=(1/2-t)_+$ its derivative is minus a half-interval indicator. The coefficient at $n=0$ has square $1/4$; all positive even modes vanish. With $b_j=\binom{2j}j/4^j$, the odd-mode coefficients obey
\[
 |a_{2j+1}|^2=\frac{(b_j+b_{j+1})^2}{4(4j+3)}
 =\frac14(b_j^2-b_{j+1}^2)\asymp (j+1)^{-2}.
\]
This follows from the Legendre antiderivative and $P_{2j}(0)=(-1)^j b_j$. Therefore the spectral sum converges precisely when $\sum_{j\ge1}j^{2(z-1)-2}$ converges, i.e. $z<3/2$; at equality the divergence is harmonic. Cauchy–Hadamard and positivity give the stated radius and tails. A weaker but useful independent check is polynomial approximation alone: degrees $\le K$ have no higher-order differences, so the tail is $\le b_{\lfloor K/2\rfloor}^2/4=O(1/K)$ by the same telescope. The exponential estimate goes further through the order-resolved spectrum.

**Boundary.** Each angular measure is infinite near boundary faces, so no unrestricted positive $L^1$ tail follows from this square-energy result by Cauchy–Schwarz. No weighted-count estimate for actual reflected primes at growing $k$ is inferred. [F7's exact permutation proof](F7-angular-bridge-isometry.md) and [the second moment literature discussed there](F7-angular-bridge-isometry.md) are independent checks/context, not a novelty adjudication.

[Exact spectral checker](check-F8-spectrum.py): enumerates raw integer compositions with the simplex beta factors, checks 245 angular Gram and diagonal tests, 420 rational PGF recurrence instances and 7500 integer binomial-basis coefficient equalities. [Receipt](F8-verification.txt). The limiting/growth conclusions are mathematical arguments, not inferred from these tests.
