# A19: Actual even-modulus all-odd family extensions of A17–18

**Scope.** These extensions replace the prime conductor $q$ of A17–18 by the actual arbitrary even modulus $N$ of the all-odd character spectral formulation. A17's reciprocal theorem uses Dirichlet GRH; A18's ordinary product-mollifier theorem remains unconditional. The results are lower-bound obstructions to isolated short mollifier substitutions, not lower bounds for the signed joint ratios error. All-odd averages are essential to exact projection; no claim is made for a primitive-only or high-conductor-only conditional average after deleting characters.

Fix $N\to\infty$ (in particular through even $N>2$), $L=\log N$, $\sigma=1/2+1/L$. Denote by $\mathbb E_-$ the normalized average over the $\phi(N)/2$ odd characters modulo $N$. All are nonprincipal, possibly imprimitive. Extend each character by zero on nonunits.

## 1. Exact projector survives composite moduli

For units $n,j$, ordinary character orthogonality gives
$$
\mathbb E_-\chi(n)\overline{\chi(j)}
 =1_{n\equiv j\bmod N}-1_{n\equiv-j\bmod N}.
\tag{19.1}$$
Indeed $\chi(-1)$ takes values $\pm1$, odd projection is $(1-\chi(-1))/2$, and exactly half the characters are odd because $-1\ne1$ in the unit group. Thus for units $n,j<N/2$, the average is exactly $1_{n=j}$. Nonunit indices disappear because their character values vanish. As in A17–18, the log-frequency width $\delta L$ makes every term surviving in pairing with $j\le N^b$ satisfy $n\le N^{b+\delta}<N/2$ for fixed $b+\delta<1$.

We reuse the convolution window of A18 §1.1, normalized, entire with fixed-strip decay order $2m$, Fourier support $[-\delta L,\delta L]$, $\sup_{\mathbb R}w\le[2(1-\varepsilon)H]^{-1}$ and the real-axis tail
$$w(t)\ll \sqrt{L/(\varepsilon H)}\,2^{-2m}(H/|t|)^{2m},
\quad |t|\ge H,\quad
m=\lfloor\delta L\varepsilon H/8\rfloor.$$

## 2. Ordinary mollifier extension, unconditional

Fix $0<a<b<1$, $0<\varepsilon<1$, $0<\delta<(1-b)/2$. Take $P_\chi(s)=\sum_{d\le N^a}c_{N,d}\chi(d)d^{-s}$ with **common** coefficients independent of $\chi,t$, and $|c_{N,d}|\le N^{K_0}$ for a fixed constant. Put $A(n)=\sum_{d\mid n,d\le N^a}c_{N,d}$. At $\Re s>1$, the coefficients of $L(s,\chi)P_\chi(s)-1$ are $(A(n)-1_{n=1})\chi(n)$ for arbitrary modulo $N$ characters. The Dirichlet partial sum bound and analyticity (A18 (18.4)) apply to every nonprincipal character, not just primitive ones, with $q=N$. Thus (18.5)–(18.6) apply using (19.1) for unit indices. All contour and real-axis tails are identical after replacing $q$ with $N$.

The same positive-energy projection, now taking only units $j\le N^b$, gives
$$
\frac1{2H}\int_{-H}^{H}\mathbb E_-
|L(\sigma+it,\chi)P_\chi(\sigma+it)-1|^2dt
\ge (1-\varepsilon)
\sum_{\substack{j\le N^b\\(j,N)=1}}
 |A(j)-1_{j=1}|^2j^{-2\sigma}-o(1). \tag{19.2}
$$
Here $H\to\infty$ arbitrarily slowly, or a sufficiently large fixed constant depending on the stated parameters. The proof and uniformity are exactly as A18 §1.3, since the unit restriction only reduces the crude polynomial test norm. In particular this holds for the double-logarithmic height windows of the spectral program.

