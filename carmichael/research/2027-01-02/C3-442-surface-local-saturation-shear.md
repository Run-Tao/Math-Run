# Integral determinant local saturation and exact shear obstruction

2 Jan 2027. A structural diagnostic for the missing nonpersistent surface valuation. It does not prove the endpoint or rule out concentration in actual SHORT physical boxes. It shows that purely local graph integrality and prime-unit residue masks, even using the full local evaluation lattice rather than slice estimates, cannot improve the leading divisor of the current trapezoid determinant. Also a natural R−νk shear is exactly compensated by its change of basis.

## 1. Full local physical graph

Fix coprime positive a,b, a<b, L=a+b,v=ab,D=v²,E=L²−v, c=c0+x, Q=Lc+v=Q0+Lx (positive in the actual block). The normalized equation with k,m positive is equivalent to QR=Dk+E and
 m=(cR−L)/v=(vk−1−R)/L.
For integer Q,R,k with (c,v)=1, the first quotient is integral: mod v, QR≡L², Q≡Lc and (L,v)=1. It gives mQ=c v k−(c+L), the full equation. The other formula follows by substitution. In particular for all primes p|D, Q,L,E are local units and every local pair (Q∈Z_p^×, k∈Z_p) gives R=(Dk+E)/Q, c=(Q−v)/L, m=(vk−1−R)/L, all locally integral, c unit at p.

The prime forms (ma+1,mb+1,mc+1) are automatically p-units at p|D. E.g. p|a implies L≡b, R≡L/c, m≡−1/L−1/c mod p. Then ma+1≡1, mb+1≡−b/c, mc+1≡−c/b, all nonzero. The case p|b is symmetric. For p∤D, every local pair (x,R) gives integral k=(QR−E)/D and m=(cR−L)/v, and
 ma+1=(cR−a)/b, mb+1=(cR−b)/a, mc+1=(c²R−Lc+v)/v.
For fixed c mod p, if c≠0 these exclude at most three R residues; if c=0 all are units for all R. These masks are the only primality restrictions imposed below (actual simultaneous primality is NOT asserted).

Let V(d,n) use monomials x^h R^m with 0≤m≤n, 0≤h≤d+m. Assume n,d≥1 and d=O(n) (fixed profile), N=dim V=O(n²). For any N local graph rows let Z be the square integral monomial evaluation. The known arithmetic divisor is D^b with
 b=Σ_{(h,m)} min(h,m)=d n(n+1)/2+n(n+1)(n+2)/6.
The usual factorial divisor, away from primes dividing D, is
 F=∏_{(h,m)} h! (m−max(0,h−d))!.
We prove for each prime p that exists an N-row local graph unit-mask determinant with valuation at most the corresponding known valuation plus a tightly controlled error.

## 2. p|D: saturated arithmetic basis, sharp up to ordinary p-ordering

At p|D replace x by Q in the monomials (L a unit, triangular invertible). Group by e=h−m, m0=max(0,−e). The arithmetic changed columns are
 B_{e,t}(Q,k)=Q^e(E+Dk)^{m0}k^t, 0≤t≤n−m0,
with e from −n to d. As in Codex28, the transition determinant is a p-unit times D^{-b}. For Q unit all columns are local integral. Multiply each evaluation row by Q^n, a unit. The resulting columns are polynomials
 Q^{n+e}(E+Dk)^{m0}k^t
in the rectangular space deg_Q≤n+d, deg_k≤n. Modulo p they are distinct Laurent-cleared monomials Q^{n+e}k^t times E^{m0} units, so their coefficient matrix C, of size Nrec×N, has an N-minor which is a unit.

Choose the full tensor grid in Q,k using the first n+d+1 positive p-units for Q and integers 0,..,n for k. The rectangular monomial evaluation matrix V is square with tensor product Vandermonde determinant. Its valuation is
 v_p(det V)=(n+1)Σ_{i<j}v_p(Q_j−Q_i)+(n+d+1)Σ_{i<j}v_p(k_j−k_i)
 =O(n³/(p−1)).
