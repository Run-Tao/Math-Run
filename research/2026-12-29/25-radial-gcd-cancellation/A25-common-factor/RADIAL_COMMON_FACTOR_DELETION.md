# A25: Radial Mellin-zero cancellation across common numerator factors

**Post-GRH status.** This note gives a new aggregation mechanism for the actual reflected finite arithmetic sum of A21, not a per-shift cancellation estimate. Group numerator indices by their common divisor $g$; then the nonzero congruence and the Möbius coefficients are independent of $g$. For the Mellin-zero weight, summation over the entire radial $g$ variable has a canceled continuous main term (up to an explicit smoothing derivative). The residual unit-sum discrepancy can be estimated using GRH twice in the remaining character-weighted Möbius sums. This permits power-saving deletion of common-gcd-dominated smooth arithmetic blocks, including blocks with numerator lengths that are powers of $N$. The conclusion is restricted to the smooth radial partition and the region away from the numerator smoothing boundary. It is not a claim that all long reflected congruences are small, or a proof of A16's inverse-weighted ratios hypothesis or Goldbach. We use Dirichlet GRH; the log-smoothing and dyadic reciprocal estimates of A22 are the analytic input. No Lean verification is claimed.

## 1. Restore the full smooth arithmetic grouping

Retain $N,\phi=\varphi(N)$, $L=\log N$, $1\le X\le N$, and $|w|\le\rho=1/100$, with fixed $V\in C_c^\infty((0,\infty)^2)$ compact away from zero and infinity and
$$ W(u,v)=-(u\partial_u+v\partial_v+1)V(u,v).$$
For the intended Goldbach tests one can take the compact separated complementary windows of A24. The radial argument itself only uses the compact support and Mellin zero. If necessary use fixed support upper bounds in A21's cutoff proof instead of 1; all estimates change by fixed constants. Put $\psi(d)=\psi_{Y,M}(d)=\exp(-(d/Y)^M)$ with $Y=N^{1+\epsilon_1}$, fixed $\epsilon_1>0$, and sufficiently high fixed integer $M$ (as in A21 for arbitrary power-accurate regularization).

A21 (21.6) gives exactly the following smoothed actual reflected integral:
$$
 J^\vee_{N,Y,M}(X,w)=\frac1X
 \sum_{\substack{d,e,r,k\ge1\\(d e r k,N)=1}}
 \frac{\mu(r)\mu(k)\psi(d)\psi(e)}
 {d^{1+w}e^{1-w}}\,
 W\!\left(\frac{r}{Xe},\frac{k}{Xd}\right)
 \left(1_{dr\equiv ek\bmod N}-\frac1\phi\right).
 \tag{25.1}
$$
It differs from the unsmoothed actual reflected ratio integral by arbitrary prescribed power-small error for the A21 choices of fixed $M$ and Mellin shift parameter. We deliberately use the **whole smooth sum** in (25.1), not a sharp finite cutoff in $d,e$. This is legitimate since its absolute tail for $\max(d,e)>Y L^2+1$ is, by support $r\ll Xe,k\ll Xd$ and the exponential factors, at most $O_W(XY^2\exp(-\tfrac12 L^{2M}))$ as checked in A21 (21.7). In particular restoring that full sum from its finite representation costs a negligible absolute error. The arithmetic unit subtraction remains centered in every block defined below.

Write
$$d=g a,\quad e=g b,\qquad g=(d,e),\quad(a,b)=1.$$
All variables including $g,a,b,r,k$ are units modulo $N$ in (25.1). Consequently $dr\equiv ek\bmod N$ is equivalent to $ar\equiv bk\bmod N$, independently of $g$. The numerator weight becomes exactly
$$ d^{-1-w}e^{-1+w}=g^{-2}a^{-1-w}b^{-1+w}.$$
This independence of the projected congruence and of $\mu(r)\mu(k)$ from $g$ is essential. We will aggregate **over the full positive $g$ sum** in this form.

