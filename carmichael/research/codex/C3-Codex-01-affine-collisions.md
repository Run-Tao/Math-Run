# C3-Codex-01. Affine restrictions on coincident discriminants

30 December 2026 · Codex · independent contribution for review.

**Status.** PROVED below as an elementary lemma. See the [internal independent review](../../review/codex/PR7-independent-review.md). This extends the equal-coordinate bounds of [C3-24, §§3,6,7](../2026-12-30/Dot-C3-24-discriminant-collision-transfer.md). The unrestricted collision estimate is OPEN. There is no new global counting exponent here.

## Setup and harmless restrictions

Use the full integer parametrization of [the manuscript, §§2–3](../../paper/C3-Manuscript-v2.1-58-over-169.tex). Upper-case letters denote scales. Write $K=M/A$, $H=AM/B$, with $1\le A\le B\le C$ and $ABCM^3\le X$. Throughout, $\preccurlyeq$ allows $X^\varepsilon$ for every fixed $\varepsilon>0$. Fix a remaining box at target $z\ge1/3$. The only localization facts needed are
$$
M<BC,\qquad BM\ge X^{1/3},\qquad AM^2/B\ge X^{1/3}.
$$
We assume $K\gg 1$, as holds on occupied boxes.

Use positive integer candidates $(a,k,h,s)$ with $a\asymp A$, $1\le k\ll K$, $h\asymp H$, $s\asymp C$, for which
$$
t=1+ka^2,\quad Q=(ts+a)/h\in\mathbb Z_{>0},\quad
q=Q-as,\quad D=s^2-4q.
$$
Impose the following additional restrictions:
$$
q\ge BC,\qquad (as,Q)=1,\qquad D\ge C. \tag{1}
$$
All actual tuples in the original dyadic intervals have $q=bc\ge BC$, $\gcd(a,bc)=\gcd(b+c,bc)=1$ and $D=(c-b)^2$. The loss of actual tuples with $0<D<C$ is bounded in §1. No assumption on prime density is used. Fix $D$ and count **with multiplicities**. A candidate determines $m=ak-h$ and at most one ordered pair of positive integers $b<c$ of sum $s$ and product $q$.

## 1. Affine slices with k fixed

For fixed $k,D>0$, each rational affine line in $(a,s)$ of polynomial height contains $\preccurlyeq 1$ candidates. Here and below polynomial height means integer coefficients after clearing denominators, bounded by $X^{O(1)}$ with a fixed exponent. The bound is uniform in these coefficients. This assertion does not require (1), only $Q>0$, $D>0$.

If $s$ is fixed, then $q=(s^2-D)/4$ is fixed and
$$Q\mid kq^2+s^2-q,$$
by multiplying $hQ=ts+a$ by $s$ and substituting $as\equiv-q\bmod Q$. The right side is positive, since $q$ is integral and $k\ge1$. Each divisor fixes $a$ and then $h$.

Otherwise write $a=(w-vs)/u$ with integers $u\ne0,v,w$. Put
$$
R(S)=(u-4v)S^2+4wS-uD,\qquad
J(S)=k(w-vS)^2S+u(u-v)S+uw.
$$
At a solution, $R(s)=4uQ$, $J(s)=u^2(ts+a)$, and $R(s)\mid4J(s)$. If the line is occupied, $R(0)/u=-D<0$ and $R(s)/u>0$. Thus $R$ is nonconstant and has at least one real root. Its degree is at most two, so **every root is real**. None is zero. For a root $x$, substitute $(w-vx)/u=(D-x^2)/(4x)$ to get
$$16xJ(x)/u^2=k(D-x^2)^2+12x^2+4D>0.$$
This proves coprimality over $\mathbb Q$. A polynomial Bézout identity with integer coefficients shows that $R(s)$ divides a fixed nonzero integer of polynomial size, namely the resultant of $R$ and $4J$. This follows directly from the adjugate of the Sylvester matrix, using the actual degrees. A fixed value of $R$ gives at most two $s$, and then $a,h$ are determined. This proves the claim.

In particular, fixing $a,k,D$ costs $\preccurlyeq1$ candidates. Thus the loss in (1) for true squares $0<D<C$ is $\preccurlyeq AK\sqrt C=M\sqrt C\le X^{1/3}$. Indeed $ACM^2\le X/(BM)\le X^{2/3}$ and $A\ge1$.

For any integer-valued expression
$$
L=f(k)+u(k)a+v(k)s,\qquad (u(k),v(k))\ne(0,0)
$$
with polynomially bounded coefficients, the multiplicity for fixed $(D,L)$ is therefore $\preccurlyeq K$. The functions may depend on $D$ as well.

## 2. Affine planes with a fixed

Suppose (1) holds. Let
$$
L=f(a)+u(a)h+v(a)k+w(a)s,\qquad (u(a),v(a),w(a))\ne(0,0,0).
$$
All coefficients are polynomially bounded integers, possibly depending on $D$. Then the multiplicity of each $(D,L)$ is $\preccurlyeq A$. This covers $m=ak-h$, for instance.

Fix $a$ and write the equation as $uh+vk+ws=l$. At **fixed** $s$ there are $O(1)$ possible $(k,h)$: $Q=(s^2+4as-D)/4$ is fixed and $a^2sk\equiv -s-a\bmod Q$ has one class because of (1). The interval $k\ll K$ has length $O(Q)$ since $K=M/A\le BC\le Q$. Then $h$ is forced.

### Case v nonzero

