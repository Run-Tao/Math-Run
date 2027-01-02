# Actual fixed-s pooled harmonic trace: local shift covariance and mask-compatible primitive branch

January 2, 2027. Independently internally reviewed restricted result. This is a fixed-s counterpart to the independently passed local spectral-shift covariance and Review's independently passed true fixed-s t-pooling theorem. It includes singular local discriminant roots. It does not supply the transfer of complete covariance to the actual incomplete n,t,b,s mean.

## 1. True fixed-s local packet

Take distinct prime labels R=a1,E=a2, p either R or E, p≥5, s=b+c unit modulo p. The local fixed-s factors are exactly those in the independent proof record restricted to c=s−b. For unit t impose q0 t≡−E (p=R) or q0 t≡R (p=E). Use the normalized ONE-dimensional b Fourier coefficient C_s(m;n,t) mod p². It has magnitude 1/p for every compatible local base root, zero otherwise. On a regular branch the two possible b roots have distinct harmonic residue classes, and on a singular discriminant branch there is only one root (with m=0 mod p); the b lift phase remains linear, so no additional degeneracy loss. These facts are the reviewed exact fixed-s packet, not a generic trace model.

Define the unit-normalized local trace U_p=p C_s on a mixed residue domain: at p=R, n,m mod p², t mod p; at p=E, t,m mod p²,n mod p. Its domain has size p^5. Its base support parameterization is exactly b mod p with b,s−b units, and n unit:
    q=b(s−b), t=−E/q (anchor) or R/q (other),
    m=− n Obar (s−2b)/q²,
where O=E at R and O=R at E. A compatible base n,t,m determines b uniquely, including at the singular root. Thus there are (p−2)(p−1) base support points and p² lifts each (full support size ≍p^4). The squared support law is
    m²=n² f(t) mod p,
where f(t) is the degree-four polynomial f(t)= t^4 s²/O^6 times a unit constant plus a nonzero degree-three term (more simply, f(t)=Obar² q0^(-4)(s²−4q0), with q0=±O/t). Its leading quartic coefficient is a unit because s unit. We will need only that polynomial property, not the converse support claim. (Using q0=±O/t gives quartic coefficient s² O^(-6), and cubic coefficient ∓4 O^(-5).)

## 2. Complete local covariance, base shifts

Normalize correlation by p^(-4) over the mixed domain (so diagonal ≍1), with arbitrary additive modulation in its natural coordinate moduli. For base shift (n,t,m)→(n+x,t+y,m+u), not all zero mod p, the intersection of the two base supports has O(p) points. Indeed set ρ=m/n, ρ²=f(t). There are at most two ρ for each t; then the shifted support requires
    (nρ+u)²=(n+x)² f(t+y).
This is a quadratic polynomial in n. If y≠0, the possible identical-vanishing cases must satisfy f(t)=f(t+y), a nonzero polynomial of degree at most 3 (leading cubic coefficient 4y times a unit), hence O(1) values of t. If y=0 and at least one of x,u is nonzero, identity requires uρ=xρ² and u²=x²ρ². If x=0 this is impossible as u≠0. If x≠0 then ρ² must equal u²/x², giving at most four t by the nonconstant quartic f. This includes singular ρ=0. On all nonexceptional t there are at most two n per ρ; the exceptional O(1) t permit at most p n each. Thus the asserted O(p) overlap follows. Lifting each base to p² high-digit pairs and using |U_p|≤1 gives normalized covariance O(p^(-1)), uniformly in the additive modulation. This is a support-only bound, not phase cancellation.

## 3. Complete high-digit signed covariance

If all base shifts vanish, then for anchor R the shifts are n→n+p x,m→m+p u (t unchanged), giving exact ratio
    U_p(shift)/U_p=e_p(x Ebar/q−u b).
For other E the shifts are t→t+p y,m→m+p u (n unchanged), giving exact ratio
    U_p(shift)/U_p=e_p(−n Rbar² y−u b).
