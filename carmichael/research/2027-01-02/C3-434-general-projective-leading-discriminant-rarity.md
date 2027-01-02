# General full-multiplicity leading discriminant rarity

January 2, 2027. Independent generalization of the critical cubic lemma. Uses the same actual integral graph of Codex28/29 (PR14 d26cdc87c66c5d310f7da3adf34d004b37a55105). This is a local curve-family exclusion, not a global exponent or a claim every persistent curve has full multiplicity. Independent internal mathematical cross-audit completed; external human review and explicit region partition needed before any new global transfer.

Let G(c−c0,k) be primitive integral absolutely irreducible of partial degrees i,j≥2 with multiplicity r=j at the rational basepoint c*=−v/L,k*=−E/v², where L=a+b,v=ab,E=L²−v,(v,L)=1. Assume its coefficient C(k) of c^i is of FULL degree j (equivalently the leading P_j in c has degree i); otherwise this statement does not apply. Let H_actual be the actual scaled coefficient log-height in centered radius X^u and k radius X^K. Suppose
 H_actual ≤ i u+j K+e
for e≥0. Write exponents L≈X^β,a≈X^α and assume fixed strict margins
 jK+2e<jβ,   e<2(β−K),   e/2<2α.
The coefficient C of top c-degree is unchanged by the integer centering, and its scaled norm ||C(X^K k)|| is bounded by X^{jK+e}.

## 1. Full multiplicity and discriminant of C

The polynomial W(z,k)=z^i G(1/z−c0,k) has multiplicity j at z*=−L/v,k*=(v−L²)/v², since z*=1/c*≠0. At every prime π|L, eπ=vπ(L), both basepoint coordinates are π-integral, and the Hasse Taylor expansion of W at that point has all terms of degree <j zero. Substituting z=0=z*+L/v and k=k*+L T, every coefficient of C(k*+LT)=W(0,k*+LT) divisible by π^{j eπ}. Thus C(k*+LT)/L^j is integral over Z_(π), for every prime dividing L.

The degree-j discriminant changes by L^{j(j−1)} under k=k*+LT, and by L^{-j(2j−2)} under scalar L^{-j}. Therefore L^{j(j−1)} divides the integer disc(C). Its scaled archimedean upper bound is
 |disc C| ≪ X^{j(j−1)K+2(j−1)e}.
The hypothesis jK+2e<jβ forces disc(C)=0 for large X. A repeated irreducible factor exists over Q.

## 2. A nonlinear repeated irreducible factor is impossible in the named range

Factor C=c_g ∏ F_i^{m_i} over Z by Gauss, with c_g nonzero integer, primitive irreducible integer factors F_i and degrees d_i≥1. For fixed π|L let a_i be the minimum coefficient valuation of F_i(k*+L T). Translation by k* is an invertible change over Z_(π), so F_i(k*+T) is primitive locally. Scaling T by L then gives 0≤a_i≤d_i eπ (at least one translated coefficient before scaling is a unit, of degree at most d_i). Local Gauss content multiplicativity and π^{j eπ} divisibility of C(k*+L T) give
 vπ(c_g)+Σ m_i a_i≥j eπ,
hence the nonnegative deficits δ_i=d_i eπ−a_i satisfy Σ m_i δ_i≤vπ(c_g).

If F is any repeated irreducible factor of degree d≥2 and multiplicity m≥2, let a_F and δ_F be its local content valuation and deficit. Its normalized shifted polynomial π^{−a_F} F(k*+L T) is integral over Z_(π), so discriminant scaling gives
 vπ(disc F)≥(2d−2)a_F−d(d−1)eπ
 =d(d−1)eπ−2(d−1)δ_F.
Since m≥2 and mδ_F≤vπ(c_g), we obtain the all-prime integer divisibility
 L^{d(d−1)} | disc(F) c_g^{d−1}.
Now write g0=log_X |c_g|≥0 and ||F(X^K k)|| = X^{dK+f+o(1)}, f≥0 up to subpower slack because F has a nonzero integral leading coefficient. Fixed-degree Mahler norm equivalence and multiplicativity applied to C yield g0+m f≤e+o(1), using at least X^{degree×K} for every other factor. The archimedean discriminant upper bound therefore gives
 |disc(F)c_g^{d−1}| ≪ X^{(d−1)(dK+2f+g0)+o(1)}
                    ≤ X^{(d−1)(dK+e)+o(1)}.
