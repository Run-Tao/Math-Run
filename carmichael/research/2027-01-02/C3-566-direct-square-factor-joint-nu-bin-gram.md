# Direct square-factor carrier: genuine two-factor high-digit bin bound and signed ν Gram gain

January 2, 2027. New unconditional bound on the original separated-window single-row square-factor projection C3-550 double nonzero harmonic, preserving its actual j,ν weights and coprime masks. At the cap p=A gives signed Z4 contraction, raw Z45→Z41. This does not reach Z33; no multiplication with the independent Geometry q0-differencing contraction.

Use the C3-550 notation: p is the squared physical factor, q0 its companion, r the remaining label, dyadic scales P_s,Q0,R, with q=p q0 and M≪q,K≪p. Let J=P_s Q0/M, N=P_s/K. Work in strict-margin boxes where M/(P_s K)≲1 and N max(R,Q0)/P_s² is polynomially small, as at the cap for p=A. The all-composite argument below also handles short factor lengths below p.

The phase (4) of C3-550 is
\[
 e_q(j[\bar r+\bar s])\,e_{p^2}(\nu G_p(r,q_0)),\quad
 G_p(r,q_0)=\bar r+\overline{q_0}
 -p(\bar r^2+\overline{q_0}^{\,2}+\bar r\overline{q_0})\pmod{p^2}.
\]
Here s=q0+p, as in C3-550. Inverses are on genuine units. All phase factors involving j are independent of ν.

## 1. Smooth high-digit ℓ² estimate, no multiplicity loss

First count positive frequency-bin occupancy for the pair r,q0 over the full actual dyadic intervals, with units to p. For this *positive enlargement only* one may drop the cross gcd(r,q0)=1 and any primality masks. Cover the original intervals by fixed bounded nonnegative smooth majorants W_R,W_Q. Keep the p-unit masks exactly.

For a fixed nonzero ν and g=gcd(ν,p), write r=r0+p i with 1≤r0<p a unit, x=\bar r0 mod p. The one-coordinate phase e_{p²}(ν[\bar r−p\bar r²]) has exact high-lift dependence e_p(−ν x² i), since
\[
 \bar r\equiv\bar r_0-p i\bar r_0^2\pmod{p^2}.
\]
All remaining factors on the base r0 have absolute value one. When I=R/p≥1, the smooth lift sum S_x obeys
\[
 |S_x|\ll_L I(1+I\|\nu x^2/p\|)^{-L}
\]
by ordinary Poisson in i (the offset r0 affects only a unit phase and bounded translated smooth weight). This is uniform in the base residue and p. For m=p/g, the residues ν x²/p reduce to unit square classes modulo m with an invertible coefficient. Each unit residue modulo m has O(X^ε) square roots (all composite m, including the bounded 2-adic multiplicity), and at most g lifts to x modulo p. Thus any bin of width 1/I has at most X^ε g(1+m/I) roots x, and summing the decaying kernel gives
\[
 \sum_{x\bmod p}^{*}|S_x|^2
 \ll_\epsilon X^\epsilon(p I+g I^2)
 =X^\epsilon R(1+g R/p^2). \tag{1}
\]
When R<p, each class contributes O(1) physical r; direct squared multiplicity bound O(R) is stronger and still implies (1) in its right-hand formulation. The same proof for q0 gives Q0(1+g Q0/p²).

The remaining coupled p-low phase is e_p(−ν xy). Its operator norm on the two residue arrays is exactly at most sqrt(p g) by ordinary composite-ring Fourier orthogonality. Hence the full separate-smooth positive-enlargement exponential sum in G is bounded by
\[
 \left|\sum_{r,q_0}^{(r q_0,p)=1}W_R(r)W_Q(q_0)
       e_{p^2}(\nu G_p(r,q_0))\right|
 \ll_\epsilon X^\epsilon
 \sqrt{p g R Q_0(1+g R/p^2)(1+g Q_0/p^2)}. \tag{2}
\]
This uses the true smooth high-lift sums in both factors, not arbitrary bounded weights of high digits. The subsequent Gram estimate allows arbitrary original physical masks because (2) is applied only to an enlarged positive bin count.

## 2. Uniform positive bin occupancy, all composite p

For any circular center θ, let B_p(θ) count the actual (r,q0) pairs with ||G_p(r,q0)/p²−θ||≤1/N. Use a fixed compact nonnegative smooth majorant ψ on a unit interval enlarged to include the bin and periodize ψ(N(x−θ)). Its finite Fourier expansion as an ordinary periodic smooth function has coefficients N⁻¹ \hat ψ(ν/N)e(−νθ). The ν=0 term costs O(R Q0/N). Nonzero frequencies may be restricted to |ν|≤X^ε N with rapidly decaying tails.

