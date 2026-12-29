# A37: An actual compact reflected sign at the fixed inverse arithmetic scale

**Status (post-GRH).** At the fixed arithmetic scale \(X=1\), rather than \(X=N\), we prove a genuine *unaveraged* two-scale reflected sign for \(N=mq\) with fixed \(m\ge1\), prime \(q\to\infty,\ q\nmid m\). In particular every fixed even \(m\) gives actual even moduli, and \(m=1\) is the prime modulus setting of A30's inverse dilation. For the actual true-prime Gauss variance, the off-diagonal shifted-prime residual is bounded by an explicit scale-power \(O_{m,f,D}(X^{D-1})\) for \(0<X\le1\), with the constant independent of \(X,q\). The diagonal has the usual additive-precision logarithmic value for fixed \(X>0\). Hence for a sufficiently large **fixed** \(\lambda\), chosen after the off-diagonal bound, the actual compact reflected derivative at \(X=1\) has a strictly negative sign. This is not a sign theorem at the original critical scale \(X=N\), not an inverse-parity weighted theorem, and not Goldbach.

We independently read F1's balanced compact counterterm. Its zero-continuous-mass correction and full-component restoration of the even principal term are legitimate; that note leaves the signed arithmetic sum unestimated. Here no moving-annulus balance is needed: the full cosine transform has zero integral, and the absolute shifted pair bound is usable because the effective prime length is of order the large modulus instead of its square.

## 1. The theorem

Let \(N=mq\), with \(m\ge1\) fixed and \(q\) an odd prime not dividing \(m\), \(q\to\infty\). Assume Dirichlet GRH. Let \(f\in C_c^\infty((0,1))\) be real nonnegative, nonzero and positive near \(1/2\) as in A31; use its reciprocal Fourier and parity transforms \(F,F_0,F_1\). Write \(T=XN\), and define \(\mathcal V_N(X;f)\) by the actual centered **true-prime** variance formula of A31 (31.3)–(31.5) for this scale. For fixed \(X>0\) in a compact positive interval, we justify its relation to the actual compact reflected derivative below; the variance itself is defined for all \(X>0\).

Put
\[
 I_f=\int f(u)^2du,\qquad
 B_f=2\int_0^\infty\log y\,|F(y)|^2dy,\qquad
 \kappa_m=\sum_{p\mid m}\frac{\log p}{p-1}\quad(\kappa_1=0).
\]
We prove for each fixed \(0<X\le1\),
\[
 \boxed{\ \mathcal V_N(X;f)=(\log(XN)-\kappa_m)I_f+B_f
                           +E_{m,q}(X)+o_{m,f,X}(1),\ }\tag{37.1}
\]
where \(E_{m,q}(X)\) is a real actual off-diagonal shifted-prime sum after a smooth-multiplier truncation. For every fixed \(D>3\) its absolute modulus satisfies
\[
 \boxed{\ |E_{m,q}(X)|\le C_{m,f,D} X^{D-1}\qquad (0<X\le1),\ }\tag{37.2}
\]
for sufficiently large \(q\), with the bound uniform in \(X\) including very small positive \(X\). The asymptotic diagonal evaluation in (37.1) is only for fixed \(X>0\), not for \(X\) tending arbitrarily close to zero with \(q\); (37.2) is the uniform **off-diagonal** inequality.

For \(V=f\otimes f\), choose a real constant \(\lambda>1\), \(\lambda>2\sup\operatorname{supp}f\), and put \(W_\lambda=V-\lambda V(\lambda u,\lambda v)\) as A31. It is fixed, compact smooth, with a Mellin zero at \(s+t=1\) and positive formal boundary \(W_\lambda(u,1-u)=f(u)f(1-u)\). By the exact Mellin scale identity,
\[
 \partial_w^2 J_N^\vee(1,W_\lambda,0)
 =-2\{\mathcal V_N(1;f)-\mathcal V_N(1/\lambda;f)\}+O(N^{-c})
                                  \tag{37.3}
\]
for either fixed \(\lambda\) and some \(c>0\). There exists a sufficiently large **fixed** \(\lambda=\lambda(m,f)\) for which the right side is \(\le-1\) for all sufficiently large such \(q\). Indeed (37.1) gives the diagonal difference \((\log\lambda)I_f\) exactly up to \(o(1)\), \(I_f>0\); (37.2) bounds the total absolute difference of the two off-diagonal terms by \(2 C_{m,f,D}\), independently of the chosen \(\lambda\ge1\). Thus choose \((\log\lambda)I_f>2 C_{m,f,D}+2\). This proves a positive difference and hence a negative compact reflected derivative at the fixed inverse arithmetic scale, not a moving detector with a hidden \(\lambda\)-dependent loss.

