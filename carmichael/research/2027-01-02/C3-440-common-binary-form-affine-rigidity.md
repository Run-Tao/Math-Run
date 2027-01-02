# Full-equation triples: common positive binary-form reduction, exact inverse and cusp deletion

2027-01-02. New independent geometric route for Codex 26 equation (2), retaining the full integer equation and low-gcd masks. Status: independently internally reviewed in the restricted scope. Generic endpoint remains open. No claim of new global exponent.

## 1. Exact two-ray positive pencil

Write q=bc, s=b+c, h=ak-m, n=am+1. Thus qh-sn=a and n+ah=1+a²k, where gcd(b,c)=1 and a,b,c pairwise coprime within each tuple. For all neighbors in a fixed (b,c) fiber, introduce the primitive positive integral symmetric matrices

 M_i=[[u_i,n_i],[n_i,v_i]], u_i=b h_i-n_i, v_i=c h_i-n_i.

Set V=(b,c)^T, W=(1,-1)^T. Then exactly
 M_i=(h_i/s) V V^T+(a_i/s) W W^T,
 det M_i=a_i h_i,
 M_i(c,-b)^T=a_i W.                                          (1)

This follows by n_i=(q h_i-a_i)/s, yielding u_i=(b²h_i+a_i)/s and v_i=(c²h_i+a_i)/s. Positive definiteness is immediate. Also gcd(u_i,n_i,v_i)=1: a common divisor divides b h_i,c h_i,n_i, hence h_i,n_i,a_i, but gcd(a_i,n_i)=1. The full equation is retained by n_i+det M_i-1=a_i²k_i. In particular the BQF with coefficients [u_i,2n_i-1,v_i] has discriminant -4a_i²k_i-3, and evaluates at (c,-b) to q+a_i s. This latter form is positive since its leading coefficient is positive and discriminant negative.

For the original t_ij=(a_i a_j(m_j-m_i)+a_i-a_j)/q, use a_i h_j-a_j h_i=s t_ij and h_i n_j-h_j n_i=t_ij. The two exact rank-one differences are
 a_j M_i-a_i M_j=-t_ij V V^T,
 h_j M_i-h_i M_j= t_ij W W^T.                                (2)
They retain the full content, not merely a rank-one identity over R.

## 2. Common reduction with no inverse-frame multiplicity

Work in any surviving Codex 26 box (positive integer labels, M<Q, A<=B<=C). Let J=M/B and D=A sqrt(J). On the surviving box J>=1: BM>=X^(1/3), B²<=Q<=X^(1/3), hence M>=B. Also J<C from M<Q. The exact equation gives h_i asymp AJ uniformly and a_i asymp A.

Define the real lattice map L: Z² -> R² by
 L x=(sqrt(J) V dot x, W dot x).
Its determinant has absolute value s sqrt(J). Let lambda be its shortest nonzero Euclidean length and eta=lambda²/(s sqrt(J)); eta<<1 by elementary two-dimensional lattice reduction. Choose a primitive shortest integer x and complete it to a unimodular basis S=[x y] in SL_2(Z). Replace y by y+jx with integer j so its L-projection to Lx has modulus <=lambda/2. The perpendicular component has length exactly s sqrt(J)/lambda. Hence |L y|<<s sqrt(J)/lambda. All matrices simultaneously reduce:
 M_i'=S^T M_i S,  0<(M_i')_11<<D eta,
 |(M_i')_12|<<D,  0<(M_i')_22<<D/eta.                         (3)
Indeed for all z, z^T M_i z asymp (A/s)|Lz|²; use PSD Cauchy for the cross entry. Set V'=S^T V, W'=S^T W. Equations (1),(2) hold exactly with primed vectors/matrices, preserving all labels and integer contents.

**Exact reconstruction.** Given any pair of reduced matrices of distinct actual neighbors with M<Q, t_ij!=0 by Codex 24. Their plane through the origin therefore has dimension two. For noncollinear triples e=t12+t23-t13!=0 it is also the plane spanned by the two affine differences M2'-M1', M3'-M1'. In symmetric coordinates (u,n,v), the primitive plane normal R is obtained by dividing the cross product by its integer content. For unreduced matrices it is (-c,c-b,b) up to sign (cross product of (b,0,c) and (-1,1,-1)). Congruence by SL_2(Z) induces an integral unimodular automorphism of Z³ (inverse is integer). Hence in the reduced coordinates, R is still primitive. The rank-one directions are the two distinct rational projective roots
 R1 x²+R2 xy+R3 y²=0.
