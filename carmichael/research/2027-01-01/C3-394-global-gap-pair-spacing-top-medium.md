# Global comparable-gap pair spacing and the highest-product medium-gap sector

January 1, 2027. A pair spacing estimate retaining both actual positive gap scales, but allowing their base labels to lie anywhere in their comparable intervals. This differs from the earlier same-short-block localized spacing proof. Keeping the product and ordinary sums as pairs already improves the highest-product gap sector, and applying the count directly to the previously audited signed double-Poisson radial shells avoids the global Fourier coefficient cost entirely. No assertion is made for the remaining generic larger gaps.

## 1. An overlooked corollary of the previous localized theorem

We first distinguish an existing consequence from the new argument below. In the high product range of C3-372/C3-377, let
\[
 e=G/A,\quad N=U_{\rm outer}K,\quad y=N/A,\quad D=\rho^{-1},\quad W=D X^\zeta,\qquad y\gg W,
\]
with \(\zeta>0\) arbitrarily small. The previously independently checked short-box fourth counts have factors
\[
 \begin{split}
 Q_p&=1+(Ae)^{-1}+ye+
           \min(Ne^3,\sqrt{AN}e^4+\sqrt{N/A}),\\
 Q_o&=1+\frac{W}{Ne^2}+\frac{W}{y}
    +\min(Ae^3,\sqrt{AN/W}e^{9/2}+\sqrt{W/(ye)}).
 \end{split}
\]
For the ordinary side one may also take the direct root bound \(Q_p\). These underlying moment formulas preceding the numerical cutoffs in C3-372 require the high-range condition \(y\gg W\), the true factorization and smooth separated weights; they do not require the later far-product cutoff used to choose a specified gap band. C3-377 verifies the refined weight budget \(D\) and short-factor derivative scale one. Thus for \(1/A\le e\lesssim N^{-1/3}\) both factors are \(O(X^\epsilon)\). Indeed \((Ae)^{-1}\le1\), \(Ne^3\ll1\), and
\(ye\le N^{2/3}/A\ll1\) uniformly on the adjacent scales \(N\lesssim BK\), since its T exponent is at most \(-1/3+17\delta/9<0\). If \(Ne^2\lesssim W\) use the direct \(Q_p\) on the ordinary side. Otherwise the first two nonconstant terms of \(Q_o\) are bounded and \(Ae^3\lesssim A/N\ll1\).

