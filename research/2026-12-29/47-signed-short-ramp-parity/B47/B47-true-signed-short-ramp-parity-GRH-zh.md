# B47：真实 reflected signed 短 divisor ramp 的 parity-selective bound，cutoff 至 log α≤L^(1/2−ε)

2026-12-29｜接 [B42 unconditional full quadratic](../../42-short-ramp-quadratic/B42/B42-unconditional-true-short-ramp-covariance-zh.md)、[B46 reparameterized large-band comparison](../../46-near-square-root-frequency/B46/B46-reparameterized-center-and-near-sqrt-log-frequency-GRH-zh.md)。本稿**不再只是 frequency/shape localization**：用真正 \(\Lambda(n)\) 权的 full unit quadratic upper，与 B46 大 band 下少标记正质量、only high forbidden primes 的 exact local Euler factor 结合，证明真实**有号** \(\sum\Lambda(n)\mu(N-n)F_t(N-n)\) 在接近 \(\sqrt{\log N}\) 的全部 log-cutoff 范围有任意固定 positive-power log saving；随后 marked 区的 signed discrepancy 与 Cramer signed model 真消去，结论覆盖全 n。与 B42 rough/unmarked covariance \(\vartheta<1/5\) 切勿混用：本稿只用其 full unit quadratic，对 high avoidance 条件 d,e disjoint 时单独严证精确 factor，故允许 B46 large bands。全结论用 B20 Dirichlet GRH 比较，Uη 少标记部分的 Cauchy estimate 本身无条件。不宣称已控制 \(F_{\frac12\log P}\) 或整个 D1，所需 parity 到中心仍有巨大 gap。

## 1. 目标与参数

N偶，L=log N, ℓ=log L，P=N−n，
\[
 F_t(P)=\sum_{d|P}\mu(d)(t-\log d)_+.
\]
**定理（GRH）。** 对任意 fixed \(0<\epsilon≤1/4\)，充分大 N 时，统一所有 \(0≤t≤ L^{1/2-\epsilon}\) 与任意整数 I⊂[1,N−1]，
\[
 \boxed{\Big|\sum_{n∈I}\Lambda(n)\mu(P)F_t(P)\Big|
              \ll_\epsilon NS(N)L^{-\epsilon/2}.}\tag{1}
\]
任意 fixed 更大 ε<1/2 可用 ε′=1/4 的更大 t-range 及对应 saving。\(t=\log\alpha\)，即真实 divisor threshold 可到 \(\exp(L^{1/2-\epsilon})\)，不是通常短 polylog divisor cutoff。仍与 required center \(t=\frac12\log P\asymp L\) 很远，(1) 不能直接替代 B29 D1。对比 B21 仅 unweighted \(\sum Λμ(P)\) log saving；(1) 包含 growing, signed truncated divisor weights，\(|F_t|\) 本身可能大，不能从 B21 直接乘 max bound 推出。

Proof choose \(\eta=\epsilon/10\), B46 \(\vartheta=\frac12-\eta/4=\frac12-\epsilon/40,\ \kappa=\eta/16,\ c=8^{q_c},q_c≥16/\eta,\ r=q_c/(q_c+1),\delta=(\vartheta-\kappa)r\). Set \(s=\frac12-\epsilon\). Note \(\kappa<s<\vartheta\),
\(\delta>\frac12-11\eta/32\), and actual bands fully between \(f=e^{L^\kappa}\) and \(\exp(L^\vartheta)\), exclude p|N. Uη few marks K0 fixed sufficient. Fix polylog-central \(I\subset[N/L^C,N-N/L^C]\) initially; endpoint errors via τ moments at end. Constant S(N) bounded below and S≪ℓ.

## 2. Uniform full unit variance with subpower t (unconditional)

