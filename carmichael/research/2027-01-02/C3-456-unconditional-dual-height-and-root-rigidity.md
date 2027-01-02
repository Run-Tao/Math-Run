# Unconditional dual degree-linear height and uniqueness of cheap projective roots

2 Jan 2027. Strengthens the independently audited C3-446 allocation lemma. New inequalities are deterministic; no global exponent or endpoint claim. They are useful for weighted auxiliary kernel lower heights.

Use the exact notation and per-factor allocation in C3-446. Recall M^ρ shifted content of a coefficient polynomial of degree s, δ=s−ρ, exact Mahler surplus e, and some cheap irreducible factor with g/m+f≤d η, η=(e+δ log_X M)/s. If η<(log_X M−variable-scale)/2 by fixed margin, the factor is rational linear, with f=U and g/m+U≤η. Every conclusion below is uniform in all degrees and allocation contents (which are not enumerated).

## 1. D-side cheap root cannot exist below α+β−γ

Take selected complementary coefficient A_h(x)=[k^{j−h}]G, nonzero degree s≥1, projective taper ρ=r−h≥1:
 A_h(x*+DT)/D^ρ ∈ Z_(p)[T] at all p|D.
Exact logarithmic scales D_X=log_X D, V_X=log_X v=D_X/2, C_X=log_X(c0+X^u)=γ+O(1/log X), with positive center c0~X^γ, u<γ. Define the actual coefficient Mahler surplus by
 log_X Mahler(A_h(X^u x))≤s u+e.
If e+δ D_X≤sη for
 η< (D_X−u−log_X 2)/2 ,
the cheap factor of C3-446 is r1 x+s1, primitive, r1>0, multiplicity m≥1, with U=log_X max(r1,|s1|X^{−u})≥0, allocated scalar c_i and g=log_X c_i, g/m+U≤η.

Write t1=s1−r1 c0, absolute linear form r1 c+t1. As in C3-446,
 D^m | c_i (L t1−v r1)^m.
If t1=0, primitivity forces r1=1, so v^m|c_i and η≥g/m≥V_X. If t1≠0, put G0=gcd(v,|t1|), M0=v/G0. At each p|v where b=v_p(v)>w=v_p(t1), the valuation of L t1−v r1 is exactly w (L unit). Hence M0^{2m}|c_i. The crucial observation is the upper bound on absolute intercept:
 |t1|≤X^U(X^u+c0)=X^{U+C_X}.
Thus
 X^{V_X−(η−U)/2} ≤ G0 ≤ |t1| ≤ X^{C_X+U}.
It follows V_X−C_X≤(η+U)/2≤η. The same necessary inequality holds in the excluded-zero case since C_X≥0.

Consequently the cheap factor cannot exist if
 η < η_D^0 := min{(D_X−u−log_X2)/2, V_X−C_X}.
Unlike the former dual rare-pair threshold, there is NO exceptional pair set and NO target z requirement. If η_D^0 is positive, this proves the unconditional lower bound
 log_X Mahler(A_h(X^u x)) ≥ s u+s η_D^0−(s−ρ)D_X.
To interpret exact inequalities at equality, every smaller η gives a contradiction for the claimed upper bound; hence the displayed non-strict lower bound. For s=0 the direct content D^ρ suffices. Use exact β_L,D_X,V_X,C_X rather than silently absorbing a degree-dependent error. In dyadic exponent language one can take any fixed margin
 η_D < min{(D0−u)/2, α+β−γ}.
At the symmetric endpoint box this is η_D<1/7 (u≤γ), double the former target-negligible rare-pair increment 1/14. The gain remains linear in s and covers selected partial defects δ/s<η_D/D_X; it is still vacuous for the critical A degree 2r at taper r (δ=r, large debt). For leading k coefficient A_j in a whole G the multivariate Mahler lower applies exactly; for lower taper h keep the explicit binomial coefficient loss as in C3-446.

## 2. Two cheap L-linear roots on the same pair must coincide

Fix a,b. Suppose two selected L-side coefficient polynomials (possibly from different curves/centers) give allocated cheap primitive linear factors r_i k+s_i, r_i>0, with bounds g_i/m_i+U_i≤η_i (i=1,2), U_i=log_X max(r_i,|s_i|X^(−K)). Assume η_i<2α with margin to exclude A_i=0, although the argument also works if A_i=0 by defining gcd(L,0)=L. Define
 A_i=r_i−a²s_i,   G_i=gcd(L,|A_i|),   M_i=L/G_i.
