# Codex 38 · Short multiplier intervals in genuine fibres

2 January 2027. Proof candidate using the integral determinant and refinement of [Notes 28–29](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-29-global-transfer.md), the leading column of [Note 30](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-30-lattice-height-transfer.md), and the transposed graph of [C3-487](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-487-transposed-fixed-row-integral-quotient-fibre.md). The finite certificate is separate from those analytic inputs. The full separated moment and the global endpoint remain open.

## 1. Result

Take $X=Z^{99}$ and positive integer solutions
$$
 k a b c=m(ab+ac+bc)+a+b+c,\qquad
 a\asymp Z^{13},\ b\asymp Z^{15},\ c\asymp Z^{17},\ m\asymp Z^{18}
$$
with $a,b,c$ pairwise coprime. Extra positive restrictions are allowed. Write $\preceq$ for a bound allowing $Z^\epsilon$ for every $\epsilon>0$. All pairs and triples below are ordered, with distinct neighbours on the same actual $(b,c)$ fibre. Define
$$
 \kappa_*=\frac{85-5\sqrt{247}}3=2.13961059\ldots.
$$
Then
$$
 \#\{|k_2-k_1|\ll Z^{\kappa_*}\}\preceq Z^{34},\qquad
 \#\{\max_{i,j}|k_i-k_j|\ll Z^{\kappa_*}\}\preceq Z^{35}.        \tag{1}
$$
The bounds include all mutual label gcds. At $\kappa=213/100$ the two exponents can be lowered to $33+9501/9575$ and $33+2(9501/9575)$ respectively. The latter choice has strict margins in the transfer. Section 6 explains how a single close pair can be excluded in the dense-fibre reduction of [Note 31](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-31-near-triple-transfer.md). The proof needs the two individual full equations and gives no estimate on the larger C3-543 projection.

## 2. The surface in a short interval

Write $q=bc,\ s=b+c,\ Q=q+sa,\ D=q^2,\ E=s^2-q$. The full equation gives
$$
 R=(qm+s)/a=qk-sm-1\in\mathbb Z,\qquad QR=Dk+E.
$$
Use logarithms to base $Z$. Put $u=13,\ B_0=32,\ D_0=64,\ K=5,\ J=37,\ \gamma=17$, so $a\asymp Z^u,\ Q\asymp Z^{B_0},\ D\asymp Z^{D_0},\ k\asymp Z^K,\ R\asymp Z^J,\ s\asymp Z^\gamma$. The horizontal coordinate is simply $a$ throughout the dyad. Choose an integer $k_0\asymp Z^K$ and restrict
$$
 y=k-k_0,\quad |y|\ll Z^\kappa,\qquad
 \sigma=K-\kappa,\qquad N_0=Dk_0+E,\qquad
 U=1-QR/N_0=-Dy/N_0.
$$
We use $2.13\le\kappa\le2.14$. In particular $|U|\ll Z^{-\sigma}$. The shifted relation is $QR=Dy+N_0$, where $(N_0,D)=(Q,D)=(s,D)=1$.

In the integral space $\mathcal V(d,n)$ with basis $a^hR^m$, $0\le m\le n,\ 0\le h\le d+m$, make the change
$$
             a^h R^m\longmapsto a^h R^m U^{n-m}.              \tag{2}
$$
Here the monomial index $m$ is local to the determinant. A term raising the $R$ degree by $t$ raises the $a$ degree by at most $t$. Thus this is a rational triangular basis change with determinant one, even for growing $n$. The full square evaluation determinant is unchanged. We apply all arithmetic divisibilities to its original integral form.

Take $d=\lfloor\theta n\rfloor$. Define
$$
 c_x=(\theta^2+\theta+1/3)/2,\quad
 c_D=\theta/2+1/6,\quad c_f=c_x+c_D.
$$
The saving from (2) in log size is $\sigma b(d,n)+O(n^3/\log Z)$, where
$$
 b(d,n)=\sum_{m=0}^n(d+m+1)(n-m)
       =d n(n+1)/2+n(n+1)(n+2)/6.
$$
The error allows fixed constants in the support. The arithmetic divisor $D^{b(d,n)}$ and the independent step factorials in [Note 29 §2](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-29-global-transfer.md) are unchanged. In particular the archimedean bounds use the actual large $R$ scale and (2) simultaneously. The resulting root exponent is
$$
 R_s=\max\left(0,\frac{c_x u+(\theta/2+1/3)J-c_D(D_0+\sigma)}{c_f}\right). \tag{3}