## 2. Actual reflected derivative and CRT reduction at fixed scale

One must not directly import A29's power estimates at \(X=N\) to this shorter scale. Here are the required separate checks.

### 2.1 Extend the actual reflected recovery to fixed \(X>0\)

The proof of A21 (21.5) and A28 (28.9) applies uniformly for \(X\) in any fixed compact subinterval of \((0,1]\). The regularization error on the moved denominator lines contains \(X^{1+2c}N^{1+2c}\), which only decreases at these scales. The Fourier product coordinate remains \(XN\) exactly; after cutting at \(|z_i|\le XN\,N^\nu\), the physical smoothed numerator arguments are bounded by \(C_V N^{1+\nu}\) because one divides the product divisor bound by \(X\). Thus the same fixed-power smoothing parameters remove the numerator smoothing, with the same Schwartz bounds on the tails. The purely algebraic axis cancellation holds before unsmoothing, with no \(X\)-range restriction. This extends the full actual product identity across \(X=1\) to every such fixed compact interval, rather than quoting it outside its original statement.

For fixed \(X\asymp1\), A28 §5's sparse-side estimate uses the subpower count of \(N\)-smooth integers and \(\sum_{|z|\le U}|K_N(z,h)|\ll (U+N)\tau(N)\) with \(U=XN N^\nu\). Here division by \(X N^2\asymp N^2\) gives \(O(N^{-1+\nu+o(1)})\) for one smooth side. Differentiating by Cauchy's estimate on the fixed disk leaves the actual reflected derivative
\[
 \partial_w^2 J_N^\vee(X,V,0)=-2\mathcal V_{N,\Lambda}(X;f)+O(N^{-c}),
\]
where \(\mathcal V_{N,\Lambda}\) is A31's full external-prime-power centered Gram with the same normalization \(4/(XN^2\varphi(N))\) and the reciprocal transforms \(F_e\). The other terms have just been disposed of by the actual sparse-side bound at this scale. It remains to replace those external prime powers by true primes.

### 2.2 Split off the fixed-cofactor conductors, and the high CRT coefficient

Decompose \(\chi=\omega\chi_q\) with \(\omega\bmod m\), \(\chi_q\bmod q\) as in A32. The \(q\)-principal subgroup, excluding the original principal, has conductor \(r\mid m\) fixed. We delete its **actual full prime-power variance** separately here. Use the general A34 Gauss factorization: \(P\) includes the omitted prime \(q\) and fixed primes of \(m\), \(R_0\) is bounded depending on \(m\), and \(T_r=T/R_0\asymp_{m,X}q\). For each nonprincipal primitive \(\chi^*\bmod r\), GRH bounds weighted full external prime-power sums at scale \(U\) by \(O(\sqrt U\,L^C)\) for a fixed power \(C\) (Abel summation of the ordinary character von Mangoldt sum; remove the finitely many \(N\)-Euler bases with \(O(L\log(2+U))\) error). This bound holds also for \(0<U<1\) by direct Schwartz decay. The absolute smooth Euler factor satisfies
\(\sum_{v\in\mathcal S_P}|c_P(v)|/\sqrt v=\prod_{p\mid P}(\sqrt p+2)\ll_m\sqrt q\).
Thus the normalized (34.7) full-prime-power coordinate has squared contribution \(O_m(L^C/\varphi(N))\); there are only \(O_m(1)\) such characters. This deletes the actual low subgroup with a power error up to logs, without invoking the earlier high-scale low-conductor lemma.

