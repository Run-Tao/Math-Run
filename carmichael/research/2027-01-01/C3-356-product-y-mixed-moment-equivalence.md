# Two-sided Fresnel transfer for separated product-root mixed moments

January 1, 2027. This is a structural equivalence at the high product-y frequencies, not a bound for the remaining mixed moment. It shows that imposing diagonal fourth moments on each root factor is sufficient but stronger than necessary: the exact high variance can be tested by mixed moments of actual separated factor ranges.

## 1. Setup and assertion

Use the product-radical difference setting with M=nb, M'=n'b', n,n'~Y/K, b,b'~K. Take a separated smooth pair weight w(n,n') in the following precise sense: individual complex weights a_M,b_M' arise from compact smooth weights in their respective two normalized factor coordinates, summed over actual product representations. Assume the two product supports have fixed strict separation, say
    S= sqrt(M)−sqrt(M') ~ sqrt(Y)>0
for every pair of occupied product indices. No independent divisor-coefficient smoothing is assumed. Define
    F(xi)=sum_M a_M e(xi sqrt(M)),
    F'(xi)=sum_M' b_M' e(xi sqrt(M')),
    G(t)=sum_{M,M'} a_M overline(b_M') e(t S²).
Let G0 be the continuous reference with the same smooth factor weights, as in the product-y variance chart. Its transform at t~T is rapidly small whenever TY grows by a fixed power, by the smooth positive-root difference change of variable already proved there.

