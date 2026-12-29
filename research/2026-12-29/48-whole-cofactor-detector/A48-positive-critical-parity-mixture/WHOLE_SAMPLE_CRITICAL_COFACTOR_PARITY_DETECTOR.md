# A48. Full-sample positive critical cofactor detector, not a selected-rank inequality

**Status.** We obtain a strictly positive **whole conditional sample** mixed signed/unsigned critical cofactor moment, with no restriction to F19's good ranks when evaluating the final moment. A degree-two exact parity detector at the cofactor's own midpoint is nonnegative at all ranks and vanishes exactly at ranks at least three. An unconditional tiny-polynomial-marker version of F19 supplies enough true prime-or-semiprime cofactor mass. D11/A44 transfer its positivity to the A43 critical divisor threshold by taking the marker exponents sufficiently small but fixed positive. Both unsigned pieces have actual explicit first moments at that threshold (including the quadratic ramp). Consequently we obtain a true one-sided signed combination constraint with a fixed positive margin over the zero-detector budget. It still does **not** choose prime rather than semiprime remainder, nor imply Goldbach or distinguish F12's compact macroscopically marked trade.

## 1. Exact whole-rank parity detector

For squarefree \(T>1\), let \(B=\log T\) and
\[
 F_t(T)=\sum_{v|T}\mu(v)(t-\log v)_+,\quad
 G_t(T)=\sum_{v|T}\mu(v)(t-\log v)_+^2.
\]
Define, with \(L=\log N\),
\[
 \mathcal D_t(T)=
 \frac{B(1-\mu(T))F_t(T)+(1+\mu(T))G_t(T)}{L}. \tag{48.1}
\]
At the exact **cofactor** midpoint \(t=B/2\),
\[
 \boxed{\quad \mathcal D_{B/2}(T)=
       \begin{cases}
          B^2/L,&T\ {\rm prime},\\
          2\log p\,\log q/L,&T=pq,\ p,q\ \text{distinct primes},\\
          0,&\omega(T)\ge3 .
       \end{cases}\quad} \tag{48.2}
\]
To verify it, complement each divisor in the full alternating quadratic. Since \(x_+^2+(-x)_+^2=x^2\),
\[
   (1+\mu(T))G_{B/2}(T)=\sum_{v|T}\mu(v)(B/2-\log v)^2.
\]
For a squarefree product of \(j\) factors this is the \(j\)-fold forward/backward difference of the quadratic, zero for \(j\ge3\), and \(2\log p\log q\) for \(j=2\). For \(j=1\) the centered square difference vanishes as well, its complementary factor on the left being zero. The linear first term kills even \(j\) by \(1-\mu(T)\); odd composite \(j\ge3\) has \(F_{B/2}=0\) by A43's complement reflection of the affine-cancelled ramp, and for a prime \(F_{B/2}=B/2\). This proves (48.2), including all high odd and even ranks. Thus the midpoint test is **globally nonnegative** without capping or selecting any rank. Taking the same parity combination at a nearby subcenter threshold need not be pointwise nonnegative; that step uses an actual absolute difference estimate below.

## 2. F19-type true prime-or-semiprime remainder supply uniform for small fixed markers

Take disjoint bands
\[
 r\in[N^a,N^{1.1a}],\qquad s\in[N^{3a},N^{3.1a}],\qquad
             0<a\le.001\ \text{fixed}.
\]
Endpoints of the intervals may be open/closed as in F19 (no asymptotic difference). Use \(d_0=rs,\ P=N-n,\ T=P/d_0\), total lower and upper marker exponents \(A=4a\), \(B_0=4.2a\); logarithmic harmonic masses \(H_r=\log(1.1),H_s=\log(31/30)\) are fixed independent of \(a\). Let \(\gamma=.094\) be the cofactor polynomial roughness exponent, and choose any fixed macroscopic central interval \(I\) for the first prime \(n\), so \(P\asymp N\). We show that F19's actual Chen lower remains strictly positive for every sufficiently small **fixed positive** \(a\), with a lower coefficient independent of \(a\) (eventual large-\(N\) threshold may depend on it):
\[
 \sum_{\substack{n\in I\ \mathrm{true\ prime}\\
         P\ \mathrm{squarefree,unit}\\
         d_0=rs\mid P,\ T=P/d_0\mathrm{\ prime\ or\ semiprime}\\
         T^->N^\gamma}}
       \log n\ \ge .003\,\frac{|I|\mathfrak S(N)H_rH_s}{\gamma L}
        \quad\text{for sufficiently large }N. \tag{48.3}
\]
On these good objects the marker tuple is unique: every remaining prime exceeds \(N^\gamma\), above the two prescribed bands. This is exactly F19's actual Chen scheme with a uniform tiny-marker margin, not a conditional parity model.

