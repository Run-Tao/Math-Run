# Actual full-equation low-gcd triples: exact two-congruence Fourier chart and removal of one small local frequency conductor

January 2, 2027. Independently cross-audited working result. This addresses the actual remaining L(G) of C3-Codex-26 equation (2), not Codex 25's relaxed difference count or an anchored mod-bc moment. The key gain is that low local frequency modes in ONE neighbor factor can be removed by retaining the other TWO full-equation windows as positive factors and using their actual pair bound. All original individual and mutual gcd restrictions, and the noncollinear residual if desired, can be retained in the high-frequency signed remainder. It is a restructuring/pruning of the outstanding triple mean, not an estimate of its entire high-conductor part or a new global exponent.

## 1. Genuine integer congruences and CRT Fourier phase

Use genuine positive normalized a<b<c with a,b,c pairwise coprime, q=bc,s=b+c, Q=BC, and the exact integer equation
    k a q=m(q+a s)+a+s.
As reviewed in Codex 24, this is equivalent (for integral positive m and k determined by this equation) to BOTH congruences
    m≡−a_bar−s_bar (mod q),    m q≡−s (mod a).
Both inverse conditions hold since gcd(a,q)=gcd(s,q)=1. Their combination determines one canonical m₀ mod a q. We use the full residue, never the bare q residue. Positivity of k follows automatically for positive m,a,b,c satisfying the integer equation. Direct CRT character reciprocity gives the exact normalized residue
    m₀/(a q) ≡ −overline{a²}_q/q −overline{as}_q/q
                   −s (q_bar mod a)²/a                  (mod 1)
              ≡ q_bar(a²)/a² + q_bar(as)/(a s)
                   −s (q_bar mod a)²/a
                   −1/(a² q) −1/(a s q)                 (mod 1).       (1)
The first equality follows by multiplying the two residues by their CRT inverses, and the second is the ordinary Bézout reciprocity for (a²,q) and (as,q). This form explicitly retains the archimedean correction terms. It remains valid when gcd(a,s)>1, with no division by a nonunit s modulo a.

For separating local/shared Fourier phases even with nontrivial gcd(a,s), define
    L_a=lcm(a²,a s),   D_a=∏_{p|a} p^{max(2 v_p(a), v_p(a)+v_p(s))},
    s_perp= s / ∏_{p|a} p^{v_p(s)}.
Then L_a=D_a s_perp, gcd(D_a,s_perp)=1 and D_a≥a². The first three rational terms on the second line of (1) have denominator dividing L_a, so exact CRT writes them as A_loc/D_a+B_sh/s_perp, for integer local/shared numerators with their natural residue classes. In particular no unsupported coprime(a,s) factorization is assumed. For gcd(a,s)=1 this is the familiar a²-local term
    [q_bar(a²)+a((q s)_bar(a)−s q_bar(a)^2)] /a²
and shared term (q a)_bar(s)/s; the local numerator is a unit at every p|a. In the general gcd case local numerator cancellation may occur, so below we prune the RAW frequency conductor D_a/gcd(D_a,n), not assert that it always equals the possibly smaller actual local phase conductor.

Choose a fixed nonnegative smooth compactly supported w on positive reals, w≥1 on [1,2], supported for instance on [1/2,4]. Define the smooth periodic full-congruence window by
    W(a,b,c)=Σ_{j∈Z} w((m₀+j a q)/M).
It is nonnegative, and a canonical residue in the desired M interval contributes at least one. The full residue implies every positive lifted m in the expanded window is a genuine integer completion k; no relaxed extraneous tuples are included. On the surviving box M<Q and A grows by power, so at most one lift is in the fixed expanded interval for sufficiently large X (bounded lifts also harmless if treating finite edge cases). Exact ordinary Fourier inversion gives
    W=Σ_{n∈Z} (M/(a q)) w_hat(n M/(a q)) e(n m₀/(a q)).    (2)
