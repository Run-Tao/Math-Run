# Full joint qL anchor: additional shared-s and simultaneous product conductor deletions

January 2, 2027. Independently cross-audited working result. This is an exact Fourier coefficient pruning for the independently reviewed full joint qL anchor in the independently reviewed proof record It strengthens the residual high-conductor conditions in the pair and triple signed means, including the actual shared inverse-square s phase on the coprime-s branch. It does not assume independence of the phases or establish cancellation in the remaining very-high-total conductor sector.

## 1. Uniform lattice-sampling principle for a denominator not necessarily dividing qL

Keep the exact smooth combined anchor W=(M/(qL)) Σ_n w_hat(nM/(qL)) e(nr/(qL)), with q=bc,s=b+c, L the local lcm, and all true necessary difference data.
For any auxiliary integer v of polynomial X-height, define raw e_v=v/gcd(v,n). Selecting modes e_v≤F (including n=0) gives absolute coefficient mass at each fixed tuple
    ≪X^ε (M/(qL)+F/v).                              (1)
For each f|v,f≤F, n is a multiple of v/f. The smooth lattice sum on that progression is O(M/(qL)+f/v), independent of whether v divides qL. Summing divisor labels proves (1). This is a pointwise coefficient bound; the exact phase r/(qL), and all other raw conductors, may stay coupled. Unions of any of the stated low sectors cost at most the sum of their absolute bounds. The v choices below have polynomial height and retain the actual q,s,L dependence.

## 2. Pair target: shared-s and combined q*s cutoffs

Use the direct pair reduction of joint-anchor note §6: for fixed r=gcd(a1,a2)<G the necessary full difference count is
    D_pair(r)≪X^ε T(A²+Q)/r³,       T≈A²M/Q,
    L≈A²/r,
    Σ_diff 1/(qL)≪X^ε T(A²+Q)/(Q A²).
The sufficient actual distinct S2 target is S_*=(M/Q)T(A²+Q). Multiplying such a bound by the actual K=M/A neighbor cap and using Codex26 would give the endpoint. This is only the target, not assumed.

Put J=M/B≥1 on the surviving boxes, as verified in the pair transfer. Since s≈C and gcd(q,s)=1, sample (1) first with v=s and F=J r². The total cost of its second term is
    Σ_{r<G} D_pair(r) J r²/C ≪X^ε (M/Q)T(A²+Q)=X^ε S_*,
using the harmonic sum over r. The M/(qL) term is much smaller than S_* by the weighted pair count. Thus all modes with e_s≤J r² are removable, with a cap at s allowed. This holds even if s shares factors with L, and without treating the s phase as separate.

More strongly take v=q s and F=M C r². The coefficient mass from (1) is at most M/(qL)+O(M r²/Q), since q≈Q,s≈C. The same sum over fixed-r data fits S_*. Because gcd(q,s)=1, e_v=e_q e_s exactly, so this gives
    e_q e_s > c M C r²                               (2)
on the remaining modes (a fixed positive cutoff constant is harmless). Since e_q≤q≈Q, it implies e_s≫J r² as well. The projection with v=s is retained only for clarity, not as an extra assumption. If the cutoff reaches all qs then the entire corresponding sector meets the target by (1).

On the coprime-s branch gcd(s,L)=1, the reciprocated joint phase from the joint note §7 has the genuine independent shared modular factor e_s(−n overline(L b²)_s). Its numerator is a unit because b,L are coprime to s. Therefore e_s above is the ACTUAL conductor of this shared phase, not merely a raw Fourier index. Outside this branch e_s remains a raw denominator label; primes shared with L may mix with its local label phases and no unsupported separation is asserted. If s_L is the product of all prime-power parts of s at primes of L and s_perp=s/s_L, then e_{s_perp}≥e_s/s_L, a direct selected consequence whenever that coprime factor is used.

## 3. Simultaneous all-denominator high conductor on the coprime-s branch

If gcd(s,L)=1, the three integers q,L,s are pairwise coprime. Put v=q L s, so
    e_v=e_q e_L e_s.
Choose F a fixed multiple of M A² C, namely H_pair times C with H_pair from the joint note. Then summing (1)'s second term over all relaxed difference tuples gives
    F Σ_diff 1/(q L s)
     ≪ (M A² C)/C · X^ε T(A²+Q)/(Q A²)
     ≪ X^ε S_*.
Thus the joint residual can impose all of
    e_q e_L > H_pair, e_q e_s > M C r²,
    e_q e_L e_s > H_pair C,                          (3)
up to fixed constants, with all exact phase and difference masks retained. The last threshold simultaneously requires the high L-label factors, the q primary raw factor and the true shared s inverse-square factor to be large enough jointly; it is not inferred from a product of separate estimates. At the maximal-G vertex the pair scales are X=Z^99, q=Z^32, L≤Z^26, s=Z^17, M=Z^18, H_pair=Z^44, so the all-denominator cutoff is Z^61. This is stronger than merely requiring e_s>Z^3 and e_q e_L>Z^44 independently.

For general gcd(s,L), one can use v=lcm(qL,s) in (1), but its raw denominator is lcm(e_q e_L,e_s), not their product; with s-overlap varying, (3) is not asserted there. This distinction prevents a false coprime CRT argument.

## 4. Triple analog with determinant content

For the full triple joint anchor, keep true determinant content g=gcd(t12,t13,t23)~D_c. Its reviewed necessary difference bound is
    D_tr(D_c)≪X^ε[A² T²/D_c² + Q T²/(A D_c)].
The target is X/Q². Sampling v=s in (1) allows
    F_s(D_c)= X C/[M²(A⁶/D_c² + A³ Q/D_c)]            (4)
up to fixed constants, provided the cutoff is at least 1 (otherwise there is no nonzero-conductor sector to delete). Indeed F_s/C times the displayed difference count is at most X/Q², using T≈A²M/Q. This is an adaptive necessary-mask reduction, not a bound on that content sector's high modes. If F_s reaches s, its entire Fourier sum is admissible. Sampling v=qs instead gives the stronger combined deletion
    e_q e_s ≤ Q F_s(D_c)
at the same cost, since qs≈Q C; thus the residual has e_q e_s≫Q F_s(D_c). At the maximal-G vertex with generic content D_c=1, F_s has exponent 2 (Z^2); the combined cutoff has exponent 34. These exponents follow directly from (4).

Finally on gcd(s,L)=1, use the weighted reviewed triple difference sum Σ_diff M/L≪X^ε M³(A³/Q²+G/Q). As in the joint anchor note's H_c=X Q/[M²(A³+GQ)], apply (1) with v=q L s and F=H_c C. Then
    F Σ_diff 1/(q L s)
      ≪X^ε H_c (1/Q) M²(A³/Q²+G/Q)
      = O(X^ε X/Q²).
The residual is jointly high e_q e_L e_s>H_c C in addition to the earlier high q/label/content and shared product conditions. At the maximal-G vertex H_c C has exponent 73 (H_c=Z^56, C=Z^17), much stronger than just separate high q and L labels. Again no all-modulus product assertion is made for gcd(s,L)>1.

All low pieces throughout this note are removed by true smooth Fourier coefficient sampling before any signed correlation estimate is attempted. The shared phase in (3)–(4) remains coupled to the true q=bc,s=b+c and local reciprocal/carry phases. Independent internal mathematical audit completed; no generic signed bound or exponent claim.


Independent internal mathematical cross-check completed in full within the stated conditions. No external human review or proof of the global 1/3 endpoint.
