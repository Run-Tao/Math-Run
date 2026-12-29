# A21: A finite joint arithmetic representation of the actual reflected ratios

**Post-GRH status.** A20 evaluated the compact-weight direct ratios and, for prime modulus, the complete direct two-term model. It did not estimate the actual reflected ratios needed by parity inversion. Here we give a different positive result: a rigorously regularized representation of the **actual reflected family** by a finite joint Möbius/congruence sum, with a polynomial cutoff just above modulus scale in its numerator indices and arbitrary power-small regularization error. The entire exact-equality part of that sum is negligible under the Mellin-zero selector; there is also a provably negligible small-lcm block. The remaining nonzero congruence correlation, with its centered subtraction, is not estimated here. Thus this is a concrete arithmetic reduction, not an asymptotic for reflected ratios or a proof of Goldbach. Dirichlet GRH is used. No Lean compilation or actual L-value numerical verification is claimed.

## 1. Definition and safe regularization

Retain $N$, $\phi=\varphi(N)$, $L=\log N$, $\sigma=1/2+1/L$, fixed $\rho=1/100$ and fixed $V\in C_c^\infty((0,1)^2)$ from A20. Put
$$ W(u,v)=-(u\partial_u+v\partial_v+1)V(u,v),\qquad |w|\le\rho.$$
Use actual characters modulo $N$, including imprimitive ones, omitting the principal $\chi_0$. At any $1\le X\le N$ define
$$
J_N^\vee(X,w)=\frac1{X\phi(2\pi i)^2}
\sum_{\chi\ne\chi_0}
\int_{(\sigma)}\int_{(\sigma)} X^{s+t}\widetilde W(s,t)
\frac{L(1-t+w,\chi)L(1-s-w,\bar\chi)}
     {L(s,\chi)L(t,\bar\chi)}\,ds\,dt .
\tag{21.1}$$
This is the actual full-line reflected average, not a reflected main-term kernel, and not yet the inverse-parity-multiplier-weighted quantity. The normalization is the same as A20.

A direct unsmoothed Dirichlet expansion is invalid: moving $s,t$ to the right for absolute convergence of the denominator reciprocals moves both reflected numerators to the left. Introducing independent finite smoothed numerator sums avoids this obstruction.

Fix $c=2\rho=1/50$ and an integer $M\ge2$. For $Y>1$ define
$$ \psi_{Y,M}(d)=\exp(-(d/Y)^M),\qquad
L_{Y,M}(u,\chi)=\sum_{d\ge1}\chi(d)d^{-u}\psi_{Y,M}(d).$$
This is an entire function of $u$ by absolute locally uniform convergence. Define $J_{N,Y,M}^\vee$ by (21.1) with the two numerator functions replaced by $L_{Y,M}$; the denominators stay actual L-functions.

Both the smoothed and unsmoothed integrals can be moved to $\Re s=\Re t=1+c$. Indeed the nonprincipal numerator L-functions are entire (including imprimitive ones), and their reciprocals in the denominator have no poles in $\Re\ge\sigma$ under GRH; imprimitive Euler factors add zeros only on $\Re s=0$. On each fixed-$N$ strip, the actual functions and ratios have polynomial vertical growth by the functional equation, periodic partial summation, and the reciprocal bounds of A19; the smoothed numerator functions have uniform-in-height absolute bounds depending on fixed $N,Y,M$. The compact smooth $\widetilde W$ decreases faster than arbitrary polynomial powers separately in both heights on these real strips. Consequently the contour shifts and Fubini operations are justified for each fixed $N,Y,M$. We next obtain an error uniform as $N$ grows by estimating exclusively on the moved right lines, where the denominator reciprocals are bounded independently of $N$ by $\zeta(1+c)$.

### 1.1 Uniform imprimitive growth on the numerator lines

Let nonprincipal $\chi\bmod N$ be induced by primitive $\chi^*$ modulo $r\mid N$. This primitive character is nonprincipal, because only $\chi_0$ is induced by the conductor-one character. For negative real $\alpha$ in any fixed bounded range uniformly separated from 0, the functional equation and absolute convergence of $L(1-\alpha-i\beta,\overline{\chi^*})$ give
$$ |L(\alpha+i\beta,\chi^*)|\ll_{\alpha\text{-range}}
 r^{1/2-\alpha}(1+|\beta|)^{1/2-\alpha}.$$
