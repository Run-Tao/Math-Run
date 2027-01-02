# Exact fixed-(h,k) rational t chart and actual weighted h completion

January 2. This uses the prime total-sum \(p=S\) positive square-modulus relaxation, preserving its actual separable a,b,h,k interval weights. A new short weighted one-variable completion bounds its signed high term by \(K p^{3/2}\log^3p\), which is not close to the target. No endpoint or global claim.

## 1. Exact rational parameter over p squared

Let \(p>3\) prime, physical variables \(0<a,b,h,k<p\), \(R=a^2+ab+b^2\) a unit, and define \(\eta=a^{-3}R+p a^{-4}b^2,\ \kappa=k-p a^{-3}\pmod{p^2}\). Inverses in these residues are modulo \(p^2\), and inside terms multiplied by p modulo p suffices. The exact positive relaxation from the earlier multiplicative chart is \(h\eta=\kappa\pmod{p^2}\).

Put \(t=(2b+a)/a\pmod{p^2}\), \(Q=t^2+3\), so \(Q=4R/a^2\) is a unit and \(b=a(t-1)/2\pmod{p^2}\). Substitution and multiplication by \(4a^3\) gives exactly
\[
h a^2Q-4k a^3+p[h a(t-1)^2+4]=0\pmod{p^2}.
\]
For each t with unit Q, the unique unit a solution is
\[
a(t)=A(t)+p D(t),\quad b(t)=\frac{t-1}{2}a(t),
\]
where
\[
A(t)=\frac{hQ}{4k},\quad B(t)=\frac{t-1}{2}A(t),\quad
D(t)=\frac{(t-1)^2}{Q}+\frac{16k}{h^2Q^2}.
\]
Indeed the low equation forces \(a\equiv A\pmod p\), and the derivative of \(h a^2Q-4k a^3\) at A is \(-4kA^2\), a unit, so direct substitution \(a=A+pD\) proves existence and uniqueness. All quantities above are residues modulo \(p^2\) or modulo p in the correction D. Conversely this parameterization satisfies the relaxation, by the same identities; actual positive intervals are imposed on the resulting residues, not enlarged to a complete period.

Fix t modulo p and an integer lift. Then fixing h,k in their physical intervals uniquely determines low a and b representatives, denoted \(a_*(h)\) and \(b_*(h)\) in [0,p), by
\[
a_*(h)\equiv \lambda h,\quad b_*(h)\equiv\mu h\pmod p,\quad
\lambda=Q/(4k),\ \mu=\lambda(t-1)/2.
\]
The supports of actual weights exclude 0. For t replaced by \(t+p z\), exact Taylor expansion modulo p² changes the high digit of the a,b graph by \(z(A'(t),B'(t))\), with the correction D evaluated at the same low t. The derivative vector is nonzero: \(A'=h t/(2k)\); when t=0 the companion \(B'=3h/(8k)\ne0\). Therefore there is exactly one z modulo p satisfying both high-digit a,b conditions if they are compatible, and none otherwise.

## 2. Primitive normal and exact carry factorization

