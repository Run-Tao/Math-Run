# Debiasing the raw critical spectrum: conditional deterministic power saving, unconditional prime-data variant, and a necessary zero-free line
2026-12-29. Independent analytic supplement. GRH is a hypothesis in Part B. Part A is unconditional. Part C is a logical consequence of a hypothetical stronger unconditional bound, not an established zero-free theorem.

## 1. Definitions and the three results

Use the original full raw zero-height mask F_N=W₀(1−P_{Q_N,η_N}) with Q_N=floor N^{1/4}, η_N=c N^{-1/2}, fixed 0<c≤1, W₀ nonnegative real even cardinal smooth supported in (−2π,2π), and admissible even b as before (0≤b≤1, support [-1,1], 1 on [-1/2,1/2]). Let Z_raw(N) be the true-beta finite same-sign double-zero statistic with this window. The Fourier convention is \(\widehat g(\alpha)=\int g(t)e^{i\alpha t}dt\). For X≤N≤2X use common S_X(α)=ΣₙΛ(n)V(n/X)e^{inα}, fixed real smooth V=1 on [0,3], support [0,4]. Smooth cutoff χ in (1/2,3/2) equals 1 on [3/4,5/4]. The exact raw physical kernel and symbol are
\[
 g_N(t)=\frac{\chi(1+t/N)}{1+t/N}\check F_N(N\log(1+t/N)),
 \qquad G_N(\alpha)=\sum_{k\in\mathbb Z}\widehat g_N(\alpha+2\pi k).
\]
Set
\[
 K_{\theta,c}(\zeta)=\int\check b(u)e^{i\zeta u+i\theta u^2/(2c^2)}du,
 \quad L(\alpha)=\sum_k W_0(\alpha+2\pi k)[1-K_{\alpha+2\pi k,c}(0)],
 \quad L(\alpha)=\sum_{j\in\mathbb Z}\ell_j e^{ij\alpha}.
\]
L is fixed smooth periodic and conjugate symmetric, so ℓ_j are real with rapid decay. L(0)=0, L(π)=1−Re K_{π,c}(0)>0 since the Fresnel absolute bound |K_{π,c}|≤√2c/π<1. The sign G_N(−α) in the physical coefficient below is necessary because g_N need not be even.

For fixed 0<δ<1/4 put R=floor X^δ, H=X^{-1+δ}; the small conventional major arcs M_X are the disjoint circular intervals |α−θ|≤H about reduced θ=2πa/q, q≤R; m_X is their complement. On each arc its center is unique. Define the **actual-prime-data** counterterm
\[
 B_X(N)=\frac1{2\pi}\sum_{q\le R}\sum_{(a,q)=1\,{\rm mod}\,q}
 L(-2\pi a/q)\int_{|\beta|\le H}
 S_X(2\pi a/q+\beta)^2e^{-iN(2\pi a/q+\beta)}d\beta .              \tag{1}
\]
Define the **deterministic** counterterm
\[
 A(N)=N\sum_{j\in\mathbb Z}\ell_j\mathfrak S(N+j),                 \tag{2}
\]
where the genuine singular series is even as a function of nonzero integer t, zero for odd t, and we set 𝔖(0)=0 only as a harmless convention in this sum. Its value at zero is not claimed to be an Euler product; that one rapidly decaying ℓ_{−N} term will be negligible.

**A (unconditional).** For any fixed δ, with the above actual Λ-data counterterm,
\[
 \sum_{X\le N\le2X}|Z_{\rm raw}(N)-B_X(N)|^2
 \ll X^{3-\delta}\log^{11}(2X).
\]
In particular arbitrarily close to X^{11/4}, but B_X(N) uses the actual Λ sums; it is not an independent explicit singular-series predictor.

**B (conditional on all Dirichlet GRH).** For each fixed κ>0,
\[
 \boxed{\sum_{X\le N\le2X}|Z_{\rm raw}(N)-A(N)|^2
       \ll_\kappa X^{11/4+\kappa}.}                              \tag{3}
\]
The original raw spectrum does not change. Debiasing is by the explicit deterministic shifted singular-series expression (2); this is a separate operation from the corrected inverse-chirped window. No unconditional assertion of (3).

