# A43. Actual conditional cofactor ramps at the critical half-divisor boundary

**Status.** We extend the real B42/D13 short first moment to the **critical half-scale conditional on arbitrary fixed polynomial marker tuples**, with a quantitative logarithmic modulus. The analytic input is ordinary Bombieri–Vinogradov strictly below the half-level, D9's true all-order box upper bound and D11's uniform angular \(L^1\) modulus across the boundary. The resulting unsigned cofactor first moments yield actual signed *active-divisor* marker constraints and a new exact relation between the even center layers and the odd/even cofactor first moments. This is unconditional (with the stated ordinary BV/D9/D11 inputs); it does not give the unknown cofactor parity sign, and F12's three-to-two trade still preserves the angular leading constraints whose selected union has exponent at most one half.

## 1. Conditional boundary theorem

Fix even \(N\), \(L=\log N,\ell=\log L\), a central fixed interval \(I\subset[cN,(1-c)N]\), and \(P=N-n\). All displayed interval estimates are uniform in the subinterval \(I\) at absolute, not short-relative, precision. Fix \(r\ge1\) and disjoint prime exponent boxes
\[
 {\cal D}=\{u=p_1\cdots p_r:p_i\in[N^{a_i},N^{b_i}]\cap\mathbb P,\
       p_i\nmid N\},\quad 0<a_i<b_i,\quad B=\sum_i b_i<1/2 .
\]
The tuple is labeled by its disjoint boxes; thus factors are distinct and each product labels at most one tuple. Let \(\xi(u)\) be a uniformly bounded complex weight, allowed to depend on \(N\). On \(P\le N\) the number of such tuples dividing \(P\) is bounded by a fixed constant depending on the lower exponents and \(r\). For \(u|P\) squarefree set \(h=P/u\) and
\[
 g(P,u)=\tfrac12\log P-\log u,\qquad
 F_t(h)=\sum_{d|h}\mu(d)(t-\log d)_+ .
\]
The cofactor exceeds one on our central interval.

Use the full rough support \(\mathcal A=\{(P,N)=1,\ P^->y\}\) with \(y=\exp(L^\sigma)\), fixed \(0<\sigma<1\). One may additionally impose the original fixed-few-mark avoidance condition of B26/B42/D13 whenever it is expressed as a finite signed combination of avoidance masks on primes \(\le\exp(L^\vartheta)\), \(\sigma\le\vartheta<1\), with total absolute coefficient weight \(L^{O(1)}\) and net coefficient sum one. We prove this more general assertion under exactly that representation; no signed prime comparison is needed. Indeed the fixed-few-mark indicator has this representation via the finite occupied-set inclusion–exclusion (the coefficient sum is one on integers avoiding all marked primes), and combining with roughness just takes the union of the avoidance prime sets. For full roughness take a single mask, \(\vartheta=\sigma\). In these masks exclude primes dividing \(N\), harmless on unit \(P\).

Choose any fixed \(\vartheta<\tau<1\) (full rough \(\sigma<\tau\)), \(H=L^\tau\). Then
\[
 \boxed{\begin{aligned}
 U_I(\xi)
 &:=\sum_{n\in I,\ P\in\mathcal A}\Lambda(n)\mu^2(P)
       \sum_{\substack{u\in\mathcal D\\ u|P}}\xi(u)F_{g(P,u)}(P/u)\\
 &= |I|\mathfrak S(N)\sum_{u\in\mathcal D}\xi(u)h_*(u)
       +O\!\left(N\mathfrak S(N)L^{-(1-\tau)/16}\right)
       +O_A(NL^{-A}),
 \qquad h_*(u)=\prod_{p|u}\frac{p-1}{p(p-2)} .
 \end{aligned}}\tag{43.1}
\]
Constants may depend on all fixed parameter ranges, the common bound for \(\xi\), and \(A\), not individual primes, \(N\), or \(I\). For \(\xi(u)=\Xi(\log p_1/L,\ldots,\log p_r/L)\) a fixed continuous test, the coefficient tends to \(\int_{\prod[a_i,b_i]}\Xi(\boldsymbol\beta)\prod d\beta_i/\beta_i\); in particular it is strictly positive for nonnegative continuous \(\Xi\not\equiv0\). This is a genuine conditional critical boundary main on true reflected primes, not an angular independent model. For arbitrary complex bounded weights the finite \(h_*(u)\) sum, not a guessed limit, is the statement.

