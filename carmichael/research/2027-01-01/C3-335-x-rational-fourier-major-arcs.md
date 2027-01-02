# C3-335: Integrated rational major arcs of the actual centered x Fourier transform

January 1, 2027. This is a new endpoint-compatible sector in the **Fourier argument t** of the centered x measure, not the small-rational neighborhoods of the original x centers. It includes the genuine coherent prime-square Fourier peaks from the separate note and handles their integrated mass. The full separated covariance on the complementary frequencies is not proved.

## 1. Setup

Use C3-327's independently reviewed three-dimensional stationary chart, with
\[
 A=B\rho,\quad J=K\rho^2,\quad H=BJ,\quad
 P=RK\rho^2,\quad \mathcal L=AKH=B^2K^2\rho^3.
\]
Let \(cJ\lesssim T_0\lesssim P\) be a positive t dyad. Put
\[
 \ell_0=T_0B/K,\quad Q=1+T_0/H\ll\rho^{-1/3},\quad
 \eta_0=Q/(B\rho^2)\ll1.
\]
The actual weighted centered Fourier transform \(G_x(t)-G_{0,x}(t)\) admits the signed stationary expansion of C3-327, with common amplitude \(\mathcal L/(Bt)^{3/2}\), and grouped m terms satisfying (5) there:
\[
 |\text{group}(m,t)|\ll_\epsilon X^\epsilon\ell_0
        (1+\eta_0^{-1}\|f_m(t)\|)^{-C},
 \qquad f_m(t)=\frac{(t+m)^2}{4t},
 \qquad m\asymp T_0/\rho.                              \tag{1}
\]
All finite-D corrections are retained by (1), which is an absolute estimate only after signed Poisson summation in \(\ell\); use of arbitrary discontinuous \(\ell,n\) masks is not allowed. The reviewed uniform remainder is power-smaller than \(\sqrt{\mathcal L}\).

Let \(\mathfrak A(D_0)\) be the part of this t dyad lying within a fixed constant times \(Q/B\) of at least one reduced positive rational \(p/q\) with \(q\le D_0\). The exact rational centers may be in a fixed enlargement of the dyad. The claim is
\[
 \int_{\mathfrak A(D_0)}|G_x(t)-G_{0,x}(t)|^2\,dt
 \ll_\epsilon X^\epsilon T_0\mathcal L\rho^{-1/3}
 \quad\text{if}\quad
 D_0^4+\rho^{-2}D_0^2\lesssim B/K.                      \tag{2}
\]
In particular \(D_0\ll (B/K)^{1/4}\) is permitted throughout the named adjacent boxes \(0\le\delta\le.1\). We require no non-overlap hypothesis; summing positive integrals on enlarged arcs is an upper bound on their union.

## 2. A localized quadratic congruence count

Fix one reduced \(p/q\asymp T_0\), first with \(q\ge2\). At this rational point
\[
 f_m(p/q)=\frac{(p+m q)^2}{4 p q}.
\]
Write \(z\) for a signed least residue of the numerator square modulo \(4pq\), so \(|z|=4pq\|f_m(p/q)\|\le2pq\). Since \((p,q)=1\), the residues satisfy \(z\equiv p^2\pmod q\) and **cannot be zero** for q≥2.

For fixed nonzero z, the congruence in m has at most
\[
 O_\epsilon\left(X^\epsilon(1+1/(q\rho))\sqrt{(z,p)}\right)       \tag{3}
\]
solutions in the central m range. Indeed, reducing modulo p and using \((p,q)=1\), it is equivalent to a quadratic congruence with at most \(O_\epsilon(X^\epsilon\sqrt{(z,p)})\) roots modulo p. The usual prime-power proof is elementary: for odd local valuation below the modulus exponent there are no roots; for even valuation, remove the square and use at most two unit roots per odd prime (at most four for 2); the zero residue has \(p_0^{\lfloor e/2\rfloor}\) roots modulo \(p_0^e\). CRT gives the stated divisor-factor bound. Each root modulo p occurs only \(O(1+T_0/(\rho p))=O(1+1/(q\rho))\) times in the m interval of length \(O(T_0/\rho)\). The additional congruence modulo \(4pq\) can only decrease this count.

For \(Z\ge1\), the positive and negative nonzero residue sum satisfies
\[
 \sum_{\substack{0<|z|\le Z\\ z\equiv p^2\bmod q}}\sqrt{(z,p)}
 \ll_\epsilon X^\epsilon(\sqrt Z+Z/q).                 \tag{4}
\]
To prove it, majorize the gcd factor by \(\sum_{d\mid (z,p)}\sqrt d\). Every divisor d is coprime to q. The number of nonzero z in a fixed interval of length \(O(Z)\) satisfying \(d\mid z\) and the q congruence is
\[
 O(\min(Z/d,1+Z/(dq))).
\]
The first bound has no additive 1 because zero is excluded. Thus only d≤Z occurs. For d≤Z/q the weighted cost is \(O(Z/(q\sqrt d))\); for d>Z/q it is \(O(\sqrt Z)\), using the second bound and d≤Z. Summing divisor-many d proves (4). The same proof applies to either sign or to any fixed residue class modulo q containing no allowed z=0.

The t-derivatives of \(f_m\) are uniformly \(O(\rho^{-2})\) throughout the enlarged dyad and m interval. In an arc \(|t-p/q|\ll Q/B\), the distance-to-nearest-integer function changes by \(O(\eta_0)\); hence the localization factors in (1) at t and p/q are comparable up to a fixed multiplicative constant depending on C.

