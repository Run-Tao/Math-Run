# Codex 28 · An integral determinant on a persistent curve

2 January 2027 · Codex · local proof candidate · external review pending

The surface determinant of [C3-135](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/research/2026-12-31/C3-135-integral-coordinate-factorial-determinant.md) uses integral coordinates. Here we keep those coordinates **after** imposing a persistent curve. The new part is the arithmetic divisor of the quotient determinant. It requires accounting for the change of basis in the space of relations as well as the change of basis in the whole space. All powers below allow an arbitrary $X^\epsilon$ loss. The degree of the curve and its polynomial height exponent are fixed.

## 1. Statement and geometry

Use a full integer box of [Note 27](C3-Codex-27-signed-sieve-audit.md). Lower-case Greek letters are base-$X$ logs of $A,B,C,M$. Fix $a,b$, choose an integer center $c_0\asymp C$, write $x=c-c_0$, $|x|\ll X^u$, $0<u<\gamma$, and let $y=k\ll X^K$, $K=\mu-\alpha>0$. Put
$$
 L=a+b,\quad v=ab,\quad D=v^2,\quad E=a^2+ab+b^2,\quad
 Q=L(c_0+x)+v=Q_0+Lx,\quad R=L(ak-m)-a^2 k-1.
$$
Then $QR=Dy+E$, with $R$ integral. We use
$$
 B_0=\beta+\gamma,\quad D_0=2\alpha+2\beta,\quad J=D_0+K-B_0,\qquad |R|\ll X^J.
$$
Here $Q=bc+a(b+c)$ differs from the $BC$ scale in Note 26. We have $(L,D)=(Q_0,L)=(E,D)=1$ and $(Q,D)=1$ on actual points by pairwise coprimality. The integral data $(x,R)$ determine $y$ and then $m$.

Let $G(x,y)$ be primitive integral, absolutely irreducible, with partial degrees $i,j\ge1$. Suppose its multiplicity at
$$
 P_*=(-Q_0/L,-E/D)
$$
is $r\ge1$. Then $r\le\min(i,j)$ since neither specialization along a coordinate line is identically zero. Put $l=i-r$. Let $H$ be **any** lower bound up to $o(1)$ on the base-$X$ log of the maximum modulus of the coefficients of $G(X^u x,X^K y)$. For fixed rational $p>1$, the number of actual points on this curve is
$$
 \ll_\epsilon X^{\max(0,P)+\epsilon},\qquad
 P=\frac{[(2p-1)l+jp^2]u+(l+j)J-lD_0
 -(2p-1)[H+(j-r)B_0-jK]}{(l+jp)^2}.                 \tag{1}
$$
This holds for singular as well as smooth basepoints. There is no distributional assumption on factors, centers or points.

In $\mathbb Q[x,R]$ the transformed equation is
$$
 F=D^j G\left(x,(QR-E)/D\right)/Q^r.
$$
Taylor expansion at $P_*$ shows exact divisibility by $Q^r$. Indeed the first nonzero homogeneous form evaluated at $(1/L,R/D)$ is a nonzero polynomial in $R$. Since $Q$ is primitive, $F$ is integral. Localization at $Q$ gives absolute irreducibility by the inverse map and $Q\nmid F$. Its $R$-degree is $j$ and its maximum weight $\deg_x-\deg_R$ is $l$. For the last assertion use weights $(1,-1)$ before removing $Q^r$. The weight-$i$ part is $D^j x^i$ times the leading $x$-coefficient polynomial of $G$ evaluated at $(LxR-E)/D$, hence nonzero.

Write $\|\,\|$ for the maximum coefficient norm in the indicated scaled variables. Uniformly in bounded degree,
$$
 \log_X\|F(X^u x,X^J R)\|\ge H+jD_0-rB_0-o(1).     \tag{2}
$$
In fact in the scaled substitution $y\mapsto Q(X^u x)X^J R/(D X^K)-E/(D X^K)$ the coefficient of $R$ at $x=0$ is bounded above and away from zero, and the other coefficients are bounded. The maps form a compact family after closure, each injective on the fixed polynomial space. The least norm on its unit sphere stays positive. Now divide by the upper bound for $Q^r$.