$$
Indeed the coefficient of $n^3$ in the upper log after removing $D^{b(d,n)}$ is the numerator, and the factorial and common-class divisor has main log $c_f n^3\log_Z(n M_0)$ at refinement modulus $M_0$ coprime to $D$. All lower order terms are absorbed by the same arbitrary slack as in Note 29. Rank deficiency can be used in the original integral basis. The bounded-degree leaf equations have polynomial height by minors.

The refinement gives $\preceq Z^{2R_s}$ points charged at a first missing factor and $\preceq Z^{R_s}$ surviving bounded-degree factors. For clarity, at successive products $M_i$ of small primes of scale $Z^\xi$ avoiding $D$, the degrees are $O(1+Z^{R_s+O(\xi)}/M_i)$ and there are at most $M_i^2$ classes. Bézout between parent and child at the first absence costs the product of these two degrees per child class. One takes a fixed number of levels to reach bounded degree, and then lets the slack tend to zero as in Note 29. The substitution $R=(Dy+N_0)/Q$ is birational off $Q=0$ and always valid on our points.

## 3. The curve determinant after the same change

For a primitive absolutely irreducible integral factor $G(a,y)$ of bounded partial degrees $i,j\ge1$ with multiplicity $r\ge1$ at
$$
          (a_*,y_*)=(-q/s,-N_0/D)
$$
put $\ell=i-r$, $1\le r\le\min(i,j)$, and $H=\log_Z\|G(Z^u x,Z^\kappa z)\|$, using the maximum coefficient norm. Write
$$
 F(a,R)=D^j G(a,(QR-N_0)/D)/Q^r .
