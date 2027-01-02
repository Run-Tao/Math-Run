# C3-420 — Actual cross-s conductor switch: an inverse-square rectangle with a cubic residue

January 2, 2027. This directly addresses the prime/prime shared (n,r) dual box of the preceding note. Grouping the true larger prime s by its residue modulo a freezes the other local trace, and an exact cubic identity gives the natural cross-modulus norm. This is a structural reduction and a precise quantitative limitation of absolute complete estimates. It does not bound the full signed target at its endpoint.

## 1. Actual smooth chart and grouping

Use the same HB benchmark A asymp H=X^(16/160), B asymp C=X^(24/160)=A^(3/2), prime a~A and prime s=b+c~B, s>a. Keep the original nonnegative smooth majorizing b,c box weight and its tiny exact archimedean correction. Its Poisson form, established separately, on the positive high n band with (a,n)=1 is
  sum_{a,s} B/sqrt(as) sum_{n,r} c_H(n) w_hat_{a,s,n}(r B/(as))
                         P_a(n inv(s²;a),r) Q_s(n inv(a²;s),r),       (1)
where
  P_p(t,r)=p^(-1/2) sum_{x mod p, x!=0,1} e_p(-t/[x(1-x)]+r x),
  Q_p(t,r)=p^(-1/2) sum_{y mod p, y!=0} e_p(t/y²+r y).
The additive coefficients are the ONE shared integer r, not independent harmonics. The real positive-band weights c_H are bounded by a logarithm; Fourier weights in (1), as functions of n,r on their A scales, have bounded fixed-order derivatives in the actual smooth chart and rapid r/A decay. Any prime a with gcd(a,n)>=X^(1/160) is excluded precisely by (a,n)=1, since a~A.

Fix a and a nonzero residue c modulo a. For all actual s≡c mod a in the prime B box, the P_a factor in (1) is exactly the same function P_a(n c^(-2),r). The count of s in this class is O(B/a), with no use of equidistribution of primes. Factor out the common size sqrt(B/A) from B/sqrt(as) into a bounded smooth-in-n,r weight in each s. By Cauchy over n,r on their true ranges, using the bounded P_a values on the unit n range, it suffices to study
  M_{a,c}=sum_{n,r} W_0(n/A,r/A)
           | sum_{s prime~B, s≡c(a)}
                w_{a,s}(n,r) Q_s(n inv(a²;s),r) |² .                 (2)
Here W_0 is a fixed smooth nonnegative enlargement of the n,r ranges, w_{a,s} includes the exact Fourier weight and bounded outer prefactors, and normalized derivatives in n/A,r/A are bounded. A dyadic r tail can be truncated at |r|<=A X^zeta with negligible error, using fixed high derivatives; allowing subpower support and derivative constants throughout causes only X^epsilon losses. In taking the second positive norm one may enlarge the n range and remove the unit condition and c_H weights, as after Cauchy these remain only in the first factor. For each (a,c), the first factor costs O(X^epsilon A). No signed removal of a joint coprimality condition has occurred.

The diagonal s=s' term in (2) is O(X^epsilon A²) per s, by pointwise Weil for n not divisible by s. If the positive enlargement introduces n=0, then Q_s(0,r) has squared magnitude O(s) only at r≡0 mod s, with negligible values at the other residues. Here |r|<=A X^zeta<<s and |n|<<s, so this possible point contributes at most O(s)<<A². This handles all nonunit exceptions of the enlarged second norm.

## 2. Exact conductor-switch congruence in a distinct-prime cross term

For s!=s' in the same residue class c, put P=s s', Delta=(s'-s)/a, a nonzero signed integer of size O(B/A); in particular all a,Delta are units mod P. Expand Q_s and conjugate Q_s'. For y mod s and y' mod s', both units, let z=inv(a² y²;s), z'=inv(a² y'^2;s'). The cross phase in n,r is
 e(n(z/s-z'/s') + r(y/s-y'/s')).
Let U=y s'-y' s mod P, W=z s'-z' s mod P. These may be represented by centered signed integers. CRT gives
    a² W U² ≡ s'^3     mod s,
    a² W U² ≡ -s^3     mod s'.
Consequently
    a² W U² ≡ s'^3-s^3 ≡ (s'-s)^3 = a³ Delta³  (mod P),
and since (a,P)=1 this simplifies exactly to
                          W U² ≡ a Delta³  (mod P).                 (3)