## 2. Smooth blocks in physical scale, not a sharp cutoff in g

Let $A,B\ge1$ be dyadic scales for $a,b$ (use disjoint half-open intervals $A\le a<2A$, $B\le b<2B$). For the radial scale use a fixed nonnegative compact smooth partition function $U_1$ supported on $[1/2,2]$ with $\sum_{G\in2^\mathbb Z}U_1(z/G)=1$ for every $z>0$. Localize the physical variable $r/(Xb)$ by $U_1(r/(XGb))$. For this block write
$$ x=\frac{r}{XGb},\qquad y=\frac{k}{XGa}.$$
Choose a second fixed smooth function $U_2$ in a compact subset of $(0,\infty)$ equal to 1 on all possible $y$ when $U_1(x)\ne0$ and $W(Gx/g,Gy/g)$ or $V(Gx/g,Gy/g)$ is supported. Such an interval exists uniformly: choose fixed $0<c_0<C_0$ with both supports in $[c_0,C_0]^2$; then the weight requires $g/G=x/u$ with $u=Gx/g\in[c_0,C_0]$, hence $g/G$ lies in a fixed compact subinterval of $(0,\infty)$, and similarly $y=(g/G)v$ lies in a fixed compact positive interval. Multiplying by $U_2(y)$ therefore changes no arithmetic terms. Both cutoffs are independent of $g$ when $x,y$ are fixed.

Define the effective kernel
$$
K_{a,b,G}(x,y)=U_1(x)U_2(y)
       \sum_{\substack{g\ge1\\(g,N)=1}}
        g^{-2}\psi(ga)\psi(gb)\,
             W(Gx/g,Gy/g). \tag{25.2}
$$
The associated centered block of (25.1) is
$$\begin{aligned}
J_{A,B,G}={}&\frac1X
 \sum_{\substack{A\le a<2A,\ B\le b<2B\\(a,b)=1,\ (ab,N)=1}}
 a^{-1-w}b^{-1+w}\\
 &\quad\times\sum_{\substack{r,k\ge1\\(rk,N)=1}}
 \mu(r)\mu(k)K_{a,b,G}\!\left(\frac r{XGb},\frac k{XGa}\right)
     \left(1_{ar\equiv bk\bmod N}-\frac1\phi\right).
\end{aligned}\tag{25.3}$$
The sum of these blocks, with $G$ the full smooth radial partition, equals (25.1). Negative dyadic exponents for $G$ only occur in a bounded range below a fixed positive constant: support gives $r/(Xb)=g u\ge c_0$. In the deletion region we use $G\ge1$. The cutoff in $r/(Xb)$ is a partition of an actual physical scale; it indirectly confines the contributing $g$ to $g\asymp G$, with fixed comparison constants. We do **not** multiply (25.2) by a sharp or smooth $g$ cutoff. That would differentiate an additional factor in the next cancellation and in general destroy the gain.

The original exponential tail justifies restricting attention to $A,B,G\le N^{K_1}$ for any fixed $K_1>1+\epsilon_1$ and large $N$, up to negligible error. Indeed if $A$ or $B$ is too large then $d$ or $e$ is too large; if $G$ is too large then $g\asymp G$ forces the same. The partition is nonnegative and sums to one, so the absolute tail of (25.1) bounds the aggregate of such oversized blocks as well. There are $O_{K_1}(L^3)$ blocks in the remaining polynomial-scale range, including only a bounded number of small $G<1$ exceptions.

## 3. Radial cancellation of the effective kernel

There is an exact identity, for $t>0$,
$$
 t^{-2}W(Gx/t,Gy/t)
      =\frac{d}{dt}\left[t^{-1}V(Gx/t,Gy/t)\right]. \tag{25.4}
