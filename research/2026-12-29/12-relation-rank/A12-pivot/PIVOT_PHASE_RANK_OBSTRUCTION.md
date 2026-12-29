# A12. A rank obstruction from pivot phases in the local Haar coset

**Status:** a deterministic finite-packet inverse theorem. In the physical-height setting of A11, Heath-Brown's classical root counts supply exactly the decay and multiplicity thresholds needed here. Under a justified full finite-packet reduction, saturation would require **at least three independent bounded relations of scaled ordinates, or at least four when there is no low-decay root**. The theorem does not prove such relations absent for actual zeros, nor prove Goldbach.

## 1. Hypotheses and quantitative statement

Consider a sequence of finite conjugate-symmetric positive packets with a fixed number $J$ of positive roots (counting multiplicity), of the form
\[
 C_n(t)=2\sum_{j=1}^J e^{-d_{j,n}t}\cos(g_{j,n}t),
 \quad d_{j,n}\ge d_0=139/100,\quad g_{j,n}\longrightarrow+\infty.
\]
Assume at most one positive root has $d_{j,n}<d_1=139/50=2d_0$. Suppose
\[
 |C_n(1)|\ge1-o(1),\qquad C_n(t)\le1+o(1)
\]
where the upper bound is uniform on each compact subinterval of $(1/2,1/2+\varepsilon)$ for some $\varepsilon>0$. A two-sided absolute upper bound is more than sufficient but not needed at the early scale. No derivative bound on the errors is required. If a real original coefficient is being approximated, these assumptions require an effective uniform $o(1)$ remainder near the early scale and at $1$; they do not hold automatically for a chosen finite subset of zeros.

Take a subsequence on which each $d_{j,n}$ converges in $[d_0,\infty]$. Discard the coordinates with limit $+\infty$: since the number of terms is fixed, their total coefficient tends to zero uniformly for $t\ge1/2$. Label the surviving fixed set again by $1,\dots,J$; it cannot be empty. Pass to a further subsequence as in A10 so for each integer $k\in\mathbb Z^J$, either $k\cdot g_n\to\ell(k)\in\mathbb R$ or $|k\cdot g_n|\to\infty$. Let
\[
 \mathcal L=\{k\in\mathbb Z^J:k\cdot g_n\text{ has a finite limit}\},\qquad r=\operatorname{rank}\mathcal L .
\]
Let $d_j$ be the finite decay limits, and put $p_j(t)=2e^{-d_jt}$, $M(t)=\sum_jp_j(t)$. At most one surviving root has $d_j<d_1$; call it low if present, all others high. Then
\[
 \boxed{\begin{cases}
 r\ge3 &\text{in all cases},\\
 r\ge4 &\text{if no low root survives}.
 \end{cases}}                                                    \tag{A12.1}
\]
These are statements about rank of the finite-limit relation lattice, not about the number of nonzero drift values or rational independence of the actual zero ordinates.

In fact, if $r\le2$ and a low root survives, or if $r\le3$ and all roots are high, the Haar coset at scale $1/2$ must contain a point at which the limiting cosine packet exceeds $1.01$. This gives a fixed positive margin, rather than a vanishing error comparison.

## 2. The early Haar bound including the half-scale endpoint

By A10, $\mathcal L$ is saturated, since $mk\cdot g_n$ is bounded iff $k\cdot g_n$ is bounded for nonzero integer $m$. The map $\ell:\mathcal L\to\mathbb R$ is a homomorphism. Pick $v_0\in\mathbb R^J$ with $k\cdot v_0=\ell(k)$ on $\mathcal L$. Let $K$ be any integer basis row matrix of $\mathcal L$ (shape $r\times J$, full row rank). The local Haar coset is
\[
 t v_0+H,\qquad H=\{z\in(\mathbb R/2\pi\mathbb Z)^J:Kz=0\bmod 2\pi\}.
\]
For reference, A10 chooses shrinking widths $u_n$ with $u_n|k\cdot g_n|\to\infty$ for all $k\notin\mathcal L$, and the Fourier moments over the window about $t$ are
\[
 e^{it k\cdot g_n}\operatorname{sinc}(u_n k\cdot g_n).
\]
They tend to the moments of Haar probability on $tv_0+H$. Trigonometric polynomial approximation gives weak convergence. The finite amplitude limits make replacing $p_{j,n}$ throughout this window by $p_j(t)$ uniformly legitimate. Thus the early cross-scale upper bound implies
\[
 F(t,z):=\sum_jp_j(t)\cos z_j\le1\qquad (z\in t v_0+H)
\]
for each fixed $t\in(1/2,1/2+\varepsilon)$. Otherwise continuity gives a relatively open set of positive Haar measure with a strict excess, contradicting the local window bound.

