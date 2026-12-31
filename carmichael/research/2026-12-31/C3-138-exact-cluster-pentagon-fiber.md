# An exact positive A2 cluster-fiber formulation for C3

Independently AI-cross-audited research note, December 31, 2026. The algebraic reduction and period-five obstruction are proved below. The requisite subpower fiber estimate remains conjectural.

## 1. Fixed smallest-factor chart

Write a three-prime Carmichael number as P Q R with P=am+1, Q=bm+1, R=cm+1 and 1≤a<b<c, gcd(a,b)=gcd(a,c)=gcd(b,c)=1. In the normal equation
kabc=m(ab+bc+ca)+a+b+c,
set N=am+1 and h=ak−m. Then the equation is exactly

hbc=N(b+c)+a,     h≡−m (mod a).

Positivity of the right-hand side forces h>0. For any fixed positive a,m, define the relaxed fiber F(a,m) to be the number of pairs a<b<c, pairwise coprime to each other and a, satisfying this equation with positive integral h≡−m (mod a). We deliberately do not impose primality of N,bm+1,cm+1: it is an upper-bound relaxation. Conversely, a point of this fiber recovers k=(h+m)/a positive integral and the normal equation. If all three factors are prime, it gives the relevant Carmichael triple.

Equivalently, b|(Nc+a) and c|(Nb+a), with h determined by the displayed identity and the extra congruence h≡−m mod a. Since b,c are coprime, the two divisibilities give bc|N(b+c)+a.

## 2. Integer pentagon and normalization

Introduce positive integers
d=(Nc+a)/b=hc−N,     v=(Nb+a)/c=hb−N.
The fixed-(a,m) fiber is exactly the constrained positive integer pentagon
  b d = N c + a,
  c h = d + N,
  d v = N² + a h,
  h b = v + N,
  v c = N b + a.
Indeed the third follows by expanding (hc−N)(hb−N), and conversely the first two imply the original fiber equation.

Put
(u0,u1,u2,u3,u4)=(N b/a, N c/a, d/N, a h/N², v/N).
Then the pentagon becomes
u_i u_(i+2) = 1+u_(i+1)    (all indices modulo 5).
This is the standard coefficient-free A2 cluster/Lyness pentagon. The normalization is a bijection of this constrained integer fiber to positive rational points with scaled-integrality conditions u0,u1∈(N/a)Z_{>0}, u2,u4∈(1/N)Z_{>0}, u3∈(a/N²)Z_{>0}, order and pairwise-coprimality on b,c,a, and h≡−m mod a.

The recurrence and its period-five property are classical, not a new claim: Fomin–Zelevinsky, Cluster algebras I: Foundations, https://arxiv.org/abs/math/0104151 ; Hone–Kouloukas, Deformations of cluster mutations and invariant presymplectic forms, https://arxiv.org/abs/2107.11866 . The latter explicitly identifies the Lyness five-cycle with type A2. The Carmichael near-square divisor chart is classical: Shallue–Webster, [Tabulating Carmichael numbers n=Pqr with small P](https://antsmath.org/ANTSXV/papers/ANTS-XV_webster-shallue.pdf), Theorem 3, records Pinch's equivalent factorization with Δ=CD−P². This note organizes these relations as an exact cluster-fiber problem; no priority claim for the normalization without further literature review.

## 3. Coprime incidence and integrality

As gcd(N,a)=1 and gcd(a,b)=gcd(a,c)=1, hbc=N(b+c)+a implies gcd(N,bch)=1 (reduce modulo any common prime). From bd=Nc+a and vc=Nb+a also gcd(N,dv)=1 and gcd(a,dv)=1. The congruence h≡−m mod a does not force gcd(a,h)=1.

Adjacent variables around the integer cycle (b,c,d,h,v) are pairwise coprime: (b,c) by hypothesis; gcd(c,d)|a by bd=Nc+a; gcd(d,h)|N by ch=d+N; gcd(h,v)|N by hb=v+N; gcd(v,b)|a by vc=Nb+a. Thus each prime divides at most two of the five variables, and any two such vertices are nonadjacent. The five gcds on the nonadjacent pairs are pairwise coprime, and removing them from each incident variable leaves pairwise coprime residuals (a residual may retain primes of one incident gcd if exponents differ). This yields an exact arithmetic incidence graph, not a random graph.

All normalized u_i are S-integers for primes S dividing aN, but NOT generally S-units: numerator primes outside S are allowed. The usual S-unit theorem cannot simply bound this fiber.

