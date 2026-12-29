# A18: An unconditional coefficient-energy obstruction to ordinary short mollification

**Status:** standalone theorem for prime moduli and odd characters, with a direct application to the A16–17 proof bottleneck. Unlike the A17 reciprocal estimate, the principal result here is unconditional. It does not show that the actual near-line ratios hypothesis fails, and it does not prove Goldbach. Novelty relative to all prior mollifier literature is not asserted. The accompanying finite tests check algebraic identities only.

## 1. General projection inequality

Let $q\to\infty$ through odd primes, $L=\log q$, $\sigma=1/2+1/L$. Fix
$$0<a<b<1,\qquad 0<\varepsilon<1,\qquad 0<\delta<(1-b)/2.$$
Let $c_{q,d}$ be complex coefficients, **independent of $\chi$ and $t$**, with $|c_{q,d}|\le q^{K_0}$ for a fixed $K_0\ge0$. (We allow arbitrary $q$-dependent choices.) Put
$$P_\chi(s)=\sum_{d\le q^a}c_{q,d}\chi(d)d^{-s},\qquad
A_q(n)=\sum_{\substack{d\mid n\\d\le q^a}}c_{q,d},\qquad
B_q(n)=A_q(n)-1_{n=1}.$$
Average uniformly over the $(q-1)/2$ odd characters mod $q$, denoted $\mathbb E_-$. All are primitive and nonprincipal.

Take $H=H(q)\to\infty$, even arbitrarily slowly; more generally $H$ may be a sufficiently large fixed constant depending on $a,b,\delta,\varepsilon,K_0$. Then
$$\boxed{
 \frac1{2H}\int_{-H}^{H}\mathbb E_-
 \left|L(\sigma+it,\chi)P_\chi(\sigma+it)-1\right|^2dt
 \ \ge\ (1-\varepsilon)\sum_{j\le q^b}|B_q(j)|^2j^{-2\sigma}-o(1).
} \tag{18.1}$$
The error is uniform over the stated coefficients. In particular our double-logarithmic height regime $H=C\log\log q$ qualifies for every fixed $C>0$. This lower bound is for the ordinary time average, not a distribution concentrated around special selected times.

### 1.1 Flat-top smoothing with exact log-frequency support

We strengthen A17's sinc-power window by convolution. Define
$$
\alpha=\frac2{\varepsilon H},\qquad m=\lfloor\delta L\varepsilon H/8\rfloor,\qquad
 w_0(t)=c_0\left(\frac{\sin(\alpha t)}{\alpha t}\right)^{2m},
 \quad \int_{\mathbb R}w_0=1.
$$
The normalization and Fourier support argument from A17 gives
$$c_0\ll \sqrt{L/(\varepsilon H)},\qquad
\widehat w_0(\xi)=\int e^{i\xi t}w_0(t)\,dt=0\quad(|\xi|>\delta L).$$
Let $R=(1-\varepsilon)H$ and
$$ w(t)=\frac1{2R}\int_{-R}^{R} w_0(t-u)\,du.$$
Then $w$ is nonnegative, even, and normalized on $\mathbb R$; $\widehat w=\widehat w_0\sin(R\xi)/(R\xi)$, so $\widehat w(0)=1$ and the original bandwidth remains. Directly,
$$\max_{t\in\mathbb R}w(t)\le\frac1{2R}.\tag{18.2}$$
The convolution defines an entire function by compact integration of the entire sinc power. On any fixed horizontal strip, it retains decay of polynomial order $2m$ as $|\Re t|\to\infty$ for each fixed $q,H$. For $|t|\ge H$ and each $|u|\le R$, $|t-u|\ge |t|-R\ge\varepsilon|t|$, so $\alpha|t-u|\ge2|t|/H$. Thus
$$w(t)\le c_0\,2^{-2m}(H/|t|)^{2m}\qquad(|t|\ge H).\tag{18.3}$$
This proves all properties without applying a nonholomorphic compact time cutoff to an analytic integrand.

### 1.2 Exact coefficient pairing without GRH

