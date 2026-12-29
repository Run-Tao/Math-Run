# A26: Double Mellin zero and dual-radial deletion of short congruence-lattice rays

**Status.** A25 obtained common-factor cancellation in the primal numerator variables. Here we prove a dual counterpart for the actual reflected arithmetic sum of A21: choose a test with two radial Mellin zeros, preserving the positive Goldbach boundary, and apply two-dimensional lattice Poisson summation. After explicitly accounting for units and the centered principal subtraction, the continuous zero frequency cancels exactly. The double zero and a radial derivative identity imply that entire sufficiently short **primitive dual rays**, including all their nonzero integer multiples, have collectively negligible contribution away from the numerator smoothing boundary. Very long dual rays are also negligible by rapid Fourier decay. Only medium normalized dual lengths remain. This is a genuine dual geometric localization, not cancellation of those medium slopes and not a proof of reflected ratios or Goldbach. The arithmetic reduction uses the A21 GRH-dependent regularization; the dual deletion argument itself is elementary Fourier/Poisson analysis. No Lean verification is claimed.

## 1. A double-zero detector preserving the Goldbach boundary

Let $f,g\in C_c^\infty((0,1))$ be nonnegative, with separated complementary supports and $\int_0^1 f(u)g(1-u)du>0$ (as in A24). Define the radial differential operator $\mathcal R=u\partial_u+v\partial_v$ and
$$
 V_0(u,v)=(1-u-v)^2 f(u)g(v),\qquad
 V=-\tfrac12\mathcal RV_0,\qquad
 W=-(\mathcal R+1)V=\tfrac12(\mathcal R+1)\mathcal RV_0.
\tag{26.1}
$$
All weights are smooth compact in the same separated rectangle of $(0,1)^2$. Integration by parts gives
$$
 \widetilde V(s,t)=\tfrac12(s+t)\widetilde V_0(s,t),\qquad
 \widetilde W(s,t)=\tfrac12(s+t-1)(s+t)\widetilde V_0(s,t). \tag{26.2}
$$
Thus the original required zero at $s+t=1$ is preserved and a second zero at $s+t=0$ appears. In particular
$$\widetilde V(-w,w)=\widetilde W(-w,w)=0$$
for every complex $w$.

On the line $u+v=1$, $V_0$ and its first radial derivative vanish. As $\mathcal R^2(1-u-v)^2=2$ there, the second radial derivative gives exactly $2 f(u)g(v)$, so
$$ W(u,1-u)=f(u)g(1-u).$$
The positive Goldbach boundary test is undiminished. In primal terms $W=-(\mathcal R+1)V$ is still precisely the selector of A15–25; the additional zero is useful for the joint two-dimensional dual problem.

## 2. Physical test and the lattice formula with units

Fix $N\to\infty$, $X=N$, $|w|\le\rho=1/100$. Use the actual smooth numerator regularization $\psi(d)=\exp(-(d/Y)^M)$ of A21 with $Y=N^{1+\epsilon}$ for fixed $\epsilon>0$ and high fixed integer $M$ chosen as needed. Its full arithmetic expression is (21.6); the difference from the actual reflected integral is arbitrary prescribed power-small by A21. We do not sharply truncate $d,e$ in the coming Fourier argument. Their original very long tails remain absolutely exponentially small by (21.7), and the physical blocks below in any event have compact $d,e$ support at fixed $r,k$.

