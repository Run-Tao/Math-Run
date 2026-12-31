# Modulated local divisor-window fourth moment after low-rational harmonic subtraction

Research extension of [C3-180](C3-180-restricted-divisor-window-fourth-moment.md). Independent mathematical AI audit and root verification: PASS; external human peer review pending. It gives a uniform local modulated estimate and a square-weighted shifted stationary packet average, but does not assert cancellation between packets.

Let K≥2, a(n)=Σ_{k≈K}1_{k|n}, c=Σ_{k≈K}1/k. Its exact primitive reduced rational Fourier expansion is
    b(n)=a(n)−c=Σ_{2≤d≤2K} (α_d/d) Σ_{h mod d,(h,d)=1} e(hn/d),
    α_d=Σ_{m:dm≈K} 1/m ≪1.
Let L≥√K (fixed constants harmless), of polynomial height, and define b_high by retaining only reduced denominators d>L. The complementary low-rational harmonics (and the constant mean) have thereby been subtracted exactly. For any fixed real modulation θ and integer U≤L, put
    D_high(U,θ;x)=Σ_{l=1}^U b_high(x−l)e(θ l).
Then uniformly in θ and in every integer interval I of length N,
    Σ_{x∈I} max_{1≤U≤L}|D_high(U,θ;x)|⁴
       ≪ε (N+K⁴) K^ε L².
The bound is not a supremum over θ inside the x sum.

## 1. Modulated primitive components and pair expectation

For d>L, the primitive component of D_high is
    F_{d,θ}(x)=(1/d)Σ_{h mod d,(h,d)=1}Σ_{l=1}^U e(θ l)e(h(x−l)/d)
             =Σ_{e|d} μ(d/e)(e/d) ρ_{e,θ}(x),
    ρ_{e,θ}(x)=Σ_{l≤U,e|x−l} e(θl) − (1/e)Σ_{l≤U}e(θl).
The identity is the same Ramanujan-sum expansion as before; the subtracted constants cancel because d>1.

For any θ, if I_e denotes the indicator of the residue interval corresponding to the remainder U mod e, the progression contains at most floor(U/e)+I_e(x) terms. Hence
    |ρ_{e,θ}(x)| ≤ I_e(x)+2U/e.
This elementary bound is uniform even at resonant rational θ.

Write E for full-period average. The joint indicator probability for e1,e2 and g=gcd(e1,e2) is at most (U²+Ug)/(e1 e2) as in the original CRT lemma. On squaring the previous inequality and multiplying,
    E|ρ_{e1,θ}ρ_{e2,θ}|²
        ≪ (U²+Ug)/(e1e2)
           +U³/(e1²e2)+U³/(e1e2²)+U⁴/(e1²e2²).
For the cross terms use E I_e≤U/e. This is valid even when the crude right side exceeds one.

Apply Cauchy to both divisor expansions of F_{d,θ}, then the last bound, with weights (e1/d1)^2(e2/d2)^2. Since gcd(e1,e2)≤gcd(d1,d2), and e_i≤d_i, it gives
    E|F_{d1,θ}F_{d2,θ}|²
      ≪ε K^ε/(d1d2) [
             U²+U gcd(d1,d2)+U³/d1+U³/d2+U⁴/(d1d2)].
Because both d_i>L≥U, the additional modulation terms are O(U²). Consequently the original pair estimate
    E|F_{d1,θ}F_{d2,θ}|² ≪ε K^ε (U²+U gcd(d1,d2))/(d1d2)
holds uniformly on these high reduced denominators.

## 2. Four-denominator energy and maximal bound

Expand |D_high|⁴. The primitive Fourier frequencies remain h/d with gcd(h,d)=1, even though their coefficients are twisted. Thus a contributing tuple of d_i still has each prime's maximal valuation attained at least twice. Apply the canonical prime-level decomposition d_i=prod_{I∋i}q_I, |I|≥2, from the unmodulated local theorem.

The matching argument is unchanged: avoid pair-only q_{ij}>sqrt(2K), which form a forbidden matching. The chosen two pairs have gcd at most sqrt(2K) times their triple/quad factors. Cauchy–Schwarz with the preceding pair moment gives a bound K^ε(U²+U√K)/prod_I q_I for each admissible denominator tuple: triple/quad numerator powers cancel exactly as before. Sum the eleven q_I factors harmonically and α_d≪1. Therefore
    E |D_high(U,θ)|⁴≪ε K^ε (U²+U√K)
uniformly in θ.

The frequencies of D_high² still have reduced denominators ≤(2K)². The additive large sieve gives the finite interval bound (N+K⁴) times this exact full-period fourth average. Finally binary decomposition of a prefix length U≤L into aligned dyadic subintervals produces translated D_high(V,θ;x−jV) multiplied by e(θ jV), of modulus one; the original maximal-window argument applies verbatim (if L not integer take floor, and for the decomposition use the next dyadic length with only subintervals of lengths ≤L). The logarithmic factor is absorbed in K^ε. This proves the stated bound.

