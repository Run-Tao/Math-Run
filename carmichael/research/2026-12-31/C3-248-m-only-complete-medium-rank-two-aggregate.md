# C3-248 — Actual low-gcd triple moment: complete medium-lcm rank-two deletion

Research proof, 31 December 2026. This combines the independently developed rank-two projection estimate, complementary relative-gcd matching count, and fiberwise collinearity removal. It is an **unconditional actual m-only aggregate deletion throughout the rank-two range**, not a proof of the remaining higher-lcm triple moment or the C3 endpoint. No primality or extra \(k\)-integrality is imposed.

## 1. Setting and fiberwise exceptional triples

Let \(q=bc\asymp Q=BC\), \(s=b+c\asymp B\), \(B\asymp C\), \(A\lesssim B\), and \(a_i\asymp A\). Retain actual ordered coprime \(b,c\) and distinct ordered neighbors \(a_1,a_2,a_3\), each with \((a_i,q)=1\) and one positive \(m_i\) in the common short interval of scale \(M\ll Q\), satisfying
\[
m_i+\bar a_i\equiv-\bar s\pmod q.
\]
For each \(a_i,b,c\), the short interval guarantees uniqueness of \(m_i\). Write
\[
\Lambda=Q/M,\qquad J=A/\Lambda=AM/Q\gtrsim1,\qquad
G=\lceil Q/M\rceil,\qquad G_s=\lceil(AB)^{1/3}\rceil.
\]
All heights are polynomial in the ambient parameter \(X\). As elsewhere \(\ll_\varepsilon X^\varepsilon\) absorbs divisor and logarithmic losses by using arbitrarily small exponents in intermediate steps.

We use the previously proved unconditional high-\(\gcd(a,s)\) neighbor deletion and high-mutual-gcd heavy-fiber deletion. After these, at most \(O_\varepsilon(X^\varepsilon AM)\) total neighbors have been deleted, and the remaining fibers of sufficiently large degree \(R\) have \(\gg R^3\) ordered distinct triples satisfying
\[
\gcd(a_i,a_j)<G,\qquad \gcd(a_i,s)<G_s.
\tag{1}
\]

Two further unconditional fiberwise removals are useful.

* Equal rational resonance values: put \(D_i=m_i a_i s/(a_i+s)>0\). For each fixed edge and fixed rational \(D=P/N\) of polynomial height, \(N a_i s m_i=P(a_i+s)\) implies \(a_i\mid Ps\), so a \(D\)-class contains only divisor-many neighbors. Triples with any equal \(D_i,D_j\) therefore cost \(O_\varepsilon(X^\varepsilon R^2)\).
* Collinear reciprocal triples: consider the planar points \((1/a_i,m_i)\). Two distinct actual neighbors cannot have the same \(m\), since their inverses modulo \(q\) would agree and the \(a\)-interval is shorter than \(q\). Hence any line through two distinct such points has nonzero rational slope \(H\), giving \(m=H/a+H_0\) with polynomial-height rationals \(H,H_0\). Clearing denominators, \(r a m=N+S a\) with a fixed nonzero integer \(N\), so every neighbor on that line satisfies \(a\mid N\). Again there are divisor-many neighbors per line and \(O_\varepsilon(X^\varepsilon R^2)\) collinear triples.

Fibers of degree \(R\le X^{2\varepsilon}\) cost at most \(O(QX^{2\varepsilon})\ll X^{2\varepsilon}AM\). For other fibers the two exceptional triple counts are \(o(R^3)\), choosing the intermediate divisor exponent sufficiently small. Thus the positive LT3 transfer can require, in addition to (1), all three \(D_i\) distinct and the three points \((1/a_i,m_i)\) noncollinear, while still counting \(\gg R^3\) permitted triples. These deletions do not presume a bound on the generic triple codegree.

## 2. Rank-two structure for fixed labels

Fix ordered labels \(a_1,a_2,a_3,s\) and let
\[
L=\operatorname{lcm}(a_1,a_2,a_3,s),\qquad c_i=L/a_i+L/s,\quad d=\gcd(c_1,c_2,c_3),\quad C=(c_1,c_2,c_3)/d.
\]
The vector \(C\) is primitive. The product \(q\) is a unit modulo \(L\) by all individual coprimality masks. Choose \(t=\bar q\bmod L\) in \(1\le t<L\), and set \(n_*=(qt-1)/L\). The actual congruences give
\[
m_i=n_*c_i-q z_i,\qquad w_i=t c_i-L z_i=(Lm_i+c_i)/q
\]
for integers \(z_i,w_i\). In particular \(c_i\asymp L/A\), \(0<w_i\ll L/\Lambda\). Define \(K_L=L/(A\Lambda)\). In vector form,
\[
z=\frac{t}{L}c-\frac{w}{L}
\]
is within distance \(O(1/\Lambda)\) of the real line through \(C\).

