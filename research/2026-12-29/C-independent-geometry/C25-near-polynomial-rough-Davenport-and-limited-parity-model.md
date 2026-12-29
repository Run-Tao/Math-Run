# C25. A near-polynomial rough Möbius Fourier estimate and a limited genuine-prime-support parity countermodel

**Unconditional.** A positive almost-all-target signed estimate and a warning about what the single-marker BV identity in C24 can imply. This is the classical sieve parity obstruction applied to this moving-reflection testing problem; no priority claim. **The original primes and the reweighted primes are not the same sample.**

Let \(L=\log X,\ \ell=\log L,\ z_*=\exp(L/\ell^2)\), fix \(0<D<1,C>0\), and take arbitrary **center-independent**, possibly X-dependent coefficients \(|c_d|\le L^C\tau(d)^C,\ d\le X^D\). Let \(D_X(m)=\sum_{d\mid m}c_d\) and \(b(m)=1_{m\in J}\mu(m)1_{P^-(m)>z_*}D_X(m)\), on a fixed macroscopic interval \(J\subset[cX,C'X]\). Then for all fixed A
\[
 \sup_{\alpha\in\mathbb R}\left|\sum_m b(m)e(\alpha m)\right|\ll_A X L^{-A}. \tag{1}
\]
Constants may depend on the fixed parameters. They do not assume cancellation or signs in the coefficients. There is no assertion uniform in \(D\uparrow1\).

**Proof.** Discard nonsquarefree d and d with a prime factor \(\le z_*\): their original contribution is zero. Replace roughness by the alternating divisor sum with at most \(m_0\) distinct primes \(\le z_*\), \(m_0\asymp C_A\ell\). Its termwise error is bounded by the unsigned degree-\(m_0+1\) sum (Bonferroni). Since \(\sum_{d\mid m}|c_d|\le L^C\tau(m)^{C+1}\), the total absolute cost is
\[
 \ll X L^{O_C(1)}
 \frac{(2^{O_C(1)}\sum_{p\le z_*}1/p)^{m_0+1}}{(m_0+1)!}
 \ll_A X L^{-A}.
\]
Here \(\sum_{v\mid m,m\le C'X}\tau(m)^B\ll (X/v)\tau(v)^B L^{O_B(1)}\) for \(v\le C'X\) by the divisor moment bound; larger v contribute nothing. Each retained squarefree small-prime divisor v is coprime to d and \(v\le z_*^{m_0}=X^{o(1)}\). In \(m=dvn\), \(\mu(m)=\mu(dv)\mu(n)1_{(n,dv)=1}\).

For \(u\asymp X/(dv)\ge X^{1-D-o(1)}\), uniformly in \(\theta\) and \(K=dv\),
\[
 \sum_{n\le u,(n,K)=1}\mu(n)e(\theta n)\ll_A uL^{-A}. \tag{2}
\]
Indeed \(\mu(\cdot)1_{(\cdot,K)=1}=\mu * 1_{\{a:\ p\mid a\Rightarrow p\mid K\}}\) by Euler factors. In this convolution for \(a\le\sqrt u\) apply [Davenport's uniform bound for the linear Möbius sum](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM2006.2/ICM2006.2.ocr.pdf) at frequency \(a\theta\) and length \(u/a\), then use \(\sum_{a:\ p\mid a\Rightarrow p\mid K}1/a=K/\phi(K)\ll\ell\). For \(a>\sqrt u\) use the trivial bound \(u/a\). Rankin's inequality at \(1/\ell\) bounds the remaining reciprocal sum by \(u^{-1/(2\ell)}\prod_{p\mid K}(1-p^{-1+1/\ell})^{-1}\ll e^{-cL/\ell}\ell^{O(1)}\). Indeed \(K\le X^{O(1)}\); for \(p\le L^2\) use \(p^{1/\ell}\le e^2\) and Mertens, and for larger primes their number is \(O(L/\ell)\), each contributing \(O(L^{-2})\) to the product logarithm. This proves (2), also by subtraction on the interval \(J/(dv)\). Finally sum (2) at frequency \(dv\alpha\) with the **actual lengths** \(X/(dv)\): \(\sum_{d\le X^D}|c_d|/d\ll L^{O_C(1)}\), and \(\sum_v1/v\le\prod_{p\le z_*}(1+1/p)\ll L\). Increasing the saving in (2) gives (1); no factor \(\#\{v\}\) multiplies the error.

For a fixed macroscopic prime interval \(I\) and each \(M\asymp X\), let \(T_M=\sum_{p\in I,\ p\ {\rm prime}}(\log p)b(M-p)\). Parseval and (1) give \(\sum_M|T_M|^2\ll_A X^3 L^{-A}\), since \(\sum_{p\in I}\log^2 p\ll XL\). For all except \(O_{A,B}(X/L^A)\) even M one therefore has the **true signed** estimate \(|T_M|\le X/L^B\), for any fixed B. Tests may share an exceptional set for any prescribed finite list. This is not a single-exception-free result for a designated M. It does not apply to a weight chosen after observing that individual M.

**Countermodel.** On the genuine first-prime support multiply the ordinary \(\log p\) by
\[
  1+\mu(M-p)1_{P^-(M-p)>z_*}.
\]
This is a nonnegative multiplier in \(\{0,1,2\}\). Every odd squarefree complement with least factor \(>M^\gamma\) has zero reweighted mass at **every** M for each fixed \(\gamma>0\) once X is large. On the other hand for any of the above divisor tests, its unsigned sum changes by precisely \(T_M\), arbitrarily log-small for almost all centers. A bounded test at subpower precision changes on each individual M by at most the **unsigned** mass of the \(z_*\)-rough sample, \(O(M\mathfrak S(M)/\log z_*)\): the ordinary one-dimensional upper sieve on \(M-p\) with BV level \(M^{.49}\) suffices since \(\log z_*=o(L)\); nonunit true p must divide M and cost \(O(L)\) in log weight. This is \(o(M\mathfrak S(M)/L^s)\) for every fixed \(s<1\), so it cannot change the limiting bounded-observable law in C22. It does not imply uniform preservation of every rare shrinking marker event.

The comparison does not preserve the known original almost-all **odd polynomial-rough finite-rank laws** in C15 and does not claim this. Nor is it a model for full pointwise prime congruence estimates or arbitrary target-dependent/selective weights. Only explicit aggregates with a remaining exponent margin \(D<1\) are covered. Products of fixed r-mark and fixed short ramp in C24 fit the class when defined on the common dyadic scale X, whereas the second large prime q and conditional rank selection do not. This delineates the gap precisely, without asserting any failure of Goldbach.