Stirling supplies the indicated gamma-ratio estimate also for bounded heights, where possible reciprocal gamma zeros cause no issue. For imprimitive $\chi$, let $P=\prod_{p\mid N,\ p\nmid r}p$, so $rP\mid N$. The additional finite Euler factors give
$$\prod_{\substack{p\mid N\\p\nmid r}}|1-\chi^*(p)p^{-\alpha-i\beta}|
 \le 2^{\omega(N)}P^{-\alpha}.$$
Since $2^{\omega(N)}=N^{o(1)}$, $r^{1/2-\alpha}P^{-\alpha}\le N^{1/2-\alpha}$, and hence
$$|L(\alpha+i\beta,\chi)|\ll
 N^{1/2-\alpha+o(1)}(1+|\beta|)^{1/2-\alpha}.\tag{21.2}$$
All constants are uniform over these characters and fixed real ranges. The $N^{o(1)}$ follows from the standard divisor bound, or by splitting prime divisors at a fixed large cutoff and letting that cutoff grow after the upper limit in $N$.

### 1.2 Mellin smoothing beyond the line of Dirichlet convergence

For $0<A<M$ fixed, Mellin inversion of the exponential power weight at a sufficiently large real $v_0$ gives
$$
L_{Y,M}(u,\chi)=\frac1{2\pi i}\int_{(v_0)}
      \frac{\Gamma(v/M)}{M}Y^v L(u+v,\chi)\,dv.
$$
For $u=1-t+w$ with $\Re t=1+c$, $\Re u=-c+\Re w\le-\rho<0$; choose $v_0$ so that $\Re(u+v_0)>1$ for every allowed $w$. Shift this contour to $\Re v=-A$. All numerator L-functions in question are entire, so the only pole crossed is the gamma pole at $v=0$, of residue 1 for $\Gamma(v/M)/M$; the next negative gamma pole is $-M<-A$. Thus precisely
$$L_{Y,M}(u,\chi)-L(u,\chi)
=\frac1{2\pi i}\int_{(-A)}\frac{\Gamma(v/M)}M
       Y^v L(u+v,\chi)\,dv.\tag{21.3}$$
Fixed-strip polynomial growth and the exponential gamma decay on these lines justify the shift; one can use the functional equation in the negative strip and standard analytic continuation of nonprincipal Dirichlet series in the bounded intermediate strip. The final error bound uses (21.2) at $\Re(u+v)=-c+\Re w-A$:
$$|L_{Y,M}(1-t+w,\chi)-L(1-t+w,\chi)|
 \ll_{A,M}Y^{-A}N^{1/2+c-\Re w+A+o(1)}
                     (1+|\Im t|)^C.\tag{21.4}$$
Here $C$ is fixed depending on $A,M,\rho$ only; gamma exponential decay absorbs the remaining integration height. For $L(1-t+w,\chi)$ itself the same bound without $Y^{-A}N^A$ follows from (21.2). Replacing $w$ by $-w$ and $t$ by $s$ gives the other numerator bound.

The two single smoothing-error products have conductor exponent $1+2c+A$, since the $\pm\Re w$ cancel, and the double error has exponent $1+2c+2A$. Dividing by the denominators and using $|X^{s+t}|/X=X^{1+2c}$, the rapid Mellin decay on these fixed right lines integrates a **fixed** polynomial in both heights, uniformly in $N$. Therefore
$$
|J_N^\vee(X,w)-J_{N,Y,M}^\vee(X,w)|
 \ll_{W,A,M} X^{1+2c}N^{1+2c+o(1)}
       \left((N/Y)^A+(N/Y)^{2A}\right).\tag{21.5}
$$
This bound does not need a near-line reciprocal mean-value theorem or an assumption that a double-log-height tail is small for arbitrary compact tests. The shift placed the estimate on fixed absolute-convergence denominator contours.

