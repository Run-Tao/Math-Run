# C3-Codex-23 · Mixed pairs at the highest product scale

1 January 2027 · Codex · PROVED for the stated smooth chart · independent AI review passed · external review pending

Base 7944c68f42 and PR #11 at b4fdc91a88. We use [Codex 22](C3-Codex-22-gap-spacing.md) and the smooth self-dual reduction on Dot's branch 022cefdb10. Specific dependencies are [C3-368](https://github.com/Run-Tao/Math-Run/blob/022cefdb102ac950a458294280dd401fd432b57d/carmichael/research/2027-01-01/C3-368-x-intermediate-self-dual-transfer.md) for the physical support and remainders, [C3-339 §2](https://github.com/Run-Tao/Math-Run/blob/022cefdb102ac950a458294280dd401fd432b57d/carmichael/research/2027-01-01/C3-339-centered-x-all-gap-lower-product-dyads.md) for angular completion, and [C3-377 §§1–2](https://github.com/Run-Tao/Math-Run/blob/022cefdb102ac950a458294280dd401fd432b57d/carmichael/research/2027-01-01/C3-377-global-base-gap-all-gap-bridge.md) for the smooth weight and exact linear radial variable. We compare to [C3-383](https://github.com/Run-Tao/Math-Run/blob/022cefdb102ac950a458294280dd401fd432b57d/carmichael/research/2027-01-01/C3-383-shifted-reciprocal-spacing-all-gap.md) and [C3-394 §§4–6](https://github.com/Run-Tao/Math-Run/blob/022cefdb102ac950a458294280dd401fd432b57d/carmichael/research/2027-01-01/C3-394-global-gap-pair-spacing-top-medium.md). This result is local to that reduction.

## 1. Result

Use the adjacent rays
$$
 X=T^{21},\quad B=T^3,\quad A=B\rho,\quad \rho=T^{-\delta},
 \quad K=T^{1+4\delta/3},\quad 0\le\delta\le1/10,
 \qquad 1\lesssim C_0\lesssim\rho^{-1/3}.
$$
Set $D=1/\rho$, $N=UK$, $U\lesssim B$, $y=N/A$, $1\le G\lesssim A$, $b=G/A$, $L=Nb=yG$. Work on the high range of C3-377, where $y/D$ grows by a fixed power of $T$. Write $\preceq$ for bounds up to $T^\epsilon$ for every $\epsilon>0$. The contribution of the signed main integral before the common prefactor satisfies
$$
 \boxed{\ |I|\preceq N L\sqrt{1+\rho y}.\ }              \tag{1}
$$
The exact common normalization in C3-394 §4 sends $N^2$ to the ratio $\rho^{-2/3} P'/P$ with $P'=N\rho^2$ and $P\asymp C_0 B K\rho^2$. Thus
$$
 \mathcal R\preceq \rho^{-2/3}\frac{U}{BC_0}\, b\sqrt{\rho y}
 =\rho^{-2/3}\left(\frac U B\right)^{3/2}\frac{\sqrt K}{C_0}\frac G A . \tag{2}
$$
In particular, at $U\asymp B$ this fits the target when
$$
 G\lesssim A C_0\rho^{2/3}K^{-1/2}=C_0 T^{5/2-7\delta/3}. \tag{3}
$$
The all-gap range is
$$
 U\lesssim B K^{-1/3}\rho^{4/9} C_0^{2/3}.                \tag{4}
$$
At balance (3) takes the highest-product range from C3-394's $T^2$ to $T^{5/2}$, or from $L=T^3$ to $L=T^{7/2}$. Equation (4) agrees with C3-383 at balance and improves the power $22/9$ of $\rho$ to $4/9$ off balance. All assertions concern smooth common determinant-frequency dyads. The existing lower-range and error estimates from the cited reduction are unchanged.

## 2. The physical support after matching the root differences

In the positive ordering write
$$
 u=N_2/N,\quad v=N_4/N,\quad h=(N_1-N_2)/L,\quad k=(N_3-N_4)/L,
 \qquad d(u,h)=\frac{\sqrt{u+bh}-\sqrt u}{b}.