Fix a high dyad T (in particular sqrt(A)≲T≲A is the outstanding range), so TY grows by a fixed power. Fix a smooth positive frequency cutoff chi in an interval xi/(T sqrt(Y))∈[c,C] with fixed 0<c<C. Then
    (1/sqrt(Y)) integral |chi(xi/(T sqrt(Y))) F(xi) overline(F'(xi))|² d xi
       << integral_{t~T, fixed enlargement}|G(t)-G0(t)|² dt
          + negligible.                                      (1)
The constants depend only on the fixed supports and separation margin. Together with the earlier forward Fresnel-Plancherel estimate (which allows a corresponding dynamic band enlargement), this gives a two-sided scale transfer for the mixed moment. These inequalities are not a self-fourth moment identity for arbitrary non-separated weights.

## 2. Positive-sign frequency Plancherel and localization

Let
    H_+(s)=integral_{xi>0} chi(xi/(T sqrt(Y))) F(xi) overline(F'(xi))
                        e(-s xi²/4) d xi.
The change v=xi²/4, followed by ordinary Plancherel in s, gives exactly
    integral_R |H_+(s)|² ds
       = integral_{xi>0} (2/xi)|chi(xi/(T sqrt(Y)))F(xi)overline(F'(xi))|² d xi
       asy (1/(T sqrt(Y))) integral |chi F overline(F')|².     (2)
For each actual pair, the phase in its xi integral is S xi - s xi²/4, whose stationary point on the positive support requires s positive and comparable to 1/T. Outside a fixed enlarged positive interval I_s~1/T, in the normalized coordinate xi/(T sqrt(Y)) its derivative is separated by c TY (1+T|s|), after choosing the constants of I_s from the fixed S and xi ranges. Higher derivatives are bounded by the corresponding scale. Integration by parts therefore bounds the pair integral by
    O_J(T sqrt(Y) (TY(1+T|s|))^(-J)).
The sum over the actual products has polynomial total absolute mass (O_eps(X^eps Y²)). Integrating the squared bound outside I_s yields arbitrarily power-small error. Thus all the relevant norm in (2) lies on I_s. The analogous integral H_-(s) with the reflected cutoff at negative xi is negligible on I_s, since S>0 and s>0 then give derivative S - s xi/2 bounded away from zero in the same normalized sense.

## 3. Inverse transfer via a smoothed full Fresnel transform

The full oscillatory Fresnel transform, for s≠0, is
    H_full(s)=integral_R F(xi)overline(F'(xi))e(-s xi²/4)d xi
       = e(-sgn(s)/8) (2/|s|)^1/2 G(1/s).                  (3)
This is an exact identity of tempered distributions as well as ordinary functions away from zero. For justification, it suffices to regularize each of the finite exponential terms in xi by a Gaussian e^(-epsilon xi²). Its Fourier Gaussian integral has amplitude bounded by a constant times |s|^(-1/2) for s≠0 and exponential factor of modulus at most one; as epsilon tends to zero it converges pointwise to the displayed Fresnel formula. The locally integrable domination |s|^(-1/2), with polynomial growth at infinity, justifies distributional convergence and excludes an additional singular term at s=0. The strict S separation is already available; no summation over unbounded labels is involved. In particular
    |H_full(s)| << X^eps Y² |s|^(-1/2).
When weights are complex this bound uses the total absolute product-pair mass.

Combine the positive and reflected negative frequency cutoffs to a single smooth even multiplier. It has the form psi((xi²/4)/(T²Y)) for a fixed psi compactly supported away from zero. Multiplication by this multiplier in the v=xi²/4 frequency variable is convolution by a Schwartz kernel in s:
    H_+(s)+H_-(s)= K_{T²Y}*H_full(s),
    K_{T²Y}(s)=T²Y K(T²Y s),    ||K_{T²Y}||_1=O(1).
Fourier convention may reflect K without changing any bound; K is the inverse Fourier transform of psi in the relevant convention. This exact convolution relation is valid with the distributional full transform just justified. It is important to take the even cutoff here, because xi↦xi²/4 has two branches; the negative branch has already been shown negligible on I_s.

For s in I_s restrict the convolution to a fixed slightly larger positive interval I_s'~1/T. The discarded tail is arbitrarily power-small: for u outside I_s' one has |s-u|≫T^(-1)+|u| after choosing the enlargement, and the bound on H_full(u) is locally integrable. On substituting v=T u the absolute tail is bounded by a polynomial factor in T,Y times (TY)^(-J) for every fixed Schwartz order J. Inside I_s', Young's inequality with the bounded kernel L¹ norm gives
    ||H_+||_{L²(I_s)} ≤ C ||H_full||_{L²(I_s')} + negligible.
Using (3) and t=1/s,
    integral_{I_s'} |H_full(s)|² ds
       = 2 integral_{t~T enlarged} |G(t)|² dt/t
       asy (1/T) integral_{t~T enlarged}|G(t)|² dt.
The continuous G0 is negligible on this band. Combine with (2) and the negligible tails to prove (1).

## 4. Consequence for the actual short-product variables

The forward estimate of the product-y low/intermediate variance chart gives the opposite direction on the corresponding enlarged xi band. Thus, after separating the smooth pair weights over genuinely separated supports, the high product-y variance task is equivalent in scale to bounding the mixed true root moment there. A uniform self-fourth bound for each F by Hölder suffices but is not logically necessary.

Apply the established product-root Poisson chart to each factor: xi~T sqrt(Y), x=xi²/4~T²Y, with F expressed as sqrt(Y/T) times its centered short product. The relevant mixed fourth moment is consequently
    integral_{x~T²Y} |D_1(x)|² |D_2(x)|² dx << (T²Y) T²
with the actual two smooth separated product ranges (and the familiar explicit rho-margin if required by the enclosing far-covariance normalization). The two rectangular divisor combs have separated rational frequency bands on their common principal support: the stationary identity for the first Poisson step gives b/j=2 sqrt(M)/xi for the corresponding original product scale, up to fixed enlarged smooth support margins, and similarly for M'. One can use smaller fixed support subboxes and x subdyads to retain a fixed gap between those bands. This separation does not prove the mixed fourth bound, but it supplies a possibly weaker genuine target than diagonal self-fourths for arbitrary product weights. The previously proved distinct-shift trace reduction applies equally to the mixed expansion: repeated-shift patterns are controlled by the known individual and mixed second moments and the bounded product coefficients. Generic four-distinct-shift signed correlations remain open.

No arbitrary spectral separation hypothesis replaces the true factor weights, and (1) does not itself give an upper estimate for the generic high variance. It is an exact reversible scale transfer within its separated smooth support assumptions.

Independent internal mathematical cross-check passed the reverse Fresnel identity, distributional regularization, reflected-band localization, Young estimate, normalizations and expected separated-root bands. The actual mixed fourth bound remains open.
