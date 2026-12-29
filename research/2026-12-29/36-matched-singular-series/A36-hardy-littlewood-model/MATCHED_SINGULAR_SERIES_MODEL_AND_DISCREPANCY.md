# A36: Exact cancellation of the matched Hardy–Littlewood model, and the precise distinct-prime discrepancy

**Post-GRH status.** A35 reduced the actual two-scale critical reflected derivative to centered far products of two distinct true primes at large fixed modulus divisors. Here we evaluate the deterministic Hardy–Littlewood local-density **model** for those far products, with a rigorously controlled arithmetic/smooth aggregation. The positive- and negative-congruence Mellin kernels match into the *same* Schwartz autocorrelation for both parities; its Fourier transform is compact away from zero. A Poisson/Mellin calculation kills the ordinary bulk and leaves an exact singular-series residue. A Möbius condition on the slopes kills all unequal smooth multiplier pairs in that modeled main term, and the equal-slope Euler mass cancels the entire A34 diagonal two-scale difference. This proves the model prediction to additive log-power accuracy. It is **not** a proof that the actual two-prime sums equal their model. We give the precise residual actual-minus-model test; bounding it, not a spectral or local-factor guess, is the remaining compact reflected obstruction.

## 1. The actual reduced quantity; use full radial weights

Retain \(f\), \(F,F_0,F_1\), \(\lambda>1,\lambda>2\sup\operatorname{supp}f\), \(V=f\otimes f\) and \(W_\lambda=V-\lambda V(\lambda u,\lambda v)\) from A31/A35. Let \(L=\log N,\ \ell=\log L\). Choose a desired fixed additive log-power precision \(L^{-B_0}\), and choose the fixed constants in A35 as large as necessary. We retain conductors \(r\mid N\) with \(R=N/r\le R_*=\exp(A\ell^2)\), and write
\[
 P=\prod_{p\mid N,\ p\nmid r}p,\quad R_0=R/P,\quad
 Y_r=N^2/R_0,\quad Y_r^{(0)}=Y_r/\lambda .
\]
Retain \(d\mid r,\ d>D_*=\lfloor\varphi(N)/(\tau(N)^2 L^{B_D})\rfloor=N^{1-o(1)}\), smooth multipliers \(v,w\in\mathcal S_P,\ v,w\le V_*=\exp((A+D_v)\ell^2)\), and the physical far condition \(|z-z'|>H\) from A35 (35.14), where \(H\ll D_*\). Define
\[
 \mathcal W_e(x,y)=F_e(x)F_e(y)-\lambda F_e(\lambda x)F_e(\lambda y).
\]
In this note we retain **full** Schwartz radial weights, not A35's optional logarithmic annulus, because the exact autocorrelation and its Fourier support matter. This change is legitimate: A35 §3's smooth-\(v\) cutoff is valid independently of the physical cutoff; §§4–5's whole small-divisor, near and diagonal bounds hold for the full Schwartz weights and for this smooth cutoff alone. For these full radial weights the even principal mean is \(O(\sqrt{P Y_r}\,L^{C_1})\) by A35 (35.3), (35.5), including after truncating \(v\); the Fourier inverse identity \(\int F_0=0\) holds separately for each \(v\)-scale. Therefore the far principal centering can be omitted with error \(O(L^{-B_0})\) by A35 §5's full/near accounting. The odd family has no principal term. Finally A35's same-external-prime exclusion uses only \(v,w\le V_*\ll d\), not the annulus, and thus still applies.

Consequently the **actual** two-scale variance difference has the form
\[
 \begin{aligned}
 \mathcal V_N(N;f)-\mathcal V_N(N/\lambda;f)
    &=(\log\lambda)\int f^2+\mathfrak A_N+O(L^{-B_0}),\\
 \mathfrak A_N&=\sum_{r\ {\rm retained}}\sum_{e=0,1}
    \frac2{P Y_r\varphi(N)}
    \sum_{\substack{d\mid r\\d>D_*}}\mu(r/d)\varphi(d)
    \sum_{\substack{v,w\in\mathcal S_P\\v,w\le V_*}}c_P(v)c_P(w)\\
 &\quad\cdot
   \sum_{\substack{l,l'\nmid N\ {\rm true\ primes}\\l\ne l'\\|vl-wl'|>H}}
      \log l\log l'\,\mathcal W_e(vl/Y_r,wl'/Y_r)
        \{1_{d\mid vl-wl'}+(-1)^e1_{d\mid vl+wl'}\}.
 \end{aligned}\tag{36.1}
\]
The \(l,l'\)-sum is absolutely convergent on the full positive axis; later finite radial truncations can be done at a power length by Schwartz decay, if needed for computation. The centered finite **annulus** version of A35 (35.16) is also valid, but we do not drop its principal correction or apply our full radial Fourier identities to its cutoffs.

The leading term in (36.1) is the proved A34 variance-diagonal difference. Our goal below is an actual mathematical evaluation of the *model replacing the inner prime-pair sums by their local-density radial integrals*, leaving the actual difference from that model explicit.

## 2. The two-linear-form local density and its exact sign independence

Fix \(r,d,v,w,e\) in (36.1). Put \(g=\gcd(v,w),\ a=v/g,\ b=w/g\) so \((a,b)=1\), \(B=ab\), and \(s_0=\operatorname{lcm}(v,w)=gab\). The symbol \(s_0\) here is an integer length, not a Mellin variable. Since \(v,w\) are supported on \(P\) coprime to \(r\), \((d,Bg)=1\). Every nonzero congruence has \(k=gn\) with \(n\in\mathbb Z\setminus\{0\}\) for the difference, \(n\ge1\) for the sum. The positive/difference equation is \(a l-b l'=nd\), and the negative/sum equation \(a l+b l'=nd\). The \(n=0\) difference is excluded: uniqueness of a product \(z=v l\) with its full smooth part means \(z=z'\) is the ordinary diagonal and not a distinct-prime far pair. For the difference we will sum both signs of \(n\).

A necessary condition for either equation with external primes is \((n,B)=1\). For example if a prime \(p\mid a\) also divides \(n\), then since \((p,b d)=1\) the equation forces \(p\mid l'\), so \(l'=p\mid P\mid N\), contrary to the external prime condition. The same argument applies to \(p\mid b\). Conversely we assert no prime existence from this condition; it is exactly the local admissibility condition at slope primes.

Write the standard two-prime singular series as
\[
 \mathfrak S(K)=\prod_p (1-1/p)^{-2}
                      (1-\nu_p(K)/p),\qquad
 \nu_p(K)=\begin{cases}1&p\mid K,\\2&p\nmid K.\end{cases} \tag{36.2}
\]
For odd \(K\) it vanishes at \(p=2\); for even \(K\) this product converges with the usual factors (finite exceptions to the absolutely convergent generic \(1-1/(p-1)^2\) factors). The density model for our two forms is exactly \(\mathfrak S(B d |n|)\) when \((n,B)=1\), in either sign. To check it, choose an integral solution of the equation (possible for the integer variables because \(a,b\) are coprime), and parametrize \(l=l_0+bt,\ l'=l'_0\pm at\), with minus slope in the sum case. At a prime not dividing \(ab\), each form has one root in \(t\bmod p\); the roots coincide iff \(p\mid nd\) (sign does not matter). At \(p\mid a\) or \(p\mid b\), one form is a constant unit by the condition \((n,B)=1\), and the other has one root. Hence precisely \(\nu_p=1\) when \(p\mid B d n\), and otherwise 2. This checks also \(p=2\) and all \(p\mid d\), since the slopes are coprime to \(d\). External bases dividing \(N\) are excluded in the actual sums; no extra assumption about primes equal such bases is inserted into the local-density model.

Along this parameter, the product \(z=v l\) increases in steps of \(g a b=s_0\). In the radial coordinate \(x=z/Y_r\), the continuous density factor is exactly \(Y_r/s_0\), not \(Y_r/v\) or \(1/g\). At fixed \(n\), let \(h=g|n|d/Y_r\). Define the singular-series model of the weighted actual difference equation to be
\[
 \frac{Y_r}{s_0}\mathfrak S(Bd|n|)
          \int_{\substack{x>0,\ y=x\pm h>0\\|x-y|>H/Y_r}}
                      \mathcal W_e(x,y)\,dx ,
\]
where the sign corresponds to the sign of \(n\) (and can be interchanged by symmetry). Its model for the sum equation is
\[
 \frac{Y_r}{s_0}\mathfrak S(Bdn)
          \int_{\substack{0<x<h\\|2x-h|>H/Y_r}}\mathcal W_e(x,h-x)\,dx .
 \tag{36.3}
\]
Set both models equal to zero when \((n,B)>1\), consistent with the exact actual exclusion. These are specified **deterministic model quantities**, not statements that a Hardy–Littlewood asymptotic with a sufficient error is true. Same-prime or prime-equals-bad-base exceptions in the actual sums are not restored: the integral represents a continuous mass, and the actual difference from it is retained below.

## 3. Positive and negative matched radial weights coincide for both parities

With \(F_e\) extended on the full real line by its actual parity (even cosine, odd sine), put for \(h\ge0\)
\[
 G_e(h)=\int_0^\infty F_e(x)F_e(x+h)dx,\qquad
 J_e(h)=\int_0^h F_e(x)F_e(h-x)dx .
\]
Except for the near restriction in the sum integral of (36.3), the two-scale line integrals are \(G_e(h)-G_e(\lambda h)\) for each difference orientation and \(J_e(h)-J_e(\lambda h)\) for the sum. This is the scaling identity from A35 §7. The positive difference lines have no near restriction when \(n\ne0\), because \(g|n|d\ge d>D_*\gg H\). The near restriction on the sum line will be estimated separately below.

Combine the two difference orientations and the sum with its primitive parity sign \((-1)^e\). Then
\[
 H_e(h):=2G_e(h)+(-1)^eJ_e(h)
        =\int_{\mathbb R} F_e(x)F_e(x+h)\,dx,\qquad h\ge0 .
 \tag{36.4}
\]
In fact split the full radial line into \(x\ge0\), \(x\le-h\), and \(-h<x<0\). The first two give \(G_e\) each (the latter has two parity signs canceled); the middle gives \((-1)^eJ_e\). The full autocorrelation extends as an even Schwartz function in \(h\).

There is an exact parity-independent identity. Let \(g_f(t)=f(1/t)/t\) on \(t>0\), extended by zero to the rest of the line, so \(F=\widehat g_f\) for Fourier convention \(e^{-2\pi i t y}\). The function \(g_f\) is real compact smooth, with its support wholly in a fixed positive interval away from 0. Then \(F_0=(F(y)+F(-y))/2\) and \(F_1=(F(-y)-F(y))/(2i)\) are Fourier transforms respectively of the even and the imaginary odd extensions \( (g_f(t)+g_f(-t))/2\) and \( (g_f(-t)-g_f(t))/(2i)\). Their Fourier magnitude squares are identical, since the positive and negative supported pieces do not overlap. By the autocorrelation identity,
\[
 \boxed{\ H_0=H_1=H,\qquad
        \widehat H(t)=\tfrac14 g_f(|t|)^2,\quad
        H(0)=\tfrac12\int f(u)^2du.\ } \tag{36.5}
\]
The integral for \(H(0)\) is from Plancherel; also \(\int |g_f(t)|^2dt=\int f(u)^2du\) under \(t=1/u\). All functions and autocorrelations here are real with the stated parity; no complex conjugation sign is lost.

In particular \(\widehat H\) is smooth compact supported away from zero, \(\int_\mathbb R H=0\), and all its polynomial moments vanish. Define
\[
 Q_\lambda(h)=H(h)-H(\lambda h),\quad h\in\mathbb R.
 \tag{36.6}
\]
It too is even Schwartz with compact smooth Fourier support away from zero, \(Q_\lambda(0)=0\), all moments vanish and \(Q_\lambda(h)=O(h^2)\) near zero. This shows a further exact geometric cancellation beyond A35 (35.18): by matching positive and negative congruences with the correct signs, the linear cosine cusp cancels too. It uses equality of the *model density* for the paired signs in §2; the actual prime-pair signed errors are not asserted to match.

## 4. Poisson and Mellin evaluation of the matched singular-series model

Let
\[
 A_0=Y_r/(gd),\qquad
 e_2=\begin{cases}2&2\nmid Bd,\\1&2\mid Bd.\end{cases}
\]
The variable \(A_0\) is a scale, not the constant \(A\) controlling conductor retention. It is \(N^{1-o(1)}\) or larger, because \(Y_r\ge N^2/R_*,\ g\le V_*,\ d\le N\); in fact \(A_0/(t e_2)=N^{1-o(1)}\) or larger uniformly for \(t\mid B\) since \(B\le V_*^2\). After restoring the near-excluded part of the sum-line *model* (estimated in §5), the matched sum over positive \(n\) is
\[
 \mathcal T(B,d,A_0)=
 \sum_{\substack{n\ge1\\(n,B)=1}}
          \mathfrak S(Bdn) Q_\lambda(n/A_0).
 \tag{36.7}
\]
This formula represents the two difference orientations and the parity-signed sum together; \(Q_\lambda\) is the same for either \(e\).

For \(n\) coprime to \(B\), the local product (36.2) has the exact divisor expansion
\[
 \mathfrak S(Bdn)
 =1_{e_2\mid n}\ \mathfrak S(2Bd)
      \sum_{\substack{u\mid n\\(u,2Bd)=1}}
                 g_*(u),\qquad
 g_*(u)=\mu(u)^2\prod_{p\mid u}\frac1{p-2}.
 \tag{36.8}
\]
Here \(g_*(u)\) is only used for odd \(u\). To verify it, all primes dividing \(2Bd\) already have the coincident-root local factor (except the required condition that \(n\) is even if \(2\nmid Bd\)). At \(p\nmid2Bd\), the ratio of the exceptional to the generic factor when \(p\mid n\) is \((p-1)/(p-2)=1+1/(p-2)\); multiplying these ratios gives the divisor sum. This is elementary factorization, not a prime-pair theorem.

Use Möbius inversion \(1_{(n,B)=1}=\sum_{t\mid B,t\mid n}\mu(t)\). In (36.8), \(u\) is coprime to \(t\) and \(e_2\), and \(t\) is coprime to \(e_2\) (the only case \(e_2=2\) has \(2\nmid B\)). Thus \(n=t u e_2 m\) for \(m\ge1\), with no extra gcd or parity factor. Put
\[
 W_Q(x)=\sum_{m\ge1} Q_\lambda(m x),\quad x>0.
\]
Absolute convergence from Schwartz decay permits these regroupings. We obtain
\[
 \mathcal T(B,d,A_0)
 =\mathfrak S(2Bd)\sum_{t\mid B}\mu(t)
      \sum_{\substack{u\ge1\\(u,2Bd)=1}}
                   g_*(u)\,W_Q(t e_2 u/A_0). \tag{36.9}
\]

**Exact small-argument Poisson deletion.** Since \(Q_\lambda\) is even and \(Q_\lambda(0)=0\),
\[
 W_Q(x)=\tfrac12\sum_{m\in\mathbb Z}Q_\lambda(mx)
       =\frac1{2x}\sum_{k\in\mathbb Z}\widehat Q_\lambda(k/x).
\]
Its Fourier transform has compact support away from 0 by §3. Thus \(W_Q(x)\) is **identically zero** for all sufficiently small positive \(x\) (the origin Fourier term is zero, and \(1/x\) exceeds the fixed support endpoint). It is smooth on the positive axis and rapidly decreasing at infinity with every fixed number of derivatives, by the original series and Schwartz decay. This is stronger than just a zero leading mean in the singular-series sum.

Its Mellin transform is entire with arbitrary polynomial vertical decay on fixed real strips. On \(\Re s>1\), absolute interchange gives \(\widetilde W_Q(s)=\zeta(s)\widetilde Q_\lambda(s)\). The latter identity continues to \(s=0\): \(\widetilde Q_\lambda\) is analytic for \(\Re s>-2\) since \(Q_\lambda(h)=O(h^2)\) near zero; its value at 1 is zero because \(\int_{\mathbb R}H=0\), so the apparent zeta pole there cancels. The crucial residue weight is exact:
\[
 \begin{aligned}
 \widetilde Q_\lambda(0)
    &=\int_0^\infty \{H(x)-H(\lambda x)\}\,dx/x
      = H(0)\log\lambda,\\
 \boxed{\ \widetilde W_Q(0)=\zeta(0)\widetilde Q_\lambda(0)
       =-\tfrac14(\log\lambda)\int f^2.\ } \tag{36.10}
 \end{aligned}
\]
For the first equality, integrate over \([\epsilon,R]\), change variables in the second integral and retain exactly the lower boundary interval \([\epsilon,\lambda\epsilon]\) and upper interval \([R,\lambda R]\); the upper tends to zero, the lower to \(H(0)\log\lambda\). This determines the sign without an ambiguous regularized integral.

Consider the Euler Dirichlet series for the remaining singular divisor weights:
\[
 D_{B,d}(s)=\sum_{(u,2Bd)=1}g_*(u)u^{-s}
    =\prod_{p\nmid2Bd}\left(1+\frac{p^{-s}}{p-2}\right).
\]
It converges absolutely for \(\Re s>0\). Factor \(\zeta(1+s)\) out:
\[
 D_{B,d}(s)=\zeta(1+s)
   \prod_{p\mid2Bd}(1-p^{-1-s})
   \prod_{p\nmid2Bd}\left(1+\frac{p^{-s}}{p-2}\right)(1-p^{-1-s}).
 \tag{36.11}
\]
The last product is absolutely and uniformly convergent on the fixed strip \(\Re s\ge-1/4\) (its local correction is \(O(p^{-2+1/4}+p^{-2+1/2})\)); it is holomorphic in a neighborhood of that strip in \(\Re s>-1/2\). On the strip the finite omitted-prime product is \(N^{o(1)}\) uniformly in the imaginary parts, since \(Bd\le N^{1+o(1)}\) and \(\prod_{p\mid 2Bd}(1+p^{-3/4})=(2Bd)^{o(1)}\) by the usual splitting of primes at a fixed large cutoff. There is just the simple pole of \(\zeta(1+s)\) at \(s=0\); no reciprocal zeta zero-line assertion is used here. Critically its residue \(C_{B,d}\) satisfies the exact local cancellation
\[
 \boxed{\ \mathfrak S(2Bd)\, C_{B,d}=1.\ } \tag{36.12}
\]
Indeed at \(p\mid2Bd\), \(1-1/p\) cancels the singular coincident-root factor \(1/(1-1/p)\), including \(p=2\). At \(p\nmid2Bd\), the local correction at \(s=0\) is \((1+1/(p-2))(1-1/p)=(p-1)^2/[p(p-2)]\), the reciprocal of the generic singular factor. This calculation explains why the model residue is independent of the huge fixed modulus.

Insert Mellin inversion into the \(u\)-sum of (36.9):
\[
 \sum_{(u,2Bd)=1}g_*(u) W_Q(t e_2 u/A_0)
   =\frac1{2\pi i}\int_{(c)} (A_0/(t e_2))^s
                    D_{B,d}(s)\widetilde W_Q(s)\,ds \quad(c>0).
\]
On shifting to \(\Re s=-1/4\), the sole crossed residue is \(C_{B,d}\widetilde W_Q(0)\). The new integral is \(O(N^{-1/4+o(1)})\) uniformly: \(A_0/(te_2)\ge N^{1-o(1)}\), fixed-strip zeta has polynomial height growth, and the entire Mellin test has arbitrary decay. Thus the Mellin contour shift and its errors are absolute and uniform over the retained slopes and modulus choices.

Multiplying by \(\mathfrak S(2Bd)\), which is \(N^{o(1)}\) (indeed \(O(L^C)\) by the product bound), and summing the \(t\mid B\) terms gives the rigorous deterministic model result
\[
 \boxed{
 \mathcal T(B,d,A_0)
   = 1_{B=1}\left[-\tfrac14(\log\lambda)\int f^2\right]
                     +O_{f,\lambda}(N^{-1/4+o(1)}).
 }\tag{36.13}
\]
Here the off-slope main term has canceled by \(\sum_{t\mid B}\mu(t)=1_{B=1}\), **after** the exact Euler residue (36.12). This is not a bound on the corresponding signed actual prime-pair sum. Since \(a,b\) are coprime positive integers, \(B=1\) means \(a=b=1\), equivalently \(v=w\).

## 5. Aggregate model evaluation, near restoration, and exact variance-baseline cancellation

Let \(\mathfrak M_N\) be the deterministic far model obtained by replacing each actual pair sum of (36.1) by (36.3), with both difference orientations and the parity-signed sum. We verify that restoring the omitted near part of its *negative/sum lines* for (36.7) incurs only a prescribed log-power error. On a sum line \(x+y=h\), the missing portion \(|x-y|\le H/Y_r\) has \(x\)-length at most \(H/Y_r\). At least one of \(x,y\) is \(\ge h/2\), so the product difference obeys \(|\mathcal W_e(x,y)|\ll_{f,\lambda,D}(1+h)^{-D}\). Hence its omitted signed integral has absolute bound \(O((H/Y_r)(1+h)^{-D})\).

Uniformly in \(B,d\) and \(A_0\ge1\), the positive singular-series average satisfies
\[
 \sum_{n\ge1}\mathfrak S(Bdn)\,1_{(n,B)=1}(1+n/A_0)^{-D}
                   \ll_D A_0 L^C \quad(D>1).
\]
Indeed ignore the unit and even conditions for an upper bound in (36.8), then \(\sum_{m\ge1}(1+u m/A_0)^{-D}\le A_0/[u(D-1)]\). The Euler product \(\sum_{u\text{ odd}}g_*(u)/u=\prod_{p>2}(1+1/[p(p-2)])\) converges absolutely. Finally \(\mathfrak S(2Bd)\ll L^C\) uniformly: the generic factors are at most 1, the exceptional product is \(\prod_{p\mid 2Bd}(1-1/p)^{-1}\ll\log(2Bd)^C\) by the elementary Mertens product bound, and \(Bd\le N^{1+o(1)}\). No prime-pair bound is involved in this singular arithmetic average.

Multiply the near-integral bound by the density \(Y_r/s_0\), the average length \(A_0=Y_r/(gd)\), and the prefactor \(2\varphi(d)/(P Y_r\varphi(N))\) in (36.1). Its model contribution is at most
\[
 \ll \frac{H L^C}{P\varphi(N)}
      \sum_{v,w\le V_*}\frac{|c_P(v)c_P(w)|}{g s_0}
 \le \frac{H L^C}{P\varphi(N)}
        \left(\sum_{v\in\mathcal S_P}|c_P(v)|/v\right)^2 .
\]
We used \(\varphi(d)\le d\) and \(g s_0=vw\). The last Euler mass is exactly \(2^{\omega(P)}\) (each local mass \(1+(p-1)\sum_{j\ge1}p^{-j}=2\)). Crucially \(4^{\omega(P)}/P=\prod_{p\mid P}4/p\le 8/3\), because only \(p=2,3\) have factors exceeding one. Summing over at most \(\tau(N)^2\) conductor/divisor pairs and using (35.14), the total omitted near model contribution is
\[
 \ll H L^C\tau(N)^2/\varphi(N)\le R_*^{-1}L^{C-B_H},
\]
smaller than any fixed negative log power. The positive difference-line \(n\ne0\) model has no omitted near part, as \(d>D_*\gg H\). This controls the needed boundary restoration with the real model weights, not using a heuristic cancellation.

We may now evaluate \(\mathfrak M_N\) using (36.13), restoring full sum lines in this controlled manner. The uniform \(O(N^{-1/4+o(1)})\) errors can be summed with the outer weights: there are \(N^{o(1)}\) strata/divisors and smooth choices, \(|c_P(v)c_P(w)|\le P^2=N^{o(1)}\), and \(\varphi(d)/\varphi(N)\le N^{o(1)}\). The normalization \(Y_r/s_0\) of the line density cancels \(Y_r\) in (36.1), leaving \(1/s_0\le1\); no factor of \(Y_r\) remains in this error. Thus the summed error is power-small.

Only equal slopes \(v=w\) contribute a residue in (36.13). Then \(s_0=v\) and the outside coefficient after the radial integration is \(2/(P\varphi(N))\) times \(\mu(r/d)\varphi(d)c_P(v)^2/v\). Hence the total model main is
\[
 -\tfrac14\log\lambda\int f^2\;
    \sum_{r\ {\rm retained}}\sum_{e=0,1}
       \frac{2}{\varphi(N)}
         \left(\sum_{\substack{d\mid r\\d>D_*}}\mu(r/d)\varphi(d)\right)
         \frac1P\sum_{v\le V_*,\,v\in\mathcal S_P}\frac{c_P(v)^2}{v}.
\]
The full Euler square mass is exactly \(P\) by A34 (34.16); its relative smooth-tail error is \(O(L^{-B_0})\) by A35 §3, with a sufficiently large fixed smooth cutoff exponent. The retained divisor sum differs from \(\varphi^*(r)\) by at most \(D_*\tau(r)\). Thus we can replace the divisor sum by \(\varphi^*(r)\) with normalized total error \(O(D_*\tau(N)^2/\varphi(N))=O(L^{-B_0})\), **before** multiplying by the Euler-tail approximation; this avoids an unnecessary possibly large factor \(\tau(N)^2\) on that log-power tail. The retained primitive mass \(\sum_r\varphi^*(r)/\varphi(N)=1+O(L^{-A})\) is from A34. Both parities supply the identical residue, yielding the central result of this note:
\[
 \boxed{\ \mathfrak M_N=-(\log\lambda)\int f^2
                       +O_{B_0,f,\lambda}(L^{-B_0}).\ } \tag{36.14}
\]
This is an exact additive-constant calculation of the **putative local-density main terms** after matched singular series summation. It is the negative of the actual proved diagonal difference in (36.1). In particular the predicted off-diagonal main is not zero; naively invoking cancellation of all unequal-zero or all far terms would miss precisely this finite baseline. The cancellation in (36.14) uses the arithmetic missing-prime Euler square sum and the even/odd autocorrelation matching; it cannot be obtained merely by observing a Mellin zero of the original detector.

## 6. A precise remaining weighted distinct-prime discrepancy, and its scale

For each retained tuple \(r,d,v,w,e,n\) with \(n\ge1,\ (n,ab)=1\), denote by \(A^{\rm diff,\pm}_{r,d,v,w,e,n}\) the actual sum of \(\log l\log l'\,\mathcal W_e(vl/Y_r,wl'/Y_r)\) over external distinct true primes satisfying \(a l-b l'=\pm nd\) and \(|vl-wl'|>H\). Define \(A^{\rm sum}\) similarly by \(a l+b l'=nd\), with the same far restriction. Let \(M^{\rm diff,\pm}\) and \(M^{\rm sum}\) be their explicitly specified model terms from (36.3), including the far restriction. Then put
\[
 \begin{aligned}
 \mathfrak E_N={}&
   \sum_{r\ {\rm retained}}\sum_{e=0,1}
     \frac2{P Y_r\varphi(N)}
        \sum_{\substack{d\mid r\\d>D_*}}\mu(r/d)\varphi(d)
        \sum_{\substack{v,w\in\mathcal S_P\\v,w\le V_*}}c_P(v)c_P(w)\\
 &\ \cdot\sum_{\substack{n\ge1\\(n,ab)=1}}
    \big\{(A^{\rm diff,+}-M^{\rm diff,+})
          +(A^{\rm diff,-}-M^{\rm diff,-})
          +(-1)^e(A^{\rm sum}-M^{\rm sum})\big\},
 \end{aligned}\tag{36.15}
\]
where all the parameters in each \(A,M\) are the corresponding displayed indices. The actual/model weighted sums are absolutely convergent on the full Schwartz supports for fixed \(N\), or approximable by finite radial ranges at prescribed power error. This is a concrete, testable **aggregate signed binary-prime discrepancy**, not a postulated ordinary pair-count asymptotic per shift.

Equations (36.1) and (36.14) now give the exact residual identity up to controlled log-power error
\[
 \boxed{\ \mathcal V_N(N;f)-\mathcal V_N(N/\lambda;f)
             =\mathfrak E_N+O_{B_0,f,\lambda}(L^{-B_0}).\ } \tag{36.16}
\]
Hence an additive \(o(1)\) bound for (36.15) is precisely sufficient for compact reflected stationarity; the weaker one-sided inequality \(\mathfrak E_N\ge-o(1)\) suffices for the upper sign of the actual compact reflected second derivative, since A31 gives \(\partial_w^2J_N^\vee(N,W_\lambda,0)=-2\mathcal V\text{ difference}+O(N^{-c})\). A stronger, non-signed sufficient condition would bound the sum of the **absolute values** of the individual \(A-M\) errors with the absolute outside weights in (36.15) by \(o(1)\). Such a condition would permit direct numerical testing per shifted pair packet but is not asserted necessary.

The scale of the remaining discrepancy is serious. Even in the simplest unit-slope critical component, \(d\asymp N,\ Y_r\asymp N^2,\ a=b=v=w=1\), each typical weighted binary-prime shift has prospective main size \(Y_r\), there are \(\asymp Y_r/d\asymp N\) relevant shifts, and the prefactor is \(\asymp1/Y_r\). Without signed cancellation an individual relative \(o(1)\) error over this range does not yield the required additive \(o(1)\) for the aggregate: it would need a per-shift average absolute raw error \(o(Y_r/N)\) or an alternative signed control. The explicit model cancellation (36.14) arises only after summing shifts and signs with the right radial weights.

This is why the GRH individual residue-class bound or an upper-bound sieve for two primes cannot simply finish (36.15). GRH gives weighted nonprincipal prime sums of square-root size with logarithmic losses, but the products of those sums after this critical normalization remain of order at best logarithmic powers. A sieve upper bound has no information forcing a signed radial residual to cancel. Bombieri–Vinogradov-type results average a prime-in-progression error over moduli and do not determine the fixed large-\(d\) products with arbitrary signed weights required here. Known fixed-modulus variance work, for example [Friedlander and Goldston, *Variance of distribution of primes in residue classes*, QJM 1996](https://doi.org/10.1093/qmath/47.3.313), and the short-segment results of [Goldston and Yıldırım, 1998](https://doi.org/10.4153/CJM-1998-031-9), address related variance or prime-pair questions with differing averages/ranges/conditional inputs; none is being invoked as a uniform additive-precision proof of (36.15). A36 does not claim novelty for the classical singular series or Hardy–Littlewood conjecture itself: the established work here is the matched test's exact singular-series aggregation and its cancellation with the previously proved actual diagonal.

**Status:** the model predicts compact reflected stationarity, and (36.15) isolates exactly the remaining actual arithmetic discrepancy in our reduced distinct-prime far region. No proof of that signed discrepancy is obtained here. The inverse-parity noncompact correction of A30 would still have to be handled even after such a compact reflected result. No Goldbach conclusion is drawn from the model.

## Verification

The companion exact JS checks the local root-count singular-series factors for both signs of the two linear forms, the congruence admissibility/gcd constraint, the divisor-factorization and local Euler residue cancellation, off-slope Möbius cancellation, the radial positive/negative autocorrelation matching on finite polynomial tests, and the exact equal-slope Euler/conductor-weight accounting of the final model residue. The executed output was `PASS exact A36 checks: 2298093`. It does not certify any actual prime-pair asymptotic, analytic contour shift, GRH or Lean compilation.