Fix any $h\in H$. Taking $t\downarrow1/2$ in $F(t,tv_0+h)\le1$ gives
\[
 F(1/2,z)\le1 \quad\text{on }\tfrac12v_0+H.                    \tag{2.1}
\]
This argument uses only one-sided access from **above** the half scale; it does not apply a symmetric shrinking window across an unproved endpoint. A bound merely at the isolated time $t=1/2$ would not alone justify (2.1). Endpoint saturation and the triangle inequality give $M(1)\ge1$, even if the sign of $C_n(1)$ oscillates.

Finally, every coordinate unit vector $e_j$ is outside $\mathcal L$, because $g_{j,n}\to+\infty$. This is important: the main theorem excludes bounded or real roots from the non-negligible packet. A surviving real zero, exceptional or not, is outside these assumptions.

## 3. Pivot lemma: align every nonpivot phase

**Lemma.** For every full-rank set $P$ of $r$ columns of $K$, and every $\phi\in\mathbb T^r$ with $\mathbb T=\mathbb R/(2\pi\mathbb Z)$, there is a point $z$ solving $Kz=\phi\bmod2\pi$ with $z_j=0$ for all $j\notin P$.

Choose any real representative $\widetilde\phi$ of $\phi$ and solve the ordinary real linear system $K_P z_P=\widetilde\phi$. It is solvable since $K_P$ is square invertible; put all other entries zero and reduce modulo $2\pi$. No unimodular determinant is required here. ∎

Taking $\phi=K v_0/2\bmod2\pi$ in the lemma and evaluating at $t=1/2$, the phases outside $P$ give their full mass, and the pivot cosines are at least $-1$. Hence at that point
\[
 F(1/2,z)\ge M(1/2)-2\sum_{j\in P}p_j(1/2).                  \tag{3.1}
\]
A necessary condition for saturation is therefore
\[
 \boxed{\ \sum_{j\in P}p_j(1/2)\ge\frac{M(1/2)-1}{2}
          \quad\text{for EVERY full-rank column set }P.\ }    \tag{3.2}
\]

**Omitting any single coordinate.** Deleting a particular column $j$ leaves the row rank $r$ unchanged. If it did not, there would be a nonzero rational linear combination of the integer rows annihilating all other columns (solve the homogeneous rational system). It cannot annihilate column $j$ too by full row rank. Clearing denominators then gives an integer row-lattice element equal to a nonzero integer multiple of $e_j$. Saturation of $\mathcal L$ forces $e_j\in\mathcal L$, a contradiction. For $r=0$ the empty pivot set is allowed. In particular, with exactly one low coordinate, there always exists a pivot set consisting entirely of high coordinates. It is not necessary, nor generally true, that every pivot set avoids the low coordinate.

## 4. Proof of the rank bounds, with rational margins

Write $q=2003/1000<e^{d_0/2}=e^{139/200}$. The degree-five positive exponential Taylor polynomial at $139/200$ already exceeds $q>2$; the companion script checks this exactly. Thus $e^{d_0}>q^2>4$ and $e^{d_1}>q^4>16$. For each high coordinate
\[
 p_j(1/2)\le 2 e^{-d_1/2}<2/q^2<1/2,
 \qquad p_j(1)<2/q^4<1/8.
\]
For a low coordinate, its late amplitude $A=p_{\rm low}(1)$ obeys $A<2/q^2<1/2$.

*No low coordinate.* Since $M(1)\ge1$,
\[
 M(1/2)>q^2 M(1)\ge q^2.
\]
If $r\le3$, take any full-rank pivot set. By (3.1) there is a phase point where
\[
 F(1/2,z)>q^2-\frac{12}{q^2}>\frac{101}{100},
\]
contradicting (2.1).