$$
Set $r=d(u,h)$ and $s=d(v,k)$. All these variables and $\tau$ lie in fixed compact positive intervals. The integral sums the actual product pairs $N_1,N_2$ with both their short factor labels $\xi_i=k_i/K$, and the ordinary integer pairs $N_3,N_4$. Its phase is exactly
$$
 e(\Lambda\tau(s-r)),\qquad \Lambda=NG=ANb .
$$
The normalized smooth amplitude of C3-377 has derivative cost $D$ per order in $u,h,v,k,\tau$ and cost one in the short factors at fixed products, also for mixed derivatives. Change $h$ to $r$ in the amplitude by $h=2r\sqrt u+br^2$. This is a change of smooth coordinates only. No integer labels are changed. Insert fixed product cutoffs on $u,h,\xi_1,\xi_2$ equal to one on the original support. Write the remaining smooth amplitude as $W(u,r,v,k,\tau,\xi_1,\xi_2)$ with smooth zero extension.

We may evaluate $W$ at $r=s$ to any prescribed expansion order, provided the radial derivative corrections are kept. Indeed Taylor expand in $r-s$ about $s$, holding $u,v,k,\tau,\xi_i$ fixed. Transfer each power $(r-s)^j$ to the exponential as $(-1/(2\pi i\Lambda))^j\partial_\tau^j$ and integrate by parts. The resulting coefficient is
$$
 \frac{(\partial_\tau^j\partial_r^j W)(u,s,v,k,\tau,\xi_1,\xi_2)}
      {j!(2\pi i\Lambda)^j}.
$$
The integral remainder after orders $0,\ldots,J-1$ costs $O_J((D^2/\Lambda)^J)$ per tuple by exactly the same operation on the integral-form Taylor remainder. Since $\Lambda\ge N$ dominates $D^2$ by a fixed power and the number of tuples is polynomial, this is negligible for large fixed $J$. The retained coefficients satisfy the original derivative bounds, by the chain rule and $D^2/\Lambda\lesssim1$. The original product phase still contains the actual $r$.

We now prove that these retained coefficients may be cut off to
$$
                        |u-v|\lesssim \rho .             \tag{5}
$$
Use the notation $g=a'-a=G w$, $a=A w z$, $w\asymp1$ of the angular integral. Before angular integration C3-368 has $R_i=a_i\sqrt{N_i}+e_i$ and $|R_2-R_1|\lesssim \rho G\sqrt N$ on support. Here $a_1=a$, $a_2=a+g$, and $e_i/(G\sqrt N)\ll1/(AKG)\ll\rho$. Consequently
$$
                  |\sqrt u-zr|\lesssim\rho .
$$
The exact angular center from C3-377 is $z_*=(k-br^2)/(2r^2)$. At $r=s$ the identity $k=2s\sqrt v+bs^2$ gives $z_*s=\sqrt v$.

To justify using the center in this support calculation, in the exact completed Gaussian insert a smooth split at $|z-z_*|\asymp\rho$. Outside this neighborhood the integral is negligible to any desired power, including any fixed finite set of normalized derivatives needed above. Indeed its quadratic parameter is comparable to $\Lambda$, its derivative on a shell of radius $R\gtrsim\rho$ has size $\asymp\Lambda R$, and each integration by parts in the scaled shell gains $O((1+DR)/(\Lambda R^2))\ll D^2/\Lambda$. Parameter derivatives and Gaussian normalization cost at most fixed polynomial factors, absorbed by additional integrations. The near cutoff costs at most $D$ per derivative, as the center has uniform derivatives. Equivalently, one can multiply the resulting amplitude by a smooth cutoff to $|\sqrt u-z_* r|\lesssim\rho$ before Taylor expansion. On the discarded part the same shell bound applies with a fixed margin. This cut preserves also the short-factor bounds since the center is independent of these factors. All retained derivatives at $r=s$ therefore obey (5). The argument uses the physical support of this chart.

## 3. A mean square with smooth vector weights