A smooth bounded-variation localized weight can be inserted by Abel summation, provided its support is in a fixed O(L) window around the center (or fixed translate), adjusting the high-denominator cutoff to that maximal window length. Its supnorm plus total variation multiplies the local maximal discrepancy bound. Arbitrary center-dependent far offsets are not covered.

## 3. Shifted stationary-center fourth average

In the weighted root B-process, rational shifts θ=h/d modify the stationary center to
    x_{m−θ}(ω)=ω²/[4(m−θ)²],
with m≈A, θ taken modulo 1, ω≈H=A√N, and x≈N on the stationary support. Its derivative is comparable to N/H, so dω/dx≈H/N uniformly. Taking a local chirp weight of bounded variation on the stationary window L≈sqrt(N/A)≥sqrt(K), the previous theorem bounds the fourth average of the modulated high-denominator discrepancy at each such center by
    ≪ε H (1+K⁴/N) K^ε L²
(after covering the real center by its floor; shifts by O(L) fit the maximal window bound).

For the original reduced rational twists, their coefficients γ_θ=α_d/d satisfy Σ_θ|γ_θ|²≪log(2K), since there are ≤d primitive numerators for each d. Therefore summing this center estimate over m≈A and over θ with square weights |γ_θ|² yields
    ≪ε A H (1+K⁴/N) K^ε L²,
absorbing the logarithm. This is a local stationary-packet fourth-average result with no K² loss from simply counting rational shifts.

## 4. Limitations

The low-denominator rational harmonics d≤L were subtracted in the pointwise-uniform modulation result. Their global oscillatory contribution is not estimated here. Also the uniform result is for each fixed θ, not a center-dependent supremum over all θ: only the square-weighted sum in Section 3 is claimed. No step justifies summing the complex stationary packets over m,θ with diagonal fourth-moment loss. Their coefficients can vary on a much shorter ω-scale than H; taking absolute values or applying an arbitrary reverse square-function bound would lose the needed estimate.

Thus the note extends the genuine local arithmetic input to rational modulations and shifted centers, but does not prove the diagonal high-frequency root moment for restricted divisor weights or the C3 endpoint.

## 5. Smaller subtraction: only nearest resonant low harmonics

For a fixed modulation θ one can improve the scope: instead of removing every reduced harmonic of denominator d≤L, remove only those primitive h/d with circular distance
    ||θ−h/d|| < 1/sqrt(L d),   d≤L.
There are O(1) such labels per denominator, fewer than all the low-denominator harmonics. The subtraction set depends on θ and L but not on the prefix length U≤L.

For d≤L, consider the remaining primitive component
    F_rem(d,θ;x)=(1/d) Σ_{h primitive, not removed} W_U(θ−h/d)e(hx/d),
    W_U(β)=Σ_{l=1}^U e(βl).
The geometric sum bound is |W_U(β)|≪min(U,1/||β||). All but the O(1) harmonics closest to θ on the 1/d grid therefore have total contribution O(log(2d)) after division by d, by the harmonic series of distances. Any remaining closest harmonic has coefficient at most 1/(d·1/sqrt(Ld))=sqrt(L/d). Since d≤L, this gives uniformly
    sup_x |F_rem(d,θ;x)|≪log(2K) sqrt(L/d).
The factor α_d≪1 is harmless.

For a nonzero full-period expectation of four such components (with conjugations as appropriate), the primitive denominator tuple is again admissible: each prime maximum is attained at least twice. Bound the expectation by the product of the displayed supnorms, hence by O(log(2K)^4 L²/sqrt(d1 d2 d3 d4)). In the prime-level factorization, (d1 d2 d3 d4)^(-1/2)=prod q_I^(-|I|/2), whose sum is polylogarithmic because every |I|≥2. Thus the entire remaining low-denominator part has full-period fourth average ≪ε K^ε L². Combine by Minkowski with the high-denominator part from Sections 1–2.

The finite large sieve and maximal dyadic-window argument are unchanged, since only a fixed subset of primitive frequencies is removed for each θ,L, and the bounds hold uniformly for all U≤L. This proves the same modulated local maximal fourth-moment theorem after subtracting just these nearest resonant rational harmonics. By Farey spacing, in a dyadic range d≈D≤L the number of removed reduced labels is O(1+D^(3/2)/sqrt L), since they lie in a circular interval of width O(1/sqrt(LD)) with spacing ≫D^(-2). In particular there are O(1) such labels per dyadic range D≪L^(1/3).

The remaining oscillatory transfer still requires control of the subtracted structured resonances and cross-window phases. No such bound is claimed.


Independent mathematical AI audit: PASS for this narrower resonant subtraction.
