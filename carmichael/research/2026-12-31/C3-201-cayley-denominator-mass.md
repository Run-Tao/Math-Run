# Cayley bound for reduced harmonic denominators and the moderate-denominator near-Korselt sector

Independently AI-audited proof appendix, 31 December 2026. Uses Heath-Brown's published bound on Cayley's cubic surface. The exact homogeneous result is unconditional; the signed near-sector consequence uses the independently reviewed mixed stationary transfer. No generic large-denominator estimate is asserted.

## 1. Reduced denominator mass

Let \(a,b,c\) range over positive integers in fixed dyadic boxes \(a\asymp A,b\asymp B,c\asymp C\), with \(A\le B\le C\) and polynomial height in \(X\). Put \(P=abc,Q=ab+bc+ca,S=a+b+c\), and reduce \(f=P/Q=p/q\) with coprime positive integers \(p,q\). Then
\[
 \sum_{a,b,c}\frac1q\ll_\varepsilon X^\varepsilon C. \tag{1}
\]
In the relevant balanced larger scales \(B\asymp C\), this is \(X^\varepsilon B\).

Proof. Consider the homogeneous integer vector
\[
 U=(-p,qa,qb,qc).
\]
Its third elementary symmetric polynomial is \(q^2(qP-pQ)=0\), so it is a point of Cayley's cubic surface. All four coordinates are nonzero, of sign pattern \((-+++)\). It is therefore outside all nine lines on that surface: six lines have two zero coordinates, while the other three require two disjoint opposite-sign coordinate pairs.

We use the primary theorem of D.R. Heath-Brown, *The Density of Rational Points on Cayley's Cubic Surface*, [arXiv:math/0210333](https://arxiv.org/pdf/math/0210333), pp. 1–2. His \(N(H)\) counts primitive integer points outside exactly these nine lines, of maximum absolute coordinate at most \(H\), and his theorem gives \(N(H)\ll H(\log H)^6\) for \(H\ge2\). We only need the upper bound.

Let \(g_0=\gcd(p,qa,qb,qc)\), and put \(v=U/g_0\), a primitive integer vector. Since \(\gcd(p,q)=1\), also \(\gcd(g_0,q)=1\). Thus \(q\) divides each of the three positive coordinates \(v_2,v_3,v_4\). For a fixed primitive \(v\), the possible \(q\)'s are divisor-many, since all divide \(\gcd(v_2,v_3,v_4)\ne0\). For each fixed \(v,q,g_0\), the original triple is determined by
\[
 a=g_0v_2/q,\quad b=g_0v_3/q,\quad c=g_0v_4/q.
\]
Let \(H_v=\max_i|v_i|\). Since \(p/q=f\asymp A\lesssim C\) and \(c\asymp C\), one has \(H_v\asymp q C/g_0\). The number of positive possible \(g_0\)'s for fixed \(v,q\) is therefore \(O(qC/H_v)\) (if the interval is unoccupied its contribution is zero; an occupied interval has enlarged upper bound at least one). Dropping divisibility or coprimality constraints on these choices can only enlarge the count. Consequently all triples associated to a fixed primitive \(v\) contribute
\[
 \sum_{\substack{q\mid\gcd(v_2,v_3,v_4)\\ g_0\ll qC/H_v}}\frac1q
 \ll X^\varepsilon C/H_v.
\]
The coordinates of \(v\) have polynomial height because \(q\le Q\ll BC\). Sum over dyadic \(H_v\), using the Heath-Brown bound on each range. Each range contributes \(O(X^\varepsilon C)\), with logarithms absorbed in epsilon, and there are only logarithmically many ranges. This proves (1).

In particular
\[
 \#\{(a,b,c):q\le D_0\}\ll_\varepsilon X^\varepsilon C D_0,\qquad
 \sum_{q\le D_0}q\ll_\varepsilon X^\varepsilon C D_0^2. \tag{2}
\]
These sums run over triples with multiplicity, not just distinct fractions.

The independent elementary moment \( \sum q^{-1/2}\ll X^\varepsilon A\sqrt{BC}\) remains useful. Interpolation by Hölder gives, for \(1/2\le s\le1\) and \(\theta=2(1-s)\),
\[
 \sum q^{-s}\ll_\varepsilon X^\varepsilon
       (A\sqrt{BC})^\theta C^{1-\theta}.
\]
For \(B\asymp C\) this is \(X^\varepsilon B A^{2-2s}\).