$$
As in [Note 28 §§1–2](https://github.com/Run-Tao/Math-Run/blob/e78b53f994165ac4002bd9a1bc14e677763a416b/carmichael/research/codex/C3-Codex-28-integral-curve-quotient.md), $F$ is integral with maximal $R$ degree $j$ and maximal weight $\deg_a-\deg_R$ equal to $\ell$. That argument uses $(s,D)=(N_0,D)=1$. With $d=\lfloor(p-1)n\rfloor,\ p>1$ fixed and $n$ sufficiently large and fixed, the kernel on the curve is $F\mathcal V(d-\ell,n-j)$ in $\mathcal V(d,n)$. The dimension of the quotient is $(\ell+jp)n+O(1)$. The common rational proportionality factor between complementary evaluation and multiplication minors has arithmetic divisor $D^{\ell n(n+1)/2}$ by Note 28 (3). This remains true after applying (2) in both spaces, since each basis determinant is one. In particular the arithmetic step does not require the new columns individually to be integral.

A vector in the big space now represents $U^n f(a,T)$, where $T=R/U$. Work with this identity in the rational function field. At a point with $U=0$ evaluate the polynomial columns (2) directly. The transformed multiplication polynomial is
$$
 (1+QT/N_0)^j F\left(a,T/(1+QT/N_0)\right).
$$
Give column $(h,m)$ weight $hu+mJ-(n-m)\sigma$ and use $n-j$ in the smaller space. The scaled multiplication matrix is multiplication by the last polynomial times $Z^{-j\sigma}$ at $a=Z^u x,\ T=Z^{J+\sigma}t$. To bound its norm from below write $G=\sum_h P_h(a)y^h$. The scaled polynomial equals
$$
 \frac{D^j}{Q^r}\sum_{h=0}^j
 P_h(a) Z^{h\kappa}
 \left(\frac{-N_0}{D Z^K}\right)^h
 \left(Z^{-\sigma}+\frac{Q Z^J}{N_0}t\right)^{j-h}.           \tag{4}
$$
The coefficient map inside the sum has uniformly bounded inverse on its image in fixed degree. Indeed the two normalized factors $N_0/(D Z^K)$ and $Q(0) Z^J/N_0$ are bounded above and away from zero. The remaining coefficients are bounded, and every limiting map is injective by successive powers of $t$. Divide by the upper norm bound for $Q^r$ to get the scaled log height $H+jD_0-rB_0-o(1)$. The compactness argument for a large multiplication minor in Note 28 §3 now applies. This step accounts for the change of basis of the relations as well as that of the evaluations.

Relative to the original column sums we have subtracted
$$
 \sigma\{b(d,n)-b(d-\ell,n-j)\}
 =\sigma(\ell+(2p-1)j)n^2/2+O(n).
$$
The unchanged arithmetic lower bound and the smooth-point prime argument of Note 28 §3 therefore give $\preceq Z^{\max(0,P)}$ points on this curve, where
$$
 P=\frac{[(2p-1)\ell+jp^2]u+(\ell+j)J-\ell D_0-\ell\sigma
        -(2p-1)[H+(j-r)B_0-j\kappa]}{(\ell+jp)^2}.           \tag{5}
$$
For the prime argument the extra divisibility of evaluation minors and the unit minor of multiplication can first be taken in the original integral spaces. This gives the extra valuation of the same proportionality factor as above.

## 4. Two exceptional sets for each fixed centre

Put $f=\deg_y G(a_*,y)$. The shifted root still has denominator $D$ in lowest terms. The bounds of Note 28 (4) and Note 30 (3) give, up to $o(1)$,
$$
 \begin{split}
 H&\ge\max\{iu,\ j\kappa+\mathbf1_{f<j}B_0,\ f\kappa+rD_0-i(B_0-u)\},\\
 H&\ge j\kappa+\min\{2B_0,\ B_0+2(r-1)u,\
                  B_0+(r-1)D_0-(2r-3)(B_0-u)\}
                  \qquad(f<j,\ r\ge2).
 \end{split}                                                   \tag{6}
$$
Indeed the nonzero specialized column has $D^r\mid s^i P_f(a_*)$, and $\log_Z |a_*|=15+o(1)$. If $f<j$, $Q\mid P_j$. For $Q$ occurring just once, its quotient of degree $e$ has nonzero evaluation at $a_*$ divisible by $D^{r-1}$ after multiplying by $s^e$. Use the leading coefficient for $e\ge2r-2$ and this evaluation for $e\le2r-3$. A second $Q$ already pays $2B_0$.

Write $T_0(y)=[a^i]G(a,y)$, homogenized to degree $j$ when indicated. Let
$$
 \Lambda=\{(w,v)\in\mathbb Z^2:q(w+k_0v)\equiv v\bmod s\},\qquad
 \rho=(\gamma+\kappa)/2 .
$$
For every vector in this lattice $s^r\mid T_0^{\rm hom}(w,v)$. To see this, for $h<r$ the coefficient of $(y-y_*)^h$ is divisible as a polynomial by $Q^{r-h}$. The quotient is integral locally at primes of $s$ by primitivity of $Q$ there, so its product's $a^i$ coefficient is a multiple of $s^{r-h}$ locally. Now $y_*\equiv1/q-k_0\bmod s$. Expand in $w-y_*v$ as in Note 30 §1.

**First exception.** Exclude physical pairs with a nonzero lattice vector of length $\max(|w|,Z^\kappa|v|)\le Z^{\rho-4}$. There are $\preceq Z^{24}$ such pairs for each centre. Indeed $s$ divides
$$
                     b^2(w+k_0v)+v
$$
since $q\equiv-b^2\bmod s$. This integer cannot vanish for a nonzero vector since $|v|<b^2$. Fix $b,w,v$ and use the divisor bound, at cost $Z^{15+2\rho-8-\kappa}=Z^{24}$. Both coordinate ranges have positive exponents.

On the complement a reduced basis of the scaled lattice has lengths $\ll Z^{\rho+4}$ by its covolume $sZ^\kappa$. For instance extend a shortest vector, whose length is $\ll Z^\rho$ by pigeonholing, and reduce the parallel component of the second. Among the first plus $0,\ldots,j$ times the second there is a nonzero homogeneous evaluation. It is at least $s^r$ in absolute value and $\ll Z^{H-iu-j\kappa+j(\rho+4)}$ by coefficients. Hence
$$
                  H\ge iu+r\gamma-j(\gamma-\kappa)/2-4j-o(1).  \tag{7}
$$

**Second exception.** When $i=j=2$ we may also require
$$
                         H\ge 2u+2\kappa+1.                     \tag{8}
$$
If this fails write $T_0(y)=t_0+t_1y+t_2y^2$. The three integer coefficients have bounds $|t_h|\le Z^{(2-h)\kappa+1}$. Since $r\ge1$, $s$ divides
$$
             \sum_{h=0}^2 t_h(-b^2)^{2-h}(1+k_0b^2)^h .
$$
This follows by testing the homogeneous congruence at $(w,v)=(1-k_0 q,q)$ and reducing $q$ modulo $s$. The displayed integer is nonzero. Otherwise the nonzero $T_0$ would have the rational root $-k_0-1/b^2$, whose reduced denominator $b^2$ exceeds every coefficient bound. Fix $b$ and the three coefficients and use divisors for $s$. Thus all possible failures of (8) together cost $\preceq Z^{18+3\kappa}$ pairs per centre, without counting curves or assuming the two exceptions independent.

## 5. Exponents

A block is good if neither exception occurs. For each good block take $p=7/4$ in (5). For all $1\le i<27,\ 2\le j<27,\ 1\le r\le\min(i,j)$ apply (6)–(8), taking $f=r$ for the weaker case $f<j$. This covers more than the total degrees below 27. The [exact certificate](check_short_k_transfer.py) checks 12,025 cases. All lower bounds for $H$ have slopes in $[0,j]$ in $\kappa$. Thus the upper bound for (5) is nondecreasing, and at $\kappa=107/50$ its maximum is
$$
                 10287/21025 < 49/100
$$
from $(i,j,r,f)=(4,3,2,3)$. For bounded total degree at least 27, Note 28 §3 gives $13/27<49/100$.

The other cases have divisor or constant cost as in Note 29 §3. For fixed $a$ the residue $m\equiv-\bar a-\bar s\bmod q$ is unique in the interval, and for fixed $k$ use $Q\mid Dk+E>0$. Non-rational absolute factors meet a distinct conjugate. If $G(a_*,y_*)\ne0$, substitute $a=(Q-q)/s,\ y=(QR-N_0)/D$ and clear denominators to see $Q$ dividing a fixed nonzero integer. For $j=1$ a nonconstant denominator gives a nonzero resultant by irreducibility. A graph $P(a)+d_0 y=0$ through the basepoint has $D\mid d_0$ and $s\mid\operatorname{lc}(P)$. The interpolation stride of Note 29 is at least $|d_0|^{1/\deg P}$ up to subpower-many classes. The real intervals each have length $O((|d_0|Z^\kappa/|\operatorname{lc}(P)|)^{1/\deg P})$, so $\kappa<\gamma$ suffices.

Consequently each good block costs $\preceq Z^{R_s+\max(R_s,49/100)}$. In (3) the condition $R_s\le1/2$ with $z=3\theta+1$ is
$$
               \kappa\le (170-25z-247/z)/6 .
$$
The maximum is $\kappa_*$ at $z=\sqrt{247}/5$. One can use this fixed real shape in the floor defining $d$, or approach it by rationals with arbitrarily small slack. Thus the block costs $\preceq Z$ at $\kappa_*$. At $\kappa=213/100$ take $\theta=5/7$, obtaining $R_s=9501/19150$ and block exponent $9501/9575$. The maximum here concerns (3) with $u=13$ and this particular surface budget.

To sum blocks, take a grid of $O(Z^{5-\kappa})$ integer centres spaced by $\asymp Z^\kappa$ across the $k$ range. Enlarge each interval by a fixed factor so each tuple in (1) fits in a single enlarged interval, and each vertex occurs in $O(1)$ enlarged intervals. The number of true vertices is $\preceq Z^{33}$ by fixing $a,b,k$ and using
$$
          ab+(a+b)c\mid (ab)^2 k+a^2+ab+b^2 .
$$
Hence the good pair and triple counts cost $Z^{33}$ times the first or second power of the good block bound, up to subpowers. In every exceptional block there are $\preceq Z^\kappa$ neighbours by the fixed-$k$ divisor bound. For $j'=1,2,3$ the totals there cost
$$
 \preceq Z^{\max(24,18+3\kappa)+5-\kappa+j'\kappa}
 \le Z^{29.42},\ Z^{31.56},\ Z^{33.70}
$$
respectively, using the upper endpoint $2.14$. This proves (1) and both strict variants.

## 6. Transfer with simultaneous separations

In the reduction of Note 31 one may impose in addition $|k_i-k_j|>Z^{\kappa_*}$ on **all three** pairs in the residual third moment. Remove every vertex in an exceptional enlarged block at total cost $\preceq Z^{29.42}$. In each remaining fibre with $n$ neighbours every vertex has $\preceq Z$ neighbours with close $k$, by the good block bound and bounded overlap. Hence at most $\preceq nZ$ ordered pairs have close $k$. Use the same large-fibre argument as in Note 31, increasing its fixed size cutoff so that fewer than $n^2/20$ ordered pairs have close $k$. The smaller fibres cost $\preceq Z^{32}Z=Z^{33}$. The individual and high-gcd deletions apply to the remaining subset. In large light-gcd fibres the three pair exclusions together remove at most $9n^3/20$ triples. Collinear triples cost $\preceq n^2$ by the primitive-direction divisor argument of Note 31. A positive proportion therefore survives. Hölder gives the same transfer to the restricted moment.

This argument applies to any additional near-label rule with a uniform $\preceq Z$ bound on the number of excluded partners at a vertex, by adjusting the fixed cutoffs in the union bound. The strict choice $213/100$ also persists in a neighbourhood of the cap by the strict finite margins, using the local exponents and the actual total vertex and fibre counts as in Note 31. No claim is made that all triples having just one close pair satisfy the diameter estimate (1). The remaining separated target is still $\preceq Z^{35}$ at the cap.
