# A27: Whole dual determinant-equality cancellation by a Mellin–Euler aggregation

**Post-GRH status.** A26 used a double Mellin zero to remove very short and very long primitive dual rays. Here we remove another genuine part of the remaining arithmetic: **all true dual determinant equalities**, including medium normalized rays, without a reduced-slope cutoff. An exact arithmetic simplification makes their divisor sum collapse, the separated windows imply a zero of the aggregated ray Mellin transform at 1, and the full sum over the reduced slopes and common factor has an explicit Euler product. This yields a power-saving bound on the entire equality family. We also estimate the corresponding independent-grid equality rays in the centered background. Nonzero dual determinants remain. The result is for the actual compact reflected ratio arithmetic representation and does not establish the inverse-parity amplified ratios estimate or Goldbach. Dirichlet GRH is used. All identities and estimates are written proofs; no Lean certification of these or the parent results is claimed.

## 1. Setup, full ray selection, and equality of physical directions

Retain the double-zero separated detector of A26 (26.1). Write $\mathcal R=u\partial_u+v\partial_v$,
$$
V_0=(1-u-v)^2 f(u)g(v),\qquad
V=-\tfrac12\mathcal RV_0,\qquad W=-(\mathcal R+1)V .
$$
Here $f,g$ are fixed compact smooth separated complementary windows inside $(0,1)$ (as A24/A26), so $\inf|u-v|>0$ on the union of the supports and $W(u,1-u)=f(u)g(1-u)>0$ on a nonempty portion of the line. Their Mellin transforms give $\widetilde V(-w,w)=\widetilde W(-w,w)=0$ on the fixed complex disk $|w|\le\rho=1/100$. We write $\phi=\varphi(N)$, $X=N$ for the critical scale, and occasionally display bounds with $1\le X\le N$ to make the normalization explicit.

Use the full smooth numerator regularization of A21, $\psi(d)=\exp(-(d/Y)^M)$ with $Y=N^{1+\epsilon}$, fixed $\epsilon>0$ and high fixed integer $M$ as needed. Its arbitrary power-small regularization error and exponentially small finite-numerator tail are already established. In this theorem we retain the full smooth sums; no hard cutoff in $\ell,a,b$, physical scales, or ray multiples will be used.

For each positive unit pair $r,k$ modulo $N$, write
$$r=a\ell,\quad k=b\ell,\quad (a,b)=1,\quad (ab\ell,N)=1.$$
Use the divisor expansion and two-dimensional Poisson formula (26.6) from A26. For $s,t\mid\operatorname{rad}(N)$ put $g_0=(s,t)$, $n=N/g_0$, $A=(s/g_0)r$, $B=(t/g_0)k$. A primitive dual direction of the congruence branch has equality determinant when $B p_1+A p_2=0$ exactly, not just modulo $n$. Because $r,k$ are units and $a,b$ coprime, the two integers $(s/g_0)a$ and $(t/g_0)b$ are coprime (each factor from $s,t$ divides $N$ and is coprime to $a,b$). Thus the unique primitive direction up to sign of true dual equality is
$$p=\left((s/g_0)a,\,-(t/g_0)b\right).$$
Its allowed multiple step $m_p=n/\gcd(n,0)$ is 1, and its physical Fourier step is the particularly simple
$$ \left(\frac{p_1}{s n},\frac{p_2}{t n}\right)
       =\left(\frac aN,-\frac bN\right). \tag{27.1}$$
In particular it is the **same** ray for every divisor pair $s,t$. By the exact local product already checked in A26 §2.2, summing the congruence branch prefactors for this ray gives
$$ \sum_{s,t\mid N}\frac{\mu(s)\mu(t)}{st\,n}
                  =\frac{\phi}{N^2}. \tag{27.2}$$
This is a different use of that density from the centered zero-mode cancellation: here we sum actual nonzero Fourier multiples of an equality ray.

The independent-grid branch in (26.6) retains all integer dual directions. Relative to the same equality direction $p$ the physical step there is $(p_1/s,p_2/t)=(a/g_0,-b/g_0)$ and its coefficient is $-\mu(s)\mu(t)/(st\phi)$. We first treat the congruence equality branch alone and subsequently the corresponding independent-grid rays; the rest of the centered subtraction always remains in the expression.

## 2. Unsmooth equality ray as a single radial function

For fixed $r=a\ell,k=b\ell$, denote the two-dimensional numerator Fourier weight by $F=F_W\Psi$, as in A26:
$$F_W(d,e)=d^{-1-w}e^{-1+w}W(r/(Xe),k/(Xd)),\qquad
 \Psi(d,e)=\psi(d)\psi(e).$$
