Independent AI cross-audit: passed on secant map, norm identities and large-|Q3| finite recovery. The large-|Q3| range and outside-hard denominator example are explicitly scoped. No aggregate close-k bound or global exponent improvement is claimed.

# Secant reflection and finite pair rigidity in the relaxed high-digit count

Status: the complete secant algebra and large-|Q3| lattice rigidity below have been independently audited and passed by the arithmetic lane. This is a conditional-use structural theorem for the relaxed count R(q,s), not a bound on its full second moment P_D/E2. The aggregate number of admissible d labels remains open. External human review remains pending.

## 1. Pair setup and explicit third point

Fix positive coprime integers q,s, with q>1. Use the relaxed high-digit equation
    h(q+a s)=(1+a²k)s+a,
    m=ak-h.
For two solutions (a_i,k_i,h_i), i=1,2, assume a_i>0, a_1≠a_2, and k_1≠k_2. Define
    δ=a_1−a_2, κ=k_1−k_2, d=m_1−m_2,
    t_i=1+a_i² k_i,
    D_h=h_1(a_2 h_2−t_2)−h_2(a_1 h_1−t_1).
The original pair identities give s D_h=a_2 h_1−a_1 h_2 and q D_h=a_1 a_2 d−δ.

Consider the affine line through the two points in (a,k,h)-space:
    h(a)=αa+β, k(a)=γa+η,
    α=(h_1−h_2)/δ, β=−s D_h/δ,
    γ=κ/δ, η=(a_1 k_2−a_2 k_1)/δ.
Its intersection polynomial with the relaxed cubic surface is
    F(a)=(q+a s)(αa+β)−s(1+a²(γa+η))−a
        =−sγ a³+s(α−η)a²+(qα+sβ−1)a+qβ−s.
The leading coefficient is nonzero. It has roots a_1,a_2 and a third rational root a_3, including multiplicities. Since
    α−η=((a_1+a_2)κ−d)/δ,
Vieta gives
    a_3=−d/κ.

Write
    A_3=−d,
    K_3=h_1−h_2−(a_1+a_2)κ=δ k_1−κa_1−d,
    H_3=−d(h_1−h_2)−κ s D_h.
Then the third point has k_3=K_3/δ, h_3=H_3/(δκ), and satisfies exactly
    Q_3 H_3=(A_3²K_3+δκ²)s+δκ A_3,                 (1)
where Q_3=κq+A_3s=κq−ds. In our close-difference application |κ|≤D≪s; Q_3 cannot vanish, since Q_3=0 and (q,s)=1 imply s|κ.

This is a rational secant reflection on the relaxed cubic, not an integral descent. The third point may be negative and its k/h denominators may retain the large factor |δ|. In the adjacent ray of the pair problem, if |d|~M and |κ|B=o(M), then |a_3|~M/|κ| is much larger than A and B. Its rational denominator divides |κ|; its k/h denominators are not controlled by |κ| alone.

## 2. Eliminate the third h-coordinate and recover δ by a quadratic norm

Let S=a_1+a_2, P=a_1a_2=(S²−δ²)/4. Since α=k_3+γ S, comparing the linear coefficient of F with the product of its three roots gives
    sγ P+qγ S+(q−s a_3)k_3+s h_3−1=0.
Multiply by δκ:
    sκ²P+qκ²S+(κq−A_3s)K_3+sH_3−δκ=0.        (2)
Multiply (2) by Q_3 and substitute (1). The A_3²s²K_3 terms cancel, as do the δκA_3s terms. After division by κ² the result is
    q²K_3=δ(q−s²)−Q_3(sP+qS).                  (3)
With Y=sS+2q, equation (3) is equivalent to
    Q_3(Y²−4q²−s²δ²)=4s[δ(q−s²)−q²K_3].
Complete the square:
    (Q_3 s δ+2(q−s²))²−(Q_3 Y)²
      =4[(q−s²)²−Q_3²q²+Q_3s q²K_3].           (4)
The right-hand side is nonzero: after division by 4, its last two terms are divisible by q², whereas (q−s²)² is coprime to q because (q,s)=1 and q>1.

Thus, for fixed q,s,d,κ,K_3 with Q_3≠0, factoring the difference of squares in (4) gives O_ε(X^ε) possible integer values of δ,Y, all heights polynomial in X. Recover S=(Y−2q)/s, a_i=(S±δ)/2, and
    k_i=(K_3+κ a_i−A_3)/δ.
