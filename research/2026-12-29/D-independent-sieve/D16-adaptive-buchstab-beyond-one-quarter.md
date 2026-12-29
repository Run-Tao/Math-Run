# D16. Moving-level Buchstab subtraction puts both semiprime factors beyond a fourth root

**Result.** Write \(L=\log N,\ S=\mathfrak S(N)\) for even \(N\). Count the true prime–prime pairs \(p+P=N\) in the oriented convention, and the true prime–semiprime pairs \(p+rs=N,\ r<s\) with **both** \(r,s\ge N^U\). As \(N\to\infty\) through all even integers, the sum of the two counts, normalized by \(NS/L^2\), has liminf at least

| \(U\) | lower bound |
|---:|---:|
| .251 | .0821 |
| .254 | .0273 |
| .255 | .00771 |
| .2553 | .00178 |

For .251 a weaker **.02618** follows already with the old D8 cap 4 instead of D15. This is not a theorem that the prime–prime alternative must occur. Thresholds are not made effective here, and no priority claim is made.

### 1. Exact least-prime identity

Work in the central range \(p,P=N-p\ge N/L^{10}\) with \(p\) a true prime and \((P,N)=1\). The \(O(\log N)\) nonunit true-prime inputs cost nothing. Let \(B(z)\) count those \(P\) with no prime divisor \(<z\). For \(z_0=N^{.21}\),
\[
 B(N^U)=B(z_0)-\sum_{z_0\le r<N^U,\ r\ \rm prime} B_r(r),
\]
where \(B_r(r)\) counts those \(P\) with \(r\mid P\) and no prime factor smaller than \(r\). There are no inclusion–exclusion signs hidden in this formula: each removed integer is assigned exactly to its least prime factor, including a repeated one.

For \(B(z_0)L^2/(NS)\) we have the lower bound \(R_0=(2/.551)\log(.551/.21-1)\) by [D14 §§1–2](D14-rough-chen-profile-moving-shift.zh.md) at the first parameter row of [D15](D15-dispersion-angular-cap-and-0241-profile.zh.md). Alternatively repeat D14a with \(U=.21,h=.551,H=.5515\), which uses no part of D15's angular upper-bound proof. Using the much lower uniform level valid at the *final* \(U\) for this initial lower bound would lose too much.

### 2. Upper bound on the Buchstab loss in each fixed exponent cell

