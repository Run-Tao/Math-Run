Independent AI cross-audit: full pass. Root additionally checked normalization, bounded 2/3-adic losses, uniform short-spacing norm inequality, weighted recovery through gcd normalization, and shell exponent arithmetic. The result is uniform in gcd(k,m) and local ramification but still restricted by maximal cubic field discriminant; no global exponent improvement.

# Unconditional cubic-field cutoff by normalized short multiplier spacing

Internal research theorem. This improves the small-real-cubic-field sector uniformly in gcd(k,m) and in the ramification of primes dividing k. It still assumes a bounded field discriminant and does not bound the generic irreducible large-field sector.

## 1. Normalize the common divisor

Use the existing corrected near-shell notation:
    P=abc, Q=ab+bc+ca, S=a+b+c, E=kP−mQ, e=E−S,
with A≤B≈C, M≈KA, k≈K, h_i=ki−m>0, H≈KB, P_h=h_a h_b h_c and R≈KB. On the adjacent ray A=T^(3−δ), B≈C=T³, K=T^(1+4δ/3), J=T^(3+δ/2), fixed sufficiently small δ>0. Retain near shell |e|≤E_*≪B²T^1/2≪mB, and put η_0=(B+E_*)/(AB). The monic determinant cubic f(X)=X³+H X²−4P_h is assumed irreducible (reducible/repeated cases separately reviewed). In its totally real cubic field L of maximal discriminant D_L, an integral root α has height O(KB) and positive embedding |α^+−2m|≪η_0, by the established root comparison.

Set t=gcd(k,m), k'=k/t, m'=m/t, h_i'=h_i/t. Then α'=α/t is integral, as its monic polynomial is
    f'(X)=X³+H'X²−4P_h', H'=H/t, P_h'=P_h/t³.
It generates the same field, has height O(k'B), and |α'^+−2m'|≪η_0/t. Here gcd(k',m')=1, with no assumptions on how large t may be. The raw residual E'=k'P−m'Q=E/t is integer; it need not be the unnormalized corrected residual. The earlier explicit cubic order construction (shift by 2m', set L0=k'S+3m', T0 with β_0 T0=2k'E') used only the raw equation and gives
    2k' | [O_L:Z[α']].
One may apply it without any sign or size condition on E' other than irreducibility (which forces E'≠0).

## 2. Recover a large good modulus from the actual order index

We prove that for every actual normalized tuple there exists a modulus q|k' with k'/162≤q≤k', such that for each p^j||q the local algebra of L decomposes into a one-dimensional Q_p factor and a quadratic etale factor E_p, and, in their respective maximal integral orders,
    α'_1 ≡ −m' (mod p^j),
    α'_2 ≡ 2m' (mod p^j O_{E_p}).
The degree-one factor need not be identified canonically when L splits; there are at most three choices per prime.

