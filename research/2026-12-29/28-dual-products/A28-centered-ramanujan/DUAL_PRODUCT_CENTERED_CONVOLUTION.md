# A28: Exact dual-product convolution, cancellation of both axes, and the second derivative

**Post-GRH status.** This note reorganizes the **whole** actual reflected arithmetic sum of A21/A26, including the unit-divisor mask and centered independent-grid subtraction, into a single signed Ramanujan-centered convolution in dual-product indices. The two axes cancel identically *with smoothing still in place*. Off the axes, divisor regrouping permits rigorous removal of the numerator smoothing to arbitrary power accuracy for all moduli, not just prime ones. This gives a fixed-numerator-shift formula with explicit multiplicative coefficients. At the second derivative at zero all but the one-external-prime-power on each side contributions are negligible; the surviving problem is at the dual product scale $N^2$, not an isolated reciprocal substitute. GRH is used for the prior actual-reflected regularization. No estimate of the surviving signed pair sum or Goldbach theorem is claimed. The finite tests are exact arithmetic checks, not Lean verification.

## 1. Physical Fourier transform with smoothing

Retain $N,\phi=\varphi(N)$, $1\le X\le N$, $|w|\le\rho=1/100$, and the actual reflected integral $J_N^\vee(X,w)$ from A21 (21.1), over all nonprincipal characters modulo $N$, including imprimitive ones. Use a fixed compact smooth positive-quadrant test $W(u,v)$ (in particular the separated double-zero detector of A26/A27 is allowed), and let $Y=N^{1+\epsilon}$, $\epsilon>0$ fixed, with $\psi(d)=\exp(-(d/Y)^M)$ of sufficiently high fixed integer power $M$. A21 supplies arbitrary power-small error between the actual and smoothed reflected integrals if $M$ and its Mellin shift are chosen large enough. We use the full smoothed sum, with its already rigorously controlled exponential tail, rather than a hard numerator truncation.

For fixed unit Möbius indices $r,k$ put
$$ F_{r,k}(d,e)=d^{-1-w}e^{-1+w}\psi(d)\psi(e)
                           W(r/(Xe),k/(Xd)).$$
Change variables $d=k/(Xv),e=r/(Xu)$ in the two-dimensional Fourier transform (convention $e^{-2\pi i\,\cdot}$). This gives the exact identity
$$\widehat F_{r,k}(\xi_1,\xi_2)
   =(r/k)^w\, B^\psi_{w;r,k}\!\left(\frac{k\,\xi_1}{X},\frac{r\,\xi_2}{X}\right),\tag{28.1}$$
where
$$
 B^\psi_{w;r,k}(a,b)=\int_{u,v>0} W(u,v)u^{-1-w}v^{-1+w}
   \psi\!\left(\frac k{Xv}\right)\psi\!\left(\frac r{Xu}\right)
              e^{-2\pi i(a/v+b/u)}\,du\,dv .
$$
Write $B_w(a,b)$ for the unsmoothed transform with the two $\psi$ factors omitted.

These transforms have rapid Fourier decay, uniformly in the fixed shift disk. Indeed change variables $(u,v)\mapsto(1/u,1/v)$; on the fixed compact support this gives a smooth compact function of two variables. Each fixed number of derivatives of the smoothing factors is uniformly bounded, because powers of their positive arguments times the exponential are bounded. With a reduced exponential constant those derivative bounds also retain the radial damping. Thus for every fixed $J$,
$$
|B^\psi_{w;r,k}(a,b)|\ll_{J,W,M}
  (1+|a|+|b|)^{-J}
  \exp[-c_W((r/(XY))^M+(k/(XY))^M)].
\tag{28.2}$$
This bound in particular justifies all regrouping of divisor pairs, dual indices and Möbius variables for the smoothed expression: for fixed $N,X,Y,M$, the double Fourier sum of (28.2) at the relevant lattice steps is bounded by a polynomial in $N,X,r,k$ times the displayed exponentials, whereas $(r/k)^w$ has at most polynomial growth. All such sums over $r,k$ are absolutely convergent. We will keep smoothing throughout the axes cancellation.

## 2. Composite modulus simplification on the congruence branch