Each h_i is then determined by the relaxed equation. This is a uniform finite multiplicity theorem with δ eliminated from the labels. It does not yet eliminate K_3 or count d-support.

## 3. Large-|Q_3| lattice rigidity eliminates K_3 as well

Use the dyadic scales of the relaxed pair problem:
    a_i~A, q~B², s~B, k_i~K=M/A,
    h_i≪H=AM/B, ρ=A/B,
and 1≤|κ|≤D. Suppose A D≪H, as is the case if D≪Kρ. Then
    |δ|≪A, |K_3|≪H+A D≪H.
All implied constants in these fixed dyadic boxes can be chosen absolutely.

For fixed q,s,d,κ and Q_3≠0, equation (3) implies the rank-two integer lattice
    L={(δ,K): q²K−(q−s²)δ≡0 (mod Q_3)}.
Since gcd(q²,q−s²)=1, the homomorphism from Z² to Z/|Q_3| defined by the left side is onto; hence L has covolume exactly |Q_3|.

Assume |Q_3|>C A H for a sufficiently large fixed constant C dominating the bounding rectangle constants. Any two candidate vectors (δ,K_3) in that rectangle have determinant of absolute value at most C A H, whereas a nonzero determinant of two lattice vectors is a multiple of |Q_3|. Hence all candidates lie in a single rational line through the origin. If none exists the count is zero. Otherwise choose the primitive generator (δ_0,K_0) of the rank-one lattice L intersected with that line; δ_0≠0, and its coordinates have polynomial height since a nonzero candidate does. Each candidate is j(δ_0,K_0) for an integer j.

Set
    C_0=[δ_0(q−s²)−q²K_0]/Q_3∈Z.
By (3), sP+qS=j C_0. Consequently
    Y²=s²δ_0² j²+4s C_0 j+4q².
A second completion of squares gives
    (s²δ_0² j+2s C_0)^2−(sδ_0 Y)^2
       =4s²(C_0²−δ_0²q²).                     (5)
If the right side is nonzero, divisor-many factorizations give divisor-many j,Y, and hence δ,K_3 and the original ordered pair. If it vanishes, C_0=±δ_0 q, and the preceding expression for Y² becomes (sδ_0j±2q)^2. But the two positive original a_i imply S>|δ|=|δ_0j| and consequently
    Y=sS+2q>s|δ_0j|+2q≥|sδ_0j±2q|,
a contradiction. No degenerate zero-product branch survives.

This proves:

**Large-secant rigidity.** For fixed positive coprime q,s, fixed d and nonzero κ with |κ|<s, in the above boxes with A D≪H and |κq−ds|>C A H, there are O_ε(X^ε) ordered pairs of distinct triples of R(q,s) having these exact m- and k-differences. Neither δ nor K_3 needs to be specified. The proof allows all signs and retains no statistical assumption.

On the adjacent endpoint ray A=T^(3−δ_box), B~T³, M=T^(4+δ_box/3), K=T^(1+4δ_box/3), with fixed δ_box>0, this hypothesis holds for |d|~M and |κ|B=o(M): then |Q_3|~MB and A H/(MB)~ρ²→0. At the perfectly balanced ray ρ~1, the required strict large constant need not occur. Small d or near cancellation κq≈ds are not covered by this rank collapse.

## 4. Scope and the remaining obstacle

The two norm identities give genuine secant reflection and finite recovery. They do not control how many d values arise in a fixed (q,s,κ) fiber, nor their average over the relaxed sample. The support condition (3) itself is again an arithmetic divisibility incidence; summing over all arbitrary d labels would not save the required power of K. Therefore no bound for the close pair moment P_D, E2, or the endpoint follows from this note alone.

For perspective on the denominator obstruction, outside the hard boxes take q=s=1. Let δ=a_1−a_2 be an arbitrarily large prime coprime to a_2(a_2+1)(a_2+2), choose a_1,a_2 so that gcd(a_1+1,a_2+1)=1, and by CRT choose k_1≡0 mod a_1+1, k_2=k_1−1≡0 mod a_2+1, both positive. Then h_i=a_i²(k_i/(a_i+1))+1 are integral solutions. Here κ=1 and K_3≡−a_2(a_2+2)/(a_2+1) mod δ, which is a unit modulo δ. Thus the reduced denominator of the rational third k_3=K_3/δ is exactly δ. This is a counterexample to automatic algebraic cancellation of the δ denominator, not a counterexample in the hard dyadic boxes and not an obstruction to the count conjecture. The rigorous large-secant rigidity of Section 3 bypasses, rather than assumes away, this denominator issue.
