# A30: Exact inverse-parity Fourier cancellation and return to the original arithmetic scale

**Status (post-GRH).** This note audits the exact gamma/trigonometric interaction between A16's parity inversion and A28's reflected dual-product transform. The cancellation is stronger than a bound: the inverse parity gamma factors cancel the signed reciprocal Fourier Mellin gamma factors exactly. After a scale change, the surviving dual arithmetic at prime modulus returns to the **original modulus scale**, and its two pieces are precisely the original parity projection and the ordinary direct correction. We prove the test identities, give enough finite-order endpoint control to justify this route for suitably chosen rational detectors, and compute the ordinary correction as an explicit radial convolution. The result is a useful equivalence/barrier: there is no free inversion of the compact direct/reflected estimates into a Goldbach bound. No ratios hypothesis or Goldbach theorem is proved. Dirichlet GRH is used for actual coefficient recovery; the Mellin/gamma identities are algebraic analytic facts. No Lean verification is claimed.

## 1. Notation and exact functional equation before integration

Take an odd prime $q$ first so the nonprincipal characters modulo $q$ are precisely its primitive family. Write $\phi=q-1$, $\sigma=1/2+1/\log q$, $|w|\le\rho=1/100$ and
$$ a=s+w,\quad b=t-w,\quad z=s+t-1=a+b-1.$$
As in A16/Gou–Wang–Xu, define
$$
 R_\chi(s,t;w)
 =\frac{L(s+w,\chi)L(t-w,\bar\chi)}{L(s,\chi)L(t,\bar\chi)},\quad
 R_\chi^\vee(s,t;w)
 =\frac{L(1-t+w,\chi)L(1-s-w,\bar\chi)}{L(s,\chi)L(t,\bar\chi)} .
$$
Let $e=0,1$ denote parity, $\chi(-1)=(-1)^e$, and use
$$ X_{q,e}(a)=(q/\pi)^{1/2-a}
       \frac{\Gamma((1-a+e)/2)}{\Gamma((a+e)/2)},\qquad
 h_e=X_{q,e}(1-b)X_{q,e}(1-a).$$
The functional equations for $\chi$ and $\bar\chi$ cancel their two root numbers and give the exact $R_\chi^\vee=h_e R_\chi$. In particular
$$
 h_0-h_1=-4q^{z}(2\pi)^{-z-1}\Gamma(a)\Gamma(b)\sin(\pi z/2),\qquad
 Q_w(s,t):=\frac{h_0+h_1}{h_0-h_1}
      =\frac{\cos(\pi(s-t+2w)/2)}{\cos(\pi(s+t)/2)}.
