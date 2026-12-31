# A countermodel to transferring local modulated fourth moments to a global root moment

Independent mathematical AI audit and root verification: PASS; external human review pending.

This does not concern the actual restricted-divisor coefficients. It shows that even a strong local modulated fourth-moment bound, uniform in each fixed modulation without subtracting rational resonances, does not by itself imply the desired diagonal high-frequency weighted square-root fourth moment for arbitrary bounded coefficients.

Let N,A grow by fixed positive powers, put K0=N/A≫1, take L≈sqrt(K0) integer, H=A sqrt N, and choose an interior frequency ω0≈H. All estimates are uniform on fixed dyadic intervals of these scales. We consider n≈N, extending coefficients to a fixed larger positive normalized interval when a window crosses the endpoint.

Define f(n)=ω0 sqrt n, ε0=L^(-1/4), and coefficients
    c_n=(1+ε0 cos(2π f(n)))/2 ∈[0,1].
Their natural centering is 1/2. These coefficients obey an especially strong form of the local arithmetic input:
    sum_{x≈N} max_{1≤U≤L} |sum_{l=1}^U (c_{x-l}−1/2)e(θ l)|^4 ≪ N L²,
uniformly for every fixed real θ, with no harmonic subtraction.

Proof. Consider either sign in the summands e(±f(x−l)+θ l). On l≤L the derivative ∓f'(x−l)+θ varies by O(L/K0)=O(1/L), and f'(x) is monotone with |f''(x)|≈1/K0, traversing O(A) integer periods on x≈N.

Let ρ=dist(θ∓f'(x), Z). If ρ≤C/L, use the trivial prefix bound L. If ρ>C/L for a sufficiently large fixed C, the derivative stays in one integer gap at distance ≫ρ from its endpoints; the elementary first-derivative exponential-sum bound gives O(1/ρ) for every prefix. For t≥1/L, the set of integer x with ρ≤t has size O(N t+A)≪N t: in each of O(A) periods, monotonicity and the derivative size bound the interval length by O(K0 t), plus one possible endpoint. Hence the dyadic shells ρ≈2^j/L have count O(N 2^j/L) and fourth prefix bound O(L^4/2^(4j)). Summing gives O(N L³) before the ε0^4 factor. The two signs in the cosine are handled by the triangle inequality, and ε0^4=1/L proves the displayed local estimate. This argument permits any fixed real θ including all rational shifts and depends on no equidistribution or randomness.

Now consider the global weighted square-root sum
    S_c(ω)=sum_{n≈N} c_n e(ω sqrt n)
           =(1/2) S(ω)+(ε0/4) [S(ω+ω0)+S(ω−ω0)],
    S(v)=sum_{n≈N}e(v sqrt n).
For |ω−ω0|≤c'/sqrt N, with c' a sufficiently small fixed constant, the resonant term S(ω−ω0) has magnitude ≫N by alignment in one short arc. The ordinary second-derivative bound at v≈H (including v≈2ω0) gives
    |S(v)|≪ N/sqrt(K0)+sqrt(K0)=o(ε0 N).
Consequently |S_c(ω)|≫ε0 N uniformly throughout this window. It follows that
    int_{ω≈H}|S_c(ω)|⁴ dω ≫ ε0^4 N^(7/2)=N^(7/2)/L.
The desired diagonal bound H N²=A N^(5/2) is smaller by the power factor N/(A L)≈L. Thus even the local modulated fourth-moment inequality for *every* fixed modulation, with no subtraction and at the exact natural stationary-window size, cannot alone imply a diagonal global fourth moment for generic weights.

## Optional integer-valued version

The same obstruction exists with c_n replaced by coefficients in {0,1}, while allowing the harmless X^ε cost in the local estimate. This is a probabilistic existence proof of a countermodel, not an assumption on any arithmetic sequence.

Independently choose C_n∈{0,1} with E C_n=c_n. The rounding error ξ_n=C_n−c_n is centered and bounded. Standard Hoeffding bounds, separately for real and imaginary parts, imply that with positive probability every local sum Σ_{l≤U} ξ_{x-l} e(θ l), for integer x in the considered polynomial range, U≤L, and θ on a mesh of spacing ≤L^(-2), has magnitude O(sqrt(L log N)). There are polynomially many choices. The same bound extends uniformly to all real θ by periodicity and the derivative bound O(L²) in θ. Hence the contribution of the rounding errors to each fixed-modulation local maximal fourth moment is at most O(N L² log² N).

Apply the same concentration to Σ_{n≈N} ξ_n e(ω sqrt n) for ω in a mesh of spacing ≪N^(-3/2) on the interval |ω−ω0|≤c'/sqrt N. This mesh has O(N) points, and the derivative bound O(N^(3/2)) extends the O(sqrt(N log N)) bound to the entire interval. A union bound gives simultaneous local and global properties with positive probability. Since sqrt(N log N)=o(ε0 N), the global lower peak remains. Thus some actual 0/1 coefficient sequence has both local modulated moment bound ≪N L² log² N and global fourth moment lower bound ≫N^(7/2)/L.

This countermodel does not have the exact rational Fourier spectrum or divisor structure of a(n)=Σ_{k≈K}1_{k|n}. Those additional properties, rather than the established local window estimates in isolation, must be used to prove the weighted global moment.
