# Gemini Round 11 independent audit: far pair identities, cover-cost diagnostics and total-sum congruences

Source: local Gemini Round 11, commit d07e95f (2027-01-02). Root reran the supplied finite Python checks (exit 0); Energy and Geometry independently reviewed the mathematical scope. This is a repaired derivative, not approval of the raw report. No global or hardest-box improvement is inferred.

## 1. True surviving region and exact double-anchor recovery

Use the signs consistently: \(\Delta a=a_1-a_2,\Delta m=m_1-m_2,\Delta k=k_1-k_2\); let \(P=a_1a_2\), and \(w_i=a_i m_i+1,\ h_i=a_i k_i-m_i\). The exact determinants
\[
\Delta=h_2w_1-h_1w_2,\quad
\Delta q=P\Delta m-\Delta a,\quad
\Delta s=P\Delta k+a_1m_2-a_2m_1
\]
follow by subtraction of \(q h_i-s w_i=a_i\). For distinct a labels in the cap there is no zero determinant because \(P>|\Delta a|\), and no equal m because \(q>|\Delta a|\). Since \((q,s)=1\), the common absolute gcd of the two determinant numerators is \(|\Delta|\); the discriminant identity is exact. The mod-q condition fixes \(\Delta m\) uniquely in \((-M,M)\) when \(2M<q\) (the cap satisfies this; otherwise retain O(1) lifts if \(M<q\)). With \(T_0=(\Delta a-P\Delta m)/q=-\Delta\),
\[
  \Delta a\,m_2=a_2\Delta m-P\Delta k-s T_0.
\]
Thus ST41 uniquely recovers the two rows for fixed \((a_1,a_2,b,c,\Delta k)\) on the cap and gives the stated divisibility. This is exact recovery, not a count of how many labels satisfy it.

The two raw far subregions reflect only C3-487, C3-493, C3-495/496. They did NOT include the newer C3-500 deletion of actual \(|\Delta m|\lesssim Z^{15}\), or C3-506 near-\(R\) deletion. Actual remaining pairs have large physical m and R gaps in addition to the prior a/k masks. At the cap \(qT_0=\Delta a-P\Delta m\) means the true residual \(|T_0|\gg Z^9\) up to dyadic constants. On F2, \(|\Delta k|\gg Z^3\) gives \(\Delta R=q\Delta k-s\Delta m\) dominated by \(q\Delta k\) under a strict margin; it does NOT imply \(|\Delta m|\asymp A|\Delta k|\). The competing \(K|\Delta a|\) term (up to \(Z^{17}\)) may be larger than \(A|\Delta k|\) or cancel with it. Retain the appropriate real constraints.

On the primitive branch \(r=1\), \(qT_0\equiv a_1-a_2\bmod P\) forces \(T_0\) to be a unit modulo \(P\). C3-498's true shifted-hyperbola cell statement is valid at \(d=|a_1-a_2|/\gcd(T_0,a_1-a_2)\gg Z^{19/2}\) by fixed power margin, because \((d,P)=1\), with the actual first congruence and signs. In particular the stated small-gcd selected branch works when the far gap exceeds \(Z^{10}\). Its divisor-many points per cell do not imply an aggregate improvement.

The outer four-label counts \(Z^{36}\), \(Z^{35}\) are not inner point counts. A divisor-many inner bound would improve the existing cap \(Z^{36.0734}\) but not reach \(Z^{34}\). A factor \(Z^{-2}\) or \(Z^{-1}\) would need to be an AVERAGE over all labels, not a uniform count for occupied tuples. No such sparsity is established.

## 2. Cubic cover cost (ST42): diagnostic, not a universal impossibility theorem

C3-494's exact two-jet proof and rare physical height mechanism are valid. For a generic degree-four persistent curve, the cited remaining cap \(P_c\le6229/6976\approx0.89292\) is correct under the stated assumptions. If every covered point were charged the worst per-curve cap, then a uniform covering count with exponent below \(335/109-6229/6976\approx2.18048\) suffices to improve the C3-487 pointwise cap; one with exponent at most \(1-6229/6976\approx0.10708\) suffices for the direct target through the full first-neighbour sum.

These are sufficient cost budgets, NOT necessary bounds for all possible covers. An averaged, weighted or degree-sensitive cover could have a different cost. The raw table's generic surface-cover value and claim of a best anisotropic lower bound do not supply a complete theorem with hypotheses or optimization; they cannot establish a lower bound on the necessary number of curves. The finite checker only verifies numerical comparisons, not the existence/optimality of the proposed covers. The correct full-space primitive cubic determinant comparison recovers the same leading arithmetic/archimedean budget as the transposed trapezoid; it does not prohibit different weighted subspaces. Indeed C3-501 already shows how variable row jet divisors and a classwise determinant divisor may coexist with correct overlap accounting. A useful bounded-cost auxiliary cover remains open; no universal claim that q² can never be accessed is warranted.

## 3. Total-sum structure and corrected counterexamples

The exact full equation \(J k=mP_3+S\), \(P_3=ab+ac+bc,J=abc,S=a+b+c\), gives \(q(ka-m)+ma^2=S(am+1)\) and \(hP_3=(ka^2+1)S-ka^3\). The divisibility \(\gcd(a,S)\mid m\) follows from \(a\mid mq+s\) and \((a,q)=1\); similarly cyclically.

The claim that pairwise coprime normalized labels force \((a,S)=1\) is false, but the raw example 1729 has smallest a=1 and does not show that. A genuine example with smallest a is \(252601=41\cdot61\cdot101\): \(a=2,b=3,c=5,m=20,k=21,S=10\), so \((a,S)=2\). All three factors are prime and each \(p-1\) divides \(252600\). The scratch congruence \(a q(k-m)\equiv-ma^2\pmod S\) is refuted by the correctly normalized 6601 example as in Round 11; the single-row claim \(S\mid am+1\) is false. The genuine mod-\(S^2\) condition is the C3-489 identity.

The displayed two-row polynomial difference identity is valid. The latest C3-502 complete prime-averaged natural fourth moment is stronger than the raw Round 11 baseline (which synced only through C3-499); it still does not transfer to the actual weighted line discrepancy now formalized in C3-505. Thus the high-order weighted physical problem, and in particular generic single occupied lines, remains genuinely open.

## 4. Verification scope

The supplied script was rerun with exit 0: exact rational benchmark ledger (floating-point used only for printed decimal formatting), 10 small real Carmichael identities, 384 distinct-a full pairs and 335 primitive shifted-hyperbola cases. These test algebra and rational arithmetic only. No new endpoint or global proof follows. Only the corrected statements above have been admitted to the independently reviewed archive.
