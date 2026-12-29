# A32: A proved high-scale block Gram law and parity baseline for fixed even cofactors

**Status (post-GRH).** We prove a constant-precision asymptotic for an actual block-diagonal part of A31's dual true-prime variance, at the full \(N^2\) scale along the even moduli \(N=mq\), with any fixed even integer \(m\ge2\) and prime \(q\to\infty\), \(q\nmid m\). No modulus averaging, distributional assumption on zeros or unknown prime-pair bound is used. CRT gives a local Gauss phase; remarkably, its expected prime mass cancels exactly in every sufficiently long block, including the principal local character. A GRH short-interval mean square plus a discrete sampling argument makes the centered block correction power-small. The remaining unknown is a genuine cross-block covariance. A phase average evaluates the actual two-scale signed difference, and its even/odd block baselines have an explicit negative constant gap. The untwisted phase \(\theta=0\), all-moduli extension, inverse parity and Goldbach remain unproved.

## 1. Exact factorization at actual even moduli \(N=mq\)

Fix \(m\) as above, write \(N=mq\), \(\phi_N=\varphi(m)(q-1)\), and retain the real fixed \(f\) and reciprocal transform \(F,F_0,F_1\) of A31. Fix \(C>1\), \(N/C\le X\le N\), and put \(T=XN\asymp_m q^2\). The actual true-prime variance (31.4)–(31.5) over all nonprincipal characters modulo \(N\) is
\[
 \mathcal V_N(X;f)=\frac4{XN^2\phi_N}
  \sum_{\chi\ne\chi_0}\left|\sum_{\substack{M\in\mathcal S_N\\p\nmid N}}
       G_N(M,\bar\chi)\chi(p)\log p\,F_{\epsilon_\chi}(Mp/T)\right|^2. \tag{32.1}
\]
This is an actual prime/Gauss norm, not its conjectured ratios model. A31 establishes its use in the actual reflected derivative with a power-small error. The symbols \(M\in\mathcal S_N\) mean positive integers supported on primes dividing \(N\), including 1.

Decompose \(\chi=\omega\chi_q\) by CRT, where \(\omega\bmod m\) may be any character and \(\chi_q\bmod q\). The terms with \(\chi_q\) principal and \(\omega\) nonprincipal have primitive conductor \(\le m\); their **actual normalized variance contribution** is \(O_{m,f,C}(N^{-c})\) for some fixed \(c>0\) by A29 §5's low-conductor deletion (choose e.g. \(\Delta=1/2\) and a sufficiently small \(\nu\) in its proof). That estimate applies to the separate terms of this positive norm by the Gauss expansion and its uniform prime-sum bounds, not by pretending the restricted family is the full residue projector. Thus from now on \(\chi_q\ne\chi_{0,q}\); at prime \(q\) it is primitive.

Use integer inverses \(\bar q_m=q^{-1}\bmod m,\ \bar m_q=m^{-1}\bmod q\). CRT gives the exact additive character factorization \(e_N(Ma)=e_m(M\bar q_m a_m)e_q(M\bar m_q a_q)\). Therefore
\[
 G_N(M,\bar\chi)=G_m(M\bar q_m,\bar\omega)\,G_q(M\bar m_q,\bar\chi_q).
\]
The second Gauss factor vanishes when \(q\mid M\) and otherwise equals
\(\tau(\bar\chi_q)\chi_q(M\bar m_q)\). Only \(M\in\mathcal S_m\) remain. Define
\[
 g_\omega(M)=G_m(M\bar q_m,\bar\omega),\qquad
 b_{\omega,e}(z)=
 \begin{cases}
    g_\omega(M)\omega(p)\log p\,F_e(z/T),&z=Mp,\ M\in\mathcal S_m,\ p\nmid mq\text{ prime},\\
    0,&\text{otherwise}.
 \end{cases}
\]
The factorization of \(z\) in this definition is unique (take its full \(m\)-part); when nonzero \(q\nmid z\). If \(\epsilon_\omega,\epsilon_{\chi_q}\in\{0,1\}\) denote parity exponents, put \(e=\epsilon_\omega+\epsilon_{\chi_q}\pmod2\). The inner aggregate of (32.1) equals
\(\tau(\bar\chi_q)\chi_q(\bar m_q)\sum_{z\ge1}b_{\omega,e}(z)\chi_q(z)\).
Since \(|\tau(\bar\chi_q)|^2=q\),
\[
 \mathcal V_N(X;f)=\mathcal V^{\rm hi}_{m,q}(T)+O(N^{-c}),\quad
 \mathcal V^{\rm hi}_{m,q}(T)=
   \frac4{mT\varphi(m)(q-1)}
       \sum_{\omega\bmod m}\sum_{\chi_q\ne\chi_{0,q}}
          \left|\sum_{z\ge1} b_{\omega,e}(z)\chi_q(z)\right|^2. \tag{32.2}
\]
We used \(XN^2=NT=mqT\). All sums are absolutely convergent for fixed parameters by Schwartz decay; the norm refers to true primes with their full fixed-\(m\) smooth multipliers.