The same block aggregation and refined Fourier coefficient cost \(D^{5/2}\) thus give normalized outer ratio \(O(X^\epsilon\rho^{-19/6}P'/P)\), with \(P'=N\rho^2,\ P\asymp C_0 B K\rho^2\). This proves the localized diagonal sector at the highest product scale on exact balance, \(G\lesssim A N^{-1/3}=K^{5/3}\) there, and on adjacent rays whenever \(U_{\rm outer}\lesssim B C_0\rho^{19/6}\). It is a previously overlooked corollary of the old localized moment formulas, not a new consequence of the recent continuous modulation average. We will reach a larger gap range by a different count.

## 2. Global pair-gap near spacing

Let \(n,m\) range over fixed comparable positive \(N\)-intervals, not necessarily close to each other. Let \(h,k\) be positive integers in comparable \(L\)-intervals \(h,k\asymp L\). Assume \(1\le L\le c_0N\), with \(c_0>0\) sufficiently small for the fixed comparability constants, and \(R\ge1\). Count
\[
 \left|\sqrt{n+h}-\sqrt n-\sqrt{m+k}+\sqrt m\right|
      \le \frac{c_1}{R\sqrt N}.                         \tag{1}
\]
We prove the uniform bound (all parameters of polynomial height)
\[
 \boxed{\displaystyle
 E_{\rm pair}(N,L,R)\ll_\epsilon X^\epsilon
    \left(NL+\frac{N^2L}{R}
           +\frac{\sqrt R L^{7/2}}{N}
           +N^2\sqrt{L/R}\right).}                        \tag{2}
\]
The comparability constants and the fixed \(c_1\) affect only constants. No closeness condition is imposed between the two base labels.

For \(h=k\), the derivative of \(x\mapsto \sqrt{x+h}-\sqrt x\) on the positive comparable base range has fixed sign and magnitude \(\asymp h/N^{3/2}\). By the mean-value theorem (1) forces \(|n-m|\ll N/(Rh)\). Summing over \(n\) and \(h\asymp L\) costs \(O(NL+N^2/R)\), covered by (2).

Now fix \(h\ne k\) and put \(r=|k-h|\), \(1\le r\lesssim L\). Set \(\delta(n)=\sqrt{n+h}-\sqrt n\), and solve the exact real equality at the center
\[
 m_*(n)=\frac{(k-\delta(n)^2)^2}{4\delta(n)^2},
 \qquad m_*(n)-n=\frac{k^2-h^2}{4\delta(n)^2}-\frac{k-h}{2}.
\]
Because \(h,k\asymp L\le c_0N\), the choice of a fixed small \(c_0\) guarantees \(\delta(n)^2<k\) by a fixed relative margin. This center solves the positive-root equation and is comparable to \(N\) uniformly even if it falls outside the original \(m\)-cutoff. Monotonicity and the derivative estimate on an enlarged positive comparable interval imply
\[
 |m-m_*(n)|\ll \eta,\qquad \eta=\frac{N}{RL}.             \tag{3}
\]
If \(\eta\) exceeds a small fixed positive constant, the trivial count \(O(N(1+\eta))\ll N\eta=N^2/(RL)\) for this pair of gaps suffices.

Otherwise let \(f(n)=m_*(n)-n\). The exact identity
\[
  \delta(n)^{-2}=\frac{2n+h+2\sqrt{n(n+h)}}{h^2}
\]
gives
\[
 f''(n)=-\frac{k^2-h^2}{8[n(n+h)]^{3/2}},
 \qquad |f''(n)|\asymp r L/N^3
\]
with fixed sign. This is the same exact curvature used in the earlier local spacing argument, but the base interval here is the entire comparable \(N\)-range, not a single common \(L\)-block. The bound does not require \(r\ll L^2/N\).

For each \(n\), (3) has \(O(1)\) integer \(m\) possibilities and forces \(\|f(n)\|\ll\eta\). Majorize the latter by \(O(Q^{-1}\mathcal F_Q(f(n)))\), where \(Q\asymp\eta^{-1}=RL/N\) has a sufficiently small fixed constant and is at least two; \(\mathcal F_Q(x)=Q^{-1}|\sum_{v=1}^Q e(vx)|^2\) is a positive Fejér kernel, of size \(\gg Q\) on the required interval. If the fixed constant choice gives \(Q<2\), the preceding trivial estimate covers it. Ordinary second derivative van der Corput on a comparable \(N\)-interval gives, for \(1\le v<Q\),
\[
 \left|\sum_n e(v f(n))\right|
 \ll \sqrt{v r L/N}+\sqrt{N^3/(v r L)}.
\]
The interval can be enlarged to a fixed comparable one; all derivatives are uniform there. No arithmetic subset is summed in this step. Summing its absolute bounds with the Fejér coefficients and dividing by \(Q\), including the \(v=0\) term, gives per \(h,k\)
\[
 \ll \frac{N^2}{RL}+\frac{L\sqrt{Rr}}{N}
                      +\frac{N^2}{L\sqrt{Rr}}.           \tag{4}
\]
The first term also covers the small bandwidth case. There are \(O(L)\) choices of \(h\), at most two choices of \(k\) for each \(r\lesssim L\), and \(\sum_{r\le CL}\sqrt r\ll L^{3/2}\), \(\sum_{r\le CL}r^{-1/2}\ll\sqrt L\). Summing (4) and the equal-gap bound proves (2). Enlarging the tolerance in (1) by \(2^b\) replaces \(R\) by \(R/2^b\), and the right side increases by at most a factor \(2^b\) when \(R/2^b\gg1\). If \(R\) grows by a power of X, subsequent shells can be bounded by the polynomial trivial count and arbitrary Schwartz decay.

## 3. Keeping the global Fourier factors as pairs (a first transfer)

Use the actual smooth global base-gap stationary chart C3-377. Its seven normalized coordinates are the two pairs of base and gap \((N_2/N,(N_1-N_2)/L)\), \((N_4/N,(N_3-N_4)/L)\), the compact radial variable \(\tau\asymp1\), and the two true short factors \(k_1/K,k_2/K\). Here \(L=Ne=NG/A\) is the actual gap scale and both differences are positive and comparable to \(L\). The exact radial phase is
\[
 e\left(A\sqrt N\,\tau
    [\,\sqrt{N_3}-\sqrt{N_4}-\sqrt{N_1}+\sqrt{N_2}\,]\right).
\]
Its smooth coefficient in these coordinates has normalized derivative scale \(D=\rho^{-1}\) in the first five coordinates and scale one in the last two at fixed products. All of this is the reviewed C3-377 statement, including its exact finite-digit phase treatment and all actual factorization labels.

Perform the same compact-box Fourier expansion with coefficient absolute sum \(O_\epsilon(X^\epsilon D^{5/2})\). This time *do not* invert either gap cutoff into a separate continuous modulation and do not split each of the pairs into two independent root sums. For every retained Fourier mode, the integral is a product of two pair sums times a unit-modulus \(\tau\)-mode and fixed smooth \(\tau\)-cutoff. For the actual product pair the summation labels are \(N_i=k_i n_i\) with their true factorization choices. After collecting these choices the coefficient of each ordered pair \((N_1,N_2)\) is \(O_\epsilon(X^\epsilon)\) by the elementary divisor bound. It includes both base and gap Fourier modulations, their fixed compact cutoffs, the two short-factor modulations and their cutoffs. No smoothness of the collected coefficient in the integer product coordinates is assumed. In particular it is independent of \(\tau\) after separation, exactly as needed for Fourier integration. The ordinary pair \((N_3,N_4)\) has bounded coefficients with its own base and gap modes and compact cutoffs. Both pair supports retain positive difference comparable to \(L\). Interchanging finite sums and the \(\tau\) integral is harmless.

Cauchy in \(\tau\) gives the geometric mean of their squared \(L^2\) norms. Expand each squared norm against an enlarged fixed smooth nonnegative cutoff. Integration by parts in \(\tau\) gives rapid decay away from (1) with \(R=A\). Thus (2) bounds each squared norm by \(X^\epsilon E_{\rm pair}(N,L,A)\), with the same tolerances and dyadic shells; arbitrary bounded additional Fourier phases in their coefficients do not alter the positive upper count. The full separated mixed integral before the already established common amplitude is at most \(O_\epsilon(X^\epsilon D^{5/2} E_{\rm pair}(N,L,A))\). In particular it is \(O_\epsilon(X^\epsilon D^{5/2}N^2)\) whenever
\[
 L\lesssim\min\left(A,(N^3/\sqrt A)^{2/7}\right).
\]
This pair transfer alone reaches \(G\lesssim K^2\) at highest exact balance. It does not claim a pointwise diagonal fourth of an individual product factor, nor a pointwise inference from the continuous modulation average C3-393. We give a stronger transfer next.

## 4. Direct radial-shell transfer avoids Fourier mode count

In C3-337's previously audited signed double-Poisson angular/radial chart, the positive gap scales \(h=N_1-N_2,\ k=p=N_3-N_4\) are both \(\asymp L\). The exact radial residual is
\(\kappa=(p-\mathcal U)^2/(4\mathcal U)-n\),
where \(\mathcal U=(\sqrt{N_1}-\sqrt{N_2})^2\asymp Ne^2\) and \(N_4=n\). Its radial bound after the exact integrated angular Gaussian is
\[
   \ll_J \frac{AG}{\sqrt{NG}}\,(1+G|\kappa|/D)^{-J}.
\]
This uses the *refined* jointly verified derivative budget \(D=\rho^{-1}\), valid for the self-dual intermediate smooth determinant chart according to C3-377 §1. In particular this earlier radial bound with \(D\) in place of the old \(D_0=C_0/\rho\) is explicitly among the consequences there. The Gaussian parameter \(NG\gg D^2\) on the high range, the remaining finite-digit action stays in the smooth weight with that derivative budget, and all earlier nonstationary, small product/gap and error parts are unchanged. This proof does not require Fourier separation in seven variables.

On the shell \(|\kappa|\lesssim 2^b D/G\), with \(|\kappa|\le cN\), the exact equality
\(\sqrt{\mathcal U}=\sqrt{n+p+\kappa}-\sqrt{n+\kappa}\)
and the mean-value theorem give
\[
 |\sqrt{N_3}-\sqrt{N_4}-\sqrt{N_1}+\sqrt{N_2}|
       \ll 2^b D/(A\sqrt N).
\]
The conversion and treatment of larger \(|\kappa|\) are precisely those checked in C3-337. Sum the actual radial and product labels by (2), with \(R=A/D=A\rho\), changed to \(R/2^b\) on the b-th shell. The map from the two product labels and the two radial labels \((p,n)\) into the ordered four positive integers is injective. Each true product factorization has divisor multiplicity \(X^\epsilon\); their bounded actual weights need not be separated. The sign choice corresponds to the positive ordered actual gaps as in that chart (conjugation covers the other order). Since \(R\) grows by a fixed power, the dyadic shell decay sums (2) with factor \(X^\epsilon\), and the tails where \(R/2^b\) is no longer large use the earlier polynomial count and enough decay. This proves the shell count without any separate Fourier coefficients or a further \(D^{5/2}\) factor.

The common amplitude and target transfer are unchanged from C3-337 and its independently checked self-dual intermediate extension C3-368. In that transfer after both stationary stages the factor multiplying a four-label count is proportional to \((H^2/B)A/(\rho N)\) in the radical covariance chart, and both it and the target divide by the same factor in the self-dual chart. A count \(N^2\) thus gives ratio \(\rho^{-2/3}P'/P\), with \(P'=N\rho^2,\ P\asymp C_0 BK\rho^2\). Substituting (2) and retaining its actual size rather than adding a fictitious diagonal \(N^2\), the rigorous normalized bound is
\[
 \boxed{\displaystyle
 \mathcal R\ll_\epsilon X^\epsilon \rho^{-2/3}(P'/P)
 \left[e+z+\sqrt z+\frac{R^4}{N^3}z^{7/2}\right],
 \quad R=A\rho,\quad L=Ne,\quad z=L/R.}                    \tag{5}
\]
It applies on the high product/gap range \(L\gg1,\ L\le c_0 N\) with the entire actual smooth gap dyad retained. Earlier known estimates handle the small discarded ranges as before. Equation (5) is a positive estimate only *after* the signed stationary Poisson reduction. Nothing is inferred for arbitrary sub-selections of the original t chart.

For instance, a diagonal-sized count follows whenever \(L\lesssim\min(R,(N^3/\sqrt R)^{2/7})\). This then meets the full outer ratio for \(U_{\rm outer}\lesssim B C_0\rho^{2/3}\), improving the more restricted adjacent cutoff that included Fourier coefficient loss.

## 5. Genuine highest-product extension on the adjacent rays

At \(U_{\rm outer}\asymp B\), one has \(N\asymp BK\), \(P'/P\asymp C_0^{-1}\) and
\[
 R^4/N^3\asymp B\rho^8/K^3=T^{-12\delta}\lesssim1
\]
on the named adjacent rays \(A=T^{3-\delta}, B=T^3,K=T^{1+4\delta/3},\rho=T^{-\delta}\), \(0\le\delta\le1/10\). Also \(e=zR/N\ll z\). The endpoint follows directly from (5) whenever
\[
 z\lesssim C_0^2\rho^{4/3}
 \quad\Longleftrightarrow\quad
 \boxed{\displaystyle G\lesssim (B/K) C_0^2\rho^{13/3}.}   \tag{6}
\]
Indeed \(C_0\lesssim\rho^{-1/3}\) implies \(z\lesssim1\) and the bracket in (5) is \(O(\sqrt z)\). Thus it is at most \(O(C_0\rho^{2/3})\), precisely the required compensating factor. All gap comparability and \(L/N\ll1\) requirements hold by a fixed power at this cutoff. In particular, at exact balance the highest determinant scale \(U_{\rm outer}\asymp B\) now includes *every* actual gap dyad \(G\lesssim K^2\) (equivalently \(G\lesssim T^2\)). Uniformly for all \(0\le\delta\le1/10\) and \(C_0\gtrsim1\), (6) at the highest dyad includes \(G\lesssim T^{2-17\delta/3}\). It is strictly larger than the previously overlooked localized and continuous modulation small-gap conclusions at that dyad. It is not a claim for \(G\asymp A\); at exact balance a power gap between \(K^2\) and \(A=K^3\) remains. No generic endpoint or global C3 upper bound is asserted.

Three independent mathematical cross-checks passed the previous localized corollary, global comparable-gap count, actual pair transfer and direct radial-shell normalization; strongest adjacent extension is valid in the stated smooth chart. Internal AI review only; larger gaps remain open.


## 6. Why the positive pair-density boundary is scale-natural (a diagnostic)

This count has a sharp structural obstruction to removing its \(N^2L/R\) term by *positive self-pair spacing* alone, even for true smooth rectangular product labels. Consider a fixed interior rectangular positive factor weight on \(k\asymp K,n\asymp U\), with \(N=UK\), nonnegative and bounded below on smaller interior intervals. Choose one still smaller interior product range, with fixed margins from all factor-window boundaries for short factors in a fixed subinterval of their interior range. When \(C K\le L\le c N\), with \(C\) sufficiently large and \(c\) sufficiently small fixed constants, each of \(\asymp N\) first factor labels in the smaller interior rectangle has \(\asymp L\) possible second factor labels in the enlarged rectangle such that their positive product difference lies in a fixed subinterval of \([L,2L]\): each of \(\asymp K\) chosen short factors has an interval of \(\asymp L/K\) admissible positive integer long labels, by solving the product window. The fixed interior margins guarantee these intervals remain within the long-factor window. Thus the actual positive weighted pair mass (counting all true factorization labels, not artificial integer coefficients) is \(\asymp NL\).

Their root differences lie in one interval of length \(O(L/\sqrt N)\). Partition this interval into \(O(RL)\) bins of width at most \(1/(R\sqrt N)\). Cauchy--Schwarz on the nonnegative weighted bin masses gives the actual near-difference self-count lower bound
\[
 \sum_{\substack{\text{two such actual positive product pairs}\\
                 |\text{root difference}_1-\text{root difference}_2|
                     \le 1/(R\sqrt N)}}
        \text{product of their positive weights}
       \gg \frac{(NL)^2}{RL}=\frac{N^2L}{R}.
\]
This is not a lower bound for a high-frequency signed covariance, and does not assert overlap with an arbitrary different ordinary-pair support. It demonstrates why a uniformly diagonal positive self-pair count for these genuine rectangular factors cannot hold for \(L/R\) power-large. It also explains the scale-natural balance limit \(G\asymp K^2\) of the new diagonal sector, since \(R=A\), \(N=AK\), and \(L=NG/A=KG\) there. Going materially beyond that boundary at top scale calls for genuinely signed cancellation or a stronger mixed transfer, not merely a sharper absolute root-spacing estimate.

The upper bound in §§1–5 was independently cross-checked. The positive-density lower bound was also independently recovered in review. The diagnostic above is kept separate from the signed upper bound.