**C (necessary condition).** Conversely, were (3) known unconditionally even just over even N for one fixed 0<κ<1/4, it would imply
\[
 \boxed{\zeta(s)\ne0\quad\text{for }\Re s>7/8+\kappa/2.}        \tag{4}
\]
The pole at 1 is understood as usual. Thus an unconditional family (3) for every κ>0 would imply the fixed zero-free open half-plane Re s>7/8. This quantifies a structural dependence on a fixed zero-free half-plane, rather than merely a missing routine application of Bombieri–Vinogradov (whose standard small-modulus errors give logarithmic savings). It is not a claim that such a zero-free result itself is novel, and no external reported zero-free/RH/GRH result is independently verified here. The necessity proof uses only the already audited raw physical fixed-progression kernel, ordinary arithmetic and Mellin integration. It explains why the deterministic replacement of (1) by (2) is a meaningful additional obstacle. It is not an impossibility theorem.

## 2. Exact transfer and maximal multiplier lemma for variable N

Previously independently audited U16/T1 at critical width before approximating the raw physical symbol gives uniformly
\[
 Z_{\rm raw}(N)=\frac1{2\pi}\int_{-\pi}^\pi G_N(-\alpha)
       S_X(\alpha)^2e^{-iN\alpha}d\alpha
  +O_\epsilon(X^{77/130+\epsilon}+\sqrt X\log^2 X).              \tag{5}
\]
This estimate uses true real parts and both-sign exclusion; no RH. The proof (endpoint-major-arc-leakage.md/full-critical-negative-leakage.md) includes the zero-carrier arithmetic tail improvement. We do NOT replace G_N by the small-arc mask itself.

For variable N in (5), allow parameters independently λ=N/X∈[1,2], η=v c X^{-1/2}, v∈[2^{-1/2},1], Q∈[floor X^{1/4},floor(2X)^{1/4}]. At fixed λ,v,Q define G_{Q,λ,v} by exactly the same physical transform. For an individual hole θ=2πa/q, A_{θ,η}(z)=W₀(θ+ηz)b(z), the raw carrier envelope in variable z=ηt is
\[
 H_{\theta,\lambda,v}(z)=\frac{\chi(1+ez)}{1+ez}
       \check A_{\theta,\eta}(v_e(z))
       \exp\{i\theta(z-v_e(z))/\eta\},\qquad
 e=(\lambda X\eta)^{-1},\quad v_e(z)=\frac{\log(1+ez)}e.
\]
As in A1 and the endpoint proof, its Fourier gives \(G_{\theta}(\theta+\eta\zeta)=\widehat H_\theta(\zeta)\) before periodic summation. On χ support both 1+ez and |v_e(z)|/|z| are bounded above and below. Using
\[
 v_e(z)=z\int_0^1(1+sez)^{-1}ds,\qquad
 (z-v_e(z))/\eta=(e/\eta)z^2\int_0^1\frac{s}{1+sez}ds
\]
and e/η=1/(λ c² v²) in a compact positive range, all z derivatives and mixed ∂λ,∂v,∂λ∂v derivatives of the amplitude factors are polynomially bounded in z, with check A differentiated in η preserving its uniform Schwartz decay. This follows explicitly because ∂λe=−e/λ, ∂ve=−e/v, and the derivatives of e/η are O(1), so no factor √X appears. Consequently all these parameter derivatives of H have uniform Schwartz seminorms. At fixed α, ζ=(α−θ)/η also varies with v; its derivative is −ζ/v, absorbed by the rapid Fourier decay. The normalized fixed-base carrier (scale 1) likewise has uniformly bounded Schwartz seminorms and parameter derivatives. Thus, writing D for any of 1,∂λ,∂v,∂λ∂v,
\[
 |D G_\theta(\alpha)|\ll_M(1+|\alpha-\theta|/\eta)^{-M}.
\]
Centers with q≤Q₊ separated by ≫η, each physical representative in a fixed bounded interval, imply
\[
 |D G_{\rm base}(\alpha)|+
   \sum_{\theta\,q\le Q_+}\sum_{k\in\mathbb Z}
    |D G_{\theta}(\alpha+2\pi k)|\ll1                          \tag{6}
\]
uniformly. Derivatives apply before/after periodization by rapid tails.

