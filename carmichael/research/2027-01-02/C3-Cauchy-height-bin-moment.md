# Restricted Cauchy kernel: exact rank/precision and projective-height obstruction

## Scope

This is a literal two-place rank approximation arising from actual Carmichael parameter rows, and a related bounded arithmetic rectangle count for the joint bin tensor. It establishes no new global exponent or full near-pair bound. In particular this note does **not** claim that the rational kernel is the same tensor as the changing residue-bin mask.

Let p>=2 be an integer, A,B dyadic scales, and let a_i in [A,2A) and b_j in [B,2B) be distinct positive integers within each list, with (a_i,p)=(b_j,p)=1. Set Q_ij=a_i b_j+p(a_i+b_j), K_ij=1/Q_ij. The identities for K apply on a complete rectangle; they do not require cross (a_i,b_j)=1. If restricting to a rectangle of actual physical rows, all cross masks must be satisfied; arbitrary cross-mask and bin deletion do not preserve the Cauchy determinant formula.

## 1. Exact separated approximation and local Smith data

Write u_i=a_i+p,v_j=b_j+p, so Q_ij=u_i v_j-p^2. For any integer r>=1 define
\[
K^{(r)}_{ij}=\sum_{h=0}^{r-1}p^{2h}u_i^{-h-1}v_j^{-h-1}.
\]
This matrix has rank at most r over Q and has exact remainder
\[
K_{ij}-K^{(r)}_{ij}=K_{ij}\left(\frac{p^2}{u_i v_j}\right)^r.
\]
The denominators are units modulo p because the input labels are. Thus the difference is zero modulo p^{2r} as a rational congruence (for every p, including composite and even p). At any prime ell dividing p its valuation is exactly 2r v_ell(p).

At the critical cap A=Z^13, B=Z^15, p≈Z^17, the relative remainder is \(\exp(-\Theta(r B/p))\) uniformly in the dyads, by log[(1+a_i/p)(1+b_j/p)]≈B/p. Taking r≈(p/B)log X, i.e. Z^2 log X up to constants, gives arbitrary fixed power-small relative real error. The same statement holds for the relative Frobenius error up to constants (all entries positive; each relative factor is at most the worst entry factor). This is a simultaneous real and modular low-rank approximation, but of the smooth rational kernel only.

For an n×n complete submatrix, the exact Cauchy identity is
\[
\det K=\frac{p^{n(n-1)}\prod_{i<j}(a_j-a_i)(b_j-b_i)}
                {\prod_{i,j}Q_{ij}}.
\]
To prove it, factor u_i^{-1} from each row and v_j^{-1} from each column; the remaining matrix has entries (1-x_i y_j)^{-1} with x_i=p/u_i, y_j=p/v_j. The standard Cauchy identity follows by multiplying the determinant by \(\prod_{ij}(1-x_i y_j)\). The numerator is alternating in each list; degrees force a constant times the two Vandermondes, with constant +1 by the Vandermonde specialization or leading coefficient of the geometric expansion. Now substitute x_i-x_j=p(a_j-a_i)/(u_i u_j), y_i-y_j=p(b_j-b_i)/(v_i v_j); all factors of u_i,v_j cancel.

For prime p and distinct a labels modulo p and distinct b labels modulo p, every k×k minor is a p-integral rational number of p-adic valuation exactly k(k−1), because p∤Q_ij and all displayed differences are units. Consequently the local Smith elementary divisor exponents of an n×n submatrix are 0,2,4,...,2(n−1): the sum of the first k exponents is the minimum valuation of a k-minor. The same statement extends to a rectangular complete chart up to its smaller dimension. At ell|p for composite p the formula remains valid with term k(k−1)v_ell(p) plus the valuations of the two Vandermonde products. There is no assertion that the Smith formula holds after masking entries.

For e_ij=a_i+b_j+p, the true rational numerator e_ij K_ij may be approximated by e_ij K^(r)_ij of rank at most 2r (split e=(a_i+p)+b_j); the exact remainder inherits the same entrywise relative factor and p-adic divisibility, possibly with additional numerator divisibility. Again, residues of this rational kernel determine the actual Theta and Omega phases, but passing through inverses, canonical representatives, digit windows and cross-masks is not a low-rank-preserving operation.

## 2. Projective height is genuinely large even on an actual row

