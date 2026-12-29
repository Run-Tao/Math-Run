# B31：continuum geometry 的明确 parity-model 障碍（GRH）

2026-12-29｜接 [B30](../../30-continuous-factor-geometry/B30/B30-continuous-cutoff-geometry-GRH-zh.md)、[B29](../../29-exact-center-ramp/B29/B29-exact-center-weighted-ramp-GRH-zh.md)。本稿构造一个**非真实素数权重**，在所有中央 prime P=N−n 处为零，却同时满足 B20 amplified comparisons（精确）、B21 parity-correlation 的相同量级，以及 B30 continuum 正测度的全部短 ramp 矩条件（GRH 下，任意预给 log 精度）。因此这些已建立的约束作为抽象权重条件仍不足以推出 Goldbach；不能仅靠增加 θ 或重新组织其几何 LP 得到正 prime mass。它**不是**实际 Λ 或 Goldbach 的反例，不声称满足真实素数的所有 BV/筛法/分布条件。

## 1. 构造和定理

保持 B20–B30 标准 bands、中央区和参数。偶数 N，L=log N，ℓ=log L，w=L^{B_*}，Λ_w(n)=c_w 1_{(n,Π_w)=1}，Π_w=∏_{p≤w}p，c_w=∏_{p≤w}(1−1/p)^{-1}≪ℓ。band primes p⊥N 且 f=e^{L^κ}≤p≤exp(L^ϑ)，0<κ<ϑ，2ϑ+3κ<1；ω̃(P) 为 occupied band count，K0 固定。所有判断限制于 P,N−P≥N/L^C、(P,N)=1。设 U(P)=1_{ω̃(P)<K0}，
\[
 A_N(P)=\Lambda_w(N-P)[1+\mu(P)U(P)].
\]
其它域外置零。用 n=N−P，I 为任意中央整数子区间，J=N−I。以下均统一于 I 和固定 compact θ∈[θ0,θ1]⊂(0,1/2)，指定任意 A>0，参数如 B30 可取足够大，选定后统一 θ,I（并可同时满足 B20 所需的更高 log 精度）。定义
\[
 F_\theta(P)=\sum_{d|P}\mu(d)(\theta L-\log d)_+.
\]
**结论：**
* 0≤A_N≤2Λ_w；每个中央 prime P 均 A_N(P)=0（P远大于 band primes，U=1，μ=-1）。marked 时 A_N=Λ_w，故 B20 正确限定的全部 K0-band amplifier 测试恰精确通过，不依其系数。
* \(\sum_{P\in J}A_N(P)\mu(P)\ll NL^{-\gamma}\)，某固定 γ>0，与 B21 的 log saving 同量级（可取更小 γ），任意 I 同时成立；总质量 \(\sum_{P\in J} A_N(P)=|J|+O_A(NL^{-A})\)。
* 对每个上述 θ 和 I，
\[
 \boxed{\sum_{\substack{P\in J\\(P,N)=1}}
 A_N(P)U(P)\mu^2(P)F_\theta(P)=|J|\mathfrak S(N)+O_A(NL^{-A}).}\tag{1}
\]
即与 B30 真素数权重的 continuum 条件相同。step 及 θ log P normalized 版本也满足（固定 log 余量）；模型自身的 floor proof 甚至覆盖 θ=.5 的邻域，而不要求将真实 B30 的 ordinary BV 截断推至 .5。
这里的 GRH 仅用于模型中的 signed μ 项；§4 unsigned floor 主项是无条件 Euler+计数。

## 2. signed 相关性和 ramp 扰动

有精确公式
\[
 A_N\mu=\Lambda_w\mu+\Lambda_w U\mu^2,\qquad
 A_N U\mu^2 F_\theta=\Lambda_w U\mu^2F_\theta+\Lambda_w U\mu F_\theta.
\]
（均在 unit 中央。）
首式第一项由 B21 signed Cramér μ 或 B30 §4 的 d=1 版本得到任意 log saving，第二项正且 ≤B21 少-mark Cramér mass ≪NL^{-γ}。B20 amplified comparisons 只支持 marked，恰为零差，而不需额外定理。总质量：全 unit Λ_w mean |J|+O_A(NL^{-A})（截其 presieve e0≤N^.01，CRT floor 主项、超对数小尾、p|N 大于 w 的整数删去；见 §4 同法 d=j=u=1）；额外 signed Λ_w Uμ 项是下述 d=1 版本。