Dyadically sum (3),(4) against the localization at residue scale \(\eta_0 p q\) (shells with bound less than 1 are empty). For sufficiently large fixed C this gives
\[
 \sum_{m\asymp T_0/\rho}(1+\eta_0^{-1}\|f_m(t)\|)^{-C}
 \ll_\epsilon X^\epsilon(1+1/(q\rho))
       \left(\sqrt{\eta_0 p q}+\eta_0 p\right)
 \ll_\epsilon X^\epsilon(q+\rho^{-1})
       \left(\sqrt{\eta_0 T_0}+\eta_0 T_0\right).       \tag{5}
\]
This remains valid if \(\eta_0 p q<1\): only shells reaching the first nonzero integer contribute, and the rapid decay absorbs them. There is no need to assume a uniform distribution of quadratic residues.

## 3. The integer arcs and their exact multiplicities

For q=1 use the very same argument for z≠0, now without a q restriction. The exact zero residue must be counted separately. Write the integer \(p=d s^2\), d squarefree, s positive. The number of roots of \((p+m)^2\equiv0\pmod p\) is exactly s, from the local prime-power zero-root count. Hence the number of m in the central range with exact integral \(f_m(p)\) is \(O(s/\rho)\) (working modulo \(4p\) can only decrease it). This also holds throughout the short arc as an upper bound for the m group originally having zero residue, since each localization factor is at most one.

In a positive integer t dyad the squared square-part sum obeys
\[
 \sum_{p\asymp T_0}s(p)^2
 \ll \sum_{d\ll T_0}\left(\frac{T_0}{d}\right)^{3/2}
 \ll T_0^{3/2}.                                    \tag{6}
\]
The sum over d need not be restricted to squarefree integers for this upper bound. Thus the coherent zero-residue peaks at some integers are explicitly treated, rather than assumed uniformly bounded pointwise.

## 4. Integrated mass of the rational arcs

The common stationary amplitude squared times \(\ell_0^2\) is
\[
 \frac{\mathcal L^2\ell_0^2}{(BT_0)^3}
 \asymp\frac{\mathcal L^2}{B K^2 T_0}.
\]
Use (5), square, and sum over \(O(T_0q)\) numerators p for each \(q\le D_0\), with interval length \(O(Q/B)\) per rational. The nonzero-residue part (including q=1) contributes at most
\[
 \ll_\epsilon X^\epsilon\mathcal L\rho^3Q
     (D_0^4+\rho^{-2}D_0^2)(\eta_0 T_0+\eta_0^2T_0^2),       \tag{7}
\]
since \(\sum_{q\le D_0}q(q+\rho^{-1})^2\ll D_0^4+\rho^{-2}D_0^2\). The integer zero-residue part contributes, by (6),
\[
 \ll_\epsilon X^\epsilon\mathcal L\rho Q\sqrt{T_0}.       \tag{8}
\]
Using the sum-of-squares bound accounts also for cross terms when both types occur. Squared stationary errors on the union contribute negligibly, because the union lies in a t dyad of length O(T_0).

Divide (7) by \(T_0\mathcal L\rho^{-1/3}\). The resulting upper bound is a fixed multiple of
\[
 \left(\frac{\rho^{4/3}Q^2}{B}+
              \frac{\rho^{-2/3}Q^3T_0}{B^2}\right)
        (D_0^4+\rho^{-2}D_0^2)
 \ll \frac K B(D_0^4+\rho^{-2}D_0^2).
\]
Here \(Q\ll\rho^{-1/3}\) and \(T_0\lesssim P\lesssim BK\rho^{5/3}\) were used. Expression (8) divided by the target is \(O(\rho^{4/3}Q/\sqrt{T_0})\ll1\). This proves (2).

For \(D_0\ll(B/K)^{1/4}\), the second term in (2)'s hypothesis also fits, because \(\rho^{-2}\ll(B/K)^{1/2}\) on the named adjacent scales. The low-frequency dyads below cJ are already negligible by C3-327; negative frequencies follow by conjugating the weight.

## 5. Further exact rigidity (no finite-near inference)

At an exact positive root \(t\) with \(f_m(t)=M\in\mathbf Z\), the relation is the monic polynomial
\[
 t^2+(2m-4M)t+m^2=0 .
\]
If two distinct positive m and M pairs share an irrational root, subtracting their polynomials gives a linear integer relation. Since the root is irrational, the polynomials have identical coefficients and therefore the same positive m and M, a contradiction. Thus every irrational center has a unique exact pair. Rational roots of a monic integral polynomial are integers, and their exact squared multiplicity sum is \(O(T_0^{3/2}/\rho^2)\) by (6). The additional divisor choices \(n\mid M\) cost only \(X^\epsilon\) each. Including all the irrational centers gives diagonal-order exact energy \(O_\epsilon(X^\epsilon T_0^2/\rho^3)\), since the number of possible m,M pairs has that bound. This exact statement provides no quantitative near-root spacing estimate.

## Scope

The theorem bounds the Fourier rational major arcs of C3-323, including the actual integer coherent peaks of the separate diagnostic, at the needed integrated variance scale. The union occupies only a sparse fraction of the t dyad (at most \(O(D_0^2 Q/B)\) fraction by interval counting) and is not a cover of generic t. No finite near-root theorem, generic separated-m signed covariance estimate, arbitrary nonsmooth masks, or new global C3 exponent is asserted.

Independent mathematical cross-check: independent geometry and coordinating review verified the nonzero-residue divisor bound, integer square-part mass and integrated normalization. No bound for the complementary frequencies is claimed.
