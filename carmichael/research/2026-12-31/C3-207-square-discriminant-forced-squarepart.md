# Forced squarepart for nearest-square rational matrix labels

Independently AI-audited refinement, December 31, 2026. This uses the nearest-square rational-matrix argument and the uniform anisotropic corrected quadratic transfer. It covers the square discriminant-product sector, gives an extra power saving over its earlier balanced bound, and is uniform in the actual narrow Fejér blocks on the stated rays. The generic nonsquare product remains unresolved.

## 1. Corrected anisotropic square-product chart

Use the equal-diagonal matrix B with d≈A/λ, x/d=−1+Θ(λ²), and y/d,z/d in the compact interior of (−1,1). These are the actual small-gradient one-vs-three labels, with the convention of the anisotropic corrected-return note (X,Y large, Z small). For λ bounded below the ordinary compact triangle chart suffices. Put
    d=p/q in lowest terms, q>0, q≤O(K), p≈q d;
    u=d−y, v=d−z, w=d−x.
All three differences are integers of size d, since the original offdiagonals differ from d by integral shifts. In particular
    a_0=u+v−w=U_2≈A=dλ>0,
where U_2 is the small positive Hadamard coordinate, and S_d=U_2+U_3+U_4≈d. The determinant shell after the harmonic correction on a Fejér block b is
    |4k det B−16 S_d|≪W k d²/(bN),
with k≈K a multiple of q. We use W≤X^η as in the corrected stationary argument; larger W tails are negligible. We use d here also as its dyadic scale, all comparison constants uniform on the support.

Set
    n=uv, U=u(2p−qu), V=v(2p−qv),
    M=p a_0−q n=q(d x−y z), ell=q det B∈Z.
Then U,V≈q d², M≈−q d², and from the principal-minor identity
    M²−UV=−p ell.
This choice uses the y,z minors, which stay of size d² even as the x minor approaches degeneracy. Suppose UV=r² with positive integer r. Put δ=M+r. The corrected determinant shell gives
    |δ|=|p ell|/(r−M)≪ q(d W/(bN)+1/K)=:L_q.
For δ=0 we are on the exact Cayley determinant sector and use the independent weighted O(X^ε A/λ) bound. For nonzero δ, the exact earlier factorization is
    p ell=δ(2r−δ),  p | δ(δ+2q uv),
using M≡−q uv (mod p). The latter integer is nonzero because |δ|≪q d². Indeed on the relevant blocks b≥1/J, N≈JK, W≤X^η, we have |δ|≪q d W/K+q/K=o(q d²); also |δ|=o(p A). The same bounds apply on ordinary b=1 blocks with N≈J0K at least on the top balanced-adjacent ranges under study. No cancellation of δ or extra coprimality assumptions are made.

## 2. Forced squarepart of uv

The second constraint, beyond the earlier divisor count, follows from r=δ−p a_0+q uv and r²=U V. On expanding and canceling the q² u² v² term, one gets the exact identity
    (δ−p a_0)² = uv(4p²−2p q w−2q δ).
Write n=uv=D σ² with D its positive squarefree kernel and σ=∏_l l^floor(v_l(n)/2). Since n divides (δ−p a_0)², the integer Dσ divides δ−p a_0. Thus
    t=(δ−p a_0)/(Dσ)∈Z,
    D t²=4p²−2p q w−2q δ,
    δ≡Dσ t (mod p).
Reducing the middle relation modulo p and substituting the last gives
    p | D t(t+2qσ).
Neither factor t nor t+2qσ vanishes. If t=0 then δ=p a_0, impossible since |δ|=o(pA). If t=−2qσ then δ=p a_0−2q uv=M−q uv, which is negative of size q d², contradicting the small δ condition. Also
    |t|≪(p A)/(Dσ)≈q λ σ,
using n≈d² and |δ|≪pA. Hence |t(t+2qσ)|≪q² λ σ² (λ≤1). From the earlier divisor constraint p|δ(δ+2q uv) we get gcd(p,uv)|δ², by reducing modulo that gcd. In particular gcd(p,D)≤δ². Since p/gcd(p,D) divides the nonzero integer t(t+2qσ), it follows that
    σ² ≫ d/(q λ δ²).
Thus a nonzero determinant in the square-product sector forces a large square divisor of the ordinary product uv, unless δ is itself large.

For fixed q and nonzero δ, the number of pairs u,v of size d satisfying this necessary squarepart condition is
    ≪_ε X^ε d² min(1, |δ| sqrt(q λ/d)).
To see this, each n=uv has divisor-many ordered representations; all n≲d². The number with an integer square divisor s² and s≥S is at most Σ_{s≥S}^{O(d)} O(d²/s²)≪d²/S for S≥1. Take S a constant multiple of sqrt(d/(qλ))/|δ|, and use the trivial d² bound if S<1. This estimate counts all u,v, not just coprime or individually squarefree pairs.

For fixed q,u,v,δ the earlier nonzero integer factorization p|δ(δ+2q uv) still gives divisor-many p possibilities. Then U,V,r are fixed, M=δ−r fixes w uniquely, and the scale, sign, parity and correction constraints may be imposed afterward. Each rational d and integral shifts have total original twist weight O(1/q) after summing over k≈K multiples of q, as in the preceding nearest-square note. The bound L_q was chosen uniformly for all such k; no extra summation over k is required.

## 3. Weighted endpoint bound and scales

