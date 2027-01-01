# Exact low Fourier resonances of the thin affine Siegel tests

January 1, 2027. Test-specific Fourier analysis of the actual short horocycle path in C3-341/C3-344. The zero-frequency covariance is bounded at the required aggregate scale. For nonzero low Fourier gaps an exact inverse-square phase is identified, but no generic signed dispersion estimate is proved.

## 1. Exact centered Fourier expansion with slowly varying coefficients

Use the adjacent scales \(A\asymp a\asymp a'\), \(B,K,H=A^2K/B\), \(P=H C_0\), \(C_0=R/B\), and \(\gamma_a=H^2/(P a^2)\asymp\gamma=H^2/(PA^2)\). In particular the named high boxes have \(H\gg1\), \(\gamma\ll1\).
For fixed a let the actual discrete test be
\[
 C_a(x)=\sum_{h,k}\alpha\left(a/A,k/K,h/H\right)
           \kappa\left(P(x+a-(1+a^2k)/h)\right)
\]
with compact normalized smooth weight, positive h-support \(h\asymp H\), fixed Schwartz \(\kappa\) satisfying \(\int\kappa=1\), and x in a fixed positive comparable B interval. This is exactly the thin affine Siegel transform of C3-341. Subtract the continuous h,k integral.

Set \(k_0=((x+a)h-1)/a^2\), \(s_h=h/(P a^2)\). Apply ordinary Poisson summation only in k (choose the sign of the dual index as below). For each fixed h, the k sum equals
\[
 \sum_{m\in\mathbb Z} e(m k_0)\,s_h
    \int_{\mathbb R}\alpha\left(a/A,(k_0+s_h z)/K,h/H\right)
                     \kappa(-z)e(m s_h z)\,dz
\]
This is ordinary Poisson with the Fourier index renamed to its negative. In this convention \(m=0\) is exactly the continuous k integral. The smooth sum of its h-values minus its continuous h integral is arbitrarily power-small by one-dimensional smooth Poisson summation; normalized derivatives in h/H are bounded, since varying h/H changes \(k_0/K\) by O(1), and \(s_h\asymp H/(P A^2)\). All Schwartz integrals and derivatives are uniform.

Write \(j=m h\), \(m\ne0\). The phase factor in k-Poisson is exactly \(e(jx/a^2+j/a-m/a^2)\), keeping the affine shift. Thus the centered test is
\[
 C_a(x)-C_{0,a}(x)
   =\sum_{j\ne0} e(jx/a^2+j/a)\,c_a(x,j)
      +O_C(X^{-C}).                                     \tag{1}
\]
The coefficient \(c_a(x,j)\) is a divisor sum over \(h\asymp H,\ h\mid j\) of the displayed Fourier integrals including \(s_h e(-m/a^2)\). For each fixed normalized derivative and decay order,
\[
 |(B\partial_x)^i c_a(x,j)|\ll_{i,D,\epsilon}
 X^\epsilon\frac{\gamma}{H}
       (1+|j|/(P A^2))^{-D}.                             \tag{2}
\]
Indeed \(m s_h=j/(P a^2)\) exactly; integration by parts in z gives arbitrary uniform decay, and \(B\partial_x(k_0/K)=B h/(a^2K)=O(1)\). Polynomial-height divisor losses apply after a harmless truncation \(|j|\ll P A^2 X^\epsilon\); remote Schwartz tails are negligible. No v-freezing or unproved Haar substitution is involved.

## 2. Exact equal-frequency covariance

For distinct labels a,a' (and indeed also for a=a'), put \(g=(a,a')\), \(a=g b_1,a'=g b_2\) with coprime \(b_1,b_2\). Consider the pair product of (1) with conjugation on the second test, integrated over x with a fixed smooth weight \(\chi(x/B)\) and normalized \(1/B\).

Its exact zero-frequency terms are those satisfying
\[
 j/a^2=j'/a'^2,\quad\text{hence}\quad
 j=b_1^2\ell,\quad j'=b_2^2\ell,\quad \ell\in\mathbb Z\setminus\{0\}.
\]
The rapidly decaying coefficient scale in (2) confines these \(\ell\)'s to effective length \(O(Pg^2)\). The phase \(e(j/a-j'/a')\) has modulus one and the coefficients may depend smoothly on x; use (2) uniformly. The total normalized absolute zero-frequency covariance for this ordered pair is at most
\[
 O_\epsilon\!\left(X^\epsilon(\gamma/H)^2 P g^2\right)
       =O_\epsilon\left(X^\epsilon\,\gamma\, g^2/A^2\right).
\]
Here \(\gamma=H^2/(P A^2)\) was used. Summing over all labels gives the aggregate bound
\[
 \ll_\epsilon X^\epsilon\, A\gamma ,
\]
since \(\sum_{a,a'\asymp A}(a,a')^2\ll A^3\), by the elementary divisor upper bound
\(\sum_{d\ll A} d^2 (A/d)^2\ll A^3\).
This is at least as strong as the required \(A\gamma\rho^{-1/3}\) aggregate scale of the thin-test covariance. The proof uses actual path coefficients, all common factors, and exact affine shifts. It controls only exact equal x-Fourier frequencies, not equality of x centers nor all near frequencies.

## 3. Coprime determinant-gap character

For a distinct coprime pair a,a', define
\[
 n=a'^2 j-a^2 j',\qquad Q=a a',\qquad s=a+a'.
\]
The x-frequency gap is \(n/Q^2\), and therefore after integration against smooth x weights and the derivative bounds (2), the only significant terms have \(|n|\lesssim Q^2/B\) up to Schwartz tails. For each fixed integer n, the solutions are the affine progression
\(j=j_0+a^2 t,\ j'=j'_0+a'^2 t\) (integer t), with effective length O(P). Its coefficient is a genuine weighted divisor correlation from (2).

Moreover the constant part of the phase in (1) depends on n through a precise rational character. Put \(c=a'j-a j'\). Reduction modulo a and a' gives
\[
 c\equiv n\overline{a'}\pmod a,\qquad
 c\equiv n\overline a\pmod{a'},\qquad
 c\equiv n\bar s\pmod Q .
\]
Hence
\[
 e(j/a-j'/a')=e(n\bar s/Q).
\]
Additive reciprocity for coprime s,Q gives
\[
 \bar s/Q\equiv-\bar Q/s+1/(sQ)
             \equiv \bar a^2/s+1/(sQ)\pmod1,
\]
since \(Q=aa'\equiv-a^2\bmod s\). Consequently the exact determinant-gap character is an inverse-square residue phase modulo \(s\asymp A\), with the slow drift \(e(n/(sQ))\) retained. On the principal gap range \(n\ll Q^2/B\), this drift is \(O(1)\) in phase scale because \(Q/(Bs)\asymp A/B\).

For clarity, the centered path covariance for this pair is precisely
\[
 \sum_{n\in\mathbb Z}
  e(n\bar a^2/s)e(n/(sQ))\,\mathcal C_{a,a'}(n),
 \quad
 \mathcal C_{a,a'}(n)=
 \frac1B\int\chi(x/B)e(nx/Q^2)
      \sum_{\substack{j,j'\ne0\\a'^2 j-a^2 j'=n}}
              c_a(x,j)\overline{c_{a'}(x,j')}\,dx ,
\]
up to the earlier power-small continuous h error. This exhibits exactly where the signed nonzero determinant-gap estimate is needed. Mere absolute summation of all near gaps by (2) is too large. Neither Haar's tiny covariance nor generic level-uniform mixing asserts the needed signed correlation of these divisor coefficients against the character.

A further caution: at fixed \(s,j,j'\) and variable coprime a with \(a'=s-a\), one has \(n\equiv a^2(j-j')\pmod s\). Thus \(e(n\bar a^2/s)=e((j-j')/s)\) is then independent of a. One cannot simply invoke a quadratic Gauss sum in a at fixed n while ignoring the determinant constraint. The necessary decoupling is arithmetic.

For noncoprime a,a' the reduced-gap integer is \(n=b_2^2j-b_1^2j'\) with frequency \(n/(g^2 b_1^2 b_2^2)\). The constant phase changes along the affine solution progression by \(e((b_1-b_2)t/g)\); no claim about averaging this additional character is made here.

## Scope

This proves an aggregate diagonal-order bound for the exact zero x-Fourier gap, and identifies a test-specific nonzero-gap signed correlation for the actual finite horocycle observable. It does not transfer the full thin-test Haar covariance to the finite path, bound the generic nonzero determinant gaps, or prove the centered x variance. Directly reversing the comb Poisson sums recovers the original near-center inequalities and does not by itself produce cancellation. The new exact phase shows what an arithmetic spectral/trace estimate must retain.

Independent mathematical cross-check passed all gcd cases, Poisson expansion, exact equal-frequency covariance, inverse-square character and fixed-s caution. Nonzero signed correlation remains open.
