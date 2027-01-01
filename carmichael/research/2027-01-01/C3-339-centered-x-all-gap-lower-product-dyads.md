# C3-339: All a gaps in lower Fourier-product dyads

January 1, 2027. Restricted extension of the audited centered x Fourier covariance and its signed quadratic-a chart. This uses a direct second Poisson transform in both a and its gap, then the genuine four-radical spacing estimate. It controls all a gaps in a lower range of the Fourier product scale, not the full high-product covariance.

## 1. Setup and actual smooth stationary weight

Use the previous notation A,B,K,rho,H,R,P,C0=1+R/B, N_i=|ell_i|k_i~N', P'=N' rho², Delta=g=a'−a~G≥1. Positive simultaneous ell signs suffice by conjugation; the reverse ordering is the conjugate pair. The earlier nonstationary classification, and the small N'G/A case, already have negligible/acceptable contributions. On stationary support with N'G/A larger than a sufficiently large fixed constant, write
    U=(sqrt(N_1)−sqrt(N_2))²~N'G²/A².
The audited x-stationary expansion gives a common amplitude (H²/B)/sqrt(P'G), times actual normalized stationary weight W and phase −U(a+a²/g) modulo integers. Its finite-D correction is retained in W. The number of factorizations of a given N_i costs X^eps. The x-stationary remainders remain power-small also for all G≤CA, by the earlier ratio O(X^eps rho^(-5/3) sqrt(P'G)/(PA)).

For the double Poisson below use a smooth dyadic partition of unity in g (the sum of such pieces represents the original pair sum; no hard truncation of the signed a sum is introduced). We now need derivative bounds as well as the earlier BV. Put D0=C0/rho. We claim that, on each fixed dyadic piece and for fixed N_i and their actual factorization choices, the actual W may be extended smoothly by zero in the normalized variables a/A,g/G with
    |partial^j W| <<_j D0^j                                  (1)
for every fixed total derivative order, and with compact support on fixed positive comparable intervals.

Here is the verification. Let s_i=sqrt(N_i), a_1=a, a_2=a+g, and write the exact radicals entering the x phase as
    R_i=sqrt(a_i² N_i+|ell_i|)=a_i s_i+e_i,
    e_i=|ell_i|/(R_i+a_i s_i).
