# Direct second-moment transfer through light fibers, and a uniformly four-factor signed pair anchor

January 2, 2027. Independently internally reviewed working reduction. This is a direct 1/3 endpoint reduction, NOT a proof of the missing signed estimate. Its essential point is to apply a second moment directly to Codex26's light fibers, rather than using a pair estimate only to bound the third factorial moment through a pointwise K loss. The same already proved heavy-fiber argument handles the other fibers unchanged. The result is a strictly weaker sufficient pair target on many boxes, including the maximal-G box. The actual full pair anchor then admits a larger low-conductor deletion, making the remaining raw frequency uniformly involve both q=bc factors (and, in the joint qL chart, both local a labels).

## 1. Direct low-gcd pair transfer on the entire Codex26 domain

Use exactly the full-equation normalization of Codex24/26:
  k a b c=m(ab+ac+bc)+a+b+c,
with a<b<c pairwise coprime, m,k positive integers, dyadic A,B,C,M, Q=BC and A Q M³≲X. The existing divisor reductions handle M>=Q and all boxes outside the Codex26 surviving domain. The individual gcd(a,b+c)>=X^(1/39) sector is already removed by Codex24. Hence we consider M<Q and Q<=X^(1/3) on that domain, and take only the remaining actual neighbors in each fiber (b,c). Each distinct a determines at most one m and k, since m≡−a_bar−s_bar mod q and M<q.

As in Codex26 set
  G₂=A sqrt(MQ)/X^(1/3),
  G₃=max(A² M^(2/3)/X^(1/3), (A Q^(1/3) M^(2/3)/X^(1/3))^(3/2)),
  G=max(1,min(G₂,G₃)).
Define L₂(G) to be the aggregate number of ordered distinct actual pairs of the remaining neighbors with gcd(a1,a2)<G. We claim the direct transfer

  N << X^epsilon [ X^(1/3) + sqrt(Q L₂(G)) ].                   (1)

Proof. For a fiber of size n, let H be the number of ordered distinct pairs with gcd>=G. Fibers with n<6 cost O(Q). A light fiber has n>=6 and H<n²/20. Then its low-pair count is n(n−1)−H>= (5/6−1/20)n²>= c n² with an absolute c>0. Summing n over all these light fibers and using Cauchy over O(Q) possible (b,c) gives O(sqrt(Q L₂(G))).

For heavy fibers H>=n²/20 use the two exact cases of Codex26, WITHOUT any bound for the low pair target.
* If G₂<=G₃, their total neighbor mass is << X^epsilon sqrt(Q A² M/G²) by the reviewed Codex24 high-mutual-gcd pair cap and Cauchy. This is <=X^epsilon X^(1/3), since G>=G₂.
* If G₃<G₂, choose one vertex in each heavy fiber incident (in the oriented counting convention) to at least n/20 high-gcd neighbors. Since each gcd divides that vertex's a₀, one divisor d|a₀ with d>=G divides at least r>=n/(20 τ(a₀)) distinct neighbors. Choose one such class per fiber, as in Codex26. If r<3 then n<<X^epsilon, and this fiber contributes at most a divisor loss times O(1). Otherwise its ordered distinct triples number r(r−1)(r−2)>>r³ and all three pair gcds are >=G. Thus their product is >=G³. Summing one selected class per heavy fiber, Hölder and reviewed Codex24 S₃(P) bound give
   N_heavy << X^epsilon [ Q + Q^(2/3) S₃(G³)^(1/3) ]
           << X^epsilon [ Q + A² M^(2/3)/G + A Q^(1/3) M^(2/3)/G^(2/3) ]
           << X^epsilon X^(1/3),
  since G>=G₃. These actual high-common-divisor triples are handled by an already proved estimate; no bound on L₂ or L₃ is assumed.
The same arguments include G=1: the light-fiber set is empty for n>=6, and heavy fibers are counted by the selected case. This proves (1). No use of a hypothetical distribution of low pairs, collinear deletion, or pointwise K bound is made in the light-fiber Cauchy step.

Consequently a sufficient remaining estimate for the full direct endpoint is just

  L₂(G) << X^epsilon X^(2/3)/Q.                                (2)

Summing (1) over the inherited surviving dyadic boxes would give C₃(X)<< X^(1/3+epsilon) if (2) were proved. The pair target is not proved in this note.

Comparison with the older pair-to-triple transfer: K=M/A. Its sufficient target L₂(G)<<X/(K Q²) is never weaker than (2) on the surviving domain, because B₁=y+w>=1/3 and z>=x give KQ>=X^(1/3). Moreover Gemini ST-14b's sufficient conditional pair saving
  L₂(G) << X^epsilon (M/Q) T(A²+Q)
