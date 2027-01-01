# Dense real gap-modulation average gives a diagonal mixed fourth on true small gap dyads

January 1, 2027. This is a structural improvement on the generic product fourth obstruction in the smooth global base-gap stationary chart. It uses the actual continuous gap-cutoff Fourier variable, combined with Parseval on the existing discrete Fourier coefficients. No product pulse-width estimate is needed. The high product scale is reached for sufficiently small gaps at balance; the generic large-gap sector remains open.

## 1. Two-coordinate near spacing for ordinary square roots

Let n_i be positive integers in fixed comparable intervals n_i≈N, with N,A growing by powers of the ambient X. For H≥1 and 1≤U≤A, define the simultaneous constraints
    |sqrt(n1)+sqrt(n2)−sqrt(n3)−sqrt(n4)| ≤ C U/(A sqrt N),
    |n1+n2−n3−n4| ≤ C H.                                  (1)
We prove uniformly
    # (1) ≪_eps X^eps [ N² + N H² + U N² H/A ].             (2)
All weights with absolute value X^eps may subsequently be inserted. This is a count of actual integer root labels, not a heuristic joint-spacing assumption.

Order the labels within each pair (constant multiplicity), and put
    s=n1+n2, d=n2−n1≥0, s′=n3+n4, d′=n4−n3≥0,
    F=(sqrt n1+sqrt n2)^2=s+sqrt(s²−d²),
    F′=(sqrt n3+sqrt n4)^2.
Then F,F′≈N, and the first constraint gives |F′−F|≪U/A. The exact identities
    d²=2Fs−F²,    d′²=2F′s′−F′²
imply, with h=s′−s,
    J:=d′²−d²=2F h+O(N U/A).                              (3)

If h=0 then |J|≪N U/A. The case J=0 forces d′=d, giving at most O(N²) choices for s,d. For each NONZERO integer J in the indicated range its difference-of-squares equation has divisor-many signed factor pairs
    (d′−d)(d′+d)=J
and hence divisor-many possible d,d′. Multiplying by O(N) choices for s gives O_eps(X^eps U N²/A). This uses no additive +1 for the count of nonzero J if the allowed range is below one. Since U≤A, it is absorbed in the first term of (2).

If h≠0, fix the signed integer h and the nonnegative pair d,d′. Because U≤A and |h|≥1, (3) requires |J|≪N|h|. There are ≪_eps X^eps N|h| possible pairs d,d′: each nonzero J permits divisor-many, and J=0 contributes O(N), which is also absorbed. Again by (3), F is restricted to an interval of length O(N U/(A|h|)) around J/(2h). The exact relation
    s=(F²+d²)/(2F)
has uniformly bounded derivative in F on the comparable range F≈N (d≲N), so s has at most O(1+N U/(A|h|)) integer possibilities. Once s,d,h,d′ are fixed, the four original labels are uniquely recovered if the parity conditions permit them. Thus each h costs
    ≪_eps X^eps (N|h|+U N²/A).
Summing 0<|h|≤C H proves (2). No squarefree-class restrictions or positivity of the resulting phase integrals are required.

## 2. Continuous real modulation average

Let a_n be arbitrary fixed complex coefficients with |a_n|≪_eps X^eps, supported n≈N, and let a fixed smooth compact cutoff select τ≈1 (either sign). Set
    F_m(τ)=sum_n a_n e( ± A sqrt N τ sqrt n + m n/N ).
For every real interval I of length V≥1, with V polynomially bounded, uniformly in its center,
    (1/V) integral_{m∈I} ||F_m||_{L4(dτ)}^4 dm
       ≪_eps X^eps N² [1+N/V²+N/(A V)]                   (4)
when V≤N; for V>N the same diagonal order follows by taking H=max(1,N/V), or by subdivision.

Indeed majorize the τ and m intervals by fixed smooth nonnegative cutoffs, the latter rescaled by V and translated to the actual center. Expanding the fourth power, Fourier integration by parts yields, after division by V, a kernel bounded by
    C_J(1+A sqrt N |sqrt n1+sqrt n2−sqrt n3−sqrt n4|)^(-J)
        (1+(V/N)|n1+n2−n3−n4|)^(-J).
