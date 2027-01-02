# Actual full h=0 factorial covariance: high shared q-gcd closed by physical translation population

January 2, 2027. New positive branch, specifically the factorial off-diagonal collision count of ACTUAL FULL pairs across physical rows. It does not bound the enlarged collision energy of every nonzero residue h, and it is not a global endpoint. At cap X=Z^99, A=Z^13,B=Z^15,C=Z^17,M=Z^18,Q=Z^32,T=Z^12. The target direct pair count is Z^{34+o(1)}; the corresponding sufficient actual full off-factorial covariance bound is Z^{42+o(1)}.

## 1. Why true h=0 off covariance suffices, and divisor recovery at large g

For each ordered distinct a-label pair, let n_{a_1,a_2} be its number of actual full physical rows (b,c) with original masks. Then
\[
 \sum_{a_1,a_2} n_{a_1,a_2}
 \ll A^2+A\left(\sum_{a_1,a_2}n_{a_1,a_2}(n_{a_1,a_2}-1)\right)^{1/2}.
\]
Indeed n≤1+sqrt(n(n−1)) and Cauchy. Thus it suffices to bound the off counts of actual full h=0 pairs; a bound on the larger weak same-h factorial count is stronger than needed. This proposal targets only full off counts, retaining both full equations at each physical row, not the weak relaxation.