For \(\chi_q\) nonprincipal, it is primitive and the CRT factorization of A32 applies. Denote \(g_\omega(v)=G_m(v\bar q_m,\bar\omega)\), a bounded quantity \(|g_\omega(v)|\le\varphi(m)\); for \(m=1\) it is defined as 1. The \(q\)-Gauss sum kills multipliers divisible by \(q\), so \(v\in\mathcal S_m\) only. With \(e=\epsilon_\omega+\epsilon_{\chi_q}\pmod2\), the high-subgroup full external-prime-power variance is
\[
 \frac4{m T\,\varphi(m)(q-1)}
 \sum_{\omega\bmod m}\sum_{\chi_q\ne\chi_{0,q}}
  \left|\sum_{v\in\mathcal S_m}\sum_{p\nmid N,\ a\ge1}
     g_\omega(v)\omega(p^a)\chi_q(vp^a)\log p\,F_e(vp^a/T)\right|^2.
 \tag{37.4}
\]
The primitive \(q\)-Gauss magnitude squared \(q\) is included in this prefactor, precisely as in A32. This formula uses the actual full prime-power coefficients after the reflected differentiation.

### 2.3 Proper powers are negligible at fixed \(X\)

In (37.4) the \(a\ge3\) inner contribution, estimated purely absolutely, is \(O_{m,f}(T^{1/3}L^C)\) by counting integers \(p^a\) and summing the convergent fixed-\(m\) series \(\sum_{v\in\mathcal S_m}v^{-1/3}\) with Schwartz tails. More explicitly at \(U=T/v\ge1\) the absolute count weighted by \(\log p |F_e(p^a/U)|\), summed \(a\ge3,p\), is \(O(U^{1/3}\log^C(2+U))\); this follows by dyads \(p^a\le U\) then \(p^a\asymp 2^k U\), using the elementary count \(O(Z^{1/3}\log Z)\) for these powers; for \(U<1\) rapid decay gives \(O(U^J)\). These bounds are uniform for \(X\le1\).

For \(a=2\), if the full character \(\omega\chi_q\) has nonprincipal square, GRH for \((\omega\chi_q)^2\) and Abel summation at prime length \(\sqrt{T/v}\), with the test \(F_e((p/\sqrt{T/v})^2)\), give \(O_{m,f}(T^{1/4}L^C)\) after summing \(\sum v^{-1/4}<\infty\). The square-principal exceptions have \(\chi_q^2=1\); there is at most one nonprincipal such \(q\)-character, and at most \(\varphi(m)\) choices for \(\omega\), so \(O_m(1)\) total. On these exceptions the elementary bound is \(O_{m,f}(T^{1/2}L^C)\). Since the normalization in (37.4) is \(\asymp_m 1/(Tq)\), the **pure proper-power squared norm** is \(O_{m,f,X}(q^{-c_1})\) for some fixed \(c_1>0\) when \(X\) is fixed positive (the \(T^{1/3}\) and \(T^{1/4}\) generic terms, and the \(q^{-1}\) exceptional proportion, all save a power). For the true-prime vector GRH and \(\sum_{v\in\mathcal S_m}v^{-1/2}<\infty\) give the inner bound \(O_{m,f}(\sqrt T L^2)\) uniformly, hence normalized total norm \(O_{m,f}(L^2)\). Cauchy-Schwarz bounds the mixed proper-power/true-prime terms by a power-small error as well. This proves the claimed derivative with the **true-prime** variance, at both fixed \(X=1\) and \(1/\lambda\). Together with the exact scaling identity of A31 it gives (37.3).

These checks also explain why no unproved low-conductor or proper-power deletion has been silently extrapolated from \(X=N\).

## 3. Reduction of the true-prime variance to a diagonal plus a fixed-\(q\) sieve problem