**Maximal multiplier lemma.** Let F be any fixed L² circle function, possibly indicator times S_X². For variable Q,λ,v, the Fourier coefficient c_{Q,λ,v}(n) of G_{Q,λ,v}(−α)F(α) satisfies
\[
 \sum_{n\in\mathbb Z}\sup_{Q,\lambda,v}|c_{Q,\lambda,v}(n)|^2
       \ll (\log X)^2\|F\|_2^2.                                \tag{7}
\]
Indeed write as base minus q-prefix, grouping all reduced centers of each q. For any fixed λ,v and D as above, one q-prefix splits into ≤L=1+ceil(log₂(Q₊+1)) dyadic blocks. Cauchy over at most L blocks; then Parseval over all n. On each dyadic layer, disjoint blocks J of indices satisfy pointwise
\[
 \sum_J\left|\sum_{q\in J}D G_q(-\alpha)\,F(\alpha)\right|^2
 \le |F(\alpha)|^2\left(\sum_q |D G_q(-\alpha)|\right)^2
 \ll|F(\alpha)|^2 .
\]
The tails of the G_q overlap, so no false orthogonality is claimed; the absolute envelope (6) supplies this bound. There are L layers, which gives L² total; base contributes bounded norm. For each n use the two-dimensional FTC on the parameter rectangle: value at one corner plus two edge integrals of the first derivatives plus double integral of ∂λ∂v. Take sup_Q and Minkowski in l²; the parameter ranges have fixed bounded size. The same fixed-parameter estimate for the four D proves (7), with no dependence on F except its L² norm. This can be applied with the chosen N-dependent Q, λ and v; no misuse of Parseval on arbitrary varying symbols.

## 3. Unconditional complementary arcs and own-hole comparison

The Dirichlet approximation with denominator ≤C/H gives for α∈m_X a reduced q>R and q≪X^{1−δ}, error ≤q^{-2} in α/(2π). Indeed if q≤R, angle distance ≤2π/(q ceil(C/H))≤H for sufficiently large fixed C, contradiction. Vaughan's classical estimate after partial summation of V gives
\[
 \sup_{\alpha\in m_X}|S_X(\alpha)|\ll X^{1-\delta/2}\log^4 X,
 \quad\int_{m_X}|S_X|^4\ll X^{3-\delta}\log^9 X
\]
since ∫|S_X|²≪Xlog X. Use (7) with F=1_{m_X}S_X². This contribution of (5) has squared sum O(X^{3−δ} log^{11}X).

On each M_X interval centered at θ0=2πa/q, q≤R, every real alias of that center has its own raw hole because q≤Q_N for large X. In its own scaled profile, compare the raw exact log envelope with \(\check A_{\theta,\eta}(z)\exp(i\theta z^2/(2c^2))\): at actual N, e/η=c^{-2}; interpolate k∈[0,e] in the expression of §2, holding e/η fixed in the phase integral. Differentiation in k costs a polynomial in |z| on χ support with no large parameter, so difference in every fixed Schwartz seminorm is O(e)=O(X^{-1/2}). This is the raw positive-chirp counterpart of round7 §8. Also A_{θ,η}−W₀(θ)b has Schwartz Fourier seminorms O(η). Since |α−θ0|≤H, its scaled distance ζ is O(H/η)=O(X^{-1/2+δ}); smoothness in ζ changes the own profile from K_{θ,c}(0) by this amount. The fixed-base transform differs from W₀ by O(N^{-1}) and α shift O(H). Distinct other Farey rational centers q'≤Q_N have distance ≥2π/(q q')≫X^{-δ−1/4} from every alias of θ0, so distance/η≫X^{1/4−δ}. The complete set of their tails is O_D(X^{-D}) for every fixed D, by (6) with sufficiently large M (δ fixed <1/4). This includes the infinitely many periodic aliases by the same distance-shell argument. Therefore
\[
 G_N(-\alpha)=L(-\theta_0)+O(X^{-1/2+\delta})\quad(\alpha\in M_X). \tag{8}
\]
This is uniform over all growing low denominators and includes θ0=0, π; note the real aliases use their **own** chirp θ, only then are they periodized. At θ0=0 the summed limiting L vanishes.

