# Critical Farey negative tail — finite Lean algebra certificate

The official Lean 4.19.0 toolchain was restored in a temporary cloud directory and the pinned mathlib revision c44e0c8ee63ca166450922a373c7409c5d26b00b used. The exact seven theorem declarations in CriticalTailAlgebra.lean were actually checked: final command \`lake env lean CriticalTailAlgebra.lean\` exited 0; all printed axioms are standard \`propext, Classical.choice, Quot.sound\`, no \`sorryAx\`. CHECKED.txt includes the SHA-256 of the exact source.

What is checked:
1. fresnel_gap — original numerical scalar gap for 0≤m≤11/10 and abstract p>3.14.
2. fresnel_gap_all_mass — improved gap (1−m/(2p))/2 < 1−m/p for 0≤m≤2 and abstract p>3. This uses the positive real-part Fresnel lower bound as a separate analytic input; it does not prove that complex Gaussian integral.
3. exists_neg_of_weighted_sum_neg — negative finite weighted mean with nonnegative weights forces an actual negative term.
4. negative_residue_coefficient — finite residue-class Fourier identity with a strictly positive gap gives a coefficient <0 with index 2 mod 4.
5. normalized_finite_bound — normalized weighted finite sum is bounded by the isolated coefficient plus a small-ratio error, using absolute values.
6. isolated_negative_margin — with a certified absolute tail margin, the finite expression plus tail is negative.
7. negative_ratio — finite real algebra amplifying a negative normalized quantity against a positive bounded reference denominator.

What is NOT formally checked: the analytic Fourier-series convergence/limiting ratios, Fresnel integral, Riemann zeta explicit formula, complex Gamma curvature bounds, PNT/Siegel–Walfisz/GRH, or infinite Goldbach problems. Those are separate mathematical arguments audited in research reports 16–20C. This certificate is intentionally scoped to finite real algebra, not a Lean proof of the full theorem.

To reproduce: in this directory with Lean v4.19.0 and network access, \`lake update\` fetches the pinned mathlib package. The cache may be restricted to the imports listed in CriticalTailAlgebra.lean. Then run \`lake env lean CriticalTailAlgebra.lean\`. Compare CHECKED.txt for expected axiom output and exact source hash.