where T=5A²M/Q has right side asymp A²M²/Q. This is <=X^epsilon X^(2/3)/Q since A²<=Q and A Q M³≲X imply AM≲X^(1/3). Thus (2) is uniformly weaker than the displayed ST-14b target, not an isolated numerical shortcut. At maximal-G vertex X=Z^99, (A,B,C,M)=(Z^13,Z^15,Z^17,Z^18), Q=Z^32, the new pair target exponent is 34 rather than the earlier 30 (K lifting), and the unweighted necessary pair difference count is about Z^44. This is a useful strict reduction in the required signed saving.

## 2. Necessary full differences and relaxed count (with both possible anchors)

For a pair in (2) set q=bc,s=b+c, r=gcd(a1,a2), and
  t=(a1a2(m2−m1)+a1−a2)/q,    d12=(q t−a1+a2)/(a1 a2).
The actual conditions give t≠0, |t|<=T, d12 integer divisible by r, and q t≡a1−a2 mod a1 a2 r. Retain all these necessary conditions and a_i coprime to q, b,c coprime, r<G, individual gcd mask, and optionally |d12|<M. Denote this enlarged physical difference set by D_pair. The full m anchor is not presumed in its count.

For a fixed r and fixed a1,a2 put e=gcd(a1 a2 r,a1−a2)/r. By actual necessary congruence, gcd(t,a1a2r)=r e. Thus t has O(T/(r e)) possibilities (nonzero); q has one residue class modulo a1 a2/e, hence O(1+Q e/A²) possibilities, with divisor-many positive factor pairs b,c. Counting the O(A²/r²) positive choices of a1,a2 (multiples of r) proves, as in Codex24,

  #D_pair(r) << X^epsilon T(A²+Q)/r³.                          (3)

In particular with D₀=T(A²+Q) asymp A²M,
  #D_pair << X^epsilon D₀,
  Σ_{D_pair} 1/(q L) << X^epsilon D₀/(Q A²),   L=lcm(a1,a2)=a1 a2/r.      (4)
The weighted sum uses q asymp Q, L asymp A²/r, and ∑r^-2 converges. For r on a dyadic R scale, the two bounds improve respectively by R^-2 and R^-1.

The mod-q anchor alone is
  m1≡r_q=−a1bar_q−sbar_q mod q.
It enforces the mod-q condition for m2=m1+d12 because d12≡a1bar_q−a2bar_q mod q. As a necessary majorant we may just impose the m1 interval, which enlarges beyond true m2 and the mod-a labels.

The joint full anchor also uses
  δ≡0 mod a1, δ≡d12 mod a2,
  r_L=−s qbar_L−δ mod L.
Generalized CRT for δ is valid because r|d12. Since (q,L)=1, there is one r_* mod qL with these two anchors. If one common m1 lift and m2=m1+d12 lie in the original intervals, all original full congruences are enforced (and positive integer k follow); for a majorant we can again retain only the m1 interval. This is the already independently verified joint anchor, not two independent m lifts.

## 3. Uniform high-q raw conductor in the simpler q-only pair anchor

Choose fixed smooth nonnegative w>=1 on [1,2], compact positive support. The smooth periodic q-anchor window is
   W_q=(M/q) Σ_{n∈Z} w_hat(nM/q) e(n r_q/q).
Summing W_q over D_pair majorizes (2). For e_q=q/gcd(n,q), the modes e_q<=F have absolute coefficient mass
  << X^epsilon (M+F)/q
by divisor sampling of n in multiples of q/f, f|q,f<=F, and rapid decay. Summing (4), total low-mode contribution is
  << X^epsilon (M+F) D₀/Q.
Choose a suitably large fixed multiple of the adaptive threshold

  F_dir=X^(2/3)/D₀ asymp X^(2/3)/(A² M).                       (5)

The term M is already within this budget, since AM<=X^(1/3) as checked above and D₀ asymp A² M. Thus low modes fit the direct target (2), including n=0.
The remaining q-only signed sum has raw e_q>F_dir. In fact every remaining mode has nontrivial raw indices in BOTH physical factors b and c uniformly over the relevant boxes. For this, set x,y,z,w=log_X(A,B,C,M). The verified inequalities V₀=x+y+z+3w<=1, B₂=x−y+2w>=1/3, x<=y imply
   2x+w+z=V₀+x−y−2w<=2/3+2(x−y)<=2/3.