## 2. Subcritical variable threshold, with super-logarithmic absolute accuracy

First replace \(g\) by \(t=g-H\). It is still \(\gg L\) uniformly because \(B<1/2\). On squarefree \(P\) with \(u|P\), cofactor divisors automatically satisfy \((d,u)=1\); on this support \(d|h\) iff \(d|P\) and \((d,u)=1\). We may enforce this coprimality in the truncated divisor expansion before introducing the squarefree Möbius expansion; it is an exact identity on the initial squarefree support. Whenever \(t-\log d>0\),
\[
           ud\le u e^t=\sqrt P\,e^{-H}\le\sqrt N e^{-H}.
 \tag{43.2}
\]
This is the crucial conditional level: the **combined** selected marker-divisor product approaches the half-level, rather than having a separate fixed loss of exponent equal to \(B\).

Expand one avoidance mask \(1_{(P,\Pi)=1}\) by a degree \(m=O_A(\ell)\) Bonferroni polynomial with prime factors at most \(\exp(L^\vartheta)\) and \(\Pi\perp N\); all retained \(v\) have \(\log v=O_A(\ell L^\vartheta)=o(H)\). For every fixed power of a divisor-moment weight the omitted factorial tail is arbitrary log-small: if \(|F_t(h)|\le L\tau(P)\), the true \(\Lambda\le L\), marker count is bounded, and the number of \(P\le N\) multiples of a squarefree omitted \(v\) weighted by a fixed divisor moment is at most \(N/v\) times a fixed polylog and a factor \(C^{\omega(v)}\). Summing exact degree \(m+1\) gives \((C\sum_{p|\Pi}p^{-1})^{m+1}/(m+1)!\ll_A L^{-A'}\) for arbitrary fixed \(A'\) by choosing \(m\)'s constant large, using \(\sum_{p|\Pi}1/p=O(\ell)\). This proves actual omission after all marker weights, not an error multiplied by the number of divisor tuples.

Now expand \(\mu^2(P)=\sum_{j^2|P}\mu(j)\), truncating \(j\le L^{C_A}\). The tail is arbitrary log-small in the actual sum since \(\sum_{P\le N,j^2|P}\tau(P)^C\ll \tau(j^2)^C(N/j^2)L^{O_C(1)}\) and the fixed divisor-moment tail with \(j>L^{C_A}\) converges with a power gain. In the retained sum \(u,d,v,j\perp N\), \(u\perp dv\) (\(u\perp d\) as enforced, and polynomial markers exceed all avoidance primes). The modulus for the prime \(n\equiv N\bmod l\) is
\[
   l=[u,d,v,j^2]\le ud\,v\,j^2\le\sqrt N e^{-H+o(H)} .
\]
Ordinary maximal BV is valid with any prescribed fixed log margin. The tuple multiplicity for a given \(l\) is bounded by \(\tau(l)^{r+3}\) (each labeled marker prime, divisor, avoidance index, and squarefree index divides \(l\)). A fixed divisor-power weight is permitted in BV by splitting at \(L^K\): ordinary BV with higher log saving on the low weight part, and the elementary error bound \(O(N L^2/l)\), fixed divisor moments \(\sum_l\tau(l)^C/l\ll L^{O_C(1)}\) on the high tail. For each \(u,d\), the factor \((t(N-n,u)-\log d)_+\) is monotone in \(n\) on \(I\), bounded by \(O(L)\), and has total variation \(O(L)\). Thus partial summation against maximal BV applies to the actual variable radial threshold; freeze neither \(P\) nor the marker. The aggregate error is \(O_A(NL^{-A})\), not a per-marker relative claim. Removing the explicit unit mask in these reduced congruence sums costs only prime powers of primes dividing \(N\), \(O(L^2)\) objects, weighted by fixed divisor powers \(N^{o(1)}\), hence negligible. Even on those objects we do not equate inducing/imprimitive values; this is pure congruence arithmetic.

For each retained \(u,d,v\) extend the squarefree \(j\)-main to infinity. Here are the uniform absolute budgets needed to avoid treating the \(N^{b_i}\) markers as an error multiplier. For squarefree \(u,d,v,j\) with \(u\perp dv\),
\[
 \frac1{\phi([u,d,v,j^2])}
 =\frac{\phi((j,u))\phi((j,[d,v]))}
             {j\phi(j)\phi(u)\phi([d,v])}.
\]
Write \(d=d_1d_2\), \(d_1|v,\ (d_2,v)=1\). The summed \(d\)-weight with the ramp bounded by \(L\) is at most
\[
  O(L^2)\,\tau(v)\frac{\phi((j,v))}{\phi(v)}\,\tau(j):
\]
indeed \(\sum_{d_2\le N}\phi((j,d_2))/\phi(d_2)\ll\tau(j)L\) on squarefree support, by splitting a divisor of \(j\) in the gcd and using the ordinary \(1/\phi\) harmonic bound. The sum over all \(v|\Pi\) of \(\tau(v)\phi((j,v))/\phi(v)\) is bounded by \(3^{\omega(j)}L^{O(1)}\) via its Euler product. The sum over marker tuples \(\sum_u|\xi(u)|\phi((j,u))/\phi(u)\ll(1+\omega(j))^r\): each marker box uses the bounded sum \(\sum_{p\in[N^{a_i},N^{b_i}] }1/(p-1)\) plus at most \(\omega(j)\) primes dividing \(j\). Multiplying these shows the full \(j\)-tail is bounded by polylog times
\(\sum_{j>J} \mu^2(j)\tau(j)3^{\omega(j)}(1+\omega(j))^r/(j\phi(j))\),
which converges with a fixed half-power tail by Rankin. Choose \(J=L^{C_A}\) large to extend \(j\) with arbitrary log error.

The exact B42/B48 squarefree Euler identity is therefore legitimate in aggregate:
\[
 \sum_{(j,N)=1}\frac{\mu(j)}{\phi([j^2,u,d,v])}
   =A_0(N)a_*([u,d,v]),\quad
 A_0(N)=\prod_{p\nmid N}(1-1/[p(p-1)]),\quad
 a_*(p)=\frac{p-1}{p^2-p-1}
\]
on squarefree products by multiplicativity. For forced \(p|[u,d,v]\) the local factor is \(1/(p-1)-1/[p(p-1)]=1/p\), giving the displayed ratio to the unforced factor. Since \(u\) is coprime to \(dv\), the main separates a factor \(a_*(u)\). Decompose \(d=d_1d_2\) with \(d_1|v,\ (d_2,v)=1\), and write B42's
\[
 T^a_Q(x)=\sum_{d_2\le x,(d_2,Q)=1}\mu(d_2)a_*(d_2)\log(x/d_2).
\]
Thus the main after integrating the variable radial coordinate \(x\in I\) is
\[
 A_0(N)\sum_u\xi(u)a_*(u)\sum_{v\ {\rm retained}}\mu(v)a_*(v)
    \int_I\sum_{d_1|v}\mu(d_1)
          T^a_{Nuv}\big(e^{t(N-x,u)}/d_1\big)\,dx .
 \tag{43.3}
\]
For all such \(t,d_1\), \(t-\log d_1\gg L\) uniformly on \(I\), because \(B<1/2\), \(H=o(L)\), and \(\log v=o(H)\). Also \(Nuv\le N^{1+B+o(1)}\) is polynomial. B42's unconditional analytic input for \(x\ge e^{\ell^4}\) gives
\[
 T^a_Q(x)=H^a_Q(0)+O_A(L^{-A}),\quad
 A_0(N)H^a_N(0)=\mathfrak S(N),\quad
 H^a_{Nu}(0)=H^a_N(0)\prod_{p|u}(1-a_*(p))^{-1}.
\]
For \(v\ne1\), the common constant cancels **after the \(d\)-decomposition**, since \(\sum_{d_1|v}\mu(d_1)=0\). The sum of the error bounds over \(v\) and \(u\) is harmless: \(\sum_u|\xi|a_*(u)\ll1\) and \(\sum_{v|\Pi}a_*(v)\tau(v)\ll L^{O(1)}\) by the reciprocal harmonic Euler product. The empty \(v\) term is
\[
  |I| A_0(N) \sum_u \xi(u)a_*(u) H^a_{Nu}(0)
     = |I|\mathfrak S(N)\sum_u \xi(u)h_*(u),
 \quad h_*(p)=a_*(p)/(1-a_*(p)).
\]
Any eligible finite signed combination of avoidance masks with coefficient sum 1 leaves this main unchanged, paying its fixed polylog total absolute weight in the arbitrary-log error. Hence (43.1) with \(F_t\) replacing \(F_g\) holds with error \(O_A(NL^{-A})\), entirely below the BV boundary. For fixed continuous \(\Xi\), the \(h_*\)-sum limit follows from Mertens on each polynomial prime slice and \(h_*(p)=1/p+O(p^{-2})\), with \(p|N\) omissions negligible.

## 3. Actual extension from \(t\) to the critical conditional \(g\)

We need the bound on the *true* positive modulus, with variable cofactor shape:
\[
 \sum_{n\in I,\ P\in\mathcal A}\Lambda(n)\mu^2(P)
   \sum_{\substack{u\in\mathcal D\\u|P}}|\xi(u)|
         |F_{g(P,u)}(h)-F_{g(P,u)-H}(h)|
 \ll N\mathfrak S(N)(H/L)^{1/16}+O_A(NL^{-A}).
 \tag{43.4}
\]
The extra unit/unmarked restrictions may be dropped for this nonnegative upper bound, retaining full roughness. We spell out the marker-dependent transfer rather than silently use a fixed-angle inequality for variable mark thresholds.

Use D9 §§1–4's **uniform actual box upper bound** (its unconditional amplified BV/exceptional-prime removal route, not requiring Dirichlet GRH): for a given total factor count \(k\), label the \(r\) distinct marker primes and treat the \(j=k-r\) cofactor prime slots unordered, \(j\ge1\). All factors are distinct by the initial squarefree restriction, all exceed \(y\), and the marker multiplicity is bounded. The high \(k\) tail \(k>K_A=O_A(\ell)\) is negligible directly on true integers from \(|F_g-F_{g-H}|\le O(L2^k)\), \(\Lambda\le L\), and the divisor-moment estimate \(\sum_{P\le N}4^{\omega(P)}\ll NL^3\) (increase \(K_A\) for the desired log saving). No infinite fixed-order asymptotic interchange is made. For \(k\le K_A\), D9's full multiplicative grid ratio \(1+\rho\), \(\rho=e^{-\ell^3}\), divides every labeled slot. Expand all cofactor permutations and divide by \(j!\); allow repeats in the ensuing **upper** estimate only. The marker boxes are kept with a slight grid enlargement, and \(|\xi|\) may be replaced by its fixed bound for (43.4), so no smoothness in \(\xi\) is required. Retain full boxes meeting the original support, enlarging the log radial endpoints by \(O(k\rho)\).

The nonnegative ramp-difference weight has oscillation \(O(k\,2^k\rho)\) within each cell: all factor logs move by at most \(O(\rho)\), both thresholds \(g,t\) vary linearly with the marker and cofactor logs, and \(x\mapsto x_+\) is 1-Lipschitz. Thus the same D9 cell-supremum replacement and grid-count/error budget used for degree-one weights in D10 §3 apply, with at most \(k^r\) label factors already polylogarithmic and easily paid by D9's super-log modulus bound. The enlarged boxes still have total product at most \(N(1+o(1))\). Proper reflected prime powers and small endpoints have the same negligible costs as D9. We obtain the upper by \((4+o(1))\mathfrak S(N)\) times the positive continuous product measure integral of this weight, with arbitrary-log arithmetic error. This uses D9's actual uniform \(k\) transfer, not D7 almost-all.

To evaluate the continuous integral, condition on the marker log variables \(U_i=\log p_i\) and on the cofactor radius \(R=\log h\). With cofactor normalized angles \(x_l=\log q_l/R\), the cofactor measure after dividing by \(j!\) is
\[
       e^R \frac{dR}{R}\,d\mu_j(\mathbf x)
\]
in the ordered angular convention of F7/D11; the labeled marker measure is \(\prod_i e^{U_i}dU_i/U_i\). The total radial \(R+\sum U_i=\log P\) lies in \(L+O(1)\) on the support, including the small box enlargement. Thus
\[
 s=\frac{g}{R}=\frac{R-\sum U_i}{2R},
 \qquad s'=\frac{g-H}{R}=s-H/R
\]
lie in a fixed compact interior interval \([\eta,1-\eta]\), for some \(\eta>0\) depending only on \(B<1/2\) and the central window; \(R\asymp L\). Importantly, **for each fixed marker vector and cofactor radius these two angles are independent of the cofactor angular coordinates**. D11's all-order \(L^1\) Hölder bound therefore applies pointwise in these outer variables:
\[
 \sum_{j\ge2}\int |R_{j,s}(\mathbf x)-R_{j,s'}(\mathbf x)|\,d\mu_j
     \ll_\eta |s-s'|^{1/16}\ll(H/L)^{1/16}.
\]
The \(j=1\) contribution is \(|s-s'|\) and is no larger. Homogeneity gives \(F_g(h)-F_{g-H}(h)=R(R_{j,s}-R_{j,s'})\), canceling the cofactor \(1/R\) in the radial measure. Summing the positive continuous contributions and extending the cofactor-angle ranges in the upper integral is therefore legitimate. The remaining measure is bounded by
\[
 (H/L)^{1/16}\int_{\prod[a_iL-O(\rho),b_iL+O(\rho)]}
       \prod_i\frac{dU_i}{U_i}
       \int e^{R+\sum U_i}dR \ \ll\ N(H/L)^{1/16}.
\]
The inner radius integral is at most \(O(N)\) by its upper endpoint; marker logarithmic integrals are fixed finite constants. This proves (43.4). All uses of D11 are *inside* a fixed-marker, fixed-radius outer integral, so its uniform angular modulus is not asserted for tests depending independently on each cofactor prime's angle.