The coefficient vector is absolutely summable with uniform O(1) mass by smoothness. One may retain rapid tails exactly or truncate with arbitrary polynomially small errors as usual. This window preserves BOTH congruences and the actual short m interval; it is not the relaxed q-only Fejér majorization.

## 2. Low local conductor and positivity of the other full windows

In a box let C_*=min(A, G^(9/5)), with G the actual Codex 26 cutoff; one may equivalently use any 1≤C_*≤A satisfying the box budget below. Split W=L+H by the Fourier indices
    L uses D_a/gcd(n,D_a)≤C_*,
    H uses D_a/gcd(n,D_a)>C_*.
This is an exact splitting of (2), including n=0 in L. It is a cutoff on the raw local Fourier denominator, not a count of small physical CRT residues. The Fourier summation bound is uniform for every actual allowed a,b,c:
    |L|≪_ε X^ε [ M/(A Q)+ C_*/A² ].                    (3)
Proof: set N=a q/M. Any n with raw conductor e≤C_* is a multiple of D_a/e for some divisor e|D_a. For this divisor,
    N^-1 Σ_{j∈Z}|w_hat(j D_a/(e N))| ≪ 1/N+e/D_a,
by the rapid decay of the fixed smooth transform and elementary one-dimensional lattice summation. Sum over the X^ε divisors e|D_a and use D_a≥a². This handles zero frequency, all prime powers and arbitrary gcd(a,s) without assuming Fourier coefficient positivity, phase cancellation or a factorization of the other rational terms in (1).

Let
    l_* = M/Q + C_*/A.
Then summing the ABSOLUTE bound (3) over one a interval for a fixed actual (b,c) costs ≪X^ε l_*. Also l_*≲1 on M<Q and C_*≤A.

Let the original target be ordered distinct triples with actual low individual gcd(a_i,s), all mutual gcds<G, and (if removing the reviewed collinear sector) noncollinearity e=t12+t23−t13≠0. These indicators are independent of the Fourier index in (2). To retain noncollinearity on the window expansion, take the unique canonical m_i modulo a_i q and compute t/e from these integers; on every original actual tuple they agree with its m_i and e, since M<Q. Outside the expanded window the identity may still be used with that indicator (or simply include the collinear sector if desired). For the upper bound on original triples, the product of W_i majorizes the desired full indicators with these masks. On any tuple each W_i is nonnegative and corresponds to an actual full-equation m lift in a fixed enlarged positive M dyad. In the low terms below we may take absolute values first and then discard the masks involving the low factor; the remaining W factors stay positive and genuinely full, not relaxed CRT fibers.

We use the exact algebraic identity
    W1 W2 W3 − H1 H2 H3
       = Σ_i L_i ∏_{j≠i} W_j
         − Σ_{i<j} L_i L_j W_k + L1 L2 L3.            (4)
Thus positivity of the other full windows is retained in a single-low term even though the high-frequency factors alone are not positive. This is why one cannot merely take absolute values of all three nonzero Fourier series independently.

For clarity the actual full single and pair estimates in the enlarged M dyad are
    N_full≪X^ε B M,        S₂_full≪X^ε B M K,
    K=M/A.
The first is the standard divisor bound of Codex 24. For the second, fix a true (b,c) and integral k≲K. The exact positive hyperbola
    (a s+q)(k q−m s−1)=q(kq−1)+s²
determines a, and then m, in divisor-many ways (the right side is positive for all relevant tuples). Hence each fiber has at most X^ε K true neighbors. Multiplying by N_full bounds its total ordered pair mass, even with repeated labels; expanded constant-factor M supports cause no change. These arguments require the full integer equation.

After summing all labels, a single-low term in (4) costs
    ≪ X^ε l_* · B M K,                              (5)
