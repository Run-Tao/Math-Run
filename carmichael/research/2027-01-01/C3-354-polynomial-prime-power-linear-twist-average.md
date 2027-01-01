# Short-interval average of polynomial complete sums at arbitrary prime powers

January 1, 2027. An elementary p-adic stationary-tree strengthening of the bounded-prime-power quartic-Weil arc estimate. It is a general fixed-degree statement for additive linear twists. We do not assert an individual square-root estimate at singular prime powers, or novelty relative to existing prime-power exponential-sum theory.

## 1. General local statement

Fix an integer \(D\ge2\). Let \(p>D\) be prime, and let \(G(X)\in\mathbb Z[X]\) have degree at most D. Its *effective degree* d modulo p means that \(G\bmod p\) has degree d. Suppose \(2\le d\le D\); its leading coefficient in that degree is a p-unit, and coefficients of all higher degrees are divisible by p. Consider
\[
 S_{p^\nu}(u;G)=\sum_{x\bmod p^\nu}e_{p^\nu}(G(x)+u x),
 \qquad \nu\ge1.
\]
We prove a stronger pointwise majorant by residue-class indicators: there is a list of
\(O_D((1+\nu)^{d-2})\) residue classes \(\mathcal A_i\bmod p^{L_i}\), with nonnegative weights w_i, depending on G, such that
\[
 p^{-\nu/2}|S_{p^\nu}(u;G)|
 \ll_D \sum_i w_i\mathbf1_{u\in\mathcal A_i},
 \qquad  w_i\le p^{L_i},\quad w_i\le p^{(1/2-1/d)\nu}.
 \tag{1}
\]
A residue class of modulus one is allowed. The statement is useful because the weight is bounded both by its own progression modulus and by a fixed power of the full local modulus. The effect of p-adic degeneracies is therefore localized in actual linear-twist residue classes.

### Elementary quadratic and linear bases

If the effective degree is two, normalized square-root bounds are uniform for all u and ν, even if higher coefficients are present but divisible by p. For ν=1 this is the ordinary quadratic Gauss sum. For ν≥2, write x=x0+p y at a stationary residue; the derivative modulo p is linear with at most one root, and the coefficient of y² before rescaling has exact valuation two. Removing p² gives a new polynomial of effective degree two (and p^{2-1} times its complete sum at exponent ν−2), with no normalized loss. For ν=2 the local residue contributes at most p directly. Induction proves the bound. An effective degree-one polynomial with nonzero linear coefficient has zero complete sum at every ν≥1: at ν=1 this is additive orthogonality, and at higher ν summing the last p-adic digit annihilates every residue class.

## 2. The stationary residue tree

