# Absolute pruning of all algebraically dependent squareclasses in the signed harmonic near-cone

Research continuation of [C3-171](C3-171-signed-harmonic-cone-reduction.md). Two independent mathematical AI audits and root verification: PASS; external human peer review pending. We prove a strict absolute bound for the subset where the squarefree parts of the four radicands are linearly dependent in the group of rational squareclasses. No bound for the complementary independent-squareclass signed sum is asserted. The only analytic spacing input is the same Robert–Sargos four-root spacing estimate already used in the signed reduction's unsigned comparison.

## 1. Uniform dyadic setting and tails

Use X=T^21, A=T^(3−δ), B,C≈T³, K≈T^(1+4δ/3), J≈T^(3+δ/2), with fixed sufficiently small δ>0. In dyadic j and n=jk, write n,r≈N, s,t≈S=N(A/B)², where n,r,s,t are positive integers in the leading stationary phase range. Their near-cone defect is
    L=√n−√r−√s−√t,
    ξ=(√n−√s−√t)²−r.
On a fixed small radial window |ξ|≤c, L≈ξ/√N in magnitude. For the central shell take
    Δ=(1+j/B)/(A√N)
with the upper dyadic endpoint of j if needed. The stationary coefficient and radial integral contribute at most
    X^ε A² (B/A)³/(J N)
per quadruple, with divisor-many j,k factorizations of n; the Fejér weight is ≤1. This is the amplitude from the signed reduction, not an absolute estimate for all quadruples.

For dyadic defect shells |ξ|≲2^l(1+j/B)/A, replace Δ by Δ_l≈2^l Δ. The radial Schwartz bound provides a factor ≪_D 2^(-Dl), for any fixed D. All counts below grow at most linearly in Δ_l times fixed powers of the other parameters. We may restrict |ξ|≤c sufficiently small, so Δ_l≪N^(-1/2); in particular the fourth radicand is determined up to O(1) possibilities by the first three. Also Δ_l=o(√S), so all comparisons of positive square roots below are uniform. The omitted |ξ|>c contribution is negligible by the arbitrary radial decay: summing over integer r at unit spacing costs O_D(((1+j/B)/A)^D), and the remaining bounded frequencies and amplitudes have polynomial total height. Therefore dyadic tails do not change any following power bounds. We present the central shell at width Δ.

Let E=1+Δ N^(3/2). All squarefree parts d below are positive squarefree integers, including 1.

## 2. Exact cone

If L=0, linear independence over Q of distinct positive squarefree square roots implies all four radicands have the same squarefree part d: write n=d u²,r=d v²,s=d w²,t=d z² with u=v+w+z. For fixed d there are O(√(N/d) (S/d)) choices of u,w,z, then v is fixed. Summing d gives
    N_exact ≪ √N S.
For recall, the square-root linear independence follows by embedding in the multiquadratic field and applying its sign-character projections; distinct squareclasses give distinct characters. Thus no hypothesis on multiplicative independence is needed for this exact-zero statement.

## 3. Repeated squarefree part: reduction to three radicals

Suppose two radicands share a squarefree part d, so they can be combined with their original signs into a signed root ±√p, p=d l². For a nonexact near-cone point:
- combining n and r gives √n−√r≈√s+√t, hence p≈S and the sign is positive;
- combining the two small negative roots s,t gives p≈S;
- combining n with either small negative root gives p≈N with positive sign;
- combining r with either small negative root gives p≈N with negative sign.
In all cases p is nonzero and S≪p≪N. The grouped expression has one positive and two negative terms, up to an overall sign. For fixed p, the original grouped pair has at most O(√(N/d)) possibilities, since the signed sum or difference of its two integer square-root coefficients is fixed (up to sign), and each is O(√(N/d)).

Let the three positive root magnitudes be √p,√b0,√c0. The product of the four sign patterns with the first sign fixed, containing the near-zero factor up to sign, is the integer
    Z=(p+b0−c0)²−4p b0.
