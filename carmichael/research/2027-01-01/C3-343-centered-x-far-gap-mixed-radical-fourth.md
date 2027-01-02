# C3-343: A mixed ordinary/product fourth moment for the far a-gap covariance

January 1, 2027. Extends the audited double-Poisson all-gap lower-product sector specifically on the genuinely far gap dyads G~A. The full high Fourier-product covariance remains open. The ordinary unweighted root fourth moment below is proved independently of the true product-weighted one; no ordinary estimate is inferred for divisor weights.

## 1. Exact bilinear radical phase and smooth parameters

Use the same notation and stationary x/second-Poisson construction as in the all-gap lower-product note, with G~A, N_i=|ell_i|k_i~N', P'=N' rho², C0=1+R/B, D0=C0/rho. The common factor after the x stationary phase and double Poisson in a,g is
    (H²/B) A/(rho N').
On enlarged central support p,n~N', U=(sqrt(N_1)−sqrt(N_2))²~N', p−U~N'>0, and N_1>N_2 (the opposite ordering can be conjugated). The exact radial coefficient is kappa=(p−U)²/(4U)−n. Put N_3=n+p, N_4=n, Lambda_0=A sqrt(N'), and
    R_* = sqrt(N_3)−sqrt(N_4)−sqrt(N_1)+sqrt(N_2).
The algebraic identity
    4U kappa
      = R_* (sqrt(N_3)+sqrt(N_4)+sqrt(U))(p−U+2 sqrt(U N_4))
shows that G kappa = Lambda_0 sigma R_* for a positive smooth normalized function sigma comparable to one with uniformly bounded derivatives, since G~A, U~N' and all boxes stay a fixed margin away from their singular boundaries. In particular the expression for sigma is smooth also at R_*=0; it is the displayed factorization divided by 4U Lambda_0/G and not a quotient by a possibly zero residual.

As in that note, factor the exact quadratic z critical action in the joint a,g Poisson step and let J(y) denote the exact remaining z integral multiplied by sqrt(Lambda), Lambda~N'G. The derivative bounds from Gaussian shells apply not just to y but also to the normalized stationary parameters: differentiating Lambda gives a factor O(Lambda xi²) for each phase derivative after shifting z by its critical point, and each derivative of the shifted amplitude has the stipulated smooth norm. Since Lambda≫D0² by a power, the same shell integration proves normalized J derivatives with the corresponding powers of D0 (or the smaller powers below). The smooth compact weights can be extended in enlarged central ranges; all noncentral tails, previous x-stationary remainders, and small N'G/A cases are handled in the earlier note. No new stationary truncation in a is introduced. Now in the radial integral change tau=sigma y. This linearizes the phase EXACTLY as e(Lambda_0 tau R_*), with tau in a fixed compact positive interval. Its Jacobian and all normalized derivatives are bounded on support.

The coefficient in the resulting integral can be treated as a smooth function of seven normalized variables
    N_1/N', N_2/N', N_3/N', N_4/N', tau, k_1/K, k_2/K,       (1)
where crucially |ell_i|=N_i/k_i and each actual factorization is still summed. Relative to the earlier isotropic derivative bound D0^j, one has the anisotropic bound
    |partial_other^alpha partial_k^gamma weight|
      <<_{alpha,gamma} D0^|alpha| C0^|gamma| .                (2)
Here 'other' means the first five variables of (1), and derivatives are with respect to their normalized coordinates.