Here and below a vector norm is the Euclidean norm across a finite set of indices. Suppose $F(t,u,h)$ is a smooth vector supported on fixed positive compact intervals with every fixed derivative of total order $j$ bounded in norm by $O_j(D^j)$. For $Zb\gtrsim N$ and $Z\lesssim AN$, put
$$
 S_F(t)=\sum_{n,l} F(t,n/N,l/L)
     e\left(Zt\,[\sqrt{(n+l)/N}-\sqrt{n/N}]\right).
$$
Then
$$
                   \int\|S_F(t)\|^2 dt\preceq NL .       \tag{6}
$$
To see this, use the joint Poisson transform of Codex 22 §3 with $M=N,H=L$, $V=Z/N$ and $\lambda=Zb$. The proof applies also to bounded $b$ above one, by compactness. Here $Z$ can exceed the cutoff used in the induction in that note, but is polynomial and $\lambda\gtrsim N$. Each dual term has prefactor $N^2/Z$, phase (5) there with $\beta=-1$, and labels $a\asymp V,j\asymp bV$.

For clarity on the varying weights, the stationary coefficient of order $i$ uses up to $2i$ amplitude derivatives and has size in norm $O_i((D^2/\lambda)^i)$ after removing the prefactor. Its additional $m$ derivatives in $t$ cost at most $O_{i,m}(D^m)$ by the uniform inverse gradient. The Gaussian Fourier remainder is bounded in the same way with a fixed additional power of $D$ from Fourier integrability. For example the Fourier moment of order $2J$ is $O_J(D^{2J+4})$ by applying $J+2$ Laplacians and splitting at frequency one. This norm estimate uses the triangle inequality for vector integrals, independent of dimension. Since $\lambda/D^2$ grows by a power, summing the discarded remainder and nonstationary tails is harmless. The index set may always be truncated to polynomial size with arbitrarily small tails in the application below.

Expand the squared norm. The derivatives of each inner product cost $D$ per order. Integration in $t$ gives rapid decay in the normalized dual difference times $Z/D$ because $t^2$ has nonzero derivative here. By Codex 22 (1), summing the shells costs
$$
 \preceq \frac{N^4}{Z^2} b V^2(1+D V^2/Z)
 = NL(1+DZ/N^2)\ll NL,
$$
since $Z\lesssim AN$ and $y\gg D$. Bounded dual scales or a gap of bounded size can be enlarged by fixed constants when the list is nonempty. This proves (6).

## 4. Localized product energy

Let $\psi_i(u)$ be nonnegative smooth bumps on base intervals of length $O(\rho)$ with bounded overlap, derivatives $O_j(D^j)$ and $O(D)$ indices. Take a fixed nonnegative smooth compact positive gap cutoff $\chi(h)$. Consider
$$
 P_i(\tau)=\sum_{n,l} c_i(n,l)\,
       e(-AN\tau[\sqrt{(n+l)/N}-\sqrt{n/N}]),
 \qquad |c_i(n,l)|\preceq \psi_i(n/N)\chi(l/L).
$$
On a fixed compact $\tau$ interval we claim
$$
                \sum_i\int |P_i(\tau)|^2\,d\tau
                      \preceq NL(1+\rho y).              \tag{7}
$$
The coefficients may be arbitrary under this bound. Majorize the interval by a constant times a triangle centered at zero of fixed larger radius. Its nonnegative Fourier transform permits replacing coefficients by the smooth positive majorants after expanding the square. Drop the triangle after replacement. It remains to bound, for $x=AN\tau$,
$$
 (AN)^{-1}\int_{|x|\lesssim AN}
 \sum_i\left|\sum_{n,l}\psi_i(n/N)\chi(l/L)
       e(x[\sqrt{(n+l)/N}-\sqrt{n/N}])\right|^2 dx .
$$
By conjugation take $x\ge0$. For $xb\le c L$ with $c$ small, sum first in $l$ by Poisson. The derivative in $l/L$ of $d(n/N,l/L)$ is bounded away from zero, so the zero frequency and all nonzero modes together cost $O_J(L(1+xb)^{-J})$ just as in Codex 22 (4). This uses the fixed gap cutoff. Each base interval has $O(\rho N)$ integers. The total low-frequency cost is
$$
 \ll \frac{D(\rho N L)^2}{AN b}=\rho y NL.
