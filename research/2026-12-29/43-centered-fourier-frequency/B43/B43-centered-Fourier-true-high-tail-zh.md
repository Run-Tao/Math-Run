# B43：真实中心 signed ramp 的乘性 Fourier 表示与高频尾消去

2026-12-29｜接 [B28 double sieve](../../28-double-sieve-and-two-primes/B28/B28-double-sieve-ramp-and-two-primes-zh.md)、[B29 exact center](../../29-exact-center-ramp/B29/B29-exact-center-weighted-ramp-GRH-zh.md)、[B34 rough reduction](../../34-rough-centered-residual/B34/B34-single-small-prime-elimination-GRH-zh.md)。本稿不是 unsigned moment model：直接对**真实 Λ 权**的 centered signed composite remainder 建立 exact one-dimensional multiplicative Fourier 公式，并以 corrected Henriot upper bound 消去其高频 tail。与原 B28 的 ϑ=1/4 相容，不需要扩大 ϑ 到 .49，不需要重新借用 B42 的 ϑ<1/5 quadratic extension。高频估计自身无条件，代入 B29 全 remainder 则仍承接 Dirichlet GRH 条件。低频仍需要新真 parity cancellation。

## 1. Exact centered Fourier formula

偶 N，L=log N, ℓ=log L, P=N−n，取 B29 的中央域 n,P≥N/L^C 及任意 I。P squarefree, (P,N)=1, k=ω(P)≥2。令
\[
 D_1(P)=\sum_{d|P}\mu(d)(\tfrac12\log P-\log d)_+,\quad
 W_t(P)=\prod_{p|P}2i\sin(t\log p/2).
\]
用 \(x_+=(x+|x|)/2\)、\(|x|=(2/\pi)\int_0^\infty(1-\cos(tx))dt/t²\)。因 k≥2，\(\sum_{d|P}\mu(d)=0\) 与 \(\sum_{d|P}\mu(d)\log d=0\)，而
\[
 \sum_{d|P}\mu(d)e^{it(\frac12\log P-\log d)}
 =e^{it\log P/2}\!\!\prod_{p|P}(1-e^{-it\log p})
 =W_t(P),
\]
因此
\[
 \boxed{D_1(P)=-\frac1\pi\int_0^\infty \Re W_t(P)\frac{dt}{t²}.}\tag{1}
\]
Near t=0, W_t=O_P(t^k)，故 integral absolutely convergent（无不合法交换）；∞由 \(|W_t|\le2^k\) 也绝对可积。k odd 时 W purely imaginary，恰复现 B29 的 odd-composite zero。k even 时 μ(P)=1。k=1 **不可**使用 (1) 的 affine cancellation，因为 ∑μ log d≠0；prime P 单列 \(D_1(P)=\frac12\log P\), μ(P)=−1。非平方自由 μ(P)=0。

## 2. 与真实 B28 bands 兼容的具体参数

固定
\[
 \vartheta=\frac14,\quad \kappa=\frac1{1000},\quad
 c=8^{1000},\quad a=\frac{3}{100},\quad
 r=\frac{\log c}{\log(8c)}=\frac{1000}{1001},
 \quad \delta=(\vartheta-\kappa)r .
\]
c 很大但是真正固定常数（渐近定理而非实算参数）；\(\vartheta=1/4\)、\(2\vartheta+3\kappa<1\)、δ>κ，与 B28 §1 exactly admissible。原 bands 起点 \(f=e^{L^\kappa}\)，\(w_1=L^\kappa,w_{i+1}=8c w_i\)，位于 \([e^{w_i},e^{c w_i}]\) 并截到 \(e^{L^\vartheta}\)；保留 p⊥N。K0 为 B20/B26 预先指定的固定充分大常数。少标记集合
\[
 \mathcal U(I)=\{n\in I:(P,N)=1,\ \varpi(P)<K_0\}.
\]
它被至多 \(\ell^{O(K_0)}=L^{o(1)}\) 个 allowed-band configurations 覆盖：每一 configuration 中 P 避开除 <K0 可占 bands 以外全部 band primes 的乘积 Π。由 B28 (1)
\[
  \sum_{p\mid\Pi}1/p=\delta\ell+O_{K_0,c}(1).
  \tag{2}
\]
p|N 的删除不会污染：p≥f 时 ∑_{p|N,p≥f}1/p≤L/f=o(1)。所有上界逐 configuration 非负相加，合法重计；不尝试逐个 P 删除有号项。

**定理（unconditional high Fourier tail）。** 对实际 \(\Lambda(n)\) 权，统一于 N、I：
\[
 \boxed{\int_{L^{-a}}^\infty
 \sum_{\substack{n\in\mathcal U(I)\\\mu^2(P)=1,\ \omega(P)\ge2}}
    \Lambda(n)|W_t(P)|\frac{dt}{t²}
 \ll NS(N)L^{-1/100}.}\tag{3}
\]
同样适用于 U0 的任意物理子集（如 B34 y-rough 或 even only）。此为 absolute Fourier tail 的真正 uniform 强消去，不是数值观察，亦不证明 low t sign。下面严证。