We verify the distinction in (2). At fixed N_i (not fixed ell_i), the large homogeneous radical a_i sqrt(N_i) is independent of k_i, and all fixed normalized k derivatives of its exact error e_i are O_j(R'/(A sqrt(N'))) because |ell_i|=R'*(N_i/N')/(k_i/K). On G~A support the normalized radical difference (R_2−R_1)/(G sqrt(N')) has size rho, but each k derivative of positive order has size O_j(1/(A K G)), polynomially much smaller than rho. All mixed derivatives in the other normalized variables preserve that small bound for the error, whereas the homogeneous radical difference has uniformly bounded derivatives in those other variables. Differentiating the ratio for x_*/B therefore costs at most rho^(-1) per other derivative, and no additional rho loss per k derivative: each occurrence of a k derivative of the denominator contributes the tiny factor just noted, absorbing its denominator factor. The normalized numerator, the stationary curvature and the normalized original amplitudes obey the same estimates. For the finite correction, subtract the square of the homogeneous radical difference from the square of the exact one and divide by g. The homogeneous factor has size G sqrt(N') rho on support and is independent of k. Thus all pure k derivatives of the correction are O_j(R'/B) (the second-order error terms are smaller); additional other derivatives cost at most a power rho^(-1) per derivative. The phase factor e(correction) then satisfies (2), since R'/B≲C0. The direct k-dependence through the original smooth amplitude and Fourier multiplier is normalized and bounded: D_i/(x_*+a_i)~H and k_i/K is a smooth compact argument; at fixed N_i the product |ell_i|D_i=a_i² N_i+|ell_i| has only the same small finite correction. The parameter changes of the z-critical point, Lambda and sigma depend on N_i,p,n, not on the k_i at fixed N_i. Applying the shell proof with mixed derivatives in these parameters therefore preserves (2), as does tau=sigma y. Smooth cutoffs in the nonvanishing radical denominator and enlarged stationary supports are independent of k apart from the same small error terms, and cause no extra k derivative loss. This establishes (2) for the actual covariance weights.

## 2. Separated smooth Fourier expansion

Embed the compact support in a fixed box, using separate smooth one-variable cutoffs equal to one on it. Fourier expand the weight in (1), extending smoothly periodically inside the box. Fix arbitrarily small zeta>0. By (2) and enough integrations by parts, frequencies beyond a constant times D0 X^zeta in the first five variables, or C0 X^zeta in the two k variables, have arbitrarily power-small total effect (the original label counts and scales are polynomial). Parseval, the uniform bounded coefficient, and Cauchy–Schwarz in this frequency box give total absolute coefficient sum
    <<_eps X^eps D0^(5/2) C0.                               (3)
This is the square root of the number of modes, not its full count. The separated smooth cutoffs can be retained on each variable. The tau-frequency modulation has modulus one and is harmless when using Hölder on the integral.

Each factor in the mixed integral is now either an actual product-weighted root sum, with phases e(Lambda_0 tau sqrt(N_i)) and harmless Fourier modulations in N_i/N', k_i/K; or an ordinary smooth root sum in N_3,N_4 with modulation e(m N_i/N'), |m|≲D0 X^zeta. In the product sums N_i=k_i |ell_i| is still summed over its true positive integer factorizations. Its coefficient at N_i is bounded by X^eps uniformly, irrespective of the modulations. No smoothness of this aggregated divisor coefficient is assumed.

## 3. Fourth moments at this frequency

All integrals in tau below may be majorized by a fixed smooth nonnegative cutoff on its positive compact interval.

(a) For either product-weighted sum, direct expansion and the Robert–Sargos exponent 1/2 spacing theorem gives
    integral |F_product(tau)|^4 d tau
       <<_eps X^eps (N'^2+N'^3/A).                           (4)
Indeed the tolerance in the sum of square roots from integrating the linear phase Lambda_0 tau is 1/Lambda_0=1/(A sqrt(N')), or normalized tolerance 1/(A N'). The bounded divisor coefficients cost X^eps; dyadic decay of the smooth Fourier kernel and the same theorem prove (4). It is an upper bound retaining the dense term, not a diagonal assertion for product weights.

(b) The ordinary sum has the stronger bound, with its actual modulation,
    integral |F_ordinary,m(tau)|^4 d tau
       <<_eps X^eps N'^2 [1+(1+|m|) A/N'].                  (5)
Proof: for a smooth normalized cutoff chi and xi=Lambda_0 tau, write
    F_ordinary,m(tau)=sum_{j~N'} chi(j/N') e(xi sqrt(j)+m j/N').
Poisson in j, central dual u~A, and put theta=m/N'. Here |theta|≪A throughout the retained modes. The exact stationary point is j_* = xi²/[4(u−theta)²], and the exact action is xi²/[4(u−theta)]. The negative second derivative gives a common signature and amplitude sqrt(N'/A) times uniformly smooth bounded weights in tau,u/A, since the small shift theta is retained exactly. The usual smooth one-dimensional stationary expansion has parameter A N', per-mode error O(N'(A N')^(-3/2)), summing O(A) modes gives O((A N')^(-1/2)); nonstationary tails are negligible. This standard expansion is uniform including the support-edge case by extending the smooth amplitude by zero. The resulting error is negligible in the fourth moment by the triangle inequality.

