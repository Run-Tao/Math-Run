# Actual sparse-rational dispersion in q, and its exact conic cross-s kernel

January 2, 2027. This is an alternative to treating the a-dependent P_a factor as an arbitrary coefficient in the shared (n,r) high-band box. It keeps the true inverse-square center and Fourier-expands only the a-inverse as a function of q. It proves the entire same-anti-diagonal part of the resulting dispersion bound, and identifies an exact coupled finite Kloosterman matrix for distinct anti-diagonals. No full high-band bound or new endpoint is claimed.

## 1. Alternative sufficient signed dispersion bound

At HB use A~H=X^(16/160), B,C~X^(24/160)=A^(3/2), Q=BC~A³. For prime a~A and actual positive b,c~B with (b,c)=1 put q=bc and s=b+c. We state the following in the prime-s subfamily (the same-s estimate extends to squarefree s as below). Define the true inverse-square coefficient
        M_{b,c}(n)=e_q(n inv(s;q))
                  =e_s(n inv(b²;s))e(n/(s q)).
This is exact additive reciprocity since q≡−b² mod s. Let
        G_n(theta)=sum_{true b,c} M_{b,c}(n)e(theta q),
on fixed dyadic supports or their fixed bounded smooth enlargements, and let
        E_n=sum_{a prime~A}sum_{h mod a}|G_n(h/a)|².       (1)
There is no coprime-a restriction in G; the prime a will enter via a Fourier coefficient with the actual unit mask.

The true n character is e_q(n inv(a;q)) M_{b,c}(n), with (a,q)=1. Reciprocity gives e_a(−n inv(q;a)) M_{b,c}(n)e(n/(a q)). The final correction can be removed with a negligible absolute error in the full high band: n<=H~A, a~A, q~A³, hence its difference from one is O(A^-3); all A·H·Q=O(A⁵) terms cost only A² X^epsilon. Likewise if desired in E_n, the factor e(n/(s q)) can be retained as a smooth b,s weight or removed with negligible full expansion error; below all phases involving it have that exact smooth amplitude.

Expand the periodic unit-masked function of q, f_a(q)=1_((q,a)=1)e_a(−n inv(q;a)), by ordinary normalized finite Fourier inversion. Its coefficient C_{a,n}(h) is a complete Kloosterman sum divided by a, and Parseval alone gives sum_h |C|²=(a−1)/a<=1, no nonzero-n asymptotic needed. Thus by Cauchy over the actual a,h labels,
    |sum_{a,b,c:(a,q)=1} true character|
            << sqrt(A E_n) + negligible correction.
For the entire high band with actual c_H(n), a sufficient condition is
    sum_{J<n<=H} E_n << X^epsilon A^(53/8),               (2)
or the stronger uniform bound E_n<<X^epsilon A^(45/8). Indeed c_H is bounded by a logarithm and Cauchy over n costs sqrt(H), yielding A sqrt(sum E_n) <= A^(69/16). This matches exactly the 69/160 benchmark. These statements concern the same actual signed high-band character, not arbitrary parameter-dependent weights.

Plain continuous/additive large sieve on the rational points h/a gives E_n<<X^epsilon (Q+A²) Q<<X^epsilon A^6: the q coefficient grouped by true factorizations has absolute size divisor-many, and the spacing of distinct reduced fractions is at least a constant times A^-2. The h=0 common rational is counted separately: |sum M|<<X^epsilon B^(3/2) by completing the actual b interval for each prime s>n, so its repeated contribution is O(X^epsilon A B³)=A^(11/2+epsilon), even inside the desired 45/8 target. Thus a saving A^(3/8) in the sparse-rational mass (relative to A^6) is sufficient for the endpoint through this route. No such generic saving is shown here.

## 2. Exact dispersion expansion and complete same-s deletion

Orthogonality in h gives the exact identity
 E_n=sum_{a prime~A} a sum_{b,c,b',c': bc≡b'c'(mod a)}
                            M_{b,c}(n) conjugate(M_{b',c'}(n)),       (3)
with the actual physical weights. In this expansion, the total contribution of the terms s=b+c=s'=b'+c' prime is
                              << X^epsilon A^5                      (4)
in absolute value after the signed summation in b,b'. This proof is direct and does not assume independence of centers.

For fixed a,s, product residue equality reduces to (b-b')(s-b-b')=0 mod the prime a. Split as a union of the two branches b'≡b and b'≡s-b. The inverse-square phase and its full product correction are invariant under b'->s-b', and that reflection leaves b',c' in comparable supports with a bounded interval or smooth weight. Thus in each branch we may fix a difference b'-b=a ell with O(B/a) possible signed nonzero ell, plus ell=0 diagonal. The diagonal costs O(B) per a,s. On a nonzero difference the exact signed phase modulo s is
          e_s(n[b^(-2)−(b+a ell)^(-2)]).
