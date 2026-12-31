Independent AI cross-audit: passed on exact direct m-only count, center average and conditional covariance transfer, including the ordered factor multiplicities and reciprocity signs. The actual center covariance remains OPEN; no independent uniform-random center premise is assumed.

# Direct m-only pair moment: the uniform-center contribution and actual covariance

This is an unconditional mean calculation and an exact reduction of the remaining positive pair target. It proves no replacement of the actual center by a random or uniformly distributed one.

## 1. Direct inverse count, without witness enlargement

In the m-only relaxation let \(a\sim A,\ b\sim B,\ c\sim C\), with \(B\asymp C\), positive integers in fixed dyadic intervals, pairwise coprime. Let \(m\) lie in one fixed integer interval \(I_M\) of length \(O(M)\), contained in a positive dyadic range of scale \(M\). Put
\[
 q=bc\asymp Q=BC,\qquad s=b+c,\qquad p=am+1.
\]
Assume the hard ranges \(A\ll Q,\ M\ll Q,\ J=AM/Q\ge1\); all heights are polynomial in \(X\). The relaxed equation is \(q\mid ps+a\). Because \((a,q)=(s,q)=1\), this is precisely
\[
 m+\bar a\equiv-\bar s\pmod q .
\]
For each \(q\) and residue \(u\bmod q\) define
\[
 N_q(u)=\sum_{\substack{a\sim A\\(a,q)=1}}\ \sum_{m\in I_M}
         {\bf1}_{m+\bar a\equiv u\pmod q}.
\]
Since \(M\ll Q\), for sufficiently large hard scales each \(a\) contributes at most one \(m\). Even without this last observation, the identities below hold. The relaxed count is exactly
\[
 N_{\rm rel}=\sum_{\substack{b\sim B,\ c\sim C\\(b,c)=1}}N_{bc}(-\overline{b+c}).
 \tag{1}
\]
We retain ordered pairs \(b,c\) throughout, so an integer \(q\) has at most \(\tau(q)\) multiplicity in this sum. Adding the other Korselt conditions would only decrease (1).

The following *sampled positive second moment* suffices:
\[
 \boxed{\ M_{\rm act}=\sum_{\substack{b\sim B,\ c\sim C\\(b,c)=1}}
         N_{bc}(-\overline{b+c})^2
          \ll_\varepsilon X^\varepsilon Q J^2.\ } \tag{2}
\]
Indeed Cauchy and the \(O(Q)\) number of pairs give \(N_{\rm rel}\ll X^\varepsilon QJ=X^\varepsilon AM\). On the hard adjacent endpoint ray \(A=T^{3-\delta}, B\asymp C=T^3,M=T^{4+\delta/3}\), this is \(T^{7-2\delta/3+\varepsilon}\), with the usual small-\(\varepsilon\) convention giving a strict fixed-\(\delta\) saving. At balance its scale is \(T^7\). This is a direct sampled pair criterion, independent of (and weaker in sampling requirements than) an all-center finite-interval fourth-moment theorem.

## 2. The uniform-center contribution is unconditionally of the desired size

Define
\[
 M_{\rm ave}=\sum_{\substack{b\sim B,\ c\sim C\\(b,c)=1}}\frac1{bc}
                        \sum_{u\bmod bc}N_{bc}(u)^2 .
\]
Then
\[
 \boxed{\ M_{\rm ave}\ll_\varepsilon
 X^\varepsilon\left(AM+\frac{A^2M^2}{Q}\right)
 \ll_\varepsilon X^\varepsilon Q J^2.\ } \tag{3}
\]

Proof. Orthogonality of the finite center variable is just the exact identity
\[
 \sum_{u\bmod q}N_q(u)^2
 =\sum_{\substack{a_1,a_2\sim A\\(a_1a_2,q)=1}}
 \sum_{m_1,m_2\in I_M}
 {\bf1}_{m_1+\bar a_1\equiv m_2+\bar a_2\pmod q}.
\]
For \(d=m_1-m_2=0\), this forces \(a_1=a_2\), since the inverses are equal and the positive \(a\) range is shorter than \(q\). The diagonal contribution after division by \(q\) and summation over the \(O(Q)\) pairs \(b,c\) is \(O(AM)\).

For \(0<|d|\ll M\), the congruence forces
\[
 q\mid D=a_1a_2d-a_1+a_2.
\]
The integer \(D\) is nonzero on the hard scales: \(a_1a_2|d|>|a_1-a_2|\). It has polynomial height. Thus for each fixed \(a_1,a_2,d\) there are \(O_\varepsilon(X^\varepsilon)\) divisor choices of \(q\), and for each such \(q\) the ordered factor pair \(b,c\) has at most another divisor factor. There are \(O(M)\) choices of \(m_1,m_2\in I_M\) with that fixed difference \(d\). Each admissible pair has \(1/q\ll1/Q\). Summing \(O(A^2M)\) choices of \(a_1,a_2,d\) proves the second term of (3). All unit masks can only decrease this upper bound. The last inequality follows from \(J\ge1\).

