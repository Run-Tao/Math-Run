# B45：真实 signed Fourier 的振荡尾改进至 τ=L^0.77，双重 near-divisor sieve 与 F3 factor-ratio 组合

2026-12-29｜接 [B28 double sieve](../../28-double-sieve-and-two-primes/B28/B28-double-sieve-ramp-and-two-primes-zh.md)、[B43 multiplicative Fourier tail](../../43-centered-fourier-frequency/B43/B43-centered-Fourier-true-high-tail-zh.md)、[B44 order-frequency wedge](../../44-fourier-order-wedge/B44/B44-true-infrared-order-frequency-wedge-zh.md)，并结合 [F3 first-to-later factor gaps](../../F-independent-audit/F3-first-to-later-factor-gaps.md)（F 路独立成果，pin 0dd4541b031f2bd489137d9e6724212690722bad）。B43 控的是高频 **integrand absolute**，本稿改控由单个 divisor 的 cos oscillation 产生的**signed integrated tail**，把真正 normalization cutoff 从 \(τ=L^{.97}\) 大幅提到 \(τ=L^{.77}\)，原 log-frequency \(t=τ/L\) 从 \(L^{-.03}\) 提到 \(L^{-.23}\)。不把有号 covariance/partial interval absolute 化成错误更强结论。上界为真实 Λ、无条件；插回 B29 exact-center 则条件于 GRH。残余 compact finite order 和 growing wedge 仍有 sign cancellation 难题。

## 1. 设置与定理

N偶，L=log N, ℓ=log L, \(P=N-n\)，中央域 \(n,P≥N/L^C\)，I 任意子区间，unit squarefree P，\(k=\omega(P)≥2\)。完全使用 B43 兼容原 B28 的 parameters:
\[
 \vartheta=1/4,\quad \kappa=1/1000,\quad c=8^{1000},\quad
 \delta=(\vartheta-\kappa)\frac{\log c}{\log(8c)}
        =0.24875124875\ldots .
\]
B28/B43 的 U0 few-mark 支撑 \(\varpi(P)<K_0\) 可由 \(\ell^{O(K_0)}\) configurations 覆盖；每个 config 中 P 避开 forbidden band prime product Π、\(\sum_{p|\Pi}1/p=\delta\ell+O(1)\), Π primes⊥N、全部 ≤\(e^{L^{1/4}}\)。K0 固定。写
\[
 x_d=(\tfrac12\log P-\log d)/L,\qquad
 W^\sharp_\tau(P)=\prod_{p|P}2i\sin(\tau\log p/(2L)).
\]
B43 exact \(\Re W^\sharp_\tau(P)=\sum_{d|P}\mu(d)\cos(\tau x_d)\)。设 \(\mathcal A\subseteq\mathcal U_0(I)\) 是任意**固定物理 P 子集**（可随 N，rough condition, factor gap, even/odd order 等均允许，但不能 arbitrary frequency-dependent mask），只含 unit squarefree composites。

**定理。** 对 \(T=L^b\), fixed \(0<b<1\)，uniformly \(\mathcal A,I\)，
\[
 \boxed{
 \left|L\int_{T}^{\infty}\sum_{P\in\mathcal A}
   \Lambda(N-P)\Re W^\sharp_\tau(P)\frac{d\tau}{\tau²}\right|
 \ll NS\,\frac{L^{2-2\delta+o(1)}}{T²}
 }\tag{1}
\]
甚至证明 \(\sum_{P\in\mathcal A}\Lambda(N-P)|L\int_T^\infty\Re W^\sharp_\tau(P)d\tau/\tau²|\) 的同一 upper（更可用于 subset）。特别 b=.77，exponent \(2-2\delta-2b=-.0375024975\ldots\)，因此
\[
 \boxed{|{\rm actual\ signed\ tail}_{\,T=L^{.77}}|\ll NS L^{-.03}.}\tag{2}
\]
与 B43 不同，(1)–(2) **不**声称 \(\int_T^\infty\sum\Lambda|W_\tau^\sharp|\) 有同样强度；利用 τ 上真正 oscillation。无需频率随机性/未知零点相关。

