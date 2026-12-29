# F17. A delayed Buchstab recursion improves the genuine pointwise pair-marker theorem to ranks 3–6

For every sufficiently large even $N$, retain **all** explicit conditions of [F16](F16-pointwise-two-macroscopic-rough-prime-markers.md), including its same lower bound of $N\mathfrak S(N)/(1000\log^2N)$ distinct actual first primes $n$. Add the stronger restriction
$$3\le \Omega(N-n)\le 6.$$
In detail, $P=N-n$ is a unit modulo $N$, squarefree and all its primes exceed $N^{1/60}$. Distinct $r,q\mid P$ satisfy $N^{.190}<r\le N^{.192}$, $N^{.530}<rq\le N^{59/60}$, and $P/(rq)>1$. We have *not* shown that a prescribed one of ranks 3–6, or a particular parity, must occur at this target. The recursion bounds the number of representations in the unwanted **rank strata**, not the Goldbach count through its values at preceding even integers.

## 1. Exactly integrable recursion for the angular rank tail

Keep F16's notation $L=\log N$, $S=\mathfrak S(N)$, $a=.190,b=.192,D=.530,\gamma=1/60$, $X_0=NS\log(b/a)/(\gamma L)$. F16 §2 proves the true unconditional cap 4 for positive compact-angular profiles at each fixed rank, $k=2$ included. Mark $r,q$ in distinct slots, with coordinates $x,v$; after its first-prime log weight, the $q$ factor is weighted by $\log q/L$. For $h=k-2\ge1$ the other angular factors have density
$$ D_{\gamma,h}(z)=\frac1{h!}\big( 1_{[\gamma,\infty)}(w)/w\big)^{*h}(z),\quad z=1-x-v .$$
Consequently, the true weighted cost of *every* tuple with $x+v>D$, $h\ge H\ge1$, after division by $X_0$, is at most
$$4\gamma\sum_{h\ge H}J_h\big((1-D)/\gamma\big)+o(1),\qquad
 J_h(u)=\frac1{h!}\int_{\substack{t_i\ge1\\\sum t_i\le u}}\prod \frac{dt_i}{t_i}.\tag{1}$$
Indeed, $v$ from the $q$-weight cancels $dv/v$, so we integrate $D_{\gamma,h}(z)\,dz$ for $0\le z\le1-D$, times $\int_a^b dx/x$. Rescale by $\gamma$; the factor $\gamma$ **outside** $J_h$ in (1) comes from the raw denominator $X_0$. Overlapping markers count with their genuine multiplicity, which is what is to be removed. As in F16 we discard $P<N/L^4$ and bound boundary strips by arbitrarily narrow upper angular boxes; only fixed finitely many ranks are possible. No putative asymptotic for a particular target was used.

Set $J_0(u)=1$ on $u\ge0$ and $0$ for $u<0$. For $h\ge1$, $J_h(u)=0$ on $u\le h$, and
$$uJ_h'(u)=J_{h-1}(u-1)\quad (u>h).\tag{2}$$
For $h=1$ this is the derivative of $\log u$. In general the density at $u$ has the convolution above with $\gamma=1$. On its integral surface replace $u$ by $\sum t_i$: summing the $h$ symmetric contributions cancels one factor $1/t_h$ and contributes $h/h!=1/(h-1)!$. Integrating the sum constraint over $t_h=u-\sum_{i<h}t_i\ge1$ leaves precisely $J_{h-1}(u-1)$. This also justifies the derivative almost everywhere and its integrated form, sufficient at endpoints.

Here $u_*=(1-D)/\gamma=141/5$. All $h>28$ have zero contribution. The following bounds are rational and conservative:
$$ \sum_{h\ge6}J_h(u_*)<.291,\qquad \sum_{h\ge5}J_h(u_*)<1.123.\tag{3}$$
To see the verified rounding direction, take $M=500,Q=10^{17}$. At grid $j/M$, tabulate integer $A_{h,j}\ge QJ_h(j/M)$. Initialize $A_{0,j}=Q$ for $j\ge0$, $A_{h,j}=0$ when $j\le hM$ and $h\ge1$. On each subsequent cell use
$$A_{h,j}=A_{h,j-1}+\left\lceil\frac{A_{h-1,j-M}}{j-1}\right\rceil.$$
The numerator uses the right endpoint since $J_{h-1}$ is nondecreasing, while $1/u$ uses its left endpoint. Cell length is $1/M$. All calculations are unbounded integer operations. The sums at $j=141M/5$ have numerators $29057568814167877$ and $112194170178468470$ respectively over $Q$, both strictly below the advertised bounds. The whole proof checker is [here](verify-f17-buchstab-rank.mjs); it needs no external dependencies.

