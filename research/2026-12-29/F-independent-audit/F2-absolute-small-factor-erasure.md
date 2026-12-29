# F2. Absolute removal of the small-prime sector from the *positive* B29 budget

**Distinction being audited.** B29 (8), (9) separate the positive part of the centered ramp from favorable negative terms. B34 §1 and its parity calculation prove smallness of the **signed total** on a nonrough sector; that alone cannot remove positive parts or descendants obtained by an arbitrary further selection. For instance two masses \(+1,-1\) cancel in total but their positive part has mass one. This is **not an error in B34**. Here a two-smallest-factor argument gives an absolute-value bound on that actual sector, for the **same original bands**. No upper bound on the number of prime factors of \(P\) is imposed.

## Theorem

Let \(N\) be even, \(L=\log N,\ \ell=\log L\), \(P=N-n\), and let \(U\) denote the unit, unmarked set in B28/B29. The only band hypothesis used below is precisely B28 (1): the unmarked set is covered by \(L^{o(1)}\) choices of a forbidden prime set \(\Pi\), such that \(P\) is coprime to \(\Pi\), all its primes are at most \(\exp(L^\vartheta)\), \(\vartheta<1\) fixed, and
\(\prod_{r\mid\Pi}(1-1/r)\ll L^{-\delta}\) uniformly, for the **original** fixed \(\delta>0\). Constants may depend on fixed band parameters. No increase to \(\delta\), or change to \(\vartheta,\kappa\), is needed.

For fixed \(0<\sigma<\min(\delta,1)\), set \(y=\exp(L^\sigma)\) and
\[
R(P)=\sum_{d\mid P}\mu(d)\big(\tfrac12\log P-\log d\big)_+,\qquad
\eta_*=\min\{\delta-\sigma,(1-\sigma)/2\}>0 .
\]
Then on the entire true unmarked squarefree small-factor sector,
\[
\boxed{\quad
 \sum_{\substack{n<N,\ P\in U,\ \mu^2(P)=1\\P>1,\ P^-(P)\le y}}
       \Lambda(n)\,|R(P)|
 \ll N L^{-\eta_*+o(1)} .\quad}\tag{F2.1}
\]
In particular this holds on *any further chosen subset*, on either sign separately, and after multiplying by any weight of modulus at most one. The absolute estimate is **unconditional**; the implication for the actual Goldbach reduction (B29) inherits **its** GRH and other dependencies. In that reduction one may replace the positive high-even budget \(\mathcal V\) by its restriction to \(P^-(P)>y\) with error \(O(NL^{-\eta_*+o(1)})\); one may do the same for \(\mathcal Q_{\rm mid}\). No claim is made that the unbounded remaining positive budget is below the Goldbach threshold.

### Endpoints

The restriction to \(n,P\ge N/L^{C}\) may be imposed first with arbitrarily large fixed \(C\). On the omitted ends, \(|R|\le L\tau(P),\Lambda(n)\le L\); Cauchy and \(\sum_{m\le N}\tau(m)^2\ll NL^3\) bound their total by \(O(N L^{7/2-C/2})\). Nonprime prime-power \(n\) give \(N^{1/2+o(1)}\) using the divisor bound and \(\Lambda\le L\). In the central region \(P\) with \(P^-(P)\le y\) is composite for large \(N\), since \(y=N^{o(1)}\). Thus write \(p<q\) for its **two smallest** prime factors; they exist and are distinct by squarefreeness. It is essential that they are the smallest; selecting an arbitrary pair does not make the residual factors \(q\)-rough.

## 1. A uniform elementary sieve estimate

We record precisely the estimates used and their dependence on exclusions. In the following, a value being \(\mathcal D\)-free means it is not divisible by any prime in \(\mathcal D\). Write \(E(\mathcal D)=\prod_{r\in\mathcal D}(1-1/r)\). Assume \(\max\mathcal D=\exp(O(L^\xi))\) for some fixed \(\xi<1\). Bounds are uniform in these possibly varying prime sets.

* If \(D=N^{1/2+o(1)}\), the count of \(\mathcal D\)-free \(d\in[D,2D]\) is \(\ll D E(\mathcal D)\). Thus a union of \(H\) dyads in such a range has harmonic mass \(O(H E(\mathcal D))\).
* If \(A\) is a positive integer coprime to \(N\), \(A\le N^{1/2+o(1)}\), \(J=N/A\) (also allowed \(J\) as large as \(N\)), then
\[
 \sum_{\substack{h\le J,\ h\ \mathcal D\text{-free}\\N-Ah\text{ central prime}}}
       \log(N-Ah)
 \ll \frac{N}{A}\,(1+\ell)^{O(1)} E(\mathcal D). \tag{F2.2}
\]
The harmless powers of \(1+\ell\), not generic \(N^{o(1)}\), matter.