Here are the uniform arithmetic and finite margins. The elementary Chen inequality (F19 (1)) applies with middle cutoff \(N^Y\), \(Y=(1-A)/3\in[.332,1/3]\), because \(T<N^{3Y}\). Sieve only the remaining cofactor by primes up to \(N^\gamma\), omitting primes dividing \(N d_0\). Marker primes themselves must **not** be sieved out. Their omission multiplies the ordinary singular product by \(1+o(1)\) for each fixed positive \(a\); then remove squareful \(P\), including extra marker powers, exactly as F19 §2. Nonunit and squareful costs negligible for each fixed \(a\), since all possible square bases exceed a positive fixed power of \(N\). For the central interval \(I\), ordinary maximal BV gives main \(|I|/\phi(d_0)\) instead of \(N/\phi(d_0)\), and the subsequent middle mark p-sieve has the same main replacement. Their moduli are below \(N^{.499}\) as verified in F19; the number of possible assignments of marked primes for a given modulus is \(O_a(1)\), sufficient for fixed-\(a\) absolute summed BV. All constants depending on \(a\) are harmless because \(a\) is chosen fixed before the \(N\)-limit. In the switched bad triple upper, F19's actual positive angular cap 4 with the same labeled markers is still valid on central \(I\): radial box integration over \(P\in N-I\) gives length \(|I|+o(N)\) instead of \(N\), by full-box endpoint enlargement \(O(k\rho N)\), and \(|I|\asymp N\) absorbs the small error. Thus the raw scale is \(X=|I|\mathfrak S(N)H_rH_s/(\gamma L)\) in all three terms.

The initial lower coefficient at sieve parameter 4 is \(>.549\) as F19. For the half-weighted medium mark \(v\in[\gamma,Y]\), use conservatively \(Y\le1/3,\ \lambda=.499-B_0\ge.4948\). On each cell \([v_0,v_1]\) of width at most \(10^{-5}\), the upper sieve can use \(s_*=\min(4,(\,.4948-v_1)/\gamma)\); the combined modulus is safely \(\le N^{.499}\) for every allowed \(a\). The cost is bounded by the half integral with the usual upper bounds \(cF(s)\le2/s\) for \(s\le3\), \(\min(2/3,2.3/s)\) for \(3<s<4\), and \(.575\) for \(s=4\), using the cell width divided by its left endpoint (positive harmonic measure). Here \(c=e^{-\gamma_E}\). The exact conservative uniform upper numerator is
\[
        4436486538268204/10^{16}.
\]
For the switched bad triple term in F19 (3)–(4), the residual total exponent lies in \([.9958,1]\). Use largest numerator \(t_1=1\), smallest \(Y=.332\) in numerator, smallest denominator exponent \(t_0=.9958\), and extend the upper limit to \(1/3\). Thus the half-weighted cost is at most
\[
     2\gamma\int_{\gamma}^{1/3}
       \frac{\log((1-v-.332)/.332)}{v(.9958-v)}\,dv .
\]
The resulting integrand is nonnegative decreasing throughout this interval (numerator decreases, denominator increases). Use left cell values, and F19's strict arctanh positive-series upper log bound for \(x\ge1\):
\(\log x\le2(z+z^3/3+z^5/5)+2z^7/[7(1-z^2)]\) with \(z=(x-1)/(x+1)\). Upward rounding each rational term into \(10^{-16}\) units gives upper numerator
\[
       1017702965724218/10^{16}.
\]
Hence subtracting both yields residual at least
\[
       35810496007578/10^{16}-o(1)>.003 .
\]
The companion exact certificate runs 23934 cells and has no machine-float comparisons. Its constants are uniform in \(0<a\le.001\) after the \(N\)-limit; it does not need a sieve estimate uniform as \(a\) tends to zero with \(N\). This proves (48.3).