A26 (26.6) gives the exact centered Poisson expression after inclusion-exclusion for the numerator unit conditions. For clarity, use $s,t\mid N$ for these divisors (only squarefree ones contribute). Put
$$
g_0=(s,t),\quad n=N/g_0,\quad s'=s/g_0,\quad t'=t/g_0,\quad
\ell=\operatorname{lcm}(s,t)=g_0s't',\quad q=N/\ell.
$$
In the congruence branch the lattice for the scaled numerator variables has determinant $n$, and its integer dual indices satisfy
$$ (t'k) h_1+(s'r) h_2\equiv0\pmod n.$$
Although the row entries need not be individually units, the dual lattice formula is valid by the gcd condition proved in A26 §2.1.

Since $s,t$ are squarefree divisors of $N$, the coprime integers $s',t'$ satisfy $s't'\mid n$. The congruence and the unit conditions on $r,k$ force
$$ s'\mid h_1,\qquad t'\mid h_2.$$
Indeed reducing modulo $s'$ gives $s'\mid t' k h_1$, and the first two factors are units modulo $s'$; the second condition follows symmetrically. Set $h_1=s'H_1,h_2=t'H_2$ and
$$ z_1=k H_1,\qquad z_2=r H_2.$$
Then the exact residual congruence is
$$ q\mid z_1+z_2,\tag{28.3}$$
because the original condition is $s't'(z_1+z_2)\equiv0\bmod n$. Conversely these substitutions together with (28.3) give every original dual index once. The physical Fourier arguments simplify independently of $s,t$:
$$ \frac{k h_1}{X s n}=\frac{z_1}{XN},\qquad
   \frac{r h_2}{X t n}=\frac{z_2}{XN}. \tag{28.4}$$
This is the decisive composite-modulus simplification. It does not require a small divisor approximation, and it is essential for smoothing removal at the actual modulus $N$.

For any integer $z$, define the unit divisor set
$$ \mathcal D_N(z)=\{d\ge1:(d,N)=1,\ d\mid z\}.$$
We use the convention that every positive integer divides zero, so this set is infinite if $z=0$. In the above grouping, $k\in\mathcal D_N(z_1)$ and $r\in\mathcal D_N(z_2)$, including the axes.

The coefficient in the Poisson expansion is $1/(X n s t)=1/(X N\ell)$. For fixed squarefree $\ell\mid N$,
$$\sum_{s,t:\operatorname{lcm}(s,t)=\ell}\mu(s)\mu(t)=\mu(\ell),$$
as is clear prime by prime from the three options “in $s$ only”, “in $t$ only”, and “in both”, of signed total $-1-1+1=-1$ per included prime. The resulting congruence coefficient is
$$
\frac1{XN}\sum_{\ell\mid N}\frac{\mu(\ell)}{\ell}1_{N/\ell\mid z_1+z_2}
   =\frac{c_N(z_1+z_2)}{X N^2},\tag{28.5}$$
where the Ramanujan sum is defined by
$$ c_N(h)=\sum_{d\mid(N,h)} d\mu(N/d).$$
The formula includes $h=0$ (then $c_N(0)=\phi(N)$). Notice that every factor inside the remaining $r,k$ sums now depends only on $(z_1,z_2)$ and $r,k$, **not** on the unit divisors used in Poisson summation.

## 3. The independent grid has the same physical indices; all axes cancel

The independent background in A26 (26.6) has full grid Fourier steps $(h_1/s,h_2/t)$ and prefactor $-\mu(s)\mu(t)/(X\phi s t)$. Define instead
$$ z_1=(N/s)k h_1,\qquad z_2=(N/t)r h_2.$$
Its physical Fourier arguments are again exactly $(z_1/(XN),z_2/(XN))$. Since $k,r$ are units modulo $N$, having $(N/s)\mid z_1$ and $k\mid z_1$ is equivalent to having $(N/s)k\mid z_1$; similarly for $z_2$. This remains true if either $z_i=0$. Thus the grouped unit divisor sets for $k,r$ are exactly those in §2, with only the extra modulus-indicator $(N/s)\mid z_1,(N/t)\mid z_2$ used to sum the background coefficients.

The two divisor sums now factor:
$$-\frac1{X\phi}
 \left(\sum_{s\mid N,\ N/s\mid z_1}\frac{\mu(s)}s\right)
 \left(\sum_{t\mid N,\ N/t\mid z_2}\frac{\mu(t)}t\right)
 =-\frac{c_N(z_1)c_N(z_2)}{X\phi N^2}.\tag{28.6}$$

