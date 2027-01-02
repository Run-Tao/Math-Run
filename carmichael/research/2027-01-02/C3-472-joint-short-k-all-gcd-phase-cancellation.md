# Joint short-k-gap anchor: exact all-gcd modulus and adaptive raw cutoffs

January 2, 2027. Independently internally audited exact necessary-majorant and low-conductor estimate for the DIRECT C3-448 pair target. No high signed estimate or endpoint. Builds on the shorter k-gap anchor note and inherited actual difference population.

## 1. Exact row identities and the stronger joint gap modulus

For actual distinct a_1,a_2 in one (b,c) fibre let q=bc,s=b+c, L=a_1a_2, d=a_1−a_2≠0, r=gcd(a_1,a_2), D_0=d/r (signed); q coprime to a_i,s. Put D_i=q+a_i s, S_i=a_i²k_i+1, h_i=a_i k_i−m_i, n_i=S_i−a_i h_i. The actual pair determinant t=h_1 n_2−h_2 n_1 is nonzero, |t|≲T=A²M/Q, and satisfies q t≡d mod Lr. The exact t identity from full rows is
 t D_1 D_2=(a_1 S_2−a_2 S_1)q+(a_1² S_2−a_2² S_1)s+d L.
With Δk=k_2−k_1, R=q+(a_1+a_2)s+L, this rearranges to
 −q L d k_1=t D_1 D_2−L a_2 D_1 Δk−dR.                       (1)
On the enlarged necessary difference population q t≡d mod Lr suffices for
 C_*=(t D_1 D_2−dR)/L ∈Z
by reducing numerator modulo L. Thus exact integer k_1 in (1) is equivalent (for integer Δk) to
 a_2 D_1 Δk≡C_* mod q|d|.                                    (2)
A permitted Δk must still give actual positive k intervals, and full m,h integrality/physical intervals must be checked separately; only a majorant is used.

Put c_0=gcd(D_1,|d|)=gcd(D_1,D_2), the last equality because gcd(D_1,s)=1 and D_2−D_1=−d s. The modulus c_0 is coprime to a_1,a_2,r,q,s: gcd(D_1,a_1)=1, c_0|d implies a_2≡a_1 mod c_0, and gcd(D_1,q s)=1. In particular c_0 divides |D_0|. We have the exact all-r formula
 gcd(a_2 D_1,q|d|)=r c_0.
Indeed a_2 D_1 is a q-unit; gcd(a_2,|d|)=r. For each prime dividing both a_2 and d, it divides a_1 so cannot divide D_1. Thus the two gcd contributions r and c_0 are coprime even at prime powers and multiply exactly. If r c_0∤C_* reject; otherwise (2) gives a single residue modulo
 P'=q |D_0|/c_0.
For ACTUAL rows D_i|S_i s+a_i. Reducing both at c_0, and using a_1≡a_2 and units a_i,s, gives the necessary c_0|Δk. Combine the residue mod P' with Δk≡0 mod c_0; reject if incompatible. Because gcd(c_0,q)=1, this is one residue r_* modulo
 g_0=gcd(c_0,|D_0|/c_0),       P=q |D_0|/g_0.                (3)
Here 1≤g_0≤min(c_0,√|D_0|).

Actual same-k pairs (Δk=0) can be counted separately on ALL inherited boxes: fixed (b,c,k) has divisor-many possible a by the usual positive factor identity, so same-k ordered pairs cost X^ε times total first incidence BM. This meets X^(2/3)/Q because in Codex26 notation V0−B2=2y+z+w≤2/3. Thus retain only actual Δk≠0 and the necessary c_0≤C_K K. We may impose that and CRT compatibility on the enlarged difference set. It follows g_0≤min(C_K K,√|D_0|). The nonzero/positive distinction is important: a smooth majorant may include Δk=0 among its enlarged accepted lifts without asserting such lifts are actual distinct-k rows.

## 2. Weighted positive difference count

Fix r≥1 and dyadic D≤|D_0|≲D. There are O((A/r)D) a-pairs since d=r D_0 and both labels lie in A-dyads. Put e_0=gcd(a_1 a_2,D_0). From q t≡d mod Lr and q unit modulo Lr, gcd(t,Lr)=r e_0. Thus nonzero t in the dyad range have O(T/(r e_0)) possibilities (empty if too short); for each t, q occupies one class modulo L/e_0 and there are O(1+Q e_0/A²) such q. Their actual b,c have divisor multiplicity only. Since Q≥A² up to fixed constants, this proves
 #D_pair(r,D)≪X^ε A D M/r².                                  (4)
