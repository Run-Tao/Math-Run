# Uniform short-multiplier pruning in the adjacent \(T^{21}\) fixed-fibre boxes

Independently reviewed restricted proof candidate, January 2. An explicit transfer of PR19 Codex Note 38 to a different parameter family. It uses the same previously reviewed *analytic determinant chain* from Notes 28--30 and C3-487 and the centered short-multiplier modifications of Note 38. The finite certificate below checks only exponent arithmetic. It does not assert a new global exponent or prove the remaining separated moment.

## 1. Statement

Take \(X=T^{21}\) and the genuine positive full normalized equation
\[
 kabc=m(ab+ac+bc)+a+b+c
\]
with pairwise coprime \(a,b,c\) in dyads
\[
 A=T^{3-\delta},\qquad B=C=T^3,\qquad
 M=T^{4+\delta/3},\qquad K=M/A=T^{1+4\delta/3},
 \qquad 0\le\delta\le1/10.
\]
All constants may depend on fixed dyadic widths. Work at fixed actual \((b,c)\), not fixed only one physical factor. Put \(\kappa=1/2\). On this entire line the aggregate number of ordered distinct genuine near pairs \(|k_i-k_j|\ll T^{1/2}\) is \(O_\epsilon(T^{8-\eta+\epsilon})\), and of ordered distinct genuine triples with **diameter** \(\max_{i,j}|k_i-k_j|\ll T^{1/2}\) is \(O_\epsilon(T^{9-\eta+\epsilon})\), for an absolute \(\eta>0\). In the true low-gcd noncollinear triple reduction one can therefore also impose \(|k_i-k_j|>T^{1/2}\) on **all three pairs** of the surviving dense-fibre triples. This uses the full equations, all original physical masks, and the dense-fibre removal argument; it does not bound all triples that have only one close pair.

## 2. Centered determinant transfer

Use \(q=bc,\ s=b+c,\ Q=q+sa,\ D=q^2,\ E=s^2-q,\ R=(qm+s)/a\). The exact integral graph \(QR=Dk+E\) has parameters in \(\log_T\) units
\[
 u=\alpha=3-\delta,\ B_0=6,\ D_0=12,\ K=1+4\delta/3,\ J=7+4\delta/3,\ \gamma=3.
\]
Within a multiplier interval centered at \(k_0\asymp T^K\) with \(|y|=|k-k_0|\ll T^\kappa\), put \(\sigma_0=K-\kappa,\ N_0=D k_0+E,\ U=1-QR/N_0=-Dy/N_0\). All denominators, normalized coefficient sizes and unit conditions in Note 38 continue to hold uniformly: \(Q\asymp T^6\), \(D\asymp T^{12}\), \(N_0\asymp T^{12+K}\), \(R\asymp T^J\); \((N_0,D)=(Q,D)=(s,D)=1\) on actual rows. The same triangular basis \(a^i R^j U^{n-j}\) has determinant one in the integral surface space. Thus the surface exponent from that note is
\[
 R_s=\max\left(0,\frac{c_x u+(\theta/2+1/3)J-c_D(D_0+\sigma_0)}{c_x+c_D}\right),
 \quad c_x=(\theta^2+\theta+1/3)/2,\quad c_D=\theta/2+1/6.
\]
Take the fixed shape \(\theta=4/5\). Direct substitution gives
\[
 \boxed{R_s=\frac{213}{436}-\frac{299}{654}\delta.}
\]
It is positive throughout the line and at most \(213/436\).