Using (8) directly on the true S_X² major arcs costs pointwise
\[
 O(X^{-1/2+\delta}\int |S_X|^2)=O(X^{1/2+\delta}\log X)
\]
with squared sum O(X^{2+2δ}log²X). Together with the actual beta error in (5) and complementary bound, this proves A (δ<1/4 ensures all error exponents lower than 3−δ). No Dirichlet GRH, and counterterm B_X uses prime data on the low rationals.

## 4. Conditional replacement by a deterministic shifted singular series

Now assume Dirichlet GRH. Put \(u_q=\mu(q)/\varphi(q)\), \(T_X(\beta)=\int_0^\infty V(t/X)e^{i\beta t}dt\). Standard GRH weighted character sum bound is Ψ(y,χ)=δ_{χ principal} y+O(√y log²(q(y+2))) (for imprimitive characters the finitely many omitted prime powers cost O(log q log(y+2))). Expansion of the reduced additive character into all multiplicative characters, with Gauss coefficients satisfying Σχ|τ_q(χ)|²=φ(q)² (Parseval on units), gives uniformly in reduced a/q, q≤R and y≤4X,
\[
 \sum_{n\le y}\Lambda(n)e^{2\pi i an/q}=u_q y+
              O(X^{1/2}q^{1/2}\log^2(2X)).
\]
Noncoprime n contribute only powers of primes dividing q. The principal Gauss weight is μ(q), and Cauchy gives the √q in the error. Partial summation of V(n/X)e^{inβ} multiplies the error by O(1+X|β|). Thus on M_X, with M_X(α) denoting the model u_q T_X(β) there (zero outside),
\[
 \sup_{M_X}|S_X-M_X|\ll X^{1/2}R^{1/2}(1+XH)\log^2 X
       \ll X^{1/2+3\delta/2}\log^2 X.                            \tag{9}
\]
Use |T_X(β)|≪X/(1+X|β|), by integration by parts, and Σ_{q≤R} μ²(q)/φ(q)≪log(2R) (Euler product or elementary totient sum). Then ∫_{M_X}|M_X|²≪Xlog X. With ∫|S_X|²≪Xlog X, (9) implies
\[
 \int_{M_X}|S_X^2-M_X^2|^2
      \le (\sup|S_X-M_X|)^2\int_{M_X}(|S_X|+|M_X|)^2
      \ll X^{2+3\delta}\log^5 X.                              \tag{10}
\]
The step uses only the additive GRH input; no assumed cancellation between different arc errors. In A we already replaced G_N by the piecewise constant L(−θ0). This multiplier is now fixed across N and bounded, so ordinary Parseval directly bounds the squared sum of its Fourier coefficients against S_X²−M_X² by (10). Alternatively keeping G_N and using (7) would add log² without changing any power.

For the modeled major term, finish the β integral from |β|≤H to the full real line. Its absolute tail costs O(H^{-1}) per u_q² and bounded L factor; sum weight Σ_{q≤R} φ(q)u_q²≪log R. Full β Fourier inversion gives exactly N because V=1 on 0≤t≤3X and N≤2X:
\[
 \frac1{2\pi}\int_\mathbb R T_X(\beta)^2e^{-iN\beta}d\beta
       =\int_0^N V(t/X)V((N-t)/X)dt=N.
\]
Thus B_X(N) modulo the errors is
\[
 N\sum_{q\le R}\frac{\mu(q)^2}{\varphi(q)^2}
       \sum_{(a,q)=1\,{\rm mod}\,q}L(-2\pi a/q)e^{-2\pi iaN/q}
   =N\sum_j\ell_j\sum_{q\le R}\frac{\mu(q)^2c_q(N+j)}{\varphi(q)^2}.
\]
The sign N+j follows from L(−θ)=Σℓ_j e^{-ijθ}; it is not replaced by N−j. The tail β error squared sum is O(X H^{-2}log²X)=O(X^{3−2δ}log²X).

