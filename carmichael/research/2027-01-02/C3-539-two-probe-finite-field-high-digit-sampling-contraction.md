# A finite-field high-digit sampling contraction for the positive sum-probe mass
Independently cross-checked by mathematical AI review. This extends the actually proved two-physical-probe individual projection in /agent_notes/c3/2027-01-02-two-physical-probe-individual-signed-axes.md. It is a uniform finite-field L² bound in the selected prime first-label β=p branch, not a generic signed endpoint. The novelty is an exceptional-residue lattice bound coupled to the Fourier matrix of the high-digit support Gram.

## 1. Grid-only sum-filter and input array
For prime p~A, physical b~B,c~C, write U=B/p,V=C/p,N=B/K, with B,C>p, U,V≫1, N≪p and U≪p, V≪p in the benchmark neighborhood. The exact sum-probe residue is
 L(b,c)=bbar+cbar−p(bbar²+cbar²+bbar cbar) mod p²,
from the true CRT (see linked note). The tiny real correction is absorbed into a widened fixed smooth nonnegative grid-only majorant v of width 1/N. It is valid to extend this positive sum to all b,c units modulo p, even when (b,c)>1, because the grid formula is now defined for all such labels and agrees with the enlarged genuine support. Do not claim the original physical phase formula for noncoprime b,c. Define
 F(c)=Σ_{b~B,(b,p)=1} w(b/B) periodized v(N L(b,c)/p²), w≥0.
Smooth physical cutoffs are fixed. The genuine weighted S-filter mass is ≤F(c). We seek a bound for Σ_{c~C,(c,p)=1} F(c)^2, with c cutoff allowed. Zero mode has squared norm O(C(B/N)^2).

For nonzero n, coefficient a_n=N^-1 v_hat(n/N). Truncate |n|≤N X^η<p/2 (η sufficiently small in the benchmark), with negligible absolute error by Schwartz decay; lower shells are included. Split b=b0+p i and c=c0+p j with 1≤b0,c0<p. Let x=b0bar,y=c0bar mod p. Inverse expansion modulo p² yields high b digit sum
 H_{n,x}=Σ_i w((b0+p i)/B)e_p(−n i x²),
bounded for any M by O_M(U(1+U||n x²/p||)^{−M}) by Poisson. The low b phases e_{p²}(n b0bar) e_p(−n x²) have modulus one; likewise for c. Put u=n x (a bijection of unit x for n≠0 mod p), so nx²=u²/n mod p. The nonzero n sum is the following array transform, up to these diagonal own phases:
 S(y,j)=Σ_{n,u} A(n,u) D(n,y)e_p(−u y−n j y²),              (1)
where D(n,y) has modulus one and depends only on n,y; A(n,u) incorporates a_n,H_{n,x} and own b phases. All j occurring for c~C can be covered by a common interval of length O(V), since c0∈[1,p); enlarge the sum of squared outputs to this common interval. Assume V<p.
Split the high b-digit frequency into shells ||u²/(n p)||≲2^s/U, with smooth overlap or disjoint exact subarrays; for the outermost shell where 2^s/U≳1 use a constant cutoff. On each shell choose a nonnegative smooth periodic bump W_s(u²/n) (on the finite p-grid) ≥1 on the array support, of width δ_s=min(1,O(2^s/U)). Its finite Fourier ℓ¹ norm is O(1) uniformly, by periodic Poisson, and its zero coefficient O(δ_s). Then define A_s'=A_s/√W_s on support, zero elsewhere, so A_s=√W_s A_s', and
 ||A_s'||²≪_ε X^ε (B/N)2^{-M s}.                           (2)
Indeed for every nonzero n, the square-root equation in unit x has at most two solutions per value, giving O(1+p 2^s/U) x in the shell. Multiply the high digit amplitude² and n coefficient², sum n (with Schwartz and X^η margin). U≤p ensures U²≲pU=B. All normalized Fourier tails and shell factors absorbed by choosing M large. This argument uses prime p, or separately an all-unit composite generalization not claimed here.