B42 full formula has no small-band restriction. Reprove needed uniform version:
\[
 \sum_{n∈I,(P,N)=1}\Lambda(n)\mu²(P)F_t(P)^2
   = |I| A_0(N) Q(t)+O_A(NL^{-A}),\quad
 A_0(N)=\prod_{p\nmid N}(1-1/[p(p-1)]),
 \tag{2}
\]
uniform \(0≤t≤L^s\), some fixed s<1. Here
\[
 a(p)=\frac{p-1}{p²-p-1},\quad h(p)=\frac{a(p)}{1-a(p)},\quad
 Q(t)=\sum_{d,e≤e^t,(de,N)=1}\mu(d)\mu(e)a([d,e])(t-\log d)(t-\log e)
\]
and squarefree multiplicative \(a,h\). B42 joint BV proof unchanged: \(\mu²(P)=\sum_{j²|P}\mu(j)\) truncated at j≤L^B with τ moment tail; weighted maximal BV modulus \([d,e,j²]≤\exp(2L^s)L^{2B}=N^{o(1)}\) (far below sqrt), coefficient bounded \(\tau(l)^3L²\), τ-power tail as B42. Kernel weights uniform t; exclude n nonunit prime powers p|N with N^o mass. Sum j main absolutely after grouping \([d,e]\) with joint lcm gcd, use B42 §2 budget \(\ll L^3\tau(j)^3/(j\phi(j))\), tail arbitrary log small. Exact Euler \(\sum_{(j,N)=1}\mu(j)/\phi([j²,d,e])=A_0 a([d,e])\). No GRH.