The m integration is CONTINUOUS REAL and therefore NO alias modulo N occurs. Translation of I contributes only a unit-modulus factor. The product coefficients are bounded absolutely. Sum dyadic root-width U and additive-width R H, H=max(1,N/V), using (2) for U≤A. In that range the bound is X^eps[N²+N R² H²+ U N² R H/A]. The dyadic kernel decay sums it to X^eps[N²+N H²+N²H/A]. The U>A tails are negligible by increasing J and using the polynomial bound N⁴ and the power growth of A. All constants are uniform in the interval center. This proves (4).

In particular the genuine actual product-root fourth is diagonal on average as soon as
    V≳max(sqrt N, N/A).                                   (5)
The statement is an averaged estimate, not a pointwise bound on F_m for arbitrary m. The following transfer is needed to use it in the actual global coefficient separation.

## 3. Exact C3-377 global Fourier modes and the dense real variable

Use the canonical global base-gap chart C3-377 with
    U_outer=tBH, N=U_outer K,  y=N/A,
    G=|a−a′|, e_0=G/A, L=N e_0, D=ρ^(-1),
    P′=Nρ², P≈C_0 B Kρ².
All denominators and root labels are the true labels of the independently reviewed self-dual main phase. We work only in its genuine high product range y≫D X^ζ and positive ordered gap scale L≫1, with previously controlled terms kept separate.

Its seven compact normalized coordinates are (ν_1,η_1) for the product pair, (ν_2,η_2) for the ordinary pair, τ, k_1/K,k_2/K. Here ν_1=N_2/N, η_1=(N_1−N_2)/L, and analogously for the ordinary pair. The smooth coefficient on the enlarged compact domain has bounded size, first-five derivative scale D, and last-two derivative scale one at fixed products, by the verified C3-377 weight analysis.

Use exactly that note's periodic Fourier expansion on a fixed enlarged compact box. Its coefficient vector c_mu satisfies
    sum_mu |c_mu|² ≪1
by Parseval and the bounded support/size. Restrict the first five integer indices to |μ|≤M=D X^ζ and the last two to X^ζ; arbitrary far tails are power-small by the already verified derivative bounds, even against the polynomial number of root labels and their trivial bounds. All smooth individual cutoffs remain. Harmless box-normalization constants in frequency labels can be fixed consistently (using a fixed spacing instead of integer one changes no constants below). In particular we do NOT posit arbitrary pointwise coefficient decay among the retained modes beyond this L² norm.

As in C3-377, remove each normalized gap cutoff by exact ordinary Fourier inversion
    χ((N_1−N_2)/L)
       =∫ χ_hat(s) e(s(N_1−N_2)/L) ds .
The two gap integrals are independent scalar real variables. Their absolute weights are fixed Schwartz functions of bounded L1 norm. We may truncate |s|≤S=X^ζ with arbitrarily small absolute tails. The product-pair phases then have EXACT real modulations
    m_1=(μ_eta1+s_1)/e_0,
    m_2=μ_nu1−(μ_eta1+s_1)/e_0.                            (6)
The ordinary pair has the analogous independently coupled real variable s_2. In particular it is not legitimate to regard the actual μ_eta1 discrete modes alone as a dense modulation interval; the CONTINUOUS integral s_1 is essential.

The product root coefficients a_n in each separated factor, for fixed short-factor Fourier modes μ_k1, μ_k2 and fixed individual normalized cutoffs, depend only on true factorization labels and bounded weights. They are X^eps-bounded by the divisor bound, and importantly independent of μ_eta1 and s_1 except for the modulation (6). We absorb any conjugated root sign into the ± sign in §2. The two ordinary root factors have the already independently reviewed UNIFORM shifted reciprocal fourth bound X^eps N² on this high range, even for real |m|≲M/e_0: indeed |m|/N=o(1) since e_0≥1/A and y≫M. This uses the uniform common-real-shift theorem, not the old tolerance-widening loss. Their two L4 norms therefore have product O_eps(X^eps N), uniformly in their own gap-integral variable. The τ Fourier mode has modulus one throughout.

