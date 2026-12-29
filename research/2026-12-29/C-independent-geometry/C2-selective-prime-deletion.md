# C2. Selective deletion invisible to off-target prime constellations at first order

2026-12-29 • Independent route C • **Unconditional**, no RH/GRH. A barrier to local-to-point inference; not a counterexample to Goldbach. No new-method or literature priority claim.

## A direct test at a prescribed center

Let \(X\) be large, \(L=\log X,\ \ell=\log\log(10X)\). Let \(F\subset [X,11X/10]\) consist of \(r\) prescribed even centers. Form the single unweighted subset of the actual primes
\[
 {\cal P}_F=\{p\text{ prime}: f-p\text{ is not prime for every }f\in F\}.
\]
It contains **no** representation of any \(f\in F\) as a sum of two of its members, anywhere, not just centrally. This deletion does not rely on knowing whether an \(f\) had a representation in the original primes.

Fix \(\epsilon>0\). For **every** other integer \(M\in[X,11X/10]\setminus F\), every modulus \(W\ge1\), every residue \(a\bmod W\), and every interval \(I\) of length \(H\le X\) with \(H/W\ge X^\epsilon\), count ordered pairs \(n,M-n\) both in \([X/3,2X/3]\), \(n\in I,\ n\equiv a\bmod W\). Weight each by \(\log n\log(M-n)\). If \(R\) counts actual primes and \(R_F\) counts surviving primes, then simultaneously
\[
 0\le R-R_F\ \ll_\epsilon\ 
 \frac{HW}{\varphi(W)^2}\,\frac{r\ell^2}{L} . \tag{1}
\]
There is **no averaging in \(M,W,a\)**. For one-prime data, for every such window and residue, the corresponding \(\log p\)-weighted loss in the central interval is
\[
 \ll_\epsilon \frac H{\varphi(W)}\,\frac{r\ell}{L}. \tag{2}
\]
Thus \(r=o(L/\ell^2)\) gives errors vanishing relative to the **natural cell scale** in all (1)–(2) at once. For a cell already known to be rich, this is also a vanishing relative error in its actual weight. No such relative error in the actual weight of *every* poor cell is asserted.

Every lost pair in (1) forces at least one of the third numbers \(f-n,\ f-(M-n)\) to be prime. For the first witness, the three roots of the affine forms are \(0,M,f\); for the second they are \(0,M,M-f\). The absolute products of their pairwise differences both equal \(|Mf(M-f)|\), nonzero precisely because \(M\ne f\) and \(M,f>0\). All three values lie away from zero: the two original coordinates are central, and \(f-n,f-(M-n)\in[X/3,23X/30]\). In particular, there is no uncontrolled small prime equal to a divisor of \(W\) or to a sieving prime. Two values may coincide at an isolated \(n\); this has no effect on the interval upper sieve or its forbidden residues.

## A general statement giving (1)–(2)

Fix \(k\ge1\) and \(\epsilon>0\). Take \(k\) affine forms \(U_i(n)=s_i n+b_i\), with \(s_i\in\{-1,1\}\), integral \(|b_i|\le 3X\), and pairwise distinct roots \(u_i=-s_i b_i\). Count tuples with all values \(U_i(n)\in[X/3,2X/3]\), all prime, \(n\in I,\ n\equiv a\pmod W\), with weight \(\prod_i\log U_i(n)\). This requires no condition that the numerical values at an individual point are distinct. For each \(f\in F\), suppose **no identity** \(U_i+U_j\equiv f\) holds. Then the weight lost on restriction to \({\cal P}_F\) is at most
\[
 O_{\epsilon,k}\left[
 \frac HW \left(\frac W{\varphi(W)}\right)^k
 \frac{r\ell^k}{L}
 \right]. \tag{3}
\]
The same \( {\cal P}_F\) works simultaneously for all the admissible forms, offsets, intervals, residue classes and moduli; the constants do not depend on the choices. The case \(k=1,U_1=n\) proves (2). For \(k=2,U_1=n,U_2=M-n\) the nonidentity is exactly \(M\notin F\), and (3) gives (1).

### Proof

The assertion is empty when there are no \(n\) satisfying the central interval constraints. For each lost tuple there exist \(i,f\) for which the extra affine form \(U_{k+1}=f-U_i\) is also prime. All \(m=k+1\) values are then \(\asymp X\). The new root is \(u_i+s_i f\). Its equality with a previous root would force \(U_j= f-U_i\) or \(U_j=-(f-U_i)\) as affine polynomials (slopes are units). The former is the excluded complementary-pair identity. The latter cannot occur on a nonempty admissible central window, since \(U_j>0\) and \(f-U_i>0\) there. Thus the discriminant product
\[
 \Delta=\prod_{i<j\le m}|u_j-u_i|
\]
is a positive integer bounded by \(O_k(X)^{\binom m2}\).

