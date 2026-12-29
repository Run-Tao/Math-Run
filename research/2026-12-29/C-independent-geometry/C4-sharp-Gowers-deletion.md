# C4. Sharp all-fixed-order Gowers-norm cost to erase genuine Goldbach correlations

Independent route C • 2026-12-29 • **Unconditional**. The upper bound holds at *arbitrary prescribed* centers; for a suitable positive-density supply of centers we also prove that their original correlations were large and determine the exact order of the perturbation. No claim that all centers have large original correlations, no claim of first occurrence in the literature.

## Definitions and assertions

Let \(X\to\infty,\ L=\log X\), and let \(G=\mathbb Z/Q\mathbb Z\), where \(4X\le Q\le5X\) is any integer. Identify residues with their representatives in \([0,Q)\). Put \(I=[X/3,2X/3]\), \(w(n)=1_{n\in I,\ n\ {\rm prime}}\log n\) (zero off support), and \(\kappa(u)=u/\varphi(u)\) for positive integers \(u\). For any set \(F\) of \(r\) even integers in \([X,11X/10]\), put
\[
 w_F(n)=w(n)\,1_{\{\forall f\in F,\ f-n\ \text{not prime}\}},\qquad D_F=w-w_F\ge0.
\]
This is a common 0/1 deletion on genuine primes, not free signed reweighting. Write \(C_f(w)=\mathbb E_{n\in G}w(n)w(f-n)\). In these ranges cyclic equality is integer equality: no different actual sum can be congruent to \(f\) modulo \(Q\). Clearly \(C_f(w_F)=0\) at every \(f\in F\).

**Theorem A (any F).** For every fixed \(d\ge1\) and sufficiently large \(X=X(d)\),
\[
 \|D_F\|_{U^d(G)}\ \ll_d\ \frac1L\sum_{f\in F}\kappa(f). \tag{1}
\]
This is one **full power** of \(\log X\), not merely \(L^{-1/2^d}\). For instance, if \(r=o(L/\log\log X)\) then the perturbation tends to zero in every fixed Gowers norm, without selecting the centers. Constants are not uniform in \(d\).

