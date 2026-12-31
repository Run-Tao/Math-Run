Independent AI cross-audit: passed on Gauss reciprocity, primitive composite-conductor orthogonality, harmonic pair summation, and limited intersection tail. The generic single-intersection signed contribution remains OPEN. No global count is proved.

# A harmonic-pair deletion and intersection tails in the Gauss-dual joint moment

Internal restricted estimate. This concerns the actual paired product/inverse-square data of the joint character target, without asserting its generic signed bound. It deletes pairs of products whose reduced ratio has small height. It also gives a nonharmonic intersection-tail bound, which alone is too weak for the full moment.

Use balanced scales A=B, Q≈B², numerator length L≈B^(2/3). For each conductor d≤O(B), restrict to labeled edges (b,c) with q=bc coprime to d, s=b+c, gcd(b,c)=1, f=[b^(-2)]_s/s. Let ν_λ be bounded smooth numerator weights of scale L, so W(x)=Σ_λ ν_λ e(λx)≪_N L(1+L||x||)^(-N) for any fixed N (sharp weights can be treated with additional dyadic bookkeeping; the following is for the smooth Fourier form). Put
    T_χ=Σ_λ ν_λ χ(λ) Σ_edges barχ(q)e(−λ f).
The desired joint ∑_{d,χ primitive}|T_χ|²≪ B^(5+ε) remains open.

## 1. Exact dual progression

For a primitive character, the usual Gauss expansion (valid also for nonunit λ) gives
    T_χ=τ(barχ)^(-1) Σ_{y mod d}^* barχ(y) Σ_edges W(y bar q/d−f),
    |τ(barχ)|²=d.
Here bar q is the inverse modulo d. On a shell where ||y bar q/d−f||≤H/L, additive reciprocity gives
    y bar q/d−f ≡ −y bar d/q−bar s/q+y/(dq)+1/(sq) (mod1),
so there is a signed residue m of size O(Q H/L) with
    d m+y≡−d bar s (mod q).
The O(1/q) rational correction is absorbed in the shell. Write C_q=[−d bar s]_q. Then exactly
    d m+y=C_q+kq, with k integer.
For y in its canonical range 1≤y≤d and |m|≲Q H/L, the k interval has length O(1+d H/L), independent of y. Thus the shell support of y is contained in one arithmetic progression modulo d, of step q, length P≪min(d,1+dH/L), permitting the unit mask afterward. This uses the true phase relation; all subsequent upper bounds allow arbitrary shifts of these containing progressions.

## 2. Harmonic pair deletion in the primitive joint moment

Take d≈D≤O(B), shells H_1,H_2 (dyadic ≥1), H=max(H_1,H_2), and P_i≤C(1+D H_i/L), with the further cap P_i≤d. For units y_1,y_2,
    Σ_{χ primitive mod d} barχ(y_1)χ(y_2)
      =Σ_{d'|d} μ(d/d') φ(d') 1_{y_1≡y_2 (mod d')}.
