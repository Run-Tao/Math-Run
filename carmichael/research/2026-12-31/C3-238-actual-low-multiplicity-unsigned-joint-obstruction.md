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
