# C3-132: Full projected Mahler height and degree-five improvements give \(1/3+1/141\)

**Unconditional upper-bound proof candidate, 31 December 2026; internally cross-audited.**
\[
 \boxed{C_3(X)\ll_\varepsilon X^{16/47+\varepsilon}
       =X^{1/3+1/141+\varepsilon}.}
\]
This is the direct no-affine-lattice transfer of C3-131 with two strengthened persistent-curve inputs. It relies only on the earlier internally reviewed divisor, determinant-moment and switched-modulus square-sieve estimates plus the new recentered graph count. No conjectural signed energy input is used. External human peer review of the analytic chain is pending.

## 1. Two improved curve bounds

Use logarithmic notation and the same recentered rational graph as C3-121/124/130/131. Its physical weights are \(u,K=\mu-\alpha,W=K+\max(0,u+2\alpha-2\gamma)\); the denominator at the occupied center is \(Q_c\asymp X^{\beta+\gamma}\).

### Full polynomial height in the smooth quartic projection

Retain the proof of C3-130. In its smooth branch with nonzero \(p_{22}\) and leading evaluation \(P_2(x_*)\ne0\), the primitive projected quintic has \(w^2\)-coefficient \(P_2(x)Q(x)/g\), where the positive normalization content \(g\mid\operatorname{cont}(P_2)\) and \(g\le|p_{22}|\). We improve the height lower bound by using the **entire** coefficient polynomial rather than its highest monomial.

By multiplicativity of univariate Mahler measure,
\[
 \mathcal M\big(P_2(X^u x)Q(X^u x)/g\big)
 \ge (|p_{22}|X^{2u})\,|Q_c|/g
 \gg X^{2u+\beta+\gamma}.
\]
Here \(P_2\) has degree two and \(Q\) is linear, so the two lower bounds use their leading and constant coefficients respectively. Jensen's formula in \(w\), or the bounded-degree scaled coefficient–Mahler comparison, then gives full primitive scaled height exponent
\[
 H_{\rm proj}\ge2u+2W+\beta+\gamma-o(1).
\]
This improves the previous leading-only \(3u+2W+\beta\) by \(\gamma-u>0\). C3-130's filtration \(3i+4j\) with leading monomial \(x^3w^2\), normal exponent sums, relation rank and one-variable smooth-prime determinant have Archimedean coefficient \((17u/72+17W/96-H_{\rm proj}/24)D^2\), and valuation coefficient \(289D^2/288\). Hence the new smooth exponent is at most
\[
 \max(0,(44u+27W-12\beta-12\gamma)/289).
\]
Other quartic cases retain the same C3-130 bounds. This height estimate cancels the content by the full coefficient product; it does not assume high coefficients occur in a generic family.

### Degree five, \(y\)-degree three

For a degree-five absolutely irreducible persistent factor passing through the rational opposite basepoint, write \(P_3(x)=p_2x^2+p_1x+p_0\) for its leading \(y^3\) coefficient. The rational-root theorem and \(\gcd(a+b,a^2b^2)=1\) give \(\alpha_N\mid A_0^2P_3(x_*)\), where \(\alpha_N=a^2b^2,\ A_0=a+b,\ x_*=-Q_c/A_0\).

