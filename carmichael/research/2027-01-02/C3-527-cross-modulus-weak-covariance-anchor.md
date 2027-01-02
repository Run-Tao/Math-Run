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

Independent mathematical AI cross-check passed the preceding section, within the stated scope.

## 4. Exact symplectic factorization with a genuine FULL primed anchor

This simplification targets only the sufficient true h=0 factorial covariance. In (2) positively restrict the primed rows to genuine FULL lifts: both m_i' and k_i' integral in their original masks. This still contains all actual off-factorial tuples, and further reduces the raw population. The first sample need only be the original enlarged physical q,s,t difference tuple. Retain d=a2−a1, H=a1+a2, and write m_*' for the unique CRT class modulo L with components m_i'. Define
  F(q,s,t,δ)=−overline(Ls)_q/q−t dbar_L²(Hδ+s t)/L,
  ξ'=dbar_L m_*'−s't' dbar_L² (mod L).
Let F' denote the same expression with primed physical variables. For any genuine primed weak lift, (3) has exact phase
  e(n[t'F−t F' +t'(t−t') ξ'/L]).                              (6)
Proof: multiply c_i in (1) by overline(qq') modulo a_i, then combine via CRT. Since qbar≡−t dbar, q'bar≡−t' dbar and (w'−w)/a_i=(L/a_i)(δ'−δ)≡H(δ'−δ) modulo a_i, the L numerator becomes
  −(t'−t)t' dbar m_*' +H t t' dbar²(δ'−δ)
  −t'dbar²(s t²−s't'²)                                         (7)
modulo L. The last term follows from D_s(qq')bar²=s qbar²−s' q'bar². Combine (7) with the two q-factors in (3), expand (6), and the expressions coincide. For a genuine FULL primed lift, a_i|q'm_i'+s' gives m_*'≡s't'dbar modulo L, so ξ'=0. The phase is then exactly the antisymmetric pairing e(n[t'F−tF']). No independent L oscillator remains, and the primed variables enter F' through their genuine physical difference labels. This uses the full integrality mask, not arbitrary modulation or a stationary approximation.

The enlarged population summed over all a pairs is now at most X^epsilon M times the actual ordered full pair count: at each fixed a pair there are O(X^epsilon M) first raw tuples, and every primed full tuple is an actual pair. On the cap the elementary total full-pair upper bound BM K=Z38 therefore gives population Z56, and the zero mode of this new projection is at most Z28 (rather than Z34 for the earlier enlarged weak covariance). Any stronger actual pair count would improve this positive zero estimate accordingly. This is not an a priori proof of the nonzero term; it permits a self-dependent estimate with the actual pair count as input, provided that estimate is genuinely signed.

There are also two exact phase transports. First, for the genuine weak modular-only anchor Θ and integer J=a2m2−a1m1 (with residue h defined there),
  d F ≡ Θ−δ/(q s) ≡ J/(qL)+h/L (mod 1).                       (8)
The first follows d≡Lδ (mod q) and reciprocity for −δ sbar_q/q, and the second from Θ≡(U+t)/(Ls)+h/L and qU=s J+d, qt+d=Lδ. Hence a genuine full F lies near a rational denominator |d|, with offset J/(d qL) modulo 1/|d|; this does not justify unproved generic spacing of enlarged raw F. Second, exact reciprocity gives
  F≡D_int/(Ls)−1/(q Ls) (mod 1),
  D_int=qbar_(Ls)−s t dbar_L²(Hδ+s t) (mod Ls),
where gcd(q,Ls)=1 and the product Ls is used even when L and s overlap. In particular D_int≡qbar_s≡−overline(b²)_s (mod s). The pure pairing can therefore alternatively use denominator L s s', with the exact real correction −t'/(qLs)+t/(q'Ls'); on |n|≲Z28 X^epsilon, |t|,|t'|≲Z12 this correction multiplied by n is O(Z^(−35) X^epsilon). Keep it exactly unless an explicit error budget is used. The rational transported numerator has the natural D_c scale on a short hit (L s s'/N=Z32), not an independently proved second spacing condition. No generic high-frequency mean is claimed.

Independent audit requested of (6)–(8), full restriction and raw/zero normalization, all overlaps, and scope.

## 5. Exact common rational slope, full-u residue and alias geometry

In the pure symplectic phase (6), the rational slope is explicit using only the fixed labels:
  ρ=overline(d)_{a1 L}/(a1 L) (mod 1).
Indeed gcd(d,a1 L)=1. For any enlarged raw physical tuple, with D_int from §4, define the single integer class
  J0=a1 D_int−t overline(d)_{a1 L} s (mod a1 L s).                (9)
There is no coprimality assertion between a1,L,s. Then
  F−tρ ≡ J0/(a1 L s)−1/(qLs) (mod 1).                           (10)
Remarkably J0 is an exact full-u1 anchor, not just a phase diagnostic. For any integer J in that class, qJ≡a1 (mod s) because D_int≡qbar_s. Thus n=(qJ−a1)/s is integral. From (9) and q D_int≡1−s q t dbar_L²(Hδ+s t) (mod Ls), divide the actual factor s after subtracting a1 to obtain
  n≡−a1 q t dbar_L²(Hδ+s t)−q t dbar_(a1 L) (mod a1 L)
   ≡1+a1 dbar_L(a1 δ+s t) (mod a1 L).                           (11)
The last line uses qt=Lδ−d twice, d dbar_(a1 L)≡1, and H−a2=a1. In particular n≡1 modulo a1, so m1=(n−1)/a1 is integer and m1≡dbar_L(a1 δ+s t) (mod L). Set m2=m1+δ. Modulo a1, m1≡s t dbar≡−s qbar. Modulo a2, m2≡dbar(a1 δ+s t)+δ=dbar(a2 δ+s t)≡−s qbar. The exact equation qJ=s n+a1 gives the first weak lift; the second follows m2=m1+δ and q t=Lδ−d, since δ≡a1bar_q−a2bar_q modulo q. Hence both genuine full equations hold algebraically, with u1=J, and integer k_i=(u_i+m_i)/a_i. The real positivity/interval/pruning masks must be imposed separately; (9) does not assert a lift in their prescribed short intervals.

Conversely any first full solution has the same u1 residue class. To see uniqueness, both full m congruences determine m1 modulo qL (q coprime L). A shift by qL in m1 shifts u1=(s(a1m1+1)+a1)/q by a1 L s, exactly (9)'s modulus. The constructed class is nonempty algebraically and obeys all full congruences, hence every genuine full u1 belongs to it. On such full rows (10) is therefore the explicit identity
  F≡tρ+u1/(a1 L s)−1/(qLs)
   =tρ+(m1+1/a1)/(qL) (mod 1).                                  (12)
This supplies the missing common slope without synchronizing phases across arbitrary weak labels. The original physical u1~U0 window has harmonic length a1 L s/U0~Z40 at cap, equal to the original full m-anchor qL/M; no independent second oscillatory saving is claimed.

Now fix a genuine full primed anchor and a raw first tuple in the positive cross projection (2). Its short hit necessarily has
  ||t'(F−tρ)|| ≲ W/(qq'L)=O(Z^(−28)),                             (13)
because t(F'−t'ρ)=t(m1'+1/a1)/(q'L)=O(Z^(−28)). Here ||·|| distance to nearest integer, and all constants fixed. For a fixed raw first tuple write θ=F−tρ mod 1 with any real lift. If two nonzero signed t'_1,t'_2~≤T satisfy (13), the approximating integers j_i with |t'_i θ−j_i|≲Z^(−28) obey
  |t'_2 j_1−t'_1 j_2|≲T Z^(−28)=o(1).
Thus all such approximants j_i/t'_i are the SAME reduced rational j/v (v>0, v≤O(T)), including the signed t' convention. Every admissible primed |t'| is a multiple of v. This is a genuine simultaneous alias-denominator rigidity for actual full primed anchors. On v=1 and high |t'|≈T, (13) puts θ within O(Z^(−40)) of an integer; (10) then places J0 in a signed O(U0) window (the exact tiny correction is smaller). By (9)–(11) these are exactly full-u lift candidates in that enlarged real interval, not an auxiliary independent count; the true original m,u,k masks still govern the desired subset. Thus this structural alias removal alone does not prove the generic v=1 line occupancy bound. No false contraction is inferred from the alternative expression.

The relevant self-improving target is worth emphasizing: write S for the actual pair count on the surviving cap mask and E for its true full off-factorial covariance. Then S≪A²+A√E. If one can prove E≪X^epsilon F0 S with F0≤Z8 (for example a uniform positive projected row bound or an actual signed mean per full second anchor), it follows algebraically that S≪X^epsilon A²(1+F0)≤X^epsilon Z34. This is weaker than a Z4 row cap derived by freezing an old S≤Z38 estimate; it uses the actual S itself. The zero mode of the present projection per full row is only M/N=Z^(−10). The nonzero signed or true occupancy bound F0≤Z8 is OPEN; the common slope and alias identities do not imply it without new arithmetic input.

Independent mathematical AI cross-check passed the preceding section, within the stated scope.

Independent mathematical AI cross-check passed Sections 1–5, including exact symplectic phase, common slope and physical full-u alias identity. No row bound, independent oscillator, signed mean or external peer review is implied.