Here b,b' lie in (0,s), so 0<|a ell|<s. For prime s>n, the two poles are distinct and have nonzero order-two coefficients. An additive completion twist cannot remove the poles; the fixed-degree Weil bound gives O(sqrt(s)) uniformly in any such twist. The actual b interval is of length O(s), and smooth weights and real corrections of uniformly bounded variation are harmless. Thus each nonzero shift contribution is O(X^epsilon sqrt B) by ordinary interval completion. Summing O(B/a) shifts, O(B) possible s and O(A) a values, and the factor a in (3), gives nonzero-shift bound O(X^epsilon A B^(5/2))=A^4.75·X^epsilon. The diagonal contributes O(A² B²)=A^5. If using inclusion-exclusion for the two branches, their intersection imposes 2b≡s mod a and b'≡b, hence total absolute mass O(A·B·a·(B/a)^2)=O(B³) (fixed constants, a~A), smaller. This proves (4). The same argument for squarefree s uses CRT and local good-prime Weil to bound each complete shift by X^epsilon sqrt(s (s,n a ell)); first summing s~B at fixed nonzero ell,a,n removes the square-root gcd via the divisor bound and mean of gcd divisors, giving the same aggregate. This does not claim a prime-power difference estimate on nonsquarefree s.

For context, a per-row prime-s bound also follows. Let U_s(j)=sum_{b in I_s, b≡j mod a} e_s(n inv(b²;s)) times bounded actual b-weight and correction. Then sum_{j mod a}|U_s(j)|²<<X^epsilon[B+(B/a)sqrt B]<<X^epsilon B by the same signed shift argument (no sum over s needed). The map j->j(s-j) has at most two preimages for each residue, so the grouped vector V_s(t)=sum_{j:j(s-j)=t} U_s(j) satisfies sum_t|V_s(t)|²<<X^epsilon B. The distinct-s problem in (3) is precisely the cross Gram of these actual vectors over s; their individual norm bounds alone do not prove cross orthogonality. This is a real coupled dispersion route rather than the isolated Q coefficient estimate.

## 3. Exact generic cross-s conic transform

For each fixed a,s, let the unnormalized additive Fourier transforms be Uhat_s(k)=sum_j U_s(j)e_a(k j) and Vhat_s(h)=sum_t V_s(t)e_a(h t). On h!=0 mod a, the complete quadratic Gauss transform gives exactly
 Vhat_s(h)=a^(-1/2) epsilon_a chi_a(-h) e_a(h s²/4)
                   sum_{k mod a} Uhat_s(k) e_a(-s k/2 + k²/(4h)),   (5)
where epsilon_a is the usual unit Gauss phase and chi_a the quadratic character; all fractions are modular inverses. This follows by completing the square in sum_{j mod a} e_a(-h j²+h s j-kj), so no approximation of actual residues or of the inverse-square center is involved. At h=0 the value is exactly sum_b M(n) with the true b weight.

For distinct s,s', multiply (5) and its conjugate and sum h!=0. Since the common Gauss phases cancel in magnitude and chi_a(-h)^2=1, the exact joint kernel on k,k' is, apart from e_a((s'k'-s k)/2) and factor 1/a,
        S_a((s²-s'²)/4, (k²-k'^2)/4)
          =sum_{h!=0} e_a((s²-s'²)h/4+(k²-k'^2)/(4h)).       (6)
Thus both differences appear coupled in one complete Kloosterman sum, not as independent h,k cutoffs. Equivalently the product congruence conic in (3) is (2b-s)^2−(2b'-s')²=s²−s'^2 mod a, which factors into a multiplicative hyperbola for distinct nonopposite s residues. Its degeneracy and (6) are exact. At generic nonzero first/second differences the complete bound is O(sqrt a); if either parameter vanishes there is a Ramanujan sum or the exact diagonal. No improvement from summing this absolute bound alone follows.

Indeed the matrix K_D(t,t')=S_a(D,t−t') over t,t' mod a is diagonalized by the finite additive Fourier transform. Eigenvalues (in modulus) are a at nonzero frequencies and zero at frequency zero, directly from its defining sum over h. Restrict t=k²/4 and t'=k'^2/4; their fibers have size at most two, so the resulting matrix norm is at most 2a. The normalized 1/a kernel (6), with unit row/column factors, consequently gives at best the product of the existing Uhat L2 norms up to a constant. This captures why a norm-only conic estimate gives no cross-s cancellation beyond the row bounds. To improve (1), one must use the actual varying Uhat_s associated with inverse-square reciprocal sums and the same (s,k) appearing in (5)–(6), not arbitrary bounded vectors of that norm. For arbitrary b,s weights the s-dependent vectors could align.

