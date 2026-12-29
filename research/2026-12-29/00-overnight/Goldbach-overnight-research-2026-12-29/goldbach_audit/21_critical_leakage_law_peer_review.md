# 21. 原形臨界全窗的 almost-all Fresnel 泄漏律、精确均方与修复代价：独立审稿
2026-12-29。审查 goldbach_unconditional/critical-leakage-law-and-correction.md §§3–7，逐项与此前16、19、20B/C真谱转移/反定理/修复定理一致。**数学主链通过**，附 limiting-law 分母正下界的一条严格补充。未确立发表优先权；不证明 Goldbach，不给实际 Goldbach exceptions 的计数。

## 0. 审查结论概览

完整原形真实 β 临界 Z_raw，Q_N=⌊N^1/4⌋,η_N=N^-1/2，W₀ 非负实偶 cardinal 支于 (-2π,2π)，b 为任意原允许非负偶光滑 plateau。令
\[
L(\alpha)=\sum_k W_0(\alpha+2\pi k)(1-K_{\alpha+2\pi k})
=\sum_j\ell_j e^{ij\alpha},\quad
J_X=\lfloor X^{1/10}\rfloor.
\]
K 真轴 Fresnel，相位约定见16。证明成立：每个 A>0，有
\[
\boxed{\sum_{X\le N\le2X}\left|\frac{Z_{\rm raw}(N)}{N}
-\sum_{|j|\le J_X}\ell_j\mathfrak S(N+j)\right|^2
\ll_A X(\log X)^{-A}.}
\]
这是实际 additive 谱的 almost-all 算术结构近似，而不只是某 AP 平均。J_X 保证 N+j>0。以下精确全整数/偶数 MS 常数、每个固定 C 强负尾 positive lower density、缓增 primorial AP 上 (1−o(1)) 点均负到 −c logloglogX、任意符合功率均方 saving 修复的 exact difference energy，均通过。该公式**不是**逐点全 N 误差，也不等于 R(N)/N。

## 1. 真实 physical symbol 与低有理弧外的 N 变化

(T) 由已审 true-beta T1 得真实符号 physical per(\hat g_N)(−α)，误差 O_ε(X^77/130+ε +√X log²X)，总平方 fixed-power smaller X³。χ keep real, V 共用且原 h support m≤3X。每孔 A(b) 和 H_{w,v,θ} 的 scaled envelope，e/η≤2 on free parameters(w∈[1,2],v∈[1,√2]), \theta bounded; 所有固定 z 及 w,v 各一次 mixed derivative 有 uniform Schwartz，证明与18 §3相同（e∂w/v 相对变动 O(e)，phase \theta e/η z² ∫ s/(1+sez)ds；导数只 poly×Schwartz；ζ∂ζ 不损 Schwartz）。所有 q-real representatives-and-periodic aliases 的 absolute envelopes shell sum ≪1，因为 center separation≳η，duplicate aliases only bounded. 故 raw \sup|G_N|≪1，并用 \int|S_X|²≪XlogX 得无条件 |Z_raw(N)|≪NlogN，确实比 density-only N^71/65+ε 更强。

低物理弧集合 M_X 是 q≤R=log^B X 的既约角 θ 周围圆距离≤H=log^C X/X，C可依 A 大但固定，R²H→0 所以弧互不交；外 U_X 的 Dirichlet 逼近取 T≈16π/H，若 q≤R 则落孔内矛盾，因此 R<q≤T,|ξ−a/q|≤q^-2。Vaughan / weighted Abel 给 sup_U |S_X|≤(X/√R+X^4/5+√(XT))log⁴X，Y<q 的 partial sum 以 YlogY≤√(Yq)logY。∫|S_X|²≪XlogX。B,C sufficiently large 得外弧 E_X=∫_U|S_X|⁴≪_A X³log^{-A}X 任意 log-power。无须原形物理符号真的在 core 消失（事实上没有）。

