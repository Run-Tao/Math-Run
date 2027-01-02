# Uniform shifted full-graph fibers and the exact local high harmonic

January 2, 2027. Independently cross-checked extension of the focused PR14 main proof chain. Sections 1–4 passed a separate arithmetic audit; Section 5's exact local identities were checked independently. No new global exponent for the original Carmichael problem, no proof of signed pair endpoint. We show the same internally reviewed z0=29/86 and z*=104208155/309034224 candidate upper exponents transfer uniformly to a whole family of shifted local phase fibers. We separately give the exact graph-harmonic version of the actual summed residue target and explain the remaining loss. No z1 assumption.

## 1. Uniform shift theorem and physical recovery

Fix a dyadic box A≤B≤C, ABCM³≤X, and any nonnegative integer λ<2A. Count all positive, pairwise coprime integer tuples a<b<c, a~A,b~B,c~C,m~M with a>λ, for which, writing q=bc,s=b+c,p=am+1,
  h=(p s+a)/q ∈ Z,     m+h≡λ (mod a).
Here h is positive, h~H_0=AM/B. Put j=(m+h−λ)/a≥0. These are exactly the genuine q-only first vertices of the fixed local phase residue λ, not arbitrary shifted carries. Their normalized equation is
  m(ab+bc+ca)+a+b+c=abc(j+λ/a),
or, with t=1+a²j+aλ and Q=q+a s,
  hQ=ts+a.
Set L=a+b, D=a²b², E_λ=a²+ab+b²+ab²λ, R=Lh−t. The exact integral graph is
  Q=Lc+ab,          QR=D j+E_λ.                       (1)
We have gcd(L,D)=gcd(L,ab)=1, gcd(Q,D)=1 at actual points, gcd(E_λ,D)=1 (reduce mod primes of a or b), E_λ=O(D) uniformly because λ<a, and E_λ>0. For fixed a,b,j, Q is a positive divisor of the right side of (1), and then c,R,h,m are uniquely determined if compatible. Conversely an actual positive tuple is recovered from such an integer graph solution with the required interval/integrality masks.

The j=0 exceptional part is negligible: h=λ−m is fixed from m. For fixed a,m and positive h, the identity
  (hb−p)(hc−p)=p²+ah>0
gives divisor-many b,c. Thus N_{λ,j=0}≪X^eps AM≤X^(1/3+eps) because A³M³≤ABCM³. Henceforth j≥1; then aj=m+h−λ>0 and j≪M/A=K_0, so K_0≳1. The preceding divisor recovery gives N_λ≪X^eps BM. Alternatively fix m,h and choose a,j as positive divisor pairs of m+h−λ, a nonzero integer of polynomial height; factor the same displayed product to recover b,c. This gives N_λ≪X^eps M² A/B uniformly. Both recoveries use the actual integers and no primality requirement. A third raw bound N_λ≪X^eps CM follows by fixing a,j,s then h|ts+a as in the original proof.

Modulo q the first h equation is precisely m≡−ā−s̄ (mod q), with denominators units. For M≥Q_0=BC, direct counting gives N_λ≪AM≤X^1/3. For M<Q_0 it is a subgraph of the exact original q-only first incidence; the full third factorial moment proof and all-gcd period are unchanged. Thus the standard two divisor bounds, raw cap and third moment eliminate exactly the usual boxes, with constants uniform in λ.

## 2. Uniform switched-modulus square sieve

Fix h~H_0 and j≥1, j≪K_0. As variable a varies, define t(a)=1+j a²+λa. The full equation gives gcd(t(a),h)=1, since a common divisor divides a and t(a)≡1 mod a. Thus the admissible s must satisfy
  s≡f(a)=−a / t(a) (mod h)
on the unit denominator mask, and
  G(a,s)=h²s²+4h(ah−t(a))s−4ah=h²(c−b)²
is a positive nonzero square. For fixed a,s,h,j,λ, q follows uniquely, its positive factor roots b<c if present are unique, and m=aj+λ−h. The physical s interval remains O(C).

Decompose h=d g j_1 where d is the product of complete prime powers p^e||h with e≥2, g the product of p||h dividing 2j, and j_1 the remaining squarefree part. Put D_h=d g. This is exactly the original bad-modulus split (here j is the shifted integer coordinate, not the good squarefree part).

