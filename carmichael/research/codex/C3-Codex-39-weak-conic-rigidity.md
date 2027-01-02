# Codex 39 · Projective conics and a deletion in the C3-543 covariance

2 January 2027. **PROVED restricted counting statements and reductions.** Joint work of Codex and the inspirer subagent. The unstructured double-nonzero sum is open. This note is independent of the determinant inputs in Notes 35–38.

## 1. The weak rows

Use the actual weak projection of [C3-543](https://github.com/Run-Tao/Math-Run/blob/08714a4ec4a2ef1066f67656501a6cec4f091403/carmichael/research/2027-01-02/C3-543-c-local-shifted-reciprocal-centered-square-axes.md) and the exact diagonal subtraction and fold of [Note 32](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-32-centered-short-window.md). Write $\preceq$ for a bound up to $Z^\epsilon$ for every $\epsilon>0$. Use integer dyads
$$
 a_1,a_2\asymp Z^{13},\quad b\asymp Z^{15},\quad c\asymp Z^{17},
 \qquad q=bc,\quad (b,c)=(q,a_1a_2)=1.
$$
Throughout $a_1\ne a_2$. Put $d=a_2-a_1$, $L=a_1a_2$, $H=a_1+a_2$. A weak row satisfies
$$
      q t=L\delta-d,\quad |\delta|\ll Z^{18},\quad
      x\equiv (tb+H\delta)/L+\delta/b\bmod c .                  \tag{1}
$$
Here $t,\delta$ are nonzero integers, $|t|\ll Z^{12}$ and $x$ is a residue. Given the labels and physical factors there is at most one lift since $Z^{18}=o(q)$. We use no individual $m,k$ lifts. The original short test uses $x$ within $O(Z^5)$ of zero modulo $c$, but the fixed-residue statements below hold at every $x$.

**Theorem.** Associate to a row the point $[a_1:a_2:t]\in\mathbb P^2(\mathbb Q)$.

1. At fixed $b,c,x$, every specified nonzero homogeneous form of degree one or two has $\preceq1$ incident weak rows.
2. One can remove rows of total mass $\preceq Z^{34}$ before the positive test so every such form has $\preceq1$ incident remaining rows at fixed $b,c$, even with $x$ unrestricted.
3. Without fixing $x$ or removing rows the same conclusion holds for a form of any bounded positive degree nonvanishing at both
$$
                   P=(0,q,-1),\qquad P'=(q,0,1).
$$

The bounds are uniform for polynomial-height integer coefficients and bounded degrees. Forms may depend on the physical factors. The selected incidences may overlap arbitrarily.

We use a simple local observation. For a quadratic or lower degree integer polynomial primitive at each prime of $n$, its zero set modulo $n$ lies in $\preceq1$ residue classes of step at least $\sqrt n$ when $n$ has polynomial height. At $p^e\Vert n$ three roots distinct modulo $p^{\lceil e/2\rceil}$ are impossible. Lagrange interpolation forces all coefficients divisible by $p$, since the two denominator differences have total valuation less than $e$. Use CRT over the at most two classes at each prime. This includes $p=2$.

## 2. Two ways to bound rows with given differences

Fix $b,c,d,\delta$. Write $a=a_1$. At fixed $x$ the exact shifted inverse of C3-543 gives
$$
 \delta a(a+d)\equiv d\bmod b,\qquad
 (\delta-c x)(a+c)(a+d+c)\equiv d(1-c\bar b)\bmod c^2.          \tag{2}
$$
These congruences also follow from (1) by substituting $qt=L\delta-d$ and multiplying the last congruence by $c$. Here $\bar b$ is any inverse modulo $c$. Combine the quadratic coefficients by CRT, giving a polynomial modulo $bc^2$. Its common content with $b$ divides $d$ by the constant term. At primes of $c$, common content divides $d$ to the corresponding precision by first using the leading coefficient and then the constant term, as $1-c\bar b$ is a unit there. The total content divides $|d|$. After dividing it out the modulus is $\gg Z^{49-13}=Z^{36}$. The local observation proves $\preceq1$ possible $a$. This uses the high digit in the $c^2$ condition.

For the unrestricted-residue assertion make a deletion **before** forming the new covariance. In fact for any nonzero integer $J(a_1,a_2)$ of polynomial height prescribed by the labels alone,
$$
                 (q,J)\ge Z^{10}
$$
costs $\preceq Z^{34}$ weak rows in all. For each of $O(Z^{26})$ label pairs choose a divisor $D\mid J$ of that size dividing $q$. Since $(L,q)=1$, $\delta$ is in one class modulo $D$, costing $O(1+Z^{18}/D)$. Recover $q,b,c$ by divisors of $L\delta-d\ne0$. Use $J=dH$ below.

Suppose one row with the specified differences remains, and set $h=(d,q)=(\delta,q)$, $n=q/h$, $H=2a+d$. Any other solution $a'$ of the same raw congruence satisfies
$$
                  n\mid (a'-a)(a'+a+d).
$$
Pick a divisor $n_1\mid n$ dividing the first factor so $n_2=n/n_1$ divides the second. The two congruences on $a'$ imply $(n_1,n_2)\mid H$ and give one class modulo $n/(n_1,n_2)$. Now $h(n,H)\mid(q,dH)$, even when $h,n$ have common primes. Thus the step is at least $q/(q,dH)\gg Z^{22}$. There are divisor-many choices, giving $\preceq1$ possible labels. This alternative bound does not use the $x$ condition.

## 3. Primitive directions and lines

Write $a_1=gA$, $a_2=gB$, $g=(a_1,a_2)$, so $(A,B)=1$. As $(q,g)=1$ we have $t=gT$. Put $z=g\delta$. Then
$$
                    U=qT-A+B=zAB\ne0.                          \tag{3}
$$
Given $A,B$, the congruence $qT\equiv A-B\bmod AB$ fixes $T$ uniquely since $|T|\ll Z^{12}/g=o(B)$, uniformly even if $g$ is not specified (use $B\asymp Z^{13}/g$). We recover $z$, then $g\mid z$ up to divisor choices. Hence it suffices to bound the number of possible $A,B$.

If $F(A,B,T)=0$ with $F$ homogeneous, then
$$
              A\mid F(0,q,-1),\qquad B\mid F(q,0,1).
$$
Indeed reduce $q^{\deg F}F$ modulo $A$ and cancel $B^{\deg F}$, and likewise modulo $B$. This proves assertion 3. It handles lines missing both points. A line containing both is $U=0$, impossible. First discard the coordinate lines $A=0$ and $B=0$, which have no positive solutions. Any remaining line through $P$ alone gives $B$ by divisors and has the form
$$
                      r(qT+B)=j A,\qquad (r,j)=1,\quad r\ne0.
$$
As $A,B$ are units modulo $q$, $r,j$ are units there by reduction modulo $q$. Thus $A$ is fixed modulo $q$ and $A<q$. The case through $P'$ alone follows by swapping the two labels, negating $t,\delta,x$.

## 4. Conics, including the two special points

Scale to primitive integral coefficients. A reducible form over $\mathbb Q$ is handled by its lines, whose primitive coefficients have polynomial height by Gauss's lemma and fixed-degree norm comparison. The latter follows by compactness on the product of coefficient unit spheres and absence of zero divisors. Let $F$ be an irreducible quadratic over $\mathbb Q$. The zero-special-point case was already covered.

### Exactly one point

Assume it is $P$, so $B$ is fixed up to divisors. By (3) let $w=(qT+B)/A=1+z B\in\mathbb Z$. Since $F(P)=0$,
$$
         q^2 F(A,B,(Aw-B)/q)=A\{u(w) A+v(w)B\},
 \qquad \deg u\le2,\quad\deg v\le1 .
$$
Here $u$ is nonzero (otherwise $B$ is a factor). If $v$ vanishes identically, a rational root of $u$ would give a linear factor in $A,qT+B$, so there are no solutions. A common nonconstant factor of $u,v$ must be linear and also gives such a factor by reversing the substitution. Thus $u,v$ are coprime. For nonconstant $u$ we have $u(w)\ne0$ at a solution and
$$
                      u(w)\mid B\operatorname{Res}(u,v)
$$
by the integral resultant identity. This fixes $w$ up to divisors and bounded degree, then $A$ uniquely.

For constant $u$, absence of $w^2$ and of $w$ in $u$ gives
$$
 F(X,Y,T)=a X^2+b_1XY+c_1Y^2+q c_1 YT,
$$
where the last coefficient follows from $F(P)=0$. Modulo $q$ we have the quadratic $aA^2+b_1AB+c_1 B^2\equiv0$, primitive at all primes of $q$ since $B$ is a unit and $(a,b_1,c_1)=1$. The local observation gives $\preceq1$ choices as $A\ll Z^{13}=o(\sqrt q)$.

### Both points

After changing coordinates,
$$
 q^2 F(X,Y,(U+X-Y)/q)=CXY+(D X+E Y)U+J U^2 .
$$
We have $C\ne0$ by irreducibility. Use (3) and divide by $AB$ to obtain
$$
               C+z(DA+EB)+J z^2 AB=0.
$$
In particular $z\mid C$. For $J\ne0$ use
$$
              (J z A+E)(J z B+D)=DE-JC\ne0,
$$
where equality to zero on the right would factor the transformed conic. This gives divisor-many choices. If $J=0$, after fixing $z$ we have a line
$$
                 \alpha A+\beta B=\lambda,\qquad
                 (\alpha,\beta)=1 .
$$
We assume an integer solution exists. For $\alpha+\beta=0$, the nonzero difference $A-B$ is fixed. Choosing $g\mid z$ fixes $d=g(B-A)$ and $\delta=z/g$. Apply the appropriate assertion in §2, with or without fixed $x$.

For $\alpha+\beta\ne0$ take any actual solution $A_0,B_0$ and write $A=A_0+\beta n,\ B=B_0-\alpha n$. If $H_0=\max(|\alpha|,|\beta|)$, the parameter has range of length $O(Z^{13}/H_0)$. We need
$$
                   q\mid f(n)=A-B+zAB .
$$
Let $h_0$ be the gcd of $q$ and all three coefficients of $f$. Then $(\alpha\beta,h_0)=1$. Indeed if a prime of $h_0$ divides $\alpha$, the linear coefficient forces $1+zB_0\equiv0$ there, so the constant term is $-B_0$ modulo that prime, impossible. If it divides $\beta$, use $1-zA_0$ and $A_0$ in the same way. The quadratic coefficient now gives $h_0\mid z$ and the linear coefficient gives $h_0\mid\alpha+\beta$. Thus $h_0\le2H_0$. Apply the local observation modulo $q/h_0$ after division, giving
$$
          \preceq 1+\frac{Z^{13}}{H_0}\sqrt{\frac{h_0}{q}}
          \ll 1
$$
choices up to subpowers. The proof includes a vanishing slope of either coordinate. This finishes the theorem.

## 5. What this buys in the centered short window

All row counts have the correct diagonal $a_1=a_2$ removed **before** applying any estimate. The following consequences retain the actual dyads, unit masks, factorizations and window. The row weights $\omega$ and the nonnegative short test $v_{K,c}$ are those of Note 32, bounded by constants. We record two uses, avoiding any multiplication of dependent savings.

*Positive deletion.* Remove the bad set $(q,dH)\ge Z^{10}$. At each actual $b,c$, any prescribed family of $\preceq Z^2$ rational lines or conics of polynomial height covers $\preceq Z^2$ remaining weak rows. These cost $\preceq Z^{34}$ in total even without the short test. For instance, one may specify that many levels of a rational function given by two independent quadratic forms in $a_1,a_2,t$. This includes the levels whose equation contains a special point or splits into lines. If one could cover all remaining **short-test** rows by that many conics on average over physical pairs, the positive projection and therefore (5) of C3-543 would follow. No such cover is assumed or proved.

*Signed covariance deletion.* Use any remaining row set after the positive deletion and recompute its mean, or use the full set with just the fixed-$x$ assertion. Let $m\asymp Z^5$ be the window length in Note 32 and
$$
 K_c(v)=\frac{(m-\|v\|_c)_+}{m^2}-\frac1c,\qquad v\bmod c .
$$
Here $\|v\|_c$ is the least absolute residue size. We have $\sum_v |K_c(v)|\le2$ because each of the two nonnegative terms sums to one. For each anchor $r$ at $c$ and each offset $v$ choose an arbitrary list $\mathcal C_{r,v}$ of $\preceq Z^2$ entries **in total**, each specifying a physical $b'$ and one nonzero form of degree one or two. Count only partners $r'$ at the same $c$, with $x_{r'}=x_r+v\bmod c$, on a listed form for their actual $b'$. Then
$$
 \sum_c\sum_r\sum_{\text{such }r'}\omega_r\omega_{r'}
                |K_c(x_{r'}-x_r)|
        \preceq Z^{44} Z^2 = Z^{46}.                            \tag{4}
$$
Indeed use assertion 1 separately for each $v$, and the exact kernel norm. The anchor bound follows by choosing $a_1,a_2,\delta$ and factoring $L\delta-d\ne0$. Thus the subfamily, or any subset of it, is affordable in absolute value in the *centered* estimate. After the bad-set deletion one may additionally specify $\preceq Z^7$ entries per anchor independent of $v$, using assertion 2 and $|K_c|\ll Z^{-5}$. None of these operations discards the subtraction on the residual family. In particular applying (4) with an independent list of size $Z^2$ for **every** $b'$ would be unjustified.

The following check uses the raw neighbour argument in [Dot C3-567 §1](https://github.com/Run-Tao/Math-Run/blob/17cfbcd8c963d83115f7d8cd671ce269dd1fe920/carmichael/research/2027-01-02/C3-567-centered-h-energy-same-low-digit-aggregate.md) to isolate the cost of the mean when $b'=b$. At fixed $b,c$ there are $\preceq Z^{19}$ weak rows in all. Fix $a_1$. By pigeonholing multiples of $\overline{a_1}\bmod q$ choose $1\le l\ll Z^7$ and $|r_0|\ll Z^{25}$ with $r_0\equiv l\overline{a_1}\bmod q$. From (1),
$$
                 a_2(l\delta-r_0)+l=q j,\qquad |j|\ll Z^6 .
$$
Since $0<l<q$, $qj-l$ is nonzero and fixes $a_2$ up to divisors. Summing over $a_1,j$ proves the bound. Consequently even the full negative term of the same-$b$ subfamily costs at most $Z^{44+19-17+\epsilon}=Z^{46+\epsilon}$ in absolute value. Its entire positive part does not follow from that calculation.

The outstanding sufficient bound after the deletions is the signed sum of the remaining partner terms $\omega_r\omega_{r'} K_c(x_{r'}-x_r)$ at scale $Z^{46+\epsilon}$, as in Note 32 (8). In particular no equidistribution of a high digit is invoked. Single-curve sparsity alone cannot give the required cover: any list of $N$ points with no six on a conic needs at least $N/5$ conics. For example $[1:t:t^3]$ at distinct positive integers has this property, since a quadratic restricts to a combination of the six distinct powers $0,1,2,3,4,6$ and can have at most five positive zeros by repeated Rolle after dividing by the lowest power. This illustration is not a weak-row construction.

[Exact checks](check_weak_conic.py) cover the local polynomial identities, primitive rescaling, finite root-class tests and signed-kernel bookkeeping. They do not establish the remaining signed estimate.
