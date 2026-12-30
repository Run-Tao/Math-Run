# C3-69 — Imaginary quadratic norm chart, conductor tails, and clipped ideal factors

Scope (independently cross-audited by AI mathematical reviewers): actual normalized three-prime Carmichael tuples. Restricted-sector deletions only at the critical T^35 box; no improved global exponent or generic class-group count is claimed.

## Setup and exact norm relation

Let positive integers a<b<c, even m=2m', and k satisfy

    k abc = m(ab+ac+bc)+(a+b+c).

Write s=b+c, Q=ab+ac+bc, h=ak-m>0, t=1+a^2k. Then hbc=(am+1)s+a and hQ=ts+a. All variables have polynomial height in X. The critical box X=T^35 has A~T^4, B~C~T^5, M~T^7, H~T^6, K~T^3. In particular AK~M, H/K~T^3, and k<=O(M^2).

Set S=m^2+k, E=3m'^2+k, omega=m'+i sqrt(E), alpha_x=1+x omega, eta_x=1+m'x. We have omega^2=m omega-S, omega^3=-k omega-mS, and P(x)=Norm(alpha_x)=Sx^2+mx+1=eta_x^2+E x^2.

For each pair x,y with remaining vertex z put U_xy=kxy-m(x+y)-1=(mxy+x+y)/z>0. Multiplication gives U_xy(1+mz)=Sxy-1 and

    alpha_x alpha_y = -U_xy conjugate(alpha_z).

Indeed the real coefficient of alpha_x alpha_y in basis 1,omega is 1-Sxy, and its omega coefficient is x+y+mxy=U_xy z. Also conjugate(alpha_z)=1+mz-z omega. Thus the three products imply P(a)=U_ab U_ac, P(b)=U_ab U_bc, P(c)=U_ac U_bc (take absolute values or norms and use positivity), and alpha_a alpha_b alpha_c=-U_ab U_ac U_bc. The arguments lie in (0,pi/2) and their sum is pi. Each U_xy is coprime to S by U_xy(1+mz)=Sxy-1. Direct substitution gives U_bc h=S s+m.

If (m,k)=1, then gcd(h,S)=1 and U_bc is congruent to m h^{-1} modulo S. Pair gcds of U_ab,U_ac,U_bc divide the corresponding differences of the opposite vertices, since U_ab(1+mc)=Sab-1 and its cyclic identities. No distributional independence is inferred.

## 1. Squarepart (conductor) tail of E

For any F0>=1, the number of pairs m,k in the above box for which f^2 divides E for some integer f>F0 satisfies

    #pairs <<_eps X^eps K (M/F0 + M^(2/3)).

For F0<f<=M^(2/3), fix f,k and count m' by 3m'^2=-k mod f^2. Over odd p!=3, the standard prime-power root count is <=2 sqrt(gcd(k,p^(2v_p f))); at 2 the factor 2 becomes 4. At p=3 with e=v_3(f)>0, no roots unless 3|k; divide by 3, count roots modulo 3^(2e-1), then lift with factor 3. Hence the total number of residue classes modulo f^2 is <<_eps X^eps sqrt(gcd(k,f^2)). This uses CRT and 2^{omega(f)}<<_eps X^eps. The sum over positive k<=O(K) is <<_eps X^eps K, because sqrt(gcd(k,f^2)) <= sum_{d|f^2,d|k} sqrt(d) and the number of positive multiples is <=O(K/d), without an endpoint term. Summing over f uses sum_{f>F0}f^-2<<1/F0.

