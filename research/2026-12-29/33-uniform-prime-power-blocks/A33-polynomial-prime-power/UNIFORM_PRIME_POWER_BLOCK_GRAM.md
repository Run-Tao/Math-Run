# A33: Uniform block Gram baseline with a polynomial prime-power divisor

**Post-GRH status.** A32 proved an actual high-scale incoherent half-block Gram law for even \(N=mq\) with fixed \(m\) and prime \(q\). We remove the fixed-cofactor restriction using joint Parseval–Minkowski before normalization. More generally the same constant-precision baseline holds for **every even \(N\)** possessing an exact prime-power divisor \(Q=p^a\parallel N\) with \(Q\ge N^\kappa\), for any fixed \(\kappa>0\). The prime \(p\) itself need not be large. The result includes pure powers of 2. The new ingredient in the prime-power case is conductor stratification: lower-level Gauss lifts rescale the dual length, and on sufficiently high primitive strata the parity projector is exactly diagonal on half-blocks of the next-lower prime-power modulus, with no principal correction. The conductor-weighted mean of the rescaling log is computable exactly. We prove all required uniformity, including the remaining prime stratum for growing local modulus. This does not cover integers whose largest prime-power divisor is subpolynomial, does not estimate the untwisted cross-block covariance, and does not prove Goldbach or inverse-parity error bounds.

## 1. Theorem and actual arithmetic setting