Under the stated strict side condition, g≤|ν| makes both extra factors in (2) bounded. Moreover for nonzero signed ν in any padded short interval,
\[
 \sum_{0<|\nu|\le V}\sqrt{(\nu,p)}
 \le 2\sum_{d\mid p}\sqrt d\,\lfloor V/d\rfloor
 \ll V X^\epsilon.
\]
No +1 is inserted for nonzero multiples, and this bound also handles dyadic smooth tails. Thus
\[
 \boxed{\sup_\theta B_p(\theta)
 \ll_\epsilon X^\epsilon \left(\frac{R Q_0}{N}
                  +\sqrt{p R Q_0}\right).} \tag{3}
\]
This is a bound for the *actual smooth physical interval population* of G values after positive enlargement, not for abstract residue arrays or freely varied low bases. No independence from the j-phase is asserted. At cap p=A, RQ0=Z32, N=Z8, p=Z13, so the right side is Z24+Z22.5, i.e. Z24.

## 3. Actual weighted ν Gram with all j carrier and gcd masks

Fix p and j. In the original projected high sum, keep the actual factor weights and 1/q0 normalization (scale it by Q0 into a bounded coefficient). The signed sum over r,q0 at given ν is of the form
\[
 S_{p,j}(\nu)=\sum_{r,q_0} A_{p,j}(r,q_0)
 B_{p,j,r,q_0}(\nu/N)e_{p^2}(\nu G_p(r,q_0)).
\]
Here the entire original e_q(j[\bar r+\bar s]) belongs to A, which can be arbitrary bounded complex coefficients and preserves all original physical pairwise gcd/primality masks. B is the true joint smooth Fourier weight \hat w(−M j/(p q0)−Mν/p²)\hat v(Kν/p) from C3-550, including harmless fixed smooth cutoff extensions; aliases are negligible. Its derivatives in ν/N are uniformly Schwartz on p,q0 dyads because M/(pK)≲1. It also decays in |j|/J jointly with ν/N: the shift Mν/p² is O(|ν|/N), so the product of the two Schwartz factors gives any needed decay in both normalized variables. The real q0-dependent phases from an alternative reciprocal chart need not be introduced; the direct phase above suffices.

Expand the ν ℓ² norm and apply ordinary Poisson to each smooth product B_i \bar B_{i′}. The kernel is bounded by
\[
 X^\epsilon N(1+N\|G_i/p²-G_{i′}/p²\|)^{-L}
\]
with additional arbitrary j/J decay if desired. By (3), each row's absolute kernel mass over the enlarged positive physical population is at most X^ε N B_occ, where B_occ denotes the right side of (3), using successive circular bins and summable decay. This is valid even if the actual A masks are sparse or irregular. Therefore
\[
 \sum_{\nu\in\mathbf Z}|S_{p,j}(\nu)|^2
 \ll_\epsilon X^\epsilon N R Q_0 B_{\rm occ}.
\]
Restrict to the padded central |ν|≤X^ε N by positivity of the ℓ² norm (including ν=0 does not invalidate the upper bound); Cauchy, with rapid tails outside, now gives the genuine signed ν-average
\[
 \sum_{\nu\ne0}|S_{p,j}(\nu)|
 \ll_\epsilon X^\epsilon N\sqrt{R Q_0 B_{\rm occ}}. \tag{4}
\]
No independent estimate on the moving j carrier was used or needed. Sum over actual j harmonic length J and p dyad length P_s, with outer normalization MK/(Q0 P_s²). The resulting double-nonzero term is
\[
 \ll_\epsilon X^\epsilon
 \frac{M K}{Q_0P_s^2}\,P_s J N\sqrt{R Q_0 B_{\rm occ}}
 =X^\epsilon P_s\sqrt{R Q_0 B_{\rm occ}}. \tag{5}
\]

At cap p=A, r=B,q0=C or swapped, the bound is Z13·sqrt(Z32 Z24)=Z41, a genuine Z4 gain from raw normalized Z45. The side margins are strict: N max(R,Q0)/p²=Z^(8+17−26)=Z^-1, and M/(pK)≈1. With p=B or C, the same literal formula gives Z41.25 or Z42.25 at the cap. For adjacent boxes keep the displayed scales and check side conditions, not just exponents.

The remaining eight powers at p=A are substantial. Starting the same Gram argument with **joint** (j,ν) bin occupancy would require a bound on the actual pair of frequency centers (bar r+bar s)/q and G/p², not a product of the separate one-coordinate counts. In particular (3) cannot be multiplied with a fixed-j or shifted-inverse bound, nor with Geometry's separately derived Z4 q0-differencing contraction. This is a genuine new signed slice on the full smooth separated-window projection, but no endpoint or global uniform-neighborhood result.

Independent mathematical AI cross-check passed the stated scope.

Independent mathematical AI cross-check passed Sections 1–3, including actual ν-smooth Gram row and composite norm, and normalization. This is distinct from but weaker than the audited largest-square joint-divisor contraction C3-562; the gains are not independent or stackable. No global endpoint or external peer review.