Summing yields the usual D_all≪X^ε A² M and, on r~R_g, #D_pair≪X^ε A² M/R_g². All new masks only decrease this positive bound.

Use (3) and c_0≤C_K K. Then
 Σ_{labels(r,D)} 1/P ≪X^ε (A M/(Q r²)) min(K,√D)
with fixed comparability changes. Therefore
 Σ_all 1/P ≪X^ε M²/Q.                                       (5)
On r~R_g, gain R_g^-1. One may retain dyadic D dependence and get X^ε (A M/(Q R_g)) min(K,√D). No distribution of c_0 beyond its necessary gap bound used.

## 3. Positive short-window Poisson and total low cutoff

Choose fixed smooth nonnegative compactly supported w on the real line, w≥1 for |u|≤C_K. For the one compatible residue r_* modulo positive P, the short-gap window
 W_gap=Σ_{j∈Z} w((r_*+j P)/K)
      =(K/P)Σ_{n∈Z} w_hat(nK/P) e(n r_*/P)
is nonnegative, and at least one for any actual gap satisfying the residue and interval. (Fourier sign convention can be chosen consistently.) Sum over retained necessary labels to majorize actual distinct-k pairs. Use one common residue, not independent CRT lifts. We have not assumed positivity of separate Fourier modes or actual existence for every label.

Let e_P=P/gcd(n,P), with gcd(0,P)=P. Divisor sampling of signed n in multiples of P/f for f|P,f≤H yields mass
 ≪X^ε(K+H)/P
for e_P≤H, including zero. By (5) choose
 H_gap=C_*^{fixed} X^(2/3)/M²,                               (6)
or multiplicative R_g improvement on any dyadic r~R_g. Dyadic D can strengthen (6) to fixed multiple X^(2/3)R_g/[A M min(K,√D)]. The aggregate low mass fits X^ε X^(2/3)/Q.

The K term also fits uniformly: K M²=M³/A≤X^(2/3) on the inherited live domain max(U,V)≥1/3, V0≤1, x≤y≤z. If U≥1/3, then 3x+w≥1/2 and w≤1/3−x, so x≥1/12 and 3w−x≤1−4x≤2/3. If V≥1/3, then 3x+y+z+2w≥1 and V0≤1 imply w≤2x; x+w≤1/3 yields w≤2/9 and 3w−x≤5/9. Thus the zero mode requires no unproved density.

## 4. Raw q and difference-modulus cutoffs without false coprime product

Write P=q D' where D'=|D_0|/g_0. q,D' need NOT be coprime. For e_q=q/gcd(n,q) one always has e_P≤D' e_q, since gcd(n,P)≥gcd(n,q). The surviving total-high modes thus obey e_q>H_gap/D'≥H_gap r/O(A). By x+z+2w=V0−B1≤2/3, H_gap/A≳C, so a sufficiently large fixed constant makes e_q>2max(B,C). Because actual b,c coprime, both physical raw factors b/gcd(n,b),c/gcd(n,c) exceed one. This is a raw statement; actual phase numerators may cancel.

In fact we may independently delete q-only low raw modes at the stronger old direct threshold. Let
 F_dir=constant · X^(2/3)/(A² M).
For e_q≤F, sample n in multiples q/f, f|q, f≤F. The mass of the short-gap coefficients is ≪X^ε(K/P+F/q), even if q shares primes with D'. Sum first term by (5), second by #D_pair≪X^ε A²M. Thus e_q≤F_dir costs within target too, with adaptive F_dir R_g² on r~R_g, or fixed multiple X^(2/3) R_g/(A D M) on r,D dyads. One may delete both types by the union bound. The inequality 2x+w+z≤2/3 from Codex26 B2,V0,x≤y again gives F_dir≳C (and can make >2max(B,C)). This restores the previously stronger q raw threshold on the new short-k anchor, not just broad q factors.

