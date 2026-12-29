# A9: a high-scaled-height obstruction to all nonnegative-coefficient resolvent tests

**Result:** rigorous existence of a finite, conjugate-symmetric, unit-multiplicity synthetic spectrum satisfying all cross-scale nonnegativity constraints, the classical near-real zero-free and low-d count constraints as abstract exclusions, and every R0/R2/RP test of A7/A8, yet with zero reflection overlap at t=1. The whole spectrum can be translated out to arbitrarily high scaled height with its number of modes fixed and d in a fixed narrow interval. **It is not a spectrum of actual Dirichlet L-function zeros, and the large-m family is incompatible with true log-free zero density.** This is an information-level obstruction, not a Goldbach result.

## 1. Statement

For a finite symmetric spectrum of pairs (d,g), counted with multiplicity, write

    C(t)=Σ_(d,g) e^(−dt) cos(gt),
    R(a,b)=Σ_(d,g) (a+d)/((a+d)^2+(b−g)^2),   a>0, b∈R.

For every sufficiently large integer m (the explicit sufficient choice m≥2^4096 is more than enough) and every nonnegative integer carrier G, there are 4m distinct pairs with a common decay d_m,G, with

    L_m=log(4m),     L_m(1−1/m)<d_m,G≤L_m,

such that

    |C(t)|≤1 for all real t≥1/2,
    |C(1)|=1 and C′(1)=0,
    sup_(a>0,b∈R) R(a,b)<1/8.                                      (A9.1)

The spectrum contains no roots with d≤2.77, and in particular none with d<1.38. The positive heights are grouped into clusters of exactly two roots. Each cluster is translated out with the carrier G, while clusters remain separated in g by at least m². Hence, for fixed m and increasing G, the minimum |g| tends to infinity, the number of modes is fixed, and d remains in the displayed fixed compact interval (the value of d need not be exactly independent of G). Moreover,

    1≤Σ e^(−d)≤exp(L_m/m)→1  as m→∞,                             (A9.2)

uniformly in G. Thus even controlling the weighted mass by an arbitrary constant >1 is not by itself sufficient.

## 2. Existence of a spread frequency polynomial without large early peaks

Let M=m^5. Choose n_1,...,n_m independently and uniformly from the M consecutive integers M,...,2M−1. Define the random trigonometric polynomial

    S(t)=Σ_j e^(2π i n_j t),   μ(t)=E[e^(2π i n_1t)].

We require the following two deterministic properties of the resulting tuple:

    |n_j−n_k|≥m² for j≠k,
    sup_(t∈R)|S(t)−mμ(t)|≤9√(m log m).                            (2.1)

They hold simultaneously with positive probability. For the first property, each pair has probability <2m²/M of distance <m²; union bound gives failure probability <m^4/M=1/m.

For the second, at a fixed t, both real and imaginary parts are sums of independent variables whose uncentered ranges have length at most 2. Hoeffding's inequality applied to each coordinate yields, for A>0,

    Pr(|S(t)−mμ(t)|≥A) ≤4 exp(−A²/(4m)).

Take A=8√(m log m). Check the uniform grid t=k/m^7, k=0,...,m^7. The failure probability is ≤4(m^7+1)m^−16≤8m^−9. The derivative of S−mμ has absolute value ≤8πMm. The closest grid point is within 1/(2m^7), so the variation is ≤4π/m<1 for m large. Consequently the second property in (2.1) follows from the grid bound. The total failure probability is <1/m+8m^−9<1. Fix one such finite tuple. No randomness is assumed for actual L-function zeros.

Primary source for Hoeffding's inequality: Wassily Hoeffding, *Probability Inequalities for Sums of Bounded Random Variables*, JASA 58 (1963), 13–30, Thm. 2, DOI 10.1080/01621459.1963.10500830; original article https://www.tandfonline.com/doi/abs/10.1080/01621459.1963.10500830 . The step above uses the ordinary independent-variable inequality, not a probabilistic model of zeros.

The expectation is a normalized geometric series, so for t∉Z,

    |μ(t)|≤1/[M |sin πt|].

Consequently, for m≥4 and t∈[1/2−1/m,1−1/m], dist(t,Z)≥1/m and |sin πt|≥2/m. By (2.1),

    |S(t)|≤9√(m log m)+1/(2m³) ≤10√(m log m).                   (2.2)

## 3. Pairing cancels the dangerous earliest-time boundary

For any real d≥L_m and integer carrier G≥0, let

    C_d,G(t)=2e^(−dt) Re{ e^(2π i Gt)(1+e^(2π it)) S(t) }.

The pairing factor creates a double cluster at n_j and n_j+1, each with its negative conjugate. All coefficients are positive unit weights. The factor |1+e^(2π it)|=2|cos πt| vanishes at t=1/2. This is crucial: a generic √(m log m) bound on a sparse Fourier polynomial alone would lose a factor √log m at that boundary.

