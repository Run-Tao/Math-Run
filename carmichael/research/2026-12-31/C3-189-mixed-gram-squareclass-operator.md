# Mixed smooth-root Gram matrix: signed stationary kernel and same-squareclass blocks

Research analytic note, December 31, 2026. Independent AI-assisted mathematical audit and root verification: PASS; external human peer review pending. This establishes a restricted uniform mixed large-sieve estimate on same-squareclass blocks of the Gram matrix. The cross-squareclass operator bound remains open. It also records an exact conditional all-moment transfer, not a proved endpoint family.

## 1. Mixed target replacing the weighted fourth moment

Let N,A have polynomial heights in X, 2≤A≤c N, H=A√N, and A growing in the hard region (balanced A=T³,N=T⁴,H=T⁵). Let
    S_0(ω)=Σ_{r∈Z} V(r/N)e(ω√r),
with V smooth compact support in a fixed positive dyadic interval. Let arbitrary coefficients c_n be supported n≈N (positive integers), and use a fixed nonnegative smooth majorant w(ω/H) compactly supported in a fixed positive interval. Define
    M_{n,n'}=∫ w(ω/H)|S_0(ω)|² e(ω(√n−√n')) dω.
With the usual conjugate convention this is a positive Hermitian Gram matrix (transposing gives the same norm). The desired full bound is
    ||M||_{op}≪_ε H N X^ε,
or equivalently a weighted large sieve for S_0 against arbitrary c_n. This would suffice for the C3-177 four-factor integral by pairing the divisor-weighted factor with one ordinary smooth factor via Cauchy–Schwarz, and controlling the other two by their proven ordinary fourth moments. In comparable scales this avoids needing a diagonal fourth moment of the divisor-weighted factor itself. The result below proves only its block-diagonal same-squareclass part.

## 2. B-process of the smooth factor alone

The ordinary smooth B-process in C3-177 applies since H/√N=A≫1 and H≪N^(3/2):
    S_0(ω)=e(−1/8)√(N/A) Σ_{m≈A} U(ω/H,m/A)e(ω²/(4m)) + E(ω),
where U is smoothly supported with fixed-order normalized seminorms controlled by those of V and E≪H^(-1/2)N^(-1/4) (negligible tails included). The leading sum has trivial size O(√(N A)); thus the difference between |S_0|² and the squared leading sum is O(1), uniformly in the high interval. This error has operator norm O(H) by ordinary large sieve for the distinct √n frequencies spaced ≫1/√N (or per entry O(H), sufficient for each same-squareclass block).

Write α=√n−√n', h=m'−m. Inserting the smooth expansion gives prefactor N/A times integrals of the phase
    α ω + β ω², β=1/(4m)−1/(4m')=h/(4 m m').
For h=0,n=n' the integral has size O(H), and the A values of m give diagonal O(HN). For h=0,n≠n', repeated integration by parts gives O_D(H(1+H|α|)^(-D)), with H|α|≫A|n−n'|, so these row sums after m-count and prefactor are O(HN X^ε) (indeed rapidly small off diagonal).