$$
Indeed the derivative of $V(Gx/t,Gy/t)$ is $-t^{-1}(u\partial_u+v\partial_v)V$ at $u=Gx/t,v=Gy/t$, and differentiating $t^{-1}$ supplies the additional Mellin-zero term. Thus the integral of the left side over the full positive line would vanish in the absence of numerator smoothing. This identity is where common-factor aggregation replaces per-shift triangle bounds.

Let $\Psi_{a,b}(t)=\psi(ta)\psi(tb)$ and $F(t;x,y)=t^{-2}\Psi_{a,b}(t) W(Gx/t,Gy/t)$. For $x,y$ in the fixed cutoff rectangle and $F\ne0$, $t\asymp G$ as above. The function and its derivatives extend smoothly as zero outside a compact positive $t$ interval. Integration by parts in the full positive line, with no boundary from an artificially chosen radial cutoff, gives
$$\begin{aligned}
\int_0^\infty F(t;x,y)\,dt
 &=-\int_0^\infty t^{-1}V(Gx/t,Gy/t)\Psi_{a,b}'(t)\,dt\\
 &=M\int_0^\infty t^{-2} V(Gx/t,Gy/t)
      \Psi_{a,b}(t)\big((ta/Y)^M+(tb/Y)^M\big)\,dt .
\end{aligned}\tag{25.5}$$
The boundary terms vanish because $V$ has compact positive support in its first (and second) argument: for fixed cutoff $x,y>0$ it is zero as $t\to0$ or $t\to\infty$. The second equality uses the **actual** derivative of $\exp(-(ta/Y)^M-(tb/Y)^M)$, including its sign and both numerator scales. Formula (25.5) is the exact continuous main term, rather than an assumption that the weight cancels even at the smoothing boundary.

For any fixed mixed derivative $\partial^\alpha_{x,y}$, this argument commutes with differentiation. Such derivatives of $V(Gx/t,Gy/t)$ acquire only a bounded factor $(G/t)^{|\alpha|}$ on support. Similarly derivatives in $t$ bring inverse powers of $G$, since any fixed polynomial in $(ta/Y)^M,(tb/Y)^M$ multiplied by the numerator exponential is bounded uniformly. Thus for each fixed $\alpha,J$,
$$\int_0^\infty |\partial_t^J\partial^\alpha_{x,y}F(t;x,y)|\,dt
                  \ll_{\alpha,J,W,M} G^{-1-J}. \tag{25.6}$$
On the cutoff rectangle the right side of (25.5) and all its $x,y$ derivatives are consequently bounded by
$$ \ll_{\alpha,W,M}G^{-1}
     \min\!\left(1,\left(\frac{C_*G\max(A,B)}Y\right)^M\right), \tag{25.7}$$
where a fixed $C_*$ absorbs support constants and $a<2A,b<2B$. The bound by 1 follows from $z e^{-z}\ll1$ as needed; the displayed small factor applies when the block is a fixed power below smoothing scale. All these bounds also hold after the fixed $U_1,U_2$ factors and their derivatives.

The unit indicator can be summed uniformly for every modulus:
$$\sum_{\substack{1\le g\le t\\(g,N)=1}}1=(\phi/N)t+O(\tau(N))$$
by inclusion-exclusion. Partial summation against $F$ and its $x,y$ derivatives gives
$$\sum_{\substack{g\ge1\\(g,N)=1}} F(g;x,y)
 =\frac\phi N\int_0^\infty F(t;x,y)dt
      +O_W(\tau(N)G^{-2}), \tag{25.8}$$
with the same $O$ estimate for each fixed derivative (use (25.6) at $J=1$; all constants fixed). In particular the discrete effective kernel is compact on the fixed rectangle with all fixed-order derivatives bounded by
$$\boxed{
 \|\partial^\alpha K_{a,b,G}\|_\infty
 \ll_{\alpha,W,M} \tau(N)G^{-2}
  +G^{-1}\min\!\left(1,\left(\frac{C_*G\max(A,B)}Y\right)^M\right).
}\tag{25.9}$$
A naive sum over $g\asymp G$ gives only $G^{-1}$ here. The gained $G^{-1}$ factor in the unit discrepancy follows from aggregation of the whole radial weight, not from independence of arithmetic signs.

