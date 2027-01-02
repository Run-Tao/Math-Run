# Cross-modulus projected anchor for actual distinct-q same-residue weak covariance

January 2, 2027. Positive projection with exact phase and stronger first-lift equivalence. The nonzero harmonic estimate is OPEN. All signs and weak hypotheses are those of the reviewed cross-plane and modular-only anchors. We work at r=gcd(a1,a2)=1 on the actual cap (or boxes with all displayed strict inequalities).

## 1. Raw population and cross residue

At fixed distinct a1,a2~A put L=a1a2,d=a2−a1. Actual weak samples have q=bc,s=b+c and q'=b'c',s'=b'+c', with positive coprime factor pairs, q,s and q',s' coprime, q and q' units L. Their signed short differences obey
  qt+d=Lδ, q't'+d=Lδ', 0<|t|,|t'|≲T=A²M/Q.
In particular t,t',d are units L. Assume q≠q', M≪Q,T≪L,Q≫L, and retain a genuine second weak lift m_i' in the physical range, n_i'=a_i m_i'+1. It is unique when present: m_i'≡−abar_i−s'bar (mod q'), interval length O(M)=o(q'). In this projected relaxation the first sample need only obey the signed difference congruence and physical q,s factors; no first weak m is assumed. This is a positive enlargement of all genuine off covariances.

Set w=qt,w'=q't', η=(q qbar_s−1)/s, η'=(q' q'bar_s'−1)/s', D_s=q'^2 s−q²s'. The reviewed integer cross representative from a genuine pair is
  C=w'm_i−w m_i'+(w'−w)/a_i,
  C≡B_*=w'η−wη' (mod qq'), |C|≲W=Q T M.
The integer B_* is defined on all enlarged samples. No gcd(q,q') is needed, because this congruence is modulo the PRODUCT qq'. At cap W≪qq', so C is the unique short representative if it exists. Also same-h imposes
  C≡c_i=(t'−t)q m_i'+(w'−w)/a_i−t'D_s overline(qq') (mod a_i).  (1)
Every term is integer modulo a_i (including (w'−w)/a_i by L|w'−w). The coprime labels combine c1,c2 to one class c_L modulo L. Since gcd(qq',L)=1, (1) and C≡B_* modulo qq' give one class C_* modulo P=qq'L. This is necessary for every genuine same-h covariance, including overlapping q,q'. If retaining C≠0, reject the enlarged samples with B_*≡0 (mod qq') outright: on |C|≲W=o(qq'), genuine C is zero iff this condition holds. Distinct q and this exact nonzero mask can remain throughout. Dropping the mask positively also bounds the nonzero sector; do not infer estimates for an arbitrary signed mask.

For each fixed ordered a pair, the number of physical first tuples before first weak lifts is ≪_ε X^ε T(1+Q/L)≪X^ε M: choose signed nonzero unit t and q from the one residue qt≡−d mod L, then divisor-many positive factors. The same holds for the genuine second weak sample (unique m_i' after physical tuple). Thus the enlarged cross population is ≪X^ε A² M², no diagonal weak population assumption.

## 2. Positive Poisson projection and exact all-overlap phase

Choose fixed nonnegative smooth compact bump ψ≥1 on an interval that covers C/W for all physical pairs. The count of genuine distinct-q nonzero-C same-h tuples is majorized by
  Σ_enlarged Σ_{C≡C_* (mod P)} ψ(C/W)
 = Σ_enlarged (W/P) Σ_{n∈Z} ψhat(n W/P) e(n C_*/P),             (2)
with Fourier convention ψhat(ξ)=∫ψ(x)e(−ξx)dx, e(x)=exp(2πix). These signs follow by periodizing ψ(C/W); all constant choices fixed. The positive majorant may use the physical nonzero mask from §1, and q,q' actual dyads. A dyadic |C|~W_c version replaces W by W_c, increasing the harmonic length; (2) is the whole short window, not a uniform bound at the same harmonic length on every tiny dyad.

By CRT across qq' and L, then elementary fraction splitting, its phase is exactly
 e(n C_*/P)
 = e_L(n overline(qq') c_L)
   e_q(−n t' overline(Ls))
   e_{q'}(n t overline(Ls')).                                      (3)
Indeed e_{qq'}(n Lbar B_*) splits by its numerators q't'η and q tη', not a CRT assumption on q,q'; η≡−sbar (mod q), η'≡−s'bar (mod q'). The L part itself equals the two factors
  ∏_{i=1,2} e_{a_i}(n overline((L/a_i)qq') c_i).
Thus the shared t,t' and genuine m_i' remain; no artificially independent coefficients or inverse phases. Reciprocity if desired gives the q factors as
 e_{Ls}(n t' qbar) e_{Ls'}(−n t q'bar)
 × e(−n t'/(q Ls)+n t/(q' Ls')).
Here gcd(q,Ls)=gcd(q',Ls')=1 only; L,s need not be coprime. Real corrections must stay with the weight (or be bounded by explicit derivative margins), not dropped formally.

At cap A=Z13,Q=Z32,M=Z18,T=Z12,L~Z26,W=Z62,P~Z90, harmonic length N=P/W~Z28. Smooth decay in (2) permits truncation |n|≤N X^ε with arbitrary negligible error against polynomial population; dyadic P comparable. The absolute zero mode is
  ≪ X^ε A²M² W/(Q² L)=X^ε M² T M/Q
 = X^ε Z34,
eight powers below the factorial covariance target Z42. The nonzero harmonics remain a truly coupled signed mean of (3); the complete absolute triangle merely returns population Z62. No nonzero signed estimate is asserted.

## 3. Exact first-weak lift refinement (distinct from the weaker projection)

A stronger congruence can encode the omitted first weak lift exactly, without assuming gcd(t',q q')=1. For genuine second rows put
  V_i'=(n_i'−a_iη')/q' ∈ Z,
  a1 V2'−a2 V1'=t'.
The first equation follows from q'|s'n_i'+a_i, η'≡−s'bar (mod q'). Every possible C≡B_* (mod qq') is written C=B_*+q q' j with j∈Z. The plane relation w'n_i−w n_i'=a_i C becomes
  n_i=a_i η+q V_i,
  t' V_i=t V_i'+a_i j.                                             (4)
For the first weak n_i to exist, it is necessary and sufficient that
  j≡−t V_i' a_i^{-1} (mod |t'|),                                  (5)
with both labels giving the same class since a1 V2'−a2 V1'=t' and t' unit L. In fact (5) gives integer V_i; (4) gives q|s n_i+a_i. The exact plane relation also gives n_i≡1 (mod a_i), since w,w'≡−d (mod a_i) are units and n_i'≡1. So m_i=(n_i−1)/a_i is integral. Its difference is exactly δ=(qt+d)/L from (4) by determinants. Retain the genuine first m and u positivity/interval masks; they pull back to explicit affine intervals in C at fixed enlarged tuple. Conversely every genuine first weak row gives integer V_i satisfying (4),(5). This proof never cancels a possibly nonunit t' modulo q.

Thus first weak lifts correspond exactly (with their actual interval masks) to C=B_*+q q' j in the unique j class (5), combined with (1) for same-h. Because gcd(q q',L)=gcd(t',L)=1, (1) also determines one j class modulo L. There is a unique j class modulo |t'|L, hence C class modulo q q' |t'| L. This is a lift of an integer j, not CRT of overlapping q q' and t'. It gives an exact stronger anchor, with variable first-m intervals known from (4), but its harmonic length can be up to Z40 for W-scale at cap; the weaker positive projection (2) has the better Z28 frequency range. No claim that the extra t' factor provides an independent oscillator or a signed saving. The two anchors must not be conflated.

Independent mathematical AI cross-check passed Sections 1–3, including both distinct anchor scopes, genuine physical masks, overlap, and zero-frequency budget. The high signed mean remains open; no external peer review or global exponent improvement is claimed.
