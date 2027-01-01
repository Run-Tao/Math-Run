# A universal short image-lattice certificate: the zero reciprocal-norm sector

2027-01-01. Exact structural partial deletion, not a global shape cover. Independent mathematical review PASS (geometry and review14; coordinating proof check). Uses the fixed-k affine-line divisor theorem C3-285. All labels and heights are polynomial in X.

Let pairwise coprime positive a~A, b,c~B, A≤B, m~M,k~K=M/A satisfy k abc=m(ab+bc+ca)+a+b+c. Put P=abc,Q=ab+bc+ca,S=a+b+c~B. The integer symmetric matrix
    Bmat=k diag(a,b,c)−m 11ᵀ
is positive definite by Cauchy since k−m(1/a+1/b+1/c)=S/P>0. Its determinant is k²S, and Bmat (bc,ac,ab)ᵀ=S 1. Let W=Bmat Z³ and W0={w∈Z³: all w_i equal mod k}, so W⊂W0.

## 1. Saturated short plane and certificate

Let λ1≤λ2≤λ3 be the Euclidean successive minima of W. A shortest w1 is primitive. Choose an independent shortest w2 with length λ2. In the saturated plane lattice W∩span_R(w1,w2) of rank 2, extend w1 to a lattice basis with second vector v. Its perpendicular length to w1 is no greater than λ2, because the independent w2 has perpendicular component an integer multiple of that height. Subtract a nearest integer multiple of w1 from v; its parallel component then has length ≤λ1/2. Relabel the resulting basis w1,w2, with lengths ≪λ1,λ2. The preimages u1,u2∈Z³ form a saturated rank-two lattice, so L=u1×u2 is primitive (extend to a unimodular Z³ basis). Minkowski's second theorem yields λ1 λ2 λ3≪k²S, hence λ1λ2≪(k² B)^(2/3).

Every w_j common-coordinate residue mod k ensures its pair cross product componentwise divisible by k. Set
    t=(w1×w2)/k∈Z³,   d=gcd(|t_1|,|t_2|,|t_3|)>0,   τ=t/d.
The cross product transformation identity gives Bmat t=k S L. Also Σ t_i=kδ integral δ because the sum of cross components is divisible by k²: writing each w as scalar times 1 plus k times an integer vector, both cross terms with 1 annihilate the sum. Thus
    a_i t_i−mδ=S L_i.
The certificate has t≠0 and ||t||≪W_t=K^(1/3) B^(2/3). At least one such choice is available for each actual tuple. The sector below consists only of tuples admitting such a saturated short certificate with Q_t=t1t2+t1t3+t2t3=0; we make no assertion that all certificates have this property.

## 2. Nonzero coordinates of τ, Q_t=0

Assume all τ_i nonzero. Since τ is primitive and Q_τ=0, write, up to overall sign,
    τ=(u(u+v),v(u+v),−uv),  gcd(u,v)=1,  uv(u+v)≠0,
using τ3=−τ1τ2/(τ1+τ2) and coprimality of u,v,u+v. Put U=max(|u|,|v|). Then ||τ||≈U², and σ=u²+uv+v²≠0 with Στ_i=±σ. The integer plane τ⊥ has basis
    z=(v,−u,0), z'=(v,0,u+v),
whose cross product equals the negative of the displayed primitive normal. Consequently any w in that plane has unique integer representation
    w=(v(α+β),−uα,(u+v)β).
The sublattice Λ_k of integer α,β for which w∈W0 is the kernel modulo k of the matrix [[u+v,v],[v,−u]] with determinant −σ and entry gcd 1. Its index in Z² is k²/gcd(k,σ), by the two-dimensional Smith form. The saturated W-plane basis w1,w2 has cross product k d τ, so in (α,β) coordinates its lattice has index k d. Therefore its index inside Λ_k is the positive integer
    D=d gcd(k,σ)/k,
determined by t,k.

For actual shapes, define Z0=v b−u a. Every w∈W has S | w·(bc,ac,ab), as follows from Bmat (bc,ac,ab)^T=S 1. On the plane the dot product is
    c Z0 α + b(v c+(u+v)a) β ≡ Z0(cα−bβ) mod S,
because v c+(u+v)a=vS−Z0. Put G=gcd(Z0,S)>0 and E=S/G (if Z0=0, take G=S). Thus E divides cα−bβ for the saturated W-plane lattice. On Λ_k the image of the integer linear form cα−bβ is J0 Z for a positive integer J0 dividing k: Λ_k contains k Z², and gcd(b,c)=1. The kernel modulo E in Λ_k has index E/gcd(E,J0), which divides D because it contains the W-plane lattice of index D. In particular E | D k. This argument imposes no gcd(S,P), gcd(S,k), or primitivity condition on t itself.

