Independent AI cross-audit: passed on the second moment, actual skew witness transfer, exact complete-period fourth diagonal, and truncated finite-interval fourth moment. The full finite-interval F4 estimate is an explicit OPEN target, not a proof of the endpoint.

# Centered variance for the cyclic divisor average and a sufficient fourth moment

Internal note, 31 December 2026. The variance theorem below is unconditional. The stated fourth moment is an open target, not a claim. Its conditional transfer includes the actual rational-witness sampling and the skew/unit-witness issues.

Use the m-only congruence and exact notation from c3-m-only-carry-low-rational-pruning.md: a~A, b,c~B, m~M, pairwise coprime a,b,c, q=bc, s=b+c, p=am+1, and q|(p s+a). Define h=(p s+a)/q~AM/B. In the hard boxes A≲B, B≪M≪B², J=AM/B²≥1. All parameters and integers have polynomial height in X. Put
    V=B/sqrt(M), W=sqrt(M), rho=A/B,
    L0=rho W=J V.
Thus VW=B and L0/V=J. Constants in fixed dyadic ranges are harmless.

## 1. A shifted divisor count with fixed small modulus

Fix a positive integer t, a unit z modulo t, and a fixed y-interval I_y of length O(L_*) (it may be symmetric about zero). Set J_t=L_*/t≥1. Define
    F_{t,z}(q) = sum over a~A, gcd(a,t)=1
        sum over l in I_y, gcd(l,a)=1, l≡a z^(-1) (mod t)
        1_{q l≡t (mod a)}.
We only need q in a fixed interval of length O(Q), with Q~B²≥c A². No coprimality between q and t is needed for this upper-bound function (the sampled actual tuples will be units).

For each a the inner l-set is denoted I_a. It has O(J_t) integers in one residue class modulo t, with the a-unit mask. Let 
    F_a(q)=(1/a) sum_{r mod a} sum_{l in I_a} e(r(q−t l^(-1))/a).
This is exactly its contribution to F. For each d|a let F_{a,d}^{prim} be the part whose reduced additive denominator is exactly d; d=1 includes the mean. For e|a, the projection onto all reduced frequencies dividing e is
    P_{a,e}(q)=(e/a) #{l in I_a: q≡t l^(-1) (mod e)}.
If q is not a unit modulo e the count is zero; otherwise l is in one residue modulo e, and one modulo t, with gcd(e,t)=1. Hence
    0≤P_{a,e}(q)≪ J_t/a+e/a.
By Möbius inversion over e|d,
    |F_{a,d}^{prim}(q)|≪ X^ε (J_t+d)/a.
Summing over a~A divisible by d costs O(1/d) instead of 1/a. Therefore, for D0=max(1,J_t) (round harmlessly; if D0 exceeds the maximum denominator, all terms are low),
    |F_low(q)|:=|sum_{a} sum_{d|a,d≤D0} F_{a,d}^{prim}(q)|
       ≪_ε X^ε (J_t+D0) ≪_ε X^ε J_t.
This bound is pointwise. It does not assume low-denominator contributions are a constant mean, which would be false in general.

## 2. Unconditional centered second moment

For primitive r modulo d, aggregate the Fourier coefficient of e(r q/d) as
    G_{d,r}=sum_{a~A,d|a} (1/a) sum_{l in I_a} e(−r t l^(-1)/d).
The inverse here is legitimate since gcd(l,a)=1. Cauchy over the O(A/d) values of a and Parseval over all residues r modulo d give
    sum_{r mod d, gcd(r,d)=1}|G_{d,r}|²
      ≪ (A/d) sum_{a~A,d|a} (1/a²) · d ·
                 #{l,l' in I_a : l≡l' (mod d)}
      ≪ J_t/d+J_t²/d².
Indeed multiplication by t permutes residues modulo d, and l↦l^(-1) is injective on units. The l-set lies in a single progression of step t with length O(J_t), and gcd(d,t)=1, so the pair count is O(J_t+J_t²/d). This estimate also accommodates d near A, since the occupied a range has O(A/d) elements.

Consequently
    sum_{d>D0} sum_{r mod d}^* |G_{d,r}|² ≪ X^ε J_t.
Define F_high=F−F_low using this exact Fourier split. Reduced fractions r/d with d≤O(A) have separation at least a constant times A^(-2) on the circle. The ordinary additive large sieve on the q interval of length O(Q) thus proves the variance theorem
    sum_{q~Q}|F_high(q)|² ≪_ε X^ε (Q+A²)J_t ≪_ε X^ε Q J_t.      (V)
