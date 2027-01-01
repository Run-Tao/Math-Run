# C3-Codex-12 · A larger finite fourth-moment range and a smaller sampled target

31 December 2026 · Codex · PROVED partial bounds · independent AI review passed · external review pending · unconditional partial estimates and conditional transfer

We use [C3-229](https://github.com/Run-Tao/Math-Run/blob/17b9c87cd79f4890f1fa5f8a2a5a1b69287d60d9/carmichael/research/2026-12-31/C3-229-cyclic-divisor-centered-variance-and-fourth-target.md) at 17b9c87cd7, in particular its variance (V), absolute exact diagonal (D4) and construction of rational witnesses. This note separates two different reductions. The first one extends the unconditional finite-interval estimate of §7 there by conditioning on the common divisor of the two additive denominators. The second one removes large common divisors of the two original moduli from the **sampled** problem. They can be used together. The full fourth moment remains open.

## 1. Notation and statements

Write $\preceq$ for a bound up to $O_\varepsilon(X^\varepsilon)$, with polynomial-height data as in C3-229. Take $A\lesssim B$, $Q\asymp B^2$, and positive integers $q\asymp Q$ in a fixed interval. Fix an integer $t>0$, a unit $z\bmod t$ and an interval of length $O(L_*)$ with $J_t=L_*/t\ge1$. For this section write $j=J_t$. For $a\asymp A$ coprime to $t$, let $I_a$ consist of the integers $\ell$ in that interval with $(\ell,a)=1$ and $\ell\equiv a z^{-1}\bmod t$. Set
$$
 C_{a,e}(q)=\#\{\ell\in I_a:q\ell\equiv t\bmod e\},\quad
 f_a=C_{a,a},\quad F=\sum_a f_a .
$$
For $d\mid a$ the part of $f_a$ with exact additive denominator $d$ is
$$
 b_{a,d}(q)=\frac1a\sum_{e\mid d}\mu(d/e)e C_{a,e}(q).
$$
This follows by projecting onto periods dividing $e$ and Möbius inversion. Put $h_a=\sum_{d\mid a,\ d>j} b_{a,d}$ and $F_{\rm high}=\sum_a h_a$. When there are no high modes their entire contribution vanishes.

Consider the square of $F_{\rm high}$, retaining any subset of the ordered indices $(a_1,d_1,a_2,d_2)$ independent of $q$, with $d_i>j$. For each term $b_{a_1,d_1} b_{a_2,d_2}$ put
$$
 g=(d_1,d_2),\quad L=[d_1,d_2],\quad
 n=\text{reduced denominator of a resulting frequency},\quad c=L/n.
$$
Brackets denote lcm. Include $n=1$ for the constant mode. A projection onto $n$ keeps **all** reduced numerators for that denominator. We may also select any subset of these $n$ for each ordered index, independent of $q$.

**Theorem 1.** For any $Z\ge1$ let $P$ be the sum of retained terms projected as above, subject to
$$
 \boxed{\quad n\le BZ\quad\text{or}\quad L n\le B^2 Z^2\min(g,j).\quad} \tag{1}
$$
Then unconditionally
$$
 \sum_{q\asymp Q}|P(q)|^2\preceq Q j^2 Z^2. \tag{2}
$$
Fixed constants in (1) are harmless. In particular $Z=1$ covers every pair with $L\le B\sqrt{\min(g,j)}$, including all its frequencies. For denominators without cancellation ($n=L$) this is the full new cutoff. With cancellation use (1) directly. It is essential here to preserve the numerator sums when applying conditional averaging.

**Theorem 2.** In the actual sampling of C3-229 §4 let
$$
 V=B/\sqrt M,\quad L_0=A/V,\quad J=L_0/V,\qquad J\ge1.
$$
For each dyadic shortest-vector annulus $\lambda_1\asymp\lambda\lesssim1$ in that construction take
$$
 G_0=\max(1,\lambda\sqrt{L_0}),\qquad Z=\max(1,\lambda^{-2}).
$$
Let $P_{\rm rem}$ be the square polynomial restricted to indices and projected frequencies with **all three** conditions
$$
 \boxed{\quad (a_1,a_2)<G_0,\qquad n>BZ,\qquad
 L n>B^2 Z^2\min(g,j).\quad} \tag{3}
$$
It suffices to prove (2) for this remainder, uniformly for the witness data used there. A summed version specified below suffices as well. This would give
$$
 N_{m\text{-only}}\preceq AM+B^2\sqrt{L_0}. \tag{4}
$$
This conditional conclusion matches C3-229. It uses the same low-rational input for the very skew annuli. No new global exponent follows.

For example, with $A=B=T^3$, $M=T^4$ and $\lambda\asymp1$, take $t\asymp T$, $L_*\asymp T^2$, $j\asymp T$. C3-229 §7 covers $L\lesssim T^3$. If $g\asymp T^\gamma$ with $0<\gamma<1$, (1) covers $L\lesssim T^{3+\gamma/2}$ in full. At the same time one may omit original pairs with $(a_1,a_2)\ge G_0\asymp T$ from the sampled target, regardless of their lcm. Pairs with $g=1$, $n=L\asymp T^6$ and small original gcd remain a central obstacle.

## 2. A conditional mean-square bound

Fix $u\mid d$ and a residue $v\bmod u$. Let $\mathbb E_v$ denote uniform average modulo $d$ conditional on $q\equiv v\bmod u$. For $e\mid d$ and $w=(e,u)$, a given $\ell$ contributes with probability $w/e$ if $v\ell\equiv t\bmod w$, and zero otherwise. This uses the Chinese remainder theorem. The compatible $\ell$ belong to at most one class modulo $w$, because $(t,w)=1$. Since $I_a$ is in a single class modulo $t$, there are $O(1+j/w)$ of them. This includes $w=1$. Thus
$$
 \mathbb E_v C_{a,e}\ll(j+w)/e,\quad
 \mathbb E_v |b_{a,d}|\preceq (j+u)/A,\quad
 \|b_{a,d}\|_\infty\preceq d/A .
$$
The last bound uses $d>j$ and $C_{a,e}\ll1+j/e$. Consequently
$$
 \mathbb E_v |b_{a,d}|^2\preceq d(j+u)/A^2. \tag{5}
$$

Uniform $q\bmod L$ gives independent residues modulo $d_1,d_2$ conditional on their common residue modulo $g$. Apply (5) with $u=g$ to the first factor and average the second with $u=1$. It follows that
$$
 \|b_{a_1,d_1} b_{a_2,d_2}\|_{2,L}^2
 \preceq d_1d_2\, j(j+g)/A^4,
$$
where the norm uses uniform probability modulo $L$. Projecting this product onto any union of exact denominators only decreases its norm. At fixed $d_1,d_2$ there are $O(A^2/(d_1d_2))$ choices of $a_1,a_2$. By the triangle inequality, after summing any allowed selection of projected products at these two denominators the squared norm is at most
$$
 \preceq \frac{j(j+g)}{d_1 d_2}. \tag{6}
$$
This estimate deliberately keeps $j+g$ when the common residue nearly determines the short progression.

## 3. Frequency multiplicities and the finite interval

First treat $n\le BZ$. The absolute diagonal bound of C3-229 §6 applies even to our selections. Indeed replace the aggregate coefficient for each primitive numerator $r\bmod d$ by
$$
 \widetilde G_{d,r}=\sum_{a\asymp A,\ d\mid a,\ (a,t)=1}
   \frac1a\left|\sum_{\ell\in I_a}e(-rt\bar\ell/d)\right|,
$$
where $e(x)=\exp(2\pi i x)$ and the bar is the modular inverse. Its squared numerator norm is $\preceq j/d$. The Cauchy and Parseval argument of C3-229 §2 uses only squared absolute values before summing over $a$. Explicitly there are $O(A/d)$ moduli and $O(j+j^2/d)$ pairs of progression elements agreeing modulo $d$ for each modulus. The displayed coefficients therefore satisfy the same hypothesis as in (D4). By absolute domination of the exact four-frequency relations, the sum of squared aggregated coefficients of this part of $P$ is $\preceq j^2$. Reduced frequencies of denominator at most $BZ$ have circular separation at least $(BZ)^{-2}$. The additive large sieve gives (2) here.

For the remaining part take dyadic blocks
$$
 d_i\asymp D_i,\quad g\asymp G,\quad L\asymp L',\quad n\asymp N,\quad c\asymp C.
$$
We have $N\gg BZ$, $L'\asymp NC$, and $L'N\ll B^2Z^2\min(G,j)$. There are $O(D_1D_2/G)$ ordered pairs of denominators in a block, by summing multiples of integers of size $G$. A given reduced frequency of denominator $n$ comes from at most $\preceq C$ denominator pairs. Indeed $L=nc$ has $O(C)$ choices, and $d_1,d_2$ both divide $L$. Cauchy on this multiplicity, Parseval for each pair and (6) show that the squared coefficient norm after aggregation is
$$
 \preceq C\frac{D_1D_2}{G}\frac{j(j+G)}{D_1D_2}
 \ll \frac{C j^2}{\min(G,j)}.
$$
The large sieve at separation $\gg N^{-2}$ now gives a finite-interval squared norm
$$
 \preceq (Q+N^2)\frac{C j^2}{\min(G,j)}
 \ll \frac{L'N j^2}{\min(G,j)}
 \ll B^2 Z^2 j^2.
$$
The logarithmic number of blocks is absorbed in $\preceq$. This proves Theorem 1. The argument would lose a factor if one used the lcm in place of the reduced denominator for the spacing.

## 4. Removing large original gcds on the sample

Here assume $q>t>0$ as in the intended sampling. For any $G_0\ge1$ put
$$
 P_{\rm big}=\sum_{(a_1,a_2)\ge G_0}h_{a_1}h_{a_2}.
$$
The sum is over ordered pairs. We claim the pointwise bound
$$
 |P_{\rm big}(q)|\preceq (1+L_*/G_0)(F(q)+j). \tag{7}
$$
Indeed $|h_a-f_a|\preceq j/A$ from the formula for $b_{a,d}$ with $d\le j$. For fixed $a_1$, take the union over $u\mid a_1$, $u\ge G_0$, of $u\mid a_2$. The errors $j/A$ sum to $\preceq j/G_0$. In the positive part each $\ell$ satisfies $q\ell\equiv t\bmod u$. Since $(t,u)=1$, this allows at most one residue class, hence $O(1+L_*/u)$ integers in the common interval. For each, $a_2\mid q\ell-t\ne0$ allows divisor-many choices. This proves (7) after summing $|h_{a_1}|\le f_{a_1}+O_\varepsilon(X^\varepsilon j/A)$. No pointwise positivity of a primitive frequency block was assumed.

Let $P_{\rm small}=F_{\rm high}^2-P_{\rm big}$. Using $|F-F_{\rm high}|\preceq j$, inequality (7) and the quadratic inequality for $F\ge0$ give
$$
 F(q)\preceq j+1+L_*/G_0+|P_{\rm small}(q)|^{1/2}. \tag{8}
$$
For instance first bound $F^2$ by a constant times $|P_{\rm small}|+X^\varepsilon((1+L_*/G_0)(F+j)+j^2)$ and absorb the linear term with a square. This is a reduction of the sampled upper bound. The full fourth moment need not be estimated for the discarded pairs.

## 5. Transfer to the actual witnesses

Use the non-extreme annuli of C3-229 §4, with the same polynomial heights, bounds on witness coordinates and choices of arbitrarily small subpower enlargements. We recall the precise input. For $s=b+c$, $q=bc$, $a,b,c$ pairwise coprime and $b,c\asymp B$, the condition is $q\mid(am+1)s+a$, $m\asymp M$. On an annulus one has a sample of $(q,t,z)$ with total multiplicity $\preceq Q\lambda^2$ and individual multiplicity $\preceq1$, for which the tuple count is bounded by the sampled sum of $F_{t,z}(q)$. Here
$$
 V\lambda\ll t\preceq V/\lambda,\qquad
 L_*\preceq L_0/\lambda,\qquad 1\le j\preceq J/\lambda^2,\qquad q>t .
$$
Use a common interval per $t,z$ containing all allowed $\ell$. Very skew annuli already cost $\preceq AM$ by the low-rational estimate used in C3-229. We restrict this transfer to the parameter ranges of that witness construction.

With $G_0$ in Theorem 2, $L_*/G_0\preceq\sqrt{L_0}/\lambda^2$ even if $G_0=1$. The first three terms in (8) cost $\preceq Q(J+\sqrt{L_0})$. Decompose $P_{\rm small}$ into the part in (1) and the remainder in (3). For either part $P$ it suffices that
$$
 \sum_{t,z}\sum_{q\asymp Q}|P(q)|^2
 \preceq Q L_0^2/\lambda^6. \tag{9}
$$
Indeed Hölder on the sample bounds the contribution from $|P|^{1/2}$ by
$$
 \preceq (Q\lambda^2)^{3/4}(Q L_0^2/\lambda^6)^{1/4}=Q\sqrt{L_0}.
$$
For (1) the estimate (9) follows from (2), since $Z^2\ll\lambda^{-4}$ and summing $j^2$ over $t,z$ costs $\preceq L_0^2/\lambda^2$ by $\sum_{t\preceq V/\lambda}t/t^2\preceq1$. For (3) condition (9) is open. As $QJ\asymp AM$, this proves the claimed implication after summing annuli.

## 6. A surviving obstruction with four distinct primes

The [C3-232 obstruction](https://github.com/Run-Tao/Math-Run/blob/5c612fb69e3f5f19e0f2abf56196b27b8162b0bd/carmichael/research/2026-12-31/C3-232-cyclic-fourth-unsigned-near-energy-obstruction.md) also persists after (3), even if one first aggregates all terms at each identical pair frequency. Here are details in the balanced range. Take integer $A=B$, $Q\asymp A^2$, $\lambda\asymp1$, $t\asymp A^{1/3}$, $L_*\asymp A^{2/3}$, $j\asymp A^{1/3}$ and the interval $[1,\lfloor L_*\rfloor]$. Use $A<a\le2A$. Let $p,p'$ be distinct primes in that interval of moduli. Their frequencies have $a_i=d_i$ equal to the corresponding prime, $n=L=pp'$, $g=1$, and survive (3). Every occurrence of this reduced denominator in the full square requires $p,p'$ to divide its two original moduli in one order. Each prime has only one multiple there. Thus the coefficient at $r/p+s/p'\bmod 1$ for nonzero residues is exactly
$$
 2G_{p,r}G_{p',s}.
$$
Indeed the residues are unique by CRT and swapping gives the same complex phase. Here $G$ denotes the actual coefficients of C3-229.

Take unordered pairs of distinct primes. With $m\asymp A/\log A$ such primes, the sum of absolute aggregated coefficients on these grids is $\gg m^2$, by $\sum_r |G_{p,r}|\gg1$ in C3-232. Partition the circle into $O(Q)$ arcs of length at most $1/(10Q)$. The mass of pairs of grid points in the same arc, weighted by the product of absolute coefficients, is $\gg m^4/Q$ by Cauchy. We can discard all comparisons of grids sharing a prime. There are $O(m^3)$ such grid pairs. Each grid has spacing $\gg1/Q$, so the comparison graph for two fixed grids has bounded degree on both sides. The coefficient norm on either grid is $O(j/A)$ by $\sum_r|G_{p,r}|^2\ll j/p$ and the product formula. Thus all discarded mass is
$$
 \ll m^3 j^2/A^2=o(m^4/Q).
$$
This leaves $\gg A^2/\log^4 A$ unsigned near-frequency mass even with four distinct primes. None of those relations is exact by reduction at any of the four primes. The same argument works with $j^2=o(A/\log A)$ whenever the other stated prime-grid and survival conditions hold. Restricting the interval to positive $\ell$ here only specifies an admissible test case for the proposed uniform estimate. As in C3-232 the large absolute mass gives no lower bound on the signed finite fourth moment.

[Exact checks](check_centered_pairs.py) · [Lean arithmetic](C3CenteredPairs.lean) · [record](12-verification.txt) · [independent review](../../review/codex/PR7-independent-review.md). The checks address finite identities and inequalities. The remaining large-denominator estimate in (9) requires additional cancellation on a finite interval.
