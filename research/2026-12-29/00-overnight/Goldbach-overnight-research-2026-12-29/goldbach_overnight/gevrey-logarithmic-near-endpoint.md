# Gevrey log-setback at the critical Farey scale
2026-12-29; independent root derivation, with earlier U16/T1 and MS1 estimates from this project as inputs. Pending cross-audit. This is an unconditional high-radial signed-spectrum mean-square result for a specified Gevrey window class, not the full Goldbach problem or an unconditional statement at the exact critical width.

## Theorem (proposed, to be cross-checked)
Let B0 be a fixed real even compactly supported G^2 function on the real line, vanishing on a neighborhood of 0. In particular, when B0=W0 f in the earlier high-radial definition, choose W0,f Gevrey of order 2. Let b be a fixed even G^2 bump supported on [-1,1], equal to 1 on [-1/2,1/2], 0≤b≤1. Here G^2 means a uniform derivative bound C^(j+1)(j!)²; compactly supported plateau cutoffs of this class exist by the usual exp(-1/t) construction. Fix an integer M≥5 and put

Q_N=floor(N^(1/4)/(log N)^M),
η_N=(log N)^(2M)/√N,
r_N=1/(Nη_N²)=(log N)^(-4M).

Use the original W_N=B0(1−P_{Q_N,η_N}) and the exact real-beta same-sign Z_f(N) of high-radial-minor-mean-square.md. Then for some fixed C depending on M,

Σ_{X≤N≤2X} |Z_f(N)|² ≪ X^(11/4)(log X)^C.

In particular number of N with |Z_f(N)|≥c0X is ≪_{c0} X^(3/4)(log X)^C. This removes the fixed κ power loss of MS1 at a logarithmically set-back Q. It is not an extension to Q=N^1/4,η=N^-1/2: r_N now goes to zero. The separate uncond agent endpoint leakage theorem describes exactly why the raw window at r=1 can fail. We do not claim the Gevrey conclusion for every merely C∞ cutoff.

## 1. Inputs, reduction and safe set

Use the uniformly proved T1:
Z_f(N)=Σ_m R(m)g_{N,W_N}(m−N)+O_ε((Q_N²+η_N^-1)(log N)^2+N^(77/130+ε)).
Here g_{N,W}(t)=χ(1+t/N) N/(N+t) check W(N log(1+t/N)). Its support m=N+t is contained in [N/2,3N/2]. T1 uses η_N≥N^-1/2, Q_N²η_N≤1, B0 fixed smooth, and the hole at zero; these are satisfied. Across a dyadic range Q_±≈X^1/4/log^M X and η_±≈log^(2M)X/√X, with Q_+²η_+≤2 for all large X. Thus all q≤Q_+ holes of width η_+ are disjoint periodically (rational centers separated at least 2π/Q_+²).

Take the common S_X=ΣΛ(n)V(n/X)e^{inα} as in MS1, and fixed U⊂[-π,π] outside the closed η_-/2 neighborhoods of all q≤Q_- rational centers. Then each W_N and every ordinary derivative are zero at all real-axis representatives of α outside U, and U is reflection-invariant. The Poisson identity is
Σ_m R(m)g_{N,W_N}(m−N)= (2π)^−1∫ per(hat g_{N,W_N})(−α)S_X(α)^2e^(-iNα)dα.
Define G_N(α)=per(hat g_{N,W_N})(α). We will show its supremum outside U is O_A(X^-A) for every fixed A, while its restriction to U admits variable-N maximal Parseval with only log loss.

On U, Dirichlet approximation with denominator ceiling C/η_- gives q>Q_-, |α/(2π)−a/q|≤q^-2 and q≪1/η_-. Vaughan and partial summation therefore yield sup_U |S_X|≪ X^7/8(log X)^(M/2+4) (increasing the log power harmlessly). Consequently E_X=∫_U|S_X|⁴≪ X^(11/4)(log X)^(M+10). The T1 error squares summed over X integers are o(X^11/4) with a fixed sufficiently small ε.

## 2. A Gevrey all-orders physical-symbol estimate on the removed cores

Write one hole Wθ(α)=Aθ((α−θ)/η), with Aθ(z)=B0(θ+η z)b(z), θ in a bounded real interval. For all θ and η≤1, Aθ obeys uniform Gevrey-2 bounds and has compact support [-1,1]. Repeated integration by parts and optimization j≈c√|u| give |check Aθ(u)|≤C exp(−c√|u|), uniformly. (Use j!≤j^j to bound C^j (j!)²/|u|^j.) Its derivatives are not needed here.