This is ordinary Möbius inversion over character conductors. Since both q steps are units modulo d and every d'|d, the number of matching y pairs from the two progression shells at modulus d' is at most
    P_1(1+P_2/d')
and its symmetric variant. Indeed the y_2 progression has invertible step modulo d', so fixing y_1 specifies at most one class of its integer parameter modulo d'. Wraparound modulo d is harmless at d'|d.

In the expanded Gauss-dual primitive moment, the coefficient of this character sum is 1/d. Taking absolute values for a fixed pair of product labels therefore costs at most
    X^ε L² H_1^(−N) H_2^(−N) min(P_1,P_2),
since
    d^(-1)Σ_{d'|d} φ(d') P_1(1+P_2/d')
      ≪ P_1 + τ(d)P_1P_2/d ≪ X^ε P_1.
The decay exponent is arbitrary on the dyadic shells (enlarge fixed constants).

Call a pair harmonic-low if its reduced ratio q_1/q_2=x_1/x_2, gcd(x_1,x_2)=1, has max(x_1,x_2)≤C H(1+D/L). The q_i are comparable Q, so the number of ordered q pairs with reduced height≤K is O(Q K): writing q_i=g x_i, a dyadic maximal x scale R≤K gives O(R²) x pairs and O(Q/R) values of g, then sum R. The q=bc label multiplicity costs only X^ε, and includes repeated q. The above primitive orthogonality bound, sum over at most O(D) conductors in this block, and shell decay give total absolute contribution of these harmonic-low pairs
    ≪ X^ε [Q H(1+D/L)] D L² (1+D H/L)
             H_1^(−N) H_2^(−N).
Summing dyadic H_1,H_2 with N large gives
    ≪ X^ε Q D (L+D)² ≤ X^ε B^5
on every conductor dyadic D≤O(B); sum those dyads at subpower cost. Hence this low-ratio product-pair sector can genuinely be removed from the joint character target, even for composite conductors and the actual arithmetic shifts. This is not a theorem for the remaining product pairs.

## 3. Nonharmonic multiple-intersection tail

To identify the remaining issue, for two containing progressions of lengths at most P=O(1+D H/L), let r_d be the number of matching y residues modulo d. Assume P²≪d (as on the hard shells D≈B,H subpower, L≈B^(2/3)). The pair parameters form an affine coset of
    {(u,v)∈Z²: q_1 u−q_2 v≡0 mod d}
in a rectangle of sides O(P). Two independent difference vectors have integer determinant a nonzero multiple of d, impossible in this small rectangle. Thus all occupied points on the affine coset in the rectangle are collinear. If r_d≥R≥2, choose the generator of the intersection of its line direction with this congruence lattice. It need not be primitive in Z², but it satisfies the congruence and spacing of points on the line gives max(|u|,|v|)≪P/(R−1). This proves the assertion without any primality assumption on d.

If the reduced ratio q_1/q_2 has height >C P, the integer q_1 u−q_2 v is nonzero for every such direction. Each possible direction then has divisor-many d. Therefore, for a fixed nonharmonic q pair,
    #{d≈D:r_d≥R}≪X^ε(P/(R−1))².
Summing dyadic R≥2 gives Σ_{d:r_d≥2} r_d≪X^ε P² and also Σ_{d:r_d≥2} r_d²≪X^ε P² (log absorbed). This is sharper than a raw multiple-intersection enumeration with arbitrary shifts, but does not handle a single intersection. Even just using the full-residue y diagonal weight L², summing Q² labeled nonharmonic pairs gives O(X^ε Q² L² P²)≈B^6 in the hardest block, above the desired B^5. Nor does it by itself handle the additional primitive-subtraction congruences modulo smaller d' in greater detail.

Thus a genuine harmonic-low deletion is proved, and nonharmonic repeated intersections have an explicit tail; the generic single-intersection signed contribution still needs new arithmetic. These are not a proof of the actual Joint estimate, F4, C3 endpoint, or an obstruction to their truth.

## 4. Enlarged low-reduced-ratio deletion via the rank-one tail

The nonharmonic tail also bounds the sum of *absolute primitive projection* contributions per fixed product pair, after averaging d, as follows. This broadens the ratio threshold of §2 but still does not control the generic product pairs.

Fix a shell with containing progression lengths ≤P=C(1+D H/L), and a fixed q pair whose reduced ratio height exceeds C' P. For each divisor d' of d, let r(d,d') be the number of (progression-parameter) pairs satisfying the congruence modulo d'. The progression shifts may vary arbitrarily with d; only invertibility of their steps is used. The Möbius coefficient in primitive orthogonality has absolute value φ(d')/d≤d'/D. There are at most O(D/d') multiples d≈D for each d'≤2D, so these weights cancel in an upper bound with the maximum possible r over progression shifts.

For d'>C_2 P², the same rank-one difference argument as §3 applies at modulus d'. If any shifts permit r≥R≥2, the congruence lattice has a nonzero line-direction vector of size O(P/(R−1)), and hence d' divides q_1 u−q_2 v≠0 (by the stated nonharmonic ratio). This is uniform in all shifts. Thus summing the maximal r over such d'≤2D costs O(X^ε(D+P²)): account for the r≤1 baseline, then use the divisor tail bound and dyadic R. For smaller d' use the progression bound r≤O(P(1+P/d')), giving total O(P³+P² log(2D)). Consequently for this fixed nonharmonic product pair, even the absolute primitive projection, summed over all d≈D, is at most
    X^ε L² H_1^(−N)H_2^(−N) (D+P³).
At the hard balanced scales D≤B,L≈B^(2/3), P³≪H³(1+D³/L³)≪H³ D for D≥1. The smooth kernel decay absorbs this polynomial shell factor. This proves an O(X^ε D L²) bound per fixed nonharmonic pair in the complete shell sum (with the pair classification allowed separately in each shell).

Combining with the harmonic deletion of §2, we may now restrict attention in the joint target to pairs of reduced ratio height >K_0, where
    Q K_0 D L² ≲ B⁵.
Indeed each shell's pairs of reduced height ≤K_0 but >C'P are counted by O(X^ε Q K_0), and the preceding per-pair bound applies; pairs ≤C'P were already deleted within B⁵. At the largest conductor dyad D≈B this permits K_0≈B^(2/3)≈(D/L)^2, a larger range than the basic harmonic cutoff ≈D/L. Smaller conductor dyads permit the analogous threshold from the displayed inequality. This uses absolute values only within the deleted low-ratio classes and preserves the true q,f pairing. All q, ordered factorization multiplicities, and primitive conductor terms are as in §2.

For pairs of generic height comparable to Q≈B² this upper bound per pair is far too large when summed over all Q² possible pairs. In particular the generic signed single-intersection contribution is still missing.