*Exactly one low coordinate.* The early amplitudes are amplified by at least $q$ for the low coordinate and $q^2$ for the high coordinates. Hence
\[
 M(1/2)\ge q^2 M(1)-(q^2-q)A\ge q^2-(q^2-q)(2/q^2)
 =q^2-2+2/q.
\]
If $r\le2$, choose a high-only pivot set using the deletion argument. Equation (3.1) gives a point where
\[
 F(1/2,z)\ge q^2-2+\frac2q-\frac8{q^2}>\frac{101}{100}.
\]
Both final inequalities are rational and strictly verified. This completes the proof. ∎

The inequalities retain a fixed margin for small errors in $M(1)\ge1$ or the limiting early bound; before taking limits a fixed deficit $\eta$ in total late mass would reduce the displayed lower bounds by at most $q^2\eta$. The actual coset argument is a subsequence-limit argument, not a finite-$X$ effective bound on convergence speed.

## 5. Other general necessary conditions on the relation lattice

### 5.1 Weight-sensitive support and pivots

The argument up to (3.2) applies to arbitrary positive finite amplitude lists, independent of the numerical decay thresholds, whenever the early Haar bound (2.1) holds. Let $S$ be any collection of coordinates with early total mass strictly less than $(M(1/2)-1)/2$. The submatrix $K_S$ cannot span the row rank: if it did, some pivot set entirely inside $S$ would violate (3.2). Rational elimination then constructs a nonzero vector in $\mathcal L$ supported entirely in the complement of $S$.

In particular, in the all-high case with general $d_j\ge D_0>0$ and $M(1)\ge1$, equations (3.1)–(3.2) imply
\[
 r\ge \frac{e^{D_0/2}(e^{D_0/2}-1)}4.
\]
This follows since every pivot's early weight is at most $2e^{-D_0/2}$, while total early mass is at least $e^{D_0/2}$. Rounding up gives the corresponding integer rank bound. It is a model bound conditional on the finite list and uniform early constraints, not an estimate of actual zero density.

Define the **relation support** $S_{\mathcal L}=\{j:\exists k\in\mathcal L,\ k_j\ne0\}$. The coset factors as a coset of its constrained coordinates times the full torus in the free coordinates. The Haar mean of each constrained coordinate's cosine is zero, because $e_j\notin\mathcal L=H^\perp$. Choose all free phases to be zero; averaging the constrained phases then gives
\[
 \sum_{j\notin S_{\mathcal L}}p_j(1/2)\le1.                  \tag{5.1}
\]
This does not claim all small individual relation supports together have small union support.

With the A12 thresholds, write $s=|S_{\mathcal L}|$, $A<1/2$ for the low late mass when present, and $p_j(1)<1/8$ for each high coordinate. If the low coordinate belongs to $S_{\mathcal L}$ and $s\le3$, its constrained late mass is strictly less than $1/2+2/8=3/4$. The remaining free mass is high and amplified by more than four at the early scale, contradicting (5.1). If the low coordinate is outside $S_{\mathcal L}$ and $s\le4$, the free early mass exceeds $4-s/2-2A>3-s/2\ge1$, again a contradiction. Without any low coordinate, $s\le6$ gives a free high early mass exceeding $4-s/2\ge1$. Thus the union support satisfies
\[
 s\ge4\ \text{(low inside)},\qquad s\ge5\ \text{(low outside)},\qquad
 s\ge7\ \text{(no low)}.
\]
For the low-outside case the inequality follows by applying the factors $>4$ and $>2$ to the free high and low masses separately, even if a lower bound on the free high mass from $M(1)\ge1$ is negative.

### 5.2 Geometric covering criterion

Because $M(1/2)\ge e^{d_0/2}M(1)>2$, any coset point with every $|z_j|\le\pi/3$ represented modulo $2\pi$ would give $F(1/2,z)\ge M(1/2)/2>1$. A sufficient condition that **every** coset of $H$ has such a representative is
\[
 K[-\pi/3,\pi/3]^J\supseteq[-\pi,\pi]^r.
\]
Equivalently $\|K^Ty\|_1\ge3\|y\|_1$ for all $y\in\mathbb R^r$, by the support-function criterion for containment of compact convex sets (separation by a linear functional). Indeed the support functions of the two displayed zonotopes are $(\pi/3)\|K^Ty\|_1$ and $\pi\|y\|_1$. Under saturation this criterion must fail for each integer basis matrix $K$ of $\mathcal L$. It is a basis-dependent sufficient test for coverage, not an equivalence between failure of coverage and existence of saturation. For rank one, it reduces exactly to the primitive relation's $\ell^1$ norm being at least three; taking the principal lift of its slow phase then gives the direct $\pi/3$ alignment contradiction.

