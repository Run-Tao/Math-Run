# Low-congruence difference-cell bound

Research note, 31 December 2026. Independently AI-audited. At T35 scales take prime h≈T⁶, a≈T⁴,k≈T³,s≈T⁵, with all these positive intervals (and shifted variables below) strictly below h. Low candidates satisfy (a²k+1)s+a≡0 mod h. This counts a relaxation; square and N primality not imposed.

Take two candidates (a,k,s),(a+D,k+V,s+δ), signed integer differences. From first, k≡−(s+a)/(a²s) since a,s units mod h. Substitute into second and multiply a²s. Write C=(a+D)²(a²V−1)+a². The resulting polynomial congruence is
    C s(s+δ)−a(a+D)D s−a(a+D)² δ≡0 mod h.
For fixed a,D,V,δ it is a quadratic in s. It is nonzero modulo h whenever the difference triple is nonzero: if identically zero, constant coefficient forces δ≡0 because a,a+D units; as |δ|<h, δ=0. Linear term then forces D=0 (|D|<h). Finally quadratic coefficient becomes a⁴V, forcing V=0 (|V|<h), contradiction. Hence at most two roots s modulo h, and s interval <h means at most two integers. k is then uniquely determined by the first low congruence as k interval<h.

Thus the number of ordered nonidentical low-candidate pairs in boxes |D|≤U, |V|≤V0, |δ|≤W is O(A(U+1)(V0+1)(W+1)), regardless of high-digit equality. In particular it bounds the same portion of E_h. If the product of widths-plus-one is O(T^{7/3}), the component is O(T^{19/3}), at the required average prime-h energy cap; a strict margin follows from O(T^{7/3−η}) for any fixed η>0. For same-s W=0 or same-a U=0 this strengthens many of the separate close high-digit pair estimates. Identical triples are ordinary energy diagonal and excluded here.

This is not a bound for arbitrary cross-large differences: taking U≈A,V0≈K,W≈S loses the full product, and covering all clusters by these boxes reintroduces the missing cross-cluster energy. It is a local difference-cell occupancy theorem on the relaxed low congruence, not a power saving for total actual Carmichael counts.