Take both primitive integer vector representatives. They recover V',W' up to signs and exchange. They are primitive because V,W are. Their determinant in absolute value is s, also equal to sqrt(R2²-4R1R3). The discriminant claim can be verified by writing the split polynomial as a product of the primitive linear equations vanishing on the two rays and using Gauss's lemma; the primitive normal polynomial has content 1.

For each assignment of the directions and signs with det(V',W')=-s, choose T0 in SL_2(Z) carrying W=(1,-1)^T to W' (possible by primitivity). Let T0^-1 V'=(b0,c0). Its coordinate sum is s by the determinant identity. The stabilizer of W in SL_2(Z), in the integral basis (W,e2), consists exactly of shears fixing W and sending e2 to e2+jW. Thus any other inverse has b0 -> b0+j s and c0 -> c0-j s, with the sign convention on j irrelevant. There is at most one positive pair b,c in such a shear orbit, since 0<b<s. Check b<c and the dyadic boxes. Once fixed, the map T taking V,W to V',W' is unique, and S=T^T. Undo the congruence to recover M_i, then h_i=(u_i+n_i)/b, a_i=qh_i-sn_i, m_i=(n_i-1)/a_i, k_i=(n_i+a_i h_i-1)/a_i². Check positivity, integrality, pairwise coprimality within each tuple, all individual/mutual gcd masks, original X bound, and all other conditions directly. Thus a deterministic choice of common reduced frame gives an encoding of actual ordered pairs or triples with absolute bounded inverse multiplicity, without summing over possible change-of-basis matrices. For e!=0 even the affine difference pair recovers the fiber, but a base matrix is still needed to recover the neighbor labels. In the noncollinear case the integer content of the cross product of the affine differences equals |e|, since the unreduced cross product is e(-c,c-b,b) and the congruence automorphism is unimodular.

## 3. Exact square-modulus chart on a short primitive vector

Take any primitive x=(r,l)^T, d=r-l, t=br+cl, F=br²+cl². Short-reduction x from section 2 is a special case. Put j_i=x^T M_i x. Then exactly
 s j_i=h_i t²+a_i d²,
 t² n_i=q j_i-a_i F,             [q d²+t²=s F],
 q j_i-t²+a_i(s j_i-F)=a_i²(t² k_i+d²),
 a_i j_j-a_j j_i=t² t_ij.                                   (4)
The third line follows by multiplying n_i+a_i h_i-1=a_i²k_i by t² and using the first two lines, with no lost high digit. Let E=det(1,a_i,h_i)=s e. Taking affine determinants also gives det(1,a_i,j_i)=t² e and det(1,h_i,j_i)=-d² e. Thus the common near-null direction produces a genuine square determinant modulus, not an arbitrary rational approximation.

If d!=0, then b=(t-ls)/d, c=((d+l)s-t)/d, and
 d² q=-l(d+l)s²+(d+2l)t s-t²,
 F=(d+2l)t-l(d+l)s.                                          (5)
All identities hold for arbitrary gcds; no modular division is implicit. At a well-rounded fiber, short vector bounds are |d|<<sqrt(C) J^(1/4), |t|<<sqrt(C) J^(-1/4), with positive j_i<<D=A sqrt(J). These are upper bounds, not lower dyadic claims for t or d. The new j width is smaller than original M, while t² is a square as small as C/sqrt(J). Any possible use of (4),(5) must retain actual t,d,l and q=bc; merely dropping the last congruence in (4) returns a positive-density lattice problem.

## 4. Deep cusp count with exact j divisor recovery

For small fixed eta0>0, consider fibers whose shortest-vector parameter eta<=eta0; one may shrink eta0 to a varying positive bound eta_*<=eta0. On the surviving polytope C<<B² (indeed R6 shows 2x>=z, with A<=B). For a primitive short x, the conditions imply
 |d|<<D0=sqrt(eta_* C sqrt(J)), |t|<<V0=sqrt(eta_* C/sqrt(J)).