Assume
\[
L\le c_0 A\Lambda^2
\tag{R2}
\]
for a sufficiently small fixed \(c_0>0\) depending on the fixed comparison constants. For any two occupied integer vectors \(z,z'\) for these **same labels**, the integer determinant \(\det(C,z,z')\) is bounded in absolute value by \(O((L/(A d))\Lambda^{-2})<1\), since subtracting their components parallel to \(C\) leaves two transverse errors \(O(1/\Lambda)\). Thus every such determinant vanishes. The distinct-\(D\) condition implies
\[
c_i z_j-c_j z_i\ne0\quad(i\ne j),
\tag{2}
\]
because \(D_i=L m_i/c_i\) and \(m=n_*c-qz\). Hence if there is any occupied vector, it is not parallel to \(C\), and all occupied vectors lie in a unique rational plane containing \(C\). Write \(v=(v_1,v_2,v_3)\) for the sign-normalized primitive integral normal to this plane, \(Y=\|v\|\). It is uniquely determined by the fixed labels throughout the occupied range.

The saturated lattice of integer vectors in this plane has rank two. Its primitive element \(C\) extends to an integral basis \((C,V)\). The cross product \(C\times V\) equals \(\pm v\): a saturated rank-two lattice in \(\mathbf Z^3\) has primitive normal and covolume \(\|v\|\). Every occupied \(z\) has unique integral coordinates \(z=x C+y V\), and (2) implies \(y\ne0\) and all \(v_i\ne0\). From \(c\times z=-(c\times w)/L\) we have
\[
|d y|Y=\|c\times z\|\ll L/(A\Lambda)=K_L.
\]
Thus \(1\le Y\ll K_L\) on occupied labels and \(O(K_L/(dY))\) possible nonzero integers \(y\) (with the constant chosen to cover the occupied range). For fixed \(y\), projection along \(C\) in \(z=(t/L)d C+O(1/\Lambda)\) puts \(x\) in an interval of length \(d+O(1)\), centered at a shift depending on \(y,V\). Since \(d\ge1\), this gives \(O(d)\) possibilities for \(x\). There are consequently \(O(K_L/Y)\) possible \(z\)'s.

For each such \(z\), the identity \(w_i=t c_i-Lz_i\), with \(w_i=O(L/\Lambda)\), restricts \(t\) to an interval of length \(O(A/\Lambda)=O(J)\). Here \(J\gtrsim1\), so integer-part errors are harmless. Each \(t\) that survives is a unit modulo \(L\), and \(q\) is fixed to its inverse class modulo \(L\); this allows \(O(1+Q/L)\) choices of \(q\). Each \(q\) has divisor-many ordered factor pairs \(b,c\), and imposing their sum \(s\) and all actual neighbor restrictions only decreases the count.

Thus for all fixed occupied labels and their unique normal the actual triple-codegree obeys
\[
\boxed{\quad \ll_\varepsilon X^\varepsilon\,\frac{L M^2}{Q^2Y}(1+Q/L).\quad}
\tag{3}
\]
This follows since \(K_LJ=L/\Lambda^2=L M^2/Q^2\). One may alternatively obtain (3) from the scalar-step count at fixed \(C\times z\) in the weighted-normal note, retaining an additional gcd factor if useful; it is not necessary here.

## 3. Counting labels for a fixed normal by complementary support pairs

Orthogonality \(v\cdot c=0\) gives
\[
\frac{v_1}{a_1}+\frac{v_2}{a_2}+\frac{v_3}{a_3}+\frac{v_0}{s}=0,
\qquad v_0=v_1+v_2+v_3.
\tag{4}
\]
Also \(v\cdot m=0\) since \(m=n_*c-qz\). If \(v_0=0\), the three vectors \((1,1,1)\), \((1/a_1,1/a_2,1/a_3)\), \((m_1,m_2,m_3)\) are orthogonal to the same nonzero \(v\), and hence their determinant is zero. This is exactly the collinearity already deleted in section 1. Thus all four coefficients in (4) are nonzero in our count.

