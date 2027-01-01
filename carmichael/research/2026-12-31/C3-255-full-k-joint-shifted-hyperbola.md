# C3-255 — Joint full-k shifted modular hyperbola

Structural identity only; no aggregate moment bound is claimed.

Let q=bc, s=b+c, with b,c positive, coprime, and distinct. Consider distinct positive a_i with gcd(a_i,q)=1 satisfying the m-only condition q | (a_i m_i+1)s+a_i. Suppose additionally that a_1,...,a_r,s are mutually coprime. This is a restricted case, not asserted to cover every retained tuple.

Put P=prod_i a_i, L=sP, c_i=L/a_i+L/s. Since gcd(q,L)=1, choose an integer t with qt=1+Ln. Then
m_i=n c_i−q z_i,   h_i=t(a_i+s)−a_i s z_i
for some integer z_i. The first identity is equivalent to the m-only congruence. The second follows by multiplying by q, and gives exactly q h_i=(a_i m_i+1)s+a_i. Positivity and required ranges are imposed separately.

The extra exact Korselt digit is k_i=(m_i+h_i)/a_i integral. Since L/s is divisible by a_i, this is equivalent to
n(L/a_i)+t s−q z_i=0 mod a_i,
or, after multiplying by a_i,
qt−1+a_i st−a_i q z_i=0 mod a_i².

Choose U,V modulo P by CRT:
U=s(L/a_i)^−1 mod a_i,
V=z_i(L/a_i)^−1 mod a_i.
The inverses exist by mutual coprimality. The quantity U depends only on the fixed labels a_i,s; V is linear in the z_i under CRT (an arbitrary fixed integer linear lifting can be used). Combining the preceding congruences and qt=1 mod s yields the exact equivalence
qt−1+L(Ut−Vq)=0 mod LP.
Indeed mod a_i² one has LU=a_i s and LV=a_i z_i; mod s both L terms vanish. The moduli s,a_i² are pairwise coprime and multiply to LP.

Since L²=s LP, the last congruence factors:
(q+LU)(t−LV)=1 mod LP.
Conversely, together with the m-only chart, this shifted inverse congruence gives every k_i integral. Changing CRT lifting U,V by multiples of P has no effect. Changing t by L j changes n by q j and z_i by c_i j; the resulting V changes by j mod a_i because c_i=L/a_i mod a_i. Therefore t−LV is unchanged modulo LP, and the factored equation is invariant. The actual sample remains q=b(s−b) with integer b, gcd(b,s)=1; omitting this condition is only a relaxation.

At balanced exponent A=B, s~B, r=3, P~B³, L~B⁴, and LP~B⁷. This is a larger common modulus than the m-only inverse chart. At fixed z vector and fixed labels, t=t_0+x in its allowed short interval, the polynomial
F=(b(s−b)+LU)(t_0+x−LV)−1
is congruent to zero modulo LP, with monic up to sign leading monomial x b². However, fixing labels a_i,s or z one at a time does not prove a saving in their aggregate. A new joint count is required. No such claim is made.

## Overlapping labels: a large necessary common modulus

The mutual coprimality assumption can be removed for a necessary congruence with a still-large modulus. Keep gcd(q,L)=1, now with P_0=lcm(a_1,...,a_r) and L=lcm(P_0,s). The same m_i,h_i chart holds, and the exact high digit for each label is
c_i n+s t−q z_i=0 mod a_i.
For each prime p^e exactly dividing P_0, choose one index i attaining e=v_p(a_i), using a fixed deterministic tie rule. Let d_p=min(e,v_p(c_i)). As v_p(L)=max(e,v_p(s)), if e differs from v_p(s), exactly one of L/a_i and L/s is a p-unit and the other is divisible by p. Hence d_p>0 is possible only when v_p(s)=e. In particular p^d_p divides s, and the actual high-digit congruence then also implies p^d_p divides z_i (because q is a p-unit).

Ignore primes with d_p=e after retaining this necessary divisibility. For each other prime define CRT residues modulo p^(e-d_p):
U=(s/p^d_p)(c_i/p^d_p)^−1,
V=(z_i/p^d_p)(c_i/p^d_p)^−1.
The inverses exist by definition of d_p. Define G=prod p^d_p and P=P_0/G. These residue equations are precisely the selected p-primary high-digit conditions after division by p^d_p. CRT combines them as n+U t−V q=0 mod P. Since n=(qt−1)/L and P divides L, this again gives
(q+LU)(t−LV)=1 mod LP.