When X is large in power-sized occupied boxes, d,t are both nonzero. If d=0 then primitiveness means r=l=+-1, so |t|=s, impossible. If t=0 then x=+-(c,-b) and |d|=s, impossible since J<C. Also l cannot be zero: primitivity would force |d|=1, |t|=b>=B, impossible by C<<B² and sufficiently small fixed eta0. All constant-sized exceptional boxes are harmless (or enlarge fixed constants). From t=bd+sl and |t|<<sqrt(C), |l|<<B|d|/C+V0/C. The nonzero l condition forces |d|>>C/B and gives O(B|d|/C) possible l for each d. Since (d,l)=1, for fixed d,l,t the linear equation in b,s has integer solution progression with s spacing |d|, hence O(C/|d|+1)=O(C/|d|) choices (D0<<C). There are O(V0) nonzero t, and O(D0) nonzero d (if either less than a constant the corresponding count is zero or absorbed). Thus uniformly
 #{fibers with eta<=eta_*} << B D0 V0 << eta_* Q.              (6)
This is an upper bound, allowing all b,c in the dyadic boxes; it requires no full-equation distribution input.

For each such actual fiber, choose one shortest primitive x. Every j_i is a positive integer <=constant D eta_* by (3). From (4) or n_i==1 mod a_i,
 a_i | q j_i-t².
For each j_i this integer is strictly positive and polynomial height: q>=Q and t²<<eta_* C/sqrt(J)<q for small enough eta0. Therefore each j has divisor-many distinct a_i, and each a_i fixes m_i,k_i because M<Q (with dyadic m interval length M). Together with the independently proved R6 pointwise cap K=M/A, this gives
 Y_bc <= X^eps min(K,D eta_*).
 Consequently for every fixed r>=1
 sum_{eta<=eta_*} (Y_bc)_r <= X^eps Q eta_* min(K,D eta_*)^r.  (7)
All gcd masks can only decrease this actual count. For r=3, this controls the cusp whenever Q eta_* min(K,D eta_*)³ <= X/Q². At the R6 maximal-G vertex (A,B,C,M)=(T^13,T^15,T^17,T^18), X=T^99, Q=T^32,K=T^5,D=T^(29/2), equation (7) reaches the full triple target T^35 for eta_*<=T^(-81/8), compared to T^-12 from the plain K cap and the same fiber count. This improvement is only a cusp sector and is not a global- or N-transfer improvement: the tuple count for these deep cusps is already below endpoint. At balanced eta~1, no improvement follows from the pointwise cap.

## 5. Current unresolved problem

The simultaneous reduction and primitive normal give an exact finite-multiplicity geometric reformulation independent of the original frame size, with rank-one content and a square-modulus chart (4). It does not show that generic reduced pencils with their restored full congruences are sparse. On the well-rounded chart, the elementary lattice condition s j=h t²+a d² alone has geometric volume scale A² J/C (not asserted as an actual lower bound), and the recovered a_i² congruence is still essential. The current open task is a global count of reduced primitive matrix pencils (or their small affine difference pairs plus basepoint) with both actual rank-one directions and the three full congruences; an arbitrary bounded or independent coefficient model would not suffice. No contraction of the generic L(G) has yet been proved. 

## 6. New exact affine-line and divisor recovery in the regular unit chart (independently reviewed)

This is an additional use of (4) retaining the finite second digit, distinct from the inverse-frame and cusp arguments. It bounds actual fibers for fixed one-row labels in a regular reduction chart. It does not by itself give the needed aggregate.

Fix integers d,l with gcd(d,l)=1, r=d+l. Choose fixed Bezout data d R0+l U0=1 with |R0|<=O(1+|l|), |U0|<=O(1+|d|). Put
 b=R0 t-l z,  s=U0 t+d z,  c=(U0-R0)t+(d+l)z.             (8)
This is an exact integral unimodular parametrization in (b,s), hence also in (b,c). Actual coprime b,c give primitive (t,z). On a regular short-direction chart with |d| asymp sqrt(C) J^(1/4), |t|<<sqrt(C) J^(-1/4), |l|<<B|d|/C, the relation s~C gives |z|<<sqrt(C) J^(-1/4) as well. The label count for (d,l) on such charts is O(B sqrt(J)) under the surviving C<<B², J>=1. No regularity assertion for every short vector is made.