Temporarily remove $\Psi$. Define the one-dimensional function
$$ B_w(z)=\int_{u,v>0} V(u,v)u^{-1-w}v^{-1+w}
                e^{-2\pi i z(1/v-1/u)}\,du\,dv.$$
The map $(u,v)\mapsto1/v-1/u$ is a smooth submersion on the compact support, and its value is bounded away from 0 by separation. Pushing the indicated smooth compact density forward gives a smooth compact function supported away from 0. For example, fix $v$ and change $u\mapsto1/v-1/u$, with derivative $u^{-2}$ bounded above and below on support, then integrate over $v$; its extension by zero is smooth because the original density is compact interior. Thus $B_w$ is Schwartz on the real line, uniformly in $|w|\le\rho$, and
$$ B_w(0)=\widetilde V(-w,w)=0,\qquad
 \int_\mathbb R B_w(z)\,dz=0. \tag{27.3}$$
The last equality is ordinary Fourier inversion at zero of the pushforward density, which vanishes near zero; it is not an unproved oscillatory cancellation.

Define
$$ H_w(z)=-\frac d{dz}[z B_w(z)],\qquad
 S_w(\lambda)=\sum_{j\in\mathbb Z\setminus\{0\}}H_w(j\lambda),\quad\lambda>0.$$
The formula $H_w$ comes from the radial Fourier derivative of A26; it can be checked directly in the $u,v$ variables. The density $u^{-1-w}v^{-1+w}$ is homogeneous of degree $-2$, and $\mathcal R(1/v-1/u)=-(1/v-1/u)$. Integrating $W=-(\mathcal R+1)V$ by parts therefore gives exactly $H_w(z)$.

For the congruence equality direction (27.1), the change $d=k/(X v)$, $e=r/(X u)$ yields
$$
 \widehat{F_W}(j a/N,-j b/N)
   =(a/b)^w H_w\!\left(j\frac{ab\ell}{XN}\right).
\tag{27.4}$$
In fact the Jacobian together with the powers is $(r/k)^w u^{-1-w}v^{-1+w}$, and the Fourier phase is $j ab\ell(1/v-1/u)/(XN)$. For the independent-grid equality direction replace $N$ in (27.4) by $g_0$.

### 2.1 Rapid ends and a special Mellin zero of the whole-ray sum

The function $H_w$ is Schwartz, $H_w(0)=-B_w(0)=0$, and $\int_\mathbb R H_w=0$ from its derivative form. At large $\lambda$, the defining sum for $S_w$ decays faster than any power, as do all its $\lambda$ derivatives after allowing the corresponding factors of $j$. At small $\lambda$, Poisson summation on the **entire** signed ray gives
$$S_w(\lambda)=\lambda^{-1}\sum_{k\in\mathbb Z\setminus\{0\}}
                       \widehat H_w(k/\lambda).$$
The omitted original zero term vanishes by $H_w(0)=0$, and the dual zero term vanishes by $\int H_w=0$. Since $\widehat H_w$ is Schwartz, this expression and all its logarithmic derivatives decay faster than any power of $\lambda$ as $\lambda\downarrow0$. Uniformity follows from the fixed smooth compact pushforward and bounded shift disk. Thus $S_w$ is rapidly decreasing at both ends, with all fixed logarithmic derivatives, and its Mellin transform $\widetilde S_w(s)$ is entire and rapidly decreasing on every fixed real strip, uniformly in $w$.

In the absolutely convergent region $\Re s>1$, interchange the $j$ sum and integral to obtain
$$
\widetilde S_w(s)
 =\zeta(s)\int_0^\infty [H_w(z)+H_w(-z)]z^{s-1}dz
 =(s-1)\zeta(s)\int_0^\infty[B_w(z)+B_w(-z)]z^{s-1}dz.
\tag{27.5}$$
The last equality is integration by parts of the derivative identity on both half-lines, whose endpoints vanish in this region. The last Mellin integral is analytic near $s=1$ by Schwartz decay and regularity at zero. Continue to $s=1$ using the simple unit residue of $\zeta$ and (27.3):
$$\boxed{\widetilde S_w(1)=\int_\mathbb R B_w(z)\,dz=0.}\tag{27.6}$$
It is the **separation** that provides this second whole-ray Mellin cancellation. The double zero at $s+t=0$ was separately needed to ensure rapid small-$\lambda$ behavior of the original nonzero ray sum. These are distinct conditions.

## 3. Uniform removal of numerator smoothing on equality rays