since sum |L_i| for fixed (b,c) pays only l_* and the other two nonnegative W factors have actual ordered pair mass. The double-low terms pay ≪X^ε l_*² B M; the triple-low term ≪X^ε l_*³ Q; both are harmless whenever (5) is, since l_*≲1 and occupied boxes have K≳1 up to an absolute constant. More explicitly Q≤X/Q² by Q≤X^(1/3). No positivity of L or H is used.

## 3. Box budget: a uniform conductor threshold tied to G

We first note a general sufficient criterion for (5) at the C3 endpoint scale X/Q²:
    B≤A²,     C_* ≤ A³ M/(B² C_box).                   (6)
Here C_box is the dyadic scale of c, not the Fourier threshold. Indeed the two terms from (5) are
    (M/Q) B M²/A = M³/(A C_box),
    (C_*/A) B M²/A = C_* B M²/A².
Using A B C_box M³≤X, the first divided by X/Q² is at most B/A², and the second at most C_* B² C_box/(A³ M). We now prove (6) for C_*=min(A,G^(9/5)) on the full surviving Codex 26 polytope.

Use its logarithms x,y,z,w for A,B,C_box,M as in Note 26:
    V₀=x+y+z+3w≤1,
    B₁=y+w≥1/3, B₂=x−y+2w≥1/3,
    R=x/6−y/2+2z/3+3w/2≥1/3,
    U=2x+2w/3, V=x+(y+z+2w)/3.
At least one of U,V is ≥1/3. The following exact identities give z≤2x on each branch:
    z−2x=V₀−(11/8)B₁−(3/8)B₂−(21/16)U≤−1/48
      on U≥1/3,
    z−2x=2V₀−2B₁−B₂−3V≤0
      on V≥1/3.
Thus B≤C_box≤A².

Put f=3x+w−2y−z and γ=log_X G≥0. If G>1, since G≤G₃ from the exact box reduction, either the U branch has γ≤U−1/3, or the V branch has γ≤(3/2)(V−1/3), with the corresponding U or V≥1/3. If G=1, use any surviving branch and γ=0. On the U branch the exact linear identity is
    −f+(9/5)γ=(9/5)V₀−(7/5)B₁−B₂−(6/5)R
                                +(9/5)(γ−U) ≤ 0.
On the V branch,
    −f=2V₀−B₁−2B₂−3V ≤1−3V,
so f≥3(V−1/3)≥2γ≥(9/5)γ. These are nonnegative upper-bound combinations of the stated surviving constraints, no numerical vertex inference. Therefore on all the required boxes
    A³ M/(B² C_box) ≥ G^(9/5),
and (6) holds with C_*=min(A,G^(9/5)). At the historical max-G vertex (13,15,17,18)/99 the available local frequency denominator cutoff may even reach X^(10/99)=G² by the exact box criterion (6). No uniform G² claim is made on the U branch.

Consequently every term in (4) containing at least one low raw local conductor D_{a_i}/gcd(n_i,D_{a_i})≤C_* fits ≪X^ε X/Q², on the actual full low-gcd triple problem and with any noncollinear mask retained. This includes one local zero Fourier factor even when the other two factors have arbitrary full phases. It uses their actual full-pair count, not positivity of their individual Fourier coefficients or a mod-q difference surrogate.

## 4. Scope and remaining true signed average

The sufficient missing term is now the signed triple-high-mode expression over the same actual a,b,c labels and gcd/noncollinear masks:
    Σ_{masked a₁,a₂,a₃,b,c}
          Π_i Σ_{n_i: D_{a_i}/gcd(n_i,D_{a_i})>C_*}
             (M/(a_i q)) w_hat(n_i M/(a_i q))
                 e(n_i m_{0,i}/(a_i q)),
where each phase is exactly (1) with its a_i and true common q,s. Its absolute value O(X^ε X/Q²) would complete the requested L(G) bound by (4) and Codex 26. All low LOCAL raw conductors are removed with full-equation information, but the three high-conductor signed CRT correlations and shared inverse-square s phases remain unproved. This is a structural endpoint reduction, not an assertion that all surviving coefficients align or that the triple-high average is small.