Sum the preceding pair bound over nonzero signed integer δ with |δ|≲L_q. We may drop the min with 1; the sum of |δ| is O(L_q²) whenever the interval contains nonzero integers (and zero otherwise, so no +1 loss). Summing q≤O(K) with weight O(1/q), and divisor factors, gives
    M_square,nonzero(b,W)
      ≪_ε X^ε d^(3/2) sqrt(λ) Σ_{q≤O(K)} q^(−1/2) L_q²
      ≪_ε X^ε d^(3/2) sqrt(λ) K^(5/2) [d W/(bN)+1/K]²
      ≈ X^ε A^(3/2) λ^(−1) sqrt(K) [1+ K d W/(bN)]².
Here d denotes its dyadic scale A/λ in the right sides; q summation uses Σ q^(3/2)≪K^(5/2). This bound improves the earlier balanced square-product mass, and permits the actual correction term rather than only an unshifted determinant shell.

The corrected quadratic stationary argument gives harmonic contribution N/J times Σ_b b² Σ_W W^(−D0) M(b,W) for any chosen fixed large decay order D0. Using the displayed bound and summing dyadic b∈[1/J,1] and W≥1, the nonzero square-product sector costs at most
    X^ε (N/J) A^(3/2) λ^(−1) sqrt(K) [1+(K d/N)²].
The log number of b values is absorbed by X^ε; each term is bounded by a constant times b²+(K d W/N)² after the b² factor. Exact δ=0 contributes separately O(X^ε (N/J) A/λ). Remote W tails are already polynomially negligible by the stationary analysis. All statements remain valid if a fixed finite number of generic angular patches is used.

At the balanced hard scale A=T³,K=T,J=T³,N≈JK,λ≈1, the nonzero square-product label mass after b²,W summation is O(T^(5+ε)), compared with the needed T^6 level. On the small adjacent ray
    A=T^(3−ρ), K=T^(1+4ρ/3), J=T^(3+ρ/2), λ≈T^(−ρ), N≈JK,
we have Kd/N≈A/(λ J)=T^(−ρ/2)≤1. The ratio of the nonzero square-product upper bound to the sufficient harmonic target A³K/(Jλ²) is therefore
    ≪ X^ε J λ sqrt(K)/A^(3/2)
      = X^ε T^(−1+5ρ/3).
This is a strict power saving for the stated sufficiently small adjacent ρ. The chart assumptions and the linearization/stationary margins are the same as in the uniform anisotropic corrected-return note, not asserted on arbitrary boxes.

This is not a saving for all nearby rational matrices. The argument uses the perfect square product U V to make δ=M+sqrt(UV) an integer, which is essential both to the congruence and the forced-squarepart argument. The generic power-large nonsquare kernel of UV remains the open arithmetic sector.


Independent mathematical audit: FULL PASS of the exact forced-squarepart congruence, nonzero factors, weighted divisor and squarepart count, and stated top-ray endpoint summation. External human peer review pending. The generic nonsquare sector remains open.


## 4. Upper dyadic J0 ranges and the nonvanishing margins

The full high-frequency range need not have N≈JK. Write N≈J0 K with J0≤J. For the generic remaining upper dyads use, for example, N≥T^(19/5−η0) with a fixed small η0>0; the independently reviewed ordinary high-frequency root-moment partial transfer covers all classes below that boundary with strict margin after taking adjacent ρ sufficiently small relative to η0 (see Section 5 of the harmonic-high-frequency-root-fourth-moment note, C3-177). The angular stationary and freezing conditions of the corrected quadratic transfer remain power-safe uniformly on these upper dyads. Away from the top endpoint b=1; near the endpoint J0≈J as before. For nonzero δ, |δ|≪q(d W/(bN)+1/K) is o(pA) and o(qd²) uniformly here, since d≈A/λ, W≤X^η small, and either b=1 with N≥T^(19/5−η0), or b≥1/J with N≈JK. The compact one-vs-three triangle gives M=q(dx−yz)<−c qd², because the negative square-root branch for x has y,z bounded away from ±d. Thus t=−2qσ would give δ=pa_0−2q uv=M−q uv<−c' qd², impossible. This proves both factor nonvanishing margins also at λ bounded/comparable, without requiring asymptotically small λ.

Retain the complete factor 1+(Kd/N)²; it can exceed one on lower upper-frequency dyads. Dividing the harmonic contribution of Section 3 by the sufficient target A³K/(Jλ²) gives
    X^ε [ Nλ/(A^(3/2) sqrt(K)) + A^(1/2) K^(3/2)/(λ N) ].
The first term is largest at N≈JK and is bounded by T^(−1+5ρ/3) on the stated adjacent ray (ρ=0 balanced). Uniformly down to N≥T^(19/5−η0), the second is at most T^(−4/5+η0+5ρ/2). Both are strictly power-small for fixed η0 sufficiently small and then sufficiently small adjacent ρ. The exact-det ratio Nλ/(A²K) is at most Jλ/A², likewise power-small. The logarithmic sum over all upper N dyads is absorbable. Hence this square-product sector bound plus the preexisting all-class lower-N estimate is uniform over the full balanced and small adjacent frequency range where this harmonic transfer is applied, rather than only N≈JK. It still does not control generic nonsquare products in the upper range.


Independent audit of Section 4: FULL PASS, including all upper dyad scale ratios and use of C3-177 for the low dyads.