For a primitive persistent factor \(G(a,y)\) with partial degrees \(i,j\), basepoint multiplicity \(r\), \(\ell=i-r\), and \(\log_T\)-height \(H\) in radii \(T^u,T^\kappa\), use Note 38 equation (5), with fixed curve shape \(p_*=7/4\) (not a physical prime):
\[
 P_c=
 \frac{((2p_*-1)\ell+jp_*^2)u+(\ell+j)J-\ell D_0-\ell\sigma_0
       -(2p_*-1)[H+(j-r)B_0-j\kappa]}{(\ell+jp_*)^2}.
\]
The shifted basepoint is \((-q/s,-N_0/D)\). Its horizontal size \(T^{3}\) and coefficient \(s\asymp T^3\) are uniformly the transposed scale; clearing the denominator costs \(n(B_0-u)\) for degree \(n\). Therefore the individual height bounds of Note 38 (6) hold unchanged with these parameters; when \(f<j\), \(f\) may be weakened to \(r\). The second height line (the top-column \(Q\)-divisor refinement for \(f<j,r\ge2\)) also applies, since \(\|Q\|\asymp T^{B_0}\) in radius \(T^u\).

## 3. Exceptions, finite certificate and good blocks

Choose fixed shortest-vector deletion parameter \(\Delta=1/5\). For each integer center the lattice
\[
 \Lambda=\{(w,v):q(w+k_0v)\equiv v\bmod s\}
\]
has scaled norm \(\max(|w|,T^\kappa|v|)\) and square-root covolume scale \(T^{\rho}\), \(\rho=(\gamma+\kappa)/2=7/4\). A nonzero vector with norm at most \(T^{\rho-\Delta}\) forces \(s\mid b^2(w+k_0v)+v\). The integer is nonzero since \(|v|\ll T^{\rho-\Delta-\kappa}=T^{21/20}\ll b^2\), so fixing \(b,w,v\) leaves divisor-many \(s\) and hence \(c\). This first exception costs at most
\[
 T^{\beta+2\rho-2\Delta-\kappa}=T^{6-2\Delta}=T^{28/5}
\]
physical pairs per center. Outside it the leading-column bound of Note 38 (7) gives
\[
 H\ge iu+r\gamma-j(\gamma-\kappa)/2-j\Delta-o(1).
\]
Indeed the same homogeneous congruence and covolume show a reduced basis of lengths \(O(T^{\rho+\Delta})\); among the first plus \(0,\ldots,j\) times the second there is a nonzero evaluation divisible by \(s^r\). No count of factors by coefficients is needed.

For \(i=j=2\) also enforce \(H\ge2u+2\kappa+\eta_0\) with \(\eta_0=1/5\). Failure forces the nonzero top column \(T_0(y)=\sum_{h=0}^2 t_h y^h\) to have \(|t_h|\ll T^{(2-h)\kappa+\eta_0}\). As in Note 38, testing its homogeneous congruence at \((1-k_0q,q)\) gives \(s\mid \sum_h t_h(-b^2)^{2-h}(1+k_0b^2)^h\). This integer is nonzero: its vanishing would give the rational root \(-k_0-1/b^2\) in lowest terms, impossible as \(b^2\asymp T^6\) exceeds every nonzero coefficient bound \(O(T^{6/5})\). Fixing the three coefficients and \(b\) costs \(T^{\beta+3\kappa+3\eta_0}=T^{51/10}\) physical pairs, up to divisor losses. Each exception is counted independently; no statistical independence is asserted.

For all \(1\le i<27,\ 2\le j<27,\ 1\le r\le\min(i,j)\) and the two cases \(f=j\) or \(f=r<j\), the exact finite certificate accompanying this note chooses ONE height bound valid across BOTH endpoints \(\delta=0,1/10\). The top-column minimum is tested as a minimum of affine bounds, for which the resulting \(P_c\) is a convex maximum of affine forms; each endpoint suffices. All 12,025 cases give \(P_c\le31/162\), with worst type \((2,2,1,1)\). The ordinary bounded-degree tail at total degree at least 27 costs at most \(u/27\le1/9\). Fixed-coordinate, nonpersistent, non-rational and degree-one cases are identical to Note 38; in particular \(M\ll q,\ \kappa<\gamma=3\). Since \(31/162<\min R_s\), the good localized block population bound is
\[
 U_{bc,k_0}\ll_\epsilon T^{2R_s+\epsilon},
 \qquad 2R_s\le213/218<1 .
\]
The inherited integral determinant, refinement and smooth-point prime-pool statements are exactly those used in Note 38, not new consequences of the finite check.

