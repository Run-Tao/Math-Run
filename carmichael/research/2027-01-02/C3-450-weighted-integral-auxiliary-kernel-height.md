# Weighted integral auxiliary kernel lattice: exact primitive index and Mahler-height Siegel bound

2 Jan 2027. A precise uniform-in-degree weighted Siegel mechanism for the integral surface auxiliary relations. Uses actual Q-divisibility of integer multiplicity polynomials, not just rank deficiency. Can be coupled with the new linear-degree projective rare-pair theorem. Does NOT yet prove the required small enough height/rank regime, nor improve the nonpersistent exponent.

Notation Q=Lx+Q0, V=Dk+E, actual QR=V, as in Codex28; gcd(L,Q0)=gcd(D,E)=1 and gcd(L,D)=1. Let integers n,d≥1. Define the rational auxiliary subspace
 S= {G∈Q[x,k]: deg_x G≤n+d,deg_k G≤n,mult_{(−Q0/L,−E/D)}G≥n}.
Let Λ=S∩Z[x,k] be the saturated coefficient lattice, dimension N=Σ_{m=0}^n(d+m+1). Its spanning rational basis is
 B_{h,m}=x^h Q^{n−m} V^m, 0≤m≤n,0≤h≤d+m.
The evaluation rational graph transform of V(d,n) is exactly S: affine Q,V coordinates allow only monomials Q^l V^m with l+m≥n. Degree bounds are preserved. Write
 S_x=Σ h, S_R=Σ m, b=Σ min(h,m)
over the same index set. Ambient rectangle coefficient dimension N_rec=(n+d+1)(n+1).

## 1. Exact integral ideal and lattice index

Let I=(Q,V) in Z[x,k]. Its nth power is saturated over Z and equals the integer polynomials vanishing to order n at the rational basepoint. To see this, choose uL+vQ0=1. Then L(u−v x)=1−vQ; multiply by the finite geometric sum up to (vQ)^{n−1} to make L a unit modulo I^n. Similarly D a unit modulo I^n. Therefore the quotient Z[x,k]/I^n is equal to its localization at LD, which under the affine Q,V change is Z[1/(LD)][Q,V]/(Q,V)^n, a free Z[1/(LD)]-module. In particular it has no Z-torsion. Over Q the multiplicity criterion is exactly the ideal power, proving the claim. Thus every G∈Λ, on every actual integer row, satisfies the exact row-dependent divisor
 Q^n | G(x,k),
since V=Q R.

The lattice generated over Z by B_{h,m} has index exactly D^b inside Λ. For p∤D the affine change k→V is locally integral invertible; in each V^m coefficient the required multiplicity means divisibility by primitive Q^{n−m}, and Gauss allows integral polynomial quotient. The displayed basis is locally saturated (mod p distinct V-powers and independent x^h times nonzero Q^{n−m}). At p|D, L is a unit. Replace x by Q locally, so basis becomes Q^l V^m, l=n+h−m. For fixed l, m ranges m0=max(0,n−l) to n. Triangularly replace V^{m−m0} by k^{m−m0} with leading factor D^{−(m−m0)}. The changed columns Q^l V^{m0} k^{m−m0} reduce to distinct monomials Q^l k^{m−m0} times E-units, so saturated. The transition determinant is a p-unit times D^{−Σ(m−m0)}=D^{−b}. Thus local index is precisely p^{b v_p(D)}, and no other prime index. This gives the exact global index.

## 2. Weighted coefficient ellipsoid and image-lattice divisibility

Take real radii U≥max(1,|x|), Kc≥max(1,|k|) over the actual rows. Scale coefficient vector of G by diag(U^i Kc^j) in the rectangle. Denote the resulting lattice Λ_s. The scaled Mahler measure of G is ≤its scaled Euclidean coefficient norm, by Jensen's inequality. The Euclidean covolume of Λ_s is bounded, by the exact index and the product of spanning basis norms, as
 covol(Λ_s) ≤ U^{S_x}(Q0+LU)^{nN}( (E+D Kc)/(Q0+LU) )^{S_R}/D^b.       (A)
Indeed all basis coefficients before scaling are nonnegative (positive c0,Q0,L,E,D), and the Euclidean norm is ≤the sum of absolute scaled coefficients, exactly U^h(Q0+LU)^{n−m}(E+D Kc)^m. Hadamard gives the wedge volume and saturation divides the index; no fixed-degree compactness constants are used.

