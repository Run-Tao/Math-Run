# Dot-C3-16 — Cross-agent geometric and spectral refinements

2026-12-30, Swarm Round 4. Independent mean-moduli / iteration agents exchanged exact algebra and partial sector estimates. These do not imply a new global exponent beyond the internally audited 58/169.

## 1. Two squarefree-field tails are provably negligible at the 12/35 obstruction

For actual Carmichael tuples m is even. Let \(E=3(m/2)^2+k=d v^2\) with d squarefree. For fixed d,k, the norm equation \(N(3m/2+v\sqrt{3d})=-3k\) in the quadratic field has Oε(X^ε) solutions of polynomial size, by the divisor bound on ideals of norm 3k and O(log X) associates of each ideal (smallest nontrivial absolute unit bounded away from 1; rational square-root case d=3 factors). For fixed m,k, \(a\) lies in an interval of length O(1+A²/B) around m/k from \(h=ak-m\asymp AM/B\). Fixed a,m,k implies h fixed, and the old divisor identity determines O(X^ε) possible b,c. This gives the bounded-d sector from C3-15.

A stronger tail follows by dividing ranges of v dyadically. For \(v\asymp V\le M^{2/3}\), fix v,k and count r=m/2 from \(3r²\equiv-k\pmod{v²}\). Prime-power square-root counting (multiply by 3) yields \(O_\varepsilon(X^\varepsilon\sqrt{(3k,v²)}(1+M/V²))\) choices. Sum over k≤O(K): using divisor expansion, only divisors of 3k up to O(K) occur, giving \(\sum_k\sqrt{(3k,v²)}\ll X^\varepsilon K\). Thus cost for such V is \(X^\varepsilon K(M/V+V)\) before counting a,b,c. For V≥M^{2/3}, use d≪M²/V² and the norm estimate to get \(X^\varepsilon K M²/V²\). Absorbing dyadic logarithms:
\[
N(v\ge V_0)\ll_\varepsilon X^\varepsilon K(1+A^2/B)[M/V_0+M^{2/3}].
\]
At the T^35 hard box (A,B,C,M,H,K)=(T⁴,T⁵,T⁵,T⁷,T⁶,T³), the sector v≥T^{4/3} meets the 1/3 upper bound. Generic squarefree field E (v=1) is not removed.

A second field from the quadratic roots of b,c is \(F=4t-1=4ka²+3=d v²\), d squarefree. For fixed v,k, \(4ka²\equiv -3\bmod v²\) has O(X^ε) residue solutions: v odd and gcd(k,v²)|3, with only a constant extra factor at 3. Summing v∼V gives \(X^\varepsilon K(A/V+V)\). For large V, use d≪KA²/V² and norm \(N(2ka+v\sqrt{k d})=-3k\), again divisor-many ideals and log-many associates (if k d square, use a factorization). This gives \(X^\varepsilon K²A²/V²\). Balance at V=(KA²)^{1/3}, then sum dyadic ranges. For each a,k and each s~C there are O(X^ε) completions because h divides ts+a. Thus
\[
N_{F\text{-tail}}(v\ge V_0)\ll_\varepsilon X^\varepsilon CK[A/V_0+(KA²)^{1/3}].
\]
At the T^35 box v≥T^{1/3} is sufficient. These two field-tail deletions complement high-gcd, short-direction and medium-divisor sectors; they are still not exhaustive.

## 2. Exact binary quadratic chart and why ordinary one-coordinate spectral estimates are not enough

Put \(Q=bc+a(b+c),\quad t=a²k+1\). For all full pairwise-coprime tuples Q odd, gcd(a t,Q)=1, and gcd(s,Q)=1 for s=b+c. The equation is \(hQ=ts+a\). Therefore
\[
s\equiv-a\bar t,\quad d=c-b\equiv a\bar t z,\quad z²\equiv1-4t\bmod Q.
\]
The second and third equivalence follows from \(d²=s²+4as-4Q\). A further exact identity is \(t b²+ab+a²=Q[h(b+a)-t]\) and similarly c. This suggests simultaneous inverse and quadratic-root short intervals, rather than an arbitrary trace function. For fixed a,k, large ramification gcd(Q,4t−1)≥D implies d is divisible by the square-root divisor \(\prod p^{\lceil e_p/2\rceil}\ge\sqrt D\) for some divisor of 4t−1. The fixed(a,k,d) divisor estimate in C3-15 gives \(O_\varepsilon(X^\varepsilon AK(C/\sqrt D+1))\) tuples; D≥T^{2/3} already meets endpoint on this branch.

For the following Fourier calculation, replace the root label z by −z; this is a bijection on the root set and changes the preceding relation to d≡−a\bar t z. With b=(s−d)/2, the two-frequency phase for (b,s) is \(e_Q(a\bar\tau[u z-(u+2v)])\) with τ=2t. Lift the root z to w modulo τQ with w≡r mod τ and r²≡1 mod τ, using coprimality. CRT and reciprocity show it equals
\[
 e_{\tau Q}(a u w)\ e_\tau(a\bar Q[(u+2v)-u r])\ e(-a(u+2v)/(\tau Q)).
\]
In order to erase the nonconstant modular inverse twist by requiring \(\tau\mid a[(u+2v)-u r]\), necessarily \(t\mid4v(u+v)\). At T^35, natural short-interval frequencies |u|,|v|≪T⁵ (including log factors) while t∼T¹¹, so product absolute <t unless at zero. Therefore this lifting cancellation can only work on v=0 or u+v=0 (indeed r=+1 or −1 respectively works). The simultaneous-frequency core retains a twist. A single-coordinate Kuznetsov-type estimate cannot by this identity be substituted automatically for the required two-coordinate estimate. Exact finite checks: 289 compatible integer parameter tuples and 28,322 exact CRT phase congruences passed; not an asymptotic test.

## 3. Why simple Euclidean recursion is not a closed counting recursion

The determinant \(hQ-ts=a\) suggests reducing t by multiples of Q. But preserving a,b,c (hence Q,s) and t≡1 mod a² requires \(\ell Q\equiv0\bmod a²\) for \(t'=t-\ell Q\), and since (a,Q)=1 this means \(\ell=a² v\). Then \(k'=k-vQ,\ h'=h-a²vs\), so \(m'=ak'-h'=m-vabc\). This is merely the known congruence-period shift; impossible for a positive descending m' when 0<m<abc in the hard region. If one keeps a shifted residue r'=1−ℓQ mod a² instead, it already determines ℓ uniquely modulo a², and on the hard region the quotient ℓ<a². No entropy has been eliminated by discarding the original modulus condition. This is an obstruction to that specific closed-family recursion, not to every possible recurrence.

## 4. Status

Large discriminant square factors, large gcds and heavily ramified Q, some narrow rational strips and short affine cells are now rigorously removable at relevant scales. A generic unramified, almost fundamental, two-coordinate short constraint remains. No all-order shrinkage theorem or limiting exponent proved. Continue seeking cancellation in genuinely joint frequencies and changing moduli, or an independent geometric/number theoretic classification of the generic field fibre.
