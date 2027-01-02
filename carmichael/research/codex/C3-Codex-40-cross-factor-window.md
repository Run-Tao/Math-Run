# Codex 40 · A cross-factor second moment and a centered window deletion

2 January 2027. **PROVED restricted bounds.** Use the weak rows and scales in [Note 39](C3-Codex-39-weak-conic-rigidity.md). In particular $b,b'$ can differ, $a_1,a_2$ can have arbitrary mutual gcd, $\delta$ is signed and there is no assumed individual full lift. Write $A=Z^{13}$, $C=Z^{17}$, $M=Z^{18}$. Weights may include the original bounded nonnegative smooth cutoffs and any row restrictions. All divisor losses are absorbed by $\preceq$.

At fixed $c$ let $I=(d,\delta)$ and let $F_c(I)$ count all weak rows giving $I$, summed over both labels and all admissible $b$. The cyclic kernel $K_c(v)=(m-\|v\|_c)_+/m^2-1/c$ has $m\asymp Z^5$ as in [Note 32](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-32-centered-short-window.md). The target is $Z^{46+\epsilon}$ for the signed covariance over all partner rows. The estimates below bound selected parts in absolute value without removing the centering on what remains.

## 1. A second moment with the physical factor summed out

We have
$$
               \sum_{c,I}F_c(I)^2\preceq Z^{44}.                 \tag{1}
$$
The same upper bound holds with $I$ replaced by the single integer $d\delta$. We give two proofs of (1), as each permits a different extension.

**First proof.** For a row $r$ put $D_r=(c,dH)$ where $H=a_1+a_2$. The fixed-difference argument of Note 39 §2 with modulus $c$ in place of $q$ shows
$$
      F_c(d,\delta)\preceq 1+ A D_r/C .
