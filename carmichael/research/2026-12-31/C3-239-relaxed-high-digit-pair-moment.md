Independent AI cross-audit: passed on exact high-digit relaxed count, crude mean and maximum, hard-box scale transfer and close-k high-fiber pigeonhole reduction. The remaining close-k collision estimate is OPEN; this is not an endpoint proof.

# An uncentered high-digit second-moment alternative to the full m-only fourth moment

This is an exact conditional transfer, not a proof of its remaining pair estimate. It keeps the actual integer k but drops the square-discriminant/factor-pair relation q = bc, s = b+c in an outer auxiliary average.

## 1. The relaxed auxiliary count

Work in dyadic boxes a ~ A, b ~ B, c ~ C with C ~ B, A ≲ B, m ~ M, k ~ K = M/A. Write Q0 = BC ~ B² and ρ = A/B. All box parameters and integer heights are polynomial in X. In the hard neighborhoods under consideration K grows by a fixed positive power of X and K ≪ Q0.

For each pair of positive integers q ~ Q0, s ~ B with gcd(q,s)=1, define R(q,s) as the number of integer triples (a,k,h), with a ~ A, k ~ K, h > 0, gcd(a,q)=1, satisfying

    h(q+a s) = (1+a² k)s+a.                                      (1)

One may retain the actual m = ak-h interval as an additional restriction; every estimate below remains valid. Equation (1) implies h ≪ A²K/B ≍ AM/B = H in these boxes. In particular m has size O(M) even if the positive dyadic m restriction is dropped.

For an actual normalized C3 triple put q=bc and s=b+c. Pairwise coprimality gives the two stated unit masks and the complete equation gives (1). Conversely (q,s) determines the ordered b,c, when they exist, by the roots of x²-sx+q. Thus the true sample consists of O(BC)=O(Q0) labels, with multiplicity at most two if the order is not fixed. We do not assume that an arbitrary relaxed (q,s) has such roots.

## 2. Two elementary unconditional bounds

First, for every fixed a,k,s, the integer h divides (1+a²k)s+a, a nonzero positive integer of polynomial height. Each choice of h determines q. The divisor bound yields

    Σ_(q,s) R(q,s) ≪_ε X^ε A K B = X^ε MB.                       (2)

Second, for a fixed q,s,k let Q_a=q+a s. Multiplication of the right hand side of (1) by s, and reduction modulo Q_a, using a s ≡ -q, gives

    Q_a | kq²+s²-q.                                              (3)

The right hand side is positive and has polynomial height. Conversely (3) suffices for (1) to have integer h, because gcd(Q_a,s)=1. Each divisor Q_a determines a and then h. There are O_ε(X^ε) solutions per fixed q,s,k, uniformly over all relaxed pairs. Hence

    R(q,s) ≪_ε X^ε K,
    E₂ := Σ_(q,s) R(q,s)² ≪_ε X^ε KMB = X^ε M²/ρ.                (4)

Also, for fixed q,s,a, there is at most one k in a box of length O(K), once the height is sufficiently large: two such k values would differ by a multiple of Q_a, since gcd(a²s,Q_a)=1 by the unit masks. Here K ≪ Q_a. Equal-k ordered pairs contribute only O_ε(X^ε MB) to E₂ by (2)-(3). Thus only pairs of distinct a and distinct k require new work.

## 3. Exact conditional transfer by the true factor-pair sample

By Cauchy-Schwarz on the actual set of O(Q0) sample labels,

    C_box ≪ (Q0 E₂)^{1/2}.

Consequently the sufficient relaxed high-digit second moment is

    E₂ ≪_ε X^ε M² A^{2/3} (BC)^(-1/3)
       ≍ X^ε M² ρ^{2/3}.                                       (5)

This gives exactly C_box ≪_ε X^ε M(ABC)^{1/3}. On the adjacent endpoint ray

    A=T^(3-δ), B~C=T³, M=T^(4+δ/3), K=T^(1+4δ/3),