This theorem is unconditional, for every fixed t,z and all indicated composite or prime a. It applies to an arbitrary fixed interval for l, not to an l cutoff depending on q or a. Enlarging the l-range to a uniform interval is sufficient for the application.

## 3. Sufficient fourth moment (open)

The precise stronger target is the centered bound
    sum_{q~Q}|F_high(q)|^4 ≪_ε X^ε Q J_t²,                         (F4)
uniformly in the indicated t,z,L_* and ranges. Even a suitable joint average version over t,z with the same summed right side would suffice below.

The ordinary argument that squares a Fourier polynomial does NOT prove (F4): pair sums of reduced frequencies can have denominators O(A²), with spacing only O(A^(-4)). Their large sieve on Q~A² can therefore lose A². An exact diagonal/orthogonal calculation over a complete common period is not an estimate on this finite q interval. Nor is (F4) assumed to follow from (V).

## 4. Actual witness reduction, including skew lattices and units

Let B_s=[b^(-2)]_s. The integer lattice
    Lambda_s={(t,w) in Z² : w≡t B_s (mod s)}
has determinant s. In the weighted max norm max(|t|/V,|w|/W) its successive minima satisfy lambda_1 lambda_2~1, since VW=B~s. A reduced integer basis has both weighted norms O(1/lambda_1); this follows from the usual two-dimensional successive-minimum/basis theorem. The weighted norm may equivalently be replaced by the Euclidean norm after diagonal scaling.

For a dyadic annulus lambda_1~ell, with ell bounded above by a constant, there are
    O_ε(X^ε B² ell²)
possible b,c pairs. Indeed a shortest nonzero vector has |t|≪ell V, |w|≪ell W. These coordinates are strictly less than s in magnitude in the hard ranges, so neither is zero (B_s is a unit). For each s and nonzero t<s, writing g=gcd(t,s), the residues t B_s mod s that admit a nonzero signed representative w of size O(ell W) are nonzero multiples of g. There are O(ell W/g) such residues, each with g preimages B_s. The inverse-square equation for b has only X^ε unit roots per possible B_s and boundedly many lifts. Thus the witness count is O(X^ε B·ell V·ell W)=O(X^ε B² ell²), including all gcd(t,s) possibilities. If either coordinate bound is less than 1 there are simply no vectors; constants do not create a zero-residue term.

Extremely skew pairs lambda_1≲ell0, ell0=V^(-1/3) X^(-eta) for fixed small eta>0, are already negligible below AM by the low-rational theorem: take V0≈ell0 V and E≈ell0 W/B=ell0/V, giving a bound O(X^ε B² ell0²(1+ell0 L0)), whose ratio to AM=B² J is O(X^ε(ell0²/J+V ell0³)). The eta margin is chosen before epsilon.

For the remaining annulus ell≥c ell0 choose one basis per b,c, independently of a,m. Its coordinates satisfy |t_i|≪V/ell, |w_i|≪W/ell. Since its determinant has magnitude s~VW, one |t_i| is at least c V ell; relabel this vector as the second. Orient the two basis vectors independently so t_1≥0 and t_2>0 (t_1 may be zero). The projection of Lambda_s onto the t-axis is all Z, so gcd(t_1,t_2)=1.

For each actual tuple we can choose a primitive combination (t,w)=(t_1,w_1)+r(t_2,w_2) that avoids all prime factors of a q s in t, with r in a positive interval [R,2R] of subpower length. To see this explicitly, primes dividing t_2 do not divide t_1 and impose no restriction; every other prime dividing a q s forbids one residue of r. Inclusion-exclusion over the distinct bad primes gives at least
    R product_{bad p}(1−1/p) − 2^{omega(a q s)}
admissible integers. Because a q s has polynomial height, for any fixed eps1>0 the product is ≥X^(−eps1) up to a fixed constant and 2^omega≤X^eps1 up to a fixed constant. Taking R=ceil(X^(3 eps1)) gives a positive count for sufficiently large X. This is a constructive Jacobsthal-type subpower bound. The coefficient pair (1,r) is primitive in the fixed integer basis. Taking R≥2 ensures |t|≥c V ell as well as |t|≪X^(O(eps1))V/ell; flip both signs if necessary to make t>0. Also |w|≪X^(O(eps1))W/ell. Throughout ell≥ell0, the upper coordinate bounds are still o(s) in the balanced/adjacent and historical boxes, for sufficiently small fixed eta,eps1. At adjacency V=T^(1−delta/6),W=T^(2+delta/6),s~T³, so even V^(4/3) and W V^(1/3) have fixed power margin.