For completeness take the sieve on \(h\le J\) of level \(z=J^{1/100}\), primes up to \(t=J^{1/800}\). Then \(\mathcal D\subset[2,t]\) for all sufficiently large \(N\), uniformly, as \(J\ge N^{.49}\) eventually. Ignore all primes dividing \(2AN\), losing at most a factor \(\ll(1+\ell)^{O(1)}\) in the *product* estimates since \(2AN\le N^{O(1)}\) and \(u/\varphi(u)\ll1+\ell\) there. For every remaining prime \(r\le t\) bar \(h=NA^{-1}\pmod r\), since the target prime exceeds \(t\); for \(r\in\mathcal D\) also bar \(h=0\bmod r\). These are distinct and give at most two classes. The product is at most \(\ll (1+\ell)^2 E(\mathcal D)/\log t\): use \((1-2/r)/(1-1/r)=1-1/(r-1)\le1-1/r\), \(\prod_{r\le t}(1-1/r)\ll1/\log t\), and restore omitted primes twice. The constants are uniform even when \(p\in\mathcal D\) divides \(A\). There is no assumption that \(A\) is coprime to \(\mathcal D\). For the first assertion sieve only the class 0 at each \(r\in\mathcal D\).

Here is a short justification of the elementary upper-sieve strength needed: for local dimensions \(\nu(r)\le2,\ \nu(r)<r\), set \(g(r)=\nu(r)/(r-\nu(r))\) and \(G(z)=\sum_{d\le z}^{\rm sf}g(d)\) supported on included primes. Normalizing the full Euler product makes the mean of \(\log d\) at most \(2\sum_{r\le t}\log r/r\le2\log t+O(1)\), so \(G(z)\ge\frac12\prod(1+g(r))\). Selberg's square weights supported up to \(z\) have \(\lambda_1=1,\ |\lambda_d|\ll(\log z)^2\) and main form \(1/G(z)\); the explicit diagonalization is [B28 (2), lines 24–46](../28-double-sieve-and-two-primes/B28/B28-double-sieve-ramp-and-two-primes-zh.md). Exact interval counts have CRT error at most \(\nu([d,e])\le\tau(d)\tau(e)\), giving total \(\ll z^2(\log z)^{O(1)}\), negligible against \(J/(\log t)^2\) (the product is bounded below by a constant times \(1/\log^2 t\)). Multiply by \(\log(N-Ah)\le L\) and note \(\log t\asymp L\). Applying the identical one-class argument at \(D\) yields the dyadic bound. All polynomial savings above are used just to absorb polylogarithms; no subpower counting loss is hidden in (F2.2).

## 2. Small-to-intermediate second prime: two local differences and two automatic exclusions

Put \(\beta=(3+\sigma)/4<1,\ z_0=\exp(L^\beta)\). First consider \(q\le z_0\). On each fixed forbidden-band configuration, split \(q\) into log-dyadic bins \(B\le\log q<2B\), with \(B=1,2,4,\ldots\); the bottom constant range can be added separately. There are \(O(1+\ell)\) bins, and \(B\le L^\beta\). Define
\[
 \mathcal D=\{r:r\mid\Pi\}\cup\{r:r<\exp(B)\text{ prime}\},\qquad
 E(\mathcal D)\ll \min\{L^{-\delta},(1+B)^{-1}\}.
\]
This follows by bounding the union product by each of its two constituent products, **not** by multiplying dependent savings. For \(P=pq m\) the integer \(m\) and every one of its divisors are \(\mathcal D\)-free: its prime factors are \(>q\) and \(P\) avoids \(\Pi\).

For \(a=\log p,\ b=\log q,\ x=\frac12\log P-\log d\), grouping on \(1,p,q,pq\) gives exactly
\[
R(P)=\sum_{d\mid m}\mu(d)\,K_{a,b}(x),\quad
K_{a,b}(x)=x_+-(x-a)_+-(x-b)_++(x-a-b)_+ .
\]
For \(0<a\le b\), this tent is respectively \(0,x,a,a+b-x,0\) on the intervals separated by \(0,a,b,a+b\). Thus \(0\le K_{a,b}\le \log p\), vanishing unless \(0<x<a+b\). Consequently when a term contributes,
\[
 \frac{\sqrt N\,L^{-C/2}}{pq}\le d\le\sqrt N,
 \quad\#\{\text{dyadic intervals needed}\}\ll1+B+\ell
\]
because \(\log(pq)\le2\log q\). Moreover \(d=N^{1/2+o(1)},\ A=pqd=N^{1/2+o(1)}\), uniformly since \(p,q\le\exp(O(L^\beta))\). These subpower statements only ensure both sieve lengths exceed a fixed power; they are **not** losses in the final estimate.

