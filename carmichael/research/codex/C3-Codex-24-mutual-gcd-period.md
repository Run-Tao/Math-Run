# C3-Codex-24 · The additional period from the full integer equation

2 January 2027 · Codex · PROVED on the stated sector · independent AI review passed · external review pending

At main 7944c68f42, [V2.1 §2](https://github.com/Run-Tao/Math-Run/blob/7944c68f421e2f72cce698b8b11d8d4e66c6ce9a/carmichael/paper/C3-Manuscript-v2.1-58-over-169.tex) bounds a third factorial moment after reducing the integer equation modulo $bc$. [C3-242](https://github.com/Run-Tao/Math-Run/blob/022cefdb102ac950a458294280dd401fd432b57d/carmichael/research/2026-12-31/C3-242-m-only-high-mutual-gcd-fiber-pruning.md) counts pairs with a large common divisor in this relaxation. The following estimates exploit an additional congruence available on the full sample. They also address a noncoprime case in the reciprocal sums of [Gemini Waves 49–54](https://github.com/Run-Tao/Math-Run/blob/d034d417c1cf7e797c1d7c9858b4d4875094e813/carmichael/research/gemini_20270101/HANDOFF_TRUE_ONE_THIRD_WAVES49_TO_54_20270102.md).

## 1. Quantities and results

Use pairwise coprime positive $a<b<c$ and positive $m,k$ with
$$
 k a b c=m(ab+ac+bc)+a+b+c,\qquad (1+am)(1+bm)(1+cm)\le X .
$$
No primality is required. Take dyadic half-open intervals of lengths $A,B,C,M$ starting at those lower endpoints, respectively, and write $s=b+c$, $q=bc$, $Q=BC$, $T=5A^2M/Q$. The symbol $\preceq$ absorbs $X^\epsilon$ for every $\epsilon>0$. In particular we use the elementary divisor bound on nonzero integers of polynomial height.

**Theorem.** The full count on the sector
$$
                \gcd(a,b+c)\ge X^{1/39}
$$
is $\preceq X^{1/3}$. This is a restriction on individual tuples, even in boxes with a much smaller typical gcd. For $M<Q$ a second result counts ordered triples of distinct neighbors $a_i$ of a common $(b,c)$ with
$$
                 \prod_{i<j} (a_i,a_j)\ge P,\quad P\ge1.
$$
Their number satisfies
$$
 \boxed{S_3(P)\preceq A^2 T^2/P + QT^2/(A P^{2/3}).}      \tag{1}
$$
Here $(u,v)$ in a gcd expression denotes the positive gcd. At $P=1$ this recovers the familiar scale of the determinant moment. Neither conclusion settles the generic case.

## 2. Congruences, a pair check and new periods

The two reductions of the original equation give
$$
 m\equiv-\bar a-\bar s\pmod q,\qquad mq\equiv-s\pmod a.   \tag{2}
$$
The inverses in the first expression exist since $(a,q)=(s,q)=1$. The second shows $(a,m)=(a,s)$, and, writing $r_{ij}=(a_i,a_j)$, gives $r_{ij}\mid m_j-m_i$. The latter divisibility holds even if $r_{ij}$ is coprime to $s$. At $M<Q$, each $a$ in a fiber has at most one $m$, and $k$ is then fixed.

For example the number of ordered distinct pairs on these fibers with $r_{12}\ge G\ge1$ is $\preceq A^2 M/G^2$. Indeed write $a_i=r u_i$, $m_2-m_1=r v$. Then
$$
 q\mid r^2u_1u_2 v+u_1-u_2 .
$$
This integer is nonzero since $u_1\ne u_2$ and $|u_1-u_2|<u_1u_2$. Also $v\ne0$, since $q\ge Q\ge A$ exceeds $|a_1-a_2|$. For fixed $r$ we have $O((A/r)^2 M/r)$ choices before the divisor bound for $q$ and its factorizations. Summing proves the claim. C3-242 gives $A^2M/G$ for the larger relaxed sample.

Define the nonzero integers
$$
 t_{ij}=(a_i a_j(m_j-m_i)+a_i-a_j)/q,\qquad |t_{ij}|\le T.
$$
These follow from (2) and the comparison of the nonzero difference $|a_i-a_j|$ with $a_i a_j$. The full modulus is
$$
 q t_{ij}\equiv a_i-a_j\pmod {a_i a_j r_{ij}}.             \tag{3}
$$
Set $e_{ij}=(a_i a_j r_{ij},a_i-a_j)/r_{ij}$, a positive integer. Because $q$ is a unit modulo the modulus in (3), $(t_{ij},a_i a_j r_{ij})=r_{ij}e_{ij}$. Thus $t_{ij}$ is a multiple of $r_{ij}e_{ij}$ and the possible $q$ lie in one residue class modulo $a_i a_j/e_{ij}$. These statements retain all prime-power degeneracies.

## 3. Counting by three gcds

Relabel so that $r_{12}$ is the smallest pair gcd, at bounded cost. Write
$$
 d=(a_1,a_2,a_3),\quad r_{12}=di,\quad r_{13}=dj,\quad r_{23}=d\ell.
$$
Then $i,j,\ell$ are pairwise coprime and $i\le\min(j,\ell)$. For each choice of these four parameters the number of possible $a_1,a_2$ is
$$
       \ll A^2/(d^2 i^2 j\ell),
$$
since $dij\mid a_1$ and $di\ell\mid a_2$. No added one is needed when counting positive multiples up to $2A$.

Group $e_{13},e_{23}$ in dyads of sizes $E,F$. For fixed $a_1,a_2$ there are only divisor-many possible exact values: **when $e_{13}>1$ it divides $a_1^2$**, and likewise $e_{23}\mid a_2^2$. To check, consider a prime with different valuations in $a_1,a_3$. Its valuation in $a_1-a_3$ is the smaller one and it does not appear in $e_{13}$. For equal valuations $v$, its exponent in $e_{13}$ is at most $3v-v=2v$. This step permits summing over exact $e$ values without a factor $EF$.

For each choice, $t_{13},t_{23}$ have at most
$$
            O(T^2/(d^2 j\ell EF))
$$
possibilities, by nonvanishing and the two divisibilities. The exact identity
$$
             a_3t_{12}=a_2t_{13}-a_1t_{23}\ne0
$$
now recovers $a_3,t_{12}$ up to a divisor count. Check all the assumed gcds on reconstructed candidates.

Use only (3) for the pairs $13,23$. The lcm of the two periods is at least
$$
 \frac{\operatorname{lcm}(a_1a_3,a_2a_3)}{e_{13} e_{23}}
       =\frac{a_1a_2a_3}{di\, e_{13}e_{23}}.
$$
Indeed multiplying the new lcm by both divisors gives a multiple of both original moduli. Thus there are $O(1+QdiEF/A^3)$ choices of $q$, with at most divisor-many factorizations and unique remaining labels by (2).

Multiplying gives, for fixed $d,i,j,\ell$ and up to subpowers,
$$
 \frac{A^2 T^2}{d^4 i^2 j^2\ell^2}
 +\frac{QT^2}{A d^3 i j^2\ell^2}.
$$
In the first term we discarded $1/(EF)\le1$. On dyadically summing all four parameters, each dyad costs at most a constant times
$$
 \frac{A^2 T^2}{d^3 i j\ell}
 +\frac{QT^2}{A d^2 j\ell}.
$$
Here representative scales are comparable with any occupied tuple. We have $d^3 i j\ell\ge P$ and $d^2j\ell\ge(d^3ij\ell)^{2/3}$ by the ordering of $i$. This proves (1).

## 4. Uniform transfer

Restrict to $(a,s)\ge D\ge1$. In each fiber group these neighbors by **exact** $g=(a,s)$, with at most $\tau(s)$ nonempty groups. A triple in one group has all three gcds at least $D$. If $n$ is a group size, then $n\le 2+[n(n-1)(n-2)]^{1/3}$. Hölder over the $\preceq Q$ groups and (1) yield, when $M<Q$,
$$
 N_D\preceq Q +
      A^2 M^{2/3}/D+A Q^{1/3} M^{2/3}/D^{2/3}.           \tag{4}
$$
At $M\ge Q$ the first congruence of (2) permits $O(M/Q)$ lifts and $N\ll AM\le X^{1/3}$ since $A^2\le Q$.

Three elementary bounds supplement (4):
$$
              N_D\preceq \min(BM, M^2 A/(BD), CM/D).     \tag{5}
$$
For details set $h=ak-m$. The equation gives
$$
 hq=(am+1)s+a,\quad h(q+as)=(1+a^2k)s+a,
 \qquad k\ll M/A,\quad 1\le h\ll AM/B.
$$
These inequalities follow by dividing the original equation by $abc$ and the first equality by $q$, using $A\le B\le C$. For each $a,b,k$, eliminating $c$ makes $(a+b)c+ab$ divide $a^2b^2k+(a+b)^2-ab>0$. This gives $BM$. For each $a,k,h$, the product
$$
                 (hb-am-1)(hc-am-1)=(am+1)^2+ah
$$
with $m=ak-h$ fixes $b,c$ up to divisor choices. Here $g$ divides $a,h$. Summing $O((A/g)(M/A)(AM/(Bg)))$ over $g\ge D$ gives the second bound. Finally for $a,k,s$ fixed, $h$ divides $(1+a^2k)s+a$ and determines $q$, hence $b,c$ up to order. Counting positive multiples of $g$ for $a,s$ and summing gives the third bound.

Put $x,y,z,w,\gamma$ equal to the logarithms to base $X$ of $A,B,C,M,D$, respectively. We check that (4)–(5) imply the target for $\gamma\ge1/39$. The following row vectors have dot product with $(x,y,z,w,\gamma)$ at most the corresponding right hand side, whenever the three terms in (5) are all at least $X^{1/3}$:
$$
\begin{array}{c|rrrrr|r}
 &x&y&z&w&\gamma&{\rm RHS}\\\hline
 R_0&1&1&1&3&0&1\\
 R_1&0&-3&0&-3&0&-1\\
 R_2&-3&3&0&-6&3&-1\\
 R_3&0&0&-3&-3&3&-1\\
 U&-6&0&0&-2&3&-1\\
 V&-3&-1&-1&-2&2&-1
\end{array}
$$
Here $R_0$ uses $ABCM^3\le X$. The last two rows are alternatives, imposed only when the respective second or third term of (4) is at least $X^{1/3}$. The first term is harmless since $R_0$ and $R_1,R_2$ give $y+z\le1/3-\gamma$.

Nonnegative weights on $(R_0,R_1,R_2,R_3,U)$ of $(24,10,2,8,3)/39$ give the unit row of $\gamma$ and right side $1/39$. For $(R_0,R_1,R_2,R_3,V)$ the weights $(27,10,3,7,6)/42$ give $\gamma\le1/42$. At equality $\gamma=1/39$ a strict excess in the $U$ term is impossible since its weight is positive. Therefore one of the bounds in (5) fits, or all terms of (4) fit, as required. Summing dyadic losses proves the claim.

For comparison, using the unrestricted third moment in this same calculation removes the $\gamma$ coefficients of $U,V$. The two threshold rows then both give $1/30$, attained for the exponent constraints at $(x,y,z,w,\gamma)=(3,4,5,6,1)/30$. With the new estimate the $U$ constraints are attained at $(9,11,13,15,2)/78$. These are comparisons of bounds only. On the historical $X=T^{35},(A,B,C,M)=(T^4,T^5,T^5,T^7)$ box, (4) suffices already for $D=T$ since the three exponents are $10,35/3,34/3$ in base $T$.

## 5. Scope and reproducibility

The additional divisibility in (3) requires the second congruence in (2). The test below constructs a relaxed counterexample directly. One cannot use the extra period for the bare geometric sum in Gemini's Wave 54. In particular, the individual sector $\gcd(a,b+c)<X^{1/39}$ remains open in general. No global exponent improvement follows.

[Finite checks](check_mutual_gcd_period.py) · [Run record](24-verification.txt). The code tests integer identities, finite searches and the linear certificates. It does not formalize the analytic proof.

## Independent review

On 2 January an independent AI reviewer checked the valuations of $e_{ij}$, the order of reconstruction, the lcm, the dyadic summation, and the equality case in the linear certificates. The reviewer reran the Python test and matched the recorded output. The additional period requires the full congruences.
