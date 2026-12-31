Independent AI cross-audit: passed on the short dual lattice, pointwise divisor bound and pair/recovery identities. This rules out a single power-size pointwise spike in the actual positive dyadic interval. The sampled pair estimate and the full signed fourth moment remain open.

# Pointwise dual divisor cap and the exact sampled pair identities

Internal diagnostic note, 31 December 2026, for the finite-interval centered divisor fourth moment. The pointwise theorem is unconditional. It rules out a one-point polynomial-sized counterexample to the desired F4 in the actual dyadic q range, but does not prove F4 or the weaker actual-sample second moment.

## 1. Fixed (t,z) setting

Retain the notation of c3-cyclic-divisor-centered-variance-and-fourth-target.md. Let positive integer t, unit z modulo t, a≈A, and let l lie in a fixed integer interval of length O(L_*), with polynomial-height center, L_*=t J_t and J_t≥1. Count
    F_{t,z}(q)=#{(a,l): gcd(a,t)=gcd(a,l)=1,
                    a≡z l (mod t), a | ql−t}.
This is the same positive divisor count as in that note. The actual boxes have J_t smaller than A by a fixed power, q≈Q with Q≈B²≥c A², all quantities polynomial-height, and t much smaller than q. In particular ql−t cannot vanish on an occupied pair: l is an integer unit mod t and q>t in the actual dyads.

## 2. Exact pointwise cap by a short dual direction

Consider the integer lattice
    Lambda={(u,v)∈Z² : uz+v≡0 (mod t)}.
Its determinant is exactly t. Apply the elementary two-dimensional Minkowski theorem to the centered rectangle
    |u|≤C0 sqrt(t L_*/A),    |v|≤C0 sqrt(t A/L_*),
with a sufficiently large fixed constant C0; its area is greater than four times the lattice determinant. This gives a nonzero lattice vector (u,v). Since J_t=L_*/t is smaller than A by a fixed power,
    |u|≤C0 t sqrt(J_t/A)<t
for sufficiently large X. If v=0, the unit property of z would imply t|u, hence u=0, a contradiction. Thus v≠0. We do not need gcd(u,v)=1.

For every counted (a,l), the relation a≡z l mod t implies
    D=(u a+v l)/t∈Z.
As a and l vary through their fixed intervals, D belongs to an interval of length
    O((|u|A+|v|L_*)/t)=O(sqrt(A J_t)).
This statement is independent of the centers of the intervals. Also from a|ql−t,
    v(ql−t)=t(qD−v)−q u a,
and gcd(a,t)=1, so
    a | qD−v.
The right side is nonzero on the actual q dyad: q≈A² or larger, whereas |v|≪sqrt(A/J_t)≤O(sqrt A), and v≠0. If qD=v with integer D, this would imply D=0 and v=0. It has polynomial height. For each D there are divisor-many possible positive a, and then l=(tD−u a)/v is uniquely determined if integral. Thus
    F_{t,z}(q)≪_epsilon X^epsilon (1+sqrt(A J_t)).
No primality or coprimality of the moduli a with each other is required.

The pointwise low-frequency estimate of the earlier note is |F_low(q)|≪X^epsilon J_t. Therefore at J_t≤A,
    |F_high(q)|≪X^epsilon sqrt(A J_t).
For Q≈A² this is exactly the scale (Q J_t²)^(1/4) of a single-term contribution to the desired fourth moment. Hence no one q can give a power-sized counterexample to F4 on the actual dyadic ranges. The unconditional variance combined with this bound still gives only
    Σ_{q≈Q}|F_high(q)|⁴≪X^epsilon Q A J_t²,
not the desired removal of the factor A.

A scope caution: if one allowed a q interval containing small q=t rather than the actual q≈B², the relation ql−t=0 at l=1 would give all a≡z mod t, making a spike of size A/t. That can violate the formally unrestricted F4 for some parameters. It is not a counterexample in the actual positive dyadic q range, and is not claimed as one.

## 3. Exact pair identity and the actual sampling chart

For two counted pairs (a_i,l_i), i=1,2, define integers
    n_i=(q l_i−t)/a_i.
Since a_i≡z l_i mod t and l_i is a unit mod t, we have
    n_i≡q z^(-1) mod t.
Define
    Delta=(l_1 a_2−l_2 a_1)/t,  j=(n_1−n_2)/t.
Both are integers. Multiply the defining equations crosswise to obtain
    q Delta=a_2−a_1+a_1 a_2 j,
    (j a_1+1)(j a_2−1)=j q Delta−1.
If j=0, then q Delta=a_2−a_1 and |a_2−a_1|<q, so Delta=0, a_1=a_2, and then l_1=l_2: only the diagonal. For j≠0, jq Delta−1 is a nonzero polynomial-height integer. Hence fixing q,j,Delta permits divisor-many ordered a_1,a_2, and the original l_i congruences determine at most O(1) l_i in the actual L_*≪A t interval. Conversely, fixing a_1,a_2,j determines divisor-many q by q|a_2−a_1+a_1a_2 j; this integer is nonzero for j≠0 and a_i≈A, and Delta is then determined.

On the actual witness sample q=bc, s=b+c, z=s w^(-1) mod t, with w b²≡t mod s and gcd(t,a_i q s w)=1 as in the witness construction, the pair identities are also exactly the m-only pair identities. Put
    n0=(q w+t)/s∈Z,
    h_i=(s l_i−a_i w)/t∈Z,
    m_i=(n_i−n0)/t∈Z.
The first integrality uses q=bc≡−b² mod s; the second is the z congruence; the third uses n_i≡q z^(-1)≡q w/s mod t and gcd(s,t)=1. A substitution gives
    q h_i=(a_i m_i+1)s+a_i,
    Delta=(a_2 h_1−a_1 h_2)/s,
    j=m_1−m_2.
Thus every counted F-pair on the actual witness sample supplies integer relaxed m-only labels, although their positivity and exact dyadic bounds need not hold after enlarging I_y; imposing those conditions only reduces the count.

The natural unresolved positive target suggested by the actual sampling is
    Σ_{(t,q,z) in W_ell} F_{t,z}(q)²
       ≪X^epsilon B² J²/ell²
with J=AM/B² and the witness annulus ell and subpower multiplicities of the earlier note. Since |W_ell|≪X^epsilon B² ell², Cauchy would then yield the desired O(X^epsilon B² J)=O(X^epsilon AM) relaxed total. This target is weaker in scope than the uniform signed F4, but the pair factorization above alone does not establish it: Delta and j still have wide ranges, and using only one divisor recovery loses their remaining entropy.