At the prime-p cap choose a prime a in its dyadic interval (Bertrand's postulate for large A) and p prime >2B. Use all integer b in [B,2B) with (a,b)=1. These are actual physical unit rows, since (a,p)=(b,p)=1, and n=(1−o(1))B. Let d=a+p, c=ap, H=max_i b_i−min_i b_i<=B, and L=lcm_i(d b_i+c). We have gcd(d,c)=1. By elementary partial fractions,
\[
\frac{d^{n-1}}{\prod_i Q_i}=
  \sum_i\frac1{Q_i\prod_{j\ne i}(b_j-b_i)}.
\]
For example, the formula follows by evaluating the partial fractions of 1/prod(T+b_i) at T=c/d and multiplying the powers of d. For each i the product of nonzero absolute differences divides (b_i-min b)!·(max b-b_i)!, which divides H!: the distances to the left and right are distinct positive integers in the respective intervals. Multiplying by L·H! makes every term on the right integral. Since gcd(d,prod Q_i)=1, the displayed formula implies
\[
\prod_i Q_i\mid L\cdot H!,\qquad
\log L\ge\sum_i\log Q_i-\log H!.
\]
In the cap Q_i≈pB, n=(1−o(1))B and H<=B; hence log L≥(1−o(1))B log(pB)−B log B−O(B)≫B log p.

Scaling the rational row by this least common denominator gives primitive integer coefficients L/Q_i: for every prime ell there is an i for which v_ell(Q_i)=v_ell(L), so the gcd of the scaled coefficients is one (all finite max norms are 1). The global projective norm height (sum of log coefficient norms over all places, Euclidean at infinity) is therefore exactly log||L K||_F. It is at least log L−O(log X)≫B log p. A full rational kernel containing this actual row has height at least this order too: its common denominator is a multiple of L, and after scaling it again has gcd 1. Such a height is polynomially large in Z (at least Z^15 log Z), despite the simple arch and modular rank approximants. Thus a natural small-height premise for an adelic comparison transfer cannot simply be assumed.

This obstruction is specific to this rational kernel encoding, not a no-go for all tensor methods. Nor is the claim about a single rational tensor's projective height already a proof of any external adelic comparison theorem.

## 3. Actual separate-leg bin-incidence fourth moment

For fixed p define J=Bp/M,N=p/K and joint bins z=(floor(ceil J Theta_b), floor(ceil N Omega)) as in the first ATG/C3-568 note. Assume the cap including J,N>=1, M≈AK, J>=cN for a fixed positive c, p≈C, A<=B<p for large scales. Let H0=1+M/p≈1+AK/p. Set M_z(a,b)=1 on actual physical rows with joint bin z and zero otherwise, preserving all cross gcd masks. Let n_z=sum M_z. By the elementary bin equivalence, E_p(D_tail) is comparable to sum n_z^2 for D_tail>1.

Fix distinct a_1,a_2. If the rows (a_1,b),(a_2,b) are in the same bin, their Theta_b difference is at most 1/J in circle distance. The (b+p) inverse cancels; hence the centered integer numerator δ of the difference modulo bp satisfies |δ|≲bp/J≈M, and δ modulo p is fixed, because it is a_1^{-1}−a_2^{-1} modulo p. There are O(H0) possible δ. For each δ the congruence implies
b | a_1 a_2 δ−(a_2−a_1). This integer is nonzero for distinct positive a_1,a_2 (since a_1 a_2>|a_2−a_1|), and its magnitude is polynomial in X. The divisor bound gives at most X^epsilon choices of b per δ, uniformly in the actual masks. Thus there are O_epsilon(X^epsilon H0) admissible b for the fixed pair a_1,a_2, counting over ALL bins; any such b belongs to at most one common bin.

For fixed distinct b_1,b_2, replace Theta_b by Theta_a=(b^{-1}+(a+p)^{-1})/(ap) and the width by O(1/N), which is legitimate for same joint-bin rows: the exact complement identity Theta_a+Theta_b+Omega=e/(abp^2) mod 1 and J>=cN give |ΔTheta_a|_circle≲1/N because N|max e/(abp^2)|≲1 in the cap. The same argument gives O_epsilon(X^epsilon H0) possible a, as |δ'|≲ap/N≈AK≈M. No loss arises from the cross masks, since only necessary conditions are used.

For a pair (a_1,a_2) let c_z(a_1,a_2)=sum_b M_z(a_1,b)M_z(a_2,b). For distinct a's the above bound on sum_z c_z yields sum_z c_z^2≲X^epsilon H0^2. Hence the genuine monochromatic rectangles with distinct a and b (all four rows in the same joint bin), counted in all bins, are O_epsilon(A^2 H0^2 X^epsilon). At the cap this is Z^(28+o(1)) per p and Z^(45+o(1)) across p.

Moreover the diagonal a_1=a_2 contributes sum_z sum_a (sum_b M_z(a,b))^2≪X^epsilon(AB+B^2 H0) by the symmetric pair count. Expanding the fourth Schatten moment as trace((M_z M_z^*)^2) gives
\[
\sum_z\|M_z\|_{S_4}^4
\ll_\epsilon X^\epsilon (AB+B^2H_0+A^2H_0^2).
\]
At the cap the RHS is Z^(31+o(1)) per p and Z^(48+o(1)) in the aggregate. The matrices are the actual separated a,b legs, not a collapsed row index.

By Cauchy over the singular values, n_z^2=||M_z||_F^4<=rank(M_z)||M_z||_{S_4}^4. Thus the desired energy would follow if every relevant bin rank were O(Z^(1+o(1))), but this is **not proved** or expected merely from these estimates. A large bin can be a matching matrix of rank n_z and have no genuine rectangles at all, so the fourth-moment result does not alone imply the energy. This is a scope limit, not a counterexample to the actual C3 energy. The geometric spectral data of such a bin matrix would be its rank across the separated points; the arithmetic rectangle lemma preserves precisely the multiplicities that the collapsed tensor discarded.

## Verification and status

The accompanying exact integer/rational checks verify the Cauchy minors and partial fraction divisibility on finite charts, the geometric rank-r remainder, and the fixed-p codegree/Schatten estimates' key congruence on finite actual rows (not asymptotic constants). Energy independently audited the fixed-p rectangle and fourth moment proof, including the complement phase width and the fact that a matching matrix shows why no rank bound is implied. The determinant and height proof was separately independently reviewed. This is an internal structural note, not an external peer review or an invocation of the OpenAI arithmetic tensor geometry theorems.

**Independent Manuscript review receipt: scoped PASS** on exact determinant, minor valuations and Smith exponents, real remainder exp(−Θ(r B/p)) in cap, and lower height bound by partial fractions. The proof is only for the complete rational grid/dense coprime row; sparse extra masks and bin/primality selection break the formula. Composite local Smith exponents are uniform multiples of the exact prime exponents only when each label list is distinct modulo the prime factor in question.