The first and second sections yield a genuine norm target and control of its complete same-s piece; the generic distinct-s piece remains and is not a newly closed region. No claim about the unrestricted original s composite branch or global C3 follows. 

## 4. Actual density obstruction to absolute averaging over n

The average over high n in (2) cannot be replaced by a positive near-pair count at resolution 1/H, even on actual prime-s rows. Here is a genuine arithmetic lower bound for that SPECIFIC replacement, not a lower bound for high-n signed energy.
For each smaller prime a~A, restrict to the original unweighted sharp box with s prime in a fixed central interval of length comparable B for which the permitted positive b,c pairs have at least cB choices. There are >>B/log B such prime s. Every pair is coprime to s, and only O(B/a+1) b choices per s fail (a,bc)=1; removing them still leaves >>Q/log B true pairwise-coprime rows. Write theta=inv(s;q)/q modulo one, the exact center of M(n). Partition these rows by the exact residue q mod a, and then by a fixed circular partition of width at most 1/(2H). There are O(a H) bins. Cauchy gives
       # ordered pairs in the same bin >> Q²/(a H log² B).
All such pairs have the genuine q-congruence and circular distance between actual centers <=1/(2H). For the standard nonnegative Fejér weight F_floor(H), each such distance has kernel >=cH (use slightly smaller fixed bins if needed). Thus the absolute positive near-pair model for (2), or the full positive Fejér-weighted n energy INCLUDING zero and low n, has mass at least
        sum_{a prime~A} a × H × Q²/(a H log² B)
                >> A Q²/(log A log² B) = A^7 / X^{o(1)}.          (7)
This strictly exceeds A^(53/8), the desired high-band averaged spectral norm. It is not a counterexample to (2): the Fejér bank here includes the low n density which is precisely removed from the signed high-band task. Also no lower bound on the original signed C3 sum is implied. It diagnoses why positive collision counting alone, even with actual centers and product-factor shapes, misses this alternative target.

There is an exact centered formulation. For each a and residue t mod a let mu_{a,t}=sum_{actual rows:q=t mod a} delta_theta be its finite measure on the circle, with the real physical weights if present. Then (3) equivalently says E_n=sum_a a sum_t |mu_hat_{a,t}(n)|². If L is the periodic trigonometric polynomial whose Fourier multiplier is the indicator of the desired (positive and negative) high frequency band J<|n|<=H, Parseval gives
        sum_a a sum_t ||mu_{a,t}*L||²_2
                        = 2 sum_{J<n<=H} E_n.                      (8)
A nonnegative smooth enlargement of the multiplier in absolute value provides the analogous upper estimate with smooth cutoffs. In particular L has mean zero; (8) is a centered density variance, not an unsigned neighborhood mass. A proof by this route must preserve the high-pass cancellation or similarly subtract the common center-bin density. The true distinct-s signed conic kernel from §3 is one possible route to that variance, but no estimate sufficient for (2) has yet been proved.


**Independent AI mathematical audit §§1–4: PASS within the stated prime-a, prime-s or explicitly squarefree-s scopes.** Checked inverse-square reciprocity and correction error, finite Parseval, target A^45/8 or summed A^53/8, same-s CRT/Weil and intersection, exact quadratic Gauss and Kloosterman matrix transform, and positive Fejér lower counting on actual prime rows. The lower bound includes zero/low frequencies and is not a counterexample to the desired signed high-pass estimate. Generic distinct-s remains open. Root checked scope. Not human peer review.


## 5. Center the actual residue vectors and remove all complete conic degeneracies

Here restrict to the actual prime/prime dispersion family of §§1–4. For fixed a,s write m_s=sum_b M_{b,s-b}(n) (with the actual bounded compact interval/smooth weight). Since s prime >n, the inverse-square complete bound and interval completion give |m_s|<<X^epsilon sqrt B. Define the centered residue vector
   Utilde_s(j)=U_s(j)−m_s/a.
Its sum over j mod a is exactly zero; its additive Fourier transform coincides with Uhat_s at nonzero modes k and vanishes at k=0. Also sum_j |Utilde_s|² <=sum_j|U_s|²<<X^epsilon B by the already proved signed shift estimate in §2, and unnormalized Parseval gives sum_k|Utildehat_s(k)|²<<X^epsilon a B.

The map j->j(s−j) sends the constant vector m_s/a to
      V_s^mean(t)=(m_s/a)[1+chi_a(s²−4t)],
