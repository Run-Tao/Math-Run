# Full joint anchor (q,L): exact one-variable Fourier reduction to simultaneously broad q-factor and local-label denominators

January 2, 2027. Independently cross-audited working result. This uses the actual necessary pair differences of Codex 24/26 and the R7 anchor reduction, but imposes BOTH anchor congruences in one periodic window. It does not assume a signed cancellation estimate. It is distinct from independently multiplying mod-q and mod-L windows, which can accept different integer lifts of m1.

## 1. Exact joint anchor

Let q=bc asymp Q=BC, s=b+c, b,c coprime, all a_i asymp A distinct and coprime to q. On the actual full integer equation k_i a_i q=m_i(q+a_i s)+a_i+s with M<=m_i<2M, M<Q, put T=5A²M/Q, t_ij=(a_i a_j(m_j-m_i)+a_i-a_j)/q. Retain all R6/R7 necessary difference masks: t_ij nonzero, |t_ij|<=T, exact relation a3 t12+a1 t23=a2 t13, t12+t23-t13 nonzero if appropriate, r_ij=gcd(a_i,a_j)<G, individual gcd(a_i,s)<X^(1/39), and q t_ij≡a_i-a_j mod a_i a_j r_ij. Define

  d_ij=(q t_ij-a_i+a_j)/(a_i a_j).

These are integers divisible by r_ij and satisfy d12+d23=d13. The relaxed difference data may be enlarged but never assume their sufficiency for an actual tuple. Optionally retain the necessary |d_ij|<M masks. Let L=lcm(a1,a2,a3), and let δ mod L be the unique generalized CRT integer with δ≡0 mod a1, δ≡d12 mod a2, δ≡d13 mod a3. As established in R7, true m1 must satisfy

  m1≡r_L=−s qbar_L−δ mod L.

There is ALSO a true common anchor mod q, namely

  m1≡r_q=−a1bar_q−sbar_q mod q.

Indeed d_ij≡a_i^{-1}−a_j^{-1} mod q automatically from its exact definition, so this second anchor enforces the mod-q condition for every m_i=m1+d_1i. The r_L anchor enforces the mod-a_i condition for every m_i. Since gcd(q,L)=1, the two anchors define a unique residue r mod qL. Conversely any common integer lift m1 for which all m_i=m1+d_1i belong to the positive M intervals satisfies BOTH congruences for every i, and hence the full equation for integral positive k_i. No independence assumption about the anchors is needed. It is legitimate to majorize by retaining only the m1 interval and necessary difference masks; this is an enlargement, not equality of the original triples.

Choose a fixed nonnegative smooth compactly supported w on positive reals with w>=1 on [1,2]. Define the combined anchor window

  W = Σ_{j∈Z} w((r+j qL)/M)
    = (M/(qL)) Σ_{n∈Z} w_hat(nM/(qL)) e(n r/(qL)),                 (1)

with Fourier convention w_hat(t)=∫w(x)e(−tx)dx. This is exact, including tails. Every actual triple gives one contribution >=1 before difference enlargement; qL>M ensures at most one true m1 in the original interval. Thus the sum of W over all relaxed necessary difference tuples majorizes the actual low-gcd triples. It does not accept separate mod-q and mod-L m1 choices.

## 2. Exact local phase, including both q factors

Ordinary CRT in (1) gives

  r/(qL) ≡ r_q Lbar_q/q + r_L qbar_L/L
          ≡ −overline(a1 L)_q/q −overline(s L)_q/q
             −s(qbar_L)^2/L−δ qbar_L/L  (mod 1).                (2)

All bars are at indicated unit denominators. The q-primary part further splits exactly into b and c terms because gcd(b,c)=1 and s≡c mod b, s≡b mod c:

  e_q(n r_q Lbar_q)
   = e_b(−n[overline(a1 c L)_b+overline(c² L)_b])
     e_c(−n[overline(a1 b L)_c+overline(b² L)_c]).               (3)

In particular the local numerators can have arithmetic cancellation, gcd with b equal to gcd(b,a1+c), and gcd with c equal to gcd(c,a1+b), respectively. All raw-conductor deletions below do not assert that these varying local numerators are units. Equation (2) also preserves the dependence δ on the actual differences, not an independent coefficient family.

## 3. Combined low total raw frequency conductor

For each Fourier index n define E(n)=qL/gcd(n,qL), e_q=q/gcd(n,q), e_L=L/gcd(n,L). These are raw index denominator labels with E(n)=e_q e_L since gcd(q,L)=1. The low total conductor part E(n)<=H_c (including n=0) has absolute coefficient mass bounded pointwise by

  O_epsilon(X^epsilon (M+H_c)/(qL)).                            (4)