Let p^v||k'. Since gcd(k',m')=1, m' is a p-adic unit. Coefficientwise
    f'(X)≡(X−2m')²(X+m') (mod p^v).
For p≠3 the two factors mod p are coprime, and ordinary monic Hensel factorization gives a linear factor X−α'_1 and a degree-two factor f_2 over Z_p. Their resultant is a unit. Consequently the local order Z_p[α'] is the direct product Z_p×Z_p[α'_2], whereas its maximal order is Z_p×O_{E_p}, with E_p a quadratic field or split quadratic etale algebra. The order-index constraint therefore implies
    v_p([O_{E_p}:Z_p[α'_2]])≥v.
There is a Z_p-basis 1,ω of O_{E_p}, since 1 is primitive (not in p O_{E_p}). Write α'_2=x+yω with x,y∈Z_p. The monic quadratic equation implies Z_p[α'_2]=Z_p+Z_p α'_2, and the basis determinant gives v_p(y)≥v. On the simple component, evaluating the displayed congruence at α'_1, where α'_1−2m' is a unit, gives α'_1≡−m' mod p^v. The full trace is 3m'−k'S, so the rank-two component trace is congruent 4m' mod p^v. Hence 2x+y Trω≡4m' mod p^v.

If p>3 this yields x≡2m' mod p^v and thus the asserted component congruences with j=v; no field-ramification assumption is needed. For p=2 it gives x≡2m' mod 2^(v−1); take j=max(v−1,0), losing at most a factor 2 from k'.

If p=3 and v≤4 discard its entire power, losing at most 81. Otherwise v≥5:
    f'(-m')≡0 mod3^v,   (f')'(-m')≡9m'^2 mod3^v.
The derivative has valuation exactly 2. The strong Hensel lemma gives a root α'_1 in Z_3 with α'_1≡−m' mod3^(v−2). The derivative at this root still has valuation 2, since v−2≥3 and all coefficients integral. Factor the monic polynomial f'=(X−α'_1) f_2 over Z_3. Over Q_3 the factors are coprime by separability. The natural injection
    Z_3[X]/(f') → Z_3 × Z_3[X]/(f_2)
has cokernel of size 3²: its determinant is, up to sign, the resultant f_2(α'_1)=(f')'(α'_1), of valuation 2. Equivalently use disc(f')=disc(f_2) f_2(α'_1)^2 and the lattice-index/discriminant relation. Thus the rank-two local order inside its own maximal order has index valuation at least v−2. As above α'_2=x+yω with y divisible 3^(v−2), and the trace congruence gives x≡2m' mod3^(v−2) (2 is a unit). Take j=v−2.

Multiplying these powers p^j gives q with k'/162≤q≤k', no other omitted primes. This construction uses the actual normalized order index, not merely the characteristic polynomial mod p. The index is what forces the double component to be scalar modulo the full prime powers (apart from the bounded 2,3 losses), including partially ramified or split quadratic components.

## 3. Enumerate q and congruence labels after fixing the primitive generator

Write α'=d'β with d' its positive integer coordinate content in O_L and β primitive. At p|q, the simple component α'_1≡−m' is a unit, so p∤d'. Thus gcd(q,d')=1. Since [O_L:Z[α']]=(d')³[O_L:Z[β]] (integral bases 1,β,β² and their scaled counterparts), q|[O_L:Z[β]]. In particular D_L q²|disc(β). Each nonzero trace-cone β has degree three, because q_L(n)=6n² for rational integers n. Hence disc(β)≠0 of polynomial height.

For fixed β, enumerate q as a divisor of disc(β), and k' via the explicit bounded correction factors k'/q ∈ {1,2}·{1,3,9,27,81}. The inequality q≤k'≤162q alone would not suffice; the exact construction in Section 2 supplies the finite list. For each p^j||q, choose one degree-one local component as the simple component. Its value determines μ_p=−β_1 mod p^j since the actual tuple obeys α'_1=d'β_1≡−m'. The other rank-two factor has β_2≡2μ_p mod p^j O_{E_p}; discard labels failing this condition. Combining μ_p by CRT gives μ mod q with
    m'≡d' μ (mod q).
These are at most 3^{ω(q)} choices, divisor-many. The same labels are valid across all admissible d',t,m'. In particular one must not sum over K possible k' before fixing β.

## 4. Short-tolerance spacing of the multipliers

Fix a primitive trace-cone β of dyadic embedding height Z, one q,k', and one allowed residue μ. Since α'=d'β has height O(k'B), every admissible d' lies in
    1≤d'≲Bq/Z.
Also t≈K/k'≈K/q, so the actual near-root inequality and residue m'≡d'μ mod q imply
    ||d' θ|| ≪ η_0/K,   θ=(β^+−2μ)/(2q).
This bound is uniform over all t in its occupied dyadic range, since η_0/(tq)≍η_0/K. It is important to use this stronger tolerance, not the larger η_0 in the original unnormalized chart.

If d'_1,d'_2 are distinct admissible multipliers and r=|d'_1−d'_2|>0, there exists an integer n with |rθ−n|≪η_0/K, by subtracting their near-integer relations. Set
    ξ=rβ−2rμ−2qn∈O_L.
It is nonzero because β is irrational. For each p^j||q its value on the chosen rank-two factor lies in p^j O_{E_p} by the component congruence (independent of whether E_p is split or ramified). The norm on a rank-two algebra of such an element is divisible by p^{2j}, and the one-dimensional component is integral. Thus q²|Norm_L(ξ), so |Norm ξ|≥q².

At the chosen positive real embedding |ξ^+|≪qη_0/K. Each other real embedding differs from ξ^+ by r(β^σ−β^+), so both are O(rZ+qη_0/K). It follows that
    rZ+qη_0/K ≫ sqrt(qK/η_0).
The retained near shells satisfy η_0≪T^(1/2+δ), K≈T^(1+4δ/3), q≲K. Therefore
    (qη_0/K)^2/(qK/η_0)=qη_0³/K³≪η_0³/K²≪T^(−1/2+δ/3)=o(1).
For sufficiently large T one absorbs qη_0/K on the left and obtains
    r ≫ sqrt(qK/η_0)/Z.
This is a spacing inequality for any two actual multiplier labels in the retained shell, not a continued-fraction average or probabilistic assertion. The case of zero or one multiplier is included by the next bound. Counting separated integers in the interval of length O(Bq/Z) gives
    #d' ≪ 1+B sqrt(qη_0/K).
The trivial count gives at most O(Bq/Z) on an occupied range. Hence
    #d' ≪ min(Bq/Z, 1+B sqrt(qη_0/K)).             (1)

## 5. Recovery and the weighted field theorem

For fixed β,q,k',μ,d' reconstruct α'=d'β, H', P_h' by trace and norm. There are divisor-many positive triples h_a',h_b',h_c' of product P_h'. For each t in the dyadic range t≈K/k', recover h_i=t h_i', k=t k'. The actual integer m lies in a single residue class modulo k and obeys the established monotonically decreasing residual formula
    k² e=P_h−(m²+k)H−2m³−3mk.
Consecutive possible m differ by k and change e by ≫mB≫E_*, so there are O(1) m per t. The additional condition gcd(k,m)=t may be imposed afterward. Finally a,b,c follow. In particular no new factor of t or K enters this recovery other than counting t itself.

The original rational twist weight summed over these t satisfies
    sum_{t≈K/k'}1/(t k') ≪1/k'≪1/q,
uniformly even when K/k' is bounded (the occupied t are positive integers). Multiplying (1) by this weight, and enumerating the already divisor-many q,k',μ after fixing β, gives a weighted contribution per β bounded by
    X^ε min(B/Z, 1+B sqrt(η_0/K)).
Here 1/q≤1 and 1/sqrt(q)≤1; no uniform lower bound for q was assumed. This is why the proof covers all gcd(k,m), including t comparable to K.

Use the reviewed ramification-weighted primitive trace-cone bound in a fixed totally real cubic field:
    #β of height Z ≪ X^ε(1+ Z f_tr^(1/2)/sqrt(D_L)),
with f_tr the product of primes p≠3 totally ramified in the field. Apply the second term of this minimum to the constant 1 in the cone bound, and apply the first term B/Z to the nonconstant term. The weighted contribution from the field, summed over dyadic Z, is at most
    X^ε [1+B sqrt(η_0/K)+B f_tr^(1/2)/sqrt(D_L)].
No K-choice enumeration or field-discriminant factor was dropped. Davenport–Heilbronn and the previously reviewed uniform ramification average imply respectively O(D_*) fields with D_L≤D_* and sum of f_tr^(1/2)/sqrt(D_L) over them O(D_*^(1/2)). Thus
    M(E_*;D_L≤D_*) ≪ X^ε [
       D_* (1+B sqrt(η_0/K)) + B D_*^(1/2) ].     (2)

## 6. Signed transfer

On the reviewed corrected stationary shells η_0=(B+E_*)/(AB), E_*≪W B²/(b_0 J_0). Multiplying (2) by the prefactor J_0 K/J, b_0², rapid W decay, then summing dyadic shells (J_0≲J) gives
    ≪ X^ε [
       K D_*
       + B sqrt(K/A) (1+sqrt(B/J)) D_*
       + K B D_*^(1/2) ].                         (3)
Indeed the additional η_0 square-root term is bounded by A^-1/2(1+sqrt(W B/(b_0 J_0))); b_0^{3/2} and rapid W decay are summable, and (J_0/J) sqrt(B/J_0)≲sqrt(B/J). All very large shells remain negligible by the already proved arbitrary-power stationary decay, as in the earlier field notes.

At the adjacent ray, B sqrt(K/A)=T^(2+7δ/6) and B/J≤O(1), so the controlling linear term in (3) is strictly below T^7 when
    D_* ≤ T^(5−7δ/6−η)
for any fixed η>0 and sufficiently small fixed δ, then ε. At η=0, the first exponent is 6+δ/6<7, the third is 13/2+3δ/4<7. At balance this is the cutoff D_*≤T^(5−η). For comparison the previous unconditioned ramification-weighted field cutoff was T^(13/3−8δ/9−η). This theorem is stronger than the continued-fraction multiplier refinement: it exploits the very short actual normalized near-root tolerance after the algebraic congruence (and sums the gcd normalization via the twist weight), rather than an estimate for arbitrary rotations.

The theorem does not assert that the generic cubic field discriminant is this small. It does not require gcd(k,m)=1, a squarefree k, or unramified primes dividing k. It applies only on the established hard near-residual shells and to irreducible real cubics, with separating rational-root cases already handled. No global C3 endpoint has been proved.

## 7. Anisotropic real-root and cone refinement (independently audited)

Write λ=A/B≤O(1), with λ≈T^(-δ) on the adjacent ray. The cubic f has a large negative root at most −2H/3, since its local maximum there is positive; this root has size ≍KB by the root bound and H≈KB. Its positive root is ≍KA. Since the product of all three roots is 4P_h≈K³ A² B, the other negative root has size O(KA). Therefore in every actual normalized α'=d'β, for one of the two nonpositive embeddings σ,
    |β^σ−β^+|≪λ Z,
while the other embedding difference is O(Z). The two small embeddings themselves are O(λ Z). There are only finitely many choices of their identities.

For the norm spacing proof in §4, replace the two other embedding bounds by
    O(rλ Z+qη_0/K),   O(rZ+qη_0/K).
The earlier uniform lower gap rZ≫sqrt(qK/η_0) and
    (qη_0/K)^2 / (λ² qK/η_0)
       ≤ O(λ^(-2) η_0³/K²)
       ≪ T^(−1/2+7δ/3)=o(1)
for sufficiently small δ allow absorption into the narrower term as well. The norm divisibility now gives
    r≫sqrt(qK/(λ η_0))/Z,
and the multiplier count improves to
    #d'≪min(Bq/Z,1+B sqrt(λ qη_0/K)).
After the unchanged weight sum over t, the constant cone term is bounded by X^ε(1+B sqrt(λ η_0/K)) per field.

There is also a direct archimedean gain in the nonconstant primitive cone term, with no distribution assumption. For each choice of large negative embedding, use the embedding lattice of O_L with the two small coordinates scaled by λ^(-1), and the usual Euclidean norm in this scaled space. An LLL-reduced integral basis of that lattice corresponds to a unimodular integral basis of O_L. Its Gram--Schmidt lengths have product λ^(-2)sqrt(D_L), while the coordinate bounds for the admissible β are O(Z/g_i) by size reduction as before. Consequently their product is O(λ² Z³/sqrt(D_L)). The matrix determinant and the minor gcd of the trace cone in this unimodular basis are unchanged. Applying the same uniform Browning--Sofos bound (positive coordinate widths are allowed, including those below one) yields
    #primitive β ≪ X^ε(1+λ^(2/3) Z f_tr^(1/2)/sqrt(D_L)).
We use the trivial multiplier factor B/Z on the nonconstant term exactly as in §5. The weighted near-field bound improves (2) to
    M(E_*;D_L≤D_*) ≪ X^ε [
       D_*(1+B sqrt(λ η_0/K)) + λ^(2/3) B D_*^(1/2)].
After the same endpoint/radial sums, (3) improves to
    ≪ X^ε [K D_* + sqrt(BK)(1+sqrt(B/J)) D_* + λ^(2/3) KB D_*^(1/2)].
In particular D_*≤T^(5−2δ/3−η) suffices for a strict signed saving. At η=0 the other exponents are 6+2δ/3 and 13/2+δ/3, both strictly below 7 for small δ. (Even without the anisotropic cone refinement the last exponent would be 13/2+δ.) This sharpens the adjacent exponents of §6; at balance the field cutoff T^(5−η) is unchanged. The generic large-field sector remains outside the theorem.

## 8. A retained-q threshold refinement

If one restricts to the subsector q≥Q_*≥1 of the modulus in §2 (equivalently k'≥Q_* up to absolute factors), do not discard the factors 1/q in the weighted multiplier estimate. The proof of §7 gives, for each fixed β after the t weight sum, at most
    X^ε min(B/Z, Q_*^(-1)+B sqrt(λ η_0/(K Q_*))).
Thus the signed bound in §7 sharpens to
    ≪ X^ε [(K/Q_*+sqrt(BK/Q_*)(1+sqrt(B/J)))D_*
           + λ^(2/3) KB D_*^(1/2)].
For Q_*=T^κ with 0≤κ≤1+4δ/3, this gives a strict saving when
    D_*≤T^(5−2δ/3+κ/2−η).
At η=0 the remaining linear exponent is 6+2δ/3−κ/2<7 and the cone term exponent is 13/2+δ/3+κ/4≤27/4+2δ/3<7 for sufficiently small δ. In particular a subpower gcd(k,m) implies q≈K up to subpower factors and allows D_*≤T^(11/2−η) on the adjacent ray. This sharper cutoff is **restricted**; high gcd(k,m) may occur in the near-residual shells. The separate deletion of high gcd(k,m) using divisibility by S in the exact e=0 problem is not a deletion in these near-residual shells, so it cannot be invoked to claim this sharper cutoff unconditionally. The unconditional result remains §7. Both the q-threshold and anisotropic cone refinements have independent arithmetic/scale audit.

## 9. Rank-one/rank-two strip improvement of the multiplier theorem

This strengthens §§4,7,8 further. It uses the exact normalized congruence and norm lower bound, then elementary rank geometry of the entire short strip, instead of estimating pair spacing alone.

Retain β,q,k',μ as fixed labels in §3. All candidate normalized multipliers determine integer points (d',n) in
    |d'|≤L_0, |d'θ−n|≤τ_0,
    L_0=C_1 Bq/Z, τ_0=C_2 η_0/K, θ=(β^+−2μ)/(2q),
with sufficiently large fixed constants; τ_0=o(1) uniformly on the retained shells. Allow both signs and d'=0 in this symmetric parallelogram, keeping only positive d' afterward; each positive d' has at most one n for large T. The determinant of the linear coordinates (d',d'θ−n) is −1, so the parallelogram has Euclidean area 4L_0τ_0. The full set of its integer points is finite, includes the origin, and is centrally symmetric.

If this set spans rank two over R, its convex hull has positive area. Triangulate the hull polygon using its extreme vertices (a fan from one vertex suffices). Then insert all remaining points one by one. A point strictly inside a triangle splits that triangle into three; a point on an existing edge splits each adjacent triangle into two using the opposite vertex, including the single adjacent triangle on a boundary edge. This explicitly accommodates collinear boundary points. All produced triangles have nonzero area, integer vertices, and disjoint interiors. Starting from h−2 triangles for h hull vertices, each inserted point increases the number of triangles by at least one. With n_pts total points there are thus at least n_pts−2 triangles, each of area at least 1/2 by its nonzero integer determinant. Consequently n_pts≤2 area(hull)+2≪1+L_0τ_0. Rank two already implies area(hull)≥1/2, so 1≪L_0τ_0. The count in this case is O(L_0τ_0), with no residual additive 1.

If the set has rank zero it has no positive multiplier; if rank one, all points lie on a line through the origin. Every integer point on this line is an integer multiple of a primitive vector (s,n_0), with s>0 after sign orientation; a vertical line would contain no positive multiplier (and is impossible for τ_0<1). Dividing any nonzero point on the line by its positive integer content shows the primitive vector lies in the same symmetric strip. In particular |sθ−n_0|≤τ_0 and s≤L_0. Its norm identity is the same as in §4:
    ξ=sβ−2sμ−2qn_0≠0, q²|Norm ξ.
The local rank-two component congruence applies to every s,n_0, not just previously admissible multipliers. The three absolute real embeddings are bounded by
    O(qτ_0), O(sλ Z+qτ_0), O(sZ+qτ_0)
using the small root separation from §7. First the coarser two other bounds O(sZ+qτ_0) give sZ+qτ_0≫sqrt(q/τ_0). The ratio (qτ_0)^2/(λ² q/τ_0)=λ^(-2)q τ_0³≪λ^(-2)η_0³/K²=o(1) uniformly. Thus qτ_0 may be absorbed first into sZ and then into sλ Z, exactly as for differences in §7. Retaining the precise first embedding |ξ^+|=2q|sθ−n_0| gives
    |sθ−n_0| ≫ q/(λ s² Z²).
The primitive vector is irrationally off the central line (ξ≠0). Every positive multiplier on its integer line is of the form j(s,n_0), j≥1, and satisfies
    j≤L_0/s,   j≤τ_0/|sθ−n_0|≪τ_0 λ s² Z²/q.
For any s>0, the minimum of these two upper bounds is bounded by their weighted geometric mean (first to exponent 2/3, second to exponent 1/3), giving
    #d'≪(L_0² τ_0 λ Z²/q)^(1/3)
         ≪(B² q λ η_0/K)^(1/3).
This bound also includes a single occupied primitive vector, so no extra 1 is necessary. The rank-two estimate and the trivial length estimate combine to the uniform bound
    #d' ≪ min(Bq/Z, Bq η_0/(K Z)+(B² q λ η_0/K)^(1/3)).   (5)

As before the normalized diagonal reconstitution is independent of t until final recovery, and the t weight sum is O(1/q). Thus after retaining q≥Q_* the fixed primitive β contributes at most
    X^ε min(B/Z, B η_0/(K Z)+(B² λ η_0/K)^(1/3) Q_*^(-2/3)).
The stronger anisotropic minimal-polynomial discriminant bound is now useful: β has two small embeddings O(λZ) and one O(Z), so the three pairwise differences have squared product O(λ² Z^6). Since D_L q² |disc(β),
    Z≫D_L^(1/6) q^(1/3) λ^(-1/3).
In multiplying the primitive anisotropic cone bound of §7 by the per-β multiplier count, use this last lower bound and the second member of the minimum for the constant term, and the trivial B/Z for the nonconstant term. As there are divisor-many q,k',μ per fixed β, dyadic summation gives the per-field weighted bound
    X^ε [
       B η_0 λ^(1/3)/(K Q_*^(1/3) D_L^(1/6))
       +(B² λ η_0/K)^(1/3) Q_*^(-2/3)
       +λ^(2/3) B f_tr^(1/2)/sqrt(D_L)].
Summing fields by the previously reviewed uniform counts yields
    M(E_*;D_L≤D_*) ≪ X^ε [
       B η_0 λ^(1/3)/(K Q_*^(1/3)) D_*^(5/6)
       +(B² λ η_0/K)^(1/3) Q_*^(-2/3) D_*
       +λ^(2/3) B D_*^(1/2)].                      (6)

For the stationary shell sum, η_0≪(1+W B/(b_0J_0))/A. The prefactor J_0K/J, b_0², rapid W decay and J_0≲J imply that the factors η_0^j, for j=1 or 1/3, cost at most O(K A^(-j)(1+(B/J)^j)): indeed (J_0/J) (B/J_0)^j≤(B/J)^j for 0<j≤1, b_0^(2−j) and W decay are summable. This proves the signed estimate
    ≪ X^ε [
       (B/A) λ^(1/3) Q_*^(-1/3) (1+B/J) D_*^(5/6)
       +(K²B)^(1/3) Q_*^(-2/3) (1+(B/J)^(1/3)) D_*
       +λ^(2/3) KB D_*^(1/2)].                      (7)
Here λ=A/B, and all estimates are on the same retained shells as above. No new endpoint smoothness or analytic transfer is being asserted; this is only a stronger arithmetic bound inserted into the already reviewed transfer.

For Q_*=T^κ, 0≤κ≤1+4δ/3, the three exponents in (7) at D_*=T^d are respectively
    2δ/3−κ/3+(5/6)d,
    5/3+8δ/9−2κ/3+d,
    4+2δ/3+d/2.
The first has a fixed margin below 7 throughout d≤6 and small δ. Thus strict savings follow for
    D_*≤T^[ min(16/3−8δ/9+2κ/3, 6−4δ/3) −η ].
In particular the unconditional all-gcd cutoff improves to
    D_*≤T^(16/3−8δ/9−η)
for small fixed δ (then ε), and the restricted q≈K case allows D_*≤T^(6−4δ/3−η). At balance these are 16/3 and 6 respectively. The latter is not a generic claim about near-residual gcd(k,m); q≈K must be imposed (up to subpower losses). Arbitrary large field discriminants remain open.