Writing w=t B_s−u s, the integral coordinate change (t,w)↔(t,u) is an isomorphism of Lambda_s with Z². Thus gcd(t,u)=1. Also gcd(t,a q s)=1 by construction, whence gcd(t,w)=1. The number of candidate witnesses per fixed b,c is only X^eps; one may union over the indicated finite interval of r without choosing it independently of a.

Let
    l=(a w+h t)/s.
This is integral: h q≡a mod s and q≡−b² mod s imply h t+a w≡0 mod s. Also q l≡t mod a, using qh=p s+a and q w+t divisible by s. The exact low-rational labels show l s≡a w mod t. Therefore z=s w^(-1) mod t is a unit, gcd(l,a t)=1, and this actual tuple contributes to F_{t,z}(q). We may enlarge to |l|≪X^eps L0/ell: this follows from h~AM/B and w,t bounds. Uniformly choose L_* of that size. Since t≤X^eps V/ell, we may by harmless enlargement ensure J_t=L_*/t≥1. Conversely the lower bound |t|≥c V ell gives J_t≪X^eps L0/(V ell²). Each fixed (b,c,t,w,a,l) determines h and then m uniquely, since t≠0 and all displayed identities have fixed coefficients.

The total sampled witness multiset over t,q,z on each annulus has size U_ell≪X^eps B² ell². Indeed there are the pair count above times only subpower candidate r. The map (b,c)↦q has divisor-many preimages, and each chosen vector determines z; thus any (t,q,z) occurs with at most subpower multiplicity. This bound is valid for the actual correlated sampling; it does not replace z by arbitrary random residues.

## 5. Consequences of (V) and conditional consequence of (F4)

The low part contributes at most
    X^eps U_ell max J_t ≪ X^eps B² L0/V = X^eps AM
per annulus.

For the high part, sum (V) over t≤X^eps V/ell and unit z modulo t. Since there are at most t such z, the summed second moment is
    ≪ X^eps Q L_* (V/ell) ≪ X^eps Q L0 V/ell².
Cauchy over the sampled witness multiset, using multiplicity X^eps, gives error
    ≪ X^eps sqrt(B² ell² · Q L0 V/ell²)
      ≪ X^eps B² sqrt(L0 V) = X^eps A^(1/2) B².
Here L0 V=rho B=A. This reproduces the T^(15/2) balanced partial, now in a centered divisor formulation.

If (F4) were proved, its sum over t,z would instead be
    ≪ X^eps Q L_*² sum_{t≤X^eps V/ell}1/t
      ≪ X^eps Q L0²/ell².
Hölder over the actual witness multiset would give
    ≪ X^eps (B² ell²)^(3/4)(Q L0²/ell²)^(1/4)
      ≪ X^eps B² sqrt(L0) ell.
Since ell is bounded above and the dyadic annuli are divisor-many, the conditional full relaxed estimate is
    N_m-only ≪ X^eps [AM+B² sqrt(L0)]
              =X^eps [AM+A^(1/2) B^(3/2) M^(1/4)].
On the adjacent endpoint ray A=T^(3−delta), B=T³, M=T^(4+delta/3), the two exponents are 7−2delta/3 and 7−5delta/12, both strictly below T^7. At balance both are T^7. At the historical T35 box the error exponent is 45/4<35/3. Thus the centered fourth moment would be sufficient with genuine gap-adaptive margin. It is not proved here.

The obstacle is the finite-interval fourth moment, not primality, missing second digit, or an arbitrary choice of random witness. The present unconditional contribution is only the variance estimate (V) and its already identified T^(15/2) partial scale.

## 6. Exact complete-period fourth diagonal (proved, not the finite-interval target)

The high coefficients already proved in §2 satisfy, for every d>D0,
    ||G_d||_2² = sum_{r mod d}^* |G_{d,r}|² ≪ X^eps J_t/d,
since D0≥J_t. Here and below ℓ² norms are counting-measure norms on reduced numerators.

We use the following exact additive-relation inequality. Let d_1,...,d_4 be positive integers, L=lcm(d_1,...,d_4), and take arbitrary nonnegative functions f_i on their reduced numerator classes. Fix arbitrary signs eps_i∈{−1,1}. If the relation
    sum_i eps_i r_i/d_i ≡0 (mod1), gcd(r_i,d_i)=1,
