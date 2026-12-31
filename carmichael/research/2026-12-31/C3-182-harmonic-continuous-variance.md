# Continuous-only harmonic variance via exact smoothing and ordinary root fourth moments

Status: analytic auxiliary lemma independently AI-audited PASS by a mathematical reviewer and the root reviewer; external human review pending. It proves a continuous variance estimate, not a sampled one. It does not close the endpoint and does not apply an unjustified continuous-to-discrete transfer.

## 1. Setup and statement

Use the sampled variance setting of [C3-171](C3-171-signed-harmonic-cone-reduction.md). On upper dyadic blocks set n~N, x~A, s,t~S=N lambda^2, lambda=A/B comparable to A/C; Aλ is large, and
    N>=T^(7/2), N<=T^(4+11delta/6),
    A=T^(3-delta), lambda~T^(-delta)
for fixed sufficiently small delta>0. In particular H=A sqrt N has a fixed power margin below S^(3/2). We consider separated smooth compact dyadic weights w_x,w_s,w_t, including Fourier modulations of polynomially bounded seminorms as allowed in the separation. For real n~N define the exact smooth extension
    E(n)=(1/A) sum_{x~A,s,t~S} w_x(x)w_s(s)w_t(t)
               e(x eta -2x sqrt(n)(sqrt(s)+sqrt(t))),
    eta=(sqrt(s)+sqrt(t))².
For integer n this is exactly the root-sum form obtained after Poisson in r (the omitted e(xn) is 1 only at integer n, so we explicitly use the above extension for continuous n). We prove
    int_{n~N} |E(n)|² dn <<_epsilon X^epsilon N S²
up to the fixed smooth seminorm costs. No n-divisor coefficient is used. For balanced lambda~1 this is N³; on the adjacent ray it is N³ lambda^4, slightly weaker than the lambda-sensitive target even if one could transfer it to samples.

The only new input beyond Fourier/Plancherel is the independently proven ordinary high-frequency square-root fourth moment (see [C3-177](C3-177-harmonic-high-frequency-root-fourth-moment.md)), applied in its smooth unweighted form.

## 2. Exact smoothing in beta and Plancherel scaling

Choose a Schwartz function Phi whose Fourier transform is smooth compactly supported and equals 1 on the interval of 2 sqrt(n/N) for n in our integration range. With Fourier convention hat Phi(t)=int Phi(y)e(-ty)dy, set
    beta0=x(sqrt(s)+sqrt(t)),
    G_x(beta)=sum_{s,t} w_s(s) w_t(t)
            e(beta0²/x) Phi(sqrt(N)(beta-beta0)),
    G(beta)=(1/A) sum_x w_x(x) G_x(beta).
The smooth kernel need not be nonnegative. This is an exact identity construction, not an approximation of the chirp:
    hat G(2 sqrt n)=E(n)/sqrt N
on the prescribed n range, because each translated kernel has Fourier transform
    N^(-1/2) hat Phi(v/sqrt N) e(-v beta0).
Changing variable v=2 sqrt n in the n integral (dn~sqrt N dv) and Plancherel yield
    int_{n~N}|E(n)|² dn << N^(3/2) ||G||_2².
It remains to show ||G||²<<_epsilon X^epsilon S²/sqrt N.

All beta0 lie in a fixed compact dyadic interval of scale A sqrt S. Insert a smooth beta cutoff equal to one on a larger interval at this scale. The exterior tails of G_x are negligible in L² by Schwartz decay: |sqrt N(beta-beta0)| is bounded below by a fixed multiple of A sqrt(NS) outside the enlargement, and all counts/heights are polynomial. Thus in the following beta is restricted to a compact fixed positive normalized beta range.

## 3. Remove the chirp exactly, without replacing beta0 by beta

Put h=sqrt N(beta-beta0), u=beta/(x sqrt N). Then the identity
    e(beta0²/x)=e(beta²/x) e(-2u h+h²/(N x))
