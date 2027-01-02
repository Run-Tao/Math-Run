# Exact directional observable for the transposed full graph

January 2, 2027. Independently reviewed structural transfer of the reviewed multiplicative-centering quotient; no directional aggregate or endpoint claimed. This generalizes k centering to integer linear combinations without the m-content loss when the k coefficient is a q-unit.

## 1. Exact graph and all unit/sign conditions

Fix actual q=bc>1,s=b+c with b,c coprime, and the true full rows. Q=q+s a, R=(q m+s)/a, Q R=q² k+E, E=s²−q, and a R=q m+s. Take integers λ,μ with λ≠0, gcd(λ,μ)=1, gcd(λ,q)=1, all of polynomial height in X. Define
  ζ=λ k+μ m,
  P(a)=λ Q+μ q a=λ q+L a, L=λ s+μ q,
  E_ζ=λ E+μ q s, D=q².
Then exactly
  P R=D ζ+E_ζ.                                       (1)
All signs are allowed for λ,μ,ζ,P,E_ζ. L is nonzero: L=0 would imply q|λ s, contrary to q>1 and λ,q and s,q units. The required gcds hold:
  gcd(L,D)=gcd(E_ζ,D)=gcd(P,D)=1
on actual rows, since mod q they reduce to λ s, λ s², λ s a respectively. Also gcd(P_c,L)=gcd(λ q,L)=1 at any integer center a0 (gcd(λ,L)=gcd(λ,μ q)=1 and gcd(q,L)=1).
Hence P is primitive linear, nonzero on actual rows, and E_ζ+Dζ0 is nonzero for every integer center ζ0. Negative values are handled by absolute values in divisor/height arguments; no positive E_ζ assumption is needed.

## 2. Exact adaptive center, scale conditions, arithmetic

Choose one actual first full row at fixed b,c, and let a0,ζ0,R0 be its values. Then R0=(Dζ0+E_ζ)/P_c is its genuine positive integer with scale X^J, where J=B0+μ_M−α and μ_M denotes the physical M logarithm (not the integer observable coefficient μ). Put x=a−a0 and center
  Z=(P/P_c)R−R0=D(ζ−ζ0)/P_c.                          (2)
Fix dyads |P_c|~X^B_P, |L|~X^S_P, actual P of the same sign and magnitude comparable to P_c, horizontal width X^u and ζ-width X^v. Require
  u<=α, S_P+u<=B_P (up to fixed dyadic constants), J_z=D0−B_P+v<=J,
and use the actual first-row center (so R0/X^J bounded above and away from zero even if ζ cancels). These are real-geometry scale hypotheses, not conclusions about every slope or pair. If P nearly vanishes or changes sign, use other admissible dyads/centers or do not apply this chart. All parameter heights polynomial by assumption.

The basis x^h R^{m0} Z^{m−m0}, m0=max(0,h−d), in original V(d,n) is determinant-one rational triangular because Z=R+(L/P_c)xR−R0 (same expansion h'=h+t,m'=m−s0, t+s0<=m−m0). Both ambient/relation basis changes preserve the original integer evaluation determinant and exterior scalar. Unlike pure m centering, now use the EXACT graph (1) with primitive P, D-unit slope L and D-unit E_ζ. Every PR14 arithmetic valuation proof works in the local Laurent (P,ζ) ring with the affine x change (L unit mod primes of D). There is no nonunit ζ substitution content: from the original coordinates replace R=(Dζ+E_ζ)/P, and the transformed persistent multiplier after D^{-j} is P^{-r}G(x,ζ−ζ0), nonzero modulo p|D by primitivity of G and invertible affine x/shifted ζ coordinates. At p∤D, substitution in x,R is injective after localizing at primitive P, so λ_ext is locally integral. Therefore the same arithmetic λ_ext divisibility D^{ℓ n(n+1)/2} is retained verbatim.

The local surface cap is
  R_s,P=max(0,[c_x u+J/6+c_R J_z−c_R D0]/c_f)
with usual shape coefficients. Refinement remains in original x,R coordinates; integer auxiliary relation height unchanged.

## 3. Persistent curve quotient and general height budget

Let G(x,y) be primitive absolutely irreducible bounded-degree, y=ζ−ζ0, partial degrees i,j≥1, multiplicity r at
  x_*=-P_c/L,
  y_*=-(E_ζ+Dζ0)/D = -E0/D,
