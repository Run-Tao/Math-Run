# D17. Complete semiprime angular upper sieve: both prime factors in the middle interval

This supplies the missing \(k=2,\ x_{\min}>1/3\) part of [D15](D15-dispersion-angular-cap-and-0241-profile.zh.md). All results are unconditional limsup estimates for even \(N\to\infty\). With the notation of D15, every fixed compact semiprime angular window now has the true reflected-prime upper bound \((1000/277)\mu_2\), including windows around \(x_{\min}=1/2\). No new lower estimate for primes or semiprimes is implied.

## 1. Reduction to two independently supported von Mangoldt factors

Keep D15's disjoint upper sieve, \(h=.554,\ H=.555,\ z=N^{h/3},\nu=\delta/1000\). Work on a D8 prime rectangle \(p_i\in I_i\subset[Y_i,2Y_i]\), \(Y_1Y_2\asymp N/L^{O(1)}\) to \(O(N)\), with \(Y_i\ge N^{1/3-o(1)}\). The target is the D14a-style prime progression *discrepancy*, now with a product of two prime indicators as source. Moduli have bounded coefficients by the unique marked sieve-bin construction. The small modulus case remains the ordinary D8 unweighted multi-prime BV, as in D15. The main-character correction after completing the discrepancy is the same \(N^{1-\alpha}L^{O(1)}\) as in D15.

Double partial summation reduces prime indicators to \(\Lambda(u)\Lambda(v)\) for arbitrary subintervals of \(I_1,I_2\). We may additionally require both inputs to have all prime factors \(>Z=(10N)^{1/(\log\log(10N))^3}\). This is automatic for all actual prime inputs. For an input window \(Y_i\) its proper powers have at most \(O(\sqrt {Y_i}L)\) choices, hence \(\ll N^{1-1/7}\) tuples with at least one proper power for large \(N\). Their weighted discrepancy costs \(N^{1-1/7+o(1)}\) away from \(P=uv=N\), since number of moduli dividing \(N-P\) is \(\le\tau(|N-P|)\) and the weights cost \(O(L^2)\). Averaged terms cost only logarithms times this tuple bound. At \(P=N\) there are \(\tau(N)\) choices and at most \(N^{h+\nu+o(1)}\) moduli; this is negligible as well. The choice \(10N\) in \(Z\) ensures it dominates Lichtman's required cutoff for any comparable central dyadic scale in the proof.

