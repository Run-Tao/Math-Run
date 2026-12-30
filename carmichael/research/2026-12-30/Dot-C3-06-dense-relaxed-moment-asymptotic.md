# Dot-C3-06 — Dense relaxed-box asymptotic and obstruction to the global exponent family

2026-12-30, Round 2. Proof developed by Dot's independent empirical/analytic subagent, independently checked here. This is an asymptotic for the **relaxed** reciprocal congruence count, NOT for actual 3-Carmichael numbers.

## Result

Let A,B→∞, A=o(B), B=o(A²), Q=B², and M/Q→λ with 0<λ<1. Use the intervals I=[A,2A), J=[B,2B), and for integers b<c in J with gcd(b,c)=1 put q=bc, s=b+c. Define X_bc as the number of a∈I with gcd(a,q)=1 for which an m∈[M,2M) satisfies

\[
m\equiv-\overline a_q-\overline s_q\pmod q.
\]

The interval length is M<q for sufficiently large boxes, so m is unique. Set S3* = Σ_{b<c,(b,c)=1} (X_bc)_3, with (u)_3=u(u−1)(u−2). Then

\[
\boxed{\frac{S_3^*}{QA^3}\longrightarrow
\lambda^3\frac9{128}\prod_p
\left[(1-1/p)^2+\frac2p(1-1/p)^4\right].}
\]

The Euler product is strictly positive.

## Proof

Write U_q=# {a∈I:gcd(a,q)=1}. For fixed nonzero integer h define
\[
F_h(b,c)=\sum_{\substack{a\in I\\(a,bc)=1}}e_a(h\overline{bc}_a).
\]
Reciprocity says −bar(a)/q ≡ bar(q)/a−1/(aq) mod 1, so the exact h-th Fourier sum of the reciprocal points differs from F_h by O(|h|/Q), uniformly.

We prove
\[
\sum_{b,c\in J}|F_h(b,c)|^2\ll_h QA+QB+A^3\sqrt Q=o(QA^2).
\]
The diagonal costs QA. For unequal a,r put d=gcd(a,r), l=ar/d, u=h(r−a)/d and g=gcd(u,l). The CRT gives the bilinear sum of e_l(u bar(b)_l bar(c)_l) over b,c∈J coprime to l. Because ((r−a)/d,ar/d²)=1, g≤|h|d. If l≥B, the inverse residues of b are distinct. Cauchy–Schwarz extending them to all residues modulo l and orthogonality give
\[
|{\textstyle\sum}_{b,c}e_l(u\bar b\bar c)|^2
\le B l\#\{c,c'\in J:(cc',l)=1,\ c\equiv c'\pmod{l/g}\}
\ll B^2(l+Bg)\ll_h Q A^2.
\]
Indeed l≤4A² and l≥B implies d≤4A²/B. In the other case l<B, d>A²/B; there are O(B) ordered pairs by Σ_{d>A²/B}(2A/d)²=O(B), each contributing at most Q. Thus normalization by QA² gives O_h(A^{-1}+B/A²+A/B)=o(1).

The Erdős–Turán interval discrepancy inequality, with H first fixed, Cauchy–Schwarz and the above L² estimate, then H→∞, show that the mean absolute discrepancy divided by A tends to zero, uniformly in the choice of circular arc (the distribution has variable mass U_q≤A). The arc defining X_bc is shifted by the actual reciprocal of s and has length M/q. Consequently
\[
\sum_{b<c,(b,c)=1}|X_{bc}-(M/q)U_q|=o(QA).
\]
Endpoint conventions cause at most O(1) per pair: the reciprocal points are distinct since a<q. Since both terms are O(A), replacing the factorial cube by the cube of (M/q)U_q has error o(QA³).

Möbius inversion gives U_q=A φ(q)/q+O(τ(q)); the error is uniformly A^{o(1)} as q=O(A⁴). Put w(b,c)=1_{(b,c)=1}(φ(bc)/(bc))³. Then
\[
S_3^*/(QA^3)= \lambda^3 Q^{-1}\sum_{b<c} (B^2/bc)^3w(b,c)+o(1).
\]
Truncate the Euler factors of w at primes ≤P. Factors lie in [0,1], and the absolute truncation error is at most
\[
\sum_{p>P,p\mid b,p\mid c}1+3\sum_{p>P,p\mid bc}1/p.
\]
A multiple of p≤2B has proportion at most 1/p+1/B≤3/p in J. Hence the mean error over the full square is O(Σ_{m>P}m^{-2})=O(1/P). The geometric weight is at most 1. For fixed P the Chinese remainder theorem and a Riemann sum give the factor
\[
\int_{1<u<v<2}(uv)^{-3}\,du\,dv=9/128,
\]
times the finite product of local expectations: p divides neither with probability (1−1/p)²; exactly one with probability 2(1−1/p)/p and weight (1−1/p)³; both gives zero. Let P→∞. The full product converges positively because its local factors are positive and 1+O(p^{-2}). QED.

## Consequences for C3-05

Take the dyadic scale A=2^{4j}, B=C=2^{5j}=A^{5/4}, Q=B²=A^{5/2}, M=Q/2. R=A³/Q=A^{1/2}, and the ambient cutoff X may be chosen as a constant times AQM³≈A^{11}, covering all box products (even the factors am+1 etc.). The theorem yields S3* asymptotic to a positive constant times QA³, equivalently M²R. Thus for every k>2,
\[
\frac{S_3^*}{M^2R^{2/k}}\asymp R^{1-2/k}
=X^{(1-2/k)/22+o(1)}.
\]
Choosing ε<(1−2/k)/22 disproves a global uniform relaxed H_k from C3-05. This is a rigorous counterexample *to the proposed sufficient estimate*, not to the exponent family itself. H_2 is not contradicted, and indeed would be optimal up to subpolynomial factor on these dense relaxed boxes. These boxes are not the true extremal 8/23 boxes; dense actual-Carmichael counts are controlled by other bounds. A localized H_k on near-balanced critical boxes (M/Q≈1/A) or H_k for the FULL Korselt count is not ruled out.

The prime-restricted L² variant with pairwise distinct primes a,r∈[A,2A) is uniform for 1≤|h|<A, since gcd(h(r−a),ar)=1; average relative discrepancy is O(A^{-1}+(A^{-1/2}√log A+(A/B)^{1/2})log A. At balanced e_k boxes B=A^{1+2/(k+4)}, M/Q=A^{-1}; the same estimate is far too coarse for arcs of this length. No sparse asymptotic is implied.

## Exact finite diagnostics (independent integer enumeration)

The table reports relaxed (bc divisibility) and full-**integer** Korselt (abc divisibility) factorial third moment, without testing primality; these are NOT actual Carmichael counts.

| A | B | S3 relaxed | S3 full-integer |
|---:|---:|---:|---:|
|16|32|2424|0|
|32|64|100236|0|
|64|128|3616392|0|
|128|512|482548590|102|
|256|1024|16121285310|426|

At A=256,B=1024 the exact relaxed count is 9,285,490 and full-integer count is 25,179. The normalized relaxed moment 0.000916389 is close to the limit for λ=1/2 (approximately 0.0009285963 with product truncated at p≤10⁶; not an interval-certified evaluation). The companion script gives exact reproduction, not asymptotic proof.

Status: **proved relaxed dense asymptotic; disproved uniform relaxed H_k for k>2.** No new unconditional global exponent claimed.