Fix the Möbius indices $r,k$ with $(rk,N)=1$. Define their induced numerator scales
$$D=k/X,\qquad E=r/X.$$
The weights on $d,e$ have support $d\asymp D,e\asymp E$ with constants depending only on $V_0$. We can assume $D,E\ge c_*>0$ for a fixed positive constant: if either is too small then no positive integer numerator lies in support and the original arithmetic block is zero. Take $\max(D,E)\le N^{K}$ for some fixed $K$; all relevant polynomial scales can be covered by choosing $K$ large enough in A21, or one can restrict this statement to the designated physical blocks. More importantly, require a fixed power margin from the numerator smoothing boundary,
$$ C_*\max(D,E)\le Y N^{-\sigma_0}\qquad(\sigma_0>0\text{ fixed}),\tag{26.3}$$
where $C_*$ bounds the support constants. No sharp $d,e$ cutoffs are imposed within this fixed-$r,k$ block. Define on positive real $d,e$, extended smoothly by zero to $\mathbb R^2$,
$$\begin{aligned}
F_0(d,e)&=d^{-1-w}e^{-1+w} V(r/(Xe),k/(Xd)),\\
F_W(d,e)&=d^{-1-w}e^{-1+w} W(r/(Xe),k/(Xd)),\\
\Psi(d,e)&=\psi(d)\psi(e),\qquad F(d,e)=\Psi(d,e)F_W(d,e).
\end{aligned}$$
The relevant centered numerator sum for $r,k$ in A21 is
$$
Q_{r,k}=\sum_{\substack{d,e\ge1\\(de,N)=1}}
 F(d,e)\left(1_{dr\equiv ek\bmod N}-\frac1{\phi(N)}\right).\tag{26.4}$$
The normalized full reflected sum is $X^{-1}\sum_{(rk,N)=1}\mu(r)\mu(k)Q_{r,k}$; any physical dyadic partition in $D,E$ depends on $r,k$, not on $d,e$, so it preserves the identities below.

We use Fourier transforms with convention $\widehat F(\xi_1,\xi_2)=\int_{\mathbb R^2}F(d,e)e^{-2\pi i(d\xi_1+e\xi_2)}\,dd\,de$.

### 2.1 Inclusion-exclusion and the correct (possibly nonunit-row) dual lattice

Expand the unit mask by $\sum_{s\mid(d,N)}\mu(s)$ and $\sum_{t\mid(e,N)}\mu(t)$, so that $s,t\mid \operatorname{rad}(N)$ and set $d=s x,e=t y$. Put
$$g_0=(s,t),\quad n=N/g_0,\quad A=(s/g_0) r,\quad B=(t/g_0) k.$$
The congruence is precisely $A x-B y\equiv0\bmod n$. Since $r,k$ are units modulo $N$ and $s/g_0,t/g_0$ are coprime, $\gcd(A,B,n)=1$ even when one or both coefficients are not individually units modulo $n$. The homomorphism $(x,y)\mapsto A x-B y\bmod n$ from $\mathbb Z^2$ onto $\mathbb Z/n$ is surjective, so its kernel lattice $\Lambda$ has determinant $n$.

The dual lattice has frequencies $h/n$ with integer $h=(h_1,h_2)$ satisfying
$$B h_1+A h_2\equiv0\bmod n. \tag{26.5}$$
To verify without a unit assumption on each coefficient, the annihilator of the kernel is the cyclic span of $(A,-B)$ modulo $n$. Conversely any $h$ satisfying (26.5) lies in that span: choose integers $a_0,b_0$ with $a_0 A+b_0 B\equiv1\bmod n$ and put $\lambda_0=a_0h_1-b_0h_2$. Then $\lambda_0 A\equiv h_1$, $-\lambda_0 B\equiv h_2$, directly from (26.5). This handles all squarefree divisors $s,t$ in the unit mask.

Poisson summation on this lattice, with $(x,y)\mapsto F(sx,ty)$, gives
$$
\sum_{(x,y)\in\Lambda}F(sx,ty)
 =\frac1{n s t}\sum_{\substack{h\in\mathbb Z^2\\ B h_1+A h_2\equiv0\bmod n}}
        \widehat F\!\left(\frac{h_1}{s n},\frac{h_2}{t n}\right).
