# C3-337: Signed outer-determinant cancellation on large common carrier divisors

January 1, 2027. A restricted genuinely signed covariance bound in the rational Fourier-comb chart C3-332. It treats a coherent inner progression by a second, outer modular oscillation. No estimate for the generic small common divisor or full centered x variance is claimed.

## 1. Exact comb covariance and coprime lane

Use adjacent scales \(H=A^2K/B\), \(P\asymp H C_0\), \(C_0=R/B\), \(1\lesssim C_0\lesssim\rho^{-1/3}\), and \(\mathcal L=AKH\). Retain the smooth normalized weights and centered-measure reduction in the rational Fourier-comb note. In its notation the main normalized centered function is a sum of terms
\[
 \alpha^*_{a,h}(x)\frac h{P a^2}\widehat\kappa(\omega/P)
 e(\omega x+\ell h/a-\ell/a^2),\qquad
 \omega=\ell h/a^2,\quad \ell\ne0 .
\]
The \(x\)-integrated covariance of two such terms contains the factor
\[
 I_{a,h;a',h'}(\Delta)
  =\int \chi_*(x/B)\alpha^*_{a,h}(x)
       \overline{\alpha^*_{a',h'}(x)} e(x\Delta)\,dx,\qquad
 \Delta=\omega-\omega'.
\]
For all fixed orders \(j,N\), it obeys
\[
 |\partial_\Delta^j I(\Delta)|\ll_{j,N} B^{j+1}(1+B|\Delta|)^{-N}.
 \tag{1}
\]
The derivative estimate follows by inserting \(x^j\) into the compact smooth integral and using integration by parts. The prefactor in the actual centered energy (including the factor \(P\) from normalizing the smoothed measure) is \(hh'/(P a^2a'^2)\).

