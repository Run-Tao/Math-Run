
# Exact prime high-digit signed-kernel second norm; artificial norm-only limitation

January 2, 2027. Structural consequence of the reviewed total-sum high-lift formula and natural complete prime fourth moment. No physical signed estimate.

Take p prime, intervals a,b contained in (0,p), separated real weights W_A,W_B in [0,1] of bounded variation (constant-size variation), Fourier transform \hat W_A(u)=p^-2 Σ_a W_A(a)e_{p²}(-u a), similarly B. Retain Q=1+t+t² ≠0. The exact signed kernel is
 K_t(G)=Σ_{v mod p², v Q²+G Q'≡0 (p)} \hat W_A(G/Q-v t)\hat W_B(v),
G unit mod p². Use any fixed lift of t.

## Exact second norm using high-digit invertibility

Fix t and G_0∈F_p*, write G=G_0+p g. The stationary condition fixes exactly one v_0 mod p, hence v=v_0+p v_1, v_1∈F_p. Write u=G/Q−vt=u_0+p u_1 with fixed low residue u_0. For a fixed constant c in F_p,
 u_1≡Q^-1 g−t v_1+c (mod p).
In the complete g Fourier transform, set g=Q(u_1+t v_1−c). Thus
 Σ_g K_t(G_0+p g)e_p(g z)
 =e_p(−Qc z)
  Σ_{u_1} \hat W_A(u_0+p u_1)e_p(Qz u_1)
  Σ_{v_1} \hat W_B(v_0+p v_1)e_p(Qt z v_1).
Each lift sum exactly equals p^-1 times its actual weight at the unique a≡Qz or b≡Qt z modulo p in (0,p), with a fixed unit phase. In particular its magnitude is respectively p^-1 |W_A(a)|, p^-1 |W_B(b)| (zero when outside support). Parseval gives
 Σ_g |K_t(G_0+p g)|²=p^-5 Σ_{a,b: b≡ta (p)} W_A(a)² W_B(b)².
This is independent of G_0. Sum over G_0 and t:
 Σ_{t:Q≠0} Σ_{G unit}|K_t(G)|²
 = (p−1)p^-5 Σ_{a,b:Q(b/a)≠0} W_A(a)²W_B(b)²
 ≪ AB/p⁴.
For nondegenerate interval plateau weights the last size is comparable, as Q(b/a)=0 omits at most two b per a. Every formula concerns the separated positive prime-modulus enlargement; an arbitrary joint a,b weight is not implicitly separable.

The same inversion and triangle give
 |K_t(G)|≤p^-3 Σ_{a,b: b≡ta} W_A(a)W_B(b) ≤O(A/p³)
(with B instead if smaller).
The global ℓ¹ bound is O(log²p) (O(1) for smooth dyadic weights): change back to (u,v), every frequency pair has at most two admissible t from the quadratic stationary equation unless u=v=0 mod p, which is excluded by G unit. Sum the absolute finite Fourier coefficient product.

## Consequences and exact limit

With the reviewed complete second F sum ≪X^ε p³ HK, Cauchy improves the earlier loose kernel-norm transfer to
 |H_p|=|p Σ_{t,G}K_t(G) F_t(G)| ≪X^ε p^(1/2)√(ABHK).
At cap X=Z^99 and p~C=Z17,H=Z16,K=Z5,A=Z13,B=Z15, this is Z33 per prime, still much larger than the permitted prime-averaged Z16 per prime.

Using interpolation ‖K‖_{4/3}≤‖K‖_1^(1/2)‖K‖_2^(1/2) and the newly reviewed natural average
 Σ_{p~C}Σ_{t,G}|F_t(G)|⁴ ≪X^ε C⁴ H²K²,
one gets only
 Σ_{p~C}|H_p| ≪X^ε C^(7/4)(AB)^(1/4)(HK)^(1/2)
 =X^ε Z^(189/4),
versus target Z33. This is a verified norm consequence, not an estimate at endpoint.

There is a simple artificial obstruction to deducing the needed signed kernel correlation from these natural carrier moments alone. Choose genuinely separated nondegenerate positive interval weights, so K's exact second norm is ≍AB/p⁴ and its sup norm ≤A/p³. Then ‖K‖_1≥‖K‖²_2/‖K‖∞ ≫ B/p. Define the artificial array on all admissible t,G by
 F̃_t(G)=√(HK) conj(K_t(G))/|K_t(G)|
where K≠0, and choose any unit phase at zeros. Since there are ≍p³ index pairs, this array has natural complete second and fourth scales ≍p³HK and ≍p³H²K² (and the corresponding prime-averaged scales). Nevertheless
 p Σ_{t,G} K_t(G)F̃_t(G)=p√(HK)‖K‖_1 ≫ B√(HK)=Z^(51/2)
per prime. Averaging over primes gives ≫Z^(85/2)/log Z, well above Z33. This artificial array does not satisfy the actual h,k carrier structure; it is only a countermodel to any argument using these global norm upper bounds plus the exact genuine kernel, without its arithmetic correlation with F. No physical lower bound or endpoint failure is claimed. Independent internal review passed exact norm and artificial phase-alignment diagnostic. The actual h,k constraint is deliberately absent from artificial array; no endpoint claim.
