# Large pair-modulus P-anchor: exact integrality test on genuine weak lifts

January 2, 2027. New selected r=1 direct-pair projection, exact reciprocity and actual weak-mask equivalence. It is not a proved signed mean. Let all scales and dyadic constants be polynomial X-height. At cap X=Z^99, A=Z^13,B=Z^15,C=Z^17,M=Z^18,Q=Z^32,K=M/A=Z^5,T=A^2M/Q=Z^12,U_0=AM/B=Z^16. The target ordered-pair bound is Z^{34+o(1)}.

## 1. Positive combined anchor at a larger modulus

Take distinct positive a1,a2~A with gcd(a1,a2)=1, both coprime to q=bc, b,c positive coprime, s=b+c. Define
\[
 d=a_2-a_1\ne0,\quad H=a_1+a_2,\quad L=a_1a_2,\quad P=qH+sL,\quad E=s^2-q.
\]
Thus gcd(d,L)=gcd(H,L)=gcd(P,L)=gcd(P,q)=1. For two actual full rows put u_i=a_i k_i-m_i, U=u_2-u_1, \kappa=k_2-k_1 and V=U-\kappa H. The reviewed full-difference resultant identity gives
\[
 P\mid q^2V+d E.                                               \tag{1}
\]
Here \(|U|\lesssim U_0\), \(|\kappa|\lesssim K\), and \(P\asymp Q A=Z^{45}\). Since \(P,qL\) are coprime, this is equivalently
\[
 P\mid q(L^2V+d H^2)-d L^2,\qquad
 V\equiv d\bar q_P-d H^2\overline{L^2}_P\pmod P.                \tag{2}
\]
One can also reduce the first congruence by using the physical affine form \(P=(bH+L)c+bL\): multiplication by bH+L gives
\[
 P\mid b^2 L^2 V+d(b^2H^2+bHL+L^2).
\]
This last implication uses only gcd(P,L)=1; no converse without checking gcd(P,bH+L) is claimed. It is a transposed divisibility, not itself a row-count estimate.

## 2. Exact reciprocity, keeping the genuine smooth phase

Write the residue in (2) as V_R. Reciprocal identities and the exact inverse expansion \(\bar P_{L^2}\equiv\overline{qH}_{L^2}-sL\overline{qH}_{L^2}^2\) give
\[
 \frac{V_R}{P}\equiv \frac{dH\bar q_{L^2}}{L^2}
 -\frac{d s \bar q_L^2}{L}-\frac{d\overline{sL}_q}{q}
 +\frac{d}{Pq}-\frac{dH^2}{PL^2}\pmod1.                       \tag{3}
\]
At fixed b, split q=bc and reciprocate only the c-factor of the third term. On the same coprime physical branch the exact final phase is
\[
 \frac{V_R}{P}\equiv
 \frac{d\bar L_{b^2}\overline{s}_{b^2}}{b^2}
 +\frac{d\bar b_{L^2}H^2\overline{Hc+L}_{L^2}}{L^2}
 +\frac{d}{Pq}-\frac{dH^2}{PL^2}-\frac{d}{c b^2 L}\pmod1.      \tag{4}
\]
Indeed the q term is \(-d\overline{c^2L}_b/b-d\overline{b^2L}_c/c\). Reciprocity of the latter yields \(d\bar c_{b^2L}/(b^2L)-d/(cb^2L)\). Its b^2 part combines to \(d\bar L(\bar c-b\bar c^2)=d\bar L\overline{c+b}\) modulo b^2. Its L part combines with the first two terms of (3) to \(d\bar b(H\bar c-L\bar c^2)=d\bar b H^2\overline{Hc+L}\) modulo L^2. All inverses are of units under the stated hypotheses.

Choose a fixed smooth nonnegative compactly supported w that is at least 1 on the required physical U window after normalization. The P-anchor for \(\kappa\) is
\[
 \sum_{U\equiv\kappa H+V_R\ (P)}w(U/U_0)
   =\frac{U_0}{P}\sum_{n\in\mathbb Z}\widehat w(n U_0/P)
                            e\!\left(n(\kappa H+V_R)/P\right).
                                                                    \tag{5}
\]
Exact Poisson, perhaps with additional genuine smooth weights. No modular component may be separated from the other real or CRT phase merely by clipping it. The harmonic scale \(N_0=P/U_0=Z^{29}\) is much longer than the earlier q-only n-scale. The dominant real \(\kappa H/P\) phase has normalized variation \(N_0|\kappa|H/P\lesssim K A/U_0=Z^2\) (not bounded without derivative costs). The other real corrections in (3)/(4) satisfy \(N_0|d/(Pq)|, N_0|dH^2/(PL^2)|,N_0|d/(cb^2L)|=o(1)\) at cap; they remain in the exact weights.

