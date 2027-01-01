# Selected larger denominators and the absolute completion coverage limitation

This restricted extension uses C3-355 and C3-357, with their unmasked complete sums, cone Fourier estimate and centered common determinant-frequency chart. It concerns a chosen denominator dyad, not all intermediate frequencies.

## 10. Selected larger-denominator arcs in the intermediate determinant band

The cone estimate in section 9 holds for every positive sampling-grid step, not merely q ≤ H. This gives restricted signed control of additional rational arcs with q ≥ H, and also a quantitative coverage limitation of this absolute-completion argument. It is not a bound for the whole intermediate band.

Fix a determinant-frequency dyad |t| ≍ U/(BH), where 1 ≪ U ≲ B. Take reduced rational centers p/q in this dyad, with q ≍ Q, p ≠ 0, Q ≥ H. A nonempty such dyad has QU/(BH) ≳ 1; in particular Q ≳ BH/U. Use sharp arcs |t − p/q| ≤ cΘ/(BH²), 1 ≤ Θ ≲ B, with c a sufficiently small fixed constant and ΘQ² ≲ BH² if separation in this denominator dyad is needed. The widths are negligible relative to the center dyad. All variables are unmasked and the finite +1 terms are retained.

For fixed k,k′, the complete sum bound in section 6, Poisson completion, and the sharp conic Fourier estimate (14) give

  |sum over a,a′,h,h′ of the integrated normalized weight times e_q(pz)|
   ≪ X^ε (A²H²/q⁴) q² V(q) (rad_{≥7}(q),kk′)
      × Θ(1+q/A)²(1+q/H)²
   ≪ X^ε Θ q² V(q) (rad_{≥7}(q),kk′),

since q ≳ H ≥ A. Here “integrated normalized” means that the scalar arc width Θ/(BH²) has been extracted, precisely as in sections 8–9. Their proof of the sampled Fourier estimate only uses bounded operator norms of the rescaled boxes and packing by grid boxes of side min(1,A/q), min(1,H/q), and so is valid without any upper bound q ≤ H. The W-factor has uniform derivatives on this band, because |t|hh′/P ≲ U/(B C₀) ≲ 1. The same finite perturbation ΘZ₁ = O(Θ/(BH)) is negligible only in normalized derivatives, not deleted from the modular phase.

The positive k and k′ ranges have weighted gcd mean ≪ X^ε K² as proved in section 6. Also sum_{q ≍ Q} V(q) ≪ X^ε Q, and the number of eligible numerators for each q is O(QU/(BH)) in a nonempty dyad. Multiplying the preceding completion by H²/P ≍ H/C₀ and the extracted arc width gives the total over this selected dyad:

  **Contribution ≪ X^ε Θ² K² Q⁴ U/(B² C₀ H²).**

In the centered variance the unmasked common t partition is exact. On this band, if either k-label is continuous, the phase derivative in its normalized k-coordinate is ≍ |t|BH² ≍ UH ≫ 1. Smooth integration by parts therefore makes each continuous-reference term negligible on all the selected arcs collectively, since the integrated t-measure is bounded. Thus this is also a bound for the corresponding centered contribution. The arcs can be counted separately within their own disjoint dyad; no arbitrary arithmetic selection of completed labels is used, and no assertion about overlaps between different denominator dyads is needed.

Relative to the target AKHρ^(-1/3), define f = ΘQ²/(BH²). The bound's ratio simplifies to

  K² ρ^(4/3) U f²/C₀.

At the smallest relevant denominator Q ≍ BH/U (so the numerator is bounded), this ratio is Θ² K²ρ^(4/3) B²/(C₀ U³). In particular natural-width arcs Θ = 1 with such bounded nonzero numerators satisfy the endpoint bound whenever U³ ≳ K²ρ^(4/3)B²/C₀; at balance this includes U ≳ B^(8/9), or q ≲ H B^(1/9). The selected larger-denominator result and the q ≲ H broadening can therefore coexist, although both remain local frequency sectors.

There is a useful limitation of this proof strategy: the total measure of the selected arcs in one denominator dyad, divided by the length of the t-band, is O(f), since its fraction count is O(Q² U/(BH)). Thus covering a fixed proportion of the band using these estimates would require nonnegligible f in some dyad (up to logarithms if combining polynomially many dyadic scales). But the endpoint-compatible budget from the preceding ratio requires f ≲ (C₀/(K²ρ^(4/3)U))^(1/2), a polynomially small quantity in the adjacent regime even for U ≍ 1. This is an obstruction to obtaining full intermediate coverage *from this absolute-per-arc estimate alone*, not a lower bound on the real signed variance, and not a no-go theorem for a stronger signed sum across rational centers. Independent mathematical cross-check passed the anisotropic sampling, all-denominator average, scale and measure calculation. The limitation concerns this proof budget, not a lower bound on covariance.