Use (37.4) with \(a=1\) only, and first cut \(v\in\mathcal S_m\) to \(v\le q^\eta\) with fixed \(\eta=1/8\). The omitted inner true-prime mass in a nonprincipal character is \(O_{m,f}(\sqrt T L^2 q^{-\eta/4})\), by the GRH transformed prime bound of A35 and
\(\sum_{v>q^\eta,v\in\mathcal S_m}v^{-1/2}\ll_m q^{-\eta/4}\).
Squared norm Cauchy-Schwarz gives a power-small error at fixed \(X>0\), even uniformly for \(0<X\le1\) in the true-prime variance comparison because the \(\sqrt T\) normalization cancels. The omitted ordinary diagonal likewise has power-small mass, by the elementary weighted prime-square bound and \(\sum v^{-1}<\infty\). All constants here are permitted to depend on the fixed cofactor \(m\), not on growing \(q\) or a future chosen \(\lambda\).

Complete the parity projector on \(\chi_q\) by restoring and subtracting its principal character. For \(\omega\ne\omega_0\) the resulting prime sum uses a nonprincipal character modulo the fixed \(m\); the RH/GRH transformed bound gives \(O_{m,f}(\sqrt T L^2)\). For \(\omega=\omega_0\), restoring the principal \(q\)-character occurs only on even parity, and the same bound follows from the full-weight identity \(\int_0^\infty F_0=0\) and RH, as proved in A35 (or by Fourier inversion of the reciprocal density compactly supported away from zero). Truncating the smooth multipliers alone preserves this estimate since it holds for each \(v\)-scale and \(\sum v^{-1/2}<\infty\). The omitted principal term in the normalization \(4/(mT\varphi(m)(q-1))\) is therefore \(O_{m,f}(L^C/q)\) when summed over the fixed number of local characters.

The restored projector is exactly
\((q-1)/2[1_{q\mid z-z'}+(-1)^{\epsilon_{\chi_q}}1_{q\mid z+z'}]\) on the \(q\)-unit product indices, with \(z=v p,z'=w p'\), \(v,w\le q^\eta\). Its ordinary positive diagonal yields, after summing all \(\omega\) using \(\sum_\omega |g_\omega(v)|^2=\varphi(m)^2\), the expression
\[
 \frac{2\varphi(m)}{m T}
    \sum_{\substack{v\in\mathcal S_m\\v\le q^\eta}}
             \sum_{p\nmid N}(\log p)^2|F(vp/T)|^2. \tag{37.5}
\]
For each parity group the local \(q\)-projector diagonal coefficient is the same, so summing the two groups gives \(|F|^2=F_0^2+F_1^2\). There is no negative diagonal because \(q\) is odd and \(z\) is a \(q\)-unit.

For fixed positive \(X\), RH weighted prime number theorem at \(T/v\gg_{m,X}q^{1-\eta}\) evaluates (37.5). Restore its negligible smooth tail as in A32. The exact Euler masses
\(\sum_{v\in\mathcal S_m}v^{-1}=m/\varphi(m)\) and
\(\sum \log(v)/v=(m/\varphi(m))\kappa_m\) then give
\[
 (37.5)=(\log T-\kappa_m)I_f+B_f+o_{m,f,X}(1).
\]
Here the factor \(2\int_0^\infty |F|^2=I_f\) is Plancherel on the reciprocal Fourier transform; for \(m=1\) the smooth set consists only of 1. The omitted primes dividing \(N\), PNT errors summed over \(v\), and smooth tail are all power-small up to logs for each fixed \(X>0\), exactly as in A32 but now \(T\asymp q\). This is not claiming a uniform diagonal expansion if \(Xq\) remains small.

