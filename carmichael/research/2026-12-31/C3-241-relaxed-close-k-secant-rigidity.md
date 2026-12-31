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


---

# Uniform affine-lattice extension of the relaxed high-digit secant multiplicity

Internal proof supplement, December 31, 2026. This extends the secant calculation of the geometry lane. It is a fixed-label multiplicity theorem, not a proof of the relaxed second-moment target.

## Setting and statement

Fix positive integers q approximately B^2 and s approximately B with gcd(q,s)=1. Work in the relaxed exact high-digit box
    a approximately A, k approximately K, h>0,
    h(q+a s)=(1+a^2 k)s+a, gcd(a,q)=1,
where A is at most a fixed multiple of B, M=AK, H approximately A^2 K/B bounds h, and K is much smaller than q. Write m=ak-h. In the hard ranges m is positive, as is immediate from
    m=(a q k-s-a)/(q+a s).
All integer heights are polynomial in X. Consider ordered distinct pairs of solutions sharing q,s with distinct a and distinct k. Put
    delta=a1-a2,
    kappa=k1-k2,
    d=m1-m2,
    K3=h1-h2-(a1+a2)kappa,
    Q3=kappa q-d s.
Fix q,s,d,kappa. We restrict to |kappa| at most a fixed multiple of H/A, so |K3| is O(H). This includes the short-k-difference ranges in the newmethod lemma. Assume Q3 nonzero (automatic for 0<|kappa|<s, since gcd(q,s)=1).

Then the number of ordered pairs with these fixed labels is
    O_epsilon(X^epsilon (1+ A H/|Q3|)).
In particular this includes the previously proved divisor-many bound for |Q3| much greater than A H, and also works if the two-dimensional lattice has many parallel lines.

## Exact geometry of the secant

Put F(a,k,h)=h(q+a s)-(1+a^2 k)s-a. Since delta is nonzero, on the secant line through the two solution points write
    k(a)=w a+z, h(a)=u a+v, w=kappa/delta.
The cubic along this line is
    -s w a^3+s(u-z)a^2+(q u+s v-1)a+q v-s.
Its third (possibly coincident) root a3, by Vieta, equals -d/kappa, and
    k(a3)=K3/delta.
For completeness, the root sum gives
    kappa(a1+a2+a3)=h1-h2-a1 k2+a2 k1,
which yields a3=-d/kappa after subtracting kappa(a1+a2). Evaluation of k at this root gives the stated K3/delta.

The constant and linear coefficient identities from the factored cubic are
    q v-s=s w a1 a2 a3,
    q u+s v-1=-s w[a1 a2+(a1+a2)a3].
Using u=k(a3)+w(a1+a2) and eliminating v yields
    q^2 k(a3)=q-s^2-w(q+s a3)[q(a1+a2)+s a1 a2].
Consequently
    q^2 K3=delta(q-s^2)-Q3[q(a1+a2)+s a1 a2].             (1)

The integer pair (delta,K3) belongs to the lattice
    Lambda={(x,y) in Z^2:q^2 y-(q-s^2)x=0 mod Q3}.
Its determinant is |Q3|, since gcd(q^2,q-s^2)=1. Define the integer linear functional on Lambda
    C(x,y)=((q-s^2)x-q^2 y)/Q3.
For a candidate pair C=C(delta,K3)=q(a1+a2)+s a1 a2. Thus, for the positive integer Y=s(a1+a2)+2q,
    Y^2=s^2 delta^2+4s C+4q^2.                            (2)
In particular Y>2q+s|delta|.

## Affine lattice line decomposition

Scale the two coordinates by A and H respectively. The candidate box is then contained in a fixed-radius ball; the scaled lattice covolume equals |Q3|/(AH). If it contains no nonzero lattice point there is nothing to count because delta is nonzero. Otherwise choose a shortest nonzero vector of the scaled lattice, and let (delta0,K0) denote its unscaled vector. The shortest vector is primitive as a vector of the lattice and its scaled length is O(1).

Every affine lattice line parallel to this vector consists of an anchor (delta_b,K_b) plus integer multiples j(delta0,K0). The perpendicular distance between distinct such lines is at least the scaled covolume divided by the scaled length of the shortest vector: the area formed by their displacement and this primitive vector is a nonzero integer multiple of that covolume. It follows that at most O(1+AH/|Q3|) of these lines intersect the fixed-radius candidate ball. On each line anchors may be chosen within the candidate box if it contains a candidate. Thus all anchor and direction coordinates, and their C values, have polynomial height.

We now count divisor-many pairs on each line, including vertical and zero-norm degeneracies.

## Nonvertical lines