After \(n=a+Wt\), the conditional ranges of \(t\) form an interval (possibly empty) of length \(O(T+1)\) with \(T=H/W\ge X^\epsilon\). If a prime factor of \(W\) divides one of the fixed \(U_i(a)\bmod W\), no admissible tuple can have all entries prime: the offending true prime would be at most \(W\le X^{1-\epsilon}\), whereas every entry is \(\gg X\). Otherwise all local root counts for primes dividing \(W\) are zero. For \(p\nmid W\), let \(\nu(p)\) be the number of roots of the \(m\) forms in \(t\bmod p\); then \(\nu(p)=m\) whenever \(p\nmid\Delta\), and \(1\le\nu(p)\le m\) otherwise.

Sieve only the primes \(2m<p\le z=T^{c_m}\), with \(c_m>0\) sufficiently small depending only on \(m\). The quadratic Selberg upper sieve gives
\[
 \#\{t:\ U_1,\ldots,U_m\text{ true primes in the ranges}\}
 \ll_m T\prod_{2m<p\le z}(1-\nu(p)/p) +T^{1/5+o_m(1)} .
\]
For clarity, use the elementary construction in C1 §4 with \(R=T^{1/10}\), squarefree remainders \(O(m^{\omega([d,e])})=T^{o_m(1)}\) and \(\mathbb E\log d\le m\sum_{p\le z}\log(p)/p\ll_m\log z\). Primes up to \(2m\) are deliberately omitted at bounded cost. Every true prime under consideration exceeds \(z\), and use of the larger original interval length \(T\) is only an upper bound.

Compare to \(\prod_{2m<p\le z}(1-1/p)^m\). The local ratio is at most 1 outside \(W\Delta\) by Bernoulli's inequality. For \(p\mid W\) the ratio is \((1-1/p)^{-m}\). For \(p\mid\Delta,\ p\nmid W\) it is at most \((1-1/p)^{-(m-1)}\) because at least one residue is forbidden. Thus the upper bound before log-weights is
\[
 \ll_{\epsilon,m} \frac{T}{L^m}\left(\frac W{\varphi(W)}\right)^m
 \prod_{\substack{p\mid\Delta\\p\nmid W}}(1-1/p)^{-(m-1)} .
\]
Here \(\log z\asymp_{\epsilon,m} L\), and the displayed main upper bound also absorbs the error. Multiply by at most \(L^k\) for the original tuple weights and sum over at most \(kr\) witnesses. Relative to \(T(W/\varphi(W))^k\) the arithmetic factor *after* cancellation is
\[
 \frac W{\varphi(W)}
 \prod_{\substack{p\mid\Delta\\p\nmid W}}(1-1/p)^{-k}
 \le \left(\frac{W\Delta}{\varphi(W\Delta)}\right)^k
 \ll_k \ell^k .
\]
The last bound uses \(W\Delta\le X^{O_k(1)}\) and the classical uniform bound \(d/\varphi(d)\ll\log\log(3d)\) (changing the absolute constant for \(d=1,2\)). This proves (3). In particular the loss in (1) is \(\ell^2\), not \(\ell^3\).

## What does this say about the fixed center?

* A C1 conditional rich cell at a **nondeleted** center remains rich up to a factor \(1-o(1)\), even after every representation of all specified centers is removed. In particular all C1 neighborhoods with no target among them retain their genuine, common, unweighted prime-subset geometry. If a target is among the columns, the preservation assertion applies to other columns only.
* No GRH input whatsoever is used for the perturbation bound. It is an upper bound on the perturbation, **not** a lower bound on its size; the actual effect could be smaller. The presence of a representation is not robust under this family of permitted perturbations, even if every off-target cell is measured to a vanishing fraction of its natural scale. It does not rule out an argument using primality itself, sufficiently fine data, global identities not stable under deletion, or higher-complexity observables.
* No assertion is made that the modified subset literally satisfies the prime number theorem with every standard error term, nor is it a different set of actual prime numbers. It is a specified 0/1 subset of the primes; one cannot replace the original primes by it in a theorem whose other assumptions this subset does not meet.
* **Concrete discussion point for new positive work:** At the original singleton, one should test information sensitive to the conditional third-prime witnesses \(f-U_i\) or to the exact distances of the reflected set. The star estimates above show that first-order accuracy for fixed off-target constellations does not supply it.

Run **node verify-C2.mjs** for finite incidence, witness and local-root checks; the JSON receipt is not a proof of the sieve constants. See the companion C1 note, §4, for the finite quadratic sieve justification. No Lean certification asserted.