## 2. Short-rotation exceptional set
For a unit y, let R_y be the maximal number of retained n (|n|≤N'=N X^η) whose residues n y² mod p lie in a centered or translated interval of length O(p/V). Define a threshold R0≫1+N'/V. Then
 # {y : R_y>R0} ≪ p N'/(V R0²).                            (3)
Proof: the lattice Λ_y={(h,v)∈Z²: v≡h y² mod p} has covolume p. Such a residue cluster lies in a translated rectangle of side lengths O(N'), O(p/V), after lifting integer v. The standard successive minima lattice count in the associated centered rectangle is O((1+λ1^-1)(1+λ2^-1)), with λ1λ2≍p/(N' p/V)=V/N'. If the occupancy exceeds a sufficiently large multiple of 1+N'/V, then λ1≪1/R_y, because the product term is O(N'/V) and λ1≤λ2. Hence there is a nonzero lattice vector satisfying
 |h|≪N'/R0, |v|≪p/(V R0).
In the present regime these bounds are less than p, so neither h nor v is zero: h=0 forces v multiple p; v=0 forces p|h since y unit. For each pair (h,v), the prime congruence y²≡v/h mod p has at most two roots. Counting nonzero h,v in the two intervals, with no artificial +1 if either is shorter than 1, proves (3). Constants in R0 and widths are harmless, and p^ε may absorb fixed enlargement.

Let T_y map sequences indexed by j (the common interval length O(V)) to n via the kernel conj(D(n,y))e_p(n j y²). The unit D has no effect on norms. For every y, ||T_y||²≪p by embedding into the complete p-DFT (j,n ranges <p and n distinct). For good y with R_y≤R0,
 ||T_y||²≪ V R0.                                          (4)
For a direct proof use the adjoint acting from n to j and a smooth nonnegative majorant on the j interval. Its square Gram is bounded by C_M V(1+V||(n−n')y²/p||)^−M (finite period Poisson). Consecutive arcs of width p/V contain at most O(R0) n', hence every absolute Schur row ≤O(V R0). No generic large-sieve hypothesis is needed.

## 3. Support-weighted Gram and Fourier-mixing contraction
Let the operator in (1) be E and multiply its input by √W_s(u²/n). Its squared operator norm is the norm of the output Gram
 G_s((y,j),(y',j')) = Σ_n D(n,y)conj(D(n,y')) e_p(−n(j y²−j' y'²))
       Σ_u W_s(u²/n) e_p(−u(y−y')).
The inner u sum may include all u mod p (the actual input has u unit and support; extending with zeros only enlarges norm). Expand W_s into its exact finite Fourier series Σ_k a_{s,k} e_p(k·). The k=0 matrix is diagonal in y; by ||T_y||²≤p its contribution has operator norm ≤O(δ_s p²).

For each k≠0 use the ordinary exact quadratic Gauss identity
 Σ_{u mod p} e_p(k u²/n−u(y−y'))
 = √p ε_p χ(k/n) e_p(−n(y−y')²/(4k)).
p is odd and n,k units. The matrix M_{n,k} in (y,y') with these entries is √p times a unit-twisted Fourier matrix after expanding the quadratic difference; hence norm ≤p, and its restriction to any common exceptional set E of y on rows and columns has norm ≤√p #E by Frobenius. The Gauss character and own phase multipliers are diagonal unit factors and preserve these bounds. Write T=⊕_y T_y, regroup (n,y), and view the k-th Gram contribution as T* (⊕_n M_{n,k})T. Split both sides into good and bad y. The four block bounds using (4) and (3) are
 good-good:  p V R0,
 good-bad and bad-good:  p√(p V R0),
 bad-bad:  p^(3/2) #E ≪ p^(5/2) N'/(V R0²).
Consequently, since finite Fourier coefficient ℓ¹ is bounded, for R0≤p/V,
 ||G_s|| ≪ δ_s p² + p√(p V R0)+p^(5/2) N'/(V R0²).       (5)
This is an actual nontrivial contraction of the complete p² operator on the selected supports; not an invocation of cancellation for arbitrary Gram entries. The exceptional y set is the same for every n and supports all blocks exactly.

Using (2), (5), and Minkowski over the dyadic u²/n shells, the factor δ_s in the first term effectively costs 1/U after summing rapidly decaying shell weights; for example sqrt(δ_s)≤C 2^{s/2}/sqrt U, then use M≫1. Thus
 Σ_{c~C} F(c)^2
 ≪_ε X^ε [ C(B/N)^2 +(B/N) {p²/U+p√(p V R0)+p^(5/2) N/(V R0²)} ],        (6)
with the small X^η power losses absorbed by ε. All constants are for fixed smooth profiles; no arbitrary b,c-dependent first support.

## 4. Benchmark and explicit scope
At X=Z^99 benchmark, p=Z13,U=Z2,V=Z4,N=Z10. Choose R0=Z^(34/5), which exceeds N/V=Z6 and is below p/V=Z9. The exceptional count ≤Z^(27/5)=Z5.4. The two nonzero Gauss terms in (5) balance at Z^(249/10)=Z24.9 (vs unrestricted p²=Z26); p²/U=Z24. The zero-mode term in (6) is Z27, remaining term Z^(299/10)=Z29.9. This improves the trivial square bound from the sum-filter mass multiplied by crude maximal inverse-bin occupancy, and the full complete-n,c-high-digit L² norm bound.
For the weighted second-axis Cauchy in the linked note, this gives a genuine but insufficient uniform upper bound for every near-collision contribution since Σ_c F(c)^2 bounds the total weighted pairs. Even without exploiting any inverse-bin restriction, Cauchy in c,n gives an individual estimate at benchmark Z^[13+(17+29.9)/2]=Z36.45 for selected prime β, versus required Z33. Zero second mode remains negligible. This finite-field sampling mechanism therefore does not close the generic offdiagonal. Its interest is exploiting actual high-digit quadratic support plus Fourier matrix mixing with an arithmetically small exceptional set, and it may transfer to additional structured kernels; no such transfer asserted here.


## 5. Multilevel Fourier mixing plus exact divisor hyperbola for exceptional rows
A stronger actual estimate follows by retaining the whole density stratification instead of a single good/bad split, and using the physical sum-grid inverse chart for the very bad residues. Work at the benchmark exponents (uniform constant-factor dyads, absorb X^ε and N'=N X^η margins, prime p as above).

### 5.1 Density tiers
Set the good cutoff R_y≤Z^(36/5), with X^η slack. All R_y≲1+N'/V comprise a separate baseline tier with size at most p=Z13 and T_y squared norm at most X^ε Z10. Actual higher tiers R_y≍Z^ℓ, 6≤ℓ≤36/5, satisfy the strict largeness precondition of (3), with size O(X^ε Z^(19−2ℓ)) and T_y squared norms O(X^ε Z^(4+ℓ)). The baseline is NOT subject to (3). There are O(log X) tiers. For any two higher tiers ℓ,ℓ', the restricted M_{n,k} block norm is at most min(p,√p√(#tier #tier')) by the complete Fourier matrix and Frobenius. Hence the corresponding k≠0 support Gram block has norm at most X^ε times Z to the exponent
 4+(ℓ+ℓ')/2+min(13,25.5−ℓ−ℓ').                           (7)
Its maximum occurs at ℓ+ℓ'=12.5 and equals 93/4=23.25 (piecewise linear increasing then decreasing). The baseline-baseline block instead uses full p and has exponent 13+10=23. A baseline/higher cross block uses full p and has exponent 13+(10+4+ℓ)/2=20+ℓ/2≤118/5=23.6. Sum the O(log² X) block bounds; finite Fourier ℓ¹ of W_s remains O(1). The resulting higher-or-baseline nonzero-k exponent is ≤118/5. The k=0 norm on good rows is now ≤δ_s p·O(V Z^(36/5)), whose shell-weighted exponent after δ_s cost 1/U is 111/5=22.2. Thus the good-row nonzero-n sum has squared norm ≤X^ε (B/N) Z^(118/5)=X^ε Z^(143/5). Zero n contributes Z27. All phases D(n,y) are diagonal and preserve the tier support; this is an operator bound with actual masks, not an estimated average of singular values. This corrected baseline treatment supersedes the earlier erroneous application of (3) to the typical density tier.

### 5.2 Actual divisor control of very bad rows
The exact linear fractional sum-grid identity (7) of the linked note gives at fixed p,c:
  (b+p)(L−L_c)≡C0 mod p²,
  L_c=overline(c+p) mod p², C0≡1−p cbar mod p² a unit.
Every summand of F(c) has a unique L in |L|≲p²/N. Write X_b=b+p~B, r=L−L_c in its translated fixed interval centered r0, C0 chosen fixed representative, and
  X_b r=C0+p² k, k integer.
With λ=r0/p², |k−λ X_b|≲B/N+1. Dirichlet gives 1≤v≲√N and integer t with |v λ−t|≲1/√N. Then
  s=v k−t X_b has |s|≲√N (B/N+1)+B/√N≪B/√N,
using B/N=K≥1. The exact identity
 X_b (v r−p² t)=v C0+p² s
recovers X_b by positive integer divisors for each s. The right side is nonzero because p² cannot divide v C0 (C0 unit and 0<v<p²). All heights polynomial. Thus uniformly at fixed p,c,
   F(c) ≪_ε X^ε(1+B/√N).                                  (8)
No divisibility of v by p is assumed, no arbitrary q-only enlargement beyond the grid projection, and all actual r-wraps are removed by choosing the one interval L from the centered support. This positive occupancy bound is useful for exceptional rows where operator norms saturate.

By (3) the set of very bad y, R_y>Z^(36/5), has size O(X^ε Z^(23/5)); there are O(V)=O(Z4) c for each residue y. Their actual squared mass by (8) is at most X^ε Z^[23/5+4+2(15−5)]=X^ε Z^(143/5). Combining good and bad proves the improved genuine bound
   Σ_{c~C} F(c)^2 ≪_ε X^ε Z^(143/5) (exponent 28.6).       (9)
The weighted inverse-bin pair sum is bounded above by (9) even without imposing inverse closeness. Accordingly the individual two-probe Cauchy upper bound on the selected prime-β branch is Z^[13+(17+143/5)/2]=Z^(179/5)=Z35.8. This is an improvement on (6) but still does not meet Z33. Generic inverse-bin incidence requires an additional mechanism; neither the tier matrix nor the divisor hyperbola permits assuming independence of the two short windows.
Internal independent mathematical AI review passed the stated scope; no full signed transfer or external peer review is claimed.
