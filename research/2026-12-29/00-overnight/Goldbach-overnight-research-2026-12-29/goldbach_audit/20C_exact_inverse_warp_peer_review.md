# 20C. 真正反弯曲临界窗（inverse-warp）正定理：独立审稿
2026-12-29。审阅 goldbach_phase/round7/exact-warped-critical-mask.md §§2–7。结论通过，给出**改定义的**实际零点统计量在原 critical Q、η 尺度的无条件 mean-square 正定理。与19、20B 原形窗反定理同夜形成闭环；它不表示原错误窗口可忽略微小曲率，不证明 Goldbach。无外部优先权主张。

## 1. 结果及解析对象

固定 smooth compact real even B₀（可取完整 cardinal W₀，亦可仅高径 fW₀），b 原允许 plateau；Q=⌊N^1/4⌋,η=cN^-1/2 固定 c∈(0,1]。原**物理直线**掩膜 F_N=B₀(1−P)。定义
\[
h_N(t)=\chi(1+t/N)\check F_N(t),\quad
L_N(\nu)=\int h_N(t)e^{i\nu N\log(1+t/N)}dt,\quad
W_N^{inv}=a(\nu/\eta)v(\nu)L_N(\nu)
\]
其中 a 在 |ν|≤η/4 为0、≥η/3 为1 的精确缩放，v=1于[-C,C]、支[-2C,2C]，C 足够大固定。a,v real even。真实同号双零点和定义 Z_inv，用真实 β，有限、conjugate 对称实值。结论
\[
Z_{inv}(N)=\frac{1}{2\pi}\int_{-\pi}^\pi
A(\alpha)(1-P_{Q_N,\eta_N}(\alpha)) S_X(\alpha)^2 e^{-iN\alpha}d\alpha
+O_\epsilon(N^{77/130+\epsilon}+\sqrt N\log^2 N),
\]
其中 A=per B₀，全窗 A=1，X≤N≤2X 的 S_X 共用固定 V。且
\[
\sum_{X\le N\le 2X}|Z_{inv}(N)|^2\ll X^{11/4}(\log X)^{11}.
\]
不要求 Gevrey，不用 RH/GRH。不再要求 W_N^{inv} 的原始 literal real-even nonnegative Farey hole，实际上一般不是（W(-ν)=conj W(ν)足够实谱）。

## 2. Exact warp、固定阶 Schwartz 与 tiny core/tail
对每孔 Fθ(α)=Aθ((α−θ)/η)，\check Fθ=ηe^{-iθt}\check Aθ(ηt)。令 u=Nlog(1+t/N), z=ηu,e=1/(Nη),r_e=(exp(ez)−1)/e，dt/du=exp(u/N)=e^{ez}。则
\[
L_\theta(\theta+\eta\zeta)=\int e^{ez}\chi(e^{ez})\check A_\theta(r_e(z))
 e^{-i\theta(r_e(z)-z)/\eta}e^{i\zeta z}dz
\]
符号与 raw warp 相反，正确。e/η=c^-2 固定，r_e=z∫_0^1 exp(sez)ds，r_e−z=e z²∫_0^1(1−s)e^{sez}ds；在 χ 及其导数支持，ez 有界，r_e∼z，任意固定 z 导数至多多项式增长。因此 H 的所有固定 Schwartz 半范数一致；\eta^k Lθ^(k)(θ+ηζ) 的所有固定 ζ 导数为 uniformly Schwartz pθ,k(ζ)。固定 base η=1,θ=0 同论证。距中心 η-shell 计数后总幅度及归一导数有界，不丢 Q²。
 
在固定非零中心 θ，η^-1(r_e−z)→z²/(2c²)，得到极限 B₀(θ)K_{−θ,c}(ζ)；其他 q≤Q 的中心与固定分母 θ 的距离≫_q1/Q≫η，乘 Q² 的快衰仍小，说明 inverse raw window 的修改通常是 order-one，并非原窗口 Taylor 余项。对高 |ν|≥C，θ≤C/2 的每窄孔可用 (5) 壳尾任意负幂且 z-derivatives 带同样快衰，固定 base 要另以 scale1 的 Taylor remainder 处理。
 
中央 core |ν|≤η/3：所有非零中心距离≫1/Q，(5) 包括归一导数给任意负幂。若 B₀ 并非离0，必须真正取消 base 与 θ=0 孔。θ=0 时固定 η,A，让 k∈[0,e] 自由，
 H_k(z)=e^{kz}χ(e^{kz})\check A(r_k(z)).
