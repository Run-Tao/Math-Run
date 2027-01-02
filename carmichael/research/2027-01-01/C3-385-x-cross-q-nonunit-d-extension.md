# Exact nonunit-d extension of the broad cross-q reciprocal carrier theorem

January 1, 2027. This is an algebraic and analytic extension of §§1–6 of the signed cross-q theorem, not a new generic bound. The same selected smooth broad conormal sector (positive separated carrier patch, lifted d,a,a'~A>0) and its exact integer q-dyad are retained. Only the former restriction gcd(d,q)=1 is removed. No new restriction on k,k' is needed. All actual smooth label and Fourier coefficients are kept in the same weights.

Write e_m(x)=e^{2πix/m}, H=A²K/B, ρ=A/B, p≥1, q~H, gcd(p,q)=1. Set D=1+ka², D'=1+k'a'², a'=a−d. The original a,a' modulo q and centered residue d select the exact physical d=a−a'~A because A≪q; the further stationary lifts of a are the Poisson lifts in the previous theorem. Denote g=gcd(d,q), d_0=d/g, q_0=q/g, m_0=pd_0 and m=pd=g m_0. Then gcd(m_0,q_0)=1 and gcd(p,g)=1. We keep g as an exact divisor of the fixed d, not as a new selection of the q-sum.

## 1. Orthogonality over a general integer modulus

The complete phase in the h,h' variables before those sums are performed is
e_q((pD+w−pdh)h'+(−v−pD')h)
in the previous sign convention v_h=−v,w_h=w and v,w positive. (Changing all signs consistently gives its conjugate.) The sum of h' over q residues gives q times the exact constraint
pd h≡pD+w (mod q).
Since g=(pd,q)=(d,q), the h-residue exists exactly when g|w+pD; then h=h_0+q_0 j (mod q), j mod g, where
h_0≡\overline{m_0}(w+pD)/g (mod q_0).
Summation in j adds the condition g|v+pD' and, when this holds, equals g times the residual phase
e_{q_0}(−\bar m_0 \tilde v\tilde w),   \tilde v=(v+pD')/g, \tilde w=(w+pD)/g.
Consequently the q^{-2}-normalized angular trace that previously had (1/q)∑_{a,d}e_q(J+ua+ℓd) is now
(1/q)∑_{a,d}g 1_{g|v+pD',\,g|w+pD}
e_{q_0}(−\bar m_0\tilde v\tilde w)e_q(ua+ℓd).
Equivalently, the q^{-2} normalization acts on a complete h,h',a,d sum and the h,h' sums contribute qg rather than q. With unit d this reproduces the previous normalized trace exactly. If q^{-4} normalization in the original four-variable completion is used, both formulas have the same further q^{-2} as already extracted in the previous proof. No unaccounted q or g factor arises.

All these constraints and phases are unchanged when a modulo q is lifted by multiples of q during u-Poisson: D,D' are unchanged modulo q (and hence modulo g), and their divided differences are unchanged modulo q_0. Thus the normal ℓ-Poisson and u stationary phase apply identically with the actual lifted a,a'=a−d. Restricting d~A as in the previous theorem is the same original centered-residue selection; now it simply includes every gcd class g|d. The high positive separated conormal stationary expansion and its Fourier coefficients depend only on the continuous variables as before, not on an assumed invertibility of d. The extra congruence on v,w is retained exactly, not imposed on a continuous weight.

## 2. Exact physical progression completion

The real Gaussian correction is unchanged:
−(a+dβ_real)²/(4dα_real)
=(√(kv)·a−√(k'w)·a')²/d.
Use reciprocity
−\overline{m_0}/q_0 ≡ \bar q_0/m_0 −1/(m_0q_0) (mod 1).
Since m_0q_0=pdq/g²,
−\tilde v\tilde w/(m_0q_0)=−(v+pD')(w+pD)/(pdq)
exactly as in the unit-d proof. Thus the real compensation cancels the same k a²v/(dq) and k'a'²w/(dq) terms. The remaining real exponent and the continuous carrier weight Ω_q(v/B,w/B) are **identical** to the old ones:
e(−pDD'/(dq)) Ω_q(v/B,w/B)
with Ω containing the real product-root phase τ(q)√(vw)−vw/(pdq)−(v+w)/(dq), τ=−2√(kk')aa'/(dq).

In the carrier sum, v=g\tilde v−pD',w=g\tilde w−pD, with \tilde v,\tilde w arbitrary integers. Complete this lattice sum modulo m_0. By ordinary orthogonality over the cyclic ring, even if composite,
∑_{r,s mod m_0} e_{m_0}(\bar q_0 rs+u r+v_1 s)
=m_0 e_{m_0}(−q_0 u v_1).
The physical Fourier transform of 
Ω_q((g x−pD')/B,(g y−pD)/B)
has scale factor (B/g)^2 and additive translation e(−pD' u/(g m_0)−pD v_1/(g m_0)). The two-variable Poisson sum is therefore exactly
[B²/(g² m_0)] ∑_{u,v_1∈Z}
hatΩ_q(Bu/(g m_0),Bv_1/(g m_0))
e(−q_0 u v_1/m_0−pD'u/(g m_0)−pD v_1/(g m_0))
e(−pDD'/(dq)).
Because g m_0=pd and q_0/m_0=q/(pd), this equals precisely 1/g times formula (3) of the unit-d proof. This factor cancels the factor g from the exact h-lift trace. Thus the complete, normalized, physical v,w carrier sum, including its actual Fourier coordinates, all scalar q factors, and its real outer q-phase, is exactly the same expression as in the former unit-d theorem on *every* fixed g class. This argument is exact even for g as large as d. If m_0=1, the complete sum is trivial of size 1 and reciprocity is interpreted with residue 0 modulo 1 (then the elementary reciprocity identity still holds); q_0≳H/A=Kρ grows by a power. Poisson completion is valid with any g; no lattice spacing approximation or positivity is required.

## 3. True q masks and identical signed bounds

For fixed d and g|d the condition gcd(d,q)=g is exactly q=gq_0 with gcd(q_0,d_0)=1, and gcd(p,q)=1 means gcd(p,g)=1 and gcd(p,q_0)=1. Hence, if gcd(p,g)>1 this class is empty; otherwise the sole remaining q_0 mask is gcd(q_0,m_0)=1. Expand it as ∑_{r_0|m_0,r_0|q_0} μ(r_0). These are the only denominator masks; no additional primal congruence survived the exact reciprocal carrier completion.

The q phase is unchanged:
f(q)=−q u v_1/(pd)−pDD'/(dq).
The angular stationary phase (§3 of the preceding note) is likewise unchanged: its weight is a uniform Schwartz function of the monotone z(q), with z'(q)~1/L, L=Kρ³, and its angular factor √(ρ/B). For each fixed (u,v_1), perform the signed q average over q=g r_0 n. On a radial Schwartz dyad of interval length O(2^j L), if g r_0≲2^jL the second derivative test on n has size (g r_0)^2p/L and gives
O(2^j√(pL)+√(L/p)/(g r_0)).
If the progression has step larger than the window there are O(1) terms, covered by the same upper bound since pL≫1. The previous smooth variation estimates and rapid dyadic decay then give O_ε(X^ε√(pL)) uniformly for fixed g,r_0. Each g|d and each r_0|m_0 costs only divisor-many choices, so the bound in (8)–(9) is unchanged in this full nonunit-d sector. All Fourier and stationary remainders from the earlier proof are polynomially controlled even for g≤d and may be made arbitrarily power-small; all factors are polynomial and g cancelled in the exact completion of the retained weights.

The stronger signed q-Poisson and third derivative addendum (§6 of the earlier note) also transfers. Poisson over q∈g r_0 Z has factor 1/(g r_0), and modes ν=j/(g r_0). In the exact quadratic change the stationary phase and curvature depend on N=UV+pdν, not on the progression step. Here N is still an integer since g r_0|pd; this is not needed analytically. The stationary amplitude before the U-sum is O(√(L/p)/(g r_0)), and the Schwartz total of j-modes is O(p g r_0), even if g r_0>L. The factor 1/(g r_0) thereby cancels. The same tails and U-variation hold since the carrier phase and all continuous weights are identical. The exact action remains
Φ(U)=[D V+D' U−2√(DD'(UV+pdν))]/d,
with third derivative ~Kρ/(p²B). Summing all modes and (g,r_0) incurs only X^ε as previously. This proves the same selected broad smooth bound and raw ratio
C_0^(7/6)K^(-4/3)ρ^(-4/3)B^(-1/6)≤T^(-11/6−δ/18)
with no gcd(d,q)=1 restriction.

Scope: exact original reduced rational q-dyad and its smooth separated conormal Fourier partition, lifted positive d,a,a'~A>0. The statement does not handle d=0, other signs, inter-dyad or near-diagonal carrier patches, sharp arc cuts, arbitrary q masks (including primes alone), or the full broad-arc endpoint. The improvement is a genuine extension of the earlier selected signed result to all gcd classes, not a new numerical exponent for the full C3(X).

Independent mathematical cross-check passed the nonunit orthogonality, divided-residue shifts, exact physical lattice completion, g cancellation and both signed q-progression bounds. Internal AI review only.