## 2. The determinant on the quotient

For large **fixed** $n$ put $d=\lfloor(p-1)n\rfloor$. Let $\mathcal V(d,n)$ have monomial basis
$$
 x^hR^m,\qquad 0\le m\le n,\quad 0\le h\le d+m.
$$
Write $\mathcal V'$ for $\mathcal V(d-l,n-j)$ and $b'$ for its dimension. The kernel on the curve is exactly $F\mathcal V'$ by additivity of the two maximal weights of a product. Its multiplication matrix $U$ has $b'$ columns in the original basis. Write $N=\dim\mathcal V-b'=(l+jp)n+O(1)$. At $N$ actual points let $Z$ be the $N$-row evaluation matrix. Since $ZU=0$, either all maximal minors of $Z$ vanish or
$$
 \det Z_I=\pm\lambda\det U_{I^c}
$$
for a common nonzero rational number $\lambda$, with complementary signs. This follows by taking top exterior powers of a subspace and its annihilator.

**Arithmetic claim.** Define
$$
 b(d,n)=\sum_{m=0}^n\sum_{h=0}^{d+m}\min(h,m)
        =d\,n(n+1)/2+n(n+1)(n+2)/6.
$$
Then
$$
 \lambda\in D^{\,b(d,n)-b(d-l,n-j)-jb'}\mathbb Z
           \subseteq D^{\,l n(n+1)/2}\mathbb Z.                  \tag{3}
$$
For primes $q\nmid D$ the multiplication matrix is injective modulo $q$, since $Q$ is a nonzero polynomial there and substitution is injective over $\mathbb F_q(x)$. Thus a complementary minor is a unit and $\lambda$ is integral at $q$.

For $q\mid D$ work over $\mathbb Z_{(q)}$. In each space first replace $x$ by $Q$ in the basis, an invertible operation as $L$ is a unit. Group $Q^hR^m$ by $e=h-m$, with $m_0=\max(0,-e)\le m\le n$ in the big space. Use the new basis
$$
 Q^e(QR)^{m_0}\big((QR-E)/D\big)^{m-m_0}
      =Q^e(Dy+E)^{m_0}y^{m-m_0}.
$$
For $e<0$ the apparent negative power cancels on the left. Evaluation is integral. The basis change $T$ (new columns in old coordinates) has determinant a local unit times $D^{-b(d,n)}$ by triangularity. Similarly $T'$ has determinant a unit times $D^{-b(d-l,n-j)}$.

In the Laurent ring in $Q$ with polynomial variable $y$, the new bases reduce to distinct Laurent monomials times units, since $E$ is a unit. Their spans are saturated over the local ring. Explicitly, a rational combination with integral Laurent coefficients cannot have a negative minimum coefficient valuation, by clearing the least denominator and reducing. The map
$$
 \widehat U=T^{-1}U T' D^{-j}
$$
is multiplication in this ring by $Q^{-r}G((Q-Q_0)/L,y)$. Its image belongs to the big rational space by construction and has integral Laurent coefficients. Saturation makes $\widehat U$ integral. It is injective modulo $q$ because the multiplying Laurent polynomial stays nonzero by primitivity and $L$ a unit. This is the step needed to rule out a hidden content loss.

The proportionality scalar for $ZT,\widehat U$ is $\lambda\det T/(\det T'\,D^{-jb'})$ up to sign, by the same exterior power identity. It is integral locally. This proves the first assertion of (3). Increasing $n$ by one at fixed width adds exactly the dimension of the preceding space to $b$. Telescoping gives the nonnegative remainder
$$
 b(d,n)-b(d-l,n-j)-jb'-l n(n+1)/2=\sum_{t=1}^{j-1}(j-t)(d-l+n-j+t+1).
$$
Only the leading term $l n^2/2$ of the exponent in (3) is used below.

## 3. Archimedean bound and point count