## 2. Half-block covariance and an exact phase average

Partition the positive real line into half-open blocks
\[
 I_j=[j q/2,(j+1)q/2),\quad j=0,1,2,\ldots,
\]
intersected with positive integers when summing. For a nonzero \(b(z)\), \(z\bmod q\) is in \(\{1,\ldots,q-1\}\). On any one block the residues lie all in the lower or all in the upper half of that set, with no wrap-around. Thus for \(z,z'\) in a common block with nonzero coefficients, \(z\equiv z'\pmod q\) iff \(z=z'\), and \(z+z'\not\equiv0\pmod q\). The latter follows because \(q\) is odd; lower+lower \(<q\), upper+upper \(>q\) and \(<2q\). Endpoints with residue 0 already have zero coefficients.

Define the complex block vector \(A_{\omega,\chi_q,j}(T)=\sum_{z\in I_j} b_{\omega,e}(z)\chi_q(z)\). The coherent variance with an auxiliary phase on the block index is
\[
 \mathcal V^{\rm hi}_{m,q}(T,\theta)
   =\frac4{mT\varphi(m)(q-1)}\sum_\omega\sum_{\chi_q\ne\chi_{0,q}}
           \left|\sum_{j\ge0}e^{ij\theta}A_{\omega,\chi_q,j}(T)\right|^2.
\]
The actual high-conductor expression in (32.2) is \(\theta=0\). For each fixed \(q,T\) these series are absolutely and uniformly convergent in real \(\theta\), hence continuous. Averaging over a full auxiliary phase gives the exact incoherent block norm
\[
 \mathcal D_{m,q}(T):=\frac1{2\pi}\int_0^{2\pi}\mathcal V^{\rm hi}_{m,q}(T,\theta)\,d\theta
 =\frac4{mT\varphi(m)(q-1)}\sum_{\omega}\sum_{\chi_q\ne\chi_{0,q}}
                         \sum_{j\ge0}|A_{\omega,\chi_q,j}(T)|^2. \tag{32.3}
\]
This averaging does **not** average the modulus or change the fixed prime data; it only kills coherence between distinct blocks. It is not an evaluation at \(\theta=0\).

For a fixed \(\omega,j\), sum over the two \(q\)-parity groups separately, including the correct subtraction of the principal \(q\)-character on its even group. The exact projector is \((q-1)(1_{z=z'}+(-1)^{\epsilon_{\chi_q}}1_{z+z'\equiv0})/2\) for the complete parity family on this block; the second term vanishes. Thus the diagonal for each parity is \((q-1)/2\) times its sum of squares, and if the excluded principal character is even there is the subtraction \(|\sum_{z\in I_j} b_{\omega,\epsilon_\omega}(z)|^2\). At each \(M\), additive/character Parseval on the unit group modulo \(m\) gives
\[
 \sum_{\omega\bmod m}|G_m(M\bar q_m,\bar\omega)|^2=\varphi(m)^2
\]
even if \(M\) is nonunit modulo \(m\), since the additive phase has modulus one on each unit and \(|\omega(p)|=1\) for \(p\nmid m\). It follows that
\[
 \boxed{
 \mathcal D_{m,q}(T)=
   \frac{2\varphi(m)}{mT}\sum_{M\in\mathcal S_m}\sum_{p\nmid mq}
               (\log p)^2 |F(Mp/T)|^2
     -\frac4{mT\varphi(m)(q-1)}
          \sum_\omega\sum_{j\ge0}
               \left|\sum_{z\in I_j}b_{\omega,\epsilon_\omega}(z)\right|^2 .
 }\tag{32.4}
\]
The negative principal correction is not omitted. The next sections estimate it, with no hypothesis about long prime pairs.

