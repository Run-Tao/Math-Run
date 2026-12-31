Independent AI cross-audit: passed, including actual coprime-product labels, prime conductor mask, logarithmic multiplicity tail and the exact zero full-residue bandpass mean. This is an unsigned near-term obstruction only, NOT a signed lower bound or counterexample to the conjecture.

# Actual low-multiplicity unsigned obstruction in the prime-conductor Gauss-dual joint moment

This is an obstruction to absolute intersection counting, not a lower bound for the signed joint character moment or a counterexample to the desired C3 estimate. The product labels and inverse-square centers below are the actual ones; no artificial shifts are substituted. It strengthens the obstruction by deleting the reviewed low-reduced-ratio sector and all but logarithmically small intersection multiplicities.

## 1. Exact setup

Use balanced scales \(Q=B^2\), \(L=B^{2/3}\), \(P=B/L=B^{1/3}\). Constants or integer parts are harmless. Take ordered coprime pairs \(b,c\in[B,2B]\), with
\[
q=bc\asymp Q,\quad s=b+c,\quad f=[b^{-2}]_s/s.
\]
One can additionally impose \(b<c\), by changing constants. There are \(\gg B^2\) such pairs: the union bound for noncoprime pairs is \(B^2\sum_{n\ge2}n^{-2}+O(B\log B)\), a strictly smaller leading coefficient than \(B^2\). For each prime \(d\in[B,2B]\), delete the pairs with \(d\mid q\); this deletes only \(O(B)\) pairs, so the surviving edge count is still \(\gg Q\), uniformly in \(d\).

For definiteness use the admissible smooth test numerator weight \(\nu_\lambda=\nu(\lambda/L)\), where \(\nu\) is a fixed nonnegative even \(C_c^\infty\) function supported in \(1/2<|x|<1\) and with positive integral. Thus
\[
W(x)=\sum_{\lambda\in\mathbf Z}\nu_\lambda e(\lambda x)
\]
is real and, for an absolute sufficiently small \(c_0>0\), satisfies \(W(x)\ge c_1 L>0\) whenever \(\|x\|\le c_0/L\). Indeed all cosines are positive bounded below there, and the sum of the weights is \(\asymp L\). This is an admissible smooth joint-moment test; it is not asserted that every hard-interval weight is nonnegative on this arc.

For each edge \(e=(b,c)\) surviving at \(d\), define
\[
Y_d(e)=\{y\in(\mathbf Z/d\mathbf Z)^*:\|y\bar q/d-f\|\le c_0/L\},
\qquad r_d(e_1,e_2)=|Y_d(e_1)\cap Y_d(e_2)|.
\]
The inverse \(\bar q\) in this formula is modulo \(d\). Multiplication by \(\bar q\) permutes the residues, so \(cP\le |Y_d(e)|\le CP\) uniformly in the actual center \(f\), even after excluding \(y=0\).

For a primitive character modulo \(d\), the Gauss-dual formula reviewed in the harmonic-pair deletion note is
\[
T_\chi=\tau(\bar\chi)^{-1}\sum_y^*\bar\chi(y)\sum_e W(y\bar q/d-f).
\]
At prime \(d>2\), the primitive character orthogonality kernel, including the Gauss normalization, is
\[
\frac1d\sum_{\chi\ {\rm primitive}}\bar\chi(y_1)\chi(y_2)
=\frac{(d-1){\bf1}_{y_1=y_2}-1}{d}.
\]
In particular its diagonal coefficient is \((d-2)/d\), whereas its offdiagonal coefficient is \(-1/d\). In the following we count a positive portion of the diagonal only, not their signed difference.

## 2. Lower bound for actual diagonal intersection mass

