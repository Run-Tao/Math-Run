# Prime total-sum high-digit carrier: complete second moment, persistent fourth moment and centered off-diagonal

2 Jan 2027. Continuation of `2027-01-02-total-sum-square-modulus-low-order-and-prime-completion.md` §4. All results below concern a COMPLETE moment of an exact prime-S high-digit carrier, not the physical count or the weighted signed outer mean.

Let p>3 be prime, t∈F_p with Q=1+t+t²≠0 and choose any integer lift t0 (Q(t0) unit modulo p²). Let h∈I_H,k∈I_K be positive dyadic interval labels, both strictly inside (0,p), with bounded nonnegative weights W(h,k)=W_H(h)W_K(k)≤1. Assume additionally 2 max k<p, H≫K² and O(H K³)<p² where used; these hold with ample strict margin at cap p~Z^17,H~Z^16,K~Z^5. Define frequency
 L_t(h,k)=h/k+p[t²/Q²+k/(h²Q³)] mod p²,
 with the bracket read mod p, other fraction mod p². It is lift-independent because Q,t in bracket are mod p. Define F_t(G)=Σ_{h,k} W(h,k)e_{p²}(G L_t(h,k)). Write T_p=#t with Q≠0, equal p or p−2 for p>3.

The prior stationary formula can be reorganized as
 H_p = p Σ_{t:Q≠0,G unit mod p²} K_t(G) F_t(G),
 K_t(G)=Σ_{v mod p²: v Q²+G Q′≡0 mod p} Ẇ_A(G/Q−v t) Ẇ_B(v).
Indeed G=(u+vt)Q and M=−G mod p; the gradient condition is v Q²+G Q′≡0. This is only a change of summation variables, preserving Fourier signs. No positivity of K is assumed.

## 1. Exact near-diagonal complete second moment over all t

Collision L_t(h1,k1)=L_t(h2,k2) mod p² first implies h1/k1=h2/k2=:r mod p (units), so j=(h1 k2−h2 k1)/p is an integer, with |j|<p because all h,k∈(0,p). Dividing the next digit by p and using k_i/h_i²=1/(k_i r²) yields
 j+(k2−k1)/(r² Q(t)^3)≡0 mod p.
If k1=k2, the low relation forces h1=h2. If j=0, the next relation forces k1=k2, so again diagonal. Otherwise j and k2−k1 are nonzero mod p, and collision forces
 Q(t)^3=−(k2−k1)/(j r²) mod p.
This has at most 6 roots t because nonzero degree-six polynomial mod p. For fixed k1,k2,h1, the low relation fixes h2 mod p, at most one integer in its interval. Thus the number of low-colliding ordered pairs is O(HK²), and the total number of full collisions summed over t satisfies
 Σ_t col_t ≤ T_p·O(HK)+6 O(HK²).
The same upper bound holds for weighted collisions. Exact Parseval gives
 Σ_t Σ_{G mod p²}|F_t(G)|² = p² Σ_t weighted_col_t
 ≪ p³ HK+p² HK².
Since K<p the second term is lower order. Restricting G to units preserves the bound. This is a genuine uniform square norm, not an assumption of random carry.

It does not imply an aggregate estimate on H_p: applying Cauchy to K_t(G) loses heavily. For example each (u,v) stationary permits ≤2 t; Cauchy over at most p v-lifts gives Σ_{t,G}|K_t(G)|²≪p·(A/p²)(B/p²)=AB/p³ by Fourier Parseval. Then the second moment bound and prefactor p yield ≪p sqrt(AB HK), much larger than cap target per p. No signed covariance improvement is claimed.

## 2. Primitive-frequency fourth moment: exact persistent/off decomposition

Expand |F_t(G)|^4 with ε=(+,+,−,−) and product of four weights w. Put
 D=k1 k2 k3 k4 (unit mod p), N=D Σ_i ε_i h_i/k_i ∈ Z.
By O(H K³)<p², |N|<p². The first digit of collision is p|N, otherwise the primitive G sum vanishes. On p|N write j=N/p, |j|<p, and C_0=Σ_i ε_i k_i/h_i² mod p. Then
 Σ_i ε_i L_t(h_i,k_i)≡p(j/D+C_0/Q(t)^3) mod p²,
 since the t²/Q² terms cancel. Define persistent quadruples by j=0 and C_0=0 mod p. Since |j|<p, this is exact rational equality Σ ε h_i/k_i=0 plus inverse-square relation. If exactly one of j,C_0 vanishes mod p there is no admissible t collision. Otherwise t must obey Q(t)^3=z with z=−C_0 D/j∈F_p*; define r_p(z)=#{t∈F_p:Q(t)^3=z}. For the exactly-one-zero cases set r=0.

The primitive G sum is the Ramanujan identity
 Σ_{G unit mod p²} e_{p²}(G Δ)=p²·1_{p²|Δ}−p·1_{p|Δ}.