For e_d=D'/gcd(n,D'), similarly sample multiples D'/f and obtain mass ≪X^ε(K/P+J/D') when e_d≤J. Since 1/D'=q/P, (5) bounds aggregate second term by X^ε J M². Thus J=H_gap/Q is another optional low cutoff (strengthened adaptively), possibly below one so then empty. This does NOT force a meaningful d raw conductor on every box. In general e_P may not equal e_q e_d; if gcd(q,D')=1 it does, and otherwise e_P≤gcd(q,D') e_q e_d by comparing each prime valuation. Therefore total-high and q-high are meaningful simultaneously, but no universal claim of a third independent broad difference factor.

At maximal-G X=Z^99,A=Z13,B=Z15,C=Z17,M=Z18,Q=Z32,K=Z5, direct target Z34, (5) is Z4, H_gap=Z30, F_dir=Z22, q-high from H/A alone Z17, J=Z^-2 (no d cutoff). The new short window frequency length P/K can be larger than earlier m-anchor; neither local simplicity nor low deletion proves high cancellation.

## 5. Exact phases and scope

Reducing (2) modulo q gives the q-only necessary short-k gap anchor
 Δk ≡ t s Lbar_q −d(a_1+a_2)(L²)bar_q −d(Ls)bar_q mod q.
For e_q(nΔk) its exact local b-phase is e_b(n[t Lbar_b−d(a_1+a_2)(L²)bar_b cbar_b−d Lbar_b(c²)bar_b]), symmetric at c. In coprime-a case d is an L-unit, and q t≡d mod L. The factor-local first terms satisfy by exact reciprocity
 e_b(n t Lbar_b)e_c(n t Lbar_c)=e_L(−n t s qbar_L)e(n t s/(qL))=e_L(−n s t² dbar_L)e(n t s/(qL)).
This is a linear carrier in s plus exact small real correction, not a dropped phase. For general r the final inverse-d simplification is not assumed.

For the strengthened joint modulus P the actual phase is e(n r_*/P), with compatibility and residue determined in §1. If q,D' are coprime, CRT introduces the precise corresponding inverse modulus multipliers into q and D' characters. If not, keep the one joint phase/prime-power completion; the q-only phase at arbitrary frequency n is not asserted equal to a joint factor without these shifts. The low deletions above never require a false factorization.

All statements are necessary majorants and proved absolute low-frequency bounds. Remaining occupied gap residues or signed high sum must be estimated for the actual enlarged D_pair to get C3-448. No proof that shorter window yields power gain after high frequencies, no endpoint claim. Independent internal audits passed within the stated scope.

## 6. Exact compatibility simplification and separated difference-modulus phase (audited extension)

Write a_i=r u_i, t=r τ, and ℓ=Δm/r=(qτ−D_0)/L ∈Z on the necessary full difference congruence. Exact expansion gives
 C_*/r=ℓ[q+(a_1+a_2)s]+τ s²−D_0,
 q(C_*/r)=ℓ D_1 D_2+D_0(s²−q).                             (7)
Thus C_*/r is integral and, since c_0 is a q-unit dividing D_1,D_2,D_0, c_0|C_*/r. The solvability condition r c_0|C_* in §1 therefore holds automatically on the stated necessary D_pair, before additional actual labels. Dividing the gap congruence by r c_0 gives unit coefficient u_2(D_1/c_0) modulo q m with m=|D_0|/c_0. Its residue automatically obeys Δk≡0 mod g_0: multiply the divided congruence by q and use (7); both right-hand terms are divisible g_0, and q u_2(D_1/c_0) is unit mod g_0. Thus CRT with Δk≡0 mod c_0 is compatible automatically. Keeping rejection language in §1 is harmless, but no extra compatibility mask is needed under exact D_pair.

On gcd(q,D')=1 (equivalently gcd(q,D_0)=1 since g_0 is q-unit), use (7) modulo m and invert q u_2 D_1/c_0. It gives Δk≡ℓ qbar u_2bar D_2 mod m. D_2 is divisible by c_0, so combining c_0|Δk gives the SAME residue modulo D'=|D_0|/g_0. Therefore the exact joint d-side CRT factor is
 e_{D'}(n ℓ overline(u_2 q)) · e_{D'}(n ℓ r s qbar²).
This formula retains ℓ, the actual full difference quotient. At primes of D' not dividing r, the relation qτ−D_0=L ℓ permits replacing ℓ qbar by τ Lbar and simplifies the factor accordingly. In particular when r=1, the whole d-side residue is Δk≡t D_2 overline(a_1 a_2²) mod D'; its joint d factor becomes a fixed e_{D'}(n t overline(a_1 a_2²)) times the separated inverse phase e_{D'}(n t Lbar (bbar+cbar)). The q-side CRT character uses frequency n overline(D')_q, not n unmodified. For p|r, ℓ is affine in the exact q lift q=q_0+(L/e_0)z: ℓ=ℓ_0+(τ/e_0)z, with e_0|τ. This full quotient cannot simply be treated as constant there.

On an overlapping prime p|q and p|D_0, let α=v_p(q), e=v_p(D_0)>0. Then r,L,u_i,a_i,s are units, c_0,g_0 units, and P has p-adic exponent α+e. The divided joint congruence directly gives
 Δk≡(τ D_1 D_2−D_0 R)/(L u_2 D_1) mod p^(α+e).
Use R=D_1+a_2(s+a_1), d=rD_0, D_1≡a_1 s mod p^α. Since d has p-adic valuation e, replacing D_1^-1 by (a_1s)^-1 in its d-multiplied term is exact at p^(α+e). Consequently
 Δk≡(τ q−D_0)/(L u_2)+τ r s/L−d/(L a_1)−d/(L s) mod p^(α+e).
All divisions here are local unit inverses. Thus on this overlap the exact joint local phase has a linear q,s carrier at the full modulus and an inverse-s term at the lower q modulus p^α (d supplies p^e); no false q/D' factorization. This is exact phase algebra, not a bound on its trace or the short intervals.

## 7. Exact disappearance of variable D' phase on gcd(q,D')=1, ALL r (independently audited)

On gcd(q,D')=1 use §6 d-side residue and q-side Phi. Let σ=sign(D_0), so D_0=σ D'g_0 and d=rD_0. Choose U_2 any fixed integer lift of u_2bar mod D'. The joint d-side CRT factor is e_{D'}(n ℓ qbar U_2) e_{D'}(n ℓ r s qbar²), while the q-side uses n·D'bar. Reciprocity of its first term t s·overline(D'L)_q gives
 e_{D'L}(−n t s qbar) e(n t s/(q D'L)).
Crucially D',L need NOT be coprime for this step: q is coprime to the product D'L. Use exact relation qτ−D_0=Lℓ to replace t qbar=rτ qbar by rD_0 qbar²+rLℓ qbar² modulo D'L. Thus the reciprocity character splits as
 e_L(−n σ r g_0 s qbar²) · e_{D'}(−n rℓ s qbar²),
and the last factor cancels the variable d-side s term exactly. Also
 e_{D'}(n ℓ qbar U_2)=e_{D'L}(n(τ−D_0 qbar)U_2)
 =e_{D'L}(n τ U_2) · e_L(−n σ g_0 U_2 qbar).
Here U_2 need not be a unit mod L or D'L; it is only an inverse lift modulo D'. Changing the lift leaves the exact product unchanged. Finally d·D'bar_q=σ r g_0 mod q. Consequently on the stated coprime q,D' branch the exact entire joint phase is
 e_P(n r_*) = e_{D'L}(n τ U_2) · e(n t s/(q D'L))
    · e_L(−n σ g_0 [r s qbar²+U_2 qbar])
    · e_q(−n σ r g_0 [(a_1+a_2) Lbar²+Lbar sbar]).          (8)
All inverses in each character are with its displayed modulus. The D'L character is a fixed unit (for fixed a_i,t,D',n); the real factor remains exactly and is smooth with phase size O(X^ε A/B) on the effective range |n|≲X^ε qD'/K, since t s/(L K)~A/B. The only variable modular phases are now on L and q, even for all r and overlap D',L. No variable phase of separate modulus D' survives. This cancellation is not available from multiplying independent m and k anchors; it uses the EXACT single joint residue and the actual difference quotient ℓ.

The q coefficient σ r g_0 is a q-unit: r coprime q, and g_0|D'. Its exact b-side CRT form is the quadratic inverse polynomial e_b(−n σ r g_0[(a_1+a_2)Lbar² cbar+Lbar cbar²]), symmetric in c. Thus no extra nonunit d numerator in this branch (raw n can still be nonunit).

One can choose U_2 by CRT to vanish at full p-power mod L on every p|L with p∤D'. At p|L and p|D', necessarily p|r with equal a_i valuations (because D_0=u_1−u_2 divisible p and cosets u_i primitive); U_2 is unit there. At all unequal valuation primes and all p∤D_0, qτ≡D_0 mod L fixes q at the entire local exponent (τ is unit), and U_2 can be made zero. Hence these local L phases are simply LINEAR in s=b+c. Only p|r,D_0 with equal a_i valuations can retain nonlinear qbar in the L phase; their whole local L modulus divides r². This is an exact separation, not a proof of their aggregate cost or deletion. In particular r=1 gives U_2≡0 mod L and the entire L phase linear in s, with fixed qbar (and equivalently t²(dD')bar) coefficient. The simpler completion along bc=q_0 mod L still has long dual ranges; no signed global estimate asserted. For gcd(q,D')>1 use the exact overlap local form in §6, not (8).

## Internal audit

Two independent internal reviews checked §§1–7, including the exact content, CRT compatibility, joint-modulus overlap, low-cutoff ledger, reciprocal phase cancellation (8), retention of the exact real correction, and equal-valuation local branch. A separate randomized exact-integer check verified (8) on 1,188 eligible necessary-data samples, including 441 with mutual gcd greater than one and 113 with overlap between D' and L. This is a finite identity check, not an asymptotic estimate. The higher signed mean remains open. No human peer review or improvement of the global candidate is asserted.
