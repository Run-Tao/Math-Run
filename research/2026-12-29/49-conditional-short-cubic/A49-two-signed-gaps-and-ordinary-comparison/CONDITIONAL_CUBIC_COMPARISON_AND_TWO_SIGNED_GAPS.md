# A49. Conditional cubic comparison at the genuine combined level; two signed cofactor gaps and a sharp no-prime model

**Status.** Two actual unconditional results on the same true conditional samples are established. (i) The reflected detector of A48/E16 gives separately a signed upper bound for the critical linear ramp and a signed lower bound for the critical quadratic ramp, with a precise strict-gap test for a prime cofactor. (ii) Arbitrary fixed products of ramps (including the short cubic) agree at arbitrary-log absolute precision with an ordinary *rough, squarefree, unit integer* sample multiplied by the Goldbach singular series, whenever the **total selected modulus** is strictly below one half. This comparison is not a parity theorem. A cofactor version of the F12 trade then shows quantitatively why the currently known unsigned linear/quadratic constraints, short cubic constraints, actual prime-or-semiprime supply and sharp D17 angular upper cap do not isolate prime cofactor. This is an exact limiting-measure obstruction, not an arithmetic counterexample. No GRH is used.

## 1. Separate the two reflected detecctors on actual samples

Use A48's two fixed tiny disjoint polynomial prime marks \(u=rs\), its central \(I\), and its whole squarefree unit rough sample (optional original unmarked avoidance as in A48). Set \(P=N-n,T=P/u,B=\log T,L=\log N,\beta=\log u/L,\ t=\tfrac12\log P-\log u\). Write \(F_t,G_t\) as in A48. Put \(H=|I|\mathfrak S(N)H_rH_s\), \(h_u=h_*(u)\), and
\[
 U_F=\sum\Lambda(n) BF_t(T)/L,\quad
 U_G=\sum\Lambda(n)G_t(T)/L,\quad
 V_F=\sum\Lambda(n)\mu(T)BF_t(T)/L,\quad
 V_G=\sum\Lambda(n)\mu(T)G_t(T)/L .
\]
All sums include the same actual labels, not selected ranks. Define nonnegative true detector masses
\[
 \mathcal P=\sum \Lambda(n)\frac{B^2}{L}1_{T\text{ prime}},\qquad
 \mathcal Q=\sum\Lambda(n)\frac{2\log p\log q}{L}1_{T=pq,\ p\ne q}.
\]
Complementing divisors gives exactly
\[
 \mu(T)F_t(T)=F_{B-t}(T)-B\,1_{T\text{ prime}},\tag{49.1}
\]
\[
 \mu(T)G_t(T)=
 2\log p\log q\,1_{T=pq}
 +(B-2t)B\,1_{T\text{ prime}}-G_{B-t}(T).\tag{49.2}
\]
These are E16's two reflected exact identities multiplied by \(\mu(T)\), using \(\mu=-1\) on prime cofactors and \(+1\) on distinct semiprime cofactors. In particular the additional prime term in (49.2) is **positive**, since \(B-2t=\log u\).

Let \(U_F^+,U_G^+\) be the corresponding **unsigned** moments at \(B-t\). Then exactly
\[
 V_F=U_F^+-\mathcal P,\qquad
 V_G=\mathcal Q+\sum \Lambda(n)\frac{B\log u}{L}1_{T\text{ prime}}-U_G^+.\tag{49.3}
\]
Unlike a signed reflected moment, these unsigned reflected quantities are controllably close to the known unsigned critical ones for sufficiently tiny fixed mark exponents. In fact A48 (48.5)'s proof applies between \(t/B\) and \((B-t)/B\) directly: both lie in one fixed compact interior interval, and their separation is \((\log u)/B=O(a)\). The label/radius variables are fixed before D11's angular modulus is used. Thus
\[
 |U_F^+-U_F|\ll H a^{1/16}+o(H),\qquad
 |U_G^+-U_G|\ll H a+o(H).\tag{49.4}
\]
The leading constants are independent of the tiny fixed positive \(a\), with the order of limits specified in A48. The quadratic bound uses \(G_v-G_w=2\int_w^vF_z\,dz\), exactly as A48. For the prime correction in (49.3), the ratio to \(\mathcal P\) termwise is \((\log u)/B=O(a)\). A fixed-layer compact D17 upper on the total marked three-prime configuration gives \(\mathcal P\ll H\): conditional residual radius \(B\asymp L\), two labeled outer reciprocal log integrals \(H_rH_s\), residual prime angle the atom; thus the constant can be taken independent of tiny fixed \(a\). Equivalently use D9 cap 4 with the same labeling. No small residual factor is present in this prime-cofactor layer. The radial and marker integration is the one in A48 §3, with the indicated homogeneous weight.