Fix a,j>0 with a~A, j<<D. Write
 Q_j(b,c)=jbc-(r b+l c)²
        =-r²b²+(j-2rl)bc-l²c²,
 Δ_j=j(j-4rl).
The exact third identity in (4), reduced modulo a², is
 Q_j(b,c)+a[(j-r²)b+(j-l²)c] == 0 mod a².                (9)
Assume the specified nonsingular unit chart gcd(a,Δ_j t)=1 on the counted actual candidates. This is an explicit restriction, not an inference from low mutual gcd.
**Claim.** For fixed d,l,a,j in such a regular chart, the number of actual (b,c,h,m,k) is <=X^eps.

Proof: Solve the two-by-two linear system modulo a for alpha,beta using the matrix
 [[-2r²,j-2rl],[j-2rl,-2l²]]
 and right-hand side (j-r²,j-l²). Its determinant is -Δ_j, a unit by hypothesis. Thus (9) is equivalent to Q_j(b+a alpha,c+a beta)==0 mod a² by the quadratic expansion. Under (8) the shift becomes (t+a tau,z+a zeta) with fixed integer tau,zeta. Since gcd(a,t)=1, t+a tau is a unit modulo a². Taking the projective ratio R=(z+a zeta)/(t+a tau) modulo a², we obtain a univariate quadratic with discriminant Δ_j (the change in (8) has determinant 1). For every prime dividing a its roots are simple, including the case of degree drop or p=2, since Δ_j is a unit. Hensel lifting and CRT give at most 2^{omega(a)} R values modulo a². Each R imposes an exact affine congruence
 z-R t == a(R tau-zeta) mod a².                            (10)

The (t,z) box has both side lengths O(sqrt(C) J^(-1/4))=O(A) by C<<A² (R6 surviving polytope) and J>=1. Partition it into a fixed bounded number of squares with side <=a/10. Among candidates in a cell and a fixed R, the determinant of any two difference vectors is divisible by a² by (10) and has absolute value <a², hence is zero. Therefore the candidates lie on one rational affine line (or there are <=2 candidates).

If t is constant, (10) fixes z modulo a² and the z cell length is <a², so at most one candidate. Otherwise use coordinates (t,s); the rational affine line is still a line, and can be written over its integer points as (t,s)=(t0,s0)+v(T1,S1), where T1!=0 and T1,S1 are primitive integer direction coordinates of polynomial height. The identity s j-a d²=h t² gives
 T1(s j-a d²)-S1 j t = j(T1 s0-S1 t0)-T1 a d²=:C_*.
Thus every nonzero t divides C_*. If C_*!=0, the divisor bound gives <=X^eps choices of t. If C_*=0, then T1 h t=S1 j, hence t divides the fixed nonzero S1 j; the case S1=0 is impossible since T1,h,t are nonzero. Again divisor-many t. Each t fixes s on the line, then b,c via (8), h by (4), and m,k by the original exact conditions. This proves the claim including the degenerate constant-t and zero-C_* lines.

The key mechanism is that the full second digit in (9) converts the curved condition into affine projective lines modulo a², and the genuinely short two-coordinate chart then makes each line an actual affine line; the true square modulus t² in (4) gives the divisor recovery. The regular chart has O(B sqrt J) choices of d,l and O(A D) choices of a,j, so the simplest aggregate is A² B J=A² M, not competitive with the existing global tuple bounds. In particular this is a local sparse-fiber statement, not a global low-GCD triple result or a contraction. Multiple-row constraints, irregular d and the singular prime-power cases remain to be treated.
## 7. All singular prime powers with three low-GCD rows: regular-chart affine-line collapse (independently reviewed)

This strengthens the mechanism of §6 to actual low-gcd triples without the nonsingular assumption, using the full-equation universal F pruning of Antigravity R6 theorem 3.1(a). It remains an exact per-label sparse-fiber statement, not an aggregate L(G) estimate.

