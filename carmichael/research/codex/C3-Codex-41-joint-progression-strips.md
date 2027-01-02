# Codex 41 · Joint arithmetic progressions in both graph coordinates

2 January 2027. **Reduction on the analytic inputs of PRs #14, #16 and #19.** The purpose is to remove a class of far, low-label-gcd pairs from the dense-fibre problem, including pairs far in both ordinary coordinates. The remaining noncollinear triple estimate is open.

[Dot C3-493](https://github.com/Run-Tao/Math-Run/blob/17cfbcd8c963d83115f7d8cd671ce269dd1fe920/carmichael/research/2027-01-02/C3-493-transposed-joint-a-k-band-quotient-centering.md), [C3-495](https://github.com/Run-Tao/Math-Run/blob/17cfbcd8c963d83115f7d8cd671ce269dd1fe920/carmichael/research/2027-01-02/C3-495-multiplicative-centering-transposed-quotient.md) and [C3-496](https://github.com/Run-Tao/Math-Run/blob/17cfbcd8c963d83115f7d8cd671ce269dd1fe920/carmichael/research/2027-01-02/C3-496-exact-k-wedge-and-shifted-numerator-height.md) treat joint intervals, exact multiplicative centering and the shifted numerator. In particular C3-495 and C3-496 already treat a unilateral $Z^2$ multiplier band. [Note 38](https://github.com/Run-Tao/Math-Run/blob/e01d1098a853ab3b43a01d4e61aa9e4e8153ce67/carmichael/research/codex/C3-Codex-38-short-k-transfer.md) uses a different triangular basis and reaches $(85-5\sqrt{247})/3$ in that exponent. Here both steps can be nontrivial and a large common divisor of the two **graph numerators** can be transferred into the horizontal step even if it does not divide the label gap. We use the same physical lattice throughout a fibre, with no enumeration of exceptional multiplier centres. No priority for multiplier centering is claimed.

## 1. The pair test

As in [Note 37](https://github.com/Run-Tao/Math-Run/blob/e01d1098a853ab3b43a01d4e61aa9e4e8153ce67/carmichael/research/codex/C3-Codex-37-progression-triple-pruning.md), work in $\log Z$ units at $X=Z^{99}$ and
$(\alpha,\beta,\gamma,\mu)=(13,15,17,18)$. Only genuine full neighbours of a fixed coprime $b,c$ are used. Write
$$
 q=bc,\quad s=b+c,\quad D=q^2,\quad E=s^2-q,\quad
 Q_i=q+s a_i,\quad R_i=(qm_i+s)/a_i,\quad N_i=D k_i+E=Q_iR_i .
$$
Here $(a_i,q)=1$ and $R_i$ is integral. Recall $k_i\asymp Z^5$, $Q_i\asymp Z^{32}$, $R_i\asymp Z^{37}$. In the rest of the proof take distinct labels. Equal multipliers cost divisor-many partners because $Q_j\mid N_i$. For $k_i\ne k_j$ put
$$
 d=(|a_j-a_i|,s a_i),\quad e=(|k_j-k_i|,q),\quad
 W=(N_i,N_j)=(N_i,|k_j-k_i|),\quad t=(W,Q_j),\quad l=W/t.
$$
The equality uses $(D,N_i)=1$. Then $t\mid Q_j$, $l\mid R_j$, $(W,e)=1$, $eW\mid k_j-k_i$. Classify by the savings
$$
 X_1=13-\log_Z(|a_j-a_i|/d),\qquad
 Y_1=5-\log_Z(|k_j-k_i|/e),\qquad
 \rho=\log_Z t,\qquad \lambda=\log_Z l .
$$
Nonnegative coordinates and inequalities at dyadic boundaries are understood up to $O(1/\log Z)$ from constants. Use the following test on each orientation. Mark the pair if $X_1+\rho\ge13$ or $Y_1+\rho+\lambda\ge5$, or if for some $z>1$
$$
 (z^2+z+1)(X_1+\rho)+3zY_1+3(z+1)\lambda
                  \ \ge\ \mathcal B(z):=(25z^2-140z+247)/2 .       \tag{1}
$$

**Conclusion.** In the sufficient moment of Note 37 at the cap one may require **no marked pair**, and no equal multipliers, in either orientation. The aggregate single count on fibres with a fixed positive proportion of marked pairs is $\preceq Z^{33}$. Here and below $\preceq$ allows $Z^\epsilon$ for every $\epsilon>0$. We will also specify a continuous version for strict sectors. We do not assert a $Z^{35}$ upper bound on all triples with at least one marked pair.

For orientation, the three pure-coordinate thresholds in (1) are
$$
 X_1+\rho\ge114-\sqrt{12571},\quad
 Y_1\ge5-(85-5\sqrt{247})/3,\quad
 \lambda\ge (10\sqrt{103}-95)/3 .                                \tag{2}
$$
Each condition by itself suffices, by minimizing $\mathcal B(z)$ divided by the corresponding coefficient. The minimizing $z$ is greater than one in each case. More generally $\log_Z W\ge(10\sqrt{103}-95)/3$ suffices regardless of the split, since at the last minimizer $z=\sqrt{412}/5-1$ one has $z^2+z+1>3(z+1)$. This last criterion does not require either gap to be short in absolute size. For example the test also succeeds at $X_1=Y_1=1$, $\rho=0$, $\lambda=1/2$ by $z=3$, while no coordinate by itself reaches (2). These are scope checks on the inequalities, not assertions that any such population occurs.

## 2. Removing both parts of the common numerator

Fix the first label $i$. There are divisor-many choices of $d,e,t,l$, since they divide $s a_i,q,N_i,N_i$ respectively. We have $(sd,q)=1$ and $(Q_i,sd)=1$. As $a_j\equiv a_i\bmod d$, $(Q_j,sd)=1$ too, so $(t,sd)=1$. This last coprimality makes the following two simultaneous progressions possible:
$$
 a_0\equiv a_i\bmod d,\quad q+s a_0\equiv0\bmod t,\qquad
 a_j=a_0+dt x,\quad k_j=k_i+eW y .
$$
Take the solution $a_0$ nearest to $a_i$ modulo $dt$. In general $a_i$ is **not** the horizontal centre. When the normalized horizontal or vertical length is bounded the fixed-label or fixed-multiplier divisor rule suffices per choice of steps. Otherwise $dt\ll Z^{13}$, $eW\ll Z^5$, $|a_0|\ll Z^{13}$ and
$$
 |x|\ll Z^u,\quad |y|\ll Z^\kappa,\qquad
 u=13-X_1-\rho,\qquad \kappa=5-Y_1-\rho-\lambda .
$$
Partition the gaps dyadically if using one rectangle for several partners.

Define
$$
 Q_*=(q+s a_0)/t,\quad L=sd,\quad \widehat Q=Q_*+Lx,\quad
 R=R_j/l,\quad D'=D e,\quad N'=N_i/W .
$$
Dividing the graph equation by $W$ gives an integral graph
$$
                  \widehat Q R=D'y+N'.                             \tag{3}
$$
All primes dividing $D'$ already divide $q$. We have
$(Q_*,L)=(L,D')=(N',D')=(\widehat Q,D')=1$.
Indeed $t$ is a unit modulo $L$, $q+s a_0\equiv Q_i\bmod L$, and $N_i$ is a unit modulo $q$. The scale data are
$$
 B=32-\rho,\quad J=37-\lambda,\quad D_0'=64+\log_Z e,\qquad
 \sigma=Y_1-\log_Z e\ge0 .
$$
Both $\widehat Q,Q_*$ have scale $Z^B$, $L Z^u\ll Z^B$, $N'\asymp Z^{B+J}$, $R\ll Z^J$. In particular
$$
 D_*=D_0'+\sigma=64+Y_1,\qquad B+J=D_*+\kappa .
$$

Apply the surface and the integral quotient to (3), in the original integral spaces before any rational change. Note 38 (2) uses $U=1-\widehat Q R/N'$ with $|U|\ll Z^{-\sigma}$, and the transformed numerator in Note 38 (4) uses $N'/(D' Z^{\kappa+\sigma})\asymp1$, $Q_*Z^J/N'\asymp1$. The scaled map therefore has the same compact lower bound. This checks the size and unit hypotheses for the change of basis, the multiplication minors and the original arithmetic divisor. In particular the surface exponent is
$$
 S=\max\{0,(c_x u+c_R J-c_D D_*)/c_f\},\quad
 c_x=(\theta^2+\theta+1/3)/2,\quad c_D=\theta/2+1/6,\quad
 c_R=c_D+1/6,\quad c_f=c_x+c_D.
$$
With $z=3\theta+1$, the condition $S\le1/2$ is exactly (1). It suffices to use bounded shapes away from $\theta=0$. For example the left minus right of (1) is continuous, (2) settles the pure large coordinates, and otherwise we can restrict $X_1+\rho<1.88$, $Y_1<2.87$, $\lambda<2.17$. The difference is then a concave quadratic with leading coefficient $X_1+\rho-12.5$ and linear coefficient $70+X_1+\rho+3Y_1+3\lambda$. Its vertex lies in $2<z<5$. A finite rational mesh suffices with arbitrarily small slack.

## 3. One lattice for all the shifted graphs

Here $i,j$ denote the partial degrees of a primitive persistent factor $G(x,y)$ instead of label indices. In formulas involving the first multiplier write it as $k_0$. Set $\ell=i-r$ where $r$ is the multiplicity at $(-Q_*/L,-N'/D')$ and let $f$ be the highest surviving $y$-degree after specializing $x$ there. Let $H$ denote the scaled log height at radii $Z^u,Z^\kappa$ and put $H_0=H-j\kappa$. The curve cost in Note 38 (5) with $p=2$ becomes
$$
 P=\frac{(3\ell+4j)u+(\ell+j)J-\ell D_*
                       -3[H_0+(j-r)B]}{(\ell+2j)^2}.             \tag{4}
$$
The following four lower bounds for $H_0$ suffice. Only the third is averaged.
$$
 iu-j\kappa,\quad \mathbf1_{f<j}B,\quad
 iu+17r-11j,\quad (f-j)\kappa+rD_*-i(B-u).                      \tag{5}
$$
The first two follow from integrality and divisibility by $\widehat Q$ when the leading column vanishes. For the last, $L^i G(-Q_*/L,y)$ is integral of degree $f$ and contains $(D'y+N')^r$ as an integral factor. At radius $Z^\kappa$ its scaled height is at least
$r(B+J)+(f-r)\kappa$ by multiplicativity up to a constant of fixed-degree coefficient norms. The nonzero integral quotient contributes via its leading coefficient. On the other hand evaluation costs at most $i(B-u)$ since $L Z^u\ll Z^B$. This gives the fourth bound using the numerator, as in the shifted estimates of C3-495 and C3-496.

For the third use the unshifted physical lattice
$$
       \Lambda=\{(w,v):q w\equiv v\bmod s\},\qquad
       \|(w,v)\|=\max(|w|,Z^5|v|).
$$
By [Note 30](https://github.com/Run-Tao/Math-Run/blob/914e14fee30915f6fc8fda9dddc78cf577e356aa/carmichael/research/codex/C3-Codex-30-lattice-height-transfer.md) with physical labels $b,c$, a dyadic shortest length of order $Z^{11-\Delta}$ costs $\preceq Z^{32-2\Delta}$ pairs and gives a basis of lengths $\ll Z^{11+\Delta}$. These counts require no conditions on the steps. At all primes of $s$ the basepoint $y_*=-N'/D'$ satisfies
$$
                 eW y_*+k_0=-E/D\equiv 1/q\bmod s.
$$
Thus send the two basis vectors by
$$
                      (w,v)\longmapsto(w-k_0 v,eWv).
$$
The transformed vectors are independent, have norm $\ll Z^{11+\Delta}$ in the metric with second-coordinate weight $Z^\kappa$, and their first coordinates equal $y_*$ times their second coordinates locally modulo $s$. We need no division by $W$ modulo $s$, nor a basis of the full shifted lattice. By the leading-column lemma, since $s\mid L$, the degree-$j$ homogenization of $[x^i]G$ evaluates to a multiple of $s^r$ on each of their integer combinations. One of the first vector plus $0,\ldots,j$ times the second gives a nonzero value. Comparing coefficients gives $H_0\ge iu+17r-j(11+\Delta)-o(1)$.

The use of the third height in (4) therefore underestimates a block exponent by at most $3j\Delta/(\ell+2j)^2\le\Delta/j$. This charge is uniform for every interval and step in the physical fibre. It remains valid upon taking the largest population over all anchors and blocks in that fibre.

## 4. A four-vertex certificate and the remaining triples

The condition (1) implies
$$
                   3X_1+2Y_1+3\rho+3\lambda>561/100.              \tag{6}
$$
Indeed $\mathcal B(z)$ strictly exceeds each of $(187/100)(z^2+z+1)$, $(561/200)3z$ and $(187/100)3(z+1)$, by negative discriminants and positive leading coefficients of the differences. The maximum saving at or below the budget in (6) is bounded by the largest of these three quantities.

For a fixed height choice each upper bound in (4) is affine and nonincreasing in each saving. It is enough to verify the simplex face of equality in (6), including its four intercepts. The [exact certificate](check_joint_progressions.py) tests the signs of all slopes and every $1\le i<30$, $2\le j<30$, $1\le r\le\min(i,j)$ and the alternatives $f=j$ or $f=r$ (lower $f$ to $r$ when $f<j$). For each of the 16,646 types one choice in (5) works simultaneously at all four vertices. The minimum slack $1/2-P$ is $161/6400$. Total degree at least 30 costs at most $13/30$. A linear multiplier graph with constant denominator has numerator leading coefficient divisible by $L$ by evaluation at the basepoint, using $(Q_*,L)=(L,D')=1$, so the graph bound is zero in exponent as $\kappa<17$. The rational denominator, zero-degree and off-basepoint cases have the usual resultant, fixed-coordinate and divisor costs. In particular $\widehat Q$ is a unit modulo $LD'$ on every actual point. Thus $S+\max(S,0,P,13/30)\le1$ for the effective heights.

Let $U_{bc}$ be the maximum, including the value one, of the actual occupancies among all the blocks used above. With the common lattice stratification,
$$
                     \sum_{b,c} U_{bc}^j\preceq Z^{32+j}
                             \qquad(j=1,2,3).
$$
Indeed the deficit per block is at most $\Delta/2$ since multiplier degree at least two is the only case using (5). The pair saving $2\Delta$ covers even three such losses. Constant-size steps at the far end of the normalized coordinates mean bounded coordinate **ranges** and use the fixed-coordinate divisor bound. The substantive statement for the transfer is $j=1$.

For each anchor, enumerate the divisor choices and dyadic widths, and through it use the blocks of §2. Their number is subpower. With $n$ vertices in the fibre the number of marked ordered pairs is therefore $\preceq n U_{bc}$. The same holds if both orientations are marked whenever one passes. Fibres with at least a fixed positive fraction of marked pairs cost $\preceq\sum U_{bc}\preceq Z^{33}$ in single counting. Otherwise remove a sufficiently small fixed fraction in the union bound for triples, along with the bad pairs from Note 37. Collinear triples cost $\preceq n^2$ by Note 31, and small fibres are harmless. Consequently it suffices to bound by $Z^{35+\epsilon}$ the number of **unmarked** noncollinear ordered triples with all Note 37 masks. No such bound is claimed.

For a closed sector satisfying (1) with fixed positive margin using a compact set of shapes, the strict curve and surface margins give $S+\max(S,0,P,13/30)<1$ uniformly. The reduction persists for sufficiently small perturbations of the four box logs, with the actual condition $S+\max(S,0,P,\max(u,\kappa)/30)\le33-\beta-\gamma$. In the nearby formulas use $B=\beta+\gamma-\rho$, $J=\beta+\gamma+K-\lambda$, $D_*=2(\beta+\gamma)+Y_1$, $X_1=\alpha-\log_Z(|a_j-a_i|/d)$, $Y_1=K-\log_Z(|k_j-k_i|/e)$ and replace $17,11$ in (5) by $\gamma,(\gamma+K)/2$. This continuity statement does not extend the cap equality case as a uniform strict inequality. Elsewhere retain the earlier global reduction.
