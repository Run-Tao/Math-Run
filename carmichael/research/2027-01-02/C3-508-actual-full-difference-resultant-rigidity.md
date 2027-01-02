# Actual full-difference resultant rigidity, with physical-row recovery

January 2, 2027. New positive rigidity for true pairs in the full equation. This is not a signed cancellation or a generic endpoint estimate. Uses both integer k conditions and the physical factor relation q=bc, s=b+c.

## 1. Exact resultant

Fix actual coprime positive b,c, q=bc, s=b+c, (q,s)=1. Both a_i are q-units and positive, with a_i~A, m_i~M, k_i~K and
\[
 a_iq k_i=(q+s a_i)m_i+a_i+s.
\]
Put u_i=a_i k_i-m_i. These actual integers obey
\[
 (q+s a_i)u_i=s(a_i^2 k_i+1)+a_i.                  \tag{1}
\]
Let the signed differences be d=a_2-a_1\ne0, U=u_2-u_1, \kappa=k_2-k_1, and let a=a_1, E_0=s^2-q. They may have either sign; only a and a+d are positive. Define
\[
 P(a)=q(2a+d)+s a(a+d)>0,\qquad D_1=q+s a,\quad D_2=q+s(a+d).
\]
Subtracting the two equations (1) after cross multiplication gives the exact equation
\[
 s d P(a) k_1=U D_1D_2-s\kappa(a+d)^2D_1+d E_0.   \tag{2}
\]
Indeed the coefficient of k_1 is s[(a+d)^2D_1-a^2D_2]=sdP(a); the difference of the non-k terms is d(q-s^2), with the opposite sign in (2).

There are two exact integral polynomial identities
\[
 D_1D_2=q^2+sP(a),\qquad
 s(a+d)^2D_1=(s(a+d)-q)P(a)+q^2(2a+d).
\]
Reducing (2) modulo the positive integer P(a) therefore gives the necessary condition
\[
 \boxed{P(a)\mid F(a),\qquad
 F(a)=q^2[U-\kappa(2a+d)]+d E_0.}                \tag{3}
\]
No division by d, s, U, or \kappa is involved in this modular identity.

Assume 0<|d|<q^2. Then F is always a nonzero polynomial and P,F are coprime over Q. Since (E_0,q)=1, there exists a prime p|q with v_p(d)<2v_p(q). The constant coefficient C=q^2(U-\kappa d)+d E_0 has v_p(C)=v_p(d). If \kappa=0, C is consequently nonzero. Otherwise the unique root C/(2q^2\kappa) of F has strictly negative p-adic valuation. But P is an integer quadratic with leading coefficient s, a p-unit, so no rational root of P can have negative p-adic valuation (equivalently the rational root denominator divides s). Thus no common root, including all signs, powers of 2, and nonunit d or \kappa.

The ordinary polynomial resultant Res(P,F) is consequently a nonzero integer of polynomial X-height. The integral Sylvester adjugate supplies integer polynomials A_0,B_0 with A_0 P+B_0 F=Res(P,F), also in the constant-F case (or use F itself). Evaluating at actual a in (3) proves P(a)|Res(P,F). The divisor bound gives X^{o(1)} possible values of P(a), and a quadratic has at most two roots for each value (indeed P is increasing on the physical a,a+d>0 interval). For each recovered a, equation (2) fixes k_1 uniquely because sdP(a)\ne0. Equation (1) fixes u_1, then m_1=a k_1-u_1; all second labels are fixed by the three original differences. Keep all original physical positivity and interval masks.

Thus for fixed row (b,c) and any signed triple (d,U,\kappa) with 0<|d|<q^2 there are at most X^{o(1)} actual ordered pairs. This is a true full-equation consequence, not a claim for the q-only projection. It does not require low mutual gcd of a_1,a_2.

## 2. Physical row recovery from the same gap

The exact weak row q u_i-s(a_i m_i+1)=a_i gives after subtraction
\[
 d=q U-s(a_2 m_2-a_1 m_1),\qquad
 s\mid b^2 U+d,
\]
using q=bc\equiv-b^2 mod s. If U=0 then s|d, impossible on |d|<s and d\ne0. If additionally |d|<B^2 with b\gg B, the integer b^2 U+d is nonzero (more precisely impose |d|<b^2). For fixed b,d,U, this nonzero polynomial-height integer has X^{o(1)} possible positive divisors s, and then c=s-b is fixed. Combine with §1:

\[
 \boxed{\text{fixed }(b,d,U,\kappa)\text{ recovers }X^{o(1)}
             \text{ actual ordered full pairs across all }c.}
\]

This is a genuine arithmetic difference multiplicity bound for actual physical factors; it does not follow from abstract C4-free graph constraints. Conversely no independence of different triples or short directions has been established.

At the cap X=Z^{99}, physical u_i\asymp AM/B=Z^{16}, 0<|d|\lesssim A=Z^{13}, |\kappa|\lesssim K=Z^5. Summing the recovered pairs naively over |d|\le D, |U|\le H, |\kappa|\le J gives the valid selected positive bound X^{o(1)} B D H(1+J). For full far axes this is too large, and for H very small it can be weaker than fixed b,d,U row recovery followed by the C3-487 cap per given d (at most one second point for each first a). The lemma is not itself a new global bound.

The previously reviewed primitive content formula (weak-transposed-centre-primitive-h-gap.md) also implies that on mutual-gcd one, (d,s)=1, gcd(d,U) divides \kappa, hence is at most O(K) on far \kappa. A naive very-large-common-content deletion on this unit branch would therefore be vacuous. No such deletion is claimed here.

Independent review requested for (2), the polynomial reduction identity, nonzero resultant including composite q, and the actual physical row recovery.

Independent internal Review passed Sections 1–2, including the q-adic nonzero resultant, physical divisor recovery, and actual full-row reconstruction. No generic aggregate or endpoint is asserted.