For any p|j_1 and p∤ν, the polynomial t(a) mod p has degree two, constant coefficient one, nonzero leading coefficient because p∤j, and p is odd. Its roots in the algebraic closure are nonzero and have multiplicity one OR two. The rational function −ν a/t(a)+n a has a finite pole of that same multiplicity at each root: numerator −ν a is a unit there and a linear summand cannot cancel a finite pole. The pole order 1 or 2 is prime to p, so the rational function is not a nonconstant Artin–Schreier difference plus constant (that would have pole order divisible by p). The classical bounded-degree one-variable additive character estimate gives O(√p), with uniform absolute constants even if λ²−4j≡0 mod p. This is why no new bad prime depending on the discriminant or λ is required. For p|ν use trivial p, and for prime powers in D_h use trivial local size. CRT gives the original complete bound
  |Σ_{a mod h}^* e_h(ν f(a)+na)|≪X^eps √(h D_h) gcd(ν,j_1)^1/2.
The same incomplete a~A bound with arbitrary real linear twist follows by Fourier completion since A≪H_0 on the retained boxes. No additional λ-dependent factor.

The local number of roots of t(a)≡0 mod p is at most two for every p, since the constant coefficient remains one even where both higher coefficients vanish. Hence the original unit-denominator density in a residue progression modulo an auxiliary L_0 coprime to h follows by identical inclusion-exclusion.

For an odd auxiliary prime ℓ∤h, the quadratic G(a,s) in s has leading coefficient h², a nonzero square. Its discriminant divided by 16h² is
  (ah−t(a))²+ah,
which is a polynomial in a of degree at most four with constant coefficient one. Thus at most four a residues have zero discriminant modulo ℓ; uniform even if degree drops. The zero Fourier column in s has quadratic character sum −1 outside these residues and ℓ−1 there. Every nonzero s Fourier column is, after translation and completing the square, a Kloosterman sum from the parametrization (x−y)(x+y)=d_0 when d_0≠0, or a sum of modulus one for d_0=0. This establishes the identical complete column L² and L¹ bounds. CRT over the two probes, and the same geometric kernel separating ν/h from w/L_0 (coprime moduli), give precisely the original nonzero-ν contribution L_0 √(hD_h) and zero-ν cost AC/(hL_0)+C/h+AL_0/h. The unweighted congruence count is unchanged. All Fourier amplitudes are finite bounded-degree functions; the only changed coefficients are the explicitly checked t,G.

Choose probes in (P0,2P0] coprime to 2h, (log X)^3≤P0≤A. All G values have polynomial height uniformly in λ<a, so the nonzero square-sieve lower bound for the sum of quadratic characters remains uniform. Averaging bad moduli at fixed j gives
  Σ_{h~H_0}√D_h≪H_0 Σ_{d powerful}d^(-1/2) Σ_{g|2j}g^(-1/2)≪X^eps H_0.
No λ enters the bad factor. Summing j≪K_0 and applying the original diagonal and offdiagonal bounds yields, with identical absorptions,
  N_λ≪X^eps (CM/P0 + K_0 H_0^(3/2) P0²).
In particular the raw/optimized sieve regions and exact analytic domain are literally the same as in the focused main proof. All strict margins (A≪H_0, K_0 power-large, P0≤A, etc.) are supplied by its existing parent-polytope checks.

## 3. Integral surface and persistent quotient transfer

Fix a,b and the usual c-block, Q=Q_c+Lx. The graph (1) has same D as the original graph. The uniform range R≪D K_0/Q follows since E_λ=O(D) and K_0≫1 on live boxes. Thus all coordinate scales, arithmetic group bases, factorial and archimedean determinant factors, residue refinement, bounded-degree factor-height construction and nonpersistent cost are identical. The local arithmetic base transformation uses exclusively gcd(Q,D)=gcd(L,D)=gcd(E_λ,D)=1, so E_λ being larger than original E does not change its unit reduction.

For fixed y=j, Q divides D j+E_λ>0, giving divisor-many Q. For fixed x,Q, use the exact congruence
  hQ≡(aλ+1)s+a (mod a²s),       gcd(Q,a²s)=1.
This fixes h uniquely by the same strict h-range margin. Then j,m are determined. Hence the fixed-coordinate and off-basepoint divisor reductions are valid. The basepoint is P_*=(-Q_c/L,−E_λ/D). Its second coordinate has reduced denominator D, and the first one is unchanged. The constant-denominator linear-y graph argument uses only these denominators and Q_c coprime L; its p-adic interpolation, real-root interval and cap max(0,K−β) remain unchanged.

