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

## The symmetric variance digit and an exact translated-gap divisor count

This strengthens the squared-gap congruence with its precise positive arithmetic quotient. It applies to the full integer equation, with no primality use. It counts genuinely occurring shapes, not an artificial congruence model.

Let \(a=t,b=t+gx,c=t+gy\) be positive sorted pairwise-coprime labels, \(0<x<y,(x,y)=1,g>0\); set \(P=abc,e_1=a+b+c,e_2=ab+bc+ca\), and assume \(kP=m e_2+e_1\) for positive integers \(m,k\). Write
\[
\Delta=xy(y-x),\ E=x^2-xy+y^2,\ V=xy(x+y),\
L=(x+y)(2x-y)(x-2y),\ T=e_1/3,\ z=2Et+gV .
\]
Here z is a new positive integer (not the earlier rational interpolation argument t/g). In terms of the reviewed C3-283 correction polynomial \(N\), the nonzero integral carrier is
\[
\ell=(g^3\Delta^2 m-N_*)/P,\qquad N_*=g^2 N(t/g).
\]
Its integrality and nonvanishing under these hypotheses are needed for the divisor conclusion; they are proved in the carrier note. The exact identity is
\[
                    z\ell=2EL+g\Delta^2 J,\qquad J=e_1 k-9m\in\mathbb Z_{>0}.
\]
Indeed \(g^2 z=e_1e_2-9P=c(a-b)^2+b(a-c)^2+a(b-c)^2\). Therefore
\[
                         J=(m g^2 z+e_1^2)/P>0 .
\]
To verify the identity, centering the cubic gives
\[
P=T^3-g^2 ET/3+g^3 L/27,\quad
z=2ET-gL/3,\quad L^2=4E^3-27\Delta^2.
\]
The interpolation polynomial evaluated in this chart is
\[
N_*=-LT^2-2gE^2 T/3+2g^2 EL/9 .
\]
For a direct check, write the depressed monic cubic as \(W^3+pW+q\) with \(p=-E/3,q=L/27\). Its interpolation numerator is \(-27q W^2-6p^2 W-18pq\): at a root W, multiplication by \(3W^2+p\) and reduction modulo \(W^3+pW+q\) gives \(-3\Delta^2 W\), the required value. Now multiplication gives \(2ELP+zN_*=g(L^2-4E^3)T^2/3=-g\Delta^2 e_1^2\). Substitution of the carrier proves the identity, including its full factor at 2.

**Uniform gap sector.** Suppose \(t\asymp A, gy\ll A, m\asymp M\) and dyadically \(g\asymp G,\ y\asymp Y,\ \min(x,y-x)\asymp Z\). Then the contribution of true integer tuples in this box is
\[
 \ll_\epsilon X^\epsilon GYZ\bigl(MG^2Y^2/A^2+1/A\bigr),
\]
where \(n=(am+1)(bm+1)(cm+1)\le X\). Indeed \(P\asymp A^3\), \(z\ll A Y^2\), so \(1\le J\ll M(GY/A)^2+1/A\). No extra +1 is required when counting positive integer J by a positive real upper bound. For fixed g,x,y,J, the integer \(2EL+g\Delta^2J=z\ell\) cannot vanish at a solution. Its nonzero divisors give at most \(O_\epsilon(X^\epsilon)\) possible z because its height is polynomial in X. Since z is strictly increasing and affine in t, each divisor yields at most one t; the product then gives \(\ell\), hence m and k. There are \(O(GYZ)\) choices for g,x,y. Unlike the earlier CRT quotient estimate, this bound has neither the extra G nor an inverse short-gap scale \(1/Z\).

At equal label scale \(A\asymp B\asymp C\), normalized g=1 and \(Y\asymp Z\), the displayed estimate alone reaches \(AM\) up to \(Y\ll A^{3/4}\), versus \(A^{2/3}\) for unconstrained first-shape counting at the critical \(M\asymp A^{4/3}\). The full comparable-label endpoint was *already available* by fixing \(a,b,k\), so this is an additional direction-sensitive mechanism, not a better global exponent. More generally compare the bound against the actual box budget. Positivity also gives \(gy\gg A/\sqrt M\) whenever A is large.

**A direct fixed-gap, fixed-k comparison.** For distinct raw gaps \(p=gx,\ q=gy\), put \(F(t)=t(t+p)(t+q)\). The core is \(mF'(t)=kF(t)-F''(t)/2\). Thus \(F'(t)\) divides the integer resultant of \(F'\) and \(kF-F''/2\). This resultant is nonzero: F has three distinct real roots; at its local maximum \(F>0,F''<0\), and at its minimum \(F<0,F''>0\). Neither critical point can annihilate the second polynomial when k>0. The resultant has polynomial height in X. A positive divisor determines at most two values of t, and m is then fixed. This gives \(O_\epsilon(X^\epsilon)\) tuples per p,q,k; it is also valid for separated boxes but does not give a useful aggregate merely by summing every p,q. Independently, a Pell argument gives the same bound. Neither result proves generic separated-shape sparsity.

The exact variance identity and gap count were independently audited by arithmetic, the coordinating researcher and Review14's cross-check of the quotient. The old congruence follows immediately by forgetting the value of J. This appendix supplements the earlier CRT/Hensel local information instead of assuming independence from it.

**Unequal-label gap deletions from the fixed-gap resultant.** In a sorted dyadic box a≈A≤b≈B≤c≈C with B≈C, k≪K=M/A, write ρ=A/B. The raw gap pairs (p,q) with gcd(p,q)≥G number O(BC/G), by summing positive multiples for each g≥G. The fixed-(p,q,k) resultant therefore bounds their actual tuple count by Oε(X^ε BC K/G), within the endpoint budget M Bρ^(1/3) if G≥ρ^(−4/3). Similarly, if the positive large-label difference c−b=q−p≤D, there are O(BD) raw gap pairs and the count is Oε(X^ε BDK), endpoint-compatible if D≤Aρ^(1/3). These are separate restricted deletions; no bound for arbitrary widely separated small-gcd gap pairs is asserted. The arithmetic and independent review lanes checked both consequences. The full comparable-label A M bound is not new.