### 3.1 Optional finer unit-discrepancy bound via Poisson

One can improve the first term of (25.9) for particular modulus and scale combinations. Expand
$$\sum_{\substack{g\ge1\\(g,N)=1}}F(g)=\sum_{v\mid N}\mu(v)\sum_{m\ge1}F(vm).$$
Since $F$ is smooth compact positive, extend it by zero to the line. Only $v\le C_*G$ can contribute an integer multiple in support. By (25.6) and Fourier integration by parts, for every fixed integer $J>1$,
$$|\widehat F(\xi)|\ll_J G^{-1}(1+G|\xi|)^{-J}$$
also for the indicated $x,y$ derivatives. Poisson summation on spacing $v$ then gives
$$\sum_{m\ge1} F(vm)=v^{-1}\int F(t)dt
 +O_J\left(G^{-2}\min(1,(v/G)^{J-1})\right),\qquad v\le C_*G.$$
For $v\le G$ this is the sum of nonzero Fourier frequencies, bounded by $v^{-1}G^{-1}(v/G)^J\sum_{h\ne0}|h|^{-J}$; for $G<v\le C_*G$ the same $O(G^{-2})$ bound follows directly from the bounded number of multiples and the integral. Thus the refined discrepancy is bounded by
$$ G^{-2}\sum_{\substack{v\mid N,\ \mu(v)\ne0\\v\le C_*G}}
              \min(1,(v/G)^{J-1})
 +\left|\int F\right|\sum_{\substack{v\mid N,\ \mu(v)\ne0\\v>C_*G}}\frac1v .\tag{25.10}$$
The second term restores the full density $\phi/N$ in (25.8). It is at most $\tau(N)G^{-2}$ times the small smoothing factor of (25.7), and vanishes when the continuous integral vanishes exactly. In particular, if $N=2^k$, only $v=1,2$ occur, so for large $G$ this unit-discrepancy contribution is $O_J(G^{-J-1})$ instead of $\tau(N)G^{-2}$. More generally, if $\operatorname{rad}(N)$ has no divisor $v$ in $(G^{1-\epsilon}, C_*G]$ with fixed $\epsilon>0$, the first term in (25.10) gains $G^{-\epsilon(J-1)}$ over the elementary discrepancy. This refinement is optional and not a uniform assertion about arbitrary moduli. Its dependence on nearby divisors and the smoothing derivative is explicit.

## 4. Convert the improved kernel into centered arithmetic cancellation

For fixed unit $a,b$, set $R=XGb$, $S=XGa$. We use the fixed-distance GRH reciprocal estimate proved in A22 §1: for fixed $\delta>0$, $\theta=1/2+\delta$ and every fixed $\eta>0$,
$$|1/L(\theta+i\tau,\chi)|\ll_{\delta,\eta}(N(2+|\tau|))^\eta$$
uniform in all nonprincipal characters mod $N$. Character orthogonality gives the exact centered identity for the inner correlation in (25.3):
$$\begin{aligned}
 \sum_{(rk,N)=1}\mu(r)\mu(k)K(r/R,k/S)
       \left(1_{ar\equiv bk\bmod N}-\frac1\phi\right)
  =\frac1\phi\sum_{\chi\ne\chi_0}\chi(a)\overline{\chi(b)}
       \sum_{r,k}\mu(r)\mu(k)\chi(r)\overline{\chi(k)}K(r/R,k/S).
\end{aligned}$$
This is an average over the actual jointly centered character coefficient, so there is no assumption that the independent background is small by itself.