If \(p_2\ne0\), exactly the reasoning of C3-125 applies to \(P_3\), now using the \(3K\) scale. The integer \(Z=A_0^2P_3(x_*)/\alpha_N\) equals \(p_2\bmod A_0\). Assuming scaled height \(\ll X^{2u+3K+\delta}\) yields \(|p_i|\ll X^{(2-i)u+\delta}\) and \(|Z|\ll X^{\delta+2(\gamma-\alpha)}\). If \(\delta<\beta+2\alpha-2\gamma\) by fixed positive margin, \(Z=p_2\). Then
\[
 p_2(Q_c^2-\alpha_N)=p_1A_0Q_c-p_0A_0^2
\]
contradicts \(\delta<\gamma-u\), since the left side has size at least a constant times \(X^{2(\beta+\gamma)}\), using actual \(Q_c\) and \(\gamma>\alpha\), while the right is \(o\) of this size. Thus
\[
 H_G\ge 2u+3K+\min(\beta+2\alpha-2\gamma,\gamma-u)-o(1).
\]
For \(p_2=0\), the actual leading coefficient degree is at most one. If its value at \(x_*\) vanishes, its primitive \(Q\) factor gives height at least \(\beta+\gamma+3K\); otherwise the rational-root divisibility \(\alpha_N\mid A_0P_3(x_*)\) gives \(H_G\ge2\alpha+\beta-\gamma+u+3K\). The ordinary degree-five determinant therefore gives the maximum of zero and
\[
 (3u+2K-\beta-2\alpha+2\gamma)/25,\quad
 (4u+2K-\gamma)/25,\quad
 (5u+2K-\beta-\gamma)/25,\quad
 (4u+2K-2\alpha-\beta+\gamma)/25.
\]
For degree five with \(j\le2\), the weighted maximum \(M_w\) is at least \(\min(5u,3u+2K)\); hence the exponent is at most \(\max(K/5,uK/(3u+2K))\). The convex upper tangent at \(u/K=5/4\) is
\[
 uK/(3u+2K)\le (32u+75K)/529.
\]
These replace the earlier coarse degree-five tangent. Higher \(y\)-degree \(j\ge4\) height bounds and degree \(d\ge6\) Pila/weighted bounds remain as in C3-128/131.

## 2. Direct no-lattice global certificate

At \(z=16/47\), use C3-124/131's four compact \(U,V\) raw/optimized regions, with the same old analytic probe checks. The exact base margins \((\min\alpha,\max(\beta-\mu),\max(F-E-3\alpha))\) are
\[
 (9/94,-1/47,-25/94),\qquad (5/47,-1/47,-25/94).
\]
The full-modulus fixed-\(Q\) uniqueness signs remain strict at all vertices; \(\gamma-\alpha>0,K>0\).

Choose \(\theta=4/5,\lambda=357793/500000\); use exactly the same \(W=\max\) shear, Mahler graph height and primitive determinant as C3-131. As in that proof, the total box exponent is \(S=\alpha+\beta+\gamma-u+r+\max(r,p)\), with \(p\) the maximum of the previous persistent terms after the two replacements above. Both new estimates are affine maxima (the smooth bound uses positive \(W\) coefficient). Hence the same convex interpolation over exact parameter–width vertex witnesses applies uniformly. No old lattice argument or resonance deletion is needed.

Run the [standalone exact rational certificate](C3NoLattice141Certificate.py), standard-library Python Fraction. It enumerates the four region vertices \(5,9,5,9\), checks all margins and selects rational widths on the \(10^{-6}\) grid. Its exact maxima are
\[
 2099823155575009/6168750000000000\quad\text{(raw U,V)},\\
 1559896641775963/4582500000000000\quad\text{(optimized U,V)}.
\]
The strict global margin to \(z=16/47\) is
\[
 103358224037/4582500000000000\approx2.2554986\cdot10^{-5}>10^{-5}.
\]
The worst optimized vertex is \((68/611,92/611,103/611,116/611)\), width \(13957/100000\). Exact Python assertions passed at publication; determinant/refinement/curve slacks of \(10^{-6}\) each fit in the strict gap.

Summing all dyadic boxes yields the displayed new candidate. The improvement comes from actual coefficient arithmetic and an exact global convex transfer, not a fitted exponent sequence. The \(1/3\) endpoint is not proved, and the finite certificate does not formalize the full analytic chain.

The selected-vertex rational inequalities were also independently compiled in [C3Mahler141Certificate.lean](C3Mahler141Certificate.lean) (29 theorem declarations, Lean 4.19.0, exit 0, [build log](C3-Mahler141-Lean-build.txt)). The Lean scope is finite arithmetic, not enumeration completeness or the full analytic proof.
