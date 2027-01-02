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
