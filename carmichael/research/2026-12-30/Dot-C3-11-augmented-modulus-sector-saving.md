# Dot-C3-11 — A rigorous second-modulus improvement on the medium-divisor sector

2026-12-30, after 9/26. Joint independent arithmetic subagent result and root proof review. This proves a genuine power saving on a subset of *actual* full-Korselt tuples at the 9/26 transition, rather than an unconditional global 10/29.

## Theorem (sector bound)

For a dyadic full-Korselt box, put H=AM/B and suppose 1≤D≤min(B,C,H) (fixed constants in ranges cause no exponent changes). Count the actual solutions for which s=b+c has a divisor g∈[D,2D] with (a,g)=1. Then
\[
\boxed{N_{\rm med}\ll_\varepsilon X^\varepsilon \left(\frac{CM}{D}+D A^{3/2}\sqrt{BC}+BC\right).}
\]
At the balanced 9/26 transition set \(T=X^{1/26}\), so (A,B,C,M)=(T³,T⁴,T⁴,T⁵). Taking e.g. D=T^{1/4} proves \(N_{\rm med}\ll X^{(9-1/4)/26+\varepsilon}\), stronger than 10/29 on that sector. In fact any D=T^θ with 1/29≤θ≤1/2−1/29 suffices on the exact balanced scale, with strict margins preferred for neighborhoods. Rough/prime s need not supply such a divisor and are not covered.

## 1. A necessary separated mod-a² filter for every a

For odd a use halves as modular inverses, \(F_a(b)=(b+a/2)^{-1}\), \(G_a(h)=h+(a/2)h^2\) modulo a². For even a use integer a/2, \(F_a(b)=b^{-1}-(a/2)b^{-2}\), \(G_a(h)=h+(a/2)h^2\) modulo a².
The full congruence \(h(q+as)\equiv s+a\bmod a^2\), with q=bc, s=b+c, gives \(h=x+y-a xy\) with x=(b+a)^{-1}, y=(c+a)^{-1}. The identity \(L(x+y-a xy)=L(x)+L(y)\bmod a^2\) for \(L(z)=z+(a/2)z^2\) holds also when a even (expand; coefficients of the remaining terms divisible by a²), and L(x)=F_a(b), L(y)=F_a(c). Hence
\[
F_a(b)+F_a(c)=G_a(h)\pmod{a^2}
\tag{1}
\]
is necessary. We do not require equivalence for even a. Modulo a, F_a is an injective inverse function on unit residues (for even a, it is \(b^{-1}-a/2\) because an odd inverse has square ≡1 mod 2). For integer lifts,
\[
F_a(b+ a u)=F_a(b)-a b^{-2}u,\qquad G_a(h+a u)=G_a(h)+a u\pmod{a^2}.
\]
For a=1, use trivial counts in the argument below; nontrivial Fourier discussion assumes a≥2.

## 2. Fourier count on three progressions of step coprime to a

Fix a,g with (a,g)=1 and one prescribed triple of residue classes for b,c,h modulo g. The lengths of their index intervals are \(L_b\ll B/g,\ L_c\ll C/g,\ L_h\ll H/g\) for g∼D in the stated range; harmless constants are absorbed. Consider (1) by additive orthogonality modulo a² with Fourier sums S_b(k),S_c(k),S_h(k) of F_a(b),F_a(c),G_a(h). Unit restrictions apply to b,c, not to h.

For \(k=k_0+\ell a\), \(1\le k_0<a\), sum squared b-sum over ℓ. Mod-a injectivity kills all pairs except those with equal b residue. In b's progression b=b_0+g j, grouping j modulo a, the inner sums over its p-adic lifts (j=r+a u) are geometric with frequency \(k_0g b^{-2}/a\). Write \(t_0=(k_0,a),\ w_0=a/t_0\). Each nonzero unit frequency mod w_0 comes from at most \(t_0 X^{o(1)}\) unit b residues, by the elementary quadratic-root bound mod w_0. If L_b<a, residues are distinct up to constant endpoint multiplicity and orthogonality gives O(aL_b). Otherwise the squared geometric sums over nonzero frequencies mod w_0 total \(O(w_0(1+L_b/a))\), since complete periods cancel and the sum of min(length,1/||ξ||)^2 is O(w_0 length). Multiplying by t_0 and the root bound yields uniformly
\[
\sum_{\ell\bmod a}|S_b(k_0+\ell a)|^2\ll_\varepsilon X^\varepsilon a L_b.
\tag{2}
\]
Same for c, so Cauchy gives product \(\ell\)-sum at most \(X^\varepsilon a\sqrt{L_b L_c}\).