Take distinct ordered physical rows q=bc,s=b+c and q'=b'c',s'=b'+c', with b,c and b',c' coprime, all a labels units q q'. Put g=gcd(q,q'). The true full lifts are in the original positive M-windows, and
\[
 m_i\equiv-\bar a_{i,q}-\bar s_q\pmod q,\qquad
 m_i'\equiv-\bar a_{i,q'}-\bar s'_{q'}\pmod {q'} .
\]
Consequently for any shared actual label, \(H_i=m_i-m_i'\equiv\bar s'_g-\bar s_g\pmod g\). If \(g\gg M\) with a strict power margin, then the original length-M windows force the same unique integer H for ALL shared labels. The full k integrality gives \(a_i\mid qm_i+s\) and \(a_i\mid q'm_i'+s'\). Subtracting after scaling gives
\[
 \boxed{a_i\mid F_H:=qq'H+q's-q s'.}                         \tag{1}
\]
This is a nonzero integer of polynomial height for distinct physical rows. If H≠0, \(qq'|H|\ge qq'\asymp Q^2\) whereas \(|q's-qs'|\ll QC=o(Q^2)\) at cap. If H=0, F_H=0 implies \(s/q=s'/q'\), and both are reduced fractions since gcd(s,q)=gcd(s',q')=1, hence q=q',s=s'. The ordered positive coprime physical factors are uniquely recovered as the roots of x²-sx+q, so the rows would coincide. No extra assumption of primes or coprimality between cross factors is needed.

The divisor bound now gives X^{o(1)} possible labels and hence X^{o(1)} ordered label pairs per fixed distinct physical sample pair satisfying the translation condition \(\bar s'_g-\bar s_g\) has a representative in the signed original H interval. We may overcount this condition by |H|≲M. For g~G, the elementary sample-pair count is \(\ll X^{o(1)}Q^2/G\) (fix q,q' multiples of g of size Q, sum g, divisor-many physical factorizations). This already closes all G≥Z^{22}.

## 2. Exact physical gcd-split factor population

We improve the remaining G between Z^20 and Z^22, always G≫M. Fix g~G. For the first physical row split g=d e according to the actual pairwise coprime factors b,c: each prime power of g lies wholly in exactly one of b,c, so gcd(d,e)=1. Write b=d B_0,c=e C_0. Then B_0,C_0 are positive integer cofactors in intervals of sizes \(H_b=B/d,H_c=C/e\) up to fixed factors, and satisfy gcd(B_0,e)=gcd(C_0,d)=1. Similarly split g=d'e', b'=d'B_0',c'=e'C_0'. There are divisor-many choices of both splits. We may drop any further gcd(B_0,C_0) conditions and any requirement that the actual common gcd be exactly g, as a positive enlargement; the displayed cross units are kept and ensure gcd(s,g)=gcd(s',g)=1. We only consider occupied cofactor intervals, so their nominal sizes are bounded below by a positive constant. In particular
\[
 H_bH_c\asymp Q/g,\qquad
 H_b/e=B/g=o(1),\quad H_c/d=C/g=o(1)
\]
on the cap ranges.

Since \(s=d B_0+e C_0\), exact CRT gives
\[
 e_g(n\bar s_g)
  =e_e(n\bar d_e^2\overline{B_0}_e)
      e_d(n\bar e_d^2\overline{C_0}_d).                       \tag{2}
\]
This follows by reducing s mod e and d and applying the CRT cross coefficients a second time. The local coefficients are units. Therefore the sum over the actual enlarged split rectangle factors as
\(S_{d,e}(n)=S_{B_0,e}(n\bar d_e^2)S_{C_0,d}(n\bar e_d^2)\),
where \(S_{I,m}(\lambda)=\sum_{x\in I,(x,m)=1}e_m(\lambda\bar x_m)\). The remaining physical product structure is retained in the exact split variables; no random residue assumption.

Use a fixed nonnegative smooth compactly supported majorant w of the signed H window normalized by M. The translation condition is bounded by the exact Poisson count
\[
 \frac{M}{g}\sum_{n\in\mathbb Z}\widehat w(nM/g)
              S_{d',e'}(n)\overline{S_{d,e}(n)}.              \tag{3}
\]
The left hand side in the original primal representation is a positive enlarged sample count (possibly including repeated or identical rows, harmless for bounding the desired distinct subset). Equation (3) is exact for the enlarged split rectangles. The true original distinct rows then receive the divisor-many label bound from §1; we do not apply that bound to identical rows.

The harmonic scale is \(N=g/M\asymp G/M\), which is ≳Z² on the indicated range. The zero mode per g and split pair is \(\ll (M/g)(Q/g)^2\). Summing all \(g\asymp G\) and their divisor-many splits gives
\[
 \ll X^{o(1)} Q^2 M/G^2.                                    \tag{4}
\]

## 3. Two elementary mean estimates for the nonzero harmonics

### 3a. Complete inverse-sum bound and gcd averaging

For an interval of size H at positive x~H shorter than the modulus m (up to the fixed dyadic factors), complete the inverse sum in the x-variable and apply the ordinary composite-modulus Kloosterman Weil bound:
\[
 |S_{I,m}(n\alpha)|\ll X^{o(1)}\min(H,\sqrt{m\,\gcd(n,m)})
 \quad ((\alpha,m)=1).
\]
The usual factor from Fourier completion is logarithmic and absorbed. The statement includes m=1 as a trivial constant-sized case; at these high-g scales both actual local moduli are large since d≤O(B),e≤O(C), de≫B,C. It requires no squarefreeness of m. Thus each row factor in (3) has magnitude \(\ll X^{o(1)}\sqrt{g\,\gcd(n,g)}\) for n≠0. The product of two rows is bounded by \(X^{o(1)}g\,\gcd(n,g)\). The exact nonzero smooth progression sum satisfies, for any fixed large j,
\[
 \frac1N\sum_{n\ne0}\gcd(n,g)(1+|n|/N)^{-j}
 \ll\sum_{d_0\mid g}\varphi(d_0)/d_0\ll X^{o(1)}.
\]
Indeed expand gcd by Euler phi, and for each nonzero progression d_0, the Schwartz sum is \(O(N/d_0)\), including d_0>N by rapid decay, with no +1 for n=0. Hence the nonzero error per g is \(\ll X^{o(1)}g\); summed G gives
\[
 \ll X^{o(1)}G^2.                                           \tag{5}
\]
The same argument bounds the weighted normalized mean of \(\sqrt{\gcd(n,m)}\) by X^{o(1)} for m|g.

### 3b. General unit-coefficient inverse spacing and weighted L²

For completeness the earlier short modular inverse spacing lemma works verbatim for ANY fixed unit \(\alpha\bmod m\) and positive x in an interval at scale H<m. For \(1\le N_0<m^2\) (our application N_0=N much smaller than the square of every local modulus), take arbitrary interval of residues \(\alpha \bar x_m/m\) on the circle of length \(O(1/N_0)\). Choose a Dirichlet approximation to its center by denominator \(1\le h\lesssim\sqrt{N_0}<m\) (at the stated scales these strict constants hold). Represent y=\(\alpha\bar x_m\bmod m\) in the interval, allowing a constant number of wraps when necessary. Then there is a fixed integer k from the center approximation such that the integer \(z=h y-km\) satisfies \(|z|\ll m/\sqrt{N_0}\). Since \(xy\equiv\alpha\pmod m\),
\[
 x z=h\alpha+m j_0.
\]
The range of j_0 has length \(O(H/\sqrt{N_0})\) (offset by \(-h\alpha/m\)); the integer on the right is nonzero because \(\alpha\) is a unit and 0<h<m. Each j_0 gives divisor-many signed possibilities x,z; y determined for fixed x. Hence occupancy \(\ll X^{o(1)}(1+H/\sqrt{N_0})\). The proof works for composite m, arbitrary unit α and actual shifted center, and invokes only polynomial height. If the interval wraps, split it into at most two, keeping the same estimate.

Poisson/Schwartz decay for the n-sum now yields the weighted second moment (e.g. majorize rapid decay by a sum of nonnegative smooth dyadic n cutoffs at scales 2^j N_0; alternatively standard interval-spacing large sieve)
\[
 \sum_n (1+|n|/N_0)^{-j_1}|S_{I,m}(n\alpha)|^2
 \ll X^{o(1)} N_0 H (1+H/\sqrt{N_0}),                       \tag{6}
\]
for fixed sufficiently large j_1. One may prove directly with a nonnegative smooth frequency majorant whose inverse transform has rapid decay, grouping pair distances in bins of width 1/N_0; the occupancy bound above is applied at that fixed width, so no extension beyond the stated range is needed. Include n=0 in this L² upper bound. All bounds hold on the enlarged physical split intervals with the explicit unit coefficients in (2).

Suppose a split row is balanced, in the precise sense \(H_b,H_c\ge\sqrt N\), allowing fixed-factor constants. Cauchy in n and (6) for its two cofactor factors give
\[
 \frac1N\sum_n(1+|n|/N)^{-j}|S_{d,e}(n)|
 \ll X^{o(1)} H_b H_c/\sqrt N
 \asymp X^{o(1)}(Q/g)/\sqrt N.
\]
Take the other row trivially \(|S_{d',e'}(n)|\ll Q/g\). Thus summed over g~G, a balanced row contribution to the nonzero error is
\[
 \ll X^{o(1)} Q^2/(G\sqrt{G/M}).                            \tag{7}
\]
This bound is valid if either row is balanced, regardless of the other.

If a row instead has one small cofactor, say \(H_b=B/d<\sqrt N\), take that factor trivially and the other by Weil at its actual modulus d. Its normalized mean magnitude is
\[
 \ll X^{o(1)} H_b\sqrt d
       =X^{o(1)}\sqrt{B H_b}\ll X^{o(1)} \sqrt B\, N^{1/4},
\]
using the nonzero gcd average of §3a. If \(H_c=C/e<\sqrt N\), the analogous bound is \(\sqrt C\,N^{1/4}\). Take the larger \(\sqrt C\) and take the other row trivially Q/g. Summing over g gives this alternative nonzero error
\[
 \ll X^{o(1)} Q\sqrt C\,(G/M)^{1/4}.                         \tag{8}
\]
No assumption that both split rows are balanced; if neither is balanced, (8) applies to one of them. Smooth Fourier weights in (3) are dominated by the fixed rapid-decay weights in these means. All complete sums, L² estimates, and gcd averages are on the actual split factors; no assertion of independent inverse-square phases.

## 4. Cap ledger and exact scope

Write G=Z^gamma up to fixed dyadic constants. For 20≤gamma≤21, (4) has exponent 82−2 gamma≤42, and (5) has exponent 2 gamma≤42. Thus every such physical translation-population dyad contributes ≤Z^{42+o(1)}.

For 21≤gamma≤22, the zero term is again ≤Z^42. The balanced estimate (7) is Z^{73−1.5 gamma}≤Z^{41.5}; the imbalanced estimate (8) is Z^{40.5+(gamma−18)/4}≤Z^{41.5}. These are strict power margins. For gamma≥22, use the elementary sample-pair count from §1 at Z^{64−gamma}≤Z^42. Sum the O(log X) dyads.

Multiplying by the divisor-many shared full labels from (1) proves the actual full distinct-row factorial covariance bound
\[
 \boxed{\sum_{\substack{\text{distinct physical rows}\\
                         (q,q')\gtrsim Q/T}}
         \#\{\text{ordered distinct shared ACTUAL FULL a labels}\}
        \ll X^\epsilon Z^{42}.}
\]
Here the notation counts pairs of shared labels, not just labels; both are divisor-many per sample pair. At cap Q/T=Z^20. The threshold is a fixed constant times Q/T; constant-factor dyadic boundaries do not affect the epsilon exponent. No primality of a,b,c or cross-coprimality is required beyond the actual units a_i⊥q q′ and coprime physical b,c within each sample. The proof permits all mutual gcds of the a labels.

In particular on the coprime-label exact weak-residue chart, the entire actual same-w branch \(qt=q't'\ne0\) has g≳Q/T and is now controlled for h=0, even when the first physical cross-plane coefficient C is nonzero. This complements the larger weak C=0 deletion and the same-q cases. It is NOT a bound on weak same-h collisions with h≠0 and does not control generic g below Z^20. Nor does a bound on this subset alone imply the full factorial estimate or global C3 endpoint.

Independent mathematical AI cross-check passed Sections 1–4, including the signed H uniqueness, nonzero divisor anchor, exact physical Fourier decomposition, general-unit weighted inverse spacing, and all cap ranges. No bound on the other weak residues or external peer review is claimed.