On each of these good samples, \(B=\log T\ge(.9958-o(1))L\). If \(T=pq\), each prime factor exceeds \(N^\gamma\) and their logs sum to \(B\), so \(\log p\,\log q\ge \gamma L(B-\gamma L)\). Thus \(\mathcal D_{B/2}(T)\ge .16L\) on **both** good branches by (48.2); if prime the value is even larger. By (48.3),
\[
 \sum_{\mathrm{F19\ good}}\log n\,\mathcal D_{B/2}(T)
       \ge .16(.003)/.094\ |I|\mathfrak S(N)H_rH_s
       > .005\, |I|\mathfrak S(N)H_rH_s .
 \tag{48.4}
\]

## 3. Remove selection and shift from the cofactor midpoint to the actual critical threshold

Now work on the whole central **unit squarefree rough** sample \(P=N-n\), with all genuine marker tuples \(d_0=rs\) as in §2 dividing \(P\). Let the rough cutoff of \(P\) be \(y=\exp(L^\sigma)\) for any fixed \(0<\sigma<1\). If desired also impose the standard original fixed-few-band unmarked avoidance mask (all its primes subpower). For each sufficiently large \(N\) every F19 good object is automatically rough and unmarked, since **all** of its prime factors are fixed positive powers. Other samples in this larger support are allowed, with every cofactor order. The exact detector \(\mathcal D_{B/2}\) is nonnegative on all of them, by (48.2), irrespective of rank. Thus its full \(\Lambda\)-weighted sum (true primes only in the lower subset; prime powers elsewhere also have nonnegative weight) is at least (48.4).

The A43 conditional threshold is
\[
      t=\frac12\log P-\log d_0 = B/2-\Delta,\qquad
          \Delta=\tfrac12\log d_0\le 2.1a L .
\]
The true sample may have any cofactor size or rank, but central \(P\) and tiny markers give \(B/L\in[.9958-o(1),1]\), and the relevant normalized cofactor angles \(t/B,1/2\) lie in one fixed compact interior interval, independent of the chosen small positive \(a\). We prove the actual absolute transfer bound
\[
 \sum_{\substack{n\in I,\ P\ {\rm rough,sqfree,unit}\\ d_0\mid P\ {\rm designated\ tuple}}}
  \Lambda(n)|\mathcal D_{B/2}(T)-\mathcal D_t(T)|
 \ll_\sigma N S H_rH_s\big(a^{1/16}+a\big)+o(NS H_rH_s)
 \tag{48.5}
\]
with a leading absolute constant independent of the tiny marker exponent \(a\), in the order fixed \(a\), \(N\to\infty\). Further unmarked restrictions only decrease the positive left side.

For the first term in (48.1), \(B/L\le1\), \(|1-\mu(T)|\le2\). The absolute \(F\)-difference is handled by the A43 §3 conditional transfer: in the ordinary angular integral, hold the marker logs and cofactor log radius \(B\) fixed, then \(s=t/B\) and \(1/2\) are fixed independently of the cofactor angles, differing by at most \(C a\). D11's uniform interior \(L^1\) modulus bounds the total cofactor-angle sum by \(C a^{1/16}\) (cofactor prime \(j=1\) separately has difference \(O(a)\)). The homogeneous physical factor \(B\) cancels the cofactor measure \(e^B dB/B\). The outer marker reciprocal log integrals are \(H_rH_s+o(1)\), fixed independent of \(a\), and the remaining radius integral at most \(O(N)\). The actual D9 box transfer of this nonnegative degree-one weight gives the stated bound: grid oscillation \(O(k2^k\rho)\), actual raw high-order tail by divisor moments, all as in A43/A44. Its leading inequality constant is the fixed cap 4 and the angular constant from a single fixed compact interior interval; choosing \(a\) small does not change those. Multiplicities, uniform PNT on each cell, and \(o(1)\) thresholds may depend on the now fixed \(a\), which is exactly the allowed order of limits. In particular we have not used a bound \(|F|\le L\tau(T)\) times the growing number \(1/a\) of markers for the **leading** term; labels and their positive reciprocal integrals determine it.

