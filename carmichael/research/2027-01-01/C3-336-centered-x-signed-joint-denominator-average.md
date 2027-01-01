# C3-336: Joint homogeneous arithmetic averaging of the quadratic-a denominators

January 1, 2027. Joint energy/review14 proof. This is an improvement of the already audited signed a-gap covariance in the smooth centered x-density expansion. It reaches a growing larger gap sector, not the full centered variance. The core new mechanism is a two-dimensional signed exponential sum whose radial stationarity is an integral factorization.

## 1. Setup and denominator occupancy

Retain A=T^(3−δ), B=T³, K=T^(1+4δ/3), rho=A/B, H=BK rho², B≲R≲B rho^(-1/3), P=RK rho², C0=1+R/B, 0≤δ≤.1, in the earlier signed quadratic-a covariance note. In one comparable Fourier product dyad N_i=|ell_i|k_i~N', P'=N' rho²≤CP, gap Delta=|a−a'|~G≤CA. On exact stationary support the audited action is, modulo integers and with its finite correction retained in the BV weight,
    −(U/Delta) a(a+Delta),     U=(sqrt(N_1)−sqrt(N_2))²,
    |N_1−N_2|~L0=N'G/A,      U~N'G²/A².
The normalized stationary weight has bounded variation O(C0), and the common stationary amplitude is (H²/B)/sqrt(P'G). Earlier nonstationary terms and stationary remainders are already negligible. If L0 is bounded by a sufficiently large fixed constant, use the earlier absolute estimate; below assume L0≫1.

Choose for each occupied Delta a Dirichlet approximation p/q to U/Delta, (p,q)=1, q≤A_0=floor(A), |U/Delta−p/q|≤1/(q A_0). The integer m=p Delta satisfies |q U−m|≪G/A, and m≠0 since U≫G/A with the stated lower constant in L0. For fixed N_1,N_2,q, only O(1) choices of m are possible, and then Delta|m gives divisor-many possibilities for Delta. Thus, to average q^(-1/2) over all N-pairs and occupied gaps, it is enough to bound the positive count
    C(q)=#{N_1,N_2~N': |N_1−N_2|~L0, ||q U||≪G/A}.             (1)
The actual |ell_i|,k_i factorizations of each N_i cost X^eps and are harmless. No restriction depending on a has been added before the prior BV partial summation.

We prove
    C(q) <<_eps X^eps [ L0² + N' sqrt(L0/q) + N' sqrt(q/L0) ].  (2)
Earlier one-variable second-derivative counts gave a larger sqrt(q) coefficient. The proof below uses the exact two-variable homogeneous phase.

## 2. Joint exponential sum at integer frequency

By symmetry put N_1=N, N_2=N+d, N~N', d~L0>0. Let W(N/N',d/L0) be any smooth compactly supported weight on fixed positive comparable boxes, with uniform fixed-order derivative norms. For the positive count (1) choose a nonnegative such W at least one on the target boxes. Write e(x)=exp(2pi i x), epsilon_0=L0/N'~G/A, and
    U(N,d)=2N+d−2 sqrt(N(N+d)).
For any positive integer w of polynomial height we have
    S(w)=sum_{N,d in Z} W(N/N',d/L0)e(w U(N,d))
       <<_eps X^eps [ N'^(3/2)/sqrt(w) + sqrt(N' w) ].          (3)

Proof: Poisson in (N,d), with dual integers p,b and corresponding phase w U−pN−bd. Use N=N' y, d=L0 y z. The Jacobian is N'L0 y, and y,z lie in fixed positive compact ranges. With Lambda=w N' epsilon_0²=w L0²/N', the exact phase is
    Lambda y [psi(z)−beta z−mu],
    psi(z)=(2+epsilon_0 z−2 sqrt(1+epsilon_0 z))/epsilon_0²,
    beta=b/(w epsilon_0),    mu=p/(w epsilon_0²).              (4)
On the enlarged positive support psi', psi'' are uniformly bounded, psi' is positive and comparable to one, and psi''=1/[2(1+epsilon_0 z)^(3/2)] has a uniform positive lower bound. Higher derivatives are likewise bounded. The conclusions are uniform as epsilon_0 tends to zero.