For any nonzero integer t and fixed ε>0,
\[
 \sum_{q>R}\frac{\mu(q)^2 |c_q(t)|}{\varphi(q)^2}
       \ll_\epsilon R^{-1+\epsilon}(1+|t|)^\epsilon.             \tag{11}
\]
For proof take ε temporarily in (0,1): multiply summands by (q/R)^{1−ε}. The Euler product of q^{1−ε}|c_q(t)|/φ²(q) over squarefree q is bounded by a constant depending on ε times ∏_{p|t}(1+C p^{-ε}). For p∤t the local increment is O(p^{-1−ε}) and for p|t it is O(p^{-ε}); for every fixed ε the latter product is O_ε((1+|t|)^ε), comparing each sufficiently large prime factor to p^ε and absorbing finitely many small primes. This proves (11). The finite partial sum for t=0 is O(log R), whereas convention 𝔖(0)=0 applies in (2). Its coefficient ℓ_{−N} decays faster than all powers. For shifts |j|>X/2, the rapid ℓ_j decay and bound S(t)≪_ε(1+|t|)^ε from the same Euler product (t≠0) make the total negligible. For remaining j apply (11) since |N+j|≈X. The deterministic q-tail error is O_ε(X R^{-1+ε}X^ε) pointwise, with squared sum O_ε(X^{3−2δ+O(ε)}).

Combine (5), A, (10), β tail and q tail. The complete squared upper budget is
\[
 O_\epsilon\big(X^{3-\delta}\log^{11}X+X^{2+3\delta}\log^5X
    +X^{3-2\delta+O(\epsilon)}+X^{2+2\delta}\log^2X
    +X^{1+77/65+2\epsilon}\big).
\]
Choose δ=1/4−κ' with 0<κ'<κ (and δ>0); choose ε small enough and absorb logs into the remaining κ margin. This proves (3), in exactly the same raw critical mask, conditionally on Dirichlet GRH.

## 5. Necessity of a fixed zero-free line for unconditional deterministic debias

Suppose for fixed 0<κ<1/4 the even-integer restriction of (3) holds unconditionally, even allowing an additional fixed log power. Let p=15/8+κ/2<2. We show this implies a zero-free line, a stronger obstruction than just noting GRH was used in (9).

**Quantitative convolution identity on even N.** The already audited exact raw AP-grid calculation at fixed d=2, with h∈C_c^∞((1,2)), gives the following version *before invoking any PNT on pair data*:
\[
 \sum_{2\mid N}h(N/X)Z_{\rm raw}(N)
   =\frac{L(\pi)}2\sum_{m\ge1} R(m)h(m/X)
        +O(\|h\|_{C^K}X^{7/4}\log(2X)),                         \tag{12}
\]
for some fixed finite K, uniformly in h (real or complex), R(m)=Σ_{n+n'=m}Λ(n)Λ(n'). Here we record the error explicitly. Swap the physical (5) sum and convolution; on each m∼X the raw inner kernel at t=m−N, t≡m mod2, has amplitude derivatives O_{j,M}(||h||_{C^j} X^{−(j+1)/2}(1+|t|/√X)^{-M}) by the earlier endpoint proof (carrier removed). Nonresonant centers q≥3 give O_j(X^{1/2−j/4}||h||_{C^j}) in total via j finite differences and |1−e^{-2iθ}|≫1/q. At most one q⁴ jump occurs within |t|≤X^{1/2+δ₀}, fixed δ₀<1/4; Abel summation and Σ reduced a |sin(2πa/q)|^{-1}≪qlog q give total O(||h||_{C^1}X^{-1/4}log X), other truncation tails are arbitrarily small. Resonant centers q=1,2 have step-2 Riemann error O(||h||_{C^1}X^-1/2), and their scaled integrals differ from h(m/X)W₀(θ)K_{θ,c}(0) by O(||h||_{C^1}X^-1/2): expand the scale on |t|≤X^{1/2+ε₀} and absorb polynomial remainders by uniform Schwartz decay. Base fixed-window Poisson approximation has O(||h||_{C^1}X^-1) error. Hence the actual inner kernel is h(m/X)(L(0)+(−1)^m L(π))/2+O(||h||_{C^K}X^-1/4 log X). L(0)=0. By Chebyshev Σ_{m≤3X}R(m)≪X², and (5) errors total O(||h||_∞ X^{1+77/130+ε}), subordinate to X^{7/4}. Finally odd m require one even prime power 2^k; their total R weight is ≪Xlog X. So (−1)^m can be dropped at the stated error. This proves (12); no prime distribution theorem in unknown zero-free half-planes used.