Since β>K and e<2(β−K)≤d(β−K), this is strictly smaller than X^{d(d−1)β}≍L^{d(d−1)}. Thus disc(F)=0, impossible for an irreducible degree≥2 polynomial in characteristic zero. Consequently a repeated rational linear factor exists. This argument treats arbitrary prime powers in L, not only squarefree L.

## 3. Repeated linear factor and all-label rarity independent of j

Write C=c_g(r k+s)^2 G_1(k) with (r,s)=1, r≠0, G_1 primitive of degree j−2 (for j=2 take G_1=±1). The previous local content argument gives content valuation of G_1(k*+LT) at most (j−2)eπ, so
 vπ(c_g)+2 min(eπ,vπ(r k*+s))≥2eπ.
Because v(rk*+s)≡r−a²s modulo L, the truncated valuations agree. Hence exactly
 L² | c_g (r−a²s)^2.
Scaled norms give |c_g| max(|r|X^K,|s|)^2 X^{(j−2)K} ≪ X^{jK+e}, so for dyadic logs g0 of |c_g| and U of max(|r|,|s|/X^K)≥1 we have g0+2U≤e+o(1). The triple (c_g,r,s) has at most X^{g0+2U+K+ε}≤X^{e+K+ε} possibilities on each dyad. The hypothesis e/2<2α ensures 0<|r|<a², so r−a²s≠0. For fixed a,c_g,r,s the nonzero polynomial-height integer c_g(r−a²s)^2 permits divisor-many positive L, each fixing b. Across all curves and centers this yields rare pair count X^{α+e+K+ε}. Every genuine full-equation label on those pairs is counted by k, then Q|Dk+E>0 fixes c up to divisor-many choices and m follows. Thus all low-height full-multiplicity/full-leading cases together lie on actual pairs with at most
 X^{α+e+2K+ε}
genuine labels.

If this exponent lies below a target z with margin (or below 1/3 for an endpoint-negligible cut), the low-height type can be discarded wholesale. Else no such conclusion. Outside the rare pairs the type has actual H>iu+jK+e. All conditions are affine in box exponents when e is chosen affine; they do NOT depend on the width u. Use only on polyhedral pieces where every condition has a fixed strict margin. The count is independent of curve number and center and does not claim a cover of arbitrary points.

Examples at the Codex29 limiting pin: K=.06310920252, β=.14285714286, α=.13123952668, β−K=.07974794034. For (i,j,r)=(6,3,3), e=β−6(γ−α)+.002=.07515144579 gives actual rare count exponent .33260937752<1/3. For (4,2,2) on its 4/5 tangent height, e=.8(β−4(γ−α))+.002=.07910934252 gives disc exponent .28443709008<2β=.28571428571 and rare exponent .33656727424<z*=.33720587206 (but >1/3). For larger full-multiplicity j, the nonlinear repeated factor exclusion can be used under the same three explicit inequalities; no automatic claim for r<j or top coefficient degree less than i.


## 4. Uniform height mechanism rather than one binding fraction

For an arbitrary target z and any box with β>K and α+2K<z, define
 E_j(v,z)=min{ j(β−K)/2, 2(β−K), 4α, z−α−2K }.
For every i≥j=r≥2 with genuine full top c-degree coefficient of degree j, choose any 0<e<E_j(v,z) with fixed strict margins. The preceding argument says: either H_actual>iu+jK+e, or (a,b) belongs to a rare pair set whose full genuine labels cost X^{α+2K+e+ε}<X^z. This is a uniform structural upgrade in an open region of box space, independent of the number, height choices or centers of the curves, and independent of i except the full-top hypothesis. In particular
 E_unif(v,z)=min{ β−K, 4α, z−α−2K }
serves for all j=r≥2 simultaneously, and the sharper E_j is available (the first term saturates against 2(β−K) when j≥4). On a fixed compact positive-margin region either use a common e smaller than the minimum, or a finite affine subdivision attaining the piecewise-linear minimum and subtracting fixed slack. This is not a numerical witness search.

