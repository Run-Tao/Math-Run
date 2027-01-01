# C3-316: High-dual large gcd of paired products

January 1, 2027. A restricted positive completed-a sector for the nearest-integer four-radical chart. Unlike the four-product small-squarefree-kernel argument, no squarefreeness condition on the common gcd is imposed. This is not a generic signed bound.

## 1. Notation and near relation

Use the adjacent high dyad scales
    A=T^(3−δ), B=T³, M=AK, K=T^(1+4δ/3), ρ=A/B≤1,
    L=Bρ^(−1/3), 0≤δ≤.1, B≲R≲L, N=RK, P=Nρ².
On stationary support n=rk≈N, u,v≈P, and β=(√n−√u−√v)^2 with √n−√u−√v≈√N>0. Choose uniquely w nearest to β, taking the smaller integer in a tie. Then w≈N. As in the independently reviewed four-radical chart, for 0<η≤1/2 a near window ||β||≤η gives
    |√n−√w−√u−√v|≲η/√N,
    |z−2√(nw)−2√(uv)|≲ηρ, z=n+w−u−v≈N.
The second follows by squaring two roots sums of comparable size √P.

Set G=gcd(nw,uv), and restrict a dyad G≈D. Write
    nw=G x, uv=G y
for positive integers x≈N²/D, y≈P²/D. Coprimality of x,y may be dropped. On a nonempty dyad x,y≥1, so their additive interval-count constants are absorbed. Set θ=4(√x+√y)^2≈N²/D. The near relation implies
    |z−√(θG)|≲ηρ,
    |z²−θG|≲ηρ N,
    |G−z²/θ|≲ηρ D/N=η′.                          (1)
For fixed x,y,G the two products prescribe divisor-many choices of the four positive integer labels. We may therefore count all integers z≈N and G≈D satisfying (1), even if some have no compatible sum expression z.

## 2. Quadratic Fejér bound in the z coordinate

Fix x,y, hence θ. If η′ is at least a sufficiently small fixed positive constant, each z has O(1+η′)=O(η′) possible G, and the number of (G,z) is O(Nη′)=O(ηρD).

Otherwise each z has O(1) possible G and a necessary condition is ||z²/θ||≲η′. Choose a positive Fejér majorant with frequency length J≈1/η′ (small fixed constant chosen so its main lobe contains the window). For every positive j, the usual second derivative estimate for the quadratic phase on the z interval gives
    |Σ_{z≈N} e(j z²/θ)| ≪ √(jD)+N/√(jD),
since the second derivative has magnitude ≍jD/N². The estimate remains true if it exceeds the trivial bound, and is uniform in the real coefficient θ, including rational values. The Fejér zero term is O(Nη′). Summing the two nonzero-frequency estimates with normalized coefficient O(1/J) yields
    # (G,z) ≪ Nη′ + √(D/η′) + N√(η′/D)
             = O(ηρD+√(N/(ηρ))+√(ηρN)).           (2)
This includes the previous large-window case, so it is valid uniformly for 0<η≤1/2. This is the same elementary quadratic Fejér argument as the reviewed small-four-product-kernel theorem, now with the common gcd of the complete products.

There are O(N²P²/D²) possible x,y in the dyad. Using divisor-many completions for each x,y,G, (2) bounds the near count by
    C_D(η) ≪_ε X^ε (N²P²/D²)
                    (ηρD+√(N/(ηρ))+√(ηρN)).       (3)
No squarefreeness or independence of squareclasses is used. The nearest-integer mask depends only on n,u,v,w, not on a.

## 3. Weighted completed-a implication

The already reviewed completed-a majorant for a fixed tuple is
    (B/P) Q min(A,||β||⁻¹), Q=1+R/B≲ρ^(-1/3),
with Fejér coefficient O(1/L) and true finite-D correction included. The actual multiplicity n=rk is divisor-many only after this positive bound. Let W_D sum min(A,||β||⁻¹) over the dyad. Dyadically sum η⁻¹ C_D(η) for η from ≍1/A to 1/2; exact integers belong to the first bin. Absorb logarithmic losses into X^ε. From (3),
    W_D/(ANP) ≪_ε X^ε [ρ NP/(AD)
       + √(A/ρ) N^(3/2)P/D²
       + √(ρ/A) N^(3/2)P/D²].                    (4)
The third term is no larger than the second in the adjacent boxes.

It follows that W_D≪X^ε ANPρ^(2/3) whenever
    D ≳ NP ρ^(1/3)/A,
    D ≳ A^(1/4) N^(3/4) P^(1/2) ρ^(-7/12).       (5)
Indeed (5) gives respectively the target ratio for the first and second terms of (4). Multiplying W_D by Q(B/P)/L gives at most X^ε MBρ^(1/3), since N=RK and R≲L. All larger dyads cost only a logarithm. At balance N≈P≈B K, A≈B, the thresholds are of order T^5 and T^(23/4) respectively, with X=T^21; the second dominates. The simple unweighted count of x,y,G without the quadratic near condition would cost N²P²/D and require D≳NP=T^8, so this threshold is a genuine improvement in the restricted sector. It can occur when all four individual squareclasses are independent. This proof does not presume that the common gcd G is the overlap of their squarefree kernels.

The complementary sector where G is smaller has not been bounded at the required signed scale. The new deletion uses a positive majorant only on this fixed mask; intersections with earlier signed sectors are therefore harmless. It is not an unconditional global C3 bound.

Independent mathematical cross-check: independent arithmetic and coordinating review verified the near relation, quadratic Fejér count, divisor completion, and endpoint normalization. No global gain is claimed.