Let the evaluation map on S at all actual points have rank r<N, put q=N−r, select r independent evaluation rows (x_i,k_i), Q_i=Q(x_i)>0. We deliberately use the *primitive lattice Λ*, not merely some rational linear dependence. For each such row functional acting on scaled coefficient vectors, norm≤sqrt(N_rec). Let T be the r-row evaluation map, onto R^r from span(Λ_s). Its Jacobian on the orthogonal complement of its kernel is ≤N_rec^{r/2}. The image is an integral full-rank lattice; row divisibility from §1 lets divide each row by Q_i^n.

At p∤D, the normalized graph transform of any G∈Λ
 P(x,R)=Q^{-n}G(x,(QR−E)/D)
belongs to V(d,n) with Z_(p) coefficients: write G=Σ_m V^m Q^{n−m} A_m(x), deg A_m≤d+m, in the locally integral k→V basis, Gauss divide primitive Q. Then substitute V=QR. In old monomial space, the monic falling-factorial column transformations are unit triangular over Z: replace x^h by (x)_h, then, for fixed h, R^m by R^{m0(h)}(R)_{m−m0(h)}, m0(h)=max(0,h−d). Each evaluation column has divisor
 f_{h,m}=h! (m−m0(h))!.
Hence every rank-r minor of normalized evaluation of any integer basis of Λ is divisible by the product of r smallest local valuations among v_p(f_{h,m}), by Cauchy–Binet over Z_(p). Define the exact integer
 F_r=∏_{p∤D} p^{ sum of the r smallest v_p(f_{h,m}) }.
The normalized evaluation is integral at p|D as well by §1, without an extra guaranteed factorial valuation there. Thus the image covolume, equal to the gcd of full rank-r minors of its integer evaluation matrix, satisfies
 covol(TΛ_s) ≥ (∏_{i=1}^r Q_i)^n F_r.                                  (B)
For r=0 use empty product 1 and rank-zero covolume 1. No assertion of independence between D and factorial valuations; the D factor was paid in the integral coefficient lattice index and factorial used only p∤D.

## 3. Exact weighted Siegel consequence

Let Λ_0 be the scaled coefficient lattice of integer relations G∈S vanishing on all the rows, rank q. The covolume identity for a lattice under a rank-r linear map is
 covol(Λ_0)=covol(Λ_s)·Jac(T|ker(T)^⊥)/covol(TΛ_s).
Proof choose a basis of the kernel lattice and lifts of an image lattice basis (free abelian exact sequence); orthogonally project the lifts to the complement, then compare determinant of T. Thus by (A),(B),
 covol(Λ_0) ≤
 N_rec^{r/2} U^{S_x}(Q0+LU)^{nN}
 ((E+D Kc)/(Q0+LU))^{S_R}
 / [D^b (∏_{i=1}^r Q_i)^n F_r].                                     (C)
Minkowski's convex body theorem (a cube in orthonormal kernel coordinates) produces a nonzero G relation whose scaled Euclidean norm is at most 2 sqrt(q) covol(Λ_0)^{1/q}. Hence its scaled Mahler height obeys
 log_X Mahler(G(Ux,Kc k)) ≤ log_X(2sqrt(q)) + (1/q) log_X RHS(C).        (D)
This is a rigorous weighted auxiliary HEIGHT estimate, not just rank deficiency. It is exact for any n,d and r<N, with no constants exponential in degree omitted. One may also invoke the usual successive-minima product bound to obtain a product of independent relation norms; (D) alone is enough here.

## 4. Leading asymptotic and what it buys

Assume d=O(n), n growing as a fixed power of X and actual rows in the usual dyadic chart. Write A0=Σ_{(h,m)}(h+t_m) for t_m=m−m0(h), and A_r for the sum of the r smallest values of h+t_m (independent of prime). Uniformly in r,
 log F_r = A_r log n + O(n³[1+log log(3D)]).
To verify, for each p≤O(n), Legendre gives v_p(f)= (h+t_m)/(p−1)+O(log n/log p). Replacing an ordered sum of the r smallest by the corresponding ordered sum of these real approximants changes it by at most r times the uniform error; summing with weight log p over p≤O(n) gives O(n³) by π(O(n))≪n/log n (Chebyshev). The coefficient Σ_{p≤O(n),p∤D} log p/(p−1)=log n+O(1+log log(3D)) by elementary prime Mertens and the same D-prime sum as local saturation. All p>O(n) factorial valuations zero. In particular at r=N this recovers the full factorial log coefficient.