Define the centered dual Ramanujan kernel
$$ K_N(z_1,z_2)=c_N(z_1+z_2)-\frac{c_N(z_1)c_N(z_2)}{\phi(N)}.$$
Equations (28.1)–(28.6) and the exact Poisson formula now give, **before removing any smoothing**,
$$\begin{aligned}
J^\vee_{N,Y,M}(X,w)
  =\frac1{X N^2}\sum_{z_1,z_2\in\mathbb Z}
     K_N(z_1,z_2)
     \sum_{\substack{k\in\mathcal D_N(z_1)\\ r\in\mathcal D_N(z_2)}}
        \mu(r)\mu(k)(r/k)^w\,
              B^\psi_{w;r,k}(z_1/(XN),z_2/(XN)).
\end{aligned}\tag{28.7}$$
The direction $z_i=0$ includes an unrestricted smoothed numerator divisor variable, which would not permit an unsmoothed finite divisor expansion. But since $c_N(0)=\phi(N)$,
$$ K_N(0,z)=K_N(z,0)=0\quad(z\in\mathbb Z).$$
Consequently **both axes, including the origin, cancel exactly** in the actual centered smoothed sum. The absolute convergence justified after (28.2) makes this an ordinary exact cancellation, not a subtraction of divergent series. In particular the nonzero axes which were potentially dangerous if one separately removed the principal smoothing have been disposed of without any estimate on an unsmoothed unrestricted Möbius series.

## 4. Full off-axis unsmoothing and multiplicative divisor coefficients

For $m\ge1$ define
$$ b_{N,w}(m)=\sum_{\substack{d\mid m\\(d,N)=1}}\mu(d)d^{-w}
               =\prod_{\substack{p\mid m\\p\nmid N}}(1-p^{-w}).$$
It is entire in $w$, and \(b_{N,w}(m)\) does not change if $m$ is multiplied by integers all of whose prime divisors divide $N$. In the off-axis part of (28.7), each divisor sum is finite.

We now justify removing $\psi$ uniformly in the **actual** composite-modulus product coordinates, not just for $s=t=1$. Fix $0<\nu_0<\epsilon$ and put $T=XN$, $U=T N^{\nu_0}$. For $0<|z_1|,|z_2|\le U$, every contributing divisor satisfies
$$ k\le|z_1|\le U,\qquad r\le|z_2|\le U.$$
Its physical numerator arguments $k/(Xv),r/(Xu)$ on the compact test are bounded by $C N^{1+\nu_0}$ independently of $s,t$ or $X$. Thus all fixed derivatives (in the reciprocal-coordinate test) of the difference between the smoothed and unsmoothed test are $O_{J,W,M}(N^{-M(\epsilon-\nu_0)})$; the constant absorbs fixed support factors. Fourier integration by parts gives uniformly
$$
\left|B^\psi_{w;r,k}(z_1/T,z_2/T)-B_w(z_1/T,z_2/T)\right|
 \ll_{J,W,M} N^{-M(\epsilon-\nu_0)}
        (1+|z_1|/T+|z_2|/T)^{-J}.\tag{28.8}$$
Here the key point is (28.4): the physical scale is $XN$ even for all imprimitive/unit-divisor branches. The analogous independent-grid rescaling had the same effect. In contrast a pre-rescaling bound $\le Xsn$ could be misleading when the divisor parameters grow.

The inner absolute divisor coefficient in the off-axis sum is at most
$\tau(|z_1|)\tau(|z_2|)(|z_1z_2|)^\rho$. Also $|K_N|\le2\phi\le2N$. On the above box the total count and sizes are polynomially bounded in $N$ since $T\le N^2$. Choose sufficiently large fixed $M$ to absorb any desired conductor power and the previous A21 regularization error. On the complement $\max(|z_i|)>U$, both transforms have arbitrarily rapid decay in $(z_1/T,z_2/T)$, uniformly even if the smoothing arguments lie near their boundary (by the derivative bounds of §1). For example dyadic summation with $\tau(m)\ll_\eta m^\eta$ bounds the off-box absolute sum, apart from the fixed kernel/normalization polynomial factors, by
$$\ll_{J,\eta} T^{2+2\rho+2\eta}N^{-\nu_0(J-2-2\rho-2\eta)}.$$
Take $J$ as large as needed. These estimates prove arbitrary fixed power accuracy for the off-axis unsmoothing and permit an absolutely convergent full product sum without any hard dual-index cutoff.