Fix a candidate t,k. There are divisor-many E dividing Dk. For any such E, choose S=E G≈B, giving O(B/E) positive integers G (none if E exceeds the dyadic bound). The integer Z0 is divisible by G and |Z0|≪U B, hence has O(1+UE)=O(UE) options. Each (S,Z0) fixes an affine line in shape space via a+b+c=S and v b−u a=Z0; the equations are independent because u,v nonzero. Fixed-k affine-line completion (C3-285) bounds actual triples on it by X^ε, uniformly. Therefore for fixed t,k the count is O_ε(X^ε B U).

For each t, the condition k | Σt (nonzero for Q_t=0,t≠0) leaves divisor-many k. Sum over d≤C W_t and primitive u,v with U≲sqrt(W_t/d). The sum of the U weight for u,v of max≤Y is O(Y³), so the entire sector count is
    ≪ X^ε B Σ_{d≤C W_t} (W_t/d)^(3/2)
    ≪ X^ε B W_t^(3/2)=X^ε B² sqrt(K).
On adjacent T21 rays this is T^(13/2+2δ/3+ε), strictly below T^7 for 0≤δ≤1/10 (indeed ≤1/2). On the historical T35 scale B=T^5,K=T^3, it is T^(23/2+ε)<T^12.

## 3. A zero coordinate of τ

If Q_τ=0 and a coordinate zero, another must be zero, hence τ=±e_i. Now k|d, and the W0 plane w_i=0 is parametrized by other coordinates kα,kβ. The W-plane lattice of the saturated basis has index D=d/k in this plane by the cross product. Its shape congruence is
    S | k a_i(c α+bβ)
with the other two labels denoted b,c. Put G=gcd(S,k a_i), E=S/G. Since gcd(b,c)=1 the unrestricted α,β kernel index is E, hence E|D. For fixed t,k, divisor-many E, and O(B/E) values G with S~B. The divisibility G|k a_i forces a_i a multiple of G/gcd(G,k), giving O(1+kE) choices for a_i≤C B. Fixing S and a_i imposes an affine line in the remaining labels, so fixed-k completion leaves divisor-many. Total per t,k is X^ε B k. There are O(W_t/k) d choices for each k~K, hence summing k gives
    ≪ X^ε B K W_t = X^ε B^(5/3) K^(4/3).
This is T^(19/3+16δ/9+ε)<T^7 on the adjacent δ≤1/10 ray. On the historical T35 ray the stated crude bound is not endpoint-compatible for every zero position, and no such claim is made.

## Scope

We count all actual tuples admitting a saturated short image certificate with Q_t=0, with possible overcounting across certificates. Nothing here proves every actual tuple has such a certificate. The surviving Q_t≠0 generic sector and its modular-ray multiplicity remain open. The proof neither improves the global C3 candidate nor gives a general low-complexity shape-surface cover.


## Small nonzero reciprocal norm of the short image-lattice normal

2027-01-01. Restricted deletion for actual shapes admitting the short saturated image certificate of the independently reviewed zero-norm note. It handles nonprimitive t, nonunits, zero individual coordinates, and all pairwise-coprime label overlaps. No bound for generic large |Q_t| or global exponent claim. Independent mathematical review PASS (geometry and review14; coordinating proof check).

Keep notation Bmat=k diag(a,b,c)−m 11ᵀ, S=a+b+c≈B, W=Bmat Z³, positive k≈K=M/A, K≪B by a power. Choose saturated short plane basis w1,w2 as in the zero-norm note, norm product ≪(k²B)^(2/3). Put
    t=(w1×w2)/k,  L=u1×u2 primitive,  Bmat t=k S L,
so t integer, d=gcd(t_i)>0, τ=t/d primitive, and ||t||≪W_t=K^(1/3)B^(2/3).

## 1. Sum digit never zero for the short certificate

The image projection
    D(w)=((w1−w3)/k,(w2−w3)/k)
has kernel W∩R·1=S Z·1. In fact for w=Bmat u the two differences are a u1−c u3 and b u2−c u3; their vanishing with pairwise coprime labels forces u=j(bc,ac,ab) and w=j S·1. The projections of the selected w1,w2 are linearly independent: otherwise their integer projections would be multiples of one primitive direction, and an integral nonzero combination of w1,w2 annihilating it would have norm ≪||w1||||w2||/k≪W_t≪B≈S, impossible. Explicitly write projections t_i d0 with primitive integer d0 and take (t2/g)w1−(t1/g)w2, g=gcd(|t1|,|t2|). Its coefficient bounds follow from |D(w)|≪||w||/k. The case one projection is zero is included; both zero would contradict independence of the original w. Since sum of cross components is k² times the determinant of the two projections, Σ t_i=k δ for nonzero integer δ. Thus for fixed t, k is a positive divisor of |Σ t_i| and there are divisor-many possible k, including signed t.