## 2. Uniform near-divisor weighted counting（真实 Λ，全部 D）

记 \(Z(P,d)=|\log d-\frac12\log P|\)。证明对于 \(0≤D≤L/4\),
\[
 \boxed{
 B(D):=\sum_{P\in\mathcal U_0(I)}\Lambda(N-P)
     \sum_{\substack{d|P\\ Z(P,d)≤D}}1
 \ll NS(1+D+\ell)L^{-2\delta+o(1)} .
 }\tag{3}
\]
可仅保留 squarefree/任意物理子集。真正关键是 double banned-band sieve (B28)，这里范围从原 near-cutoff 的 polylog width 推广到任意 D≤L/4。注意 \(\log P∈[L-C\ell,L]\)，因此所有这些 d 落固定 log interval
\[
 d∈[A,B]=[\exp(\tfrac12 L-\tfrac12 C\ell-D),\exp(\tfrac12 L+D)],
 \quad \log(B/A)=2D+O(\ell).
\]
（若 endpoints 非整数直接向外放宽）。A≥\(N^{1/4}/L^{C/2}\), B≤\(N^{3/4}\)；对实际 \(h=P/d\)，亦 h≥\(N^{1/4}/L^{C}\) 及 h≤\(N/d\)。
对每 forbidden configuration Π，d,h 都避免 Π（unit d⊥N）。以下逐配置对正量估计，总重计 \(\ell^{O(1)}=L^{o(1)}\)。

### 2.1 固定 d，h 上 uniform upper sieve

令 \(J=N/d≥N^{1/4}\)，sieve level \(z=J^{1/100}\)，sieve primes \(p≤y=z^{1/8}\)（B28 §2 的 elementary Selberg bound）。全部 Π primes ≤\(e^{L^{1/4}}\ll y\) uniformly d in above range。对实际 n prime in central n≥N/L^C>y，h≤J；禁：
- 若 p∤d，\(N-dh\equiv0\pmod p\) 的唯一根；
- 若 p|d，则 p∤N（d⊥N），无这个禁根；
- p|Π 再禁 h≡0。因 p∤dN, p≥f>2，两个根 distinct，p∈Π 不与 p|d 重叠；
- p=2|N, d unit odd，最多一个根。p|N 的 h unit mask可省略取 upper，不产生不可分 CRT。

故总 forbidden count \(\nu(p)≤2,\nu(p)<p\)。B28 elementary sieve uniform for any integer h interval length O(J), by CRT error \(\ll z²(\log z)^C\), absorbed into main product \(\gg J/(\log J)^2\). 其 hypothesis J 被取 \(N^{1/4+o}\) 而不再专限 \(N^{1/2+o}\)：同一 proof \(2\sum_{p≤y}\log p/p<\frac12\log z\), weights B28 Markov and Selberg identities，任何 J→∞ 都成立；只需 y 大于 all Π primes，及 actual nprime >y。本处 \(\log J\asymp L\)。因此 prime h count
\[
 \begin{aligned}
 &\#\{h≤J: N-dh\ {\rm actual\ central\ prime},(h,\Pi)=1\}\\
 &\ \ \ll J\prod_{p≤y}(1-\nu(p)/p)
 \ll \frac{J}{L}\frac d{\phi(d)}
     \prod_{p|\Pi}(1-1/(p-1))
 \ll \frac{J}{L}\frac d{\phi(d)}L^{-\delta}.
 \end{aligned}
\]
Product equality relative baseline one-root \(\prod(1-1/p)\): missing primes dividing d give \((1-1/p)^{-1}\); Π adds distinct second root relative factor \(1-1/(p-1)\)。All p|Π ≤y。d/φ(d)≤O(ℓ) uniform by classical Mertens maximal order. Multiplying Λ(n)≤L, actual prime weighted h count \(\ll (N/d)\ell L^{-\delta}\). This bound does not require relative AP estimate near sqrt or unknown moduli; only B28 elementary sieve.

### 2.2 harmonic d shell

