# Exact hard-j Fourier separation and shifted-grid harmonic estimates

This note extends the smooth-weight hypotheses of the recent reciprocal harmonic estimates to the actual hard dyadic j cutoffs and Fejér weights, by putting the discrete Fourier modulation into the phase instead of paying its derivative as a smooth weight. It uses shifted rational grids rather than reduced Farey fractions. The generic carrier cancellation remains open.

## 1. Exact discrete Fourier separation

Consider the weighted square-root sum on one dyadic j range,
 S(omega)=sum_{k~K} beta_k sum_{j} a_j e(omega sqrt(j k)),
 where a_j is supported on the integer interval of scale J0 (with any additional hard upper endpoint such as j<J), and beta_k is bounded and supported on the prescribed k interval. Assume the bounded variation of a_j over its support, including the two jumps to zero, is V. For the C3 harmonic weights this variation is O(1+|ell0|) when a fixed normalized Fourier modulation ell0 is present: the Fejér factor 1−j/J is bounded and linear on j<J; the hard interval cutoffs add only bounded jumps; a smooth normalized cutoff has bounded variation. The prior smooth Fourier separation controls polynomial costs in ell0.

Choose an integer period P comparable to J0, larger than the whole positive j support, for example P=ceil(4J0)+O(1) when j~J0 means j∈[J0,2J0]. Set a_j=0 at the other representatives j=0,...,P−1 and extend periodically. Its exact discrete Fourier coefficients are
 ahat_l=(1/P) sum_{j=0}^{P−1} a_j e(−l j/P),  0≤l<P.
By summation by parts on the cyclic group,
 |ahat_l|≪V/min(l,P−l) for l not zero,   |ahat_0|≤sup|a_j|.
Indeed multiplication by 1−e(−l/P) gives the Fourier transform of the circular first differences, whose absolute sum is O(V). Thus
 sum_l |ahat_l|≪sup|a_j|+V log(2P).
Choose a fixed smooth envelope U(j/J0) equal to one on the target j support and zero outside the single chosen representative interval (with smooth fixed transition margins). For every integer j the desired original weight is exactly
 a_j(original)=U(j/J0) sum_{l=0}^{P−1} ahat_l e(l j/P).
There is no periodic wrap: within the representative interval the discrete Fourier series is exact, and outside it U is zero.

For one Fourier term write rho=l/P in [0,1). The modulation e(rho j) is kept in the phase. Put n=j k and insert the exact divisibility indicator 1_{k|n}=k^(-1) sum_{a=0}^{k−1} e(a n/k). The Fourier-modulated original sum becomes
 S_rho(omega)=sum_{k~K} (beta_k/k) sum_{a=0}^{k−1} sum_n
       U(n/(k J0)) e(omega sqrt(n)+theta n),
 theta=(a+rho)/k in [0,1).
The only remaining n-amplitude is genuinely smooth. High l has not become a large amplitude derivative: its normalized phase shift rho/k is bounded by 1/k.

Poisson and the ordinary smooth one-dimensional stationary expansion in n, uniformly in theta∈[0,1), produce the same reciprocal phase e(omega²/[4(m−theta)]) with m~A and leading amplitude N^(3/4) H^(-1/2), where N~J0 K and H=A sqrt(N). The normalized stationary amplitude is a smooth function V(t,m/A,theta,k/K), with t the positive normalized omega² variable and derivative bounds independent of rho. Its stationary point n0=omega²/[4(m−theta)²]~N; the envelope U(n0/(kJ0)) is uniformly smooth, since k/K and (m−theta)/A lie in positive compact ranges. The standard one-dimensional stationary remainder per n transform is O(H^(-1/2) N^(-1/4)); summing k,a with weight 1/k costs O(K), still negligible at the balanced/high dyadic scales. Relative to the leading amplitude, the error is O(K/N). All nonstationary frequencies are handled as in the smooth proof. The bounded k weights beta_k (including hard endpoints) can be left as arbitrary coefficients: no k derivative is required. Fourier expansion of the smooth stationary amplitude in k/K has summable seminorm cost and leaves denominator/grid weights beta_k e(ell1 k/K)/k independent of a.

## 2. Uniform shifted-grid linear Fourier bound

For any fixed rho and arbitrary bounded alpha_k, the linear sum
 R_rho(v)=sum_{k~K} (alpha_k/k) sum_{a=0}^{k−1} e(v(a+rho)/k)
 satisfies R_rho(v)≪_epsilon X^epsilon uniformly for |v|≳K and polynomial-height |v|. In each inner sum the rho factor has modulus one; the normalized geometric sum is O(min(1,1/dist(v,k Z))). Choose a nearest integer multiple p of k. A nonzero p in the O(K) neighborhood of v has only divisor-many possible k. Summing min(1,1/|v−p|) over those integer p is O(log(2K)) times the divisor cost. If the nearest p is zero, the contribution from all such k is O(K/|v|)=O(1). This proves the estimate. The trivial bound O(K) is valid for all v.

This is simpler than requiring reduced numerator weights; it works directly for the arbitrary bounded hard k mask. In products of four Fourier terms, the four shifts rho_i and coefficients alpha_{k,i} may differ.

## 3. Shifted-grid LCM near energy