Proof: for each divisor f|qL with f<=H_c, n of conductor f is a multiple of qL/f. Summing the smooth rapid decay over that arithmetic progression gives O(M/(qL)+f/(qL)); summing divisor labels gives (4).

The reviewed R7 fixed-gcd difference estimate gives, over the same enlarged necessary difference tuples,

  Σ_diff M/L << X^epsilon M³(A³/Q²+G/Q).                       (5)

This is the established signed-anchor zero-mode cost, not a claim of cancellation of nonzero modes. Since q asymp Q, the total absolute contribution of (4) is

  << X^epsilon (M+H_c) M²(A³/Q³+G/Q²).                         (6)

Choose, up to fixed dyadic constants,

  H_c = XQ/[M²(A³+GQ)].                                        (7)

The known individual endpoint bounds for (5) imply H_c>=c MQ (in occupied surviving boxes), so (6) is << X^epsilon X/Q² for H_c or any fixed constant multiple of max(M,H_c). In particular we may choose the harmless constants to ensure H_c>4 A G max(q) uniformly within a dyad, since G<=M/A on the nonempty Codex26 boxes and (7) is at least a fixed multiple of MQ. This deletes all low total raw modes with correct endpoints, without making the two separate anchor phases independent.

Every mode in the remaining signed sum has e_q e_L>H_c, therefore e_L>H_c/q and e_q>H_c/L. R7's two-excess result now applies to e_L: for J=lcm(r12,r13,r23), P_i=(a_i/gcd(n,a_i))/gcd(a_i/gcd(n,a_i),J), the three P_i are pairwise coprime and e_L=gcd(e_L,J)P1P2P3, with gcd(e_L,J)P_i<=2AG. With constants chosen as above, at least two distinct local labels have nontrivial excess, and every complementary product P_jP_k > H_c/(2AG q). This exact prime-power denominator statement remains raw, not actual local phase conductor.

At the maximal-G vertex X=Z^99, A=Z^13,B=Z^15,C=Z^17,M=Z^18,G=Z^5, H_c has exponent 56, q exponent 32, L at most A³ of exponent 39. Thus the residual requires e_L at least scale Z^24 and e_q at least scale Z^17; with a fixed-factor margin in H_c, neither single b- nor c-supported q conductor can remain there. The general sufficient box criterion for eliminating both single q-factor supports is H_c>=constant times A³ max(B,C), rather than an unsupported uniform large-skew assertion. Formula (7) describes the exact adaptive cutoff at every box.

## 4. Additional low q-conductor deletion, and actual determinant content

Independently of the total cutoff (7) we can discard small e_q by using the unweighted difference count, without assuming positivity of other Fourier coefficients. For each divisor f|q, e_q=f implies n is a multiple of q/f. Sampling (1) on this progression gives absolute mass << M/(qL)+f/q; since L>>M on the surviving boxes, summing over f<=F costs << X^epsilon F/q for F>=1. The same elementary union bound permits overlapping low total and low q sectors.

The reviewed Codex24 unrestricted difference count is D_diff << X^epsilon(A²T²+QT²/A), so all e_q<=F_* are admissible for

  F_* = X/[M²(A⁶/Q+A³)],                                    (8)

up to fixed dyadic constants, since D_diff F_*/Q << X^epsilon X/Q². This is generally at least as convenient as H_c/L using the actual q,L scales; the two cutoffs may both be taken. At the cap vertex F_* has exponent 17 as well. When F_*>=constant times max(B,C), the whole one-factor q-conductor sector is removed.

The determinant-content product CRT theorem for the same relaxed difference labels is applicable unchanged: its proof counts qg and factors it; no m lift is necessary unless counting actual triples. Thus on any dyadic true content g=gcd(t12,t13,t23)~D, with all mutual gcds<G and R6 polytope, its bound is

  D_diff(D) << X^epsilon(A²T²/D² + Q T²/(A D)).

Consequently the low q-conductor pruning strengthens at that content scale to

  F_*(D)= X/[M²(A⁶/(Q D²)+A³/D)].                           (9)

This is a uniform adaptive decomposition in actual determinant-content and raw anchor conductor, not an endpoint closure. One can cap F_*(D) at q without harm; if it reaches all q then the unweighted difference count itself fits the endpoint. For generic small D the high q and high total signed mean remains unresolved.

## 5. Exact residual and scope

