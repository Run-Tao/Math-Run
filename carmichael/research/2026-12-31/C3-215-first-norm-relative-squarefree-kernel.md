# Relative squarefree kernel of the first actual norm

Independently AI-audited arithmetic note, 31 December 2026. This is a restricted endpoint-sized count for the first norm relative to a prescribed nonzero integer family on the fixed base (a,k). The case F=1 is the large-squarepart Pell tail already proved in C3-81; the extension here permits arbitrary fixed polynomial-height F(a,k), with no gcd hypothesis, and states the endpoint-scale consequence. It is distinct from the norm gcd avoidance of C3-102/104 and from the row/pencil discriminant kernels in C3-172/179.

Let a<b<c be positive pairwise coprime integers in ordered dyadic boxes of polynomial height in X, let m,k positive, and assume the exact normalized equation
    k abc=m(ab+bc+ca)+a+b+c.
Write
    h=ak−m, N=am+1, t=1+a²k,
    U=hb−N, V=hc−N, P=UV=N²+ah.
The exact rearrangement is hbc=N(b+c)+a, which gives h>0 and
    U=(N b+a)/c>0, V=(N c+a)/b>0.
In particular
    P=(m²+k)a²+am+1,
    4P=(2am+1)²+D_t, D_t=4a²k+3>0.
These are the same norm identities as C3-81/104.

There is also a simple exact non-square observation. Since a<b<c,
    ah=N(a/b+a/c)+a²/(bc)<2N+1.
As ah>0, the integer P lies strictly between N² and (N+1)². Thus P itself is never a square on an actual ordered tuple. This does not bound its nonsquare squarefree kernel.

## General relative kernel theorem

For each allowed base pair (a,k), prescribe a nonzero integer F0(a,k) with |F0|≤X^C0 for a fixed constant C0. No regularity or polynomial dependence is necessary. It must be fixed independently of m,h and of the divisor choices. Put F=|F0|>0. Let sf(n) denote the positive squarefree kernel of a positive integer n, and suppose
    D=sf(F P)≤Dcut
on the tuples of interest.

Then the number of these actual tuples is
    ≪_epsilon,C0 X^epsilon A K Dcut,
where a≈A and k≈K (or 1≤k≲K). This holds without any coprimality assumption between F and P, and there is no growing family of F choices implicit in the bound.

Proof. Write F P=D z² with z>0 integral. The completed norm equation is
    [F(2am+1)]²−4 F D z²=−F² D_t.
For fixed (a,k,D), the right side is a nonzero fixed integer of polynomial height. Absorb the square part of 4 F D into z. If the remaining squarefree coefficient is one, factor the difference of squares and obtain divisor-many possibilities. Otherwise interpret the resulting integer pair in the maximal order of its real quadratic field. The algebraic integer has the prescribed signed norm −F² D_t. Each rational prime has at most two prime ideals above it, hence divisor-many integral ideals of that absolute norm, uniformly in the field. Generators of any principal ideal differ by units. Since both embeddings have polynomial-height upper bounds and, by the nonzero norm, inverse-polynomial lower bounds, their logarithms lie in an interval of O(log X). The absolute embedding greater than one of a nontrivial real quadratic unit is at least (1+sqrt(5))/2 by integral trace and norm ±1. Thus only O(log X) unit associates occur per ideal, uniformly in the field. This is the same elementary uniform bounded-height norm argument as in C3-81.

It follows that there are O_epsilon(X^epsilon) possible m,z for fixed a,k,D, including signs of any intermediate norm coordinates. Retain only positive integral m in the specified box. Then h=ak−m and the positive integer P are fixed. Enumerate the divisor-many positive factor pairs U,V with UV=P. Each determines the actual candidates
    b=(U+N)/h, c=(V+N)/h,
uniquely, discarding any nonintegral, coprimality, ordering, or other invalid choices. Consequently each fixed a,k,D contributes divisor-many actual tuples. Sum a,k,D to prove the theorem.

The same bound applies to any fixed finite list of prescribed nonzero F families, by union. A growing list must pay its cardinality; one cannot choose F=P or another expression depending on the unknown m after seeing an actual tuple.

## Endpoint scope and examples

At balanced critical boxes K≈M/A, the bound is
    X^epsilon M Dcut.
It reaches the desired box count M(ABC)^(1/3) for Dcut≤(ABC)^(1/3), with a strict power saving if the cutoff is smaller by a fixed power of X.