## 4. The iteration obstruction, proved

For x,y>0 start the recurrence x0=x,x1=y and x_{n+2}=(1+x_{n+1})/x_n. Direct expansion gives
x, y, (1+y)/x, (1+x+y)/(xy), (1+x)/y, x, y.
The sequence repeats after five steps (the positive fixed point is a special period-one case). Hence the cyclic map is exactly periodic, not a mechanism that drives heights downward.

More generally the positive-integer exchange xyz=A x+B y+C, x'=yz−A, yields x' z x=B x'+C z+AB. The coefficient triple changes (A,B,C)→(B,C,AB). Normalize X=A x/C, Y=B y/C, Z=C z/(AB), so XYZ=X+Y+1. The mutation becomes
(X,Y,Z)→((1+Y)/X,Z,X),
the square of the five-periodic Lyness map on the pair (X,Y). Coefficients may grow in the unnormalized chart, but their normalized variables complete exactly the same finite cycle. Therefore a formal repetition of these exchanges cannot on its own supply a contracting sequence of exponent bounds. A genuine descent must change the arithmetic fiber or extract a strict numerical counting gain from the denominators/positivity.

A related elementary prohibition: for fixed positive N,a there is no nonconstant polynomial family b(t),c(t),h(t) over ℚ with positive values on an unbounded real interval, all satisfying hbc=N(b+c)+a. If both b,c nonconstant, the degree of the nonzero product hbc exceeds the degree of the right side. If b is a nonzero constant, then c(hb−N)=Nb+a is a nonzero constant by positivity, forcing c,h constant; similarly for c. This does not rule out nonpolynomial integer families or prove subpower growth.

## 5. The exact sufficient endpoint inequality

Conjectural uniform cluster-fiber bound:
for every ε>0, F(a,m)≪_ε (am+1)^ε for all a,m≥1.
A weaker sufficient average estimate is
sum_{am≤Y} F(a,m) ≪_ε Y^{1+ε},
or the corresponding version restricted to b,c producing integers ≤X.

Proof of conditional implication: P=am+1 is the smallest factor, so a≤b≤c and P≤X^(1/3). Then
C3(X) ≤ sum_{am≤X^(1/3)} F(a,m).
The uniform inequality would imply C3(X)≪ X^(1/3+ε), since sum_{am≤Y}1≤Y(1+log Y). The average inequality implies the same directly. Neither has been established here; uniformity over relaxed fibers is stronger than the desired C3 conclusion and may fail. This finite-fiber problem is equivalent to an arithmetic point-counting problem on the displayed positive cluster surface, with specified denominator and coprime constraints, independent of a chosen finite exponent sequence.

What is unconditionally known from the chart: since h≥1, dividing hbc=N(b+c)+a by c gives b≤2N+a/c<2N+1, hence b≤2N and c=(Nb+a)/(hb−N)≤2N²+a. Also h<2N/a+1, so h≡−m mod a gives O(1+N/a²) possible h. For each fixed h, (hb−N)(hc−N)=N²+ah and positivity give divisor-many (b,c). Hence
F(a,m) ≪_ε N^ε (1+N/a²).
On a dyadic box b≈B, c≥b, the sharper count is N^ε(1+N/(aB)). In particular the conjectural subpower bound already holds in a≥√N or h-range subpower sectors, and near-diagonal c−b≤N^ε by the two relations b|N(c−b)+a and c|N(b−c)+a. The generic b,c comparatively small against N remains open. For context, the Shallue–Webster paper treats fixed-smallest-factor tabulation with nearly linear average computational cost per smallest factor, not a subpower count theorem. No stronger fixed-p counting theorem was located in this limited source check.

Small brute-force falsification only, a=1, N=10,30,100,300,1000,3000 gave fiber sizes 1,2,4,4,12,4, respectively (enumerated b≤2N and divisors c|Nb+1, required c>b and b|Nc+1). These data neither prove nor reasonably test subpower asymptotics. No polynomial counterfamily found, but the conjecture is unverified.

## 6. Next target without exponent fitting

Study the pentagon with adjacent-coprime coordinates, fixed a,N, h congruence. The exact integer constraint 0<a h<2N+1 (from a<b≤c) puts d v strictly between N² and (N+1)²; simultaneously d,v≡−N mod h and gcd(d+N,v+N)=h (since gcd(b,c)=1). The fixed-fiber problem can therefore be attacked as an incidence count of divisors of near-square values N²+a h having a large common translated gcd. A subpower count uniformly, or a power saving averaged over N in an amplifiable framework, would be qualitatively new. The near-square property alone is not enough: summing divisor estimates over h only yields the unconditional bound above. Avoid claiming an S-unit theorem or a recursive contraction from formal periodic mutation.