For t≥1 we have the simple full-half-axis envelope

    |C_d,G(t)|≤4m e^(−dt)≤1.

On the early interval I=[1/2−1/m,1−1/m], (2.2) gives

    |C_d,G(t)| ≤40π √(m log m) e^(−d t)|t−1/2|
               ≤20π√(log m) |y| exp(−L_m y),  y=t−1/2,          (3.1)

where y∈[−1/m,1/2−1/m].

If y≥0, then y exp(−L_m y)≤1/(e L_m), so (3.1) is at most 20π/(e√log m)<40/√log m. For m≥2^4096, log m≥2048 using log 2≥1/2, and this bound is <1. If −1/m≤y<0, then (3.1) is at most 20π√(log m)exp(L_m/m)/m <160/√m<1, because log m≤m, L_m≤m/2 for m≥16, π<4, and exp(1/2)<2. Thus

    sup_(t∈I)|C_d,G(t)|<1                                         (3.2)

uniformly in every d≥L_m and every carrier G. This is a continuous analytic bound, not a sampled peak claim.

## 4. Tuning the true peak and rescaling the entire half-axis

At d=L_m, integer frequencies imply

    C_L,G(1)=1,    C′_L,G(1)=−L_m<0.

Hence |C_L,G(t)|>1 for some t<1 sufficiently close to 1. Those t lie in (1−1/m,1) by (3.2).

At d=L_m/(1−1/m), the crude envelope 4m exp(−dt)≤1 holds for t≥1−1/m, and (3.2) handles the earlier interval. The function

    M_G(d)=max_(t∈[1/2−1/m,1]) |C_d,G(t)|

is continuous in d, since it is the maximum of a jointly continuous function on a fixed compact interval. At the left endpoint it exceeds 1; at the right endpoint it is at most 1 (in fact less than 1, since the only possible envelope equality is at the early interval endpoint, where (3.2) is strict). Thus there is d_*∈(L_m,L_m/(1−1/m)) such that M_G(d_*)=1. Its maximizing t_* satisfies 1−1/m<t_*<1, because of (3.2) and C_{d_*,G}(1)=4m exp(−d_*)<1. At that nonzero interior absolute extremum,

    |C_{d_*,G}(t_*)|=1,   C′_{d_*,G}(t_*)=0.

Set C(t)=C_{d_*,G}(t_* t). If t≥1/2, then t_* t≥1/2−1/(2m)>1/2−1/m, so every such original argument lies in the controlled interval or half-axis. This proves the nonnegative-modulus and stationary-separation assertions in (A9.1) without silently changing the endpoint t=1/2.

Its spectrum is exactly

    d=d_m,G=d_*t_*,
    g∈{ ±2π t_*(G+n_j), ±2π t_*(G+n_j+1) : j=1,...,m }.

All 4m entries are distinct and simple as formal modes. From the parameter bounds, d>L_m(1−1/m), and the fact that |C(1)|=1≤4m exp(−d) gives d≤L_m. This proves (A9.2).

## 5. All resolvent tests hold, uniformly for all shifts and scales

The two positive frequencies associated with each j form a cluster, as do their two negatives. For different clusters, the distance between any two entries is at least

    D = 2π t_*(m²−1) ≥ m²,

using π>3, t_*>1−1/m≥1/2 and m≥2. Opposite-sign clusters are even farther apart (their absolute heights are ≥2π t_* M). The arbitrary carrier only increases the distance between positive and negative clusters.

Fix a>0 and b∈R, and set x=a+d. At most one cluster can have an entry within distance D/2 of b; if none exists choose any closest cluster. For at most two entries inside this cluster, each Poisson term is ≤1/x≤1/d. Every other entry has |b−g|≥D/2, so

    x/(x²+(b−g)²)≤1/(2|b−g|)≤1/D.

Summing gives

    R(a,b) ≤ 2/d + 4m/D ≤ 2/[L_m(1−1/m)] +4/m <1/8.            (5.1)

The last strict inequality holds for m≥2^4096 since L_m(1−1/m)>1024 and 4/m<1/16. It is independent of a,b,G.

For real quadratic character models, the arithmetic R0 and R2 budgets from A7/A8 are respectively

    1/a+1/8,
    3/(4a)+a/[4(a²+4b²)]+1/8.

The uniform stronger (5.1) satisfies both. More generally take any finite P(θ)=a₀+Σ_{k≥1} a_k cos(kθ)≥0, a_k≥0. A7's RP test for a real quadratic character, with worst-case conductor ratio log r/log X=1/4, is (in the limiting notation)

    Σ_{k odd} a_k R(a,kb)
       ≤ a₀/a + Σ_{k even≥2} a_k a/(a²+(kb)^2)
         + (1/8) Σ_{k odd}a_k .