The sufficient missing estimate is the signed sum over the enlarged actual difference tuples and all n with E(n)>H_c, e_q>F_*(D), of the coefficients in (1) times the exact phases (2)–(3), of size O_epsilon(X^epsilon X/Q²). All original necessary pair differences, true positive factor data q=bc,s=b+c, and mutual/individual masks remain. The reduction enforces a single full-equation anchor instead of independent mod-q and mod-L windows. It adds a high q-conductor requirement to the previously established two-local-label excess condition. It does not prove signed cancellation or assert generic all-box four *actual* local oscillators, since varying phase numerators and factor exponents may cancel. Independent internal mathematical audit completed in the stated scope.


Audit status (January 2, 2027): independent internal mathematical cross-checks completed; no external human peer review. The stated conditional or generic residual bounds remain unproved. This local reduction is not a global endpoint proof.


## 6. Direct pair version: the conditional S₂ transfer with one non-anchor excess

This is a separate smaller signed problem which would suffice for the direct endpoint through the full pair cap of Gemini ST-14b (with distinct pairs, as independently audited). Retain two distinct actual labels a_1,a_2, necessary full difference t=t12≠0, |t|≲T, and the exact congruence q t≡a1−a2 mod a1 a2 r with r=gcd(a1,a2). For low pair gcd r<G, let L=lcm(a1,a2)=a1 a2/r, d12=(q t−a1+a2)/(a1a2), δ≡0 mod a1, δ≡d12 mod a2. These form the same actual combined anchor modulo qL, with all identities in §§1–2 and no fictitious independent lifts.

For fixed r put e=gcd(a1 a2 r,a1−a2)/r. The Codex24 valuation argument gives t a multiple of r e, and q in one residue class modulo a1a2/e, allowing all nonunit/equal-valuation cases (including p=2). For fixed r, there are O(A²/r²) choices of a_i (positive multiples of r); for each such pair e is exact, t has O(T/(r e)) choices by nonvanishing, and q O(1+Qe/A²), with divisor-many factorizations (b,c). Therefore the number of relaxed necessary difference tuples satisfies

  D_pair(r) << X^epsilon T(A²+Q)/r³,
  Σ_diff 1/(qL) << X^epsilon T(A²+Q)/(Q A²).

The second follows from L asymp A²/r, q asymp Q and the convergent sum r^(-2). No actual m anchor is used in these upper bounds. The required sufficient target for distinct full S₂ on the low-gcd pairs is

  S₂,low << X^epsilon (M/Q) T(A²+Q).                            (10)

Indeed all ordered distinct triples with mutual gcds<G have at most X^epsilon K choices of third neighbor per low pair by the genuine full hyperbola argument, K=M/A. Multiplying the right side of (10) by K gives O(X^epsilon [A³ M³/Q² + A M³/Q]) <= O(X^epsilon X/Q²) by A²<=Q and AQM³<=X. Codex26 then transfers to 1/3. No diagonal contribution is imposed on (10).

For the combined smooth anchor (1) of this pair, the low TOTAL raw conductor set e_q e_L<=H_pair has absolute aggregate cost

  << X^epsilon (M+H_pair) T(A²+Q)/(Q A²).

Choose H_pair a sufficiently large fixed multiple of M A²; this cost meets (10). Thus it suffices to estimate the remaining signed high-total pair mean, with every Fourier index satisfying

  e_q e_L>H_pair,       e_q ≫ M r,       e_L ≫ M A²/Q.           (11)

Uniform structural consequences on the actual surviving nonempty Codex26 boxes:
* M>=B follows from B₂>=1/3, which gives w>=1/6+(y−x)/2>=1/6, and V₀>=x+2y+3w>=1/2+3y, hence y<=1/6. Thus by the harmless fixed constant in H_pair the q-side raw conductor cannot be supported entirely in b. On any box M>=C it must involve both b and c.
* e_L is strictly larger than G by a power saving. Set f_pair=2x+w−y−z, γ=log_X G. Because G<=G₃, on its U branch γ<=U−1/3, so f_pair−γ>=w/3+1/3−y−z>=w/3. On its V branch γ<=(3/2)(V−1/3), giving f_pair−γ>=x/2+1/2−(3/2)(y+z)>=x/2. Both use y+z<=1/3. Thus e_L>r always. The two label-wise raw excess factors relative to r satisfy e_L=gcd(e_L,r)P1P2, P_i=e_i/gcd(e_i,r), e_i=a_i/gcd(n,a_i), with P1,P2 mutually coprime. At least one P_i is nontrivial; choose the other label as the anchor j. Then a non-anchor label has genuine excess at some prime. The reanchor correction is e(−n d1j/(qL)); on any smooth Fourier truncation |n|≲X^epsilon qL/M its normalized b,c derivatives are X^{O(epsilon)} since |t|≤T. This is the exact same reanchor operation as in the R7 L-only chart with qL replacing L.