## 7. Symbolic Lean verification

[C3ClusterPentagon.lean](C3ClusterPentagon.lean) proves the integer factorization, general coefficient exchange, and all five integer pentagon identities from the full fixed-fiber equation, for universally quantified integer parameters. Lean 4.19.0 compiled these three symbolic theorem declarations successfully. This formalizes the polynomial identities only; it does not formalize the positivity and denominator arguments, period-five rational dynamics, or conjectural subpower estimate.

## 8. Positive Plücker geometry and a stronger arithmetic obstruction

The five variables are also the diagonal minors of the two-by-five matrix
\[
 \begin{pmatrix}1&0&-N&-d&-h\\0&1&b&c&1\end{pmatrix}.
\]
For columns in increasing order, the five boundary minors \(P_{12},P_{23},P_{34},P_{45},P_{15}\) are \(1,N,a,N,1\), and the five diagonal minors \(P_{13},P_{14},P_{24},P_{25},P_{35}\) are \(b,c,d,h,v\). For example \(P_{34}=bd-Nc=a\), \(P_{45}=ch-d=N\), \(P_{35}=bh-N=v\). Hence all ten minors are positive; the Ptolemy/Plücker relations are precisely the five pentagon identities. This places the fixed-parameter integer fibers in a positive pentagonal frieze with fixed boundary coefficients, together with the additional order, divisibility and coprimality constraints of section 2. The [friezes-with-coefficients literature](https://www.numdam.org/articles/10.5802/alco.180/) gives related structural classifications; the classical boundary-all-one classification cannot be invoked for these varying boundary coefficients. We do not assert that the known classification supplies the required uniform count.

In fact the arithmetic obstructs the cyclic descent more strongly than period five alone. In lowest terms the denominators of \(u_0,u_1\) are both \(a\); those of \(u_2,u_4\) are both \(N\), and that of \(u_3\) is \(N^2\), by the coprimalities of section 3. Here \(N>a\), \(N>1\). In a canonical normalized pair \((N'b'/a',N'c'/a')\) satisfying the original coprimalities and \(N'=a'm'+1\), both reduced denominators are exactly \(a'\). Every different adjacent pair in the old pentagon has *unequal* reduced denominators and so cannot be a new canonical pair at all. Even dropping coprimality and merely demanding integral rescaling to a new pair forces \(N\mid a'\) for every nontrivial rotation, hence \(N'\ge N+1\). Thus these rotations do not offer a height-decreasing induction.

The [symbolic Lean Plücker verification](C3ClusterPlucker.lean) proves all ten displayed integer minor identities for universally quantified parameters satisfying the full fixed-fiber equation and definitions of \(d,v\), compiled under Lean 4.19.0 (exit 0).

An elementary improvement to the fiber bound of section 5 is \(F(a,m)\ll_\varepsilon N^\varepsilon(1+\min(N/a^2,\sqrt{N/a}))\). Indeed split at \(b=\sqrt{N/a}\). Below it each fixed \(b\) gives divisor-many \(c\mid Nb+a\); above it the \(h\)-range and congruence give \(O(1+\sqrt{N/a})\) choices for \(h\), then divisor-many factor pairs. This is still far short of the uniform subpower fiber target.

## 9. A weaker, imbalance-adaptive sufficient cluster estimate

The uniform subpower fixed-fiber conjecture in section 5 is stronger than necessary. Let \(F_{a,m}(B,C)\) count the constrained fiber with \(b\asymp B,c\asymp C\). A weaker sufficient target, either pointwise or after averaging over \(a\asymp A,m\asymp M\), is
\[
 F_{a,m}(B,C)\ll_\varepsilon X^\varepsilon(BC/A^2)^{1/3}.
\]
Indeed, summing over the \(O(AM)\) choices of \(a,m\) gives exactly \(M(ABC)^{1/3}X^\varepsilon\le X^{1/3+\varepsilon}\). This automatically adjusts the permitted fiber size to the imbalance of the three normalized factors. The equivalently sufficient averaged divisor incidence in C3-137 uses fixed \(a,b\) instead of fixed \(a,m\), so the two forms offer distinct arithmetic routes to the same endpoint. Neither is established in the generic region.