where both coordinates are in lowest terms by the gcds in §1. Thus r<=min(i,j). Set ℓ=i−r. The integral multiplier
  F=D^j G(x,(P R−E0)/D)/P^r
has exact P-factor r by Taylor (homogeneous form (1/L,R/D)), is integral/absolutely irreducible after localization, and has R-degree j and weight h−m=ℓ. Relation space exactly V(d−ℓ,n−j). The determinant-one centered basis in both spaces leaves the arithmetic scalar invariant.

Scale x=X^u ξ, Z=X^{J_z}z. R/X^J=(c+δ z)/(1+η ξ), with c>0 bounded away, δ=X^{J_z−J}<=1, η=L X^u/P_c signed bounded. On actual P/P_c comparable positive, clearing powers n and n−j internally gives the same compact independent polynomial bases as the reviewed multiplicative k center (δ=0 uses distinct poles for η≠0, signs immaterial). The cleared multiplier is exactly
  F_tilde=D^j P_c^{-r}(1+η ξ)^{j−r}
       G(X^u ξ,(P_c/D)X^{J_z}z).
The last coefficient is X^v times a signed factor bounded away from zero. Thus norm height ≥H_v+jD0−r B_P (H_v for G at physical x,ζ widths), and the centered exponent sums/quotient smooth pool apply identically. The local persistent cap is
 P_P=[((2p−1)ℓ+j p²)u+jJ+(ℓ+j(2p−1))J_z
       −(2p−1)(H_v+jD0−r B_P)−ℓ D0]/(ℓ+jp)².         (3)
This is independent of the coefficients λ,μ except through actual scale exponents, units, and height lower bounds.

For general slopes use the actual rational basepoint heights (do NOT import the special old iteration):
- |x_*|~X^{B_P−S_P}, and clearing its denominator by L^i plus evaluation at radius X^u costs at most i(B_P−u), since S_P+u<=B_P.
- Write f/e for top/bottom nonzero specialized coefficients of G(x_*,Y), at degree n_f for P_f(x). Then D^r|L^{n_f} P_f(x_*) by gcd(D,L)=1; hence H_v>=f v+rD0−n_f S_P−i(B_P−S_P−u). In particular the coarser i(B_P−u) bound is valid.
- Let N_Y=log_X|E0|. Applying the numerator rational-root theorem to L^i times the specialized polynomial after removing its lowest power Y^e gives |L^i P_e(x_*)|>=|E0|^r; no cancellation of L powers asserted (E0 may share L). Thus H_v>=e v+r N_Y−i(B_P−u). If N_Y−D0>=v, reciprocal-root cancellation gives the additional r(N_Y−D0−v) on the top-coefficient denominator height above.
- H_v>=i u,j v; if f<j then P|P_j by primitive linear divisibility, yielding H_v>=j v+B_P (norm of P at scale X^u has constant magnitude |P_c| and bounded relative linear coefficient).
These statements remain valid at signed basepoints. Linear-y constant denominator graph has D|d0 and L|lc P_graph (clear x denominator and reduce mod L, for nonconstant x polynomial), so cap max(0,v−S_P) as before. Fixed ζ gives divisor-many a via (1), since Dζ+E_ζ≠0; fixed a genuine rows divisor-many via M<q. Off-basepoint factor gives divisor-many actual a because every actual |P| divides its fixed nonzero cleared basepoint evaluation, coprime denominators. Ordinary large-degree cap max(u,v)/degree also holds.

Thus (2)–(3) give a scoped local row cap X^{R_s,P+max(R_s,Pc)+epsilon} under these actual block/height hypotheses, conditional on inherited PR14 chain. This is a parameterized exact principle, NOT a result about the aggregate over all directions.

## 4. Why slope selection must be coupled to actual first labels

For a pair at the same q,s, the observable gap is λ Δk+μ Δm. Taking μ=1 and λ≈−Δm/Δk can make this small when Δk≠0, but λ is then a pair-dependent choice ranging through about A on generic cap scales. One cannot multiply a local strip cap by A and still reach the target, nor claim O(1) choices per first label without proof. A slope chosen from an actual first row (e.g. λ≈−m1/k1 or −a1) is permissible in (2), but its residual gap for arbitrary second rows can be as large as M; this does not automatically cover generic far m/far k pairs. The remaining problem is a true directional aggregate or a new nonlinear exact observable with O(X^epsilon) choices per first label. No such assertion is made here.

Independent internal audit passed Sections 1–4, including primitive P conditions, signed scales and exact basis transfer. No directional aggregate or endpoint is asserted.