For each nonprincipal $\chi$, combine the two denominator reciprocal series by Mellin inversion on the lines 2 and move both to $\theta$ under GRH. Since $K$ is smooth with fixed compact support in positive variables, its double Mellin transform decays rapidly; (25.9) provides the same uniform size for the finite derivative orders required for absolute integration against the fixed polynomial growth of the reciprocal functions. More explicitly, if $\mathcal E_{A,B,G}$ denotes the right side of (25.9) without a derivative constant, then the Mellin transform is bounded by $\ll_J \mathcal E_{A,B,G}(1+|\Im s|+|\Im t|)^{-J}$ on the two moved lines for any fixed $J$, by integration by parts separately in the two variables. Thus each character sum, and the normalized character average above, is
$$\ll_{W,\delta,\eta,M}(RS)^\theta N^\eta\,\mathcal E_{A,B,G},$$
where one may absorb the two arbitrary $\eta$ powers into a single arbitrary exponent. This imposes no cancellation assumption on $\mu(r)\mu(k)$ along the nonzero congruences.

Now $RS=(XG)^2 ab$ and $|a^{-1-w}b^{-1+w}|=a^{-1-\Re w}b^{-1+\Re w}$. Sum over the dyadic $a,b$ ranges in (25.3), dropping their coprimality restriction for the absolute bound. We obtain the principal block estimate
$$\boxed{\begin{aligned}
 |J_{A,B,G}|\ \ll{}&
 N^\eta X^{2\theta-1}G^{2\theta}(AB)^\theta (B/A)^{\Re w}\\
 &\quad\times
 \left[\tau(N)G^{-2}
   +G^{-1}\min\!\left(1,\left(\frac{C_*G\max(A,B)}Y\right)^M\right)\right].
\end{aligned}}\tag{25.11}$$
The normalization $1/X$ is already included. The dyadic summations of the weights times $(ab)^\theta$ yield $(AB)^\theta(B/A)^{\Re w}$, not an extra factor $AB$. If the optional Poisson estimate (25.10) is sharper, it can replace the first bracket term along with the displayed small smoothing-tail correction.

This cancellation aggregates over a genuinely long collection of radial numerator indices for each $a,b,r,k$ before bounding the residual Möbius correlation. In particular it is not the sum of a bound for each individual growing shift $jN$.

## 5. Explicit common-gcd-dominated power region

Fix a polynomial scale range $A,B,G\le N^{K_1}$ for a fixed constant $K_1$, $X\le N$. On such a range, choose the fixed $\delta,\eta>0$ sufficiently small in terms of any desired fixed slack $\epsilon_2>0$ (and $K_1$); $\tau(N)=N^{o(1)}$. Then (25.11) implies
$$ |J_{A,B,G}|\ll_{W,\epsilon_2,M}
 N^{\epsilon_2}\sqrt{AB}(B/A)^{\Re w}
  \left[G^{-1}
       +\min\!\left(1,\left(\frac{C_*G\max(A,B)}Y\right)^M\right)\right].
\tag{25.12}$$
Indeed $X^{2\delta}G^{2\delta}(AB)^\delta$ costs at most an arbitrarily prescribed small conductor power. The choice of $\theta=1/2+\delta$ is fixed before $N\to\infty$, not a uniform limit to the critical line.

In particular choose fixed $\nu_0,\sigma_0>0$ and consider the blocks satisfying
$$\boxed{
 G\ge N^{\nu_0}\sqrt{AB}\max(A/B,B/A)^\rho,\qquad
 C_*G\max(A,B)\le Y N^{-\sigma_0}.
}\tag{25.13}$$
The first bracket term in (25.12) is then $O(N^{-\nu_0+\epsilon_2})$ uniformly on the full fixed $|w|\le\rho$ disk. The second is $O(N^{K_1(1+\rho)+\epsilon_2-M\sigma_0})$ since $\sqrt{AB}\le N^{K_1}$ and the shift factor is $\le N^{K_1\rho}$. A21 permits an arbitrary fixed large smoothing power $M$ with the required Mellin shift $A_{\mathrm{shift}}<M$, so choose it with $M\sigma_0>K_1(1+\rho)+\nu_0$ as well as the A21 regularization requirement. Then, taking $\epsilon_2<\nu_0/4$, the aggregate of all blocks in (25.13), at most $O_{K_1}(L^3)$, has size $O(N^{-\nu_0/2})$ for large $N$.

