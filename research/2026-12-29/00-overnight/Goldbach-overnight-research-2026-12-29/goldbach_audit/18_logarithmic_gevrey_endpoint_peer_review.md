# 18. 对数退让的 Gevrey Farey 窗：两份证明交叉审查
2026-12-29。对象：goldbach_overnight/gevrey-logarithmic-near-endpoint.md 与 goldbach_unconditional/logarithmic-farey-endpoint.md。两稿独立采用同一核心数学链，第二稿补充显式 log^{M+12} 和 Gevrey 窗具体构造。审查通过。只使用前轮已审的 T1 与真实零点密度、经典 Vaughan 估计；无 RH/GRH。以下为内部独立证明核验而非外部审稿、Lean 全证明或新颖性保证。

**结论：** 固定 Gevrey-2 B₀、b，原形 W_N=B₀(1−P)，Q_N=⌊c₀N^{1/4}/log^M N⌋，η_N=log^{2M} N/√N；两稿给定的 M≥5 或 M≥4 均成立，并且同证可取**任意固定实数 M>1**。真实 β 的高径同号谱
\[
\sum_{X\le N\le 2X}|Z_f(N)|^2\ll X^{11/4}(\log X)^{M+12}.
\]
足以使 N 级大谱点数≪X^{3/4}log^{M+12}X。这不是 Goldbach 例外集定理。与16中的精确临界 r=1 AP 反定理组成真正的正反配对。纯对数退让量要求 Gevrey 定量窗，而不仅 C∞；这里 r=(Nη²)^−1→0，从未偷偷把 r=1 当小量。

## 1. 参数、Gevrey 存在、T1 和共同 U

Gevrey-2 的 b 可由 e^{−1/(1−x²)}_{|x|<1} 的归一偶 bump 卷积区间指示得到。严核其 derivative bound：接近 ±1 的实 x 取复盘半径小固定倍 (1−|x|)，Re(1/(1−z²))≳(1−|x|)^−1；Cauchy 给 j! C^j d^−j e^−c/d，利用最大值 (j/(ec))^j≤c^−j j! 得 C^{j+1}(j!)²。延零光滑，因为每个固定导数趋零。内部离边区域直接固定复圆。缩放支于 ±1/4 的非负偶单位质量 bump，与 [−3/4,3/4] 指示卷积，合法 b：0≤b≤1，内 ±1/2 恒1，支±1，∫b=3/2且保留 Gevrey-2。B₀ 可在原 W₀>0 且离原点的某开区间及反射上取任意固定 Gevrey 偶 bump，再令 f=B₀/W₀（只在 W₀ 正并离零的支集邻域、其余延零），f 光滑，B₀ 合既有定义。无需把任意原 W₀ 强行设 Gevrey；若想 W₀,f 自身均 Gevrey 亦可设计。

固定 M>1 后 N 大时 Q_N 单调增、η_N 单调减，Q_±≍X^.25/log^M X,η_±≍log^{2M}X/√X。c₀=1 已有 Q_+²η_+≤2（更小 c₀ 也可），中心间距≥2π/Q_+²>2η_+，所以全参数矩形的候选孔不交。真实谱 T1 的 Q²η 有界与 η≥N^-1/2、零孔及 fixed B₀ 前提均满足；R2 与密度指数 77/130 的常数不要求 Q,η 为固定纯幂。非零 θ 半轴 carrier 端点及固定 base 给 O((Q²+η^-1)log²N)，原真实 β 修正 O_ε(N^(77/130+ε))。这些误差在 X 个 N 的平方和为 O_ε(X^(1+77/65+2ε)+X²log^O(1)X)，固定 ε<1/10 已充分小于 X^(11/4)。共用 V=1 于[0,3]、支于[0,4] 的 S_X 因物理 g 支 m≤3N/2≤3X 不改变离散卷积。Poisson 精确是 per(\hat g)(−α)S_X²e^-iNα，不可假定 g 偶。