It remains to bound the true-prime off-diagonal part after these projectors. If the same prime \(p=p'\) is external, positive congruence would force \(q\mid v-w\), thus \(v=w\) because \(v,w\le q^\eta<q/2\); negative congruence would force \(q\mid v+w\), impossible. Thus any retained off-diagonal congruence consists of distinct true primes, and it is of the form
\(v p-w p'=kq\) with \(k\ne0\), or \(v p+w p'=kq\) with \(k\ge1\). The local characters \(g_\omega,\omega\) have modulus bounded by the fixed cofactor; taking absolute values of all these weights costs only a constant depending on \(m\). No conjectural cancellation of their phases is used in the proof below.

## 4. A uniform elementary upper sieve for the two linear forms

We give the sufficient Selberg upper bound explicitly, tracking the uniformity in the growing shifts and arbitrary intervals. Let two distinct-form equations have been parametrized as
\[
 p=p_0+b t,\quad p'=p'_0\pm a t,\qquad (a,b)=1,\quad
      a,b\text{ supported on primes of fixed }m .
\]
Their determinant shift is \(nq\) with \(n\ne0\). In our application \(g=(v,w)\), \(a=v/g,b=w/g\), \(g\mid k\) necessary, and \(n=k/g\). At every odd prime \(\ell\nmid m kq\), both slopes are units and their two root residues in \(t\bmod\ell\) are distinct, so the root number \(\nu(\ell)\) is exactly 2. If no integral solutions or a slope-prime obstruction occurs, the actual pair count is zero; for an upper bound we may ignore such additional restrictions. We sieve only the good primes \(\ell\nmid 2m kq\).

Let \(t\) range over any real-endpoint interval of length at most \(U\), \(U\ge2\). For squarefree \(d\) composed of good primes, the number of \(t\)'s with \(d\mid P(t)P'(t)\) is \(\text{length}\,\nu(d)/d+O(\nu(d))\) by CRT and elementary residue counts, with \(\nu\) multiplicative and each local value 2. Put \(g_0(d)=\nu(d)/d,\ h(d)=\prod_{\ell\mid d}g_0(\ell)/(1-g_0(\ell))\), and \(G(z)=\sum_{d\le z}h(d)\) over good-prime squarefree \(d\) (including1). The elementary Selberg quadratic upper weight yields
\[
 \#\{t:\ P(t),P'(t)\ {\rm prime}\}
       \ll U/G(z)+z^6+z,\quad z=U^{1/10}. \tag{37.6}
\]
For detail, choose real weights \(\lambda_d\) supported on these \(d\le z\), \(\lambda_1=1\). For surviving integers the square \((\sum_{d\mid P(t)P'(t)}\lambda_d)^2\) equals1, and is nonnegative otherwise. If either prime itself is \(\le z\), there are at most \(2z\) exceptional parameter values as each affine form is injective. For the squared sum, the CRT main quadratic form is \(\sum_{d,e}\lambda_d\lambda_e g_0([d,e])\). Write
\[
 g_0([d,e])=g_0(d)g_0(e)\sum_{\ell\mid(d,e)}h(\ell)^{-1}.
\]
Diagonalize with \(y_\ell=\sum_{\ell\mid d}g_0(d)\lambda_d\); the main becomes \(\sum_\ell y_\ell^2/h(\ell)\), and \(\sum_\ell\mu(\ell)y_\ell=1\). Choose \(y_\ell=\mu(\ell)h(\ell)/G(z)\) and invert. This gives main \(1/G(z)\) and
\[
 \lambda_d=\frac{\mu(d)h(d)}{g_0(d)G(z)}
                \sum_{\substack{u\le z/d\\(u,d)=1}}h(u).
\]
In particular \(|\lambda_d|\le\prod_{\ell\mid d}(1-2/\ell)^{-1}\le3^{\omega(d)}\le d\) because good primes are odd. The absolute CRT error is at most \(\sum_{d,e\le z}|\lambda_d\lambda_e|\nu([d,e])\ll z^6\), by \(\nu([d,e])\le[d,e]\le z^2\). This proves (37.6) without an implied constant depending on the shift or slopes.

A sufficient lower bound for the Selberg denominator is
\[
 G(z)\gg \frac{\log^2(2z)}{J(mkq)},\qquad
 J(h)=\prod_{\ell\mid h,\ \ell>2}(1-2/\ell)^{-1}.
 \tag{37.7}
\]
To verify it with an elementary uniform argument, let \(y=z^\alpha\), with a sufficiently small absolute fixed \(\alpha>0\). The total product mass \(\prod_{\ell\le y,\ \ell\ {\rm good}}(1+h(\ell))\) is a sum of weights \(h(d)\) over squarefree products of those primes. Under its normalized distribution, inclusion of \(\ell\) is independent with probability \(h(\ell)/(1+h(\ell))=2/\ell\). The expected \(\log d\) is \(\sum_{\ell\le y}2\log\ell/\ell\ll\log y\) by Chebyshev. Choose \(\alpha\) so that this is at most \(\frac12\log z\). Markov's inequality shows that at least half of the product mass has \(d\le z\) and contributes to \(G(z)\). The complete odd-prime product up to \(y\),
\(\prod_{2<\ell\le y}(1-2/\ell)^{-1}\ge\prod_{2<\ell\le y}(1-1/\ell)^{-2}\gg(\log y)^2\), by the elementary lower bound on the latter Euler product from the harmonic sum on integers \(\le y\). Omitting the bad primes \(\ell\mid m k q\) costs at most the factor \(J(mkq)\). This gives (37.7); bounded small \(z\) can be handled by decreasing the absolute constant.

Finally the bad factor has a uniform first moment:
\[
 J(k)=\sum_{\substack{u\mid k\\u\text{ odd}}}\mu(u)^2\prod_{\ell\mid u}\frac2{\ell-2},
 \qquad
 \sum_{1\le k\le K}J(k)\le K\prod_{\ell>2}(1+2/(\ell(\ell-2)))\ll K .
 \tag{37.8}
\]
The first identity expands each local factor, and the Euler product for the second converges absolutely. Also \(J(mkq)\le J(m)J(k)J(q)\ll_m J(k)\). Equations (37.6)–(37.8) are the only pair-count inputs used: an upper sieve and its elementary singular factor average, not a Hardy–Littlewood lower/asymptotic estimate.

## 5. Absolute shifted-pair bound uniform in \(X\)

Let \(W\) range over dyadic values \(q2^{j-1}\) with \(j\ge0\), and consider congruence pairs for which \(W\le\max(z,z')<2W\). Every remaining congruence necessarily has \(\max(z,z')\ge q/2\), and its shift index obeys \(1\le |k|\le4W/q\). For fixed \(v,w\le q^\eta\) and \(k\), the equation \(v p\pm w p'=kq\) has no integral solution unless \(g=\gcd(v,w)\) divides \(k\), since \(q\) is coprime to both smooth multipliers. On dividing by \(g\) its slopes are the coprime fixed-\(m\)-smooth \(a,b\) in §4. The product coordinate advances by \(\operatorname{lcm}(v,w)\) per parameter step. Thus all such solutions with both products below \(2W\) lie in a parameter interval of length at most \(U=4W/\operatorname{lcm}(v,w)\), an acceptable upper enlargement. Since \(\operatorname{lcm}(v,w)\le q^{2\eta}=q^{1/4}\) and \(W\ge q/2\), \(U\gg q^{3/4}\) and \(\log(2W)\ll\log U\) uniformly even for the infinitely large dyadic tails. The two logarithmic prime weights are at most \(\log^2(2W)\).

Apply (37.6)–(37.7). The log weights cancel the sieve logarithms; also \(\log^2(2W) U^{6/10}\ll U\) uniformly for this range, so the error terms satisfy the same bound. Therefore, for each fixed \(v,w,k\) and either sign, the weighted prime-pair count is
\[
 \ll_m \frac{W}{\operatorname{lcm}(v,w)} J(k).
\]
The implied constant is independent of \(q,W,k,X\). We may sum even over \(k\)'s that fail the divisibility condition, for an upper bound. By (37.8) the sum of this bound over \(1\le|k|\le4W/q\) is \(\ll_m W^2/(q\,\operatorname{lcm}(v,w))\). The local bounded coefficients \(g_\omega(v),\omega(p)\) cost only a fixed \(m\)-constant when taking absolute values. The reciprocal Fourier test product is bounded by \(O_{f,D}((1+W/T)^{-D})\) since at least one argument is \(\ge W/T\) and the other is bounded. Finally
\[
 \sum_{v,w\in\mathcal S_m}\frac1{\operatorname{lcm}(v,w)}
    =\prod_{p\mid m}\sum_{j,k\ge0}p^{-\max(j,k)}
    =\prod_{p\mid m}\sum_{j\ge0}(2j+1)p^{-j}<\infty
\]
because \(m\) is fixed. This is why summing the smooth slopes in the **absolute** off-diagonal estimate introduces no growing polylogarithmic loss.

The completed parity-projector normalization in §3 is \(O_m(1/T)\) times the weighted congruence sums. Combining all the estimates gives
\[
 |E_{m,q}(X)|\ll_{m,f,D}
     \frac1{Tq}\sum_{j\ge0}(q2^{j-1})^2
                   \left(1+\frac{q2^{j-1}}T\right)^{-D}.
\]
Here \(T=X m q\), so for \(0<X\le1\), \(D>3\), the summand is at most a fixed \(m,D\)-constant times \(X^{D-1}2^{(2-D)j}\) after the normalization. The dyadic sum converges, proving (37.2) with a constant independent of \(X,\lambda,q\) for sufficiently large \(q\). All prime estimates in this step are upper bounds on genuine weighted counts, not modeling statements. Notice the importance of this shorter scale: at \(T\asymp N^2\), the factor \(W^2/(qT)\) in the off-diagonal bound would be of order \(N\), not an additive constant. Thus it does not extend to the A36 critical far covariance at \(X=N\).

## 6. The actual sign and its precise relation to inverse parity

Assembled with §3 and the actual true-prime replacement, the off-diagonal bound proves (37.1). In particular the baseline difference between \(T=N\) and \(T=N/\lambda\) is \((\log\lambda)I_f\), while the absolute error from their off-diagonal parts is at most \(2 C_{m,f,D}\), using \(X=1\) and \(X=1/\lambda\) in the **same** uniform bound. Choose the fixed large \(\lambda\) of §1. Every error in the actual reflected derivative recovery, prime-power deletion, smooth cutoff, principal subtraction, and diagonal asymptotic tends to zero for these two fixed scales. Thus we have the advertised pointwise-in-\(N\) strict sign
\[
 \boxed{\quad
 \partial_w^2 J_N^\vee(1,W_\lambda,0)<-1
 \quad\text{for all sufficiently large }N=mq\ \text{of the specified family}.\quad}
\]
One can use any fixed numerical negative margin by increasing the fixed \(\lambda\). This is an actual positivity/signed estimate at a fixed test and two fixed inverse arithmetic scales: unlike A31's shrinking detector, no scale parameter is sent below the first modulus lattice point by an \(N\)-dependent factor. The arithmetic reason is that at dual length \(T\asymp q\) there are only a bounded number of macroscopic shift multiples in each fixed radial range, so an upper sieve is enough for a bounded off-diagonal error, and the exact logarithmic diagonal difference can dominate it.

However the direct Goldbach problem is at the original scale \(X=N\). A30's exact inverse dilation for prime modulus converts a specially chosen **inverse-parity transformed** weight to scale 1; it does not guarantee that this inverse weight is our positive-radial compact \(W_\lambda\). For \(m>1\) there are additionally local imprimitive factors to track if one tries that FE inversion. Our compact \(W_\lambda\) does have the formal positive boundary \(u+v=1\), but at direct arithmetic scale \(X=1\) itself it has no such positive lattice boundary for the original large \(N\). Recovering an admissible original positive Goldbach selector from an inverse compact radial test introduces the noncompact Gamma/trigonometric transformation and the ordinary correction/aliases of A30. The strict sign proved here cannot be substituted for that missing inverse-weighted estimate. Nor does it give an absolute constant bound on A35/A36's actual far discrepancy at \(T\asymp N^2\).

Thus the fixed-scale theorem removes one genuine analytic hurdle (a pointwise actual compact reflected sign is available in a nonempty subcritical scale regime, with a fixed two-scale detector), but the critical reflected signed discrepancy and inverse parity remain independent unresolved constraints. No Goldbach conclusion is asserted.

## Verification

The companion finite exact JS checks the generalized fixed-cofactor congruence geometry, the Selberg quadratic diagonalization/weight normalization on small smooth sets, bad-prime divisor factorization and finite average bounds, and the off-diagonal slope/product counts on small grids. The executed output was `PASS exact A37 checks: 128310`. It is finite algebra and not a computation of prime-pair asymptotics, Dirichlet GRH or a Lean proof.
