Independent AI cross-audit: passed. This is a lower bound on the absolute near-frequency energy of actual centered divisor Fourier coefficients, not a counterexample to the signed fourth moment. The exact diagonal bound and finite-interval diagnostic remain consistent with F4.

# Unsigned near-frequency energy is too large for the actual cyclic divisor coefficients

Internal obstruction, December 31, 2026. The exact centered coefficient definitions, variance, and complete-period fourth diagonal are in c3-cyclic-divisor-centered-variance-and-fourth-target.md. This note concerns those very coefficients, not an artificial arbitrary Fourier polynomial. It does not disprove the signed finite-interval F4 conjecture.

Take a dyadic integer a range [A,2A] (endpoints immaterial), Q≈A², 1≤J_t=L_*/t≤A^(1−δ0) for fixed δ0>0, and a positive interval I_y containing [1,t J_t] up to integer rounding and of length O(L_*), with L_*≤c A for a fixed c<1. One can simply take I_y=[1,floor(tJ_t)]. In the actual hard ranges t,L_* are smaller than A by powers, and J_t grows. The same argument works for a symmetric interval of comparable length when each relevant progression has a nonzero representative. Fix a unit z modulo t. Let I_a be the l progression in this fixed interval with l≡a z^(-1) mod t and gcd(a,l)=1, and retain the notation D0=max(1,J_t) for the high-denominator split.

For each prime p in (A,2A] with p∤t, the only multiple a of p in the a range is a=p. Since all positive l in the chosen interval satisfy l<p and the progression step is t, all l in I_p are p-units and are distinct modulo p. The progression has at least one l (and ≍J_t when J_t grows). There is no spurious l=0 solution. In the symmetric analogue t>1 also excludes zero by l≡p z^(-1) mod t; one may simply discard zero if another representative is present. Put N_p=#I_p, so 1≤N_p≤c' p with c'<1 (indeed N_p≪J_t). The high frequencies of this prime denominator are exactly
    G_{p,r}=p^(-1) Σ_{l∈I_p} e(−r t l^(-1)/p), r=1,...,p−1.
Multiplication by t and inversion are permutations of units, so finite Parseval yields
    Σ_{r=1}^{p−1}|G_{p,r}|²=N_p/p−N_p²/p².
Also max_r |G_{p,r}|≤N_p/p. Therefore
    Σ_{r=1}^{p−1}|G_{p,r}| ≥ 1−N_p/p ≫1.
These fractions are all high because p>A≫J_t. The prime number theorem in the fixed dyadic interval supplies ≫A/log A such p; primes dividing t cost at most divisor-many and in the hard range t<A none can be excluded. It follows that the total absolute high Fourier coefficient mass of this actual F, denoted S_1, obeys
    S_1=Σ_{d>D0}Σ_r^* |G_{d,r}| ≫ A/log A.
Only the prime denominators were used; no randomness or lower bound on unstructured coefficients was assumed.

Now form all ordered pair frequency sums
    theta=r_1/d_1+r_2/d_2 (mod1)
with mass |G_{d_1,r_1} G_{d_2,r_2}|. Their total mass is S_1². Partition the circle into O(Q) consecutive arcs of length at most 1/(10Q). If W_j is the sum of the pair masses in arc j, Cauchy-Schwarz gives
    Σ_j W_j² ≥ S_1^4/O(Q) ≫ A^4/(Q log^4 A).
Every ordered pair of pair sums in the same arc is a four-frequency relation whose distance from an integer is ≤1/(10Q). Consequently the absolute near-four energy is at least A^4/(Q log^4 A), which is ≫ A²/log^4 A at Q≈A². The independently proved exact zero relation contribution is at most X^ε J_t² even in absolute value. Thus when J_t is bounded away from A by a power (as at the hard scales), the same power-large lower mass remains on the nonzero close frequency relations after removing exact zeros.

For any consecutive q interval of length comparable to Q, the magnitude of its geometric-sum kernel at |theta|≤1/(10Q) is comparable to Q (the center only introduces a unit phase, with fixed comparison constants handled by narrowing the arcs). Therefore an F4 expansion taking the absolute values of all near-four terms would face mass at least of order A⁴/log⁴ A, not the desired Q J_t². Equivalently the missing signed cancellation is genuinely necessary even for the actual arithmetic Fourier coefficients in this hard regime.

This is an obstruction only to the unsigned near-frequency-energy proof. It does not give a lower bound on the true signed fourth moment: the complex G phases and the finite-q geometric phases can cancel. In particular it is consistent with the numerical evidence for F4 and the exact complete-period diagonal theorem. A proof of F4 must exploit such phases or a different arithmetic mechanism, not merely refine absolute rational pair-spacing counts.