## 3. On the genuine weak pair mask, a reduced complete phase

Require genuine q-only integer lifts m_i~M: \(a_i\mid\) no new condition yet, but \(u_i=(s(a_i m_i+1)+a_i)/q\in\mathbb Z\). These weak rows are well-defined before k integrality. Write \(\delta=m_2-m_1\), \(t=(L\delta-d)/q\); then \(qt+d=L\delta\), t integer and \(|t|\lesssim T\). Both weak m-lifts and their physical masks are retained, not merely this necessary t congruence. Since d is a unit modulo L, the congruence gives
\[
 \bar q_{L^2}\equiv-t\bar d_{L^2}-Lt\delta\bar d_{L^2}^2.
\]
Also \(d\equiv L\delta\pmod q\). Thus (3) becomes the exact reduced phase
\[
 \frac{V_R}{P}\equiv \Theta+R_V\pmod1,\quad
 \Theta=-\frac{t\bar d_L(H\delta+s t)}{L}
             +\frac{\delta\bar q_s}{s},\quad
 R_V=-\frac{Ht}{L^2}+\frac{d}{Pq}
          -\frac{dH^2}{PL^2}-\frac{\delta}{qs}.                 \tag{6}
\]
In particular the remaining modular conductors divide L and s, not L^2 and q; no coprimality between L,s is needed for this formula. Since q\equiv-b^2 mod s, its second modular term is the actual inverse-square trace. At cap \(N_0=Z^{29}\) exceeds both L=Z^26 and s=Z^17 but not \(Ls\approx Z^{43}\). The term \(N_0 Ht/L^2\lesssim Z^2\) must be combined with \(n\kappa H/P\); the last three corrections are power-small at cap but remain exact. A complete n-average modulo either conductor alone cannot assume that the other one is absent.

## 4. Exact integrality equivalence on genuine weak lifts

Keep the weak m_i and integer u_i from §3, with original dyadic masks, and define their rational k-values
\[
 k_i^*=(u_i+m_i)/a_i,\qquad j_* = k_2^*-k_1^*.
\]
These satisfy the full real equation and \(k_i^*\asymp K\) on the live physical boxes; no integrality assumed. Put \(J_*=a_2 m_2-a_1 m_1=a_2\delta+d m_1\), \(U_*=u_2-u_1\). Exact subtraction gives
\[
 qU_*=sJ_*+d,\qquad s t=L j_*-a_1\delta+d m_1,\qquad
 J_*=H\delta+s t-L j_* .                                     \tag{7}
\]

Now, unlike in §1, choose any integer \(\kappa\) of size O(K) and any candidate integer U of size O(U_0), and set \(V=U-\kappa H\). Suppose only the P-congruence (1) holds. By (2) the integer
\[
 z=\frac{qLV-d(Hs+L)}{P}                                    \tag{8}
\]
is well-defined. To check integrality without a false division, let \(\ell=(q^2 V+dE)/P\in\mathbb Z\). Then the exact identity \(q(qLV-d(Hs+L))=P(L\ell-ds)\) and gcd(P,q)=1 imply (8). Reducing the numerator identity modulo L yields \(qH z\equiv-dHs\pmod L\), hence \(z\equiv st\pmod L\). Therefore
\[
 j=(s t-z)/L\in\mathbb Z.
\]
At cap, and more generally when \(U_0\lesssim AK, sT/L\lesssim K, P\asymp QA\), the size bounds in (8) give \(|z|\lesssim LK\) and \(|j|\lesssim K\). (The non-V numerator term contributes a smaller quantity on these boxes.)

