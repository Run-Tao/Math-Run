# Combined weighted row jet divisor and universal local determinant factor without prime overlap loss

January 2, 2027. Independently audited structural lemma. This addresses the weighted-jet lower-set determinant approach being developed independently by Arithmetic for the primitive Gauss lattice plane. It removes the prime-overlap objection to combining variable actual a row factors with a universal two-dimensional evaluation determinant divisor. No particular monomial root budget or endpoint follows by itself.

## 1. Actual special class and the local minor lemma

Fix an actual coprime b,c, q=bc, s=b+c and integral Gauss coordinates as in the reviewed two-jet note. Write \(L=e_1x+e_2y=a>0\), \(W=w_1x+w_2y=am+1\), with \((a,q)=1\) and \(\det(L,W)=\sigma q\). At any prime \(p\nmid q\), the actual rows with \(p\mid a\) are EXACTLY those in the single special residue class
\[
 (L,W)\equiv(0,1)\pmod p ,
\]
equivalently \(P=(x,y)\equiv p_*/q_0\pmod p\) with \(p_*=(-e_2,e_1),q_0=\sigma q\). This uses genuine first integrality \(W-1=am\) and an invertible linear map modulo p. In particular the set of rows with p dividing a cannot meet any of the other \(p^2-1\) ordinary residue classes.

