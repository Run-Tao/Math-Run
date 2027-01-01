# Shape-gap interpolation and an integer that cannot vanish

**Scope.** This is a *one-shape*, full-integer separation result for normalized positive labels and $m,k$ satisfying $kabc=m(ab+bc+ca)+a+b+c$. It is different from the cross-fiber gap modulus for three different labels incident to the same factor pair. It does not control generic separated shapes.

Write the pairwise-coprime strictly increasing labels as $(t,t+gx,t+gy)$, where $0<x<y$, $g>0$, $(x,y)=1$. Set $z=t/g$, $\Delta=xy(y-x)$, $P_0(Z)=Z(Z+x)(Z+y)$ and $P=abc$. Then
$$
(g^2 k)P_0(z)=(gm)P_0'(z)+P_0''(z)/2 .
$$
Let $M_0(Z)$ be the polynomial of degree at most two taking the value $-P_0''(r)/(2P_0'(r))$ at each of the three roots $r$ of $P_0$. Then $K_0=(M_0P_0'+P_0''/2)/P_0$ is a polynomial of degree at most one. Put $N=\Delta^2 M_0$, $Q=\Delta^2K_0$. Both are integer polynomials: Lagrange's formula gives
$$
N=-\sum_{P_0(r)=0}\frac{P_0''(r)}2
\frac{\Delta^2}{P_0'(r)^2}\frac{P_0(Z)}{Z-r},
$$
where the middle fraction is the square of the remaining gap; monic division gives $Q\in\mathbb Z[Z]$.

**Theorem.** The integer
$$
E=g^3\Delta^2 m-g^2N(t/g)
$$
is a **nonzero** multiple of $P$. Indeed, writing $e_2=ab+bc+ca$, the true and interpolated equations give
$$
P\bigl(g^3\Delta^2 k-g Q(t/g)\bigr)=e_2 E .
$$
Every factor is integral as written and $(e_2,P)=1$. This proves divisibility.

To rule out zero, let $p$ be an odd prime dividing $\Delta$. It divides exactly one of the three normalized gaps. Translate the normalized coordinate by an integer offset so that two roots are $0,-v$ with $p\mid v$ and the third is $-u$ with $p\nmid u$. Translation changes $t$ to $t+g j$ and translates $N,Q$, without changing the reasoning. In the displayed Lagrange formula the first two summands each reduce to $-u^3 Z(Z+u)$, and the third vanishes. Thus
$$
N\equiv c_0Z(Z+u),\qquad Q\equiv c_0(3Z+2u)\pmod p,\qquad c_0=-2u^3\not\equiv0.
$$
The expression for $Q$ follows by cancellation in $QP_0=NP_0'+\Delta^2P_0''/2$. These polynomials have no common root, including when $p=3$. If $p\nmid g$, vanishing of $E$ would force both $N(t/g)$ and $Q(t/g)$ to vanish modulo $p$, a contradiction. If $p\mid g$, then $p\nmid t$ by coprimality of the numeric labels; $g^2N(t/g)\equiv c_0 t^2\ne0\bmod p$, also impossible. Finally, if $\Delta$ has no odd prime divisor, the pairwise-coprime positive integers $x,y,y-x$ are powers of two, hence $(x,y)=(1,2)$. Here $M_0=-3(Z+1)/2<0$ at $z>0$, inconsistent with $m>0$ and $E=0$. This proves the theorem.

**Local separation.** For $gy\le C t$, the formula for $N$ gives $|g^2 N(t/g)|\le C' y^3 t^2$, with $C'$ depending only on $C$. If $y^3\le c_0' t$ for a sufficiently small $c_0'>0$, then the bound is at most $P/2$; since $|E|\ge P$ we obtain $m\ge P/(2g^3\Delta^2)$. For $g=1$ and balanced $m\asymp t^{4/3}$ this gives $y\gg t^{5/18}$: if $y^3$ is not sufficiently small compared to $t$, that lower bound already holds, and otherwise use $\Delta^2\le y^6$. The constants depend on the stated dyadic comparisons. No claim is made to exclude every constant multiple of $t^{5/18}$ or to handle generic far-separated shapes.

**Provenance.** Both arithmetic and hostile-review lanes checked the no-zero and separation statements. They are local consequences in the relaxed normalized integer model, not a first-residue cover or a global exponent improvement.

Independent review PASS: arithmetic and independent hostile reviewer checked both identities, all odd-prime collisions, including p=3 and the p|g case, the power-of-two gap exception, and the local separation scale. No global claim.