The actual ray in (27.4) uses $F=F_W\Psi$. Let $q_0=N$ for the congruence equality ray and $q_0=g_0$ for the independent-grid equality ray. In both cases the natural positive scaled ray argument is
$$ \lambda=\frac{n_0}{X q_0},\qquad n_0=ab\ell,\qquad
1\le q_0\le N,\quad X\le N.$$
On the $u,v$ support the physical numerators in the exact integral after the above change of variables are
$$ d=\frac{b\ell}{Xv}=\frac{q_0\lambda}{a v},\qquad
 e=\frac{a\ell}{Xu}=\frac{q_0\lambda}{b u}. $$
They are both at most $C N\lambda$, since $a,b\ge1$, and have smoothly scaled derivatives in $u,v$ with the same size control. This estimate holds uniformly for every reduced slope, including arbitrarily large ones; it does not require a physical cutoff $d,e<N$.

For $\lambda\le N^{\epsilon/2}$, $\Psi(u,v)-1$ and all its fixed scaled $u,v$ derivatives are $O_{J,M}(N^{-M\epsilon/2})$ (with fixed support constants), since the physical arguments above scale at most $C N^{1+\epsilon/2}$ compared to $Y=N^{1+\epsilon}$. Uniform nonstationary phase on the phase $1/v-1/u$ gives the difference between the actual and unsmoothed $j$th Fourier term bounded by
$$ \ll_{J,M,W} (a/b)^{\Re w}
          N^{-M\epsilon/2}(1+|j|\lambda)^{-J}.$$
Summing nonzero $j$, the absolute ray difference is
$$ \ll_{W,M} (a/b)^{\Re w}
          N^{-M\epsilon/2}(1+\lambda^{-1}).\tag{27.7}$$
Here $\lambda\ge 1/(X q_0)\ge N^{-2}$, so this bound can be summed with polynomial losses.

For $\lambda>N^{\epsilon/2}$, all fixed $u,v$ derivatives of the *full* smoothing factors are uniformly bounded: for $d/Y$ or $e/Y$ large, the derivative is a fixed polynomial in $(d/Y)^M,(e/Y)^M$ times the decaying exponential, and $u,v$ lie in a fixed compact positive rectangle. Thus nonstationary phase applies uniformly even near and above the smoothing boundary. Both the smoothed and unsmoothed ray sums are
$$ \ll_{J,W,M}(a/b)^{\Re w}\lambda^{-J}\qquad(\lambda>N^{\epsilon/2}).\tag{27.8}$$
In particular, we do not remove the smoothing by an estimate that is valid only if the physical arguments stay below $Y$.

The number of triples $(a,b,\ell)$ of product $n_0$ is at most $\tau_3(n_0)=n_0^{o(1)}$, and $(a/b)^{\Re w}\le n_0^\rho$. For $\lambda\le N^{\epsilon/2}$ their product is at most $N^{2+\epsilon/2}$; summing (27.7) over this polynomial range incurs only a fixed power of $N$, overcome by choosing a sufficiently large fixed $M$. For larger $\lambda$, letting $T=Xq_0\le N^2$ and $\eta>0$ arbitrary fixed, the aggregate of (27.8) is
$$ \ll T^J \sum_{n_0>T N^{\epsilon/2}} n_0^{\rho+\eta-J}
 \ll T^{1+\rho+\eta}\, N^{-(\epsilon/2)(J-1-\rho-\eta)}.$$
Take $J$ sufficiently large fixed. Thus for every prescribed $B_0>0$ and fixed $\epsilon>0$ the full equality-ray smoothing error is $O(N^{-B_0})$ after these choices, even before the normalizing factors in §1. The proof also permits harmless polynomially many summation factors (e.g. the divisor pairs in the background) by increasing the slack. There is **no** sharp $\ell$ or physical cutoff: the smoothed entire ray sums may be replaced by the unsmoothed absolutely summable entire ray functions in the equality subprogram. This is what allows the Mellin aggregation in the next section.

## 4. Joint Euler product for all reduced slopes and common factors

The arithmetic weight in the full equality-ray contribution is
$$\mu(a\ell)\mu(b\ell)(a/b)^w,\qquad (a,b)=1,\quad(ab\ell,N)=1.$$
It vanishes unless $a,b,\ell$ are individually squarefree and pairwise coprime; in the nonvanishing case it is $\mu(a)\mu(b)(a/b)^w$ since $\mu(\ell)^2=1$. Therefore its Dirichlet series in the product $n_0=ab\ell$ is particularly simple:
$$\begin{aligned}
 \mathcal A_N(s,w)
 &=\sum_{\substack{a,b,\ell\ge1\\(a,b)=1,\ (ab\ell,N)=1}}
         \mu(a\ell)\mu(b\ell)(a/b)^w (ab\ell)^{-s}\\
 &=\prod_{p\nmid N}(1+p^{-s}-p^{w-s}-p^{-w-s})\\
 &=\frac{\zeta_N(s)}{\zeta_N(s-w)\zeta_N(s+w)}E_N(s,w).
