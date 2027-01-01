# C3-271 — Fixed incident large label and edge-factor fiber theorem

January 1, 2027. Actual symmetric full-k samples only. Coordinator checked the argument; independent review passed. This closes all large-square-divisor tails for the two small-large edge factors, not the entire C3(X) endpoint.

Consider positive integer labels x,y,z satisfying kxyz=m(xy+xz+yz)+x+y+z with actual positive m,k. Let P=p_xy=kxy−m(x+y)−1=(mxy+x+y)/z>0. Fix an incident label y in a large box y~B, and fix P. Take x and z varying in label boxes whose widths have product O(AB)≲B² (the standard boxes when y is one of the two large labels).

Exact identity:
    P(y+z)−x = y²(kx−m),
since yP=kxy²−my(x+y)−y and zP=mxy+x+y.
Consequently all projected points (x,z) lie in one affine integer lattice coset defined by Pz−x≡−Py mod y². Its underlying lattice has determinant y² (coefficient of x is −1). Its projected box area is O(AB)≲y². Recovering m=(Pz−x−y)/(xy), k=(P+m(x+y)+1)/(xy) shows each projected point gives at most one actual sample.

**Noncollinear case.** Triangulate the finite point set in the convex hull, keeping every projected point as a vertex, including collinear points on boundary segments. If N points are not all collinear, the triangulation has at least N−2 nondegenerate triangles (elementary planar triangulation/Euler formula). Every triangle whose vertices lie in the affine lattice has area at least y²/2 by lattice covolume. All triangles fit in the projected box of area O(y²). Thus N=O(1).

**Collinear case.** If x is fixed, the congruence fixes z modulo y², since gcd(P,y)=1 (P divides F(y), which is 1 modulo y). There are O(1) values in its dyadic interval of length O(B). Otherwise there is an exact integer line u z−v x=w, u≠0, whose coefficients have polynomial height: take the differences of two distinct x values as u and the corresponding differences of z as v, and use one point to determine w. The identity m x y=P z−x−y now yields
    u x y m = (Pv−u)x + P w−u y.
If the integer P w−u y is nonzero, then x divides it, giving only divisor-many x and consequently z. If it vanishes, m=(Pv−u)/(u y) is fixed, and the other full-k relation kxy=P+m(x+y)+1 implies x|P+my+1. The latter is a fixed positive integer, divisor-bounded in polynomial height. Again there are only divisor-many x,z. A set of at most one point is automatic.

This proves uniformly
    # {actual samples with fixed incident large y and fixed P=p_xy} ≪ X^ε.
It does not require first fixing m or k, or assuming any hypothetical distribution of inverse-square residues. The full-k equation is crucial in the exceptional collinear constant case.

## Square tails for small-large edges

For x~A and y,z~B, P=p_xy=(mxy+x+y)/z≈M A. The number of positive integers P≲C M A that have any square divisor r² with r>U is at most
    Σ_{r>U} floor(C M A/r²) ≪ M A/U.
Multiply by O(B) choices of fixed large incident y and the fiber theorem. With U=Bρ^(1/3), ρ=A/B, the actual count is
    ≪ X^ε B·M A/U = X^ε M Bρ^(2/3),
which is endpoint-compatible (strict saving ρ^(1/3) relative to M Bρ^(1/3) in power-small ρ boxes). The symmetric small-large edge uses the other large incident label.

Combined with the separately independently reviewed medium-square-divisor edge theorem for R=ρ^(−1/3), U=Bρ^(1/3), this shows all remaining actual p_ab and p_ac have square parts less than max(1,ρ^(−1/3)), apart from endpoint-cost deleted components. More precisely, in a power-small ρ box with R≤U and R>1, any square part ≥R would itself be a divisor r in the medium or large deleted ranges. In the case R=1 the medium/large estimates already cost the entire relevant sector at the endpoint scale. There is no surviving giant-square-prime branch on either small-large edge. This conclusion needs no conditional matching assumption.

## Large-large edge limitation

The same fixed incident large label theorem applies to p_bc. Here P≈M B²/A=M B/ρ, so the large-square-divisor tail cost is
    ≪ X^ε B·(M B²/A)/U.
It meets the endpoint only for U≳Bρ^(−4/3). The medium-square cut for p_bc previously reached U=Aρ^(1/3)=Bρ^(4/3). Therefore the intermediate interval between those two cutoffs remains, as does the generic sector where all edge square parts are already small and the squarefree kernels are large. This is a genuine aggregate closure for just the two small-large edge square tails, not a proof of all giant or all squarefree cofactor cases.

No change of the global candidate exponent.
**Independent review:** Review14 and coordinating review verified the determinant-y² affine lattice triangulation, vertical/collinear exceptional divisor counts and both endpoint tail thresholds. No human peer review. Both small-large edge square tails are controlled; generic tiny-squarepart and intermediate large-large sector remain open.
