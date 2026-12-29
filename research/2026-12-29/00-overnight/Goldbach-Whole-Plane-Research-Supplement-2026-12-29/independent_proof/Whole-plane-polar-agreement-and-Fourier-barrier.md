# Whole-plane polar agreement without binary Goldbach: sparse moment repair of the paired model

**Independent research working note, 29 December 2026.** This is a strengthened countermodel, not a proof or disproof of the usual conjecture. It uses a published, unconditional short-interval prime number theorem in fixed arithmetic progressions. The input concerning genuine primes, the exact moment construction, and the analytic conclusions are separated below. No priority claim is made.

## Theorem and distinction between the two weights

There is a fixed density-one subset \(S\) of the rational primes, a nonnegative weight \(F\) of this support satisfying \(\tfrac12\log p\le F(p)\le2\log p\) on \(S\), and infinitely many even \(N_j\), with the following properties.

* No \(N_j\) belongs to \(S+S\). The weight \(F\) differs from \(\vartheta_0(n)=\mathbf1_{\mathbb P}(n)\log n\) on at most \(O(X(\log\log X)^2/\log^2X)\) integers up to large \(X\).
* The strong simultaneous mixed Fourier and progression bounds of the paired-orbit note continue to hold for \(D=F-\vartheta_0\), with the same scale: all prefix additive/character/Mellin Fourier errors are
  \[
  \ll(\log\log(9X))^{5/2}\sqrt{X\log(6Xq(2+|\tau|))}
  \]
  for \(\chi\bmod q\), Mellin frequency \(\tau\), and arbitrary additive frequency. Summed maximal prefix errors in classes modulo \(q\le\sqrt X\) are
  \[
  \ll X^{3/4}(\log(3X))^{3/2}(\log\log(9X))^{3/2}.
  \]
* For every **fixed** Dirichlet character \(\chi\), the series
  \(H_\chi(s)=\sum D(n)\chi(n)n^{-s}\) from \(\Re s>1\) admits an **entire continuation**, of polynomial vertical growth on each fixed vertical strip. The constants and polynomial degree can depend on the strip and on \(\chi\). The same statement holds for any fixed periodic multiplier.
* Set \(P_2(n)=\Lambda(n)\mathbf1_{\{n=p^r,\ r\ge2\}}\), the unchanged genuine proper-prime-power weight, and \(W=F+P_2\). Then
  \[
    \sum_{n\ge1}W(n)\chi(n)n^{-s}=-L'(s,\chi)/L(s,\chi)+H_\chi(s)
  \]
  by continuation from \(\Re s>1\). In particular its meromorphic function has the same principal parts as the genuine logarithmic derivative **throughout the complex plane**, including pole residues at nontrivial critical-line zeros, if any, without assuming RH or GRH. Yet \((F*F)(N_j)=0\) and \((W*W)(N_j)\ll\sqrt{N_j}\log N_j\).

It is \(W\), not the prime-only function \(F\), that has the stated polar agreement with the von Mangoldt transform. The result does **not** assert the genuine degree-one Euler product, a standard functional equation, equality of analytic functions or a shared full explicit formula with error under uniform control. Section 5 gives the nonstandard local factors that one can in fact recover. Nor does it assert that the entire continuation is represented by an ordinarily convergent Dirichlet series at nonpositive real part. Restoring each true principal part is not the same as restoring the entire remainder.

## 1. Input and base model

Use the paired-orbit construction with \(N_0=2,\ K_j=j+4,\ L=N_{j-1},\ N=N_j=L^{K_j}\), and \(M_j=\operatorname{lcm}(1,\ldots,j)\). Write \(F_0\) for its fixed weight, \(D_0=F_0-\vartheta_0\). The true double-prime orbits in \(L<n<N-L\) are grouped by \(x=\min(n,N-n)\bmod M_j\), adjacent \(x\)'s receiving opposite signs. Single-prime interior orbits are untouched. The upper guard \([N-L,N]\) is zero. Select signs satisfying the preceding mixed bounds. The support \(S\) and its holes will not change. Note
\[
 M_j\le j!\ll\log(3L)
\]
since \(\log L=(\log2)\prod_{i<j}(i+4)=(\log2)(j+3)!/4!\).

Two standard or previously established inputs suffice:

