# F20. On each even target, positive true mass with **no dominant prime factor**

This gives a counterpart to the genuine large-factor/flat-center examples of F19, without claiming a nonzero central Möbius ramp. The proof is a direct first-moment dual argument on one genuine arithmetic sample.

**Concrete theorem.** Set $\theta=.45$, fix the prime-marker interval $N^{.0500}<r\le N^{.0501}$, and let $H=\log(.0501/.0500)$. There is $\gamma_0>0$ such that for **every fixed** $0<\gamma<\gamma_0$ and all sufficiently large even $N$ there are actual prime pairs of marks $(n,r)$ with $P=N-n$ squarefree, a unit modulo $N$, $r\mid P$, $P\ge N/\log^4 N$, and **every** prime factor $p$ of $P$ in
$$ N^\gamma<p\le N^{.45}. $$
Their total first-prime log weight $\sum_{(n,r)}\log n$ is at least $.017cX$, where $c=e^{-\gamma_E}$, $L=\log N$, $S=\mathfrak S(N)$ and $X=NS H/(\gamma L)$. In particular these include at least $.017c H\,NS/(20\gamma L^2)$ **distinct** first primes (at most 20 eligible marks per $P$). This is positive mass at an individual specified target, not an almost-all-even-$N$ or a model statement. As $\gamma$ can be chosen arbitrarily small *before* $N\to\infty$, dropping the lower cutoff entirely gives a lower count divided by $NS/L^2$ tending to infinity, but not a positive proportion of all primes $n<N$.

**General threshold.** For each fixed
$$ \frac{1}{8(e^{1/4}-1)}<\theta<\tfrac12 $$
and tolerance $\eta>0$, we may choose a sufficiently narrow fixed marker band $(a,a+w]$ with $a=1/2-\theta$ such that for all sufficiently small fixed $\gamma>0$
$$ \liminf_{\substack{N\to\infty\\2\mid N}}
\frac{\text{marked first-log mass with all factors in }(N^\gamma,N^\theta]}
 {cNS\log((a+w)/a)/(\gamma L)}
