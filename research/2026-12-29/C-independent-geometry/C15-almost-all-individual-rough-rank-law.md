# C15. Unconditional, almost every target has the calibrated polynomial-rough rank profile

**Scope.** C14 gave a global mean and a positive fraction with negative signed bias. Here the *individual* density and arithmetic multiplier hold outside an exceptional set as small as \(O_A(X/\log^A X)\), for each fixed accuracy. This is an application of the standard almost-all binary circle method; no novelty/priority claim for the method or for classical almost-all Goldbach. It does not prove a sign for an arbitrary prescribed even integer.

Fix \(u>1\), \(k\ge1\) fixed, L=log X. Write
\[
 T_{k,N}=\sum_{\substack{N/3\le p\le2N/3,\;p\ {\rm prime}\\
      m=N-p,\;\mu^2(m)=1,\;\omega(m)=k,\;P^-(m)>N^{1/u}}}\log p.
\]
Let \(f_k(u)\) be the simplex weights of C14 (so in particular \(f_1=1,\ f_2=\log(u-1)\) if \(u>2\), and \(f_k=0\) for \(k\ge u,\ k\ge2\)). Define the true binary-prime singular factor
\[
 \mathfrak S(N)=\sum_{q\ge1}\frac{\mu(q)^2 c_q(N)}{\varphi(q)^2}
   =2\prod_{\ell>2}\!\left(1-\frac1{(\ell-1)^2}\right)
       \prod_{\ell>2,\ell\mid N}\frac{\ell-1}{\ell-2}
 \qquad(N\ {\rm even}).
\]
For each fixed \(\delta,A>0\), all but \(O_{u,k,\delta,A}(X/L^A)\) even integers \(X<N\le2X\) satisfy
\[
 \left|\frac{T_{k,N}}{\mathfrak S(N)(N/3)/\log N}-f_k(u)\right|\le\delta.
 \tag{1}
\]
One common exceptional set works for any fixed finite collection of u,k by union. Consequently (1) holds for signed \(V_N\) with coefficient \(-\rho(u-1)\), and for unsigned \(U_N\) with coefficient \(u\omega_{\rm Buchstab}(u)\). At \(u=3\), \(V_N\) has strictly negative true mass for all but \(O_{A}(X/L^A)\) even targets. At u≤2 it recovers the classical density-one ordinary binary Goldbach asymptotic in this central sector. The quantitative exceptional estimate is for **fixed** accuracy: it does not assert an arbitrary inverse-log relative main-term error for the leading Dickman coefficient.