On the enclosing a/a' boxes, each normalized fixed-order derivative of e_i is O_j(R'/(A sqrt(N'))), where |ell_i|~R'. Since |s_2−s_1|~sqrt(N')G/A, all normalized derivatives of
    (R_2−R_1)/(G sqrt(N')) and (a R_2−a' R_1)/(A G sqrt(N'))
are O_j(1). On the critical support the first quotient has magnitude comparable to rho, with fixed positive sign for the chosen ordering. The second quotient is bounded. The exact x critical point has x_*/B equal, up to sign, to rho times the ratio of these quotients. Thus its j-th normalized derivatives are O_j(rho^(-j)). Insert a smooth cutoff in the first quotient divided by rho, supported away from zero, equal to one on the actual critical support. This costs only the same rho^(-j) derivative bounds. The original x cutoff and normalized amplitude, evaluated at x_*, extend smoothly by zero, and the positive x/a/h box cutoffs may be enlarged by fixed factors. The normalized curvature factor is a smooth function of x_*/B, the normalized labels and positive denominators, within constant bounds on this support; its derivatives have the same rho^(-j) estimates.

For the finite-D action correction, subtract −(a s_1−a' s_2)²/g from the exact −(R_1−R_2)²/g. On support its value is O(R'/B) and its fixed positive-order normalized derivatives are O_j(C0 rho^(-j)), either directly from the difference-of-squares expression or from the above radical differences. The factor e(correction) thus obeys (1). The original smooth normalized weights, their Fourier multiplier and the stationary curvature factor also obey (1) by composition. This proves the claim for the actual W, not arbitrary sharp masks.

## 2. Double Poisson on the homogeneous a,g action

For such a W, consider the signed sum over integer a,g with phase −U(a+a²/g), then sum over the N-pairs. Poisson in both variables, taking dual frequencies (−p,n). Use g=G y, a=A y z, Jacobian AG y. With Lambda=U A²/G~N' G, the exact phase is
    y[−Lambda z²+(p−U)A z−nG].
The z-critical point is z_*=(p−U)A/(2Lambda); on enlarged central support p−U~N'G/A>0. In particular p~N'G/A. Completing the square gives the exact remaining radial coefficient
    kappa=(p−U)²/(4U)−n,
with radial phase G kappa y. The range n~N' is the central stationary radial range; other modes are disposed of by the same nonstationary reasoning.

We have Lambda~N'G≫D0² by a fixed power uniformly on the named boxes, since N'≳K, G≥1 and D0≲rho^(-4/3). On each central dual mode, factoring the completed-square action, the exact z integral has an amplitude of the form integral a(y,xi)e(−Lambda y xi²) dxi after xi=z−z_*. Its normalized derivatives in y of order j are O_j(Lambda^(-1/2) D0^j). This is proved by the same dyadic shell argument as in the joint denominator mean: on |xi|≤Lambda^(-1/2), derivative phase factors are bounded and amplitude derivatives cost D0^j; on shells |xi|~2^k Lambda^(-1/2), phase factors cost 2^(2jk), while each derivative of the normalized shell amplitude costs at most 1+D0|xi|≪2^k because D0≪sqrt(Lambda). Integrating by parts in the shell variable gives arbitrary net decay and sums to the asserted bound. Thus radial integration by parts yields the exact per-mode bound
    <<_C AG Lambda^(-1/2) (1+G |kappa|/D0)^(-C).              (2)
There is no discarded z stationary remainder here.

For completeness, tails outside enlarged central dual ranges are negligible. If either |p|A or |n|G is larger than a sufficiently large constant times Lambda, some normalized derivative is separated by a fixed fraction of max(Lambda,|p|A,|n|G), using the z derivative first if p is large. If the z stationary point is outside an enlarged positive interval, its phase gradient on the original support is separated by c Lambda. Integrating by parts repeatedly costs at most O(D0)^j from amplitude derivatives, whereas the separated scale is at least Lambda≫D0². The number of dual indices at scale at most Y is O((1+Y)^2), giving arbitrarily power-small aggregate with enough fixed integrations. For modes with central z but noncentral n use radial (2) directly; if |kappa|≥c N', then G|kappa|/D0≫1 by a power and the aggregate is negligible. These estimates are uniform in N-pairs of polynomial height.

## 3. Actual four-root spacing of radial modes

For remaining modes split the radial decay in dyadic shells |kappa|≲2^b D0/G, with |kappa|≤c N'. From the exact definition of kappa, since p−U>0,
    sqrt(U)=sqrt(n+p+kappa)−sqrt(n+kappa).
The derivative in kappa of this difference is O(p/N'^(3/2))=O(G/(A sqrt(N'))), uniformly even when the sign of kappa is negative within this range. Hence
    |sqrt(n+p)−sqrt(n)−sqrt(U)| << 2^b D0/(A sqrt(N')).      (3)
On exact stationary support N_1>N_2 (the larger a' forces the smaller N_2; see the audited ratio), so sqrt(U)=sqrt(N_1)−sqrt(N_2). If the order is reversed, simply exchange the two N indices in this bound. All four positive integer labels n+p,n,N_1,N_2 are comparable to N'. The map from (p,n,N_1,N_2) to this quadruple is injective.

Apply the Robert–Sargos four-monomial spacing theorem at exponent 1/2: for indices of size Y, the count with a signed pair-of-pairs sum of square roots within Delta sqrt(Y) is O_eps(Y^eps(Y²+Delta Y⁴)). Primary source: O. Robert and P. Sargos, Three-dimensional exponential sums with monomials, J. reine angew. Math. 591 (2006), Theorem 2, eqs. (5.1)–(5.2), https://perso.univ-st-etienne.fr/rool6510/robert-2006-crelle.pdf. For differing fixed comparable intervals, split into O(1) dyadic ranges and use Cauchy–Schwarz on the pair sums, or Fourier Hölder with a positive smooth majorant of the small spacing, to reduce to the same-range fourth moments. Thus the number of all radial modes summed over actual N-pairs in shell b is
    <<_eps X^eps [N'^2+2^b D0 N'^3/A].                      (4)
The true factorization choices for the N_i may now be restored with divisor losses. Importantly no such weights were assumed smooth in the spacing step. We enlarged the N-pair range only in this positive bound.

## 4. Endpoint-compatible lower product range

Sum the rapid shell decay in (2) using (4). Combining the stationary x amplitude and the double Poisson amplitude gives
    (H²/B)/sqrt(P'G) * AG/sqrt(N'G)
     = (H²/B) A/(rho N').
Hence the entire signed covariance of this gap dyad, after all actual a,g and product choices are summed, is at most
    X^eps (H²/B) A/(rho N') [N'^2+D0 N'^3/A].
The required squared centered density norm is P A K H rho^(-1/3). Divide, using H/B=K rho², P'=N' rho². The resulting ratio is
    << X^eps [rho^(-2/3) P'/P + D0 rho^(-8/3) P'^2/(PA)].    (5)
Both terms are harmless whenever
    P' <= c sqrt(PA) rho^(11/6)/sqrt(C0),                    (6)
since D0=C0/rho and A/P is power-small on the named boxes. This bound is independent of G. Therefore all a-gap dyads in this lower Fourier-product range are controlled, after adding the earlier small N'G/A, nonstationary and negligible remainder portions. At balance P~BK, A=B, the cutoff is P'~T^(7/2), or R'~P'/K~T^(5/2), rather than maximum R'~T³. At maximal adjacent P and C0, the cutoff scale in R' is T^(5/2−2delta); the actual formula (6) is the precise statement for each outer dyad.

This is an absolute bound only after proper signed Poisson in both original a variables of a stationary covariance. It is distinct from direct m covariance or small rational t neighborhoods, and does not control the generic high product P'~P, where the dense term in the four-root spacing bound is too large. No arbitrary per-mode mask or unproved distribution assumption is used. No full centered norm or global endpoint is claimed.

Independent mathematical cross-check: independent review and coordinating review verified smooth weight derivative bounds, double Poisson, true four-root spacing and all-gap lower-product normalization. No generic high-product covariance estimate is claimed.