Choose any fixed $\epsilon>0$, $Y=N^{1+\epsilon}$, and fixed $A,M$ with $M>A$ and
$$A\epsilon>2+4c+B$$
for a desired fixed $B>0$. Since $X\le N$, (21.5) is $O(N^{-B})$ for all large $N$. In particular the entirely explicit choice $\epsilon=1/10,A=40,M=41$ yields $O_W(N^{-1})$ (indeed the first error exponent is $2+4c-4=-1.92$, plus $o(1)$). The use of a high power smoothing function rather than $e^{-d/Y}$ permits shifting past $-1$ without crossing multiple gamma poles and permits the numerator cutoff $N^{1+\epsilon}$, with $\epsilon$ as small as desired **fixed in advance**. We do not allow these smoothing parameters to grow silently with $N$.

## 2. Exact centered congruence expansion and effective finite length

On the moved lines $\Re s=\Re t=1+c>1$, expand the denominator reciprocals absolutely. The $d,e$ smoothed numerator series converge absolutely even with their reflected arguments. The joint product contains coefficients
$$
\mu(r)\mu(k)\,d^{-1-w}e^{-1+w}\psi_{Y,M}(d)\psi_{Y,M}(e)
 \chi(dr)\overline{\chi(ek)}(e/r)^s(d/k)^t .
$$
Multiplying by $X^{s+t}$ and Mellin inversion evaluates $W(r/(Xe),k/(Xd))$. The interchange on these lines is justified by absolute convergence of all four Dirichlet series with smoothing and the integrable $\widetilde W$. Character orthogonality, with the principal removed, gives the exact equality
$$\boxed{\begin{aligned}
J_{N,Y,M}^\vee(X,w)
={}&\frac1X
 \sum_{\substack{d,e,r,k\ge1\\(d e r k,N)=1}}
 \frac{\mu(r)\mu(k)\psi_{Y,M}(d)\psi_{Y,M}(e)}
 {d^{1+w}e^{1-w}}\,
 W\!\left(\frac{r}{Xe},\frac{k}{Xd}\right)
 \left(1_{dr\equiv ek\bmod N}-\frac1\phi\right).
\end{aligned}}\tag{21.6}
$$
For fixed $Y$ this series is absolutely convergent independently of the contour derivation: the weight forces $r<Xe$ and $k<Xd$, and the total number of $r,k$ pairs for each $d,e$ is at most $X^2de$; the factor $d^{-1}e^{-1}$ cancels this growth except for $X^2$, and the remaining $d,e$ sums have exponential cutoffs. All variables in the projector are units; other tuples give zero character coefficient.

**Finite replacement.** Let $D=\lceil Y(\log N)^2\rceil$. Removing all $d>D$ or $e>D$ causes a uniformly negligible absolute error:
$$
\ll_W X \sum_{\max(d,e)>D}
 d^{-\Re w}e^{\Re w}
 e^{-(d/Y)^M-(e/Y)^M}
 \ll_{\rho,M} X Y^2\exp[-\tfrac12(\log N)^{2M}].
\tag{21.7}
$$
For the last inequality split half the relevant large-variable exponential off and bound the two remaining sums by constant multiples of $Y^{1-\Re w}$ and $Y^{1+\Re w}$, respectively; $|\Re w|\le\rho<1$ ensures these uniform integral comparisons. The centered projector has absolute value at most 2. There is no further uncontrolled $r,k$ tail because $r<Xe\le XD$, $k<Xd\le XD$ exactly on the compact support.

Thus (21.5)–(21.7) give an actual finite representation to arbitrary prescribed power precision. At $X=N$ and the example $\epsilon=1/10$, $d,e\le N^{1.1+o(1)}$, $r,k\le N^{2.1+o(1)}$, and the congruence indices $dr,ek\le N^{3.2+o(1)}$. This is far beyond the short diagonal-only arithmetic scale, but is polynomial, not an uncontrolled formal infinite series.

### 2.1 Why the subtraction must remain centered

The $-1/\phi$ term in (21.6) removes the principal character of the **smoothed** family. It must be kept even when forming finite blocks, and cannot simply be dropped as a small fraction of the family.