\end{aligned}\tag{27.9}$$
The initial absolute convergence holds for $\Re s>1+\rho$. The local possibilities for a prime not dividing $N$ are none, include it in $\ell$ with weight $+1$, include it in $a$ with weight $-p^w$, or include it in $b$ with weight $-p^{-w}$; no other nonzero combination is allowed. The final Euler factor $E_N$ is exactly the one already encountered in A20:
$$
E_N(s,w)=\prod_{p\nmid N}
\left(1+\frac{(p^w+p^{-w}-2)p^{-2s}}
 {(1-p^{-s+w})(1-p^{-s-w})}\right).
$$
Multiplication verifies this factor locally. On $\Re s\ge3/4$ the correction is $O_\rho(p^{-2\Re s+\rho})$, in particular also $O_\rho(p^{-2\Re s+2\rho})$, so the product is absolutely bounded uniformly in $N,w,\Im s$. The reciprocal zeta functions on that strip remain a fixed distance to the right of the critical line since $|w|\le\rho$, and their omitted finite Euler factors are $N^{o(1)}$ uniformly as in A20 §1.2. The numerator zeta function has only the possible pole at $s=1$ in this strip, with at most polynomial vertical growth. Across $w=0$ a reciprocal zeta pole becomes a zero, not a pole of the displayed expression. These facts give meromorphic continuation and uniform polynomial vertical bounds needed for the following shift under RH.

Let
$$
\mathcal S_N(T,w)=\sum_{\substack{a,b,\ell\ge1\\(a,b)=1,\ (ab\ell,N)=1}}
 \mu(a\ell)\mu(b\ell)(a/b)^w S_w(ab\ell/T),\qquad T\ge1.$$
This full sum is absolutely convergent: the number of triples of any product is $\le\tau_3(n_0)$, the shift weight is $\le n_0^\rho$, and $S_w$ decays faster than every power at large argument. For fixed $w$ and uniformly on the shift disk, Mellin inversion gives
$$
\mathcal S_N(T,w)=\frac1{2\pi i}\int_{(2)}
 T^s\,\widetilde S_w(s)\,\mathcal A_N(s,w)\,ds .
$$
Move to $\Re s=3/4$. The only possible pole crossed is the simple numerator zeta pole $s=1$, and it is canceled by the **ray Mellin zero** $\widetilde S_w(1)=0$ proved in (27.6). The remaining vertical integral is absolutely bounded using the uniform fixed-line Euler factor control and rapid Mellin transform. Hence
$$\boxed{\mathcal S_N(T,w)\ll T^{3/4}N^{o(1)},\qquad T\ge1,\ |w|\le\rho.}\tag{27.10}$$
The additive angle determinant here has vanished exactly; the proof never assumes sign cancellation for a nonzero determinant. Crucially this is a **joint Euler aggregation over all reduced slopes**, not the per-slope squarefree discrepancy followed by an unjustified long sum.

For comparison, if one fixed $(a,b)$ and used only the coprime squarefree count of A19 over $\ell$, the canceled integral in (27.6) would give $O(\tau(Nab)\sqrt{T/(ab)})$ for that inner sum; summing it with absolute values over long slope ranges loses power. The product (27.9) avoids this loss by retaining the signed $\mu(a)\mu(b)$ weights before Mellin evaluation.

## 5. Actual equality contribution, both branches and all slopes

For the congruence term of (26.6), choose its true determinant-equality ray for every $(s,t,r,k)$ as defined in §1. Keep the complete signed rays, including only nonzero Fourier multiples as in A26. Their physical step (27.1) is divisor-independent. Thus (27.2), the normalization $1/X$ of A21, and smoothing replacement (27.7)–(27.8) give
$$
J^\vee_{\mathrm{dual\,eq},\,\mathrm{cong}}(X,w)
 =\frac{\phi}{X N^2}\mathcal S_N(XN,w)+O(N^{-B_0})