If Lambda≤1, trivial summation proves (3) via N'L0≤N'^(3/2)/sqrt(w). Also put M=w epsilon_0²=Lambda/N'. For Lambda≥1 and M≤c with sufficiently small fixed c, hold d fixed and use the exact derivative U_N=−U/sqrt(N(N+d)), monotone with magnitude comparable to epsilon_0² on the positive box. The derivative of w U therefore has magnitude comparable to M and below 1/2. The first derivative exponential sum bound and smooth partial summation give O(1/M) per d, hence O(L0/M) overall. This is at most N'^(3/2)/sqrt(w), since its ratio to that bound is Lambda^(-1/2). For the remaining range M≥c and Lambda≥1, work on a fixed enlarged compact support. If N'|p| or L0|b| exceeds a sufficiently large constant times Lambda, some normalized derivative is separated by a fixed multiple of max(Lambda,N'|p|,L0|b|): a large b gives the z derivative, or a dominant p gives the y derivative. If these scaled indices are central but beta has no critical point in the enlarged z support, the z derivative is separated by c Lambda on the original support. Repeated integration by parts bounds these nonstationary modes by N'L0 times an arbitrary inverse power of the separated scale. Dyadic summation of the at most O((1+Y)^2) modes up to scale Y gives O(N'L0 Lambda^(-1/2)) upon choosing enough derivatives. The same argument treats any mode outside fixed enlarged central intervals.

For central b with positive z-critical point z_* in the enlarged support, write
    r=sqrt(1+epsilon_0 z_*)=w/(w−b).
Indeed psi'(z_*)=beta, or w(1−1/r)=b. In particular w−b~w>0. For each y freeze z at its critical point, but do not discard any stationary remainder. By the one-variable Morse change of variable
    xi=sgn(z−z_*) sqrt(2[psi(z)−beta z−psi(z_*)+beta z_*]),
the remaining exact z integral has the form I(y)=integral a(y,xi)e(Lambda y xi²/2) dxi, with bounded smooth compact amplitude (after extending by zero), uniformly over the enclosed support and parameters. The change is uniformly nonsingular by psi'' bounded above and below. Every fixed y derivative of I is O_j(Lambda^(-1/2)). To see this directly for a derivative of order j, terms with phase derivatives have factors Lambda^h xi^(2h), h≤j. On |xi|≤Lambda^(-1/2) the trivial bound suffices; on smooth dyadic shells |xi|~2^k Lambda^(-1/2), integrate by parts in the shell variable, gaining arbitrary powers (Lambda xi²)^(-1) to absorb these factors. Sum the shells. This proves the exact derivative estimate rather than only an asymptotic leading term.

After this z change, the remaining radial phase is N' y kappa, where
    kappa=w+b−p−w²/(w−b).                                    (5)
This follows by substituting r=w/(w−b) into
w(2+epsilon_0 z_*−2r)−p−b epsilon_0 z_*.
Integrating by parts in y using the uniform derivative bound for I yields for each mode
    <<_C N'L0 Lambda^(-1/2) (1+N'|kappa|)^(-C).

Since w,p,b are integers, the quantity
    E=(w−b)(w+b−p)−w²
is integral and kappa=E/(w−b). For each fixed E with w²+E≠0, the relation
    (w−b)(w+b−p)=w²+E                                         (6)