For clarity, if the numerator smoothing is applied to the principal itself, it has the precise extra pole term
$$
L_{Y,M}(u,\chi_0)
 =\zeta_N(u)+\frac{\phi}{N}
       \frac{\Gamma((1-u)/M)}{M}Y^{1-u}
 +\frac1{2\pi i}\int_{(-A)}
       \frac{\Gamma(v/M)}M Y^v\zeta_N(u+v)\,dv .
\tag{21.8}
$$
This follows by the same Mellin shift, now also crossing the zeta pole at $v=1-u$ with residue $\phi/N$ (the initial line is to its right). At our negative numerator real parts, the extra term grows with $Y$. Thus the smoothed principal series does **not** converge to the unsmoothed principal there merely by taking $Y\to\infty$. Formula (21.6) uses removal of that smoothed contribution exactly, before the limit or finite regularization error. The independently signed congruence sum and the independent subtraction can be much larger than their centered difference. No negligibility claim for the full principal background is made.

## 3. The entire true-equality part is small

Write the arithmetic indicator in (21.6) as the sum of the true equalities $dr=ek$ and the nonzero congruences $dr-ek\in N\mathbb Z\setminus\{0\}$. In this section consider just the **positive indicator for true equality**, leaving the $-1/\phi$ background for §4 and the remaining block. The Mellin-zero selector gives a genuine uniform power saving on all true equalities even though $d,e$ range to the long smoothing scale.

Let $g=\gcd(d,e)$, $d=g a,e=g b$, $(a,b)=1$. The equality is equivalent to $r=b\ell,k=a\ell$ for a positive integer $\ell$. Then
$$W(r/(Xe),k/(Xd))=W(\ell/(Xg),\ell/(Xg))=h(\ell/(Xg)),\quad h(u)=W(u,u),$$
and $\int h=0$ from A20. If either $a$ or $b$ is not squarefree the corresponding product $\mu(b\ell)\mu(a\ell)$ vanishes identically. Otherwise
$$\mu(b\ell)\mu(a\ell)=\mu(ab)\mu(\ell)^2 1_{(\ell,ab)=1}$$
since $(a,b)=1$. The unit condition in (21.6) requires $(gab\ell,N)=1$. Thus for each eligible fixed triple $(g,a,b)$ the inner equality sum is, up to a sign,
$$\sum_{\substack{\ell\ge1\\(\ell,Nab)=1}}\mu(\ell)^2 h(\ell/(Xg)).$$
The uniform coprime squarefree count (A19 (19.6), applied with modulus $Nab$) is
$\sum_{\ell\le z,(\ell,Nab)=1}\mu(\ell)^2=C_{Nab}z+O(\tau(Nab)\sqrt z)$, where $C_{Nab}$ is its exact Euler-product density. Partial summation against the fixed smooth compact $h$ eliminates the main term by $\int h=0$, giving
$$O_W(\tau(Nab)\sqrt{Xg}).$$
This bound is uniform in all $a,b,g,N$; it uses no unknown sign correlation of two Möbius functions.

The absolute weighted contribution of the true equalities after division by $X$ is therefore
$$
\ll_W X^{-1/2}\tau(N)
 \sum_{g\ge1}\frac1{g^{3/2}}
 \sum_{a,b\ge1}\frac{\tau(a)\tau(b)}{a^{1+\Re w}b^{1-\Re w}}
       \psi_{Y,M}(ga)\psi_{Y,M}(gb).
$$
Here $g^{-2}$ in the original numerator coefficient and $g^{1/2}$ in the count error yield the summable $g^{-3/2}$ factor. We have removed coprimality and squarefree restrictions to upper bound. For any small fixed $\eta>0$, $\tau(a)\ll_\eta a^\eta$ and similarly for $b$. For $U=Y/g\ge1$, the product of the two smooth sums is $O_{\eta,M}(U^{|\Re w|+4\eta})$, by integral comparison (with harmless extra $\eta$ power near a zero exponent). For $g>Y$, the exponential factors give an even smaller convergent tail. The $g$ sum is bounded by $O(Y^{\rho+4\eta})$. As $\eta$ is arbitrary,
$$ \boxed{\text{true-equality contribution}=O_W\!\left(X^{-1/2}\tau(N)Y^{\rho+o(1)}\right).}\tag{21.9}$$
This applies to the full smoothed equality sum or its truncation with $d,e\le D$; the proof also applies to any subset specified by $d,e$ alone, by triangle bounds on the individual canceled inner sums. At $X=N$, $\epsilon=1/10$, the exponent is $-1/2+0.011+o(1)=-0.489+o(1)$, safely $O(N^{-0.45})$. For a general fixed $\epsilon$ this tends to zero whenever $\rho(1+\epsilon)<1/2$; more generally at $X\ge N^\kappa$ require $\rho(1+\epsilon)<\kappa/2$. The cutoff parameters in §1 can certainly satisfy this at the critical scale.