Write \(m=dh\). Bound \(|R(P)|\) by the sum of unsigned tents; after dropping the other factorization restrictions as an upper bound, retain \(d,h\) being \(\mathcal D\)-free, \(A=pqd\) coprime to \(N\), and actual primality of \(n=N-pqdh\). For fixed \(p,q,d\), (F2.2) bounds the weighted \(h\)-sum by \(\ll N(1+\ell)^{O(1)}E(\mathcal D)/(pqd)\). Summing over \(d\) by the first sieve bound gives a **second** \(E(\mathcal D)\) factor: these are bounds on two separate sequential sums, not an independence assertion. Mertens gives
\[
 \sum_{p\le y}\frac{\log p}{p}\ll L^\sigma,\qquad
 \sum_{B\le\log q<2B}\frac1q\ll1
\]
uniformly including the bottom bin. Extending the two prime sums independently only increases the upper bound **after** we used \(p<q\) to choose the common window. The total per bin and forbidden-set configuration is therefore
\[
 N (1+\ell)^{O(1)} L^\sigma(1+B+\ell)
    \min\{L^{-2\delta},(1+B)^{-2}\}\ll
 N (1+\ell)^{O(1)} L^{\sigma-\delta}.
\]
For \(B\le L^\delta\) use the first bound; for \(B>L^\delta\) use the second. The number of bins and band configurations together is \(L^{o(1)}\). This proves the required estimate in the first branch. It does not require \(\delta>1/4\) or any new bands.

## 3. Large second prime: a rough hyperbola

If \(q>z_0\), let \(m=P/p\). Then \(m\) is \(z_0\)-rough. Pairing divisors on \(1,p\) alone bounds \(|R(P)|\le(\log p)\tau(m)\), since \(0\le x_+-(x-\log p)_+\le\log p\). The hyperbola inequality
\(\tau(m)\le2\sum_{d\mid m,d\le\sqrt m}1\)
allows \(m=dh\) with \(d\le\sqrt{N/p}\), \(d,h\) both \(z_0\)-rough. This time the banned bands and the unmarked restriction can both be discarded. For \(A=pd\le\sqrt{Np}\le N^{1/2+o(1)}\), apply (F2.2) with \(\mathcal D=\{r\le z_0\}\); it gives the actual weighted \(h\)-sum at most \(N(1+\ell)^{O(1)}/(pd\log z_0)\). No prime distribution theorem in a progression with modulus \(pd\) is needed.
The harmonic mass of all possible \(d\) is bounded by
\[
 \sum_{\substack{d\le\sqrt N\\P^-(d)>z_0}}\frac1d
 \le\prod_{z_0<r\le\sqrt N}(1-1/r)^{-1}
 \ll L/(\log z_0)
\]
(including \(d=1\)). After \(\sum_{p\le y}\log p/p\ll L^\sigma\) the bound is \(N L^{1+\sigma-2\beta+o(1)}=N L^{-(1-\sigma)/2+o(1)}\). This proves (F2.1), including arbitrarily many factors in \(m\).

## What remains and reproducibility

B28's original \(1/4\) band ceiling and any legal positive \(\delta\) giving its (1) can be kept. The restricted positive budget may only retain unmarked \(y\)-rough semiprimes and unmarked \(y\)-rough \(P\) of even order at least six with \(R(P)>0\). It remains unknown whether their sum is \(\le (1-\varepsilon)N\mathfrak S(N)\) for any fixed \(\varepsilon>0\); the theorem is not a power-of-\(N\) rough cutoff. On the removed set (F2.1) also bounds the total favorable mass, but removal alone supplies no positive main term.

`verify-F2.mjs` checks the actual squarefree integer geometry with **exact ratios of integers** (including positivity, height, support, and signed divisor regrouping): if \(d^2<P\), \(2(\tfrac12\log P-\log d)_+=\log(P/d^2)\). It also counts the two-way local sieve obstructions modulo primes directly. `AuditF2.lean` proves the piecewise formula, height and support for arbitrary scaled **integer coordinates**; the proof on real coordinates is the piecewise argument above, not claimed to have been formalized. Finite tests and the actual Lean compilation do not certify an asymptotic sieve bound. See `verification-F2.json`.
