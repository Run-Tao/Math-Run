# C1. A dense graph of genuine prime pairs at nearby congruent centers (conditional)

Independent route C • 2026-12-29 • Research note, not a priority claim. The edges below count **actual primes**, not pseudoprime models. The sole analytic hypothesis is the generalized Riemann hypothesis for Dirichlet L-functions (including RH for zeta). This does **not** establish binary Goldbach at a prescribed integer.

## Statement

Fix \(0<\epsilon<1\), \(0<\eta<1/2\). Let \(N\) be a sufficiently large even integer and \(2\le W\le N^{1-\epsilon}\) any even integer (not necessarily squarefree). Write \(L=\log N\), \(\phi=\varphi(W)\),
\[
 A=\{a\bmod W:(a,W)=(N-a,W)=1\},\quad k=|A|,\quad S_W=Wk/\phi^2 .
\]
There is an absolute \(C\) such that we can take \(J=\lceil C L^2/(\eta S_W)\rceil\). Set \(h=JW,\ Y=2J,\ M_j=N+jW\) for \(1\le j\le Y\), and \(D=NW/\phi^2\). Define the weight of cell \((a,j)\) by
\[
 R_{aj}=\sum_{\substack{p+q=M_j,\ p,q\ {\rm prime}\\
 N/3\le p\le N/2,\ N/2\le q\le 2N/3\\p\equiv a\pmod W}}\log p\log q.
\]
Here \(q\equiv N-a\bmod W\) automatically. There exist absolute \(\lambda>0\) and \(\delta=\delta(\epsilon)>0\), which we may take at most \(1/2\), for which:

1. At least \((1-\eta)k\) rows \(a\) have at least \(\delta Y\) distinct columns with \(R_{aj}\ge\lambda D\). Call such cells rich. Each rich cell contains at least \(\lambda D/L^2\) ordered actual prime pairs.
2. At least \(\delta Y/4\) columns each have \(\ge\delta k/4\) rich rows. For every integer \(1\le t\le\delta Y/2\), some set of \(t\) columns has at least \((1-\eta)k(\delta/2)^t\) **common** rich rows. These are the same distinct residue labels for all these centers, not the same prime pairs.
3. In particular, when \(W\to\infty\), for \(t=\lfloor b_\epsilon\log W\rfloor\) with a sufficiently small constant \(b_\epsilon>0\), there are at least \(\sqrt W\) common rich rows. For bounded \(W\), use (1)–(2) as stated; no assertion of an unbounded number of distinct channels is intended.

For fixed \(\epsilon,\eta\), all assertions are uniform in the permitted modulus. In a rich column, summing over distinct labels gives \(\gg_\epsilon kD/L^2=\gg_\epsilon NS_W/L^2\) actual central representations. There is no guarantee about column \(j=0\).

## 1. Local splitting and scales

By CRT, with multiplicity of primes dividing \(W\) immaterial in the products,
\[
 k=W\prod_{p\mid(W,N)}(1-1/p)\prod_{p\mid W,\ p\nmid N}(1-2/p);
\quad
 S_W=\prod_{p\mid(W,N)}\frac p{p-1}
       \prod_{p\mid W,\ p\nmid N}\Big(1-\frac1{(p-1)^2}\Big).
\]
The factor 2 occurs only in the first product. Thus \(0<c_0\le S_W\le W/\phi\ll\log\log(3W)\) (absolute lower bound from the convergent odd prime product). Also \(k\gg W/(\log\log(3W))^2\); this uses the classical Euler product bound for \(W/\phi\). Consequently \(L\ll L^2/\log\log(3N)\ll_\eta J\ll_\eta L^2\), \(h=o_\epsilon(N)\) for fixed \(\eta\), and \(M_j\asymp N\). In particular shortening \(J\) by \(S_W\) does not force any of the later short averages into a small-sample regime.

## 2. A uniform conditional short-window second moment