At the cap vertex H_pair=Z^44, e_q>scale Z^18 and e_L>scale Z^12. The q side has both raw factors, the local side at least one non-anchor excess. This is a genuinely smaller signed endpoint target than the triple mean; it is not a proved estimate (10) for its high modes.

## 7. Lifted trace transfer and physical fixed-s Fourier conic

For a non-anchor excess prime p, use the independently reviewed R7 lifted hyperbola trace notation: α=v_p(a_i)>γ=max_{l≠i}v_p(a_l), ν=v_p(n)<α−γ, d0=p^(α+γ), E=p^(α−γ−ν), D=p^(2α−ν), q≡q0 mod d0, A_p=p^ν A', and the actual quotient d_ji=d_*+p^γ R₀ z for q=q0+d0 z mod D. Both pair and triple generalized CRT masks give the same local formula. The qL anchor L-primary phase e_{p^α}(A_p[−s qbar²−d_ji qbar]) differs from the R7 L-only phase e_{p^α}(A_p[−s qbar−d_ji]) only by the multiplier q0bar, fixed because d0≥p^α. Therefore its sharp normalized 2D Fourier bound E/D^(3/2) and odd-p flat support transfer verbatim, with support kl≡(A' R₀)^2 q0bar mod E. The additional q-side factor (3) remains coupled and cannot be treated as an arbitrary bounded external factor.

On the selected branch of pairwise coprime local labels and gcd(a_i,s)=1 for every label, we may instead reciprocate the q-primary phase exactly:

  r/(qL) ≡ qbar_(a_j L)/(a_j L) + qbar_(s L)/(s L)
            −s qbar_L²/L−δ_j qbar_L/L−1/(a_j L q)−1/(s L q)
               (mod 1).                                      (12)

Here j is the chosen anchor. CRT of (12) gives common shared phase e_s(n overline(qL)_s)=e_s(−n overline(L b²)_s), the anchor-label a_j² local phase, and at each non-anchor p^α the previous lifted phase with the additional multiplier

  e_{p^α}( A_p q0bar [overline(a_j)+overline(s)] ).

This extra base factor depends only on b,c mod p^(α−ν), including its s-unit mask. Since α−ν<=floor((2α−ν)/2), it is constant on the stationary lift classes in the restricted Kloosterman calculation of the 2D spectrum. In particular it cannot worsen the local flat coefficient bound; exact odd-p flat magnitude persists on roots where the s-unit mask is satisfied, and is zero otherwise. The small real corrections in (12) are retained (or controlled by smooth derivatives).

There is another exact useful form for (12) at an individual fixed actual s. Set c=s−b, q=b(s−b), and restrict to regular roots of q≡q0 mod d0 with p∤(s−2b). For each base root b0 mod d0, b=b0+d0 x mod D, the phase lifts linearly in x mod E since

  q−q(b0)=d0(s−2b0)x−d0²x².

The quadratic change after division through p^α in d_ji is killed modulo p^α; other local terms are constant. Thus the normalized 1D Fourier coefficient at k mod D is zero unless

  k≡−A' R₀ q0bar (s−2b0) mod E.                              (13)

Each contributing base root contributes a unit phase divided by d0. For odd p regular roots there are at most two roots mod d0, their derivatives are opposite nonzero classes mod p, so their k progressions mod E are disjoint. Each progression contains d0 frequencies modulo D. Hence the exact local 1D coefficient magnitude is 1/d0 on each occurring class and its L¹ norm is the number of regular base roots, at most 2. Extra actual base factors of modulus dividing d0 are constant during the lift and do not change this claim. The support can be written as the conic

  k²≡ (A' R₀ q0bar)² (s²−4q0) mod E.                          (14)

This is the actual b+c geometry; it is not an assertion of independent k,h. At fixed harmonic k on an odd prime regular branch, s occupies at most two classes mod p, and the imposed derivative uniquely chooses b0 mod p. The residual local coefficient on each s lift class is an explicit additive phase. However for two large non-anchor labels the combined base modulus already exceeds the physical B interval; fixed-s completion alone can tie the positive root count and no generic cross-s signed contraction follows. The common inverse-square s phase and other local factors must remain in the joint average.

Scope: §§6–7 are exact new reductions and transfer identities, not estimates of the outstanding high-total signed pair/triple anchor terms. Independent internal mathematical audits completed; the signed residual remains open.
