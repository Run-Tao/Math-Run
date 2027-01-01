# C3-298: Full fourth-digit torus pair energy: diagonal-scale average over k

2027-01-01. Unconditional exact additive energy for the actual separated reciprocal sample of C3-295. This does not estimate its intersection with the h-center set. No global C3 exponent or endpoint claim.

## 1. Setup and exact collision equation

Let \(a\asymp A,\ b,c,b',c'\asymp B,\ 1\le A\ll B,\ \rho=A/B\le1,\ k\asymp K\), with every one of the four labels a unit modulo a. Pairwise coprimality between b,c can be imposed or omitted in these upper bounds. All sizes have polynomial height in X. Assume \(B=o(A^3)\) (as in the adjacent boxes), so two labels in the B-box cannot differ by a nonzero multiple of \(a^3\). All constants implicit in the sizes are fixed.

Put \(D=1+ka^2,\ s=b+c,\ q=bc,\ s'=b'+c',\ q'=b'c'\). The group-law sample in C3-295 is
\[
 F_{a,k}(b,c)=\frac{D s+a}{Dq-a^2}
\]
as a residue modulo \(a^j\). Its denominators are units for every prime dividing a. The denominator may vanish over the reals for other artificial labels, but its unit property makes its modular interpretation always valid for \(a>1\). C3-295's \(L_5\) has coefficients in the local integers, and its separated sum satisfies
\[
 L_5(1/b)+L_5(1/c)\equiv L_5(F_{a,k}(b,c))\pmod {a^j},\qquad j=3,4.
\]
The torus sum equality is equivalent to equality of \(F_{a,k}\) at these moduli. At an odd prime and at 2 with \(v_2(a)\ge2\), this follows from the all-order isometry of C3-295; if \(v_2(a)=1\), both group outputs \(F_{a,k}\) are even since b,c are odd and a even, so its same-parity isometry applies. No restriction \((a,30)=1\) is needed. There is no h parity condition here because there is no h in the pair sample.

