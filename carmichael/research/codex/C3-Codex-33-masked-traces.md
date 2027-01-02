# Codex 33 · Two traces with the other-label congruence left in

2 January 2027 · PROVED finite and arithmetic bounds below. The signed C3-543 estimate remains OPEN. No lifting from unmasked mixing is used.

## 1. A physical fourth trace and exact rectangle classification

Use [Note 32](C3-Codex-32-centered-short-window.md) at the same cap. Here restrict to **coprime** labels $p=a_1,p'=a_2$, $L=pp',d=p'-p$. They may be composite. In particular $(d,L)=1$. Call $(b,c)$ an edge if the physical interval and unit conditions hold and
$$
       bct\equiv-d\bmod L,\qquad 0<|t|\ll T=Z^{12}. \tag{1}
$$
This is necessary for a weak row. There is at most one such $t$ and it is a unit. We can keep every weak lift, weight, nonzero harmonic and actual coprimality mask. For any matrix $U$ on these edges with $|U_{bc}|\le1$ we have
$$
 \operatorname{Tr}((UU^*)^2)\ll_\epsilon Z^{21+\epsilon}. \tag{2}
$$
This includes the matrix of exact phases $e_c(\nu x_r)$ and any further deletions. A complete sum with no label conditions is unnecessary here.