$$
All such full-lattice sums are legitimate for the smooth compact positive-support weight (the extensions vanish on the other quadrants). The independent background in (26.4) has its own full-grid Poisson expansion. Thus the exact centered decomposition is
$$\boxed{\begin{aligned}
Q_{r,k}
={}&\sum_{s,t\mid N}\frac{\mu(s)\mu(t)}{n s t}
    \sum_{\substack{h\in\mathbb Z^2\\ B h_1+A h_2\equiv0\bmod n}}
         \widehat F\!\left(\frac{h_1}{s n},\frac{h_2}{t n}\right)\\
 &-\frac1{\phi(N)}\sum_{s,t\mid N}\frac{\mu(s)\mu(t)}{s t}
    \sum_{h\in\mathbb Z^2}\widehat F\!\left(\frac{h_1}{s},\frac{h_2}{t}\right).
\end{aligned}}\tag{26.6}$$
Here $A,B,n$ in the first term depend on $s,t,r,k$ as above, and zero Möbius coefficients permit freely summing over all divisors. The second term is not dropped.

### 2.2 Exact cancellation of the centered zero frequency

The coefficient of $\widehat F(0,0)$ in the congruence branch is
$$
\sum_{s,t\mid N}\frac{\mu(s)\mu(t)(s,t)}{s t N}
=\frac1N\prod_{p\mid N}(1-1/p-1/p+p/p^2)=\frac{\phi(N)}{N^2}.$$
For the background branch its coefficient (before the overall minus sign) is
$$\frac1{\phi(N)}
 \left(\sum_{s\mid N}\frac{\mu(s)}s\right)^2
 =\frac1{\phi(N)}(\phi(N)/N)^2=\frac{\phi(N)}{N^2}.$$
Thus the zero frequency cancels **exactly** including unit weights and actual smoothing. The extra Mellin zero in (26.2) will be needed for *individual nonzero ray* groupings rather than for this global cancellation alone.

## 3. The dual radial derivative

Let $\mathcal D_{d,e}=d\partial_d+e\partial_e$. The homogeneous degree of the prefactor $d^{-1-w}e^{-1+w}$ is $-2$ independently of $w$, and increasing both $d,e$ reverses the radial direction of the two spatial arguments. Therefore
$$ F_W=(\mathcal D_{d,e}+1)F_0.$$
Keeping the true numerator smoothing,
$$F=(\mathcal D_{d,e}+1)(F_0\Psi)-F_0\mathcal D_{d,e}\Psi.$$
Fourier differentiation in two dimensions gives
$$
\widehat F(\xi)=-(\mathcal D_{\xi}+1)\widehat{F_0\Psi}(\xi)
     -\widehat{F_0\mathcal D_{d,e}\Psi}(\xi),\qquad
 \mathcal D_\xi=\xi_1\partial_{\xi_1}+\xi_2\partial_{\xi_2} .
\tag{26.7}$$
In fact $\widehat{\mathcal D_{d,e}G}=-(\mathcal D_\xi+2)\widehat G$. Along any dual ray with fixed frequency step $\omega\ne0$, the first term in (26.7) is
$$-\frac d{d\tau}\left[\tau\,\widehat{F_0\Psi}(\tau\omega)\right],\quad \tau\in\mathbb R.\tag{26.8}$$
Thus its integral over the whole real ray parameter is zero: the primitive is smooth and tends to zero at both infinities by Fourier decay.

This is the dual counterpart to A25's primal radial derivative. The two-dimensional Fourier transform changes the homogeneity constant; performing the differentiation on the actual scaled physical variables retains the correct constant 1 in (26.7). An additional sharp cutoff in $d,e$ would differentiate that cutoff and spoil (26.8).

### 3.1 Why excluding the zero multiple also cancels to leading order

Put
$$\mathcal A=(E/D)^{\Re w},\qquad
 \varepsilon_{\rm sm}=(C_*\max(D,E)/Y)^M\le N^{-M\sigma_0}.$$
Before smoothing,
$$
\int F_0(d,e)\,dd\,de
 =(r/k)^w\widetilde V(-w,w)=0.
\tag{26.9}$$
This follows from the variables $d=k/(Xv)$, $e=r/(Xu)$ with positive Jacobian; the transformed weight is $(r/k)^w u^{-1-w}v^{-1+w}V(u,v)$. The new zero in (26.2) is exactly the one needed. On the physical support, $\Psi-1=O(\varepsilon_{\rm sm})$, so
$$ |\widehat{F_0\Psi}(0)|\ll_W \mathcal A\,\varepsilon_{\rm sm}.\tag{26.10}$$
Without (26.9) the sum over nonzero multiples of each short ray would leave a separate value at zero even though the *global* centered zero mode in (26.6) cancels. The double zero removes that difficulty while preserving the positive boundary test.