Fix a deterministic common shortest vector x=(r,l) for each fiber (e.g. tie-break integrally) and the resulting nonzero t=br+cl, u=br-cl. Both have polynomial height. On a power-sized regular chart they are nonzero: as in §4 t=0 would force primitive x=+-(c,-b) too long; t short implies r,l opposite signs, since if both nonzero have the same sign |t|>=s, and either zero forces |t|>=B or C and primitiveness. In the exceptional case of r=0 or l=0 allowed by fixed constants, u=+-t remains nonzero. Define F_univ(b,c)=(tu)^2 on the regular chart and 1 outside (this is an integer-valued nonzero function of the fiber, permitted by the stated generality of R6 theorem 3.1(a)). Delete all individual tuples with gcd(a,F_univ)>=G by that theorem at its box-dependent G (when G=1 its conclusion already covers the whole box). For the remaining triple fix d,l,a_i,j_i and group further by the three exact divisors
 g_i=gcd(a_i,(tu)^2)<G.
There are only X^eps choices of the g_i. Actual low mutual gcd means gcd(a_i,a_j)<G, as before. All gcds here are genuine, not replaced by radical gcds.

From (4), q j_i==t² mod a_i. Since q is a unit modulo each a_i, and 4rl q=t²-u², one has the exact congruence
 Δ_i q² == t² u² mod a_i,      Δ_i=j_i(j_i-4rl).         (11)

**Local Hensel-affine-line assertion.** For each counted row a=a_i, j=j_i, there are at most X^eps choices of a finite collection of affine linear congruences in the regular coordinates (t,z), one modulo each of certain prime powers. Their total modulus L_i divides a_i² and satisfies
 L_i >= a_i²/g_i²,                                            (12)
and every linear congruence has at least one unit coefficient modulo its underlying prime. The linear congruences are necessary conditions on all the original (9) solutions within the chosen g_i class.

To prove it, let p^e||a and w=v_p(tu). If 2w>=e, drop this prime; its loss p^(2e) is bounded by the squared contribution of g_i. Otherwise 2w<e, w is fixed by v_p(g_i)=2w and (11) implies v_p(Δ_i)=2w exactly. Because (t,z) is primitive, divide by a p-adic unit coordinate, say t (the z-unit chart is identical with exchanged roles). Write x=z/t in Z_p, f(x)=Q_j(b,c)/t², where b/t,c/t are the two fixed linear expressions from (8), and l(x) the corresponding linear expression of the a-term in (9), divided by t. The discriminant of f is Δ_i by the determinant-one change of variables. Equation (9) gives
 f(x)+a t^(-1) l(x) ==0 mod p^(2e).
In particular f(x)==0 mod p^e. The quadratic identity f'(x)^2-4 lc(f) f(x)=Δ_i (also valid if the quadratic coefficient is zero) shows v_p(f'(x))=w. The strong Hensel condition e>2w supplies a root x0 in Z_p of f with v_p(x-x0)>=e-w and derivative valuation w. This standard Hensel assertion holds also at p=2, with no unit-discriminant assumption. There are at most two choices of x0 in Q_p. Expand the exact polynomial about x0: modulo p^(2e-2w), the quadratic remainder vanishes since v_p(x-x0)>=e-w; the variation of the a-term also vanishes. Write f'(x0)=p^w U, U a unit. Divide by p^w and multiply by t. This yields
 z-x0 t == -(a/p^w) U^(-1) l(x0) mod p^(2e-3w).         (13)
The modulus exponent is positive, all fixed coefficients are integral p-adically, and one coefficient is 1. With z as unit, the same derivation gives t-x0 z congruent to a constant. Each prime allows at most four choices (unit chart and root). The chosen finite congruences remain fixed across candidates; their count is at most 4^omega(a). At a retained prime the loss p^(3w) from a² is bounded by p^(4w), the square contribution of g_i; at a dropped prime as above. This proves (12). If f happens to be linear the same derivative argument holds and the root count is even smaller. The case Δ_i=0 is harmless because (11) then forces all primes into the dropped class unless their valuation contradicts 2w<e.

**Triple combination and exact polytope margin.** For fixed root choices for each row, every pair of difference vectors between candidate points has determinant divisible by L=lcm(L_1,L_2,L_3), even when the unit chart changes from prime to prime or row to row. This follows from the homogeneous unit-coefficient linear equation at each prime separately. The mask and (12) imply
 L >= lcm(a_1²,a_2²,a_3²)/(g_1² g_2² g_3²) >= A^6/G^12. (14)
