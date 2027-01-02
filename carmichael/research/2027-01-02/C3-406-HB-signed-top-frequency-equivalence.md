# C3-406 — The HB Wave-54 majorant is equivalent to one signed high-frequency sum

January 2, 2027. This reorganizes the already-established Codex 25 bound and the true reciprocal character, not the conjectured C3 endpoint. Unlike a physical-window statement it gives a single linear signed target with explicit weights. It does not estimate that target on its remaining support.

Fix the Heath–Brown benchmark A=X^(16/160), B,C asymp X^(24/160), Q=BC asymp X^(48/160), H asymp X^(16/160); harmless constants can be absorbed throughout. Use the same positive dyadic pairwise-coprime triples as Codex 25. Put q=bc, s=b+c, u=inv(a;q)+inv(s;q) mod q. Write T(n)=sum over these triples e(nu/q). This is the true two-inverse character, including the actual center even at nonzero n. We concern the stated positive majorant Sigma=sum min(H,||u/q||^-1), using H at zero. No general transfer of arbitrary additional n-dependent coefficients is asserted.

1. Exact-scale positive Fejér stack. Define F_k(x)=(1/k)|sum_{0<=j<k}e(jx)|², of mean one, Fourier coefficients (1-|n|/k)_+ and nonnegative. Use the positive integers k=1,2,4,...,2^floor(log2 H); write K_H for this set. Uniformly in x, including zero,
   sum_{k in K_H} F_k(x) asymp min(H,||x||^-1).
For the upper estimate sum F_k(x)<<min(k,1/(k||x||²)) as two geometric series split at k~1/||x||. For the lower, take a dyadic k comparable to min(H,1/||x||) sufficiently small so k||x||<=1/2, then F_k(x)>=4k/pi². When min(H,1/||x||) is bounded use F_1=1. Constants are absolute. The possible factor two between H and the largest dyadic k does not change comparability.

2. Consequence of the actual Codex 25 centered count. Put N(W)=# triples with |centered u|<=W. Their estimate at this HB box is N(W)<<X^epsilon [Q+Q^(2/3) W^(2/3)] for all 1<=W<<Q; here A²=Q^(2/3)=A Q^(1/3) up to constants. For W~Q or larger the trivial total A Q suffices on the same RHS. For any true arc distance ||u/q||<=c 2^l/J use W=O(2^l Q/J), which majorizes every actual q~Q. Therefore for every 1<=J<=H,
   sum_{a,b,c} J (1+J||u/q||)^(-2)
           << X^epsilon [Q J+Q^(4/3)J^(1/3)] .               (1)
Indeed split into 2^l-shells and sum J 2^(-2l) times N(O(2^l Q/J)). Both geometric series converge; using a formally larger radius after it covers the circle is harmless.

3. Exact smooth frequency cutoff. Set J=floor(X^(15/160))=floor(X^(3/32)), or a fixed comparable integer. On the circle with normalized Lebesgue convolution let V_J=2F_(2J)-F_J; its even real multiplier v_J(n)=2(1-|n|/(2J))_+-(1-|n|/J)_+ equals 1 at |n|<=J, lies between 0 and 1, and vanishes at |n|>=2J. If k<=J, V_J*F_k=F_k and its total over triples is at most (1) applied with k<=J. For k>J we have
   |V_J*F_k(x)| << J(1+J||x||)^(-2).
Proof: for l=J,2J, the convolution F_l*F_k has sup O(J), by nonnegativity, unit mass and sup F_l=O(J). If ||x||>1/J, in the convolution variable y at least one of ||x-y|| or ||y|| is >=||x||/2. The corresponding Fejér factor is O(1/(J||x||²)) since both l,k>=J; integrate the other factor by its unit mass. This proves the majorant. Thus (1), summed over logarithmically many k, yields
    sum_{k in K_H} sum_{a,b,c} |V_J*F_k(u/q)|
       << X^epsilon [QJ+Q^(4/3)J^(1/3)]
       << X^(69/160+epsilon).                               (2)
The exponents of the two terms are 63/160 and 69/160, respectively. No estimates conditional on randomness or arbitrary moving complex coefficients were used.

4. One signed target, with both directions. Define
    c_H(n)=(1-v_J(n)) sum_{k in K_H} (1-n/k)_+,     n>=1.
This coefficient is real and nonnegative, at most O(log H), and is exactly zero unless J<n<max K_H. Expanding the trigonometric polynomials exactly and pairing opposite signs gives
    sum_{a,b,c} sum_{k in K_H} F_k(u/q)
      = sum_{a,b,c} sum_{k in K_H} (V_J*F_k)(u/q)
        + 2 Re sum_{J<n<=H} c_H(n) T(n).                   (3)
Consequently Sigma<<X^(69/160+epsilon) is equivalent, up to constants and arbitrary epsilon, to the ONE-SIDED estimate
    2 Re sum_{J<n<=H} c_H(n) T(n) << X^(69/160+epsilon).    (4)
In fact the negative part of the rightmost term in (3) is already <<X^(69/160+epsilon) by positivity of the left side and (2), so (4) can equivalently bound the absolute value of the real part. It cannot be strengthened on this basis to the modulus of the complex sum, to an absolute-value sum over n, to individual n, or to other weights. The implication in each direction follows from the two-sided Fejér-stack comparability and (2). No physical cutoff on |u| or restriction to just the saturated part is used: unsaturated tails are present throughout. The exact arithmetic spelling is e_q(n u)=e_q(n inv(a;q)) e_q(n inv(s;q)), where the second factor equals e_b(n inv(c²;b))e_c(n inv(b²;c)). The harmless reciprocity correction in the original primal phase is not absorbed into the definition of T(n): this equivalence is for the geometric majorant stated here.

Interpretation: the weighted positive problem at HB can be tested by a single signed band beginning at X^(3/32)=A^(15/16) and ending at H~A. The saving needed for this band is not supplied. The earlier PR13 Fejér-anchored S3 theorem studies a distinct, stronger-looking individual/nonzero low-n triple-correlation route and is not being declared proved. The exact-scale Fejér stack follows from elementary harmonic analysis; the arithmetic input in (2) is the existing PR11 Codex25 bound. No claim of priority or new global exponent is made.


Independent mathematical cross-check and root review: PASS for both directions of this equivalence relative to Codex25. Checked centered counts through unsaturated tails, positive dyadic Fejér stack, exact smooth lowpass, convolution majorant, exponent arithmetic, real-part sign and true CRT character. This is a reduction of the HB positive majorant to the remaining explicitly weighted signed high-frequency sum, not a bound for that sum and not the general C3 conjecture. Internal AI review only.