## 4. Entire short dual-ray cancellation

Choose primitive integer directions $p=(p_1,p_2)\ne0$ up to sign, with first nonzero coordinate positive. Each nonzero integer vector has a unique representation $h=\ell p$, $\ell\in\mathbb Z\setminus\{0\}$. For the congruence branch in (26.6), put
$$ m_p=\frac n{\gcd(n,Bp_1+Ap_2)}.$$
The allowed multiples of $p$ in the dual-lattice condition (26.5) are precisely $h=k m_p p$ with nonzero integer $k$; this uses the elementary exact equivalence $n\mid \ell(Bp_1+Ap_2)$ iff $m_p\mid\ell$. Their actual physical dual step is
$$\omega_p=\left(\frac{m_p p_1}{s n},\,\frac{m_p p_2}{t n}\right).$$
For the independent background branch use the same primitive-ray description with $n=1,m_p=1$ and step $(p_1/s,p_2/t)$. Define in either branch the normalized ray length parameter
$$\lambda_p=\max(D|\omega_{p,1}|,\,E|\omega_{p,2}|)>0.\tag{26.11}$$
A short reciprocal dual ray means $\lambda_p\ll1$, so many integer multiples can lie in its low-frequency band.

For fixed $J$, elementary rescaling and smooth compact support give
$$
 | \partial_{\xi_1}^{i}\partial_{\xi_2}^{j}
       \widehat{F_0\Psi}(\xi_1,\xi_2)|
 \ll_{i,j,J,W,M} \mathcal A D^i E^j
       (1+D|\xi_1|+E|\xi_2|)^{-J}.
\tag{26.12}$$
For $\widehat{F_0\mathcal D_{d,e}\Psi}$ the same bound has the extra factor $\varepsilon_{\rm sm}$. Indeed after scaling $d=D x,e=E y$ to a fixed compact positive rectangle, $F_0$ has size $D^{-1-\Re w}E^{-1+\Re w}$; its fixed scaled derivatives are uniformly bounded after factoring this size. On the smoothing margin, all fixed-order scaled derivatives of $\mathcal D_{d,e}\Psi=-M((d/Y)^M+(e/Y)^M)\Psi$ have size $O(\varepsilon_{\rm sm})$. Multiplying by powers of $d,e$ for Fourier differentiation contributes the indicated $D,E$ powers, and integration by parts in the scaled variables gives the decay. No bounds in this paragraph depend on actual L-values.