For a persistent primitive absolutely irreducible G of positive degrees i,j_G and basepoint multiplicity r, the quotient
  F=D^(j_G) G(x,(QR−E_λ)/D)/Q^r
is primitive/integral as needed, absolutely irreducible, and has identical weight degrees. Its scaled-height estimate uses a compact family of injective substitutions; E_λ/(D X^K)=O(X^(-K)) is uniformly bounded and tends small. The arithmetic complementary-minor quotient proof over primes dividing D uses E_λ as a unit, all other transformations unchanged. At other primes the inverse rational substitution and nonzero Q give a unit relation minor; the same smooth-point prime-pool argument works with uniform polynomial heights. Thus the exact PR14 curve cap is identical.

The repeated-basepoint leading-height bounds also transfer unchanged: D^r divides L^{deg P_f}P_f(x_*), since −E_λ/D has reduced denominator D, by rational root and multiplicity. If f=j_G the Taylor derivative divisibilities are D^{r-h}|P_{j_G}^{[h]}(x_*) in the localization away from L, using this same denominator. The critical degree-2r evaluation congruence L^{2r}P_f(x_*)/D^r≡lc(P_f) (mod L) depends on Q_c≡ab (mod L) and D=(ab)^2, not on E_λ. Equality yields the same evaluation p_0(ab/L)^{2r}; the iteration in absolute c and division by Q uses only that first coordinate and the derivative divisibilities. Hence all height minorants and all 6370 type tests apply exactly, with the same 22-degree large-degree tail. (The subsequent special leading-discriminant z1 rarity recut is NOT invoked in this theorem.)

Combining Sections1–3 with the exact uncut PR14 whole-box certificate gives, uniformly in every fixed λ with 0≤λ<2A,
  N_λ(A,B,C,M)≪_eps X^(z+eps),   z=29/86 or z*=104208155/309034224,
conditional only on the validity of the same internally reviewed analytic main chain. This is a shifted-family mathematical transfer, not a new exponent or an improvement for ordinary Carmichael numbers. The actual original λ=0 is recovered. Neither the z1 recut nor generic signed covariance is assumed. Counts uniform in a fixed λ do not imply equidistribution or cancellation among λ.

## 4. Actual high Fourier consequence, and exact graph dual

In the reviewed positive q-only-first/necessary-second enlargement, each first vertex has a positive integer h and phase numerator m q+s≡q(m+h) mod a. Because q is an a-unit, reindexing ν→qν preserves raw conductor and exactly gives the local phase e_a(ν(m+h)). The true high part is
  R_loc=Σ_{a,b,c, m (q-only)} D_{a}(q) (1/a) Σ_{ν mod a: a/gcd(ν,a)>F} e_a(ν(m+h)),
where D_a(q) counts the necessary distinct second labels and t-lifts. We may use the enlarged physical t-window and original second-label/gcd restrictions independent of m; |m_2|≪M is then automatic and no new independence assumption is made. Additional m-dependent masks would merely remain in the outer positive weights, and are not removed by arbitrary oscillatory truncation.

For a fixed residue λ the uniform theorem only bounds the positive first fiber. By the reviewed per-first short-slope recovery the corresponding pair mass is at most
  X^eps min(BM,X^z) [1+√(UT/A)+T/A]
on gap dyad U, and at most X^eps min(BM,X^z) √T overall. At the maximal-G cap X=Z^99, A=Z13,B=Z15,C=Z17,M=Z18,T=Z12, BM=Z33< X^z; this is Z39, not Z34. Grouping the finite harmonics by conductor gives Ramanujan sums c_f(λ); their complete sum is exactly a 1_{λ=0}. A uniform upper cap for λ cannot imply centered variance or cancellation over λ. In particular the high sum is exactly the λ=0 pair mass minus the already estimated low harmonic, so single-fiber transfer alone does not advance the endpoint. This is a genuine positive obstruction to this proposed inference, not a lower bound for actual C3.

There is another exact expression which can be useful for attacking the coupled high sum. Keep the genuine q-only first, use one broad positive smooth R window covering its physical range, and retain the actual independent necessary second t population. Put
  D'=ab²,      D=aD'=a²b²,     E=a²+ab+b²,
  U_0=m+h=(QR−E)/D'.
