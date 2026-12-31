# Intrinsic denominator-norm obstruction to torus monomial descent

Independently AI-cross-audited research note, December 31, 2026. All-prime inequality is exact; quantitative obstruction is only on the stated residual dyadic neighborhoods and for integer monomial maps of torus coordinates. No global count or generic descent is asserted.

## 1. Setup

For a genuine positive normal tuple a<b<c, m,k≥1 with a,b,c pairwise coprime and
kabc=m(ab+bc+ca)+a+b+c,
write Δ=3m²+4k, D=m²+k, ω=(m+i√Δ)/2 in the imaginary quadratic field K, A_t=1+tω for t∈{a,b,c}, z_t=A_t/conjugate(A_t). Note ω²=mω−D and ω³=−kω−mD. Expansion gives ∏A_t=1−D(e2+m e3)<0 real, hence ∏z_t=1. Each A_t lies in the first quadrant, so z_t lies in upper half of unit circle.

For distinct i,j in {a,b,c}, with remaining k0, define positive integer U_ij=ij k−m(i+j)−1=(m i j+i+j)/k0. Then
A_i A_j=−U_ij conjugate(A_k0).
In particular Norm(A_i)=U_ij U_ik0. All ideals below are in the maximal order O_K, even if Z[ω] is not maximal. Define f_i=gcd(Δ, m i+2).

For norm-one z∈K*, let W(z) be the norm of its denominator ideal (the product over prime ideals whose z valuations are negative with exponents their negatives). Inert or ramified primes have z valuation zero, since conjugation fixes the prime ideal and z conjugate(z)=1. At a split rational prime p, opposite valuations are δ and −δ, so the local denominator norm is p^{|δ|}. This definition is intrinsic to z and K, independent of generator ω. In particular W(z_t)≤Norm(A_t).

## 2. Exact inequality

Choose any integer exponents n_a,n_b,n_c; order vertices i,j,k0 so n_i≤n_j≤n_k0 and put l=n_j−n_i, r=n_k0−n_j. Write z=∏z_t^{n_t}. Then
W(z) ≥ [∏_{u<v} U_uv^{|n_u−n_v|}] /
        [ f_i^{2l} f_k0^{2r} |i−k0|^{2 max(l,r)} ].
If l=0 or r=0, replace the last difference factor by 1. The bound uses max(l,r), not min: cancellation of weighted edge valuations need not be bounded by min(l,r).

Proof primewise:

At any rational p dividing one A_t ideal, p does not divide t (A_t=1+tω integral). At an unramified prime ideal common to A_t and conjugate(A_t), its exponent is bounded by both valuations of the trace A_t+conjugate(A_t)=m t+2 and of the difference t√(−Δ); hence by v_p f_t (unramified ideal valuation of rational integer is v_p). At a ramified ideal, simultaneous valuation e_t=v_𝔭(A_t)=v_𝔭(conjugate(A_t)) is bounded by min(2 v_p(m t+2),v_p Δ)≤2 v_p f_t. These bounds work also for p=2 and nonmaximal Z[ω]; ω remains integral, and valuations are always maximal-order ones.

Split p: denote E_t^+,E_t^- the nonnegative ideal valuations of A_t on the two orientations, g_t=min(E_t^+,E_t^-). Thus 0≤g_t≤v_p f_t. Remove g_t from both orientations, obtaining \tilde E_t^\pm with at most one nonzero for each vertex. This leaves all z_t valuations unchanged and total positive/negative valuation balanced (real product). Let u_uv=v_p U_uv. The pair identity gives
u_uv=E_u^+ + E_v^+ − E_w^-,
where w is the third vertex. Define the reduced edge exponent
\tilde u_uv = \tilde E_u^+ + \tilde E_v^+ − \tilde E_w^- = u_uv−g_u−g_v+g_w.
It is nonnegative: after removing common parts, balanced opposite orientations with three vertices imply each positive valuation is paired to negatives, and the value for an opposite pair is their minimum. There can be only one edge or two edges sharing a vertex; the latter's remaining two vertices have the same orientation. Then the weighted loss from removing common parts telescopes exactly:
sum_{u<v}|n_u−n_v|(u_uv−\tilde u_uv)
=2l g_i+2r g_k0,
because the coefficient at the middle vertex j is l+r−(l+r)=0.

In the reduced orientation pattern, δ=Σ n_t(\tilde E_t^+−\tilde E_t^-) is a signed sum of one or two edge contributions \tilde u_uv(n_u−n_v). If one edge, or both contributions same sign, |δ| equals their absolute-exponent sum. Opposite signs can occur only when the shared vertex is j (strictly middle exponent). The loss is 2 min(l·\tilde u_ij,r·\tilde u_jk0)≤2 max(l,r) min(\tilde u_ij,\tilde u_jk0). That last minimum is the smaller reduced valuation at the two extremes i,k0 in their common orientation. It is at most v_p(|i−k0|), since the integral combination k0 A_i−i A_k0=k0−i is divisible by their common prime-ideal powers. If l or r=0, opposite-sign loss is zero. This proves the claimed local bound for split p.