## 4. Weighted transfer of the average using the actual coefficient L² norm

Let L_1(m),L_2(m) denote the τ-L4 norms of the two actual product-root factors with fixed remaining modes (especially their respective short-factor modes). Apply ordinary mixed Hölder in τ to the EXACT separated linear phase. Interchange the absolutely convergent two Fourier inversion integrals and the finite retained mode sum. The ordinary pair uniformly costs X^eps N and its gap integral costs only the fixed transform L1 norm. Thus apart from the already known common self-dual amplitude, the remaining mixed main quantity is bounded by
    X^eps N sum_mu |c_mu| I_mu,
where
    I_mu=∫_{|s|≤S} |χ_hat(s)| L_1((μ_eta1+s)/e_0)
                       L_2(μ_nu1−(μ_eta1+s)/e_0) ds .      (7)
This is precisely the original gap integral with its coupled modulations; no assumption of independently selectable product frequencies is made.

Cauchy over s in (7), followed by Cauchy over the actual Fourier coefficient sequence, gives
    I_mu² ≪ ∫_{|s|≤S} |χ_hat(s)| L_1(m_1)^2 L_2(m_2)^2 ds,
    sum_mu |c_mu| I_mu ≪ (sum_mu I_mu²)^(1/2).              (8)
For fixed ALL other six mode indices, sum (8) over |μ_eta1|≤M and change p=μ_eta1+s. The exact combined weight is
    w_M(p)=sum_{|j|≤M} |χ_hat(p−j)| 1_{|p−j|≤S}.
Since χ_hat is Schwartz, w_M(p) is uniformly bounded (by the full lattice sum of the absolute Schwartz transform), and is supported |p|≤M+S≲M. Because a_n are independent of μ_eta1 and s beyond (6), this gives
    sum_{|μ_eta1|≤M} I_mu²
       ≪ e_0 ∫_{|m|≲M/e_0}
                   L_1(m)^2 L_2(μ_nu1−m)^2 dm .          (9)
This is a rigorous DENSE CONTINUOUS upper average of the specific weighted gap-mode sum. It handles the lattice spacing, exact label coupling and absolute cutoff weights. There is no alias after changing to m.

Use Cauchy in the m integral. Each of the two resulting fourth integrals is over a real interval of length ≍V=M/e_0, with arbitrary centers allowed in (4). In the actual high range 1≤V≪N. Consequently
    sum_{|μ_eta1|≤M} I_mu²
       ≪_eps X^eps M N² [1+ N e_0²/M²+N e_0/(A M)].      (10)
There are O(M⁴ X^{2ζ}) choices for the remaining six indices (four derivative-cost indices and two short-factor indices). Their product weights may differ, but the divisor coefficient bound and (4) are uniform. Sum (10) over these indices, use (8), and multiply the earlier ordinary cost N. The complete separated mixed-main bound, BEFORE the common amplitude, is
    ≪_eps X^eps D^(5/2) N²
                   sqrt(1+N e_0²/D²+N e_0/(A D)).        (11)
We used M=D X^ζ and absorbed arbitrarily small powers, replacing M by D conservatively inside the decreasing ratio terms. Thus the L² Fourier budget and the actual continuous gap cutoff give EXACTLY the same D^(5/2) outer coefficient count as the earlier absolute coefficient separation, now with the averaged diagonal product improvement. No product-pulse approximation or growing-kernel replacement error is introduced.

## 5. Scope and actual outer endpoint normalization

The unchanged common amplitude/normalization of the self-dual mixed determinant main is the one already verified in C3-377/C3-339: a diagonal mixed fourth N² costs outer relative factor ρ^(-2/3) P′/P before multiplying the coefficient norm. Consequently (11) gives the actual normalized ratio
    ≪_eps X^eps ρ^(-19/6) (P′/P)
                  sqrt(1+N e_0²/D²+N e_0/(A D)).          (12)
This may always be combined with the already proved uniform shifted-ordinary plus unweighted product fourth bound with factor sqrt(1+y) by taking the minimum of those valid bounds on each smooth gap dyad. Both are estimates of the full signed main term on their actual separated dyads, not arbitrary masks.