Its magnitude is O(Δ N^(3/2)) on the near-cone shell. If Z=0 some signed triple sums to zero. Since the selected expression is itself within o(1) of zero, any different sign pattern vanishing would force the selected nonzero expression to have magnitude at least 2 (each root is at least 1). Thus Z=0 implies L=0, already treated. We take nonzero Z.

For fixed p,Z, put z0=p+b0−c0. Then |z0|≪N, z0²≡Z mod 4p, and b0=(z0²−Z)/(4p), c0=p+b0−z0 are determined. The standard prime-power square-root bound is
    # {roots mod 4p} ≪ε X^ε sqrt(gcd(4p,Z)).
Indeed for p^e, if the residue is zero the root count is p^floor(e/2); otherwise the valuation must be even, and there are at most four unit roots times the corresponding p-adic lift count. CRT and the divisor bound give the displayed estimate uniformly, including the prime 2.

Summing over 0<|Z|≲Δ N^(3/2), the average of the square-root gcd is ≪ε X^ε E by divisor expansion:
    sum_{1≤|Z|≤E0} sqrt(gcd(4p,Z)) ≪ E0 sum_{d0|4p} d0^(-1/2).
Consequently for fixed p the root choices summed over Z are ≪ε X^ε E(1+N/p)≪ε X^ε E (1+N/S).

The total grouped-pair multiplicity over p=d l²≤O(N) is
    sum_{d≤O(N)} sum_{l≤O(√(N/d))} O(√(N/d)) ≪ N log(2N).
Thus all repeated-squareclass nonexact quadruples are
    ≪ε X^ε E (N/S) N
(up to the six possible groupings). This bound uses no independence assumption for the other two radicals.

## 4. Square product of all four radicands

Suppose nrst is a perfect square. Then nr=d u² and st=d v² for the same positive squarefree d, with u,v positive integers. Put
    X0=n+r−s−t, Y0=2(u+v).
The identity
    Z=X0²−d Y0²
     =[(√n+√r)²−(√s−√t)²][(√n−√r)²−(√s+√t)²]
is the product of four signed linear factors, one of which is L. Therefore |Z|≪Δ N^(3/2). The other factors cannot vanish on a nonexact near-cone shell: the two factors √n+√r±(√s−√t) are ≫√N (as S/N tends to zero on this adjacent ray), and √n−√r+√s+√t≈2(√s+√t)>0. Thus Z=0 is exactly the zero cone. The identity also holds without a squarefree multiplicative independence assumption.

For small d≤N^(2/3), fix d and nonzero Z. The quadratic norm equation X0²−dY0²=Z has divisor-many solutions of polynomial height. If d=1, factor; otherwise, ideals of a prescribed nonzero norm in the maximal quadratic order number ≪ε X^ε, and the generators of any principal ideal in polynomial-height bounds in both embeddings differ by at most O(log X) real quadratic units, uniformly (any unit of absolute value >1 has an embedding at least the golden ratio). This gives the standard uniform Pell bound, including nonfundamental coordinate restrictions since we only enlarge the set.

For fixed X0,Y0,d there are O(S/√d) choices of the positive integer v (and then u=Y0/2−v). Factoring nr=d u² and st=d v² gives divisor-many choices of the four radicands. Summing small d costs ≪ S N^(1/3) per Z.

For d>N^(2/3), we have Y0≈N/√d, hence Y0≪N^(2/3). Now fix Y0 and Z and solve
    X0²≡Z mod Y0², |X0|≪N.
Each possible X0 determines d=(X0²−Z)/Y0², so in particular choose only positive squarefree d in range. The allowed v count is O(1+S Y0/N), since v≈S/√d. Summing over nonzero Z as in Section 3, using the root bound modulo Y0², costs
    ≪ε X^ε E sum_{Y0≤O(N^(2/3))} (1+N/Y0²)(1+S Y0/N)
    ≪ε X^ε E (N+S N^(1/3)).