Applying (43.4) to §2 gives (43.1), with \(H=L^\tau\). In particular the conditional extension has an explicit log-power saving; the subcritical estimate itself remains arbitrary-log accurate. The positive extension cost is not \(o(N\mathfrak S(N)/L)\) under the stated proof and no such sharper bound is claimed.

## 4. A signed active-divisor marker constraint at the boundary

For squarefree \(P\), an active divisor \(v|P\) with \(v\le\sqrt P\) containing a fixed marked tuple product \(u\) is uniquely \(v=u d\), \(d|h\). Its Möbius factor is \(\mu(u)\mu(d)=(-1)^r\mu(d)\), and its ramp weight is \(g-\log d\). Thus exactly
\[
 \sum_{\substack{v|P\\v\le\sqrt P}}
       \mu(v)(\tfrac12\log P-\log v)
                 \sum_{\substack{u\in\mathcal D\\u|v}}\xi(u)
    =(-1)^r \sum_{\substack{u\in\mathcal D\\u|P}}
                  \xi(u)F_{g(P,u)}(P/u). \tag{43.5}
\]
Every marked \(u\) is \(<\sqrt P\) for central \(P\) and sufficiently large \(N\). Consequently the true \(\Lambda\mu^2\)-weighted signed center-divisor measure, tested by any such fixed marker tuple **inside its active divisor** (not by arbitrary markers in all of \(P\)), has the explicit alternating main
\[
   (-1)^r |I|\mathfrak S(N)\sum_{u\in\mathcal D}\xi(u)h_*(u)
           +O(N\mathfrak S(N)L^{-(1-\tau)/16})+O_A(NL^{-A}).
 \tag{43.6}
\]
This supplies an entire family of actual, critical, signed low-layer moment constraints. It is not \(\mu(P)\)-parity equidistribution: the sign here is \(\mu(v)\) of the **active divisor**, and is not silently replaced by the sign of all of \(P\).