The selected conditions are necessary for all actual tuples; this is not sufficient for the remaining unselected p-primary conditions of other labels. In the mutually coprime case it reduces to the exact equivalence above. U is fixed by the a_i,s labels and the deterministic tie rule; V is an integer linear function of the divided z_i coordinates on their necessary sublattice. Changing t to t+L j and z_i to z_i+c_i j changes V to V+j mod P, so the factored relation remains invariant.

Crucially, G divides gcd(P_0,s). Thus P=P_0/G>=P_0/gcd(P_0,s)=L/s, and LP>=L²/s. At balanced B-scale, every residual high triple L>B^(8/3) has LP>B^(13/3), even with overlapping labels. This is a large exact necessary shifted-inverse modulus for the genuinely high-lcm residual. No aggregate moment bound is implied.

**Internal review:** both the mutually coprime exact equivalence and the overlapping-label necessary enlarged modulus passed independent arithmetic audit and coordinating review. No human peer review. No aggregate saving, endpoint proof, or equivalence of the selected overlapping conditions with all high digits is claimed.


## A joint determinant across all z cells (rank deficiency only)

Assume gcd(c_1,c_2,c_3,L)=1, allowing the selected-prime version of P above. Set R=LP and Λ=Q_0/M, where Q_0 is the scale of q. For each actual neighbor triple define
w_i=t c_i−L z_i,   q w_i=L m_i+c_i.
Thus the actual w vectors lie in a symmetric box of radius W_0=O(L/Λ). This uses only the size m_i=O(M) and c_i=O(L/A).

The lattice W=Z c+L Z³ has determinant L², since the cyclic vector c mod L has order L by the unit gcd hypothesis. Let W' be the subgroup generated by chart vectors with the necessary selected-prime z_i divisibilities of the preceding section. Those divisibilities are invariant under t→t+L j, z_i→z_i+c_i j, and are additive. Consequently W' is a full-rank sublattice of W, of determinant at least L² (it contains an integer multiple of W). Since gcd(c,L)=1, every two representations of the same w differ by exactly that integral chart shift. The map
w → T=t−LV mod R
is therefore a well-defined additive homomorphism W'→Z/R. Here V is the fixed CRT linear lifting in the divided z_i coordinates; divisibilities ensure those coordinates are integral. The selected full-k equation is (q+LU)T=1 mod R.