**Deterministic mean on the same progression.** Uniformly for all such h,
\[
 \sum_{2\mid N}h(N/X)A(N)
   =\frac{L(\pi)}2 X^2\int_1^2 s h(s)ds
      +O_\epsilon(\|h\|_{C^1}X^{3/2+\epsilon}).                \tag{13}
\]
For |j|≤X/2 expand 𝔖(N+j) at q≤M=floor√X. Tail by (11) gives O_ε(X^{3/2+ε}) after adjusting ε, since weight is N h. For each q≤M, q∤2, every reduced character has nonintegral frequency on the even grid, so one Abel sum yields O(||h||_{C^1} Xq) per character, independent of j. With μ²/φ² and φ(q) characters, entire nonresonant error is O(||h||_{C^1} X Σ_{q≤M}q/φ(q))≪_ε||h|| X^{3/2+ε}. q=1,2 give by lattice Riemann main X²/2 times (1+(−1)^j) ∫s h and O(X||h||_{C^1}) error. Hence even j have X²I_h, odd j zero. Rapid ℓ tails justify all other shifts including N+j=0 under our convention. Since Σ_{j even}ℓ_j=(L(0)+L(π))/2=L(π)/2, (13) follows.

By Cauchy and the assumed even MS (3), difference between the left sides of (12)-(13) is
\[
 O(\|h\|_\infty X^{p})
\]
(with any assumed logs retained as log^C X). L(π)>0; both error exponents 7/4 and 3/2+ε are smaller than p. Therefore for every test h with the same finite seminorm,
\[
 \sum_m R(m)h(m/X)=X^2\int_1^2 s h(s)ds
        +O(\|h\|_{C^K}X^p(\log(2X))^{C_0}).                    \tag{14}
\]
The uniform seminorm bound, not merely a separate asymptotic for each h, matters in the next step.