Set
$$D_\chi(s)=L(s,\chi)P_\chi(s)-1.$$
For $\Re s>1$ its absolutely convergent Dirichlet expansion is $\sum_n B_q(n)\chi(n)n^{-s}$, including $n=1$. For all $\Re s>0$ the series for the nonprincipal $L(s,\chi)$ converges by bounded periodic character partial sums, and Abel summation gives analyticity and
$$ |L(s,\chi)|\le\frac{q|s|}{\Re s}. \tag{18.4}$$
In fact $\left|\sum_{n\le x}\chi(n)\right|\le q$ by cancellation on complete periods, and $L(s,\chi)=s\int_1^\infty(\sum_{n\le x}\chi(n))x^{-s-1}dx$. This means no GRH or zero-correlation estimate is needed for the following contour shift.

For each $j\le q^b$, with $\Psi(s)=w(-i(s-\sigma))$ entire,
$$
\int_{\mathbb R}w(t)D_\chi(\sigma+it)j^{it}dt
=\frac{j^{-\sigma}}i\int_{(\sigma)}j^sD_\chi(s)\Psi(s)ds.
$$
Shift to $\Re s=2$ without poles; (18.4), the finite polynomial and the strip decay justify the shift. For large $q$ the decay order $2m$ is ample. Expand the Dirichlet series absolutely there, interchange integrals, then move each entire $(j/n)^s\Psi(s)$ back to $\Re s=\sigma$ as in A17. We obtain the **exact** identity
$$
\int w(t)D_\chi(\sigma+it)j^{it}dt
=\sum_{n\ge1}B_q(n)\chi(n)n^{-\sigma}\widehat w(\log(j/n)).
\tag{18.5}$$
Every term has $n\le j e^{\delta L}\le q^{b+\delta}<q/2$ eventually. Orthogonality on odd characters is
$$ \mathbb E_-\chi(n)\overline{\chi(j)}
 =1_{n\equiv j\bmod q}-1_{n\equiv-j\bmod q}$$
on units. For the above $n,j$ the second congruence is impossible, and the first holds exactly at $n=j$. Multiplying (18.5) by $j^{-\sigma}\overline{\chi(j)}$ and averaging,
$$\int_{\mathbb R}w\,\mathbb E_- D_\chi(\sigma+it)
                  \overline{\chi(j)j^{-\sigma-it}}\,dt
 =B_q(j)j^{-2\sigma}.\tag{18.6}$$