U 取所有 q≤Q_- 的共用半平顶 η_-/2 以外（等号归属哪个集合无 Fourier 影响，smooth plateau 边导数全零）。实际 N 的每个 W_N 在其余 core 恒零，所有实轴代表的各阶导数也真零。U 偶。Dirichlet 近似用 R=ceil(C/η_-) (C>4π)，若 q≤Q_-，角误差≤2π/(qR)<η_-/2 矛盾，所以 q∈(Q_-,O(η_-^-1)] 且 |ξ−a/q|≤q^-2。Vaughan 对所有前缀 Y≤4X，q>Y 时平凡 YlogY≤√(Yq)logY；部分求和后 S_X 在 U 上 ≤X^(7/8)log^(M/2+4)X（其余 X^4/5,√(X R) 严格低幂）。安全区能量
\[
E_X=\int_U |S_X|^4 \ll X^{11/4}\log^{M+10}X,
\]
仅用保守 Parseval ∑Λ²≪Xlog² X，即可保证末尾 M+12；若另用 Chebyshev/PNT 可省去一 log，不需追求。

## 2. Growing Taylor: 必须重新证明定量余项
每孔 A_{θ,η}(z)=B₀(θ+ηz)b(z)，其 Gevrey 常数对 θ 有界、η≤1 一致。Leibniz 的 \binom{j}{a}(a!)²((j−a)!)²≤(j!)²；总 j+1 可并入 C^j，固定支[-1,1]。反复分部积分 j≈c√|u|，由 j!≤j^j 可估 |\check A(u)|≤C exp(-a√|u|)，常数统一。固定 base 虽非单位支，但固定长度同证。