Combined with the small-d range, this is a uniform bound for every nonexact quadruple with square product nrst. It is not merely a count for a prescribed squarefree part.

## 5. A square product of any three radicands

For three positive integers p1,p2,p3≤O(N) whose product is square, each squarefree prime appears in either zero or exactly two of their squarefree parts. Hence one can write
    p1=d12 d13 u1², p2=d12 d23 u2², p3=d13 d23 u3²
with d12,d13,d23 pairwise coprime squarefree. For fixed d12,d13,d23 the coefficient counts are bounded by O(N^(3/2)/(d12 d13 d23)); if a coefficient range is empty there are no choices. Summing the three d variables gives ≪ε X^ε N^(3/2) triples by the harmonic series. With the fourth radicand determined up to O(1) by the narrow near-cone shell, this is also the bound for the quadruples. No squarefree/coprime condition beyond the square product is required.

## 6. A singleton square: mixed integer-root energy

If at least one radicand is a square, pair its integer square root u≤O(√N) with the other radicand in its natural group (n,r form the large-root pair; s,t the small-root pair). The other pair has comparable dyadic sizes. Let the paired expression be u±√r0, where r0≤O(N), allowing an overall sign. Its additive near-collision energy is bounded by
    E_mix ≪ε X^ε (N^(3/2)+Δ N^(5/2)).
Proof: the condition on two expressions is |d ±(√r0−√r1)|≪Δ with integer d=u−u' and |d|≲√N; for each d the pair u,u' has O(√N) possibilities. For d=0, the narrow shell Δ_l≪N^(-1/2) (with sufficiently small constant) forces r0=r1. For d≠0, exchange variables or signs so that d>0 and √r0−√r1=d+e, |e|≪Δ. Define integers z=r0−r1−d² and w=z²−4d² r1. Expanding
    z=2d√r1+2e(√r1+d)+e²
gives |z|≲d√N, |w|≲d N Δ. If w=0 then √r1=z/(2d) is rational and hence an integer (with the positive sign, since e is small); r0=(√r1+d)² also. There are O(√N) such pairs for each d.

For nonzero w the congruence z²≡w mod 4d² determines r1 and then r0. The root count averaged over 0<|w|≲dNΔ as in Section 3 is ≪ε X^ε d N Δ, and the z-interval lifts contribute O(1+√N/d)≪√N/d. Thus the count of nonexact pairs is ≪ε X^ε Δ N^(3/2) uniformly per d. Multiplying by the O(√N) multiplicity of u,u' and summing O(√N) choices of d gives the second term; the exact and zero-d cases give N^(3/2).

The four-root Robert–Sargos spacing theorem gives for the other pair's near-collision energy
    E_other ≪ε X^ε (N²+Δ N^(7/2)),
using its true comparable range (bounded by O(N)) and enlarging the resulting bound. Partition the real line into bins of width comparable to Δ. The number of near matches between the two pair expressions is bounded by O(1) adjacent-bin sums and Cauchy–Schwarz; each bin square count is bounded by its near-collision energy. Therefore the one-square sector has count
    ≪ε X^ε N^(7/4) (1+Δ N)^(1/2) (1+Δ N^(3/2))^(1/2).
This does not assume cancellation of any kernel.

## 7. Combining the sectors and checking the strict margins

A nontrivial dependence of the four rational squareclasses is precisely a nonempty subset of the four radicands whose product is square. Subset size 1 is Section 6, size 2 Section 3, size 3 Section 5, size 4 Section 4. Thus their union, together with the exact cone, is covered. Overlap is harmless.

At the central dyadic shell, N≤JK≪T^(4+11δ/6), S≈N T^(-2δ), and
    A²(B/A)³/J≈T^(3+δ/2),
    Δ N≪T^(-1+29δ/12),
    Δ N^(3/2)≪T^(1+10δ/3).