The allocated content gives M_i≤X^{η_i−U_i}. Thus gcd(G_1,G_2)≥L/(M_1 M_2)≥X^{β_L−η_1−η_2+U_1+U_2}. It divides both A_i hence divides the integer determinant r_1s_2−r_2s_1, whose magnitude is at most 2 X^{K+U_1+U_2}. If
 β_L−K−(η_1+η_2)>log_X2,
the determinant is zero and primitivity with positive lead forces the SAME rational linear factor. This is a rigidity statement on every fixed pair, independent of degree and curve family. In particular any common strict threshold η_*<(β_L−K)/2 makes all its cheap L factors coincide, even if many coefficient polynomials are involved. This does not itself bound the number of curves or points.

## 3. Dual uniqueness using the FULL D residues

For D-side cheap absolute linear forms r_i c+t_i (primitive, r_i>0), with U_i measured in their centered x coordinates and potentially different centers but a common width bound u≤γ, |t_i|≪X^{U_i+γ}. Let A_i=Lt_i−v r_i and G_i=gcd(D,|A_i|), M_i=D/G_i. Allocated content gives M_i≤X^{η_i−U_i}; if A_i=0 take gcd(D,0)=D. The common divisor of G_i has exponent at least D_X−η_1−η_2+U_1+U_2 and divides
 r_1 A_2−r_2 A_1=L(r_1 t_2−r_2 t_1).
Since gcd(L,D)=1, it divides the integer determinant without L. Its magnitude ≪X^{γ+U_1+U_2}. With strict margin D0−γ−η_1−η_2>0, this forces the same primitive linear form in absolute c, across all centers. Thus one may use any fixed threshold η_*<min{(D0−u)/2,(D0−γ)/2} to identify a unique cheap D root on a pair (if one exists), independent of m,s. The first inequality ensures that nonlinear factors are expensive by the C3-446 discriminant proof. Near balance the allowance (D0−γ)/2≈3/14 leaves a genuine range above the unconditional lower η_D^0≈1/7.

## 4. Concentration into one root, and scope for intersection tracing

For a selected coefficient C of degree s with taper ρ and surplus e, write local scalar allocations as in C3-446. The sum of per-factor costs is ≤e+(s−ρ)log_X M. On a pair fix a strict common cheapness threshold η_* allowed by the preceding uniqueness and nonlinear exclusions. Every factor except possibly the single cheap rational linear root has cost per degree at least η_*. Therefore its multiplicity, if it is forced, is at least
 s − [e+(s−ρ)log_X M]/η_*.
If the right side is positive, the factor exists and is the unique cheap root; if nonpositive no conclusion. This applies across the projective coefficient taper; one could combine multiple such lower multiplicities to prove a shared projective infinity singularity of auxiliary relations. The current bound alone typically gives only constant-fraction multiplicity because moving down the taper pays the defect cost; it does not produce a power saving in the nonpersistent Bezout count.

A useful weighted-kernel corollary for the narrow profile d=0 (or d=o(n)): let G∈S from the weighted auxiliary kernel theorem, multiplicity≥n, deg_k≤n, deg_x≤n+d. Remove Q^s and let residual F, if s<n, have r0=n−s, deg_x i≤r0+d and deg_k j≥r0 (specialization at x* nonzero). Apply the unconditional dual leading coefficient bound, with its degree t≤i and taper r0:
 H_M(F) ≥ j K+r0 D_X+i(u+η_D−D_X)
          ≥ r0(K+u+η_D)−d(D_X−u−η_D),
assuming u+η_D<D_X. Each Q factor costs exact B_M. If K+u+η_D≥B_M, this gives H_M(G)≥n B_M−O(d). For s≥n direct Q-factor height is ≥n B_M. At the balanced width u=2/21 and η_D tending to 1/7, K+u+η_D=2/7=B_M at exponent level. This improves the rank-height diagnostic, but d=0 has an unfavorable old surface degree threshold and no theorem yet turns this lower bound into a new nonpersistent count.

These are new uniform structural constraints, not a numerical transfer. Independent mathematical audit completed: FULL PASS §§1–4 within the stated scope.


No external human review or proof of the global endpoint; the inequality is unconditional in the specified dual coefficient regime, but it can be vacuous for large defects.