任意 fixed ∂_k^l r_k = z^{l+1}∫_0^1 s^l e^{skz}ds 及其 mixed z derivatives 仅 polynomial，乘 cutoff 和 Schwartz 给 H_k 的所有 mixed seminorm 一致，故其 fixed J Taylor remainder O(e^J) **作为 Schwartz 函数**。对相同 transform 直接用物理 t=z/η 形式
 ∫χ(1+ez)\check A(z) exp(iζ log(1+ez)/e)dz。
在零参数处所有 χ 正阶导数消失；log/e−z 的第 l 阶系数 (−1)^l z^{l+1}/(l+1)。指数第 j 阶含 r 个乘子，Fourier 转导得 (−1)^j i^{-j}/r!·Σ∏(l_i+1)^−1 × ζ^r A^(j+r)(ζ)。稿 (7) 系数及方向全对。e^jζ^r A^(j+r)=N^-j ν^r Fθ^(j+r)，故 fixed base η=1 与中心 θ=0 的 Taylor operator 完全同一。原 additive F₀=B₀b(ν/η)≡B₀ 于 |ν|≤η/3 的邻域，因此每阶完整系数、所有固定 ν 导数都取消。余项乘 η^k 为 O((Nη)^−J)，可任意负幂。对于高 ν 的 base，同一 fixed Taylor 的系数为 B₀ 局部导数全在其固定支，余项 Fourier Schwartz O(N^-J)(1+|ν|)^-M。总得 (8) 的 scaled derivative tiny tail，包括 low 与 high 两块。这里 (1−av)L_N^(k) 而非对 cutoff 本身做 Taylor，正确。

## 3. True β / same-sign R2 / opposite signs

D⊗D 与 h_N(x+y−N) 的绝对交换：每轴在0边界 x^ρ,x^{ρ+1}→0，两次分部给 (ρ(ρ+1))^-1，混合 ∂x²∂y² 与 compact support 保证各和绝对。Beta 公式后 u=Nlog(1+t/N)，w(u)=e^{u/N}h_N(N(e^{u/N}−1))，每孔就是上节的 H(ηu) 乘 carrier、尺度 η。w 支持 |u|≤O(N)，其固定阶导数皆 ≪η(1+η|u|)^-M。e^{d u/N},d=β+β'−1∈(−1,1) 作固定阶 J Taylor；余项导数统一并 M 次频率分部，稿 (9) 成立。旧粗绝对加权 Γ 总和 O(N^6) 对所有 sign（异号小高度指数衰减），J sufficiently large，使全残差 O(N^-D)。利用 (8) 替换 L_N^(k)→a(S/(Nη))v(S/N)L_N^(k) 也是任意负幂（先以 η^k 消导，再有 (Nη)^−k≤1）。注意切忌求导 av L 代替 av L^(k)；稿子明确未犯。

同号 k≥1：对 pθ,k 负幂尾做固定 compact partition \sum_{\ell\in Z} ψ(z−\ell)=1，B_{\theta,\ell}(z−\ell) 的有限固定 derivative norms ≪_M(1+|ℓ|)^−M uniformly θ。每个 ℓ 固定时，把所有中心在 S=T s 上同时移 ℓh，h=Nη/T，仍保持同一 η-shell separation；即使不同 ℓ 的 bumps 重叠，也只在**各 ℓ 的 operator norm**求和，不能声称不同 ℓ 支撑不交。T≪N ⇒h√T≳c>0。h≥1 有界个 bump；h<1 stationary point 附近 O(1) bumps 以 vdc √T，各 r-th shell 非驻相 Th(Th²r)^-2，可和至 √T；远 dual freq 大于 fixed bound，用 O(1/h) bumps 与三次 IBP 得 T(Th)^-3(1+|ξ|)^-3≲√T(1+|ξ|)^-2。此估计只需 finite seminorm，并线性依这些 seminorm，所以 sumℓ(1+|ℓ|)^-M harmless。低 cutoff a(Ts/(Nη)) 仅在 T∼Nη 时变化，T≪Nη 时为零，T≫Nη 时恒一；v(Ts/N) 同样统一 s-导数。base scale1 在 T/N=O(1) 下为 ordinary smooth amplitude。真实 Γ sign separation 及 d^k 傅里叶 β 解耦仍同旧 R2；T^-1/2 与 √T 抵消。实际 β l² norm density moment N^(71/65+ε)，k≥1 乘 (Nη)^−k≤c^-k N^-k/2，合计 N^(77/130+ε)；dyadic/sampling logs 吸 ε。负号同号支由共轭同界。