At a node of exponent ν≥2, use the stationary decomposition in residues x0 modulo p. Nonstationary residues contribute exactly zero: for example split off the last digit \(x\mapsto x+p^{\nu-1}z\) at fixed lower digits and sum z, obtaining the derivative condition \(G'(x_0)+u\equiv0\pmod p\). There are at most d−1 such residues for each u, since \(p>D\).

For a stationary residue, expand the part beyond the constant at x0:
\[
 G(x_0+p y)+u(x_0+p y)-G(x_0)-u x_0
   =p(G'(x_0)+u)y+\sum_{j=2}^D p^j c_j(x_0)y^j,
\]
where the \(c_j(x_0)\) are integral Taylor coefficients (integer binomial coefficients suffice). Define μ as the minimum p-adic valuation of these nonconstant coefficients. The stationary condition gives μ≥2; effective degree d ensures μ≤d, because the degree-d Taylor coefficient is a unit modulo p. If μ<ν, the residue contribution in absolute value is exactly
\[
 p^{\mu-1}\left|S_{p^{\nu-\mu}}(G_1+u_1 y)\right|,
 \tag{2}
\]
where the notation means the complete sum with polynomial \(G_1(y)+u_1 y\), as explained below. If μ≥ν, its contribution has magnitude at most \(p^{\nu-1}\), since the nonconstant polynomial is divisible by \(p^\nu\) there.

The μ=2 residues together cost only \(O_D(p^{\nu/2})\). Indeed after division by p² the effective degree of the new polynomial is at most two, because all terms of degree j>2 retain a factor p. If its quadratic coefficient is a unit, use the quadratic base. Otherwise the linear coefficient must be a unit by the definition of μ, and the complete sum is zero when ν−2≥1; the terminal case ν=2 is already immediate. There are at most d−1 stationary residues per u. Thus these terms give one uniform base contribution at each node, not a branching family depending on all possible x0.

Only μ≥3 needs further accounting. Its candidate representatives x0 lie among the roots of the fixed polynomial \(G''\bmod p\), at most d−2, independent of u. For a given candidate and possible μ<ν, the linear coefficient divisibility forces the residue class
\[
 u\equiv u_0:=-G'(x_0)\pmod {p^{\mu-1}}.
\]
If any fixed higher coefficient has valuation below μ this branch is empty. Otherwise write \(u=u_0+p^{\mu-1}u_1\) with a fixed integer representative u0. Dividing the expanded polynomial by p^μ produces precisely \(G_1(y)+u_1 y\) with integral fixed coefficients of G1. Its effective degree in degrees at least two is at most μ. Formula (2) holds because the original y ranges modulo \(p^{\nu-1}\), while the new phase has modulus \(p^{\nu-\mu}\): each residue in the latter occurs \(p^{\mu-1}\) times.

If the new polynomial has a unit coefficient in degree at least two, its effective degree \(d_1\ge2\) is independent of u1, and \(d_1\le\mu\). The residue class can then be enlarged to the whole indicated progression when taking upper bounds. If all coefficients of degree at least two vanish modulo p, the actual equality of the minimum to μ forces the linear coefficient to be a unit, hence the local nonterminal sum is zero. Values for which instead the minimum is larger than μ are handled by their own branch; they need not be included in this zero assertion.

After normalization by \(p^{\nu/2}\), the branch (2) has weight multiplier
\[
 p^{\mu/2-1},
]
consumes μ from the exponent, and constrains one further \(\mu-1\) linear-twist digits. A residue-class condition on u1 therefore lifts to one residue class on u with the accumulated exponents added. If the node is terminal with \(3\le\nu\le\mu\), require \(u\equiv-G'(x_0)\pmod {p^{\nu-1}}\), record weight \(p^{\nu/2-1}\), and stop. Its candidate x0 is again among the fixed roots of \(G''\). At ν=1 use the degree-d polynomial Weil bound, costing at most d−1 in normalized units; ν=2 is the direct derivative-root count. These fixed constants and the uniform μ=2 contributions are additive leaf/base constants, not factors multiplied at every level.

### Why the number and weights of classes stay controlled

If a nonterminal branch from effective degree d has μ=d and retains degree d, its candidate x0 must also be a root of \(G^{(d-1)}\bmod p\) whenever d≥3 (all lower Taylor coefficient valuations required by μ=d). This last polynomial is linear with unit leading coefficient since \(p>D\). Hence at most one degree-preserving branch is possible at any node. Every other nontrivial branch lowers the effective degree strictly, as \(d_1\le\mu<d\), or else finishes at a base. The total branching from any node is bounded in terms of D (at most D choices of μ for each of at most D fixed critical representatives).

Consequently the degree-d chain has length \(O(1+\nu)\), with only a bounded number of lower-degree subtrees attached at each step. Inducting on d, starting from the quadratic base, gives \(O_D((1+\nu)^{d-2})\) classes including the base contributions. In particular in the quartic case there is at most one continuing quartic chain, at most two cubic chains attached to each node, and each cubic chain has at most one singular continuation.

Along any branch, the sum of the consumed exponents is at most ν. Its weight exponent is a sum of \(\mu/2-1\), with analogous terminal term if necessary. For every consumed exponent μ≤d,
\[
 \mu/2-1\le \mu(1/2-1/d),\qquad \mu/2-1\le\mu-1 .
\]
The same inequalities apply to a terminal ν≤μ≤d. The first bounds the total weight by \(p^{(1/2-1/d)\nu}\); the second bounds it by the modulus of its accumulated u-class. Absorb all the fixed leaf/base constants into the implied constant in (1). This proves (1) rigorously, without treating any repeated derivative root as if it were a nonsingular Gauss sum.

## 3. CRT and an arbitrary interval of linear twists

Let q be a positive integer with every prime factor greater than D, and let F0 have degree D with leading coefficient a q-unit. At each local prime power its effective degree is then D. Chinese remaindering multiplies the local polynomial and the linear twist by a unit, so the local conclusion (1) applies and the residue classes may be pulled back by that unit.

Expanding the product of the local majorants, one selected class per prime gives either one class modulo \(\prod p^{L_i}\) by CRT or an empty set. Its combined weight is bounded by this product modulus and by \(q^{1/2-1/D}\). The number of choices of classes over all primes is
\[
 \prod_{p^\nu\Vert q}O_D((1+\nu)^{D-2})
 \ll_{D,\epsilon}X^\epsilon
\]
for polynomial-height q, by the ordinary fixed-power divisor bound. For an integer interval I of length L≥1, each selected class contains \(O(1+L/\prod p^{L_i})\) points. Multiplying by its weight gives \(O(L+q^{1/2-1/D})\). Therefore
\[
 \boxed{\displaystyle
   \sum_{u\in I}\left|\sum_{x\bmod q}e_q(F_0(x)+u x)\right|
      \ll_{D,\epsilon}X^\epsilon q^{1/2}
                     (L+q^{1/2-1/D}).}               \tag{3}
\]
The formula is uniform in the other coefficients of F0 and in the location of the interval. It applies also after a local CRT unit change to the u coordinate. No squarefree condition or upper bound on prime-power exponents is required.

## 4. Application to the exact quartic-Weil rational arcs

In the narrow-arc covariance chart, exact h,h' completion leaves q times a quartic complete sum with unit leading coefficient on the outer gcd mask \((dk k',q)=1\), and \((q,6)=1\). Thus (3) with D=4 allows arbitrary prime powers in q. The actual a-completion length \(L_a=q/A\) satisfies
\[
 q^{1/4}/L_a=A/q^{3/4}\lesssim1
\]
on these selected arcs (\(q\gtrsim H/C_0\)) as verified in the bounded-prime-power note. Applying (3) against the rapid dyadic u-decay, then summing the other two completion variables as before, gives the same smooth complete estimate \(O_\epsilon(X^\epsilon H^2/\sqrt q)\).

The selected signed narrow-arc contribution is therefore endpoint-compatible with *all* denominators q coprime to six, subject to the same numerator, outer unit and width restrictions; the bound remains
\(O_\epsilon(X^\epsilon\eta_0 A K^2 H^{3/2}/B)\), using \(\eta_0\le\rho^{2/3}\) at adjacent exponents. This does not cover nonunit outer gcd masks, the primes two and three, broader arcs, or generic minor arcs. No full variance or global C3 improvement is inferred.

Independent mathematical cross-check passed the effective-degree stationary tree, normalized weights, progression depth and CRT short-interval average. This averaged theorem does not assert a uniform square-root bound at every individual prime power. 