The integral q-only graph is just Q R≡E (mod D'), with Q=(a+b)c+ab and (Q,D)=1. Integer U_0 recovers
  h=(R+a U_0+1)/(a+b),  m=U_0−h.
Indeed modulo a+b, Q≡ab≡−a², E≡a², D'≡a³, so the congruence implies R+aU_0+1≡0. Thus the graph is exact with physical positivity and interval masks. On live boxes β−α>0, choose R_0~(AM B/C)=D K_0/Q_0 and a fixed nonnegative smooth compact w(R/R_0) supported in a broad positive dyad, at least 1 throughout actual support. On this enlarged support U_0~M, h~AM/B, m~M in a slightly enlarged positive interval, for sufficiently large X (since a/B=o(1)); hence the pointwise q-only first inverse-bin and low conductor arguments remain valid. This is a necessary smooth majorant, not an exact replacement for an arbitrary adaptive m-mask.

For fixed a,b,c and raw local frequency ν, exact detection and ordinary Poisson summation give
  W_ν(Q) = Σ_{R: QR≡E (D')} w(R/R_0) e_a(ν (QR−E)/D')
          = (1/D') Σ_{k mod D'} Σ_R w(R/R_0) e_D((a k+ν)(QR−E))
          = (R_0/D') Σ_{n∈Z: n≡ν Q (mod a)}
                        ŵ(−R_0 n/D) e_D(−n E Q̄).
Fourier convention ŵ(ξ)=∫w(x)e(−ξx)dx. The last step is exact: let n=(ak+ν)Q−Dℓ, and use Q invertible D, so all n in the indicated class occur exactly once. Since Q is a unit modulo a, summing ν with 1/a and e_a(ν)>F yields exactly
  (R_0/D) Σ_{n∈Z: a/gcd(n,a)>F}
                     ŵ(−R_0 n/D) e_D(−n E Q̄).          (2)
The signed high local harmonic is therefore precisely a full integer-graph inverse phase at modulus a²b², with raw a-part conductor retained. No independent q/s harmonic variable remains, but neither is there an independent local-residue variable after the exact R-Poisson step. Full modes give the integer full-anchor indicator, with same smooth R-window.

The dual range is |n|≲X^eps D/R_0≈A Q_0/M (Z27 at cap), with prefactor its reciprocal. The exterior sum keeps the actual physical c and the necessary q t full-difference progression through q=bc, not an independent q sample. This is an exact high target in the fixed (a,b) inverse chart and shows why summing over λ with a uniform single-fiber bound cannot solve it. Any signed estimate for (2) must exploit the coupled a,b,c,t distribution. The full modulus has square factors a²,b²; naive complete Fourier L¹ or summation on a complete period loses the short physical range and no new power saving is asserted.

Independent internal audit checked the changed sieve hypotheses, graph coefficient unit/height, shifted j=0 case and exact R-Poisson phase. The main transfer refers only to the existing uncut z0/z* certificate; no z1 conclusion is claimed.

## 5. Exact pure shifted inverses on both square moduli; no free completion

The inverse in (2) has an especially simple local form, from the actual integer graph. Since Q=L(c+a)−a²=L(c+b)−b² and E=Lb+a²=La+b²,
  E Q̄ ≡ b overline(c+a) (mod a²),
  E Q̄ ≡ a overline(c+b) (mod b²).
The denominators are units by actual c coprime a,b. As a,b are coprime, CRT yields the exact phase
  e_D(−n E Q̄)= e_{a²}(−n b̄ overline(c+a))
                      e_{b²}(−n ā overline(c+b)).
No real correction is lost and neither inverse has a generic quadratic stationary degeneracy. The raw a-part conductor in (2) persists (and on prime a high raw conductor forces n a unit). This is a simpler fixed-factor chart than a moving q inverse. But for the all-coprime second label a_2, its actual q t congruence fixes c modulo a a_2 for fixed t, b; at the cap this progression is longer than C, and n still couples both square moduli. Repeatedly completing n or treating its two local residues as independently sampled does not transfer a bound. The full complete Fourier transform in c,n itself illustrates this: in any modulus where E,L are units, normalized transform of 1_{Q unit} e_D(−n E Q̄) has magnitude 1/D at each pair of dual frequencies with unit n-dual coordinate and is zero elsewhere, since complete n-summation fixes Q uniquely. Its absolute L¹ is of order D, not a useful saving for the short actual rectangles. A genuine incomplete coupled estimate remains required.