Partition \([.21,U)\) into finitely many cells \([a,b)\) of length \(10^{-5}\). For a given cell set
\[
 h=\begin{cases}\min(.551,.889-1.5b),& b\le .253,\\
 .499,& b>.253,\end{cases}\quad
 \kappa=(h-b)/2,\quad z'=N^\kappa .
\]
For all these cells \(0<\kappa<a\). If \(N^a\le r<N^b\), then \(B_r(r)\) is bounded above by a count with \(r\mid P\) and only primes \(<z'\) tested for avoidance. This loss of precision is legitimate for an upper bound; by choosing the residual **upper** sieve at \(s=2\), the theoretical coefficient remains \(2/(h-b)\). Do not just factor two real sieved probabilities.

Sieve the residual \(P\) (or \(P/r\): the primes sieved are strictly smaller than \(r\)) by the disjoint two-set **upper** product as in D15: \(\lambda_m^+\) on \([N^\eta,z')\) at level \(N^{h-b}\); \(\lambda_e^+\) on smaller primes at level \(N^\nu\), excluding all primes dividing \(N\); here \(\delta=10^{-6},\epsilon=\delta/100,\nu=\delta/1000\), and eventually \(\eta\downarrow0\). The marked prime \(r\) is likewise coprime to \(N\). Thus the actual AP model for the sequence \(p\) is exactly \(1/\phi(rem)=1/[\phi(r)\phi(e)\phi(m)]\). The modulus weight is uniquely determined by its product: \(r\) is its largest prime, all other large primes are \(<z'\le N^a\), and \(e\) alone contains the small primes.

**Why one can evaluate this specific signed remainder.** For \(b\le.253\), regard \(r,m_1,\ldots,m_j\) as one decreasing tuple, where \(m_1>\dots>m_j\) are the primes dividing \(m\). Its sign is a fixed \((-1)^j\) on accepted bins. It satisfies the square-prefix property of [D14a §1](D14a-moving-shift-rosser-dispersion.md) with level \(N^h\):
* the first prime satisfies \(r^2\le N^{2b}<N^h\);
* for each \(m_i\), the ordinary upper Rosser constraints imply \(m_1\cdots m_{i-1}m_i^2\le N^{h-b}\); multiplication by \(r\le N^b\) suffices.

The actual cut on \(m\) is at the fixed level \(N^{h-b}\), not an identification of these coefficients with the raw lower weights on \(rm\). The proof of D14a requires only square-prefix support and constant coefficients on the separated tuple boxes. Its boundary estimate applies to inequalities on \(m\) alone: select a pivot among the \(m_i\), keeping \(r\) fixed; its reciprocal sum across the cell is \(O(1)\). The extra endpoint cuts for the single \(r\)-bin may simply be built into its interval partition. If the tuple is short or has small total product, the jointly extracted moduli have bounded coefficients and fall below ordinary BV as in D14a. For the rest take \(H=h+.00035\), with \(B_*=\max(b,4H-2)+.00015=b+.00015\); indeed \(4H-2<.21\) throughout. Then \(H-h>2\delta\);
\[
 (1+\epsilon)t+2H+3 B_*<1.999,\qquad
 (2+2t)H+(3-4t)B_*<1.85,\qquad t=7/32.
\]
For the second bound the worst row can be checked piecewise at the endpoints of the two linear branches of \(h\). These strict bounds permit the whole two-packing, dyadic normalization, small-modulus range and large-residue Prop. 5.2 reduction of D14a. The HB two-long case needs \(rem\le N^{h+\nu}\le N^{.5511}\); for these new rows replace the convenient D14a number .55 by .552, still below \((x/M)^{2/3-3\epsilon}\) for \(M\ll x^{8\delta}\). No new distribution result for a fixed prime \(r\) is assumed: first **sum \(r\)** across a cell and only then estimate the signed remainder.

For \(b>.253\) we deliberately use \(h=.499\). Total modulus \(rem\le N^{.499+\nu}<N^{1/2-\nu}\) and the combined coefficient is 1-bounded by the uniqueness just proved; classical prime Bombieri–Vinogradov applies directly, uniformly in moving \(N\). We have **not** extrapolated the square-prefix condition \(r^2<N^h\) into a region where it fails.

The model upper product gives \((S/L)[2/(h-b)+O(E(\nu/\eta))+o(1)]\) for the two residual sieves, using \(F(2)=e^\gamma\), Mertens and their absolute uniform dimension-one upper bound. The marked factor sums to \(\sum_{N^a\le r<N^b,\,r\nmid N}1/(r-1)=\log(b/a)+o(1)\), independently in the **model only**. Omitting \(r\mid N\) changes the sum by \(O_a(N^{-a})\). Multiplication by the central input \(\pi_I\) and summation over dyadic source intervals gives the normalized upper bound
\[
 \frac{L^2}{NS}\sum_{N^a\le r<N^b}B_r(r)
 \ \le \frac{2\log(b/a)}{h-b}+o(1)
 \ \le \frac{2(b-a)}{a(h-b)}+o(1). \tag{1}
\]
The limits are \(N\to\infty\) first with the finite partition and small sieve parameter fixed, then \(\eta\downarrow0\). No claims require uniform constants as the number of cells tends to infinity.

### 3. Trichotomy now has only three possible factor counts

For all \(U\) in the table we have \(4U>1\). A squarefree \(N^U\)-rough \(P<N\) is prime, semiprime or a product of three distinct primes. Removing repeated factors costs \(O(N^{1-U})\) even over all integers. D15 applies to the actual three-factor compact region with angular min \(\ge U\), giving the normalized upper \((1000/277)\mu_3(U)+o(1)\). D8 works as an independent weaker input with 4. Consequently the table is obtained by subtracting the right sides of (1) over the finite cells and then the triple upper bound from \(R_0\).

[BigInt certificate and golden values](verify_D16_adaptive_buchstab.mjs) @6ec1fbffdc5d3c3808d8b35eb251239b5b16988b; uses no floats. For \(U=.2553\), the certified initial lower is \(1.75961868082050130453\), the Buchstab loss upper \(1.29443927655129883365\), the remaining raw lower \(0.46517940426920247088\); \(\mu_3\le.12836053136914235990\). The final lower is \(0.00178398416399539542\). For \(U=.255\) it is \(0.00771255637624761900\). Signs are one-sided throughout. This does not supply a lower bound for the four-factor score or a positive prime-pair count on its own; the latter requires further arithmetic beyond a concentration of balanced semiprimes.