For reference the special \(m=2\) case has only the principal local character and \(g(1)=-1,\ g(2^l)=+1\) for \(l\ge1\). Then the subtraction is exactly \(2/[T(q-1)]\sum_j|\sum_{z\in I_j} b_0(z)|^2\). Its disappearance after normalization involves the exact opposing local signs, not indiscriminate replacement by absolute values.

## 3. Fixed-character Selberg mean square: a sufficient self-contained proof under GRH

For a character \(\omega\bmod m\) (with fixed \(m\)), let
\[
 E_\omega(x,h)=\sum_{x<n\le x+h}\Lambda(n)\omega(n)-1_{\omega=\omega_0}h,
\]
with \(\omega_0\) principal modulo \(m\). We use
\[
 \int_Y^{2Y}|E_\omega(x,h)|^2 dx \ll_m Yh\,\log^2(2Y),
                  \qquad Y\ge2,\quad 1\le h\le Y. \tag{32.5}
\]
For completeness the standard GRH explicit-formula proof extends uniformly here; \(m\) is fixed and no large-modulus fine PC enters. Replacing \(\omega\) by its primitive inducing character changes the partial sums by \(O_m(\log(2Y))\) on this range, from the finitely many omitted prime power bases. The standard explicit formula for that primitive L-function (including zeta for conductor 1) gives for nonintegral endpoints, hence almost everywhere,
\[
 E_\omega(x,h)
   =-\lim_{U\to\infty}\sum_{|\gamma|\le U}
          \frac{(x+h)^{1/2+i\gamma}-x^{1/2+i\gamma}}{1/2+i\gamma}
      +O_m(\log(2Y)).
\]
One may use symmetric cutoffs through heights avoiding zeros; trivial-zero and endpoint-at-zero terms on \(x\ge2\) are included in the logarithmic error. Zeros are counted with multiplicity and both positive and negative ordinates, including possible ordinate zero. There is a pole/main term \(h\) only for the principal primitive character. This is the ordinary explicit formula with GRH, not a pair-correlation assertion.