Expanding (8) using \(qt+d=L\delta\), \(z=s t-Lj\), and \(V=U-\kappa H\), yields exactly
\[
 q\{U+H(j-\kappa)\}= s(H\delta+s t-Lj)+d.
\]
Subtract the first identity (7), using its third:
\[
 q\{U+H(j-\kappa)-U_*\}=s L(j_*-j).
\]
Both bracketed quantities are integers after the displayed L factor, because \(L j_*\in\mathbb Z\). Since gcd(q,s)=1, \(q\mid L(j_*-j)\). In the strict scale regime \(LK\ll q\) with a power margin (at cap Z^31 versus Z^32), the bounded sizes of j,j_* force
\[
 j=j_*\in\mathbb Z,\qquad U=U_*+H(\kappa-j_*).
\]
Finally \(k_i^*\) have denominators dividing a_i and a1,a2 coprime. Their integer difference forces both k_i^* integers. Thus the P-anchor on the genuine weak pair mask is an exact integrality test for BOTH rows, up to the stated shift in candidate U. The original k positivity/dyadic constraints (if narrower than constant-factor natural ranges) must still be kept explicitly. Conversely any actual full pair satisfies (1) with j_*,U_* by §1, and replacing \(\kappa=j_*\) by another integer with \(U=U_*+H(\kappa-j_*)\) leaves V unchanged.

For the selected r=1 cap branch we may choose, for each a pair, grid centers \(\kappa\) at integer spacing \(J_0=\max(1,\lfloor U_0/H\rfloor)\). Include enough centers to cover the actual \(|j_*|\lesssim K\), and broaden the fixed smooth U-window by a constant so it captures any nearest grid center. Every true full pair contributes at least 1 to the positive P-anchor sum (5) over these centers, and at most O(1) such centers have nonzero w because each admissible U is shifted by H and H J_0\asymp U_0 when U_0/H\gg1. Conversely any hit on a genuine weak pair has both full k-integral by the preceding argument. No smooth k-mask on j_* is asserted after this enlargement.

The grid has \(1+K H/U_0\asymp Z^2\) centers at cap, instead of Z^5. The zero harmonic in (5) for all physical b,c (even dropping weak masks positively for this zero term) costs at most
\[
 A^2(1+K H/U_0)Q\, U_0/P\asymp Z^{31}.
\]
This leaves a three-power allowance versus Z^34; the remaining nonzero n mean must retain signed phases and the actual weak pair mask. No estimate on that mean is proved here.

## 5. Exact short-dual-coordinate warning

For a genuine full pair, combining (6) with V/P gives an integer (the representative of the combined modular residue)
\[
 Y=Ls(V/P-R_V)
   =\frac{s z+sH\delta+L\delta}{q}.
\]
To check, insert (8) into the first V term, cancel the d/(Pq) term, and use \(s/q+H/L=P/(qL)\) and \(qt+d=L\delta\). By (7) and \(z=s t-Lj_*\), this equals
\[
 Y=(sJ_*+L\delta)/q=U_*+t .
\]
Thus direct n completion on the actual weak mask is an exact return to the physical gap, not a new independent small carrier. A signed gain must exploit the true joint arithmetic or physical factor shape, not count Y independently. This scoped cycle is compatible with the stronger integrality test; neither proves the endpoint.

Two independent internal hostile audits passed Sections 1–5, including reciprocal signs, exact integrality and zero mode.

## 6. Cleaner single V-window: remove all kappa grid labels

The proof of §4 actually needs only \(V\in\mathbb Z\), \(|V|\lesssim AK\asymp M\) and the P-congruence (1), not a prior representation in a particular small U-window. Equations (8), \(j=(s t-z)/L\), and \(|z|\lesssim LK,|j|\lesssim K\) follow unchanged. Write the exact expansion directly as
\[
 q(V+Hj)=s(H\delta+s t-Lj)+d.
\]
Subtracting (7) gives \(q(V+Hj-U_*)=sL(j_*-j)\), so the same \(LK=o(q)\) argument forces \(j=j_*\in\mathbb Z\), both true k integrality, and \(V=U_*-Hj_*\). Conversely every actual full pair has exactly that integer V within a fixed constant times M.

Therefore use only the smooth positive V-window
\[
 \sum_{V\equiv V_R\ (P)} w_0(V/M)
  =\frac{M}{P}\sum_n \widehat w_0(nM/P)e(n V_R/P).            \tag{9}
\]
Take w_0=1 on the required actual support (and nonnegative compactly supported). Because \(M=o(P)\), there is at most one integer V hit in the enlarged window up to harmless fixed constants, and any hit on the actual weak mask gives the two full integrality conditions. This removes every kappa label; retain any additional original k dyadic masks if necessary for two-sided count equality. The bound is safe as a positive enlargement without those narrower masks.