At the 1/3 target in the balanced endpoint box α=β=γ=1/7, μ=4/21, K=1/21, the value E_unif is 2/21>0. By continuity it is positive in nearby genuinely live boxes as well. Thus the result is broad and does not rely on the PR14 binding vertex. But it does not cover all endpoint-eligible boxes: if β≤K or α+2K≥z, no positive e is guaranteed by this method. It also does not cover r<j or leading partial coefficient of smaller degree. In the standard i=2j, r=j case, the old distinct-ζ height increment is max(0,β−2j(γ−α)); the new uniform increment improves it only where E_j is larger, and can instead improve the equal-ζ branch j(γ−u). On near-balanced symmetric boxes the old distinct-ζ increment β may be stronger. Always retain other existing height bounds; no claim of monotonic improvement over them everywhere.

For clarity on r<j: projective multiplicity r yields only L^r divisibility of C(k*+LT), hence L^{(2r−j)(j−1)}|disc C when 2r>j, and forces a repeated root only under jK+2e<(2r−j)β. The factor-deficit sum is then ≤(j−r)eπ+vπ(c_g), not ≤vπ(c_g); the repeated-linear conclusion gives at most L^{r−j+2}|c_g(r_1−a²s_1)^2 when that exponent is positive. Nonlinear exclusions weaken in the same way. Thus the full-multiplicity argument cannot simply be extended to all persistent types. This is an exact scope boundary, not a claim those cases are impossible to solve by other means.

## 5. The independent obstruction to reaching the endpoint by improving persistent curves alone

Even pretending *every* persistent curve costs X^ε, Codex29's surface/refinement budget retains the nonpersistent term α+β+γ−u+2R_s with R_s=max(0,h+s u), fixed θ=43/50, c_x=14497/15000, c_f=23447/15000, s=c_x/c_f. At the endpoint symmetric box v(1/3)=(1/7,1/7,1/7,4/21), J=1/3,D_0=4/7, the minimum over u occurs at h+s u=0 since 2s>1. Exactly u=27250/304437, giving minimum exponent 103223/304437=1/3+1744/304437≈.33906194. This exact box is already covered by legacy BM equality, but for corner v(z) with z slightly ABOVE 1/3, the old B1=F=E=z>1/3 and other moment/divisor branches are genuinely live, and this surface minimum remains above 1/3 by continuity. Hence even a zero-cost theorem for all persistent curves will not settle all endpoint boxes using the current fixed surface refinement.

More strongly, previously independently audited C3-137 §4 (main 7944c68f42) establishes a uniform positive gap for the stipulated family of lower-set integral-factorial profile determinants (including arbitrary allowable profiles and optimized initial classes). At its genuinely live perturbation d=.01 in T-units, X=T^21, no such existing slice-divisibility/refinement architecture reaches below T^{7+1/30}, even granting zero persistent curve cost. This is a limitation of that proof architecture, not a lower bound for C3 nor an impossibility theorem for all determinant methods. A new valuation, improved factor tracing/nonpersistent counting, or independent true arithmetic incidence estimate is necessary, in addition to persistent curve improvements.

An exact sufficient arithmetic target remains Codex26's low-gcd L(G)≪X^{1+ε}/(BC)^2 on endpoint-live boxes. A distinct sufficient target is C3-137's genuine average divisor incidence sum over coprime a,b of # {(k,c): k≤M/A,c≈C,Q=L c+ab | Dk+E} ≪BM(AC/B²)^{1/3} X^ε when B²>AC. Neither follows from the new height lemma. The next research objective should be this nonpersistent/average incidence mechanism rather than optimizing successive numerical fractions.

**Independent mathematical cross-audit: FULL PASS on §§1–5 within the stated range.** Checked all-prime Taylor divisibility, local deficit and discriminant inequality for nonlinear repeated factors, repeated linear factor counting with no factor/center multiplicity, strict uniform height region, partial-multiplicity boundary, and the separate inherited surface-only budget obstruction. Root checked exact statements. This is a structural family theorem, not the full endpoint or actual lower bound. Internal AI review only.