精确物理变换 u=ηNlog(1+t/N)，令 ζ=(α−θ)/η,r=1/(Nη²),e=rη，得
\[
\widehat g_{N,\theta}(\alpha)=\int\check A(u)e^{i\zeta u}\chi(e^{eu})
\exp\!\left(i\alpha\sum_{\ell\ge1}
\frac{r^\ell\eta^{\ell-1}u^{\ell+1}}{(\ell+1)!}\right)du .
\]
注意正号 phase 与 Jacobian 全消。固定实 α 在有界区间、固定 η≥0 的 r-analytic 指数是整函数；在 |r|≤κ/(1+|u|)^2，|rηu|≤κ，括号中的 sum 由 |r|u²e^{|rηu|} 控制为 O(κ)。指数模有界（这里可有虚部，不误用纯相位）。Cauchy 系数 p_j(u;α,η)≤C[C'(1+|u|)²]^j。两稿 M≥4/5 取 U₀=log^6X,J=ceil(K_A logX/loglogX)。实际 r·C'(1+U₀)²≪log^{12−4M}X→0，故 J 项几何尾为 X^{-A-2}（K_A 足够大、按 A 固定）。u≤U₀ 时 |rηu|→0，χ(e^{rηu})=1，不需 χ 具有 Gevrey。将 Taylor 余项乘 uniformly integrable \check A，不额外付 U₀ 幂。这是增长 J 的独立 Cauchy 证明，绝非将固定阶 O_J 的隐常数当一致。

尾部两类分别核查：
- 实际 u>U₀，实 r 与实 α,ζ 使指数纯相位，χ 有界，Gevrey decay exp(−a√U₀) 超多项式小。
- 每个 r^jp_j 的全轴补尾，r≤1、j<J，绝对值 ≤C[C'(1+|u|)²]^J。由于 log(1+u)/√u 在大 u 后单调降，且 U₀ 处 J log(1+U₀)=O_A(logX)≪√U₀=log³X，故全部 |u|≥U₀ 均有 J log(C'(1+|u|)²)≤a√|u|/2。∫ tail 与乘 J 均超任意负幂。于是能真正把每个系数积分回整个轴而不是在截断区间误说等于导数。

第 j≥1 系数取 k 个指数因子、ℓ_1+...+ℓ_k=j。含 (iα)^k η^{j-k}u^{j+k} /[k!∏(ℓ_i+1)!]，Fourier u 幂给 i^{−(j+k)}A^{(j+k)}(ζ)，而 A^{(j+k)}=η^{j+k}Wθ^{(j+k)}(α)。故 r^jη^{2j}=N^-j，正阶算子系数
\[
N^{-j}\sum_{k=1}^j
\frac{i^{-j}\alpha^k}{k!}\left(\sum_{\ell_i\ge1,\sum\ell_i=j}\prod_i(\ell_i+1)!^{-1}\right)
W_\theta^{(j+k)}(\alpha).
\]
base 以 η=1,θ=0 同法（r=N^-1 更小，Taylor J 同一）。算子和系数对所有 θ/η 完全相同，因此加 base 减所有孔后每阶确为整个 W_N 导数而非局部 b 导数。这是 core 严格零机制。对 O(Q²) 孔、O(1) 有界频率实轴 periodization aliases，初目标 A+2 已吸收总误差。

无界别名：取 C₁ 超所有相关 θ 与 base 支至少一单位。窄孔的 exact symbol 固定阶 Schwartz envelope (1+|α−θ|/η)^-L，经无限周期别名与孔数相加 O(Q²η^L)，固定 L sufficiently large 吸收 log λ 及 Q²，任意 X^-A。固定 base η=1 **不**可套 η^L 微小量，使用原 A1 的 real-variable H_k (k=1/N) 作固定阶 Taylor，其残差的固定 Schwartz 半范数 O_J(N^-J)（同下面导数论证；θ=0 没相位）。在 base 支之外每阶 Fourier 主项为 B₀ 导数严格零，远尾 O_J,L(N^-J(1+|α|)^-L)，可求周期和。故 G_N=per(\hat g_N) 在整个 U^c，uniform sup≪_A X^-A。未要求 J 增长时 α 也无界；那会破坏复盘常数，稿件适当分离了两种 regime。

## 3. Exact overlapping symbols 的两个参数变动
w=N/X∈[1,2],v=η/η_-∈[1,C] 独立自由，Q prefix free integer; 直到最大值估计之后才令 Fourier 指标 m=N。全候选 θ 集固定，超支集的 A identically zero。以 z=ηt 去载波：
\[
H_{w,v,\theta}(z)=\frac{\chi(1+ez)}{1+ez}
\check A_{\theta,\eta}(v_e(z))\exp(i\theta(z-v_e(z))/\eta),\quad
v_e(z)=z\int_0^1(1+sez)^{-1}ds,\quad e=(wX\eta)^{-1}.
\]
在 χ 及其导数支集，1+ez∈[1/2,3/2]、v_e(z)∼z。任意固定 e,z 混导以 integral form 给 poly(z) 上界。所有 ∂_w e,∂_v e,∂_w∂_v e=O(e)，∂_v η=η_-=O(η)，故
\[
\theta(z-v_e(z))/\eta
=\theta(e/\eta) z^2\int_0^1 s(1+sez)^{-1}ds
\]
每次 w/v 参数差分只付 O(r)=O(e/η)、额外 poly(z)（若第二参数落 e 导数等，仍至少一个 e 或原 r）。其固定 z 阶导数同样。∂_v A 轮廓有 η_- z B₀′b（注意此 z 是 profile 变量），固定阶半范数一致；经逆 Fourier Schwartz 后合链式，H、∂_w H、∂_v H、∂_w∂_v H 的任意固定 Schwartz 半范数均有一致常数。χ 支撑外延零光滑，分母奇点从未进入支持。Fourier 值 \int H(z)e^{iζz}dz，∂_v ζ=−ζ/v，额外 ζ∂_ζ 仍保存 Schwartz 半范数（混导同理）。所以各 i,j≤1 的真正 Fourier-symbol 参数导数均 ≤C_L(1+|α−θ|/η_-)^-L。base unit scale 同理，且无 v 依赖。这一步直接处理 exact symbol，未累加 growing Taylor derivative norm。

所有 q≤Q_+ 中心在周期圆上 η_- separated，实轴有限重数。固定 L>1 依距离壳求和，得到总绝对 envelopes Σ_q E_q(α)≪1 对每个 α, w,v,参数导数同样；包含无限 aliases。这不是声称物理 Fourier 限于孔支集，尾会重叠。

## 4. Prefix maximal 与 2D FTC
每个 Q prefix 拆至 O(log X) 个 dyadic blocks，点态 Cauchy 得 Σ_m sup_Q|Σ_{q≤Q}c_q(m)|² ≤L_X Σ_{all blocks J}Σ_m|Σ_{q∈J}c_q(m)|²。固定 w,v, m 为整数 Fourier 指标、乘 1_U S_X²。Parseval 作用于每个固定符号，非变 N 窗；同一层各 block 只在分母编号上 disjoint，但
\[
\sum_{J\text{ 同层}}|\sum_{q\in J} H_q(\alpha)|^2
\le(\sum_q E_q(\alpha))^2\ll1
\]
故每层付 E_X，层数 L_X，总≤L_X² E_X。base 单独用其 uniform supremum 并三角不等式。对四种参数导数分别持同估计。对每个 m,Q 在 [1,2]×[1,C] 用二变量 FTC：corner + 两边一次积分 + 整个小矩形混导积分；先上界为全边/全矩形积分，sup_Q 放入被积函数，再用 ℓ²(m) Minkowski。于是
\[
\sum_m\sup_{w,v,Q}|I_{w,v,Q}(m)|^2\ll L_X^2 E_X.
\]
无需固定 m 与 N，最后选择实际参数合法。α→−α 因 U 偶不损。被丢 core G_N≪_AX^-A 乘 ∫|S_X|²≪Xlog²X，每整数系数任意小；再加 T1 逐点误差，得到 M+12。此处是用 summable envelopes 的新 maximal 证明，不使用错误的 exact-symbol 频域正交。

## 5. 更小的固定对数指数（审稿独立加强）
原两证明选 U₀=log^6X，造成 M≥4/5 的保守阈值。无需改变其余环节：对固定 M>1 选任意固定 2<p<2M，置 U₀=log^p X。此时
\[
rU₀^2=\log^{2p-4M}X\to0,\quad
e^{-a\sqrt{U₀}}=\exp(-a\log^{p/2}X)=O_A(X^{-A}),\quad
J\log U₀=O_A(\log X)=o(\sqrt{U₀}).
\]
因此 growing-order Cauchy、延回全轴尾部、η=1 base 及所有后续 exact envelope argument 原封不动成立。故**任意固定 M>1，包括整数 M≥2** 即可，上界仍 log^{M+12}。不据此声称 M=1 或 M 随 X→1 的移动极限。更一般固定 Gevrey-s (s>1) 的 Fourier decay exp(−a|u|^{1/s})，同一 proof 取 s<p<2M，就给 M>s/2；存在 plateau 的 Gevrey-s 需 s>1，以 exp(−1/t^{1/(s−1)}) 类型 bump 可构造（此扩展只需标准构造与同 Cauchy 论证，主定理已由 G² 版本完整成立）。任意固定 M>1/2 可利用这样的定量更强的窗，不意味着 G² 一般允许 M≤1。

## 6. 综合判断
反定理16直接在 r=1 的实际原形窗给完整小弧/高径角带的正 X² 平均及负分带 X² 平均，显示任意 C∞ 固定窗的普遍幂次均方延拓失败。此 Gevrey 定理避开精确边界而实现任意固定 M>1 的对数退让，去掉旧 MS1 固定 κ 的幂损。在两端点之间的完整最佳阈值、一般 C∞ 的最佳 log 损、预补偿窗的更强估计，尚非本稿定理。独立论文候选是**真实 β 谱转移 + curved Farey core 的 Gevrey all-orders cancellation + N 变窗 exact maximal + 对应临界 AP 反定理**的整套结果；不是宣称 Vaughan 上界或 Fresnel 积分本身新颖。没有点态 Goldbach 单边尾界，也没有将 Z_f 大值计数称为 Goldbach exceptions。