Suppose the actual w vectors (optionally together with c, which also belongs to W' and is in a comparable box when A≥Λ) span rank three. Otherwise there is already a nonzero homogeneous linear relation in the original w coordinates, and this determinant is unnecessary. For a rank-three fixed-dimensional lattice in a box, the successive-minima basis theorem and Minkowski's second theorem give a basis with coordinate bounds |y_i|≤Y_i, Y_i≥1, and
Y_1 Y_2 Y_3 << W_0³/det(W') << L/Λ³.
Indeed the scaled successive minima λ_i are O(1), a basis has lengths O(λ_i W_0), and Cramer's rule bounds the coordinate y_i by O(λ_i^(-1)), using det(W') comparable to W_0³ prod λ_i. Thus the stated bound is uniform.

Write T=D_1 y_1+D_2 y_2+D_3 y_3 mod R. If there is any actual point, T is a unit there, so gcd(D_1,D_2,D_3,R)=1. Reorder the basis so Y_1 is smallest. There exist nonnegative integers r_2,r_3≤X^epsilon such that D_1+r_2 D_2+r_3 D_3 is a unit modulo R. First avoid, for r_2, the one prohibited residue at each prime dividing R for which D_3 vanishes but D_2 does not; primes where both vanish already have D_1 nonzero. Then choose r_3 avoiding the one prohibited residue at each remaining prime where D_3 is nonzero. For any such finite set of primes the count in an interval of length N is N prod(1−1/p)+O(2^omega(R)), by inclusion-exclusion. Since R has polynomial height, a subpower length suffices uniformly. Apply the unimodular shear y_2'=y_2−r_2 y_1, y_3'=y_3−r_3 y_1. The product of coordinate widths grows by at most subpower factors, because Y_1 was the smallest. Relabel these coordinates and coefficients, so D_1 is now a unit mod R.

Retain the actual quadratic sample q=b(s−b). The congruence polynomial
F=(b(s−b)+LU)(D_1 y_1+D_2 y_2+D_3 y_3)−1
vanishes mod R. Under lex order y_1>y_2>y_3>b its leading monomial is y_1 b² with coefficient −D_1, a unit mod R.

Fix a sufficiently large integer d. Use all monomials y_1^i1 y_2^i2 y_3^i3 b^j with i1+i2+i3≤d and 0≤j≤floor(3d/4). For each such monomial let r=min(i1,floor(j/2)). Replace it by
y_1^(i1−r) y_2^i2 y_3^i3 b^(j−2r) F^r.
The replacement remains in the same monomial set and is triangular with diagonal (−D_1)^r. Thus its change-of-basis determinant is coprime to R. At every actual point its column values are divisible by R^r. Any full-size square evaluation minor in the original monomials is accordingly divisible by R^(sum r).

Let N be the number of monomials. The average i_i is exactly d/4 (symmetry of the four weak composition coordinates i_1,i_2,i_3,d−i_1−i_2−i_3), and the average j is floor(3d/4)/2. Also the average r is v d+O(1), where the fixed constant
v=integral_0^(3/8) (1−u)^3 (1−8u/3) du
 =10599/81920.
This follows directly by summing the tail probabilities r≥m, or as a Riemann sum on the product of the 3-dimensional simplex and the j interval. The error O(1) is absolute.

At balance A~B, M~B^(4/3), Λ~B^(2/3), suppose L=B^ell and ell≥8/3. Since LP≥L²/s and s~B, log_B R≥2ell−1+o(1). Hadamard's scaled archimedean bound per monomial is
d[(ell−2)/4+3/8+o(1)] log B.
The divisibility bound per monomial is at least d(2ell−1)v log B+O(log B). The gain is
(2ell−1)v−(ell−2)/4−3/8.
Its slope is 359/40960>0, and its value at ell=8/3 is 4667/245760>0. Taking a fixed sufficiently large d and the subpower losses sufficiently small, every full-size integer evaluation minor vanishes. Hence a nonzero bounded-degree polynomial G(y_1,y_2,y_3,b) vanishes on all actual points for these fixed (a_1,a_2,a_3,s) labels simultaneously, with no separate z-cell enumeration. Its coefficients can be chosen of polynomial height by solving the finite integer evaluation matrix with minors. If fewer than N points occur, the same conclusion is automatic.

The margin also survives the nearby adjacent ray A=T^(3−δ), B=T³, M=T^(4+δ/3), and L≥T^(8−4δ/3), for 0≤δ≤1/10. In B exponents the volume bound becomes ell−2+δ/3, the minimum ell is 8/3−4δ/9, and the same gain is at least
4667/245760−δ(1/12+4*359/(9*40960))>0
throughout this range. Constants and determinant losses are uniform after taking the fixed d sufficiently large.

**Scope:** This is one auxiliary hypersurface in four variables for each fixed triple a_i and s, not a curve, a finite point bound, or an aggregate moment saving. Its proof requires gcd(c,L)=1 and the stated rank-three or linear-degenerate alternative. A single hypersurface and the B^4 fixed-label choices do not close the endpoint triple count. Further elimination or an averaged incidence theorem is still needed. No such theorem is asserted.

**Addendum review:** the joint determinant at fixed labels and gcd(c,L)=1 independently passed the arithmetic audit and coordinating review before the overnight interruption. It yields a hypersurface, not a point-count or aggregate estimate.

## 4. Vertical-fiber quotient (direct rank-three proof)

Use the notation of “Joint full-k shifted modular hyperbola”, sections 2–3: fixed distinct a_1,a_2,a_3, fixed s, actual q=b(s−b), c_i=L/a_i+L/s, modulus R=LP, and Λ=Q/M. For each prime p^e exactly dividing P_0, the maximum-valuation tie is settled at a fixed index i(p). Define D_i=∏_{p:i(p)=i} p^{d_p}, with d_p as in section 2. Each D_i divides c_i (and s); put S=D_1 Z × D_2 Z × D_3 Z and G=∏D_i. In particular c lies in S. The additive subgroup
Γ={(w,t): t∈Z, z∈S, w=t c−Lz}
of Z^4 has index L³G by the triangular parameterization. T=t−LV(z) is a homomorphism Γ→Z/R. By section 2, T(0,L)=0, since z=c at that vertical shift and V(c)=1 mod P (vacuously if P=1). Each actual lift satisfies (q+LU)T=1 mod R.

Let k be the least positive t with (0,t)∈Γ. It divides L since (0,L)∈Γ. In fact, setting h=gcd(L,c_1/D_1,c_2/D_2,c_3/D_3), one has k=L/h: membership is exactly L | t(c_i/D_i) for all three i. As h(0,k)=(0,L), T(0,k)=0 modulo R/h. In particular T descends to the projected lattice W'=proj_w Γ as a homomorphism W'→Z/(R/h), since every two lifts differ by a multiple of (0,k). R/h is integral because h|L. No gcd(c,L)=1 assumption is needed. The index identity [Z⁴:Γ]=[Z³:W'] [Z:k Z] gives det W'=L²Gh. This is the full projected congruence lattice, not the generally larger naive lattice Zc+LZ³.

Every actual w lies in the box of radius O(L/Λ). If the actual vectors do not span rank three, they satisfy a nonzero homogeneous linear equation in w alone; integer coefficients of polynomial height may be chosen by minors. Otherwise rank-three lattice reduction as in section 3 gives coordinate widths Y_i≥1 with product ≪L/(Λ³Gh). A unit value of T at even one actual point makes its three basis coefficients collectively primitive modulo R/h. The same subpower unimodular shear makes the coefficient of the shortest-width coordinate a unit modulo R/h. Apply the section 3 triangular determinant, with F=(b(s−b)+LU)T(w)−1 and degree cutoffs |i|≤d, j≤floor(3d/4). Its modular log-gain relative to using R is −v log_B h, v=10599/81920, while the archimedean cost falls by (1/4)log_B(Gh). Hence the net gain per unit d is at least the section 3 lower bound plus
(1/4−v)log_B h + (1/4)log_B G ≥ 0.
The fixed-d floor loss and fixed-dimensional box/shear losses are absorbed in the original strict margin, uniformly for polynomial-height labels. The section 3 balance margin 4667/245760 and adjacent positivity (0≤δ≤1/10) therefore carry over. A nonzero bounded-degree polynomial in (w_1,w_2,w_3,b), of polynomial coefficient height, vanishes on every actual sample with these fixed labels; convert from the lattice basis by an invertible rational change and clear denominators. This also gives a support-dependent bonus in the strict determinant inequality, not in the global counting exponent.


**Independent review on 1 January 2027:** the vertical quotient, index and determinant gain passed arithmetic and coordinating mathematical review. The common-gcd restriction is removed in the fixed-label conclusion; no point count or aggregate is claimed.


## 5. An actual support-sensitive incidence count (full-span fibers only)

Let L range in [U,2U) with R/h≫Q and Gh≥E≥1. For fixed labels whose actual w vectors span rank three, the number of w in the box is ≪L/(Λ³Gh) by the same lattice-coordinate widths. For every occupied w, T(w) is a unit modulo R/h, so the congruence fixes q modulo R/h. If R/h≫Q this gives O(1) q in the prescribed dyadic range; each fixed q and s admits at most two ordered positive pairs b,c with b+c=s and bc=q. The m_i are unique by q w_i=L m_i+c_i. For each fixed L there are at most τ(L)^4 label choices since every a_i and s divides L. Summing over O(U) integers L proves a genuine (not merely algebraic) aggregate O_ε(X^ε U²/(Λ³ E)). If p|h then all c_i vanish mod p. If v_p(s)<v_p(L), some maximal a_i has L/a_i a p-unit and L/s divisible by p, contradiction. Thus h|s, so R/h≥L²/s²≫Q throughout the high-L parameter boxes in question. In particular Gh≳U²/(A Q²) puts these *full-span* fibers at the target triple mass A M³/Q, since Λ=Q/M. At balance the support criterion is Gh≳B^(2ell−5), where U=B^ell. This is a sufficient conditional-on-support deletion, not a bound on complementary low support or lower span.

Size limitation: h divides every a_i as well as s. If p|h and any a_i has p-valuation below v_p(L)=v_p(s), that c_i would be a p-unit. Hence at every such prime all four maximal valuations coincide with e=v_p(L); the overlap ratio J=(a_1 a_2 a_3 s)/L then has exponent 3e. At a prime of G not in h the common valuations of its selected a_i and s give v_p(J)≥d_p. Therefore G h² divides J. At balance Gh≲B^4/U, so the support criterion above cannot address ell>3 by a fixed positive power. For the remaining ell≤3 it might overlap previous pruning, and it does not assert existence of survivors.

Separately each D_i² divides s+a_i. At a selected p^d with d>0 the exponents of L,a_i,s all equal e≥d and v_p(c_i)=v_p(a_i+s)−e, giving that divisibility. In particular D_i≤O(B^(1/2)) for A≪B. This support restriction can be used separately but is not needed for the aggregate just proved.

**Independent review:** the support-weighted full-span aggregate and exact support limitation passed arithmetic and coordinating review. Generic low-overlap, large-lcm samples remain open.