Fix \(0<\kappa\le1\), real nonnegative nonzero \(f\in C_c^\infty((0,1))\) as in A31, and \(C>1\). Assume GRH. Write \(N=mQ\) even, \(Q=p^a\parallel N\) with \(Q\ge N^\kappa\), \((m,p)=1\). Here \(m\) may grow or equal 1, \(a\) may grow, and \(p\) may be 2. Put \(N/C\le X\le N,\ T=XN\). Define the reciprocal Fourier transforms \(F,F_0,F_1\) as in A31 (31.1), using cosine \(F_0\) and sine \(F_1=-\Im F\). Set
\[
 I_{e,0}=\int_0^\infty F_e(y)^2dy,\qquad
 I_{e,1}=\int_0^\infty(\log y)F_e(y)^2dy,\quad
 K_N^{\rm loc}=\sum_{\ell\mid N,\ \ell\ {\rm prime}}\frac{\log\ell}{\ell-1}.
\]
The superscript on \(K_N^{\rm loc}\) distinguishes this scalar from the centered Ramanujan kernel \(K_N(z,z')\) in A28.

We construct below an actual phase-dependent variance \(\mathcal V_N^{\rm hi}(T,\theta)\), retaining high conductor strata of the \(Q\)-factor, with the property
\[
 \mathcal V_N(X;f)=\mathcal V_N^{\rm hi}(T,0)+O_{\kappa,f,C}(N^{-c}), \tag{33.1}
\]
where \(\mathcal V_N(X;f)\) is A31's actual true-prime Gauss norm. Define its incoherent, total-parity-\(e\) mean by
\[
 \mathcal D_{N,e}(T)=\frac1{2\pi}\int_0^{2\pi}
                     \mathcal V_{N,e}^{\rm hi}(T,\theta)\,d\theta .
\]
For all such moduli and scales we prove, with some fixed \(c=c(\kappa)>0\),
\[
 \boxed{\ \mathcal D_{N,e}(T)=2(\log T-K_N^{\rm loc})I_{e,0}
                   +2I_{e,1}+O_{\kappa,f,C}(N^{-c}),\quad e=0,1.\ } \tag{33.2}
\]
The parity normalization is the same as A32: each parity is a subfamily sum with the full-family denominator, not renormalized to probability one. Thus, writing \(\mathcal D_N=\mathcal D_{N,0}+\mathcal D_{N,1}\),
\[
 \mathcal D_N(T)=(\log T-K_N^{\rm loc})\int f^2+
                   2\int_0^\infty \log y\,|F(y)|^2dy+O(N^{-c}), \tag{33.3}
\]
and the explicit A32 parity gap survives unchanged:
\[
 \mathcal D_{N,0}(T)-\mathcal D_{N,1}(T)
   =-\tfrac12\int_0^\infty\!\!\int_0^\infty\frac{f(u)f(v)}{u+v}du\,dv+O(N^{-c}).\tag{33.4}
\]
The constants are independent of the chosen polynomial prime-power factor and its cofactor. These are additive power-small estimates, not just relative asymptotic main terms.

## 2. Exact CRT and conductor-stratum scaling

In A31 the actual \(\mathcal V_N(X;f)\) is
\[
 \frac4{XN^2\varphi(N)}\sum_{\chi\ne\chi_0}
 \left|\sum_{\substack{M\in\mathcal S_N\\l\nmid N,\ l\ {\rm prime}}}
           G_N(M,\bar\chi)\chi(l)\log l\,F_{\epsilon_\chi}(Ml/T)\right|^2.\tag{33.5}
\]
Use \(l\) for an external prime, reserving \(p\) for the distinguished factor of \(N\). The sum is absolutely convergent and includes the full smooth-to-\(N\) multipliers; no ratio model has been substituted.

Decompose \(\chi=\omega\chi_Q\) by CRT with \(\omega\bmod m\). Every \(\chi_Q\) is uniquely induced from a primitive character \(\chi_b\bmod p^b\), \(0\le b\le a\); \(b=0\) represents the unique principal conductor-one character. Retain exactly the strata
\[
 \mathcal B=\{1\le b\le a:p^b\ge N^{\kappa/2}\}.
\]
This set is nonempty as \(p^a\ge N^\kappa\). In any discarded stratum the actual full primitive conductor divides \(m p^b<N^{1-\kappa/2}\). A29 §5's uniform low-conductor deletion applied to (33.5), with sufficiently small fixed Fourier-cutoff exponent and \(\Delta=\kappa/2\), makes the sum of these actual terms power-small. A31's positivity shows these are precisely the removed variance terms, not an artificial replacement of a restricted character projector by a full one. All surviving \(\chi\) are nonprincipal as \(b\ge1\) and \(\chi_b\) is primitive nonprincipal (there is no primitive conductor 2 character). We use the usual single trivial group convention for \(m=1\), \(\varphi(1)=1,\ \mathcal S_1=\{1\}\), local Gauss factor 1.

Fix \(b\in\mathcal B\). Put \(q_b=p^b,\ R_b=Q/q_b,\ T_b=T/R_b\). The complete Gauss sum modulo \(Q\) lifts every unit modulo \(q_b\) in \(R_b\) copies. The lift phase sum is zero unless \(R_b\mid M\), and then gives \(R_b G_{q_b}(M/R_b,\bar\chi_b)\). Since \(\chi_b\) is primitive, its Gauss sum vanishes at a nonunit multiplier. Thus the only nonzero smooth multipliers are \(M=R_b M_0\) with \(M_0\in\mathcal S_m\). By CRT and \(R_b\overline Q_m\equiv\overline{q_b}_m\pmod m\),
\[
 G_N(R_b M_0,\overline{\omega\chi_Q})
  =G_m(M_0\overline{q_b}_m,\bar\omega)\,
              R_b\,\tau(\bar\chi_b)\chi_b(M_0\overline m_{q_b}).
\]
For \(m=1\) the first factor is 1 directly, and no inverse modulo 1 is needed. This identity uses \(|\tau(\bar\chi_b)|^2=q_b\) and the ordinary primitive Gauss evaluation. In particular it applies even to highly imprimitive induced characters in the original prime-power factor.

Define the actual local coefficient and prime index
\[
 g_{\omega,b}(M_0)=G_m(M_0\overline{q_b}_m,\bar\omega),\quad
 a_{\omega,b,e}(z)=g_{\omega,b}(M_0)\omega(l)\log l\ F_e(z/T_b)
   \quad(z=M_0l,\ M_0\in\mathcal S_m,\ l\nmid N\text{ prime}),
\]
and set \(a=0\) otherwise. The factorization is unique and all its nonzero indices are units modulo \(p\). The total parity is \(e=\epsilon_\omega+\epsilon_{\chi_b}\pmod2\). In the inner sum of (33.5) the factored root/scale term is \(R_b\tau(\bar\chi_b)\chi_b(\overline m_{q_b})\) times \(\sum_z a_{\omega,b,e}(z)\chi_b(z)\). Since \(R_b^2 q_b=R_b Q\) and \(XN^2=NT=mQT\), the actual retained stratum norm has prefactor
\[
 \mathcal V_b(T,0)=\frac4{m T_b\,\varphi(m)\varphi(Q)}
       \sum_{\omega\bmod m}\sum_{\chi_b\bmod q_b}^{*}
                \left|\sum_z a_{\omega,b,e}(z)\chi_b(z)\right|^2 . \tag{33.6}
\]
The ranges are important:
\[
 T_b\ge C^{-1}N q_b,\qquad T_b\le N^2,\qquad q_b\ge N^{\kappa/2}.
 \tag{33.7}
\]
Indeed \(N/R_b=mq_b\ge q_b\), and \(X\ge N/C\). The effective dual scale is still polynomially large even for induced strata; no estimate is applied at a microscopic \(T_b\).

Define for \(b\ge2\) the half-block modulus \(d_b=p^{b-1}\); for \(b=1\) put \(d_1=p\). In each stratum partition \(z>0\) into half-open blocks \(I_{b,j}=[j d_b/2,(j+1)d_b/2)\cap (0,\infty)\), \(j\ge0\). Write \(A_{\omega,\chi_b,j}=\sum_{z\in I_{b,j}}a_{\omega,b,e}(z)\chi_b(z)\). Define \(\mathcal V_b(T,\theta)\) by replacing the inner sum in (33.6) by \(\sum_j e^{ij\theta}A_{\omega,\chi_b,j}\); put \(\mathcal V_N^{\rm hi}(T,\theta)=\sum_{b\in\mathcal B}\mathcal V_b(T,\theta)\), and restrict to total parity \(e\) for the corresponding \(e\)-subfamily. All are absolutely convergent continuous functions for fixed parameters. At \(\theta=0\) they are the actual retained norm, proving (33.1); integrating in \(\theta\) exactly deletes distinct-block coherence as in A32. A common auxiliary angle may be used in every stratum because the outer sum consists of separate character squared norms.

## 3. Primitive prime-power parity within a block: exact diagonal, no correction when \(b\ge2\)

For large \(N\), every retained \(b\ge2\) has \(d_b=p^{b-1}\ge q_b^{1/2}\ge N^{\kappa/4}>2\). All nonprimitive characters modulo \(q_b=p^b\) are exactly those induced from \(d_b\); induction preserves parity. For unit \(z,z'\), the primitive parity projector is therefore
\[
 \begin{aligned}
 &\sum_{\substack{\chi_b\bmod q_b\ {\rm primitive}\\\chi_b(-1)=(-1)^j}}
               \chi_b(z)\overline{\chi_b(z')}\\
 &\quad=\frac{\varphi(q_b)}2
       \{1_{q_b\mid z-z'}+(-1)^j1_{q_b\mid z+z'}\}
       -\frac{\varphi(d_b)}2
       \{1_{d_b\mid z-z'}+(-1)^j1_{d_b\mid z+z'}\}.
 \end{aligned} \tag{33.8}
\]
The full and the lower character groups split equally into their parity groups since both moduli exceed 2. On a common half-block of \(d_b\), equality of residues modulo \(d_b\) is just equality of the integers; then the same is true modulo \(q_b\). The two residues of nonzero coefficients lie in one strict half of the lower modulus unit residues, so do not sum to zero modulo \(d_b\), and consequently not modulo \(q_b\). For odd \(d_b\) the half boundary is nonintegral. For even \(d_b\) (only \(p=2\)), the half boundary is divisible by 2 for all sufficiently large retained \(d_b>2\), so that boundary itself has coefficient zero. Endpoints at multiples of \(d_b\) are also nonunits. This checks the parity geometry without ignoring powers of 2 or endpoint cases.

Thus (33.8) is exactly \(\varphi^*(q_b)1_{z=z'}/2\) on each block, with \(\varphi^*(q_b)=\varphi(q_b)-\varphi(d_b)\), and no principal block subtraction remains. Put
\[
 w_b=\frac{\varphi^*(p^b)}{\varphi(Q)}\quad(0\le b\le a),
 \qquad \varphi^*(1)=1 .
\]
Character Parseval on the \(m\)-factor, uniform for every \(M_0\) and \(m\), gives
\[
 \sum_{\omega\bmod m}|g_{\omega,b}(M_0)|^2=\varphi(m)^2. \tag{33.9}
\]
For each total parity \(e\), the parity choice \(j=e-\epsilon_\omega\bmod2\) in (33.8) has the same diagonal coefficient. It follows exactly for \(b\ge2\) that
\[
 \frac1{2\pi}\int\mathcal V_{b,e}(T,\theta)d\theta
       =w_b\,\mathcal M_e(m,T_b),\qquad
 \mathcal M_e(m,Y)=\frac{2\varphi(m)}{mY}\sum_{M_0\in\mathcal S_m}
                     \sum_{l\nmid N} (\log l)^2 F_e(M_0l/Y)^2 . \tag{33.10}
\]
In \(\mathcal M_e\) the \(l\)-sum is over true primes. In these strata we need no short-interval prime correlation or Selberg estimate at all for the **block diagonal**.

For \(b=1\) retained, \(p\ge N^{\kappa/2}\) is a large odd prime (the case \(p=2\) cannot be retained for large \(N\)). Primitive modulo \(p\) means all nonprincipal characters; use the same half-block geometry at modulus \(p\) as A32. Its exact parity projector has complete coefficient \((p-1)/2\) on the diagonal and subtracts the principal character in its even group. More precisely let \(\nu_1=\varphi(p)/\varphi(Q)\). Then
\[
 \frac1{2\pi}\int\mathcal V_{1,e}(T,\theta)d\theta
  = \nu_1\mathcal M_e(m,T_1)-\nu_1\,\mathcal E_e(m,p,T_1), \tag{33.11}
\]
where
\[
 \mathcal E_e(m,p,Y)=
     \frac4{mY\varphi(m)(p-1)}
        \sum_{\substack{\omega\bmod m\\ \epsilon_\omega=e}}
            \sum_{j\ge0}\left|\sum_{z\in I_{1,j}}a_{\omega,1,e}(z)\right|^2.
\]
Only \(\omega\) of parity \(e\) appears because the excluded \(p\)-principal character is even. The distinction \(\nu_1-w_1=1/\varphi(Q)\) will be negligible in the final explicit baseline, but not silently omitted here. Since \(N\) is even and the retained \(p\) is odd, \(m\ge2\) is even. That fact is used for the exact local main-term cancellation below.

## 4. Uniform Selberg mean square for the growing local characters

We now prove the needed growing-\(m\) version of A32 §3. Uniformly for all \(\omega\bmod m\), \(Y\ge2\), \(1\le h\le Y\), under GRH,
\[
 \int_Y^{2Y}\left|\sum_{x<n\le x+h}\Lambda(n)\omega(n)
                   -1_{\omega=\omega_0}h\right|^2 dx
       \ll Yh\,\log^4(2mY). \tag{33.12}
\]
The implied constant is absolute. Here \(\omega_0\) is the principal character modulo \(m\). We provide the uniform argument, including the primitive explicit-formula constant issue.

Replace \(\omega\) by its primitive inducing character of conductor \(r\mid m\). The omitted finite Euler bases contribute at most \(\sum_{\ell\mid m}\sum_{\ell^k\le3Y}\log\ell\ll\log(2m)\log(3Y)\) in the difference of the two partial prime sums. Thus their squared integral is within the right-hand side. The ordinary primitive explicit formula for the **difference** has, almost everywhere off integer endpoints, the nontrivial zero sum
\[
 -\lim_{U\to\infty}\sum_{|\gamma|\le U}
             \frac{(x+h)^{1/2+i\gamma}-x^{1/2+i\gamma}}{1/2+i\gamma},
\]
plus the main pole \(h\) only for conductor 1, and a uniformly bounded-by-\(O(\log(2Y))\) trivial-zero/log-endpoint term. In detail the constant residue term at \(s=0\) is independent of \(x\) and cancels **before** any estimate; we do not require a uniform bound on a special \(L'/L(0,\chi)\) value. The trivial zeros at negative integers have uniformly convergent \(x\ge2\) contributions, from the single parity gamma factor. A possible simple trivial zero at zero gives a single \(\log x\) term whose difference is bounded by \(O(1+\log((x+h)/x))\). The explicit formula follows by contour shifting the Perron integral of \(-L'/L(s)\,x^s/s\); its residue description also shows why no growing-conductor constant survives the difference. One can take ordinary symmetric height cutoffs avoiding zeros. At individual jump points the usual half-sum conventions do not affect the integral.

The standard uniform local count of primitive Dirichlet zeros is \(O(\log(2r(2+|t|)))\) in every unit-height interval; it follows from the ordinary Riemann–von Mangoldt formula with its \(O(\log(2r(2+|t|)))\) error. Use \(r\le m\). For a finite set of zeros in \(|\gamma|\le2U\), the smooth-majorant mean-value argument of A32 gives on an interval \(J\) of bounded length
\[
 \int_J\left|\sum_{\gamma}c_\gamma e^{i\gamma v}\right|^2dv
             \ll \log(2m(2+U))\sum_\gamma|c_\gamma|^2.
\]
Indeed the kernel row sums of \((1+|\gamma-\gamma'|)^{-2}\) are bounded by the displayed logarithm by summing unit-height bins. This counts every zero with its multiplicity and uses no simplicity or zero spacing input.

Split zeros at \(V=Y/h\). The low part represented as \(\int_x^{x+h}u^{-1/2+i\gamma}du\) gives a squared integral \(O(h^2V\log^2(2m(2+V)))=O(Yh\log^2(2mY))\) by Cauchy and the mean-value bound. For high dyads \(U<|\gamma|\le2U\) the squared integral for each endpoint sum is \(O(Y^2U^{-1}\log^2(2m(2+U)))\), after the logarithmic variable change and with \(\sum_{\rm dyad}|\rho|^{-2}\ll U^{-1}\log(2m(2+U))\). Minkowski over \(U=2^jV\) converges with norm \(O(YV^{-1/2}\log(2m(2+V)))\), also for incomplete cutoff dyads. Passing to the explicit-formula limit by Fatou or \(L^2\)-convergence is justified. The finite Euler and trivial terms have the weaker log-four squared bound already admitted. This proves (33.12); no fixed-conductor implied constant or hidden power of \(m\) remains.

For equally spaced endpoints \(x_i\in[Y,2Y]\) with spacing \(h\ge4\) (or any subset of that grid), using the disjoint test intervals \([x_i,x_i+\sqrt h/2]\) and the elementary shift change bound \(O((\sqrt h+1)\log(4Y))\) as in A32 gives
\[
 \sum_i\left|\sum_{x_i<n\le x_i+h}\Lambda(n)\omega(n)
                 -1_{\omega=\omega_0}h\right|^2
       \ll Y\sqrt h\,\log^4(4mY). \tag{33.13}
\]
Use (33.12) on a bounded enlargement of the range. Swapping the real half-open endpoint convention changes at most two integer terms and fits the same bound. It is essential that this *grid* estimate was proved by sampling a continuum mean square, rather than assuming the latter automatically extends to a sparse arithmetic grid.

## 5. Uniform smooth counts and joint (character, block) estimate of the principal correction

We prove \(\mathcal E_e(m,p,Y)=O_{\kappa,f,C}(N^{-c})\) in the retained prime stratum (33.11) with \(Y=T_1\). Throughout this proof \(p\ge N^{\kappa/2}\), \(C^{-1}Np\le Y\le N^2\), \(m\le N\). All implicit constants in \(N^{o(1)}\) are uniform over such parameters. We may bound both total parity subfamilies by the sum over **all** local characters \(\omega\bmod m\), with their test \(F_{\epsilon_\omega}\).

For each fixed \(\alpha>0\),
\[
 \sum_{M\in\mathcal S_m}M^{-\alpha}
   =\prod_{\ell\mid m,\ \ell\ {\rm prime}}(1-\ell^{-\alpha})^{-1}=N^{o(1)}\tag{33.14}
\]
uniformly \(m\le N\). For proof split the prime set at a fixed large cutoff: the finite initial product is constant and the remaining log product is \(\ll_\alpha \sum_{\ell\mid m,\ell>P}\ell^{-\alpha}\le O_\alpha(P^{-\alpha})\log N\); let \(P\) grow after fixing an arbitrary desired small exponent. Hence for each fixed \(D\), the count of such \(M\le N^D\) is \(N^{o(1)}\) by Rankin with arbitrarily small fixed \(\alpha\). Also \(\sum_{M>p^\eta}M^{-1}\le p^{-\eta/2}N^{o(1)}\) for fixed \(\eta>0\).

Write \(h_0=p/2\); consider a dyadic group of block starts \(Z\le z_j<2Z,\ Z\ge p\), consisting of \(O(Z/p)\) blocks. Initially restrict to complete blocks with \(z_j\le N^4\). Their contributing smooth integers \(M\) are \(\le 3N^4\), counted as \(N^{o(1)}\) uniformly; hence all logs and smooth costs below are \(N^{o(1)}\). Blocks beyond this range contribute an arbitrary power-small error after normalization: \(F_e\) is Schwartz, and give the absolute joint-norm bound \(\varphi(m)\sum_{z>N^4} \log(2z)(1+z/Y)^{-D}\) by Minkowski and (33.9), with \(D\) as large and fixed as necessary. Since \(Y\le N^2\), this is \(O_B(\varphi(m)N^{-B})\) for prescribed fixed \(B\). The use of whole blocks avoids an artificially truncated last-block main term.

For \(M\le p^{1/2}\) in this dyadic group, the interval in the external prime \(l\) has endpoints \(x_j=z_j/M\) spaced by \(h_M=h_0/M\) and scale \(Z/M\), with \(h_M\gg p^{1/2}\) and \(h_M\le Z/M\). Equation (33.13), then deletion of the prime powers and the omitted prime \(l=p\), gives uniformly in \(\omega\)
\[
 \left(\sum_j
   \left|\sum_{\substack{l:Ml\in I_{1,j}\\l\nmid N}}
         \omega(l)\log l
        -1_{\omega=\omega_0}h_M\right|^2\right)^{1/2}
 \le N^{o(1)}
       \left\{\sqrt Z\,p^{1/4}M^{-3/4}
                     +p^{1/2}Z^{1/4}M^{-3/4}+1\right\}. \tag{33.15}
\]
The \(l\)-sum is on true primes. The first term is (33.13). The second follows exactly as A32: the intervals for fixed \(M\) are disjoint; the total proper-power mass is \(O(\sqrt{Z/M}\log^C(2Z))\), and its maximum per interval is \(O((p/M+1)\log(2Z))\), so the squared sum is at most their product. Prime bases dividing \(m\) already vanish in \(\omega\), and the omitted \(l=p\) occurs in at most one interval for any \(M\), yielding the last term with a log factor absorbed. All logs from the mean square are \(\log(2mZ)\ll\log N\) on the bounded dyads. Hence (33.15) does not carry an unverified \(m\)-dependent implied constant.

The saving that allows growing \(m\) is to do Minkowski in the **joint** \((\omega,j)\)-space. For any coefficients \(u_{\omega,j,M}\) with uniform bound \(\sup_\omega\|u_{\omega,\cdot,M}\|_{\ell^2_j}\le U_M\), (33.9) implies
\[
 \left(\sum_{\omega,j}|g_{\omega,1}(M)u_{\omega,j,M}|^2\right)^{1/2}
       \le \varphi(m)U_M. \tag{33.16}
\]
Minkowski over \(M\) then costs \(\varphi(m)\sum_M U_M\), not \(\varphi(m)^{3/2}\sum_M U_M\). With the exterior factor \(F_{\epsilon_\omega}(z_j/Y)\), bounded uniformly in parity by \(O_{f,D}((1+Z/Y)^{-D})\), insert (33.15) and use \(\sum M^{-3/4}=N^{o(1)}\) and smooth count (33.14). The squared joint error on this group is
\[
 \le \varphi(m)^2 N^{o(1)}(1+Z/Y)^{-2D}
                         \{Z p^{1/2}+p\sqrt Z+1\}. \tag{33.17}
\]
There is no leftover sum over the local characters: its exact Parseval factor is already present.

Replacing the weights by their values at the block start was legitimate uniformly. For fixed \(M\) the absolute prime mass per block is \(O((h_0/M+1)\log(3Z))\). The test variation is bounded by
\(O_{f,D}((p/Y)(1+Z/Y)^{-D})\). Thus applying (33.16) to that error and summing all \(M\le3Z\) by (33.14) gives its joint norm at most
\[
 \varphi(m)N^{o(1)}\sqrt{Z/p}\,(p+1)(p/Y)(1+Z/Y)^{-D}.
\]
Similarly, the **entire** contribution from \(M>p^{1/2}\) has joint norm at most
\[
 \varphi(m)N^{o(1)}\sqrt{Z/p}\,(p^{3/4}+1)(1+Z/Y)^{-D};
\]
here the \(h_0/M\) portion uses the tail \(\sum_{M>p^{1/2}}1/M\le p^{-1/4}N^{o(1)}\), and the \(+1\) portion uses the smooth count. These estimates still hold for tiny individual prime intervals in the tail, since the elementary \(h_0/M+1\) bound does not require interval-length asymptotics.

Finally the prospective main mass in (33.15) is present only for the principal local \(\omega_0\). Its exact complete coefficient at each block is
\[
 h_0\sum_{M\in\mathcal S_m}\frac{g_{\omega_0,1}(M)}M
 =h_0\sum_{M\in\mathcal S_m}\frac{c_m(M)}M=0 .
\]
For each prime power of \(m>1\) the local absolutely convergent sum is \(-1+1=0\), as proved in A32. This holds irrespective of how large or highly composite \(m\) is. The truncated main mass from \(M\le p^{1/2}\) equals the negative of the tail main mass, bounded by \(\varphi(m)N^{o(1)}p^{3/4}\) in the sole principal \(\omega_0\); its joint norm fits the same tail bound above. No unproved cancellation between individual grid errors has been used.

Now square the error norms and normalize by \(m\varphi(m)Y(p-1)\), omitting only constant factors. The apparent \(\varphi(m)^2\) in the numerators leaves \(\varphi(m)/m\le1\), uniformly even for growing \(m\). Summing over dyadic groups, the terms in (33.17) become
\[
 N^{o(1)}\{p^{-1/2}+Y^{-1/2}+(Yp)^{-1}\}.
\]
The tail main and actual tail squares give \(N^{o(1)}(p^{-1/2}+p^{-2})\); the variation gives \(N^{o(1)}(p/Y)^2\). The bounded number of initial blocks with \(z_j<p\) has joint mass \(\le\varphi(m)pN^{o(1)}\) by (33.16) and the elementary mass bound, giving \(N^{o(1)}p/Y\) normalized. All estimates used \(\sum_Z Z(1+Z/Y)^{-2D}\ll_D Y\) and its square-root analogue, with the already uniform subpower factors. By (33.7), \(p/Y\ll1/N\), \(Y\gg Np\), and \(p\ge N^{\kappa/2}\). Consequently \(\mathcal E_e(m,p,Y)=O_{\kappa,f,C}(N^{-c_1})\) for any sufficiently small fixed \(c_1<\kappa/4\), completing the growing-cofactor prime-stratum correction. In particular the original A32 block Gram argument for a simple prime factor \(q\ge N^\kappa\) is now uniform, not just a fixed-\(m\) limit.

## 6. Uniform diagonal evaluation and exact averaged conductor logarithm

Uniformly for the \(T_b\) in (33.7) and any \(m\le N\), the weighted prime theorem of A32 (32.11), applied to \(Q_e(y)=F_e(y)^2\), gives
\[
 \mathcal M_e(m,T_b)=2(\log T_b-K_m^{\rm loc})I_{e,0}
                         +2I_{e,1}+O_{\kappa,f,C}(N^{-c_2}). \tag{33.18}
\]
Here \(K_m^{\rm loc}=\sum_{\ell\mid m}\log\ell/(\ell-1)\), interpreted as 0 for \(m=1\). To check the growing-cofactor uniformity, truncate the smooth sum at \(M\le N^{1/2}\) for its evaluation only. The prime scale \(T_b/M\gg N^{1/2}\), and RH gives uniform square-root error in \(\vartheta\) and hence (32.11) for each \(M\). The errors after division by \(T_b\) sum to \(T_b^{-1/2}N^{o(1)}\) by \(\sum M^{-1/2}=N^{o(1)}\). Omitted external primes dividing \(N\) cost \(O(\sum_{\ell\mid N}\log^2\ell)\le O((\log N)^2)\) per \(M\), so their combined loss is negligible by the subpower count. For \(M>N^{1/2}\), the elementary Schwartz bound \(\sum_l \log^2l\, Q_e(l/(T_b/M))\ll_f (T_b/M)\log^C(2+T_b/M)\) holds also when \(T_b/M<1\) by rapid decay. The main Euler tails are power-small by Rankin, including their \(\log M\) factors (e.g. \(\sum_{M>N^{1/2}}\log M/M\ll N^{-1/8}\sum M^{-1/2}\)). The Euler values are exactly A32 (32.12), independent of fixedness of \(m\), and the outside \(\varphi(m)/m\le1\) prevents a loss. These prove (33.18) with a fixed positive power error uniform in the whole range of retained strata.

For the prime stratum \(b=1\), (33.11) and §5 give \(\nu_1\mathcal M_e(m,T_1)+O(N^{-c_1})\). Its difference from \(w_1\mathcal M_e\) is \(O((\log N)/\varphi(Q))=O(N^{-\kappa}\log N)\), since \(\nu_1-w_1=1/\varphi(Q)\), \(\varphi(Q)\ge Q/2\), and (33.18) has leading size \(O(\log N)\). For the higher strata (33.10) gives exactly \(w_b\mathcal M_e\). There are only \(O(\log N)\) strata in total. Thus using (33.18),
\[
 \mathcal D_{N,e}(T)=\sum_{b\in\mathcal B} w_b
        \{2(\log T_b-K_m^{\rm loc})I_{e,0}+2I_{e,1}\}
                               +O(N^{-c_3}). \tag{33.19}
\]
The explicit baseline for discarded \(b\)'s has total mass
\[
 \sum_{p^b<N^{\kappa/2}}w_b
       =\frac{\varphi(p^{b_0-1})}{\varphi(Q)}
       \ll N^{-\kappa/2},
\]
where \(b_0=\min\mathcal B\); this includes \(b=0\) with \(\varphi(1)=1\). The expression in braces, defining \(T_b=T/p^{a-b}\) even at a discarded stratum for this scalar comparison, is uniformly \(O_f(\log N)\): \(T_b\ge T/Q\gg N\), \(K_m^{\rm loc}\le\log N\). Adding all such explicit baselines costs only \(O(N^{-\kappa/2}\log N)\). This is distinct from the A29 actual low-conductor norm deletion in §2, and both errors are controlled.

The remaining weighted conductor scale is now an exact elementary fact. The weights \(w_b=\varphi^*(p^b)/\varphi(Q)\) sum to 1 over \(0\le b\le a\), by the unique primitive conductor. For the random integer \(k=a-b\) with these finite weights,
\[
 \sum_b w_b(a-b)
 =\sum_{j=1}^a \sum_{b\le a-j}w_b
 =\sum_{j=1}^{a}\frac{\varphi(p^{a-j})}{\varphi(p^a)}
 =\sum_{j=1}^{a-1}p^{-j}+\frac{p^{-(a-1)}}{p-1}
 =\frac1{p-1}. \tag{33.20}
\]
This holds for *all* \(p,a\), including \(a=1\) and \(p=2\); no asymptotic primitive proportion is used. Since \(\log T_b=\log T-(a-b)\log p\),
\[
 \sum_{b=0}^a w_b(\log T_b-K_m^{\rm loc})
   =\log T-K_m^{\rm loc}-\frac{\log p}{p-1}
   =\log T-K_N^{\rm loc}. \tag{33.21}
\]
Equations (33.19)–(33.21) prove (33.2). Taking the uniform exponent \(c>0\) sufficiently small relative to \(\kappa\) and A29's deletion margin absorbs the logarithms and all subpower counts; for example choose a value below the minimum of \(\kappa/100\) and the positive A29 low-conductor exponent. No m-dependent implicit constant is being kept hidden. A32 Plancherel and Abel log-cosine computation (32.15) then give (33.3)–(33.4), valid also for \(m=1\) and \(p=2\) retained higher strata.

## 7. The same actual two-scale baseline, with an interference-only remainder

Choose fixed \(\lambda>1\), \(\lambda>2\sup\operatorname{supp}f\), so A31's \(W_\lambda=V-\lambda V(\lambda u,\lambda v)\) for \(V=f\otimes f\) has a positive Goldbach boundary and Mellin zero, alias-free. For the two original scales \(T^{(1)}=N^2,\ T^{(0)}=N^2/\lambda\), the block construction and retained strata are the same (only the test weight changes). Equations (33.2)–(33.3) yield
\[
 \frac1{2\pi}\int_0^{2\pi}
     \{\mathcal V_N^{\rm hi}(T^{(1)},\theta)
                  -\mathcal V_N^{\rm hi}(T^{(0)},\theta)\}\,d\theta
      =(\log\lambda)\int f^2+O(N^{-c}). \tag{33.22}
\]
The corresponding total-parity phase averages each equal \(\tfrac12(\log\lambda)\int f^2+O(N^{-c})\). Their difference is therefore \(O(N^{-c})\), while each fixed-scale incoherent parity gap is the explicit negative constant (33.4). The auxiliary phase is an average of actual arithmetic quantities at the same fixed \(N\), not a modulus average or a phase selected for the original problem.

More explicitly, for each retained \(b\) define the half-block covariance coefficients exactly as in A32, with prefactor \(4/(mT_b\varphi(m)\varphi(Q))\) and its local/primitive outer character sums; add over \(b\) to get \(C_{N,\ell}(T)\). These are absolutely summable in \(\ell\) for fixed \(N,T\) because the transformed prime coefficients are Schwartz and the smooth-index factorization is unique. The known diagonal is \(C_{N,0}=\mathcal D_N\), while the actual retained coherent variance is \(\sum_\ell C_{N,\ell}\) at \(\theta=0\). A31 and (33.1) then yield the exact residual formulation with a power-small error:
\[
 \begin{aligned}
 \partial_w^2 J_N^\vee(N,W_\lambda,0)
  ={}&-2(\log\lambda)\int f^2
       -4\Re\sum_{\ell\ge1}
            \{C_{N,\ell}(T^{(1)})-C_{N,\ell}(T^{(0)})\}
       +O(N^{-c}).
 \end{aligned}\tag{33.23}
\]
This is a rigorous interference-only reduction of the actual **unaveraged** compact reflected derivative on the described class of even moduli. The off-diagonal coefficients are not bounded here by the computed main term; their sign is not forced by positivity of the phase-dependent norms. To obtain compact stationarity, the real cross-block difference would have to cancel the displayed positive variance baseline to additive \(o(1)\), and a corresponding one-sided lower bound would suffice for the upper derivative sign. Neither assertion is proved here. Nor would the phase average by itself justify the noncompact inverse-parity correction of A30.

This is a broader theorem than A32's fixed local cofactor result. For an even \(N\) with a simple polynomial-size prime factor it gives the original requested growing-\(m\) conclusion; for a large \(p\)-power factor (even for \(p=2\)) it uses the exact primitive parity subtraction and conductor scale average to avoid a needless large local Selberg input on those high strata. If all exact prime-power divisors of \(N\) have only subpolynomial size, there need not be a \(Q\ge N^\kappa\) for fixed \(\kappa>0\); the present argument does not claim that remaining case.

## Verification

The companion JS verifies exact Gauss-lift/support algebra, half-block parity congruence conditions for prime powers including 2, the primitive projector difference, and finite rational conductor-distribution moments including small exceptional levels. The executed output was `PASS exact A33 checks: 2597969`. It is finite arithmetic verification, not Lean or a proof of the analytic GRH estimates, untwisted covariance or Goldbach.