Indeed the increasing sequence of positive p-units cycles in residues modulo p^l with period φ(p^l), so for each new index j there are exactly floor(j/φ(p^l)) earlier entries with same residue modulo p^l. Sum over j and l, using Σ_l 1/φ(p^l)=p/(p−1)²≪1/(p−1). For consecutive k the analogous bound uses Σ_l p^{−l}=1/(p−1). For p>n+d+1 the grid Vandermonde is a p-unit.

The evaluated coefficient matrix E_grid=V C has some N-row minor of valuation ≤v_p(det V). Proof: if every N-minor of E_grid had larger valuation, C=V^{-1}E_grid and Cauchy–Binet would make every N-minor of C divisible by p, since every N-minor of V^{-1} is, up to sign, a complementary V-minor divided by det V (Jacobi adjugate identity). Contradiction. Select those N rows. Undoing row and basis changes yields
 v_p(det Z) ≤ b v_p(D)+O(n³/(p−1)).
For p>n+d+1 this is equality with the known arithmetic divisor. All selected rows have the unit masks of §1. This shows there is no additional leading purely local p-adic valuation at the large D primes. Summed over p|D, the potential extra log-divisor is
 O(n³ Σ_{p|D} log p/(p−1))=O(n³ log log(3D)).
The last elementary bound follows by splitting primes at log(3D): small prime sum O(log log(3D)) by Chebyshev, large prime contribution ≪log D/log(3D).

## 3. p∤D: sharp factorial valuation even imposing prime-unit masks

Group columns by h, write m0(h)=max(0,h−d) and N_h=n−m0(h)+1. Choose distinct x_h for 0≤h≤d+n (unrestricted consecutive h if p≥11; if p≤7 choose one arithmetic progression with step p and c0+x_h≡0 mod p). Replace x^h by the integer monic Newton polynomial ∏_{i<h}(x−x_i) for each m. All lower h columns at that m exist, so the triangular transition has determinant one.

Take N_h rows at x=x_h, with R distinct p-units avoiding the at most three excluded prime-form residues from §1. Blocks of this evaluation matrix are lower triangular by h. Its diagonal h-block is a common factor ∏_{i<h}(x_h−x_i) in each column, times the Vandermonde of the selected R nodes and the row units R^{m0(h)}. Thus its exact valuation is
 Σ_h N_h v_p(∏_{i<h}(x_h−x_i)) + Σ_h Σ_{i<j} v_p(R_{h,j}−R_{h,i}).
For p≥11, the first sum is exactly Σ_h N_h v_p(h!).
For p≤7, taking x in the indicated progression costs additionally Σ_h N_h h=O(n³), at finitely many primes.

For each h at p≥11 choose R as the increasing sequence of positive integers outside the forbidden residue classes modulo p, including R=0 mod p. Let t_h be their number (≤4). The allowed residues mod p^l then cycle with period (p−t_h)p^{l−1}. The valuation of the R Vandermonde of length N_h is exactly
 Σ_{j=0}^{N_h−1} Σ_{l≥1} floor(j/[(p−t_h)p^{l−1}]).
At p≤7, the chosen c=0 mod p makes all prime forms units, and we can choose ordinary p-unit R sequence instead. The old R factorial contribution is Σ_h Σ_j Σ_l floor(j/p^l).

The aggregate excess in the logarithm of all these p∤D valuations over log F with its D-prime part removed is O(n³). For p≥11, the difference of floors is at most
 4j/[(p−4)p^l]+1
when (p−4)p^{l−1}≤j, and zero otherwise. The first terms summed with weight log p over l,p are O(j) by convergence of Σ_p log p/p². The second terms occur only at p^l≤2j and their weighted sum is ψ(2j)≪j (elementary Chebyshev). Sum over h,j<N_h; Σ_h N_h²=O(n³). The finitely many p≤7 contribute O(n³) by the p-ordering bound and the x step. This verifies the stated aggregate excess and respects every local prime-unit mask, rather than using a dense unconstrained integer grid.

## 4. Genuine integer normalization of local grids (but not short boxes)

For any fixed prime p and finite prescribed precision, each local row above is realizable to that precision by an actual positive integer solution of the full normalized equation with (a,b)=(b,c)=(a,c)=1 and a<b<c. This makes the saturation a diagnostic for the local arithmetic of the normalized equation, not merely a formal matrix.