Take four grid labels theta_i=(a_i+rho_i)/k_i with possibly different arbitrary fixed real shifts rho_i in [0,1), k_i≤C K, and weights O(1/k_i). For the signs in any signed sum let L=lcm(k_1,...,k_4), and write
 sum epsilon_i theta_i=(n+b)/L,
 n=sum epsilon_i a_i L/k_i integral,
 b=sum epsilon_i rho_i L/k_i real and fixed for the denominator tuple.
For any fixed integer n, the number of possible numerator tuples is at most product(k_i)/L: reduction modulo L is an onto homomorphism from the product groups Z/k_i, because gcd(L/k_1,...,L/k_4)=1. Exact n gives a subset of that residue fiber. Multiplying the weights gives at most O(1/L) per fixed n and denominator tuple.

For proximity to any fixed real target at tolerance delta, there are O(1+delta L) possible integers n. Thus the total weighted near count is
 O_epsilon(X^epsilon (1+delta K^4)),
 by summing over L≤O(K^4), divisor-many denominator tuples, using sum tau(L)^4/L≪X^epsilon. The same holds for proximity modulo one, since all the signed sums here lie in a bounded interval. No reduced-fraction or common-shift hypothesis is required.

In particular the difference measures u=theta1−theta3 and v=theta4−theta2 have near self-energy O_epsilon(X^epsilon(1+delta K^4)) at every tolerance delta>0, even though their atoms need not be spaced by K^(-4). For any affine matching |u−gamma v−c|≤delta with gamma bounded above and bounded away from zero, partition the two real axes into bins of width comparable to delta. Each bin can match only O(1) of the other bins. Cauchy–Schwarz bounds the weighted matching mass by the square root of the two near self-energies, hence by the same O_epsilon(X^epsilon(1+delta K^4)). This replaces the earlier rational-difference spacing argument for shifted Fourier grids.

## 4. Averaged perturbed inner moment with shifted grids

The previous m-averaged quadratic twist proof extends uniformly to all these shifts. For the near-frequency inequality
 |sum epsilon_i (theta_i+theta_i²/m)|≤W/N, m~A,
 write Delta_theta=(n+b)/L as above and Delta_theta²=C, with |C| bounded by a fixed constant independently of n. For each denominator tuple, treat the one or two integers n nearest to −b separately, allowing all m. Their weighted contribution per m is O(1/L), so summing denominators gives O_epsilon(X^epsilon) averaged over m.

For every remaining n we have |n+b|≥1/2. The near condition implies |n+b|≪L/A+W L/N. Multiplying the near inequality by m shows each fixed numerator tuple has at most O(1+A W L/(N|n+b|)) admissible integers m. For fixed n and denominators use the same weighted residue-fiber bound O(1/L), regardless of C. The number of non-nearest integers in the indicated range is O(L/A+W L/N) (it is empty below a fixed constant), and their reciprocal-distance sum is harmonic. Summing L≤O(K^4) exactly as before gives the averaged near bound
 O_epsilon(X^epsilon [1+K^4/A²+W K^4/(A N)+W K^4/N]).
This is uniform even for four different rho_i. Smooth v/N majorization and derivative decay, followed by dyadic W, prove the same averaged inner fourth moment
 sum_{m~A} int_{v~N}|B_{rho,m}(v)|^4 dv
 ≪_epsilon X^epsilon A N [1+K^4/A²+K^4/(AN)+K^4/N]
 for each rho and its smooth normalized stationary amplitudes. The exact reciprocal Taylor remainder is retained as a v-smooth coefficient whenever N/A²≪1, as in the preceding theorem.

## 5. Consequences and scope for the actual hard weights

All the recent smooth-theta arguments can now retain the hard j weights through the discrete Fourier separation:
- The averaged inner moment and the equal carrier-offset band-overlap sector use the uniform shifted inner bound; for sums of Fourier terms, Minkowski or the absolute Fourier coefficient sum costs only the fourth power of the logarithmic/variation factor.
- The signed low common-shift derivative sector uses only the shifted-grid near sum count of Section 3 for its surviving integer difference patterns.
- The moderate-offset and signed t-curvature sectors use the affine matching bound of Section 3, which does not assume rational spacing of the shifted difference labels.
- The actual-weight Farey smoothing and its rank-one angular t-saddle version use the uniform R_rho linear sums and smooth k/individual-theta Fourier separation; the shift rho may differ in each of the four factors. For low-curvature matching use Section 3. For large curvature the Fourier high-frequency arguments are unchanged. The same bounded-variation Fourier expansion may be inserted separately in each factor, with total product of the four ℓ1 coefficient costs.

The original hard endpoint/Fejér factors are thus retained at logarithmic cost, rather than smoothed by a large derivative loss. The smooth compact stationary envelopes and the stated normalized amplitude assumptions remain essential. The exact full reciprocal additive energy theorem for reduced unshifted Farey labels is not asserted for these shifted grids (their exact rational denominators may be much larger); it is not needed for the signed cutoff transfer here.

No generic cross-carrier cancellation, full weighted fourth-moment estimate, adjacent full harmonic transfer, or new global exponent is claimed.


Independent mathematical audit: FULL PASS (exact cyclic BV Fourier expansion and no wrap; shifted-grid Poisson; high-frequency linear bound; four arbitrary shifts LCM near energy; averaged inner quadratic moment; scope of hard endpoint transfer). The high dyadic assumption required for negligible K/N stationary error remains in force. External human peer review pending.
