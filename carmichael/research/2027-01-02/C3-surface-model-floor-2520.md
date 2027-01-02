# Surface-budget floor on a live adjacent box

Independently internally cross-checked corollary of C3-137 §§1–4, not a lower bound on the actual count. Grant the stated lower-set determinant model its strongest slice divisibility, optimal one-coordinate/full-grid refinement, and zero cost for every persistent curve. No claim is made about other arithmetic sieves or possible additional valuations.

Write X=T^21 and the A,B,C,M exponents in base T as (3−d,3,3,4+d/3). Their weighted product exponent is 21. For 0<d<3/40, the previous bounds are B1=7+d/3, B2=8−d/3, U=26/3−16d/9, V=23/3−7d/9. The legacy raw, optimized, and interpolation sieve exponents F0,E0,R0 all equal 7+d/3. The optional 411 exponent is 8−7d/12, since the max term has negative argument −1+2d/3. Note M<BC and B²>AC. Equal B,C exponents permit b<c via constant factors.

For every admissible nonnegative nondegenerate profile f of C3-137, use c_x=1/2∫f², M1=∫t f(t), c_R≤M1, Z=max(c_x,c_R)>0, c_A≥0 as in the slice model. At horizontal width T^w, 0≤w≤3, write E_0(w)=w c_x+7M1−12 c_A and E_d(w)=E_0(w)−(2d/3)M1+2d c_A. The R and D exponents are now 7−2d/3 and 12−2d. The previous profile inequalities give E_0(2)≥(c_x+M1)/20 and E_0(3)≥Z+(c_x+M1)/20. Hence with λ=1/20−2d/3>0 we have E_d(2)≥λ Z and E_d(3)≥(1+λ) Z. For w≤2, E_d(w)/Z≥λ−(2−w), using c_x≤Z. For 2≤w≤3, E_d(w)>0 and w−E_d(w)/Z is affine. Both cases yield w−max(E_d(w),0)/Z≤2−λ.

Even counting only the nonpersistent budget with the profile's best allowed initial one-coordinate refinement, the stated upper-bound scheme pays at least 9−d−(2−λ)=7+1/20−5d/3. Equate this and 7+d/3 at d=1/40: the common exponent is T^(841/120), that is X^(841/2520)=X^(1/3+1/2520).

Explicit live box at d=1/40: (119/40,3,3,481/120), K exponent 31/30; B1=F0=E0=R0=841/120, B2=959/120, U=388/45, V=2753/360, optional 411=3833/480, λ=1/30. For every strictly smaller target all these preliminary bounds leave the exponent box live and the idealized nonpersistent budget cannot meet it. At equality the elementary/sieve estimates suffice on THIS box. No actual Carmichael point need be asserted. If strict interior is needed for a strictly smaller target, continuity gives a small perturbation of exponents (choose β<γ and reduce the product) with the relevant strict margins intact; c_A≤M1 by applying |S|²/2≤∫_S t on each slice, so profile perturbation losses are controlled uniformly by c_x+M1.

Conclusion: a recurrence of X-exponents tending to 1/3 cannot follow just by sharpening persistent odd/even-curve estimates in this fixed profile/refinement/initial coverage model. A change in a structural input or a different argument avoiding this live box is necessary.

Source: Math-Run C3-137-uniform-profile-obstruction-and-endpoint-lemma.md at 7944c68f421e2f72cce698b8b11d8d4e66c6ce9a. Four-region sieve definitions are in Note 27 §1 and optional C3-411. Internal independent review of this exponent budget is distinct from peer review.