1. For each **fixed** \(d\), each reduced \(a\bmod d\), and intervals of length comparable to \(Y^{4/5}\) inside \([Y,2Y]\), the total true prime log-weight in that class is \((1+o_d(1))|I|/\varphi(d)\), uniformly in the position. Multiplication of the length by any fixed positive factor is allowed. This follows, for example, from [J. Thorner and A. Zaman, *Refinements to the prime number theorem for arithmetic progressions*, Math. Z. 306 (2024), §1.2](https://doi.org/10.1007/s00209-023-03414-3), [preprint](https://arxiv.org/abs/2108.10878), where \(7/12+\epsilon\) suffices for fixed moduli. One can start with \(d=2\).
2. For any power of two \(N\) and any interval of length \(H\) in \([1,N]\), uniformly in its position, the number of \(n\) with \(n,N-n\) both prime is \(\ll H(\log\log H)^2/\log^2 H\) at large \(H\). Indeed the elementary Bonferroni proof in the fixed-subset note applies with interval length \(H\): the count in each of \(\nu(d)\) CRT classes is \(H/d+O(1)\) independently of the starting point, and at most \(2b\) positions have one positive prime member \(\le b\). This remains true even very close to the upper endpoint.

## 2. Local polynomial errors are small before repair

All block boundaries and midpoints are powers of two. Partition each \((L,N]\) into dyadic pieces \((Y,2Y]\) and partition each such piece into equal cells \(I=(A,A+h]\) with \(h\asymp Y^{4/5}\) (e.g. use \(\lceil Y^{1/5}\rceil\) cells). Let \(z_n=(n-A)/h\), and put \(g_I=1\) if \(I\) meets the upper guard, else 0. For all sufficiently large blocks the guard fits within the last cell because \(L=N^{1/K_j}\ll N^{1/5}\); endpoint conventions can at worst affect two cells.

If \(d\mid M_j\), \(a\bmod d\), and \(v\ge0\) is any integer, then
\[
 \left|\sum_{\substack{n\in I\\n\equiv a\ (d)}}D_0(n)z_n^v\right|
 \le C\big(M_j\log(3Y)+(L+1)g_I\log N\big). \tag{1}
\]
To see this, first fix the residue \(r\bmod M_j\) of a smaller pair member \(x\). On its ordered list the signed pairs use opposite signs on adjacent representatives; a test restricted to a subinterval can create at most two split adjacent pairs plus an unmatched last term. The same assertion holds for the reversed list \(N-x\). On \(I\), \((\log n)z_n^v\) is nonnegative and nondecreasing with supremum and total variation at most \(\log(2Y)\); its variation including the cutoff back to zero is at most \(2\log(2Y)\). Thus the total signed test for each side of the residue list is \(O(\log(3Y))\), regardless of signs. The test class modulo \(d\mid M_j\) is constant on each such side. Sum over \(r\). The deterministic guard costs at most \((L+1)\log N\), only when it meets the cell. In that case \(Y\asymp N\), so this last logarithm is comparable to \(\log(3Y)\).

## 3. Correcting finitely many real moments on very few unchanged primes

Fix for now integers \(k\ge1\) and \(d=\operatorname{lcm}(1,\ldots,k+1)\), with \(k+1\le j\). We seek zero error for all \(z_n^u\), \(0\le u\le k\), separately in each residue modulo \(d\). Only reduced classes contain primes here once \(L>d\).

Choose \(k+1\) disjoint closed normalized subintervals \(J_0,\ldots,J_k\) strictly inside \((0,1)\), separated by strictly positive gaps. For \(v(z)=(1,z,\ldots,z^k)^T\) there is a constant \(c_k>0\) depending only on the chosen intervals such that
\[
  \sum_{i=0}^k v(z_i)v(z_i)^T\succeq c_k I_{k+1}
  \quad(z_i\in J_i).
\]
Indeed the Vandermonde determinant stays away from zero on a compact set of separated tuples; the smallest singular value is continuous and positive. This avoids treating a numerically ill-conditioned Gram matrix as an exact certificate.

Within every normalized bin and each reduced class, the number of genuine primes is \(\gg_{k,d}h/\log Y\) by input 1. Remove from the *candidate pool* all prime-pair positions from input 2, and all guard positions. The former have count \(o_{k,d}(h/\log Y)\) in each bin. The latter contribute at most \(L+1=o_{k,d}(h/\log Y)\) when present, since \(Y\asymp N\) and \(K_j\ge5\). All remaining candidates are original singletons on which \(F_0(p)=\log p\). The bounds are uniform in the cell for fixed \(k,d\), all \(Y\ge L\) and sufficiently large \(j\). In particular there are enough candidates for the following choice.

In each of the \(k+1\) bins, per reduced residue \(a\), take exactly
\[
 T=\left\lceil C_k\big(M_j+(L+1)g_I\big)\right\rceil
\]
candidate primes; \(C_k\) is a sufficiently large fixed constant. Call their union \(U\). Define
\[
 G=\sum_{p\in U}(\log p)v(z_p)v(z_p)^T,\qquad
 b=-\sum_{\substack{n\in I\\ n\equiv a\ (d)}}D_0(n)v(z_n).
\]
Arbitrarily group the chosen points into \(T\) tuples of one point from each bin. The Vandermonde observation gives \(G\succeq c_k T\log Y\,I_{k+1}\). By (1),
\(\|b\|_2\ll_k(M_j+(L+1)g_I)\log(3Y)\).
For \(c=G^{-1}b\), increasing \(C_k\) ensures \(|v(z)^Tc|\le1/2\) throughout \([0,1]\). On \(U\) set
\[
        F(p)=\log p\,[1+v(z_p)^Tc];
\]
elsewhere leave \(F=F_0\). These adjustments do not add or remove any support point, and \(G c=b\) gives exactly, as real identities,
\[
   \sum_{n\in I,\ n\equiv a\ (d)}
      (F(n)-\vartheta_0(n))z_n^u=0\quad(0\le u\le k). \tag{2}
\]
Controls on positive weights apply to all adjusted points. The small adjustments need not be integer multiples of \(\log p\), unlike the base model.

**One construction for all orders and moduli.** Choose a schedule \(k=k_j\to\infty\) sufficiently slowly that \(k_j+1\le j\), candidate availability holds in every cell for its fixed \(k_j,d_j\), and
\(d_j(k_j+1)(C_{k_j}+2)\le\log(3L)\).
Existence needs no ineffective uniform lower bound as \(d\) varies: for each fixed \(k\) choose a sufficiently late block threshold at which all these conditions hold for every subsequent block, and increase those thresholds strictly. Early finitely many blocks may be left unrepaired. Then \(d_j=\operatorname{lcm}(1,\ldots,k_j+1)\) eventually contains any prescribed modulus as a divisor.

All classes together require at most
\(\ll\log(3L)(M_j+(L+1)g_I)\) changed coordinates per cell. A dyadic \((Y,2Y]\) contains \(O(Y^{1/5})\) cells and at most two guard cells; in those \(L\ll Y^{1/5}\). Therefore
\[
 \#\{n\le X:F(n)\ne F_0(n)\}\ll X^{1/5}\log^2(3X),\qquad
 \sum_{n\le X}|F(n)-F_0(n)|\ll X^{1/5}\log^3(3X). \tag{3}
\]
These estimates hold also for a prefix of its last dyad by positivity of the absolute bound. The original exceptional-position estimate persists. By (3) each Fourier test, including any unit-bounded twists, changes by at most the displayed \(L^1\) amount, negligible against the earlier root-scale bound. Even after summing the trivial per-class bound over \(q\le\sqrt X\), the additional error is \(O(X^{7/10}\log^3(3X))\), smaller than the earlier maximal AP bound.

## 4. Entire continuation, polar agreement, and scale limit

Fix any modulus \(q\), \(\chi\bmod q\), and vertical strip \(a\le\Re s\le b\). Given a fixed integer \(m\), every sufficiently late cell matches moments up to \(m\), in particular against \(\chi\) because \(q\mid d_j\). Taylor expand \(n^{-s}\) as a function of the positive real variable \(n\) about \(A\). Cancel the degree-\(m\) Taylor polynomial by (2). The real-variable integral remainder is bounded by
\[
 C_{a,b,m}(1+|\Im s|)^{m+1}Y^{-a}(h/Y)^{m+1}
 \ll_{a,b,m}(1+|\Im s|)^{m+1}Y^{-a-(m+1)/5}.
\]
Indeed its derivative is a rising factorial in \(s\) times \(n^{-s-m-1}\). Summing the absolute errors of these **complete cell sums** over a dyad costs at most this bound times \(\sum_{Y<n\le2Y} (|F(n)|+\vartheta_0(n))\ll Y\log(3Y)\). Choose \(m\) so \(1-a-(m+1)/5<-1\). The dyadic tail is then locally uniformly summable over \(Y\), with polynomial vertical growth on the strip; all early cell polynomials are finite. The resulting entire function agrees in the absolute-convergence half-plane with the usual discrepancy series. This is analytic continuation, not a claim that arbitrary individual summands tend to zero on the left. Multipliers fixed on residue classes work identically.

The polar-parts assertion follows from the genuine Dirichlet Euler-product identity in \(\Re s>1\) after adding back \(P_2\). Since \(F\) has the same holes as \(F_0\), every nonzero summand of \((W*W)(N_j)\) contains a proper prime power, of total log-weight \(O(\sqrt{N_j})\) to \(N_j\), while all other weights are \(O(\log N_j)\). Hence the claimed binary upper bound.

More concretely, against any fixed smooth compactly supported profile at a large positive center \(X\), of width \(X^\gamma\) with \(4/5<\gamma<1\), the difference \(\sum_n D(n)\chi(n)g((n-X)/X^\gamma)\) is \(O_{g,q,A,\gamma}(X^{-A})\) for every fixed \(A\), by the same Taylor cancellation on intersecting cells: the error factor becomes \((h/X^\gamma)^{m+1}\). This illustrates how smoothly averaged explicit formulas can agree extraordinarily closely while a single binary target fails. It gives no comparable estimate for the unsmoothed individual binary coefficient or for critical-width moving test families with uncontrolled derivatives.

**Limit of the obstruction.** A pole list and its residues do not by themselves determine an arithmetic coefficient sequence. Here the entire discrepancy has only strip-by-strip growth control; its type or bounds as the strip tends far left are not asserted. No standard functional equation, genuine degree-one local factors, or equality with the actual zeta-zero explicit formula is supplied. These distinctions matter for proofs that use more than local singularity data.


## 5. Optional integration: same complete divisor, nonstandard Euler factors, infinite order

The preceding assertions concern the logarithmic derivative. They can be sharpened without confusing this model with a standard \(L\)-function. Set
\[
   c_p=F(p)/\log p-1\in[-1,1],\qquad B_\chi(s)=\sum_p c_p\chi(p)p^{-s}\quad(\Re s>1).
\]
Then \(B_\chi'=-H_\chi\). Since the latter extends to an entire function and the plane is simply connected, \(B_\chi\) has an entire continuation: take the unique primitive of \(-H_\chi\) that gives the original value at 2. Consequently
\[
 L_\chi^*(s)=L(s,\chi)e^{B_\chi(s)}
\]
has exactly the same complex zeros and poles as \(L(s,\chi)\), with multiplicities. Its negative logarithmic derivative is precisely the continuation for \(W\). Its absolutely convergent product in \(\Re s>1\) is
\[
 L_\chi^*(s)=\prod_p\frac{\exp(c_p\chi(p)p^{-s})}{1-\chi(p)p^{-s}}.
\]
These are **nonstandard local factors**, not the genuine rational degree-one factors of the Dirichlet \(L\)-function. For the trivial twist \(q=1\), even their Dirichlet coefficients are nonnegative and multiplicative on coprime arguments: with \(z=p^{-s}\) the coefficient of \(z^\nu\) is \(\sum_{r=0}^\nu c_p^r/r!\). For \(c_p\ge0\) this is immediate; for \(c_p=-a\) with \(0\le a\le1\), group pairs of consecutive terms starting with \(1-a\), each pair nonnegative. Every local coefficient is at most \(e\). Thus the global coefficient \(a(n)\le e^{\omega(n)}\ll_\epsilon n^\epsilon\); the last inequality follows by splitting prime divisors at \(e^{1/\epsilon}\). In particular the prime coefficient \(a(p)=F(p)/\log p\) vanishes exactly at the removed primes. This \(a(n)\) is not claimed to be completely multiplicative.

Why this does not give a rival standard zeta function: for any twist on which at least one alteration is visible, \(B_\chi(s)\not\equiv0\) by uniqueness of absolutely convergent Dirichlet series, and \(B_\chi(\sigma)\to0\) as real \(\sigma\to+\infty\). It is therefore not a polynomial. Hadamard factorization implies any zero-free **finite-order** entire function is the exponential of a polynomial. If \(e^{B_\chi}\) were of finite order, \(B_\chi\) itself would differ from a polynomial only by a constant in \(2\pi i\mathbb Z\), a contradiction. So the quotient \(L_\chi^*/L(s,\chi)\) has infinite global order. In particular \(L_\chi^*\) cannot also be a finite-order meromorphic function, since a quotient of finite-order meromorphic functions is finite-order. For the trivial twist nontrivial alteration is certain: the construction removes all support representations of \(32=3+29\). This corollary gives no standard functional equation, finite-degree local factors, or Selberg-class membership. It illustrates precisely how complete coincident zero/pole data may coexist with a failure of a binary additive property when finite-order normalization and the exact local structure have not been imposed.