For a single marker \(u=p\), let \(a_p=\log p\), \(B_h=\log h\), \(c_P=\tfrac12\log P\), \(g=c_P-a_p=B_h-c_P>0\). If \(h\) is squarefree and \(\omega(h)\ge2\), the alternating affine sum vanishes, so
\[
 F_{B_h-t}(h)=\mu(h)F_t(h)
\]
by complementing each subset and using \(x_+-(-x)_+=x\). Therefore the exact center ramp of \(P=ph\) is
\[
 R(P)=F_{c_P}(h)-F_g(h)=
 \begin{cases}
    0,&\omega(h)\ge2\ {\rm even},\\
    -2F_g(h),&\omega(h)\ge3\ {\rm odd}.
 \end{cases} \tag{43.7}
\]
If \(h\) is prime instead, both thresholds lie below \(\log h\); then \(F_{c_P}(h)=c_P,F_g(h)=g\), giving \(R(P)=\log p\). This separate case is essential (the affine sum does not vanish for one factor).

Use the same true weights and one-marker sum as (43.1); denote by \(T_{\rm mark}\) its center-ramp sum \(R(P)\), by \(U\) its unsigned cofactor first moment \(F_g(h)\), by \(U_{\rm even}\) the submoment restricted to even positive \(\omega(h)\) (necessarily at least two), and by \(G_{\rm semi,mark}^{\log h}\) the submoment where \(h\) is prime with weight \(\log h\) instead of the ramp. Equations (43.7) and the prime exception give the exact actual signed relation
\[
 \boxed{\quad
   T_{\rm mark}+2U=G_{\rm semi,mark}^{\log h}+2U_{\rm even},
 \qquad
 U=|I|\mathfrak S(N)\sum_{p\in\mathcal D}\xi(p)h_*(p)
      +O(N\mathfrak S(N)L^{-(1-\tau)/16})+O_A(NL^{-A}).
 \quad}\tag{43.8}
\]
Indeed the prime exception contributes \(\log p+2g=\log h\); odd composite cofactor terms cancel, and even cofactors give precisely \(2F_g(h)\). The known quantity is the **total** positive conditional main \(U\) for nonnegative marker weights. Equation (43.8) is a real coupling of the even-center signed budget to a semiprime layer and the even-cofactor submoment (odd total factor layers, whose center alone was zero). It places explicit constraints at the actual critical BV boundary. It does not bound \(U_{\rm even}\) or \(G_{\rm semi,mark}^{\log h}\) with a favorable sign; in particular \(F_g(h)\) need not be nonnegative for high even cofactor order.