For the first term of (26.7) define
$$B_p(\tau)=\widehat{F_0\Psi}(\tau\omega_p),\qquad
 H_p(\tau)=-(B_p(\tau)+\tau B_p'(\tau)).$$
This is a Schwartz function in one variable. From (26.12) and $\lambda_p>0$, for any fixed integer $J>1$,
$$\|H_p^{(J)}\|_{L^1(\mathbb R)}
        \ll_{J,W,M}\mathcal A\lambda_p^{J-1}.$$
Indeed differentiated terms are linear combinations of $B_p^{(J)}$ and $\tau B_p^{(J+1)}$, each bounded pointwise by $\mathcal A\lambda_p^{J}$ times a rapidly decreasing function of $\lambda_p|\tau|$, and integration costs $\lambda_p^{-1}$. Since $\int H_p=0$ by (26.8), the one-dimensional Poisson formula on the *entire* ray gives
$$
\left|\sum_{k\in\mathbb Z}H_p(k)\right|
=\left|\sum_{\ell\ne0}\widehat H_p(\ell)\right|
 \ll_J \mathcal A\lambda_p^{J-1},
$$
by $J$ integrations by parts in its nonzero Fourier frequencies and summing $\sum_{\ell\ne0}|\ell|^{-J}$. The actual nonzero-ray sum excludes $k=0$; $H_p(0)=- B_p(0)=O(\mathcal A\varepsilon_{\rm sm})$ by (26.10). Finally the second term of (26.7) summed over nonzero multiples is bounded absolutely by
$$ O_W\left(\mathcal A\varepsilon_{\rm sm}
       \sum_{k\ne0}(1+\lambda_p|k|)^{-2}\right)
 \ll_W \mathcal A\varepsilon_{\rm sm}(1+\lambda_p^{-1}).$$
Combining gives the **entire ray** estimate
$$\boxed{
\left|\sum_{k\in\mathbb Z\setminus\{0\}}
             \widehat F(k\omega_p)\right|
 \ll_{J,W,M}\mathcal A
        \left[\lambda_p^{J-1}
                   +\varepsilon_{\rm sm}(1+\lambda_p^{-1})\right].
}\tag{26.13}$$
This is particularly strong for $\lambda_p\ll1$. A separate triangle bound would instead allow a factor $\lambda_p^{-1}$, even without a smoothing error. No sharp cutoff in the signed integer $k$ is taken in the dual sum; (26.13) uses cancellation over both halves of the entire ray. The origin is treated with the double zero, not silently removed from the Poisson formula.

## 5. Polynomially uniform dual deletion, including the centered background

Fix any small constant $\nu_0>0$. For the physical scales in §2 satisfying (26.3), delete from each branch of (26.6) every entire nonzero primitive ray with
$$0<\lambda_p\le N^{-\nu_0}.\tag{26.14}$$
This is a shift-independent selection, so if the resulting function of $w$ is later differentiated on a fixed disk it is not a shift-dependent sharp truncation.

The deletion is rigorous **in the full centered expression**, not just for a particular quotient slope, because (26.13) holds in the congruence branch for its allowed step $m_p$ and equally in the independent-grid branch for step 1. Their external factors are respectively $\mu(s)\mu(t)/(n s t)$ and $-\mu(s)\mu(t)/(\phi s t)$, both bounded in absolute value by 1. The zero modes in both branches have already been canceled exactly in §2.2.

We track a polynomial bound on all indices, sufficient to sum arbitrary smooth decay:
- $s,t,n\le N$, and $m_p\ge1$. Since $D,E\ge c_*>0$ on these physical blocks and $p$ has at least one nonzero integer coordinate, $\lambda_p\ge c_*N^{-2}$, hence $\lambda_p^{-1}\ll N^2$, including in the independent branch.
- For (26.14), each primitive direction coordinate obeys $|p_i|\ll N^2$ (in fact smaller by $N^{-\nu_0}$); hence at most $O(N^4)$ primitive directions need be counted per divisor pair. The total number of divisor pairs is $\tau(N)^2=N^{o(1)}$.
- With physical scales $D,E\le N^K$ and $X=N$, the actual $r,k$ each range over at most $N^{K+1}$ values; the unit condition only reduces this set. The factor $\mathcal A=(E/D)^{\Re w}$ is $O_W(N^{K\rho})$ uniformly in the disk.
- The smoothing margin gives $\varepsilon_{\rm sm}\le N^{-M\sigma_0}$. All derivatives were on fixed scaled supports, so their constants depend on the fixed $J,M,W$, never on the number of directions.

After normalization by $1/X$ and summing the absolute bounds (discarding that last $1/X$ factor if convenient), the removed short-ray contribution is at most
$$
 O_{W,J,M}\left(
 N^{\,2K+6+K\rho+o(1)}
  \big[ N^{-\nu_0(J-1)}+N^{-M\sigma_0+2}\big]\right). \tag{26.15}
$$
Given any desired fixed $B_0>0$, choose $J,M$ sufficiently large fixed to make both exponents at most $-B_0-1$ after the prefactor, and also choose the A21 Mellin shift parameter $<M$ to give the regularization error $O(N^{-B_0})$. These choices are possible because all of $\nu_0,\sigma_0,K,\epsilon$ are fixed. Hence the deletion (26.14) has genuinely arbitrary power-small total, uniformly on $|w|\le\rho$, without requiring a single Möbius sign estimate on the selected rays. This argument also works after fixed smooth physical selections in $D,E$ independent of the numerator lattice variables, with the same bound.

**Very long primitive rays.** The opposite region $\lambda_p\ge N^{\nu_0}$ is also power-small by rapid Fourier decay. From the directly scaled smooth estimates for $F$ (or (26.7) with a few surplus derivatives), $\sum_{k\ne0}|\widehat F(k\omega_p)|\ll_{J,W,M}\mathcal A \lambda_p^{-J}$ for $\lambda_p\ge1$. For a dyadic length $\lambda_p\asymp T$, $T\ge1$, the number of primitive $p$ for each divisor pair is $O(N^4 T^2)$ by the same coordinate bounds. Summing dyadically over $T\ge N^{\nu_0}$ yields $O(\mathcal A N^4 N^{-\nu_0(J-2)})$ for $J>2$, which is arbitrarily power-small after the same divisor and $r,k$ counts. There is no finite artificial cutoff on the dual multiples; their high-frequency tails follow from the full Poisson series.

We have therefore reduced these interior physical blocks to the **medium normalized primitive dual rays**
$$
 N^{-\nu_0}<\lambda_p<N^{\nu_0}, \tag{26.16}
$$
with arbitrary power precision and exact centered-zero cancellation. Since $N$ may be composite, the allowed ray steps $m_p$ and divisor scaling must both be retained in the length definition (26.11). Treating the unit mask as if numerator residue classes were all unrestricted would not prove this result for the actual modulus.

## 6. Meaning for exceptional quotient slopes and what is still hard

For a prime $q=N$ (and physical support with $d,e<q$), the lattice determinant is $q$ and the primitive dual relation is $k p_1+r p_2\equiv0\bmod q$, corresponding to the short rational representation of the quotient slope $d/e$ or $k/r$ in the numerator congruence. A genuine very short reciprocal slope gives a primitive allowed direction with
$$ \max(D|p_1|/q,E|p_2|/q)\le q^{-\nu_0};$$
the other directions which only occur at multiples of $q$ cannot be very short when physical numerator scales are bounded below. Such a slope can create many low dual multiples in a naive Poisson bound; the whole-ray radial derivative, supplemented by the second Mellin zero, removes their contribution rather than charging their number. For general even moduli the same mechanism works after the exact divisor-weighted lattice decomposition of §2.1, with no prime-modulus extrapolation.

This is an actual dual exceptional-direction cancellation and complements A25's primal common-gcd cancellation. However, for $\lambda_p$ of order one the ray bound (26.13) need not be small: a finite number of genuinely medium Fourier frequencies may survive, and their arithmetic correlation with $\mu(r)\mu(k)$ is uncontrolled here. In particular the localization (26.16) does not replace the necessary cancellation of the remaining centered shifted Möbius correlations. Nor does it address the inverse-parity exponential multiplier for the noncompact rational Mellin tests in A16. The extra Mellin zero preserves the desired Goldbach boundary, but the existence of a positive boundary test does not prove an actual positive prime representation.

We have kept the full numerator smooth sum at each fixed physical block; extended tails are handled by A21's arbitrary power error and exponential numerator cutoff bound. As in A25, deletions proved using this physical-scale/whole-ray partition cannot automatically be combined with sharp cutoffs in the numerator indices or in the dual multiples introduced elsewhere. Those cutoffs would introduce derivative terms or destroy whole-ray Poisson cancellation. Statements here concern precisely the centered Poisson contributions with the stated support/smoothing margin, and not an arbitrary reordering after removing only selected frequencies.

## 7. Reproducibility

The finite JS certificate checks the composite-modulus cyclic-span dual identity even with nonunit row entries, the exact allowed multiple step, both zero-frequency divisor coefficients, and the double radial operator's boundary value on monomial tests. It does not verify the Fourier estimates or the analytic Goldbach program in Lean. The actual reflected ratio asymptotic and the Goldbach conjecture remain unproved.