需证任意 log 小的 \(S_\theta=\sum_{J,unit}\Lambda_w U\mu F_\theta\)。与 B30 §4 原 signed Gα 模型逐式相同，只是改为短 d≤α=N^θ，ramp log(α/d) 不依 P。确切 U expansion 见 §3。截 e0≤N^.01 后，对任一相关 u squarefree、d squarefree、d≤α，令 l=[d,u]，P=l j。保留原 μ sign：\(\mu(P)\mu(d)=\mu(l)\mu(d)\mu(j)1_{(j,l)=1}\)。若 (e0,l)>1 无项（l⊥N）；其余 j≡N l^{-1} mod e0 为单位类。通过 mod e0 角色归一化平均 1/φ(e0)，及 mod lN principal enforcing j⊥lN，B17/B30 GRH reciprocal/perron 对模 ≤N^3 的统一 twisted μ partial sum 给
\[
 \ll (N/l)^{3/4}N^{.01}.
\]
高度可取 N^5，GRH subpower 的 ε 预选足够小。log(α/d)≤L；遍历全部 e0,d,u 而 |u|、#u 均 N^{o(1)}，l≥d，故总
\[
 N^{.02+o(1)}\sum_{d≤N^{\theta_1}}(N/d)^{3/4}
 \ll N^{3/4+\theta_1/4+.02+o(1)}\ll N^{.895+o(1)}.
\]
对于总质量额外 signed Λ_w Uμ，取 d=1 和 weight1，同一证明。整个 e0 tail 必须在 U 的 Bonferroni 多项式层预先处理（下节）；不按 u 逐个乘 N^{o(1)} 的对数误差。

## 3. 确切少-mark指示式、所有尾项的统一预算