The left side is at most the conductor term alone by (5.1), while all the principal-pole terms on the right are nonnegative. Thus (5.1) passes **every** such RP test, not just a finite-degree sampled set. Note that the budget uses the stated conductor regime; it does not claim feasibility at arbitrarily smaller conductor ratios or under other sharpened L-function inequalities.

## 6. Consequences and exact scope

Interpret this spectrum in the two-element abstract character quotient with a real odd quadratic coefficient: f_t(c)=1−χ(c)C(t), χ(−1)=−1. The densities are nonnegative, normalized, and their reflection overlap at scale t is 1−C(t)^2. At t=1 that overlap is zero, with stationary C. There is no mode close to the exceptional exponent (d,g)=(0,0). Every d exceeds 2.77 (by a huge margin); thus both the Heath-Brown Theorem 1 exclusion d<1.38 and the Theorem 2 count cap of two roots in d≤2.77 (same modulus) are respected as abstract constraints.

**Unbounded scaled-height obstruction:** For the same fixed m and the same fixed tuple n_j, G→∞ drives min |g|→∞; no effect on early-time proof. The d_m,G may vary with G, but remain in a fixed compact interval depending only on m; there is a converging subsequence of these common d values. Therefore no uniform implication of a small high-g coherent tail can be drawn from cross-scale nonnegativity, all A7 RP inequalities, the bare low-d exclusions and merely a total weighted-mass bound of constant >1. In particular, any fixed finite-height dual such as A8 cannot suffice by itself. The simple pointwise obstruction also follows because for d fixed, g=2πk, v=e^(−d), p=−d e^(−d), while each fixed shifted resolvent kernel tends to zero as k→∞.

This is not a counterexample to a genuine Dirichlet theorem. There are no constructed L-functions here. In the actual near-1 setting, A3 used a log-free density estimate (Pintz 2019, Corollary 3, (2.20), with a multiplicity bound) which, for q≤2X^(1/4), sufficiently small physical-height exponent and d bounded, gives a cumulative root count of shape

    N(d) ≤ C (1+d) exp(a d),   with fixed a<1.

For our large-m family, all 4m roots occur at d=log(4m)+O(log m/m), which eventually violates any fixed such C,a<1. Thus **the family cannot satisfy that full additional arithmetic condition uniformly in m**. Even the fixed gigantic m witness is not asserted to be permitted by the actual numerical constants of the true density theorem. Moving the fixed witness by the carrier only shows nonimplication from the stated weaker information. One could take a diagonal sequence of abstract X with log X much greater than max|g| so the physical imaginary parts g/log X tend to zero, emphasizing again that a fixed physical-height cutoff is not a scaled-height cutoff. This diagonal operation still gives no actual Dirichlet zeros.

Sources: J. Pintz (2019), DOI 10.4064/BC118-14, https://www.impan.pl/shop/en/publication/transaction/download/product/113108 ; D. R. Heath-Brown, Proc. LMS 64 (1992), Theorems 1–2, DOI 10.1112/plms/s3-64.2.265, author manuscript https://ora.ox.ac.uk/objects/uuid%3Ab63b8b4f-ad21-4de4-a86b-c82fdfc87997/files/m23439806c997d19e6ad333ac00b75a12 . No claimed novelty for those density or zero-free results.

**What remains mathematical:** A true high-g elimination must put the actual log-free/local density, sharper smoothed log-derivative constraints, or additional arithmetic structure into a global signed bound. The existing density controls far d, not the high-g coherent phases at a fixed d. At scale t=1, root count alone yields Σ e^(−d), and nonnegativity alone bounds its signed value by 1 but does not furnish a strict gap. This A9 obstruction identifies one limit of the resolvent approach rather than resolving that remaining problem. No statement about the full Goldbach minor arcs follows.

## 7. Reproduction and status

Run verify_constants.py with Python 3, no third-party libraries. It checks all stated numerical inequalities for the explicit sufficient m=2^4096 as rational/integer majorants (including squared comparisons, probability bound, derivative/net error, early-time bounds, spectral gap and resolvent budget). The theorem for all larger m follows from the displayed monotone inequalities in the proof. It is a rigorous existence proof by Hoeffding and a finite union bound, not a claim that an astronomically large witness list was explicitly enumerated. A deterministic finite search is possible because the sample space of tuples is finite and the success criteria have a strict margin: enumerate separated tuples, and verify the finite grid bound with outward rational enclosures of sin/cos and log m, using (for example) a threshold slightly larger than 8√(m log m) but below 9√(m log m) minus the derivative allowance. The positive probability argument guarantees such a tuple. No such full enumeration or Lean formalization was performed.

A9 contains no numerical assumptions about actual ζ/L zero data and no assumption that a random root model describes real primes.