Hence F_dir≳ C (even F_dir/C≳(B/A)^2), and the fixed constant may be chosen so F_dir>2 max(B,C). Since b,c coprime, e_q=e_b e_c with e_b=b/gcd(n,b), e_c=c/gcd(n,c). If either e_b=1 or e_c=1 then e_q<=2 max(B,C), excluded. On a dyadic r~R the threshold can be raised to F_dir R² by (4); if it exceeds all q then the whole dyadic pair sector is already counted within target. None of these raw conductor statements assert that a varying phase numerator is a unit.

The exact phase is
  r_q/q ≡ −a1bar_q/q−sbar_q/q
        ≡ qbar_(a1)/a1 + qbar_s/s −1/(a1 q)−1/(s q)
        ≡ qbar_(a1)/a1 − overline(b²)_s/s −1/(a1 q)−1/(s q)
              (mod 1),
with gcd(s,q)=1 and q=b(s−b)≡−b² mod s. It can alternatively be reciprocated to the modulus b², giving e_{b²}(n sbar) plus its exact small real correction. Those true centers and phases must remain in the high residual. No cancellation is shown simply from broad q factors.

## 4. Joint qL anchor: four raw factor groups uniformly necessary

For the one joint residue r_* as in §2, use
  W_joint=(M/(qL)) Σ_n w_hat(nM/(qL)) e(n r_* /(qL)).
The low total raw conductor e=qL/gcd(n,qL)=e_q e_L<=H has absolute mass << X^epsilon (M+H)/(qL) per tuple. By (4), its aggregate is <= X^epsilon (M+H) D₀/(Q A²). Choose

  H_dir=A² F_dir = X^(2/3) A²/[T(A²+Q)] asymp X^(2/3)/M.       (6)

Again choose a sufficiently large fixed factor, without changing the exponent or the admissibility of the deletion. This fits target (2) and includes the zero mode. On dyadic r~R the threshold strengthens to H_dir R.

Every surviving signed joint mode thus satisfies e_q e_L>H_dir (or adaptive H_dir R), so
   e_q>H_dir/L ≳ F_dir r,
   e_L>H_dir/q ≳ X^(2/3)/(M Q).
The q-side e_q bound forces both physical factors on all surviving boxes exactly as in §3. The L-side also forces BOTH local-label excesses uniformly. Indeed B₂ and x<=y give w>=1/6, so x+y+z+w=V₀−2w<=2/3. Thus X^(2/3)/(M Q)≳ A. Choose constants in (6) making the high condition e_L>2A. For e_i=a_i/gcd(n,a_i) and P_i=e_i/gcd(e_i,r), i=1,2, the overlap formula is
   e_L=gcd(e_L,r) P1 P2,
with P1,P2 mutually coprime (only the unique larger a_i valuation can contribute a prime power beyond r). Moreover gcd(e_L,r) P_i divides a_i, hence has size <=2A. If either P_i=1, e_L<=2A, excluded. Each complementary P_i is in fact >H_dir/(2A q), or that bound multiplied by R on dyadic r~R. Both raw label excesses survive; one can choose either anchor and the other has genuine non-anchor excess. This is an exact prime-power statement, not an unsupported independence of actual phase numerators.

At maximal-G X=Z^99, H_dir~Z^48, e_q>scale Z^22 and e_L>scale Z^16. Compare earlier indirect triple-via-pair cutoff H_pair~Z^44. Direct pair transfer strengthens the required high conductor set substantially and reduces the signed target required to finish.

The exact joint phase is the independently verified identity
  r_* /(qL) ≡ −overline(a1 L)_q/q−overline(s L)_q/q
               −s qbar_L²/L−δ qbar_L/L  (mod 1).
The q-side CRT factors are e_b(−n(a1+c) overline(a1 c² L)_b) and e_c(−n(a1+b) overline(a1 b² L)_c). Those numerators can cancel local denominators. The non-anchor label excess lifts to the exact reviewed prime-power hyperbola trace by reanchoring, as detailed in the joint anchor note. Signed coupling of the broad q and local factors remains the missing estimate.

## 5. Precise scope

Either the q-only high signed difference mean of §3 or the smaller genuine-full high signed pair mean of §4, bounded by O(X^epsilon X^(2/3)/Q), would prove (2) and then the full 1/3 endpoint through (1) and the inherited box reductions. The q-only version enlarges the full anchor and so may be harder despite fewer phase factors; no false equivalence of their high terms is asserted. The new work changes the sufficient target from an all-low-gcd triple estimate or an unnecessarily strong pair-to-triple estimate to a direct light-fiber pair estimate. All heavy cases already have a proof. High-sector arithmetic and generic signed cancellation are OPEN. Independent hostile mathematical review completed (FULL PASS for §§1–5 within the stated hypotheses), including direct light-fiber transfer, all thresholds and scope. The signed residual remains open; external human review pending.