# C3-330: Small reconstructed denominators in the far-m centered x covariance

January 1, 2027. Restricted signed-density covariance sector of the direct three-dimensional stationary chart. This is not a bound on the whole separated m sector.

Use that chart's notation Z=T_0, Q=1+Z/H, eta=Q/(B rho²), f_m(t)=(t+m)²/(4t), t~Z, m~Z/rho with m/t≥1+c. Restrict to the genuinely separated dyad d=|m-m'|~Z/rho (fixed comparability constants). The grouped m amplitudes have absolute majorant from its (5), with rapid localization in ||f_m||/eta. For any sufficiently small fixed zeta, set tau=C eta X^zeta with C a fixed support constant. Discard all terms or t subintervals where either ||f_m|| or ||f_m'|| exceeds eta X^zeta; their total is arbitrarily power-small by the smooth rapid decay and polynomial mode counts.

Take m'>m, M,M' the respective nearest integers and let
    r=2(M'-M)-d,   t_0=d(m+m')/(2r).
The exact difference f_m'(t)-f_m(t)=d/2+d(m+m')/(4t) gives r~d/rho>0 and
    |t-t_0| << eta X^zeta Z rho/d << tau rho².
In the preceding displayed difference, f_m' means f_{m'}, not a derivative. The derivative of each f_m has magnitude comparable to rho^-2 on the enlarged support. Hence |f_m(t_0)-M|, |f_{m'}(t_0)-M'| are O(tau). Most importantly,
    f_{m'}(t_0)-f_m(t_0)=M'-M                       (1)
EXACTLY. Write t_0=u/v in lowest positive terms, so u~Zv, gcd(u,v)=1. We study the sub-sector v≤V, defined at each t and pair through these nearest integers.

## 1. Counting using the common residual

The integer
    j=(u+m v)²-4uv M=(u+m' v)²-4uv M'
is the SAME for the two labels by (1). It satisfies
    |j| << tau u v,    j≡u² (mod v),    v² m²≡j (mod u).        (2)
For fixed u,v,j, the number of m on the enlarged support satisfying the latter congruence is
    O_eps(X^eps (1+1/(rho v)) sqrt(gcd(j,u))).
This is the standard all-prime quadratic root estimate: each prime power with valuation e has at most a fixed number of root classes after removing the common square power, giving O(tau(u) sqrt(gcd(j,u))) roots over u; multiplication by unit v preserves the count. The lift factor follows from m interval length O(Z/rho) and u~Zv. Thus the number of ordered pairs for this common j is at most the square of this bound. We need only sum gcd(j,u), NOT the square of a sum over different residuals.

If j=0, congruence mod v in (2) forces v=1. Then u|m² and u|(m')². Writing u=sigma q² with sigma squarefree, there are O(1+sqrt(Z/sigma)/rho) possible m for u~Z, as in the exact integral-resonance note. The squared count summed over u~Z is O(Z^(3/2)/rho²). Each pair's t interval lies in |t-t_0|<<tau rho², so all zero-residual pairs contribute O(tau Z^(3/2)) to the raw overlap integral.

For j≠0, for fixed u,v expand gcd(j,u)≤sum_{g|u, g|j} g. Each g is coprime to v. The number of nonzero j in (2) divisible by g is O(1+tau u/g), and none exist if g>C tau u v. This already gives sum_j gcd(j,u)≪X^eps tau u v. Averaging this crude bound over u~Zv would yield V^4+V²/rho² after summing the pair counts. We can do better by averaging before the divisor estimate.

## 2. Averaging over the reduced numerator

Fix v. We claim
    sum_{u~Zv,gcd(u,v)=1} sum_{j≠0 satisfying (2)} gcd(j,u)
     <<_eps X^eps (tau Z²+Z) v².                               (3)
Expand by divisors g as above, writing u=g w and j=g r_1. Since gcd(u,v)=1, both g,w are units modulo v. The nonzero residual condition yields
    g~Zv/w,   |r_1|<<tau w v,   r_1≡g w² (mod v).
Split w≥1/tau and w<1/tau. In the first range g≤tau u, so the direct per-u weighted j count for each divisor is g(1+tau u/g)≪tau u. The divisor bound and sum over O(Zv) numerators give O_eps(X^eps tau Z²v²).

In the second range, fix w and any of the O(tau w v) possible **nonzero** integers r_1 (no additive 1 is needed; when the range is too short none exist). The congruence fixes g in a single residue class modulo v because w is a unit. The number of g in its interval is O(Z/w+1), each of weight O(Zv/w). Hence summing the weights over w<1/tau is bounded by
    sum_{w<1/tau} (tau w v)(Z/w+1)(Zv/w)
     << X^eps tau Z²v² + Z v².
Here the first term is harmonic and the second sum contains at most O(1/tau) positive integers w. This proves (3) for all tau≪1 uniformly, without requiring tau Z≫1. Restricting to the actual primitive numerators only decreases the nonnegative estimate.

By the squared root count of §1, the number of common nonzero-residual pairs summed over u~Zv is at most
    X^eps (tau Z²+Z) v² (1+1/(rho v))².
Sum v≤V and bound the middle term via 2xy≤x²+y². The squared-root lift factor gives total at most
    X^eps (tau Z²+Z)(V³+V/rho²).
Every level pair counted occupies a t interval within O(tau rho²) of its reconstructed t_0. We may sum these lengths even if different t_0 or labels give overlapping intervals. Including the zero residual sector, the raw integrated pair localization bound is therefore
    X^eps [tau (tau Z²+Z)(rho² V³+V)+tau Z^(3/2)].               (4)

## 3. Transfer and scope

The common scale factor in the direct stationary chart is [cal L/(BZ)^(3/2)]² ell_0². Its required raw dyad pair budget is eta Z²/rho. Divide (4) by this budget. Since tau=C eta X^zeta, up to an arbitrarily small X^eps loss the ratio is
    (eta+1/Z)(rho³ V³+rho V)+rho/sqrt(Z).
Consequently the sector is controlled whenever
    V <= c [ (eta+1/Z) rho³ ]^(-1/3) X^(-C_1 zeta),            (5)
where C_1 is a sufficiently large fixed constant to absorb the enlarged localization and divisor losses. At the listed boxes the main cutoff is ≥rho^-1 by a power, so rho V is also harmless on that range (or check both terms directly). At the highest dyad Z~P, eta Z≫1 and V reaches (eta rho³)^(-1/3) up to the small tail margin. With P at its maximum BK rho^(5/3), eta≍1/(B rho^(7/3)), giving V scale T^(1+2delta/9). At balance this is B^(1/3)=K, rather than the earlier pointwise fourth-root denominator cutoff. This is a genuine far-m structured sector rather than another near-m band. Different masks can be combined only as absolute bounds on the selected pair terms **after** the actual signed ell sum; no discontinuous mask was inserted before that cancellation.

For clarity, (5) does not control generic reconstructed denominators v of order Z/rho². Nor does it claim a proof of all separated m covariance or the full centered variance. General d dyads would have tau enlarged by Z/(rho d), and have a different budget; we restrict this note to d~Z/rho.

Independent mathematical cross-check: two independent reviewers and coordinating review verified the shared residual, quadratic root multiplicity, gcd averaging, and target normalization. Generic denominators remain open.