\ \ge\ 1-4\log\left(1+\frac{1}{8\theta}\right)-\eta .\tag{1}$$
The threshold is about $.4401014580$, and all claims here use cap 4, not the separate D15 improvement. The cutoffs and order of limits matter. No literature priority is asserted for smooth shifted primes: for comparison, [Baker and Harman](https://matwbn.icm.edu.pl/ksiazki/aa/aa83/aa8342.pdf) study a **fixed** shift. Here $P=N-n$ has varying shift $N$ and there is simultaneous fixed polynomial roughness and a prescribed polynomial marker.

## 1. Small-factor log mass on exactly the same sample

Let $\mathcal A$ be the sum over the squarefree, unit, $\gamma$-rough marked $(n,r)$ as above, without imposing the upper smoothness condition; remove $P<N/L^4$. Denote its log mass by $A$. The following are applications of the two genuine ordered-marker BV linear sieves [F16 §1](F16-pointwise-two-macroscopic-rough-prime-markers.md), now taking the **lower** sieve for the second marker as well. Given $\rho>0$ choose a fixed large $s$ with $f(s)\ge1-\rho$, $F(s)\le1+\rho$. Given $w,\zeta>0$ small put $b=a+w$, $t=1/2-b-\zeta=\theta-w-\zeta$. Take $0<\gamma$ sufficiently small that $\gamma<a$, $s\gamma<\zeta/2$. Then
$$ (1-\rho-o(1))cX\le A\le (1+\rho+o(1))cX. \tag{2}$$
For each marked pair write $v_p=\log p/L$. Let $M$ be the first-log-weighted sum of
$$ v_r+\sum_{\substack{p\mid P,\ p\ne r\\ \gamma<v_p\le t}}v_p .$$
The first term is at least $a$ per sample. Sieve prime $n$ in the progression given by $rp$ at level $N^{s\gamma}$, with nonnegative mark $v_p$. The total progression modulus is at most $N^{b+t+s\gamma}\le N^{1/2-\zeta/2}$, ordinary BV territory. As in F16, the two large primes cannot divide the smooth sieve divisor; the modulus has at most two assignments of the distinguished primes. Mertens gives weighted reciprocal sum $t-\gamma+o(1)$; the diagonal $p=r$ is excluded, with negligible main effect, and is never counted twice. Summing the lower-sieve inequalities and again deleting squareful/endpoints changes the result by $o(X)$ (per marked pair the *sum* of logarithmic weights is at most $1$). Thus
$$ M\ge (1-\rho-o(1))(a+t-\gamma)cX. \tag{3}$$
No presumption about the large prime factors has entered. By logarithmic conservation, $\sum_{p\mid P}v_p=\log P/L\le1$. Since $r<t<\theta$, the mass $U$ of *all* factors $v_p>\theta$, each with weight $v_p$, satisfies
$$ U\le A-M \le \big[(1+\rho)-(1-\rho)(a+t-\gamma)+o(1)\big]cX . \tag{4}$$
In (2)–(4) all terms are for the same genuine marked $\mathcal A$. In particular the limiting upper in (4) approaches $1/2$ as the fixed slacks $w,\zeta,\rho,\gamma$ are made small in the indicated order.

## 2. A sharp elementary majorant for the number of large factors

Set $d=\theta+1/8$. Pointwise on $\mathcal A$,
$$ \#\{p\mid P:v_p>\theta\}
\ \le\ \frac1d\sum_{v_p>\theta}v_p
    + \sum_{\theta<v_p<d}v_p\left(\frac1{v_p}-\frac1d\right). \tag{5}$$
For $\theta<v_p\le d$ this simply counts $1$, and for $v_p>d$ the charge is $v_p/d\ge1$. This is why **no** estimate of the angular density at a large semiprime endpoint atom is needed. Even two primes exceeding $\theta<1/2$ cause no problem; we upper-bound their number, not the indicator of a unique largest prime.

For the compact middle interval in (5), F16 §2's actual rectangular cap 4 and the nonempty rough-cofactor density give, for any fixed nonnegative piecewise continuous $\psi$ supported in $[\theta,d]$,
$$
\frac1{cX}\sum_{\mathcal A}\log n\sum_{\theta<v_p<d}v_p\psi(v_p)
\ \le\ (4+o_\gamma(1)+o_N(1))\int_\theta^d\psi(v)\,dv. \tag{6}$$
Indeed after marking $r,p$ the angular density is $(dx/x)\,dv\,\omega((1-x-v)/\gamma)/\gamma$. On this full interval $1-x-v\ge3/8-w>0$, so the empty-cofactor atom cannot occur; the factor $\omega/c$ tends uniformly to 1 as $\gamma\downarrow0$ by F16's factorial-tail bound. Integrate over $x$ to get $H$. For **fixed** $\gamma$ the ranks have a finite upper bound, so the known fixed-rank cap can be summed before taking $N\to\infty$; this does not claim uniform simultaneous $N$-asymptotics over vanishing $\gamma(N)$. Changes between $\log_N$ and $\log_P$ cost $o_N(1)$ on the retained radial support by compact boundary upper boxes. The density cap is only needed on $[\theta,d]$.

Take $\psi(v)=1/v-1/d$ there. The total marked count of all factors above $\theta$ in units of $cX$ is at most
$$ \frac{1/2+o_{\rm slacks}(1)}{d}
     +(4+o_{\rm slacks}(1))\left[\log(d/\theta)-\frac{d-\theta}{d}\right]+o_N(1)
 =4\log(d/\theta)+o_{\rm slacks}(1)+o_N(1).$$
Here $4(d-\theta)=1/2$. Every sample that is *not* $\theta$-smooth contributes at least one to this count. Subtraction from (2) establishes (1), and the strict threshold follows by solving $4\log(1+1/(8\theta))<1$. Equivalently, given the half-unit logarithmic budget and cap 4, the most efficient way to pay one per large factor is to fill the lowest available exponents, not to place mass in a far-away atom.

## 3. Fully specified constants at $\theta=.45$

Use $a=.0500$, $b=.0501$, $t=.4497$ (so $\zeta=.0002$), $\rho=.0001$, $d=.575$. Choose $s$ as above and any sufficiently small fixed $\gamma<10^{-5}$ with $s\gamma<.0001$, and make the coefficient in (6) at most $4.001+o_N(1)$. Such choices are possible independently of $N$ by the stated classical sieve limits and Buchstab bound. Equations (2)–(4) give $A/(cX)\ge .9999-o(1)$ and $U/(cX)<.5006+o(1)$. Thus the surviving smooth marked mass divided by $cX$ is at least
$$ .9999-\frac{.5006}{.575}
 -4.001\left(\log(23/18)-\frac{.125}{.575}\right)-o(1)>.017$$
eventually. The [proof certificate](verify-f20-smooth-mass.mjs) uses rational upper bounds for $\log(23/18)$; the directed lower before $o(1)$ exceeds $.0183389584387941$.

**What this does not prove.** No present claim of a particular rank, parity, nonzero ramp, balanced four-factor representation, or binary Goldbach representation. In fact this sample cannot be prime or semiprime when $P\ge N/L^4$ and $\theta<1/2$. It genuinely rules out a dominant factor and leaves room for central cancellation *or* a nonzero central profile. For example, three factors near equal exponents have zero central ramp at odd rank; appending tiny factors can also create an identically flat central interval. Occupancy of the smooth set is a genuine arithmetic constraint, not a sign theorem.