## 2. Reduced modulus always divides the primitive quadratic normal

From Bmat t=k S L with primitive L we have d|kS. Set g_e=gcd(d,S), d'=d/g_e, E=S/g_e, so d'|k, gcd(d',E)=1. Dividing
    Bmat τ=(k/d') E L
by k/d' componentwise gives d' a_i τ_i≡r0 mod E, r0=m Στ_i/(k/d') integral. Hence a_i τ_i≡r mod E for a common residue r after division by the unit d'.

Let Q_τ=τ1τ2+τ1τ3+τ2τ3. We claim E|Q_τ even if some τ_i are nonunits or zero. For p^e||E, write v=min(e,v_p(r)). If v=0, all a_i,τ_i are units mod p; summing a_i≡r/τ_i mod p^e and using p^e|S gives the claim. If v>0, primitive τ and pairwise coprime a imply exactly one a_i is p-divisible (otherwise all τ_i would be p-divisible), its τ_i is a unit, and the other τ_j,τ_k are p^v-divisible. If v=e then Q_τ is directly divisible by p^e. Otherwise v<e, the other τ_j,τ_k have exact valuation v; write r=p^v r1 and divide their congruences by p^v. In modulo p^(e−v), the label residues are p^v r1/τ_i, r1/(τ_j/p^v), r1/(τ_k/p^v). Their sum is zero since p^e|S. Divide by unit r1 and clear unit denominators, giving
    p^v (τ_j/p^v)(τ_k/p^v)+τ_i(τ_j/p^v+τ_k/p^v)≡0 mod p^(e−v),
which is Q_τ/p^v. Thus E|Q_τ at all primes.

When Q_t≠0 we have Q_τ≠0 and for a fixed t, divisor-many S=g_e E possibilities (g_e|d,E|Q_τ). This is necessary regardless of nonunit restrictions.

## 3. Affine-line cover for fixed t and S

Write c=S−a−b. The common residue conditions above require (a,b) in the integer lattice given by the kernel modulo E of
    [[τ1, −τ2], [τ1+τ3, τ3]].
The matrix has entry gcd 1 (τ primitive) and nonzero determinant Q_τ divisible by E. Its Smith form shows this lattice has index exactly E in Z², regardless of nonunits. A shortest nonzero lattice direction has length O(sqrt(E)), is primitive in the lattice, and extends to a lattice basis. The perpendicular row spacing is determinant/length≫sqrt(E). Thus the (a,b) box of side O(B) is covered, on that lattice, by O(1+B/sqrt(E)) parallel affine lines. Since S≈B and E=S/g_e, this is O(sqrt(B g_e))≪sqrt(B d). Each line lifts affinely to the shape plane a+b+c=S. At fixed k, C3-285 bounds actual tuples on each line by X^ε uniformly, with no coefficient dependence. Thus for fixed t, after its divisor-many k and S, the count is O_ε(X^ε sqrt(B d)). No claim is made that this is divisor-many for generic t.

## 4. Small nonzero Q_t sector

Take 1≤C0 polynomial-height and restrict tuples admitting at least one above short certificate with
    0<|Q_t|≤C0 B.
At fixed d, possible primitive τ have height O(W_t/d) and 0<|Q_τ|≤C0 B/d². If upper bound <1 the bin is empty. Otherwise fix τ1 and Q_τ; the factorization
    (τ1+τ2)(τ1+τ3)=τ1²+Q_τ
gives divisor-many τ2,τ3 when the right side is nonzero. When it vanishes, |τ1|≤sqrt(C0 B/d²) and either τ2=−τ1 or τ3=−τ1, leaving O(W_t/d) choices for the other. This costs no more than the main product because C0 B/d²≥1. Thus the number of t at fixed d is O_ε(X^ε W_t C0 B/d³). Multiply by the fixed-t sqrt(B d) line-cover count and sum d using Σd^(-5/2)≪1. The total is
    O_ε(X^ε W_t B^(3/2) C0)
    = O_ε(X^ε K^(1/3) B^(13/6) C0).

At adjacent T21 scales A=T^(3−δ), B=T³, K=T^(1+4δ/3), 0≤δ≤1/10, choose C0=T^(1/20). This gives exponent 41/6+4δ/9+1/20 <7 uniformly. At historical T35 B=T^5,K=T³ the exponent before C0 is 71/6=11.833..., so same C0 is strictly below T^12 as well. Together with the separate zero-norm deletion this removes certificates with |Q_t|≤T^(1/20)B. The generic |Q_t| can be as large as W_t², much larger than this cut. No assertion that every shape has a small-norm certificate is made.

