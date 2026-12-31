# Independent PR10 Unit-Form review and Lean 4.19.0 compilation

Head reviewed: 646b7091a938ddb56d98acbcd1065e8a2a38cc56, Run-Tao/Math-Run pull request #10, 31 December 2026. Fetched exact file Antigravity-R5-Unit-Form-Discriminant-Sectors.md and AntigravityR5_UnitDiscriminant_DRAFT.lean from the exact PR head. No remote changes.

## Mathematics

PASS Theorem 2.1. Projection of the primitive row plane to (b,c) injects with image index |z|, since cx−by mod |z| is surjective. This cancels exactly the z^(-2) factor in the binary discriminant of z^-1 times the displayed quadratic. Expansion gives ΔF=ΔQ r²+2A0 kxyz r−3(kxyz)²; the identities 3ΔQ+A0²=4W and the two completions follow. Positivity uses the previously independently reviewed indefinite nondegenerate form rQ−kC1. Row norm follows from the exact SOS identity; the three expressions for x,y,z in u=x+z,v=y−z have coefficient norm p²−pq+q² strictly less than one since a,b,c>0. Thus strict 3 max(x²,y²,z²)<4W.

PASS Theorem 2.2. For fixed row,k and either squarefree kernel D0, the product ΔQΔF has determined kernel. Exact norm completion with fixed positive nonzero RHS 4W(kxyz)², bounded-height ideals/units, gives divisor-many r. The previously audited fixed-row,k,r representation count then recovers tuples. Sum row widths and D0,K; endpoint D*≤A(ABC)^(-1/6). Overlaps C3-179 and is explicitly attributed as independent verification.

PASS Theorem 2.3. Factor product ΔQΔF, difference between two factors 4√W kxyz, larger absolute factor at least 2√W k|xyz|. Divide by ΔQ to obtain r confined to two intervals of lengths O(Δ*/(√W k|xyz|)). For dyadic row widths X',Y',Z' and k scale K', L=max(X',Y',Z'), the norm bound √W≫L holds on actual rows. Thus count ≤ X^epsilon(K'X'Y'Z'+Δ*/L). C3-161 per-row resultant gives simultaneously count ≤ X^epsilon(K'X'Y'Z'+K√(BC)L^(5/2)); this uses weighted norm ≥A L and product row widths ≤L³. Balance min(U/L,V L^2.5)≤U^(5/7)V^(2/7). Summing first term over dyadic boxes gives K√ABC(R/M)^1.5. Second is Δ*^(5/7)(K√BC)^(2/7). Endpoint Δ*≤M A^(13/15)(BC)^(4/15), exponents T21 41/5 and T35 197/15 exact. Restricted small-discriminant only.

## Actual Lean compilation

Existing Lean binary, actual version 4.19.0, x86_64-unknown-linux-gnu, commit 6caaee842e94, Release. Source fed exactly from connector using lean --stdin (read-only filesystem; no PR edit). Original draft exited 1 with omega proof errors at lines 39, 48, 56, 65. Example at line 39: omega treated x*x, -x*-x, y*-x, z*-x as unrelated nonlinear atoms, because negations had not been normalized in the poly macro. Other failing targets had analogous r*-r etc. The last two declarations generated no errors.

Independent Sympy expansion verified all six statements; for the sixth hypothesis hz, the difference between sides factors exactly as
    (a z + b y − c x) [a b z + a c z − b² y + c² x],
which agrees with the supplied congrArg multiplier.

The exact minimal repair is:
    Int.add_mul, Int.mul_add, Int.sub_mul, Int.mul_sub,
  + Int.neg_mul, Int.mul_neg, Int.neg_neg,
    Int.mul_assoc, Int.mul_left_comm, Int.mul_comm, Int.one_mul, Int.mul_one
in the poly simp-only list. No theorem statement or proof structure changes. Compiled corrected source via the same Lean 4.19.0 --stdin, actual process EXIT 0, no output/warnings. All six universal algebraic declarations now kernel checked, with no sorry. Corrected source saved in [AntigravityR5_UnitDiscriminant_REVIEWED.lean](AntigravityR5_UnitDiscriminant_REVIEWED.lean) with explanatory header only. This certifies the polynomial identities, not the separate Pell norm counting, dyadic summation, analytic bounds or global C3 theorem. Those are manually reviewed mathematics.


## Harmonic-cone sectors (Theorem 1)
Independent reviewers checked sectors 1–3 (single, pair, triple small squarefree kernels), sectors 4–6 (four-root kernel hybrid, large triple/quadruple gcd), the Pell norm energy, the third-derivative van der Corput estimate and the dyadic/exponent scales. The main union estimate survives as stated. Two wording corrections are needed: (i) an individual S6 bound of T^(7−3η+ε) is valid only for small η; generally take the maximum exponent of 20/3+4δ/9−η and 7−3η, which still implies the main 7−η/2 bound; (ii) the generic discrete unsigned lower bound does not follow from the continuous volume heuristic and should be described as a prediction. Use dyadic decomposition/Minkowski when applying Robert–Sargos to [1,O(N/g)]. No global exponent improvement or full endpoint is established. This review and repaired Lean companion do not merge or change the PR. External human peer review remains pending.