where chi_a is the quadratic character with chi_a(0)=0; this is the exact number of roots of the quadratic. For any c,c' mod a the elementary complete character identity is
  sum_{t mod a} chi_a(c−4t)chi_a(c'−4t)
     = a−1 if c=c', and −1 otherwise.
The unequal case follows by reducing to the sum of the quadratic character of X(X+d), d!=0 (equivalently the elementary hyperbola count after completing a square). Also each linear chi sum over t is zero. Thus writing M_c=sum_{actual s:s²=c mod a} m_s, we have the exact upper bound
  a sum_t |sum_s V_s^mean(t)|²
      <= |sum_s m_s|² + sum_c |M_c|²
      << X^epsilon (B³+B³/a).
Indeed each square residue class contains O(B/a) actual s since a~A<<B, and sum_s|m_s|²<<X^epsilon B². Sum over the smaller prime a to get O(X^epsilon A B³)=A^(11/2+epsilon), strictly smaller than the fixed-n target A^(45/8). The actual uncentered dispersion norm is therefore bounded by a constant times this budget plus the squared norm of the centered family Utilde pushed forward by the same map; conversely their centered norm is bounded by a constant times the original norm plus the mean budget. This is an orthogonal subtraction in the residue j and an explicit deterministic quadratic-character correction, not an assumption that q residues are uniformly distributed.

For the centered field use exactly (5)–(6), now only k,k'!=0, and h=0 contributes zero. There are two further complete degeneracy unions that can be controlled inside the centered Gram.
* If s²=s'² mod a (same or opposite larger-prime residue), there are O(B²/a) choices of (s,s') for each a. The map j->j(s−j) has at most two preimages, so each centered V vector retains squared norm O(X^epsilon B). By Parseval and Cauchy, the full sum over h of its cross product with another row is O(X^epsilon a B) in absolute value. Total over these actual distinct and equal s pairs and all a is O(X^epsilon A B³). No assumption about s-class cancellation is needed for this selected complete contribution.
* If s²≠s'² but k²=k'², the exact complete kernel in (6) is S_a(D,0)=−1, since D=(s²−s'²)/4!=0. Thus for each such s,s' the normalized 1/a sum of the absolute products of coefficients with k'=±k is at most 2/a times the product of the two Utildehat L2 norms, i.e. O(X^epsilon B). Summing O(B²) actual pairs per a and all a gives again O(X^epsilon A B³).
The cases are disjoint, and any unit phase factors in (6) preserve these estimates. This proves that every complete-conic degeneracy (and the h=0, k=0 or k'=0 contributions after centering) is already within the endpoint budget. The exact residual expression to be estimated is the signed aggregate
   sum_{a prime~A} (1/a) sum_{s,s':s²!=s'² mod a}
      sum_{k,k'!=0;k²!=k'^2 mod a}
       Utildehat_s(k) conj(Utildehat_s'(k')) e_a((-s k+s' k')/2)
       S_a((s²−s'^2)/4,(k²−k'^2)/4).                       (9)
This aggregate is real by conjugate pairing in both labels, though individual terms are complex. A one-sided bound by A^(45/8+epsilon) would suffice; its negative part is also controlled if the entire original nonnegative norm is used with the removed contributions. A fixed-n bound or the corresponding n-average from (2) is sought. The proof so far bounds the removed sectors, not (9).

There is an exact spectral reason why simply applying the norm to the nondegenerate Kloosterman entries does not improve the generic result. Push the actual centered coefficients with their unit factors onto square labels x=s²/4, y=k²/4 in F_a²:
     Z_a(x,y)=sum_{s,k:s²/4=x,k²/4=y} Utildehat_s(k)e_a(−s k/2).
The normalized convolution on this plane in (9), before omitting equal square labels, has kernel K(D,T)=sum_{h units}e_a(Dh+T/h) divided by a. Its unnormalized two-dimensional Fourier transform is exactly a² times the indicator of the hyperbola uv=1, by joint additive orthogonality in D,T. For the kernel K_nd(D,T)=1_{D T!=0}K(D,T), direct subtraction of the two lines gives its unnormalized eigenvalues at a Fourier frequency (u,v):
  a² 1_{uv=1} − a 1_{u!=0} − a 1_{v!=0} + (a−1).
Indeed the D=0 line transform is a1_{v!=0}, the T=0 line transform is a1_{u!=0}, and K(0,0)=a−1. On the hyperbola these eigenvalues remain a²−a−1, order a², so even after removing the genuine finite-field degeneracies the normalized operator still has norm of order a. This is a statement about the convolution operator, not the size or alignment of the actual Z_a. To finish (9) it is necessary to control the actual projection of this varying-modulus inverse-square field onto the hyperbola Fourier modes, not just its full L2 norm. This is the exact joint arithmetic content of the remaining cross-s problem. 


**Independent audit §5: PASS within the actual prime/prime family.** The deterministic mean and degenerate Gram sectors are bounded by A B³, below the stated target; the exact nondegenerate Kloosterman convolution spectrum still has large eigenvalues on the hyperbola. No claim that the actual centered field aligns, or that its projection is small. Root checked algebra and scope. Internal AI audit, no human peer review.
