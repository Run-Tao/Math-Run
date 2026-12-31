# Small quadratic resolvent kernel of the real cubic

This is a restricted positive counting theorem for the signed near-Korselt process, not a generic estimate.

## Setting and identity

Let \(P=abc,\ Q=ab+bc+ca,\ S=a+b+c\), \(E=kP-mQ\), and \(e=E-S\). Use the hard adjacent ray
\[
 A=T^{3-\delta},\quad B\asymp C=T^3,\quad K=T^{1+4\delta/3},\quad M\asymp KA,\quad J=T^{3+\delta/2}
\]
with fixed small positive \(\delta\). All variables are positive integers in the indicated dyadic boxes. On the stationary near-Korselt range the three integers \(h_a=ka-m,h_b=kb-m,h_c=kc-m\) are positive, with scales \(KA^2/B,KB,KB\), and the corrected residual satisfies
\[
 |e|\ll E_*\ll B^2T^{1/2}\ll mB.
\]
(The final harmless constant absorbs the fixed shell truncation.) Set \(H=h_a+h_b+h_c=kS-3m>0\) and \(P_h=h_ah_bh_c\). We work with distinct \(h_i\) and the irreducible real cubic
\[
 f(Z)=Z^3+HZ^2-4P_h.
\]
The repeated-coordinate and reducible cases have separate previously audited estimates. Since the \(h_i\) are positive and not all equal, \(H^3>27P_h\), and
\[
 \operatorname{disc} f=16P_h(H^3-27P_h)>0.
\]
In particular, the corresponding cubic field is totally real.

The integral order of index \(2k\) over \(\mathbf Z[Z\bmod f]\) proved earlier has discriminant
\[
 D_{\rm ord}=\operatorname{disc}f/(4k^2).
\]
Write \(D_{\rm ord}=d f_0^2\) with \(d\) positive squarefree and \(f_0\) a positive integer. Equivalently \(d\) is the squarefree part of the *maximal field discriminant*, since the discriminants of two full orders differ by an integral square. This is the quadratic resolvent kernel; \(d=1\) is permitted (the cyclic cubic case).

Define \(L=H^3-54P_h\) and \(U=k f_0\). Then
\[
 H^6-L^2=108P_h(H^3-27P_h)=27 k^2 D_{\rm ord},
 \qquad
 \boxed{L^2+27dU^2=H^6.} \tag{1}
\]
The right hand side is nonzero. In fact the previous index identity is not essential for this counting argument: merely taking \(\operatorname{disc} f\) and using the same squarefree kernel gives the norm equation after harmless integer rescaling.

## Uniform divisor bound for the norm equation

For each fixed positive \(H,d\), equation (1) has \(O_\varepsilon(X^\varepsilon)\) integer solutions \((L,U)\) of the required polynomial heights, uniformly in the squarefree parameter \(d\). Indeed \(L+U\sqrt{-27d}\) is an algebraic integer in the imaginary quadratic field \(\mathbf Q(\sqrt{-27d})\) and has norm \(H^6\). In a quadratic field the number of integral ideals of norm \(n\) is at most \(\tau(n)\): each rational prime has at most two prime ideals above it; the numbers of solutions to the corresponding local norm equation are at most \(v_p(n)+1\), including inert and ramified primes. Each principal ideal has at most six generators of a specified positive norm because the unit group of any imaginary quadratic field has at most six elements. Thus there are at most \(6\tau(H^6)\) such algebraic integers. This uses the maximal ring of integers only, so no order class number, regulator, or nonuniform representation constant is involved.

## Recovery and weighted estimate

For fixed \(H,d,L,U\), equation (1) gives \(P_h=(H^3-L)/54\). The positive ordered triple \((h_a,h_b,h_c)\) has divisor-many possibilities. Also \(U>0\), so \(k\mid U\) has divisor-many possibilities. For fixed \(k,h_a,h_b,h_c\), recover at most \(O(1)\) values of \(m\) in the near shell. Indeed
\[
 k^2e=P_h-(m^2+k)H-2m^3-3mk.
\]
The corrected residual is strictly decreasing as a function of real \(m\), with derivative in absolute value
\[
 \frac{2mH+6m^2+3k}{k^2}\gg \frac{mB}{k}.
\]
The congruence \(ka=h_a+m\) fixes \(m\bmod k\); consecutive admissible values change \(e\) by \(\gg mB\) on the hard box. Since \(E_*\ll mB\), there are \(O(1)\) such values. Finally \(a=(h_a+m)/k\) and similarly \(b,c\) are uniquely recovered.

Since \(H\ll KB\), summing over \(H,d\) and weighting by \(1/k\asymp1/K\) proves, for every \(D_0\ge1\),
\[
 \boxed{
 M_{d\le D_0}(E_*)=
 \sum_{k\sim K}\frac1k
 \#\{a,b,c,m:\ |e|\le E_*,\ \operatorname{sf}(D_{\rm field})\le D_0\}
 \ll_\varepsilon X^\varepsilon B D_0 .
 } \tag{2}
\]
This is uniform in every sufficiently truncated stationary shell; no coprimality assumption and no restriction on the conductor or maximal-field discriminant is required. The squarefree kernel may be small even when the field discriminant is not; in particular cyclic fields are included.

For the signed mixed B-process of C3-187, the dyadic contributions have prefactor \(J_0K/J\) and the endpoint square weight \(b_0^2\), with rapid decay in the shell parameter \(W\). Estimate (2) is independent of \(E_*\), hence ordinary and endpoint pieces sum to
\[
 \ll X^\varepsilon K B D_0.
\]
The omitted polynomial-height tails are negligible by the existing arbitrary fixed-power stationary decay. At the adjacent ray this is
\[
 \ll X^\varepsilon T^{4+4\delta/3}D_0,
\]
so a strict local saving follows for \(D_0\le T^{3-4\delta/3-\eta}\), fixed \(\eta>0\).

## Scope and a scale check

Do not confuse the squarefree kernel with the discriminant of the specific exhibited nonmaximal order. A small discriminant cutoff on that order is vacuous at the desired scales. Indeed the \(h_i\) differ by nonzero multiples of \(k\); let \(G\) be any positive common divisor of these differences, including \(G=k\). The elementary identity/inequality
\[
 H^3-27P_h\ge \frac H2\sum_{\rm cyc}(h_i-h_j)^2
\]
follows by homogeneity and the nonnegative Schur cubic, or directly by expansion. Hence for distinct coordinates this gap is \(\gg HG^2\). Even the generalized exhibited order of index \(2G\) has discriminant
\[
 \frac{\operatorname{disc} f}{4G^2}
 =\frac{4P_h(H^3-27P_h)}{G^2}
 \gg H P_h\asymp k^4 A^2B^2\gg T^{16-O(\delta)}.
\]
A small-order cutoff of size about \(T^6\) therefore contains no distinct hard tuples. Formula (2) is instead based on the squarefree *field* kernel and is not subject to this deterministic order-discriminant lower bound.

The generic large-kernel irreducible sector remains open. This estimate alone does not establish a new global exponent or the endpoint.


Independent audit: FULL PASS of the quadratic resolvent norm identity, uniform imaginary-quadratic divisor bound, tuple recovery, endpoint summation and the exhibited-order discriminant scale obstruction (with h_a≈KA²/B on the anisotropic ray). External human peer review pending. Generic large resolvent kernels remain open.