The divisor coefficients now factor exactly. If the first product index is $z_1$, its $k$ factor is $\mu(k)k^{-w}$; the second has $\mu(r)r^w$. Consequently, combining A21's regularization and (28.7)–(28.8), for every prescribed $B_0>0$ we obtain the following **actual reflected ratio identity up to a power-small error**, uniformly $|w|\le\rho$:
$$\boxed{\begin{aligned}
 J_N^\vee(X,w)
   =\frac1{X N^2}\sum_{z_1,z_2\in\mathbb Z\setminus\{0\}}
     b_{N,w}(|z_1|)\,b_{N,-w}(|z_2|)\,
     B_w\!\left(\frac{z_1}{XN},\frac{z_2}{XN}\right)
        \left[c_N(z_1+z_2)-\frac{c_N(z_1)c_N(z_2)}{\phi(N)}\right]
      +O(N^{-B_0}).
\end{aligned}}\tag{28.9}$$
This formula is derived from the actual ratio integral, not from its conjectured model. It reorganizes all nonzero dual coordinates, including the medium rays left after A26 and nonzero determinants left after A27. In particular, (28.9) is a full new arithmetic reorganization, not an addition of overlapping separately deleted pieces. Its sign conventions and normalization come from the same $1/(X\phi)$ family normalization and $2\pi$ Fourier convention of A21/A26.

For some intuition, at a prime modulus $q=N$ and $X=N$ the coefficients are simply $b_{q,w}(m)=\prod_{p\ne q,p\mid m}(1-p^{-w})$; for unit $z_1,z_2$ the kernel is $q\,1_{q\mid z_1+z_2}-1-1/(q-1)$. The dual arithmetic scale is $N^2$ and the centered subtraction is nontrivial.

## 5. At zero shift only two external prime powers can matter

All functions in (28.9) are holomorphic in $w$ on the fixed disk (and a small neighborhood); the series is absolutely uniformly convergent on every such fixed smaller disk by the Fourier decay and polynomial divisor bounds. The actual ratio integral also is holomorphic in $w$ there by the smooth-integral estimates with denominator independent of shift. Consequently Cauchy's fixed-radius estimates transfer the uniform $O(N^{-B_0})$ error to the first and second derivatives at 0. In particular the arbitrary smoothing cutoff that was selected for each fixed precision does not change the claimed second derivative.

For a positive integer $m$, let $m_{\perp N}$ denote the integer obtained by removing every prime-power factor whose prime divides $N$, and put
$$\omega_N(m)=\#\{p\mid m:p\nmid N\},\qquad
\Lambda_N^\star(m)=\Lambda(m_{\perp N}),\quad\Lambda(1)=0.$$
Each factor $1-p^{-w}$ has a simple zero at $w=0$. Hence $b_{N,w}(m)$ has zero order exactly $\omega_N(m)$ when this number is positive, and is identically one if it is zero. Explicitly
$$ b_{N,0}(m)=1_{\omega_N(m)=0},\qquad
 \partial_w b_{N,w}(m)|_0=\Lambda_N^\star(m).$$
If $\omega_N=1$, say the outside part is $p^a$, the second derivative is $-(\log p)^2$; if $\omega_N=2$, with outside primes $p,q$, it is $2\log p\log q$; higher counts give a zero second derivative. The first derivative of $b_{N,-w}$ has opposite sign. Therefore derivatives of order at most two either have one coefficient supported on the integers with **no** external prime, or, for the mixed product of first derivatives, have exactly one external distinct prime on each side. The Fourier derivatives $B_w^{(j)}|_0$ remain Schwartz because they just insert bounded powers of $\log(v/u)$ on the fixed support.

### 5.1 Uniformly negligible terms with an N-supported-smooth side

At $X=N$ (and actually for a fixed positive polynomial lower scale for $X$), all the “one side has no external prime” terms at derivative order at most two are negligible by an elementary size estimate, independent of any unknown prime correlations.

First, for every fixed $\eta>0$,
$$
\#\{m\le N^C:\omega_N(m)=0\}\ll_{C,\eta}N^\eta
$$
for any fixed $C$. Indeed use Rankin exponent $\delta>0$ and
$\sum_{\omega_N(m)=0}m^{-\delta}=\prod_{p\mid N}(1-p^{-\delta})^{-1}=N^{o(1)}$
(the same fixed-distance finite-Euler-factor bound as A20), then choose $\delta$ sufficiently small relative to $C,\eta$.

Second, for any shifted integer $h$ and $U\ge1$,
$$
\sum_{|z|\le U}|c_N(z+h)|
 \le\sum_{d\mid N}d\left(2U/d+O(1)\right)
 \ll (U+N)\tau(N).\tag{28.10}$$
Since $|c_N(h)|\le\phi(N)$, this bound also controls the total $|K_N(z,h)|$ up to a fixed constant. It is uniform in the shift; no special distribution of the sparse smooth side among residue classes is needed.