For dyadic d∈[X,2X] within [A/2,2B], X≥N^{1/4}/polylog, ordinary integer sieve with single forbidden root d≡0 on p|Π (again same elementary B28 proof, d range X large, all bands below sieve primes) gives
\(\#\{d∈[X,2X],(d,\Pi)=1\}\ll X L^{-\delta}\).
Taking partial dyadic intervals by enlarging positively, get \(\sum_{A≤d≤B,(d,\Pi)=1}1/d\ll(1+\log(B/A))L^{-\delta}\)。Combine fixed-d h bound above. Thus per configuration weighted actual prime n contribution \(\ll N(1+D+\ell)\ell L^{-2\delta}\).
Prime powers n=q^j,j≥2: uniformly over all d counts ≤d(P)=N^{o(1)}, number O(N^.5 L), Λ≤L, total \(N^{1/2+o(1)}\), absorbed in (3) even at D=0. Summing configurations and using S(N)≫1, (3) proven. This uses no GRH, not treating \(\mu^2\) or signed factors as independent.

## 3. Far-divisor total count

For whole actual unit squarefree P∈U0, B43 corrected Henriot upper theorem (or B44 (1)) on each config with \(f_2(P)=\mu²(P)1_{(P,N\Pi)=1}2^{\omega(P)}\); local f2(p)≤2 and f2(p)=0 for p|NΠ. Then
\[
  \sum_{P\in\mathcal U_0(I),\mu²(P)=1}\Lambda(N-P)d(P)
  \ll NS\,L^{1-2\delta+o(1)} .
  \tag{4}
\]
Indeed \(d(P)=2^{\omega(P)}\) on squarefree, prime harmonic sum \(2\sum_{p≤N,p\nmid N\Pi}1/p≤2(1-\delta)\ell+O(1)\) by (2) in B43/B28. Henriot baseline NS/L and fixed allowed config count L^o, prime powers negligible. This far bound is strictly on squarefree support, exactly what centered Fourier needs. No new risky external hypothesis.

## 4. Signed oscillatory tail estimate

For each real x, elementary tail kernel
\[
 K_T(x)=\int_T^\infty\cos(\tau x)\,\frac{d\tau}{\tau²},
 \quad |K_T(x)|≤\frac1T,\qquad |K_T(x)|≤\frac{2}{T²|x|}\ (x\ne0).
 \tag{5}
\]
Second by ordinary integration by parts using sinus primitive: boundary≤1/(T²|x|), integral remainder ≤\(2/|x|\int_T^\infty\tau^{-3}d\tau=1/(T²|x|)\)。There is no conditionally convergent integral ambiguity thanks absolute 1/τ². Finite d/P sums therefore exchange.
From exact product expansion,
\[
 \begin{aligned}
 &\sum_{P\in\mathcal A}\Lambda(N-P)
       \left|L\int_T^\infty\Re W^\sharp_\tau(P)d\tau/\tau²\right|\\
 &\qquad\le L\sum_{P\in\mathcal A}\Lambda(N-P)
                  \sum_{d|P}|K_T(x_d)|.
 \end{aligned}
 \tag{6}
\]
Set \(\Delta=L/T=L^{1-b}\gg\ell+1\), \(\Delta=o(L)\). There are three real scales:
1. near \(Z(P,d)≤\Delta\): (3)(5) give upper
\[
   (L/T)B(\Delta) \ll NS (L/T)^2 L^{-2\delta+o(1)} .
\]
2. dyadic annuli \(\Delta≤D≤L/4\), \(D<Z≤2D\) (truncate upper endpoint at L/4), each \(|x_d|≥D/L\), use (3) for shell ≤min(2D,L/4), and (5). Cost per shell
\[
  \frac{2L²}{T²D}\,B(\min(2D,L/4))
     \ll NS L² T^{-2} L^{-2\delta+o(1)} .
\]
Since D≥Δ≫ℓ, \(1+D+\ell\ll D\) uniform. #dyadic shells \(O(\ell)\) absorbed L^o.
3. far \(Z>L/4\), second bound (5) gives \(|K_T|\ll1/T²\); (4) yields
\[
   (L/T²)\cdot NS L^{1-2\delta+o(1)}
   =NS L^{2-2\delta+o(1)}T^{-2}.
\]
Combining (6) proves (1), including stronger sum of abs per-P signed integral. This bound exploits cos oscillation per **actual** divisor, not any average over hypothetical phases. Uniform on arbitrary fixed subset \(\mathcal A\) because (3)(4) are upper bounds positive; also permits difference of a bounded number of tails with lower frequencies≥T if needed (same kernel inequalities), but no claim for arbitrary highly oscillatory τ mask.

Our numerical exponent certificate using exact rational δ, b:
\[
 b=.77,\quad \delta>.23,\quad 2-2\delta-2b=-.0375024975\ldots<-.03.
\]
Asymptotic L^o absorbs strict margin to get (2). [verify-B45.mjs](verify-B45.mjs) gives exact integer cross-product inequalities, plus independent centered complement finite checks. This is mathematically different/stronger **integrated** cutoff than B43 high-frequency absolute integrand; does not imply B43 integrand bound extends down to b=.77.

## 5. Combined true parity geometry with F3 (no signs discarded)

B29 + B43 exact signed centered representation:
\(\mathcal E_\alpha(I)=\frac12G_\Lambda(I)+(L/\pi)\Re\int_0^\infty\sum_{\mathcal U_0,\mu²(P)=1,k≥2}\Lambda(N-P)W^\sharp_\tau(P)d\tau/\tau²+o(NS)\) (GRH). 
B45 allows cut τ≤L^.77 with o(NS) error, even uniformly after arbitrary fixed physical geometry restrictions. B44 IR/compact order outer tails and sharp wedge [.5,2.3] apply to smaller range τ≤L^.77 (all those bounds for nonnegative integrand, so any subset okay). Thus for fixed ε,T0,K, actual equivalent compact plus wedge as in B44 but growing upper cutoff **L^.77 rather than L^.97**. Do not replace signed integral by sum of positive \(D_1\) parts. The F4 independent expected-model investigation cautions this may not even fit budget, not used as theorem.

F3 proves separately for fixed j≥2 and H≥4ℓ, using true prime weights, squarefree k≥j and first sorted factor logs \(l_1=\log p_1≤...≤l_j\):
\[
 \sum \Lambda(N-P)|D_1(P)|1_{l_j≥H l_1}
 \ll_j \frac{NS}{H}\big[1+\log^+(L/H)+(1+\log H)^{j-2}\big].
\]
Choose j=6, \(H=\ell \log(2+\ell)\) for sufficiently large N. RHS=o(NS), including \(\log^+(L/H)\le\ell\) giving \(1/\log(2+\ell)\) and \((1+\log H)^4/H\to0\). F3 deals **whole physical full-frequency** \(D_1\), not partial τ-integral; needed caveat:
- On gap subset \(k≥6, l_6≥H l_1\), full signed integral compensates to o(NS) by F3 and B43 exact (1).
- Its τ>L^.77 **same physical subset** signed tail o(NS) by B45; hence its low τ≤L^.77 signed integral also o(NS). No unjustified inference from whole D1 to an arbitrary fraction of frequencies.
- By B44 absolute outer error on any subset, after proper cutoff the remaining low frequencies may additionally be restricted to \(l_6<H l_1\) whenever k≥6, without missing cancellation outside the retained physical gap sector; objective still retains signs of all even k≥6 within that sector and favorable k4 (as well as the unresolved semiprime component and odd prime favorable half main). On F3 gap sector this removes sum of actual signed integrated compact+growing-freq contribution jointly; do not separately claim each is small independent of the other without additional proof.

Result is a genuine narrower real pointwise parity obstacle: compact finite k frequency and growing \(k\asymp\log\tau\), \(\tau≤L^.77\), first six log-scale ratio \(<\ell\log(2+\ell)\) when k≥6. Semiprime k=2 unchanged, k4 favorable kept. No proof that this geometry forces favorable cancellation, no Goldbach conclusion.

## 6. exact finite verifier

[verify-B45.mjs](verify-B45.mjs), [verification.json](verification.json): actual V8 checks 2 exact exponent inequalities, 5044 centered complement identities on integer synthetic logs. Analytic integration by parts and actual sieve proofs separate; no Lean run in this branch. 