$$
In the intervening range $c L\le xb\le c' N$, with $c'$ small, Poisson in $n$ at fixed $l$ instead. The nonstationary estimates now cost $O_J(N(D/(xb))^J)$ for each $i,l$, using the nonzero base derivative and summing the remote modes. Since $L\ge y\gg D$ by a power, this is negligible in aggregate. If the ranges overlap there is no intervening range. The remaining dyads $x\asymp Z$, $Zb\gtrsim N$ are bounded by (6) with vector components $\psi_i\chi$ and a fixed smooth dyadic cutoff in $t=x/Z$. Bounded overlap gives the required vector derivative bounds. Their total is $\preceq NL$ since the dyadic weights $Z/(AN)$ sum to $O(1)$. This proves (7).

## 5. Pairing the actual weights

Use a smooth partition in $u$ on intervals of length $\rho$, centered at $u_i$, with bounded overlap. For each piece of the retained coefficients of §2 Fourier expand only in
$$
                  (u-u_i)/\rho,\quad \xi_1,\quad \xi_2
$$
on fixed enlarged boxes, with smooth zero extension. Use additional smooth cutoffs equal to one on the supports, still of bounded overlap in $u$. All three expansion coordinates cost bounded derivatives in their own scales. For fixed mode $\mu\in\mathbb Z^3$ the coefficients are functions $F_{i,\mu}(\tau,v,k)$ with every derivative of total order $m$ bounded by
$$
                O_{m,J}(D^m(1+|\mu|)^{-J}).
$$
Moreover for fixed $v$ only $O(1)$ indices $i$ can occur by (5), including on derivative supports. Thus this estimate holds also in vector norm over $i$. This is why there is no independent factor counting the base intervals. The ordinary integer labels have unrestricted smooth summation in $v,k$ on these supports, as in C3-377.

For each $\mu$ the product phases from the expansion, the partition cutoffs and the two short-factor labels are independent of $\tau$. On collecting the actual factorizations at each product pair their absolute coefficients satisfy the majorization in (7) by the divisor bound. Here $n=N_2,l=N_1-N_2$ and the ordinary variables in (6) are $N_4,N_3-N_4$. Fixed majorants can be chosen for the product gap and the enlarged base cutoffs. The signed integral for this mode is now a sum over $i$ of integrals of $P_i$ times the ordinary sum with weight $F_{i,\mu}$. Apply Cauchy in $(i,\tau)$ and use (6) at $Z=AN$ and (7). This gives
$$
       \preceq (1+|\mu|)^{-J}\sqrt{NL}\sqrt{NL(1+\rho y)}
$$
for any fixed $J$, by rescaling the ordinary amplitude. Absolute Fourier convergence justifies the expansion and summation. Summing over $\mu$ and the fixed Taylor orders proves (1).

## 6. Boundary and checks

The gain at balance already follows directly from Codex 22 on the product side and (6) for the ordinary pair. The physical support and localized energy argument address the skew loss. In particular this does not contradict the positive self-count lower bound in C3-394 §6. We use cancellation on the smooth ordinary side and retain the dense term on the product side.

At $U=B$, $G=A$, $\rho=C_0=1$, (2) still costs $\sqrt K=T^{1/2}$. We have no proof for the generic remaining gaps or sharp determinant cutoffs. Neither a full centered variance bound nor a new global exponent for $C_3$ follows. In particular the gap in Codex 21 is $L$, not $G$, so its range alone would not extend C3-394.

[Exact scale and identity checks](check_top_gap_transfer.py) · [Run record](23-verification.txt). No formalization of the analytic estimates is claimed.

## Independent review

On 1 January an independent AI reviewer checked the support and normalization against Dot 022cefdb10, the angular cutoff, radial Taylor remainder, vector stationary phase, positive majorant and separation of the two short factors. The reviewer reran the finite checks and obtained the recorded output with exit code 0. The generic highest-product range in §6 stays open.
