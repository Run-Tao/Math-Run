# Signed fourth-moment suppression of close dual carrier labels

Independent mathematical AI audit and root verification: PASS; external human peer review pending.

This is a genuine signed restricted estimate for the full rational-twist reciprocal sum. It controls only quartets whose four integer carrier labels m are close, at scale R up to a small multiple of A/sqrt(N). It does not control separated carriers.

## Statement

Let A,N,K≥2 have polynomial height in X. Assume A and N/A grow by fixed positive powers of X, as in the high dyadic C3 regime. Let R≥1 with R≤c A/sqrt(N), where c is sufficiently small depending on fixed support constants. Put X0=A²N. Consider
 D(t)=sum_{m~A} sum_{theta} b_{m,theta}(t)e(t X0/(m−theta)),
 where theta is reduced a/d in [0,1), d≤C K, and t lies in a fixed compact positive interval. Assume the amplitude extends smoothly in the real variable m, with compact m/A support, and all the fixed normalized derivative bounds
 |(A ∂_m)^i ∂_t^j b_{m,theta}(t)| ≪_{i,j} 1/d.
These assumptions hold for the smooth stationary-phase rational twists (after combining k-multiples, with the given smooth modulations). Hard endpoint smoothing is not addressed here.

Let W_0(t) be a fixed smooth compactly supported weight in that positive interval. In the expansion of int W_0(t)|D(t)|^4 dt, restrict to the quartets with max(m_i)−min(m_i)≤R. The absolute value of this entire signed restricted contribution is
 ≪_epsilon X^epsilon A(R+1)(1+K⁴/N).
At balanced A=T³,N=T⁴,K=T and R up to a small multiple of T, this is at most T^(4+epsilon), well below the full diagonal target A²=T^6. This is an estimate for a signed subsum, not for the sum of absolute quartet integrals.

## 1. Common integer shift and exact phase

Fix the differences d_i=m_i−m_4, with d_4=0 and |d_i|≤R, and the four theta_i. Write h=m_4 and x_i=d_i−theta_i. The amplitude product for this quartet is smooth in h/A,t with derivative bounds a fixed constant times product_i(1/denom(theta_i)); the restricting condition on the m differences is independent of h. Denote the signed frequency by
 Delta(h)=1/(h+x1)+1/(h+x2)−1/(h+x3)−1/(h+x4),
 and let y(h)=X0 Delta(h).

Put P1=x1+x2, P2=x3+x4, Q1=x1x2, Q2=x3x4, a=P1−P2 and b=Q1−Q2. The exact rational numerator of Delta is
 L(h)=−a h²−2 b h+a Q2−P2 b,
 over D_h=(h²+P1 h+Q1)(h²+P2 h+Q2)~A⁴. This follows by subtracting the two fractions (2h+P_i)/(h²+P_i h+Q_i). All x_i have size O(R+1).

Choose a small power W=X^eta, with W≪min(A,N/A), and a smooth cutoff chi(y/W) equal to one for |y|≤W and zero for |y|≥2W. On the omitted part, repeated integration by parts in t gives a bound by the quartet weight times O_L(W^(-L)); summed over all h, differences and rational labels this is negligible for large fixed L, since all lengths and total weights have polynomial height.

On the support of the cutoff, |L(h)|≪W A²/N. The exact numerator identity yields
 |a|≪|b|/A+W/N,
 a h=−2b+O((R+1)|b|/A+W A/N),
 L'(h)=2b+O((R+1)|b|/A+W A/N).
Consequently
 |y'|≪N|b|/A²+W/A,
 |y^(r)|≪_r (N|b|/A²+W/A) A^(1−r) for every r≥1.
The latter follows directly by differentiating L/D_h, using L''=−2a and the derivative bounds on the denominator. If |b|≥C W A/N, with sufficiently large fixed C, then
 |y'|~N|b|/A²
 throughout the cutoff support; the derivative has the sign of b, because the main term is X0 (2b)/D_h and the other terms are smaller.

## 2. Poisson in the common shift, retaining the oscillatory sign

Since |b|≪(R+1)² and R≤c A/sqrt(N), choose c small enough that |t y'|≤1/2 on the cutoff support for sufficiently large parameters. The statement is void or trivial if the scale admits no R≥1; at the intended scales A/sqrt(N) grows by a power. Apply Poisson summation in h to
 smooth_amplitude(h/A,t) chi(y(h)/W) e(t y(h)).
For every nonzero integer Fourier mode n, the phase derivative t y'−n has magnitude at least a fixed multiple of |n| on the support. Higher phase derivatives are O_r(A^{1−r}); the amplitude derivatives in h of order r are O_r(W^(-r)) times the quartet weight, since |y'| is bounded and higher derivatives have the indicated A factors. Repeated nonstationary integration by parts gives O_L(A W^(-L)(1+|n|)^(-L)) times the quartet weight. These estimates apply on the cutoff support; the amplitude and all derivatives vanish outside, so no phase bound away from the support is required. Summing n gives a negligible error.

For the zero Fourier mode, suppose |b|≥C W A/N. Write B=N|b|/A², so B A≫W, and |y'|~B. Higher derivatives are O_r(B A^{1−r}). The cutoff and smooth amplitude derivatives of order r are bounded by the quartet weight times O_r((B/W)^r), because 1/A≪B/W. Since t is bounded away from zero, integration by parts in h with the phase t y gives the bound O_L(A W^(-L)) times the quartet weight. In detail each derivative of the amplitude divided by the phase derivative costs O(1/W), and the differentiated inverse phase costs O(1/(A B))≪1/W. Iteration is valid with smooth compact support. All nondegenerate contributions are therefore negligible after summing the polynomial-height label ranges and choosing L large.