Write
\[
 \Delta=b'-b,\quad R_0=bb'+ab+a^2,\quad R'_0=bb'+ab'+a^2 ,
\]
\[
 G_0=(b+c)b'c'-(b'+c')bc+a(q'-q)-a^2(s-s')
     =\Delta cc'+R'_0c'-R_0c+a^2\Delta .
\]
The difference of the two cross products of \(F_{a,k}\) is
\[
 D^2(sq'-s'q)+aD(q'-q)-a^2D(s-s').
\]
Divide by the unit \(D^2\), and use \(D^{-1}\equiv1-ka^2\bmod a^4\). Thus equality modulo \(a^3\) is exactly \(G_0\equiv0\bmod a^3\), independent of k. Equality modulo \(a^4\) is exactly
\[
 G_0-ka^3(q'-q)\equiv0\bmod a^4.
\]
In particular \(G_0=a^3\ell\), \(|\ell|\ll 1+\rho^{-3}\) by the direct height bound \(|G_0|\ll B^3\), and in the fourth-digit case
\[
 k(q'-q)\equiv\ell\pmod a. \tag{1}
\]

## 2. Fixed-a third-digit energy and zero-level count

For fixed a, let \(E_3(a)\) be the number of ordered quadruples (b,c,b',c') with equality modulo \(a^3\). The count is independent of k. Then
\[
 E_3(a)\ll_\epsilon X^\epsilon B^2(1+\rho^{-3}),
 \qquad \#\{\text{these quadruples}:G_0=0\}\ll_\epsilon X^\epsilon B^2. \tag{2}
\]

Proof. When \(\Delta=0\), the equation is \(G_0=(b^2+ab+a^2)(c'-c)\). Since b is a unit modulo a, the first factor is a unit, so \(a^3\mid c'-c\); by \(B=o(A^3)\), \(c'=c\). This diagonal contributes \(O(B^2)\) and has \(\ell=0\).

Otherwise complete the exact equation \(G_0=a^3\ell\) as
\[
 (\Delta c+R'_0)(\Delta c'-R_0)
 = \Delta a^3\ell-a^2\Delta^2-R_0R'_0 . \tag{3}
\]
For every fixed a,b,b',ell with nonzero right side, its signed integer divisors produce at most \(X^\epsilon\) pairs c,c', since division by nonzero Δ in both factors is unique. There are \(O(B^2(1+\rho^{-3}))\) choices of b,b',ell. Restricting ell=0 gives \(O(B^2)\) choices and a strictly negative right side, since \(R_0,R'_0>0\).

The zero-product branch causes no extra factor \(\rho^{-3}\), even across all ell. After swapping the ordered companions if necessary (which negates Δ, G0 and ell), suppose Δ>0. Then \(\Delta c+R'_0>0\), so the zero product forces \(c'=R_0/\Delta\); integrality gives \(\Delta\mid b^2+ab+a^2\), a fixed positive polynomial-height integer for fixed a,b. Hence only divisor-many b', then the unique c', and \(O(B)\) possibilities c. The total for all such b is \(O_\epsilon(X^\epsilon B^2)\) and the reverse orientation obeys the same bound. None of these zero products occurs at ell=0. This proves (2), including all prime-power overlaps of a.

## 3. Averaged fourth-digit energy (all retained primes)

Let \(E_4(a,k)\) count the same ordered quadruples with equality modulo \(a^4\). By §1,
\[
 E_4(a,k)=\frac1{a^4}\sum_{j\bmod a^4}
       \left|\sum_{\substack{b\asymp B\\(b,a)=1}}
         e\left(\frac{jL_5(1/b)}{a^4}\right)\right|^4
\]
when the same label interval is used for both b,c. For distinct b,c intervals, use the corresponding product of their squared Fourier moduli; the identical pair count proof holds. Removing the diagonal b=c or imposing \((b,c)=1\) can only decrease the collision count; the unfiltered fourth-power expression is used as an upper bound for positive masked pair energies, not a claim of a pointwise Fourier domination.

For fixed a and a third-digit collision with ell nonzero, (1) implies \((a,q'-q)\mid\ell\). Its admissible k lie in at most one class modulo \(a/(a,q'-q)\), and their number in the K-box is
\[
 O\left(1+\frac{K(1+\rho^{-3})}{A}\right).
\]
The ell=0 collisions are bounded by \(X^\epsilon B^2\) from (2), and may be counted for every k. Thus
\[
 \sum_{a\asymp A,\ k\asymp K} E_4(a,k)
 \ll_\epsilon X^\epsilon A B^2
 \left[K+(1+\rho^{-3})\left(1+\frac{K(1+\rho^{-3})}{A}\right)\right]. \tag{4}
\]
In adjacent \(A=T^{3-\eta}, B=T^3, M=T^{4+\eta/3}, K\asymp M/A=T^{1+4\eta/3}, 0\le\eta\le1/10\), one has \(1+\rho^{-3}\ll K\) and \(K(1+\rho^{-3})/A\ll1\). Indeed \(K\rho^{-3}/A=T^{-2+16\eta/3}\). Therefore
\[
 \boxed{\displaystyle\sum_{a,k}E_4(a,k)\ll_\epsilon X^\epsilon M B^2.} \tag{5}
\]
This is diagonal-scale absolute averaged pair energy at the full modulus \(a^4\), without discarding composite a, conductor primes, or the high digit and without an unproved cancellation assumption. One may also retain the separate ell≠0 bound \(X^\epsilon AB^2(1+\rho^{-3})\) throughout the named adjacent boxes. No corresponding historical-scale improvement is asserted from (4).

## 4. Limit and next target

The full fourth-digit criterion is equivalent to the exact core in adjacent boxes by C3-295. This does not imply that the box count is bounded by (5): it is energy of pair outputs, not the count of pair outputs hitting the short h-center list. Bare Cauchy and the h-list energy \(O(H)\) (for an injective h-coordinate up to the correct parity, since \(H\ll a^4\)) give a per-cell cost proportional to \(B\sqrt H\), much larger than the target near B. Generic large shifts of pair outputs alter (3) and are not counted by (5). Any endpoint transfer must exploit the actual signed correlation or a stronger mixed h-pair intersection estimate.

## Independent audit

The independent mathematical reviewer passed the exact collision algebra, divisor and zero-product branches, prime-power parity/isometry dependence, and the adjacent scale conversion. A second independent geometry reviewer passed the collision, divisor, zero-product and exponent calculations, and is checking the parity dependency. The coordinator independently checked the proof and verified its scope. No human peer review, mixed h-center bound, or global endpoint is claimed.