In particular at pairwise coprime a_i with gcd(a_i,s)=1, local terms live mod a_i² and shared term (q a_i)_bar(s)/s with q≡−b² mod s. The low-conductor removal is then genuinely about the local phase's actual conductor (unit local numerator). For general low individual gcd retain D_a and the stated raw-mode distinction; no false a²/s CRT separation. No new overall C3 exponent follows.

Independent hostile mathematical review requested of full CRT, mode union, positivity of remaining pair windows and exact dual inequalities.


## 5. Strengthening the cutoff from raw to actual local phase conductor

The full Codex 26 mask is each gcd(a_i,s)<X^(1/39), independently of mutual G. The actual rational local phase in (1), including arbitrary gcd(a,s), can be treated with the same cutoff C_* without a new power loss by averaging its numerator's cancellations over a.

Let c_a=gcd(A_loc,D_a), where A_loc is the exact CRT numerator of the local rational part from §1. For a prime p|a put α=v_p(a), σ=v_p(s). The p-primary denominator exponent in D_a is d=max(2α,α+σ). Determine the numerator valuation by multiplying the rational part in (1) by p^d in Z_p; this agrees with the valuation of the CRT numerator because the other CRT factors are p-units. Inverses of q in that formula agree with its p-adic inverse to their required precision. The first rational term q_bar(a²)/a² has pole order 2α; the second q_bar(as)/(as) has order α+σ; the third has order at most α−σ when positive. If α≠σ, the largest pole is unique, so p does not divide c_a. If α=σ>0, the first two combine to q^(-1)(a+s)/(a²s) modulo p-adic integers, while the third is p-integral. Consequently
    v_p(c_a)=min(2α, v_p(a+s)−α),    if α=σ>0,
    =0 otherwise.                                      (7)
This identity includes p=2, with no prime-unit cancellation assumption.

Let δ=∏_{p: α=σ>0}p^α. Then δ|s, δ≤gcd(a,s)<X^(1/39), c_a|δ², and δ c_a|a+s by (7). For fixed actual s, over the complete a dyad satisfying only the individual gcd mask,
    Σ_a c_a ≪ Σ_{δ|s, δ<X^(1/39)} Σ_{c|δ²}
                           c · (A/(δ c)+1)
              ≪_ε X^ε (A+X^(2/39)).                 (8)
The first upper bound simply counts a in the congruence a≡−s mod δc and then sums the divisor labels; it need not enforce that δ,c are the exact valuation witnesses. 

On the surviving boxes A≥X^(1/12). Indeed V₀≥3x+3w by ordering x≤y≤z. If U≥1/3, combine 2x+2w/3≥1/3 and x+w≤1/3 to obtain x≥1/12. If V≥1/3, V=(V₀+2x−w)/3 implies w≤2x. Together B₁+B₂=x+3w≥2/3 this gives x≥2/21. Thus X^(2/39)≤A and (8) is ≪X^ε A.

The exact reduced local modulus is D_eff(a)=D_a/c_a. In the Fourier phase (2) the *actual* local conductor is D_eff(a)/gcd(n,D_eff(a)). Redefine L to include all modes with this actual conductor ≤C_*, rather than the raw denominator in §2. Exactly as in the lattice sampling proof of (3),
    |L|≪X^ε [ M/(A Q)+ C_*/D_eff(a)]
       ≪X^ε [ M/(A Q)+ C_* c_a/A² ].
Now (8) summed over a at fixed actual b,c gives precisely the earlier uniform mass bound Σ|L|≪X^ε(M/Q+C_*/A). The same inclusion-exclusion argument (4), actual full positive pair mass and box budget apply without alteration; double-low products can be summed sequentially since each L depends only on its own a,b,c. Therefore the full L(G) reduction requires only modes with actual local conductor >C_* in all three factors, not just large raw conductors, even when individual gcd(a_i,s) is nontrivial. No high-conductor signed estimate is claimed.