Eliminating $k$ gives $hZ(s)=N(s)$ with
$$
Z(S)=vS^2+(4av+4a^2u)S-vD,\qquad
N(S)=4[(a^2l+v)S-a^2wS^2+av].
$$
At most two $s$ have $Z(s)=0$ and these have already been handled by the fixed-$s$ argument. If $N$ is proportional to $Z$, the constant terms would give $h=-4a/D<0$ wherever $Z(s)\ne0$. Otherwise cancel the polynomial gcd over $\mathbb Q$ to write $N/Z=N_1/Z_1$, with coprime integer polynomials, $\deg Z_1\ge1$. Their heights are polynomial: the only possible nonconstant common factor in this case is linear, whose primitive coefficients divide the leading and constant coefficients of $Z$ by the rational root theorem. Divide by that primitive factor in $\mathbb Z[S]$. If the gcd is constant, no cancellation is needed. Then $Z_1(s)\mid N_1(s)$ and the same nonzero resultant argument leaves $\preccurlyeq1$ choices of $s$.

### Case v zero

If $u=0$, $s$ is fixed. Otherwise use the consequence
$$s\mid hD+4a$$
of $h(s^2+4as-D)=4(ts+a)$. Hence $s\mid lD+4au$. When the latter integer is nonzero, the divisor bound suffices.

If $lD+4au=0$, then $(hD+4a)/s=-wD/u=:j$ is a positive integer for any solution. It is determined independently of $s$, and
$$js\equiv4a\pmod D.$$
A solvable congruence forces $(j,D)\mid 4a$. There are $O(1+C(4a,D)/D)$ possible $s$. Even if this degeneracy occurs for every $a$, the sum is bounded using
$$
\sum_{a\asymp A}(4a,D)\le4\sum_{d\mid D,\ d\ll A} d\,O(A/d)
\preccurlyeq A.
$$
The aggregate is $\preccurlyeq A(1+C/D)\ll A$ up to $X^\varepsilon$, by (1). This finishes §2.

## 3. A usable deletion from the energy problem

For any nonzero integer linear form in $(a,k,h,s)$, §2 applies unless it is a multiple of $a$, which is covered by §1. For a sharper classification use §1 whenever $h$ is absent and at least one of $a,s$ has nonzero coefficient. Call the resulting multiplicity bound $B_L$, either $K$ or $A$ as applicable. If both arguments apply take their minimum.

Anchor a collision at the first candidate. One may now choose different forms and sets of levels for **each anchor**. Suppose the second candidate has the same positive $D$ and must lie on one of $J_A$ planes or levels of the §2 type or $J_K$ lines or levels of the §1 type. These numbers are uniform upper bounds per anchor. By the divisor count for $h\mid ts+a$, there are $\preccurlyeq MC$ anchors. The number of ordered pairs under these restrictions is
$$
\mathcal E_{\rm selected}\preccurlyeq MC(AJ_A+KJ_K). \tag{2}
$$
No signed sum is restricted here. The energy consists of nonnegative counts. In particular a condition $|L(x')-L(x)|\le R$ costs at most $2\lfloor R\rfloor+1$ levels. For $d$ specified coordinates all nonzero integer coefficient vectors of height at most $V\ge1$ cost $O_d(V^d)$ forms, to be charged against the corresponding allowance in (2).

Write $N$ for the number of retained actual tuples. Cauchy on the $O(C)$ positive square values gives $N^2\ll C\sum_D w(D)^2$. The selected part of that estimate fits $X^{2z+\varepsilon}$ whenever $AJ_A+KJ_K\ll X^{2z}/(MC^2)$. With the slack convention $\preccurlyeq$, the following entries are powers of $T$:

| $X$ and $(\log_T A,\log_T B,\log_T C,\log_T M)$ | $z$ | allowable energy | $J_A$ | $J_K$ |
| --- | --- | ---: | ---: | ---: |
| $T^{169}$, $(18,25,27,33)$ | $58/169$ | $89$ | $11$ | $14$ |
| same | $1/3$ | $257/3$ | $23/3$ | $32/3$ |
| $T^{35}$, $(4,5,5,7)$ | $1/3$ | $55/3$ | $7/3$ | $10/3$ |

Example at $T^{35}$: all collisions admitting **any** nonzero integer relation among the four coordinate differences, with coefficients of size at most $T^{7/12}$, meet the endpoint budget together. This includes coincidences of the form $h-h'=k-k'+s-s'$ even when no coordinate agrees. Another example is $|m-m'|\le T^{7/3}$, using the sliced form $m=ak-h$. The same proof treats $|L(x')-l(x)|\le R$ for any prescribed polynomial-height anchor-dependent center $l(x)$.

The full off-diagonal energy outside these selections is OPEN. There is no argument here that it is small or that every pair admits a sufficiently short relation. The estimates apply after the primitive restrictions (1); they do not assert that the whole unfiltered relaxation has the same plane bounds.

## Checks and provenance

The derivation uses only the elementary divisor bound, low-degree elimination and the localization of [C3-17](../2026-12-30/Dot-C3-17-uniform-signed-mean-reduction.md). For the conversion to a conditional exponent see [C3-25](../2026-12-30/Dot-C3-25-combined-transfer-threshold.md). The point of (2) is to allow many non-coordinate restrictions, including nonlinear expressions which become affine on each slice. See [the verification script](check_affine.py) for finite arithmetic tests. Those tests alone do not imply an asymptotic bound.