设 \(\Pi_b\) 为单个 band prime product，band count 为 O(ℓ)（沿用 B20 standard geometry）。准确
\[
 U(P)=\sum_{T':|T'|<K_0}\prod_{i\in T'}(1-1_{P\perp\Pi_i})
           \prod_{j\notin T'}1_{P\perp\Pi_j}.
\]
展开占用带内乘积后每项为带号 avoidance \(\mathbf 1_{P\perp\Pi}\)，Π 是某些 bands 的并集，项数 ℓ^{O(K0)}。对每Π取偶数 m=2⌈cℓ⌉ 的 Bonferroni
\[
 B_m(P)=\sum_{\substack{u|P,\ u|\Pi\\\omega(u)\le m}}\mu(u)
\]
误差逐点绝对 ≤\(\sum_{u|P,u|\Pi,\omega(u)=m+1}1\)。\(|F_\theta|\le L\tau(P)\)，\(\Lambda_w\le c_w\ll\ell\)，\(\sum_{P≤N,u|P}\tau(P)\le\tau(u)(N/u)O(L)\)。因 H=∑_{p|Π}1/p=O(ℓ)，Bonferroni 总误差 ≤\(N L^{O(1)}(2H)^{m+1}/(m+1)!\)，c 足够大给任意 log saving。相关 u≤exp(O(m L^ϑ))=N^{o(1)}、#u 同样，但不能据此把单个 u 的 O(N L^-A) 误差任意累加。

以下对每个 B_m 同时估尾。|B_m(P)|≤τ(P)：
* squarefree 展开 \(\mu²(P)=\sum_{j²|P}\mu(j)\)，截 j≤B_s=L^b。逐点乘 Lτ(P)^2 c_w 后，以
\[
 \sum_{P≤N,j²|P}\tau(P)^2\le \tau(j²)^2\sum_{k≤N/j²}\tau(k)^2
 \ll \tau(j²)^2 N L^3/j² .
\]
故 j>B_s 总尾 ≪N L^{O(1)}B_s^{-1/2}（取固定 divisor exponent 足够小）；b 可任意大。j 截后系数绝对≤τ(P)。
* 对 full Λ_w 的 presieve，e0≤N^.01 cutoff：存在 squarefree e0|n, e0|Π_w, e0>N^.01 蕴含 rad_w(n)>N^.01。这一坏集合大小幂小：固定 0<σ<1/(2B_*)，\(\sum_{n≤N}\prod_{p≤w,p|n}p^\sigma\le N\prod_{p≤w}(1+(p^\sigma-1)/p)\le N\exp(O(L^{1/2}))\)（nonnegative divisor expansion）。Markov 得 \(\ll N^{1-.01\sigma+o(1)}\)。乘 fixed powers τ(P),τ(n),L 的坏集合总量仍幂小（Cauchy/Hölder 和常规 fixed divisor moments）；即使在 squarefree 截断与 B_m、ramp 同时出现时也适用。
* unit 限制：暂在原 Λ_w(n) 正权时，将 d,j,u 限于 ⊥N（unit 原本如此），随后取消 P⊥N 指示，误差只可能由 p|N, p>w, p|P；p≤w 已被 Λ_w(n) 精确杀掉。固定 powers τ(P)^k 在这些数上的总量 \(\ll N L^{O(1)}\sum_{p|N,p>w}1/p\ll NL^{O(1)}/w\)。在 B_m 和 j,d 截断后最坏仅固定 τ powers。取 B_* 足够大可任意 log 小。再作 full Λ_w e0 展开截断（e0允许 p|N，保证 CRT局部精确）。signed §2 亦可保留 unit mask 用角色，不必此步。

以上尾均按整个 B_m 聚合，再乘 ℓ^{O(K0)} exact occupancy terms，未丢 N^o factor。

## 4. 全 unsigned 模型主项及非平凡 u 的消失

对固定 avoidance expansion B_m，处理
\[
 \sum_{P\in J,unit}\Lambda_w(N-P) B_m(P)\mu²(P)F_\theta(P).
\]
截 j≤B_s、d≤α、e0≤N^.01，去 unit mask（§3），保留 (dju,N)=1。令 t=[d,u]、q=[j²,t]。q⊥N。约束 P≡0 mod q、N−P≡0 mod e0 若(e0,q)>1 无解，否则 CRT 恰 \(|J|/(q e0)+O(1)\)。所有 floor errors 总和
\[
 \ll N^{\theta_1+.01+o(1)}
\]
因为 u N^o，j≤L^b，log weight及 c_w 并入 N^o。同一公式可覆盖 θ1 稍大于 .5（仅模型，不是实际 prime Λ 的 BV）。

### 4.1 聚合绝对系数（必要，绝不能 N^o × 单项 log error）

对于 squarefree j,t, \(\phi([j²,t])=j\phi(j)\phi(t)/\phi((j,t))\)。分 d=d1 d2，d1|u，(d2,u)=1，t=u d2，且 \(\phi((j,t))=\phi((j,u))\phi((j,d2))\)。利用
\(\phi((j,d2))\le\sum_{r|j,r|d2}\phi(r)\)，\(\sum_{m≤x}1/\phi(m)\ll\log(2x)\)（由 multiplicative divisor expansion），得
\[
 \sum_{\substack{d≤\alpha\\\mu²(d)=1}}\frac1{\phi([j²,d,u])}
 \ll L\,\frac{\tau(u)\phi((j,u))\tau(j)}{j\phi(j)\phi(u)}.
\]
将 u 放宽至所有 squarefree band product（上界正）：
\[
 \sum_{u|\Pi}\frac{\tau(u)\phi((j,u))}{\phi(u)}
 =\prod_{p|\Pi,p|j}3\prod_{p|\Pi,p\nmid j}(1+2/(p-1))
 \ll 3^{\omega(j)} L^{O(1)}.
\]
故所有 u,d,j 的绝对 1/φ(q) 系数和 ≪L^{O(1)}，用收敛 \(\sum_j\tau(j)3^{\omega(j)}/(j\phi(j))\)（fixed divisor subpower bound）；j>B_s 尾 ≪L^{O(1)}B_s^-1/2。log(α/d) 与 exact occupancy 项数亦 polylog。由此可在 CRT main 中扩 j 至无穷。

e0 main 扩至全部 Π_w：\(\sum_{e0|Π_w,\ e0>N^{.01}}1/e0\ll N^{-c+o(1)}\)（同固定 σ Rankin: N^(-.01σ)∏(1+p^{-1+σ})），结合上面的 aggregate 1/φ(q) 预算即可。每个 q 的局部 presieve 主因子
\[
 \frac{c_w}{q}\sum_{\substack{e0|\Pi_w\\(e0,q)=1}}\frac{\mu(e0)}{e0}
 =\frac1{\phi(q)}\prod_{p|q,p>w}(1-1/p)
\]
对原 j≤B_s 时 q≤N^{\theta_1+o(1)}，故相对误差 O(L/w)，配合 aggregate polylog 可任意 log 小。**顺序**：先扩 e0、用上式和 O(L/w) 替换其局部因子，再扩 j；不可将 q≤N^O(1) 无依据用于无穷 j。unit p|N,w外的影响已在 §3 绝对误差中支付。

### 4.2 Euler 局部平方自由因子

定义
\[
 A_0(N)=\prod_{p\nmid N}(1-1/[p(p-1)]),\qquad
 a(p)=\frac{p-1}{p²-p-1}\quad(p\nmid N),\qquad
 a(t)=\prod_{p|t}a(p)\quad(t\ {\rm squarefree}).
\]
N偶故 p=2 不在乘积。对 squarefree t⊥N，绝对收敛 j Euler
\[
 \sum_{(j,N)=1}\frac{\mu(j)}{\phi([j²,t])}=A_0(N)a(t).
\]
局部 p∤t 主项 1−1/[p(p−1)]；p|t 时 1/(p−1)−1/[p(p−1)]=1/p。因此 fixed u 主项
\[
 |J|A_0(N)\sum_{\substack{d≤\alpha\\(d,N)=1}}\mu(d)a([d,u])\log(\alpha/d)
 =|J|A_0(N)a(u)\sum_{d_1|u}\mu(d_1)T^a_{Nu}(\alpha/d_1),\tag{2}
\]
其中 \(T^a_Q(x)=\sum_{d≤x,(d,Q)=1}\mu(d)a(d)\log(x/d)\)（此 a(d) 按 squarefree support；非 squarefree μ=0）。拆分 d1|u，d2⊥uN 精确，没有丢 gcd 或 cutoff。

### 4.3 均匀 logarithmic summatory 的常数消失

所有 d1|u 皆 ≤N^{o(1)}，x=α/d1≥N^{θ0-o(1)}，Q=Nu≤N^{1+o(1)}。Dirichlet series
\[
 \prod_{p\nmid Q}(1-a(p)p^{-s})=\zeta(1+s)^{-1}H^a_Q(s)
\]
其中 H 的 Euler 系数 h(p^k) 为 p^-k（p|Q）及 \(-p^{-(k-1)}/[p(p²-p-1)]\)（p∤Q，k≥1）。p=2 永远 p|Q。与基本 \(T^*_1(y)=\sum_{m≤y}\mu(m)m^{-1}\log(y/m)=1+O(e^{-c\sqrt{\log y}})\)（或经典零点自由区任意log余量，B9/Mertens integrated form）卷积，得到统一
\[
 T_Q^a(x)=H^a_Q(0)+O_D(L^{-D}).\tag{3}
\]
细节：∑|h_Q(k)|≪∏_{p|Q}(1-1/p)^{-1}≪L^{O(1)}。在 k≤√x 的 base 余量为超任意 log 小；k>√x（包括延 extend H(0) 到无穷）用固定 Rankin σ=1/4，∑|h_Q(k)|k^σ≤exp(O(L^{1/2}))=N^{o(1)}：p|Q 分 p≤L² 和 p>L²，∑p^-3/4≪L^{1/2}+O(1)，非 Q primes 乘积绝对收敛。base 有全局有界 residual（小 y 包进绝对常数），因此大 k tail 是幂小。该 (3) 完全统一 u,d1,x；无需假设 u 固定、亦未乘 N^o 个独立 log errors。

代 (3) 入 (2)：若 u>1，\(\sum_{d1|u}\mu(d1)=0\)，故固定 u 的 constant 主项**恰消失**。u=1 则主项
\[
 |J|A_0(N)H^a_N(0)=|J|\mathfrak S(N).
\]
后一 Euler equality：p∤N local \(A_p(1-a(p))/(1-1/p)=1-1/(p-1)^2\)；p|N local \( (1-1/p)^{-1}\)，包括 p=2。所有 (3) 余量的总系数
\(\sum_{u|\Pi}a(u)\tau(u)=\prod_{p|\Pi}(1+2a(p))\ll L^{O(1)}\)。
故可任意选 D 使整个 avoidance 的 unsigned sum ≡ |J|𝔖(N)+O_A(NL^-A)。每种 avoidance B_m 的 u=1 系数为1，代回准确 occupied-set 展开，其 net coefficient
\[
 \sum_{|T'|<K_0}\sum_{V\subseteq T'}(-1)^{|V|}=1
\]
（仅 T'=∅ 非零）。这证明
\[
 \sum_{J,unit}\Lambda_w U\mu² F_\theta=|J|\mathfrak S(N)+O_A(NL^{-A}),
\]
而 §2 signed Λw U μ Fθ 任意 log 小，合得 (1)。**所有误差在 u 的真实 aggregate 上处理**。这一点是把模型从启发变为可证明约束实例的关键。

## 5. step、normalized geometry、边界声明

B30 (2) 的线性化
\[
 F_{\theta+\ell/L}(P)-F_\theta(P)=\ell\sum_{d|P,d≤N^\theta}\mu(d)+
 O(\ell\,\#\{d|P:N^\theta≤d≤N^\theta L\})
\]
仍适用于该模型。后者在 U(P)=1 上用 B28 双筛的**普通整数**版本即可：按 <K0 个允许 occupied bands 的 ℓ^{O(K0)} 种 union，d 与 h=P/d 均避开所有其他 bands；missing-band harmonic H≥δℓ（固定 δ>0，见 B21/B28）。d∼N^θ、h∼N^{1−θ} 均固定正幂。正 Bonferroni/基本上筛给 harmonic d window \(O((\ell+1)L^{-\delta+o(1)})\)，并对每 d 的 h interval 放宽至 1≤h≤N/d，整数避带计数 \(\ll (N/d)L^{-\delta+o(1)}\)（所有截断模 N^o、固定正幂区间 floor error 幂小；同 B28），无需 prime n 条件。乘 A≤2c_w≪ℓ，得 near-divisor 总量 ≪NL^{-2δ+o(1)}。因此 θ 矩条件作差、除 ℓ，统一 step prefix ≪NL^{-η}，η<2δ。θlogP−θL=O(ℓ) 且总变差 O(ℓ) 的 Abel 和同 near windows 修正给 normalized factor geometry 主项 |J|𝔖+o(NS)。在 θ=.5 的邻域模型自身 (1) 仍成立（§4 floor bound），故甚至包含由 B29 center 提示的归一化半阈值矩；不把这一模型 extension 当成实际 Λ 的无条件结论。

结论：用 A_N 代替 Λ(N−P) 定义 B30 的正 factor measure，所有上述 ramp 约束都相同，prime P 质量却严格为零，且 amplified marked comparison 与 global μ-correlation 也不排除之。该模型**不被声称满足真实素数的全部射影性质**（尤其 ordinary BV、prime-pair 或更高相关条件未验证）；不是 actual Λ 的 counterexample，也不是强哥德巴赫不存在的证据。它给出一道精确的方法障碍：仅用已证线性矩族和这些 amplifiers/parity 条件，不足以强迫正 prime mass；下一步必须引入能区别 A_N 与真 Λ 的额外算术信息，而非纯增加 θ 的方程数。

## 6. 精确有限复验

[verify-B31.mjs](verify-B31.mjs)、[verification.json](verification.json) 实际 V8 执行：BigInt rational 的28个 local Euler 检验，7280个 conditional split，806个 φ overlap，36个 occupancy 常数，4988个 exact integer toy weight/parity 检验，全部通过。仅 finite algebra verification，不是 asymptotic 或 GRH 的机器证明；未运行 Lean。