Write \(x_1=a_1,x_2=a_2,x_3=a_3,x_4=s\), and for this paragraph abbreviate the four fixed coefficients in (4) by \(v_i^*\) (\(v_4^*=v_0\)). Define prime-level support factors \(d_S\) for nonempty \(S\subseteq\{1,2,3,4\}\): for every prime \(p\) and level \(\ell\ge1\), insert one \(p\) into \(d_S\) for \(S=\{i:v_p(x_i)\ge\ell\}\). Then \(x_i=\prod_{S\ni i}d_S\), \(L=\prod_S d_S\), and incomparable supports cannot share primes because a prime's level supports form a nested chain.

The private singleton factor \(d_{\{i\}}\) divides \(v_i^*\). Indeed each of its prime powers records the excess valuation of \(x_i\) over all the other labels; multiplying (4) by \(L\), the coefficient \(L/x_i\) is a unit at that prime, while every other term contains that excess prime power. Thus, for a fixed normal, the four singleton factors admit only divisor-many choices. Denote
\[
P=\prod_{|S|=1}d_S,\qquad F_k=\prod_{|S|=k}d_S\ (k=2,3,4),\qquad W=\prod_i x_i\asymp A^3B.
\]
The exact identities are
\[
L=P F_2F_3F_4,\quad W=P F_2^2 F_3^3 F_4^4,\quad
F_2=\frac{L^3 F_4}{P^2 W},\qquad P\ge L^2/W.
\tag{5}
\]

Separate the **pair-cancellation** case of (4), where some two terms sum to zero. The complementary two then also sum to zero. For each fixed normal and one of the three pairings, both positive label ratios are prescribed. One pair is an \(a_i,a_j\) pair, whose gcd is \(<G\) by (1); the other pair is an \(a_k,s\) pair, whose gcd is \(<G_s\). Since a fixed ratio determines the labels from their positive gcd, there are \(O(GG_s)\) choices of labels. This includes repeated ratios or multiple possible pairings, by a constant union bound.

In the no-pair-cancellation sector, dyadically partition \(L\asymp U\) and each support factor \(d_S\), a subpower number of bins. Among the three complementary matchings of size-two supports
\[
(12,34),\quad(13,24),\quad(14,23),
\]
choose one whose product is at least \(F_2^{1/3}\), denoting its two factors by \(x=d_S\) and \(y=d_{S^c}\). This choice can be made by the dyadic sizes up to fixed constants, and by a union of three possibilities if needed. Fix all other factors. Multiplying (4) by \(L\), exactly one of \(x,y\) occurs in each of the four summands, according to which of the two complementary supports omits its label. Hence the resulting equation is
\[
A_1 x+A_2 y=0
\]
with integer coefficients fixed by the other factors and the normal. If either coefficient vanishes at an occupied pair then both vanish, which is exactly a pair cancellation between the two terms in one group (and between the two terms in the other group), excluded here. Thus both are nonzero. Since \(x,y\) correspond to incomparable supports, \((x,y)=1\); their positive ratio determines them uniquely.

Consequently, for fixed normal and each such dyadic factor bin, the number of possible labels is at most a constant times the product of the unfixed non-singleton factors, giving \(O_\varepsilon(X^\varepsilon (U/P)/F_2^{1/3})\). This is also valid if the chosen factor sizes are bounded. From (5) it follows that, for the whole dyadic \(L\asymp U\) range,
\[
\boxed{\quad \#\{\text{no-pair-cancellation labels for fixed normal}\}
\ll_\varepsilon X^\varepsilon\, (A^3B)^{2/3}U^{-2/3}.\quad}
\tag{6}
\]
Indeed the product bound is comparable to \(W^{1/3}P^{-1/3}F_4^{-1/3}\), at most \(W^{2/3}/U^{2/3}\) by \(P\ge L^2/W\) and \(F_4\ge1\). The singleton factors, chosen from divisors of the four nonzero coefficients, and all dyadic bins contribute only \(X^\varepsilon\). No coprimality of exceptional factors with nested supports was assumed.

## 4. Weighted normal aggregate