In particular, whenever
    M/e_0 ≳ max(sqrt N,N/A),
and in particular under the conservative explicit condition
    e_0≲min(D/sqrt N, A D/N).                             (13)
Then (12) is diagonal in the mixed root moment, and meets the outer endpoint for
    P′/P ≲ ρ^(19/6),
or equivalently
    U_outer ≲ B C_0 ρ^(19/6).
On the named high adjacent scales N≲B K≪A², so sqrt N≫N/A and (13) simplifies to e_0≲ D/sqrt N. On exact balance with U_outer≈B, N≈K⁴, A≈K³, D≈1, C_0≈1, this covers all actual small gap dyads
    e_0≲K^(-2),   or G=A e_0≲K,
at the HIGHEST determinant product scale, with actual generic product weights. No strong sharing, numerator-mask deletion, small individual modulation, or fictional product pulse width is required for these dyads. On adjacent rays the explicit outer cutoff is U_outer≲Bρ^(19/6) uniformly over C_0≳1, retaining the high-range hypotheses. The already controlled low product, tiny gap, equal-label, stationary remainder pieces remain separate as in C3-377.

The generic larger gaps e_0>D/sqrt N at the very highest scale are NOT solved by this argument; for them the extra factor in (12), or the previous dense product bound, remains. This is a genuine signed full-root average for a small-gap sector, not a global C3 exponent or final endpoint proof.

Two independent mathematical cross-checks passed the exact two-coordinate integer spacing, continuous alias-free modulation, actual coupled gap-mode integral and Parseval coefficient budget, ordinary common-shift fourth, and outer threshold. Internal AI review only; larger gaps remain open.


## 6. Sharper simultaneous spacing via a reciprocal second derivative

The integer s-count in §1 need not be rounded up to one for every h,d,d′. For the larger h range its center is an explicit rational linear term plus a reciprocal function, allowing a one-variable derivative estimate. This improves the diagonal averaged modulation threshold from sqrt N to (AN)^(1/5) in the relevant high boxes.

We prove the sharper bound, for 1≤U≤cA (fixed sufficiently small c),
    # (1) ≪_eps X^eps [ N² + N² U H/A
                      + sqrt(A/U) H^(5/2) + N² sqrt(U H/A) ].       (14)
The larger U dyadic tails are negligible in the subsequent averaged estimate as in §2. By swapping the ordered pairs it suffices to consider h=s′−s>0; h=0 is exactly the already proved N²+O(X^eps U N²/A) case. Taking c small in (3), positivity of F≈N gives J=d′²−d²≈N h>0. Set
    r=d′−d>0,   J=r(2d+r).
Since d,d′≲N and nonnegative, necessarily
    c' h≤r≤C' sqrt(Nh),    2d+r≈L_{h,r}:=Nh/r.             (15)
For fixed h,r, admissible d lie in an interval of length O(L_{h,r}), since J≈Nh is a monotone linear constraint. The center for s forced by (3) is obtained by replacing F with F_0=J/(2h) in s=(F²+d²)/(2F). More explicitly,
    |s−f_{h,r}(d)| ≪ η:=NU/(A h),
    f_{h,r}(d)=J/(4h)+h d²/J
      = d(r/(2h)+h/(2r)) + r²/(4h)−h/4 + h r/[4(2d+r)].    (16)
The last equality follows from polynomial division. Its exact second derivative is
    f''_{h,r}(d)=2 h r/(2d+r)^3≈h r/L_{h,r}³               (17)
throughout (15), with fixed positive sign.

When η is at least a fixed small constant, the #s bound in §1 is O(η), and its count N|h| divisor bound gives O_eps(X^eps N²U/A) at this h. It is enough therefore to treat η below a sufficiently small constant (depending on the error in (16)), where the integer s must be within O(η) of f(d) and has O(1) possibilities. The standard positive Fejér majorant for ||f(d)||≲η gives the count bounded by
    ≪ η ∑_{|t|≲1/η} |∑_{d∈I_{h,r}} e(t f(d))| ,