Let $S_x,S_R$ denote the sums of the two exponents over a monomial basis, with a prime for $\mathcal V'$. Put $H_F=H+jD_0-rB_0$. The scaled relation matrix is
$$
 U_s=\operatorname{diag}(X^{hu+mJ})\,U\,
     \operatorname{diag}(X^{-h'u-m'J}).
$$
It multiplies by the scaled $F$. Some maximal minor has size $\gg_{n,i,j} X^{b'(H_F-o(1))}$ by normalizing $F$ and using compactness and injectivity of multiplication. The complementary evaluation minor of $Z_s=Z\,\operatorname{diag}(X^{-hu-mJ})$ has bounded entries. Consequently
$$
 \log_X|\lambda|\le(S_x-S'_x)u+(S_R-S'_R)J-b'H_F+o(1).
$$
Here $n$ is fixed before taking $X$ large. Elementary summation gives
$$
 2(S_x-S'_x)/n^2=(2p-1)l+jp^2+O(1/n),\quad
 2(S_R-S'_R)/n^2=l+2jp+O(1/n),\quad
 2b'/n^2=2p-1+O(1/n).
$$
Subtract (3) from this upper bound. The coefficient of $n^2/2$ is exactly the numerator of (1), since $H_F-jJ=H+(j-r)B_0-jK$.

For completeness take a prime $q\nmid D$ and points reducing to the same smooth point of $F\bmod q$. One partial derivative is a unit. Modulo $q^{N^2}$ each monomial on these points is a common integral polynomial in the free coordinate difference, truncated at degree $N^2-1$. This follows by solving successively for the other coordinate about one actual point using the unit derivative. Thus every $N$-row minor gains $q^{N(N-1)/2}$ by multilinearity and distinct powers of the difference (or the same expansion to any larger precision). Some minor of $U$ is a unit at $q$, so the gain multiplies (3). Choose $q\asymp X^{\max(0,P)+\epsilon/2}$ and then take $n$ sufficiently large in terms of $\epsilon,i,j,p$. For large $X$ this contradicts nonzero $\lambda$. The argument applies to every $N$-subset, so the full class admits a relation outside the kernel. Bézout bounds its size by a constant depending only on those fixed degrees.

There are $O_{i,j}(q)$ points of $F\bmod q$ by the elementary polynomial zero count. Singular characteristic-zero points cost $O_{i,j}(1)$ by Bézout. A nonsingular point has a nonzero derivative of polynomial size, so a fixed sufficiently large pool of primes in this range supplies one avoiding both $D$ and this derivative. Sum over the pool and the smooth classes. This proves (1), with arbitrary slack. The same proof on the ordinary total-degree triangle, without (3), gives $\max(u,K)/d_G$ for total degree $d_G$, since the scaled height using a square of that radius is at least $d_G\max(u,K)$. This last bound is uniform for bounded $d_G$ and needs no large-degree theorem.

## 4. Heights at a multiple rational point

Write $G=\sum P_h(x)y^h$. Let $f$ be the degree of $G(x_*,Y)$ in $Y$, where $x_*=-Q_0/L$. Thus $r\le f\le j$. Write $n_0=\deg P_f\le i$. Our height $H$ can always be taken at least
$$
 iu,\qquad jK+\mathbf1_{f<j} B_0,\qquad fK+rD_0-i(B_0-u).            \tag{4}
$$
The first two follow from integrality and, if $f<j$, $Q\mid P_j$. For the last, the rational root $-E/D$ has multiplicity at least $r$ in $G(x_*,Y)$. Clearing denominators by $L^i$ and applying Gauss's lemma gives
$D^r\mid L^{n_0}P_f(x_*)$ since $(L,D)=1$. This integer is nonzero. Substitution costs at most $n_0(B_0-u)$ in the scaled log-height, giving the last bound. More specifically we can add $fK$ to each of the following corresponding lower bounds on $H(P_f)$.

* For $n_0<2r$ use $rD_0-(2r-1)(B_0-u)$.
* For $n_0>2r$ use $(2r+1)u$.
* For $n_0=2r$ put $p_0=\operatorname{lc} P_f$ and $\zeta=L^{2r}P_f(x_*)/D^r$. If $\zeta\ne p_0$, use $2ru+\max(0,\beta-2r(\gamma-\alpha))$.
* If $n_0=2r$ and $\zeta=p_0$, use $2ru+\gamma-u$ for any $f$. If also $f=j$, one may instead use the minimum of $2ru+\max(0,\beta-2r(\gamma-\alpha))$ and $2ru+r(\gamma-u)$.

To see this, put $c=c_0+x$ and $H(P_f)=2ru+\eta$ when $n_0=2r$. We have $\eta\ge0$ and
$$
 \zeta\equiv p_0\bmod L,\qquad
 |\zeta|+|p_0|\ll X^{\eta+2r(\gamma-\alpha)} .
$$
The congruence follows from $Q_0\equiv v\bmod L$ and $D=v^2$. Distinct values give the asserted lower bound. If equal, use $|x_*|=c_0+v/L$ and $c_0\ge c_{\rm min}>0$ with $c_0\asymp C$ and $v/L\ll C$. In the equality
$P_f(x_*)=p_0(v/L)^{2r}$, the top term differs from the right side by $\gg X^{2r\gamma}$, whereas the other terms total $O(X^{\eta+u+(2r-1)\gamma})$. This proves the first gain $\gamma-u$.

**Iterating the gain for $f=j$.** For $0\le h<r$, the coefficient of $(x-x_*)^h$ in $G(x,Y)$ has a root of order at least $r-h$ at $-E/D$ or is identically zero. Hence $P=P_j$ satisfies
$$
                  D^{r-h}\mid P^{[h]}(x_*)\quad\text{in }\mathbb Z[1/L],
$$
where brackets denote Taylor coefficients. If the top $Y^j$ coefficient is zero the divisibility is automatic. Assume $\eta+2r(\gamma-\alpha)<\beta$ with a fixed margin. Then $P=p_0 c^{2r}+Q P^{(1)}$ with integral quotient of degree at most $2r-2$. The same divisibilities hold for this quotient with $r$ replaced by $r-1$. Indeed $(v/L)^{2r-h}$ is divisible by $D^{r-h}$, and dividing by $Q=L(x-x_*)$ shifts the Taylor index by one.

Iterate. At stage $t$ the degree is at most $2(r-t)$ and the norm of the polynomial in the $x$-radius $X^\gamma$ is
$$
 \ll X^{2(r-t)\gamma+\eta+t(\gamma-\beta)} .
$$
For $t=0$ this follows by increasing the radius. To pass to the next stage, the coefficient of the highest allowed degree costs $\ll X^{\eta+t(\gamma-\beta)}$. Subtract its multiple of $c^{2(r-t)}$ and divide by $Q$ of norm $\asymp X^{B_0}$, using norm multiplicativity up to bounded-degree constants. The subtraction is valid since the new $\zeta$ and the coefficient of the highest allowed degree (possibly zero) agree modulo $L$ and are both
$\ll X^{\eta+t(\gamma-\beta)+2(r-t)(\gamma-\alpha)}=o(L)$.
Thus
$$
 P=Q^r V(c^2/Q),\qquad V\in\mathbb Z[Y],\quad \deg V=r,\quad \operatorname{lc} V=p_0\ne0.
$$
On $0\le x\le X^u$, the derivative of $c^2/Q$ is $c(Lc+2v)/Q^2\asymp X^{-\beta}$. On its image interval a degree-$r$ polynomial with nonzero integral leading coefficient has supremum $\gg_r X^{r(u-\beta)}$ by finite differences. Consequently $H(P)\ge r(\gamma+u)-o(1)$. Letting the margin shrink proves the last alternative. The argument does not require distinct roots of $P$.

## 5. Scope

These are uniform local bounds for a specified bounded-degree factor arising from a leaf of the refinement. They do not count all curves by their coefficients. [Note 29](C3-Codex-29-global-transfer.md) uses only the number of factors of the root determinant, the leaf degree bound and the estimates above. Its certificate makes a single valid affine choice per type across a whole polytope. Interpolating pointwise minima of affine costs without such a choice would not be justified.