Fix a dyadic \(L\asymp U\) satisfying (R2) with a suitably smaller constant at its upper endpoint; and a dyadic normal norm \(Y\asymp\|v\|\). There are \(O(Y^3)\) primitive normal candidates (a crude count of integer vectors suffices). On the other hand, summing \(L\asymp U\) and its four divisor labels gives only \(O_\varepsilon(X^\varepsilon U)\) total possible labels, **not multiplied by the number of normals**, since each occupied fixed label has a unique normal in the rank-two range.

For the no-pair-cancellation class put \(Z=(A^3B)^{2/3}/U^{2/3}\); for the pair-cancellation class put \(Z=GG_s\). By the preceding section, the number of occupied labels in the dyadic bin is
\[
\ll_\varepsilon X^\varepsilon\min(U,Z Y^3).
\]
Multiplying (3), and using
\[
\frac{\min(U,Z Y^3)}Y=\min(U/Y,Z Y^2)\le U^{2/3}Z^{1/3}
\]
(by splitting at \(Y=(U/Z)^{1/3}\)), then summing the subpower number of primitive normal norm dyads, proves
\[
\boxed{
\begin{aligned}
T_{\rm no\ pair\ cancel}(L\asymp U)
 &\ll_\varepsilon X^\varepsilon\frac{M^2}{Q^2}
    (U+Q)\,U^{4/9}(A^3B)^{2/9},\\
T_{\rm pair\ cancel}(L\asymp U)
 &\ll_\varepsilon X^\varepsilon\frac{M^2}{Q^2}
    (U+Q)\,U^{2/3}(GG_s)^{1/3}.
\end{aligned}}
\tag{7}
\]
All these counts are for actual ordered triples in actual product-pair fibers, after the unconditional deletions in section 1. Summation over dyadic \(U\) up to the rank threshold costs only a subpower factor; both displayed bounds increase with \(U\). The separate previously proved low-lcm estimate \(\ll_\varepsilon X^\varepsilon M U\) for \(L\le U\) is compatible, but not needed to make (7) cover the full medium rank range. If \(K_L<\) an appropriate fixed constant then (2) already excludes occupation.

## 5. Endpoint scale transfer: all of the rank-two range is controlled

At exact balance \(A\asymp B\), \(Q\asymp B^2\), \(M\asymp B^{4/3}\), \(\Lambda\asymp B^{2/3}\), \(G,G_s\asymp B^{2/3}\). The rank threshold is \(U_r\asymp B^{7/3}\) with a sufficiently small fixed constant. Since \(U_r\gg Q\), evaluate the monotone bounds at \(U_r\). The first term of (7) has exponent \(79/27<3\), and the pair-cancellation term exponent \(3\). Thus the **entire** medium range \(L\le c A\Lambda^2\) has actual permitted triple mass \(O_\varepsilon(X^\varepsilon B^3)\). Hölder on \(O(Q)\) actual edge labels contributes \(Q^{2/3}B=B^{7/3}\), the desired balanced endpoint scale for this portion.

More generally when \(U_r\gtrsim Q\), substituting the rank threshold into (7) gives respectively
\[
O_\varepsilon\left(X^\varepsilon A^{19/9}B^{2/9}Q^{8/9}M^{-8/9}\right),\qquad
O_\varepsilon\left(X^\varepsilon A^{16/9}B^{1/9}Q^{5/3}M^{-5/3}\right),
\]
using \(G\asymp Q/M\), \(G_s\asymp(AB)^{1/3}\) in the hard ranges. The factor \(1+Q/U\) was retained in (7), so one can use (7) directly if \(U_r<Q\).

On the adjacent T21 ray \(A=T^{3-\delta}, B=T^3,Q=T^6,M=T^{4+\delta/3}\), \(U_r\asymp T^{7-5\delta/3}\). For \(0\le\delta\le3/5\), these two triple exponents are \(79/9-65\delta/27\) and \(9-7\delta/3\), at most 9, strict in the pair case for fixed positive \(\delta\). If \(\delta>3/5\) and the stated hard-range hypotheses still apply, use \(U_r<Q\) directly in (7), obtaining exponents \(70/9-20\delta/27\) and \(8-2\delta/3\), again below 9. The endpoint transfer uses exponent 9, not the stronger sufficient target \(A^3=T^{9-3\delta}\) (although the first term also satisfies the latter in the nearby hard range). Hölder adds \(Q^{2/3}=T^4\) and a cube root, so the whole medium sector contributes at most the desired \(T^{7+\varepsilon}\), with strict fixed-gap margin off balance.