gives
    G_x(beta)=e(beta²/x)
               sum_{s,t} w_s(s)w_t(t) Phi(h)e(-2u h+h²/(N x)).
Note u is in a fixed compact interval (indeed O(lambda)) on our beta range.

The kernel depending on u can be expanded exactly in a Fourier series on a larger fixed compact torus in u after multiplying by a smooth cutoff equal to one on the relevant range:
    Phi(h)e(-2u h+h²/(Nx)) = sum_{l in Z} e(l u/P) Phi_{l,x}(h)
for a fixed period P, on that range. For every fixed set of Schwartz seminorms and every D,
    seminorm(Phi_{l,x}) <<_D (1+|l|)^(-D)
uniformly in x,N. Indeed integrate by parts in u (producing powers of h absorbed by the Schwartz Phi), and derivatives in h of the quadratic correction e(h²/(Nx)) are bounded by fixed polynomial powers of h since Nx>=1. The Fourier transforms of these kernels obey the same uniform Schwartz bounds. In particular no approximation e(beta0²/x)≈e(beta²/x), which would be invalid at this smoothing width, is made.

Define
    F_{l,x}(beta)=sum_{s,t} w_s(s) w_t(t)
                   Phi_{l,x}(sqrt N(beta-x(sqrt(s)+sqrt(t)))),
and its continuous counterpart mu_{l,x} obtained by replacing sum_{s,t} with int ds dt. Then on the compact beta range
    G_x=e(beta²/x) sum_l e(l beta/(P x sqrt N)) F_{l,x}.
The corresponding expression replacing F by mu defines G_{x,main}; the remainder is G_{x,err}. All sums converge absolutely in the required smooth norms.

## 4. L² discrepancy of each unweighted pair convolution

Write the ordinary root sums and integrals
    S_s(h)=sum_s w_s(s)e(h sqrt s), I_s(h)=int w_s(y)e(h sqrt y)dy
and similarly for t. The convolution identity and Plancherel, with h=x tau, give
    ||F_{l,x}-mu_{l,x}||²
      = (1/(N x)) int_R |hat Phi_{l,x}(h/(x sqrt N))|²
                       |S_s(-h) S_t(-h)-I_s(-h) I_t(-h)|² dh.
The signs are immaterial for the bounds. The scale of this Fourier kernel is H_x=x sqrt N~A sqrt N.