**Theorem B (matching true signal).** There exist absolute positive constants \(a,b,c\). For every sufficiently large \(X\) there is a pool \(S_X\) of at least \(aX\) even \(f\in[X,11X/10]\) with \(\kappa(f)\le b\) and \(C_f(w)\ge c\). For every \(1\le r\le c' L\) one can select \(r\) distinct members \(F\) of this pool, so that, simultaneously for all fixed \(d\) in the usual asymptotic sense,
\[
 c''r/L\ \le\ \mathbb E D_F\ \le\ \|D_F\|_{U^d(G)}\ \ll_d r/L,
 \qquad C_f(w)-C_f(w_F)\ge c\quad(f\in F). \tag{2}
\]
Here \(F\) can be chosen independently of \(d\). In particular, already for \(r=1\) an actual central Goldbach correlation changes by a constant while the perturbation has order \(1/\log X\) in **every fixed order**. These centers have been proved rich by averaging; (2) does not assert this for a designated external center. For \(r=o(L)\) the norm cost in (2) vanishes even when the number of erased rich centers grows.

## A sieve observation used twice

Suppose \(m\) fixed affine forms of leading coefficients \(\pm1\) have distinct integral roots \(z_i=O_m(X)\). Count the integers in an interval of length \(O_m(X)\) where all these form values are true primes of size \(\asymp X\) (additional interval restrictions can be retained or dropped after sieving). Then
\[
 \#\ \ll_m\ \frac X{L^m}\prod_{i<j}\kappa(|z_i-z_j|). \tag{3}
\]
Indeed sieve by all primes \(2m<p<X^{u_m}\) for a small fixed \(u_m>0\). If \(\nu(p)\) distinct roots occur modulo \(p\), then \(\nu\le m\). The ratio of the surviving local density to \((1-1/p)^m\) is at most \((1-1/p)^{-(m-\nu)}\) by Bernoulli's inequality. In a collision cluster with \(v\) roots the deficit is \(v-1\le\binom v2\); hence the loss is at most one factor \((1-1/p)^{-1}\) for each colliding pair, proving the product in (3). Omitted small primes cost \(O_m(1)\). The quadratic Selberg sieve with \(R=X^{1/10}\) and multiplicity remainders \(O(m^{\omega([d,e])})\) gives error \(X^{1/5+o_m(1)}\), absorbed in (3). See [C1, §4](C1-prime-bicliques-GRH.md) or [C2](C2-selective-prime-deletion.md) for the weights and elementary truncation proof; that sieve step is unconditional.

We will also use for each fixed \(b\ge1\)
\[
 \sum_{1\le u\le T}\kappa(u)^b\ll_b T. \tag{4}
\]
Expand \(\kappa(u)^b=\sum_{d\mid u}v(d)\) over squarefree \(d\), with local \(v(p)=(1-1/p)^{-b}-1=O_b(1/p)\). The sum is at most \(T\prod_p(1+v(p)/p)\), finite.

## Proof of A: all-corner true-prime moments

Since \(D_F\) is real and nonnegative, \(\|D_F\|_{U^d}^{K}=\mathbb E_{x,h_1,\dots,h_d}\prod_{\omega\in\{0,1\}^d}D_F(x+\omega\cdot h)\), \(K=2^d\). This is the usual normalized cube definition including repeated corners. If \(F=\varnothing\) the estimate is trivial; otherwise bound the product by summing choices \(f_\omega\in F\) of **one actual complementary prime witness at every corner**. For a chosen assignment all \(2K\) quantities
\[
 n_\omega=(x+\omega\cdot h)\bmod Q,\qquad f_\omega-n_\omega
\]
must be prime; \(n_\omega\in I\), so all \(2K\) values are \(\asymp X\). Multiplicity from several possible witnesses is an upper bound. The product of the *original* log weights costs at most \(L^K\).

Use integer representatives of \(x,h_i\) in \([0,Q)\). Split by the finitely many wrap labels \(e_\omega=\lfloor(x+\omega\cdot h)/Q\rfloor\in\{0,\ldots,d\}\). There are at most \((d+1)^K\) wrap patterns. For fixed \(h,e\), \(x\) ranges over an interval intersection (possibly empty). Each corner yields two affine forms in \(x\) with roots
\[
 u_\omega=-\omega\cdot h+e_\omega Q,\qquad u_\omega+f_\omega.
\]
Within a corner their nonzero difference is exactly \(f_\omega\). A difference from distinct corners equals \((\omega'-\omega)\cdot h+B\), where \(B\) is independent of \(h\), after fixing the wrap pattern and the witnesses. Some coordinate coefficient is \(+1\) or \(-1\). For fixed values of all the other coordinates at most one value makes this difference zero. Therefore the union of exceptional \(h\)'s for which any roots agree is \(O_d(1/Q)\) in *normalized* measure. Bound their \(x\)-average trivially by \(L^K\), rather than applying a sieve to duplicate forms.

For all other \(h\), (3) applies to the \(x\)-sum. The within-corner factors contribute \(\prod_\omega\kappa(f_\omega)\). For every remaining root difference \(\Delta\), after fixing all but one coordinate, \(0<|\Delta|=|B'\pm h_j|\ll_d X\) for the nonexceptional \(h\) in question. Its \(b\)-th moment after deleting zero is \(O_{b,d}(1)\), by majorizing the sum by twice (4) over \(1\le u\le C_d X\) and dividing by \(Q\asymp X\). Hölder, with the finite number of cross-corner differences as exponent, bounds their *joint* product mean by \(O_d(1)\). There is no independence assumption and **no genericity condition on the assigned centers**, which may repeat. For one choice of witnesses, normalized over \(x,h\), the weighted contribution is thus at most
\[
 O_d\left[L^{-K}\prod_{\omega}\kappa(f_\omega)+L^K/X\right].
\]
The same is true after summing the bounded number of wrap patterns. Sum over \(F^K\), absorb \(r^K L^K/X\le L^{-K}(\sum_F\kappa)^K\) for fixed \(d\) and large \(X\). Taking the \(K\)-th root gives (1).

## Proof of B: actual changes, matching lower bound

Pick a fixed inner prime interval, for example \([0.50X,0.53X]\). The prime number theorem gives log-weighted mass \(\gg X\); all sums of two such primes fall in \([X,11X/10]\). Consequently \(\sum_{f\in[X,11X/10]} C_f(w)\gg X\). The two-form estimate (3) gives \(C_f(w)\ll\kappa(f)\) for all even \(f\); odd centers contribute zero since the interval excludes 2. By (4) with exponent 2, centers with \(\kappa(f)>B\) contribute \(O(X/B)\) to the sum. First take \(B\) large, then take a small fixed threshold for \(C_f(w)\). The remaining sum is \(\gg X\) and each term is \(O(B)\); this proves the positive-density assertion for a pool \(S_X\) with absolute constants, including with \(Q\in[4X,5X]\).

For \(f\in S_X\) let \(E_f=\{p\in I:\ p,f-p\text{ are prime}\}\). We do not require \(f-p\in I\) in this definition. The lower \(C_f(w)\gg1\) implies \(|E_f|\gg X/L^2\), since a term in that central correlation has weight at most \(L^2\). For distinct \(f,g\in S_X\), (3) with roots \(0,f,g\) gives
\[
 |E_f\cap E_g|\ \ll X L^{-3}\kappa(f)\kappa(g)\kappa(|f-g|)
 \ll X L^{-3}\kappa(|f-g|).
\]
All three candidates are \(\asymp X\). Over the full pool of ordered pairs \(f\ne g\), the average of \(\kappa(|f-g|)\) is \(O(1)\), by (4) with exponent 1 and the positive density of the pool. Thus an \(r\)-subset exists with \(\sum_{f<g\in F}\kappa(|f-g|)\ll r^2\): use the expectation for sampling without replacement, or the zero sum for \(r=1\). Bonferroni then gives
\[
 \Big|\bigcup_{f\in F}E_f\Big|\ \ge a_1 rX/L^2-a_2r^2 X/L^3\ \gg\ rX/L^2
\]
for \(r\le c'L\) with \(c'\) sufficiently small. Those true primes all have log weights \(\asymp L\), and the union is exactly the deleted central support. Therefore \(\mathbb E D_F\gg r/L\). The general inequality \(|\mathbb E g|\le\|g\|_{U^d}\) follows from the cube Cauchy–Schwarz inequalities (equality for \(d=1\)). Combining this with (1), and \(\kappa(f)\le b\) on the chosen pool, proves (2).

## Scope

This is a scale-sensitive obstruction for every fixed-order Gowers metric, using the original log-prime weight and the same unweighted prime subset, with a true matching lower bound, not a formal finite group coloring example. It does not contradict any generalized von Neumann inequality for bounded-complexity nonparallel systems: the forms \(n,f-n\) have parallel linear parts and the normalized prime weights are unbounded. It does not rule out a method using more precise information at order \(1/\log X\), unbounded order, a norm designed for the reflection, or another primality constraint.

Run **node verify-C4.mjs** in this directory. The JSON receipt checks exact cyclic cube counts on small true-prime sets, marker domination, wrap handling, local collision multiplicities and the mean lower bound. These are finite mechanism checks for unweighted cubes, not a test of asymptotics; no formal Lean proof asserted.