Every $N^a$-rough integer has $A(n)=c_{N,1}$, so the same optimization in A18 yields $S_{N,a,b}^*/(1+S_{N,a,b}^*)$, with
$$ S_{N,a,b}^*=\sum_{\substack{1<n\le N^b\\p\mid n\Rightarrow p>N^a\\(n,N)=1}} n^{-1-2/L}.$$
The exclusion of nonunits does not change the limit $\mathcal S(a,b)$ in A18 (18.9). Indeed at most $1/a$ distinct primes exceeding $N^a$ can divide $N$ (their product divides $N$), each carrying prime measure weight at most $N^{-a}$. The total removed measure is $O_a(N^{-a})$. Rough products have at most $\lfloor b/a\rfloor$ prime factors; bounding products containing one of the removed primes by this measure times bounded powers of the full prime measure proves the $o(1)$ loss. Hence
$$
\liminf_{N\to\infty}\frac1{2H}\int_{-H}^{H}\mathbb E_-
 |L(\sigma+it,\chi)P_\chi(\sigma+it)-1|^2dt
 \ \ge\ (1-\varepsilon)\frac{\mathcal S(a,b)}{1+\mathcal S(a,b)}>0.\tag{19.3}
$$
This retains A18's numerical example strictly above $3/64$ for $a\le1/2,b=3/4,\varepsilon=1/4$, and its supremum limit over $b\uparrow1,\varepsilon\downarrow0$ for $H\to\infty$. No GRH or prime-modulus assumption was used. Common coefficients are necessary for this projection derivation.

## 3. Reciprocal extension, using GRH