For h in h_0+g j, group consecutive j into full a-blocks and at most two partial blocks. In a single block the phase is quadratic mod a (odd a) or mod 2a with period a (even a), times an arbitrary real linear twist. Completing the quadratic sum and using the O(log a) sum of linear/geometric Fourier weights bounds the block by \(O(X^\varepsilon\sqrt{a t_0})\); for the elementary Gauss bound, squaring a complete sum and changing variables gives the bound \(\sqrt{n\gcd(2k_0g^2,n)}\) at modulus \(n=a\) or \(2a\), which is \(O(\sqrt{a t_0})\). For even a, any extra parity factor from \(\ell a\) is itself linear, and a-periodicity is ensured since a even. The full-block multipliers are \(e_a(k_0g)\). Thus
\[
\sup_\ell|S_h(k_0+\ell a)|\ll X^\varepsilon
\sqrt{a t_0}\,[1+\min(L_h/a+1,\|k_0g/a\|^{-1})].
\]
Summing over k_0 with fixed t_0 uses permutation of units mod w_0 (g unit), and harmonic sum O(w_0 log a); over t_0|a this gives \(O_\varepsilon(X^\varepsilon a^{3/2})\). Therefore by (2) after the a^{-2} Fourier normalization, nonmultiples of a contribute at most \(X^\varepsilon\sqrt{aL_bL_c}\).

For k=ℓa, G_a(h) mod a is h if a odd and \((1+a/2)h\) if a even. The multiplier has gcd with a ≤2. There are at most two principal frequencies: their total contribution ≤\(2L_bL_cL_h/a^2\). For the rest the geometric h sum over progression of unit step has aggregate bound O(a log a), giving \(X^\varepsilon L_bL_c/a\). Thus the number in one progression triple is
\[
\ll_\varepsilon X^\varepsilon
\left[L_b L_c L_h/a^2+\sqrt{a L_b L_c}+L_b L_c/a\right].
\tag{3}
\]
The same formula for g=1 shows the raw affine-cell upper bound \(N_{\rm aff}\ll X^\varepsilon(CM+A^{3/2}\sqrt{BC}+BC)\). The main scale CM remains exactly critical at 9/26, in agreement with the rigorous affine-only lower bound in C3-10. 

## 3. Apply real s-divisibility

Since g|s and gcd(b,s)=1, b≡r, c≡−r modulo g for one of at most g unit residues r. The full equation supplies \(s\mid hb^2+a\), so necessarily \(h\equiv-a r^{-2}\pmod g\). There are at most g progression triples for each a,g. Multiply (3) by g:
\[
\ll X^\varepsilon\left[\frac{HBC}{a^2g^2}+\sqrt{aBC}+\frac{BC}{ag}\right].
\]
Summing over a∼A yields \(CM/g²+A^{3/2}\sqrt{BC}+BC/g\). Summing g∈[D,2D] gives the claimed sector theorem (overcounting numbers with more than one admissible divisor is safe). The proof holds for composite as well as prime a and arbitrary even a as an upper bound, and does not claim distribution for the full s modulus.

## 4. Remaining issue and next route

The result removes all actual tuples with s admitting a coprime intermediate-size divisor within the indicated window. It does not bound tuples with s prime, or with all divisors outside that window. Counting rough s by density alone generally yields only logarithms, not the required T^{1/29} saving at the e₂ box. The remaining task is to impose the actual s congruence in this rough/prime sector with a genuinely correlated modulus argument, or improve an independent full-integer bound. No new global exponent or iteration is claimed here.
