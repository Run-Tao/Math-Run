# Pure modular short Y-anchor on genuine weak pairs, including L,s overlap

January 2, 2027. Exact simplification of the reviewed large-P anchor and its phase transport. This uses the genuine weak lifts and the actual scale U0≪s; not a new independent small carrier, and no signed high mean is claimed.

## 1. Definitions and PRODUCT congruence

Use the r=1 setting and signs of the checked large-P anchor: d=a2−a1≠0, H=a1+a2, L=a1a2, q=bc, s=b+c, a_i positive coprime each other and q, q,s coprime. Retain true integer weak m_i in their physical dyads with
  u_i=(s(a_i m_i+1)+a_i)/q ∈Z,
  k_i^*=(u_i+m_i)/a_i (rational until full integrality),
  j_*=k_2^*−k_1^*, δ=m2−m1,
  t=(Lδ−d)/q ∈Z.
The exact identities are
  qt+d=Lδ,
  qU_*=sJ_*+d, U_*=u2−u1, J_*=a2 m2−a1 m1,
  J_*=Hδ+s t−L j_*.
In particular L j_*∈Z and the genuine WEAK integer Y=U_*+t satisfies
  q Y=s J_*+Lδ.                                      (1)
At the physical cap |U_*|≲U0=AM/B=Z16, |t|≲T≪U0; generally T/U0≈A/C<=1, so |Y|≲U0. The latter holds BEFORE full k integrality.

The modular part of the reviewed weak-mask P phase is
  Θ=−t dbar_L(Hδ+s t)/L + δ qbar_s/s.
Choose its integer numerator modulo the PRODUCT Ls,
  e_Θ≡−s t dbar_L(Hδ+s t)+Lδ qbar_s   (mod Ls).        (2)
This is well-defined using any integer inverse representatives and does NOT presume gcd(L,s)=1 or a CRT independence. Because qt≡−d mod L with d unit L and q qbar_s≡1 mod s, multiplying (2) by q gives the exact product-modulus congruence
  q e_Θ≡s(Hδ+s t)+Lδ             (mod Ls).
Subtract (1), retaining the full sL factor, to get
  q(e_Θ−Y)≡s L j_*             (mod Ls).              (3)
In particular e_Θ≡Y mod s since q unit s. We have not replaced the product modulus by the lcm at the overlapping primes.

## 2. Unique short hit = exact full integrality, no real phase

Restrict to physical dyads with U0/s power-small (or fixed constants small enough for the support widths below). This is true at cap U0/s=Z^-1; no assertion on balanced boxes with U0~s. Choose fixed nonnegative smooth compactly supported w that is >=1 on all actual |Y|/U0 ranges; its support gives |e|<=C U0. Consider the purely modular positive window
  W_Θ= Σ_{e∈Z, e≡e_Θ (Ls)} w(e/U0)
     = (U0/(Ls)) Σ_{n∈Z} w_hat(n U0/(Ls)) e(n Θ).     (4)
No R_V correction, physical V, or κ-grid is inserted. This is exact Poisson on a single product period Ls.

If a genuine weak pair is full, j_*∈Z, so (3) and q unit Ls imply e_Θ≡Y mod Ls, hence W_Θ>=1.
Conversely a short integer hit e in (4) has e≡Y mod s by (3); both |e| and |Y|≲U0 and their difference strictly smaller than s on the stated dyad. Therefore e=Y exactly. Substitution back into the PRODUCT congruence (3) forces s L j_* to be an integer multiple of Ls, so j_*∈Z. This inference is valid even when gcd(s,L)>1; it would fail if one used only a mod-L congruence and tried to cancel s. As k_i^* denominators divide the coprime a_i, their integer difference makes both k_i^* integers. Thus (4) is an exact BOTH-full integrality test on genuine weak rows up to the usual positive smooth weight and original narrower k masks (which can still be retained if a count identity is desired). At most one short integer hit per weak tuple because Ls≫U0. No arbitrary relaxed t/δ tuple is called a full row without these weak lifts.

Equivalently write h≡qbar_L (L j_*) mod L. Dividing (3) by Ls via q unit gives
  Θ≡Y/(Ls)+h/L (mod 1),                              (5)
using the actual product residue, even with overlap. This agrees exactly with the reviewed phase transport. Different h have separation 1/L up to the actual Y/(Ls)=O(U0/(Ls))=o(1/L); h=0 iff full integrality. Equation (5) explains why completing n on a true tuple returns the original residual/full condition, not a free independent distribution.

## 3. Weight, low conductor and actual remaining signed problem

The harmonic length in (4) is Ls/U0=Z^27 at cap; there is NO real κH/P or Ht/L² derivative budget. The denominator Ls and scale U0 carry only the physical dyadic dependence; the actual weak masks and discrete δ,t,Y may not be smoothed away.

The necessary difference population bound for coprime a labels is X^epsilon A² M, hence Σ 1/(Ls)≲X^epsilon M/C, using L~A²,s~C. The zero coefficient total is ≪X^epsilon U0 M/C=X^epsilon A M²/Q, cap Z^17. This meets the direct target uniformly since A²<=Q and A Q M³<=O(X) imply AM<=O(X^(1/3)), M<=O(X^(1/3)) in the relevant domain. The actual weak set is a subset; dropping it for this positive zero term is safe.

For completeness raw e_n=Ls/gcd(n,Ls), divisor sampling of modes e_n<=F gives coefficient mass ≪X^epsilon(U0+F)/(Ls) per tuple (as in the checked anchor cutoffs). Therefore one may delete
  F≈X^(2/3)/(B M)
with fixed sufficiently large constants, since F M/C=X^(2/3)/Q. This is a raw total threshold, not a product of independent L,s conductors. At cap F=Z^33. The inequalities e_n<=s·(L/gcd(n,L)) and <=L·(s/gcd(n,s)) hold even when L,s overlap, hence remaining raw label conductor >Z^16 and physical s conductor >Z^7 at cap; since a1,a2 coprime and each size Z13, both actual local raw a factors are nontrivial. No assertion that every phase numerator is a unit. The low clipping is a consequence of the simplification, not the desired high mean.

The generic nonzero high signed sum in (4) remains the exact actual pair difficulty. At fixed a pair, genuine weak tuples with residue h as in (5) have same-h collision energy; a sufficient averaged energy bound is the previously noted ≤Z^42 over all a pairs. Distinct h cannot yield this by themselves because the diagonal weak population and same-h incidences still need control. This note removes extra real/modular phase complexity AND makes the short integer test exact even on L,s overlap, but provides no high signed estimate, no far pair closure, no global C3 claim.

Independent internal Review passed the PRODUCT congruence including overlaps, short uniqueness, both rational denominators, Poisson normalization and low weights. Genuine weak-mask equivalence only; no signed high mean claimed.