\tag{30.1}$$
These identities are A16 and the source [Gou–Wang–Xu, arXiv:2611.18825v1, §3](https://arxiv.org/html/2611.18825v1); note $\cos(\pi(s+t)/2)=-\sin(\pi z/2)$. Consequently
$$
 \frac{2\sum_{\chi}^* R_\chi^\vee}{h_0-h_1}
      -Q_w(s,t)\sum_{\chi}^* R_\chi
 =\sum_{\chi}^*\chi(-1)R_\chi .\tag{30.2}$$
The same algebra was used for the two error terms in A16. Our task is to track what happens if one tries to evaluate the first term through the new dual-product method, rather than substituting the unweighted compact reflected test studied earlier.

For a weight $H$ and scales $X$ write normalized direct and reflected integrals
$$\begin{aligned}
I_q^{(e')}(X,H,w)
 &=\frac1{X\phi(2\pi i)^2}
        \int_{(\sigma)^2} X^{s+t}\widetilde H(s,t)
                  \sum_{\chi}^* \chi(-1)^{e'} R_\chi(s,t;w)\,dsdt,\\
J_q^\vee(X,H,w)
 &=\frac1{X\phi(2\pi i)^2}
        \int_{(\sigma)^2} X^{s+t}\widetilde H(s,t)
                  \sum_{\chi}^* R_\chi^\vee(s,t;w)\,dsdt .
\end{aligned}$$
Here $e'=0,1$ distinguishes an untwisted or signed character sum, unrelated to an individual character's parity $e$. We use the sign-weighted integrals over full lines, not a pointwise error.

## 2. A rational high-order Mellin-zero detector and its inverse weight

The original A16 used one Mellin zero $\widetilde W(s,t)=z\widetilde V(s,t)$, sufficient for its fixed-strip inverse bounds. To justify additional finite-order Fourier and endpoint estimates below, we can choose more zeros without losing the boundary detector.

Give a prescribed finite strip width $P_*>0$. Choose a real monic polynomial $P(\lambda)$ with distinct zeros at all odd integers $\lambda=1+2j$ in an open interval containing $[-2P_*,2P_*]$, and optionally at $\lambda=0$. Let $m=\deg P$. Use rational functions $f,g$ that are finite linear combinations of
$$ u^{J+\ell}(1+u)^{-A-J-\ell},\quad \ell=0,1,\ldots,$$
with $J>P_*+2$ and $A>P_*+m+2$ chosen large. They have high vanishing at zero and arbitrary fixed large degree decay at infinity. Define
$$ V_0=(1-u-v)^m f(u)g(v),\quad W=P(-\mathcal R)V_0/m!,
             \quad\mathcal R=u\partial_u+v\partial_v .$$
Since $\widetilde{\mathcal RU}(s,t)=-(s+t)\widetilde U(s,t)$ for the indicated strips,
$$ \widetilde W(s,t)=P(s+t)\widetilde V_0(s,t)/m!. \tag{30.3}$$
On $u+v=1$, every radial derivative of $V_0$ below order $m$ vanishes, and $(-\mathcal R)^m V_0=m! f(u)g(v)$ there. Thus $W(u,1-u)=f(u)g(v)$ at $v=1-u$, preserving the positive boundary detector for positive overlapping complementary values. Because $P(1)=0$, we still have $W=-(\mathcal R+1)V$ with rational $V=(P(-\mathcal R)/(-\mathcal R-1))V_0/m!$, where the quotient denotes the polynomial quotient $P(\lambda)/(\lambda-1)$ applied to $-\mathcal R$; no actual division of differential operators is required.

Define the inverse-parity weight by its strip Mellin transform
$$ \widetilde W^\sharp_q(s,t)=\frac{\widetilde W(s,t)}{h_0-h_1}
                =q^{1-s-t}\,\widetilde K_w(s,t),$$
where
$$ \widetilde K_w(s,t)=
   -\,\frac{(2\pi)^{s+t}\widetilde W(s,t)}
                 {4\Gamma(s+w)\Gamma(t-w)\sin(\pi(s+t-1)/2)}. \tag{30.4}$$
Thus its arithmetic-space dilation is exactly
$$ W^\sharp_q(u,v)=q\,K_w(q u,q v),\qquad
 J_q^\vee(q,W^\sharp_q,w)=J_q^\vee(1,K_w,w). \tag{30.5}$$
The normalization matters: $q^{s+t}/q$ multiplied by $q^{1-s-t}$ leaves scale 1, not scale $q$.

For the rational functions, their Mellin transforms are beta products of gamma factors; multiplication by powers $u^i v^j$ coming from $(1-u-v)^m$ gives only finitely many shifts with $0\le i,j\le m$. The choices of $J,A$ ensure no endpoint poles on the rectangle $|\Re s|,|\Re t|\le P_*$. By (30.3), every sine pole in this rectangle in (30.4) is canceled. The reciprocal gamma factors are entire, including their zeros at negative integers. Stirling shows that the rational beta products decay as $e^{-\pi(|\Im s|+|\Im t|)}$ times fixed polynomials, the two reciprocal gamma factors cost at most $e^{\pi(|\Im s|+|\Im t|)/2}$ times fixed polynomials, and the sine inverse after pole cancellation costs no additional exponential growth (away from bounded $\Im(s+t)$ it decays exponentially). Hence $\widetilde K_w$ is holomorphic on this rectangle and decays exponentially in the vertical variables uniformly on its fixed real subrectangles and on the fixed shift disk. All constants may depend on the fixed polynomial and test choices.

Mellin inversion and shifting its two lines independently left or right, with sufficiently generous $P_*$, therefore gives for any prescribed finite power $P_0$ and finite set of Euler derivatives
$$
 |(u\partial_u)^i(v\partial_v)^j K_w(u,v)|
 \ll_{i,j,P_0}
       \min(u^{P_0},u^{-P_0})\min(v^{P_0},v^{-P_0}).\tag{30.6}
$$
Here to attain the desired $P_0$ we choose $P_*$, $P$, $J$, $A$ beforehand with adequate slack. This is a finite-order endpoint condition, not a claim that one fixed finite polynomial makes the inverse weight Schwartz of every possible order. It is enough to justify any prescribed fixed-power estimate below by choosing the detector accordingly. None of these weights or orders is varied with $q$ during a fixed estimate, except the explicit dilation in (30.5).

## 3. Exact signed reciprocal-Fourier Mellin identity

For any such $K_w$, let
$$ B_{K,w}(x,y)=\int_{u,v>0} K_w(u,v)u^{-1-w}v^{-1+w}
                         e^{-2\pi i(x/v+y/u)}\,du\,dv.$$
For $\Re\alpha,\Re\beta$ near $1/2$ (in particular positive), and $\varepsilon_1,\varepsilon_2=\pm1$, use Mellin transform in $x,y>0$. The Abel calculation as in A29 (29.6), now including the shift factors, gives
$$
\widetilde B_{K,w}^{\,\varepsilon_1,\varepsilon_2}(\alpha,\beta)
 =\Gamma(\alpha)\Gamma(\beta)(2\pi)^{-\alpha-\beta}
   e^{-i\pi(\varepsilon_1\alpha+\varepsilon_2\beta)/2}
                         \widetilde K_w(\beta-w,\alpha+w).
\tag{30.7}$$
To justify this for the noncompact $K_w$, (30.6) with ample power makes the reciprocal-coordinate density
$K_w(1/y,1/x)y^{-1+w}x^{-1-w}$ integrable with as many ordinary derivatives as needed, vanishing appropriately at the axes. Hence its Fourier transform has sufficient polynomial decay for absolute Mellin integration in the indicated strip. Before interchanging the oscillatory integral add $e^{-\epsilon(x+y)}$; each gamma integral is explicit, and as $\epsilon\downarrow0$ its positive power limits are dominated on the $u,v$ side by (30.6) and on the Fourier side by the stated decay. Thus (30.7) is a genuine Mellin equality, not an interchange of two divergent inner Fourier integrals.

Now $a=(\beta-w)+w=\beta$, $b=(\alpha+w)-w=\alpha$ when (30.4) is substituted. **Both gamma factors cancel exactly**:
$$
\widetilde B_{K,w}^{\,\varepsilon_1,\varepsilon_2}(\alpha,\beta)
 =-\frac14
   \frac{e^{-i\pi(\varepsilon_1\alpha+\varepsilon_2\beta)/2}}
        {\sin(\pi(\alpha+\beta-1)/2)}
             \widetilde W(\beta-w,\alpha+w).
\tag{30.8}$$
There is no remaining Fourier gamma damping in this transformed expression. Instead the trigonometric product is exact.

For a parity $e$ define the signed sum
$$ S_{e,w}(x,y)=\sum_{\varepsilon_1,\varepsilon_2=\pm1}
           \varepsilon_1^e\varepsilon_2^e B_{K,w}(\varepsilon_1 x,\varepsilon_2 y),\qquad x,y>0.$$
For even parity the exponential sum gives $4\cos(\pi\alpha/2)\cos(\pi\beta/2)$; for odd parity it gives $-4\sin(\pi\alpha/2)\sin(\pi\beta/2)$. Since $\sin(\pi(\alpha+\beta-1)/2)=-\cos(\pi(\alpha+\beta)/2)$, the corresponding prefactors in (30.8) become respectively
$$
 \frac{\cos(\pi\alpha/2)\cos(\pi\beta/2)}{\cos(\pi(\alpha+\beta)/2)}
   =\tfrac12(1+Q_0),\qquad
 -\frac{\sin(\pi\alpha/2)\sin(\pi\beta/2)}{\cos(\pi(\alpha+\beta)/2)}
   =\tfrac12(1-Q_0),
$$
where $Q_0=\cos(\pi(\alpha-\beta)/2)/\cos(\pi(\alpha+\beta)/2)$. All apparent sine/cosine poles in these formulas are canceled in their products by $\widetilde W$. Put $C_w(x,y)=x^w y^{-w}W(y,x)$. Define $T_{Q_w}$ by Mellin multiplier $Q_w(s,t)$ of (30.1). Noting $Q_w(\beta-w,\alpha+w)=Q_0$, Mellin inversion gives the exact kernel identity
$$\boxed{
 S_{e,w}(x,y)=\tfrac12 x^w y^{-w}
    \left(W(y,x)+(-1)^e (T_{Q_w}W)(y,x)\right).
}\tag{30.9}$$
Both sides have suitable Mellin transforms on the indicated lines, and the right-side multiplier times rational transform has sufficient decay on them for uniqueness. The sign split retains precisely a common ordinary term and a parity-sensitive term. It does not simply annihilate the parity-sensitive data.

## 4. Ordinary correction multiplier in arithmetic variables

There is an explicit radial integral for $T_{Q_w}W$ on rational Mellin-zero weights, useful for assessing support. Write $W=-(\mathcal R+1)V$ as above. Define
$$
V_{\rm rot,w}(u,v)=\frac12\{e^{i\pi w}V(-iu,iv)
                               +e^{-i\pi w}V(iu,-iv)\}.
$$
All rational factors have their only possible finite complex poles at $-1$ in each variable; the quarter-plane rotations avoid them. On these sectors their high vanishing at zero and polynomial decay at infinity persist, by $|1\pm i u|\asymp1+u$ and the analogous bound on intermediate rays. For each Mellin variable in its convergence strip, rotate the positive integration ray by $\pm\pi/2$ using the continuous logarithm in that quadrant; the small/large circular arcs vanish by the endpoint powers. The factors are $e^{\mp i\pi s/2}$, etc., so
$$\widetilde V_{\rm rot,w}(s,t)
=\cos(\pi(s-t+2w)/2)\widetilde V(s,t).$$
The function $-4r^2/(\pi(1+r^2)^2)$ has Mellin transform $-z/\sin(\pi z/2)$ on $-2<\Re z<2$, by the beta integral and the gamma reflection identity. A common radial convolution in $(u,v)$ has multiplier at $s+t$, whereas here $z=s+t-1$; thus the extra factor $r^{-1}$ in the radial Mellin kernel is required. Directly,
$$
-\frac4\pi\int_0^\infty \frac{r^{s+t}}{(1+r^2)^2}dr
    =-\frac{s+t-1}{\sin(\pi(s+t-1)/2)}.
$$
Since $\widetilde W=(s+t-1)\widetilde V$ and the denominator of $Q_w$ is $-\sin(\pi(s+t-1)/2)$, we obtain the exact ordinary correction
$$\boxed{
 (T_{Q_w}W)(u,v)=-\frac4\pi \int_0^\infty
                   \frac{ V_{\rm rot,w}(u/r,v/r)}{(1+r^2)^2}\,dr.
}\tag{30.10}$$
The Mellin verification is in the common strips $-1<\Re(s+t)<3$ and the convergence strips of $V$; analytic continuation with the added zeros is consistent elsewhere. The integral converges directly on positive $u,v$. For a basic rational $V$ with decay exponent $>3$ in each variable, the resulting weight is bounded and satisfies
$$|(T_{Q_w}W)(u,v)|\ll (1+\max(u,v))^{-3}.$$
Indeed put $R=\max(u,v)\ge1$, use $|V_{\rm rot,w}(u/r,v/r)|\ll \min(1,(r/R)^A)$ with $A>3$, and split $r\le R$ and $r>R$. Additional radial Mellin zeros give higher fixed-order power bounds by contour shifts as above, but do not automatically give compact support. For example already $V(u,v)=(1+u)^{-A}(1+v)^{-A}$ at $w=0$ makes the integrand of (30.10) on $u=v>0$ positive, so the resulting correction is strictly negative for every positive diagonal point. It is not supported below the modulus. The rotation/radial convolution is therefore not an operation which keeps the strict arithmetic support used by A20's direct compact test theorem.

## 5. Extending the dual-product algebra to the required finite-order inverse weights

We record the analytic detail needed to avoid applying A28's compact theorem where its hypotheses fail. For any desired fixed power accuracy $q^{-B_0}$ the construction of §2 can choose enough fixed endpoint powers to justify the same dual-product grouping of A28 for $K_w$ at scale $X_{\rm eff}=1$. This is a finite-order extension for this test, not uniformity over arbitrary rational weights.

Take $Y=q^{1+\epsilon}$ with fixed $\epsilon>0$, and use the high-power smoothing $\psi(d)=\exp[-(d/Y)^M]$. Choose $M$ large and a fixed auxiliary Mellin shift $A_{\rm shift}<M$ as in A21 for the desired error; also enlarge $M$ to accommodate a fixed derivative suppression power $H$ below. We keep the smoothed numerator and actual denominator.

**Contour and Poisson legitimacy.** The proof of A21 shifts both reflected denominator contours to $\Re=1+c$ with $c=2\rho$, and bounds smoothing error there by
$X_{\rm eff}^{1+2c}q^{1+2c+o(1)}[(q/Y)^{A_{\rm shift}}+(q/Y)^{2A_{\rm shift}}]$. It applies unchanged because $\widetilde K_w$ has exponential Mellin decay on the whole bounded strip in use, uniformly in $w$, and the nonprincipal numerator L-functions are entire. At $X_{\rm eff}=1$ the error is arbitrary prescribed power-small. Expansion of the smoothed numerators and denominator series on the moved lines is absolutely convergent and Mellin inversion gives the same divisor/congruence expression as A21 with $W$ replaced by $K_w$ and scale 1. Its full arithmetic sum is absolutely convergent: for each $d,e$ the bound (30.6) gives
$\sum_{r,k}|K_w(r/e,k/d)|\ll de$ by comparing the two one-variable tails (with degree $P_0>1$), and the smoothing makes the remaining $d,e$ range summable. With $P_0$ sufficiently large, the function
$d^{-1-w}e^{-1+w}\psi(d)\psi(e)K_w(r/e,k/d)$ extends with sufficiently many continuous derivatives by zero across the axes (large-argument decay of $K_w$), with rapid tails at infinity from smoothing. Standard Poisson summation is valid by absolute convergence of its Fourier series, or by compact smooth cutoffs tending to this function in the requisite integrable derivative norms. Thus the composite unit-lattice calculation of A26/A28 applies, for prime modulus in particular.

**Uniform Fourier regrouping and unsmoothing.** In reciprocal coordinates $x=1/v,y=1/u$, the density for $B_{K,w}$ is
$$ K_w(1/y,1/x)y^{-1+w}x^{-1-w}.$$
For smoothed transforms multiply it by $\psi(kx/Y)\psi(ry/Y)$. From (30.6), ordinary derivatives of any required fixed order are integrable with additional prescribed fixed powers of $x,y,x^{-1},y^{-1}$ once $P_0$ is chosen sufficiently large. For every fixed nonnegative $L_0$, each fixed Euler derivative of $\psi(kx/Y)$ has bound $O(\min(1,(Y/(kx))^{L_0}))$ up to constants (polynomials in $(kx/Y)^M$ are absorbed by the exponential). Use
$$\min(1,(Y/(kx))^{L_0})\le
     \min(1,(Y/k)^{L_0})\max(1,x^{-L_0})$$
and the analogous bound in $y$. Thus for any prescribed fixed orders $J_1,L_0$, the smoothed Fourier transform has bound
$$
 |B^\psi_{K,w;r,k}(\alpha,\beta)|
 \ll (1+|\alpha|+|\beta|)^{-J_1}
       \min(1,(Y/k)^{L_0})\min(1,(Y/r)^{L_0}),
\tag{30.11}$$
choosing $P_0$ larger than the needed moment and derivative orders. This proves absolute regrouping of Fourier indices, unit divisors, and Möbius variables (including when a dual product coordinate is zero), for fixed $q,Y$. The exact centered-axis cancellation of A28 (28.7) remains valid before unsmoothing. 

For any prescribed $H\le M$, each fixed Euler derivative of $\psi(z)-1$ is $O(z^H)$ for $z>0$ (for small $z$, use its order-$M$ zero; for large $z$, the bound is immediate). Decompose the difference of the two smoothing factors and bound one with this estimate and the other by its uniform bounded derivatives. With the reciprocal density having the extra positive and negative moments of sufficiently high finite order, integration by parts then gives
$$
 |B^\psi_{K,w;r,k}(\alpha,\beta)-B_{K,w}(\alpha,\beta)|
 \ll [(k/Y)^H+(r/Y)^H](1+|\alpha|+|\beta|)^{-J_1} .
\tag{30.12}$$
Off the axes, the A28 factor reparametrization gives $k\mid z_1,r\mid z_2$ and dual scale $X_{\rm eff}q=q$. Restrict temporarily to $|z_i|\le q^{1+\nu}$ for $0<\nu<\epsilon$; (30.12) yields the factor $q^{-H(\epsilon-\nu)}$. All divisor multiplicities and sizes there are only polynomial in $q$. The exterior dual-product tails are bounded by (30.11) and the unsmoothed rapid decay, with arbitrary required fixed $J_1$; choose it large enough for the desired power error in the same dyadic sum as A28. For example one may first choose $J_1,H$ larger than $(B_0+C)/\nu$ and $(B_0+C)/(\epsilon-\nu)$ respectively for a sufficiently conservative fixed polynomial-count constant $C$, then $L_0$ for absolute regrouping, $M$ larger than $H$ and the A21 Mellin shift requirement, and finally $P_0$ large enough for all these reciprocal moments and derivatives. The rational test construction in §2 enables these arbitrarily large but **fixed** choices. Thus A28's dual-product formula holds for this prescribed inverse weight with arbitrary fixed precision $O(q^{-B_0})$, not just formally.

In particular, at prime modulus the result is
$$\begin{aligned}
J_q^\vee(1,K_w,w)
=\frac1{q^2}\sum_{z_1,z_2\ne0}
 b_{q,w}(|z_1|)b_{q,-w}(|z_2|)
 B_{K,w}(z_1/q,z_2/q)
 \left[c_q(z_1+z_2)-\frac{c_q(z_1)c_q(z_2)}{\phi(q)}\right]
 +O(q^{-B_0}).
\end{aligned}\tag{30.13}$$
The scale is **the original $q$**, not the dual $q^2$ of A28's compact test at $X=q$. The exact dilation (30.5) caused this change. This formula is rigorous for the finite-order rational inverse weights just constructed; one cannot infer it by assuming the weights remain compact.

## 6. Undoing the inversion returns exactly the original signed arithmetic

For prime $q$, the centered Ramanujan kernel in (30.13) is zero whenever at least one of $z_1,z_2$ is divisible by $q$: $c_q(z)=q-1$ on multiples and $-1$ otherwise, so the two terms then match. Thus only units contribute. For unit positive indices $n,m$ and signs $\varepsilon_1,\varepsilon_2$ the kernel is
$$
\frac{q}{\phi(q)}\sum_{\chi}^*\chi(-1)
                  \chi(\varepsilon_1 n)\overline{\chi(\varepsilon_2 m)}.
$$
This follows from the complete-character orthogonality on units and the exact principal subtraction. For a fixed parity $e$, summing the four signs brings in exactly $S_{e,w}(n/q,m/q)$ of (30.9). The powers in its right side are $(n/q)^w(m/q)^{-w}=(n/m)^w$. Since $n,m$ are units,
$$ n^w b_{q,w}(n)=a_{-w}(n),\qquad
 m^{-w} b_{q,-w}(m)=a_w(m), $$
where $a_{\pm w}$ is the **direct** joint ratio coefficient of A20, by reindexing divisors in the two products. Therefore, multiplying (30.13) by 2 and using (30.9), we obtain
$$\begin{aligned}
2J_q^\vee(1,K_w,w)
={}&\frac1{q\phi}\sum_{\chi}^*
    \sum_{n,m\ {\rm units}}
       a_{-w}(n)a_w(m)\chi(n)\bar\chi(m)\\
 &\quad\times\big[\chi(-1) W(m/q,n/q)
                +(T_{Q_w}W)(m/q,n/q)\big]+O(q^{-B_0}).
\end{aligned}\tag{30.14}$$
Relabel $\chi\leftrightarrow\bar\chi$ to express the two coefficient sums as direct ratio integrals. This is justified by Mellin inversion with the actual direct coefficients: $\Re s,\Re t=2$ gives absolute convergence; moving to $\sigma$ crosses no poles of the actual nonprincipal ratios under GRH. The high finite-strip powers of the tests $W$ and $T_{Q_w}W$ ensure absolute coefficient summability (choose endpoint powers greater than the divisor-coefficient growth) and Mellin integrability. In the latter test $Q_w$'s potential cosine denominator poles during the move are canceled by $P(s+t)$. Consequently
$$\boxed{
2J_q^\vee(1,K_w,w)
   = I_q^{(1)}(q,W,w)+ I_q^{(0)}(q,T_{Q_w}W,w)+O(q^{-B_0}).
}\tag{30.15}$$
This is the arithmetic identity obtained from the actual dual product route with the appropriate inverse weight. Comparing (30.5) shows it is just the integrated functional equation (30.2); in fact the latter gives exact equality for the actual ratio integrals, without the regularization error. The $O(q^{-B_0})$ in (30.15) is only the error of our arithmetic derivation and can be made arbitrarily small by the fixed high-order choices. 

The structural meaning is important:

* For the unweighted compact test, A28–29 exposed true prime correlations at the dual scale $q^2$. Multiplication by the inverse-parity factor and the subsequent gamma cancellation implement the dilation $q$ and make the same arithmetic route run at scale $q$, with direct coefficient factors rather than leaving a new independent easier prime correlation at $q^2$.
* The two pieces supplied by the sign transform are exactly the wanted signed direct test and the ordinary $Q_w$ direct correction. Subtracting the latter is the already-known parity inversion (30.2). No unexplained extra cancellation remains to prove the desired signed term by this algebra alone.
* A20's compact arithmetic support allowed the untwisted direct diagonal computation at $X=q$. The ordinary correction here has the radial transform (30.10), usually noncompact, sometimes with high finite tail decay from additional zeros, but it does **not** automatically eliminate positive congruences outside the diagonal. A compact direct-model estimate cannot simply evaluate this correction after multiplying by $Q_w$.

This consistency with the functional equation is a useful rigorous audit of the proposed shortcut; the obstruction is not a dropped gamma factor.

## 7. Arithmetic aliases and high-order rational approximation

The rational weights used here are not compact. In (30.14), the signed unit projector imposes $m+n\equiv0\bmod q$ and the ordinary projector $m-n\equiv0\bmod q$; after A16-type numerical coefficient extraction these include every positive multiple $kq$ or signed difference of such a multiple, respectively. The dual dilation to scale $q$ does **not** isolate $m+n=q$ automatically. The correction (30.10) generally spreads radial support further. We keep these aliases in the exact identities.

For a compact desired separated boundary test, the high-order rational construction can nonetheless approximate its desired **signed test** with controlled tails, if needed in a conditional transfer. For completeness, let $f_0$ be a fixed smooth compact one-variable test away from zero and infinity. In the variable $x=u/(1+u)\in(0,1)$, the function
$$ f_0(x/(1-x))/[x^J(1-x)^A]$$
extends smoothly by zero near 0 and 1. Approximate it by a polynomial in $C^m([0,1])$ for fixed $m$: uniformly approximate the continuous $m$th derivative and integrate $m$ times matching its endpoint derivatives. Multiplication by $x^J(1-x)^A$ gives precisely a finite rational function of §2, with prescribed high vanishing and decay. Because $u\partial_u=x(1-x)\partial_x$, derivatives up to fixed order $m$ of the error are uniformly small in the weighted norm $(1+u)^A$ (and retain high powers at zero). Use the same construction for $g_0$ and take $A$ with arbitrarily large fixed excess over $m$. Applying $P(-\mathcal R)$ to $(1-u-v)^m f(u)g(v)$ then approximates the corresponding compact polynomial-differential test in a prescribed weighted $C^0$ norm with polynomial tail weights. The compact target preserves the boundary value $f_0g_0$; its rational approximation preserves positivity of the target boundary integral to the desired accuracy.

A15's elementary upper-sieve comparison over all positive multiples of $N$ bounds the error from such a fixed weighted test approximation relative to $N\mathfrak S(N)$ for the von Mangoldt pair sum. It provides a legitimate conditional passage from rational signed tests to a compact boundary target, without pretending the rational weights have no aliases. This observation does not control the complex-rotated correction by approximation on the positive real axis; that correction is instead retained in the exact parity formula (30.15). No test approximation can turn the identity (30.2) into an independent small-error theorem.

## 8. Conclusion and verification

The exact gamma factors **do** cancel in the inverse-reflected reciprocal Fourier Mellin transform. What survives is the elementary trigonometric split (30.9) and a dilation restoring the original arithmetic problem; not a new suppression of its full GRH critical pair plane. The explicit rotation/radial multiplier (30.10) and the rigorous high-order reciprocal test extension show where the noncompact support and aliases enter. This rules out a proposed shortcut using only the compact reflected/direct integrated estimates A20–29. A genuine estimate of the inverse-weighted errors or the equivalent signed arithmetic correlation is still required.

The accompanying finite JS checks the trigonometric split in exact rational parametrizations of sine/cosine, the high-order polynomial boundary identity, and the divisor reindexing $n^w b_{q,w}(n)=a_{-w}(n)$ on the appropriate unit algebra. They do not replace the contour justification, Fourier analysis or a Lean proof. No claim of an actual ratios asymptotic or Goldbach is made.