Indeed lcm(a_i)>=a_1 a_2 a_3 / product_{i<j} gcd(a_i,a_j). This is elementary prime-power bookkeeping.

Write x,y,z,w,g for the base-X logs of A,B,C,M,G, exactly as in Codex 26 (these are unrelated to the local chart coordinates). On the surviving domain with g>0 define the upper-bound rows
 W=x+y+z+3w<=1,
 B=-3(y+w)<=-1,
 B2=-3(x-y+2w)<=-1,
 S=-x+3y-4z-9w<=-2,
 P=-6x-3(y+z+w)+6g<=-2.
As in Codex 26, either Jrow=-6x-2w+3g<=-1 or Krow=-3x-y-z-2w+2g<=-1. Exact nonnegative identities give:
 (1182 W+439 B+174 S+129 P+138 Jrow)/99 = -6x+z+12g <= -1/99;
 (549 W+178 B+4 B2+69 S+234 Krow)/39 = -6x+z+12g <= -5/39.
Thus throughout all the surviving positive-G branches,
 A^6/G^12 >= C X^(1/99).                                    (15)
For g=0 (G=1) Codex 26 and R6 already handle the box, no need for (15).

In the regular short chart of §6, both |t|,|z|<<sqrt(C) J^(-1/4), so the determinant of any two difference vectors has modulus O(C), strictly below (14),(15) for large X. Thus for each choice of g_i, root branches and fixed d,l,a_i,j_i all actual (t,z) candidates lie on a rational affine line. The divisor argument of §6 with any one row gives X^eps fiber choices if t varies, including zero-C_* cases.

**Constant-t case.** At each retained prime for each row in the t-unit chart, (13) directly fixes z modulo p^(2e-3w) when t is fixed. In the z-unit chart the ratio used is x=t/z. For an actual candidate v_p(x)=v_p(t)<=w, while v_p(x-x0)>=e-w>w. Hence v_p(x0)=v_p(t)<=w (in particular x0 is not zero), so the affine equation t-x0 z==constant modulo p^(2e-3w) fixes z modulo at least p^(2e-4w). This loss p^(4w) from a² is still bounded by the square contribution of g_i, and dropped primes have the same bound as before. Consequently in the constant-t case the modulus directly on z, after combining the three rows, is again >=A^6/G^12 by exactly the lcm argument of (14). By (15) it exceeds the entire z range, so there is at most one z in this case. This repairs the possible zero coefficient of z in the homogeneous affine equation rather than silently treating it as a unit.

Thus after the true universal F pruning and all actual low mutual gcd masks, the regular short chart has divisor-many actual fibers per fixed d,l,a_i,j_i for three rows, with arbitrary singular prime powers and no nonsingular Δ hypothesis. The statement need not assume e!=0 (the e=0 bulk is already covered separately). The generic aggregate over d,l,a_i,j_i and the irregular short-vector charts still require work: this is not yet a proof of L(G) or a nonlinear contraction.
## 8. Irregular shortest directions: no extra weighted chart cost (independently reviewed)

The regular d assumption in §7 can be replaced by a bounded-area cell partition which costs no more at the chart-label level. Use the full shortest-vector bounds |d|<<D0=sqrt(C) J^(1/4), |t|<<V0=sqrt(C) J^(-1/4); D0 V0=C. As in §4 t,d!=0 in power-sized occupied boxes. Choose the Bezout parametrization (8) for every fixed d,l; then |z|=|(s-U0 t)/d|<< C/|d|+V0<<C/|d|. Partition z into O(1+V0/|d|) intervals of length <=a fixed multiple of D0. Within each cell the difference determinant in (t,z) is O(D0 V0)=O(C), so the §7 lcm margin and every affine-line and divisor recovery argument continue unchanged. The constant-t modulus exceeds the full z range, or just use the cell. Hence for each fixed d,l,a_i,j_i with all the §7 exact masks the number of actual fibers is
 <=X^eps (1+V0/|d|).                                       (16)
For nonzero l use |l|<< B|d|/C+V0/C. Since V0/C=o(1) on power-sized boxes, |d|>>C/B and O(B|d|/C) possible l. Summing the weight in (16) over these d,l gives
 << sum_{1<=|d|<<D0} (B |d|/C)(1+V0/|d|)
 << B D0²/C+B D0 V0/C = B sqrt(J)+B.