The integer polynomial normal
\[
x=-(3t^2-2t+3),\qquad y=4t
\]
annihilates \((A',B')\) identically (over rationals where h,k treated as constants), since \(B'=h(3t^2-2t+3)/(8k)\). This normal is nonzero modulo p and its linear functional at the ray is
\[
x+y(t-1)/2=-Q\ne0\pmod p.
\]
Thus compatibility of the target least representatives with some high lift z is exactly the following one congruence modulo p:
\[
F(h;t,k):=\frac{C h-xa_*(h)-yb_*(h)}p-(t-1)^2-\frac{16k}{h^2Q}=0\pmod p,
\quad C=-\frac{Q^2}{4k}\pmod{p^2}.
\tag{1}
\]
The quotient is an integer on choosing any lift for C, because its numerator vanishes modulo p by the low relations. Changing the C lift by p² does not change F. To verify (1), the normal scalar product of the polynomial lift (A,B) is \(C h\), and the scalar high correction is \(-Q D=-(t-1)^2-16k/(h^2Q)\). The normal kills the t-high-lift variable, and a nonzero functional annihilating a nonzero vector in a 2D field space has exactly that vector line as kernel. Hence compatibility is sufficient, not just necessary.

Let all original weights be nonnegative bounded, separated by a,b,h,k, supported in their actual positive intervals below p. The high part of the count is exactly
\[
\mathcal H_p=\frac1p
\sum_{\substack{t\bmod p\\Q\ne0}}\sum_k W_K(k)\sum_{\nu\ne0\bmod p}
\sum_{h\bmod p^*}W_H(h)W_A(a_*(h))W_B(b_*(h))\,e_p(\nu F(h;t,k)).
\tag{2}
\]
Indeed each low tuple has unique t modulo p. Equation (1) is necessary and sufficient for its actual square-modulus congruence, independent of the chosen t lift. Orthogonality over all \(\nu\) exactly detects (1); the zero mode is the previous low count divided by p. Thus this high term is the same high discrepancy as in the earlier additive and multiplicative S² charts. There is no independent extra density or additional constraint.

## 3. Actual b-weighted h completion

Assume W_A,W_B,W_H are indicator intervals or bounded weights with uniformly bounded total variation on their physical supports; W_K can be arbitrary bounded nonnegative. For each fixed t,k,ν with ν nonzero, use least representatives in [0,p), and let
\[
V_H(z)=W_H(z)e_{p^2}(\nu C z),\quad
V_A(z)=W_A(z)e_{p^2}(-\nu x z),\quad
V_B(z)=W_B(z)e_{p^2}(-\nu y z).
\]
These are actual interval weights with real linear twists, not arbitrary signed functions. Their normalized additive Fourier coefficients modulo p have l¹ norm \(O(\log p)\), uniformly in the real linear twist. For an interval of length L the coefficient at frequency j is bounded by \(p^{-1}\min(L,O(\|\theta-j/p\|^{-1}))\), and summing over the p evenly spaced frequencies gives \(O(\log p)\) (one nearest term bounded by L/p and two at each distance order m/p). Bounded variation follows by interval summation by parts.

The inner h sum in (2), apart from the unit constant \(e_p(-\nu(t-1)^2)\), is now
\[
\sum_{h\ne0\bmod p} V_H(h)V_A(\lambda h)V_B(\mu h)
e_p(D_0 h^{-2}),\qquad D_0=-16\nu k/Q\ne0\pmod p.
\]
This factorization is exact because the integral carry divided by p in (1) is represented multiplicatively as three additive phases modulo p². Expanding the three weights in their normalized finite Fourier series, each term is a complete sum
\[
\sum_{h\ne0\bmod p} e_p(D_0/h^2+u h)
\]
for some u modulo p. It is \(O(\sqrt p)\) uniformly: on the projective line the function \(D_0/h^2+u h\) has a pole of order 2 at zero, even geometrically, and at most a simple pole at infinity. Since p>3, it is not Artin–Schreier; the bounded-conductor additive curve-sum estimate applies. One primary reference is Perel'muter, *Estimation of a sum along an algebraic curve*, 1969, Theorem 1, pp. 373–380, https://www.mathnet.ru/eng/mzm6857, with constant multiplicative function 1 and a nonprincipal multiplicative character, as in the previously reviewed prime carrier notes. Removing zero and infinity changes the sum by at most a constant if they are not already omitted.

Therefore for each fixed t,k,ν the **actual a,b,h interval-weighted** sum is \(O(\sqrt p\log^3 p)\). Summing (2) absolutely only over the remaining t,k,ν gives
\[
|\mathcal H_p|\ll K p^{3/2}\log^3p.
\tag{3}
\]
This signed partial completion retains the b weights exactly, not through an arbitrary independent scalar. At cap \(X=Z^{99}\), \(K=Z^5,\ p\asymp C=Z^{17}\), (3) is \(Z^{30.5+o(1)}\) per prime. The earlier multiplicative Cauchy bound was \(Z^{31+o(1)}\) per prime, and the older complete carrier kernel Cauchy bound \(Z^{33+o(1)}\). Even this genuinely weighted partial contraction remains far above the average target \(Z^{16}\) per prime; summing over p incurs another factor about \(Z^{17}\). There is no asserted cancellation across t,k,ν or moving p, and no extension to composite S in this note.

## 4. Exact finite-difference diagnostic (not an estimate)

For fixed h,k, allow the low t parameter to vary in the field, and choose integer polynomial lifts of A(t),B(t) modulo p² (degree 2,3 respectively; inverse constants fixed). On any full additive cube \(t+\sum \epsilon_i d_i\) using actual low-window a,b support, choose common unwrapped integer t lifts. The low least-representative functions \(a_*(t), b_*(t)\) are congruent to these polynomials modulo p. Every order-3 mixed difference of \(a_*\) and order-4 difference of \(b_*\) is congruent zero modulo p; all cube vertices are in their respective physical intervals, hence absolute values at most \(2^3 a_{\max}\) and \(2^4 b_{\max}\), respectively. If these are less than p, as in sufficiently large cap boxes, these differences are exactly zero integers. The carry numerator \(A'(B-b_*)-B'(A-a_*)\) has its order-5 mixed difference exactly zero by the discrete product rule on any such full 5-cube: polynomial Wronskian terms have degree ≤4; mixed terms have degrees 1 and 3 or 2 and 2 on every supporting subcube, with differentiated factors of order exceeding the listed degrees vanishing. Numerator values are multiples of p so their divided high-digit carry is well-defined modulo p. Thus the order-5 difference of the carry phase vanishes on the full supported cube, leaving only the rational high correction (up to the normal scalar, if one uses a derivative-dependent normal). This is not a global polynomial phase claim on unoccupied vertices. Modifying t lifts by p shifts changes A,B by p derivative multiples and the scalar normal phase is invariant modulo p.

This diagnostic by itself has no useful count: unrestricted fivefold Weyl/Gowers completion would typically only give \(O(p^{1-1/64})\) at best even if the generic rational difference is non-AS, much larger than the sparse actual low support of size approximately AB/p at the cap. To exploit it one would need a quantitatively relative sparse-mask argument, not a free complete period or a generic equidistribution assumption.


Independent mathematical AI cross-check passed Sections 1–3, including the exact unique high lift, real-twisted interval Fourier bounds and signed inverse-square completion. Section 4 is a supported finite-difference diagnostic, not a sparse count. No global transfer or external peer review is claimed.