Only tuples with
 |b|≪W A/N,   |a|≪W/N
 can contribute outside this negligible error. The second condition follows from the near-shell relation for a. Notice that the common-shift cancellation is used before taking absolute values of the quartet sum. A raw unsigned near-spacing count does not give this result.

## 3. Counting the surviving degeneracies

Since x4=x1+x2−x3−a, we have
 b=(x1−x3)(x2−x3)+x3 a.
Thus the two smallness conditions imply
 |(x1−x3)(x2−x3)|≪W A/N=o(1).
At least one factor has absolute value less than a fixed constant. As x_i=d_i−theta_i with theta_i∈[0,1), this means either d1 and d3 differ by O(1), or d2 and d3 do. Also |a|≪W/N=o(1) implies |d1+d2−d3|≤O(1), since the theta contribution is bounded. In the first case d2=O(1), and in the second d1=O(1). Therefore there are only O(R+1) possible difference triples d1,d2,d3, regardless of the rational labels.

For each fixed difference pattern, the rational labels satisfy
 |theta1+theta2−theta3−theta4−(d1+d2−d3)|≪W/N.
Their weighted count is
 ≪_epsilon X^epsilon (1+W K⁴/N).
To see this, let L_theta=lcm of the four reduced denominators, at most O(K⁴). The numerator over L_theta of the displayed difference is an integer. When it is zero, the exact relation modulo one forces every maximal prime-power denominator to be repeated; hence L_theta≪K², and the weighted LCM energy argument gives X^epsilon. When nonzero, for fixed denominators its possible integer values number O(W L_theta/N). Each exact numerator has at most product of denominators divided by L_theta possible residue tuples, because the linear map to Z/L_theta is onto. The weights cancel that product; summing over divisor-many tuples for each L_theta≪K⁴ gives O_epsilon(X^epsilon W K⁴/N).

For the surviving tuples simply bound the h sum and t integral by O(A) times the quartet weight. The total is
 ≪_epsilon X^epsilon A(R+1)(1+W K⁴/N).
Choose eta sufficiently small in terms of epsilon to absorb W into X^epsilon. Combining with the negligible estimates proves the assertion.

## 4. Scope

The key requirement R≤c A/sqrt(N) ensures the phase derivative in the common integer shift stays below the first nonzero Poisson mode. For larger R there are genuine nonzero stationary modes and this argument no longer removes them. The generic separated-m quartet sum, and hence the divisor-weighted square-root fourth moment, remains open. This theorem should not be described as a bound for the full cross-m contribution.

## 5. Extension: all low common-shift derivative quartets

Closeness of all four m_i is not needed for the common-shift derivative argument. Keep the same notation h=m4, d_i=m_i−h, x_i=d_i−theta_i, a=P1−P2, b=Q1−Q2, and restrict instead to the h-independent condition
 |b|≤c A²/N.
Here the d_i may range over the full O(A) dyadic differences. The resulting signed restricted contribution is
 ≪_epsilon X^epsilon A²(1+K⁴/N).
At balanced scales this is the full diagonal order, although this is still only one part of the fourth moment.

To prove it, note the extra exact feature x4=−theta4=O(1), so Q2=x3 x4=O(A) even when x3=O(A). Thus h²−Q2~A² with positive sign on the support for large A. The numerator formula can be rewritten as
 L(h)=−a(h²−Q2)−b(2h+P2).
On the same shell |y|≤2W we obtain
 a h=−b (2+P2/h)/(1−Q2/h²)+O(W A/N),
 L'(h)=2b (1+P2/h+Q2/h²)/(1−Q2/h²)+O(W A/N).
The numerator factor 1+P2/h+Q2/h²=(h+x3)(h+x4)/h² is positive and comparable to one, since every m_i−theta_i is in the fixed positive A range. Consequently the derivative bounds and the signed lower bound |y'|~N|b|/A² when |b|≫W A/N hold uniformly in these arbitrary dyadic differences. Differentiating L/D_h gives the same higher derivative estimates: |a|≪|b|/A+W/N, L''=−2a, and the denominator and its derivatives have scale A^4 and its successive A factors.

The new low-b restriction, with c sufficiently small, therefore replaces the old |b|≪R² hypothesis in the nonzero Poisson-mode estimate. The proof of Section 2 is unchanged, including the compact smooth supports and the nondegenerate zero mode. The only surviving labels obey |b|≪W A/N and |a|≪W/N.

Even with |x3|=O(A), the exact identity b=(x1−x3)(x2−x3)+x3 a still yields product magnitude O(W A/N)=o(1). The integer differences hence fall into the two near-pairing patterns from Section 3, now with O(A) choices of the one free difference rather than O(R+1). The identical weighted near-Farey sum count and the trivial O(A) common-shift sum give the displayed A² bound.

This extension includes the earlier close-m theorem's sector when the closeness constant is taken sufficiently small, and additionally permits separated but near-paired carriers. It isolates the remaining obstruction to quartets with |b|≫A²/N, for which genuine nonzero common-shift Poisson stationary modes may occur.


Independent mathematical AI audit: PASS for the low-b extension. High-b stationary modes remain open.
