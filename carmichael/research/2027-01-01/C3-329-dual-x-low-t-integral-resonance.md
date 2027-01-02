# C3-329: Exact integral resonance in the low-t separated m covariance

January 1, 2027. Addendum to the smooth direct stationary chart and near-m covariance; restricted low-t sector only.

Retain that note's scales and notation, writing Z=T_0, Q=1+Z/H, eta=Q/(B rho^2), and f_m(t)=(t+m)^2/(4t), where t~Z and m~Z/rho on the stationary support, with m/t≥1+c. For every sufficiently small fixed zeta>0, put eta_*=eta X^zeta. Enlarge the support by fixed constants. The two rapid localization weights in (5) of the direct stationary chart may be discarded outside ||f_m||,||f_{m'}||≤eta_* with an arbitrarily power-small total error, by using sufficiently many smooth derivatives. This uses only polynomially many modes and a fixed positive zeta, so does not assert arbitrary-mask cancellation.

For d=m'-m>0 and simultaneous near-integer values M,M', define
    r=2(M'-M)-d,
    t_0=d(m+m')/(2r).
The exact identity f_{m'}(t)-f_m(t)=d/2+d(m+m')/(4t) implies r~d/rho>0, and
    |t-t_0| << eta_* Z rho/d.
Consequently |f_m(t_0)-M| << eta_* Z/(rho d) using |f'_m|~rho^-2; t_0 remains in the enlarged comparable support. In lowest terms t_0=v/w has w≪d/rho, v≪Zd/rho, since it is obtained from the displayed fraction with integral numerator and denominator. The denominator of f_m(t_0) divides 4vw, hence is O(Zd²/rho²). If
    d ≤ c rho³/(eta_* Z²),                                      (1)
with sufficiently small absolute c, the distance to M is strictly less than the reciprocal of this denominator. Thus f_m(t_0)=M exactly. By construction f_{m'}(t_0)-f_m(t_0)=M'-M, so f_{m'}(t_0)=M' also.

Now f_m(v/w)=(v+mw)²/(4vw). Integrality forces w|v² and hence w=1. Therefore t_0 is a positive integer, and t_0 divides both m² and (m')². The derivative lower bound tightens the prior approximation to
    |t-t_0| << eta_* rho².
This implies a uniform upper bound for the aggregate pair-overlap integral in (1), even without exploiting the gap restriction after identifying t_0. Write t_0=sigma q², sigma squarefree. Each admissible m is a multiple of sigma q; the number of m on the enlarged support is O(1+sqrt(Z/sigma)/rho). Summing the squared number over t_0~Z gives O(Z^(3/2)/rho²): indeed the number of t_0 is O(Z), while the nontrivial sum is bounded by Z/rho² times ∑_{sigma≤CZ} sigma^-1 sqrt(Z/sigma). Overlapping t intervals may be summed above without disjointness. Their widths O(eta_* rho²) now give O(eta_* Z^(3/2)) for the entire selected pair integral of the two localization factors, each bounded by 1.

In the direct stationary chart the target unnormalized pair budget is Z² eta/rho (before the common coefficient and ell_0²), so the bound is smaller apart from harmless X^zeta loss. The diagonal m=m' must be handled separately by the earlier argument, and reversal of a pair accounts for d<0. Thus the previously obtained near-m covariance band can be enlarged to include all
    1≤|m-m'|≤c B rho^5/(Q Z²) X^-zeta.                        (2)
At Z~J=K rho² this upper scale is B rho/K², exceeding the earlier sqrt(Z/rho)=sqrt(K rho) by a fixed power uniformly for 0≤delta≤.1, since the exponents are 1−11delta/3 versus 1/2+delta/6. The alternative earlier cutoff r_0/Q=B rho²/Q is much larger in this low dyad. This is a genuine exact integral-resonance sector after a signed ell sum, not a bound on all separated m covariance. At high Z the new band (2) is too small to improve the earlier estimate.

Independent mathematical cross-check: independent geometry and coordinating review verified rational-denominator separation, exact integrality and harmonic squarefree count. No general separated covariance.