Let ζ=(α−θ)/η, e=1/(Nη)=rη. The exact change of variables u=ηN log(1+t/N) as in MS1 yields
hat g_{N,Wθ}(α)=∫ check Aθ(u) e^{iζu} χ(exp(eu)) exp(iα/η R_e(u))du,
R_e(u)=(exp(eu)−1)/e−u.
For any fixed real frequency range |α|≤C0, we claim the expansion through J−1 powers of e (or r) has error O_A(X^-A) with J=ceil(K_A log X/loglog X), uniformly in all θ, actual N, η, α.

Proof: set U0=(log X)^6. On |u|≤U0 the actual χ is 1, because |eu|≤X^-1/2 log^(6−2M)X→0. Treat r as complex, with η fixed. On the disc |r|≤c0/(1+|u|)^2 we have |rη u|≤c0 and the function exp(iα/η R_(rη)(u)) is entire in r, with magnitude bounded by an absolute constant dependent only on C0, since |R_(rη)(u)|≪|r|η u². Cauchy therefore bounds its jth coefficient in r by C[C(1+|u|)^2]^j. On the truncated u domain, the actual r times the inverse disc radius is O((log X)^(12−4M)); for M≥5 this tends to zero as log^-8. The geometric Cauchy remainder through order J−1 is O((C(log X)^(12−4M))^J) = O_A(X^-A) on choosing K_A sufficiently large. Since ∫|check Aθ| is uniformly bounded, the integrated remainder has that order.

The actual omitted integral on |u|>U0 is smaller than every X^-A by the Gevrey Fourier tail: |exp(iζu+iαR_e/η)|=1 for real u,χ bounded. To extend each Taylor coefficient integral back to all u, use the Cauchy coefficient bound C^j(1+|u|)^{2j}, actual 0<r≤1, and j<J. For |u|≥U0, the inequality (2J log(1+|u|)+J log C) ≤ (c/2)√|u| holds uniformly for all sufficiently large X, since log(1+u)/√u decreases there and at U0 the left is O_A(log X) while √U0=log³ X. Summing J tails, each controlled by exp(−c√|u|/2), also gives O_A(X^-A). This proves the uniform expansion with growing J; there is no assumption of uniform constants from a merely fixed-order Taylor lemma.

As in the MS1 appendix, coefficient of e^j is a sum of (iα/η)^k times ∫u^(j+k) check Aθ(u)e^{iζu}du; here 1≤k≤j. Since Aθ^(j+k)(ζ)=η^(j+k) Wθ^(j+k)(α), it becomes a fixed linear combination of N^-j α^k Wθ^(j+k)(α). The j=0 term is Wθ(α). Crucially, the coefficients and operators are the same for every hole and for the base W=B0 (take its scale η=1 and θ=0). Thus summing all holes with signs and adding the base, the polynomial part is exactly the same family of derivative operators applied to the full W_N. Every such term vanishes outside U, at every real-axis representative.

There are O(Q_+²) centers in the bounded real support of B0+1. There are O(1) periodization aliases with |α+2πk|≤C0. Choose A in the uniform expansion larger than the final target plus 1, so their accumulated errors remain O_A(X^-A). For the remaining aliases take C0 beyond support by at least one. Each narrow-hole physical Fourier symbol has a fixed-order envelope O_L((1+|α+2πk−θ|/η)^−L) uniformly r≤1, as proved in MS1 from the real-variable Schwartz formula (and repeated below). Sum over aliases and O(Q_+²) holes; since η~X^-1/2 log^(2M)X we get O_A(X^-A) with L sufficiently large. The fixed base scale η=1 is instead handled by the previously proved fixed-order Taylor envelope: outside support all coefficients vanish, leaving O_J,L(N^-J (1+|α+2πk|)^−L). Thus the periodic core estimate follows:
sup_{α∉U}|G_N(α)|≪_A X^-A.

Only this core estimate uses growing Gevrey orders; the mean square on U below uses fixed-order Schwartz bounds and exact physical symbols.

## 3. Uniform variable-window envelopes on U (no Taylor sum needed)

Let w=N/X∈[1,2], v=η/η_-∈[1,C] as free continuous coordinates; Q≤Q_+ free integer prefix. Keep m as the Fourier coefficient index (do not set m=N until after maximal bounds). For each hole, define exact physical Fourier with these free parameters. In the scaled real coordinate z=ηt, strip carrier θ to write
H_{w,v,θ}(z)=χ(1+e z)/(1+e z) check Aθ(v_e(z)) exp(iθ(z−v_e(z))/η),
v_e(z)=log(1+e z)/e=z∫_0^1 (1+s e z)^−1 ds,
e=(wX η)^−1.
Then hat gθ(α)=∫H(z)e^{iζz}dz.

For any fixed Schwartz seminorm, H and the mixed free-parameter partial derivatives ∂_w^i∂_v^j H (i,j≤1) are uniformly bounded in X, w,v,θ. Verify as follows:

- On χ's support, v_e(z)≈z, 1+ez∈[1/2,3/2]; ∂_e^k v_e(z) and fixed z derivatives grow polynomially in z for all fixed derivative orders.
- ∂_w e, ∂_v e, ∂_w∂_v e are O(e) on the rectangle. Differentiating the phase θ(z−v_e(z))/η costs at most polynomial factors multiplied by e/η=r≪1, since z−v_e(z)=O(e z²) and every free-parameter differentiation of e brings a factor e. Its fixed z derivatives obey the same polynomial bounds. Other cutoff/Jacobian derivatives are polynomial as well.
- ∂_v Aθ=η_- z B0′(θ+η z)b(z) is a uniformly smooth compact profile, hence check Aθ and its required z/v derivatives have uniform fixed-order Schwartz seminorms. Composition with v_e(z) transfers the Schwartz decay since v_e(z)≈z.
- When differentiating the Fourier symbol in v, ζ=(α−θ)/η changes by −ζ/v; factors ζ times ∂_ζ of a Schwartz Fourier transform preserve uniform Schwartz bounds. Mixed ∂_w∂_v similarly.

Thus for each L, all indicated symbol derivatives obey the uniform envelope C_L(1+|α−θ|/η_-)^-L, as η≈η_- on the rectangle. After periodizing and summing all rational centers q≤Q_+, which are η_- separated modulo 2π up to O(1) real-axis aliases, the sum of their absolute envelopes is uniformly bounded. This bound also holds for the free-parameter derivatives. The fixed base symbol and its w derivatives have a uniform periodized bound of the same type with unit width.

## 4. Maximal q prefixes and two continuous parameters

For fixed w,v, let H_q(α) be the sum of periodized hole symbols for q, and define C_q(m) as its Fourier coefficient multiplied by 1_U S_X². Prefixes of 1..Q_+ decompose into ≤L_X=O(log X) dyadic blocks. By pointwise Cauchy,

Σ_m sup_Q |Σ_{q≤Q}C_q(m)|²
≤ L_X Σ_{dyadic blocks J} Σ_m |Σ_{q∈J} C_q(m)|².

Parseval converts each inner sum into the L² norm on U. At each dyadic level, blocks partition q; despite overlapping exact physical symbols, at every α

Σ_J |Σ_{q∈J} H_q(α)|² ≤ (Σ_q |H_q(α)|)² ≪1.

Consequently the full sum is O(L_X² E_X). This alternative uses summable envelopes rather than claiming disjoint support of the exact Fourier-transformed holes. The same holds for base symbols and each ∂_w^i ∂_v^j symbol derivative (i,j≤1), with the same bound. Signs and α→−α do not change U or the estimate.

For each m,Q, apply the elementary two-variable fundamental theorem of calculus on [1,2]×[1,C]: the supremum of its coefficient's absolute value is bounded by the value at the corner plus integrals of the individual first derivatives on the edges and of the mixed derivative on the rectangle. Taking sup_Q inside each bound and Minkowski in ℓ²(m), the uniform maximal q estimate proves

Σ_m sup_{w,v,Q}| (2π)^−1 ∫_U G_{w,v,Q}(−α) S_X² e^(−imα)dα |² ≪ L_X² E_X.

The actual N-dependent w=N/X, v=η_N/η_-, Q=Q_N are in the rectangle. On the discarded cores the Gevrey estimate gives a pointwise coefficient error O_A(X^-A ∫|S_X|²) = O_A(X^(1−A)log X). Combining with the T1 errors and the arithmetic bound E_X yields the theorem.

## 5. Boundary and interpretation

This is a theorem about the original (not inverse-chirped) shape of Gevrey windows at a logarithmically set-back scale. It places the previously obtained ε-powered MS1 closer to the natural endpoint, while the exact critical r=1 can exhibit genuine Fresnel leakage into fixed progression averages (see independent endpoint obstruction). At this stage we have not produced a pointwise bound, no lower bound for the entire zero tail, and no Goldbach exceptional set theorem. The Gevrey mechanism may be a useful technical paper contribution together with the sharp obstruction; prior-art priority remains to be checked.

## Post-audit strengthening (fixed Gevrey-s)
Independent audit18 and the separate logarithmic-farey-endpoint.md derivation verify a sharper parameter range than the conservative original theorem above: for fixed Gevrey-s profiles, s>1, take any fixed M>s/2. In §2 replace U0=log^6X by U0=(log X)^p for a fixed s<p<2M and use the Fourier tail exp(−c|u|^(1/s)). Then rU0²=log^(2p−4M)X decreases by a fixed log power, while U0^(1/s)≫log X and the growing J log U0=O_A(log X). All other arguments unchanged. The same proof yields explicit upper O(X^(11/4)log^(M+12)X). Thus Gevrey2 permits M>1; every M>1/2 is possible upon choosing a fixed s∈(1,2M). The boundary M=.5 has not been claimed. See audit18 for independent review.