the target in (5) is T⁸ and the resulting bound is T⁷. The crude bound (4) is T^(8+5δ/3); it suffices at δ=0 but not for fixed δ>0. In particular a power saving

    E₂ ≪_ε X^ε MB K^(1-η)                                      (6)

is sufficient on that ray whenever η(1+4δ/3) ≥ 5δ/3 (strict inequality gives a strict margin at fixed δ). Unlike the m-only fourth-moment route, (6) needs only a fixed small power saving over the crude multiplicity K for arbitrarily small positive δ. At the historical T35 box (A,B,C,M,K)=(T⁴,T⁵,T⁵,T⁷,T³), the target is T^(40/3), and (6) would require η≥5/9. These are exact conditional power comparisons, not a proof of a global range or of an endpoint iteration.

## 4. It is enough to save on short k-difference collisions

Here is a more localized *arithmetic input*, not a deletion of a restricted tuple sector. It controls the full high-multiplicity tail by pigeonholing the k labels.

Fix 0<γ<1 and put D=K^γ. Let P_D count ordered pairs of distinct triples in a common relaxed (q,s) fiber with 1≤|k₁-k₂|≤C D, where C is a fixed constant allowing the dyadic box width. Suppose for some fixed η>0 one can prove

    P_D ≪_ε X^ε MB D K^(-η).                                   (7)

Then the entire second moment satisfies (6) with saving min(η,γ/2), up to X^ε factors.

Indeed, partition the k box into O(K/D) intervals of length D. In a fiber of size R, the number of ordered pairs in the same interval is at least cR²D/K. Pairs with the very same k account for at most R T_ε, where T_ε ≪ X^ε is the uniform bound from (3). For R≥K^(1-γ/2), the former dominates the latter after choosing ε sufficiently small, since K is a fixed positive power of X. Therefore the sum of R² over all such high fibers is ≪(K/D) P_D. The low fibers contribute at most K^(1-γ/2) ΣR by (2). Combining proves the assertion. In particular an improvement over the trivial close-pair bound MB D by any fixed power of K, for some positive γ, is meaningful here; there is no assumption that close collisions are uniformly distributed.

## 5. Exact offdiagonal arithmetic identities

For two solutions in a common relaxed (q,s) fiber write a_i,k_i,h_i, t_i=1+a_i² k_i, Q_i=q+a_i s, δ_a=a₁-a₂, κ=k₁-k₂. Under the masks gcd(Q_i,s)=gcd(Q_i,q)=1. From Q_i | k_i q²+s²-q:

    gcd(Q₁,Q₂) | gcd(a₁-a₂,k₁-k₂).

Indeed Q₁-Q₂=δ_a s, and the difference of the two right hand sides is κ q². This holds for composite parameters and shows why a short-k-difference pair has small common denominator factor.

Define

    D_h = h₁(a₂h₂-t₂) - h₂(a₁h₁-t₁).

The two exact linear equations h_i q+(a_i h_i-t_i)s=a_i imply

    s D_h = a₂h₁-a₁h₂,
    q D_h = a₁a₂(h₂-h₁)+a₂t₁-a₁t₂.

Thus |D_h| ≪ AH/B = AJ with J=AM/B², and

    (δ_a h₁-t₁)(δ_a h₂+t₂) = -t₁t₂-δ_a D_h.

Equivalently, with m_i=a_i k_i-h_i and d=m₁-m₂,

    q D_h = a₁a₂ d - δ_a.

For distinct a the determinant is necessarily nonzero: if D_h=0 then a₁a₂d=δ_a, impossible because d is an integer and 0<|δ_a|<a₁a₂. Thus the formulas determine q,s rationally from the four coefficient labels and h₁,h₂. The seemingly natural elimination of h_i modulo D_h cancels identically, so these identities alone do not show that D_h divides any nonzero polynomial depending only on (a₁,a₂,k₁,k₂). No generic independence of the nearly coprime Q_i is used.

There is currently no proof of (5), (6) or (7). The square-discriminant condition has been used only in the cardinality and injectivity of the genuine outer sample, not replaced by a statistical assumption.