with an interval I of the indicated comparable derivative scale and length O(L_{h,r}). The t=0 contribution is η L_{h,r}. For each nonzero positive |t|, apply the standard van der Corput second derivative test with (17):
    |∑_{d∈I}e(t f(d))|
       ≪ L_{h,r} sqrt(|t| h r/L_{h,r}³)
          +( |t| h r/L_{h,r}³)^(-1/2)
       ≪ |t|^(1/2) r/sqrt N + N^(3/2)h/(|t|^(1/2)r²).
This bound remains valid if its right side exceeds the trivial length; no assumption of small second derivative is needed. Summing the Fejér frequencies produces a bound at fixed h,r
    ≪ η L_{h,r} + r/sqrt(N η) + sqrt(η) N^(3/2)h/r².        (18)
Now sum r over (15). The three terms contribute, respectively,
    ≪ (N² U/A) log(2N),
    ≪ sqrt(A/U) h^(3/2),
    ≪ N² sqrt(U/(A h)).
For the last estimate use sum_{r≥c h} r^(-2)≪1/h, and for the middle estimate use sum_{r≲sqrt(Nh)} r≪Nh. All constants absorb empty or bounded ranges. These estimates also majorize the earlier η-large case by their first term. Summing h≤CH, and adding h=0, proves (14). No continuous lattice approximation has been substituted for the actual integer d variable.

Insert (14) instead of (2) in the joint root/additive smooth Fourier-shell argument of §2. For H=max(1,N/V), the dyadic root multiplier U≥1 and additive multiplier R will multiply the respective terms by only fixed powers (U, R, R^(5/2), sqrt(U R)); the rapidly decaying kernels absorb these. The U≥cA tails are negligible against polynomial masses with sufficiently large fixed decay. Thus the exact continuous real modulation mean satisfies the strengthened bound
    (1/V) ∫_{m∈I} ||F_m||_4^4 dm
       ≪_eps X^eps [ N² + N² H/A + sqrt A H^(5/2)
                              + N² sqrt(H/A) ].          (19)
All arbitrary centers and bounded coefficient weights remain as in §2. In particular it is diagonal when
    H≲min(A, N^(4/5) A^(-1/5)),
or (for V≤N), equivalently
    V≳max(N/A,(AN)^(1/5)).                                (20)
We may take the minimum of (4) and (19); the original simpler proof is independently available.

The actual compressed-mode transfer in §§3–4 uses (19) unchanged (same coupled m_1,m_2, same coefficient L² and actual s integral). Replacing its relative average factor by (19)/N² and using H≈N e_0/M, conservatively M replaced by D, gives the improved outer ratio
    ≪_eps X^eps ρ^(-19/6)(P′/P)
       sqrt(1+N e_0/(A D)+sqrt(N e_0/(A D))
                         + sqrt(AN)(e_0/D)^(5/2)).        (21)
Thus the genuine small-gap diagonal regime is enlarged to
    e_0≲min(A D/N, D/(AN)^(1/5)).                         (22)
The other stationary assumptions and normalization remain precisely those of §5; no product-pulse representation or pointwise modulation bound is invoked.

On the named adjacent high-product scales N≲BK and 0≤δ≤0.1, one has N²≪A³ by a fixed power, so (22)'s second cutoff is the restrictive one. At the balance top dyad N≈K⁴,A≈K³,D≈1, the continuous modulation threshold is V≈K^(7/5) rather than K², and the actual highest determinant product range U_outer≈B is now covered on all smooth gap dyads
    e_0≲K^(-7/5),     G=A e_0≲K^(8/5).
On adjacent rays retain the same outer product cutoff U_outer≲B C_0 ρ^(19/6) as §5, with enlarged gap family (22). At U_outer≈B before the outer ratio is applied, its gap bound is G≲Z^(8/5−δ/15); on skewed upper dyads use the exact N-dependent (22). The generic large-gap/large-product dense term remains outside this argument.

Independent mathematical cross-check passed the exact reciprocal center, positive Fejér majorant, second derivative estimate, dyadic shell summation and actual coupled modulation transfer. Internal AI review.