A useful elementary mean-value inequality for finitely many zeros in \(|\gamma|\le2U\) and coefficients \(c_\gamma\) is
\[
 \int_J\left|\sum_\gamma c_\gamma e^{i\gamma v}\right|^2dv
       \ll_m \log(2+U)\sum_\gamma |c_\gamma|^2
\]
on any interval \(J\) of bounded fixed length. To see it, majorize the interval by a smooth compact bump translated to \(J\). Its Fourier transform is \(O((1+|\gamma-\gamma'|)^{-2})\). Each row of the absolute kernel has sum \(O_m(\log(2+U))\), from the elementary local zero count \(O_m(\log(2+|t|))\) per unit-height bin. The row-sum bound (or \(2|ab|\le|a|^2+|b|^2\)) proves the inequality without requiring separated simple zeros.

Split the zeros at \(V=Y/h\ge1\). For \(|\gamma|\le V\), write the divided difference as \(\int_x^{x+h}u^{-1/2+i\gamma}du\). Cauchy in this interval and then \(u=e^v\) in the outer integral give a squared integral bound
\(O_m(h^2\,V\log^2(2V))\) by the preceding mean-value inequality and total zero count \(O_m(V\log(2V))\). This is \(O_m(Yh\log^2(2Y))\).

For \(|\gamma|>V\), split into dyads \(U<|\gamma|\le2U\). Each of the two endpoint sums \(\sum x^{1/2+i\gamma}/(1/2+i\gamma)\) and its \(x+h\) counterpart has squared integral \(O_m(Y^2 U^{-1}\log^2(2U))\): use the same mean-value bound after the logarithmic change of variable, and \(\sum_{\gamma\text{ in dyad}}|\rho|^{-2}\ll_m U^{-1}\log(2U)\). Minkowski over \(U=2^kV\) now gives \(O_m(YV^{-1/2}\log(2V))\) for the high-part \(L^2\) norm, with convergent dyadic sum. This works for incomplete cutoff dyads as well. Square and use \(V=Y/h\); the logarithmic ordinary error has squared integral \(O_m(Y\log^2(2Y))\), at most the target since \(h\ge1\). Passing to the explicit-formula limit by Fatou or \(L^2\) convergence proves (32.5). The fixed-character proof needs only GRH and the standard zero-count/explicit-formula inputs, not a modulus-average Selberg asymptotic.

We also need actual **grid** values, not merely a continuous average. Let \(x_i\in[Y,2Y]\) be equally spaced by \(h\) (or any subset of such a grid), and suppose \(h\ge4\). Choose \(\Delta=\sqrt h/2\le h/2\). For \(x_i\le t\le x_i+\Delta\), the two shifted endpoints change the character von Mangoldt sum by at most \(O((\Delta+1)\log(4Y))\), just by absolute values and counting integers. The main term is unchanged. The small intervals are disjoint, so (32.5) on a slightly enlarged range yields
\[
 \sum_i |E_\omega(x_i,h)|^2
 \ll_m \Delta^{-1}Yh\log^2(4Y)
       +(Y/h+1)(\Delta+1)^2\log^2(4Y)
 \ll_m Y\sqrt h\,\log^2(4Y). \tag{32.6}
\]
This holds for complex characters since the triangle and Cauchy inequalities used modulus throughout. Replacing half-open real endpoint intervals by \((x_i,x_i+h]\) changes at most two integer contributions per block; their \(O(\log(4Y))\) cost has squared sum at most \(O((Y/h+1)\log^2(4Y))\), within the bound. This is why no unproved sampling of continuous mean square at a sparse grid is needed.

## 4. Cancellation of the principal half-block means

We prove uniformly for \(T\asymp_m q^2\) and each fixed \(\omega\bmod m\)
\[
 \sum_{j\ge0}\left|\sum_{z\in I_j}b_{\omega,\epsilon_\omega}(z)\right|^2
        \ll_{m,f,C} Tq\,q^{-c_1} \tag{32.7}
\]
with a fixed \(c_1>0\). This is the nontrivial centered correction in (32.4). Write \(e=\epsilon_\omega\), \(h_0=q/2\). Group blocks by their starting point \(z_j=jh_0\) dyadically in \(Z\le z_j<2Z\), \(Z\ge q\); their number is \(O(Z/q)\). The initial bounded number of blocks with \(z_j<q\) contributes at most \(O_m(q^2\log^{C_m}(2q))\) by the elementary mass bound below, which is power-small compared with \(Tq\).

Throughout a dyadic group put \(L_Z=\log(4Z+4q)\). The fixed-\(m\) smooth counts satisfy
\[
 \#\{M\in\mathcal S_m:M\le 4Z\}\ll_m (1+L_Z)^{\omega(m)},\qquad
 \sum_{M\in\mathcal S_m}M^{-\alpha}<\infty\ \ (\alpha>0).
\]
Also \(|g_\omega(M)|\le\varphi(m)\). Hence the total absolute prime mass in each block, before its test factor, is \(\ll_m L_Z(q+(1+L_Z)^{\omega(m)})\), by the bound \(O((h_0/M+1)L_Z)\) on prime sums in the corresponding interval. On each block replace \(F_e(z/T)\) by \(F_e(z_j/T)\). The error is bounded by this mass times \((q/T)\sup_{y\in I_j/T}|F'_e(y)|\). For each fixed integer \(D>0\) the function and derivative are bounded there by \(O_{f,D}((1+Z/T)^{-D})\), since \(F\) is Schwartz. Thus the resulting squared-error sum over this group is
\[
 \ll_{m,f,D}\frac Zq\,L_Z^{C_m}
       (q/T)^2(q+(1+L_Z)^{\omega(m)})^2(1+Z/T)^{-2D}.
\]
Its sum normalized by \(Tq\) is power-small because \(T\asymp q^2\); the geometric dyadic sums of \(Z(1+Z/T)^{-2D}\) times log powers are \(O(T\log^{C_m}(2T))\).

Now consider the unweighted prime masses with the factor \(F_e(z_j/T)\) outside. Fix \(\eta=1/4\) and first use \(M\le q^\eta\). The \(p\)-interval of a given block has left endpoint \(x_j=z_j/M\) and length \(h_M=h_0/M\); the endpoints are spaced by \(h_M\). The scale is \(Y=Z/M\ge h_M\) and \(h_M\gg q^{3/4}\). The character mean-square grid estimate (32.6) therefore gives
\[
 \left(\sum_j |E_\omega(x_j,h_M)|^2\right)^{1/2}
        \ll_m \sqrt Z\,q^{1/4}M^{-3/4}L_Z. \tag{32.8}
\]
When passing from \(\Lambda\) to true primes \(p\) we make no prime-pair assumption. The \(p^a\), \(a\ge2\), mass in the union of these disjoint intervals is \(\ll \sqrt{Z/M}\,L_Z^{C}\), by elementary counting. Its maximum mass per interval is \(\ll(h_M+1)L_Z\). The sum of the squares of these masses is bounded by their total times their maximum, so its square root is \(\ll q^{1/2}Z^{1/4}M^{-3/4}L_Z^{C}\). This argument works also with \(\omega(p^a)\) present by taking absolute values. The primes dividing \(m\) are already excluded by extending \(\omega\) by zero on nonunits. The omitted prime \(p=q\) has at most one occurrence in the union for a given \(M\), costing \(O(L_Z)\) in norm. Summed over \(M\le q^\eta\) this is \(O_m(L_Z^{C_m})\), since the number of these \(M\)'s is polylogarithmic.

Multiply each such prime error by \(g_\omega(M)\) and sum in \(M\) using Minkowski. The convergent series \(\sum M^{-3/4}\) shows that the squared group error from these operations, **before** the bounded outside \(F_e\), is
\[
 \ll_m \bigl(Z q^{1/2}+q\sqrt Z+1\bigr)L_Z^{C_m}. \tag{32.9}
\]
This does not rely on cancellation between short-interval errors for different \(M\)'s.

For \(M>q^\eta\), Rankin gives \(\sum_{M>q^\eta, M\in\mathcal S_m} M^{-1}\ll_m q^{-\eta/2}\); all contributing \(M\le4Z\) are counted by the elementary smooth count. The entire tail mass per block is bounded by
\[
 \ll_m L_Z\{q^{1-\eta/2}+(1+L_Z)^{\omega(m)}\}.
\]
Its squared group sum is \(\ll_m Zq(q^{-\eta}L_Z^2+q^{-2}L_Z^{C_m})\). This also covers comparison with any omitted main terms at most \(O(q\sum_{M>q^\eta}M^{-1})\) per block. The use of a small fixed exponent \(\eta\) is only to make \(h_M\) large in (32.8); no unsupported uniformity over a growing cofactor \(m\) is asserted.

The main mass for each retained \(M\) is \(1_{\omega=\omega_0}h_0 g_\omega(M)/M\). If \(\omega\ne\omega_0\) this is zero. If \(\omega=\omega_0\), then \(g_{\omega_0}(M)=c_m(M\bar q_m)=c_m(M)\), since \(\bar q_m\) is a unit. Its complete sum is **exactly zero**:
\[
 \sum_{M\in\mathcal S_m}\frac{c_m(M)}M
 =\prod_{\ell^a\parallel m}\sum_{j\ge0}\frac{c_{\ell^a}(\ell^j)}{\ell^j}
 =0. \tag{32.10}
\]
Indeed the \(j<a-1\) values are 0, the \(j=a-1\) term equals \(-1\), and the terms \(j\ge a\) sum to \(+1\) by the geometric series with numerator \(\varphi(\ell^a)\). At least one prime divides \(m>1\); all factors are absolutely convergent. Thus there is no principal local mean of order the block length, even for nonsquarefree \(m\). Truncating \(M\le q^\eta\) only leaves the tail-sized mean already bounded.

Combine (32.9), the tail bounds and exact (32.10), multiply by the exterior \(F_e(z_j/T)\) and include the variation error estimated above. Sum all dyadic \(Z\ge q\) using the Schwartz factor \((1+Z/T)^{-2D}\) with fixed large \(D\). Specifically \(\sum_Z Z(1+Z/T)^{-2D}L_Z^B\ll_B T\log^B(2T)\), and similarly with \(\sqrt Z\), since for \(Z<T\) the dyadic sizes sum geometrically and for \(Z>T\) the test decays. Upon division by \(Tq\), (32.9) gives
\(O_m(q^{-1/2}\log^{C_m}(2T)+T^{-1/2}\log^{C_m}(2T))\); the tail gives \(O_m(q^{-\eta}\log^{C_m}(2T))\). The initial blocks, omitted-prime terms and variation errors are also power-small. With \(T\asymp q^2,\eta=1/4\) these prove (32.7) for any sufficiently small fixed \(c_1>0\). In particular the second term of (32.4), whose coefficient is \(O_m((Tq)^{-1})\), is \(O(q^{-c_1})\).

This is an actual fixed-even-modulus **centered correction estimate** on the critical dual prime scale. Its cancellation is due to the local CRT Gauss phases and short-interval mean square for the **fixed local modulus \(m\)**; it does not estimate prime residue covariance across blocks modulo the large prime \(q\).

## 5. Constant-precision diagonal law and exact parity gap

For \(Q(y)=|F(y)|^2\), the usual weighted prime number theorem under RH gives, uniformly \(Y\ge2\),
\[
 \frac1Y\sum_{p}(\log p)^2Q(p/Y)
     =(\log Y)I_0+I_1+O_f(Y^{-1/2}\log^C(2Y)),\qquad
 I_0=\int_0^\infty Q(y)dy,\quad I_1=\int_0^\infty(\log y)Q(y)dy. \tag{32.11}
\]
One proof writes the sum as \(\int \log x\,Q(x/Y)\,d\vartheta(x)\), uses \(\vartheta(x)=x+O(x^{1/2}\log^2(2x))\), and integrates by parts in the error; the scaled derivative and the logarithmic weight have finite integrals because \(Q\) is smooth at zero and Schwartz at infinity. Extending the main integral down to zero costs only \(O_f(1)\) before the normalization, since \(\log x\) is locally integrable. The same proof applies to \(Q=F_e^2\).

Apply (32.11) with \(Y=T/M\) for \(M\le q^\eta\), where \(Y\) is large uniformly. The omitted primes \(p\mid mq\) cost at most \(O_{m,f}(\log^2(2q))\) per \(M\) before normalization, so their combined cost is power-small. The prime theorem errors after division by \(T\) sum to \(O_{m,f}(T^{-1/2}\log^C(2T))\) by \(\sum M^{-1/2}<\infty\). For \(M>q^\eta\), the elementary bound \(\sum_p(\log p)^2Q(p/Y)\ll_f Y\log^C(2+Y)\) for \(Y\ge1\) follows from trivial integer counts and Schwartz decay; for \(0<Y<1\) the rapid decay gives \(O_f(Y)\). The entire tail divided by \(T\) is \(O(q^{-\eta/2}\log^C(2T))\) by Rankin. These estimates justify extending both main smooth sums over all \(M\). Their elementary Euler values are
\[
 \sum_{M\in\mathcal S_m}M^{-1}=\frac m{\varphi(m)},\qquad
 \sum_{M\in\mathcal S_m}\frac{\log M}{M}=\frac m{\varphi(m)}\,\kappa_m,
             \quad \kappa_m=\sum_{\ell\mid m,\ \ell\text{ prime}}\frac{\log\ell}{\ell-1}. \tag{32.12}
\]
The tail with a logarithmic factor is also power-small by Rankin.

Substitute (32.11)–(32.12) into (32.4), and use (32.7). We obtain the **proved additive-constant precision** block law
\[
 \boxed{\ \mathcal D_{m,q}(T)=2(\log T-\kappa_m)I_0+2I_1+O_{m,f,C}(q^{-c_2}).\ } \tag{32.13}
\]
Here \(c_2>0\) fixed can be taken small, and the error is uniform on the scale interval. By Plancherel with Fourier convention \(e^{-2\pi ixy}\), \(F\) is the Fourier transform of the real positive-axis function \(f(1/u)/u\) extended by zero. Its squared norm is \(\int f(v)^2dv\) by the reciprocal substitution. Since \(|F(-y)|=|F(y)|\), \(2I_0=\int f^2\). Thus (32.13) explicitly equals
\((\log T-\kappa_m)\int f^2+2\int_0^\infty \log y\,|F(y)|^2dy+O(q^{-c_2})\).

We can also compute the two **total-parity** baselines separately with the same normalization as (32.3), not probability-normalizing each parity a second time. For \(e=0,1\) retain only characters of total parity \(e\), meaning the \(q\)-parity group is \(e-\epsilon_\omega\). The same within-block orthogonality gives one diagonal for each \(\omega\) and a principal subtraction only when \(e=\epsilon_\omega\). Bound that subtraction by (32.7). Hence
\[
 \mathcal D_{m,q,e}(T)
 = 2(\log T-\kappa_m)\int_0^\infty F_e(y)^2dy
      +2\int_0^\infty\log y\,F_e(y)^2dy+O(q^{-c_2}). \tag{32.14}
\]
Cosine- and sine-transform Plancherel on the positive half-line each gives \(\int_0^\infty F_e^2=\tfrac14\int f^2\), either by even/odd extensions of \(f(1/u)/u\) or the full Fourier formula. The logarithmic parity gap is in fact explicit. From \(F_0^2-F_1^2=\Re(F^2)\),
\[
 \int_0^\infty \log y\, (F_0^2-F_1^2)(y)dy
 =-\frac14\int_0^\infty\!\int_0^\infty \frac{f(u)f(v)}{u+v}\,du\,dv. \tag{32.15}
\]
For a direct legitimate computation insert \(e^{-\varepsilon y}\), expand the real part of the Fourier products, and use the \(s\)-derivative at \(s=1\) of
\(\Gamma(s)\Re(\varepsilon-2\pi i c)^{-s}\) for real \(s\), \(c=1/u+1/v\). As \(\varepsilon\downarrow0\) this derivative is \(-1/(4c)\) (equivalently differentiate \(\Gamma(s)(2\pi c)^{-s}\cos(\pi s/2)\)). The \(c\)'s lie in a compact positive interval because \(f\) is compactly supported away from zero, ensuring uniform limits. On the original \(y\) side Schwartz decay and local integrability of \(\log y\) justify removing the Abel factor. The factor \(1/(uv)\) in the Fourier product changes \(1/c\) exactly to \(uv/(u+v)\). This proves (32.15) with the stated sign and normalization.

Consequently, for our nonnegative nonzero \(f\),
\[
 \boxed{\ \mathcal D_{m,q,0}(T)-\mathcal D_{m,q,1}(T)
       =-\frac12\int\!\!\int\frac{f(u)f(v)}{u+v}\,du\,dv
                   +O(q^{-c_2})<0\quad(q\text{ sufficiently large}).\ }\tag{32.16}
\]
This is a strict additive-constant parity gap in the **incoherent block variances** at the actual high scale; it is not the parity gap of the untwisted full norms claimed pointwise. The difference is independent of \(T\) to the power-small error, so its finite scale difference vanishes to that accuracy.

## 6. The precisely isolated cross-block covariance; what is still missing

Take fixed \(\lambda>2\sup\operatorname{supp}f,\lambda>1\) as in A31; the detector \(W_\lambda=V-\lambda V(\lambda u,\lambda v)\) has positive alias-free Goldbach boundary, and its actual compact reflected derivative is \(-2\) times the two-scale variance difference. Put \(T_1=N^2,\ T_0=N^2/\lambda\). The exactly phase-averaged high-scale difference is now **proved**:
\[
 \frac1{2\pi}\int_0^{2\pi}
       \{\mathcal V^{\rm hi}_{m,q}(T_1,\theta)-\mathcal V^{\rm hi}_{m,q}(T_0,\theta)\}\,d\theta
   =(\log\lambda)\int f^2+O(q^{-c_2})>0 .
 \tag{32.17}
\]
The corresponding phase-averaged \(-2\) multiple is strictly negative, with an explicit leading constant, and the two total-parity phase-averaged differences each equal \(\tfrac12(\log\lambda)\int f^2\) with power error. This is a real signed high-scale calculation without assuming phase stationarity. In particular there exist auxiliary phases giving the negative derivative sign, by continuity and the positive average. The phase was introduced as an analytical probe on the actual same-modulus prime sums; there is no inference that its untwisted value is such a phase.

To state precisely the remaining unaveraged quantity, write
\[
 C_\ell(T)=\frac4{mT\varphi(m)(q-1)}
       \sum_{\omega}\sum_{\chi_q\ne\chi_{0,q}}
          \sum_{j\ge\max(0,-\ell)}
                 A_{\omega,\chi_q,j+\ell}(T)\,
                   \overline{A_{\omega,\chi_q,j}(T)},\qquad \ell\in\mathbb Z .
\]
All these are actual finite-energy arithmetic covariances of half blocks (with Schwartz tails). Absolute summability over \(\ell\) for fixed \(q,T\) follows from the absolute convergence of the block series. In particular \(C_{-\ell}=\overline{C_\ell}\), \(C_0=\mathcal D_{m,q}\), and
\[
 \mathcal V^{\rm hi}_{m,q}(T,\theta)=\sum_{\ell\in\mathbb Z}C_\ell(T)e^{i\ell\theta}.
\]
Thus (32.2), (32.13) and A31 give the following actual untwisted reduction with known additive main term:
\[
 \begin{aligned}
 \mathcal V_N(N;f)-\mathcal V_N(N/\lambda;f)
   =(\log\lambda)\int f^2+
      2\Re\sum_{\ell\ge1}\{C_\ell(T_1)-C_\ell(T_0)\}+O(q^{-c}),\\
 \partial_w^2J_N^\vee(N,W_\lambda,0)
   =-2(\log\lambda)\int f^2
       -4\Re\sum_{\ell\ge1}\{C_\ell(T_1)-C_\ell(T_0)\}+O(q^{-c}).
 \end{aligned}\tag{32.18}
\]
There is some fixed \(c>0\), taking the minimum of the earlier power margins. A sufficient one-sided compact reflected estimate requires the displayed cross-block real sum to be bounded below by \(-\tfrac12(\log\lambda)\int f^2-o(1)\); compact stationarity would require equality up to \(o(1)\). These are explicit testable **interference-only** conditions. The computed positive diagonal does not prove either of them. The missing sums correspond to different \(q\)-half blocks with overlapping or opposite residues, where prime correlations can genuinely occur. The Gram positive definiteness of \(C\) does not force the sign of its difference at two scales or of the sum of its nonzero Fourier coefficients.

This separates a same-modulus, full-critical-scale arithmetic part of the A31 covariance, rather than only a low-support two-zero formula. We used a fixed cofactor \(m\), not a generic even modulus; in particular the fixed-character mean-square proof does not yield uniformity for rapidly growing local \(m\). Known fixed-modulus pair-correlation ranges audited in A29 and A31 do not give the unaveraged cross-block sum (32.18). For recent comparison, [Surfaces associated to zeros of Dirichlet L-functions, arXiv:2612.24799](https://arxiv.org/abs/2612.24799) proves moments using an additional **modulus family average**, which is not used here and does not identify the untwisted fixed-\(q\) phase. The proof of (32.5) above uses only the classical RH short-interval upper bound mechanism, not conjectured asymptotics for that Selberg integral. The new exact half-block phase decomposition and local expected-mass cancellation are actual statements about the prime/Gauss representation, not claims of priority for the classical explicit formula or Plancherel.

No estimate of A30's inverse-parity transformed weights or of the original Goldbach sum follows from the auxiliary phase average alone, and the positive direct bound for the detector should not be misstated as a Goldbach theorem.

## Verification

The companion exact-arithmetic JS checks half-block unit congruence and parity projectors, CRT exponent factorization, the local Ramanujan smooth Euler mass cancellation including powers of primes, the diagonal/local Gauss Parseval identity, Euler log-moment algebra, and the phase-coefficient decomposition on finite block data. The executed output was `PASS exact A32 checks: 1477398`. It does not certify GRH, analytic short-interval estimates or a true covariance cancellation in Lean.