$$
for any fixed prescribed $B_0>0$ by taking the fixed smoothing power and derivative order large enough. Apply (27.10):
$$\boxed{
 |J^\vee_{\mathrm{dual\,eq},\,\mathrm{cong}}(X,w)|
 \ll (XN)^{-1/4}N^{o(1)}.
}\tag{27.11}$$
In particular at $X=N$ this is $N^{-1/2+o(1)}$ for the complete sum over **all** reduced slopes and common factors, with no cutoff of the form $a,b\le N^{1-\delta}$. The power-small regularization remainder is absorbed by choosing $B_0$ large.

### 5.1 Independent-grid equality contribution, if also removed

The independent-grid subtraction in (26.6) must not be mistaken for the congruence equality branch. Relative to its own unit divisors $s,t$, there is nevertheless the corresponding primitive equality direction $p=((s/g_0)a,-(t/g_0)b)$, with step $(a/g_0,-b/g_0)$ rather than $(a/N,-b/N)$. Its normalized ray argument is $ab\ell/(X g_0)$. The smoothing error analysis of §3 was uniform in $q_0\le N$ and applies here with $q_0=g_0$. The same Euler product evaluation yields
$$
J^\vee_{\mathrm{dual\,eq},\,\mathrm{background}}(X,w)
 =-\frac1{X\phi}\sum_{s,t\mid N}
          \frac{\mu(s)\mu(t)}{st}\mathcal S_N(X g_0,w)
             +O(N^{-B_0}).
$$
This removes only the corresponding equality rays of the independent grid, not its remaining nonzero directions. Since
$$
\sum_{s,t\mid N}\frac{|\mu(s)\mu(t)|(s,t)^{3/4}}{st}
 =\prod_{p\mid N}(1+2/p+p^{-5/4})=N^{o(1)},
$$
equation (27.10) gives
$$\boxed{
 |J^\vee_{\mathrm{dual\,eq},\,\mathrm{background}}(X,w)|
 \ll X^{-1/4}N^{-1+o(1)}.
}\tag{27.12}$$
The divisor-product subpower bound follows, for example, by splitting the prime divisors at an arbitrary fixed large cutoff as in A20. The smoothing replacement can be summed over these divisor pairs, whose number is $N^{o(1)}$, by taking the arbitrary power error with extra slack.

At $X=N$ this is $N^{-5/4+o(1)}$. Thus both explicitly identified dual equality branches can be removed rigorously from the full centered decomposition. It is also legitimate to retain the entire independent background and remove only the congruence equality term (27.11). Whichever convention is chosen must be stated, since the remaining principal-background rays are not shown negligible. In all cases the zero-frequency density cancellation proved separately in A26 §2.2 is untouched.

## 6. Limits and relation to prior deletion regions

We removed a genuine medium-ray subfamily by a different mechanism than the short/long normalized-length deletion of A26. A26's estimates hold on whole primitive rays in physical smoothing-margin blocks. Here the **entire dual equality subprogram** is summed across its radial variables, without a physical cutoff; the equality geometry itself gives the uniform control of smoothing through the parameter $\lambda$ (including its large-argument tail). Artificially restricting $\ell$ or the physical numerator scales would generally destroy the joint Mellin transform (27.5)–(27.10). Thus one should not simply apply the same proof to equality pieces left after an arbitrary sharp removal elsewhere; the whole equality contribution is the small analytic function estimated above. It may be removed first in the original full regularized expression. Where A26 deletes other rays, its absolute per-ray bounds permit excluding equality rays from that deletion to avoid double-counting.

Separation is used twice in the wider program: A24 uses it to keep the **primal** nonzero shifts macroscopically comparable; here it makes the dual equality phase density vanish at zero, which eliminates the sole simple pole of the joint Euler product. For intersecting windows one cannot assume (27.6), and an extra main term could remain. The Mellin zero along $s+t=0$ is also essential to the rapid small-$\lambda$ ray sums, while the original zero along $s+t=1$ and positive Goldbach boundary survive.

Actual nonzero dual determinants $B p_1+A p_2\ne0$ still appear in medium normalized ray ranges of A26. Their Möbius coefficients no longer have the factorization $\mu(a\ell)\mu(b\ell)$ on a common radial equality, so the simple multiplicative product (27.9) does not evaluate them. No extrapolation to these correlations, the inverse-parity amplifier, the true reflected-ratios asymptotic, or Goldbach is made.

## 7. Verification

The accompanying exact JS checks prove finite instances of the primitive equality direction, its divisor-independent physical step, the independent-grid step, the squarefree product identity, and the Euler-factor quotient in (27.9) using rational arithmetic. They do not establish the analytic contour estimates or verify any L-value or theorem in Lean.