Suppose delta0 is nonzero. Set C_b=C(delta_b,K_b), C0=C(delta0,K0); both are integers. As delta=delta_b+j delta0 and C=C_b+j C0, equation (2) gives the exact completion
    (s^2 delta0 delta+2s C0)^2-(s delta0 Y)^2
      =4s^2[C0^2-delta0^2 q^2+s delta0(delta_b C0-delta0 C_b)].    (3)

If the right hand side is nonzero, factor the difference of two integer squares. Polynomial-height divisor counting gives O_epsilon(X^epsilon) possible values of the two completed coordinates, hence of delta,Y. This determines the ordered a1,a2 uniquely. For each fixed a_i,q,s there is at most one k_i in the dyadic K interval: two values differ by a multiple of q+a_i s, since gcd(a_i^2 s,q+a_i s)=1. Then h_i is unique.

If the right side of (3) is zero, then
    Y=|s delta+2 C0/delta0|.
For either choice of sign, substituting Y=s(a1+a2)+2q and delta=a1-a2 fixes one of a1,a2 as a constant. (If the constant is not a positive allowable integer there are no pairs.) Its k,h,m are unique as above. The fixed d and kappa then determine the other m,k. The original normalized equation solves the remaining a uniquely:
    a(k q-m s-1)=m q+s.
The right side is positive in the present ranges, so no vanishing-coefficient ambiguity exists. Thus the zero case contributes at most two possible ordered pairs, one per sign. Unlike the homogeneous line case, it need not be empty.

## Vertical lines and prime-power projection

If delta0=0, delta is fixed and nonzero on this line. We derive another exact congruence without assuming anything about q being squarefree.

The original two normalized equations and the pair determinant identities give
    q D_h=a1 a2 d-delta,
    s D_h=a1 a2 kappa-a2 m1+a1 m2.
Eliminating D_h, with a2=a1-delta and m2=m1-d, yields
    q delta m1=-a1(a1-delta)Q3+q a1 d-s delta.
Using a1 q k1=m1(q+a1 s)+s+a1, multiplication by q delta and cancellation of the factor a1 gives
    q^2 delta k1=N(a1),
    N(x)=[-(x-delta)Q3+q d](q+x s)-s^2 delta+q delta.            (4)
This is a quadratic polynomial of integer coefficients.

For each prime p dividing q let e=v_p(q), and let f be the minimum of 2e and the valuations of every coefficient of N. Since s is a p-adic unit, the coefficient of x^2 implies p^f divides Q3. Expanding the coefficient of x as
    s delta Q3+s q d-q Q3
then implies p^f divides q d. Finally the constant coefficient is
    q delta Q3+q^2 d+(q-s^2)delta,
so p^f divides delta because gcd(q-s^2,q)=1. Therefore the integer
    G=gcd(q^2, all coefficients of N)
divides delta, in particular G<=|delta|.

Division of the congruence N(a1)=0 mod q^2 by G gives a polynomial primitive modulo each prime dividing q^2/G. A primitive polynomial of degree at most two modulo p^E has its roots contained in at most two classes modulo p^{ceil(E/2)}. Indeed, if there were three roots in distinct classes, Lagrange interpolation at these three integer representatives would express every coefficient as a sum of values divisible by p^E divided by pairwise-difference products of valuation at most 2(ceil(E/2)-1)<E. Each such term is p-adically divisible by p; this contradicts primitivity. This proof also covers p=2 and degree less than two.

CRT thus confines a1 to at most 2^{omega(q)} classes modulo
    product_{p|q} p^{ceil((2v_p(q)-v_p(G))/2)}
       >= q/sqrt(G) >= q/sqrt(|delta|) >> A,
where trivial local modulus one is allowed. The last strict power separation holds in the hard boxes because q approximately B^2, |delta| is O(A), and A is at most a constant times B. Therefore the short a1 interval contains at most O_epsilon(X^epsilon) possibilities. Each determines a2 and then k_i,h_i uniquely as before. This handles the vertical case without using any factorization assumption on q.

Combining this count per affine line with the lattice-line bound proves the theorem.

## Scope and remaining issue

The new multiplicity loses only the natural area-to-determinant ratio 1+AH/|Q3| and is valid at comparable or small nonzero Q3, whereas the original homogeneous-line argument required a sufficiently large constant separation |Q3|>C AH.

This does not presently bound the total support in d or the near-k pair aggregate P_D. For fixed q,s,kappa, summing the multiplicity over |d|=O(M) gives only
    O_epsilon(X^epsilon [M+(AH/s) log(2M)+AH/dist(kappa q,s Z)]),
when 0<|kappa|<s. The nonzero distance term is well defined by the unit mask. This bound alone is much too large to improve the elementary close-pair sum MB D. No endpoint or fixed-power aggregate saving follows without a further arithmetic constraint on which d are occupied.