For f>M^(2/3), D0=E/f^2<=O(M^(2/3)). Fix k,D0 and count solutions of (3m')^2-3D0 f^2=-3k. If 3D0 is a square, factor the nonzero integer -3k. Otherwise work in the real quadratic field Q(sqrt(3D0)); the algebraic integer 3m'+f sqrt(3D0) has norm -3k. There are at most tau(3k)^2 ideals of norm 3k, by unique prime-ideal factorization (at most two primes above each rational prime). For each eligible principal ideal all generators differ by units. Both embeddings have polynomial height, and the first embedding is bounded below in absolute value by X^-O(1) using the nonzero norm. Dirichlet's unit theorem and the uniform lower bound phi=(1+sqrt(5))/2 for the absolute value >1 of a nontrivial real quadratic unit give O(log X) such associates. The lower bound follows from the integer trace and norm +/-1. This gives X^eps solutions uniformly per k,D0, including all coefficients and fields. Summing proves the pair bound.

For fixed m,k, h=ak-m in the H interval means O(H/K+1)=O(H/K) possible a. For fixed a,m,k, the identity

    (hb-(am+1))(hc-(am+1))=(am+1)^2+ah

with positive left factors leaves divisor-many b,c. Thus the actual tuples in this squarepart tail number <<_eps X^eps (MH/F0+HM^(2/3)). At the wing this is T^13/F0+T^(32/3), so f>T^(1+delta) is a strictly power-sparse sector for any fixed delta>0.

## 2. The clipped norm interaction

Choose now the full squarepart f of E, so E=f^2 D with D positive squarefree. Retain f<=T^(1+eta), where eta>0 is fixed small. For each p^e||f define i_x=min(e,v_p(eta_x)), j=max(i_a,i_b,i_c). Since alpha_a alpha_b alpha_c is real, its imaginary coefficient divided by sqrt(E) is

    a eta_b eta_c + b eta_a eta_c + c eta_a eta_b - E abc = 0.

The largest two clipped depths must be equal: if i_c>i_b>=i_a (after relabeling), then c is a unit, i_a,i_b<e are the actual valuations, and c eta_a eta_b has uniquely minimal valuation i_a+i_b<2e, a contradiction. The same applies for any label, including p=2.

If j>i_a, then i_b=i_c=j, m' is a p-adic unit, and taking real parts of alpha_b alpha_c=-U_bc conjugate(alpha_a) gives

    v_p(U_bc)>=2j-i_a>=2(j-i_a).

Indeed eta_b eta_c-Ebc has valuation >=2j, while eta_a has exact valuation i_a<e. From h U_bc=S s+m and S=m'^2+E, it follows that

    m' s+2=0 mod p^(2(j-i_a)),
    k s^2=-12 mod p^(2(j-i_a)).

For odd p, s is a unit. For p=2 the first congruence gives s=2 mod4 (since m' odd and j-i_a>=1), so after dividing the second congruence by 4, k lies in one residue class modulo 2^(2(j-i_a)-2).

Define d_a=prod_{p|f}p^(i_a), d_ex=prod_{p|f}p^(j-i_a). Then d_a=(f,eta_a), both d_a,d_ex divide f, and d_max=d_a d_ex=prod p^j divides f as well. For any G>=1, the d_a>=G sector contains at most <<_eps X^eps MH/G^2 tuples: for fixed m',d=d_a, k lies in one class modulo d^2 since d^2|E; a lies in one class modulo d since d|eta_a and (m',d)=1. Since d<=T^(1+eta), d^2<<K and d<<H/K, giving O(K/d^2) choices k and O(H/(Kd)) choices a. Divisor-many b,c remain; sum d>=G using sum d^-3<<G^-2.

Similarly d_ex>=G costs <<_eps X^eps AKC/G: for fixed a,s,d=d_ex, the congruence on k places it in one class modulo d^2/gcd(4,d^2), if the stipulated odd-unit and 2-adic conditions hold. There are O(K/d^2) choices, since d^2<<K. Fixed a,k,s leave divisor-many h|ts+a, hence at most one ordered b,c per h. Sum d^-2. Thus the subsets d_a>T^(1/2+delta) and d_ex>T^delta are power-sparse, respectively, at the wing. On their complement all clipped depths combine to d_max<=T^(1/2+2delta). These are statements about clipped depths only, not full valuations of eta_x.

## 3. Exact odd ideal factor decomposition (structure, not a count)

Let K_im=Q(sqrt(-D)), O its maximal order, d_x=(f,eta_x), and beta_x=alpha_x/d_x=eta_x/d_x+(f/d_x)x sqrt(-D) in O. Write A_x=eta_x/d_x, B_x=(f/d_x)x; gcd(A_x,B_x)=1 since gcd(eta_x,x)=1 and the common factor of eta_x,f has been removed.

For every odd unramified prime p, the ideals (beta_x) and (conjugate beta_x) are coprime above p: a common prime ideal would divide 2A_x and 2B_x sqrt(-D), hence p would divide both integer coefficients. Inert odd p therefore never divides (beta_x). At an odd ramified prime p, the unique prime ideal has valuation 0 or 1 on beta_x: if p|A_x then B_x is a unit and the summand B_x sqrt(-D) has valuation 1 whereas A_x has valuation >=2; otherwise beta_x is a unit.

The product beta_a beta_b beta_c is a rational algebraic integer, hence a rational integer. At each split odd prime the total valuations in the two conjugate prime ideals match, and each of the three vertices has support in at most one orientation. Allocate these matched valuations along edges between the two orientations; with three vertices the allocation is unique when nonzero (one orientation has at most one vertex). At each odd ramified prime the sum of the three valuations is even and each <=1, so a nonzero contribution pairs exactly two vertices. Let the resulting odd edge ideals be E_ab oriented at a, E_ac oriented at a, E_bc oriented at b. Then

    (beta_a)_odd = E_ab E_ac,
    (beta_b)_odd = conjugate(E_ab) E_bc,
    (beta_c)_odd = conjugate(E_ac) conjugate(E_bc).

These ideals have norms equal to the odd parts of the rational numbers U_xy d_z/(d_x d_y): compare beta_x beta_y = -U_xy d_z/(d_x d_y) conjugate(beta_z) and the factorization above. In particular those rational odd parts are integers. The 2-primary factors are kept separately, with their exponents bounded by O(log X); no unproved cancellation at 2 is used. Class relations from principal (beta_x) constrain the edge classes up to these 2-primary classes. This is an exact description, but no bound on the number of generators satisfying the affine coefficient line, beyond prior divisor bounds, has been established. It cannot yet improve the generic C3 estimate.

Review: the squarepart tail and clipped depth interactions have independent English-agent audit PASS. The ideal decomposition is an algebraic reformulation; all claims follow explicitly from the displayed identities and standard quadratic ideal arithmetic.