has any solution, the largest exponent of every prime among the d_i must occur at least twice. Moreover
    sum over this relation of product_i f_i(r_i)
         ≤ sqrt(d_1 d_2 d_3 d_4)/L · product_i ||f_i||_2.          (E)

Here is a proof preserving arbitrary nonseparable functions across CRT components. For each prime p, write e_i=v_p(d_i), E=max e_i, and use the CRT coordinate u_i=r_i (d_i/p^e_i)^(-1) modulo p^e_i (a singleton when e_i=0). Then r_i/d_i is congruent modulo 1 to the sum of these p-primary fractions u_i/p^e_i. Thus the exact global relation is equivalent to each local relation
    sum_i eps_i p^(E−e_i) u_i≡0 (mod p^E).
If only one e_i=E>0, reduction modulo p would force that unit u_i to be divisible by p, a contradiction.

Otherwise choose two indices attaining E. For fixed residues at the other two indices, the local relation gives a one-to-one map between solutions in the two maximal groups: one maximal residue determines the other. It may not be a unit, which can only decrease the sum. Cauchy on these two variables gives the product of their ℓ² norms. Summing the two remaining variables uses ℓ¹≤p^(e_i/2)ℓ². Therefore the local inequality has constant p^((sum_i e_i−2E)/2).

To tensorize, first fix all CRT components other than the first prime, with their remaining local relations imposed. Apply the preceding inequality to the slices of f_i in that prime, producing the nonnegative functions on the remaining coordinates given by their slice ℓ² norms. These functions need not factor across primes. Apply the same procedure to the next prime, and continue. The last ℓ² norms are the original full norms, since iterating sums of squares commutes. The constants multiply to sqrt(product d_i)/L. This proves (E) for arbitrary functions, not just separable coefficients.

For any active denominator tuple in the high-mode fourth expansion, apply (E) to f_i=|G_{d_i}|, with the two plus and two minus signs from the expansion. The norm bound gives contribution O(X^eps J_t²/L). The max-exponent repetition also implies L²|product_i d_i and hence L≪A². For any fixed L there are at most tau(L)^4 denominator tuples, because each d_i divides L. Therefore the exact zero-frequency coefficient of |F_high|^4 is bounded in absolute value by
    X^eps J_t² sum_{L≲A²} tau(L)^4/L ≪ X^eps J_t².               (D4)
All dyadic/divisor losses are absorbed by X^eps with appropriately smaller input epsilons. Equivalently this proves the normalized fourth moment over any full common period of the rational Fourier polynomial.

This is an exact diagonal theorem. It does not prove (F4) on the q interval of length Q~A²: the full common period can be much larger, and a nonzero rational relation of magnitude O(1/Q) does not satisfy the max-exponent repetition argument. In particular, if a prime attains its maximum in a unique denominator, the combined numerator of that nonzero rational relation in denominator L is a unit modulo that prime; it need not vanish. Such close, nonzero frequency terms remain to be controlled.

## 7. Unconditional finite-interval fourth moment for truncated denominators

The independently audited exact diagonal also gives a genuine finite-interval estimate in a restricted range. Let F_mid be the part of F_high with d≤c sqrt(A) for a fixed positive constant c. In the square polynomial F_mid(q)^2, every reduced frequency is a sum of two primitive fractions whose denominator divides lcm(d_1,d_2)≤O(A). The squared ℓ² norm of its aggregated Fourier coefficients is exactly the complete-period constant term of |F_mid|^4, which is O(X^eps J_t²) by the proof of (D4) restricted to those denominators. Distinct reduced pair frequencies have spacing at least a constant times A^(-2). The ordinary additive large sieve on q~Q therefore gives the unconditional finite-interval bound
    sum_{q~Q}|F_mid(q)|^4 ≪ X^eps (Q+A²) J_t² ≪ X^eps Q J_t².

More generally the same proof applies to the restricted square polynomial formed from any subset of ordered high-denominator pairs with lcm(d_1,d_2)≤O(A). Its aggregated coefficient squared norm is bounded by the absolute exact four-frequency energy used in (D4), even when the retained pairs are not a Cartesian product. This fact can be used to separate that part from the complementary square polynomial by the triangle inequality in L². It does not permit discarding the complementary large-lcm pairs in the full fourth moment.