Choose c by CRT to approximate its local value p-adically and be coprime to v (and large enough >b). If p|D the local c is already a p-unit; choose unit residues at the other divisors of v. Then Q=Lc+v is coprime to D. Impose Dk≡−E mod Q and k congruent to its local value, and choose k sufficiently large positive. The two congruences are compatible when p∤Q. If p|Q, necessarily p∤D: the local chosen c (from the grid) has Q_local≠0, choose precision high enough to fix e0=v_p(Q_local)=v_p(Q), and approximate c,k to the target precision plus e0. Local identity Q_local R_local=Dk_local+E ensures compatibility modulo p^e0; CRT works and division by Q gives the required R congruence. The resulting R=(Dk+E)/Q is integer, m=(cR−L)/v is positive integral for large k, and the full normalized equation follows from §1. All local masks remain satisfied to sufficient precision (at D primes automatically). Entries and determinant can be kept congruent modulo a power of p exceeding their finite valuation, so the local determinant valuation is exactly retained. Simultaneous constraints at finitely many primes can also be imposed row-wise via CRT at higher precision, then solve the remaining k congruence with Q. However c,k can be far outside a prescribed dyadic range, and the three prime forms need not be prime. No density of actual admissible prime tuples is claimed.

Consequently any universal divisor derived by local constraints alone (without actual short ranges, primality beyond unit masks, or other cross-prime structure) has log at most
 b log D + log(F with D primes removed) + O(n³ log log(3D)).
This matches the present surface arithmetic/factorial leading valuation when n is a fixed positive power of X and D polynomially sized. It does NOT imply all actual short-box evaluation determinants have this valuation; extra global/short-interval dependencies remain exactly the opportunity for new work. Likewise C3-137 grants favorable lower-set profile slice estimates; this is an additional sharp local diagnostic for the current trapezoid.

## 5. A natural shear has exact arithmetic/archimedean compensation

In a live box where D/Q0 grows as a power of X, choose ν nearest integer to D/Q0, so ν~X^(D0−B), D0=log_X D≈2α+2β,B=β+γ. Introduce the actual integer
 S=R−ν k=((D−νQ)k+E)/Q.
With |x|≪X^u,J=D0+K−B and Q~Q0~X^B, its magnitude is
 |S|≪X^Y, Y=max(K,J+u−γ)
since |D−νQ0|≪Q0, ν L |x|≪X^(D0−B+β+u), and E/Q≪X^(β−γ)≤1. Thus replacing xR by S can shrink the arch exponent by at most γ.

For each original monomial x^h R^m choose any fixed integer 0≤l_{h,m}≤min(h,m), replace by x^{h−l}R^{m−l}S^l. The identity
 S=((D−νQ)R+νE)/D
shows this is a triangular change of basis in V(d,n) with leading coefficient (−ν L/D)^l: expansion uses the three monomials xR,R,1; every lower term has h'≤h,m'≤m,h'−m'≤h−m, so is admissible, and non-leading terms have lower total degree. Hence for every row set exactly
 det Z_shear = (−ν L/D)^{Σ l_{h,m}} det Z.
The old arithmetic divisor becomes D^{b−Σl} (ν L)^{Σl}; retaining the old factorial valuations at other primes gives the same scalar factor in the log lower bound. Its exponent change is (D0−B+β−D0)Σl=−γΣl, cancelling the maximal arch improvement (u+J−Y)Σl≤γΣl. Therefore this natural triangular shear cannot improve the leading comparison purely by its arch shrink. By the saturation above no additional leading *local* divisor is hidden in this scalar-equivalent lattice. This limitation concerns this exact class of transformations; it does not rule out nontriangular mixed-coordinate spaces, global short-interval congruence averaging, or a new nonpersistent count.

The structural conclusion: a uniform new endpoint mechanism needs genuinely more than local p-orderings, prime-unit masks and the standard D-diagonal arithmetic divisor (even after this shear). Seek a valuation or occupancy theorem that uses physical interval lengths/cross-prime coupling, or a different factor tracing count. No further numerical fraction fitting attempted.


Independent internal mathematical review completed, within stated hypotheses and limitations. This does not establish the global 1/3 endpoint; external human review pending.