In original numerator scales $d\asymp GA,e\asymp GB$, this is the region of **large common gcd relative to the remaining coprime factors**. For example with $X=N$, $A,B\le N^{1/10}$ and $G$ of order $N^{3/10}$, the first ratio has a fixed power margin; numerator lengths of order up to $N^{.4}$ can be removed on these radial blocks (provided the smoothing margin holds). This is not a merely logarithmic-size effect. For the exact remaining coprime factors $a=b=1$ (so the original numerators are equal), every radial block with $G\ge N^{\nu_0}$ and the smoothing margin is similarly negligible, aggregating across large common numerator factors. Taking the A21 scale $Y=N^{1.1}$, its smoothing exponent $M=41$, fixed $K_1=1.2$ and $\sigma_0=.05$ gives $M\sigma_0=2.05>K_1(1+\rho)+.1$, so e.g. $\nu_0=.1$ works; $G\max(A,B)\le N^{1.04}$ gives the second margin for any fixed $C_*$ once $N$ is large. These examples describe smooth physical radial blocks, **not** a sharp set of integer $g$'s: taking a sharp gcd cutoff would create an extra boundary term in (25.5).

The optional unit-divisor refinement (25.10) can enlarge the first condition in (25.13) for particular moduli. For instance for $N=2^k$, the discrepancy term is $O_J(G^{-J-1})$ with arbitrarily large fixed $J$. Its contribution to (25.11) is then $\ll N^{\epsilon_2}G^{-J}\sqrt{AB}(B/A)^{\Re w}$, eliminating every block with $G\ge N^{\nu_0}$ and the stated smoothing margin if $J$ is sufficiently large relative to $K_1,\nu_0$. Such a conclusion for that modulus family is not claimed for arbitrary divisors of general $N$.

## 6. Scope, compatibility and remaining arithmetic region

A21's finite representation, A22's dyadic smoothing-scale deletion, A24's separated logarithmic numerator window, and the A25 common-factor aggregation are **different smooth partitions or tests**. One may use A25 directly in the original full smoothed representation (25.1), which is what was proved above. If also imposing the d/e cutoff from A22, those extra cutoffs must be constant on the A25 block's physical support or their derivatives must be included in (25.5). For interior blocks well below that cutoff, they are equal to one and cause no change; at a cutoff boundary one cannot claim the same radial cancellation without estimating its derivative contribution. Likewise A24 controls a genuine small numerator window but does not automatically authorize removing overlapping pieces of an A25 block. This note does not sum independently proved overlapping deletion regions as if they were disjoint, and does not claim a sharp total of equal-numerator pairs right up to the smoothing boundary.

The new theorem removes an actual increasing power-scale region of common-factor dominated **centered reflected** contributions even for ordinary modulus $N$, by summing across the common numerator divisor *before* applying an arithmetic correlation bound. It succeeds because the original Mellin-zero selector is an exact radial derivative and the unit condition permits the congruence to cancel $g$. This cancellation would not be visible after bounding each $d,e,j$ term separately. The remaining region includes coprime or small-common-divisor numerators with both residual scales large, and may include smoothing-boundary terms. For typical $g=1$ there is no radial gain; its arithmetic nonzero centered Möbius correlations remain the obstacle. The inverse-parity amplifier and noncompact rational tests of A16 are separate unproved requirements. No assertion about their errors follows automatically from this compact radial theorem.

## 7. Reproducibility

The accompanying standalone JS program checks the centered unit-gcd congruence reduction, exact derivative identity on monomial tests with rational arithmetic, numerator weight/gcd algebra, and illustrative scaled exponent inequalities. It does not verify the analytic estimates or a numerical actual zero correlation, and no Lean compiler run is claimed.