There are no free independent residue shifts here. Given the unit pair U,W modulo P, CRT uniquely recovers y,y',z,z', using y=U inv(s';s), y'=-U inv(s;s'), and the analogous identities for z. Equation (3) is both necessary and sufficient for the two original inverse-square constraints on those recovered residues. In particular no multiplicity beyond one is lost. This small cubic center is an actual consequence of grouping by s mod a, not an imposed congruence on a relaxed sample.

The complete (n,r) cross term in the expanded norm is thus exactly P^(-1/2) times a sum over the genuine congruence (3) of the Fourier samples of the smooth product weight. By summation by parts/Poisson in the two integer coordinates, its absolute kernel is
    <<_J X^epsilon (A²/sqrt(P))
             (1+A ||W/P||)^(-J) (1+A ||U/P||)^(-J).
Use bounded mixed normalized derivatives of the original smooth weights; for subpower enlarged r support, shrink exponents conservatively by absorbing X^epsilon. Dyadic distance shells have effective widths |U|,|W|<=R with R approximately P/A=B²/A~A², up to shell and subpower factors. Thus the specific incomplete cross-modulus problem is a rectangle in the exact curve (3), with modulus P~A³ and nonzero small center |a Delta³|<=A^(5/2), strictly smaller than P by a fixed power.

## 3. Unconditional completion of the genuine rectangle and its tie

For any pair of widths U0,W0 up to fixed multiples/subpower enlargement of R, let N(U0,W0) count the centered congruence (3) in these boxes, with both residues units mod P. Additive completion in U,W gives, writing I,J for the interval indicators,
 N = sum_{h,k mod P} I_hat(h) J_hat(k)
                      sum_{x mod P units} e_P(h x+k a Delta³ inv(x²;P))
up to harmless choice of signs in transforms, where each hat is the normalized discrete Fourier coefficient. The complete inner sum satisfies
 |K(h,k;P)| << sqrt(P gcd(h,k,P))
by CRT and the elementary fixed-degree Weil bound at both primes, since a Delta³ is a unit. For a prime with h=k=0 use p-1; if only k=0 the linear complete sum is -1; if k!=0 the inverse-square phase has its genuine double pole. Thus the only extra prime factor in this estimate is the simultaneous zero-mode gcd.

For an interval length at most L<=P, one has for any g|P,
   sum_{g|h mod P} |I_hat(h)| << L/P+ g^(-1) log(2P).
The h=0 term gives L/P; other multiples have Fourier magnitude O(1/(P||h/P||)) and sum harmonically. Expanding the square root gcd via divisors, we obtain
 N << sqrt(P) sum_{g|P} sqrt(g)
           (U0/P+g^-1 log(2P)) (W0/P+g^-1 log(2P)).
The g=P term is at most a constant times U0 W0/P plus harmless smaller endpoint terms (more exactly only h=k=0 occurs there). At either proper prime divisor g~B and U0,W0<=R X^epsilon, the normalized factors are O(X^epsilon/A+g^-1 log P); after multiplication by sqrt(g) they are much smaller than X^epsilon. The g=1 term is O(X^epsilon). Therefore
     N(R X^epsilon,R X^epsilon) << X^epsilon (A + A^(3/2)).          (4)
For dyadic shells with one/both widths enlarged further, use the same formula retaining powers of shell factors; for widths comparable to P one can also use the polynomial total bound and rapid tails. Subpower margins and dyadic summation of the rapid kernel above give the unconditional bound for each actual distinct-s cross correlation
                 << X^epsilon (A²/B)(A+B) << X^epsilon A² .         (5)
This ties the trivial incomplete correlation bound. The small center in (3) causes no automatic extra saving in the standard complete Weil estimate.

In contrast, if a centered rectangle estimate N(R,R)<<X^epsilon A, with controlled enlargements, were proved, it would give an actual cross term O(X^epsilon A^(3/2)). The s-class contains at most L0=O(B/A)=O(A^(1/2)) primes. At this improved scale its Gram (2) would be O(X^epsilon [L0 A²+L0² A^(3/2)])=O(X^epsilon A^(5/2)). After the first Cauchy factor A, summing O(A²) choices of (a,c) and restoring sqrt(B/A)=A^(1/4) gives A^(9/2), i.e. a genuine saving A^(1/4) over the existing 76/160 signed baseline; it would still miss the required A^(69/16) by A^(3/16). This is a hypothetical sufficient auxiliary estimate, not established here. The actual bound (5) yields the old tied A^(19/4).

## 4. Exact reverse completion: the apparent cube does not remove the local trace

With smooth determinant box weights in U,W, completing (3) produces the complete kernel
  K_P(h,k)=sum_{x mod P units} e_P(h x+k a Delta³ inv(x²;P)).
Its CRT factors simplify more than generic coefficient splitting. Mod s, s'≡a Delta, so substituting x=Delta y in the local complete sum yields
   sum_{y mod s units} e_s(h inv(a;s) y + k/y²).
Mod s', s≡-a Delta, the same substitution yields
   sum_{y mod s' units} e_s'(-h inv(a;s') y - k/y²).
Now substitute y=a v separately in the two sums. Exactly,
  K_P(h,k)=sqrt(P) Q_s(k inv(a²;s),h)
                         conj(Q_s'(k inv(a²;s'),h)).                (6)
No approximation of the residual cube or additional character has been dropped. The determinant-rectangle dual frequencies h,k have natural widths P/R≈A, the SAME shared short coordinates of the original cross-s trace Gram. The Delta-dependence disappeared because of the exact difference of cubes; it does not reduce the local conductors. Thus this conductor switch is genuinely reversible at the Fourier level and uncovers a precise self-duality of the prime cross-s problem. Treating the small cubic center as a generic extra small modular parameter in the completed dual trace would count the same signed problem again.

There is a minor exact-zero-quotient branch if W U²=a Delta³ as actual integers. For fixed a,Delta the possible U,W are divisor-many (nonzero polynomial-height), and O(B) actual first primes s can produce s'=s+a Delta. Hence across all distinct s at fixed a its count is O(X^epsilon B²/A), below the main scales. This is not a claim about nonzero quotients, which comprise the generic rectangle count. A complete endpoint would need a stronger signed average across actual s classes and a, or an improvement of the incomplete rectangle beyond this completion, plus another A^(3/16) after even a diagonal-optimal s Gram. No actual generic high-band estimate is claimed below 76/160 here. Independent mathematical cross-check and root review: PASS for the exact cross-class grouping, CRT bijection, incomplete rectangle with its cubic center, zero-mode completion and reverse complete kernel. The hypothetical smaller rectangle count remains unproved, and even it would not alone close the required endpoint.