异号：上述 scaled derivative supremum bounded，且实际 cutoff 强制 |S|≥c√N/4，|S|≤2CN。此前 opposite-sign-minor 的 **absolute** lemma 仅需要这个 support 和 bounded amplitude，而不要求 raw Farey 结构。于是 O(N^(71/130+ε))（含 k=0）直接成立，k≥1 Taylor 因子更小。没有遗漏 conjugate pairs 在 S=0：L_N(0) 本来也 tiny，且剪去中心 hole 后精确零。得到稿 (10)。这是全角/完整 true β 的关键，不是 RH 代替真实β。

## 4. Arithmetic exactness 与 IMS
D=dx−Λδ+E 的 compact order≤2 和远 x>2 L1 密度，乘每孔 hθ 的固定阶快衰：E 与 dx/Λδ 的交叉 ≤logN（积分、lattice sum of η tail 均匀，Λ≤log N），E⊗E 至多四次固定导数、两次 L1 tails，因此逐孔 O(logN)。B⊗B 连续项的 ∫h 总质量与第一矩、混合 ψ 项：原 physical F_N(0)=0（此处是**原 additive profile**，不是假定 warped L_N(0) exact zero）；fixed base 与中心 hole 的 mass 分别为 B₀(0)±tiny，严格取消；χ≠1 只在 |t|≫N，Schwartz 给全质量 tiny error。非zero θ 的 Fθ(0)=0，因 |θ|≫η；半轴尾 carrier e^-iθt 一次分部 ≪η/|θ|·快衰，再取 t=m−N 与权 Λ(m) 支 O(logN) 按整数格求和 ≪|θ|^-1logN，第一矩 ≪|θ|^-1。近0 nonoscillatory central 与 base 另付 η^-1logN/logN。Σ|θ|^-1≪Q²log Q；所以真不需要 ψ(N)−N 的 RH/PNT 精度或点态 Goldbach 输入。