**Laplace square and ζ.** Fix ρ∈(1,2), a nonnegative smooth compact multiplicative partition bump φ supported in some (a,b)⊂(1,2) with b/a>ρ, such that Σ_{k∈Z}φ(t/ρ^k)=1 for t>0. For example divide any smooth bump positive on a closed interval of multiplicative width >ρ by its smooth positive sum over dilates. At a given t only finitely many terms contribute. For X large set Y_k=ρ^k X and h_k(s)=φ(s)e^{-ρ^k s}. Then
\[
 \sum_m R(m)e^{-m/X}=\sum_k\sum_m R(m)h_k(m/Y_k).
\]
For Y_k sufficiently large apply (14) with X replaced by Y_k; ||h_k||_{C^K}≪(1+ρ^k)^K e^{-aρ^k}. The sum of error bounds is O(X^p log^{C_0}(2X)) since p>0, and
\[
 \sum_{k\in\mathbb Z}\rho^{kp}(1+\rho^k)^K e^{-a\rho^k}(1+|k|)^{C_0}<\infty.
\]
Terms Y_k below the threshold involve only bounded m, and their total is O(1) by the locally finite partition; their continuum main terms likewise have bounded sum. The sum of all continuum principal terms Y_k²∫s h_k equals ∫₀∞ t e^{-t/X}dt=X² by substitution and partition. All terms nonnegative in the partition (and all error series absolutely summable), so no unjustified infinite exchange. Consequently
\[
 \left(\sum_{n\ge1}\Lambda(n)e^{-n/X}\right)^2
  =\sum_m R(m)e^{-m/X}=X^2+O(X^p\log^{C_0}(2X)).
\]
The nonnegative square root differs from X by O(X^{p−1}log^{C_0}) because its sum with X is at least X. Write σ=p−1=7/8+κ/2. With y=1/X,
\[
 P(y):=\sum_{n\ge1}\Lambda(n)e^{-ny}=y^{-1}
     +O(y^{-\sigma}\log^{C_0}(2/y))\quad(y\downarrow0).
\]
For Re s>1, absolute Mellin exchange gives Γ(s)(−ζ'/ζ)(s)=∫₀∞ P(y)y^{s−1}dy. Subtract y^{-1} on (0,1), whose transform is 1/(s−1). The remaining integral is holomorphic for Re s>σ by the bound; the integral on [1,∞) is entire by exponential decay. Γ has no zeros and is holomorphic/nonzero there, so −ζ'/ζ has analytic continuation with at most pole at1 throughout Re s>σ. By uniqueness this is its genuine meromorphic function. A zero of ζ there would produce a pole of its logarithmic derivative (including multiplicities), contradiction. Thus (4).

This quantifies the zero-location information encoded by a deterministic power saving at the proposed exponent. It does not preclude stronger unconditional prime-data variants, nor use any external reported proof of the required zero-free region. Nor does it say that the desired debias theorem is equivalent to GRH: (4) only yields a much weaker fixed zero-free half-plane, and GRH was a sufficient route to (9). Neither (3) nor (4) implies Goldbach by itself.

## 6. Further necessary nonprincipal Dirichlet zero-free line (fixed mod 3)

The same hypothetical **even-only** deterministic debias mean square also forces a zero-free line for the nonprincipal real character χ₃ mod 3, not just ζ. This illustrates the actual fixed-modulus nature of the obstruction; it still does not imply GRH.

Let θ₀=2π/3, and put D=L(θ₀)+L(θ₀+π). Every real alias of θ₀ and θ₀+π has absolute value ≥π/3. The Fresnel bound for c≤1 and ∫b≤2 gives |K_{θ,c}(0)|≤√6/π<1 there; nonnegative cardinal weights yield Re L(θ)>0 for both representatives. Hence D≠0.

Multiply the raw fixed-progression kernel (d=6) by e^{-iθ₀r}, sum over r=0,2,4, and retain the quantitative error as in (12). Orthogonality on the even residues selects exactly θ=θ₀ or θ₀+π modulo 2π. In detail ∑_{r=0,2,4} e^{i(θ−θ₀)r}=3 on those frequencies and zero otherwise. The raw AP dual factor is L(θ)e^{iθr}; the m factor is e^{-iθm}. Since odd m require one 2-power, the two selected pair convolutions differ by O(||h||_∞ Xlog X). So
\[
 \sum_{2\mid N} e^{-i\theta_0 N}h(N/X)Z_{\rm raw}(N)
   =\frac D2\sum_m R(m)e^{-i\theta_0m}h(m/X)
      +O(\|h\|_{C^K}X^{7/4}\log X).                            \tag{15}
\]
The fixed modulus d=6 grid estimate has the same exponents as in §5 and constant depending only on d: nonresonant reduced denominator q obeys |1−e^{-idθ}|≫1/q, and the q-prefix truncated reciprocal denominator sum is O_d(q log q). All other Riemann and amplitude estimates are unchanged.

The deterministic mean analogue (13) now includes e^{-iθ₀N}. In the truncated Ramanujan series, only θ_a−θ₀≡0 modπ is resonant on the even grid, hence q=3 or 6 with respective representative θ₀ or θ₀+π. Their weights μ²(q)/φ²(q) both equal 1/4. Sum over j yields corresponding L(θ_a). All other additive geometric denominators satisfy |1−e^{2i(θ_a−θ₀)}|≫1/q (constant depending on 3), so the same Abel estimate at cutoff √X and the same tail (11) apply. Thus
\[
 \sum_{2\mid N}e^{-i\theta_0N}h(N/X)A(N)
   =\frac D8 X^2\int_1^2 s h(s)ds+O_\epsilon(\|h\|_{C^1}X^{3/2+\epsilon}).
\]
Applying Cauchy to the hypothetical (3), and dividing by D/2 in (15), yields
\[
 \sum_m R(m)e^{-i\theta_0m}h(m/X)=\tfrac14 X^2\int s h(s)ds
              +O(\|h\|_{C^K}X^p\log^{C_0}X)
\]
with p,σ=p−1 as in §5. The same multiplicative partition and absolutely summable uniform seminorm errors now give the complex Laplace square:
\[
 P_{\theta_0}(y)^2=(\sum_n\Lambda(n)e^{-i\theta_0n}e^{-ny})^2
       =\tfrac14 y^{-2}+O(y^{-p}\log^{C_0}(2/y)).
\]
No unjustified nonnegative square root for this complex quantity: ordinary PNT in the two reduced classes of the **fixed** modulus 3 gives \(\sum_{n\le x}\Lambda(n)e^{-i\theta_0 n}=-(1/2)x+o(x)\), hence by partial summation P_{θ₀}(y)=−(1/2)y^{-1}+o(y^{-1}). Therefore the factor P_{θ₀}(y)−(1/2)y^{-1} has magnitude ≍y^{-1}, choosing the correct branch and allowing division. We get
\[
 P_{\theta_0}(y)=-\tfrac12 y^{-1}+O(y^{-\sigma}\log^{C_0}(2/y)).
\]
On units mod 3, e^{-2πin/3}=−1/2−i√3χ₃(n)/2. The exceptional powers of 3 contribute O(log(2/y)) (their number below y^{-1} is logarithmic; geometric tail is bounded). Combining with the ordinary untwisted P(y) estimate of §5 gives
\[
 \sum_n\Lambda(n)\chi_3(n)e^{-ny}=O(y^{-\sigma}\log^{C_0}(2/y)).
\]
Absolute Mellin initially Re s>1 gives Γ(s)(−L'/L)(s,χ₃) as its transform. The latter integral is analytic for Re s>σ, now no principal-pole term. Meromorphic uniqueness as before proves
\[
 \boxed{L(s,\chi_3)\ne0\quad (\Re s>7/8+\kappa/2)}
\]
under the hypothetical unconditional even deterministic debias bound. The argument extends to other fixed squarefree denominators whenever the relevant even-folded leakage symbols are nonzero and the additive-character system recovers the wanted Dirichlet character; no general nonvanishing of that leakage function is assumed. For arbitrary b and small rational angles such nonvanishing cannot be inferred from the crude Fresnel bound. The fixed mod-3 case above is complete for every admissible b and every fixed 0<c≤1.

## 7. Literature and scope of the converse

The direction from sufficiently precise Goldbach averages to zero-location information is established in the literature. See G. Bhowmik and I. Z. Ruzsa, [Average Goldbach and the Quasi-Riemann Hypothesis](https://arxiv.org/abs/1711.06442), and G. Bhowmik, K. Halupczok, K. Matsumoto and Y. Suzuki, [Goldbach Representations in Arithmetic Progressions and zeros of Dirichlet L-functions](https://arxiv.org/abs/1704.06103), Mathematika 65 (2019), 57–97. These sources explicitly study the connection between averaged representation formulas and zero locations. The present contribution is the *reduction from this specific raw log-curved zero-height debias mean-square assertion* to that sort of Goldbach-convolution power estimate, by the exact periodic Fresnel AP profile. We do not claim novelty of the fixed zero-free line, nor directly prove (4) or its χ₃ counterpart. External reported verification of RH, GRH or fixed zero-free lines is not independently reproduced here, and the sufficient theorem in Part B retains Dirichlet GRH as its stated mathematical input.