## 4. Aggregate and dense-fibre transfer

Cover the \(k\)-dyad by enlarged intervals of width a fixed constant times \(T^\kappa\) with bounded overlap so every pair/triple of the requested diameter fits in one. There are \(O(T^{K-\kappa})\) centers. The total genuine row mass is \(\ll_\epsilon BM\,X^\epsilon=T^{7+\delta/3+\epsilon}\), by fixing \(a,b,k\) and using \(ab+(a+b)c\mid (ab)^2 k+a^2+ab+b^2\), a nonzero positive integer. Consequently the good near-pair and diameter-triple exponents are at most, respectively,
\[
 7+\delta/3+2R_s\le7+213/218<8,
 \qquad
 7+\delta/3+4R_s\le7+213/109<9.
\]
Both are decreasing in \(\delta\) by the exact displayed surface slope. Each exceptional block has at most \(T^{\kappa+\epsilon}\) neighbors by the fixed-\(k\) divisor bound. Summing centers, the exceptional vertex mass exponent is at most \(28/5+K\le101/15<7\); pair/triple exponents add \(\kappa\), \(2\kappa\), giving \(217/30<8,\ 116/15<9\). Hence the requested bounds have strict uniform positive margins.

Remove every vertex belonging to any exceptional enlarged block, at the just-proved mass cost. In a remaining fibre of \(n\) genuine vertices, each vertex has \(O_\epsilon(T^{2R_s+\epsilon})\) partners with close \(k\), because each pair fits an enlarged block and the overlap is bounded. Fibres with \(n\le C_\epsilon T^{2R_s+\epsilon}\) cost \(O(Q_{\rm phys} T^{2R_s+\epsilon})\) with \(Q_{\rm phys}=BC=T^6\), hence fit \(T^7\). On the rest, by the same fixed-factor threshold as Notes 31 and 38, close-\(k\) pairs have fraction less than any chosen small constant. Combine with the prior individual and heavy mutual-gcd deletions and the noncollinear deletion of Note 31. On sufficiently large light fibres, the union bound leaves a positive proportion of triples satisfying the actual masks and **all three** \(k\)-separations. Hölder retains the residual target \(T^{21}/(BC)^2=T^9\), now with those separations. No assertion about triples with one close pair is needed. The remaining separated moment is unproved.

The conclusion is an analytical transfer on this specified adjacent parameter family using the same inputs as PR19 Note 38, with strict margins throughout. These true fixed-\((b,c)\) pointwise bounds cannot be imported into the enlarged one-angle phase energy absent the true full equations. No external review or new global exponent is claimed.


Independent mathematical AI cross-review and two additional exact finite reruns, including the coordinator's rerun, found the stated transfer and all 12,025 exponent types valid within the inherited determinant inputs. The numerical checks do not establish those analytic inputs or the separated residual. The margin at δ=0 is `5/218` for near pairs and `5/109` for diameter triples; exceptions are strictly smaller.

## Elementary comparison (added after independent review)
The determinant transfer above is valid within its stated inherited inputs, but it is **redundant as a near-k pruning estimate on this adjacent line**. Fixing actual `(b,c,k)`, the exact relation `Q=q+s a | Dk+E` gives divisor-many `a` (and unique `m`). Hence a multiplier-window of width `T^κ` contains `O_ε(T^{κ+ε})` true rows, which is stronger than the displayed determinant block bound for the selected κ. Multiplying by the elementary total mass `T^{7+δ/3+ε}` gives the near-pair exponent `7+δ/3+κ` and diameter-triple exponent `7+δ/3+2κ`. In particular any fixed κ<1−δ/3 is admissible uniformly with a positive margin for both bounds; dense-fibre removal alone can use κ<1 subject to the other edge thresholds. The symbolic determinant width calculation is retained as a method comparison, not a stronger actual pruning result or independent global advance.