### 1. A fixed rectangle; local density with arbitrarily small logarithmic *approximation* error
Take macro p and m intervals I,J in \([cX,CX]\); fix \(y=hX^{1/u}\) with fixed positive h. Write \(b(m)=1_{\mu^2(m)=1,\omega(m)=k,P^-(m)>y}\). Distinguish approximation of b by an explicit *X-dependent* density at arbitrary-log accuracy from its possibly slower convergence to its limiting simplex profile. For t in this compact macro range define
\[
 w_X(t)=\frac1{k!}\sum_{\substack{p_1,\ldots,p_{k-1}>y\\ d=p_1\cdots p_{k-1},\;dy<t}}
                 \frac1{d\log(t/d)}.
\]
The sum is over ordered primes; repetitions are permitted here. For k=1 it is \(1/\log t\) above y. For any \(q\le L^B\), \((a,q)=1\), and macro subinterval J', uniformly in its endpoints,
\[
 \sum_{m\in J',\,m\equiv a(q)} b(m)=
    \frac1{\varphi(q)}\int_{J'} w_X(t)\,dt+O_{D,u,B}(X/L^D)
 \tag{2}
\]
for every D. To prove (2), count ordered k-tuples and divide by k!: the discrepancy from repeated large primes (including repetitions among the first k−1) is \(O_k(X\sum_{r>y}r^{-2})=O_k(X/y)\). For fixed ordered first tuple with \(d\le CX/y\), count the last prime in \(J'/d\cap(y,\infty)\) and in residue \(ad^{-1}\pmod q\); all factors exceed q. The Siegel–Walfisz PNT for cumulative primes gives \(\varphi(q)^{-1}\int ds/\log s+O_{D',u,B}(X/(d L^{D'}))\) uniformly at its endpoints: the nonempty endpoints are all between y and CX/d, of polynomial size in X. Since \(\sum_{d\le CX/y}1/d\le(\sum_{y<p\le CX}1/p)^{k-1}=O_{u,k}(1)\), sum the errors. The main after the change \(t=ds\) is exactly (2). Nonunit APs receive no true m at all.

By absolute summation
\[
 \|w_X\|_{\infty}+\operatorname{Var}_{[cX,CX]}w_X\ll_{u,k}1/L.
 \tag{3}
\]
Indeed each summand, zero below dy and decreasing smoothly above, has sup and variation \(\ll 1/(d\log y)\). Moreover
\[
  \sup_{cX\le t\le CX}|L w_X(t)-f_k(u)|=o_{c,C,u,k}(1).
 \tag{4}
\]
This follows as in C14 §1 from the weak convergence of reciprocal-prime exponent measures on fixed compact positive exponent boxes and the boundary-strip estimate; the threshold \(\log(t/y)/L=1-1/u+O(1/L)\) is uniform, and \(L/\log(t/d)\) differs by \(O(1/L)\) from \(1/(1-\log d/L)\) on the support. For \(k=1\) this is direct; onset factors at integer k=u occupy a set of limiting measure zero. In particular no arbitrary log power is assumed in (4).

### 2. Minor arcs and explicit major arcs
Let \(e(x)=\exp(2\pi ix)\), \(S(\alpha)=\sum_{p\in I}(\log p)e(p\alpha)\), \(T(\alpha)=\sum_{m\in J}b(m)e(m\alpha)\). Define Q=L^B for B large. Take disjoint arcs \(\alpha=a/q+\beta,\ (a,q)=1,\ q\le Q,\ |\beta|\le Q/X\) modulo 1. Dirichlet approximation outside them gives \(Q<q\ll X/Q,\ |\alpha-a/q|\le q^{-2}\) (one may take denominator ceiling \(X/Q\)). The classical Vinogradov–Vaughan bound
\[
 \left|\sum_{n\le v}\Lambda(n)e(\alpha n)\right|
 \ll(\,v/\sqrt q+v^{4/5}+\sqrt{vq}\,)(\log(2v))^{O(1)}
\]
gives \(\sup_{\mathfrak m}|S|\ll_H X/L^H\) with B sufficiently large in terms of H, using endpoint subtraction and removing proper prime powers. Therefore the minor-arc errors \(E_N=\int_{\mathfrak m} S T e(-N\alpha)\) satisfy
\[
 \sum_{N\in\mathbb Z}|E_N|^2\le \sup_{\mathfrak m}|S|^2\int_0^1|T|^2
   \ll_H X^3/L^{2H}.
\tag{5}
\]
No pointwise minor-arc cancellation for the signed rough numbers is assumed. The prime exponential-sum input is classical; see X. Ren, [§1, discussion of the Vinogradov/Vaughan estimate after Cor. 1.2](https://hkumath.hku.hk/~imr/IMRPreprintSeries/2004/IMR2004-9.pdf). For the wider almost-all Goldbach context, see Brüdern–Perelli, [Goldbach Numbers and Uniform Distribution](https://www.cambridge.org/core/books/abs/analytic-number-theory/goldbach-numbers-and-uniform-distribution/C7663C2F69DCC25FE231BDDC750B6800).

Set \(J_I(\beta)=\int_I e(t\beta)dt\), \(W_J(\beta)=\int_J w_X(t)e(t\beta)dt\). On the major arcs, classical Siegel–Walfisz on p and (2) for m, partial summation and AP summation give
\[
 S(\alpha)=\mu(q)J_I(\beta)/\varphi(q)+O_D(X/L^D),\qquad
 T(\alpha)=\mu(q)W_J(\beta)/\varphi(q)+O_D(X/L^D)
\]
for arbitrary D after allowing for \(q(1+|\beta|X)\le O(Q^2)\). Since the total major arc length is \(O(Q^3/X)\), the two errors in their product yield \(O_D(X/L^D)\) after integration by raising the input exponent. The remaining integral is the truncated singular series \(\sum_{q\le Q}\mu(q)^2c_q(N)/\phi(q)^2\) times \(\int_{|\beta|\le Q/X}J_IW_Je(-N\beta)d\beta\).

The Fourier tails in this real integral (by (3) and interval integration by parts) are \(\ll X/(Q L)\); the integral over the whole real axis is exactly \(\int_{t\in J,\,N-t\in I} w_X(t)dt\) by Fourier inversion for integrable products. The absolute sum of coefficients over all q is
\[
 \le \prod_{\ell\mid N}(1+1/(\ell-1))\prod_{\ell\nmid N}(1+1/(\ell-1)^2)
 \ll \kappa(N),
\]
comparable to \(\mathfrak S(N)\) for even N. The truncation tail is small for almost every target with arbitrary fixed log-power exceptional density: \(|c_q(N)|\le(q,N)\) for squarefree q and
\[
 X^{-1}\sum_{X<N\le2X}(q,N)\le2\sum_{d\mid q}\varphi(d)/d\le2\tau(q).
\]
Thus the average absolute series tail is \(\ll\sum_{q>Q}\tau(q)/\phi(q)^2\ll Q^{-3/4}\), using the elementary fixed-small-power divisor and totient bounds. Markov controls its size per N; \(\mathfrak S(N)\gg1\) for all even N.

Given a fixed tolerance η>0 and exceptional exponent A, take H,A' and then B sufficiently large that (5) costs \(O_{A,\eta}(X/L^A)\) centers with \(|E_N|>\eta X/L\), and the arithmetic tail costs the same with tail >η. Incorporating (4), Fourier inversion and the true arithmetic multiplier, for all other even targets
\[
 \sum_{p\in I,\,N-p\in J}(\log p)b(N-p)
  =\frac{\mathfrak S(N)}L\{ f_k(u)\,|I\cap(N-J)|+O(\eta X)\}.
 \tag{6}
\]
The O constant is uniform over the finite choices of macro boxes below; any fixed h∈[1,2] in (2)–(4) is harmless.

### 3. Moving target window and moving cutoff
Partition \(X<N\le2X\) into finitely many bins \(aX<N\le bX\) of relative-to-X width \(b-a\le\eta\). Take \(J=[X/4,2X]\) (any fixed larger enclosing macro interval with margin works). For targets in the bin, the central prime range lies between the fixed intervals
\[
 I^-=[bX/3,2aX/3],\qquad I^+=[aX/3,2bX/3].
\]
For small enough η and all such N, whenever \(p\in I^\pm\), \(N-p\in J\). The cutoff lies between \((aX)^{1/u}\) and \((bX)^{1/u}\). The **nonnegative exact-rank** count is trapped between the lower box with the larger cutoff and the upper box with the smaller cutoff. Both have the same limiting f_k, and their intersection lengths differ from \(N/3\) by O(ηX). Applying (6) to all finitely many boxes, then taking η sufficiently small in terms of δ,u,k, proves (1) since \(\log N=L+O(1)\). Never bracket a signed measure by an unsigned monotonicity assertion: sum over the finitely many ranks **after** (1). At u=3 the odd sector contains exactly the prime complements because \(m<N\) precludes three factors above \(N^{1/3}\).

### Limit of the result
In the proof of (5), the squared minor spectrum is bounded *after summing over centers*. Nothing prevents a set of isolated prescribed centers from carrying the error. This is precisely why upgrading (1) to a sign for every even N would require additional information. No GRH is used, no Lean proof of asymptotics is claimed, and the verifier checks only the exact finite convolution and local identities.