Restrict to the actual label sector
\[
 (a,a')=1,\qquad (h,a^2)=(h',a'^2)=1 .
 \tag{2}
\]
Let
\[
 r=(h,h'),\qquad h=rH_1,\ h'=rH_2,\quad (H_1,H_2)=1.
\]
The common divisor \(r\) is not the original Fourier index of the Fejér transform. Put \(q_1=H_1 a'^2,q_2=H_2 a^2\), which are coprime by (2): a prime dividing \(a\) cannot divide \(H_1a'^2\), a prime dividing \(a'\) cannot divide \(H_2a^2\), and all remaining possible common primes are excluded by \((H_1,H_2)=1\). The integral determinant is
\[
 \ell h a'^2-\ell'h'a^2=r E,\qquad E=q_1\ell-q_2\ell'\in\mathbb Z,\qquad
 \Delta=\frac{rE}{a^2a'^2}.
 \tag{3}
\]
Here \(E\) denotes this integer determinant coordinate, not the \(E=bc+as\) of the original carrier chart.

## 2. Inner progression smoothing, with its exact outer phase

Fix any \(\eta>0\). We bound the signed covariance sector satisfying, in addition to (2),
\[
 \mathscr N:=\frac{P}{\operatorname{lcm}(h,h')}
             =\frac{P r}{hh'}\ge X^\eta .
 \tag{4}
\]
This is a large common divisor condition \(r\gtrsim H X^\eta/C_0\); it is empty unless the high dyad is sufficiently large.

Fix \(a,a',H_1,H_2,r,E\). The integer solutions to (3) lie on the progression
\[
 \ell=\ell_0+q_2 j,\qquad \ell'=\ell'_0+q_1 j,\qquad j\in\mathbb Z .
\]
The common frequency change \(\omega\mapsto\omega+\operatorname{lcm}(h,h')\) along this progression gives the exact length \(\mathscr N\) after scaling \(\omega/P\). Moreover the phase
\[
 \ell(h/a-1/a^2)-\ell'(h'/a'-1/a'^2)
\]
changes by the integer \(H_2(a h-1)-H_1(a'h'-1)\), so it is coherent on the entire inner progression, not nonresonant. With inverses \(u=q_1^{-1}\bmod q_2\), \(v=q_2^{-1}\bmod q_1\), its constant value modulo integers is \(E\theta(r)\), where
\[
 \begin{aligned}
 \theta(r)&=u(h/a-1/a^2)+v(h'/a'-1/a'^2)\\
 &\equiv r\left(\frac{u H_1}{a}+\frac{v H_2}{a'}\right)
          -\left(\frac u{a^2}+\frac v{a'^2}\right)\pmod1\\
 &\equiv r\,\frac{\overline{a+a'}}{aa'}-\theta_* \pmod1,\qquad
 \theta_*=\frac u{a^2}+\frac v{a'^2}.
 \tag{5}
 \end{aligned}
\]
The inverse in the last line exists because \((a,a')=1\). To check the last equality, \(u H_1\bmod a=\overline{a'^2}\bmod a\), and \(vH_2\bmod a'=\overline{a^2}\bmod a'\). Multiplying their fractions by \(aa'\) gives CRT residues \(\overline{a'}\bmod a\) and \(\overline a\bmod a'\), precisely the inverse of \(a+a'\) modulo \(aa'\). The data \(u,v,\theta_*\) are fixed when \(a,a',H_1,H_2\) are fixed and \(r\) varies.

On the progression the remaining frequency weight is \(\widehat\kappa(\omega/P)\overline{\widehat\kappa((\omega-\Delta)/P)}\), with compact support and uniform smooth derivatives on normalized coordinates. Since (4) supplies a power-large length, smooth Poisson summation in \(j\) gives
\[
 \sum_j \widehat\kappa(\omega/P)
       \overline{\widehat\kappa((\omega-\Delta)/P)}
  =\mathscr N\,J(\Delta/P)+O_N(\mathscr N^{1-N}),
 \quad
 J(v_0)=\int_{\mathbb R}\widehat\kappa(y)\overline{\widehat\kappa(y-v_0)}\,dy .
 \tag{6}
\]
The leading integral is independent of the CRT shift of the progression. Uniformity in \(\Delta\) follows from the fixed smooth compact support of the normalized factors; large \(|\Delta|/P\) gives no overlap. This is where the large common \(h\) divisor allows the originally coherent progression to be replaced by a smooth outer amplitude. It is not valid on the generic short-progression sector.

For rigor one can extend \(\ell,\ell'\) to include zero in this calculation. If exactly one is zero then \(|\Delta|\gg H/A^2=K/B\), so (1) makes the contribution arbitrarily power-small (all heights and term counts are polynomial). The simultaneous zero pair has no such decay; it will be accounted for explicitly below.

## 3. Outer determinant Poisson and sparse resonant common divisors

Define
\[
 E_{\rm len}=\frac{a^2a'^2}{Br}\asymp\frac{A^4}{Br}\gg1 .
\]
By (1), the product \(B^{-1} I(rE/(a^2a'^2))J(rE/(P a^2a'^2))\) has uniformly bounded Schwartz norms in \(E/E_{\rm len}\). The extra normalized argument of \(J\) varies on the much larger scale \(BP\). Thus Poisson summation in \(E\) gives, for any fixed \(N>1\),
\[
 \left|\sum_{E\in\mathbb Z} I(\Delta)J(\Delta/P)e(E\theta(r))\right|
 \ll_N B E_{\rm len}(1+E_{\rm len}\|\theta(r)\|)^{-N}.             \tag{7}
\]
The kernel bound includes \(E=0\); no discontinuous close-frequency mask is imposed.

The aggregate inner error in (6), weighted by (1), costs \(O_N(\mathscr N^{-N})\) per fixed outer label pair in the centered energy, because \(\sum_E |I(\Delta)|\ll B E_{\rm len}\) and the exact identity
\[
 \frac{hh'}{P a^2a'^2}\,\mathscr N\, B E_{\rm len}=1           \tag{8}
\]
holds. Thus polynomially many outer choices and (4) make these errors arbitrarily power-small by choosing the fixed expansion order. Similarly the leading outer expression has energy contribution bounded by
\[
 O_N((1+E_{\rm len}\|\theta(r)\|)^{-N})
 \tag{9}
\]
per \(a,a',h,h'\). This exact normalization is useful; there is no remaining factor \(H\) in the pair bound.

Fix a small \(\zeta>0\). All nonresonant \(r\) with \(E_{\rm len}\|\theta(r)\|>X^\zeta\) contribute a negligible aggregate by (9). For fixed \(a,a',H_1,H_2\), write \(J_p\) for a dyadic size of \(\max(H_1,H_2)\). Both primitives are comparable and \(r\asymp H/J_p\). By (4), \(J_p\ll C_0 X^{-\eta}\); in particular \(J_p\ll C_0\). The \(r\)-interval has length \(O(H/J_p)\ll aa'\) since \(H/A^2=K/B=o(1)\). By (5) the residues \(r\,\overline{a+a'}\bmod aa'\) are distinct as \(r\) ranges over this interval. The resonant condition therefore permits at most
\[
 O\left(1+X^\zeta\frac{aa'}{E_{\rm len}}\right)
 \ll O\left(1+X^\zeta\frac{B r}{A^2}\right)
 \ll O\left(X^\zeta\frac{K}{J_p}\right)
 \tag{10}
\]
actual integers \(r\) on the dyad. In the first bound the width may be enlarged uniformly using the dyadic upper bound for \(r\); the interval on the finite residue circle may straddle zero, which changes only fixed constants. The last bound uses \(r\asymp H/J_p\), \(H=A^2K/B\), and \(J_p\ll C_0\ll K\).

There are \(O(J_p^2)\) possible primitive pairs \(H_1,H_2\) in that dyad even without their coprimality. Summing (10), and then dyadically up to \(J_p\ll C_0\), shows that per fixed \(a,a'\) at most \(O(X^\zeta K C_0)\) outer label pairs can remain resonant. Each costs \(O(1)\) by (9). Summing over \(O(A^2)\) ordered coprime pairs \(a,a'\) gives
\[
 O(X^\zeta A^2 K C_0)
\]
total energy in this sector, before removing the artificial simultaneous zero pair. Relative to \(\mathcal L=AKH\) this is
\[
 X^\zeta \frac{A C_0}{H}
   =X^\zeta\frac{C_0}{K\rho}
   \ll X^\zeta T^{-1},
\]
using \(C_0\lesssim\rho^{-1/3}\) and \(K=T^{1+4\delta/3}\), \(\rho=T^{-\delta}\). Choose a sufficiently small fixed \(\zeta\) to get a strict saving, and large fixed orders \(N\) in the preceding error estimates.

It remains to remove the artificially inserted \(\ell=\ell'=0\). The number of pairs \(h,h'\asymp H\) with (4) is \(O(H C_0)\): it is bounded by \(\sum_{r\gtrsim H X^\eta/C_0}O((H/r)^2)\), or zero if the cutoff exceeds the box. Each zero pair has integrated energy magnitude at most \(O(BH^2/(P A^4))\). After \(O(A^2)\) label choices the total is at most \(O(BH^2/A^2)\), which is smaller than \(\mathcal L\) by a factor comparable to \(1/A\). The single-zero far terms were already negligible. Thus the bound stands for the original nonzero comb indices.

## 4. Scope

This proves a signed covariance estimate for the actual subset (2), (4), even though its inner progression phase is identically coherent modulo integers. The cancellation is in the *outer determinant coordinate*, after smooth inner progression summation makes its weight independent of the CRT shift; the arithmetic variation of the common divisor \(r\) then shows that the final resonances are sparse. This is a signed estimate for complete smooth progression sums; it is not an absolute estimate or a bound with arbitrary discontinuous masks on their individual \(\ell,\ell'\) terms. The sector is defined by \(a,a',h,h'\), independently of \(\ell,\ell'\), so this use of Poisson is legitimate. Artificial zero modes and continuous subtraction have been accounted for as above.

In the generic small common-divisor regime \(r\ll H/C_0\), (6) cannot be used: most congruence progressions are shorter than one, so their CRT shift matters and the outer integer weights are sparse. Nothing here proves equidistribution of that sparse support. The sector is likewise unavailable at bounded \(C_0\), since (4) then cannot be power-large. Consequently this is not a bound for all distant labels, the complete centered \(E_x^{\rm cent}\), or a new global C3 exponent.

Independent mathematical cross-check: independent arithmetic and coordinating review verified the CRT outer phase, smooth coherent inner progression, second Poisson, exact normalization and sparse resonant common divisor count. The generic short progression remains uncontrolled.
