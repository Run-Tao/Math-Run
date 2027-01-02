# Localized mixed radical spacing on smaller a-gap dyads

January 1, 2027. Extension of the smooth mixed ordinary/product fourth-moment proof C3-339 to a specified short-gap band of the same self-dual determinant expression. The new step is a localized spacing theorem, followed by block-aggregate moments. There is no assertion for the intermediate a-gap band not covered below, or for generic top product scale.

## 1. A localized aggregate spacing theorem

Let \(S\gg1\), \(S^{-1}\lesssim e\le1\), \(R\gg1\), with parameters of polynomial height in the enclosing \(X\). Cover a fixed compact comparable positive S-interval by intervals of length \(O(eS)\) on a mesh comparable to \(eS\), with bounded overlap; fixed enlargements of intervals are allowed. For \(f(x)=\sqrt x\) use the spacing tolerance \(1/(R\sqrt S)\), and for \(f(x)=1/x\) use tolerance \(1/(R S^2)\). Let \(\mathcal E_f(S,e,R)\) be the summed count of ordered quadruples in these individual enlarged intervals for which \(f(n_1)+f(n_2)-f(n_3)-f(n_4)\) is within the tolerance, with fixed comparability constants.

We prove the two simultaneous bounds
\[
 \frac{\mathcal E_f(S,e,R)}{S^2e}
 \ll_\epsilon X^\epsilon
 \left[
  1+\frac1{Re}+\frac{Se}{R}
  +\min\!\left(Se^3,\sqrt{SR}\,e^4+\sqrt{S/R}\right)
 \right].                                                  \tag{1}
\]
Here and below different fixed comparability constants only change constants, not powers. This is a localized \emph{aggregate} positive count, not a local signed variance theorem.

To prove (1), a quadruple contained in an enlarged interval has all its pairwise differences \(O(eS)\); counting all such quadruples over the full comparable S-range overcounts the block sum by at most a fixed factor, since any fixed integer belongs to only O(1) enlarged intervals. Order the two signed differences so that the two gaps \(h,k\) are positive (a fixed number of choices). A single zero gap forces the other to be zero, since \(R\gg1\); the two zero gaps give \(O(S^2 e)\) choices. For positive gaps \(h,k\) we have \(h,k\lesssim eS\), \(h\asymp k\), and
\[
 |h-k|\ll eh+1/R.
\]
Indeed the first derivative of either f varies relatively by \(O(e)\) over an interval of length \(O(eS)\) when its values stay comparable to S; apply the mean-value theorem to each positive difference. For \(h\ne k\), the gap \(r=|h-k|\) is a positive integer, so \(r\ll eh\) for sufficiently large \(R\).

For fixed \(n,h,k\), solve the exact equality of the two positive function differences for the real number \(m_*(n)\). The near inequality forces
\[
 |m-m_*(n)|\ll \frac{S}{R h},                              \tag{2}
\]
because the derivative in the second base label is of order \(h/S^{3/2}\) for roots or \(h/S^3\) for reciprocals. The exact centers are comparable to S, since \(h\asymp k\) and the original labels are in comparable positive intervals.