In the main fourth moment the pair reciprocal phase is xi²/4 times a signed sum of four 1/(u−theta). Because tau is separated from zero, repeated integration by parts gives rapid decay outside frequency difference 1/(A² N') and its dyadic expansions. Each shift changes 1/u by O(|m|/(A² N')), so for tolerance 2^b/(A² N') the ordinary unshifted reciprocals are within O((2^b+|m|)/(A² N')). Apply the Robert–Sargos exponent −1 spacing theorem to u~A:
    near tuples <<_eps X^eps [A²+(2^b+|m|)A³/N'].
Multiply by the fourth power (N'/A)² of the stationary amplitude, and sum the rapid dyadic decay. This is (5). In particular if N'/A≫D0 X^zeta, the ordinary-root fourth moment on every retained mode is at diagonal size. The smooth coefficient of the main dual sum has uniform fixed-order tau derivatives, as it is evaluated at the exactly shifted j_* and theta is merely a small fixed parameter for that mode.

For both (4) and (5) the spacing theorem is Theorem 2, equations (5.1)–(5.2), O. Robert and P. Sargos, Three-dimensional exponential sums with monomials, J. reine angew. Math. 591 (2006), https://perso.univ-st-etienne.fr/rool6510/robert-2006-crelle.pdf. Comparable unequal dyadic intervals follow by splitting and Fourier Hölder with a positive smooth majorant. All uses are positive upper counts; no signed dense-term cancellation is assumed for the product sums.

## 4. Mixed Hölder transfer and endpoint scope

For each separated weight mode, Hölder on tau of the four factors (two true product sums and two ordinary sums) bounds the absolute mixed integral by
    X^eps N'^2 [(1+N'/A)(1+D0 X^zeta A/N')]^(1/2).
After (3) and the common factor of §1, divide by the centered target P A K H rho^(-1/3). The dyad ratio is at most
    X^eps D0^(5/2) C0 rho^(-2/3) (P'/P)
          [(1+N'/A)(1+D0 X^zeta A/N')]^(1/2).              (6)

If P' is below the earlier all-gap cutoff sqrt(PA) rho^(11/6)/sqrt(C0), we already have that proof. Above it,
    N'/A >= sqrt(P/A) rho^(-1/6)/sqrt(C0),
which exceeds D0 by a fixed power on the named boxes: the ratio is at least sqrt(K) rho^(11/6) using P/A≳K rho and C0≲rho^(-1/3). Thus choose zeta sufficiently small and absorb the ordinary factor in (6). Using N'=P'/rho², the remaining ratio is
    <<_eps X^eps C0^(7/2) rho^(-25/6) P'^(3/2)/(P sqrt(A)).
It is within the target whenever
    P' <= c (P² A)^(1/3) rho^(25/9) C0^(-7/3).              (7)
For the largest adjacent outer dyad this cutoff scale is T^(11/3−37delta/9), or R' scale T^(8/3−31delta/9). At balance the earlier all-gap cutoff P'~T^(7/2) grows to T^(11/3) on the genuinely far G~A dyads. The ratio of (7) to the previous all-gap cutoff is (P/A)^(1/6) rho^(17/18) C0^(-11/6), at least K^(1/6) rho^(31/18) on all outer dyads. This is a fixed power gain uniformly for 0≤delta≤.1. It does not extend the same improved range to intermediate G≪A, because the factorization of the smooth coefficient in full N_i/N' and N_3/N' coordinates then needs shorter-scale derivative accounting.

In particular the generic top product range P'~P at G~A remains open. The loss sqrt(N'/A) from the raw product fourth moment (4) is real in this argument. We have not asserted that (4) has diagonal size; the true weighted reciprocal product fourth-moment problem (or a different signed transfer) is still needed to remove that loss. This is a rigorous more limited covariance sector, not a proof of the full centered variance or C3 endpoint.

Independent mathematical cross-check: separate review and coordinating review checked the exact radical factorization, anisotropic weights, separated Fourier expansion, ordinary shifted reciprocal moment and mixed Hölder normalization. Product-weighted fourth moments are not assumed diagonal.