For \(m\ge0\), let \(\nu_2(m)\) be the sum of the first m smallest total degrees of distinct monomials in two variables (the constant monomial has degree zero). Then
\[
 \nu_2(m)\ge c_2 m^{3/2}-C m,\qquad c_2=2\sqrt2/3
\]
for an absolute constant C, by \(\#\{i+j\le d\}=(d+1)(d+2)/2\) and summing degrees. Any m×m evaluation minor of integer polynomials in x,y at m points in one residue class modulo \(p^j\), with j≥1, is divisible by \(p^{j\nu_2(m)}\). To prove this, write \(P_i=P_*+p^j z_i\), expand each polynomial by the integer binomial formula around the fixed integral representative \(P_*\), and form the matrix product of evaluations of distinct monomials in \(z_i\) and their integer Taylor coefficients multiplied by \(p^{j\deg}\). Cauchy–Binet gives at least the sum of the m smallest monomial degrees in every minor. This works for arbitrary integer coefficient polynomials, not only monomials; if the evaluation minor vanishes there is no exception.

## 2. Combine variable row divisor and ordinary non-special classes

Take N actual points \(P_i\) in any subset of this physical fibre or a selected refined class, with \(a_i=L(P_i)\asymp A\) and polynomial X-height all the a_i and q. Let \(F_1,\ldots,F_N\in\mathbb Z[x,y]\) be arbitrary polynomials such that for some integer \(r\ge0\)
\[
 a_i^r\mid F_j(P_i)\qquad(\text{all }i,j).            \tag{A}
\]
The weighted-jet polynomial lattice is one possible source of (A); this lemma does not assume its dimension or norm estimates. For the nonzero determinant
\(\Delta=\det(F_j(P_i))\), factor \(a_i^r\) from each row to obtain an integer determinant \(\Delta_0\):
\[
 \Delta=(\prod_i a_i^r)\Delta_0 .
\]
For each prime \(p\nmid q\) divide the rows of \(\Delta_0\) into their actual x,y residue classes modulo p. Let \(n_c\) be the class occupancy and \(n_*\) that of the unique special class. For every ordinary class all \(a_i\) are p-units, so each local minor of its divided rows is the corresponding original minor multiplied by p-unit row scalars. It retains the divisor \(p^{\nu_2(n_c)}\) of §1. The special class divided rows are still integral by (A), so their minor has nonnegative valuation; we do NOT claim an independent ordinary Taylor divisor for those rows. Expand the full determinant by these row blocks via Laplace expansion: each summand is a product of one minor for each class (with some partition of columns), and hence has the sum of ordinary-class valuations. Thus
\[
 \boxed{v_p(\Delta)\ \ge\
      r\sum_i v_p(a_i)+\sum_{c\ne *}\nu_2(n_c).}     \tag{B}
\]
This is an additive lower bound at the SAME prime, not an illegitimate multiplication of two independent general divisors.

There are at most \(p^2-1\) ordinary classes. By convexity,
\[
 \sum_{c\ne *}\nu_2(n_c)
   \ge \frac{c_2(N-n_*)^{3/2}}{\sqrt{p^2-1}}-C(N-n_*)
   \ge \frac{c_2 N^{3/2}}p
         -\frac{(3c_2/2)\sqrt N\,n_*}{p}-C N .      \tag{C}
\]
Every p dividing q has \(v_p(a_i)=0\); ignoring it only removes potential extra determinant divisibility. If some of the bounds in (C) are negative they remain valid as lower bounds. No pointwise or average assumption on n_* is used.

## 3. The special-class occupancy loss is lower-order

Sum (B)–(C) weighted by \(\log p\) over primes \(p\le\sqrt N\) avoiding q and, optionally, a fixed refinement-prime product M of polynomial X-height. Retain the full row divisor \(\prod a_i^r\), accounting for it at every prime (not just these small primes). The classical harmonic prime sum is
\(\sum_{p\le z}(\log p)/p=\log z+O(1)\), and \(\sum_{p\le z}\log p\ll z\). Excluding primes of a polynomial-size integer costs only \(O(\log\log(3X))\) in the harmonic sum: split at \(L_0=(\log(3X))^2\), and for larger primes bound \(\log p/p\le\log p/L_0\) and use that their distinct product divides that integer. Thus excluding q and M only loses this lower-order term.

The special class loss also obeys
\[
 \sum_{p\le\sqrt N,\ p\nmid q}\frac{n_*(p)\log p}{p}
  \ll N\log\log(3X).
\]
Indeed for \(p\le L_0\) use \(n_*\le N\) and the harmonic prime sum. For larger p use
\(\sum_p n_*(p)\log p=\sum_i\sum_{p\mid a_i}\log p
\le \sum_i\log a_i\ll N\log X\)
and divide by \(L_0\). This is valid even if all a_i share many primes; it does not require mutual coprimality, a low-gcd mask or random labels.

The error \(C N\sum_{p\le\sqrt N}\log p=O(N^{3/2})\). Combining proves the logarithmic determinant lower bound
\[
 \boxed{
 \log|\Delta|\ge r\sum_i\log a_i
   +c_2 N^{3/2}\log\sqrt N
   -O(N^{3/2}\log\log(3X)) .}                      \tag{D}
\]
Constants depend on the fixed polynomial-height bounds, not on any coprimality between distinct a_i. At monomial dimension \(N\asymp n^2\), the second term is a full leading \(n^3\log n\) factor. This may differ from a more optimistic monomial-specific factorial coefficient; (D) gives the universal coefficient \(c_2 N^{3/2}\), not the degree sum of an arbitrary non-downset basis.

There is no issue if N is small: the error can dominate the additional factor, and the exact local statement (B) remains valid.

## 4. Compatible modulus refinement by pointwise prime-pool assignment

If all N points belong to one residue class modulo M in x,y, with \((M,q)=1\) and \((M,a_i)=1\) for EVERY row, we may add \(\nu_2(N)\log M\) to (D). Indeed after dividing by a_i^r at any prime \(p^j\parallel M\), all row scalars are p-units and the ordinary local minor argument gives \(p^{j\nu_2(N)}\) on the whole determinant \(\Delta_0\). Exclude primes of M from the harmonic sum in §3 (cost as above). This gives the exact combined bound
\[
 \boxed{\log|\Delta|\ge r\sum_i\log a_i
       +c_2 N^{3/2}\log\sqrt N+\nu_2(N)\log M
       -O(N^{3/2}\log\log(3X)).}                   \tag{E}
\]
No overlap is charged at refinement primes because the row a's are their units.

To arrange the last unit condition uniformly in a root-to-leaf refinement, fix a sufficiently large constant prime pool with each prime of size comparable to \(X^\sigma\), where the chosen \(\sigma>0\) and refinement depth are fixed. Choose primes avoiding the polynomial-height q. A polynomial-height integer a has at most a fixed number (depending on \(\sigma\) and height exponent) of distinct prime divisors of that size. Take the pool size to exceed the refinement depth plus this fixed number. Assign each actual point one depth-element subset of primes all avoiding its a (e.g. lexicographically first qualifying subset). This partitions the points into only a fixed number of groups. Within each group the chosen primes are units for ALL its a labels, so root and subsequent residue classes can refine with those actual primes and apply (E). The group partition can enlarge the final estimate only by a fixed factor. The product M has polynomial height with fixed depth. This is analogous to, but logically distinct from, the smooth-point prime pool; no need for every prime to avoid every a label across all groups.

Scope: (B) and (E) are genuine arithmetic determinant factors for the full physical row lattice and any integer polynomial evaluation basis satisfying (A). They resolve the previously identified overlap between the varying row prime factors and a universal factorial-like determinant divisor. Numerical application still requires an exact covolume/archimedean estimate for the weighted-jet polynomial space, its dimension, and a resulting root-degree/curve-cover argument. They do not on their own prove a new pointwise cap or an aggregate signed pair estimate.

Independent internal hostile review passed Sections 1–4. The universal factorial-type contribution scales with log of determinant size, not log X at bounded degree; no exponent gain or completed auxiliary cover is inferred.
