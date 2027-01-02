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



5. Signed high-band estimate with an actual common factor (separate result). Assume b,c range comparable dyadic intervals B,C asymp B, all positive and pairwise coprime with a, and n a positive integer <=H at the HB box. Define T_a(n)=sum_{b,c} e_q(n(inv(a;q)+inv(s;q))) on these original supports with no gcd(a,s) restriction. Then
    |T_a(n)| << X^epsilon B^(3/2) sqrt(a/(a,n)).                     (5)
Proof. Put d=(a,n), a'=a/d, n'=n/d. With s=b+c fixed, original b runs in the interval I_s=[B,2B) intersected with s-[C,2C), of length O(B) bounded by O(s), and (b,s)=1. The true phase becomes
   e_s(n inv(b²;s)) e_(a')(-n' inv(b(s-b);a')) e( n (1/a+1/s)/(b(s-b)) ).
For a'=1 the middle factor is one. The last factor has uniformly bounded size and total variation O(n(1/A+1/B)/B²) on I_s by differentiating 1/[b(s-b)]; it is O(1) in these boxes. It may therefore be removed by Abel summation with partial interval bounds. Keep coprimality with a' by putting f_s(x)=1_((x(s-x),a')=1) e_(a')(-n' inv(x(s-x);a')) (zero at nonunits). This is periodic modulo a', bounded in magnitude by one, and its normalized additive Fourier coefficients have sum of absolute values at most sqrt(a') by Parseval and Cauchy. This holds regardless of common factors of a' and s; no CRT between them is used.
For the remaining primes of a not in a', discard those dividing s: (b,s)=1 ensures neither b nor c=s-b is divisible by such a prime. Let m0 be the product of the remaining distinct primes p|a with p not dividing a's. Here 'not dividing a's' denotes p dividing neither a' nor s. Expand 1_((bc,m0)=1) by Mobius separately on b and c. Each nonempty choice of d1|m0 dividing b and d2|m0 dividing c gives one arithmetic progression b=b0+m j, m=lcm(d1,d2) coprime to s. (If d1,d2 share a prime they cannot both divide b,c because s is coprime to m0.) There are at most tau(m0)^2=X^epsilon choices per a,s. This handles all original unit masks.
For each normalized additive Fourier character of f_s the remaining sum on that progression is
   sum_{j in I} 1_((b0+m j,s)=1) e_s(n inv((b0+m j)^2;s)) e(alpha j),
up to an irrelevant unit factor, with arbitrary real alpha. The interval length is <=O(s), and may be truncated arbitrarily for Abel summation. Complete its periodic part modulo s. Because (m,s)=1, every complete additive Fourier coefficient has magnitude |K_s(n,h)|/s for some h mod s, where K_s(n,h)=sum_{x mod s units} e_s(n inv(x²;s)+h x). Uniformly in the real alpha, the sum over h of the absolute geometric interval kernels is O(s log(2s)); this follows by grouping shifted frequencies alpha+h/s by their distance to the nearest integer (at most O(1) per annulus of width 1/s). Thus the progression costs O(log(2s) max_h |K_s(n,h)|). Use the already established uniform inverse-square complete bound in PR13 Track B Thm 2.2(1), max_h |K_s(n,h)| << X^epsilon sqrt(s (n,s)). Only its complete-sum bound is used, not the later conjectural nonzero-mode asymptotics. Multiplying by sqrt(a') and summing s asymp B gives (5) because
   sum_{s asymp B} (n,s)^(1/2) << sum_{e|n;e<=C B} sqrt(e)(B/e+1) << X^epsilon B.
This proves an estimate for the signed sum, not an upper bound by the count of individual absolute terms.
For all G>=1 the contribution of pairs (a,n) with (a,n)>=G to the high sum in (3) is therefore (also bounding the complex modulus here)
    << X^epsilon B^(3/2) A^(3/2) H/G^(3/2).                        (6)
Indeed c_H(n)<<log H. Group by exact d and bound possible a,n by O(A/d) and O(H/d) for d<=min(2A,H), with sqrt(a/d)<<sqrt(A/d); sum d^(-5/2) for d>=G. At HB the numerator exponent is (36+24+16)/160=76/160. Taking G=X^(7/240), i.e. 14/3 in /160 units, saves exactly 7/160, meeting the target 69/160. This is valid on the unrestricted a,s gcd branch and before any arbitrary joint b,c-dependent model masks: additional unrelated masks need their own smoothness, not covered. In the actual signed equivalence it suffices to estimate n>J with (a,n)<G, still an open unbounded family. The proof uses the known complete character estimate through one explicit finite Fourier norm, and should not be claimed as a new estimate for the generic coprime case.

6. Selected additive sub-spectrum, including genuinely coprime (a,n). In the precise Fourier expansion of f_s in §5, a harmonic h mod a' has reduced additive denominator e=a'/gcd(a',h), with e=1 at h=0. If keeping only e<=E, the available mode count is at most sum_{j|a',j<=E} phi(j) <<X^epsilon min(E,a'); by Parseval the restricted normalized coefficient L1 is <<X^epsilon sqrt(min(a',E)). This remains true if a deterministic selection of fewer of those modes depends on s,a,n, but not if an arbitrary new b-dependent mask is inserted. The remaining Mobius progressions and real linear completion from §5 are unchanged. With d=(a,n) in [G,2G), there are <<AH/G such pairs, so the selected high-frequency signed contribution is bounded by
    X^epsilon H A B^(3/2) G^(-1) sqrt(min(A/G,E)).
Thus the endpoint is valid whenever E<=X^(1/80) G², even if G=1 (where E reaches A^(1/8)), and for all e if G>=X^(7/240). This labels terms after one specified Fourier expansion; e is not a property of the original physical tuple. One may jointly retain this and §5 by dyadic decomposition without loss beyond X^epsilon. The unrestricted generic e near a' at small G is unresolved.

Review record: independent reviewer passed §§1–4 (whole positive stack equivalent to a one-sided real-part bound, not individual low n estimates) and separately §5 (including all unit masks, prime-power input, total variation and threshold). §6 is a further Parseval counting corollary, not a claim of absence of overlap in the literature.


# 7. Wave 54: dilating the true reciprocal center removes common a,n factors in the actual high-band sum

January 2, 2027. Use the HB box A=X^(16/160), B,C asymp X^(24/160), Q=BC asymp X^(48/160), H asymp X^(16/160), and positive pairwise coprime a,b,c, q=bc, s=b+c. For the exact one-sided Fejér reduction let c_H(n)=(1-v_J(n))sum_{k<=H, k dyadic}(1-n/k)_+, n positive, J=floor(X^(3/32)), as in the separate high-frequency equivalence. This note is a direct consequence of uniform row shifts in the Codex25 determinant moment. It applies to this actual n weight and more generally to coefficients with bounded/subpower total variation; the earlier completion result for arbitrary bounded n weights is distinct.

Proposition. The COMPLEX modulus of the portion of sum_{n>=1} c_H(n) sum_{a,b,c} e_q(n(inv(a;q)+inv(s;q))) with (a,n)>=G is bounded, for G>=1, by
   X^epsilon [QH + A² Q^(2/3) H^(1/3) G^(-4/3)
                  + A Q H^(1/3) G^(-1/3)].                     (1)
At G=X^(1/160)=A^(1/16), every term meets the target X^(69/160+epsilon). This is a selector on actual a,n, with no restrictions on s, gcd(a,s), or additive subfrequencies. It does not solve the low-gcd portion.

Uniform row-shift input. For each row (b,c) fix an arbitrary integer center z_row mod q, including one dependent on a fixed outer parameter, but NOT varying with a within that row. Codex 25's D=1 estimate at any 1<=A0<=B<=C, 1<=H0<=Q implies
 sum_{b,c} sum_{a0~A0, (a0,q)=1} min(H0,||[inv(a0;q)+z_row]/q||^-1)
    << X^epsilon [Q H0+(A0²+A0 Q^(1/3)) Q^(2/3) H0^(1/3)].   (2)
Indeed all the center terms cancel in the within-row pair differences of any three genuine hits in a centered window; the congruences q t_ij=a_i a_j (m_j-m_i)+a_i-a_j, nonvanishing of t_ij, their bound T<<A0² R/Q, the syzygy and divisor/period count are identical to Codex25 §2. The number of rows is O(Q) and no gcd filter is needed (or the exact gcd(a0,s) groups can be kept with subpower group cost); the same relaxed third moment bounds the genuine triples. Lifting actual residues to a common interval width O(R) is legitimate in a symmetric window even if its center corresponds to a wrap modulo q. The positive far tail is then summed exactly as in §3 of Codex25. If A0 is bounded, the O(QH0) term covers changes in the dyadic lower endpoint by constants. Masks on b,c only may be removed after passing to this positive majorant.

Proof of (1). The arithmetic Mobius transform of 1_{k>=G} is
 w_m=sum_{ell|m, ell>=G} mu(m/ell);
then w_m=0 for m<G, |w_m|<=tau(m), and 1_{(a,n)>=G}=sum_{m|(a,n)} w_m exactly. Fix m<=min(H,2A) in this expansion. Put a=m a0, n=m n0. Since (a,q)=1, m and a0 are units modulo q and
  e_q(m n0 (inv(m a0;q)+inv(s;q)))
     = e_q(n0(inv(a0;q)+m inv(s;q))).
No term or correction was removed from the true high-band phase. Marking (q,m)=1 is only a row restriction. The function v_J is the even piecewise-linear de la Vallée Poussin multiplier; on the positive axis 1-v_J lies in [0,1] and increases monotonically. Each (1-n/k)_+ is nonincreasing of variation at most one. Their sum has sup and total variation O(log H), hence so does c_H by the product rule for bounded variation. The subsequence n0 -> c_H(m n0) has no greater total variation. Ordinary summation by parts bounds the n0-sum at each fixed row and a0 by
    O(log H) min(H/m, ||[inv(a0;q)+m inv(s;q)]/q||^-1).
Thus (2) applies with the genuine (a0-independent) center m inv(s;q), A0=A/m, H0=H/m. For A/m in [1/2,1) the a0-sum contains O(1) integers, handled by QH/m. All supports in n0 have length <=H/m; any additional cutoffs with bounded total variation are equally valid. Summing the resulting bound over m with |w_m|<=X^epsilon gives respectively the sums of m^-1 (log H), m^-7/3 and m^-4/3. Those last two tails are O(G^-4/3) and O(G^-1/3). This proves (1).

At HB both undamped power coefficients in (1) have exponent (69+1/3)/160=13/30. The weaker of the gains at G=X^(1/160) is X^(-1/480), exactly enough; QH has exponent 64/160. Equality is an epsilon-scale budget, not strict saving. Compared with the unrestricted bounded-coefficient signed-completion cutoff X^(7/240), this is strictly stronger for this particular bounded-variation frequency bank, while making no improvement for arbitrary oscillatory choices. The same elementary transformation at G=1 returns the known geometric benchmark bound rather than closing its 1/480 gap.

Independent internal review passed the exact Mobius transform, common-factor character identity, variation bound for the subsequence, row-center uniformity in Codex 25, all exponents and both directions of the benchmark scope. The result concerns only the stated high-frequency weight (or other suitably bounded-variation choices), not arbitrary oscillatory n weights, and no global C3 conclusion follows.


Independent mathematical cross-check and root review: PASS for both actual common-factor signed completion and exact harmonic-subsector selector, and for the stronger actual BV Fejér-weight dilation. Keep their coefficient classes distinct. The remaining low-gcd high band is open.