## 2. Exact homogeneous harmonic resonance

For positive \(k\asymp K\), a tuple with \(kP=n'Q\) necessarily has \(q\mid k\), and then \(n'=kp/q\) is unique. The total weight \(\sum_{k\asymp K,q\mid k}1/k\) is \(O(1/q)\), or zero if \(q\) exceeds the upper \(k\)-endpoint. By (1),
\[
 M_{\rm hom}=\sum_{k\asymp K}\frac1k\#\{(a,b,c,n'):kP=n'Q\}
 \ll_\varepsilon X^\varepsilon C. \tag{3}
\]
This strictly improves the previous elementary \(A\sqrt{BC}\) and \(\sqrt{ABC}\) estimates in the hard growing-\(A\) boxes.

In the joint signed transfer, the exact correction gives \(H^2|\Delta'|\asymp J_0/B\) on this homogeneous sector, as in the homogeneous denominator-moment appendix. Combining (3) with the endpoint decay and dyadic sum proves
\[
 \text{homogeneous signed contribution}\ll_\varepsilon
 X^\varepsilon K C\min(1,B/J).
\]
Even without this correction suppression, \(X^\varepsilon K C\) is far below the endpoint scale on the adjacent ray. The homogeneous equation here is \(kP=n'Q\), not the exact corrected Korselt equation \(kP-S=n'Q\).

## 3. Moderate reduced denominators in the full near shell

Fix any cutoff \(D_0\ge1\). On the near-Korselt shell of the reviewed mixed B-process, \(j\asymp J_0\), \(N\asymp J_0K\), and \(W\ge1\), define
\[
 M_{\le D_0}(W)=\sum_{k\asymp K}\frac1k\#
 \{(a,b,c,n'):q\le D_0,\ |kP-S-n'Q|\le C_1 W kQ/N\}.
\]
Here \(n'\) may be restricted to the stationary scale or allowed to be any integer; allowing all integers can only overcount. There is no restriction on either raw or reduced residual in this definition.

For each fixed triple, divide the inequality by \(Q\) to obtain
\[
 |kp/q-n'-S/Q|\le \delta_w,\qquad \delta_w\ll W/J_0.
\]
Since \(\gcd(p,q)=1\), over any block of \(q\) consecutive integers \(k\), the integer \(kp-n'q\), as \(n'\) ranges over all integers, takes each integer exactly once. The number satisfying the displayed inequality per such block is at most \(1+2\delta_w q\), up to a fixed rounding constant. A partial block is no larger. Cover the dyadic \(k\)-interval by \(O(K/q+1)\) blocks and use \(1/k=O(1/K)\). The total weight for this fixed triple is bounded by
\[
 \ll(1/q+1/K)(1+\delta_w q).
\]
This is uniform even when \(\delta_w\) exceeds one, and independent of the shift \(S/Q\). Expanding and using (1)–(2) gives the elementary bound
\[
 M_{\le D_0}(W)\ll_\varepsilon X^\varepsilon C
 \left[1+\frac{D_0}{K}+\frac{W D_0}{J_0}+
                 \frac{W D_0^2}{J_0K}\right]. \tag{4}
\]

The stationary transfer has on this dyadic \(J_0\)-block the prefactor \(N/J\asymp J_0K/J\) after including the radial length. Its endpoint blocks of relative width \(b_0\) contribute with weight \(b_0^2\), and their shells use \(M(C_2W/b_0)\), summed with weight \(W^{-D}\) for any fixed sufficiently large \(D\). Insert (4). The two terms independent of \(W\) sum using \(\sum_{b_0}b_0^2=O(1)\); the terms linear in \(W/b_0\) use \(\sum_{b_0}b_0=O(1)\). The \(W\)-dyadic sums are convergent. On summing \(J_0\le J\) dyadically, \(\sum J_0/J=O(1)\) and the remaining logarithmic number of blocks is absorbed into \(X^\varepsilon\). This yields the signed contribution bound
\[
 \ll_\varepsilon X^\varepsilon C
     \left[K+D_0+\frac{KD_0}{J}+\frac{D_0^2}{J}\right]. \tag{5}
\]

On the adjacent endpoint scales
\[
 X=T^{21},\quad A=T^{3-\delta},\quad B\asymp C=T^3,\quad
 K=T^{1+4\delta/3},\quad J=T^{3+\delta/2},
\]
the choice \(D_0=T^{7/2}\) gives a strict bound: the dominant term \(C D_0^2/J\) is \(T^{7-\delta/2}\), and the others have a fixed margin to \(T^7\) for small positive delta. More generally \(D_0\le T^{7/2+\delta/4-\eta}\), with \(\eta>0\) and small delta, gives a strict bound after choosing epsilon sufficiently small. At the balanced limit one may instead take \(D_0\le T^{7/2-\eta}\).

This removes the entire moderate-denominator portion of the full near-Korselt shell, not only exact homogeneous resonance or small integer residuals. It leaves the generic primitive separated triples, whose reduced denominator is often \(q=Q\asymp BC\), of order \(T^6\) on the ray. No estimate for that large-denominator complement is supplied, and no global endpoint claim is made.

Independent audit: FULL PASS, including Heath-Brown's precise nonline-point theorem, primitive multiplicity, complete/partial q-block occupancy, endpoint sums and strict scale checks. External human peer review pending.


## 4. Anisotropic refinement from the proof of Heath-Brown's theorem

The same primary source gives a useful stronger dyadic estimate before summing the four coordinate sizes. In §6, pp. 26–28 of [arXiv:math/0210333](https://arxiv.org/pdf/math/0210333), the displayed estimate following (6.7), followed by the summation over the \(Z_{ij}\) ranges in (6.8), gives
\[
 N(X_1,X_2,X_3,X_4)
 \ll (\log H)^6
 \left[
  (X_1X_2X_3X_4)^{1/4}(X_1/X_2)^{1/8}
  +(X_1/X_2)^{1/4}X_3
 \right], \tag{6}
\]
where the \(X_i\) are the dyadic absolute coordinate scales, ordered \(X_1\ge X_2\ge X_3\asymp X_4\) (the comparability of the smallest two is his (6.4)), and \(H=\max X_i\). This follows directly from the stated dyadic proof, not from an assertion of a new height theorem. Even replacing the logarithmic factor by one extra power of \(\log H\) would suffice here: his intermediate \(\sigma\) is \(O(1+\log H)\) because \(F^2\ll X_1X_2X_3X_4\), and there are logarithmically many \(Z_{ij}\) boxes.

In the construction of Section 1, for each primitive height dyadic range \(H_v\asymp H\), the coordinate scales are, up to fixed factors,
\[
 X_1\asymp H,\quad X_2\asymp (B/C)H,\quad
 X_3\asymp (A/C)H,\quad X_4\asymp (A/C)H,
\]
because \(p/q\asymp A\). Thus only boundedly many coordinate dyadic boxes arise for that range. In (6) the first term is
\[
 O\!\left(H\,A^{1/2}B^{1/8}C^{-5/8}\right).
\]
The second is smaller up to a fixed constant, since its ratio to the first is \(A^{1/2}B^{-3/8}C^{-1/8}\le1\). The fixed-vector weight in Section 1 remains \(O(X^\varepsilon C/H)\). Multiplying and summing the primitive height ranges therefore gives the stronger denominator moment
\[
 \sum_{a,b,c}\frac1q\ll_\varepsilon X^\varepsilon
 {\cal D},\qquad {\cal D}:=A^{1/2}B^{1/8}C^{3/8}. \tag{7}
\]
For \(B\asymp C\), \({\cal D}\asymp\sqrt{AB}\). The prior interpolation with the elementary \(q^{-1/2}\) moment applies as before, replacing its \(s=1\) endpoint \(C\) by \({\cal D}\).

In particular (2)–(5) hold with \({\cal D}\) replacing \(C\) on their right-hand sides. The same replacement in (3) and its optional radial suppression gives the stronger exact homogeneous count. On the adjacent ray,
\[
 {\cal D}=T^{3-\delta/2+o(1)},\qquad
 {\cal D}D_0^2/J\le T^{7-2\eta+o(1)}
\]
for \(D_0\le T^{7/2+\delta/2-\eta}\), and the other terms of (5) have fixed margins to \(T^7\) for small positive delta and eta. In particular \(D_0=T^{7/2}\) now has a margin of order delta in the leading exponent. This is a modest additional anisotropic improvement of the same moderate-denominator sector, with the generic large reduced denominators still open.

Independent audit of Section 4: FULL PASS against the primary Heath-Brown argument before summation over X_i (equations (6.7)–(6.8)); anisotropic scaling, dominance and endpoint cutoff verified.