Inert p: E_t=v_𝔭(A_t)=v_𝔭(conjugate(A_t)); E_t≤v_p f_t by the common valuation bound above. Rational p exponent in U_uv is E_u+E_v−E_w; weighted sum telescopes to 2l E_i+2r E_k0. Meanwhile local W=1. Thus f-extreme factors suffice with no difference loss.

Ramified p: set E_t=v_𝔭(A_t)=v_𝔭(conjugate(A_t))≤2 v_p f_t. Because rational p has ideal exponent2, v_p U_uv=(E_u+E_v−E_w)/2. Weighted sum is l E_i+r E_k0≤2l v_p f_i+2r v_p f_k0; local W=1. Again no difference loss.

Multiplying every prime contribution proves the inequality, independently of any discriminant squarepart deletion.

## 3. Local elementary pruning of f_t

For t=a,b,c, let t≈T_t, m≈M,k≈K. If f_t≥F, then f_t|4(t² k+3), since t²Δ=3(mt)²+4kt²≡4(t²k+3) mod f_t, and gcd(t,f_t) divides2. Fix t,k. There are X^epsilon candidate divisors f of the positive polynomial-size integer 4(t²k+3). Congruence mt≡−2 mod f has ≤2 residue classes mod f (or no solution), giving O(M/F+1) possible m for f≥F. With fixed t,m,k, h_t=t k−m>0 on actual triples and N_t=tm+1, the other two variables u,v satisfy h_t uv=N_t(u+v)+t, so
(h_t u−N_t)(h_t v−N_t)=N_t²+t h_t>0
with both factors positive. Divisor bound gives X^epsilon completions. Thus the excluded count is
X^epsilon T_t K (M/F+1).
This includes p=2 and no primality assumption.

At historical critical T35 scales A=T⁴,B=C=T⁵,M=T⁷,K=T³, choose small fixed η>0. The exclusions f_a>T^(2+η), f_b or f_c>T^(3+η) have strict count O(T^(12−η+ε)+T^(8+ε)). At balanced endpoint T21 scales A=B=C=T³,M=T⁴,K=T, excluding any f_t>T^(1+η) similarly costs O(T^(7−η+ε)+T^(4+ε)). Margins persist in sufficiently small logarithmic neighborhoods. They are not all-box deletions.

## 4. Consequence for torus monomial maps

In the T35 residual box edge exponents are U_ab,U_ac≈T¹¹,U_bc≈T¹³. Put L=l+r. If l,r≥1, the weighted edge exponent is 22L+2|n_b−n_c|. The f-extreme loss is at most 6L+O(η L), improved by 2 times the gap associated with a if a is an extreme. If a is middle, |n_b−n_c|=L; if a is extreme, its gap and |n_b−n_c| sum to L. In either case, edge exponent less f loss is at least (18−O(η))L. The difference factor loss is ≤10 max(l,r)+o(L)≤10(L−1)+o(L), so W(z)≥T^((8−O(η))L+10), at least T^(26−O(η)) for L≥2. If only two levels, no difference loss and W≥T^((16−O(η))L)≥T^(32−O(η)) when L≥2. Since Norm(A_a)≈T²², any such row with L≥2 cannot give a positive coordinate t'<a preserving same generator ω: W(z)≤Norm(A_t')<Norm(A_a). Row range1 is just z_t or its inverse by ∏z_t=1; inverse is outside upper unit semicircle, z_t yields original coordinate. Range0 gives z=1, also impossible. Hence no integer-character monomial transformation at fixed generator ω creates a smaller positive integral coordinate, within this residual critical neighborhood.

For T21 endpoint edge exponents all T⁷, f-extreme loss ≤(2+Oη)L, difference loss ≤6(L−1)+o(L) when l,r≥1. Thus W≥T^((6−Oη)L+6)≥T^(18−Oη), exceeding Norm(A_a)≈T¹⁴. Two-level L≥2 easier.

The large-row obstruction is intrinsic and also holds for rational affine generator change in the same field if the new row is a positive integral coordinate of an actual normal tuple: m',k'≥1 and complete normal relation imply k'≤3m'+3≪m', so Norm(1+t'ω')≪(m't'+1)². A smaller physical prime factor would contradict W lower bound. However a mixed map including a row of range1 could shrink that range1 factor through a generator change not integral on all original ratios. Do not claim an obstruction to all mixed maps with affine change. If all rows range1 with distinct positive factors, they simply permute the original ratios, so the separately audited affine-generator obstruction applies.

These are restricted no-descent statements, not an endpoint count. They cover integer-character monomials on the norm-one torus, not arbitrary rational maps or field changes.