Let u=log_X U etc, B0≈log_X Q_i, J≈log_X((E+D Kc)/(Q0+LU)), D0≈log_X D. Then (D) says
 H_M(G) ≤ n B0 + [S_x u+S_R J−b D0−A_r log_X n]/q
       +O(n³ loglog(3X)/(q log X)+log_X N_rec).
Here errors uniform in degree and rank; if q is small use exact (C),(D) rather than claiming the error sublinear. The large term nB0 is precisely the row-dependent Q^n normalization after paying r of the N dimensions. Rank deficiency alone gives no such actual height upper bound; it is the full image-lattice divisibility that yields this formula.

## 5. Interaction with degree-linear rarity and the outstanding gap

On pairs outside the uniform exceptional family of the new L- and D-side linear-degree allocation theorem, any nonzero G∈Λ has degree-specific Mahler lower bounds. Write i=deg_x G,j'=deg_k G≤n, actual basepoint multiplicity ≥n. The top x coefficient degree s≤j' has L-taper ρ=n; since δ=s−n≤0, allocation theorem applies even to negative defect. Degree-zero coefficient direct content matches the same inequality with s=0. Using β_L−K−η_L>0 and exact leading-coefficient Mahler inequality gives
 H_M(G) ≥ i u+nβ_L−j'(β_L−K−η_L) −o(1).
Similarly the top k coefficient degree t≤i has D-taper ρ=n, and with D_X−u−η_D>0,
 H_M(G) ≥ j' K+n D_X−i(D_X−u−η_D) −o(1).
Here η_L,η_D are any positive strict-margin choices of the two linear-degree theorem allowed by the target box, so all excluded pairs cost below z independently of n or centers. Both inequalities hold for every relation simultaneously, even G reducible; if the assigned surplus is negative the lower bound is vacuous but valid. For leading coefficients there is no binomial loss.

One can combine these two affines to get a uniform linear lower bound n h_min: for each y=j'/n in [0,1], minimize their maximum in x=i/n at the crossing, even allowing arbitrary real x (only weakens). This gives
 h_min ≥ min_{0≤y≤1} [ β_L−y(β_L−K−η_L)
             +u (D_X−β_L+y(β_L−η_L))/(D_X−η_D) ].
The right side is affine in y and uses its two endpoints only. Use the exact B_X, D_X radii when requiring margins. An additional fact: if G is not divisible by Q, specialization at x* nonzero gives n≤mult≤j'≤n, so j'=n and all nonvertical irreducible factors have full multiplicity. If Q^s divides G, each factor Q costs exact Mahler log max(Q0,L U)≈B0; residual multiplicity ≥n−s and defect budget ≤s. These are useful structural tests for a genuinely short-height relation.

Combining (C),(D) with this lower bound yields a precise necessary rank inequality outside rare pairs (up to the explicit norm and scale errors). Equivalently
 A_r log_X n ≤ S_x u+S_R J−bD0 + q n(B0−h_min)
                  +O(n³ loglog(3X)/log X+q log_X N_rec).
This is a real stronger rank restriction conditional on the positive rare-margin region, not automatically a stronger count. At r=N it recovers the old surface determinant threshold. At r<N its crucial extra term q n(B0−h_min) is generally positive. Merely improving a fixed rank fraction or lowering a degree by a constant factor leaves the n² nonpersistent intersection count at the same exponent. At the symmetric live-near box B0 is appreciably larger than the displayed h_min for the relevant widths, so this inequality alone cannot be presented as an endpoint transfer.

The remaining necessary mechanism: obtain a short relation whose height and degree profile force persistent factorization OR bound the isolated intersection count by something genuinely smaller than n², without silently using degree-dependent X^ε. These weighted-kernel identities and degree-linear rarity supply explicit tools/inequalities for that task. No new global exponent claim.


Independent internal mathematical audit: FULL PASS §§1–5 within stated hypotheses, including exact saturation/index, rank-image factorial factors, weighted Siegel height and degree-uniform errors. This is a height/rank restriction only, not an improvement of the nonpersistent count or a proof of the endpoint.