The unresolved part is the finite-interval energy of the remaining high-denominator pairs, for which pair-frequency denominators may be O(A²). No finite F4 assertion for the full high polynomial follows from the exact diagonal or this restricted cutoff.

## 8. A strictly weaker sufficient sampled variance, after solving the principal t-class term

This refinement of the target uses the actual correlated samples rather than all q,z. It isolates the nonprincipal residue-class dependence.

Since all a,l are units modulo t in F_{t,z}, write the condition a≡z l (mod t) by multiplicative characters:
    F_{t,z}(q)=(1/φ(t)) sum_{ψ mod t} conjugate(ψ(z))
        sum_{a~A, l in I_y, gcd(a,t)=gcd(l,a t)=1}
             ψ(a) conjugate(ψ(l)) 1_{q l≡t (mod a)}.
Let P_t(q) be the principal character term. It is independent of z and equals 1/φ(t) times the same divisor count with the entire l interval and only the unit masks, not the progression modulo t.

Apply the proofs of §§1–2 to this unrestricted l count with the progression step replaced by 1 and length parameter L_* in place of J_t. The proof uses only the fact that the congruence count for any e|a is O(L_*/e+1); removing the t-nonunits only decreases it. Thus the part of P_t cut at additive denominator L_* is pointwise O(X^eps L_*/t)=O(X^eps J_t), and the complementary part has q-variance
    sum_{q~Q}|P_t^{hi,L_*}(q)|² ≪ X^eps Q L_*/t²,
using φ(t)^(-1)≪X^eps/t.

On each actual skew annulus in §4, the witness multiplicity after even dropping z is still X^eps for each (q,t): b,c are divisor-many for q, and each pair had only subpower candidate vectors. Sum the principal high variance over t≥c V ell, with L_*≪X^eps L0/ell. The sum is
    ≪ X^eps Q L0/(V ell²)=X^eps Q J/ell²,
using the elementary bound sum_{t≥cVell}t^(-2)≪1/(Vell) (trivially still valid if Vell<1). Cauchy over the actual O(X^eps B²ell²) sample labels gives principal high contribution O(X^eps B² sqrt(J))=O(X^eps B sqrt(AM))≤O(X^eps AM) because J≥1. The principal low contribution is also O(X^eps AM), as in §5. Thus the principal residue-class term is already harmless on the full actual witness sample; no fourth-moment hypothesis is needed for it.

Define R_{t,z}=F_{t,z}−P_t, containing only nonprincipal t-characters. Its low additive denominators up to J_t are pointwise O(X^eps J_t) by subtracting the corresponding projections. The principal intermediate denominators J_t<d≤L_* are harmless as well, since the principal low bound with cutoff L_* and with cutoff J_t each is O(X^eps J_t). Let R_high=R−its low additive part up to J_t.

A sufficient target genuinely implied by (F4), but asking only about the nonprincipal excess on the actual samples, is the following. Let C_eps X^eps J_t dominate the pointwise bound for the principal intermediate denominators and define
    Exc(q,t,z)=(|R_high(q,t,z)|−C_eps X^eps J_t)_+.
The sampled target is
    sum over the witness labels (q,t,z) of one skew annulus
               Exc(q,t,z)^2 ≪ X^eps B² L0.                  (SV-excess)

Multiplicities are counted as in §4. Cauchy on O(X^eps B²ell²) labels then gives excess contribution O(X^eps B² sqrt(L0) ell). The baseline C_eps X^eps J_t summed over the labels is O(X^eps AM); the principal term and all low modes are already harmless. Summing annuli gives the same gap-adaptive conclusion as the conditional F4 transfer.

To verify the logical implication from (F4), denote the principal intermediate part by P_mid, so R_high=F_high−P_mid−P_t^{hi,L_*}. Since the baseline dominates |P_mid|, the positive-part excess is at most |F_high|+|P_t^{hi,L_*}|. By Hölder, (F4) on q,z,t gives the sampled squared norm of F_high at most O(X^eps B² L0), as in §5. The principal very-high sampled squared norm is at most O(X^eps Q J/ell²) by the variance sum above. This is no larger than O(X^eps B² L0), because J/L0=1/V and the retained skew ell≥c V^(-1/3) X^(-eta) has V ell²≫V^(1/3) X^(-2eta)≥1 for sufficiently small fixed eta in the hard boxes. Hence (F4) implies (SV-excess). A literal squared norm target for the uncapped pure nonprincipal R_high is not asserted to follow from F4: the principal intermediate denominators can cost extra in squared norm on skew annuli even though they are harmless in the required first moment.