This proof depends on the full center average. It does **not** imply (2) merely because the actual center is some residue of the same modulus.

## 3. Exact actual-center covariance

The remaining sufficient estimate is the signed upper bound
\[
 \boxed{\ {\cal C}=
 \sum_{\substack{b\sim B,\ c\sim C\\(b,c)=1}}
 \left[
 N_{bc}(-\overline{b+c})^2-\frac1{bc}\sum_{u\bmod bc}N_{bc}(u)^2
 \right]
 \ll_\varepsilon X^\varepsilon Q J^2.\ } \tag{4}
\]
A bound on \(|{\cal C}|\) would of course suffice. Equation (3) and the exact decomposition \(M_{\rm act}=M_{\rm ave}+{\cal C}\) show why this is enough. This is not asserted as proved.

The actual center is arithmetically rigid, not a free residue. Define finite Fourier coefficients with \(e(x)=\exp(2\pi i x)\):
\[
 \widehat I_q(n)=q^{-1}\sum_{m\in I_M}e(-nm/q),\qquad
 S_q(n)=\sum_{\substack{a\sim A\\(a,q)=1}}e_q(-n\bar a).
\]
Then the exact finite expansion is
\[
 N_q(u)=\sum_{n\bmod q}\widehat I_q(n)S_q(n)e_q(nu).
\]
Writing \(k=n_1+n_2\) modulo \(q\), the constant center coefficient of \(N_q^2\) is the \(k=0\) part, already handled in §2. Every term in (4) has a nonzero center frequency \(k\ne0\bmod q\), with phase
\[
 e_q(-k\bar s)\,e_q(-n_1\bar a_1)\,e_q(-n_2\bar a_2).
\]
Additive reciprocity gives
\[
 \frac{\bar s}{q}+\frac{\bar q}{s}\equiv\frac1{sq}\pmod1,\qquad
 \frac{\bar a_i}{q}+\frac{\bar q}{a_i}\equiv\frac1{a_i q}\pmod1.
\]
Since \(q=b(s-b)\equiv-b^2\bmod s\), the exact mixed phase is
\[
 \boxed{
 e_s(-k\,\bar b^{\,2})\,
 e_{a_1}(n_1\overline{b(s-b)})\,
 e_{a_2}(n_2\overline{b(s-b)})\,
 e\left(-\frac{k}{sq}-\frac{n_1}{a_1q}-\frac{n_2}{a_2q}\right).
 }\tag{5}
\]
All inverses are justified by the original pairwise coprimality. When choosing signed integer representatives for \(n_i\) one may use \(k=n_1+n_2\) as that integer sum; the product identity is exact, including when this integer represents a different residue class modulo \(q\).

The full-residue unweighted center phase at fixed \(s\) has a simple square-root bound:
\[
 \left|\sum_{b\bmod s}^*e_s(-k\bar b^{\,2})\right|
 =\left|\sum_{x\bmod s}^*e_s(-k x^2)\right|
 \ll \tau(s)\sqrt{s\,\gcd(k,s)} .
\]
Indeed inversion permutes the units, and Mobius inversion over \(d\mid s\) reduces each term to a complete quadratic Gauss sum modulo \(s/d\) with coefficient \(k d\); its absolute bound is \(O(\sqrt{(s/d)\gcd(kd,s/d)})\le O(\sqrt{s\gcd(k,s)})\). This observation is for the whole residue system and with no extra weight; it does not prove the same estimate in the actual incomplete box with the two other trace factors in (5).

The real missing input is therefore the signed mixed arithmetic covariance (4), or a suitable uniform estimate on the trace correlation (5) after the correct coefficient sums. Neither the unconditional mean (3), nor the unweighted center Gauss bound, nor equidistribution of inverse points for a generic external center, controls (4). In particular the nonzero sum of frequencies \(n_1+n_2\) does not disappear in the actual problem.

The existing rational-witness fourth-moment route is an alternative sufficient mechanism. Its witness enlargement and skew-annulus weights have their own reviewed hypotheses; equation (1) here has no such enlargement, so its intervals and multiplicities are the direct m-only ones. We do not transfer a bound for the original interval to enlarged witness intervals without restating the corresponding length and scale conditions.

No new global bound or endpoint follows from this note alone.
