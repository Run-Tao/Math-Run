# D18. Pointwise, fixed-size negative component of the signed A43 cofactor test

**What is signed:** for one marked factor \(r\mid P=N-n\) use \(\mu(h)F_{\Delta}(h)\), \(h=P/r,\ \Delta=\tfrac12\log P-\log r\), with the ramp and squarefree rough unit support as in [A43](../43-conditional-critical-cofactor/A43-unconditional-marker-boundary/UNCONDITIONAL_CONDITIONAL_CRITICAL_COFACTOR_RAMPS.md). This is **not** the sign of the four-factor center score. We locate and lower-bound the absolute size of just the \(h\) prime component, not the sign of the whole sum. No GRH.

Take any fixed macroscopic central interval \(I=[c_1N,c_2N]\), \(0<c_1<c_2<1\), for the true input prime \(n\); set \(L=\log N,\ S=\mathfrak S(N)\). Write \(g_I=G_{\Lambda,I}/(|I|S)\), where \(G_{\Lambda,I}\) counts \(\Lambda(n)\Lambda(N-n)\) on \(I\). For marks \(N^{.21}\le r\le N^{.49}\), define
\[
 D_I=\frac1{|I|S}
 \sum_{\substack{n\in I \ {\rm prime},\,P=rs,\ r<s\ {\rm primes}\\
             N^{.21}\le r\le N^{.49},\ (P,N)=1}}
       (\log n)\,(\tfrac12\log P-\log r).
\]
Every such \(P\) lies in the original subpower-rough, unmarked support. The marked \(h=s\) prime has \(\mu(h)=-1,\ F_\Delta(h)=\Delta>0\) (the cutoff is strictly less than \(\log s\)), so its actual contribution to the signed test is exactly \(-D_I |I|S\). Other mark occurrences with \(r\) in the displayed range and \(h\) prime necessarily have \(r<s\) on this central interval. Proper powers in the first prime weight change these fixed-layer quantities by \(O(\sqrt N L^3)\).

### 1. Raw supply is local and quantitative

The D14–D16b counts localize to \(I\): in D14a the prime-discrepancy statement already takes arbitrary subintervals of dyadic blocks; the source PNT main is \(|I|/L\) for the fixed interval. In D15's actual compact \(k\)-factor upper bound keep the radial product in \(N-I\), and sum only positive over-covering boxes as before. Its ordinary prime integral has the radial mass \(|I|/L\,(1+o(1))\) since throughout this whole interval \(\log P=L+O_I(1)\). Equivalently the radial change of variables gives \(\int_{N-I}dP/\log P\) instead of the full \(\int^NdP/\log P\), with the same angular integrand on compact regions. Prime PNT in polynomial factors justifies this on rectangular upper/lower approximants as in D8 §1; the radial end cells have total integer length \(O(NL^{-4})\). Thus both sieve upper/lower limits scale by \(|I|S/L^2\). No short-relative assertion when \(I\) shrinks with \(N\).

Stop the [D16b](D16b-earlier-buchstab-balanced-02644.md) least-prime subtraction at .21 rather than .2644. The actually sifted rough count has normalized lower \(1.93400381121257148039\), with \(N\) replaced by \(|I|\) in the raw normalization. There may now also be a four-factor layer: \(5(.21)>1\). Remove the three- and four-factor terms with D15 cap \(C_*=1000/277\) and the same D14 elementary majorants. Let \(m_I\) count the \(\ge N^{.21}\) balanced semiprimes here in units of \(|I|S/L^2\), so each \(P=rs\) counts once. The resulting bound is
\[
 g_I + m_I \ge b+o(1),\qquad b= .67225097591878541190 .
\]
The endpoint matching between \(g_I\) and genuine prime–prime counts costs \(o(1)\) because both primes are macro central and the prime-pair Selberg upper is \(O(NS/L^2)\).

### 2. Prevent all the semiprime mass from concentrating at one half

Use \(x=\log r/\log P\le1/2\) and the normalized actual counting measure \(\nu_I\) on this balanced semiprime set. D17's full compact angular cap gives for any fixed \(0<t\le.1\)
\[
 \limsup \nu_I(1/2-t<x\le1/2)
 \le C_*\!\int_{1/2-t}^{1/2}\frac{dx}{x(1-x)}
 = C_*\log\frac{1/2+t}{1/2-t}.
\]
The equality boundary has angular measure zero and can be included. The fixed central radial change between \(x\) and \(\log_N r\) is \(O_I(1/L)\); neighborhoods of fixed interior endpoints have \(\nu_I\)-mass tending to zero with their width by the same cap. Thus the target actual exponent cutoff at .49 is legitimate. For unsigned mass estimates every qualifying \(x\le.49\) already implies \(r\le N^{.49}\) since \(P<N\).

The elementary layer cake \(\tfrac12-x=\int_0^{1/2}1_{t\le1/2-x}\,dt\), together with the fixed cut \(x\le.49\), yields the fully explicit **joint** lower bound
\[
 D_I \ \ge\ \frac1{1000}\sum_{j=1}^{100}
 \left(b-g_I-C_*\log\frac{500+\max(j,10)}{500-\max(j,10)}\right)_+ +o(1).\tag{1}
\]
We used a right Riemann lower sum for \(0\le t\le.1\) since the tail count decreases; the cut at .49 forces the maximum with .01. The sum remains valid when \(g_I\) changes with \(N\): each of the finitely many shell upper bounds and the one supply lower can be taken with the same vanishing one-sided tolerance. Central weights \(\log n\,\log P/L^2=1+o(1)\) can be inserted because the total compact semiprime mass stays bounded.

Consequently if \(g_I=o(1)\), in particular on any unbounded sequence of targets with no true prime pair, the true prime-cofactor component of this signed observable is at most
\[
 -(.0146409-o(1))\,|I|S.
\]
The [integer certificate](verify_D18_cofactor_deficit.mjs) @70d45a2f895ca8c25cc244b9e3e861fa396976b4 evaluates the right side of (1) with \(g_I=0\) to **at least** \(0.01464090521883002239\); using the older cap 4 only on the near-half shell (keeping D15's three/four cap in the supply estimate) gives \(0.01305028260299560894\). All logarithm upper bounds and truncation orientations are certified with integers.

### 3. What can and cannot be inferred

By A43's positive unsigned first moment on this marker interval, the *sum of the unsigned-in-parity ramps* \(F_\Delta(h)\) over the remaining composite \(h\) in \(I\), normalized by \(|I|S\), is \(\log(.49/.21)-D_I+o(1)\). The word unsigned here refers solely to omission of \(\mu(h)\); the ramp itself need not be positive. For the genuinely signed cofactor sum \(V_I\) one has exactly \(V_I/(|I|S)=-D_I+V_{I,\mathrm{composite}}/(|I|S)+o(1)\). In particular any claim that \(V_I\) is nonnegative on a no-Goldbach sequence has to supply a **positive composite-cofactor compensation of at least .0146409** there. This does not bound that compensation from above, prove \(V_I<0\), or rule out F12's no-prime angular reweighting. In [B51](../51-favorable-near-half-rough/B51/B51-actual-favorable-near-half-odd-cofactor-GRH-zh.md) the marked shrinking shell is eventually above .49 and its favorable quantity is the center \(D_1(P)\) on odd *composite* \(h\); this is not the same fixed test or sign and is not added to (1).