**Immediate consequence with F16 unchanged.** F16's old coefficient $12407/600000$ exceeds $(4/60)\cdot .291$. Thus already its original allocation leaves a positive proportion with $h\le5$, i.e. $3\le\Omega(P)\le7$. We next retain the stronger original counting constant and cut one more rank.

## 2. Reallocate the true BV upper sieve according to the size of $q$

Use F16's original single-marker rough lower sieve at $s=4$, remove nonunits, squareful $P$ and small $P$ as there. Conservation of $\log P$ gives at least $((1-b)\cdot .549-o(1))X_0$ in total marked log mass across $q\ne r$ (as $cf(4)=\log3/2>.549$, $c=e^{-\gamma_E}$). To move into $x+v>D$ we must subtract the *entire* region $v\ge\gamma,\ x+v\le D$. Put $\lambda=.5-b-.001=.307$. For $s=K/4$ with $4\le K\le15$, use the interval
$$v\in [\lambda-(s+1/4)\gamma,\lambda-s\gamma];$$
in the $s=4$ bottom interval take $v\in[\gamma,\lambda-4\gamma]$. Intersect each interval with $[\gamma,D-a]$, taking its length as zero if empty. For these strips the F16 genuine marked upper linear sieve may use the *different* level $N^{s\gamma}$, since the modulus bound $N^{b+v+s\gamma}\le N^{.499}$ holds in each case. The number of strips is fixed: the same standard BV summed remainder, with at most two ordered marker assignments per modulus in each strip, still gives $o(X_0)$. Raising the level in some strips does not assume that the prime distribution goes beyond $1/2$.

Within each strip, F16's formula (1) bounds the weighted cost by $cF(s)$ times the strip length in units of $X_0$, plus $o(1)$; dropping the condition $x+v\le D$ in these upper bounds is permissible. For $1\le s\le3$ we have $cF(s)=2/s$; for $3\le s\le4$, $cF(s)\le2.3/s$ from F16's integral $I(4)<.15$. We may also use the $s=3$ sieve instead when $s\ge3$, so the minimum with $2/3$ is valid without a monotonicity assumption. At $s=4$ use $.575$. The last strip $v>\lambda-\gamma$ need not have a usable sieve level: apply F16's true angular cap to the *actual* middle region $x+v\le D$. Here the total nonempty cofactor density times $\gamma$ is at most $.571$, since $z\ge1-D$; no empty cofactor here for sufficiently large $N$. Its total cost is at most $4(.571)(D-a-\lambda+\gamma)_+$. The finitely many shared boundaries have $o(X_0)$ weight (fixed polynomial angular cuts can be thickened by an arbitrarily small amount).

As in F16, subtract $4\gamma X_0+o(X_0)$ for **all semiprimes** separately; they correspond to the $h=0$ atom, not a term in (1). Subtract the bounds from the preceding two paragraphs from $(1-b)(.549)$. The complete rational strip calculation in the checker leaves at least
$$5017973/59400000-o(1)$$
in units of $X_0$ *after both the middle and semiprime deletions*. Now (1)–(3) let us remove every remaining $h\ge5$ for an extra cost of at most $(4/60)(1123/1000)+o(1)$, leaving
$$570893/59400000-o(1)>.008$$
eventually. There remain $h=1,2,3,4$, hence true ranks $3,4,5,6$. For each $n$ there are at most five $r$'s and for each the sum of all admissible $\log q/L$ is at most 1. The external log weight is at most $L$. Thus we have at least $.008X_0/(5L)\ge NS/(1000L^2)$ **distinct** $n$, as $\log(b/a)=\log(96/95)\ge1/96$. This proves the claim. No assertion about the distribution among the four surviving ranks, the sign of the cofactor, or the prime-prime rank follows.