For the quadratic term use the exact integrated identity \(G_{B/2}-G_t=2\int_t^{B/2}F_v\,dv\). Under normalized cofactor variables it is \(2B^2\int_{t/B}^{1/2}R_{j,s}\,ds\). Dividing by \(L\), multiplying by the cofactor measure \(e^B dB/B\) and \(B/L\le1\), the summed positive angular integral is bounded by
\[
 C\int_{t/B}^{1/2}\sum_{j\ge1}\int|R_{j,s}|\,d\mu_j\,ds\ll a ;
\]
the uniform absolute angular sum is finite by D11 (2), A44 (44.1), including the prime order separately. Nonnegative angular integration and the compact interval justify interchanging these integrals. The actual transfer of the physical absolute \(G\)-difference divided by \(L\) follows with the same D9 grid error: each squared ramp on the physical bounded log range has Lipschitz constant \(O(L)\) in its argument; after dividing by \(L\), changes per cell are \(O(k2^k\rho)\), and absolute size \(\ll L2^k\), exactly the already paid degree-one budgets. There is no interval-wise approximation by a fixed \(s\) across different markers. This proves the second contribution to (48.5).

Choose one sufficiently small positive **fixed** \(a\) so the leading right side of (48.5) is less than \(.002|I| S H_rH_s\); this is possible since \(|I|/N\) is a fixed positive fraction, \(H_r,H_s\) are fixed, and \(a^{1/16}+a\to0\). Then take \(N\) sufficiently large with that fixed choice. The full conditional detector at the actual A43 half-divisor boundary satisfies a genuine strict positive lower, without selecting ranks:
\[
 \boxed{\quad
 \sum_{\substack{n\in I,\ P\ {\rm rough,sqfree,unit}\\
             d_0=rs\mid P\ \text{designated markers}}}
   \Lambda(n)\mathcal D_t(P/d_0)
      \ \ge\ .002\,|I|\mathfrak S(N)H_rH_s .
 \quad}\tag{48.6}
\]
The standard unmarked restriction described above can be included. This is an actual constant-natural-scale whole-moment signed/unsigned parity mixture, not just A47's selected-sign functional. There is no claim of an effective explicit \(a\) or uniformity with \(a=a(N)\). At the **exact** midpoint (48.2) it measures actual prime-or-semiprime remainder, not prime alone.

## 4. Explicit unsigned conditional quadratic main at the critical threshold

For clarity we evaluate both unsigned terms in (48.1) on the same rough conditional support. The first is A43 (43.1) with bounded marker weight \(\xi(d_0)=1-\beta_{d_0}\), \(\beta_{d_0}=\log d_0/L\). Since
\(B/L=1-\beta_{d_0}+(\log P-L)/L\) and \(P\) is central, the extra term costs \(O(L^{-1})\) times the actual absolute first ramp sum, bounded \(O(NS H_rH_s)\) by the same conditional angular transfer. Thus
\[
 \sum \Lambda(n)\frac{B}{L}F_t(T)
   = |I|S\sum_{d_0\in\mathcal D}h_*(d_0)(1-\beta_{d_0})+o(NSH_rH_s).
 \tag{48.7}
\]
Here and below the sum is over the unit squarefree rough marked sample, and \(h_*(p)=(p-1)/(p(p-2))\) as in A43. This also holds with the standard few-mark avoidance representation, where the net empty coefficient is one.