This is a cancellation result for **all exact equalities**, not a heuristic assertion that the residual congruences are random.

## 4. A provably negligible centered small-lcm block

The nonzero congruence condition places a sharper lower threshold on numerator **least common multiple**. Take fixed $0<h_0<1$ with $|u-v|\le h_0$ on the support of $W$ (possible because it is compact in $(0,1)^2$). With $g,a,b$ as above, the unit restriction implies $(g,N)=1$. Hence
$$ dr-ek\equiv0\bmod N
 \ \Longleftrightarrow\ ar-bk\equiv0\bmod N.$$
If the congruence is nonzero, $|dr-ek|=g|ar-bk|\ge gN$. But the arithmetic arguments of $W$ give $|dr-ek|\le Xde\,h_0$. Consequently nonzero congruences are impossible if
$$ \operatorname{lcm}(d,e)=de/g< D_0:=N/(h_0 X).\tag{21.10}$$

The complete centered contribution of this block also has a small background subtraction, not merely a small true-equality part. For fixed $d,e$ with unit conditions, the independent Möbius sum in the background is
$$
S_\mu(d,e)=\sum_{(rk,N)=1}\mu(r)\mu(k)\,
       W(r/(Xe),k/(Xd)).
$$
Its double Mellin expansion on lines 2 features the factors $1/\zeta_N(s)$ and $1/\zeta_N(t)$ because these are the reciprocal Dirichlet series restricted to units. Under RH move both to $\theta=3/4$ without poles; fixed-distance reciprocal growth, finite Euler factors $N^{o(1)}$ as in A20 §1.2, and rapid Mellin decay yield
$$|S_\mu(d,e)|\ll_W (Xe)^\theta(Xd)^\theta N^{o(1)}.$$
This estimate concerns the **independent** background only, not the projected congruence itself. Its normalized contribution over $\operatorname{lcm}(d,e)<D_0$ is bounded by
$$X^{2\theta-1}N^{-1+o(1)}
  \sum_{\operatorname{lcm}(d,e)<D_0}
          d^{\theta-1-\Re w}e^{\theta-1+\Re w}.$$
Discarding the exponential weights increases the bound. Since $d=g a,e=g b$, $\operatorname{lcm}(d,e)=gab$, the inner sum with $ab\le D_0/g$ is $O((D_0/g)^{\theta+\rho+o(1)})$ by the divisor bound; the factor $g^{2\theta-2}$ leaves a convergent sum in $g$ since $\theta-2-\rho<-1$. Hence this whole background is
$$\ll_W X^{1/2}N^{-1+o(1)}D_0^{3/4+\rho}
 \ll_W N^{-0.24+o(1)}X^{-0.26},\tag{21.11}$$
using $\rho=.01$ and fixed $h_0$. Combine (21.9), (21.10), (21.11): the entire centered small-lcm block of (21.6) is negligible in the critical-scale regime, and also in the subcritical polynomial regimes satisfying the equality-error condition of §3. This establishes a genuine lower scale for the remaining nonzero correlation. At $X=N$ a narrower fixed support in $|u-v|$ can move the first possible nonzero block to an arbitrarily large *fixed* lcm threshold, but it does not produce an $N$-growing threshold without new uniform test estimates.

## 5. Remaining exact arithmetic structure and relation to known Möbius estimates

