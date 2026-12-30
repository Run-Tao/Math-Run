# Exact small-rational-dilation spacing of the genuine reciprocal lift

**Scope.** A structural property of the genuine map (and an ordinary
orthogonality/Bessel corollary), not an additive incidence or a
Carmichael-count theorem.

Let $p$ be an odd prime and $\psi(b)=b^{-1}-\tfrac p2 b^{-2}\pmod{p^3}$ on
units. Suppose $1\le b,b'\le N$ are units, $N\ge p$, and $u,v$ are
positive integers $\le R$ with $R<p/2$ and $10R^2N<p^2$.
Then
\[
u\psi(b')\equiv v\psi(b)\pmod{p^3}
\qquad\Longrightarrow\qquad u=v,~~b'=b.
\]

**Proof.** Work in the ring modulo $p^3$; all denominators used are
units. Put $y=b^{-1}$ and $t=v/u$. The inverse of
$y\mapsto y-p y^2/2$ is $z\mapsto z+p z^2/2+p^2z^3/2$, by direct
substitution. If $\psi(b')=t\psi(b)$, this gives
\[
(b')^{-1}
\equiv t y+\frac p2t(t-1)y^2
           +\frac{p^2}2t^2(t-1)y^3\pmod{p^3}.
\]
Inverting the last formula by the geometric series yields
\[
t b'\equiv b-\frac p2(t-1)
          +\frac{p^2}{4}(1-t^2)b^{-1}\pmod{p^3}.
\]
Clearing denominators,
\[
4uv b'-4u^2b+2pu(v-u)\equiv p^2(u^2-v^2)b^{-1}\pmod{p^3}.
\]
The left side is an integer divisible by $p^2$, and its absolute
value is at most $8R^2N+2pR^2<p^2$. It vanishes. Dividing the
congruence by $p^2$, $u^2\equiv v^2\pmod p$. Positivity and
$u+v<p$ imply $u=v$, and the vanished left side then gives $b'=b$.
This proves the claim.

In particular for the critical $B\asymp p^{5/4}$ interval, the sets
$t\psi(\mathcal B)$ for $1\le t\le R=p^{3/8-\epsilon}$ are
pairwise disjoint in $\mathbf Z/p^3$, for every fixed $\epsilon>0$
and all large $p$, with $\mathcal B$ any unit subset of the interval.
This improves no additive counting exponent by itself.

Let $M=p^3$, $U_t(\nu)=\sum_{b\in\mathcal B}w(b)e_M(t\nu\psi(b))$,
where the weights $w$ are fixed. The disjointness and ordinary
character orthogonality give the exact identity
\[
\sum_{\nu\bmod M}\left|\sum_{t\le R}\alpha_t U_t(\nu)\right|^2
  =M\left(\sum_{b\in\mathcal B}|w(b)|^2\right)
    \sum_{t\le R}|\alpha_t|^2
\]
for every fixed complex coefficient vector $\alpha$. Thus, for
a fixed test function $V(\nu)$, Bessel gives
\[
\sum_{t\le R}|\langle U_t,V\rangle|^2
 \le M\left(\sum_b|w(b)|^2\right)\sum_\nu|V(\nu)|^2.
\]
Here the inner product is the unnormalized sum over $\nu$.
This does not imply a corresponding saving for a test function
$V_t(\nu)$ depending on $t$, in particular the simultaneous
dilation of other $U$ factors and the $h,k$ target phase used
in an exact congruence count. No such extension is claimed.

The inverse formula was independently replayed modulo $p^3$ for
1,381,992 unit and small-rational multiplier cases with
$p=3,5,7,11,13,17,19,23$, all exact. This finite test is a check,
not the proof above.