$$
Indeed every other first label is in divisor-many classes of stride at least $c/D_r$. For each such label, $b'$ divides $L'\delta-d\ne0$ ($L'=a'_1a'_2$). For fixed original labels,
$$
 \sum_{r\text{ on these labels}}D_r
 \le\sum_{\substack{D\mid |dH|\\D\ll C}}
       D\!\!\sum_{\substack{r\text{ on these labels}\\D\mid c}}1
 \preceq\sum_{\substack{D\mid |dH|\\D\ll C}}D(1+M/D)
 \preceq M .
$$
Each lift is in one class modulo $D$ and $b,c$ are recovered by divisors. Summing $F_c(I)$ over the anchor rows proves (1). Grouping $d,\delta$ by the nonzero integer $d\delta$ costs a divisor bound by Cauchy. More generally any map of $I$ with subpower multiplicity is allowed.

**Second proof.** Same labels and same $\delta$ cost $\preceq A^2 M$ by factoring $L\delta-d$. For **different** labels with the same $d,\delta$, write $a=a_1$, $a'=a'_1$. Then
$$
               c\mid d(a'-a)(a'+a+d)\ne0,
$$
by using both raw congruences and cancelling units. Choose $a,a',d$, then $c$ by divisors. There are $O(M/C)$ possible $\delta$ and divisor-many $b,b'$. In fact this off-diagonal part is
$$
                      \preceq A^3 M/C=Z^{40}.                   \tag{2}
$$
This proof uses no determinant, curve cover or completed moment.

## 2. Partner rules depending on the modulus

For each $c,v$ choose an arbitrary bipartite graph on the values of $I$ on two sides. Use either $I=(d,\delta)$ or $I=d\delta$ consistently. If degrees on the two sides are at most $D_1,D_2$ and $\sqrt{D_1D_2}\preceq Z^2$, then
$$
 \sum_c\sum_{\substack{r,r'\text{ at }c\\(I_r,I_{r'})\text{ an edge at }v=x_{r'}-x_r}}
                   \omega_r\omega_{r'}|K_c(v)|\preceq Z^{46}.   \tag{3}
$$
For fixed $c,v$ discard the residue restriction only in the edge count, bound it by $\sum_{I\sim I'} F_c(I)F_c(I')$, and apply Cauchy over edges. The result is bounded by $\sqrt{D_1D_2}\sum_I F_c(I)^2$. Use $\sum_v|K_c(v)|\le2$ and (1). Equivalently one can require the operator norm of the nonnegative adjacency matrix on counting $\ell^2$ to be $\preceq Z^2$.

For a graph independent of $v$ replace $Z^2$ by $Z^7$, by counting each pair just once with $|K_c|\ll Z^{-5}$. For instance one may delete every partner with
$$
                    |d\delta\pm d'\delta'|\le Z^7 .
$$
There is no constraint on either physical $b$ and no near-label or near-$\delta$ restriction in this example.

## 3. Eleven powers for prescribed differences

Fix a sign $\sigma=\pm1$. Choose for each ordered label pair $a_1,a_2$ a list of at most $Z^{24+o(1)}$ triples
$$
                      (a'_1,a'_2,\Delta)
$$
of partner labels and integer shifts, all of polynomial height. The list can depend arbitrarily on the anchor **labels**, independently of $c,b,b'$ and the lifts. Select partners satisfying
$$
                         \delta'=\sigma\delta+\Delta .
$$
The contribution to (3) still fits $Z^{46+\epsilon}$. In particular for any $D,E\ge1$ with $DE\le Z^{11}$ one may select the entire set
$$
        |d'-d_0|\le D,\qquad |\delta'-\sigma\delta-\Delta_0|\le E,    \tag{4}
$$
where $d_0$ is prescribed by the anchor labels and $\Delta_0$ can be any integer prescribed by **all four labels**. One can replace the first difference restriction by a restriction of the same width on either single partner label. In (4) there are $O(ADE)$ choices per anchor label pair. Dyadic summation allows the product condition on the two actual distances with each padded by one.

To prove this, form
$$
                R=d'L-\sigma dL'-\Delta LL'.
$$
Every selected pair has $c\mid R$. For $R\ne0$ the entire count is
$$
                \preceq Z^{26+24} M/C=Z^{51}
$$
because $c$ is recovered by divisors, $\delta$ is in one class modulo $c$, $\delta'$ is then fixed and $b,b'$ are divisors of respective nonzero raw numerators. Applying $|K_c|\ll Z^{-5}$ proves the claim on this part.

For $R=0$ the two rational inverse gaps $d/L,d'/L'$ have size $O(1/A)$, so $\Delta=0$. The identity $d'/L'=\sigma d/L$ gives divisor-many partner labels even if the list is discarded, by
$$
              (\sigma d a'_1-L)(\sigma d a'_2+L)=-L^2 .
$$
Choose the original labels and $\delta$, then the physical factors by divisors. This part costs $\preceq Z^{44}$ before the kernel.

Two variants follow from the same proof.

1. With only $\delta'\equiv\sigma\delta+\Delta\bmod c$ require list size $Z^{23+o(1)}$ and $|\Delta|\ll M$ (the same $R$ test applies). In the nonzero case pay $O((M/C)^2)$ lifts. For $R=0$ pay at most another $O(M/C)$ choices of $\delta'$ after the original data. Thus the full analogue of (4) holds for cyclic lift distance with $DE\le Z^{10}$ and $|\Delta_0|\ll M$.
2. Allow the lists for exact differences to vary with the signed least representative of $v=x_{r'}-x_r$, using at most $Z^{19+o(1)}$ entries per $v$. For fixed integer $v$, before the kernel the bound is $\preceq Z^{46}$ by the same count (the $R=0$ term is at most $Z^{44+\epsilon}$). Sum using the uniform majorant
$$
     |K_c(v)|\ll Z^{-5}\mathbf1_{|v|\ll Z^5}
                      +Z^{-17}\mathbf1_{|v|\ll Z^{17}}
$$
on the chosen representatives, whose total over all integers is bounded. Thus this choice can depend on $v$ but must still be independent of $c$ for each integer representative.

The counted families can be united before subtracting them, by absolute values. The residual covariance in Note 32 (8) remains **signed** and unproved. In particular the eleven powers in (4) do not include a free direction of length $Z^{13}$, and the analysis has given no permission to substitute a raw complete second moment for the window. [Finite verification](check_cross_factor_window.py) checks the arithmetic of the deletions and the graph inequality on small samples.