### 5.3 Counting truly distinct fast carriers

Group indices into equivalence classes of bounded differences $g_{i,n}-g_{j,n}$, after the same diagonal subsequence. Let there be $m$ groups, choose a representative $G_{\alpha,n}$ in each, and let $\mathcal L_c\le\mathbb Z^m$ be the bounded relation lattice of these representative carriers. Define the integer surjection
\[
 \pi(k)_\alpha=\sum_{j\in\text{group }\alpha} k_j .
\]
Because all within-group differences converge, $k\cdot g_n-\pi(k)\cdot G_n$ converges finitely. Hence $\mathcal L=\pi^{-1}(\mathcal L_c)$, and
\[
 \boxed{r=J-m+\operatorname{rank}\mathcal L_c.}
\]
The kernel of $\pi$ has rank $J-m$, generated by the within-group differences of coordinate unit vectors, and the map has a section by choosing the group representatives. In particular at least $\max(0,3-(J-m))$ independent cross-carrier bounded relations are necessary, or $\max(0,4-(J-m))$ if no low coordinate survives. If all pairwise differences diverge, all these relations must be genuinely across distinct carriers rather than mere bounded pairwise differences.

This distinction also shows why the rank bound by itself cannot forbid A9's many-cluster synthetic construction. Nothing here says that a particular true relation among ordinates has nonzero limit, or claims that satisfying these rank conditions suffices for saturation.

## 6. Arithmetic scope and missing input

For a primitive nonprincipal real quadratic character $\chi$ of conductor $r_\chi\le2X^{1/4}$, write $d=(1-\beta)\log X$, $g=\gamma\log X$ for nontrivial zeros with $0<\gamma\le1$. Each positive-height zero and its conjugate contribute weight two in the pure cosine packet if the amplitude factors have indeed been reduced to one per individual root. Repeat coordinates for root multiplicities. As explained in A11, Theorems 1–2 of D.R. Heath-Brown's 1992 paper, [author manuscript](https://ora.ox.ac.uk/objects/uuid%3Ab63b8b4f-ad21-4de4-a86b-c82fdfc87997/files/m23439806c997d19e6ad333ac00b75a12#page=4), give the safe limits $d\ge1.39$ and at most one positive root with $d<2.78$ for a common modulus, on this physical height range. An exception at real height does not count as a positive root but can matter decisively in the full coefficient.

The generation of the hypothesized packet from the true density still requires that the entire non-negligible character coefficient be represented by finitely many roots with $g_j\to+\infty$, uniformly at the early scales and $t=1$. Neither a bounded physical height cutoff nor log-free density by itself is a justification of this full representation. A density estimate can help bound a tail, but if the number of retained coordinates grows, omitted decays have cumulative mass, amplitudes have additional phases, finite scaled-height roots have nonvanishing contributions, or multiple characters are coupled, this particular proof cannot be applied without a new reduction. The rank bound is for the surviving **fixed finite** positive packet and its stable subsequence. A discarded positive coordinate with divergent decay is harmless only because the list is fixed and $t\ge1/2$. The rank of the full fixed list's relation lattice is at least that of the surviving restriction (embed by zero on discarded coordinates). No inference about unbounded-dimensional full spectra is made.

A11's moving-probe amplitude theorem is an independent restriction on a single actual narrow cluster. A12's pivot theorem supplies a new necessary multi-relation geometry, even without those probes. The remaining number-theoretic problem is still to exclude or quantitatively bound such configurations in a fully justified coefficient approximation. It is not resolved by the rank obstruction, nor can the obstruction be inserted as a Goldbach proof.

**Verification:** run node verify.mjs. The companion program actually passed 5,040 exact integer/rational comparisons, covering constants, support margins, finite full-rank linear solves and a cluster-map identity. The analytic Fourier limit, rational row-space argument and rank theorem are proved in the manuscript, not decided by sampled matrices. No Lean execution or evaluation on actual zero data is claimed.