Apply the three-fold Heath–Brown identity to each of \(u,v\) separately at its own scale \(Y_i\) ([Lichtman §3](https://arxiv.org/pdf/2309.08522), Lemma 3.3). There are at most twelve coordinates, six on either side; mark separately which group multiplies to \(u\) and which to \(v\). Each Möbius coordinate is \(\ll Y_i^{1/3}\le N^{2/9+o(1)}\); each group has only one possible log coordinate, and the \(Z\)-rough condition carries to every source coordinate (with \(P^-(1)=\infty\)).

### Separate the two source constraints without violating a sign

The original conditions are two different product windows, not a single condition on \(uv\). Partition each source coordinate in multiplicative bins of ratio \(1+L^{-J}\), clipping individual minima/maxima if needed. There are \(L^{O(J)}\) boxes with an absolute implied exponent constant (dimension at most 12). On interior boxes both original product tests are constant. On a boundary box one group product falls within \(O(Y_iL^{-J})\) of one of its two fixed endpoints. The unweighted multiplicity of all such tuples is
\[
 \ll N L^{-J/2+C}
\]
with \(C\) absolute: for that group, Cauchy and the full second moment of \(\tau_6\) bound the sum over this interval by \(Y_i L^{-J/2+C}\); for the other, sum \(\tau_6\) over \([Y_{3-i}/2,4Y_{3-i}]\). There is no need to postulate primes equidistributed on these boundary cells. If \(B(P)\) counts all such tuples of product \(P\), then \(B(P)\le C\tau_{12}(P)\). Away from \(P=N\), the sum with the absolute discrepancy cost is bounded by
\[
 L^C\Big(\sum B(P)\Big)^{1/2}
       \Big(\sum_{P\le 4N}B(P)(1+\tau(|N-P|))^2\Big)^{1/2}
 \ll N L^{-J/4+C'} .
\]
The second factor uses only full moments of \(\tau_{12}\) and the translated divisor function by Cauchy. This bound accounts also for the normalized coprime mean because \(\sum_{q\le N}1/\phi(q)\ll L^{O(1)}\). Handle \(P=N\) separately as before, with \(\tau_{12}(N)\) in place of \(\tau(N)\). Thus the **total** lost over boundary boxes meets any required final log saving by choosing \(J\) sufficiently large. New reciprocal modulus-bin boundaries from D14a may alternatively be removed before this HB decomposition on the original prime rectangle, where each \(P\) occurs at most twice. All subsequent interior Type II estimates can be requested with large enough log saving to absorb these fixed polylogarithmic box counts. There is no truncation of a signed HB contribution by positivity.

## 2. Interior Type II or exactly two long smooth variables

If some coordinate has dyadic length \(x^{2\delta}\le Y\le x^{1/3+\epsilon}\), group the others together. Here \(x\) is comparable to the product of all coordinate scales; if that product varies by a bounded ratio choose \(x\) once per box, \(x\gg N/L^{O(1)}\). The chosen 1, Möbius or log variable, restricted to its interval and rough numbers, satisfies the source Siegel–Walfisz condition, just as in Lichtman §3; arbitrary subintervals use differences of prefixes, and log uses partial summation. In more detail, the rough \(1\) and rough \(\mu\) may be expressed by convolving the full 1 or \(\mu\) with, respectively, squarefree smooth \(\mu\) or an all-smooth indicator. In an interval of size \(Y\ge x^{2\delta}\) the part of this convolution with smooth variable \(d>Y^{1/2}\) is negligible at every log power: the \(d^{-1}\) tail is \(\ll Y^{-1/(2\log Z)}\prod_{p\le Z}(1-p^{-1+1/\log Z})^{-1}\ll\exp(-c_\delta(\log L)^3)L^C\); in counting a nonempty complementary variable, \(Y/d+1\ll Y/d\) for \(d\le 2Y\). For the remaining part apply the usual SW estimate in the complementary variable, with the auxiliary coprimality condition retained, and the unit residue adjusted by \(d\) after omitting nonunits. The grouped remaining coefficient is divisor bounded, even with two logs (normalize their global log powers). The preliminary reduction to bounded coefficients/intervals of Lichtman Prop. 3.1 (Lemmas 4.1–4.3) therefore applies, as does the explicitly residue-uniform Prop. 5.2 under D15's two modulus packings. Empty factors use the same convention as in D14a.

If no such coordinate exists, every variable has length \(<x^{2\delta}\) or \(>x^{1/3+\epsilon}\). Each of the two original groups must have a long variable, since its product is \(>N^{1/3-o(1)}\) and at most six short factors cannot supply that size. There cannot be three long variables. Neither long variable is Möbius by the bound \(N^{2/9+o(1)}\) above. We are left with exactly two long smooth integer variables, one in each group (possibly with **two** log weights) and at most ten short variables whose product is \(x^{20\delta+o(1)}\) or less. The original windows have already been separated, so the two long variables range independently over arbitrary integer intervals, but still carry the individual \(Z\)-roughness requirements.

### Direct rectangular Weil estimate for the two-long branch

Here are details avoiding a presumption about independently clipped variables or two log weights in a black-box Type III statement. For any modulus \(q\), unit \(a\), and any two integer intervals, the discrepancy in \(xy\equiv a\bmod q\) relative to the product of the two coprime counts divided by \(\phi(q)\) is
\[
 \ll \sqrt q\,\tau(q)^{O(1)}\log^2(2q). \tag{2}
\]
Indeed full blocks of \(q\) consecutive integers contribute zero discrepancy after averaging. For the two remainders do additive completion: the kernel is the Kloosterman sum \(S(h,ak;q)\) minus \(c_q(h)c_q(k)/\phi(q)\), and vanishes when either frequency is zero. For nonzero frequencies the normalized Fourier coefficients are \(O(1/\min(h,q-h))\). The Weil bound \(|S|\le\tau(q)\sqrt{q(h,k,q)}\), followed by summing over divisors of both frequencies (the resulting series is controlled by \(\sum_{d|q}d^{-3/2}\)), yields (2). The Ramanujan correction is smaller by the same argument with \(|c_q(h)|\le(h,q)\). This is the classical two-divisor input, cf. [Maynard, §7](https://arxiv.org/pdf/2006.07088); it needs no assumption of a fixed residue or of long intervals. Two independent partial summations multiply (2) by \(O(L^2)\) for the two possible log weights.

To impose roughness on each long variable without paying a power, truncate inclusion–exclusion over primes \(p\le Z\) at \(j=\lceil C_A\log L\rceil\) distinct factors. Its moduli are \(\le Z^j=N^{o(1)}\). The error is supported on integers with \(\ge j+1\) such factors and is bounded by a divisor function. On a long scale \(V\gg x^{1/3}\) the number of bad integers in the entire dyadic range is at most
\[
 O\left(V\frac{(\sum_{p\le Z}1/p)^{j+1}}{(j+1)!}+Z^{j+1}\right).
\]
Choose \(C_A\) after all fixed polylogarithmic box losses. By Stirling the main factor is smaller than any prescribed log power. Counting the remaining coordinates trivially gives the corresponding arbitrary log rarity among all tuples; more explicitly the product of their dyadic upper endpoints is \(O_k(N/V)\). As for the window-boundary argument, per-product multiplicity is at most \(\tau_{12}(P)\), the absolute truncation polynomials and their errors are bounded by divisor powers, and \(\tau(|N-P|)\) pays the moduli. Cauchy and full divisor moments preserve an arbitrary log saving, handling \(P=N\) separately. Thus it is legitimate to spend signed truncations on both factors.

Now fix all short variables and the two rough-sieve divisors \(d_1,d_2\). The effective residue for the remaining two interval variables is \(N\overline{m d_1d_2}\bmod q\), where \(m\) is the short product; if not invertible then both discrepancy terms vanish. Estimate (2) is uniform even though this residue varies with \(q\). There are at most \(x^{20\delta+o(1)}\) short tuples and \(N^{o(1)}\) divisor pairs. Summing square-root errors over \(q\le N^{.554+\nu}\) costs in total
\[
 N^{20\delta+\frac32(.554+\nu)+o(1)}\ll N^{.84}.
\]
This handles all independent interval cuts, log weights and the signed modulus coefficients. It completes the missing semiprime source remainder.

## 3. Actual budget

Use the two-stage upper-sieve model mass of D15, the same principal correction, and sum prime boxes by the ordinary PNT. Together with the previous \(x_{\min}\le1/3\) range, every fixed compact semiprime angular observable now has upper cap \(C_*=1000/277\); for the weighted cost \(Q\) the small endpoint is removed via D7 exactly as in D12.

In the actual joint budget of [D12](D12-calibrated-semiprime-goldbach-envelope.zh.md) replace **only** the coefficient 4 on the nonnegative angular residual by \(C_*\). The pure-prime credit on the same short covariance square is not counted twice. Its unchanged integer certificate gives
\[
 Q+.316969G_\Lambda
 \ \le\left(\frac{8521}{6250}
  +\frac{1000}{277}\frac{24790883281802877}{2\cdot10^{17}}+o(1)\right)NS
 \ <(1.810849+o(1))NS .
\]
For the six-factor extension in D12 the second residual also uses \(C_*\) by D15, still paying the short covariance energy only once. This improves a pointwise upper bound, not the parity conclusion.