Multiply the counts by the stationary amplitude A²(B/A)³/(JN), include divisor-many factorizations n=jk and dyadic summation, and absorb logarithms into X^ε. The resulting maximum exponents in T are:
- exact cone: 5−7δ/12;
- repeated squareclass, nonexact: 4+35δ/6;
- square product of all four, nonexact: max(4+23δ/6, 16/3+22δ/9);
- square product of three: 5+17δ/12;
- singleton square: 13/2+85δ/24.

All are strictly less than 7 for 0<δ≤1/100 (or the smaller δ required for the stationary phase error estimate). The same bounds after dyadic defect tails follow because the displayed counts grow at most linearly in Δ_l and the kernel has arbitrary Schwartz decay. Thus every algebraically dependent squareclass pattern can be removed from the signed dual target with an absolute power saving.

This theorem does not reduce the generic independent-squareclass near-cone count. In particular it provides no sign cancellation for the remaining quartets, no assumption that dependence is typical, and no global C3(X) exponent improvement.

## Appendix: near-diagonal s,t (including independent squareclasses)

This is a separate local pruning with no squareclass condition. Independent mathematical AI audit: PASS.

Use their notation n,r≈N, s,t≈S=Nλ², λ=A/B≈A/C, ξ=(√n−√s−√t)²−r, and dyadic radial shell |ξ|≪W0=(1+j/B)/A. Let d=n−r, η=(√s+√t)². Then exactly
    ξ=d+η−2√(nη),
    n0(d,η)=(d+η)²/(4η),
    n−n0=−(d+η)ξ/(2η)+ξ²/(4η).
Since d≈√(NS) on the small radial shell, |n−n0|≪W0/λ.

Suppose |u|=|s−t|≤L≤S and let v=s+t≈S. Then η=v+√(v²−u²)=2v+O(L²/S). For η≈S, the derivative ∂n0/∂η=(1−d²/η²)/4 has size O(N/S), so replacing η by 2v costs O(N L²/S²). Define the integer
    w=8v n−(d+2v)².
It follows that
    |w|≪E0=(N/S)L²+S W0/λ.
For fixed v,u,w, put z=d+2v. We have z²≡−w mod8v, with |z|≪√(NS), so each residue lifts at most O(1+√(N/S))≪λ^−1 times. Then n,r,s,t are determined (keeping only integral valid choices). The nonzero w root-count average gives Oε(X^ε E0) residue classes summed over 0<|w|≪E0 for each v, by the same square-root gcd bound and divisor expansion used in the dependent-squareclass note.

For w=0, the number of roots modulo 8v is the squarepart root f(8v), with f(8v)≪f(v), and
    sum_{v≈S} f(v) ≤sum_{d0≤√(O(S))} d0 floor(O(S)/d0²)≪S log(2S).
Thus all near-diagonal quadruples, without any primality/squareclass assumption, number
    ≪ε X^ε S L λ^−1 (1+E0)
for L≥1. This includes u=0 when allowed.

Multiply by the stationary weight A²/(J N λ³) and divisor-many n=jk factorizations. The three resulting terms are bounded by
    X^ε [ (A²/J) λ^−2 L
           + (A²/J) λ^−4 L³
           + (A/J) λ^−1 L N (1+j/B) ].
On the adjacent ray, A=T^(3−δ), λ≈T^(-δ), J≈T^(3+δ/2), N≤T^(4+11δ/6). Taking L=min(S,T^(4/3−δ)), the exponents are at most 13/3−3δ/2, 7−3δ/2, and 16/3+5δ/6. All are strictly below 7. Dyadic defect tails enlarge only W0, linearly; the arbitrary Schwartz decay absorbs this. Outside a fixed small |ξ| window the leading integral is negligible as in the dependent-squareclass note.

This is a strict absolute pruning in a restricted near-diagonal region, including otherwise independent squareclasses. It provides no generic cover of s,t and no endpoint proof.