Double-atom main ∑R(m)χ(1+(m−N)/N)\check F_N(m−N)；因 χ 支 m≤3N/2≤3X，先插 V(n/X)V(n'/X)（V=1 [0,3]）完全不变。此后 m≤8X，去 χ 仅在 |m−N|≥N/4，窄孔 Schwartz + Q² 数目与 base 尾使 O_D(N^-D)，Chebyshev ∑|R_X|≪X²（若 V 仅有界非正亦同由 |V|），误差任意负幂。原 F_N even 与精确 periodization A(1−P)，Fourier 负号代 α→−α 得稿 IT，无需近似物理 nonlinear symbol。

Safe U 采用共用 Q_−,η_−/2 cores。所有直接 additive masks 的 support⊂U；**固定 base 是 I_{Q_-,η}（带 1−P_{Q_-,η}），不要理解为未扣孔的裸 A**。非零 q-increment q>Q_- 的 hole support 分离且在 U，所有 v=η/η_- 导数位于各 transition band、亦在 U 且 pairwise disjoint。Vaughan bound sup_U |S_X|≪X^{7/8}log^4X，真实 Chebyshev Λ²≤Λlog(4X) 加 Parseval 给 ∫|S_X|²≪XlogX，因此 E_X≪X^{11/4}log^9X。固定 η 的 q-prefix dyadic maximum Parseval 付 log²，η-derivative 同界；v-FTC+Minkowski 得实际 N variable coefficient 不误用 Parseval。IT 误差平方和 1+77/65+2ε <11/4 固定小 ε；故 IMS 的 log^{11} 精确。无需 Gevrey growing-order 或 φ warp residual，因为反向定义让物理端精确普通 window。

## 5. Macroscopic correction，与真实算术正性仍不同
C_N=Z_inv−Z_raw。Raw exact nonlinear symbol 的 carrier envelope 同 §2 的另一 chirp，距壳和 uniformly bounded，故 |C_N|≪NlogN（用 common S_X 的 L² O(NlogN)），不声称 o(N)。由 IMS，进程 d 的 weighted inverse mean ≤ C X^{15/8} d^-1/2 log^{11/2}X 当 X/d≥1；相对 X²/d 的比例 X^-1/8√d polylog，故对固定/对数 d 及 **d≤X^κ,κ<1/4** 都 power-small。完整 raw 负漏无条件定量 −c logloglogX（19+20B）及条件 GRH −c loglogX（20A），相应 AP 平均相减，得到 correction C_N 在每个大 dyadic 区间为正的至少相应比例 singular-series main scale。若原 raw |Z|≪_ε X^{71/65+ε}，定量负漏 bracket 标记的至少 X^{59/65−ε} 个偶 N（对数 d，吸 ε），去掉 IMS 的 O(X^{3/4}log^{11}) 个 |Z_inv|≥X，仍有 ≫_ε X^{59/65−ε} 个 C_N≥c N𝔖(N)logloglogX；因为 59/65>3/4 且 even singular series absolute lower>0。这是至少某个 dyadic 的真正原形与反向谱差，不是更换统计量后声称 raw 已被修复。对条件 GRH power mod 取 κ<1/4 同样比较均值，若另用 GRH 所含 RH 的 raw |Z|≪Xlog²X，可得到 ≫X^{1−κ}loglogX/log²X 个 raw 负点再去 IMS 异常（1−κ>3/4），从而给条件 many-point correction。此是直接延伸，可另列但不将 GRH 当已证。
 
审稿建议：修复 §7 源 Markdown 的 CR/BS/TAB 控制字符导致 \\rm/\\boxed/\\text 拼写损坏；不影响上述数学。若写成论文，明确“fixed base I_{Q_-,η}”和对 full high/low 支持别名的差别。至此真正修复了**物理窗口几何**引入的假污染，并在新有限 zero statistic 无条件实现 exact-critical 上界；仍缺每个 N 的通常 circle-method 小弧 one-sided coefficient 与 compatible singular-series extraction。旧原形窗口的失败证明没有撤回，不能在两统计量间静默替换。无发表优先权断言。


## 6. Final phase v1 update §8–9：inverse quadratic simplified and near-linear counts
逐式核过更新。为了只用二次逆 chirp 定义 J_{θ,N}(ζ)=∫\check A_{θ,N}(z)e^{iζz−iθ z²/(2c²)}dz，base 直接 B₀。与 exact inverse envelope (3) 比较，不可直接把 θ fixed 的 pointwise limit 当 uniform R2 小量。新版正确地固定 r=e/η=c^-2 while varying k∈[0,e] in
 \(\widetilde H_k=e^{kz}\chi(e^{kz})\check A(r_k(z))\exp[-i\theta r z²\int_0^1(1-s)e^{skz}ds]\).
k=0 恰 inverse quadratic envelope，k=e 恰 exact warp。第一 k 导数因 r 固定不多付 η^-1；phase ∂k 的 z³∫s(1−s)e^{skz} 只是固定 poly 增长，mixed z derivatives 同理。所有 Schwartz 半范数 uniformly bounded，故差在每个 fixed seminorm O(e)=O_c(N^-1/2)；base θ=0 scale1 差为 O(N^-1)。经 cutoffs 同 §3 shifted Schwartz R2、真正 β density moment（只是 k=0 同号差）得到
\[
Z_{\rm Fr}(N)-Z_{inv}(N)=O_\epsilon(N^{77/130+\epsilon}).
\]
无需对 Z_Fr 单独重新做 opposite-sign Taylor correction，因为这里已直接是两个 same-sign finite sums之差。反向二次 chirp 也保持 (IT),(IMS)，没有混入原 raw one-step Taylor。

全窗 all-b 改进另已通过20B。进一步原 raw T1 的 exact periodic symbol 本身在临界处 uniformly bounded（固定 base 与所有去载波 Schwartz 窄孔 envelope shell），common S_X 的 L²≪NlogN，故 |Z_raw(N)|≪NlogN 无条件；这比分层 density 的粗 N^{71/65+ε} 更强，之前19/20A的相应 many-point count 可升级。任意固定 ε>0，可取 Y=a_ε loglog X 的充分小 a_ε>0，d_Y≤log^εX 由 Chebyshev，log Y∼logloglogX，不改变负 AP margin。于是原形 raw 负尾至少
\[
\gg_\epsilon \frac{X\log\log\log X}{(\log X)^{1+\epsilon}}
\]
个偶 N；去掉 inverse 和 quadratic inverse 各自 O(X^{3/4}log^{11}X) 个 N 级大点后，仍至少这么多同时有 Z_inv−Z_raw 与 Z_Fr−Z_raw≥c N𝔖(N)logloglogX。条件 GRH Y=c logX,d≤X^κ 同样以 |Z_raw|≪XlogX 得 count ≫ X^{1−κ}loglogX/logX；除去 inverse 异常仍保持（κ<1/4）。这些仅 raw 泄漏及修正后的差值，不是素数真例外。

在 drifting AP 上 weighted correction mean ≳X²logloglogX/d，Cauchy 给
\[
\sum_{N\equiv r(d)}|Z_{inv}(N)-Z_{raw}(N)|^2
\gg X^3(\log\log\log X)^2/d
\gg_\epsilon X^3(\log\log\log X)^2/(\log X)^\epsilon.
\]
该**进程限定**下界有直接意义（与 near-linear 计数同一选择）；若仅看全体 N 的和，则固定AP已有 ≫X³ 的下界，此新式渐近更弱（对任意固定 ε），因此不可说它“supersedes”原 global X³。两个都保留。未证明 count 或 exponent 的 optimality，不用 sharp 一词。 