Insert A48 (48.7)–(48.8), and denote
\(M_F=|I|\mathfrak S(N)\sum_u h_u(1-\beta)\),
\(M_G=|I|\mathfrak S(N)\sum_u h_u(1-2\beta)\).
For every sufficiently large even \(N\),
\[
 \boxed{\quad \mathcal P=M_F-V_F+O(Ha^{1/16})+o(H),\qquad
 \mathcal Q=M_G+V_G+O(Ha)+o(H).\quad}\tag{49.5}
\]
In particular there are genuine, separate one-sided signed constraints \(V_F\le M_F+O(Ha^{1/16})+o(H)\) and \(V_G\ge-M_G-O(Ha)-o(H)\). These do not use a signed cofactor theorem. They are not the full solution: A48 positivity gives a lower on the **sum** of the two nonnegative detector masses, not the first alone. A strict fixed margin \(V_F/H\le 1-\delta\), with \(a>0\) sufficiently tiny fixed relative to \(\delta\) and the uniform constant in (49.4), would imply \(\mathcal P\gg_\delta H\), because \(M_F/H=1-O(a)+o(1)\). Conversely no prime-cofactor mass forces near-saturation \(V_F/H=1+O(a^{1/16})+o(1)\). This is a precisely specified below-half signed observable, weighted by the bounded marker/radius factor \(B/L\). It does not require evaluation at the inaccessible reflected critical **signed** time. A prime cofactor here still has the two designated marks in \(P\); it is not itself a Goldbach representation.

## 2. Actual all-fixed-order short mixed-ramp comparison, including cubic

Here use full roughness only, cutoff \(y=\exp(L^\sigma)\) for fixed \(0<\sigma<1\). Let \(u\) run over any fixed number \(r\) of disjoint labeled polynomial marker bands as in A43, with \(\sum b_i=\beta_*<1\). Fix \(m\ge1\), integers \(k_i\ge1\), and real constants \(s_i>0\) with
\[
 \eta=\beta_*+(1-\beta_*)\sum_{i=1}^m s_i<1/2.\tag{49.6}
\]
For residual \(T=P/u\) define the higher ramp
\(F^{(k)}_v(T)=\sum_{d|T}\mu(d)(v-\log d)_+^k\), and
\(W(T)=\prod_{i=1}^m F^{(k_i)}_{s_i\log T}(T)\).
On central \(I\), for bounded arbitrary marker weights \(\xi(u)\), define
\[
 \mathcal M_N(\Lambda)=\sum_{\substack{P=N-n,\ n\in I\\(P,N)=1,\ \mu^2(P)=1,\ P^->y}}
      \Lambda(n)\sum_{u|P,\ u\text{ marked}}\xi(u)W(P/u)
\]
and \(\mathcal M_N(1)\) by replacing \(\Lambda(n)\) with \(1\), on the **same integer interval and same conditions**. Then
\[
 \boxed{\qquad
  \mathcal M_N(\Lambda)=\mathfrak S(N)\mathcal M_N(1)+O_A(NL^{-A})
  \quad\text{for every fixed }A>0.\qquad}\tag{49.7}
\]
All orders, bands, thresholds, and \(\sigma\) here are fixed before \(N\to\infty\); the constants need not be uniform as the number of factors/tests grows. This assertion avoids an unwarranted interchange of infinitely many angular orders in a cubic norm. It is a true arithmetic comparison with a finite ordinary integer sum, not the independent-prime angular limit assumed at each specified target.

### Proof: below-half reduction