For fixed \(0<c<C\) and \(1\le h\le cN\) let \(\theta_a(x,h)=\sum_{x<p\le x+h,\ p\equiv a\bmod W}\log p\). We use
\[
 \sum_{(a,W)=1}\int_{cN}^{CN}|\theta_a(x,h)-h/\phi|^2\,dx
 \ll_{c,C} Nh\log^2(2NW). \tag{1}
\]
The sum in (1) is a **sum**, not a mean, over reduced classes. Here and below changing the fixed macroscopic interval changes only absolute constants.

Proof. For a primitive character of conductor \(q\mid W\), use the standard von Mangoldt explicit formula and the classical unit-height zero bound \(O(\log(2q(2+|t|)))\) for ordinates in \([t,t+1]\), with multiplicities. The pole at 1 contributes \(h\) only for the primitive principal character; subtract it there. In the difference of explicit formulas the character-dependent constant drops out, a possible term in \(\log x\) contributes \(O(1)\), and trivial-zero terms contribute \(O(1)\) uniformly on the interval. The symmetric limit formula holds away from the integer endpoints; these form a null set. Under GRH every nontrivial zero is \(1/2+i\gamma\).

Here are the estimates giving the uniformity and the logarithmic exponent. For \(|\gamma|\le 2T\), \(T\ge1\), a smooth compactly supported nonnegative majorant of 1 on any fixed-length log interval gives
\[
 \int_{u\asymp N} |\textstyle\sum b_\gamma u^{i\gamma}|^2\,du/u
 \ll \log(2q(2+T))\sum |b_\gamma|^2 .
\]
Indeed, the Gram matrix has entries bounded by a constant times \((1+|\gamma-\gamma'|)^{-2}\), with the translation by \(\log N\) affecting only phases; the unit-height zero bound and the row-sum bound give the claim. Put \(V=N/h\). For \(|\gamma|\le V\), write the difference as \(\int_x^{x+h} u^{-1/2}\sum u^{i\gamma}\,du\). Cauchy and Fubini give squared \(L^2(dx)\) norm \(\ll h^2 V \log^2(2q(2+V))\). For \(T<|\gamma|\le2T\), \(T=2^i V\), apply the log-interval bound at the two endpoints \(u=x,x+h\), with coefficients \(1/(1/2+i\gamma)\). Each squared norm is \(\ll N^2 T^{-1}\log^2(2q(2+T))\), since \(du\cdot u\asymp N^2 du/u\). The sum of the **norms** over all dyads is \(\ll N V^{-1/2}\log(2q(2+V))\); this also proves convergence in this mean square, with the same bound for partial dyads. Thus the difference for \(\psi\) has squared norm \(\ll Nh\log^2(2NW)\).

To pass to true primes, the total weight \(\sum_{p^m\asymp N,m\ge2}\log p\) is \(O(\sqrt N)\), by Chebyshev for squares and \(O(N^{1/3}\log N)\) for larger exponents. The square integral of any such local moving sum is at most \(h\) times the square of the total weight, by expanding pairs and bounding each window overlap by \(h\). The inducing primitive character agrees with the imprimitive one on all primes in our intervals, since \(p\asymp N > W\) for large \(N\). Finally character orthogonality gives exactly \(1/\phi\) times the **sum** of the individual character integrals. This proves (1) without a factor \(\phi\) or a hidden imprimitive prime error.

## 3. Reflection and a positive row sum

Let \(I=[3N/8,7N/16]\), \(m=h/\phi\), \(U_a(x)=\theta_a(x,h)\), \(V_a(x)=\theta_{N-a}(N-x,h)\). Let \(E_a\) and \(F_a\) be the respective integrals of \(|U_a-m|^2\) and \(|V_a-m|^2\) over \(I\). In \(F\) use the reflected macroscopic interval \(N-I=[9N/16,5N/8]\); \(a\mapsto N-a\) permutes \(A\). Thus \(\sum_{a\in A}(E_a+F_a)\ll NhL^2\). The proportion of rows for which \(E_a+F_a>|I|m^2/16\) is \(\ll\phi^2 L^2/(kh)=O(L^2/(JS_W))\le\eta\).

For each remaining row expand the product about \(m\), use Cauchy on the two linear terms and the product error:
\[
 \int_I U_a V_a\,dx
 \ge |I|m^2-m\sqrt{|I|}(\sqrt{E_a}+\sqrt{F_a})-\sqrt{E_aF_a}
 \ge |I|m^2/2.
\]
Now \(p\in(x,x+h]\), \(q\in(N-x,N-x+h]\), hence \(N<p+q\le N+2h\), and \(p+q\equiv N\bmod W\). For large \(N\) (e.g. \(h<N/24\)), the two fixed central windows in the definition of \(R\) contain all these primes. For a fixed pair, the measure of admissible \(x\) on the full line is exactly \((h-|p+q-(N+h)|)_+\), by intersecting \([p-h,p)\) with \((N-q,N+h-q]\); truncation to \(I\) only reduces it. Each contribution is at most \(h\), and no negative shifts occur. We obtain
\[
 \sum_{j=1}^{Y}R_{aj}\ \ge\ |I|h/(2\phi^2)= JD/32 .\tag{2}
\]

## 4. Unconditional pointwise upper sieve (one residue class)

For every \(a,j\) set \(M=M_j\),
\[
 H(M;W)=\prod_{\substack{p\mid M\\p>2,\ p\nmid W}}\frac{p-1}{p-2}.
\]
We claim \(R_{aj}\ll_\epsilon D H(M;W)\). Write \(p=a+Wn,\ q=M-a-Wn\) on the central interval, so \(n\) ranges over an interval of at most \(O(X)\) consecutive integers with \(X=N/W\ge N^\epsilon\). The numbers of forbidden residue classes in \(n\bmod \ell\) are \(\nu(\ell)=0\) for \(\ell\mid W\), 1 for \(\ell\nmid W,\ell\mid M\), and 2 otherwise. Thus \(\nu(\ell)<\ell\) for every prime, including 2. A genuine pair survives the sieve to \(z=X^u\) for \(u>0\) a small absolute constant.

For completeness, take \(R=X^{1/10}\), let \(P\) be the product of primes \(\ell\le z\) with \(\nu(\ell)>0\), and put \(b(\ell)=\nu(\ell)/\ell,\ g(\ell)=b(\ell)/(1-b(\ell))\), extended multiplicatively on squarefree divisors of \(P\). Put \(G=\sum_{d\le R,d\mid P}g(d)\). The Selberg square majorant with \(\lambda_1=1\) gives \(O(X/G+R^{2+o(1)})\) survivors. In detail the main quadratic form is
\(\sum_{d,e}\lambda_d\lambda_e b([d,e])=\sum_s g(s)^{-1}(\sum_{s\mid d}\lambda_d b(d))^2\).
Möbius inversion and minimization subject to \(\lambda_1=1\) give minimum \(1/G\), attained at
\(\lambda_d=\mu(d)\prod_{\ell\mid d}(1-b(\ell))^{-1}G_d(R/d)/G\),
where \(G_d(v)=\sum_{s\le v,s\mid P,(s,d)=1}g(s)\). Indeed the minimizing inner sums equal \(\mu(s)g(s)/G\). Each weight is \(R^{o(1)}\) and each counting remainder for \([d,e]\) is \(O(\nu([d,e]))=R^{o(1)}\) by CRT. All \(o(1)\) bounds here are absolute. The mass \(g(d)/\prod_{\ell\mid P}(1+g(\ell))\) on all divisors makes prime inclusion independent with probability \(b(\ell)\), so \({\mathbb E}\log d\le2\sum_{\ell\le z}(\log\ell)/\ell\ll\log z\). Choose the absolute \(u\) sufficiently small that this is \(\le(\log R)/2\); Markov gives \(1/G\le2\prod_{\ell\le z}(1-\nu(\ell)/\ell)\).

Compare this product to \(\prod_{\ell\le z}(1-1/\ell)^2\): omitted primes \(\ell\mid W\) cost at most \((W/\phi)^2\); for \(\ell\nmid W,\ell\mid M\) the local ratio is \(\ell/(\ell-1)\le(\ell-1)/(\ell-2)\); the remaining ratios are at most 1. Mertens and \(\log z\gg_\epsilon L\), followed by the weight bound \(L^2\) per pair, establish the claim. The \(O(X^{1/5+o(1)}L^2)\) remainder is \(o(X)\le o(D)\) uniformly.

## 5. Singular-factor fluctuations on a very short progression

Uniformly in \(N,W\) as above,
\[
 Y^{-1}\sum_{1\le j\le Y} H(N+jW;W)^2\ll 1. \tag{3}
\]
The implicit constant can be taken absolute for each fixed \(\eta,\epsilon\) once \(N\) is sufficiently large. Set \(v_\ell=((\ell-1)/(\ell-2))^2-1=2/\ell+O(1/\ell^2)>0\) for odd \(\ell\). For \(\ell>Y\), the log of the product over divisors of \(M\) is \(O((\log M)/Y)=O(1)\). For \(\ell\le Y,\ell\nmid W\), expand \(\prod(1+v_\ell)\) over squarefree divisors with multiplicative \(v(d)\). A divisor \(d\) in this expansion is coprime to \(W\), so divides \(N+jW\) for at most \(Y/d+1\) indices. This bounds (3) by an absolute constant times
\[
 \prod_{2<\ell\le Y}(1+v_\ell/\ell)+Y^{-1}\prod_{2<\ell\le Y}(1+v_\ell)
 \ll 1+Y^{-1}(\log(2Y))^2 .
\]
No long averaging interval in \(M\) is assumed.

## 6. From mass to common rich channels

Normalize \(x_{aj}=R_{aj}/D\). In a good row, (2) gives mean at least \(1/64\); (3) and the pointwise sieve bound give mean square at most \(B_\epsilon\) in *every* row. Take \(\lambda=1/128\). Then the mean on the rich subset (still divided by \(Y\)) is at least \(1/128\); Cauchy bounds it above by \(\sqrt{B_\epsilon\,\#\{j:x_{aj}\ge\lambda\}/Y}\). Hence every good row has degree at least \(\delta Y\) for some \(\delta>0\) depending only on \(\epsilon\).

Since \(1-\eta>1/2\), there are at least \(\delta kY/2\) incidences, which implies at least \(\delta Y/4\) columns of degree at least \(\delta k/4\) by splitting the total at that threshold. For common neighborhoods double count choices of a row and \(t\) of its neighbors. The mean common row count for a uniformly chosen \(t\)-element set of columns is at least
\[
 (1-\eta)k {\binom{\lceil\delta Y\rceil}{t}}/{\binom Yt}\ \ge\ (1-\eta) k(\delta/2)^t
\]
whenever \(1\le t\le\delta Y/2\), by termwise comparison of the falling factorials. This is not an independence argument. Take \(0<b_\epsilon<1/(4\log(2/\delta))\); then \((\delta/2)^t\ge W^{-1/4}\), \(J\gg\log W\), and the lower bound exceeds \(\sqrt W\) for all sufficiently large \(W\). This completes the conditional proof.

## Scope, literature, and verification

* For bounded \(W\) the basic \(\log^2 N\) near-miss scale is classical. See D. Goldston, *Linnik's theorem on Goldbach numbers in short intervals* (1990); A. Languasco and A. Perelli, [*On Linnik's theorem on Goldbach numbers in short intervals and related problems*](https://www.numdam.org/item/AIF_1994__44_2_307_0/) (1994). The conditional short-window estimate is a Dirichlet-character form of Selberg's argument. Our organizing assertion is the row/column/common-channel statement with \(W\) growing, not the discovery of the near-miss phenomenon. No comprehensive novelty claim.
* Changing the center window to a single prescribed index destroys (2)'s available averaging. Positive density and a biclique do not identify that index. The GRH-conditional theorem does not prove Goldbach, not even for this specific \(N\). The method's Markov threshold is \(JS_W\gg_\eta L^2\); it is not a lower bound for all possible methods.
* Run **node verify-C1.mjs** in this directory. The JSON receipt records exact finite checks of CRT multiplicities, one-sided supports, tent weights, local sieve roots, biclique double counting and singular-square normalization. It is not a numerical proof of the asymptotic result or of GRH. This note is a manual analytic proof; no Lean certification is asserted.