Consequently
 Σ_t Σ_{G unit}|F_t(G)|^4
 = T_p(p²−p) E_pers
   +p² Σ_{off, p|N} w [r−T_p/p],
 where E_pers is the weighted persistent count and off excludes persistent. This is an exact signed decomposition, including the negative off cases where r=0. Each r≤6, but no independence of it from low relation or carry is assumed.

## 3. Persistent count ≪_ε p^ε H²K²

For fixed k1,k2,k3,k4 let ℓ=lcm(k_i), d_i=ℓ/k_i, e=gcd(d3,d4)=ℓ/lcm(k3,k4). Then e≤k1k2≪K², and gcd(e,d1,d2)=gcd(d1,d2,d3,d4)=1 (definition of lcm). The exact rational equality implies e | d1 h1+d2 h2. The map (h1,h2) mod e to this expression is surjective, so there are exactly e solutions in e² residue pairs. Since H≫e, the two intervals can be covered by O((H/e)²) blocks of size e², and there are O(H²/e) choices.

For each such h1,h2, put s=r1+r2 mod p, r_i=h_i/k_i; under the rational equality r4=s−r3. The inverse-square condition is
 A0=1/(k3 x²)+1/[k4(s−x)^2], x=r3, A0=1/(k1 r1²)+1/(k2 r2²).
All denominators are units for actual quadruples. If s≠0 multiply by x²(s−x)^2: a polynomial of degree≤4 with nonzero constant −s²/k3, hence at most 4 roots. If s=0, RHS=(1/k3+1/k4)/x², with coefficient nonzero because k3+k4<p (assumption and positivity). Again at most 2 roots, or none. Since 0<h3<p, each x determines at most one h3 in range, and exact equality then determines h4 uniquely over Q. Thus persistent count for fixed k tuple is O(H²/e).

To sum 1/e put L12=lcm(k1,k2),L34=lcm(k3,k4). Then 1/e=gcd(L12,L34)/L12. Since gcd(L12,lcm(k3,k4))≤gcd(L12,k3)gcd(L12,k4), and Σ_{k~K}gcd(L,k)≤Σ_{k≪K}Σ_{d|L,d|k}φ(d)≪K τ(L), it follows that
 Σ_{k3,k4} 1/e ≪ K² τ(L12)^2/L12.
Finally Σ_{k1,k2~K}1/lcm(k1,k2) ≪ K^-2 Σ gcd(k1,k2) ≪ log(2K), by the same gcd-divisor identity. Therefore E_pers≪_ε p^ε H²K². It follows that the persistent contribution is O_ε(p^(3+ε) H²K²), at the natural complete fourth moment scale.

## 4. Exact remaining off-diagonal and cubic obstruction

The low relation p|N alone fixes one h (e.g. h4) modulo p once all k's and the other three h's are fixed, so there are O(H³ K⁴) low quadruples. Taking absolute values and r≤6 bounds the off term by O(p² H³ K⁴), whereas the target natural fourth scale is p³ H²K². Ratio H K²/p=Z^9 at cap. Thus the persistent theorem does NOT prove the full natural fourth moment.

For z∈F_p* and multiplicative χ, exact transform
 Σ_{z≠0} r_p(z) χ(z)=Σ_{t:Q≠0} χ^3(Q(t)).
Hence for nontrivial χ with χ³ nontrivial the standard Weil multiplicative character bound for the squarefree quadratic Q (discriminant −3 mod p) gives O(√p). But for nontrivial cubic χ when p≡1 mod3, χ³=1 and the transform is exactly T_p, not √p. Centering r_p by T_p/p does not change its nontrivial multiplicative Fourier coefficients. The exact off term therefore requires signed average in the variable z=−C_0 D/j, including separate control of these cubic modes on primes p≡1 mod3 and the cases j C_0=0. There is no justification for independent distribution of z.

A possible arithmetic handle (not a bound): for pairwise coprime k_i, fixing j=N/p forces each h_i into one residue mod k_i by reducing N=pj mod k_i. Write h_i=r_i+k_i x_i, then exact low relation gives a single affine linear relation in x_i with signs ±1, each variable range H/K. Thus for fixed k tuple,j one obtains a three-variable rational character sum of C_0=Σ ε/[k_i(x_i+r_i/k_i)^2] with one affine-linked fourth variable. Uniform complete square-root estimate in those variables would still need proof of degeneracies and all gcds; even that alone is not an estimate of H_p. At the cap, the j range H K³/p~Z^14, three-variable complete modulus root cost p^1.5~Z^25.5, k tuple count K⁴=Z^20, so this crude idealized completion gives Z^59.5 vs desired quadruple scale p H²K²=Z^59; the half-Z gap remains before other obstacles, no count claimed.

Independent internal hostile review passed Sections 1–4, including lcm-weighted persistent quartic recovery, precise centered primitive fourth decomposition, and cubic-character obstruction. This is a complete moment result, not the needed signed transfer or an endpoint estimate.