At historical T35 scales \(A=T^4,B=T^5,Q=T^{10},M=T^7\), \(U_r\asymp Q=T^{10}\). The two exponents are \(110/9\) and \(114/9\), both below 15. Hölder adds \(20/3\) and their cube roots, strictly below \(35/3\). Again exponent 15, not 12, is the relevant allowable aggregate for an individually controlled sector.

Thus after the unconditional heavy-gcd, large-\(\gcd(a,s)\), equal-\(D\), and collinear deletions, the entire low and medium rank-two lcm regime is unconditionally harmless. A decomposition of the positive remaining triple sum allows these controlled pieces to be added to the eventual treatment of the residual. The only remaining lcm portion of this triple route is
\[
L>c_0 A Q^2/M^2
\]
(up to fixed comparison constants), where occupied projection vectors need not have a single plane normal. This higher-lcm actual aggregate triple problem is still OPEN. No full LT3 or global C3 endpoint is asserted.

**Independent review status:** the complementary-support count, rank-two plane count, weighted optimization and collinearity deletion passed independent geometry, arithmetic/analytical and coordinating checks. No external human peer review. The high-lcm rank-three-capable actual sample is unresolved; the global candidate remains 178/525.


## 6. Beyond the automatic rank-two threshold: pair-cancellation fiber deletion and full-rank volume

This addendum broadens the unconditional lcm deletion further at the endpoint scales. It does not handle all high lcm.

### 6.1. Delete pair-cancellation triples directly in fibers

A triple with a normal as in (4) exhibiting pair cancellation necessarily has, after relabeling the three neighbors,
\[
v_i/a_i+v_j/a_j=0,\qquad v_k/a_k+v_0/s=0,\qquad
v_0=v_1+v_2+v_3 .
\]
Write \(v_i=\alpha a_i,\ v_j=-\alpha a_j,\ v_k=\beta a_k,\ v_0=-\beta s\) with nonzero rational \(\alpha,\beta\). The coefficient sum gives \(\alpha(a_i-a_j)=-\beta(a_k+s)\). Furthermore the normal annihilates \(m\), so
\[
\alpha(a_i m_i-a_j m_j)+\beta a_k m_k=0,\qquad
\frac{a_i m_i-a_j m_j}{a_i-a_j}
=\frac{a_k m_k}{a_k+s}=\frac{D_k}{s}.
\tag{8}
\]
For any fixed ordered distinct pair \(a_i,a_j\) in one actual fiber, the left side determines a single polynomial-height rational \(D_k\) by (8). By section 1's equal-\(D\) divisor-class bound there are only \(X^\varepsilon\) possible third neighbors. The union over the three choices of paired positions therefore costs \(O_\varepsilon(X^\varepsilon R^2)\) triples in a degree-\(R\) fiber. This is absorbed with the same small-fiber and large-fiber deletions as the collinear/equal-\(D\) exceptions. One can pre-delete every triple satisfying any such (8), without knowing whether a rank-two normal will arise.

After this deletion the pair-cancellation normal branch of (7) is unnecessary. Only the no-pair-cancellation bound is needed whenever a rank-two plane exists.

### 6.2. Split labels by their actual occupied rank, not by a sufficient size threshold

For fixed labels \((a_1,a_2,a_3,s)\), take the span of the primitive vector \(C\) and all occupied integer \(z\)-vectors from section 2, after the preceding fiber deletions. The span cannot be one-dimensional, by the distinct-\(D\) condition (2). If it is two-dimensional, its unique primitive normal exists regardless of whether (R2) holds. Every argument in sections 2--4 for rank-two labels uses (R2) only to guarantee that uniqueness. Hence the no-pair-cancellation bound
\[
T_{\rm rank\,2}(L\asymp U)
\ll_\varepsilon X^\varepsilon\frac{M^2}{Q^2}(U+Q)U^{4/9}(A^3 B)^{2/9}
\tag{9}
\]
continues to apply to this subset of labels at **any** lcm scale \(U\).