We now prove
\[
 \boxed{\quad
 \sum\Lambda(n)G_t(T)/L
   = |I|S\sum_{d_0\in\mathcal D}h_*(d_0)(1-2\beta_{d_0})+o(NSH_rH_s).
 \quad}\tag{48.8}
\]
Use the A43 proof below the BV boundary with \(t'=t-H_0,\ H_0=L^\tau,\ \vartheta<\tau<1\), where \(\vartheta\) bounds all small primes of the rough/avoidance masks. The retained \(d_0d\le\sqrt N e^{-H_0}\); replacing the ramp by the squared ramp divided by \(L\) costs only an \(O(L)\) total-variation bound and the same fixed divisor-moment weights. Thus ordinary maximal BV, the aggregate avoidance factorial tail, squarefree \(j\)-tail, and exact squarefree Euler of A43 are unchanged. We use arbitrary-log accuracy in these arithmetic errors. In the full rough case a single mask is present. In the few-mark case we require the usual representation by \(L^{o(1)}\) total absolute coefficients (e.g. a fixed power of \(\log L\)), with coefficient sum one; this slightly sharper condition matters for the nonempty avoidance main term below. It holds for the original fixed-few-occupied-band expansion, and we do not assert the quadratic result for an arbitrary signed combination whose total coefficients grow as a large fixed power of \(L\).

For \(Q\) polynomial and \(X_1=e^{x_1}\), the B42 integrated arithmetic function for the squared ramp is exactly
\[
 T^a_{Q,2}(e^{x_1})=
 \sum_{n\le e^{x_1},(n,Q)=1}\mu(n)a_*(n)(x_1-\log n)^2
       =2\int_0^{x_1} T^a_Q(e^v)\,dv .
\]
B42's uniform estimate \(T^a_Q(e^v)=H^a_Q(0)+O_A(L^{-A})\) for \(v\ge\ell^4\) and global bound \(O(\ell)\) imply
\[
       T^a_{Q,2}(e^{x_1})=2H^a_Q(0)x_1+C_Q+O_A(L^{-A}),
       \qquad C_Q=O(\ell^5),\tag{48.9}
\]
for all relevant \(x_1\gg L\) with \(x_1=O(L)\), after choosing the stronger saving before integration. The constant \(C_Q\) is independent of \(x_1\): define it by twice the integral of \(T^a_Q(e^v)-H^a_Q(0)\) from 0 to \(\ell^4\). This distinction matters for canceling nonempty avoidance terms. Here \(Q=Nd_0 v\) is polynomial for every retained avoidance divisor \(v=N^{o(1)}\).

As in A43 (43.3), the exact main after splitting \(d=d_1d_2\), \(d_1|v\), is \(A_0(N)a_*(d_0)a_*(v)\) times
\[
 \sum_{d_1|v}\mu(d_1)T^a_{Nd_0v,2}(e^{t'}/d_1),
\]
integrated over \(n\), multiplied by \(\mu(v)\) and divided by \(L\). Because \(t'\gg L,\ \log v=o(H_0)\), insert (48.9) for **all** \(d_1|v\). For \(v=1\), the main is \(2H^a_{Nd_0} t'\) and \(C_{Nd_0}/L=o(1)\). For nonempty squarefree \(v\), both the common \(t'\) term and \(C_Q\) cancel. The only remaining polynomial term is
\[
 -2H^a_{Nd_0v}(0)\sum_{d_1|v}\mu(d_1)\log d_1
       =2H^a_{Nd_0v}(0)\Lambda(v).
\]
It vanishes unless \(v\) is a prime. Thus the entire nonempty avoidance main, after division by \(L\), is bounded in absolute value by
\[
  O\!\left(\frac{|I|S}{L}\sum_{d_0}h_*(d_0)
               \sum_{p\le\exp(L^\vartheta),p\nmid N}h_*(p)\log p\right)
        \ll |I|S H_rH_s L^{\vartheta-1}=o(NSH_rH_s)
\]
using Mertens and \(h_*(d_0)=a_*(d_0)\prod_{p|d_0}(1-a_*(p))^{-1}\). A fixed-few-mark avoidance's polylog-log coefficient sum costs \(L^{o(1)}\), still negligible. This is a cancellation of the **linear main** of the integrated ramp, not an unwarranted claim that every nonempty \(v\) gives exactly zero. All analytic errors sum with arbitrary log margin by the already established \(\sum_v a_*(v)\tau(v)\ll L^{O(1)}\).

The empty \(v\) term yields
\(|I|S\sum h_*(d_0) (1-2\beta_{d_0})+o(NSH_rH_s)\), since \(2t'/L=1-2\beta_{d_0}+O(H_0/L)\) on central \(P\). Finally, the actual positive transfer on \(G_t-G_{t'}\), divided by \(L\), has size \(O(NSH_rH_s H_0/L)\) by the same integrated D11 absolute angular bound used in (48.5) (with shift \(H_0/B\)). This proves (48.8), unconditionally, at the exact conditional half-divisor boundary.

## 5. Whole signed combination with a real positive margin

Define the true critical signed component
\[
  \mathcal V_{\rm crit}=
       \sum\Lambda(n)\,\frac{\mu(T)}{L}\big(G_t(T)-B F_t(T)\big)
\]
over the same entire rough squarefree conditional marker sample, optionally original unmarked. By (48.1) its sum plus the two unsigned parts (48.7)–(48.8) is exactly the detector sum (48.6), not independent arithmetic averages. Therefore for the sufficiently small fixed positive marker exponent chosen in §3,
\[
 \boxed{\quad
  \mathcal V_{\rm crit}
   \ \ge\
   -|I|\mathfrak S(N)
       \sum_{d_0\in\mathcal D} h_*(d_0)(2-3\beta_{d_0})
     +.002 |I|\mathfrak S(N)H_rH_s
     +o(NSH_rH_s).
 \quad}\tag{48.10}
\]
This is a genuine constant-scale **one-sided signed constraint for the full sample**, with its unsigned part independently evaluated rather than assumed. No higher cofactors were discarded from the final sum; their midpoint detector is exactly zero and the small absolute shift cost is accounted for. It is not a claim of signed cancellation to zero, and its lower bound is still negative.

The real remaining gap is prime versus semiprime remainder: the exact detector (48.2) is positive on both, and even the full signed-unsigned positivity (48.6) or the explicit bound (48.10) is compatible with every contribution arising from semiprime \(T\). Obtaining the difference of the two midpoint parity pieces at comparable precision would be a genuinely different signed requirement. The tiny-marker support chosen here also does not intersect F12's altered macro singleton marker range; its trade can preserve this true small-marker constraint, so we do not claim to exclude F12 or any Goldbach counterexample. The benefit is actual no-selection positivity and a precise conditional signed moment relation rather than a lower on a selected rank window alone.

## 6. Exact reflected two-threshold form (E16 interface)

The detector can also be written without a midpoint approximation, using both reflected thresholds \(t\) and \(B-t\), for any \(0<t<B\). Put
\[
 L_t=F_t(T)-\mu(T)F_{B-t}(T),\qquad
 Q_t=G_t(T)+\mu(T)G_{B-t}(T)+(B-2t)L_t.
\]
Complementing the subset and using \(x_+-(-x)_+=x\) shows \(L_t=\sum_{v|T}\mu(v)(t-\log v)=B\,1_{T\ {\rm prime}}\). The quadratic analogue gives \(G_t+\mu(T)G_{B-t}=\sum_{v|T}\mu(v)(t-\log v)^2\); on a prime this is \(B(2t-B)\), on a semiprime it is \(2\log p\log q\), and on all higher distinct-factor ranks it is zero by the polynomial finite difference. Thus
\[
   Q_t=2\log p\log q\,1_{T=pq,\ p\ne q},\qquad
   (B L_t+Q_t)/L=\mathcal D_{B/2}(T)
\]
**exactly** for all \(t\). This is the E16 reflected double-time algebra and removes the shift at the pointwise identity level only.

On our conditional sample \(t=\frac12\log P-\log d_0\), the reflected threshold \(B-t=\frac12\log P\); its active cofactor divisors can satisfy \(d_0v\le d_0\sqrt P\), polynomially beyond the BV half-level when \(d_0\) is polynomial. Replacing reflected \(F,G\) by their parity formulas involves exactly the unknown signed cofactor moments or the prime/semiprime terms being detected. We cannot evaluate both reflected moments by the same below-half conditional BV argument; doing so would be circular. Accordingly (48.5) is retained as the rigorous arithmetic bridge to the known threshold rather than claiming exact analytic elimination of the shift.
 
## Machine scope

The companion integer/rational checker certifies the tiny-marker worst-case medium/switched margin and the exact midpoint detector parity/degree identities, with positive rounding direction. It does not formalize ordinary BV, D9/D11 transfer or an unsolved prime-remainder lower bound.

Actual V8 execution: `medium 4436486538268204 switch 1017702965724218 remain 35810496007578 cells 23934`, then `PASS exact A48 algebra checks: 29250`.