The two degree bounds are $\ll 1+CT/L\ll Z^3$ per $b$ and $\ll 1+BT/L\ll Z$ per $c$, up to divisor losses: for the first, $ct$ is in one class modulo $L$ and each nonzero value has divisor-many factorizations. Thus there are $\ll Z^{18}$ edges. Write $m(b,b')$ for the codegree. Then $\sum_{b,b'}m(b,b')\ll Z^{19}$ by summing squared degrees at $c$. The crude combination of Schur and Frobenius bounds for the fourth trace costs $Z^{22}$.

For a common neighbour, $bt\equiv b't'\bmod L$. Two such witnesses give $t_1 t'_2=t_2 t'_1$ as integers since $2\max|t|^2<L$. Write $(t,t')=h(i,j)$ with primitive signed ratio $(i,j)$, $i>0$, common to all witnesses, $R=\max(|i|,|j|)$. Now $L\mid bi-b'j$ and $ch$ lies in one class modulo $L$. Consequently
$$
          m(b,b')\ll_\epsilon Z^\epsilon(1+CT/(LR)).
$$
If $bi\ne b'j$, then $R\gg L/B\asymp Z^{11}$ so $m\ll Z^\epsilon$. All $R\gg Z^3$ likewise contribute at most $Z^{19+\epsilon}$ to $\sum m^2$. For smaller $R$, $bi=b'j$ gives $b=g j,b'=g i$. In a dyad $R\asymp R_0$ there are $O(BR_0)$ ordered choices by choosing $i,j,g$. Their squared codegrees cost $\ll Z^\epsilon BR_0(Z^3/R_0)^2\ll Z^{21+\epsilon}$. Summing proves (2). This count includes all repeated vertices and hence makes no inference from a simple-cycle approximation.

In fact in every rectangle supported on four edges write $t_{ij}=h r_i s_j$ with the two signed vectors primitive. This factorization follows from the integer rank-one identity just proved by taking primitive columns. If both $b_1r_1\ne b_2r_2$ and $c_1s_1\ne c_2s_2$, then the two nonzero differences are multiples of $L$ by (1). Hence $\max |r_i|\max |s_j|\gg L^2/(BC)=Z^{20}$, impossible. Thus the weak lift $\delta_{ij}=(b_i c_j t_{ij}+d)/L$ agrees across each row or across each column. An arbitrary random sparse matrix does not have this rigidity.

The distinction between norms and scalar sums is substantial. Even a single entry of modulus one forces operator norm at least one, and testing by absolute unweighted interval norms costs $\sqrt{BC}=Z^{16}$. A uniform per-label scalar estimate $Z^8$ would be sufficient after harmonic normalization. No bound based just on taking this operator norm times the two interval norms can reach that scale for a nonempty unit mask.

## 2. Which group is moving?

[C3-545](https://github.com/Run-Tao/Math-Run/blob/611ff0c7dbd027037983b889473976b9aa6c5770/carmichael/research/2027-01-02/C3-545-restricted-quadratic-fourier-weil-shear-flattening.md) uses two opposite Weil shears for separate quadratic support restrictions. Its support theorem is distinct from conditioning on (1). The precise flattening input in [Bourgain–Gamburd, Annals 167 (2008), Proposition 2, pp. 630–631](https://annals.math.princeton.edu/wp-content/uploads/annals-v167-n2-p07.pdf) needs a symmetric probability with small point masses, sufficiently large counting $L^2$ norm, and small two-step mass on **every** proper subgroup. Escape is a hypothesis to check for the measure under consideration.

At a prime first label and fixed $t$, the actual low digit relation is $xy=\lambda_t\ne0$, with $x=b,y=c$ reduced modulo $p$ (or use both inverses). A unitary Fourier matrix $p^{-1/2}e_p(nxy)$ restricted entrywise to this graph on units is just $p^{-1/2}e_p(n\lambda_t)$ times a permutation. Its alternating trace of order $2k$ is $(p-1)p^{-k}$. After Markov normalization two steps return to the starting vertex. Moreover the maps $x\mapsto\lambda_t/x$ all preserve the unordered projective pair $\{0,\infty\}$. Their two-step products are dilations. This is an obstruction in the projective action even when some maps have no determinant-one representative over the field. For maps admitting lifts the lifts lie in the proper pair stabilizer, and otherwise the calculation in $\mathrm{PGL}_2$ still confines the two-step action to the torus. There is **no** escape for this direct permutation walk, irrespective of walk length. This does not refute the different shear walk, or the Fourier expansion into additive mask digits in [C3-548](https://github.com/Run-Tao/Math-Run/blob/611ff0c7dbd027037983b889473976b9aa6c5770/carmichael/research/2027-01-02/C3-548-weil-heisenberg-relative-flattening-other-factor.md).

## 3. Sixth trace with both congruences and an explicit averaged rate

A useful replacement for the failed escape test is an abelian high moment. It handles the product Fourier phase or the inverse-product phase. Keep $p\asymp Z^{13}$ fixed, sum over $p'\asymp Z^{13}$ coprime to $p$, $p'\ne p$, and let $G=(\mathbb Z/L)^\times$. For each pair choose arbitrary weights $|w_t|\le1$ on signed nonzero units $|t|\ll T$, independent of $n$. Let $\sigma=\pm1$ and $\lambda$ be a unit modulo $p$ that may depend on the labels. On $G$ put
$$
 \mathcal K_n(x,y)=\sum_t w_t\,1_{xyt=-d\bmod L}\ e_p(n\lambda t^\sigma).
$$
The two choices include $e_p(nxy)$ and $e_p(n\bar x\bar y)$ on (1). The following trace bound retains the full $p'$ condition:
$$
 \sum_{p'}\sum_{n\bmod p}
   \operatorname{Tr}((\mathcal K_n\mathcal K_n^*)^3)
   \ll_\epsilon Z^{88+\epsilon}. \tag{3}
$$
In particular the box-normalized sixth moment of the operator norm is at most $Z^{62+\epsilon}$ after division by $Z^{26}$. This is an upper bound from the trace. It yields a sixth-root mean of $Z^{31/3+\epsilon}$ versus the trivial $Z^{12}$, with no unspecified expansion constant. For a selected $|n|\ll Z^{12}$ the corresponding bound after division by $Z^{25}$ is $Z^{21/2+\epsilon}$ for the sixth-root mean. Normalization here uses box sizes, not the cardinality of a possibly much smaller selected set.

To prove it, each $t$ acts by $x\mapsto-d/(tx)$. On a multiplicative character the matrix sends it to its inverse times a unit scalar and $\sum_t w_t\bar\chi(t)e_p(n\lambda t^\sigma)$. Character orthogonality and summation over $n$ therefore bound the left side by $O(Z^{39})$ times the number of sextuples, **summed over $p'$**, satisfying
$$
 t_1t_2t_3\equiv t_4t_5t_6\bmod pp',\quad
 \sum_{i=1}^3 t_i^\sigma\equiv\sum_{i=4}^6 t_i^\sigma\bmod p. \tag{4}
$$
Either sign of $\sigma$ may be fixed in advance. If the products are equal as integers there are $\ll Z^\epsilon T^3$ sextuples by divisors, with $O(Z^{13})$ choices of $p'$. Otherwise $p'$ divides a nonzero integer of polynomial size and costs only $Z^\epsilon$. It remains to show $O(Z^\epsilon T^4)$ possibilities modulo $p$ in the actual short intervals, allowing all composite $p$.

Put $A_0=t_1 t_2$, $B_0=t_4 t_5$, so $t_6\equiv A_0 t_3/B_0\bmod p$, unique once $t_3$ is fixed. For $\sigma=1$ the linear equation on $t_3$ has coefficient $1-A_0/B_0$. For $\sigma=-1$ the linear equation on $\bar t_3$ has coefficient $1-B_0/A_0$. In either case put $g=(A_0-B_0,p)$. In a compatible case $t_3$ lies in one class modulo $p/g$, including modulus one, so there are $O(1+Tg/p)$ choices. For given $g\mid p$ and $t_1,t_2,t_4$ there are $O(1+T/g)$ possible $t_5$ by the product condition modulo $g$. Their product of bounds is $O(T)$ since $T<p$. Sum over the divisors and the three free variables. The cost is consequently $Z^{39+\epsilon}(Z^{13}T^3+T^4)\ll Z^{88+\epsilon}$.

The norm consequence survives restricting to the physical $b,c$ intervals (both shorter than $L$), unit masks, bounded separate multipliers even depending on $n$, and the extra condition $(b,c)=1$ at divisor cost. Indeed write that last indicator as $\sum_{h\mid b,c}\mu(h)$, bound each bilinear form on its restricted vectors, then apply Cauchy in $h$ and the maximal divisor function. This argument applies to **norms**, with no monotonicity claim for a signed scalar test. Allowing arbitrary $n$-dependent $t$ weights in (3) would be false: cancel the additive phase on all $t$ and test the constant character. For instance on prime labels all nonzero $|t|\le T$ are units, so the norm is then $\asymp T$. More generally the same construction on all coprime composite label pairs gives $Z^{12-o(1)}$ by inclusion-exclusion, and there are $Z^{13-o(1)}$ such partners at fixed $p$.

## 4. Limits of the transfer

At the cap (3) is useful evidence of cancellation on the full masked group, but after interval restriction even the direct Schur bound in §1 is $Z^{2+\epsilon}$. It beats the norm consequence of (3) there. Also the actual $e_c(\nu x_r)$ is not a single product character. For instance [C3-541 (6)](https://github.com/Run-Tao/Math-Run/blob/611ff0c7dbd027037983b889473976b9aa6c5770/carmichael/research/2027-01-02/C3-541-single-physical-factor-k-gap-projection.md) contains $e_b(-\nu d\overline{Lc})$ in addition to separate factors and a real correction. For the $e_L(\nu t)$ factor alone one has $|\nu t|/L\ll Z^{-2}$ on the principal range without tails, so it cannot supply a uniform power contraction. Applying (3) after absorbing an arbitrary mixed mask into $w_t$ or replacing the true $\nu$ by a new free digit would be unjustified. The missing short-window estimate is [Note 32 (8)](C3-Codex-32-centered-short-window.md), or the weaker linear discrepancy there. The high traces in this note do not prove that estimate.
