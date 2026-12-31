# Mixed Gram near-diagonal band and uniform offdiagonal entry bound

Internal analytic research, December 31, 2026. These are rigorous restricted operator estimates for the mixed smooth-root Gram matrix. They do not bound its full far cross-squareclass operator norm.

Use the setup and signed stationary kernel of the independently audited mixed Gram note: N,A of polynomial height in X, c√N≤A≤C N with fixed positive constants (the hard balanced scales have A=T³,N=T⁴), H=A√N. A fixed smooth high-interval majorant w(ω/H) is supported in a compact positive interval, and S_0 is the ordinary smooth root sum with a compact positive dyadic weight and fixed seminorms. Define
    M_{n,n'}=∫ w(ω/H)|S_0(ω)|² e(ω(√n−√n')) dω
for n,n'≈N.

The audited B-process of S_0 gives leading prefactor √(N/A), a uniform pointwise error O(H^(−1/2)N^(−1/4)), and leading supremum O(√(NA)). Therefore the error in squared |S_0| is O(1), making its per-entry Gram error O(H). In the leading expression, h=0 (equal dual m,m') contributes diagonal O(HN) and off-diagonal ≪_D HN(1+A|n−n'|)^(-D) by smooth integration by parts. For h≠0, quadratic stationary phase gives uniform per-entry total error O(H N^(-1/2)), as shown in the prior note: each (m,h) error H(N|h|)^(-3/2) is summed over O(A) choices of m and h and multiplied by N/A. No-saddle leading contributions are zero by smooth extension outside support. These errors satisfy all band or sparse-support Schur bounds below.

For n≠n' write D=|n−n'|≥1, c_*= (√n−√n')²≈D²/N. Nonzero stationary contributions have |h|≈A D/N=:H_0 because the stationary time is −2m(m+h)(√n−√n')/h≈H. In particular they are absent if H_0 is smaller than an absolute positive constant. The remaining signed kernel is
    M_stat(n,n')=N Σ_{|h|≈H_0}|h|^(-1/2)
                   Σ_{m≈A} B_{n,n',h}(m/A)
                      e(−(c_*/h)m²−c_* m),
with uniformly bounded smooth amplitude seminorms, identically zero outside the saddle support. We use the formula exactly, taking absolute values only for the stated partial estimates.

## 1. Near-diagonal band via second derivative test

Since |h|≈A D/N, the quadratic second derivative in m has magnitude ≍D/A. The elementary van der Corput second derivative test, followed by smooth partial summation, gives
    |Σ_m B(m/A)e(−c_*m²/h−c_*m)|
       ≪ A √(D/A)+√(A/D) ≪ √(A D),
uniformly for D≥1 (the trivial bound may also be used when the estimate is larger). The support length is O(A) and the second derivative constant in m, so the test has no hidden derivative variation or arithmetic parameter.

The weighted h sum over the saddle band is O(√H_0). Hence
    |M_stat(n,n')| ≪ N √(A D/N)√(A D)=A √N D.
For the band matrix retaining entries |n−n'|≤D_0, with 1≤D_0≤√N, the absolute row sum of the off-diagonal stationary part is
    ≪ A √N Σ_{D≤D_0}D ≪ A √N D_0² ≪ A N^(3/2)=HN.
The diagonal and all error row sums are bounded by HN as above (even a uniform O(H) per entry costs only O(H√N) in this band). Hermitian Schur's test proves
    ||M restricted to |n−n'|≤√N||_op ≪ HN X^ε.
No squarefree condition is imposed on either n or n'. In the hard relation A≥c√N the whole band has second derivative ≲1, although the displayed estimate also remains valid with the trivial bound in larger derivative cases. This is a true cross-squareclass near-diagonal sector, not the far operator estimate.

## 2. Uniform off-diagonal bound by divisor-counted rational approximants

There is also a uniform pointwise entry bound for arbitrary n≠n':
    |M_{n,n'}|≪_ε X^ε N A.
Here is the proof for the stationary part, which is the only new issue.

For every h in the nonempty saddle band take reduced Dirichlet approximation a_h/q_h to α_h=c_*/h, with 1≤q_h≤O(A) (use floor A and harmless constants), and
    |α_h−a_h/q_h|≪1/(q_h A).
Multiplying by q_h h gives
    |q_h c_*−a_h h|≪|h|/A≪1.
Thus for each fixed q the nonzero integer a_h h belongs to O(1) integers near q c_*. All such integers have polynomial height, regardless of whether c_* is rational or quadratic irrational. Each has divisor-many possible signed h, so each denominator q occurs O_ε(X^ε) times. If a_h h=0, then h≠0 and reduced approximation implies a_h=0,q_h=1; the approximation and saddle range give c_*/|h|≲1/A and hence D=O(1). These exceptional bounded D have H_0=O(1) because A≪N, only O(1) h values, so the trivial m bound A proves the desired entry estimate. They may be discarded from the multiplicity count.

For completeness the required elementary incomplete quadratic estimate follows by one differencing. For a sum over an integer interval of length ≤C A with phase α m²+β m, its square is bounded by
    O(A+Σ_{1≤r≲A}min(A, ||2α r||^(-1))).
If |α−a/q|≪1/(qA) and q≤O(A), the reduced rational 2a/q has denominator q' between q/2 and q. Partition r into blocks of length q'. In each block the values of 2α r modulo one lie within O(1/q') of a translated equally spaced rational grid, because the perturbation across a block is O(1/A)=O(1/q'). Thus the number in any arc of length u is O(1+q'u). Dyadic or harmonic summation gives O(A+q' log(2q')) for the displayed min-sum per block. There are O(1+A/q') blocks. Taking square roots yields
    |quadratic sum|≪_ε X^ε A(q^(-1/2)+A^(-1/2)).
The same bound holds with uniformly smooth B(m/A) by partial summation over subintervals; the real linear coefficient β is irrelevant after differencing. This self-contained estimate includes q=1 and uses only fixed comparison constants.

Now for the O(H_0) h values in the saddle band, the divisor-many multiplicity per q gives
    Σ_h q_h^(-1/2)≪_ε X^ε √H_0,
by arranging occupied denominators in increasing order (or summing the first O(H_0) reciprocal square roots with bounded multiplicity). Since H_0≲A,
    Σ_h |quadratic sum_h|≪_ε X^ε A[√H_0+H_0/√A]≪X^ε A√H_0.
Divide by √H_0 for the h weights and multiply by N to obtain |M_stat(n,n')|≪X^ε NA.

The previously listed off-diagonal errors fit the same entry bound: O(H)≤NA, O(H N^(-1/2))≤NA, and the h=0 rapidly decaying term is ≤NA since A≥c√N and n≠n'. This proves the uniform full entry bound.

In particular for any prescribed coefficient support containing O(√N) indices (not necessarily contiguous or one squareclass), the full Gram submatrix has norm ≪HN X^ε by absolute row sum. The same applies to the rectangular interaction between two supports each of size O(√N). This subsumes the size aspect of the previous same-squareclass block estimate, using different arithmetic; it improves individual cross-squareclass entries but does not sum the full N-index far band. Absolute Schur on all off-diagonal entries still loses √N. Hence genuine signed matrix cancellation across many such supports remains indispensable.


Independent mathematical audit: FULL PASS on the near-band van der Corput estimate, rational-approximation multiplicity, quadratic differencing bound, and sparse Schur transfer. External human peer review pending.