固定 w,v 的 q prefixes 每项 dyadic decomposition，maximal Parseval 每级依 pointwise
\(\sum_{J\text{ 同层}}|\sum_{q∈J}G_q|²≤(\sum_q E_q)^2≪1\),
而非假设物理 tails disjoint；每级块 q 索引无重叠，Parseval 后 ≤E_X，共 log²X。base 单独 bounded symbol；对 ∂w,∂v,∂wv 亦同。FTC across fixed two-dimensional rectangle，先取 sup_Q 再 ℓ² Minkowski，得到 sup_{w,v,Q} coefficient 的平方和≪log²X E_X。真 N 代入最后，−α 的符号因 U 偶与共用 envelope 不增误差。因可任意指定 E_X 的 log 节省，log² 被吸收。与18证明结构同，但这里不使用 Gevrey all-orders，U 是低分母**物理**弧的补集。

## 2. Low arcs 的 own rational chirp、SW 点态近似、明确正号

在 α=θ+β, q≤R,|β|≤H 的真物理弧，T式使用 \hat g_N(−α)，own hole 实代表 θ′=−θ+2πk，全在 Q_N 内。scaled ζ=−β/η≪X^-1/2log^C X。精确变换 phase
 \(\zeta u+(\theta'+\eta\zeta)N(e^{u/\sqrt N}-1-u/\sqrt N)\)
，χ=1 于 |u|≤N^1/8 for large N。二次相位 θ′u²/2 的差 ≤C(|ζ||u|+H u²+N^-1/2|u|³)，用 \(|e^{ia}-e^{ib}|\le|a-b|\)，与 \check A 的 uniform Schwartz moments；Aθ−W₀(θ)b 的固定半范数 O(η)。远尾实相位模1、χ有界，可压任意负幂。own hole 统一主 W₀(θ′)K_{θ′}，误差 O(X^-1/2log^C X)，包含 θ′=0。非 own 的 rational distance≥2π/(R Q_+)，减 β 仍同阶；scaled distance≫X^1/4/log^B X，以 uniform Schwartz envelopes 乘全部 O(Q²) 候选孔与别名仍任意小。固定 scale-one base 用已审 A1 的 weighted O(N^-1) 频移余项；cardinality 使其 periodization=1 至此精度。故
\[
\mathcal G_N(-\theta-\beta)=L(-\theta)+O(X^{-1/2}\log^C X).
\]
K 使用真实 alias；L 在求和之后才周期化。

Siegel–Walfisz 对固定 q≤log^B 范围、累计 additive θ 给 μ(q)y/φ(q)+O_D(Xlog^-D X) uniformly y≤4X（低 y 用 ψ≪y，非互素 primepowers ≪ω(q)logX）；取 \lfloor y\rfloor 主项差 O(1)，加权 V(n/X)e^{iβn} 的 total variation O(1+X|β|)=O(log^C X)，预先增大 D 吸收。故 S_X(θ+β)=(μ/φ)T_X(β)+O_D(Xlog^-D)，T_X 是 **integer** Σ_{n≥1}V(n/X)e^{inβ}。替 G_N 的误差≤X^-1/2log^C×全域 L²≪X^1/2log^{C+1}。替 S_X² 主平方的点态误差 O(X²log^-D) 经总低弧长度 O(R²H) 为 O(Xlog^{2B+C-D})，D 任意增大合法。各 θ 主项 β 扩至 [-π,π]，|T_X|≪min(X,|β|^-1) 由固定 V 分部和（周期端点无额外）；积分尾 O(H^-1)，乘权 Σ_{q≤R} μ²/φ≪log(2R)（即使使用较粗 polylog 也足够），C 大即可。周期边界弧移位也由 N 整数、不改变 β integral。全周期 T_X² 的第 N Fourier coefficient 精确 Σ_{n=1}^{N−1}V(n/X)V((N−n)/X)=N−1，因为 n≥1、两端≤2X 且 V=1 于[0,3]。绝非将 N−1 偷换 N 的精确式。

此低弧因子为 \(L(-\theta)e^{-iN\theta}\mu(q)^2/\phi^2\)，对 a↦−a 得
\[
 P_R(N)=\sum_{q\le R}\frac{\mu(q)^2}{\phi(q)^2}
 \sum_{a\bmod^*q}L(2\pi a/q)e^{+2\pi iaN/q}.
\]
正号与 AP (15) 一致，确保下一步移位 N+j 而非 N−j。与第1节外弧 maximal、T1 合并得 \sum|Z_raw−(N−1)P_R(N)|²≪_A X³log^-A X。R=log^B X，B 随 A 选够大固定。用 |P_R|≪logR 与 N≥X，归一化中把 N−1/N 改1的平方误差为 o(1)。

## 3. Shifted Ramanujan tail 的真实 L² double Euler
绝对 Fourier L ⇒有限 q 求和后 P_R(N)=Σ_j ℓ_j Σ_{q≤R} a_q c_q(N+j), a_q=μ²(q)/φ²(q)。|j|>J_X 的尾对 P_R 可直接以 finite q uniform bound \sum μ²/φ≪logR 和 ℓ 任意次快衰控制；不去写负 N+j 的奇异级数。保留 |j|≤J_X,N+j∈[1,3X]。
 
对于 q squarefree, |c_q(m)|≤gcd(q,m)；gcd(q,m)=Σ_{d|q,d|m}φ(d)，故正项双 gycd 的归一化和 over m≤3X ≤3 Σ_{d|q,e|r}φ(d)φ(e)/[d,e]。对每个固定 0<δ<1，
\[
\sum_{q,r}a_q a_r(qr)^\delta
      \sum_{d|q,e|r}\frac{\phi(d)\phi(e)}{[d,e]}<\infty.
\]
严格局部因子：p absent:1；p only q (or r) 内和 \(1+(p−1)/p\)，含权后 O(p^{-2+δ})；p both 的内和 \(1+2(p−1)/p+(p−1)^2/p=O(p)\)，含权后 O(p^{-3+2δ})。两指数对 δ<1 均 <−1，p=2有限。全局非负项，由有限 Euler products monotone convergence，交换绝对安全。q,r>R 时 (qr)^δ≥R^{2δ}，得到
\[
\sum_{X\le N\le2X}
 (\sum_{q>R}a_q|c_q(N+j)|)^2\ll_\delta X R^{-2\delta}
\]
对 |j|≤J_X 同常数（范围增大为全 m≤3X）。重点是没有任何关于不同 q 或 j 的假独立；再用 ℓ¹ 权 Minkowski 不付 J_X。固定 j 的 singular series 无限 q 本就绝对可和（|c_q(m)|≤m，a_q summable）。取 B 任意大得到 (L) 的 log saving。这个双 Euler tail 算法较前 AP 仅 L¹ 尾更强，数学通过。

## 4. 精确 MS 常数与 limiting law 的严谨补充
a(ξ)=μ²(q)L(2πξ)/φ(q)^2，ξ reduced mod1，a(0)=0，\sum_\xi|a|²<∞ 因 bounded L 与 \sum_q μ²(q)φ(q)^−3 收敛；Lπ=1−ReKπ≥1−2/(√2π)>0，所以 C_L>0。截断 finite R，distinct rational differences on circle≥R^-2；几何和及 Abel 对 (N−1)² weighted non-diag ≪X²R²；乘 (Σ|a|)²≪log² R，得 total o(X³) since R polylog。对角 ∑(N−1)²∼(7/3)X³。finite R→∞，Σ |a|²→C_L；\ell² triangle/reverse triangle 和 (P) 余项给
\[
\sum_{X≤N≤2X}|Z_{\rm raw}(N)|²\sim(7/3)C_L X³.
\]
偶数子格 N=2n 后倍频，ξ 与 ξ+1/2 正好共像；成对合并 finite R coefficient 缺一半时补0。不同 groups 在倍频圆上仍间距≥R^-2。偶数对角 sum (N−1)²∼(7/6)X³，组权平方和 C_{L,e}=Σ_{ξ mod(1/2)} |a(ξ)+a(ξ+1/2)|²，绝对收敛由 |a+b|²≤2|a|²+2|b|²，finite grouping converges in ℓ² by same inequality。因 0 group a(0)=0,a(1/2)>0，C_{L,e}>0。故 even exact MS (7/6)C_{L,e} X³。无 artificial zeros 或有限数值替代。

Haar limiting law：profinite \widehat Z 的 reduced rational characters 正交，even subgroup 上仅 \xi 与 \xi+1/2 成对。因平方系数可和，P_R 收敛 L²；固定 R₀ 在整数 dyadic 的 period average → Haar。对动态 R=polylog X 与固定 R₀ 的差，经验 L² 由同样 non-diag bound 除到 O(R²log²R/X)+平方系数尾控制；even grouping 同理。与 (L)/(P) 结合，固定 bounded Lipschitz 测试得到弱经验极限 P 或 P_e。

**分母严格补充**：原文称 even Haar singular series L² limit 保留下界，需确实找到下界成立的 approximants，而不能仅因 arbitrary L² convergence 拿 a.e. subsequence 就断言正性。可用 primorial partial \(\sum_{q|D_Y}\mu²(q)c_q/\phi²(q)=S_{D_Y}\) 在 even subgroup 上每项 ≥固定 c_*>0（Euler product min factors：p=2 factor2、p>2 factor ≥1−1/(p−1)^2，正无穷积）。它的 Fourier expansion 是标准 singular series 的 selected q；因为 ∑_\xi a_q²=∑ μ²/φ³ finite 且 even pairing 闭合范数，primorial selection q|D_Y 与 usual q≤R approximation 的 Haar L² limit 相同（symmetric difference 的系数平方尾→0），取 a.e. convergent subsequence 即得到 S_e≥c_*. 或由 empirical L² tail bound 对固定 R 的周期 distribution 推计到 Haar。同样可 joint approximate real P_e,S_e 的二维函数。对 ratio bounded Lipschitz tests 要把分母 clamp 到 c_*/2 并把 numerator clamp 到 large M，截断后 joint Lipschitz；L² 控制经验和 Haar 的大 numerator 尾，再去截断得到真正 ratio limiting law。下节对每个 C+1 的 strict ratio event 有 positive density，选 continuous function supported x<−C 且 x≤−C−1 值1，即说明 limit law 的负向支撑无有界下界。这个补充完全不需要另行 prime distribution 假设。

## 5. Shifted AP 与 almost-all genuine severe negative tails

( Sshift ) 的 uniformity：d≤log^D X, any r,|j|≤J_X。用 m=N+j∈[1,3X]，Σ|c_q(m)|≤3Xτ(q) 同之前 gcd averaging，q>log^B X 的 tail ≤X∑ μ²τ/φ²≪_ε X log^{-B(1−ε)}X。有限 q≤log^B X，每个 reduced additive a 在 d-step 上除 q|d 外几何和 O(q)（统一 d）；extra e^{2πiaj/q} unit magnitude，不影响 uniform j。非共振所有 weighted a sums 最粗 polylog，相对 X任意 log scale 足够；q|d 统统在 cutoff，AP lattice size X/d+O(1)，给主 X S_d(r+j)/d。是对 actual singular series 的 Euler 平均，非 PNT-AP 假设。

取 all-b 20B 负固定 even k₀、ℓ_{k₀}=−a<0，d=primorial(Y),r=−k₀ mod d，Y=c_ε loglog X 使 d≤log^ε X，logY∼logloglog X。此前 DCT 归一 S_d(0) 证明
\(\sum_{j\ne k₀}|\ell_j|S_d(j-k₀)=o_Y(S_d(0))\)
（all ℓ absolute summable；每固定 nonzero shift ratio→0）。对每个该 AP 的 N, N+k₀ 正且 even、d|N+k₀，所以 \(\mathfrak S(N+k₀)\ge S_d(0)\prod_{p>Y}(1-(p-1)^{-2})=(1-o(1))S_d(0)\)。其他 shift nonnegative weights (S≥0, odd S=0)，由 uniform Sshift 加 Σℓ absolute 得总 over AP 为 o((X/d)S_d(0))，用 Markov 去掉 o(X/d) 个其余移位总绝对值>aS_d(0)/4 的点。L 的 normalized squared error 任意 log saving 也去 o(X/d) 个误差>1 的点。S_d(0)≥logY→∞，故 surviving (1−o(1)) AP 点有 Z_raw/N≤−(a/2)S_d(0)。

分母 \mathfrak S(N)≥S_d(r)\prod_{p>Y}(1−...)=(1−o(1))S_d(r)，且 AP average→S_d(r)（此处 S_d(r) 本身变但只在固定非零 k₀ 的有界上下正区间内）。把最低合法 product bound 从 S(N) 扣掉得到非负 excess 的均值 o(1)，Markov 去掉 o(X/d) 使 S(N)≤2 S_d(r)。因此几乎所有该 deterministic primorial AP 的真实偶数满足 Z_raw/(N S(N))≤−c logloglogX。每个固定 ε 取 a_ε 使 d≤log^εX，所以至少 ≫_ε X/log^εX 个。这是真原形零点统计量大负值，不做实际 Goldbach 例外数结论。

固定 C>0 的 positive lower density 版同样严格：**先固定** Y 大使其他移位绝对均值 ≤a S_d0/100，tail product≥.9，a S_d0/(16 S_dr)>C+1；再 X→∞。Markov 阈值 aS_d0/4 去 ≤.04+o(1) 比例；S_N≤4S_dr 去 ≤.25+o(1)；(L) 的异常 o(1) 比例；剩余交集≥固定正比例，ratio<−C。每个 dyadic [X,2X] count≥c_C X/d，d 依 C 但 fixed；从最后半段即可推所有正整数整体下密度严格正，或相对于偶数正下密度。未把“平均负”直接理解为全部点，这是本节真正利用局部因子、其它移位 Markov 与 (L) 的加强。

## 6. 修复代价（统一任意序列及实际 inverse warp）

已审20C 的 actual inverse warp / inverse quadratic Z_inv 或 Z_Fr 满足 true-β IT，对应 ordinary additive minor operator。其 Q prefix 与 η transition FTC 在 safe U（挖 q≤Q_- 的 η_-/2 core）中作用；低分母外 sup≤X^7/8log⁴, energy X^11/4log^9, prefix log²，因此 inverse MS O(X^11/4log^11)。这里与第1节的低物理弧 M_X 目标不同；两者各自 safe U 定义不可混。

若任何修复后序列 C_N（可复）在 even 上 ∑|C_N|²=o(X³)，reverse triangle inequality 与精确原形 even MS 推
\[
\sum_{\text{even }N\in[X,2X]}|C_N-Z_{\rm raw}(N)|²
\sim(7/6)C_{L,e}X³.
\]
全整数版 (7/3)C_L 同样。这只需 whole corrected statistic small norm，不加局部 mask 假设，也不要求 pointwise multiplier 大。若 fixed power-saving ∑ |C_N|²≪X^{3-σ}log^B，(甚至更弱 o(X³(logY)²/d))，则在增长 primorial AP 的 even S≥c_*，Markov 阈值 \tfrac c2 N S(N)logY≥const XlogY，例外 count o(X/d)。在第5节 almost-all negative raw 点上，\Re(C_N−Z_raw)≥c′N S(N)logloglog X，仍是该 AP 的 (1−o(1)) 点。适用于真正已构造 inverse warp 或 inverse quadratic。若只在此移动窄 AP 的 difference energy，下界 ≥X³(logY)²/d；全域前述 exact MS 是更强、不同层次的结论（勿说移动 AP bound supersedes 固定 AP global Ω(X³)）。这两个 theorem 清楚地区分修复与静默替换；不从它们推出 Goldbach lower bound。

**审稿通过。** 至少这套 “真实β spectral physical transfer → almost-all shifted singular-series law → exact all/even MS and distribution → all-b genuine fixed/log-growing AP negative tails → feasible distinct inverse repair and necessary full energy” 是一个完整新数学候选链。没有以未证明的 zero correlation、random independent prime model、GRH 已证状态作引理。应继续压实引用和查新，但避免宣布这些结果已经获外部发表/审查或等于证明强猜想。