On $|z_i|\le U=N^2N^{\nu_1}$ for arbitrary fixed small $\nu_1>0$, the derivatives of order at most two of the nonvanishing $b$ coefficients are bounded by $O((\log(2U))^2)$, and the $B$ factors are bounded. Sum first over the unrestricted side using (28.10), then over the sparse side with the Rankin bound, and divide by $X N^2=N^3$. The result is $O(N^{-1+\nu_1+o(1)})$. The tails outside this box are negligible by the rapid Fourier decay of the differentiated test (take as many integrations by parts as necessary). As $\nu_1$ may be fixed arbitrarily small, the discarded terms are $O_{W,\eta}(N^{-1+\eta})$ for every fixed $\eta>0$.

In particular the actual compact reflected integral and its first derivative at $w=0$ are both $O_{W,\eta}(N^{-1+\eta})$ by the same argument. This is a statement about this integrated test and the actual dual product coefficients, not the original ratio values before full integration.

### 5.2 Exact residual second-derivative form at the dual arithmetic scale

The sole surviving second-order contribution is the mixed product of the first derivatives of the two multiplicative coefficients. It has coefficient $-2\Lambda_N^\star(|z_1|)\Lambda_N^\star(|z_2|)B_0(z_1/N^2,z_2/N^2)$; all derivatives falling on the Fourier weight or on just one of the two multiplicative factors have one sparse side and were removed. Thus
$$\boxed{\begin{aligned}
\frac{d^2}{dw^2}J_N^\vee(N,w)\bigg|_{w=0}
 =-\frac2{N^3}
  \sum_{z_1,z_2\in\mathbb Z\setminus\{0\}}
    \Lambda_N^\star(|z_1|)\Lambda_N^\star(|z_2|)
    B_0(z_1/N^2,z_2/N^2)
       \left[c_N(z_1+z_2)-\frac{c_N(z_1)c_N(z_2)}{\phi(N)}\right]
 +O_{W,\eta}(N^{-1+\eta}).
\end{aligned}}\tag{28.11}$$
This is a sharp structural reduction: each absolute index has the form $v p^a$ where every prime dividing $v$ divides $N$, and $p\nmid N$ is prime, $a\ge1$. Thus the remaining arithmetic consists of two external prime powers with smooth-to-$N$ multiplier factors, all at the dual scale $N^2$. The reduced congruence kernel acts on their **signed** integer arguments, and the Fourier weight couples their scaled values. The independent subtraction is kept exactly. No standalone Möbius correlation or inverse truncation is hidden in (28.11).

A rough reason the residual is nontrivial is already visible on a prime modulus $q=N$ with the unit multiplier $v=1$ and true primes. For unit arguments the centered kernel is
$$\frac{q}{q-1}\sum_{\chi\ne\chi_0\bmod q}
       \chi(-1)\chi(z_1)\overline{\chi(z_2)}.$$
A fixed-scale GRH weighted prime estimate at length $q^2$ gives character sums of size at most $q$ times fixed log powers; multiplying two and summing $O(q)$ characters gives $q^3$ times log powers. The normalization in (28.11) is exactly $q^3$, so this does not give the needed $o(1)$ automatically. The actual sign/parity cancellation of these weighted prime correlations, or another argument using their full coupling, remains necessary. Future refinements can remove large smooth multipliers or proper prime powers, but removing those is not an estimate for the residual true-prime pair block.

## 6. Interpretation and scope

Unlike the previous ray-wise decompositions, the grouping (28.7)–(28.9) combines **all** products of nonzero dual coordinates with the Möbius divisor coefficients and all unit-mask divisors before estimating them. Its exact centered kernel cancels both axes, which could not safely be treated by ordinary unsmoothed reciprocal series. This is a new arithmetic reduction of the actual reflected ratio family, complementary to the radial deletion results A25–27 rather than a sum of overlapping deletions. It applies to all moduli, not only prime moduli, thanks to the composite divisibility in §2.

The remaining correlation (28.11) concerns weighted signed primes at length about $N^2$, with high modulus a genuinely critical case. It is not an asymptotic for that correlation, not A16's inverse-parity weighted test, and not Goldbach. No claim of independent priority over the entire ratios literature is made.

## 7. Reproducibility

The accompanying finite exact JS checks the composite divisibility and residual modulus, the two Ramanujan divisor regroupings, and every axis cancellation including the origin, on finite ranges. These arithmetic identities do not certify the full analytic reflected expansion or any prime correlation in Lean.