At the balanced T21 endpoint A=B=C=T³, M=T⁴, K=T, this allows Dcut≤T³. On the nearby ray A=T^(3−rho), B≈C=T³, M=T^(4+rho/3), K=T^(1+4rho/3), it allows Dcut≤T^(3−rho/3) for target T⁷. At the historical T35 box ABC=T¹⁴,M=T⁷ the endpoint cutoff is T^(14/3); C3-81's ordinary large-squarepart result instead compared with the historical T¹² candidate, and agrees with the F=1 norm argument.

For example F=1 recovers the ordinary small squarefree kernel of P. One can take F=D_t=4a²k+3, or any prescribed polynomial-height value, to allow large individual kernels sf(P) and sf(F) if they cancel in the product. C3-104 bounds high gcd(P,F) on its critical box but does not assert this relative-kernel Pell estimate with its endpoint scales and no gcd condition. This note claims only a modest extension of the existing actual-norm Pell tail, not a new generic route or a mandatory small-kernel condition. Generic large relative kernels remain unresolved.


## Abstract quadratic formulation and edge numerators

The same proof is not restricted to the particular first norm. The following is a useful single-base criterion.

For each fixed base (a,k), let x be an integer auxiliary coordinate such that fixing (a,k,x) admits O_epsilon(X^epsilon) actual tuples. Let
    f_{a,k}(x)=alpha x²+beta x+gamma
be a prescribed integral quadratic, positive on the tuples under consideration, with nonzero leading coefficient alpha and nonzero discriminant Delta=beta²−4 alpha gamma. All coefficient and solution heights are polynomial in X. Let F(a,k)>0 be another prescribed polynomial-height integer, fixed before x is chosen. If sf(F f_{a,k}(x))=D≤Dcut, write F f=D z² and complete:
    [F(2 alpha x+beta)]²−4 alpha F D z²=F² Delta.
For fixed (a,k,D) the right side is a nonzero polynomial-height integer. If alpha>0, this is the same real Pell or split difference-of-squares norm as above. If alpha<0, it is a positive definite imaginary quadratic norm; after absorbing square factors in the coefficient, there are again divisor-many possible algebraic integers of the given nonzero norm, since there are at most two prime ideals above each rational prime and at most six units in an imaginary quadratic field. Hence x has divisor-many possibilities uniformly, and the assumed actual completion estimate gives the same
    N≪_epsilon X^epsilon A K Dcut.
There is no such deduction for a zero discriminant or a zero leading coefficient: these exclusions are essential to the stated norm argument.

In the present normalized problem the coordinates x=m,h,b,c, or s=b+c all satisfy the required fixed-coordinate divisor completion. For m or h this is the first norm factorization already used. For b or c, the exact positive edge identities are
    U Q=t b²+ab+a²,   V Q=t c²+ac+a²,
    Q=ab+bc+ca,     U=h(a+b)−t,   V=h(a+c)−t.
For fixed a,k,b, enumerate Q as a divisor of t b²+ab+a², then c=(Q−ab)/(a+b), U from the quotient, h=(U+t)/(a+b), and m=ak−h. The c version is symmetric. For fixed s, h is a positive divisor of t s+a by hQ=t s+a; then Q and bc=Q−as are fixed, so at most two choices of ordered b,c.

For example each edge numerator R_{a,x}=t x²+a x+a², x=b or c, is a positive integral quadratic of discriminant −a² D_t≠0. Its relative-kernel condition sf(F R_{a,x})=D gives explicitly
    [F(2t x+a)]²−4F t D z²=−F² a² D_t,
and reaches the same endpoint cutoff D≤(ABC)^(1/3) in the normalized K≈M/A boxes. These criteria describe which further fixed-base quadratic relations, if found, would give endpoint-sized restricted counts. They do not assert the existence of a quadratic with nonzero discriminant whose relative kernel is necessarily small on every actual tuple.


Independent audit: PASS of fixed-base relative norm, edge numerator recovery, and the abstract nonzero-discriminant quadratic criterion, with the real/split/imaginary norm cases and the stated prior-work distinction. External human peer review pending.


## Moving relative polynomial: squarefree-overlap resultant sieve

There is a useful extension when the second factor is prescribed as a polynomial in m rather than a value fixed on (a,k). It uses the norm-gcd/resultant idea of C3-104 and the ordinary C3-81 Pell count. The shared kernel is itself squarefree, so the stronger direct half-power modulus split applies here without any discriminant-squarepart hypothesis or projected-root loss.