The known unweighted high variance over all q,z,t is of size O(X^eps B² L0 V/ell²), too large to imply (SV-excess) directly. Actual witness sampling is sparse and correlated. A proof of (SV-excess) does not need uniform fourth moments or full equidistribution; only this nonprincipal sampled excess must be controlled. In particular no random distribution of z=s/w modulo t may be assumed.

No claim of (SV-excess) or F4 is made. The principal-term bound follows rigorously from the already proved variance theorem with the unrestricted l interval.

## 9. Stronger universal witness lower bound and uncapped nonprincipal sampled target

A further improvement replaces the lower witness bound V ell by a fixed positive multiple of V. This makes the uncapped pure nonprincipal sampled squared norm itself a logically weaker target than (F4) on the indicated hard boxes.

In the scaled lattice on a dyadic annulus lambda_1~ell, choose the first basis vector v_1 to be a primitive shortest vector. Its coordinates obey |t_1|≪V ell, |w_1|≪W ell. A primitive shortest vector extends to an integer basis. Choose its complement v_2 with parallel projection reduced into half the first vector; the perpendicular height is the scaled determinant divided by the first vector length. This gives |t_2|≪V/ell, |w_2|≪W/ell. Orient the two signs independently so t_i≥0.

If t_2≥c V for a sufficiently small fixed c>0, take combinations v_2+r v_1 with r in a positive interval of subpower length R as before. If t_2<c V, the determinant identity
    s=|t_1 w_2−t_2 w_1|~VW
and |t_2 w_1|≪c VW ell≤s/2 (choose c using the fixed upper bound for ell) force t_1≳V ell. In this case take r in an interval of length R starting at r_0=ceil(C/ell) for a sufficiently large fixed constant C. Then again t=t_2+r t_1≳V. The added coordinates have sizes
    O((1/ell+R)·(V,W) ell)=O(X^eps (V,W))
and the total remains O(X^eps (V,W)/ell).

In both branches (r,1) is primitive in the chosen basis. The inclusion-exclusion argument of §4 works unchanged for an interval of R consecutive integers starting at r_0, since the counting error for each residue class is at most one regardless of the starting point. Also gcd(t_1,t_2)=1; primes dividing t_1 do not divide t_2. Thus the same O(X^eps) candidates per b,c, independent of a,m except for selection, provide an admissible unit witness with
    cV≤t≪X^eps V/ell,   |w|≪X^eps W/ell.
All original upper-bound, primitiveness, coprimality and sampling assertions remain valid. In particular L_*≪X^eps L0/ell and now
    J_t=L_*/t≪X^eps J/ell
for every retained sampled witness.

Return to the uncapped pure nonprincipal R_high defined in §8. The principal intermediate part P_mid has pointwise magnitude O(X^eps J_t). Its sampled squared norm on an annulus is therefore
    ≪ X^eps (B²ell²)(J/ell)² = X^eps B² J².
In the balanced, adjacent and historical hard boxes J≤V (respectively J~V, J=T^(1−2delta/3)≤T^(1−delta/6)=V, and J=T≤T^(3/2)=V). Hence J²≤JV=L0, so this intermediate squared norm is at most O(X^eps B² L0).

The principal very-high sampled squared norm is now at most
    ≪ X^eps Q L_*/V ≪ X^eps Q J/ell
by the stronger lower t≳V and the same normalized variance. On the retained range ell≥c V^(-1/3) X^(-eta) we have V ell≫1 for sufficiently small fixed eta, so this too is O(X^eps B² L0).

Consequently full (F4) implies the uncapped, pure nonprincipal sampled variance
    sum over actual witness labels (q,t,z) in one skew annulus
               |R_high(q,t,z)|² ≪ X^eps B² L0.                (SV)
Indeed the sampled F_high squared norm was already bounded by O(X^eps B² L0) under F4, and the two principal pieces have just been controlled in squared norm. The low part of R remains pointwise O(X^eps J_t). Conversely, (SV) is sufficient, by Cauchy on the O(X^eps B²ell²) labels and the proved harmless principal contribution, for the same gap-adaptive bound in §5. Thus (SV) is now a rigorously weaker sufficient target on these boxes, without requiring the excess truncation of §8. The excess alternative remains valid as stated.

This is an improvement in the conditional reduction and its witness construction, not a proof of either sampled variance or the endpoint.