The new harmonic scale \(\widetilde N=P/M\asymp Z^{27}\); the zero mode over all b,c and a1,a2 is \(\ll A^2 Q M/P\asymp Z^{31}\). The genuine smooth phase in (6) now has **bounded normalized derivatives**: \(\widetilde N H|t|/L^2\lesssim1\) because \(P/M\asymp Q A/M\), \(H\asymp A,L\asymp A^2,T=A^2M/Q\). The three tiny real terms remain exact and there is no \(\kappa H/P\) phase. This assertion concerns the smooth n variable and genuine continuous parameters held in the appropriate smooth dyadic blocks; it does not assign smooth derivatives to the discrete weak-mask integers t,\delta or to sharp occupancy masks.

## 7. Exact finite-period transport on the genuine weak mask

Even the L,s mixed phase (6) reduces to a single finite rational residue plus a small **real** shift when both genuine weak m_i have been retained. This identity is valid before full integrality and without a coprimality assumption on L,s.

Continue (7), write \(B_0=\delta \bar q_s\) as an actual integer representative, and \(A_0=-t\bar d_L(H\delta+s t)\). Then \(q(U_*+t)=sJ_*+L\delta\). Hence \(L B_0-(U_*+t)\) is divisible by s. Writing \(\eta_s=(q\bar q_s-1)/s\in\mathbb Z\) gives the exact identity
\[
 (L B_0-(U_*+t))/s=(L\delta\eta_s-J_*)/q.
\]
Modulo L (q is a unit, \(\bar q_L\equiv-t\bar d_L\)), this integer is \(t\bar d_L J_*\). Since \(H\delta+s t-J_*=L j_*\), we obtain
\[
 \Theta\equiv\frac{U_*+t}{Ls}
                    -\frac{t\bar d_L(L j_*)}{L}\pmod1.
\]
Now define the *rational* real quantity \(V_*=U_*-Hj_*\) and the integer \(z_*=s t-Lj_*\), independent of whether j_*\in\mathbb Z. The algebra of §5 still gives
\[
 Ls(V_*/P-R_V)=(s z_*+sH\delta+L\delta)/q=U_*+t.
\]
Here the identity defining z_* as (8) follows from (7) directly and uses no division/integrality claim. Thus, combining with (6),
\[
 \boxed{V_R/P\equiv V_*/P+\bar q_L(Lj_*)/L\pmod1.}            \tag{10}
\]
The finite residue \(h=\bar q_L(Lj_*)\bmod L\) is zero iff j_* is integral, exactly the original two full k conditions for coprime a labels. The real shift is at scale M/P with bounded normalized n-derivatives in (9). This is an exact phase transport, not a new independent denominator. Completing n over the true period simply selects h=0 and returns the original integrality test. Distinct h give automatic frequency spacing at scale 1/L compared with \(\widetilde N^{-1}\ll1/L\), but same-h collision energy remains.

For each fixed a pair the total number of weak physical tuples is at most \(X^{o(1)}T(1+Q/L)=Z^{18+o(1)}\), since q t=-d mod L with t a unit, each t determines one q residue, and each q has divisor-many physical factorizations and at most one lift m_i in the original M<q windows. If one could establish the averaged true residue energy
\[
 \sum_{a_1,a_2}\sum_{h\bmod L}\#\{\text{genuine weak tuples for this a pair with residue }h\}^2
       \ll X^{o(1)} Z^{42},
\]
then Cauchy in the a pairs and the h=0 population would give the desired Z^{34}. Even a weaker energy \(Z^{44+o(1)}\) would improve the current C3-487 cap to Z^35. These are sufficient collision-energy statements, not proved; their diagonal requires a corresponding bound on the actual weak tuple population. No random-phase independence is assumed.

For actual residue equality across two weak rows q,s and q',s', the two component congruences are explicitly
\[
 a_i\mid q'^2(q m_i+s)-q^2(q'm_i'+s')\quad (i=1,2).
\]
Indeed modulo a1 the residue h is \(-a_2\bar q_L(u_1+m_1)\), modulo a2 it is \(a_1\bar q_L(u_2+m_2)\), and \(q(u_i+m_i)\equiv q m_i+s\pmod{a_i}\). This preserves the physical q,s and both genuine weak masks and describes the new averaged covariance problem exactly.

Independent internal audit also passed Sections 6–7 (single V-window and exact finite period). This is an actual sufficient signed covariance on stated weak masks, not a bound or endpoint.
