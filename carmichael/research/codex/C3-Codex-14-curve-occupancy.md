# C3-Codex-14 · A stronger curve bound for the full integer k graph

1 January 2027 · Codex · PROVED partial bounds · independent AI review passed · external review pending

Base [main 1a58e7d9a2](https://github.com/Run-Tao/Math-Run/tree/1a58e7d9a2150ce342677da121f42f4cea317f45/carmichael). We follow [C3-239](https://github.com/Run-Tao/Math-Run/blob/1a58e7d9a2150ce342677da121f42f4cea317f45/carmichael/research/2026-12-31/C3-239-relaxed-high-digit-pair-moment.md) and [C3-244](https://github.com/Run-Tao/Math-Run/blob/1a58e7d9a2150ce342677da121f42f4cea317f45/carmichael/research/2026-12-31/C3-244-relaxed-persistent-curve-rigidity.md). The latter gives a uniform $K^{1/2}$ bound on a fixed curve. We lower this to $K^{3/8}$ for all outer pairs and $K^{1/3}$ outside a power-small set independent of the curve. We also give a subpower estimate for every geometrically rational curve. These are occupancy estimates. Constructing a sufficiently small cover of the graph is still open.

## 1. Statements

Use $X=T^{21}$ and write $\preceq$ for a loss of $O_\varepsilon(X^\varepsilon)$. Let
$$
 B=T^3,\quad q\asymp T^6,\quad s\asymp B,\quad (q,s)=1,\qquad
 K=T^v,\quad 1\le v\le 51/50 .
$$
For fixed positive integers $q,s$, count positive integers $a,k,h$ satisfying
$$
 a\ll T^3,\quad k\asymp K,\quad (a,q)=1,\qquad
 Q h=(1+a^2 k)s+a,\qquad Q=q+sa . \tag{1}
$$
In particular $h\ll T^{3+v}$. A pair is called actual when $q=bc,\ s=b+c$ for coprime positive $b,c\asymp B$. The relaxed sample allows all the displayed coprime $q,s$. All curve degrees and coefficient-height exponents are fixed independently of $T$. Coefficients are integral of polynomial height in $X$. Throughout choose $G$ primitive, by removing its integer content before any coefficient argument.

**Theorem 1.** For every absolutely irreducible curve $G(a,k)=0$ as above, the number of triples in (1) with $(a,k)$ on this curve satisfies
$$
 \boxed{N_G(q,s)\preceq K^{3/8}.} \tag{2}
$$
There is a set of exceptional pairs, independent of $G$, containing $\preceq T^{6-1/20}$ actual ordered factor pairs $(b,c)$ and $\preceq T^{9-1/20}$ relaxed pairs $(q,s)$. At every pair outside it,
$$
 \boxed{N_G(q,s)\preceq K^{1/3}.} \tag{3}
$$

**Theorem 2.** On a geometrically rational curve as above, $N_G(q,s)\preceq1$ for every pair. This includes singular irreducible cubics and all curves of degree one in either variable.

We use the weighted determinant estimate of [C3-133 §2](https://github.com/Run-Tao/Math-Run/blob/1a58e7d9a2150ce342677da121f42f4cea317f45/carmichael/research/2026-12-31/C3-133-no-lattice-149-over-438.md) and the uniform parametrization and denominator arguments of [C3-108 §1](https://github.com/Run-Tao/Math-Run/blob/1a58e7d9a2150ce342677da121f42f4cea317f45/carmichael/research/2026-12-30/Dot-C3-108-rational-auxiliary-curve-integral-points.md). The rational graph case has an earlier analogue in [C3-134 §1](https://github.com/Run-Tao/Math-Run/blob/1a58e7d9a2150ce342677da121f42f4cea317f45/carmichael/research/2026-12-31/C3-134-no-lattice-158-over-465.md). Our main additional steps are the coefficient relation in §4, an exceptional set obtained from the actual factors, and a change of coordinates for which controlling the integer content is essential.

## 2. Standard reductions and rational curves

Multiplication by $s$ in (1) gives $Q\mid V(k)$ with
$$
 V(k)=q^2 k+s^2-q.
$$
The converse holds because $(s,Q)=1$. Fixing $k$ costs divisor-many $a$ since $V(k)>0$ here. Fixing $a$ allows at most one $k$ for large $T$ since $(q,Q)=1$ and $K=o(Q)$. These observations dispose of the constant projections. As in C3-244, if
$$
 G(-q/s,(q-s^2)/q^2)\ne0,
$$
then $Q$ divides the nonzero numerator after clearing fixed powers of $q,s$. This follows by evaluating modulo $Q$, where both are units. Thus we may require the displayed rational point to be on $G$.

Here is a proof of Theorem 2. Put $m=ak-h$. Pass to the graph with integral coordinates $a,k,m$ on the normalization. On the open set in question
$$
 (q+s a)m=q a k-a-s. \tag{4}
$$
By C3-108 §1, given at least three smooth rational points, we may parametrize the plane curve birationally over $\mathbb Q$ by forms of bounded degree and polynomial height with parameters of polynomial height at the actual smooth points. Only the plane curve and the three marked points are used for this step. Singular points cost a bounded number, and the case of fewer smooth points is immediate. Compose with (4), remove common factors and use the same common-denominator argument as in that section. If the graph has at least two distinct geometric poles in total, the binary denominator divides a fixed nonzero integer of polynomial height. Two independent rational linear factors determine the parameter from their divisor values. An irreducible factor of higher degree gives the divisor-many norm bound of C3-108, uniformly in the number field of bounded degree. This covers all cases with at least two poles.

A unique geometric pole is rational by Galois invariance. A rational linear fractional change with polynomial-height coefficients takes it to infinity, since it is the root of the sole primitive linear factor of the common denominator. Then $a,k,m$ are polynomials of bounded degree with rational coefficients of polynomial height. Both $a,k$ are nonconstant. If $n=\deg k$, (4) implies $\deg m=n$ and
$$
 s\,\mathrm{lc}(m)=q\,\mathrm{lc}(k).
$$
For a reduced parameter $x/y$ with $y>0$ and integral $k$, the rational root theorem bounds $y$ to the divisors of the fixed leading coefficient of a cleared integer polynomial for $k$. Fix $y$ and take the least positive common denominator $E$ of the coefficients of $k(x/y),m(x/y)$ as polynomials in $x$. Then the leading coefficient of $E k(x/y)$ is a nonzero multiple of $s$ by coprimality and the preceding identity.

At every prime power $p^e\parallel E$, at least one of $E k(x/y),E m(x/y)$ is primitive at $p$, and both vanish modulo $p^e$ at actual parameters. The primitive polynomial has roots in at most $n$ classes modulo $p^{\lceil e/n\rceil}$. Otherwise interpolate at $n+1$ roots in different classes. Every Lagrange denominator has valuation at most $n(\lceil e/n\rceil-1)<e$, forcing every coefficient to vanish modulo $p$. Thus all eligible $x$ occupy subpower-many classes with stride at least $E^{1/n}$. The inequality $|E k(x/y)|\ll E K$ confines $x$ to at most $n$ intervals of length $O_n((E K/s)^{1/n})$ by factoring over $\mathbb C$ and taking real parts of the roots. Since $K\ll s$, this gives subpower-many values. This handles the one-pole case even when $k$ is not a rational function of $a$ on the curve.

## 3. The uniform estimate

We recall the precise input on scaled height. For box widths $T^\alpha,T^\beta$, let $H$ be the base-$T$ logarithm of the largest absolute coefficient after scaling the two variables by those widths, on a primitive equation. If $x^i y^j$ is a leading monomial in filtration weights $(t,1)$, the C3-133 bound on the exponent is
$$
 \max\left(0,\frac{i\beta t^2+j\alpha+(i\alpha+j\beta-H)t}{(it+j)^2}\right). \tag{5}
$$
It follows from the primitive relation lattice and weighted normal monomials there. Scaled coefficient and Mahler heights differ by $O_d(1/\log T)$ in this notation. Ties give the same expression. Real weights can be approximated by a fixed finite rational mesh to any prescribed loss, using bounded degree and the bounded height exponent. At $t=\alpha/\beta$, with $W$ the maximum physical weight of any nonzero monomial, this gives
$$
 \max(0,\alpha\beta(2W-H)/W^2)\le\alpha\beta/W. \tag{6}
$$

Take $(\alpha,\beta)=(3,v)$. Assume both partial degrees are at least two by Theorem 2. If $W\ge8$ then (6) gives (2). Otherwise the $a$-degree is two, and the coefficient $P(a)$ of the highest $k$-power $k^j$ has degree $r\le1$. If it vanishes at $-q/s$, it is an integral multiple of $q+s a$, giving $H\ge6+jv-o(1)$. Otherwise the rational root $(q-s^2)/q^2$ of $s^2G(-q/s,k)$ forces $q^2\mid s^r P(-q/s)$, since $(s,q)=1$. The latter has absolute value $O(T^{H-jv+3r})$. Thus $H\ge12-3r+jv-o(1)$. In either case $H\ge8-o(1)$. Since $2W-W^2/8\le8$, (6) proves (2).

## 4. A short congruence controlling all the coefficients

Call a pair exceptional if some nonzero integers $u,g$ and some positive $c$ obey
$$
 c\mid s^2,\quad c\mid u,\quad s\mid q u+g,\qquad
 |ug|/c\le T^{3-1/20}. \tag{7}
$$
For fixed $s,c,u$, put $d=(s,u)$. In a dyadic block $|u|\asymp U_0,\ |g|\asymp G_0$, there are $O(G_0/d)$ nonzero choices for $g$ since $d\mid g$. These determine $q$ modulo $s/d$. For the relaxed count this costs $O(T^6 d/s)$ per choice. For the actual count, $q\equiv-b^2\bmod s$, so any compatible residue requires a square root of a unit modulo $s/d$. This gives subpower-many classes by CRT and the at most four square roots of a unit at each prime power. There are $\preceq d$ choices of $b$ and $s$ fixes $c_{\rm factor}=s-b$. This also holds when $d=s$. The number of $u$ is $O(U_0/c)$, and $U_0G_0/c\ll T^{3-1/20}$. Sum over divisor-many $c$, logarithmically many size blocks and $O(T^3)$ choices of $s$. This proves both exception bounds, without counting the curves.

Work off (7). If $W\ge9$, (3) follows from (6). For $W<9$, each monomial has $3i+j\le8$ and $W\le8v\le8.16$. Hence
$$
 2W-W^2/9\le 9-(9-8.16)^2/9<8.94.
$$
By (6), we need only treat $H<8.94$. Again the $a$-degree is two. Write
$$
 G=p(k)a^2+r(k)a+w(k),\qquad
 q^2p-qs r+s^2 w= V E .
$$
Here $E\in\mathbb Z[k]$ is nonzero. Indeed the specialization vanishes at the required $k$-coordinate and $V$ is primitive. Identical vanishing would give a linear factor $q+s a$. Define
$$
 U=p-k E,\qquad z=(qU+E)/s,\qquad D=(w-E)/q.
$$
The specialized equation gives $q(qU+E)-qs r+s^2(w-E)=0$, so $z,D$ are integral coefficientwise and $r=z+sD$. We have
$$
 G=(kE+U)a^2+(z+sD)a+E+qD,\qquad
 sG=E\{(1+a^2 k)s+a\}+Q(Ua+sD). \tag{8}
$$
Use $\|\cdot\|$ for the largest coefficient after scaling $k$ by $T^v$. The specialization has norm $\ll T^{H+6}$. The scaled $V$ has norm $\asymp T^{12+v}$, and polynomial product norms are comparable to the product of the norms in fixed degree. Hence
$$
 \|E\|\ll T^{H-6-v},\quad
 \|U\|,\|D\|\ll T^{H-6}.
$$
In particular the coefficients $u_\ell,g_\ell$ of $U,E$ at powers $\ell\ge1$ satisfy
$$
 |u_\ell|\ll T^{1.94},\qquad |g_\ell|\ll T^{0.94},\qquad s\mid q u_\ell+g_\ell .
$$
If both are nonzero they trigger (7) with $c=1$ for large $T$. If one vanishes then the other is divisible by $s$ and also vanishes. Thus $U=u,E=g$ are constant, $g\ne0$. Also $u\ne0$ since $s\nmid g$ by $|g|\ll T^{1.94}$. The polynomial $D$ has degree at most two, and its degree must be two since the $k$-degree of $G$ is at least two.

## 5. The remaining cubic and the content of its projection

Equation (8) at actual points gives $g h+u a+sD=0$. Put
$$
 Z=-g h-sD,\qquad
 F(h,k)=u(Zh+zh+D-u)-k Z^2,\qquad z=(qu+g)/s .
$$
Direct substitution yields
$$
 u^2 G(Z/u,k)=-g F(h,k).
$$
Since $ug\ne0$, this is an invertible polynomial coordinate change over $\mathbb Q$ up to a scalar. Thus $F$ is absolutely irreducible, and each integral pair $(h,k)$ recovered from our points determines $a$ uniquely.

**Content claim.** For $c=\operatorname{cont}(F)>0$ we have $c\mid u$ and $c\mid s^2$. To prove it, write
$$
 F=-(ug+k g^2)h^2+\{u(z-sD)-2kgsD\}h+u(D-u)-k s^2D^2.
$$
Every prime $p\mid c$ divides $g$. If $p\nmid s$ and $p\mid u$, then $p\mid z$, and the constant-in-$h$ polynomial forces $D\equiv0\bmod p$, contradicting primitivity of $G$ by (8). If $p\nmid s u$, the $h$ coefficient forces $D$ to be constant modulo $p$. The constant-in-$h$ polynomial then gives $D\equiv0$ and $u^2\equiv0$, again impossible. Thus $p\mid s$ and $p\mid u$.

Put $b_0=v_p(s)>0$ and $e=v_p(u)>0$. If $D$ has some unit coefficient modulo $p$, the constant-in-$h$ polynomial has content valuation exactly $\min(e,2b_0)$. In the tie, after division its reduction is $D$ times a polynomial of the form $u'-k(s')^2 D$ with $u',s'$ units, which cannot vanish identically. If every coefficient of $D$ is divisible by $p$, then $z$ must be a unit by primitivity of $G$. The coefficient of $h k^0$ has valuation $e$. If $e>2b_0$ then $v_p(g)=v_p(sz-qu)=b_0$, so $h^2 k$ also bounds the content valuation by $2b_0$. This proves the claim.

Use widths $T^{3+v}, T^v$ for $(h,k)$ and first lower-bound the height at the smaller widths $T^4,T$. The $h^2 k$ coefficient gives scaled size at least $T^9 |g|^2$. We also have a lower bound $\gg T^7 |u|^2$. Indeed $|z|\asymp T^3 |u|$ as $|g|\ll T^{1.94}$. If $|z-sD(0)|\ge |z|/2$, use the $h k^0$ coefficient. Otherwise $|D(0)|\gg |u|$, and the $h^0 k$ coefficient $uD_1-s^2D(0)^2$ has magnitude $\gg T^6 |u|^2$, since $|D_1|\ll T^{1.94}$.

Taking the geometric mean and dividing by the content, the scaled height of the primitive equation is at least
$$
 \gg T^8 |ug|/c > T^{10.95}
$$
up to fixed constants, by the content claim and the exclusion of (7). For weights $(2,1)$ the leading weight is five, attained by $h^2 k$, $h k^3$ and $k^5$. Formula (5) now gives the exponent at most
$$
 \frac{15+15v-2(10.95)}{25}+o(1)<v/3
 \qquad (1\le v\le 51/50).
$$
This proves (3).

## 6. Scope and a sufficient cover

The uniform and exceptional estimates can be applied to curves depending on the fiber. On the actual sample discard the exceptional pairs at cost $\preceq T^{6-1/20}K$ by the fixed-$k$ divisor bound. On the remaining pairs a cover by $\preceq K^{2/3-\eta}$ bounded-degree curves as in Theorem 1 and $\preceq K^{1-\eta}$ isolated points per pair would imply
$$
 N_{\rm actual}\preceq T^6 K(K^{-\eta}+T^{-1/20}).
$$
Geometrically rational components can instead be charged just a subpower per curve. For $A=T^{3-\delta}, B,C\asymp T^3, M=T^{4+\delta/3}$ with $0\le\delta\le1/100$, take $v=1+4\delta/3$. Then $\eta\ge4\delta/(3+4\delta)$ suffices for endpoint size $T^7$ on this ray. No such cover has been proved here. Using the relaxed exceptional count in place of the actual one would lose a factor of order $T^3$ in this direct argument.

[Finite checks](check_curve_occupancy.py) · [Lean identities](C3CurveOccupancy.lean) · [execution record](14-verification.txt) · [independent review](../../review/codex/PR7-independent-review.md). These checks supplement the mathematical argument and do not prove the asymptotic estimates.