has only divisor-many ordered integer factor pairs and hence only divisor-many (p,b). All heights are polynomial. The case w²+E=0 is negligible by the preceding decay: |kappa|~w, and there are polynomially many central modes (indeed O((1+w)^2)), so the contribution is bounded by the same scale after choosing enough decay. Thus the central weighted mode count is
    <<_eps X^eps sum_E (1+N'|E|/w)^(-C)
    <<_eps X^eps (1+w/N').
Multiplication by N'L0 Lambda^(-1/2)=N'^(3/2)/sqrt(w) proves (3). The exact factorization (6) is essential, and no equidistribution assertion is used.

Equivalent sequential view (independently derived by review14): in s=N_1+N_2,d=N_2−N_1, the phase w(s−sqrt(s²−d²)) has stationary action d sqrt(z(2w+z)) after the s-Poisson step. The residual near square obeys
    (z+w−y)(z+w+y)=w²+r_1,
the same divisor mechanism. We used the direct N,d coordinates to avoid a parity sublattice.

## 3. Fejér majorization and mean denominator occupancy

Use a nonnegative Fejér majorant for ||qU||≪G/A of bandwidth H_f~A/G=N'/L0, with a sufficiently small fixed constant in H_f and coefficient bounds O(1/H_f). When G/A is bounded below the corresponding trivial bounded-band estimate also holds. In the improved range G≪A by a fixed power, H_f grows and the usual choice is immediate. Sum against the nonnegative bump W at least one on the target boxes. The zero mode contributes O(N'L0/H_f)=O(L0²). By (3) and the geometric sums of h^±1/2,
    C(q) <<_eps X^eps [L0² +
         (N'^(3/2)/sqrt(q)) H_f^(-1/2)
         + sqrt(N' q) H_f^(1/2)]
     = O_eps(X^eps [L0²+N' sqrt(L0/q)+N' sqrt(q/L0)]).
This is (2). It is a positive count enlarged to all N,d; divisor weights of true factorizations are inserted only afterward as an upper bound, not assumed smooth during Poisson.

Since each actual (N_1,N_2,q) admits divisor-many occupied Delta, summing q^(-1/2) over q≤A and the pair-label set gives
    S_occ <<_eps X^eps [L0² sqrt(A)+ N' sqrt(L0) log(2A)
                        + N'A/sqrt(L0)].                     (7)
The earlier uniform Weyl estimate in a, including the normalized stationary weight by partial summation, is O_eps(X^eps C0(A/sqrt(q)+sqrt(A))). Therefore the signed pair bound in this gap dyad is obtained by multiplying (7) by A and the common stationary amplitude (H²/B)/sqrt(P'G), with factor X^eps C0. The extra sqrt(A) Weyl term summed over all pairs and gaps is O(sqrt(A) N' L0 G)=O(A L0² sqrt(A)), already subsumed by the first term.

## 4. Endpoint scale and the precise scope

The target for the centered squared density norm is P A K H rho^(-1/3). Divide the three terms just described by this target, recalling H/B=K rho², L0=N'G/A, P'=N' rho². Up to X^eps the ratios are respectively
    C0 P'^(3/2) G^(3/2)/(P A^(3/2) rho^(5/3)),
    C0 rho^(-2/3) P'/(P sqrt(A)),
    C0 rho^(4/3) A^(3/2)/(P G).                              (8)
The second is power-small uniformly since C0≲rho^(-1/3) and A grows. The third is harmless when G≥G_err=C0 rho^(4/3) A^(3/2)/P. Smaller G is covered by the original absolute small-a-gap cutoff
    G_abs=(A rho^(5/3)/sqrt(P))^(2/3),
because G_err/G_abs=C0 A^(5/6) rho^(2/9) P^(-2/3)
   ≲ B^(1/6) K^(-2/3) rho^(-11/18) ≪1
on all named adjacent boxes, using A=B rho, P≳BK rho². All the previously audited small L0, nonstationary and remainder bounds still apply.

Finally the first ratio in (8) is ≤1 (up to X^eps) uniformly provided
    G <= c A rho^(10/9)/(C0^(2/3) P^(1/3)).                   (9)
At balance the admitted gap is T^(5/3), compared with the earlier absolute T^(2/3) and single a-Weyl T. Intermediate one-variable denominator-count upgrades T^(7/6) and T^(13/8) are superseded here by the exact joint factorization. At the largest adjacent high dyad, C0≲rho^(-1/3) and P≲BK rho^(5/3), so a uniform cutoff is T^(5/3−20delta/9).

This is a bound for the same signed a-gap portion of the squared centered x-density expansion, with the actual smooth weights and finite-D correction retained. The counting masks occur only in the outer N-pair/gap averaging and never truncate the inner signed a interval. Farther gaps remain unproved; the new factorization does not imply the full C3 endpoint, or a theorem on arbitrary Fourier coefficients.

Independent mathematical cross-check: separate sequential Poisson derivation and independent full review, with coordinating review, verified the low-parameter bound, exact Morse/radial integral and integer factorization, denominator occupancy and error normalization. No general far-a covariance bound is claimed.