This is why the independence of $c_{q,d}$ from $\chi$ matters. It is not legitimate for arbitrary character-specific coefficients. (A17's distinct unweighted reciprocal obstruction did allow character-specific coefficients.)

### 1.3 Test projection; full line to ordinary time interval

Let
$$Q_\chi(t)=\sum_{j\le q^b} B_q(j)\chi(j)j^{-\sigma-it},\qquad
E_q=\sum_{j\le q^b}|B_q(j)|^2j^{-2\sigma}.$$
Equation (18.6) gives $\int w\mathbb E_- D\overline Q=E_q$. The same odd-character orthogonality shows that the short basis functions in $Q$ are mutually orthogonal on the joint measure $w(t)dt\,\mathbb E_-$, hence $\int w\mathbb E_-|Q|^2=E_q$ as well.

For uniform tail control, $|B_q(j)|\le q^{K_0}j+1$ and thus $|Q_\chi(t)|\ll q^{K_0+3b/2}+q^{b/2}$ for real $t$. From (18.4), $|D_\chi(\sigma+it)|\ll q^{K_0+1+a/2}(1+|t|)+1$. On $|t|\ge H$, the contribution to either $D\overline Q$ or $|Q|^2$ is bounded by
$$O\left(c_0 H q^{K_1}(1+H)\,2^{-2m}\int_1^\infty y^{-2m+1}dy\right)=o(1)$$
for a constant $K_1$ depending only on $a,b,K_0$. Indeed $2m\log2=(\delta\varepsilon \log2/4+o(1))LH$ beats every fixed multiple of $L$ as $H\to\infty$, and beats the at-most logarithmic additional height factors. For fixed sufficiently large $H$ the same conclusion holds by choosing its constant to make the coefficient of $L$ larger than $K_1+2$. These estimates also justify the full-line integrals. They make no smallness assumption on the $B_q(j)$.

Since $|D-Q|^2\ge0$, on the restricted measure
$$
\int_{-H}^{H}w\mathbb E_-|D|^2dt
\ge 2\Re\int_{-H}^H w\mathbb E_-D\overline Q\,dt
       -\int_{-H}^H w\mathbb E_-|Q|^2dt
=E_q-o(1).
$$
No division by a potentially vanishing test norm is needed. Applying (18.2) proves (18.1).

**Optional other parity averages.** For all primitive characters or for even nonprincipal characters the short-index diagonal remains 1, but off-diagonals are respectively $-1/(q-2)$ or $-2/(q-3)$. Thus these projectors also give (18.1) when $\max|c_{q,d}|\le q^{o(1)}$: the classical divisor bound $\tau(n)=n^{o(1)}$ makes $|B_q(n)|\le q^{o(1)}$ on $n\le q^{b+\delta}$, and the pairing error is $O(q^{b+\delta/2-1+o(1)})$, the norm error $O(q^{b-1+o(1)})$. Here $q^{o(1)}$ is assumed as a uniform coefficient bound. For arbitrary polynomially bounded coefficients this extension is not justified and the main claim remains odd characters only.

## 2. A positive obstruction for every fixed short length

Call an integer $n>1$ **$q^a$-rough** if each prime divisor of $n$ exceeds $q^a$. Then its sole divisor at most $q^a$ is 1, so $B_q(n)=c_{q,1}$. Also $B_q(1)=c_{q,1}-1$.

Define
$$ S_{q,a,b}=\sum_{\substack{1<n\le q^b\\p\mid n\Rightarrow p>q^a}}
              n^{-1-2/L}.$$
The projection energy in (18.1) therefore obeys
$$
E_q\ \ge\ |c_{q,1}-1|^2+S_{q,a,b}|c_{q,1}|^2
 \ \ge\ \frac{S_{q,a,b}}{1+S_{q,a,b}},\tag{18.7}
$$
as follows by completing the square in a complex variable. Optimizing all other mollifier coefficients, or choosing $c_{q,1}$ differently at each $q$, cannot escape the lower bound.

The prime terms alone give a positive limiting contribution
$$
\sum_{q^a<p\le q^b}p^{-1-2/L}\ \longrightarrow\
\int_a^b\frac{e^{-2u}}u\,du>0. \tag{18.8}
$$
This follows from the ordinary prime number theorem and partial summation (the PNT relative error tends uniformly to zero for $x\ge q^a$). In fact the entire rough contribution has the finite explicit limit
$$
\mathcal S(a,b)=
 \sum_{k=1}^{\lfloor b/a\rfloor}\frac1{k!}
 \int_{\substack{u_i>a\\u_1+\cdots+u_k\le b}}
           \frac{e^{-2(u_1+\cdots+u_k)}}{u_1\cdots u_k}\,du_1\cdots du_k.
\tag{18.9}$$
Proof: on $[a,b]$, the positive measures
$\sum_{q^a<p\le q^b}p^{-1-2/L}\delta_{\log p/L}$ converge weakly to $e^{-2u}du/u$ by (18.8) on subintervals. There are at most $\lfloor b/a\rfloor$ prime factors of a rough integer counted with multiplicity. For each fixed $k$, the $k$-fold product measures converge weakly, and the simplex boundary $\sum u_i=b$ and the faces $u_i=a$ have measure zero for the limiting density. Repeated primes contribute $o(1)$: they are bounded by a constant times $\sum_{p>q^a}p^{-2}$ times bounded powers of the total mass of the prime measure. Products of distinct primes have exactly $k!$ orderings; hence the stated limit. The formula includes potentially empty simplices without ambiguity.

Combining gives the obstruction
$$
\boxed{\liminf_{q\to\infty}\frac1{2H}\int_{-H}^H\mathbb E_-
 \left|L(\sigma+it,\chi)P_\chi(\sigma+it)-1\right|^2dt
\ge (1-\varepsilon)\frac{\mathcal S(a,b)}{1+\mathcal S(a,b)}>0.}\tag{18.10}
$$
For any fixed $a<1$, choose any $a<b<1$. One may take $b$ as close to 1 and $\varepsilon$ as small as desired before the limit, with their attendant constants. For $H\to\infty$, each such fixed pair gives (18.10); the supremum yields $\mathcal S(a,1)/(1+\mathcal S(a,1))$ by monotone convergence. This does **not** give a uniform positive constant if $a=a(q)\to1$.

A convenient unconditional explicit bound in the AFE short-diagonal length regime $a\le1/2$ is obtained from $b=3/4$, $\varepsilon=1/4$. Since $\mathcal S(a,b)\ge e^{-3/2}\log(3/2)>1/15$, equation (18.10) gives a strict lower bound exceeding $3/64$. For elementary certificates, $\log(3/2)>1/3$ by integrating $1/x$ on $[1,3/2]$; $e<8/3+5/96=261/96<11/4$ by summing its Taylor series and bounding the tail geometrically, and $(11/4)^3<25$ gives $e^{3/2}<5$. No estimate on actual individual L-values is used to certify this constant.

## 3. A17 strengthening: ordinary-height reciprocal mean square

Use the convolution window of §1.1 in the A17 proof instead of its original single sinc-power window. The only properties used there were normalized nonnegative weight, exact bandwidth, entire strip decay, and tail estimates. Equations (18.2)–(18.3) supply them. To dominate A17's GRH reciprocal growth $(2q(2+|t|))^{C_0\log L}$, choose $H=C\log L$ with a sufficiently large fixed $C$ depending on $\delta,\varepsilon,C_0$ (in particular this need not equal 100). Then $2m\log2=(\delta\varepsilon C\log2/4+o(1))L\log L$, enough to dominate the growth when $C$ is large. The original A17 result also holds here for coefficients depending on $\chi$ but not $t$, and the averages over all primitive or all odd characters.

Therefore, with A17's fixed $0<a<a'<b<1$, one obtains for the independent reciprocal substitution
$$
\boxed{
\frac1{2H}\int_{-H}^H\mathbb E_\bullet
 \left|\frac1{L(\sigma+it,\chi)}-M_\chi(t)\right|^2dt
\ \ge (1-\varepsilon)\frac3{\pi^2}(e^{-2a'}-e^{-2b})\log q-o(1).
}\tag{18.11}$$
This uses GRH, as did A17, and proves divergence of the **ordinary** mean square at order at least $\log q$, not just concentration against a narrow $q$-dependent weight. A17's archived original proof remains unchanged.

## 4. Meaning for the Goldbach ratio program

A17 ruled out short independent reciprocal replacement in a strong near-line mean-square. A18 shows that even the more natural strategy of multiplying a short mollifier by $L$ and proving $LP-1\to0$ in ordinary mean-square fails for every fixed sub-modulus polynomial length $q^a$, $a<1$, with common coefficients. The obstruction is arithmetic rather than a consequence of GRH: the omitted rough block duplicates the constant coefficient of the product into many distinct frequencies. Hence the arithmetic support of the mollifier cannot simply be divorced from the numerator AFE and treated with an arbitrarily good unweighted or ordinary relative replacement.

The scope is important. A16 needs a projected, signed, parity-split error for an actual two-ratio function. A positive lower bound on $\mathbb E_-|LP-1|^2$ does **not** give a lower bound on that signed projected error. It leaves open joint mollification with the second ratio, $t$-dependent approximation, longer polynomials involving genuine shifted congruences, and other mechanisms that exploit the Mellin weight or parity. Also, (18.10) is compatible with known mollification results having a nonzero asymptotic error. We do not assert priority over classical coefficient-sieve/mollifier lower-bound methods.

The precise remaining target is still the actual ratio estimate of A14–16, not another abstract equivalent formulation. A17–A18 show why a short diagonal-only procedure cannot establish it by first demanding strong isolated reciprocal accuracy.

## 5. Reproducibility

The accompanying JS code checks the rough coefficient identity with varied signed integer coefficients, odd character projectors, the complex completed-square identity with exact rational arithmetic, and elementary rational certificates for the explicit regime. These are finite identity checks and cannot certify the analytic/full asymptotic theorem or any claim about actual zeros. No Lean compiler run is claimed. A17's separately committed certificate was not modified.