For roots put \(\delta=\sqrt{n+h}-\sqrt n\). Solving the difference gives
\[
 n=\frac{(h-\delta^2)^2}{4\delta^2},\quad
 m_*=\frac{(k-\delta^2)^2}{4\delta^2},\quad
 m_*-n=\frac{k^2-h^2}{4\delta^2}-\frac{k-h}{2}.
\]
Since \(\delta^{-2}=(2n+h+2\sqrt{n(n+h)})/h^2\), for \(h\ne k\)
\[
 |(m_*-n)'|\asymp r/h,\qquad
 (m_*-n)''=-\frac{k^2-h^2}{8(n(n+h))^{3/2}} .
\]
For reciprocals, \(\delta=1/n-1/(n+h)=h/(n(n+h))\) and
\[
 m_*+\frac{k}{2}
 =\sqrt{\frac{k}{h}(n+h/2)^2+\frac{k(k-h)}{4}} .
\]
Writing \(\alpha=k/h,\ c=k(k-h)/4\), the derivative of \(m_*\) is
\(\alpha(n+h/2)/\sqrt{\alpha(n+h/2)^2+c}\); its squared difference from one has numerator
\[
 (k-h)k\left((n+h/2)^2/h^2-1/4\right)
\]
over the positive radicand. Hence \(|(m_*-n)'|\asymp r/h\) with fixed sign. The second derivative is \(\alpha c/(\alpha(n+h/2)^2+c)^{3/2}\). Thus in both cases the second derivative has fixed sign and magnitude \(\asymp rh/S^3\), uniformly on the full comparable base-n interval. This applies also when \(h,k\) are a fixed small fraction of S; all comparability constants remain fixed.

For \(h=k\), (2) gives \(|m-n|\ll S/(R h)\); summing over \(n\asymp S\) and \(h\lesssim eS\) costs \(O_\epsilon(X^\epsilon(S^2e+S^2/R))\).

For \(h\ne k\) put \(D=S/(Rh)\). If \(D\gtrsim1\), the trivial count for fixed \(h,k\) is \(O(SD)=O(S^2/(Rh))\). Otherwise (2) is a condition that \(m_*(n)-n\) lie within \(O(D)\) of an integer. By the first derivative and monotonicity, the number of integer levels is \(O(1+Sr/h)\), each having inverse interval of length \(O(S/(Rr))\). This yields
\[
 O\big((1+Sr/h)(1+S/(Rr))\big).
\]
Summing over \(h\lesssim eS,\ 1\le r\lesssim eh\) gives, aside from the already included equal-gap bound, \(O_\epsilon(X^\epsilon(S^3e^4+S^3e^2/R+S^2e+S^2/R))\).

Alternatively, majorize the fractional condition by a positive Fejér kernel of bandwidth comparable to \(Rh/S\) (and at least one), with a sufficiently small fixed bandwidth constant. For each nonzero frequency \(\nu\) the second derivative estimate just proved bounds the exponential sum over n by
\[
 O\left(\sqrt{\nu rh/S}+\sqrt{S^3/(\nu rh)}\right).
\]
Averaging its bounds over the Fejér coefficients gives
\[
 O\left(\frac{S^2}{Rh}+\frac{h\sqrt{Rr}}{S}
                   +\frac{S^2}{h\sqrt{Rr}}\right).
\]
This includes the trivial \(D\gtrsim1\) case by the first term. Summation over h,r as above costs
\[
 O_\epsilon\left(X^\epsilon\left(\frac{S^3e^2}{R}
        +\sqrt R\,S^{5/2}e^5
        +\frac{S^{5/2}e}{\sqrt R}\right)\right).
\]
Adding the two equal-gap terms and choosing the better of the two nonzero-gap estimates proves (1). The harmonic logarithms are absorbed by \(X^\epsilon\). The proof gives a factor \(O(2^b)\) at most in either bound when a base tolerance is enlarged by \(2^b\) while \(R/2^b\gg1\); this is immediate from the displayed powers. Higher shells can be handled by trivial polynomial counts and arbitrary Schwartz decay in the applications.

## 2. Short-box radical weights

Use the C3-337/C3-339 double-Poisson radial chart, with products
\(N_1,N_2\asymp N\), dual ordinary labels \(N_3=n+p,N_4=n\asymp N\),
\(G=|a-a'|\), and now put \(e=G/A\), \(L=Ne\).
The actual stationary conditions give \(|N_1-N_2|\asymp L\) and
\(|N_3-N_4|\asymp L\), with the fixed positive ordering chosen.
The high-product regime below has \(N/A\) growing by a fixed power,
so \(L\gg1\) even at \(G=1\).
Use a fixed smooth partition into intervals of length comparable to L
in each pair. For each interval of its first label, only O(1) neighboring
intervals of the other can occur. Thus there are O(1/e) short-box
pairs on the actual product side and O(1/e) on the ordinary side.
Their Cartesian products may be summed as separate smooth pieces,
with fixed enlargements for Fourier separation.

We verify that the short-box normalized coordinates
\((N_i-N_i^0)/L\), rather than the full \(N_i/N\) coordinates, retain
the anisotropic bounds needed in the mixed proof. Put
\(\mathcal U=(\sqrt{N_1}-\sqrt{N_2})^2\asymp Ne^2\),
\(\Lambda=\mathcal U A^2/G\asymp NG\). On every separated short-box
piece the difference of roots divided by \(e\sqrt N\), and
\(\mathcal U/(Ne^2)\), have bounded fixed derivatives in these local
coordinates, with positive lower bounds after a smooth support cutoff.
The exact double-Poisson angular center
\(z_*=(p-\mathcal U)A/(2\Lambda)\) has bounded normalized derivatives
because \(p=N_3-N_4\asymp L\) and derivatives of p are \(O(L)\).
The normalized \(\Lambda\) derivatives are bounded as well.
The exact radial linearization factor from C3-339 is
\[
 \sigma=\frac{G}{4\mathcal U A\sqrt N}
 (\sqrt{N_3}+\sqrt{N_4}+\sqrt{\mathcal U})
 (p-\mathcal U+2\sqrt{\mathcal U N_4}).
\]
The first bracket is comparable to \(\sqrt N\), the second to \(Ne\),
and each retains that scale under local derivatives.
Thus \(\sigma\asymp1\) with uniformly bounded local derivatives
even for \(G\ll A\). In particular the change \(\tau=\sigma y\)
linearizes the radial phase exactly to
\[
 e\big(A\sqrt N\,\tau
   (\sqrt{N_3}-\sqrt{N_4}-\sqrt{N_1}+\sqrt{N_2})\big).
\]

The x-critical point and finite stationary action retain the same
normalized derivatives as in the earlier anisotropic proof:
\((R_2-R_1)/(G\sqrt N)\asymp\rho\) on the physical support, and the
homogeneous differences have bounded derivatives in the new local
coordinates because \(\partial_{N_i/L}\sqrt{N_i}=O(e\sqrt N)\).
At fixed \(N_i\), differentiation in the short factor \(k_i/K\)
hits only the small finite radical errors, of size
\(O(1/(AKG))\) after normalization by \(G\sqrt N\).
This remains true with further local product and normalized a,g
derivatives; it is polynomially smaller than \(\rho\).
Consequently each factorization-derivative block in the quotient
for \(x_*/B\) absorbs the corresponding inverse-\(\rho\) factor,
as in C3-339. All other derivatives cost at most \(\rho^{-1}\) per
order. The homogeneous factor of the difference-of-squares action
correction has size \(\asymp G\sqrt N\rho\) on support,
and is independent of the short factor at fixed product. Its pure
factorization derivatives therefore retain cost \(O_j(C_0)\),
with cost \(O(\rho^{-1})\) per additional other derivative.
The actual normalized label weights are smooth in the factorization
coordinates; this applies also to the self-dual transferred weights
with long factor \(n_i=N_i/k_i\), by the reviewed smooth critical
coordinate formulas there. No smoothness of an aggregated divisor
coefficient is being assumed.

The angular Gaussian shell proof retains these same anisotropic
derivatives because \(\Lambda\gg (C_0/\rho)^2\) and normalized
derivatives of its parameter and of \(z_*\) are bounded.
The exact radial change above does not worsen them.
Thus putting \(D_0=C_0/\rho\), the separated Fourier expansion on
each fixed enlarged seven-dimensional local box (four short product
coordinates, \(\tau\), two short factors) has coefficient absolute sum
\[
 O_\epsilon(X^\epsilon D_0^{5/2}C_0)
\]
by the same Parseval/Cauchy argument as in C3-339. Frequencies
in local product coordinates and \(\tau\) may be restricted to
\(W=D_0 X^\zeta\) with an arbitrarily small fixed \(\zeta>0\);
the factorization coordinates have the old \(C_0X^\zeta\) bound.
The modulation in a product coordinate is now its normalized
short-box coordinate, not \(N_i/N\). This will be handled exactly
in the ordinary B-process below. All τ modulation has modulus one.

## 3. Block-summed actual product fourths

On each short product interval collect the true factors
\(N_i=k_i n_i\) only after Fourier separation. The aggregate coefficient
at every positive \(N_i\) has absolute value \(O_\epsilon(X^\epsilon)\)
by the divisor bound, with all factorization and product modulations,
and bounded smooth cutoffs. The linear root phase has frequency
\(A\sqrt N\,\tau\). Expansion against a fixed smooth nonnegative
\(\tau\) cutoff gives a positive spacing bound with tolerance
\(1/(A\sqrt N)\), with rapid dyadic tails.
Apply (1) with \(S=N,\ e=G/A,\ R=A\).
Uniformly even over distinct allowed Fourier modulations for each block,
the sum of all local product fourth moments is at most
\[
 X^\epsilon N^2e\,Q_p,\qquad
 Q_p=1+\frac1{Ae}+\frac{Ne}{A}
      +\min(Ne^3,\sqrt{AN}\,e^4+\sqrt{N/A}).              \tag{3}
\]
The proof sums the positive spacing counts of all enlarged blocks;
a fixed quadruple lies in only O(1) such blocks, exactly as in §1.
This is a bound for genuine product weights with their actual
factorizations, not a smoothness assumption on those products.

## 4. Block-summed ordinary fourths by a local B-process

For the ordinary factors one may first use exactly (3), since their
coefficients have bounded modulus as well. For higher gaps an
improvement is obtained by Poisson in the ordinary root sum.

A separated ordinary factor on a length L interval centered at \(N_i^0\)
has the form
\[
 F_{i,\mu}(\tau)=\sum_{j}\chi_i((j-N_i^0)/L)
       e(A\sqrt N\,\tau\sqrt j+\mu(j-N_i^0)/L),
 \qquad |\mu|\lesssim W=D_0 X^\zeta.
\]
The support and scaled derivatives of \(\chi_i\) are uniform, with
j in a comparable positive N range. We need only the high-product
range beyond the earlier all-gap cutoff. There
\(N/A\gg W\) by a fixed power for small enough \(\zeta\), and hence
\(|\theta|=|\mu|/L=o(1)\).
Partition the compact positive τ interval into O(1/e) overlapping
smooth intervals of length comparable to e, with uniform scaled
derivatives and a positive majorizing sum. For each such τ interval,
Poisson in j has central duals u in a length \(O(G)\) interval about
\(A\sqrt N\,\tau_j/(2\sqrt{N_i^0})\) (enlarged by a fixed constant).
The normalized local stationary parameter is
\(\lambda=A L^2/N=ANe^2\gg1\), since \(G\ge1\) and \(N/A\gg1\).
The exact stationary point and action are
\[
 j_*=\frac{(A\sqrt N\,\tau)^2}{4(u-\theta)^2},\qquad
 \frac{(A\sqrt N\,\tau)^2}{4(u-\theta)}-\mu N_i^0/L .
\]
The constant term can be ignored in the fourth power; the shift
\(\theta\) is retained. All stationary amplitudes have scale
\(L/\sqrt\lambda=\sqrt{N/A}\); their derivatives in the
normalized τ interval variable are bounded after extracting this
factor because a change of size e in τ moves \(j_*\) by \(O(L)\).
The exact Gaussian expansion and smooth support-edge extension
give uniform remainder \(O(L\lambda^{-3/2})\) per central u.
Outside a fixed enlargement the normalized derivative is separated
at scale \(LG=\lambda\), increasing with remote dual displacement;
arbitrary smooth integration by parts sums these tails.
Since there are \(O(G)\) central u's (and \(G\ge1\)), total pointwise
remainder is \(O(\lambda^{-1/2})\). Its fourth power summed over
all i and integrated over the bounded τ range is
\(O(e^{-1}\lambda^{-2})\ll N^2 e\):
the ratio is at most \((A/N)^4\) from \(e\ge1/A\).

For the main fourth expansion, the τ interval has length e, so
rapid integration by parts in its normalized coordinate localizes
the difference of four reciprocals to scale \(1/(e A^2 N)=1/(A^2 L)\)
with Schwartz dyadic tails. Replacing shifted \(1/(u-\theta)\) by
ordinary \(1/u\) costs \(O(W/(A^2 L))\). Thus apply the reciprocal
version of (1) with \(S=A,\ e=G/A,\ R=L/W\), allowing dyadic enlarged
tolerances and fixed constants. Notice \(R\gg1\) in this high-product
range. No ordinary fourth estimate on a long interval was silently
reused on this short support.

The block multiplicity is important. For fixed n interval i, as the
τ interval varies, the central u midpoint moves monotonically by
steps comparable to \(Ae=G\). Consequently any fixed quadruple
of u's belongs to at most O(1) of these central intervals for that i;
the small modulation shift can be absorbed in the fixed enlargement.
There are \(O(1/e)\) possible i's. The length e of each τ integral
cancels this multiplicity. The prefactor from the fourth stationary
amplitude is \((N/A)^2\). Hence the aggregate ordinary fourth is
\[
 \sum_i \sup_{|\mu|\lesssim W}\int |F_{i,\mu}(\tau)|^4\,d\tau
 \ll_\epsilon X^\epsilon (N/A)^2\,\mathcal E_{1/x}(A,e,L/W)
       + O(e^{-1}\lambda^{-2})
 \ll_\epsilon X^\epsilon N^2 e\,Q_o,                       \tag{4}
\]
where the supremum may vary with i because the positive count with
the enlarged central/tolerance conditions is uniform for every
such choice. Here
\[
 Q_o=1+\frac{W}{Ne^2}+\frac{WA}{N}
   +\min\!\left(Ae^3,\sqrt{AN/W}\,e^{9/2}
                          +\sqrt{AW/(Ne)}\right).
\]
If desired replace \(Q_o\) by \(\min(Q_o,Q_p)\), taking the earlier
direct root argument, which does not assume large stationary parameter.
These formulas also retain exact integer reciprocal coincidences.

## 5. Mixed Hölder and the actual skew threshold

Each pair of short-box supports on one side occurs in a fixed finite
list of neighboring interval offsets. Use Hölder on the four separated
factors of each coefficient mode, then sum over all actual and
ordinary neighboring pairs. Cauchy over their \(O(1/e)\) possible
base intervals and (3)--(4) give
\[
 \sum_{\text{short pair boxes}}
  (E_{p,1}E_{p,2}E_{o,3}E_{o,4})^{1/4}
 \ll_\epsilon X^\epsilon \frac1e\sqrt{N^2e Q_p\,N^2e Q_o}
 =X^\epsilon N^2\sqrt{Q_p Q_o}.
\]
Here each pair's two factors can be majorized by the same fixed
enlarged interval of length O(L); all such intervals have bounded
overlap. The coefficient absolute norm is uniform per box as proved
in §2. Thus the same mixed transfer ratio as C3-339 is valid with
its final fourth-moment factor replaced by \(\sqrt{Q_p Q_o}\):
\[
 \mathcal R\ll_\epsilon X^\epsilon
       C_0^{5/2}\rho^{-13/6}\frac{y}{K}\sqrt{Q_p Q_o},
 \qquad y=N/A.
 \tag{5}
\]
We verify the original far-gap product cutoff on the following shorter
gap band as well:
\[
 \boxed{\quad G\le A^{13/17}\rho^{1/10},\qquad
 U=tBH\lesssim B K^{-1/3}\rho^{22/9}C_0^{-5/3}.\quad}       \tag{6}
\]
The same proof applies in the original radical covariance chart,
with \(U\) replaced by its actual long product factor scale.
For the intermediate determinant self-dual chart the prefactor and
target both divide by P, as already reviewed, giving (5) unchanged.

Set \(y_* =K^{2/3}\rho^{13/9} C_0^{-5/3}\); the second inequality
in (6) is \(y\lesssim y_*\). Fixed small margin constants in
these cutoffs can be used if necessary. Below the previous all-gap
cutoff the earlier proof already applies. Above it
\(y\gtrsim K^{1/2}\rho^{1/3}\gg W\) by a fixed power, uniformly
in the adjacent boxes. Thus all R and stationary parameter hypotheses
in the preceding steps hold.

First suppose \(e\le A^{-1/3}\). If \(Ne^2<W\), use the direct root
bounds on both sides: \(Ne^3\le W^{3/2}/\sqrt N\ll1\) and
\(Ne/A\le \sqrt{yW/A}\ll1\), so \(Q_p\ll1\).
Otherwise \(Q_o\ll1\) by its monotone-count term because
\(W/(Ne^2)\le1,\ WA/N\ll1,\ Ae^3\le1\), and
\(Q_p\ll 1+y\). In either case \(\sqrt{Q_p Q_o}\ll X^\epsilon\sqrt y\),
so (5) is within budget for \(y\lesssim y_*\).

Now take \(A^{-1/3}\le e\le A^{-4/17}\rho^{1/10}\).
The second-derivative estimates give
\[
 Q_p\ll \sqrt y+y e+A\sqrt y\,e^4,\qquad
 Q_o\ll 1+A\sqrt{y/W}\,e^{9/2}+\sqrt{W/(ye)} .
\]
Indeed \(1/(Ae)\le1,\ W/(Ne^2)\ll1,\ W/y\ll1\).
The product of these upper bounds times \(y^2\) is termwise
nondecreasing in y, since each exponent of y in the two bounds
is nonnegative on the first side and at least \(-1/2\) on the second.
It therefore suffices to prove \(Q_pQ_o\ll X^\epsilon y_*\)
at \(y=y_*\). These are nine elementary products:
- The products of \(\sqrt y\), \(ye\), \(A\sqrt y\,e^4\) with 1
  are at most O(y), using \(A e^4\le A^{1/17}\ll\sqrt{y_*}\).
- The products with \(A\sqrt{y/W}\,e^{9/2}\) are O(y), since
  \(A e^{9/2}\le A^{-1/17}\),
  \(A\sqrt{y/W}\,e^{11/2}\le A^{-5/17}K^{1/3}\ll1\),
  and \(A^2 e^{17/2}\le1\).
- The products with \(\sqrt{W/(ye)}\) are bounded respectively by
  \(\sqrt{W A^{1/3}}\), \(\sqrt{Wye}\), and
  \(A\sqrt W\,e^{7/2}\). The middle is O(y) since \(W\ll y\).
  For the first the squared ratio to \(y_*^2\), using
  \(C_0\lesssim\rho^{-1/3}\), is at most
  \[
     X^\zeta A^{1/3}K^{-4/3}\rho^{-16/3}
       =O(X^\zeta T^{-1/3+29\delta/9}).
  \]
  Its worst T exponent on \(0\le\delta\le1/10\) is \(-1/90\).
  For the third the ratio to \(y_*\) is at most
  \[
    X^{\zeta/2} A^{3/17}K^{-2/3}\rho^{-139/60}.
  \]
  Its worst T exponent is
  \(-7/51+(139/60-8/9-3/17)/10<-0.012\),
  using \(A=T^{3-\delta},K=T^{1+4\delta/3}\).
  Both are strict power margins after taking \(\zeta\) small.
  The elementary bound \(A^{1/17}\ll\sqrt y_*\) above
  also has a fixed power margin over these same boxes.

This proves (6) uniformly at the full earlier far-gap U threshold.
At balance the new band is \(G\le A^{13/17}=T^{39/17}\) with
\(U\lesssim T^{8/3}\), in addition to the already controlled
genuinely far \(G\asymp A\). It does not control all intermediate gaps
between this range and \(G\asymp A\), nor the generic top U or the
global endpoint. No sharp determinant t boundaries or arbitrary
post-Poisson arithmetic masks have been transferred.

Independent mathematical arithmetic cross-check completed: localized spacing derivatives, Fejér average, local stationary weights, block multiplicities, and all nine skew products passed within the stated scope. This is an internal AI mathematical review, not human peer review.


## 6. Asymmetric subblocks sharpen the covered gap band

The short-box Fourier argument need not use the same box widths on
both sides, nor boxes as large as the stationary difference scale
\(L=Ne\). This gives a further restricted extension at the SAME
far-product cutoff, now
\[
 \boxed{\quad G\lesssim A^{3/4}y_*^{1/8}
       =A^{3/4}K^{1/12}\rho^{13/72}C_0^{-5/24},\qquad
 y_* =K^{2/3}\rho^{13/9}C_0^{-5/3}.\quad}                    \tag{7}
\]
At balance this is \(G\lesssim T^{7/3}\); a uniform worst-outer
adjacent cutoff is \(T^{7/3-8\delta/9}\).
The base block width in §§2--5 and the actual stationary difference
scale must be distinguished in this refinement.

For any two smaller width fractions \(b_p,b_o\) with
\(1/A\lesssim b_p,b_o\le e\), partition the four product coordinates
into intervals of lengths \(N b_p\) (actual products) and \(N b_o\)
(ordinary labels). The normalized coefficient derivatives in §2
do not increase on these subboxes: differentiating its product
coordinates rescales the earlier derivatives by \(b_p/e\le1\) or
\(b_o/e\le1\); all stationary angular/radial scale formulas still
use the original e from \(|N_1-N_2|,|N_3-N_4|\asymp Ne\).
The smooth cutoffs to the subboxes have uniformly bounded derivatives
in their own normalized coordinates. Hence the identical
\(D_0^{5/2}C_0\) separated Fourier bound holds, with the root phases
unchanged. Use §§3--4 with the box-width parameter \(b_p\) or \(b_o\)
in place of e, including the ordinary τ partition at length \(b_o\).
In the high-product range the same stationary parameter and modulation
conditions hold, since each width is at least \(1/A\).
Denote their moment factors by \(Q_p(b_p)\), \(Q_o(b_o)\).

For each subinterval of the first label on a side the other label
can now lie in \(O(1+e/b)\) intervals, because their actual difference
has scale \(Ne\). This factor, not just O(1), must be included.
The sum over paired boxes on that side is bounded by
\[
 \sum_{(i,i')\ {\rm near\ at\ scale}\ Ne}
       (E_i E_{i'})^{1/4}
 \ll (e/b)\sum_i E_i^{1/2}
 \ll X^\epsilon (e/b) N\sqrt{Q(b)}.
\]
The first inequality follows by applying \(2rs\le r^2+s^2\) to
the two fourth roots and noting each index has \(O(e/b)\) neighbors;
the second follows by Cauchy over \(O(1/b)\) intervals and their
block-summed fourth bounds. These estimates are valid for the
uniform positive upper bounds of §§3--4, regardless of the
factorizations and Fourier modes of each box. The total mixed
integral factor is consequently bounded by
\[
 N^2\,\frac{e^2}{b_p b_o}\sqrt{Q_p(b_p)Q_o(b_o)} .           \tag{8}
\]
This keeps the full loss from extra neighboring boxes.

It remains only to consider \(e>A^{-4/17}\rho^{1/10}\), because
§5 already covers smaller gaps at the stated far product cutoff.
In this range \(e>A^{-1/4}\) by a fixed power uniformly in the
adjacent boxes, since \(A^{1/68}\rho^{1/10}\) grows.
Choose
\[
 b_p=A^{-1/4},\qquad b_o=\min\left(e,z_o\right),
 \qquad z_o=(W/(Ay))^{1/5}=(W/N)^{1/5}.
\]
Both fractions are at least \(1/A\) in the present high-product
range; \(b_p\le e\) as just checked. Formula (3) gives
\[
 Q_p(b_p)\ll \sqrt y,\qquad
 \sqrt{Q_p(b_p)}/b_p\ll A^{1/4} y^{1/4}.
\]
Indeed the second-derivative term \(A\sqrt y\,b_p^4=\sqrt y\),
and \(yb_p\le\sqrt y\) since \(y\lesssim y_*\le K^{2/3}\ll \sqrt A\).

Throughout the high-product range ending at \(y_*\), one has
\(y\ll W A^{1/4}\) by a fixed power: for \(W\ge C_0/\rho\) the ratio
at \(y_*\) is at most
\(K^{2/3}A^{-1/4}\rho^{22/9}\), whose T exponent is strictly negative.
Thus \(z_o\ge A^{-1/4}\) up to fixed constants and
\(\sqrt A\,z_o^2\gtrsim1\).
At \(b_o=z_o\), the two second-derivative terms in (4) coincide:
\[
 A\sqrt{y/W}\,z_o^{9/2}
    =\sqrt{W/(yz_o)}=\sqrt A\,z_o^2.
\]
Also \(W/(Nz_o^2)=z_o^3\) and \(W/y\ll1\).
It follows that \(\sqrt{Q_o(z_o)}/z_o\ll A^{1/4}\).
If \(e\ge z_o\), (8) therefore has loss relative to \(N^2\) at most
\[
 e^2 A^{1/2}y^{1/4}.
\]
In (5) the normalized ratio with this loss is monotone in y,
so evaluating at \(y_*\) suffices; for
\(e\lesssim A^{-1/4}y_*^{1/8}\) the loss is at most \(\sqrt{y_*}\),
as required by the far-product budget.

If \(A^{-4/17}\rho^{1/10}<e<z_o\), the ordinary side uses \(b_o=e\)
with no extra neighboring-box factor. Here \(W/(Ne^2)\ll1\)
because \(e>A^{-1/3}\) by a fixed power and \(y\gg W\).
Its second-derivative term \(A\sqrt{y/W}\,e^{9/2}\)
is smaller than \(\sqrt{W/(ye)}\) because \(e<z_o\), and the
latter is at least one by the preceding comparison at \(z_o\).
Thus \(Q_o(e)\ll\sqrt{W/(ye)}\), and (8) has loss at most
\[
 A^{1/4}W^{1/4} e^{3/4}
 \le A^{1/10}W^{2/5} y^{-3/20}\ll \sqrt y.
\]
The last inequality follows from
\(y\gg A^{2/13}W^{8/13}\).
Indeed above the old all-gap lower cutoff
\(y\gtrsim K^{1/2}\rho^{1/3}\); hence
\[
 \frac{A^{2/13}W^{8/13}}{K^{1/2}\rho^{1/3}}
 \ \lesssim X^{8\zeta/13} A^{2/13} K^{-1/2}\rho^{-15/13}
 =O(X^{8\zeta/13}T^{-1/26+\delta/3}),
\]
uniformly a strict power saving for \(\delta\le1/10\) and small
enough fixed \(\zeta\). This bridges the smaller observed gap case
without assuming the optimal ordinary block width lies inside the
stationary difference interval.

Combining with §5 proves (7); its gap cutoff is strictly larger
than \(A^{13/17}\rho^{1/10}\) by a fixed power (use
\(y_*\ge K^{2/3}\rho^2\)).
All actual factorization coefficients and stationary weight derivatives
remain within the already verified short-box hypotheses; only positive
block-count and neighbor multiplicities have changed. This is not a
new all-gap result and still gives the far-product cutoff, not generic
top-product control. Independent mathematical arithmetic cross-check passed the asymmetric neighbor multiplicities, both block optimizations and the bridge inequality uniformly in the stated adjacent boxes. This is an internal AI review.


## 7. Phase-compatible subboxes remove one neighbor factor

There is a further useful improvement of the subbox accounting in
§6, based on the exact linear radial phase rather than a new spacing
inequality. It gives the same far product cutoff on the band
\[
 \boxed{\quad G\lesssim A^{7/10}K^{3/10}
                \rho^{17/20}C_0^{-19/20},
 \qquad U\lesssim B K^{-1/3}\rho^{22/9}C_0^{-5/3}.\quad}      \tag{9}
\]
At balance the gap cutoff is \(T^{12/5}\), and the worst adjacent
outer-dyad bound is \(T^{12/5-22\delta/15}\).

Indeed, retain the short width fractions \(b_p,b_o\) of §6 and their
partition into neighboring pair boxes. Before Fourier separating any
of their weights, consider the differences of square roots at their
fixed block centers, on the actual and the ordinary pair. If these
two center differences differ by more than a sufficiently large
fixed constant times \(\max(b_p,b_o)\sqrt N\), then on the whole
enlarged four-box support the exact linear residual \(R_*\) has
magnitude \(\gg\max(b_p,b_o)\sqrt N\). This follows directly from
the first derivative of the square root on a comparable N range.
The radial phase \(A\sqrt N\,\tau R_*\) then has τ-derivative
of size \(\gg AN\max(b_p,b_o)\), at least a fixed multiple of N,
since both widths are at least \(1/A\).
The checked smooth radial weight has τ derivative bounds \(O_j(D_0^j)\),
and \(N\gg D_0\) by a fixed power. Smooth integration by parts in τ
at sufficiently high order makes the aggregate of all such
incompatible boxes negligible, even after the polynomially many
labels, boxes and prefactors. This discards entire smooth boxes
according to their fixed centers only; it introduces no discontinuous
mask on the individual labels of a retained box.

Now suppose \(b_p\le b_o\). Among the retained compatible boxes,
fix one actual-side interval. Its actual partner has \(O(e/b_p)\)
possibilities; choose the first ordinary interval in \(O(1/b_o)\)
ways. The remaining ordinary partner must place its root difference
within \(O(b_o\sqrt N)\) of the specified actual difference.
Monotonicity, and grid spacing \(\asymp b_o\sqrt N\) of the square
root of its block centers, leave only \(O(1)\) choices.
Thus the degree of any fixed actual interval, in either of its two
positions, is \(O(e/(b_p b_o))\).
Conversely fix an ordinary interval, choose its ordinary partner
in \(O(e/b_o)\) ways and the first actual interval in \(O(1/b_p)\)
ways. The final actual interval now has \(O(b_o/b_p)\) possibilities
at the tolerance \(b_o\sqrt N\). The degree of either fixed
ordinary position is \(O(e/b_p^2)\).

For each compatible box sum its separated Fourier modes as before,
using the coefficient norm and the four corresponding positive
fourth-moment bounds. Hölder over the set of compatible box
quadruples (one fourth-power summation for each of the four
positions) uses the preceding degree bounds. In place of (8) it
gives the sharper mixed factor
\[
 \begin{split}
 &\left(\frac{e}{b_p b_o}\sum_i E_{p,i}\right)^{1/2}
  \left(\frac{e}{b_p^2}\sum_j E_{o,j}\right)^{1/2}\\
 &\hspace{15mm}\ll_\epsilon
    X^\epsilon N^2\,\frac{e}{b_p}\sqrt{Q_p(b_p)Q_o(b_o)} .
 \end{split}                                               \tag{10}
\]
Uniform local moment bounds allow each box's Fourier mode to vary
independently; no equality of their coefficients is assumed.
The symmetric case has denominator \(\min(b_p,b_o)\).
This is a genuine removal of one neighbor factor by phase
compatibility, independent of arithmetic cancellation in the
unweighted spacing counts.

To apply (10), the band already proved in §6 may be kept. In the
remaining band use \(b_p=A^{-1/4}\), \(b_o=\min(e,z_o)\),
\(z_o=(W/N)^{1/5}\), as before. We have \(b_p\le b_o\):
\(e>A^{-4/17}\rho^{1/10}>A^{-1/4}\) by a fixed power, while
\(z_o\ge A^{-1/4}\) since \(y\lesssim W A^{1/4}\).
For \(e<z_o\), the prior bridge estimate of §6 is unchanged
(\(b_o=e\), so its previous product of the two neighbor factors
was already \(e/b_p\)); it fits the entire specified upper product
range.

For \(e\ge z_o\), the same checked optimal moment estimates
\(Q_p(b_p)\ll\sqrt y\), \(Q_o(z_o)\ll\sqrt A z_o^2\) give in (10)
loss at most
\[
 \frac{e}{A^{-1/4}}y^{1/4}A^{1/4}z_o
   =e A^{3/10}W^{1/5}y^{1/20}.
\]
In the normalized ratio (5) this increases monotonically with y.
Evaluate at \(y_*=K^{2/3}\rho^{13/9}C_0^{-5/3}\).
It is at the required loss \(\sqrt{y_*}\) provided
\(e\lesssim A^{-3/10}D_0^{-1/5}y_*^{9/20}\),
where replacing \(W=D_0X^\zeta\) by \(D_0\) costs only an absorbed
\(X^{\zeta/5}\). Multiplying by A simplifies this cutoff exactly
to (9). This gap bound exceeds the cutoff in §6 by a fixed power
even at maximal adjacent \(C_0\): their ratio is at least
\(A^{-1/20}K^{13/60}\rho^{11/12}\), whose T exponent is
\(1/15-26\delta/45\ge2/225>0\).
As before these are common smooth t dyads and the actual product
weights are retained throughout. The incompatible-box argument
does not estimate the generic top product range or the remaining
intermediate gap band. Independent arithmetic mathematical cross-check passed the radial integration, compatible-box degree estimates, Hölder transfer and skew cutoff comparison. Internal AI review only.