## 3. 所需 shifted multiplicative upper bound，原文与适用性

使用 K. Henriot, *Nair–Tenenbaum bounds uniform with respect to the discriminant*, Math. Proc. Camb. Phil. Soc. 152 (2012), 405–424 ([arXiv:1102.1643, Theorem 5/Corollary 1 or 2](https://arxiv.org/pdf/1102.1643)), 以及作者的 [2014 **Erratum**](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B0BD208D979495FE06B8192209E710EA/S0305004114000280a.pdf/nairtenenbaum-uniform-with-respect-to-the-discriminanterratum.pdf) (157,375–377)，使用修正后的共同 CRT 条件 (0.1)–(0.2)，以及 leading coefficient × discriminant。下界 theorem 不需要，不用其 positivity hypotheses。

具体设 \(g_t(p)=|2\sin(t\log p/2)|\), squarefree multiplicative
\[
  f_2(P)=\mu^2(P)1_{(P,N\Pi)=1}\prod_{p|P}g_t(p),
\qquad
 f_1(n)=1_{p|n\Rightarrow p>N^{1/100}} .
\]
两个 nonnegative multiplicative 函数属于同一个固定增长类（f1≤1,f2≤2^{ω}≤τ, \(f_2(p^j)=0\) for j≥2, τ(n)≪_ε n^ε）。修正 (New Theorem 5) 的 \(\mathcal M_2(A,B,\varepsilon)\) 取 \(F(n_1,n_2)=f_1(n_1)f_2(n_2)\)，其 G 可取 F，自有任意 coprime submultiplicativity 等号；固定 A=2,B=B(ε)，ε 充分小，**常数不依 t,N,Π**，非要求 f2(p) bounded below。选 primitive linear forms \(Q_1(X)=X,Q_2(X)=X-N\)，使用 \(|Q_2(n)|=P\)（n<N）；两 form 的 degree sum g=2，leading coefficient 1，根不同，\(D^*=N²\)。在中央域按 dyadic n∈(x,2x] 分块，上界可扩至完整 block（如跨过 N 则只估 n<N，也可用 |Q2| 并排除 Q2=0；n=N 的 singleton 不属于实际域）。为避免任何 0 问题，对最高块用终点≤N−1、起点 x≤N/2，长度≍x；其余 full dyadic 块至 N/2。有 \(x≥N/(2L^C)\), \(y\asymp x\); choose α=1/2, δ_H=1/2, hence \(x>C_0\|Q\|^{δ_H}\), \(x^\alpha≤y≤x\) 终成立。这里 δ_H 是 Henriot coefficient-size 参数，与 band δ 不同。

对 p>2，原 \(\rho_Q(p)=2\) if p∤N, =1 if p|N。产品
\[
  \prod_{2<p≤x}(1-\rho_Q(p)/p)
  \ll L^{-2}\mathfrak S(N)
\]
由 Mertens 及 \(\prod_{p>2}(1-1/(p-1)^2)\) 收敛和 \(\mathfrak S(N)=2C_2\prod_{p|N,p>2}(p-1)/(p-2)\)。p=2 固定因子按原 g>2-free product（本例 g=2 即 p>2）处理。x≍N/polylog 和 N 的遗漏尾 primes 不损 upper；L_x∼L。

**关键 bad primes p|N 的 exact Δ 无损。** Corollary1 corrected CRT local \(\tilde\rho_R(p^{\nu_1},p^{\nu_2})\) 要求 \(p^{\nu_i}\parallel Q_i(n)\)，且若 p divides other factor but not this one，则 p must NOT divide this form（erratum (0.1)）。只需 \(0≤\nu_i≤\deg Q_i=1\) 的 Δ terms（也可直接上界全 local powers）。若 \(\nu_2≥1\), f2(p^{ν2})=0 由 unit mask；若 \(\nu_1≥1,\nu_2=0\)，p|Q1(n) 与 p|N imply p|Q2(n)，违反 corrected (0.1)。因此唯一 nonzero term \((\nu_1,\nu_2)=(0,0)\) 是1：Δ=1。即使只采用旧上界 ρ̂（erratum 说明其 upper valid），此处 p≤N^.01 的 f1(p)=0，remaining p|N,p>N^.01 至多100个，亦只给 O(1)，但本稿使用 corrected exact factor。p=2|N 同样。无 \(S(N)^C\) 损失。

Corollary1 的 good p Euler sum（或 corrected form 由 theorem5 对各 local powers 直接得）至多
\(\prod_{p≤x,p\nmid N}(1+\sum_{j≥1}f_1(p^j)/p^j+\sum_{j≥1}f_2(p^j)/p^j)\)；因 Q_i linear \(\rho_{Q_i}(p^j)=1\)，且 gcd disjointness 仅放宽使 upper 增大。j≥2 的项 O(1/p²) uniform，f2 的 j≥2 全零。Σ f1(p)/p≤Σ_{N^.01<p≤N}1/p=O(1)。所以
\[
 \sum_{x<n≤x+y} f_1(n) f_2(P)
 \ll \frac{x S(N)}{L^2}\exp\left(\sum_{p≤N,p\nmid N\Pi}\frac{g_t(p)}p\right).
\]
实际 n prime in central n>N^.01 ⇒ f1(n)=1，Λ(n)≤L；数个 dyadic blocks 的 x 合计 O(N)。actual prime powers n=q^j,j≥2 数 O(N^.5 L)，f2(P)≤τ(P)=N^{o(1)} uniform，因此
\[
 \boxed{\sum_{\substack{n\in I\\\mu²(P)=1,(P,N\Pi)=1}}
  \Lambda(n)|W_t(P)|
  \ll \frac{NS(N)}{L}\exp\left(\sum_{p≤N,p\nmid N\Pi}\frac{g_t(p)}p\right)
       +N^{1/2+o(1)}.}\tag{4}
\]
定义 W for squarefree k≥2 以外亦同乘积；只为上界可包含 primes P。无 GRH/no model reweight。

## 4. Uniform weighted prime harmonics，t∈[L^-a,L³]

记 \(m=4/\pi\)。Periodic function \(g(v)=2|\sin(v/2)|\) 的 period 2π、平均 m、zero-mean primitive bounded O(1)；因此对于 0<A≤B,
\[
 \int_A^B (g(tu)-m)\frac{du}{u}=O(1/(tA))\quad(t>0).
 \tag{5}
\]
这由 primitive \(G(tu)/t\) 的 integration by parts 直接给，不使用随机相位。

先处理 p<f=e^{L^\kappa}，不管 t 大小，用 g≤2 与 Mertens：
\(\sum_{p<f}g_t(p)/p≤2\kappa\ell+O(1)\)。
注意这**不是 O(1)**。对 p≥f，classical ζ zero-free PNT \(π(z)=Li(z)+O(z e^{-c'\sqrt{\log z}})\)。在任意 subinterval [e^A,e^B]⊂[f,N] 通过 partial summation：
\[
 \sum_{e^A<p≤e^B}g(t\log p)/p
 =\int_A^B g(tu)\frac{du}{u}+O_{\kappa,B_0,A_0}(L^{-A_0})
 \quad(0<t≤L^{B_0}, B_0=3)
 \tag{6}
\]
任意 fixed A0。严格：g(tu) 绝对连续、a.e. derivative ≤t；在原 p 变量 \(g(t\log z)/z\) derivative ≤(t+2)/z²，PNT error 总 ≤\(O((t+2)\int_A^\infty e^{-c'\sqrt u}du+e^{-c'\sqrt A})=O_A(L^{-A_0})\)，since A≥L^κ, exponential beats any polylog. 各 endpoints 若整数/素数边界，差 O(1/f) harmless。bands number O(ℓ) 可乘此误差。

令 \(U=\max(L^\kappa,1/t)\)。当 U>L^κ，所有 f≤p<e^U 有 g(tlogp)≤tlogp，故这段 ≤\(t\sum_{p≤e^U}\log p/p\ll tU=1\)；当 U=L^κ 此段空。于是 full band-unrestricted p≥e^U 的 contribution \(m(\log L-\log U)+O(1)\)，by (5)(6). 我们要减去 actual forbidden Π 中 p≥e^U 的 weighted harmonic。各完整 forbidden bands 经截断到 [U,L^ϑ] 后是 disjoint intervals in u；lower endpoints 除至多第一个 partial band 外为几何进展 \(w_{i+1}=8cw_i\)。又 tU≥1，故 (5) cumulative error \(\sum O(1/(t w_i))=O_c(1)\)（**不是乘 ℓ**），first partial endpoint≥U also O(1)。p|N excluded loss O(L/f)；少数 allowed bands 已在 Π 定义排除。ordinary harmonic (2) 的 low-u omitted part ≤\(\log(U/L^\kappa)+O(1)\)（Mertens full primes majorant）。所以
\[
 \sum_{p\mid\Pi,\log p≥U}\frac{g_t(p)}p
 \ge m[\delta\ell-\log(U/L^\kappa)]+O_c(1).
\]
U≤L^a (since a=.03>κ, t≥L^-a)，a<ϑ, 且 δ>a−κ，括号真正正；即使不正，仍形式 lower bound。合并：
\[
 \sum_{p≤N,p\nmid N\Pi}\frac{g_t(p)}p
 \le \big[2\kappa+m(1-\kappa-\delta)\big]\ell+O(1).
 \tag{7}
\]
这里 log U 代数恰消，允许 a≫κ，未假设每小素数的振荡平均。若只估 p<f 的 term，可忽略其 p|N mask 取得更大 upper。实际约束 N,Π 之余亦只缩小和。

取 \(4/\pi<637/500=1.274\)（例如 π>3.1415）。以 r,ϑ,κ 的 exact rationals 得
\[
 \underbrace{2\kappa+\tfrac{637}{500}
                [1-\kappa-(\vartheta-\kappa)r]}_{B_*}
 =0.95781690909\ldots<0.958,\qquad
 a+B_*<0.99 .
\tag{8}
\]
其中 B_* 的具体值用 verifier BigInt 交叉相乘认证。于是 (4)(7) aggregate over configurations:
\[
 \sum_{n\in\mathcal U(I),\mu²(P)=1}\Lambda(n)|W_t(P)|
 \ll NS L^{B_*-1+o(1)}+N^{1/2+o(1)}
 \qquad (L^{-a}≤t≤L³).
\]
积分 dt/t² cost ≤L^a，\(B_*-1+a<-0.01218\)，L^o 可吸入留 \(L^{-0.01}\) 的严格余量。对 t>L³ 不需任何 oscillatory PNT，\(|W_t(P)|≤2^{ω(P)}≤τ(P)\)，\(\sum_{P≤N}\Lambda(N-P)τ(P)\le L\sum_{P≤N}τ(P)\ll NL²\)。integral tail ≤NL^-1。得 (3)。

## 5. 回插 B29、实际 parity 剩余项的变化

B29 选其 B20/B26/B28 允许统一参数（同本稿 ϑ=1/4，κ=.001，c固定大；D1,D2 与 K0 均按需要固定）。B34 的独立 k=1 rough removal 允许 ϑ=1/4；可选 σ<δ 小常数，(3) 对 rough subset automatically holds。若采用 B42 的 ϑ<1/5 common bands，不可凭本稿数字就宣称同样尾省；本稿与 B29 兼容，不与 B42 较小 ceiling 混用。

B29 条件性 exact center \( \mathcal E_\alpha(I)=-\sum_{\mathcal U(I)}\Lambda(n)\mu(P)D_1(P)+o(NS)\)。令 \(G_\Lambda(I)\) 为 prime P contribution \(\sum_{n\in I,P\ {\rm prime}}\Lambda(n)\log P\)；prime P 在中央必 unit（p|N 的 prime power exception negligible），且至多一个 occupied band，所以 K0≥2 时自动 U0，实际上 P≥N/L^C≫e^{L^\vartheta}、0 marks。由 (1)(3),
\[
 \boxed{\mathcal E_\alpha(I)
   =\tfrac12 G_\Lambda(I)
     +\frac1\pi\Re\int_0^{L^{-3/100}}
          \sum_{\substack{n\in\mathcal U(I)\\ \mu^2(P)=1,\ \omega(P)\ge2}}
          \Lambda(n)W_t(P)\frac{dt}{t²}
     +o(NS).}\tag{9}
\]
若先 rough 化，和域加 R_y(P)=1，prime P unaffected。B29 原 ΛΛ proper prime powers P 不属于 prime-P term，但其 μ(P)=0 或 total \(N^{1/2+o(1)}\) 已通过 B29 控制；本稿 GΛ 定义按 prime P，未误添 proper powers。式 (9) 的 high tail unconditional，但 E transfer 保留 GRH。对奇 k composite，ReW_t=0；偶 k composite 直接 µ(P)=1，sign一致。它只把真实困难压到**低 log-frequency 的 multiplicative correlation**，并给明确 frequency ceiling；这一 tail 并非原 circle zero frequency，是中心 divisor geometry 自己的 Fourier 变量。

仍未解决的最小目标：上述 t∈(0,L^−.03] 的 **signed integral** 的单侧 bound at NS scale（不能分别取 abs 后期望 random independent primes）。特别 t~1/L 时其 weight 支撑实际 polynomial prime exponents，仍有 semiprime 与 even Ω≥6 真 signed sectors。对于 fixed t 取 abs generic upper 的 exponent ~4/π，不足直接积分到 0 达成 o(NS)。不得把 (3) 宣称全余项小或 Goldbach。

## 6. finite verifier

[verify-B43.mjs](verify-B43.mjs) 实际 V8 验证512个整数 synthetic log vectors 的 exact Fourier coefficient product / affine vanish / |x| identity，内256个 odd parity zero；另外用 BigInt 验证两个 exact exponent inequalities（B*<.958, B*+a<.99）。[verification.json](verification.json)。有限代数检查不证明 Henriot asymptotic，也未运行 Lean。