## 5. F12 comparison and the precise missing additional information

F12's balanced-triple trade has every altered triple coordinate at most \(a=119/250=.476\), so any two different coordinates sum to at least \(D=131/250=.524\). On the altered configurations (one prime, a balanced triple, three semiprime images), any selected divisor/marker union of exponent \(\le.5<D\) is empty or a singleton. For each fixed polynomial tuple of length \(r\ge2\) entering (43.5) with total exponent \(<.5\), no such tuple occurs on the altered configurations. For a single marked coordinate of value \(x_i\), the cofactor ramp at normalized threshold \(.5-x_i\) is exactly \(.5-x_i\) in both the balanced triple and corresponding semiprime: no remaining factor can enter before that threshold since every pair sum exceeds .5. Thus F12's exact angular trade preserves **all** leading marker/cofactor constraints (43.6), including their signed active-divisor form. The proof is the same union-support identity but now identifies the actual arithmetic critical family for which it applies. It does not show F12's arithmetic reweighting has our super-log subcritical errors or the particular boundary saving, so we do not infer that stronger stability. The boundary precision here is much larger than \(N\mathfrak S(N)/L\); it alone cannot directly rule out the F12 modification scale.

A distinct signed-cofactor parity test
\[
 \sum_{n\in I}\Lambda(n)\mu^2(P)
           \sum_{p|P,\ p\ {\rm marker}}\xi(p)\mu(P/p)F_{g(P,p)}(P/p)
\]
is not provided by (43.6). It can separate F12: for each marked singleton \(x_i\), the triple cofactor has two factors, parity \(+1\), whereas the corresponding semiprime cofactor has one factor, parity \(-1\), and both ramps have the same strictly positive value \(.5-x_i\). Their signs therefore no longer cancel. B47's signed short ramp and B48's rough/cofactor parity half-main are established at subpower logarithmic cutoffs; the polynomial cofactor threshold \(g\asymp L\) above is different. A sufficiently precise actual signed estimate here, or a joint marker observing union exponent \(>.524\), would add information not present in the F12 angular trade. We do not assert either estimate has been proved.

This result is thus a rigorous actual conditional family and signed layer coupling, not a Goldbach proof or an angular counterexample to primality.

## Verification

The companion finite arithmetic checks the selected-divisor identity, cofactor parity reflection (with the prime exception), the signed center budget identity with integer surrogate logs, and exact preservation of eligible tests by the F12 balanced-triple trade. These are exact algebra checks, not proof of BV/D9/D11 analytic estimates.

Actual V8 execution: `PASS exact A43 checks: 157105`.