For h≠0 put ω_*=−α/(2β)=−2m m' α/h. The quadratic stationary phase formula with the normalized smooth compact amplitude gives
    integral = const_sign · (√(m m')/√|h|) B_0(ω_*/H,m/A,m'/A)
               e(−m m' α²/h)
               + O_D(H (N|h|)^(-3/2)).
Here B_0 consists of the original window/amplitudes at the stationary point, smooth zero-extended outside their compact support; the absolute constant and sign depend only on the quadratic stationary phase convention. The leading prefactor is ≍A/√|h|. The uniform error follows particularly transparently by rescaling ω/H, completing the square, and Fourier-transforming the smooth compact amplitude: the exact Fresnel transform multiplies by e(O(ξ²/(H²β))), whose difference from one is O(ξ²/|H²β|), giving O(H|H²β|^(-3/2)); |H²β|≈N|h|. This is uniform in the stationary-point location, so also covers no-saddle ranges without a boundary assumption.

A nonzero leading term requires ω_*/H in the fixed positive compact support. Consequently |h|≈A|α|/√N≈A|n−n'|/N, with appropriate sign, and in particular h≲A. For fixed n,n',h the leading normalized amplitude as a function of m/A has bounded smooth derivatives uniformly, because (m m'/A²) varies smoothly on a compact interval and |α| A²/(|h|H) is bounded in the occupied saddle range. Absorb √(m m')/A and the sign constant into this amplitude. For n=n',h≠0 the saddle is at zero, outside the positive support, so only the error remains.

Summing stationary errors per Gram entry over m,h with prefactor N/A gives O(H N^(-1/2)) since Σ_{h≠0}|h|^(-3/2)≪1. This is harmless even after summing N entries in a row. Thus for the genuine off-diagonal stationary part we have the exact signed kernel form
    M_{n,n'}^{stat}
       = N Σ_{h≠0} |h|^(-1/2)
           Σ_{m≈A} B_{n,n',h}(m/A)
              e(−c_{nn'} m²/h−c_{nn'} m),
    c_{nn'}=(√n−√n')²,
with uniformly smooth amplitudes, supported only in the stated saddle ranges. No absolute near-collision count has replaced the signed phase.

## 3. Same-squareclass block bound

If n≠n' share their positive squarefree kernel d, write n=d u²,n'=d v². Then c_{nn'}=d(u−v)² is a nonzero integer of polynomial height. The linear term −c_{nn'} m is integral and drops from the phase. The remaining quadratic sum modulo q=|h| obeys the elementary incomplete Gauss bound
    |Σ_{m≈A} B(m/A)e(−c m²/h)|
       ≪ X^ε (A/q+1) √(q gcd(c,q)).
Indeed the complete quadratic sum with any linear additive twist is bounded by √(2q gcd(c,q)), by squaring, shifting variables, and orthogonality (at most gcd(2c,q) surviving shifts). Completion of any interval of length≤q costs O(log(2q)); split an interval of length O(A) into such pieces and use smooth partial summation. This includes both signs of h and even moduli.

Because q≲A, multiplying by q^(-1/2) and summing gives
    Σ_{h} |h|^(-1/2) |quadratic sum|
       ≪_ε X^ε A Σ_{1≤q≲A} √gcd(c,q)/q
       ≪_ε X^ε A.
For the last bound use √gcd(c,q)≤Σ_{d|c,d|q}√d and harmonic sums over multiples of d, then divisor-many d|c and Σ d^(-1/2)≪X^ε. Hence for same-squareclass off-diagonal entries |M^{stat}_{n,n'}|≪X^ε N A.

For each fixed squarefree d, the number of n'≈N in that block is O(√(N/d))≤O(√N). The diagonal, errors, and absolute block row sum are therefore ≪X^ε[A N√N]=X^ε H N. Hermitian Schur's test proves the operator norm of every same-squareclass block is ≪H N X^ε. Summing their quadratic forms yields the rigorous restricted mixed inequality
    Σ_d ∫ w(ω/H)|S_0(ω)|²
                |Σ_{n~N:ker_sf(n)=d} c_n e(ω√n)|² dω
       ≪_ε H N X^ε Σ_n |c_n|².
No factor equal to the number of squareclasses is paid, since this is a block-diagonal estimate. It does not control the actual full sum over d inside the squared absolute value. Cross-squareclass entries have irrational c_{nn'}, and even optimal square-root cancellation in each separate m-sum followed by absolute Schur would generally lose a factor; matrix cancellation is genuinely needed.

## 4. Exact conditional all-moment operator transfer

This is a distinct abstract mechanism, not assumed in the block proof. Let B map coefficient vectors into L² of the high interval by
    Bc(ω)=√w(ω/H) Σ_n c_n e(ω√n).
Ordinary large sieve gives ||B||²≪H by frequency spacing. Let W be multiplication by |S_0|², so (up to the harmless transpose convention) M=B* W B. Normalize C=B/√(C_const H) into a contraction and extend it to an isometry by
    c↦(Cc,(I−C*C)^(1/2)c)
into L²⊕ℓ², taking W⊕0 as weight. For each p≥1, diagonalize the positive compressed matrix; scalar Jensen in the spectral measure of W applied to each normalized eigenvector gives
    tr((C* W C)^p) ≤ tr(C* W^p C)
       ≤ [O(N)/H] ∫ w(ω/H)|S_0(ω)|^(2p) dω.
Thus if the ordinary smooth-root high moments satisfy
    ∫ w |S_0|^(2p) ≪_{p,ε} H N^p X^ε
for every fixed p, then
    ||M||≤O(H) [tr((C* W C)^p)]^(1/p)
          ≪_{p,ε} H N·N^(1/p) X^ε.
Choosing p arbitrarily large (N polynomial-height in X) gives the desired H N X^ε mixed operator, hence a genuine conditional ε-limit mechanism for the harmonic transfer. More weakly one could prove tr(M^p)≪N(HN)^p X^ε directly, without the higher ordinary L^p majorant.

At present only p=2 ordinary fourth moment is established in the relevant scale. Unsigned reciprocal near-energy exceeds the diagonal for p≥3 at balance, so one cannot infer the hypothesized family from the existing result. Moreover diagonal ordinary moments for every fixed p are a strong target, approaching pointwise square-root cancellation by continuity/large-values arguments. The direct trace-of-compression target may be weaker. The all-moment implication is rigorous, but its premise, cross-squareclass operator cancellation, and the full harmonic endpoint remain open.