Fix $0<a<a'<b<1$ and $0<\delta<\min(a'-a,1-b)/2$. Now allow **character-specific** coefficients $A_{N,\chi,n}$ bounded by $N^{K_0}$, independent of $t$, in
$$M_\chi(t)=\sum_{n\le N^a}A_{N,\chi,n}\chi(n)n^{-\sigma-it}.$$
Put $F_\chi(t)=1/L(\sigma+it,\chi)$ and use the block
$$B_\chi(t)=\sum_{N^{a'}<j\le N^b}\mu(j)\chi(j)j^{-\sigma-it}.$$
Nonunit $j$ already vanish. Because the block and short polynomial have separated frequencies, $\int w M_\chi\overline{B_\chi}=0$ for each $\chi$ independently, even with character-specific coefficients.

### 3.1 Imprimitive reciprocal contour

Let $\chi^*$ be the primitive character of conductor $r\mid N$ inducing odd $\chi$. It is itself odd and nonprincipal. Then
$$L(s,\chi)=L(s,\chi^*)\prod_{\substack{p\mid N\\p\nmid r}}
  (1-\chi^*(p)p^{-s}).$$
All the finite Euler factors are nonzero for $\Re s>0$. In the strip $1/2+1/(2L)\le\Re s\le2$, their inverse product is at most
$$\prod_{p\mid N}(1-p^{-1/2})^{-1}
\le (1-2^{-1/2})^{-\omega(N)}\le N^{C_1},$$
because $\omega(N)\le L/\log2$. The primitive log-derivative argument of A17 yields the uniform inverse bound $(2N(2+|t|))^{C_0\log L}$ in the same strip: use its conductor $r\le N$ in the local zero count, and the lower horizontal distance from $\Re\rho=1/2$ is $1/(2L)$. Integrating yields the factor $\log L$, irrespective of $r$. Dirichlet GRH ensures no zeros of $L(s,\chi^*)$ in this strip; the Euler factors create none either. The imprimitive reciprocal therefore satisfies the same growth bound with an enlarged absolute $C_0$.

There are no contour residues in the analytic near-line shift of A17. At $\Re s=2$, the standard absolutely convergent reciprocal Dirichlet series is $\sum_n\mu(n)\chi(n)n^{-s}$ also for imprimitive characters. Using the bandlimited identity A17 (17.5) and (19.1) thus yields exactly
$$
\int w\,\mathbb E_- F_\chi\overline{B_\chi}\,dt
=\int w\,\mathbb E_-|B_\chi|^2dt
=\sum_{\substack{N^{a'}<j\le N^b\\(j,N)=1}}\mu(j)^2 j^{-2\sigma}
=:T_N. \tag{19.4}$$
With $H=C\log L$ sufficiently large in constant $C$ depending on $\delta,\varepsilon,C_0$, the uniform imprimitive bound gives the same negligible tail as A17 §2.3. In fact $2m\log2=(\delta\varepsilon C\log2/4+o(1))L\log L$. Combined with full-line separation, and using positivity of $\int w|F-M-B|^2$ on $[-H,H]$, this proves
$$\frac1{2H}\int_{-H}^{H}\mathbb E_-
|F_\chi(t)-M_\chi(t)|^2dt\ \ge (1-\varepsilon)T_N-o(1).\tag{19.5}$$

### 3.2 Uniform coprime squarefree block evaluation

For $x\ge1$,
$$\begin{aligned}
\sum_{\substack{n\le x\\(n,N)=1}}\mu(n)^2
 &=\sum_{\substack{d\le\sqrt x\\(d,N)=1}}\mu(d)
     \sum_{\substack{m\le x/d^2\\(m,N)=1}}1\\
 &=\frac{\phi(N)}{N}x
       \sum_{\substack{d\ge1\\(d,N)=1}}\frac{\mu(d)}{d^2}
       +O(\tau(N)\sqrt{x})\\
 &=\frac6{\pi^2}\left(\prod_{p\mid N}\frac p{p+1}\right)x
       +O(\tau(N)\sqrt{x}).
\end{aligned}\tag{19.6}$$
The first identity is $\mu^2(n)=\sum_{d^2\mid n}\mu(d)$. The inner count is $x\phi(N)/(d^2N)+O(\tau(N))$ by inclusion-exclusion; extending the absolutely convergent series after summation costs $O(\sqrt x)$. The last equality follows directly from Euler factors. The implicit error constant is independent of $N$.

Partial summation now gives
$$T_N=\frac3{\pi^2}(e^{-2a'}-e^{-2b})L
                 \prod_{p\mid N}\frac p{p+1}
 +O(\tau(N)N^{-a'/2}).\tag{19.7}$$
The error tends to zero by the standard $N^{o(1)}$ divisor bound. The main term diverges: for $p\le L$, $\prod_{p\mid N,\ p\le L}(1+1/p)^{-1}\ge\prod_{p\le L}(1-1/p)\gg1/\log L$ by Mertens' product theorem; for $p>L$, there are at most $L/\log L$ distinct dividing primes, so $\sum_{p\mid N,\ p>L}1/p\le1/\log L$ and that part of the product is bounded below by a positive constant. Hence
$$
\boxed{\frac1{2H}\int_{-H}^H\mathbb E_-|F_\chi-M_\chi|^2dt
\ge (1-\varepsilon)\frac3{\pi^2}
       (e^{-2a'}-e^{-2b})\log N\prod_{p\mid N}\frac p{p+1}-o(1)
\gg\frac{\log N}{\log\log N}.}\tag{19.8}
$$
This result concerns inverse substitution in the actual even-modulus **all-odd** family and allows character-specific but not time-specific short coefficients, as in A17.

## 4. Limits and next direction

The exact projector is for **all odd characters**. Deleting low-conductor characters can destroy exact short-index orthogonality; a small fraction alone does not control their actual weighted polynomial/reciprocal errors under arbitrary polynomial coefficient bounds. Primitive-only or high-conductor-only versions need separately justified estimates. Nor does either (19.3) or (19.8) transfer to the signed joint ratios test. The next positive approach is to expand numerator/denominator jointly, maintaining the arithmetic coefficients of a single ratio, rather than approximating either reciprocal separately.

Finite certificate: exact unit-projection indicators and the coprime squarefree decomposition were checked in JS on finite ranges. These checks do not verify analytic estimates in Lean.