If l=0, primitive x has |d|=1 and |t|=b. The bound B<=O(V0), together with C<<B² and J>=1, forces V0=O(B) (indeed it also bounds J up to constants). Its weight O(1+V0) is O(B). If r=0, |t|=c, impossible for power-sized C; constant-sized exceptions cost bounded constants. This proves the asserted total chart weight O(B sqrt(J)), the same as in the regular chart. For defining universal F in §7 one may take F=(tu)^2 on all shortest direction charts (and 1 when t u=0, which is outside the large-box short support). The proof of u!=0 uses that r,l of the same nonzero sign would imply |t|>=s, impossible, while a zero coordinate gives u=+-t.

**A density invariant explaining the remaining difficulty.** On the genuinely unit chart gcd(t,a_i s d)=1, set R=d²/s modulo t² and use its common representative. Then the first and second relations in (4) imply exactly
 j_i=a_i R-t² u_i,     q u_i == -1 mod a_i.
(The letter u_i in this line is a new integer quotient, not the BQF entry of section 1.) At comparable typical t²~C/sqrt(J), j_i<<D=A sqrt(J), the width of u_i/a_i around R/t² is D/(A t²)~J/C=M/Q. This is the original inverse-Farey width, unchanged by the balancing. Thus merely replacing the old m range by the smaller j range does not yield a contraction: the modulus shrinks in matching proportion, and the true second digit is the source of the affine-line result. This is an exact chart diagnostic, not an asserted lower bound or independence model. The aggregate of allowed j-label triples is still outstanding.

## 9. Stronger uniform one-row all-singular collapse (independently reviewed)

In fact the single-row modulus from §7 already suffices when compared to the balanced chart area V0²=C/sqrt(J), rather than C. On the same surviving polytope, both exact nonnegative identities
 (570 W+241 B+6 B2+84 S+156 Jrow)/234
    = -2x+y/2+z-w/2+2g <= -1/234,
 (180 W+59 B+32 B2+6 S+78 Krow)/78
    = -2x+y/2+z-w/2+2g <= -1/78
are checked by direct substitution. Hence uniformly
 A²/G² >= (C/sqrt(J)) X^(1/234).                            (17)

Fix only one actual row's d,l,a,j, after the same universal F=(tu)^2 pruning. The local Hensel argument of §7 (including its constant-t treatment) gives a modulus L_i>=a²/g_i²>A²/G². Group by g_i and projective root choices, divisor-many. For any shortest direction, partition its z interval into O(1+D0/|d|) cells of length O(V0), since C/V0=D0 and |z|<<C/|d|. The determinant of differences of candidate (t,z) points in each cell is O(V0²), which is strictly less than (17). Thus the same actual affine line and exact t² divisor recovery apply, now with just one row and all singular prime powers. There are <=X^eps (1+D0/|d|) actual fibers per fixed d,l,a,j, and the weighted chart count remains
 sum_{d,l} (1+D0/|d|) << B D0²/C +O(B) << B sqrt(J).
Indeed the nonzero l contribution is sum_{d<=O(D0)} (B d/C)(1+D0/d), and the zero l case as in §8 has |d|=1, J bounded and D0=O(B). Constant-t lines impose directly a modulus >=a²/g_i² on z by the valuation check in §7; it exceeds the cell's entire length. Therefore this single-row statement supersedes the triple local sparse-label statement if weighted chart multiplicity is allowed. The three-row stronger margin remains useful when keeping larger cells.

The crude aggregate of the one-row bound is still O(X^eps B sqrt(J) A D)=O(X^eps A² M), larger than known tuple bounds on all surviving boxes. At the level of fixed d,l,j (without fixing a), the true simultaneous congruences are
  t² | (U0 t+d z)j-a d²,
  a² | Q_j(b,c)+a[(j-r²)b+(j-l²)c].
Neither condition can be dropped, and a true average over the variable a together with the short t,z is needed. The one-row collapse is not such an average or a recursive contraction.


Independent internal review §§1–9 FULL PASS, including all singular prime powers, exact LP margins, constant-t case and weighted chart multiplicity. No generic aggregate or endpoint proof and no external human review.
