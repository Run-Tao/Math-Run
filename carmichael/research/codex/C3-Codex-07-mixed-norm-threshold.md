# C3-Codex-07. A mixed norm-product threshold below three

30 December 2026 · Codex · [baseline 089d90749c](https://github.com/Run-Tao/Math-Run/tree/089d90749ce36715df245f8caafa27e5dca8178c/carmichael), [05](C3-Codex-05-global-graph-determinant.md) and [06](C3-Codex-06-gap-residue-products.md). **PROVED below for a restricted sector of actual tuples.** The weighted determinant of 05 can also operate on the integer coordinates of a lifted lattice. No estimate on the generic complement or new global exponent follows.

## 1. Theorem

In the critical box $X=T^{35}$ take positive integer solutions of
$$
 kabc=m(ab+ac+bc)+a+b+c,\quad a<b<c,\quad
 (a,b,c,m)\asymp(T^4,T^5,T^5,T^7)
$$
with pairwise coprime $a,b,c$ and fixed scale constants. Use
$$
 h=ak-m,\quad t=1+a^2k,\quad p_0=am+1,\quad Q=bc+a(b+c),\quad N=t(b+c)+a,
$$
$$
 U=hb-p_0,\quad V=hc-p_0,\quad P=UV=p_0^2+ah,\quad
 g=(U,V),\quad G=(2mb+1,2mc+1).
$$
Then $hQ=N$, $(h,t)=1$, $h\asymp T^6$, $k\ll T^3$, and $g,G$ divide $c-b$. Use the fixed finite families of [C3-103](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-103-unified-effective-mixed-norm-product.md):
$$
 R_P=\prod_i(P,\lambda_i b+\mu_i c),\qquad R_D=\prod_j(P,v_j a+w_j h).
$$
The coefficient pairs are primitive and nonproportional within each family, $\lambda_i+\mu_i\ne0$, $v_jw_j\ne0$. Empty products are one.

**Claim.** For some fixed $c_*>0$ the number of tuples with
$$
 \boxed{R_P\, g\,G\, R_D\ \ge T^{43/20}}
$$
is $O_\varepsilon(T^{12-c_*+\varepsilon})$. This implies the same statement for the C3-103 quantity with $\operatorname{lcm}(g,R_D)$ in place of $gR_D$. The proof invokes the existing large-product deletion of C3-103 only above the new argument's range. It also uses [C3-104 §2](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-104-norm-algebraic-gcd-avoidance.md) and the rational-curve bound of [C3-108 §1](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-108-rational-auxiliary-curve-integral-points.md).

## 2. Reduction and residues

Set $\tau=1/100000$. By C3-104 we may discard, with a fixed power saving, the cases
$$
 R_D>T^\tau,\qquad (P,4t-1)>T^\tau,\qquad (g,G)>T^\tau .
$$
Indeed, a factor $(P,va+wh)$ divides a nonzero polynomial in $a,k$ of polynomial height. More precisely, modulo this factor $w$ is a unit since $(P,a)=1$, and $wp_0\equiv wt+va^2$ since $p_0=t-ah$. Use $P=p_0^2-p_0+t$ to obtain the fixed integer
$(wt+va^2)^2-w(wt+va^2)+w^2t$,
positive since $4t>1$. A fixed finite union with individual exponent $\tau/\#\{j\}$ suffices for the first deletion when the family is nonempty. For the last, modulo $(g,G)$ we have $hb\equiv2$ by $c\equiv b$, $2mb\equiv-1$ and $hbc=p_0(b+c)+a$. Thus $p_0\equiv2$ and the divisor divides both $P$ and $t+2$. All three uses fall under the prescribed-base-function estimate.

We may also discard $R_P g G>T^{3+1/100}$ by C3-103. Put
$$
 r=\operatorname{lcm}\big(g,G,\ (P,\lambda_i b+\mu_i c)\text{ for all }i\big).
$$
Two primal entries overlap by at most the absolute determinant of their coefficients since $(b,c)=1$. Their overlaps with the gap entries divide $|\lambda_i+\mu_i|$ since $b$ is a unit at the gap. Thus $r\gg R_P gG/(g,G)$. Dyadically write $r\asymp T^p$. Allowing for fixed factors, the surviving range is
$$
 43/20-3\tau\le p\le 3.02 . \tag{1}
$$

Assign each prime power of $r$ to an entry attaining it. If assigned to a primal entry and split between $U,V$, keep the larger exponent available on one edge, discarding at most the overlap with $g$ on that prime. The total loss is bounded by a fixed constant by the preceding overlap bounds. Call the resulting modulus $r'$; it has the same scale. Count using all possible $r'$ in that range, with divisor-many assignments. No multiplicity in the discarded data is needed for this upper bound on a union.

For fixed $a,k,r'$ and an assignment there are $\ll_\varepsilon T^{\tau/2+\varepsilon}$ possible triples of residues $b,c,h\bmod r'$ on the retained set:

* For a modulus $v$ assigned to $U$ one has $hb^2\equiv-a$ and $tb^2+ab+a^2\equiv0$, by $(b+c)U=hb^2+a$ and $UQ=tb^2+ab+a^2$. Both $a,b$ are units. Count roots in $b/a$ of $t z^2+z+1$ as in 06 §2 at cost $\ll_\varepsilon T^\varepsilon\sqrt{(v,4t-1)}$. This fixes $h$. A primal form fixes $c$ because $\mu_i$ must be a unit modulo $v$ by primitivity and the unit $b$. For an assignment to $g$ use the same calculation and $c\equiv b$. For $V$ interchange $b,c$.
* For the part assigned to $G$, $b\equiv c$, $hb\equiv2$ and $2akb\equiv3$, so at most three choices suffice. All parts other than this one have product dividing $P$. Multiply the root bounds by CRT and use the second deletion.

## 3. Lifting to a scaled lattice

Write $b,c,h$ as the fixed residues plus $r'$ times three integer lifts. Expanding $hQ-N=0$ modulo $(r')^2$ gives one affine congruence on these lifts modulo $r'$, with coefficient row $(V,U,Q)$ at any point of the cell. Its index is $r'/e$ with $e=(r',U,V,Q)$. We have $e\mid(P,4t-1)$ since $e\mid g$, $b\equiv c$, $Q\equiv b(b+2a)$ and $b$ is a unit modulo $e$. Hence $b\equiv -2a$, $0\equiv N\equiv a(1-4t)$, and $a$ is also a unit. In particular $e\le T^\tau$.

Scale lifts by dividing by $T^5/r', T^5/r', T^6/r'$. Let $R_1\ge R_2\ge R_3$ be the reciprocals of the successive minima of the scaled homogeneous lattice. Then
$$
 R_1R_2R_3\asymp e T^{16}/(r')^4,\qquad R_1\ll T^{6-p}. \tag{2}
$$
The first is Minkowski's theorem; the second follows from a nonzero integer lift coordinate. Use a shortest primitive vector and lift a reduced basis of its orthogonal projection, adjusting by nearest multiples of the first vector as in [V3 §4](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/paper/C3-Manuscript-v3.0-12-over-35-Companion.tex). Relative to an occupied anchor, points have integer basis coordinates $z_i\ll R_i$. The physical affine map $z\mapsto (b,c,h)$ is invertible with integer linear part of determinant $\pm(r')^4/e$. Its entries have polynomial size: the scaled lattice contains the three scaled $r'$-coordinate vectors, so all three minima and the lengths of the chosen basis vectors are polynomially bounded before and after scaling.

If $R_3<T^{1/10}$, fix the last coordinate in $O(1+T^{1/10})$ ways. The remaining plane cuts the irreducible cubic surface $hQ-N=0$ in a nonzero polynomial of degree at most three. Irreducibility follows from coprimality of $Q,N$ and linearity in $h$. Each nonlinear irreducible plane-curve component costs $\ll_\varepsilon T^\varepsilon(1+R_1^{1/2})$ by [Pila, Theorem A](https://www.numdam.org/article/AST_1995__228__183_0.pdf), separating conjugate factors without rational equations by their intersections. Each line costs divisor-many actual points, by projecting onto $s=b+c,h$ as in 06 §2: if the projection is a singleton, the roots are determined, and otherwise the line argument there applies. Thus this case costs per residue triple
$$
 \ll_\varepsilon T^{1/10+(6-p)/2+\varepsilon}. \tag{3}
$$

## 4. Weighted global determinant on the full lift lattice

Suppose $R_3\ge T^{1/10}$. Put $w_i=\log_T R_i$, $L=\sum w_i$. These weights lie in a fixed compact positive interval. For sufficiently large $T$,
$$
 w_1\le6-p+\tau,\qquad L\le16-4p+2\tau .
$$
Consider $hQ-N$ as a polynomial in the three $z$ coordinates, with the fixed affine map above. The leading monomial in weight order, breaking ties lexicographically, has weight $d_*\ge L$. In fact it comes from the product of the leading linear monomials of $h,b,c$. All other terms have strictly smaller weight, since the weights are positive. The three separate linear maxima sum to at least $L$, by a nonzero permutation term in the determinant of the linear map.

For weight cutoff $D$ take the monomials not divisible by that leading monomial. These are independent on the surface since it is irreducible and the ideal is principal. They are also independent as rational functions on the graph $h=N/Q$ in $b,c$: the affine transformation is invertible and this graph is a dense open subset of the surface. As in 05 (6), the column count and weight sum are
$$
 n=\rho D^2/2+O(D),\qquad S=2Dn/3+O(D^2),\qquad
 \rho=\frac{d_*}{w_1w_2w_3}.
$$
Indeed if the leading monomial has exponent vector $\nu$, the allowed exponents are the union of the slabs with $i$-th exponent below $\nu_i$. Each of the $\nu_i$ slices has leading area $D^2/(2w_j w_k)$ in the other two coordinates. Overlaps contribute $O(D)$, uniformly as $\sum\nu_i=3$. Integrate the count for the weight sum. In particular
$$
 r_*=\rho^{-1/2}\le L/\sqrt{27} \le (16-4p+2\tau)/\sqrt{27}=B(p) \tag{4}
$$
by AM-GM.

Apply the proof of 05 §§3–4 with these columns and the plane parameters $b,c$. We specify the uniformity needed here:

* The entries being evaluated are monomials in **integer** $z$, bounded by the indicated weights. The rational expressions in $b,c$ have common denominator dividing $Q$ times the absolute determinant of the affine linear part. This positive denominator bound at each actual point is $T^{O(1)}$. At every prime not dividing it the two-variable expansion used in 05 applies, with at most $p_{\rm prime}^2$ residue classes. The omitted rows therefore have exactly the same logarithmic loss as in 05. The number of refinement primes required is bounded uniformly for fixed precision. Indeed $r_*$ is bounded above and away from zero on the stated compact weight range.
* After clearing denominators, a nonzero rational column relation yields a nonzero polynomial of degree $O(D)$ in $b,c$. At the final level its degree is bounded and its coefficients have polynomial height by the minor construction. This uses the polynomial height of the affine map and its inverse.
* Consequently for every fixed $\xi>0$ small, 05 (10) bounds the nonpersistent part by $O_\xi(T^{2r_*+3\xi})$. The remaining points lie on $O_\xi(T^{r_*+\xi})$ plane factors of bounded degree, taken once each from the root and also present at a leaf. As before, rational factors inherit polynomial height and nonrational ones cost only bounded intersections with conjugates.

For a persistent absolutely irreducible plane factor of degree $d\ge3$, take the closure of its graph $h=N/Q$ off $Q=0$, in the $z$ coordinates. A factor contained in $Q=0$ has no actual points. Otherwise this is an irreducible affine curve, of degree between $d$ and $3d$. The upper bound is Bézout for the cylinder and the cubic after the invertible affine transformation. For the lower bound, a generic affine line in the $b,c$ plane meets the curve there in $d$ distinct points away from $Q=0$, all of which lift into a single plane in $z$ not containing the graph. Pila's Theorem A in dimension one and ambient dimension three therefore bounds the number per factor by $\ll_{\xi,\varepsilon} T^{w_1/3+\varepsilon}$.

For degree one or two we use only the $b,c,h$ part of [C3-108 §1](https://github.com/Run-Tao/Math-Run/blob/089d90749ce36715df245f8caafa27e5dca8178c/carmichael/research/2026-12-30/Dot-C3-108-rational-auxiliary-curve-integral-points.md). To be explicit about that specialization, omit the extra function $u$ throughout its rational-curve argument. A smooth rational point gives the normalization $\mathbb P^1$ for a line or conic, with polynomial-height parametrization by lines through the point (or use the three marked points of C3-108). Constant $b$ or $c$ is disposed of by the fixed-coordinate divisor estimate $Q\mid tb^2+ab+a^2$ or its symmetric version. Otherwise a single geometric pole of the graph coordinates would make $b,c,h$ polynomials, which contradicts $\deg Q=\deg b+\deg c>\deg N$ and $hQ=N$. Thus the graph with just those three functions already has two distinct poles. The binary-denominator resultant and bounded-degree norm argument in C3-108 §1 now gives $\ll_{\xi,\varepsilon}T^\varepsilon$ actual points per such factor. Its requirement of polynomial coefficient height is the reason for taking these factors from a leaf. In particular we do not assume a second integral graph function on this mixed sector.

The full-rank case therefore costs per residue triple, absorbing $\xi$ into $\varepsilon$,
$$
 \ll_\varepsilon T^\varepsilon
 \left(T^{2B(p)}+T^{B(p)+(6-p+\tau)/3}\right). \tag{5}
$$

## 5. Budgets and limitation

Sum over $O(T^7)$ pairs $a,k$, $O(T^p)$ moduli per dyadic interval and $O_\varepsilon(T^{\tau/2+\varepsilon})$ classes including assignments. Equations (3) and (5) have a strict margin because
$$
 p+\tau/2+\max\{1/10+(6-p)/2,\ 2B(p),\ B(p)+(6-p+\tau)/3\}<5-1/1000
$$
on (1). For a rational verification use $1/\sqrt{27}<192451/10^6$ and check the three affine expressions at both endpoints. The discarded sectors have their own positive savings, so the final $c_*$ need not be $1/1000$. Dyadic losses are harmless.

The argument persists in a sufficiently small exponent neighborhood, by the strict inequalities and the neighborhood bounds of C3-103 and C3-104. More explicitly one may enlarge all upper scale bounds to powers of $T^{1+\omega}$ as in 06 §5, with $\omega>0$ sufficiently small. For (1) the lower endpoint has room to absorb the extra change of base since only $2\tau$ and fixed factors were lost there. Use the two initial cutoffs in the enlarged scale and absorb the change in the final positive savings.

The critical restriction here is the term $2B(p)$ in (5). This argument does not control the remaining product below $T^{43/20}$ or imply a smaller unconditional global exponent.
