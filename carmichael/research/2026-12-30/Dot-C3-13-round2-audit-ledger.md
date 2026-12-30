# Dot-C3-13 — Round 2 audit ledger and noncircular continuation

2026-12-30. Independent internal audits of Antigravity's 8/23 and Dot's 9/26 proofs, with exact status labels. The private repo is not a published paper; priority detection is incomplete.

### Corrections to Round 1 (do not edit its source retrospectively)

1. Track A §1.1 identifies the relaxed mod-bc set with the full count before applying HB1 and HB2. That identification is false, even when am+1,bm+1,cm+1 are prime. Example (a,b,c,m)=(5,18,29,2), p,q,r=11,37,59: F=(ab+ac+bc)m+a+b+c=1566=3·522, so bc|F but abc∤F. Use N_true≤N_rel; HB1/HB2 for N_true and factorial moment/Hölder for N_rel, then take the minimum for N_true. This repairs the 8/23 proof without changing any exponent. Pairwise gcd of normalized a,b,c follows because a common divisor of any two prime-minus-one divides n−1 by Korselt and thus also the third prime-minus-one; the three pairwise gcds equal their common gcd.
2. The previously reported bound-improvement sensitivities select the wrong active branch. If BM uniformly saves X^{-δ}, available geometric mean branch exponents are \(\max\{1/3-\delta/3,\,8/23-18\delta/23,\,9/26-17\delta/26\}\) (with other easy branches). The hard branches switch only at δ=1/77. Example δ=.005 yields 791/2300=.343913 rather than .342885; δ=.01 gives .34 rather than .339615. If HB2 improves by .01 uniformly, hard 5b gives 399/1150=.346957, not .345. A saving only at a single extremal point is not a global uniform estimate.
3. In the proposed Poisson analysis the raw 1/[d⁴g³(ijk)²] per-pattern weight does not allow tails to be summed as though all omitted patterns individually had large denominator: even i>A^{η/2} sums i^{-2} to O(A^{-η/2}), not A^{-η}. With U=d²gijk and sparse q modulus L=a1a2a3/U, patterns U≥8R (R=A³/Q) satisfy L≤Q and the +1 term is absorbed. For U>D, the +1 variable-a2 term sums \(\ll X^\varepsilon A^2T^2/D\) because #patterns of fixed U is at most divisor-power, and the fixed-a2 cross term is already \(\ll X^\varepsilon AT^2\). Compatibility cannot be deleted inside a signed sum by a positivity argument. These affect proposed H2 proof requirements, not the established 8/23 bound. The new 9/26 is obtained by direct full-count lattice proof, not by that unproved H2.

### Rigorous extra pruning for the alternative sparse-moment route

Let a_i,t_ij be as in C3-03, t_ij≠0. Set e=t12+t23−t13. Exact syzygy implies
\[
(a_3-a_1)t_{12}=(a_2-a_1)t_{13}-a_1 e.
\]
If the left factor is nonzero (distinct a), fix a1,a2,t13,e. The RHS is nonzero at any actual triple; divisor factorization fixes (a3,t12) up to X^ε possibilities. On L>Q the compatible class of q gives O(1) lifts and q has X^ε factorizations. Therefore S3(|e|≤E,L>Q) \(\ll X^\varepsilon A^2 T(1+E)\), for all gcd patterns; at T≈A, E≤T/R is already at target QT²/A. This removes all near-affine determinant resonances, not just zero m differences. Alternative proof: fixing q, b,c and first pair, affine area index e fixes third a3 as divisor of q(e−t12)−(a2−a1)≠0 because 0<|a2−a1|<A<q. Pair count \(\ll X^\varepsilon A^2M\) follows by q dividing the exact nonzero determinant numerator for a fixed pair a1,a2,m difference. Thus with J permitted e values (possibly depending on q and pair) there are \(\ll X^\varepsilon J A^2M\) triples.

More generally let 0<||v||∞≤V, e_v=v1t23−v2t13+v3t12. After permuting to ensure v1≠0,
\[
(v_1a_3-v_3a_1)t_{12}=(v_1a_2-v_2a_1)t_{13}-a_1e_v.
\]
On L>Q, U<8R. If 8RV<A, then \(v_1a_3-v_3a_1\ne0\), else gcd(a1,a3)≥A/V but U≥gcd(a1,a3). Summing the divisor count over v proves \(\ll X^\varepsilon V^3 A^2 T(1+E)\) for |e_v|≤E. It is harmless at target moment scale whenever \(V^3(1+E)\le T/R\). This is not a proof of cancellation on the generic remainder.

For full Korselt tuples, there is an additional modulus \(m_i q+s\equiv0\bmod a_i\). Consequently gcd(a_i,a_j) divides m_i−m_j and the q congruence strengthens to \(t_{ij}q\equiv a_i-a_j\bmod a_i a_j\gcd(a_i,a_j)\). The exact common period is
\[
L^\#=\operatorname{lcm}_{i<j}\frac{a_i a_j\gcd(a_i,a_j)}{\gcd(a_i a_j\gcd(a_i,a_j),a_i-a_j)} .
\]
It is a multiple of the old L and equal for primitive pairwise-coprime triples. In 10,310 exact finite compatible full-congruence examples, no failure; L^#>L in 6,195. This alone does not control primitive hard triples.

A clean independent HB1/HB2 sector certificate for 9/26: weights (101,11,18)/130 on (BM,M²A/B,A²M^{2/3}) give \((ABCM³)^{9/26}(B/C)^{45/130} A^{2/130}\). With \(Y=B²/(AM)\), \(V=X/(ABCM³)\ge1\), combining min(HB1,HB2) yields factor \([A²/((VC/B)^{45}\max(Y^{101},Y^{-11}))]^{1/130}\). Boxes where denominator≥A² already satisfy 9/26. This was independently found before the global lattice proof.

### Validated formalization & status as of this commit

- [C3Round2.lean](C3Round2.lean), Lean 4.19.0 official release: full arbitrary positive triple exact-period theorem and 8/23 coefficient identities independently compiled (exit 0; file SHA256 1d714cf066e1749f3be563da809595abe4d621985a73ffccc957451543c82623).
- [C3Round2Lattice.lean](C3Round2Lattice.lean), Lean 4.19.0 compiled by root: the universal integer scaled concentration, width and minor margin inequalities, exception comparisons, 9/26 lattice geometric mean and recurrence algebra (SHA256 e7ac080013d812d373e34c7ca4f82a8c93507127759d64afe722ee4f2cd94264). These are finite-dimensional algebraic statements and do not formalize the whole lattice/analytic argument.
- C3-08 completed its independent blind re-audit; no gap found. Reviewer enumerated all five vertices of the concentrated closed polytope and found stronger actual minimum minor margin 3/104 (not needed). Wording: control Q and fifth-bound mixed branches after taking min with HB1/HB2, not separately. Choose actual line point as origin to bound the resultant's size. C3-08 already uses the weaker sufficient exact margin and both corrections.
- C3-10 proves affine-only relaxed saturation, C3-11 proves genuine medium-divisor actual-sector saving, C3-12 gives a formal associative addition law generating higher congruences. 10/29 and all-order arithmetic iteration are OPEN. Do not claim infinity of 3-Carmichaels, publication priority, or the full log³ conjecture.