B42 §4.1 exact Selberg square:
\[
 Q(t)=\sum_{r≤e^t,(r,N)=1} \mu²(r)a(r)\prod_{p|r}(1-a(p))
                    (T^a_{Nr}(e^t/r))^2 .
\]
Let \(x_0=e^{\ell^4}\). From B42 analytic lemma (classical ζ zero-free integrated Mertens and Rankin uniform polynomial Q):
\[
  T_Q^a(x)=H^a_Q(0)+O_A(L^{-A})\quad(x≥x_0),\qquad |T_Q^a(x)|\ll\ell\ \text{all }x.
\]
\(H^h_Q(0)=1/H^a_Q(0)\), \(A_0H^a_N(0)=S(N)\), and \(C_Q^h(x)=\sum_{r≤x,(r,Q)=1}\mu²(r)h(r)=H_Q^h(0)(\log x+\gamma_E)+(H^h_Q)'(0)+O_A(L^{-A})\) for x≥x0. Positive harmonic interval bound ≤O(1+log(B/A)) (a,h ≤1/(p−2)). For t≥2ℓ⁴, split \(r≤e^t/x_0\) and near r>that: first main product becomes \((H_N^a(0))²h(r)\), sum \(O(S t/A_0+S\ell^{O(1)})\); near has log width ℓ⁴ and T^a≤O(ℓ), total O(ℓ⁶). Error arbitrary log times O(L) harmonic. For t≤2ℓ⁴, simple T^a small-x bound and full h harmonic bound ⇒Q≤O(ℓ²(1+t))=O(ℓ⁶). A0 bounded above/below positive. Consequently
\[
 \boxed{A_0 Q(t)\ll S(N)(t+\ell^6),\quad
 \sum_{I,(P,N)=1}\Lambda\mu² F_t²\ll NS(N)(t+\ell^6).}\tag{3}
\]
Uniform near t=0 as well (F_0=0). We only need an upper, not relative asymptotic for shrinking t. Important t≤polyloglogs spent separately; B42 fixed θ asymptotic not silently made uniform.

## 3. Genuine sharper conditional variance via high forbidden primes only

For each allowed occupied configuration \(|T'|<K_0\), low-mark P avoids full remaining Π, with \(\sum_{p|\Pi}1/p=\delta\ell+O(1)\). Define \(\Pi^>=\prod_{p|\Pi,p>\exp(L^s)}p\) (same cutoff for all t≤L^s); every such p larger than **all** possible d,e≤e^t. Log bands geometric, so
\[
 H_>=\sum_{p|\Pi^>}1/p=r(\vartheta-s)\ell+O(1),\quad
 \delta_>=r(\vartheta-s).
\]
Indeed in log-log coordinate original band intervals length log c each period log(8c), clipped below log t=sℓ loses at most2 partial intervals O_c(1), remove fixed <K0 and p|N loses O(1) (as in B43). Product \(\prod_{p|\Pi^>}(1-a(p))\ll L^{-\delta_>}\), a(p)=1/p+O(1/p²). 

**Exact factorization main under high avoidance**:
\[
 \boxed{
 \sum_{\substack{n∈I,(P,N)=1\\(P,\Pi^>)=1}}\Lambda(n)\mu²(P)F_t(P)^2
 =|I| A_0 Q(t)\prod_{p|\Pi^>}(1-a(p))+O_A(NL^{-A}). }\tag{4}
\]
Proof uses B42 §2 joint BV with additional Bonferroni v|Π^>, ω(v)≤m=O_A(ℓ), all v=N^{o(1)} since max prime exp(L^ϑ), ϑ<.5. lcm \([d,e,j²,v]\le \exp(2L^s+O(m L^\vartheta))L^{2B}=N^{o(1)}\). Nonnegative moment and exact avoidance expansion, error ≤\(L^3\tau(P)^2\) times Bonferroni omitted term; fixed v omitted factorial weighted by τ moments \((4H_>)^{m+1}/(m+1)!\) arbitrarily log small. Weighted BV with ≤τ(modulus)^4 multiplicity. For squarefree expansion large j, use B42 aggregate budget \(L^3 \tau(v)^2\phi((j,v))\tau(j)^3/(j\phi(j)\phi(v))\) and \(\sum_{v|\Pi^>}\tau(v)^2\phi((j,v))/\phi(v)\le5^{\omega(j)}L^{O(1)}\), thus j tail arbitrary log small. All constants fixed once η and A chosen. Exact Euler a([v,d,e])=a(v)a([d,e]) because p|v implies p>e^t. No nonempty v transitional T convolution: factor is literally a(v), and Σ μ(v)a(v) tends full Euler product with factorial error ≤\((\sum a(p))^{m+1}/(m+1)!\) arbitrarily log small times Q(t)≤S(t+ℓ^6). This is reason this special conditional bound works even ϑ near .5, **unlike** full rough/mark B42 extension for v overlapping d,e which required ϑ<1/5. 

Nonnegative variance on Uη subset ≤sum over allowed configurations of variance on high avoidance (drop lower forbidden primes legitimately as upper only); each contributes (4) positive, polyℓ many, so
\[
  \sum_{\mathcal U_\eta(I)}\Lambda\mu² F_t²
   \ll NS (t+\ell^6)L^{-\delta_>+o(1)}.\tag{5}
\]
True total few-mark mass separately \(\sum_{\mathcal U_\eta(I)}\Lambda\ll NL^{-\delta+o}\) from B21 or B46 d=1 actual sieve, proper prime powers negligible. Hence in Hilbert space of actual measure \(\Lambda(n)\mu²(P)\) on Uη, parity \(\mu(P)\) (±1 on sqfree) has norm²≤that mass. Cauchy **actual with signs**:
\[
 \boxed{
 \left|\sum_{\mathcal U_\eta(I)}\Lambda\mu(P) F_t(P)\right|
 \ll N S^{1/2}(t+\ell^6)^{1/2}
                  L^{-(\delta+\delta_>)/2+o(1)} .}\tag{6}
\]
No assumption of parity from unsigned moments; it's genuine signed *upper* because sparse few-mark mass. For t≤L^s, lower bounds \(\delta>1/2-11\epsilon/320\), \(\delta_>=r(39\epsilon/40)\) with \(r≥1-\eta/16=1-\epsilon/160\). As \(0<\epsilon≤1/4\),
\(s-\delta-\delta_><-\epsilon\) with strict ample reserve (indeed <−1.9 ε). Thus (6) ≤NS L^-ε/2 after absorbing L^o; S≥const and \(S^{1/2}\ll S\). Simpler unrestricted full variance (3) alone gives o(NS) because δ>s, but (5) supplies stronger strict exponent. 

## 4. Remove true marked contribution by direct signed short-ramp comparison

Need full actual sum (1), not just Uη. As B46 §3 direct pure ramp, for marked P=a h with K0 band primes and \(\rho_T(h)\) exact amplifier, split every d=d_a d_h. Now ramp v=t−log d, all |v|≤O(L); use same continuous compact \(W_L(v)\), Fourier t-frequency u truncated N^5, L1 O(L). On good squarefree band support a,h coprime and \(\mu(P)=\mu(a)\mu(h)\). a-side \(\mu(a)\mu(d_a)d_a^{-iu}\) multiplicative for each fixed band subset; γ(h)=\(\mu(h)\rho_T(h)\sum_{d_h|h}\mu(d_h)d_h^{-iu}\) (times scalar \(e^{iut}\)), absolute≤τ(h), cap and divide by L^D. Cap tail and bad band squared cost from B46 τ moment estimates; set D and K0 large fixed depending desired log-accuracy and η. Thus B20/B23 (justified for these params in B46) gives marked difference \(\sum_{\mathrm{marked}}(\Lambda-\Lambda_w)\mu(P)F_t(P)\ll_A NL^{-A}\), uniformly t≤L^s, I. Nonunit n exceptional p|N powers negligible at this whole weight.

Signed model removal: B46 §3.2 exact Cramér argument works even easier since d≤e^t≤\exp(L^s)=N^{o(1)}, not sqrt. For u|P (Bonferroni event u=N^o from exact U0 occupancy), fix l=[d,u]=N^o, µ(P)µ(d)=µ(l)µ(d)µ(j) on P=l j, (j,lN)=1. e0|n in Cramer expansion truncated at N^.01, if (e0,l)>1 impossible with unit l, else j≡Nl^-1 (e0), standard Dirichlet orthogonality and GRH reciprocal L/Perron uniform interval bound \((N/l)^{3/4}N^{.01}\). Actual logweight t−logd constant for each d, ≤L. Sum d count N^o (or ∑d^-3/4=N^o), e0 count N^.01, u count N^o ⇒ \(N^{.77+o}\), cap exponent unused. Full u=1, exact U0 via finite occupied-set inclusion-exclusion and Bonferroni (same B46, degree O(ℓ), omission absolute weighted τ, no erroneous multiplying log-error by N^o). Large e0 tail prior to expansion controlled by w-smooth-part Rankin plus fixed τ(n),τ(P) moments; independent t. Thus full Λ_w signed F_t and its Uη part both \(O_A(NL^{-A})\), marked model too. True marked \(\sum\Lambda\mu F_t\) arbitrarily log small. 
Combine with (6) to get (1) for central I. Outside central, \(|F_t|\le L\tau(P)\), so by Cauchy weighted endpoint count O(N/L^C) and τ² moment ⇒ cost \(\le NL^{O(1)-C/2}\), C sufficiently large fixed. n≠unit only p|N prime powers: O(L²) count ×N^o negligible. Thus all integer I (arbitrary clipping at endpoints) uniform. GRH condition explicit.

## 5. Significance and limitation

This is a new actual parity-selective first moment, **not** random-phase model: a true von Mangoldt weight, true Mobius parity, true growing divisor ramp, reachable to \(t=L^{1/2-\epsilon}\). It quantitatively constrains the signed short-divisor measure underlying B46 low frequency transform, where active prime logs can be of scale \(\gtrsim L^{1/2-\eta}\). But D1 center threshold is \(t\asymp L\), and its term intercept \(\log P/2\) times step can enlarge short signed errors; (1) alone cannot be integrated/continued up to center by pretending parity measure nonnegative. Nor does (1) by itself force exact even Ω=4 primes. Need actual new moment/correlation in remaining polynomial divisor ranges to approach (8) of B46. 
The full quadratic upper (3) also supplies stronger low-t cost for a future re-proof of B33 unsigned centered powers with larger near-extremal bands (e.g. integrate up to t=L^ξ with ϑ<ξ<2/3 by full Cauchy \(O(N S^{1/2}L^{3ξ/2})=o(NS L)\)); this manuscript focuses on signed actual result (1) and does not invoke B33 larger support without further proof.

## 6. finite arithmetic

[verify-B47.mjs](verify-B47.mjs), [verification.json](verification.json): 50 exact integer rational checks of δ and δ_> margins for ε grid .01,.02,...,.25; analytic proof covers all fixed ε in stated interval. No Lean run, no experimental asymptotic inference.
