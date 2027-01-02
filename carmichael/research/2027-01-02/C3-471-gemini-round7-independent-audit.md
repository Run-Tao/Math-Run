# Independent audit of local Gemini Round 7 (53e3bcd)

January 2, 2027. Local working branch research/far-gap-centered-voronoi-20270102, clean at 53e3bcd. The exact local verify_round7_endpoint.py ran with exit 0, checking the hybrid witness error and 2-adic counterexample, two p=3 DFT cases, arithmetic benchmark values, 2,885 actual full-equation pairs with c≤100, and finite kernel lattice coefficient sums. Those are finite checks, not proofs of uniform estimates or generic nonvanishing. The original raw proof remains on its local branch.

## Errata

ERR1–4 correctly retract the prior invalid witness, weighted PV argument, universal primitive 2-adic assertion and all-method impossibility language. The same-h aggregate is no longer open in the corrected formulation: C3-469 establishes the exact compact autocorrelation, distinct labels, zero-term absorption and small harmonic-difference deletion, without applying PV. ERR5 exact odd-prime flatness scope agrees with C3-439; finite DFT does not prove the theorem. In equal valuations x and w=v_p(a1−a2), the full pair modulus has p^{3x}, with actual q period p^{max(0,3x−w)}. Weak q-only modulus p^{2x} yields period p^{max(0,2x−w)}; do not conflate them. On the weak progression the phase e_{p^x}(d12) may have the larger full period; on the actual full congruence the factor d12 divisible by p^x is already constant. The example p=5,x=2,w=2,3,4 yields full periods 625,125,25 as checked. Values w=2x extend beyond a stated w<2x case, so use capped valuation expressions.

## ST27 signed analytic scope

The three supplied exact scale ledgers and older r=1 grouped cutoff exponents pass. The ratio relation refers to dyadic scales, not exact constants, and Q/Fdir≲A rather than uniformly strict '<A' (the vertex x=y=z=w=1/6 can have equality at exponent level). New C3-470 strengthens grouping to all-r with exact modulated autocorrelation, cutoff denominator Q(Q+AM+A²M²/Q): cap cutoff still Z²; at balance the all-r guarantee is only constant scale. The tested covariance, CS, large sieve, and independent fixed-variable norm comparisons are limited upper-bound diagnostics; they do not prove impossibility of every signed method. The proposed Zχ-only bound Q√T omits label-family factors if applied separately to all label pairs and characters; it is an optimistic benchmark requiring additional cancellation, not a proved obstruction. Keep actual M/q and q-dependent coefficient, not M/Q as exact replacement, unless a justified smooth transfer is supplied. The purported minimal sum is only a selected coprime-label, s-unit branch, not the whole endpoint. The remaining actual completed high harmonic/different-label and high multiplicative conductor signed averages remain to be estimated.

## ST28 nonvanishing and exact elimination

The nonvanishing theorem P(s)≠0 for actual pairs with 2≤α=a1<β=a2 is TRUE, but the supplied integrality argument needs correction. From the exact conic equation P(s)=q(β(β−α)h1−α t s) and s t=αh2−βh1, P(s)=0 implies β²h1=α²h2. Put α=gα′, β=gβ′ with gcd(α′,β′)=1, so h1=α′²r0, h2=β′²r0. Divide each exact equation h_i q=(a_i² k_i−a_i h_i+1)s+a_i by a_i′² and subtract to obtain
 g²Δk−g r0(β′−α′)
 = 1/α′²−1/β′²+(g/s)(1/α′−1/β′)>0.
The left side is a positive INTEGER MULTIPLE OF g, not necessarily g². For g=1 and α≥2, the right side is <1/4+1/(2s)<1; for g≥2, s>β≥2g makes it <1.5<g. Contradiction. Thus P(s) is a nonzero polynomial-height integer on every named actual pair, and q|P(s) gives divisor-many q and true b,c for fixed a1,a2,s,t,Δk. This does not prove the aggregate average over those labels.

The Cramer/bilinear elimination passes: with u=a2−a1, S_i=a_i²k_i+1, D=S1+u h1=n1+a2 h1, M12=a1 S2−a2 D=t(q+a2s), so z=M12/t=q+a2s, h1z=Ds+a1 and n1z=Dq−a1a2. The square elimination follows directly from s²−4q=(c−b)². When |λ|>2|A0| the diagonal form (2A0−λ)s²+(2A0+λ)(c−b)² is indefinite/hyperbolic, not a positive-definite ellipse. A generic magnitude comparison for λ is heuristic. The fixed-label divider count and longer dual lengths establish only the stated upper-bound/route diagnostics, not negative theorems for all analytic transforms.

## ST29 weighted kernel and resultant scope

The already established index, A0=Sx+b, SR−b=n(n+1)(n+2)/6 and the d=0 asymptotic A_r/n³→ρ^{3/2}/3 for r/N→ρ pass: at d=0 the sorted factorial weights are m with multiplicity m+1. These do not bound actual nonpersistent points.

If G_i have k-degrees j_i≤n and multiplicity at least n, substitution k=k*+Q T yields extraction of Q^n in each G_i and the scaling identity gives ord_Q Res≥n(j1+j2)−j1j2. This is a DIVISIBILITY LOWER BOUND, not an exact order. Linear independence is not coprimality; the resultant can vanish identically. For nonzero resultant and full j_i=n, the residual x-degree is at most j2 i1+j1 i2−n²≤n²+2dn, not invariably equal to the BKK generic maximum. Example G1=V^n, G2=V^n+Q^n, coprime and independent, give residual constant D^{n²}. Partial Q factors similarly give an upper estimate after legitimate factor removal; for s_i≤n a suitable bound is n²+2dn−s1s2 (with nonzero appropriate resultant), not equality. To derive O(dn) from such an upper bound when d=o(n) requires n−s_i=O(d), not merely o(n).

A strict height sum condition can force a common k-factor via the Mahler resultant estimate and the exact Q divisibility with the explicit log_X2 margin; it does not by itself prove short such independent relations exist or all actual points lie on the common factor. Arbitrary j_i require degree-specific heights and normalization. A negative Siegel numerator does not by itself force r=N or establish a new count. The nonpersistent surface problem remains open.

## Verdict

The new round correctly retracts numerous prior errors and contains useful exact conic/nonvanishing and determinant identities. The direct pair high signed mean and actual short relation/nonpersistent bound are still open. Retain repaired scopes above and independently proven C3-468–470, not the blanket refutations or exact resultant degree claims. No external human peer review or proof of 1/3.
