# A31: Positive scale-variance representation for the actual reflected derivative

**Post-GRH status.** We obtain an exact positive variance for the actual critical reflected second derivative with a separable test, valid for **all** moduli and all nonprincipal characters, including induced ones. A fixed finite scale-difference detector has Mellin zero and a positive, alias-free Goldbach boundary, and its reflected derivative becomes the difference of **two** positive normalized variances. The entire smooth-to-modulus multiplier sum has an exact critical-line unitary factor: its absolute value is \(\sqrt N\), regardless of the primitive conductor. This gives a uniform spectral Gram representation and a finite testable covariance condition. A growing scale-difference detector also gives a proved one-sided bound, but we explicitly show why its moving narrow support invalidates the old fixed-window direct asymptotic. No inverse-parity estimate or Goldbach proof is claimed. GRH is used in actual reflected recovery, proper-power deletion and contour shifts. Finite tests are exact algebra, not Lean.

## 1. Setup and positive variance

Fix real nonnegative \(f\in C_c^\infty((0,1))\), nonzero and positive on a neighborhood of \(1/2\), with support in \([a,b]\subset(0,1)\). Put \(V(u,v)=f(u)f(v)\), \(L=\log N\), \(T=XN\), and \(\phi=\varphi(N)\). We use the actual integral \(J_N^\vee(X,H,w)\) of A21 (21.1) with test \(H\) written explicitly; it has normalization \(1/(X\phi)\), and all nonprincipal characters modulo \(N\), not just primitive ones. Define
\[
 F(y)=\int_0^\infty f(u)e^{-2\pi i y/u}\frac{du}{u},\quad
 F_0(y)=\Re F(y),\quad F_1(y)=-\Im F(y)\quad(y>0).
\]
These are the cosine and sine reciprocal transforms respectively. \(F\) is Schwartz on the real line by the compact smooth change of variable \(u\mapsto1/u\); \(F(-y)=\overline{F(y)}\). Let \(\mathcal S_N\) be the positive integers supported only on primes of \(N\), including 1, and use \(\Lambda_N^\star(m)=\Lambda(m_{\perp N})\) as in A28. Write \(c_N\) for the Ramanujan sum and \(K_N(z,z')=c_N(z+z')-c_N(z)c_N(z')/\phi\).

For fixed \(C>1\) and \(N/C\le X\le N\), the A28 (28.9) differentiation argument applies to \(V\), with no need for a Mellin zero. The proof of A28 §5 uses only compact smoothness for this step: cut at \(|z_i|\le XN N^\nu\), use the subpower count of integers in \(\mathcal S_N\) and \(\sum_{|z|\le U}|K_N(z,h)|\ll(U+N)\tau(N)\), and differentiate the fixed-disk power-small error by Cauchy. Since \(X\asymp N\), the same \(O(N^{-1+\eta})\) sparse-side error is uniform here. Thus
\[
 \partial_w^2 J_N^\vee(X,V,0)
   =-\frac{2}{XN^2}\sum_{z,z'\ne0}\Lambda_N^\star(|z|)\Lambda_N^\star(|z'|)
       F(z/T)F(z'/T)K_N(z,z')+O_{f,C,\eta}(N^{-1+\eta}). \tag{31.1}
\]
All sums in this formula are absolutely convergent, by Schwartz decay and the elementary log bound for the coefficients. In particular, unlike a pointwise unsmoothed oscillatory prime series, the single transformed weights used here are already rapidly decreasing.

For unit \(d\bmod N\), set
\[
 Z_d(X)=\sum_{z\ne0}\Lambda_N^\star(|z|)F(z/T)e_N(dz),\qquad
 \overline Z=\phi^{-1}\sum_{d\bmod N}^{\times} Z_d.
\]
Then \(Z_d\) is real, by the sign-symmetry of its summands. Exact expansion of the square and the defining Ramanujan sum gives
\[
 \mathcal V_{N,\Lambda}(X;f)
 =\frac{1}{XN^2}\sum_{d\bmod N}^{\times}(Z_d(X)-\overline Z)^2
 =\frac1{XN^2}\sum_{z,z'\ne0}\Lambda_N^\star(|z|)\Lambda_N^\star(|z'|)
             F(z/T)F(z'/T)K_N(z,z')\ \ge0. \tag{31.2}
\]
There is no assumption on the signs of individual \(K_N\).

For a character \(\chi\bmod N\) let
\[
 G_N(M,\chi)=\sum_{d\bmod N}^{\times}\chi(d)e_N(Md),\qquad
 \epsilon_\chi\in\{0,1\},\quad \chi(-1)=(-1)^{\epsilon_\chi}.
\]
Define the actual aggregate
\[
 P_{\chi,\Lambda}(X)=
 \sum_{\substack{M\in\mathcal S_N\\p\nmid N,\ a'\ge1}}
    G_N(M,\bar\chi)\chi(p^{a'})\log p\, F_{\epsilon_\chi}(Mp^{a'}/T).
 \tag{31.3}
\]
The variable \(a'\) is an exponent, not the support endpoint \(a\). These sums converge absolutely: each positive \(Mp^{a'}\) has its unique \(N\)-part and external prime power, \(|G_N|\le\phi\), and the coefficient is at most logarithmic. Character orthogonality gives the exact centered kernel
\[
 K_N(z,z')=\phi^{-1}\sum_{\chi\ne\chi_0} G_N(z,\bar\chi)G_N(z',\chi).
\]
For \(z=\pm Mp^{a'}\), multiplication by the unit \(p^{a'}\) gives the factor \(\chi(p^{a'})\); the sign sum of \(F\) is \(2(-i)^{\epsilon_\chi}F_{\epsilon_\chi}\). Also \(G_N(M,\chi)=\chi(-1)\overline{G_N(M,\bar\chi)}\). The two sign factors square to \((-1)^{\epsilon_\chi}\), canceled by this last Gauss conjugation. Hence for **composite as well as prime moduli**
\[
 \boxed{\ \mathcal V_{N,\Lambda}(X;f)
       =\frac{4}{XN^2\phi}\sum_{\chi\ne\chi_0}|P_{\chi,\Lambda}(X)|^2.\ } \tag{31.4}
\]
This verifies the normalization and positivity of the full centered residue norm without any primitive-only assumption.

Define \(\mathcal V_N(X;f)\) by the same formulas with \(a'=1\) only, i.e. actual external true primes, keeping all \(M\in\mathcal S_N\). The proper-power estimate of A29 §§2–4 is valid here as well: its proof uses the Gauss support/size bounds, uniform Abel variation and GRH partial prime sums for a fixed compact smooth test, without Mellin zero. For \(X\in[N/C,N]\), the Fourier cutoff is still \(O(N^{2+\nu})\), the denominator is \(\asymp_C N^3\), and all the stated exponent margins are unchanged. It proves
\[
 \mathcal V_N(X;f)-\mathcal V_{N,\Lambda}(X;f)=O_{f,C}(N^{-1/4}).
 \tag{31.5}
\]
In particular (31.1) gives \(\partial_w^2 J_N^\vee(X,V,0)=-2\mathcal V_N(X;f)+O(N^{-c})\), with a fixed \(c>0\), uniformly on this finite scale interval. This is an actual mixed derivative one-sided estimate for a separable test; it is not yet a Mellin-zero test.

## 2. Finite scale differences have the exact positive Goldbach boundary

Fix \(\lambda>2b\) and \(\lambda>1\). Set
\[
 W_\lambda(u,v)=V(u,v)-\lambda V(\lambda u,\lambda v).
 \tag{31.6}
\]
It is fixed compact smooth in \((0,1)^2\), with
\[
 \widetilde W_\lambda(s,t)=(1-\lambda^{1-s-t})\widetilde V(s,t),\qquad
 W_\lambda=-(\mathcal R+1)V_\lambda^{\rm int},\quad
 V_\lambda^{\rm int}=\int_1^\lambda hV(hu,hv)\frac{dh}{h},
 \quad\mathcal R=u\partial_u+v\partial_v.
\]
The last identity follows by differentiating \(hV(hu,hv)\) in logarithmic \(h\). Thus the required Mellin zero at \(s+t=1\) is exact. On \(u+v=1\), the dilated term vanishes because both scaled coordinates in the support would imply \(\lambda\le2b\). Consequently
\[
 W_\lambda(u,1-u)=f(u)f(1-u)\ge0,
\]
strictly positive on a neighborhood of \(1/2\). The test has no aliases \(u+v\ge2\). This is a boundary test with a positive nonzero weight, not a PSD kernel \(W_\lambda\) itself.

The Mellin scaling and the normalization \(1/X\) yield the **exact actual-integral identity**, with no error and uniformly in \(w\),
\[
 J_N^\vee(N,W_\lambda,w)=J_N^\vee(N,V,w)-J_N^\vee(N/\lambda,V,w).
\]
Combining (31.1)–(31.5),
\[
 \boxed{\ \partial_w^2J_N^\vee(N,W_\lambda,0)
       =-2\{\mathcal V_N(N;f)-\mathcal V_N(N/\lambda;f)\}+O_{f,\lambda}(N^{-c}).\ } \tag{31.7}
\]
The variance is the same actual prime/Gauss/residue observable at just two scales \(N^2\) and \(N^2/\lambda\); there is no infinitesimal derivative of an unobserved norm remaining.

For the direct joint ratios, A20 (20.5), (20.16) apply to fixed \(W_\lambda\). At \(X=N\) the positive congruence is only \(m=n\) and the negative congruence is only \(m+n=N\), since the support is strictly below 1 in both arguments. The latter has the boundary weight above; the subtractive term in (31.6) has \(u+v<1\) throughout its support and contributes no boundary values. The boundary contribution to the full all-character signed direct second derivative (before the explicit principal subtraction in A20) is exactly \(-2N^{-1}\sum_{m+n=N,(mn,N)=1}\Lambda(m)\Lambda(n)f(n/N)f(m/N)\). This is the ordinary Goldbach detector for even \(N\); it is not an evaluation of that sum. The diagonal Mellin residue of A20 uses the nonzero integral \(\int V_\lambda^{\rm int}(u,u)du=(\log\lambda)\int f^2\). In particular the fixed-\(\lambda\) construction does not discard the direct ordinary correction.

Equation (31.7) yields a concrete sufficient condition for a compact reflected derivative bound: for example the actual two-scale arithmetic stationarity \(|\mathcal V_N(N;f)-\mathcal V_N(N/\lambda;f)|=o(1)\) suffices for an \(o(1)\) derivative, and the lower inequality \(\mathcal V_N(N;f)\ge\mathcal V_N(N/\lambda;f)-o(1)\) for the upper bound. Neither follows from positivity of the two terms. Both scales are critical, and A30 proves that the inverse-parity weights are in general **not** compact. Thus (31.7) by itself is not A16's inverse-weighted estimate.

## 3. Actual smooth Gauss multiplier factor is unitary on the critical line

Let a nonprincipal character \(\chi\bmod N\) be induced from primitive \(\chi^*\bmod r\), \(r\mid N\), and put \(R=N/r\), \(P=\prod_{p\mid N,\ p\nmid r}p\). Write \(\tau(\bar\chi^*)=G_r(1,\bar\chi^*)\). For \(\Re s>0\), define the absolutely convergent fixed-\(N\) series
\[
 H_\chi(s)=\sum_{M\in\mathcal S_N}G_N(M,\bar\chi)M^{-s}.
\]
We claim the exact factorization
\[
 \boxed{\ H_\chi(s)=\tau(\bar\chi^*)R^{1-s}
       \prod_{p\mid P}\frac{1-\overline{\chi^*(p)}p^{s-1}}
                            {1-\chi^*(p)p^{-s}}.\ } \tag{31.8}
\]
In fact the unit mask is imposed by inclusion-exclusion \(d\mid P\), since \(\chi^*\) vanishes on nonunits modulo \(r\). After \(a=db\) the inner complete sum modulo \(N/d\) has \((R/d)\) lifts of each residue modulo \(r\). Its geometric progression is zero unless \(R/d\mid M\). If this divisibility holds, the inner sum is \(R/d\) times the primitive Gauss sum at \(M/(R/d)\), namely \(\tau(\bar\chi^*)\chi^*(M/(R/d))\) (including the zero when not a unit modulo \(r\)). Hence
\[
 G_N(M,\bar\chi)=\tau(\bar\chi^*)\sum_{\substack{d\mid P\\R/d\mid M}}
    \mu(d)\overline{\chi^*(d)}(R/d)\chi^*(Md/R).
\]
For each \(d\mid P\) put \(M=(R/d)m\); the nonzero terms have \(m\in\mathcal S_N\) coprime to \(r\), exactly the integers supported on \(P\). Their geometric Euler factors give the denominator of (31.8), and the finite \(d\)-sum gives its numerator. In particular the formula includes arbitrarily high powers of common primes in \(N/r\); it has not silently assumed \(N\) squarefree.

At \(s=1/2+i\gamma\), the numerator and denominator of each local quotient are complex conjugates. They are nonzero since \(p^{-1/2}<1\). The primitive Gauss magnitude is \(\sqrt r\). Therefore for **every** nonprincipal induced or primitive character,
\[
 \boxed{\ |H_\chi(1/2+i\gamma)|=\sqrt N.\ } \tag{31.9}
\]
The full \(N\)-smooth multiplier sum removes the apparent conductor-dependent Gauss magnitude distortion on this line. Its phase still depends on the primitive character and omitted primes; (31.9) is not a claim of phase cancellation.

## 4. Explicit spectral Gram representation, with uniform error

For \(\Re s>0\), the Mellin transform of \(F_\epsilon\) is
\[
 \widetilde F_0(s)=\Gamma(s)(2\pi)^{-s}\cos(\pi s/2)\widetilde f(s),\qquad
 \widetilde F_1(s)=\Gamma(s)(2\pi)^{-s}\sin(\pi s/2)\widetilde f(s).
 \tag{31.10}
\]
This follows by the Abel factor \(e^{-\varepsilon y}\) and one-dimensional gamma integration, then dominated convergence as in A29 (29.6). For either sign \(C_\epsilon=\cos,\sin\), the factor
\[
 D_\epsilon(s)=2\Gamma(s)(2\pi)^{-s}C_\epsilon(\pi s/2)
\]
satisfies
\[
 |D_\epsilon(1/2+i\gamma)|=1
\]
because \(|\Gamma(1/2+i\gamma)|^2=\pi/\cosh(\pi\gamma)\) and both sine and cosine have squared modulus \(\cosh(\pi\gamma)/2\) on this line. This is an exact second unitary factor, not asymptotic Stirling.

On \(\Re s=2\), Mellin inversion (31.10) and the absolutely convergent nonprincipal character log derivative give
\[
 P_{\chi,\Lambda}(X)=\frac1{2\pi i}\int_{(2)}
       (XN)^s H_\chi(s)\widetilde F_{\epsilon_\chi}(s)
                            \left(-\frac{L'}{L}(s,\chi)\right)ds .
 \tag{31.11}
\]
All finite Euler omissions are already in the L-function modulo \(N\). Shift to \(\Re s=1/4\) under GRH. The H-factor is holomorphic on \(\Re s>0\), its denominators vanishing only on \(\Re s=0\). The log derivative has there only the nontrivial primitive zero poles (the extra imprimitive Euler zeros have real part 0), and no pole at 1 for a nonprincipal character. Each residue is the negative multiplicity.

For detail on uniformity, on \(\Re s=1/4\), (31.8) gives
\[
 |H_\chi(s)|\le \sqrt r\,R^{3/4}N^{o(1)}
\]
uniformly in the imaginary part. The finite product bound follows by \(\prod_{p\mid N}(1-p^{-1/4})^{-1}(1+p^{-3/4})=N^{o(1)}\), splitting at any large fixed prime cutoff as in A20. On this line the primitive \(L'/L\) is \(O(\log^C(2N(2+|\Im s|)))\): compare its Hadamard log-derivative expansion at \(2+i\Im s\), using GRH distance at least \(1/4\) from every nontrivial zero and the unit-height-bin bound \(O(\log(2r(2+|\Im s|)))\); the difference of the two reciprocals decays quadratically away from height, while the gamma/log-conductor terms are logarithmic. The imprimitive log factors add at most \(\sum_{p\mid N}\log p/(p^{1/4}-1)=O(\log N)\). The same argument with chosen horizontal heights avoiding the finitely many zero ordinates in each unit bin justifies the contour shift for each fixed \(N,\chi\). The test \(\widetilde f\) has arbitrary polynomial vertical decay on the real strip, and the gamma/trig product grows by at most a fixed polynomial there. Thus the horizontal contributions vanish, and the crossed-zero sum is absolutely convergent, with multiplicities.

Divide \(2P_{\chi,\Lambda}\) by \(\sqrt X\,N\). The remaining line integral is
\[
 \ll_f \frac{(XN)^{1/4}\sqrt r\,R^{3/4}N^{o(1)}}{\sqrt X\,N}
        =(Xr)^{-1/4}N^{o(1)}. \tag{31.12}
\]
Here \(N^{o(1)}\) also absorbs the stated height-integrated log powers; there is no conductor restriction. On \(X\asymp N\) this is power-small uniformly. For a zero \(\rho=1/2+i\gamma\) define
\[
 U_\chi(\rho)=\frac{\tau(\bar\chi^*)}{\sqrt r}
   \left(\prod_{p\mid P}
        \frac{1-\overline{\chi^*(p)}p^{\rho-1}}{1-\chi^*(p)p^{-\rho}}\right)
                  D_{\epsilon_\chi}(\rho).
\]
It has absolute value 1. The phase \(R^{-i\gamma}\) from (31.8) converts \((XN)^{i\gamma}\) exactly to \((Xr)^{i\gamma}\). The residue identity is therefore
\[
 \frac{2P_{\chi,\Lambda}(X)}{\sqrt X\,N}
 =-\sum_{\rho_\chi}\widetilde f(\rho_\chi)U_\chi(\rho_\chi)(Xr)^{i\gamma_\chi}
       +O_f((Xr)^{-1/4}N^{o(1)}). \tag{31.13}
\]
Every zero is counted with multiplicity. Its sum is \(O_f(\log N)\) uniformly by the unit-bin zero-count bound and the rapid decay of \(\widetilde f\). Squaring (31.13), averaging over \(\chi\), using (31.4) and then (31.5), yields for fixed \(C>1\)
\[
 \boxed{\ \mathcal V_N(X;f)
  =\frac1{\phi}\sum_{\chi\ne\chi_0}
       \left|\sum_{\rho_\chi}
              \widetilde f(\rho_\chi)U_\chi(\rho_\chi)(Xr)^{i\gamma_\chi}\right|^2
             +O_{f,C}(N^{-c}),\quad N/C\le X\le N.\ } \tag{31.14}
\]
One may take any sufficiently small fixed \(c<1/4\). No phase independence, distributional hypothesis or assumed pair correlation enters this derivation. The unitary factor retains actual arithmetic information in the phase. For high conductors \(r\asymp N\), the phase \(Xr\) remains of length \(N^2\); the normalization has not moved the critical correlation to a subcritical range.

## 5. The exact finite-window covariance left over

Use the two scales in (31.7) and set \(h=\log\lambda\), \(a_{\chi,\gamma}=\widetilde f(1/2+i\gamma)U_\chi(1/2+i\gamma)(Nr)^{i\gamma}\), with repetitions for multiplicities. Then their difference in (31.14) is
\[
 \Delta_N(f,h)=\frac1{\phi}\sum_{\chi\ne\chi_0}
 \sum_{\rho,\rho'} a_{\chi,\gamma}\overline{a_{\chi,\gamma'}}
          \bigl(1-e^{-ih(\gamma-\gamma')}\bigr). \tag{31.15}
\]
In particular **all pairs at equal ordinates** vanish, including off-index repetitions of a multiple zero; unlike deleting just the label diagonal, this requires no simplicity. Conjugate terms make the result real. GRH alone gives only \(O_f(L^2)\) by absolute values. Positivity of each squared norm in (31.14) does not impose a sign on its finite difference.

There is an elementary quantitative reduction to a genuinely finite covariance test. For any fixed \(B>0\), choose \(T_0=L\) (or any fixed positive power of \(L\)); the total contribution with \(\max(|\gamma|,|\gamma'|)>T_0\) is \(O_{f,B}(L^{-B})\), by the arbitrary decay of \(\widetilde f\) and the local zero count. The contribution with \(|\gamma-\gamma'|\le L^{-B-3}\) is \(O_{f,h}(L^{-B-1})\), by \(|1-e^{-ih\delta}|\le h|\delta|\) and the total absolute pair bound \(O_f(L^2)\). This includes the exact equality cases. It does not eliminate typical level spacings of order \(1/L\).

For a second useful formulation, partition \([-T_0,T_0]\) into mesh intervals of length \(\delta=L^{-B-3}\) with representative frequencies \(t_j\). Define \(v_{\chi j}=\sum_{\gamma\ {\rm in\ bin}\ j}a_{\chi,\gamma}\), and the empirical Gram matrix
\[
 C_{jk}=\phi^{-1}\sum_{\chi\ne\chi_0}v_{\chi j}\overline{v_{\chi k}}.
\]
It is Hermitian PSD. Replacing each difference by \(t_j-t_k\) changes (31.15) by \(O_{f,h}(L^2\delta)\); this follows from \(\sum_\gamma|a_{\chi,\gamma}|\ll L\) and Lipschitz continuity of the scalar exponential for the fixed \(h\). Therefore a concrete, stronger-than-required, testable spectral sufficient input for compact reflected stationarity is
\[
 \sum_{j\ne k}\min\{2,h|t_j-t_k|\}|C_{jk}|=o(1). \tag{31.16}
\]
It concerns empirical cross-bin phase covariances of actual high-conductor Dirichlet zero sums, after the exact unit modulus Gauss filter, and can be tested on finite data without requiring a full pointwise ratios asymptotic. It is stronger than the particular signed cancellation in (31.15), not tautologically equivalent to Goldbach, and is **unproved**. A weaker one-sided bound on the real signed sum in (31.15) also suffices for the corresponding compact reflected derivative. A PSD matrix by itself gives no such signed control: even a rank-one two-frequency norm \(|1+e^{i(\theta+t\omega)}|^2\) can have either sign for its difference between two prescribed distinct times, by choosing \(\theta\). This is only an abstract obstruction, not a model asserted for L-function zeros.

On literature scope, Montgomery–Hooley variance asymptotics average moduli; fixed-modulus variance asymptotics at comparable square-root lengths, e.g. Friedlander–Goldston's conditional range, additionally require a strong prime-pair hypothesis. See [Vaughan, On a variance associated with the distribution of primes in arithmetic progressions](https://personal.science.psu.edu/rcv4/personal/Publications/vrprapg.pdf) for the averaged quantity, and [Fiorilli, distribution of variance, arXiv:1301.5663](https://arxiv.org/abs/1301.5663) for a log-scale distribution using an additional zero-linear-independence assumption. Neither an averaged-modulus leading term nor an asymptotic with only relative \(o(1)\) error on an order-\(\log N\) norm supplies the **additive \(o(1)\)** two-scale difference (31.15). The parity-/phase-weighted, fixed-\(N\) pair issue distinguished in A29 remains.

## 6. A proved one-sided reflected bound with an \(N\)-dependent detector, and its precise limitation

There is a separate way to get a rigorous upper sign using positivity without hypothesizing local scale monotonicity. Fix \(A>1\), set \(\lambda_N=N^{1+A}\), and use \(W_N=V-\lambda_NV(\lambda_Nu,\lambda_Nv)\). Its Mellin zero and positive Goldbach boundary are still exact, and the narrow second term evaluates zero at every pair \((n/N,m/N)\) of positive lattice indices for all sufficiently large \(N\): the first scaled coordinate alone exceeds \(b\). However this is a moving detector, not the fixed family required by A20 and A16.

The scaling equality of actual Mellin integrals in §2 applies to \(W_N\) for each fixed \(N\), with the two tests equal to the **same fixed \(V\)** at scales \(N\) and \(X=N^{-A}\). For the tiny scale we estimate directly, without applying the A28 theorem outside its stated range. Move both contours to a fixed \(B_1>1+\rho\), where \(\rho=1/100\). Under GRH the denominator reciprocals are holomorphic across the strip and on the moved contours bounded by \(\zeta(B_1)\). The numerator arguments have real parts \(1-B_1\pm\Re w<0\); A21 (21.2), proved by primitive FE and omitted Euler factors, bounds their product by \(N^{2B_1-1+o(1)}\) times a fixed polynomial in the heights, uniformly \(|w|\le\rho\). The fixed compact test Mellin decay integrates it, with no growth of test constants. Thus
\[
 J_N^\vee(N^{-A},V,w)\ll_{A,B_1,f} (N^{1-A})^{2B_1-1}N^{o(1)}.
\]
Taking \(B_1\) large but fixed gives any prescribed power saving on the fixed shift disk. Cauchy's fixed-radius estimate gives the same for the second derivative. At the upper scale (31.1)–(31.5) apply with the fixed \(V\). Hence the actual reflected integral has the proved sign
\[
 \boxed{\ \partial_w^2J_N^\vee(N,W_N,0)
       =-2\mathcal V_N(N;f)+O_f(N^{-c})\le O_f(N^{-c}).\ } \tag{31.17}
\]
This is an all-moduli signed estimate with a positive boundary, but for a special \(N\)-dependent compact detector before the inverse-parity weight. It does not show that any fixed-\(\lambda\) difference has this sign.

The obstruction to simply reusing the fixed-window direct theorem is quantitative, not merely a technical warning. In the direct diagonal \(D_N\) of A20, the second derivative for \(W_N\) is exactly
\[
 D_N''(N,0)=-\frac2N\sum_{(n,N)=1}\Lambda(n)^2 f(n/N)^2
           =-2(\log N)\int f(u)^2du+o(\log N).
\]
Here the second term of \(W_N\) vanishes at all positive lattice points; proper powers and bases dividing \(N\) contribute \(o(1)\) after normalization, and the ordinary weighted prime number theorem gives the displayed leading coefficient. In contrast the formal A20 Mellin-zero residue for this moving detector would use \(A_N''(0)=-2\) (from the two reciprocal zeta zeros and \(E_N(1,0)=1\)) multiplied by
\[
 \int V_{\lambda_N}^{\rm int}(u,u)du=(1+A)(\log N)\int f^2 .
\]
Its difference from the actual diagonal is thus order \(\log N\), not a power-small error. The moving test has lost the fixed-window uniformity for a demonstrable reason: its narrow component is below the first lattice point even though its diagonal Mellin integral is unchanged by normalized dilation. Thus (31.17) cannot be combined with the old fixed-test direct model residue to derive a Goldbach theorem. Additionally (31.17) has no inverse parity multiplier; A30's noncompact correction and aliases are still unestimated here.

**What is genuinely established:** the actual critical reflected derivative is a positive residue variance with explicit uniform spectral phases for every modulus, and there exist alias-free fixed detectors whose whole reflected derivative is the difference of just two such positive variances. The shrinking-detector sign theorem is valid but fails the fixed-window model comparison by a logarithmic amount. Estimating (31.15) for fixed scale windows, or controlling the true noncompact inverse-weighted corrections, remains the necessary new input. No unsupported inference from GRH, norm positivity or conjectural zero randomness is used.

## Verification

The companion JS program checks the unit inclusion-exclusion and local Gauss multiplier exponent algebra, exact centered residue-square identity in the cyclotomic polynomial ring, and the finite lattice support/dilation identities. The executed result was `PASS exact A31 checks: 2272391`. It verifies neither GRH itself, the analytic contour estimates, actual high-conductor covariance cancellation, nor Lean compilation.