Let \(n_d(y)=\#\{e:y\in Y_d(e)\}\). Then
\[
\sum_y^* n_d(y)\gg QP,\qquad
\sum_{e_1,e_2} r_d(e_1,e_2)=\sum_y^*n_d(y)^2
\gg Q^2P^2/d
\]
by Cauchy--Schwarz. The prime number theorem supplies \(\gg B/\log B\) primes \(d\in[B,2B]\). Therefore the actual intersections, summed over these \(d\), number at least
\[
c\,\frac{Q^2 P^2}{\log B}.
\tag{1}
\]
On each such diagonal term \(W_1\overline W_2\ge c_1^2 L^2\), so the unsigned weighted mass is at least \(c L^2Q^2 P^2/\log B=c B^6/\log B\). The desired signed joint moment is \(O_\varepsilon(B^{5+\varepsilon})\); the large positive near-diagonal subset is compatible with that target through other signed terms, including near/far and far/far edge cross terms within the full y-diagonal square, and primitive subtraction as applicable. In fact the selected bandpass weight has exactly zero full-residue mean for large B, because its nonzero integer Fourier frequencies satisfy |λ|<d. Thus one may not treat the positive near-arc subset as a lower bound for the full y-diagonal square.

## 3. Delete low reduced ratios

Fix \(0<\eta<1/3\) and \(K=B^{4/3-\eta}\). Call a product pair low ratio if the reduced height of \(q_1/q_2\) is at most \(K\). The number of ordered labeled edge pairs of this kind is \(\ll_\varepsilon B^\varepsilon Q K\): for reduced numerator and denominator of dyadic common scale \(R\), there are \(O(R^2)\) choices of this pair and \(O(Q/R)\) choices of common gcd, and the ordered factorization multiplicity is at most a divisor factor on either side. This includes repeated products.

For each \(d\) we have \(r_d\le CP\). The total intersections with low ratio are thus at most
\[
O_\varepsilon(B^\varepsilon Q K\,BP/\log B)
=o(Q^2P^2/\log B)
\]
on choosing \(\varepsilon<\eta/2\). This deletes a wider ratio range than the \(K_0\asymp B^{2/3}\) deleted unconditionally in the signed harmonic-pair estimate. It is only a deletion for this lower-bound argument, not a new signed bound.

## 4. Delete large actual intersection multiplicities

The reviewed progression containment can be checked directly. Reciprocity gives
\[
y\bar q/d-f\equiv -(y\bar d+\bar s)/q+y/(dq)+1/(sq)\pmod1.
\]
For \(y\in Y_d(e)\), a signed integer \(m=O(q/L)\) thus obeys \(dm+y\equiv-d\bar s\pmod q\). Write \(C_q=[-d\bar s]_q\) and \(dm+y=C_q+kq\). Since \(1\le y<d\), the possible \(k\)'s lie in one interval of length \(O(1+d/L)=O(P)\). Hence \(Y_d(e)\) is contained in a translated progression modulo \(d\) of step \(q\) and length \(O(P)\).

For a fixed pair of edges of reduced product ratio height \(>K\), let \(r_d^*\) be the intersection multiplicity of these two containing progressions. The parameter pairs lie in an affine coset of
\[
\{(u,v)\in\mathbf Z^2:q_1u-q_2v\equiv0\pmod d\}
\]
inside a rectangle of side \(O(P)\). Its difference lattice has index \(d\) because \(q_1,q_2\) are units modulo \(d\). Since \(P^2=o(d)\), all occupied points are collinear: two independent difference vectors would have nonzero determinant divisible by \(d\) but of absolute value \(O(P^2)\). If \(r_d^*\ge R\ge2\), the generator of that line's intersection with the congruence lattice is a nonzero vector of maximum norm \(O(P/(R-1))\). It need not be primitive in \(\mathbf Z^2\).

For any such vector \(q_1u-q_2v\ne0\), because \(K\gg P\), and this integer has absolute value \(O(B^3)\). Consequently it has only \(O(1)\) prime divisors in \([B,2B]\). There are \(O((P/(R-1))^2)\) possible nonzero vectors when \(R\le CP\), and none for \(R>CP\). This gives the prime-conductor tail, without a divisor subpower loss,
\[
\#\{d:r_d^*\ge R\}\ll P^2/(R-1)^2,\qquad
\sum_{d:r_d^*\ge R}r_d^*\ll P^2/R\quad(R\ge2).
\]
The second estimate follows by the dyadic sum, or summation of the tail distribution. It also bounds \(\sum_{d:r_d\ge R}r_d\), since \(r_d\le r_d^*\).

Put \(R=(\log B)^2\). Summing over all \(O(Q^2)\) labeled edge pairs, the intersections with high reduced ratio and actual multiplicity at least \(R\) cost \(O(Q^2P^2/R)=o(Q^2P^2/\log B)\). No assumption about the relative shifts of the progressions has been used.

## 5. Conclusion and exact scope

After both deletions, (1) still gives \(\gg Q^2P^2/\log B\) actual near intersections on prime conductors with
\[
{\rm ht}(q_1/q_2)>B^{4/3-\eta},\qquad 1\le r_d(e_1,e_2)<(\log B)^2.
\]
The corresponding positive diagonal portion of the unsigned Gauss-dual primitive expansion has weight \(\gg B^6/\log B\). This is a rigorous actual-domain obstruction to bounding the remaining joint moment by unsigned diagonal intersection counting, even after removing all large-multiplicity pairs and a substantial low-ratio sector. It does not show that all surviving intersections have multiplicity one. It proves no lower bound on the signed primitive moment, since other signed W contributions even within the y-diagonal square (and primitive subtraction as applicable) may cancel this positive subset. It is neither a counterexample to the desired joint estimate nor a Carmichael-number lower bound. The genuine remaining problem is to bound that signed excess (or another sufficient actual-sampled statistic), not to bound the absolute count of these near incidences.


## 6. Stronger deletion: the surviving actual near intersections can all have multiplicity one

Internal addendum, 31 December 2026. This uses the phase alignment of the true inverse-square fractions, in addition to the rank-one direction. It upgrades the positive-diagonal obstruction of sections 1–5 to the actual single-intersection sector. It still proves no signed lower bound.

Keep the prime conductors d in [B,2B], scales Q=B^2, L=B^{2/3}, P=B^{1/3}, and the high reduced product ratio threshold K=B^{4/3-eta} of section 3. Fix two surviving edges e_i=(b_i,c_i), with actual q_i=b_i c_i and f_i=[b_i^{-2}]_{s_i}/s_i, s_i=b_i+c_i.

For any actual intersection y in Y_d(e_1) intersect Y_d(e_2), let k_i be the unique integer lifting y q_i^{-1} modulo d and satisfying

    |k_i-d f_i| <= c_0 d/L << P.

The lift is unique because the signed interval has length O(P)<d, and it exists by the circle-distance definition of Y. It may lie just below 0 or just above d; this causes no problem. Distinct y give distinct lifted k_i, since multiplication by q_i^{-1} permutes residues. Every intersection gives

    q_1 k_1-q_2 k_2 congruent to 0 mod d.

If there are r>=R>=2 intersections, all occupied pairs (k_1,k_2) lie in the rectangle of side O(P) and in the congruence lattice just displayed. As in section 4, P^2=o(d) forces the occupied points to be collinear. Choose the generator (u,v) of their line direction intersected with that congruence lattice. It is a nonzero integer vector satisfying

    q_1 u-q_2 v congruent to 0 mod d,
    max(|u|,|v|) << P/(R-1).

Because d is prime and q_1,q_2 are units modulo d, both u and v are nonzero: if one vanished, the other would be divisible by d, yet its magnitude is o(d). Both vectors (u,v) and (k_1,k_2) belong modulo d to the same one-dimensional subspace of F_d^2. Hence

    k_1 v-k_2 u congruent to 0 mod d.

Divide this last congruence by d and use the signed lift error. It yields the actual phase-alignment constraint

    ||v f_1-u f_2|| << P^2/[d(R-1)] << 1/[P(R-1)].       (6)

We now count possible labeled edge pairs and conductors satisfying r>=R in the high-ratio sector. Fix edge e_1, a possible direction (u,v) above, and let delta_R=C/[P(R-1)] with a fixed large enough C. For sufficiently large B, delta_R<1/2. The admissible actual f_2 values in (6) occupy the inverse image of one circle arc of length O(delta_R) under multiplication by the nonzero integer u. This inverse image is a union of at most |u| arcs (or at most 2|u| ordinary intervals if split at 0), of total length O(delta_R).

Each f_2 is a reduced fraction of denominator s_2 in [2B,4B], because gcd(b_2,s_2)=1. Distinct reduced fractions in this range have circle spacing at least 1/(16B^2). For each fixed fraction, the denominator s_2 is fixed, and b_2^{-2} is fixed modulo s_2. The number of unit square roots of a fixed unit modulo s_2 is at most 2^{omega(s_2)+1}; b_2 lies in an interval shorter than s_2, and c_2=s_2-b_2 is determined. Thus each fraction has at most B^{o(1)} ordered actual edge labels. The number of possible e_2 in (6) is therefore

    <<_epsilon B^epsilon (Q delta_R+|u|)
    <<_epsilon B^epsilon Q/[P(R-1)],

uniformly for 2<=R<=CP; for R>CP there is no intersection that large. The last inequality uses |u|<<P/(R-1) and Q>>P^2. This count is over all actual labeled edges, and dropping the condition that e_2 survives d can only enlarge it.

There are O((P/(R-1))^2) possible integer direction vectors (with a harmless constant if the quotient is of bounded size). For each fixed edge pair and vector, q_1 u-q_2 v is a nonzero integer: equality would force the reduced height of q_1/q_2 to be at most O(P), contrary to K>>P. Its magnitude is O(QP)=B^{O(1)}, so it has only O(1) prime divisors in [B,2B]. This bounds all possible d for this quadruple, even though the direction was chosen depending on d and on the shifts. Since there are O(Q) choices of e_1, the number of ordered labeled (e_1,e_2,d) in this sector with r_d(e_1,e_2)>=R is

    <<_epsilon B^epsilon Q * (P/(R-1))^2 * Q/[P(R-1)]
    = B^epsilon Q^2 P/(R-1)^3.                           (7)

Summing dyadic multiplicities R>=2 gives

    sum_{high ratio, prime d, r_d>=2} r_d
        <<_epsilon B^epsilon Q^2 P.

For any fixed epsilon<1/3 this is o(Q^2 P^2/log B). Section 3 already deleted the low-ratio mass at o(Q^2 P^2/log B), on choosing its divisor-loss epsilon appropriately relative to eta. Therefore the lower bound (1) remains, up to a constant, on actual high-ratio pairs with exactly one near intersection:

    ht(q_1/q_2)>B^(4/3-eta),   r_d(e_1,e_2)=1.

Their unsigned positive near-near diagonal weight is still >> B^6/log B. This is stronger than the logarithmic-multiplicity result, since no multiple intersections at all are required for the obstruction.

The conclusion is only about a positive portion of the actual primitive expansion. Signed near/far and far/far terms of W, and primitive subtraction where applicable, remain part of the full moment; the bandpass W has exactly zero sum over the full y residue system when L<d. Thus there is no claimed lower bound on the signed joint moment, no counterexample to (Joint), and no C3 lower bound. This identifies true single-intersection signed arithmetic as indispensable.