Let f(a,k,m) be a fixed integer polynomial, relatively prime to
    P(a,k,m)=(m²+k)a²+am+1
over the rational function field Q(a,k)[m]. Its resultant R(a,k)=Res_m(P,f) is a prescribed nonzero polynomial. On bases where R(a,k)≠0 the integral resultant identity implies gcd(P,f) | R(a,k). On a zero base, use the elementary estimate O_f(A+K+1) for the number of integer (a,k) in the dyadic ranges: view R as a polynomial in k, with finitely many a for which all its coefficients vanish; otherwise there are at most its fixed degree many k roots. Fixed a,k has O_epsilon(C X^epsilon) actual completions by fixing c and using the edge divisor identity above. Thus all zero-resultant bases cost
    O_epsilon,f(X^epsilon (A+K+1) C).
Tuples with f=0 are outside the positive squarefree-kernel definition and can be bounded in the same way: on a nonzero resultant base, the specialization f is not identically zero and has fixed-degree many m roots, each with divisor-many completions.

For f≠0 put D=sf(P |f|), D_P=sf(P), D_f=sf(|f|), and g=gcd(D_P,D_f). Then D_P/g and D_f/g are coprime and have product D, so D_P≤gD. Crucially g is a squarefree positive integer.

Fix 1≤Dcut≤C and G≥1. On the sector D≤Dcut, g≤G, the ordinary first-norm Pell theorem gives
    N_small ≪_epsilon X^epsilon AK G Dcut.

For g>G, on each nonzero resultant base (a,k), enumerate r=g as a divisor of R(a,k), divisor-many choices. Because r is squarefree, the monic quadratic root condition p0²−p0+t=0 modulo r has at most 2^omega(r) classes, by at most two roots over each prime field and CRT. This bound is uniform even at primes dividing the discriminant. Also gcd(a,r)=1 since P≡1 mod a, so each such class fixes m,h,N modulo r. We have gcd(h,P)=1, since hbc=N(b+c)+a makes gcd(h,N)=1 and P≡N² mod h. Split r=r1 r2 with r1|U,r2|V, possible primewise, with divisor-many choices. The larger split factor is ≥sqrt(r)>sqrt(G), and fixes b or c in one residue class modulo it by U=hb−N, V=hc−N. The number of that factor label is O(1+C/sqrt(G)), and fixing a,k,b or a,k,c leaves divisor-many actual completions. Hence
    N_large ≪_epsilon,f X^epsilon AK(1+C/G^(1/2))
on the nonzero resultant bases. No discriminant-root projection or separate deletion is needed here, precisely because g was a squarefree overlap rather than an arbitrary divisor with prime powers.

Choose G=(C/Dcut)^(2/3), valid for Dcut≤C. The combined bound is
    N(sf(P |f|)≤Dcut)
       ≪_epsilon,f X^epsilon [AK(1+C^(2/3) Dcut^(1/3))
                               +(A+K+1)C].
At endpoint K≈M/A, this reaches M(ABC)^(1/3) when Dcut≤AB/C and the zero-base term is within that target. In the balanced or nearby B≈C boxes this is the natural cutoff Dcut≤A, with a fixed power-smaller cutoff giving a strict saving. On the historical and adjacent critical boxes the zero-base term is strictly smaller by explicit exponents. This does not require a generic squarepart bound for D_t, nor does it apply to arbitrary moving functions with unproved resultants.

One concrete example is f=Delta_m=3m²+4k, the real common-form discriminant. It does not share a factor with P: their linear combination 3P−a² Delta_m=3am+3−a²k forces a hypothetical common root to m=(a²k−3)/(3a), where Delta_m=(a²k+3)²/(3a²)≠0 over Q(a,k). Even directly, gcd(P,Delta_m) divides 3(a²k+3)² by multiplying Delta_m by 9a² and substituting the linear congruence. Thus one may use this explicit positive prescribed integer in place of the general resultant, with no zero bases for positive a,k. The estimate controls small relative kernels of the actual first norm and real discriminant even if their individual kernels are large. It does not assert that such relative kernels are mandatory or typical.


Independent coordinating mathematical audit: PASS of the squarefree overlap, fixed nonzero resultant, divisor recovery and optimized endpoint cutoff. No generic relative-kernel assumption is made.