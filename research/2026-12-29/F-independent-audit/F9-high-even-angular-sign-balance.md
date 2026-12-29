# F9: At every large even order the positive and negative angular masses nearly agree

For even $k\ge6$ let $c_k^\pm$ be the two positive masses from F4/F5. With $d=\log2-1/2>0$,
\[
 \min(c_k^+,c_k^-)\ \ge\ \frac d4(2d)^{k-4}.
\]
Consequently, for some absolute $C>0$,
\[
 \frac{c_k^+}{c_k^-}=1+O(C^k/k!)\qquad(k\to\infty,\ k\ {\rm even}).
\]
This relative sign balance is an exact result for **fixed-order angular integrals**, not cancellation for a specified physical subset at an individual even $N$. It is not inferred from the pilot. It does not itself prove that their positive sum crosses any particular threshold.

**Proof.** Write $A_j(x;t)=\sum_J(-1)^{|J|}(t-x_J)_+$, $S_j=\sum x_i$. For $j\ge2$, the affine part cancels, giving the reflection $A_j(x;S_j-t)=(-1)^jA_j(x;t)$. The function is supported on $[0,S_j]$. Put $h=k-2$, fix the second-largest projective coordinate at 1, and write the smaller coordinates in increasing order as $b_1,\ldots,b_h$, $S=\sum b_i\le1$. Write the largest coordinate as $z\in[1,1+S]$ and $B=1+S$. In this projective chart the angular logarithmic measure is $\prod_i db_i/b_i\,dz/z$; the homogeneous ramp must be divided by $B+z$ to put it on the unit simplex. Since $h+1$ is odd, for $t=(B-z)/2\in[0,S/2]$ the centered $k$-ramp on these unnormalized coordinates is $-2A_{h+1}(b,1;t)=-2A_h(b;t)$ (because $t<1$). Integrating $z$ first gives for the positive part the inner integral
\[
 \int_0^{S/2}\frac{2(-A_h(b;t))_+}{(B-2t)(B-t)}\,dt,
\]
and for the negative part the same expression with $(A_h)_+$. Both denominators are positive and at most $B^2$ when multiplied. Each sign occupies a quarter of the full $L^1(dt)$ area on this half interval: reflection is even, and $\int A_h=0$ for $h\ge3$ because it is the difference of a compact function and its translate. Thus either mass is at least
\[
 \frac12\int_{S\le1}\frac{\|A_h(b;\cdot)\|_1}{(1+S)^2}\prod_i db_i/b_i
\]
over the ordered chamber.

Restrict further to $b_j\ge b_1+\cdots+b_{j-1}$ for $3\le j\le h$. The base $A_2$ is the nonnegative trapezoid obtained by convolving the two interval indicators, of area $b_1b_2$. Each later difference subtracts a translated copy with disjoint interior support. Therefore $\|A_h\|_1=2^{h-2}b_1b_2$. Put $r_j=S_{j-1}/S_j$ for $2\le j\le h$. The domain is exactly $0<S\le1$, $0<r_j\le1/2$; order at $j=2$ is exactly $r_2\le1/2$. The multiplicative Jacobian is $(dS/S)\prod_j dr_j/[r_j(1-r_j)]$, and $b_1b_2=S^2 r_2(1-r_2)\prod_{j=3}^h r_j^2$. Both $\int_0^1 S/(1+S)^2\,dS$ and $\int_0^{1/2}r/(1-r)\,dr$ equal $d$, while the $r_2$ integral contributes $1/2$. The lower bound is $2^{h-4}d^{h-1}=d(2d)^{k-4}/4$. All restrictions used for this bound retained only nonnegative mass, with the same argument for each sign.

Finally F5 gives $|c_k^+-c_k^-|\le C_0\pi^k/k!$, by bounding $\arctan t\le t$ for $t\le1$ and $\arctan t\le\pi/2$ for $t\ge1$ in the signed integral. Division by the geometric lower bound proves the relative estimate for every large even order. [Exact finite checks](check-F9-geometric.py) and [receipt](F9-verification.txt) verify the reflection, disjoint area and largest-coordinate extraction on actual sorted rational samples; the displayed proof is independent of those checks.

Related results: D–F [F10](F10-DF-exact-centered-energy-spectrum.md) yields an alternative, somewhat weaker exponential lower for the unsigned mass via the squared energy and a pointwise upper bound; D's separate weighted-energy work concerns an upper tail. None is needed for the above lower and sign comparison.