For example choose the explicit parameters in §1, $X=N$, truncate $d,e\le D$ and $r<Xe,k<Xd$ as in §2. Now discard the true-equality indicator and the entire small-lcm centered region. By (21.5), (21.7), (21.9), (21.11) the resulting expression differs from the actual reflected ratio integral (21.1) by $O_W(N^{-1/5})$, uniformly on $|w|\le\rho$. The remaining finite sum is (21.6) restricted to $\operatorname{lcm}(d,e)\ge D_0$, with projector
$$ 1_{dr-ek\in N\mathbb Z\setminus\{0\}}-\frac1\phi. \tag{21.12}$$
In particular its subtraction is still centered on **all tuples in the retained block**; one must not independently drop this term or remove the subtraction on equality tuples while claiming the same formula. If desired, the subtraction can be represented explicitly by the smoothed principal term (21.8), but this does not prove cancellation of the remainder.

For each nonzero congruence fix $g,a,b$ as before; then $ar-bk=jN$ with $j\ne0$. A single integer solution $(r_0,k_0)$ parametrizes all solutions as
$$r=r_0+b\ell,\quad k=k_0+a\ell.$$
The Möbius product in the remaining sum becomes $\mu(r_0+b\ell)\mu(k_0+a\ell)$. Its two linear forms have nonzero determinant $b k_0-a r_0=-jN$. The arithmetic window restricts $\ell$ to intervals of scale $Xg$ because $r/(Xgb)$ and $k/(Xga)$ have fixed compact supports. The nonzero $j$ can range up to $h_0 Xgab/N$; the coefficients $a,b$ and determinants may grow polynomially with the modulus, and there are varying unit restrictions.

This is a real, quantitative remaining arithmetic target, not merely a formal expansion of the ratios hypothesis. Known results such as Tao's [logarithmically averaged two-point Chowla/Elliott theorem](https://arxiv.org/abs/1509.05422) for fixed linear forms and Matomäki–Radziwiłł–Tao's [averaged Chowla theorem](https://arxiv.org/abs/1503.05121) do not directly give the needed uniform centered estimate. Their logarithmic averaging or contiguous-shift averaging does not match this ordinary smooth window for individual moduli $N$ with growing and sparsely constrained determinants $jN$. Even a small pointwise relative bound on each block would require a quantified summation argument over the long $d,e,j$ ranges. We do not assert that existing theorems prove cancellation at (21.12), nor that all possible modern correlation results have been exhausted.

This representation refines the A17–20 narrative: actual reflected numerators can be retained jointly while smoothing, the resulting arithmetic can be made finite at polynomial length with controlled error, the exact-equality block is removed by a Mellin zero, and the first potentially nonzero part is isolated by lcm. The hard step has moved to cancellation of the genuinely nonzero centered Möbius congruences, not the analytic existence of a reflected coefficient expansion.

## 6. Brief parallel observation on scaled imaginary direct shifts

For the direct additive correlation $T_N(X,w)$ of A20, a squarefree $n>1$ has at $w=i\tau/L$ the exact factorization
$$ a_{i\tau/L}(n)=(-2i)^{\omega(n)}e^{-i\tau\log n/(2L)}
          \prod_{p\mid n}\sin(\tau\log p/(2L)).$$
For a nonsquarefree integer, each prime-power factor adds the corresponding analytic exponential $p^{-w(k-1)}$ to $p^{-w}-1$, so the zero order at $w=0$ is always $\omega(n)$. A term with a marking that forces at least two distinct primes in either argument of $T_N$ has order at least three in $w$ (both arguments exceed 1 on the compact central windows). Hence its second derivative vanishes. Marked-factor cancellation of such terms cannot by itself prove the Goldbach derivative; a quantitative estimate of the genuinely signed low-order coefficient or of an analytic germ controlling it is still necessary. This is an exact analytic restriction, not a new prime-correlation theorem.

## 7. Reproducibility and scope

The accompanying JS tests exact gcd/equality parametrization, Möbius squarefree factorization, the lower bound on nonzero congruence size, the linear-pair determinant relation, and rational exponent checks for the explicit cutoff example. They support algebraic portions only. The contour arguments and asymptotic error estimates are the written proof; they were not run through Lean. The actual weighted reflected asymptotic, its inverse-parity amplified error, and Goldbach all remain unproved.