On the rough squarefree unit sample and a forced \(u\), every divisor \(d_i|P/u\) is squarefree, coprime to \(uN\), and has no prime \(\le y\). Restrict the divisor expansions to these eligible \(d_i\) before further inclusion–exclusion (exact on the original support). The \(i\)-th active divisor satisfies \(d_i\le (N/u)^{s_i}\). With \(l=[d_1,\dots,d_m]\) squarefree, \(q=ul\) satisfies
\[
 q\le u\prod d_i\le u(N/u)^{\sum s_i}\le N^\eta.
\]
This follows from \(\log u/L\le\beta_*\) and \(\sum s_i<1\). The repeated divisor assignments for fixed \(l\) are bounded by \((2^m-1)^{\omega(l)}\) (each selected prime belongs to a nonempty subset of the \(m\) divisor indices).

Use A43's roughness Bonferroni with omitted primes dividing \(N\) and degree \(J_0=C_A\log L\). All retained \(v\) and the first omitted factorial layer have \(\log v=O_A(\log L\,L^\sigma)=o(L)\), and \(v\perp q\) since every forced prime is \(>y\). Use the squarefree expansion \(\sum_{j^2|P}\mu(j)\), truncate \(j\le L^{C_A'}\), \(j\perp N\). The absolute true omission estimates from A43 hold for this fixed mixed product: \(|W|\le L^{K}\tau(P)^m,\ K=\sum k_i\), marker multiplicity bounded. With \(\Lambda(n)\le L\), ordinary \(1\) also bounded, the Bonferroni first omitted layer costs at most
\(NL^{O(1)}(C\sum_{p\le y}1/p)^{J_0+1}/(J_0+1)!\).
This uses \(\tau(P)^m\le\tau(v)^m\tau(P/v)^m\) on multiples \(v\), and fixed divisor moments. The squarefree tail is bounded by \(NL^{O(1)}\sum_{j> L^{C'_A}}\tau(j^2)^m/j^2\). Both are arbitrary-log small after choosing constants. Their estimates hold before summing expanded divisors, avoiding an unnecessary number-of-divisors multiplier.

In the reduced true prime sum the congruence is modulo
\(M=[q,v,j^2]\le N^{\eta+o(1)}\), coprime to \(N\). Removing the explicit unit restriction then costs only \(n\) a power of a prime dividing \(N\), at most \(O(L^2)\) possibilities, each with \(N^{o(1)}L^{O(1)}\) total absolute expanded weights (fixed divisor powers, truncated \(v,j\) that actually divide \(P\)). This is negligible. The total number of assignments for a fixed \(M\) is bounded by a fixed power of \(\tau(M)\); the powers depend on \(r,m\) only. The product of nonnegative positive-part weights in the radial variable \(P\), for fixed eligible \(u,d_i\), is monotone on the central interval, bounded by \(O(L^K)\) and hence has variation \(O(L^K)\). Thus maximal ordinary BV plus partial summation gives arbitrary-log absolute summed error, exactly as A43's divisor-weighted BV argument (high divisor-weight part by the elementary \(NL^2/M\) bound and fixed divisor moments). The resulting main is obtained by replacing the prime congruence count by radial Lebesgue count divided by \(\phi(M)\).

For the ordinary integer count retain the explicit unit condition. Expand it by \(\sum_{h|(P,N)}\mu(h)\) with \(h|N\), \(h\perp M\). The floor main for multiples of \(Mh\) is Lebesgue count divided by \(Mh\). Partial summation costs \(O(L^K)\) per assignment in the floor error. Indeed the number of \(q\le N^\eta\) assignments is at most \(N^\eta L^{O(1)}\) by fixed divisor moments, and the number of \(v,j,h\) is \(N^{o(1)}\) (for \(h\) use \(\tau(N)=N^{o(1)}\)). The total \(O(N^{\eta+o(1)})\) error is arbitrary-log small. The exact \(h\)-main factor is \(\phi(N)/N\).

### Proof: extend local main terms and compare

We extend the \(j\) main beyond its truncation before collapsing local factors. For \(q,v,j\) squarefree with \(q\perp v\),
\[
 \frac1{\phi([q,v,j^2])}
 =\frac{\phi((j,qv))}{j\phi(j)\phi(q)\phi(v)},\qquad
 \frac1{[q,v,j^2]}=\frac{(j,qv)}{j^2qv}.
\]
For any fixed \(j\), the absolute sum over \(l\) and \(v\), including their divisor-assignment coefficients, is at most \(L^{O(1)}C^{\omega(j)}\), after factoring out \(1/(j\phi(j))\) or \(1/j^2\) respectively; each \(p\not|j\) contributes \(1+O_m(1/p)\), each \(p|j\) at most a fixed constant, by these formulas. The labeled marker sum has the additional bound \(O((1+\omega(j))^r)\) from the reciprocal prime sums on fixed polynomial bands and the primes of \(j\) in those bands. This remains an upper bound if disjointness conditions are relaxed in a positive estimate. Thus the aggregate \(j\)-extension costs at most \(NL^{O(1)}\sum_{j>L^{C'_A}} C^{\omega(j)}(1+\omega(j))^r /(j\phi(j))\), or the stronger \(j^{-2}\) analog; Rankin with exponent \(1/2\) gives a fixed power of the lower limit. This justifies extension with arbitrary-log error independently of the number of marker tuples.

The exact squarefree prime main has local factors as in A43:
\[
 A_N=\prod_{p\nmid N}\left(1-\frac1{p(p-1)}\right),\qquad
 a(p)=\frac{p-1}{p^2-p-1}.
\]
The ordinary main has
\[
 C_N=\frac{\phi(N)}N\prod_{p\nmid N}(1-p^{-2}),\qquad
 c(p)=\frac1{p+1}.
\]
Indeed an unforced ordinary squarefree local mass is \(1-p^{-2}\), a forced one has mass \(1/p-1/p^2\), with ratio \(1/(p+1)\). Coprime-to-\(N\) primes only are in these products, and the prime forced local ratio is the A43 calculation. At this stage the retained \(v\)-weights separate completely because every prime of \(q=ul\) is \(>y\). Both can be extended to their full Euler products \(\prod_{p\le y,p\nmid N}(1-a(p))\) or \(\prod(1-c(p))\); their factorial coefficient tails are arbitrary-log small by \(\sum_{p\le y}a(p),\sum c(p)=O(\log L)\). All forced \(q\)-absolute coefficient sums cost at most fixed powers of \(L\) by the same elementary Euler product with \((2^m-1)^{\omega(l)}\) assignments. Radial weights cost \(O(L^K)\). No angular convergence is needed for any of these absolute error bounds.

The ratio of the two prefactors is
\[
 \frac{A_N\prod_{p\le y,p\nmid N}(1-a(p))}
 {C_N\prod_{p\le y,p\nmid N}(1-c(p))}
 =\mathfrak S(N)(1+O(y^{-1})).\tag{49.8}
\]
For \(p|N\) the ratio is \(p/(p-1)\). For \(p\le y,p\nmid N\), numerator local is \((p-2)/(p-1)\), denominator \((p-1)/p\); ratio exactly \(p(p-2)/(p-1)^2\). These are the local factors of the Goldbach singular series. For \(p>y,p\nmid N\) the ratio differs from the singular local factor by \(1+O(p^{-2})\), whose product is \(1+O(y^{-1})\). This is uniform in \(N\); \(2|N\) avoids the \(p=2\) numerator zero. Also
\[
 \frac{a(p)}{c(p)}=\frac{p^2-1}{p^2-p-1}=1+O(1/p)
 \quad(p>y),\qquad
 \frac{a(q)}{c(q)}=1+O(L/y)
\]
uniformly on squarefree eligible \(q\le N^\eta\), since \(\omega(q)\le O(L)\). Multiplying this super-log error by the absolute Euler/radial budgets and \(\mathfrak S(N)\ll\log L\) costs arbitrary-log small error. Therefore the actual completed prime main equals \(\mathfrak S(N)\) times the ordinary completed main up to \(O_A(NL^{-A})\), proving (49.7).

For \(m=3,k_i=1,s_i=s\) it covers a true cubic mixed moment at all fixed \(3s(1-\beta_*)+\beta_*<.5\). With A48's tiny marks \(\beta_*\le .0042\), the allowable equal \(s\) approaches \(1/6\) from below, **not** .176, nor the slightly beyond-half union arising in PR4 discriminating tests. One can also take unequal times; it is the combined sum of active indices, not the largest individual threshold, that determines the valid level. This is unconditional for full roughness; no extension to arbitrary signed avoidance combinations or a boundary \(s=s(N)\) with vanishing margin is asserted here.

## 3. Why known budgets do not separate the prime detector

We first quantify the direct actual upper. Conditional on marker exponents and cofactor radius \(B=bL\), \(b=1-\beta+O(1/L)\), the residual semiprime unordered angular density is \(dx/[x(1-x)]\) on \(0<x\le1/2\). Its degree-two detector contributes \(2b x(1-x)\) against this angular density after normalizing by \(H\). Thus D17's cap \(C_* =1000/277\) gives
\[
 \mathcal Q/H\le C_*\left\langle 1-\beta\right\rangle+o(1).\tag{49.9}
\]
Here \(\langle\cdot\rangle\) is the normalized outer marker reciprocal measure \(dU\,dV/(UVH_rH_s)\). Apply D17 first to compact cofactor angular cutoffs; labels are a fixed nonnegative multiplicity/weight in the total factor simplex, and near-zero residual angle removal follows from A44 absolute small-angle for the fixed semiprime layer (the detector is bounded by \(2B\log p_{\min}/L\), the semiprime ramp times \(2B/L\)). This extension does not assume D17 uniformly over orders. If one restricts to F19's \(T^->N^\gamma,\ \gamma=.094\), the corresponding right side is \(C_*\langle 1-\beta-2\gamma\rangle+o(1)\). It is about \(2.9 H\) for the polynomial rough sample, compared with A48's actual positive whole-midpoint detector lower only \(.005H\). The polynomial rough cap does **not** bound the entire unrestricted rough detector by that smaller number. Consequently even the better cap is not close to the needed subtraction; the signs of the two exact reflected detectors have not been determined separately.

There is a stronger exact compatibility check. In the **conditional cofactor angular comparison measure**, fix the two mark exponents and total residual radius, leaving residual normalized variables summing to one. Apply F12's three-to-two trade to the residual configurations alone: \(X=(x_1,x_2,x_3)\) has \(x_i\le119/250=.476\), hence two distinct coordinates sum to at least \(D=131/250=.524\); \(Y_i=(x_i,1-x_i)\), \(U=(1)\). Remove all prime atom \(U\), remove the balanced triple measure \(\nu=d\mu_3|_B/(2M)\) of total mass \(1/2\), and add the three marginal semiprime measures from \(\nu\). Here \(M=\mu_3(B)>.503003161073409081\) is F12's certified lower. This modified cofactor measure has **zero prime atom**. The semiprime density is \(1+g(x)\) with F12's
\(g(x)=\log(.476/(.524-x))/(2M)\) on \([.048,.476]\); it is \(<1+2.3/(2M)<3.3<C_*\). The rational bound \(\log(119/12)<2.3\) follows from the first nine positive exponential-series terms for \(e^{23/10}\), as checked below. Other densities are in \([0,1]\). Thus the model respects the strengthened D17 compact cap, not just the old 4.

Both conditional critical and reflected normalized angles are
\[
 s=\frac{.5-\beta}{1-\beta},\qquad s'=1-s.
\]
For \(\beta\le .0042\) both are within \([.476,.524]\) and below \(D\) (indeed near .5). Every active subset in the altered residual supports of any single unsigned ramp power \(F^{(k)}_v\) at these times must be empty or a singleton. Since \(x_i\) appears once in \(\sum Y_i\) and once in \(X\), with complements \(\ge D\), the transaction \(\sum_iY_i-X-2U\) annihilates every one of these moments exactly. Boundary endpoints can be ignored in integration or the positive part is zero. Thus it preserves **both actually evaluated unsigned moments of A48**, at the conditional critical time; it even preserves their unsigned reflected counterparts as formal angular moments (those counterparts were only approximated, not separately evaluated at arbitrary-log precision in the actual arithmetic). Likewise any product of fixed ramp powers whose selected union is below \(D\) is annihilated by the same expansion of subsets: an empty union has coefficient \(3-1-2=0\), a singleton appears precisely once each side, no two-index union can occur. In particular this preserves the cubic region actually accessible in §2; the combined level in (49.6) puts \(\sum s_i<.5<D\), as does any additional residual marker if its union is charged at that level. We make no claim of preserving every triple product with a union exceeding \(D\); these are the genuinely new constraints at issue.

The normalized mixed midpoint detector of the no-prime-cofactor model is already at least \(b\) from the **unchanged baseline semiprime part**: its integral \(b\int_0^{1/2} 2x(1-x)\,dx/[x(1-x)]=b\). All added semiprime contributions are nonnegative and no other negative detector masses occur. This is much stronger than A48's lower \(.005\) in these units. Moreover the baseline semiprime mass with both physical prime logs \(>\gamma L\) is \(\log((b-\gamma)/\gamma)>2\) since \(b\ge.9958-o(1)\) and \((b-\gamma)/\gamma>8>e^2\); the raw \(\Lambda\)-weight count natural scale is \(H/(bL)\). This already exceeds the required F19/A48 lower \(.003H/(\gamma L)\) by a wide margin even though the model gives no prime cofactors. Thus the *actual proved lower inequality* from F19 is compatible with this hypothetical limiting measure; it is not replaced by that measure as an actual theorem.

Finally there is an exact diagnostic of the missing signed moment. For any normalized time \(v\in[.476,.524]\) all three \(x_i\) are active and no two-coordinate subset is active, hence \(R_v(X)=1-2v\), \(R_v(U)=v\), and \(\sum_iR_v(Y_i)=R_v(X)+2v\). Reading residual parity, \(\mu(X)=\mu(U)=-1,\ \mu(Y_i)=+1\). The signed transaction therefore has value
\(\sum R_v(Y_i)+R_v(X)+2R_v(U)=2\) per balanced triple, thus its integral is **exactly \(+1\)** because \(\nu(B)=1/2\). The original signed continuum first moment is zero by D19 (\(G(-1,v)=0\)); hence this adjusted model has signed first moment exactly one at both critical and reflected times. With the physical normalization of §1 its \(V_F/H=\langle1-\beta\rangle\) exactly, saturating the no-prime-cofactor relation (49.5). In particular the below-half signed strict gap isolated there is not one of the already preserved unsigned comparisons or the total mixed-detector bound.

If desired this trade can be implemented as a bounded **reweighting of the true first-prime sample on the altered labeled configurations**: set the multiplier to zero when \(T\) is prime; use the same F12 \(1+g\) on residual semiprimes and \(1-1/(2M)\) on balanced residual triples. All altered residual prime factors have normalized residual exponent \(\ge.048\) whenever there is more than one, thus actual exponent \(\ge .048(.9958-o(1))>.047\), exceeding every prescribed mark exponent. They cannot introduce an extra choice of either marker. Whenever \(T\) is prime the same uniqueness holds on the central interval. Thus the modified objects carry unique labels. F15/D7's finite fixed compact angular actual-prime convergence transfers any fixed finite list of tests on these altered ranks on the same density-one sets of targets, with normalizations determined by their physical degree. This is exactly the limited almost-all reweighting scope of F12: it does not transfer prime congruence errors, arbitrary-log estimates such as (49.7), or a pointwise D17 cap for the artificially changed arithmetic weights. The angular density cap verified above is a cap of the limiting **model**; the actual arithmetic upper (49.9) was proved separately on the unmodified true sample. No modified sample is asserted to satisfy every known true arithmetic identity.

**Remaining gap.** A true strict signed gap for \(V_F\) at the actual conditional critical time would isolate the prime-cofactor component. The present separately proved upper is non-strict at the natural leading size. The added cubic comparison (49.7) is a real all-target arithmetic moment theorem, but all times charged below the half-level satisfy the exact angular trade and do not force that strict gap. A larger-union three-factor constraint or a genuine signed conditional cofactor estimate would be new information. Neither is supplied by this note.

## Machine scope

The companion exact integer checker validates the reflected identities, short cubic algebra, signed transaction at both reflected times, and the rational strict cap/scale inequalities. It is not a formalization of BV, multiplicative sieve tail estimates, conditional angular transfer, or any conjecturally signed critical estimate.

Actual V8 check: PASS exact reflection 151056; short cubic 150192; single/sign 52416; rational constants passed.