For labels of occupied rank three, a separate elementary volume count applies. All their \(z\)'s lie in the symmetric convex cylinder \(K\) of parallel radius \(O(\|c\|)\) along \(C\) and perpendicular radius \(O(1/\Lambda)\), by \(z=(t/L)c-w/L\). Choose the fixed cylinder constants large enough that \(C\in K\) as well. Its volume is
\[
\operatorname{vol}(K)\ll L/(A\Lambda^2).
\]
By the rank-three assumption there exist three linearly independent integer vectors in \(K\). To see the corresponding lattice-point bound with no shape assumptions, let \(\Gamma\subset\mathbf Z^3\) be the sublattice generated by any three such vectors, of index \(D_\Gamma>0\); let \(P_\Gamma\) be their half-open fundamental parallelepiped. Then \(P_\Gamma\subset3K\) by symmetry and convexity, and its volume is \(D_\Gamma\). For each fixed coset of \(\Gamma\) in \(\mathbf Z^3\), the translates \(z+P_\Gamma\) for distinct \(z\in K\) in that coset have disjoint interiors and lie in \(4K\). Thus their number is at most \(\operatorname{vol}(4K)/D_\Gamma\). Summing the \(D_\Gamma\) cosets proves the elementary bound
\[
\#(K\cap\mathbf Z^3)\ll\operatorname{vol}(K)\ll L/(A\Lambda^2).
\tag{10}
\]
This argument is valid even for extremely skew cylinders and needs no independent assumptions about successive minima.

As before, each fixed \(z\) allows \(O(J)\) choices of \(t\), then \(O(1+Q/L)\) choices of \(q\) by inversion modulo \(L\), and divisor-many actual ordered factor pairs. Multiplying (10) with \(J=A/\Lambda\), the rank-three fixed-label codegree is
\[
\ll_\varepsilon X^\varepsilon (L+Q)/\Lambda^3.
\]
For a dyadic \(L\asymp U\), the total possible labeled quadruples are \(O_\varepsilon(X^\varepsilon U)\) by summing \(L\) and its divisors. Hence
\[
\boxed{\quad T_{\rm rank\,3}(L\asymp U)\ll_\varepsilon
 X^\varepsilon\, U(U+Q)/\Lambda^3.\quad}
\tag{11}
\]
No assertion that \(t\) or \(z\) is equidistributed is needed.

### 6.3. Enlarged lcm cutoff and scale transfer

After the fiber deletions in sections 1 and 6.1, any occupied label belongs to rank two or rank three. Their contributions are respectively (9) and (11), so both may be summed over all dyads up to a larger common lcm cutoff. The sums cost only a subpower factor, and both estimates increase with \(U\).

At exact balance \(A\asymp B, Q\asymp B^2, M\asymp B^{4/3}\), the rank-two exponent at \(U=B^\alpha\ge Q\) is \((13\alpha-4)/9\), and the rank-three exponent is \(2\alpha-2\). Thus both are at most 3 all the way to
\[
\boxed{L\ll B^{31/13}}
\]
(the rank-three bound alone would allow \(B^{5/2}\)). At \(\alpha=31/13\), the rank-three exponent is \(36/13<3\). This extends beyond the automatic rank threshold \(B^{7/3}\).

On the adjacent T21 ray with \(A=T^{3-\delta},B=T^3,Q=T^6,M=T^{4+\delta/3}\), at \(U=T^\ell\ge Q\) the respective exponents are \(13\ell/9-4/3\) and \(2\ell-6+\delta\). Therefore the entire lcm range through
\[
\ell\le\min(93/13,\ 15/2-\delta/2)
\]
is endpoint-compatible (triple mass exponent at most 9). In particular for \(\delta\le9/13\), the common cutoff is \(93/13\). Smaller \(U\) is handled by the monotone forms (9), (11) including their \(U+Q\) terms.

At historical T35 scales, at \(U=T^\ell\ge Q=T^{10}\) the respective exponents are \((13\ell-20)/9\) and \(2\ell-9\). Both are at most 15 through \(\ell\le155/13\), the rank-three bound alone permitting 12. Again the lower range follows by monotonicity. These are sufficient sector bounds for the positive triple transfer, not the stronger all-sector estimate \(A^3\).

Thus the residual high-lcm problem can be restricted further to \(L\) above the enlarged scale cutoffs just stated. Both ranks may occur in that range; the argument does not say rank three is the only remaining possibility. The estimates and deletions are actual m-only statements and require neither primality nor the extra Korselt integrality. No proof of the full endpoint is asserted.

**Addendum review:** Section 6 passed independent geometry and coordinating review, including the fiberwise pair-cancellation deletion, rank-three volume counting proof and exact scale arithmetic. It extends the sectional cutoff, not the global C3 exponent.