We use the following direct consequence of the ordinary high-frequency fourth moment:
    int_{|h|<=H'} |S_s(h)S_t(h)-I_s(h)I_t(h)|² dh
       <<_epsilon X^epsilon H' S²
for sqrt S<=H'<=c S^(3/2), with the stated smooth seminorm costs. At |h|<=c0 sqrt S with a sufficiently small fixed c0, the nonzero Poisson frequencies for each root sum are nonstationary (derivative h/(2sqrt s) has size <1/2); repeated integration by parts gives S_s=I_s+O_D(S^(-D)), and similarly t. This controls the low-frequency main subtraction, including h=0. For h on the transition range of fixed constant times sqrt S, only O(1) stationary Poisson frequencies occur, each with amplitude O(sqrt S), hence the same bound. Above it use dyadic high-frequency fourth moments from the reviewed lemma and Cauchy for |S_s S_t|², summing dyadically; the smooth integrals I_s,I_t decay by integration by parts and contribute a smaller term. This proves the consequence.

Because H_x lies with fixed power margin below S^(3/2), choose small epsilon_0>0 so H_x T^epsilon_0 remains below it. On this interval apply the preceding estimate and the rapid Fourier decay of hat Phi_{l,x}, summing frequency shells. The residual tail beyond H_x T^epsilon_0 is negligible by arbitrary Schwartz decay and the trivial |S_s S_t|,|I_s I_t|<=O(S²). Thus
    ||F_{l,x}-mu_{l,x}||²
       <<_{epsilon,D} X^epsilon (1+|l|)^(-D) S²/sqrt N.
The modulation e(l beta/(P x sqrt N)) has unit modulus; sum l using the rapid seminorm decay. Multiplication by the chirp e(beta²/x) and the beta cutoff does not enlarge norms. Cauchy or the triangle inequality in L² over the O(A) x weights with 1/A normalization now gives
    ||G_err||² <<_epsilon X^epsilon S²/sqrt N.
This bound handles all x including x≠x', without taking an unsigned close-collision count.

## 5. Smooth continuous main term and offdiagonal x oscillation

Change integration variables s=S p²,t=S q² in mu_{l,x}. The sum z=p+q has a fixed smooth compact density M(z), obtained by integrating 4 p q times the smooth weights along p+q=z. Its derivatives have bounded smooth seminorm costs. Then
    mu_{l,x}(beta)=S² int M(z) Phi_{l,x}(sqrt N(beta-x sqrt S z)) dz
      = [S^(3/2)/(x sqrt N)] int
           M(beta/(x sqrt S)-h/(x sqrt(NS))) Phi_{l,x}(h) dh.
Thus the amplitude and every fixed derivative in the normalized beta variable beta/(A sqrt S) are O_D((1+|l|)^(-D) S^(3/2)/(A sqrt N)). Derivatives of the modulation e(l beta/(P x sqrt N)) cost powers of 1+|l|, absorbed by the decay since sqrt(S/N)~lambda<=O(1). Summing l and including the beta cutoff leaves
    G_main(beta)=(1/A) sum_x w_x(x) e(beta²/x) M_x(beta),
with these same smooth amplitude bounds.

Expand the squared norm. For x=x' the contribution is at most
    (1/A²) A (A sqrt S) [S^(3/2)/(A sqrt N)]²
      = S^(7/2)/(A² N).
For x!=x' the phase is beta²(1/x-1/x'). On the compact positive normalized beta range its first derivative in beta/(A sqrt S) has magnitude comparable to
    (A² S)|1/x-1/x'| ~ S |x-x'|,
and higher derivatives controlled by the same scale. Repeated integration by parts therefore bounds each cross integral by its volume/amplitude bound times O_D((1+S|x-x'|)^(-D)). Summing over x' for fixed x is O(1). Hence the same diagonal bound controls the entire G_main norm:
    ||G_main||² << S^(7/2)/(A² N).
This is smaller than S²/sqrt N here, since S^(3/2)/(A² sqrt N)=N lambda³/A²<<1. Combining Sections 4 and 5 gives the claimed continuous estimate.

In fact, for the original stationary-support patches, beta/x=sqrt(s)+sqrt(t) is uniformly less than sqrt(n) because phi*=1-u-v is bounded positively. With appropriate finitely many fine smooth patches, the main chirp Fourier integral at 2sqrt n is nonstationary and negligible directly. The L² estimate above does not require this additional observation or assume such a patching.

## 6. Explicit sampling gap and no endpoint transfer

The beta support has width O(A sqrt S), whereas sampling t=2sqrt n at consecutive integer n has spacing of order 1/sqrt N. Thus the Fourier transform is sampled well below its natural Nyquist resolution 1/(A sqrt S); their ratio is A sqrt(S/N)=A lambda, a large power. A generic sampling/large-sieve inequality for an x-bandlimited Fourier transform permits an extra factor of this order relative to the continuous integral. Smoothness by itself does not remove it. For example, a compact smooth beta weight modulated by e(2sqrt(n0) beta) has a Fourier peak of width 1/(A sqrt S) at a sample point, demonstrating the possibility of this sampling loss for unrestricted G. That example is only a functional-analytic obstruction, not an example of the actual arithmetic G.

Our exact G has special oscillatory coefficients, and these could conceivably yield cancellation of the Poisson-in-n aliases identified in the sampled-variance note. But no such cancellation is proved here. Even if the continuous bound N S² could be transferred without loss, the generic adjacent ray needs a further lambda^(2/3) (and weight separation) improvement beyond this scale. Thus this lemma removes a continuous offdiagonal obstruction but proves no sampled variance or endpoint bound.