These follow directly from the true local phase and the unique base-root lift formula; singular roots obey the same identities (the lift frequency is zero mod p but the coefficient is still one root).

The ratio is independent of both high digits. Thus a full additive modulation involving a nontrivial high frequency vanishes on completing those digits. Otherwise reduce to a base additive modulation e_p(ξ_n n+ξ_t t+ξ_m m). The normalized correlation is then p^(-2) times
    Σ_{b≠0,s mod p} Σ_{n unit}
       e_p(n A(b) + H/[b(s−b)] − u b),
where
    A(b)=ξ_n' − ξ_m Obar (s−2b)/[b²(s−b)²],
    anchor R: ξ_n'=ξ_n, H=x Ebar−ξ_t E,
    other E: ξ_n'=ξ_n−Rbar² y, H=ξ_t R.
If A is not identically zero, its zeros are O(1) because multiplying by b²(s−b)² gives a nonzero polynomial of degree at most four (unit leading coefficient if ξ_n'≠0, otherwise nonzero linear term if ξ_m≠0). Complete n unit summation gives p−1 on its zeros, −1 elsewhere, so normalized covariance O(p^(-1)).

If A identically zero, n supplies p−1. The remaining one-dimensional rational additive sum with phase H/[b(s−b)]−u b has O(sqrt p) magnitude by the standard prime-field additive rational-function Weil bound when H≠0: it has nonzero simple poles at b=0,s, hence is not an Artin–Schreier degenerate function. If H=0,u≠0 the sum is just a full nontrivial linear sum minus the two disallowed b values, of size at most 2. Finally H=u=0 gives exact normalized diagonal (p−2)(p−1)/p². The exceptional degeneracy is exactly
    ξ_n'=ξ_m=0, H=u=0
after reduction of the high modulation. Every other all-base-congruent combination has O(p^(-1/2)), and those with A nonzero have O(p^(-1)). These are actual signed covariance bounds for the fixed-s packets; no regular-root assumption was needed.

## 4. Mask compatibility of a selected true mixed incomplete mean

For the direct pair target Sdir=X^(2/3)/Q, the universal auxiliary clipping need not include q if the goal is to analyze the reciprocal branch. On distinct prime a_i and gcd(s,L)=1, take V'=L² s in the independently reviewed projection. This is a legitimate auxiliary divisor choice, with the same total low contribution budget; it is done before signed estimates. The remaining condition gcd(n,V')<Q/(c Fdir r²) forces n unit modulo L (the label primes exceed the ceiling); unlike the larger V including q, this high mask has NO q=bc dependence. For prime s (also larger than the ceiling), it is exactly n unit modulo Ls. More generally for composite s, decompose the residual into exact g=gcd(n,s) below the same ceiling; writing n=g n', the genuine shared factor is modulo s'=s/g and n' is a unit there and modulo L. Physical gcd(b,c)=gcd(b,s)=1 may require a separately retained mask at primes of s outside s', or a Möbius decomposition on those divisors. No factor overlap is silently discarded.

At fixed s the reciprocal phase is the product of the local b trace (t-first pooling is legitimate as reviewed) and the actual shared e_s(−n overline(L b²)) on units b mod s, with smooth real corrections. The normalized w_hat(nM/(qL)) and M/(qL) are smooth jointly in b/B,n/N at q≈Q, N=qL/M on its actual dyadic scale. The optional |d| mask may be deleted only in the positive primal enlargement before Fourier splitting, as in the reviewed pooling note. Thus in this selected analysis one really has a clean incomplete local covariance problem in n,t,b coupled to the shared trace, not an artificial arbitrary bounded q mask.

This note establishes the complete local covariance with precisely specified degeneracies. It does NOT establish any incomplete joint n,t,b,s cancellation, and the complete correlation cannot be multiplied across moduli without retaining the true shared phase, physical interval and scalar weights. Independent mathematical audit completed.


Internal independent mathematical cross-audit FULL PASS within the stated scope; no generic endpoint proof or external human review.