## 6. One-pivot relative conductor deletion against the other local labels (coprime-s branch)

This is a separate selected structural simplification for actual triples with gcd(a_i,s)=1 for i=1,2,3. Here each local phase numerator is a unit and its full modulus is a_i², while the common shared phase has modulus s coprime to every a_i. Let the exact conductor of the first local mode be e_1=a_1²/gcd(n_1,a_1²). Fix the other two labels a_2,a_3 and define
    d_1=gcd(a_1,lcm(a_2,a_3))=lcm(gcd(a_1,a_2),gcd(a_1,a_3))<G²,
    P_1=e_1/gcd(e_1,lcm(a_2²,a_3²,s)).
Thus P_1 is the excess prime-power denominator of the first local phase relative to both other local denominators and the shared denominator. P_1 need not be coprime to those other labels; it measures prime-power excess, not a new coprime factor.

For a parameter R_*≥1, project the first full W onto Fourier modes P_1≤R_*, calling this piece L_1^rel. Since e_1 divides a_1² and gcd(a_1,s)=1, its part overlapping the other denominators divides d_1², so e_1≤R_*d_1² on this projection. Divisor lattice sampling therefore bounds
    |L_1^rel|≪X^ε [ M/(A Q)+R_* d_1²/A²].
For every fixed actual b,c,a_2,a_3 with their masks, averaging only a_1 in its dyad and imposing the two mutual low gcd bounds gives
    Σ_{a_1} |L_1^rel|≪X^ε [ M/Q+R_*G²/A ].            (9)
Indeed d_1 is a divisor of lcm(a_2,a_3), and d_1< G², d_1≤2A. The count of a_1 in [A,2A] divisible by d_1 is O(A/d_1), and so the weighted d_1² sum is ≪X^ε A G². No distribution of actual pairs is assumed in this upper bound.

Use W_1 W_2 W_3=(W_1−L_1^rel)W_2 W_3+L_1^rel W_2 W_3, retaining W_2,W_3 as actual positive full windows. Thus the second term costs ≪X^ε(M/Q+R_*G²/A)BMK, admissible whenever
    R_*G²≤A³M/(B² C_box).
In particular R_*=1 is allowed on the V branch of §3 (f≥2γ), or any U branch box with f≥2γ. A positive power excess is allowed when there is corresponding slack in f−2γ. The remaining signed expression can expand the other full windows in Fourier modes freely, and EVERY term then has P_1>R_*, an actual local denominator factor of the first phase beyond the denominator of both other local phases and the shared s phase. The full CRT product cannot cancel that excess. The original pairwise masks and noncollinear mask remain in the residual. This relative deletion requires only a single pivot, not an inclusion-exclusion projection on all three moving labels; no unjustified triple-low bound for mutually label-dependent projections is asserted.

Strict scope: selected gcd(a_i,s)=1 branch with the stated box slack. The actual-conductor deletion of §5 is general; the stronger relative one-pivot deletion here is not extended to gcd(a_i,s)>1 because the shared s-local denominator and numerator cancellations are coupled. Nor is a generic high-relative-conductor cancellation proved.


**Review clarification (both reviewers pass §§5–6):** The phrase "actual local conductor" in §5 always means the reduced denominator of the local modular rational part of (1), namely the first three rational terms before the exact archimedean corrections. Likewise the relative excess P_1 of §6 cannot cancel among the other local/shared MODULAR parts; the exact small real correction terms −1/(a²q), −1/(asq) are retained separately and do have p-adic poles, so the full original rational m₀/(aq) denominator is of course only aq. No assertion that the relative excess survives the sum with those real corrections as a rational denominator is intended. This does not alter the positive pair pruning or the Fourier coefficient bounds.


Independent internal mathematical audits completed for §§1–6, subject to the exact modular-conductor clarification. No generic signed triple-high/high relative conductor estimate, no external human review.
