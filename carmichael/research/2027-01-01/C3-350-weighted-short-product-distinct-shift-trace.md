# Exact signed distinct-shift trace reduction for the short rectangular product fourth moment

January 1, 2027. This note concerns the genuine centered short product appearing in the high product-radical y variance. It makes an exact four-distinct-shift correlation problem explicit, and identifies a rigorous obstruction to a general coefficient-norm trace estimate. No full fourth moment or C3 endpoint is proved.

## 1. From the actual rectangular product to a finite cyclic convolution

Use the established chart for Fourier t~T, where sqrt(A)≲T≲A. Put
    Q=TK, J=TY/K, X_0=T²Y=QJ.
The signed short product has the form
    D(x)=sum_{q~Q} sum_{m in Z} widehat W_{x,q}((K/q)(qm−x)),
with smooth compact normalized b-coordinate weights; their Fourier transforms are uniformly Schwartz, and their Fourier support after inverse transformation stays separated from zero. All true product labels q m remain integer products. We work with a fixed smooth x-dyad of size X_0.

For clarity one can reduce to separated convolution kernels without losing their centering. Set z=(qm−x)/T, so (K/q)(qm−x)=(Q/q)z. Insert smooth enlarged normalized cutoffs in (q/Q,x/X_0) supported on fixed positive comparable boxes, equal to one where needed. Fourier expand the smooth function of these two normalized variables, for each z:
    widehat W_{x,q}((Q/q)z) = sum_{i,j} e(i q/(cQ)+j x/(c'X_0)) phi_{i,j}(z)
after the standard smooth periodic extension on a larger rectangle. Harmless separated smooth cutoffs are retained. Every kernel phi_{i,j} is uniformly Schwartz with rapid decay of its seminorms in the Fourier mode. Its real-line Fourier transform has compact support in a fixed interval bounded away from zero: before expanding, this follows exactly from W_{x,q} being supported where the normalized b-coordinate is positive and comparable to one, since Q/q is bounded above and below. Integrating over (q/Q,x/X_0) and summing separated coefficients preserves this fixed support. In particular the integral of each phi is zero, not just that of their total sum. Insert also a fixed smooth enlarged m/J cutoff equal to one on the principal product range; outside its support the Schwartz kernel tails are arbitrarily power-small. Thus for the purpose of an L^4 upper bound by triangle inequality, it suffices to study terms
    D_flat(x)=sum_{q,m} a_q b_m phi((qm−x)/T),                (1)
where a,b are bounded smooth interval weights with q~Q,m~J, and phi is a fixed Schwartz function whose Fourier support is compact and separated from zero. Polynomial or rapidly decaying Fourier-mode norm factors are harmless. The x-modulation outside (1) has modulus one. This reduction does not assume smoothness of the aggregated divisor coefficient.

Choose a prime P_0 between C X_0 and 2C X_0 for a sufficiently large fixed C, by Bertrand's postulate. All positive integer products in (1) are strictly between 0 and P_0, separated from both boundaries by a fixed fraction of P_0. For x in the original positive dyad, write x=x_0+theta, x_0 integer, 0≤theta<1. On the finite cyclic group F_{P_0}, define the periodic Schwartz kernel
    h_theta(r)=sum_{v in Z} phi((r+v P_0−theta)/T),
using r as any integer representative. The extra periods outside the desired local displacement contribute arbitrarily power-small uniformly on the positive dyad, by P_0/T~TY≫1. Moreover
    sum_{r mod P_0} h_theta(r)=sum_{r in Z} phi((r−theta)/T)=0
EXACTLY by ordinary Poisson, since T grows by a fixed power and the compact Fourier support of phi excludes zero. Uniformly in theta,
    sum_r |h_theta(r)|^j <<_j T  for each fixed j≥1,   sup_r |h_theta(r)|<<1.
This follows directly from the Schwartz bounds and periodization, with P_0≫T.

Define the genuine product coefficient on F_{P_0} by
    C(z)=sum_{q m=z mod P_0} a_q b_m,     C(0)=0.
Because products are positive and smaller than P_0, this is exactly the usual integer product coefficient on its support. Thus
    ||C||_infty <<_eps X^eps,   sum_z |C(z)|²<<_eps X^eps P_0,
by divisor bounds and QJ~P_0 (weights may be complex). The finite cyclic convolution
    D_theta(x_0)=sum_r h_theta(r) C(x_0+r)
agrees with (1) on the desired range up to negligible tails, uniformly in theta. Outside a fixed enlarged positive product dyad its values are arbitrarily power-small. Thus the complete cyclic mean square is
    sum_{x_0 mod P_0}|D_theta(x_0)|² <<_eps X^eps P_0 T.       (2)

To justify (2) explicitly for the separated weights, on the enlarged x-asymptotic-X_0 dyad first freeze the normalized smooth b-weight at m_*=x/q. The effective displacement m-m_* has scale T/q~1/K. The uniform derivative bound and Schwartz decay in v=(q/T)(m-m_*) give an error O((KJ)^(-1)) after summing m for each q (the v-spacing is of size K), hence O(K/Y) after summing q~Q. This is negligible in mean square. Now Poisson in all integer m for the frozen weight: the exact rational comb has nonzero reduced frequencies of the form ell/q, with |ell|~K and coefficient O(1/K) (the Fourier support of phi forces this ell range), multiplied by a coefficient smoothly varying on the x-scale X_0 because of the frozen factor b(x/q). Group reduced fractions; their squared uniform coefficient mass and the corresponding mass for each bounded normalized derivative are O_eps(X^eps T), and the distinct frequencies are separated by ≫Q^(-2). Continuous or discrete large sieve on a length-P_0 interval costs O(P_0+Q²)~P_0 since Y≫K². For discrete sampling theta+x_0, these frequencies lie in a fixed O(1/T) interval, so circular spacing is the same rational spacing; alternatively a discrete Gaussian majorant followed by Poisson has absolute Schur row sum O(1+(P_0 Q^(-2))^(-1)) after dividing by P_0. Smooth x dependence of the coefficients is handled by the fundamental theorem of calculus and the L² triangle inequality on subintervals, as in the original comb mean square. This is the earlier unconditional bound in the translated discrete form. Periodic copies do not change this estimate because the product support is far from the boundaries. Outside the enlarged positive product dyad, (1) and its cyclic copy have rapidly small tails, uniformly in theta. Integrating any uniform complete fourth-moment bound in theta would upper bound the original continuous fourth moment.

## 2. Mean removal and the exact four-shift decomposition

Let mu=(sum_z C(z))/(P_0-1)=O(1), and set C_0(z)=C(z)-mu for z≠0, C_0(0)=0. Then sum_z C_0(z)=0 and the same sup/mean-square bounds hold. The principal part of its convolution differs from that of C only by the localized term -mu h_theta(-x_0), because h_theta has total sum zero. This costs O(T) in the fourth moment and in the squared norm. It is negligible compared with the goal P_0 T² and with (2). We therefore work with
    D_0(x)=sum_r h_theta(r) C_0(x+r),                         (3)
still satisfying (2).

Put z_r(x)=h_theta(r) C_0(x+r). Expand D_0 D_0 conjugate(D_0) conjugate(D_0). We claim that all terms with any repeated shift, taken as one union, contribute absolutely at most
    O_eps(X^eps P_0 T²).
This does NOT require controlling all four-shift correlations individually.

Indeed, for any prescribed single equality among the four shift positions, sum freely over the other positions first. For example r_1=r_2 gives
    sum_x (sum_r z_r(x)^2) conjugate(D_0(x))² .
The absolute value is bounded by (sup_x sum_r |z_r(x)|²) sum_x |D_0(x)|². The first factor is O_eps(X^eps T), by the kernel squared bound and ||C_0||_infty; the second is (2). Equalities between a positive and a conjugated position instead give (sum|z_r|²)|D_0|², with exactly the same bound; conjugated-conjugated equalities are the conjugates of the first case. The six single equality patterns are all of these types.

Any intersection of at least two distinct prescribed position equalities has at most two free shift classes. Such an intersection fits absolutely without the mean square: for each multiplicity j the sum of |h_theta|^j is O(T), and C_0 is divisor-bounded, giving O_eps(X^eps P_0 T²) or smaller. Inclusion-exclusion over the six equalities proves the claim for their union. This removes even the potentially larger class of exactly three distinct shifts (one repeated) using real signed mean-square structure, not a naive count of O(T³) shifts.

Consequently the missing fourth moment is exactly the following four-DISTINCT-shift signed correlation estimate, up to already controlled errors:
    sum_{r1,r2,r3,r4 pairwise distinct}
        h_theta(r1)h_theta(r2) overline(h_theta(r3)h_theta(r4))
        sum_x C_0(x+r1)C_0(x+r2)
              overline(C_0(x+r3)C_0(x+r4))
      <<_eps X^eps P_0 T²                                   (4)
in absolute value (the contribution is real as a whole). A uniform bound (4) in theta and the smooth-mode norms suffices for the desired centered short-product fourth moment. No assertion is made that every individual distinct-shift correlation is small, or that uncentered positive divisor correlations would suffice.

## 3. Multiplicative character trace and the limitation of pointwise square-root estimates

On F_{P_0}^× let
    a_hat(chi)=sum_q a_q chi(q),     b_hat(chi)=sum_m b_m chi(m).
Extend all multiplicative characters by zero at zero. Then exact character orthogonality gives
    C_0(z)=sum_{chi nonprincipal} c_chi overline(chi(z)),
    c_chi= a_hat(chi)b_hat(chi)/(P_0-1).
Parseval and the true product divisor bound imply
    sum_chi |c_chi|² = (P_0-1)^(-1) sum_z |C_0(z)|² <<_eps X^eps.
Set
    S_chi(x)=sum_r h_theta(r) overline(chi(x+r)).
The required moment is the contraction
    sum_x |sum_chi c_chi S_chi(x)|^4
      = P_0 T² <c tensor c, M (c tensor c)> ,
where M is the normalized positive semidefinite Gram matrix of the vectors
    x -> S_chi1(x) S_chi2(x) / sqrt(P_0 T²).
Our coefficient vector has the specific product form above; no arbitrary-vector estimate is assumed.

For four pairwise distinct shifts and four nonprincipal characters, the complete character correlation
    sum_x overline(chi1(x+r1) chi2(x+r2)) chi3(x+r3) chi4(x+r4)
has no constant-character exceptional polynomial: after expressing all four characters as powers of a primitive multiplicative character, each of the four distinct linear roots carries a nonzero exponent modulo P_0-1. The standard Weil square-root estimate therefore bounds an individual such complete sum by O(sqrt(P_0)). But multiplying this by absolute sums over all characters and shifts is grossly insufficient. Even for a single character, the naive distinct-shift error T^4 sqrt(P_0), relative to P_0 T², loses T²/sqrt(P_0); at the hardest balance dyad T~P_0^(3/10) this is a fixed positive power. For the full product coefficients, the elementary bound sum_chi |c_chi|≲X^eps sqrt(P_0) loses vastly more. Thus completion to individual character correlations, without a signed average respecting the coefficients and shifts in (4), does not prove the target.

The insufficiency of a universal Gram estimate based only on ||c||_2 and a bounded C_0 is rigorous, not just a failed proof heuristic. Fix a nonzero Schwartz kernel phi with the stated positive or negative compact Fourier band. Choose a nonzero additive frequency nu mod P_0 so that |h_hat_theta(nu)|≫T (choose nu T/P_0 close to any point of its nonzero Fourier transform; periodization aliases are disjoint for large T). For the relaxed model
    C_rel(z)=e_P0(nu z)+1/(P_0-1) for z≠0,  C_rel(0)=0,
the multiplicative mean is zero, ||C_rel||_infty≤2, and its multiplicative coefficients have size O(P_0^(-1/2)) individually (the usual exact modulus of a nontrivial Gauss sum) and bounded squared sum. Nevertheless its convolution (3) is an additive sinusoid of magnitude |h_hat_theta(±nu)|≫T, up to the bounded localized correction arising from z=0. Its complete fourth moment is therefore ≫P_0 T^4, exceeding the desired P_0 T² by a power. This is a counterexample to a bound asserted for all bounded centered inputs or all coefficient vectors with these norms. It is NOT a counterexample for the true rectangular product coefficients C(z); the relaxed additive sinusoid need not be such a product convolution. In fact it also violates the actual favorable mean square (2), illustrating why (2) must be retained in any refinement.

There is also a stronger rigorous relaxed countermodel that RETAINS the favorable mean square. Choose an integer interval I inside the positive physical dyad of length L_I asymptotic to P_0/T, and define C_packet(z)=1_I(z)e_P0(nu z) minus its multiplicative mean for z≠0, extended by zero at z=0. It is bounded and its squared norm is O(L_I). Young's inequality gives
    sum_x |h_theta*C_packet(x)|² << T² L_I << P_0 T,
exactly the favorable scale (2). Yet for x in the interior of I at distance at least T X^zeta from the endpoints (fix sufficiently small zeta>0; L_I/T=P_0/T² is of size Y and grows by a fixed power), the Schwartz tails are negligible and the convolution is e_P0(nu x) times h_hat_theta(±nu), up to the localized mean-removal correction, hence has magnitude ≫T. This interior has cardinality comparable to L_I, so its fourth moment is ≫L_I T^4 ≫P_0 T³. The target still fails by a factor T. Its nonprincipal multiplicative Fourier coefficients individually are O(P_0^(-1/2) log(2P_0)), since one can complete the interval indicator 1_I additively, use the nontrivial Gauss sum modulus sqrt(P_0), and bound the absolute sum of the additive Fourier coefficients of 1_I by O(P_0 log(2P_0)); the multiplicative mean is removed separately. Their squared sum is O(L_I/P_0)=O(1/T). Thus bounded inputs, small individual and squared multiplicative coefficients, and the correct second moment still do not suffice for the desired fourth-moment trace inequality. Again C_packet is a relaxed input, not asserted to be the genuine rectangular product coefficient, and does not contradict a bound using that actual arithmetic structure.

## Scope and precise next target

The exact centered finite cyclic reduction, principal-character removal, and repeated-shift deletion are unconditional for the smooth rectangular product chart. They reduce the high product-y problem to the four-distinct-shift signed estimate (4), with genuine product interval coefficient C_0 (or the corresponding restricted rank-one character tensor). Pointwise Weil bounds and abstract coefficient-norm estimates do not supply it. No signed average of the actual tensor at the necessary strength is proved here. This is a structural conditional reduction, not a global product-y variance theorem.

Independent mathematical cross-check passed the exact cyclic reduction, repeated-shift deletion and relaxed packet countermodel. Neither this model nor pointwise character bounds establish failure for the actual product coefficients.
