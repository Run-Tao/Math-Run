# C3-Codex-09 · A polynomial test on one edge with a quantitative large-divisor bound

31 December 2026 · Codex · PROVED · independently checked by an AI reviewer · critical neighborhood, restricted sector

This extends [Antigravity R3 Track B, Theorem 2](https://github.com/Run-Tao/Math-Run/blob/41306cbe5321635869aac0f77eb292f60dd39e26/carmichael/research/antigravity_r3/Antigravity-R3-Farey-Mixed.md) at 41306cbe53. We retain its projection and line idea, use the fixed-vertex lattice of [C3-103, §3](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-103-unified-effective-mixed-norm-product.md) directly for large divisors, and average the simultaneous bad primes. The baseline is 089d90749c. See also [Codex-06, §2](C3-Codex-06-gap-residue-products.md) on quadratic roots and [the audit](../../review/codex/PR8-edge-and-energy-audit.md).

## 1. Statement

As usual put $X=T^{35}$. Count positive integer solutions
$$
 kabc=m(ab+ac+bc)+a+b+c,\qquad a<b<c,\qquad
 (a,b)=(b,c)=(c,a)=1,\qquad (a,b,c,m)\asymp(T^4,T^5,T^5,T^7).
$$
Use
$$
 h=ak-m,\quad t=1+a^2k,\quad p_0=am+1=t-ah,\quad
 s=b+c,\quad Q=bc+as,\quad U=hb-p_0,\quad V=hc-p_0.
$$
Then $k\ll T^3$, $h\asymp T^6$. The equation gives $hQ=ts+a$ and
$$
 cU=p_0 b+a,\qquad sU=hb^2+a,\qquad
 UQ=R(b),\quad R(Z)=tZ^2+aZ+a^2,\qquad
 UV=p_0^2+ah>0. \tag{1}
$$
In particular $U,V>0$, $(U,abh)=1$ and $(Q,a^2s)=1$. For $(U,abh)=1$, use $(h,p_0)=1$ from $hbc=p_0s+a$ and $p_0=1+am$ (a common prime would divide $a$), then (1). Fixed $a,k,b$ or $a,k,h$ leaves $O_\varepsilon(T^\varepsilon)$ completions by (1).

**Theorem.** Let $F\in\mathbb Z[B,C]$ be a nonzero polynomial of degree at most a fixed $D$ and coefficient height at most $T^{C_0}$ for fixed $C_0$. It can be chosen anew for each $T$, independently of the counted tuple. Assume that as a polynomial in $C$ over $\mathbb Q(B)$ it is either constant or squarefree. For $0<\eta\le2$,
$$
 \boxed{\#\{(U,F(b,c))\ge T^{1+\eta}\}
       \ll_{\varepsilon,D,C_0,\eta} T^{12-\eta/2+\varepsilon}.} \tag{2}
$$
The constant may also depend on the box constants and a fixed positive multiplier on the threshold. There is a symmetric statement for $V$ with $b,c$ exchanged. In particular both apply to any nonzero squarefree polynomial in $\mathbb Q[B,C]$ with integral coefficients and the stated size constraints. The convention $(U,0)=U$ is included.

For $F=(C-B)\prod_i(\lambda_i B+\mu_i C)$ with fixed pairwise nonproportional primitive forms and $\lambda_i+\mu_i\ne0$, one obtains the Antigravity threshold for
$$
 P_U=g\prod_i (U,\lambda_i b+\mu_i c),\qquad g=(U,V).
$$
Indeed $(U,c-b)=g$ since $V-U=h(c-b)$ and $(U,h)=1$. The factors of $P_U$ have pairwise gcd's bounded by the fixed nonzero coefficient determinants by $(b,c)=1$. Their lcm divides $(U,F(b,c))$ and is $\gg P_U$. The theorem also permits nonlinear tests such as $C^2+B C+B^3+1$ and tests shared across a whole box with coefficients growing as a power of $T$. We make no claim for arbitrary repeated factors.

## 2. Large witnesses and zero values

Fix $b,c$ and a positive integer $r\mid U$. By (1),
$$
 a+h b^2\equiv0\pmod{sr}.
$$
This has index $sr$ in the $(a,h)$ plane with no coprimality assumption on $s,r$. The number of actual solutions at these fixed parameters is
$$
 \ll_\varepsilon T^\varepsilon(1+T^5/r). \tag{3}
$$
If differences of actual points span the plane, the scaled lattice in coordinates $(a/T^4,h/T^6)$ has two independent bounded vectors and covolume $sr/T^{10}$. The number of points in a bounded box is $O(T^{10}/(sr))$ by two-dimensional lattice counting. Equivalently, triangulate the convex hull using all the points. Each nondegenerate triangle has area at least half the scaled covolume.

If the points lie on a line and there are at least two, take its primitive direction $(u,v)$ and put $J=uh-va$. When $u\ne0$, the original equation gives $a\mid hbc-s$, so $a\mid bcJ-us$. This integer is nonzero since $(bc,s)=1$ and $0<|u|\ll T^4\ll bc$. Its size is polynomial, so divisor-many $a$ suffice and each fixes $h$. For $u=0$ the equation $hQ\equiv s+a\bmod a^2s$ and $(Q,a^2s)=1$ fix $h$ in a single residue class of modulus $\asymp T^{13}$. In all cases $a,b,c,h$ fix $k$ and $m$.

A nonzero bounded-degree polynomial has $O_D(T^5)$ zeros in the $(b,c)$ box by the elementary polynomial zero bound. These cost $O_\varepsilon(T^{10+\varepsilon})$ by (3) with $r=1$. Otherwise take $r=(U,F(b,c))$ and use the divisor bound for $F(b,c)$. For $r\ge T^4$, (3) gives a total of $O_\varepsilon(T^{11+\varepsilon})$. This proves the entire upper tail required for (2), also at $\eta=2$.

## 3. Two-dimensional projection for $r\asymp Y\le T^4$

Fix $a,k$. We bound the number for $r\mid U,\ r\mid F(b,c)$, with no demand that this be the largest divisor. Throughout $r$ is coprime to $a,b,h$ on occupied classes. By (1), modulo $r$ we have
$$
 R(b)\equiv0,\qquad hb^2\equiv-a,\qquad F(b,c)\equiv0. \tag{4}
$$
Fix an occupied residue triple $(b,c,h)\bmod r$, choosing one actual representative $(b_*,c_*,h_*)$. Set $b=b_*+ri$, $c=c_*+rj$, $h=h_*+rl$. Expand $hQ-ts-a$ modulo $r^2$ and use $r\mid U_*$. The projected condition is
$$
 V_* i+ Q_*l\equiv0\pmod r,\qquad
 e=(r,V_*,Q_*). \tag{5}
$$
Its index in $(i,l)$ is $r/e$. Since $V_*-U_*=h_*(c_*-b_*)$, we have $e\mid c_*-b_*$. Reducing $Q_*$ modulo $e$ gives $e\mid b_*+2a$. Now $h_*Q_*=ts_*+a$ implies
$$
 e\mid \Delta,\qquad \Delta=4t-1=4a^2k+3. \tag{6}
$$
Scaling $(i,l)$ by $(r/T^5,r/T^6)$ gives covolume $r^3/(eT^{11})$. The box meets
$$
 O(1+\sqrt{eT^{11}/r^3}) \tag{7}
$$
parallel lattice lines. In fact the shortest nonzero vector has length at most a constant times the square root of the covolume, and the line spacing along its direction is the covolume divided by that length.

Each line contains $O_\varepsilon(T^\varepsilon)$ actual points. For at least two points write $(b,h)=(b_0,h_0)+z(u,v)$ along their primitive integral direction of polynomial height. The cases $uv=0$ follow immediately from (1). Otherwise
$$
 U=h(a+b)-t,\quad L=tb+a^2h+a(1-t),\quad
 L=(c+a)U,\quad (a+b)L-a^2 U=R(b).
$$
The polynomial $U(z)$ is quadratic and $L(z)$ is affine, strictly positive at the anchor. If constant, $L$ itself gives divisor-many values for $U$. If nonconstant, its real zero cannot be a zero of $U$ because $R(b)$ has negative discriminant. Thus $U(z)$ divides the nonzero integer $\operatorname{Res}_z(U,L)$ at every actual $z$ by the integral resultant identity. This resultant has polynomial height. There are at most two $z$ per value of $U$, and $c$ is fixed by (1). This proves the line bound.

## 4. Simultaneous bad primes

The next point is to average the square-root weight in (7) even when the test in $c$ has multiple roots in some residue fields. Put
$$
 K(B)=
 \begin{cases}
 F(B), & \deg_C F=0,\\
 \operatorname{lc}_C(F)\operatorname{disc}_C(F), & \deg_C F>0 ,
 \end{cases}
$$
using discriminant 1 in degree one. This is a nonzero integral polynomial of bounded degree and polynomial height. Set
$$
 L_a=K(-2a),\qquad J_{a,k}=\operatorname{Res}_B(R,K).
$$
We may discard $L_a=0$ at a total cost $O_\varepsilon(T^{8+\varepsilon})$ by fixing $a,k,b$, since only $O_D(1)$ values of $a$ occur. At each remaining $a$, at most $O_D(1)$ choices of $k$ have $J_{a,k}=0$. Indeed any shared complex root of $K$ and $R$ is nonzero and fixes $k$ uniquely. These cost $O_\varepsilon(T^{9+\varepsilon})$ in total. Otherwise $|J_{a,k}|,|L_a|,\Delta\le T^{O_{D,C_0}(1)}$.

Fix a remaining base pair. Call a prime bad if it divides $J_{a,k}$. A crucial implication at primes coprime to $a$ is
$$
 p\mid J_{a,k},\quad p\mid\Delta
     \quad\Longrightarrow\quad p\mid L_a. \tag{8}
$$
Indeed $p$ is odd and $4R(B)=(B+2a)^2+\Delta B^2$. The leading coefficient of $R$ stays a unit. Reducing the resultant by its root formula shows $K(-2a)=0\bmod p$, even when the degree of $K$ drops. The case of constant $K$ obeys the same formula.

Split $r=uv$ where $u$ has no bad primes and $v$ is supported on bad primes. For $r$ coprime to $a$ the population of roots $b\bmod r$ of $R$ is
$$
 \ll_\varepsilon T^\varepsilon\sqrt{(r,\Delta)}. \tag{9}
$$
At odd primes with $t$ a unit, completion of the square has discriminant $-a^2\Delta$. Modulo $p^i$ there are at most $p^{\lfloor i/2\rfloor}$ roots of zero. For discriminant valuation $2f<i$ there are at most two unit square roots after removing $p^{2f}$ and at most $p^f$ lifts each. A smaller odd valuation gives none. When $p\mid t$ the linear derivative is a unit. At 2 the derivative is odd, giving at most two simple roots and unique lifts. CRT gives (9).

Let $W(r)$ be the sum of $\sqrt e$ over occupied triples in (4), using their actual $e$ from (5). For fixed $b$ the $h$ residue is fixed. At primes of $u$, $K(b)$ is a unit by the resultant identity. Thus there are at most $\max(1,D)$ choices for $c$ per prime power by simple-root lifting, or no solutions in the constant case. By (6) and (9) this part costs $\ll_\varepsilon T^\varepsilon(u,\Delta)$ including its $b$ roots. At primes of $v$ allow every $c$ and use $e\mid c-b$ instead. For each $b$ we have
$$
 \sum_{c\bmod v}\sqrt{(v,c-b)}
 \le v\sum_{d\mid v}d^{-1/2}\le v\tau(v).
$$
Consequently
$$
 W(uv)\ll_\varepsilon T^\varepsilon (u,\Delta)\,v\sqrt{(v,\Delta)}. \tag{10}
$$
This upper bound uses a product of enlarged local sets. It needs no independence of the occupied triples.

We use the elementary fact that the number of $n\le T^C$ supported on the primes of a fixed nonzero $Z$ with $|Z|\le T^{C'}$ is $O_{\varepsilon,C,C'}(T^\varepsilon)$ uniformly. For every fixed $\sigma>0$ it is at most $T^{C\sigma}\prod_{p\mid Z}(1-p^{-\sigma})^{-1}$. The product is $T^{o(1)}$ since the number of distinct prime factors is $O(\log T/\log\log T)$ by comparison with a factorial. Take $\sigma$ small.

Sum first over $u\le 2Y/v$, using $\sum_{u\le Z}(u,\Delta)\le Z\tau(\Delta)$. The factor $v$ cancels. Only $T^{o(1)}$ possible $v$ remain per base pair by the preceding fact with $Z=J_{a,k}$. For each such $v$, $d=(v,\Delta)$ has prime support in $L_a$ by (8) and $d\le 2Y$. We take an upper bound independent of the bad-prime set varying with $k$:
$$
 \sum_{r\asymp Y} W(r)
 \ll_\varepsilon T^\varepsilon Y
 \sum_{\substack{d\le 2Y,\ d\mid\Delta,\ (d,2a)=1\\ \operatorname{rad}(d)\mid L_a}}\sqrt d . \tag{11}
$$
Here $W(r)=0$ for $(r,a)>1$. Every $d$ coming from an occupied modulus is coprime to $2a$, which justifies retaining this restriction.

Now sum (11) over $k\ll T^3$ at fixed $a$. There are only $T^{o(1)}$ possible $d$ by the same fact with $Z=L_a$. Since $(d,2a)=1$, the equation $4a^2 k+3\equiv0\bmod d$ fixes one class of $k$. Its total weighted cost for each $d$ is
$$
 \ll \sqrt d(1+T^3/d)\ll T^3,\qquad Y\le T^4 .
$$
Hence the full sum of $W(r)$ over $a,k,r\asymp Y$ (with only $r$ dyadically localized) is $\ll_\varepsilon T^{7+\varepsilon}Y$.

## 5. Final count and limits

Since $e\ge1$, the weights control both terms of (7). The middle dyadic cost, including the line estimate, is
$$
 \ll_\varepsilon T^{7+\varepsilon}\big(Y+T^{11/2}/\sqrt Y\big)
 \ll_\varepsilon T^{12-\eta/2+\varepsilon}
 \quad (T^{1+\eta}\ll Y\le T^4).
$$
Summing and adding §§2 and 4 proves (2). No auxiliary deletion with unspecified saving is charged against the quantitative exponent.

Strict saving persists in a small logarithmic neighborhood for fixed $\eta>0$. For instance use caps from $T'=T^{1+\omega}$ and threshold parameter $\eta/2$, choosing $\omega>0$ with $(1+\omega)(1+\eta/2)<1+\eta$ and $(1+\omega)(12-\eta/4)<12$. For the few lower bounds used above take a sufficiently small perturbation of the original exponents. More explicitly, perturbations of size $\sigma$ in $a,b,c,m$ in base $T$ give $s\gg T^{5-\sigma}$, $bc\gg T^{10-2\sigma}$, $k\ll T^{3+2\sigma}$ and $h\ll T^{6+3\sigma}$. The covolume term of (3) now uses $T^{5+5\sigma}/r$, and the zero set uses $O_D(T^{5+\sigma})$ pairs. These are covered by the corresponding primed caps when $\sigma$ is small enough. The remaining arguments need only the displayed uppers, $bc\gg a$ by a power and $a^2s\gg h$ by a power.

This theorem targets one edge at a time. Two different factors of the full mixed product can lie on different edges, and the additional gap test $G$ of C3-103 need not divide either edge. No full mixed $1+\eta$ threshold or new global exponent follows.

[Python](check_polynomial_edges.py) and [Lean](C3PolynomialEdges.lean) check finite identities and samples. See the [execution record](09-verification.txt) and [independent review](../../review/codex/PR7-independent-review.md).
