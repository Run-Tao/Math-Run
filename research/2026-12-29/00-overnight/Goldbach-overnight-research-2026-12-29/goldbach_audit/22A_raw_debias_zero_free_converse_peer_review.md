# 22A. Raw critical deterministic debias 与必要零点排除：独立审稿
2026-12-29。审查 goldbach_phase/round8/raw-critical-debias.md（含最新 §6 χ₃ converse）。A/B/C 数学链通过。本稿强调 B 的 Dirichlet GRH 假设与 C 的**假设性逆向蕴含**，不将 C 作为新无条件 zero-free 定理；外部 RH/GRH 形式证明报道不由本项目复验，不替代依赖标签。不是强 Goldbach 证明，也不是 Goldbach exception theorem。

## 1. A：实际素数数据 counterterm 的无条件 power-saving
固定 0<δ<1/4，R=⌊X^δ⌋，H=X^{-1+δ}。M_X 为 q≤R 的低物理弧 |β|≤H（R²H→0，实不交），m_X 其补。真 raw 临界 T1 带 exact \(\mathcal G_N(-\alpha)\) 的 physical Poisson 表示，真实 β 无条件。以 α→−α convention 取低弧上的 L(−θ) （含所有实轴别名）。counterterm
\[
B_X(N)=\frac1{2\pi}\sum_{\theta=2\pi a/q,\ q\le R}
L(-\theta)\int_{|\beta|\le H} S_X(\theta+\beta)^2 e^{-iN(\theta+\beta)}d\beta
\]
确实使用实际 \(\Lambda\)，不当作 deterministic predictor。

m_X 上 Dirichlet 上限 O(1/H) 排除 q≤R，Vaughan sup≪(X/√R+X^{4/5}+√(X/H))log⁴X≪X^{1−δ/2}log⁴X，partial summation 与短 Y 边界如旧。Chebyshev+Parseval ∫|S_X|²≪XlogX，外弧 E_X≪X^{3−δ}log^9X。free λ=N/X、v=η/(cX^-1/2),Q prefix；e/η=1/(λc²v²) 固定范围，w,v mixed derivative Schwartz（同审21），periodic total absolute envelope ≪1。Exact overlapping multiplier (7) 的 dyadic-prefix + ordinary Parseval on fixed F=1_{m_X}S_X² + 2D FTC/Minkowski 合法付 log²；未假装物理 Fourier tails support disjoint。故外弧平方 O(X^{3−δ}log^11)。

Own-hole positive chirp：用 raw carrier phase \(\theta(e/\eta)z²∫_0^1 s/(1+sez)ds\)，固定 e/η=c^-2，让 k∈[0,e] 替换 e 于 denominator、v_k、χ factor，mixed derivatives O(poly(z)),乘 Schwartz。k=0 为 \check A(z)e^{+iθ z²/(2c²)}，k=e exact，故差为 O(e)=O(X^-1/2) in fixed Schwartz seminorm。A−W₀(θ)b 的 O(η) 与 ζ=O(H/η)=O(X^-1/2+δ) 也控制，fixed base O(1/N) Taylor。其他 θ′ q′≤Q 与 low center q≤R 距离≥c/(RQ)，除 η 后 ≫X^{1/4−δ}，总孔 O(X^.5) 与周期 aliases 可压任意负幂（δ固定）。所以完整 exact G_N(−α)=L(−θ₀)+O(X^-1/2+δ) on low arcs，θ 实轴自己的 chirp 先算再 periodize，符号正确。乘全域 ∫|S_X|² 得每点 O(X^.5+δ logX)， squared sum exponent 2+2δ <3−δ (δ<1/4)。T1 squared remainder更小。A 完全成立：
\[
\sum |Z_{raw}-B_X|²\ll X^{3-\delta}\log^{11}X .
\]
由于 B_X 依赖真实 Λ，这不独立预测 R(N)，更不从中推断点态正性。

## 2. B：Dirichlet GRH 条件 deterministic correction

GRH 给 all characters (primitive plus inducing correction) weighted additive cumulative
\(\sum_{n≤y}\Lambda(n)e^{iθ n}=u_q y+O(X^{1/2}q^{1/2}\log² X)\),
u_q=μ(q)/φ(q), q≤R,y≤4X；单位群 Gauss coefficient Parseval Σ |τ_q|²=φ²、Cauchy、nonunit primepowers O(ω(q)logX)、induced correction 同阶。对 V(t/X)e^{iβt} 的 variation O(1+XH)=O(X^δ) 给 uniform |S_X−M_X|≪X^{1/2+3δ/2}log²X，M_X=u_q T_X(β) 为 piecewise continuous model，T_X=\int_0∞ V(t/X)e^{iβt}dt。|T_X|≤CX/(1+X|β|)，∫|M_X|²≤CXΣ μ²/φ≪XlogX。关键省掉粗 low-arc 总长度/点态误差法：用
\[
\int_{M_X}|S_X²-M_X²|²≤ \sup|S_X-M_X|²\,\int_{M_X}(|S_X|+|M_X|)^2
\ll X^{2+3\delta}\log^5X.
\]
L(−θ) 已是固定 bounded multiplier，**不随 N**，故 ordinary Parseval 对此模型误差毫无变窗漏洞；δ<1/4 时该幂不超过 outer target 3−δ。这比直接每点绝对总和的粗损更强。

继续 β 积分扩全实轴尾每低角 u_q² O(H^-1)，乘 Σ φ u_q²≪logR，平方总 O(X^{3−2δ}log²)。T_X 连续 Fourier convolution 精确第 N inverse coefficient =∫₀^N V(t/X)V((N−t)/X)dt=N；不是上一份 uncond discrete T_X 的 N−1（两种模型区分正确）。L(−θ)e^{-iNθ}=Σ_jℓ_j e^{-i(N+j)θ}，finite rational sum gives c_q(N+j)（c_q real even），故 deterministic A_X,R=N Σ_j ℓ_j Σ_{q≤R} μ² c_q(N+j)/φ²。最终用 A(N)=N Σ_{j∈Z}ℓ_j𝔖(N+j)，𝔖(-t)=𝔖(t)、约定𝔖(0)=0；后者只有 j=−N 的快速小系数，非 Euler product 0 的定义。

q-tail (11) Rankin：nonzero t, μ²-weight multiply q^{1−ε}R^{-1+ε}。Euler local p∤t increment O(p^-1−ε) 可和，p|t increment O(p^−ε) 的有限乘积≤C_ε(1+|t|)^ε（对充分大 p 逐个≤p^ε）。所以 q>R tail ≤Cε R^-1+ε (1+|t|)^ε。长 shifts |j|>X/2 用 ℓ 任意次衰减和真实 series ≪_ε(1+|t|)^ε、有限截断 ≤logR；这里也包含 t=0 的约定。其余 pointwise error after N factor ≤X R^-1+ε X^ε，squared sum O(X^{3−2δ+O(ε)})。各 exponent 3−δ,2+3δ,3−2δ+Oε,2+2δ,1+77/65+2ε，取 δ=1/4−κ′，0<κ′<κ、δ>0，再吸 logs 和小ε，得 conditional
\[
\boxed{\sum_{X\le N\le2X}|Z_{\rm raw}(N)-A(N)|²\ll_\kappa X^{11/4+\kappa}.}
\]
这是真原形 deterministic debias，并不是另定义 inverse corrected mask；B 用 GRH 明确。

## 3. C：若 even-only deterministic power-saving 无条件成立，ζ 的必要 zero-free half-plane

假设 B 上式对某固定 0<κ<1/4，即使仅 even N 且允许 fixed log powers，也能无条件证明。令 p=15/8+κ/2<2。审查 §5 关键 (12) 不依赖 PNT pair asymptotics，且具有统一有限 h-seminorm 常数。
 
固定 h∈C_c^∞((1,2))，使用之前 AP proof 的 d=2 exact inner grid，为 **交换 N,m 后且未用 PNT** 的 formula。carrier-free amplitude 的 ∂_t^j,Schwartz 常数线性依 ||h||_{C^j}。非共振 full holes q≥3 用 j≥4 finite differences 给 O_j(||h|| X^{1/2−j/4})；near q^4 单跳 Abel O(||h||_{C^1}X^-1/4logX)（同 q reciprocal sine sum），远尾可任意小；共振 0,±π scaled integral 的 Taylor/L1 error O(||h||_{C^1}X^-1/2)、步长2 Riemann error同阶，base unit scale O(||h|| X^-1)。因此 inner weight
\[
\tfrac12h(m/X)[L(0)+(-1)^mL(\pi)]
+O(\|h\|_{C^K}X^{-1/4}\log X)
\]
对 m∈[X/2,3X] 一致。h 固定支 (1,2) 的延零光滑，估计常数只依场内有限 sup derivatives，而非 h 支与边界的距离（总用 [1,2] compact support）。乘 Σ_{m≤3X}R(m)≪X²（Chebyshev），T1 全 N 误差 O(||h||∞ X^{1+77/130+ε}) smaller. L0=0，奇 m 的 R 仅一个偶素数幂2^k，所有奇 m 总 weight O(XlogX)，可去掉 (−1)^m。得精确 quantitative (12)：
\[
\sum_{2|N}h(N/X)Z_{\rm raw}(N)
=\tfrac{L(\pi)}2\sum_m R(m)h(m/X)
+O(\|h\|_{C^K}X^{7/4}\log X).
\]
 
A(N) deterministic even mean 对 |j|≤X/2 以 q≤√X truncate；Rankin tail (11) 每 N 后乘 N 并求和为 X^{3/2+ε}（重命名ε）；非 q|2 的 even-step Abel geometric denom≥c/q，weight Nh variation O(X||h||_{C^1})，乘 φ(q) chars 与 μ²/φ² 求和 ≤X Σ_{q≤√X}q/φ(q)≪_ε X^{3/2+ε}。q=1,2 的 harmonic 给 X² I_h/2·(1+(−1)^j)，Σ even ℓ=(L0+Lπ)/2=Lπ/2；有限 Riemann error O(X||h||)，长 shifts 快衰/约定零如 B。故 (13) 右主项 Lπ/2 X² I_h。Lπ>0 由 |Kπ|≤2c/(√2π)<1。
 
用假设 even mean-square 的 Cauchy–Schwarz，左两 weighted 和差 O(||h||∞ X^p log^{C0}X)。除非零 Lπ/2，(12)(13) 误差幂 7/4,3/2+ε 均小于 p，得**统一 seminorm** 的 (14)：
\[
\sum_m R(m)h(m/X)=X²\int s h(s)ds+O(\|h\|_{C^K}X^p\log^{C_0}(2X)).
\]
这一步不是已建立的 prime convolution 定理，它取决于假设性的 unconditional B power-saving。

平滑到 Laplace：选 fixed ρ∈(1,2) 与 φ nonnegative compact 支 (a,b)⊂(1,2)，且 Σ_k φ(t/ρ^k)=1 for every t>0（平滑 bump positive 在乘法宽度>ρ 的闭区，再除以 dilates sum）。Y_k=ρ^kX,h_k(s)=φ(s)e^{-ρ^k s}，其 C^K norm ≤C(1+ρ^k)^K e^{-aρ^k}; 各误差累积可证绝对和
\(\sum_{k∈Z}ρ^{kp}(1+ρ^k)^K e^{-aρ^k}(1+|k|)^{C_0}<∞\)
（p>0 使 k→−∞ 收敛，正方向超指数）。Y_k≪1 的 omitted sums 只含有界 m 且 partition 局部有限，O(1)；对应 continuum principal series 同样有限。所有 main terms Y_k²∫ s h_k(s)ds 的和=\int_0∞ t e^{-t/X}dt=X²，正确 change variable 和非负 Tonelli。于是 \((\sum Λ(n)e^{-n/X})²=\sum R(m)e^{-m/X}=X²+O(X^p log^{C_0}X)\)。左因子 nonnegative，除其和 X≥X，取平方根得 P(y)=∑Λe^{-ny}=y^-1+O(y^{-σ}log^{C_0}(2/y))，σ=p−1=7/8+κ/2, y→0+。
 
Re s>1 精确 Mellin exchange \(\Gamma(s)(-\zeta'/\zeta)(s)=\int_0^\infty P(y)y^{s-1}dy\)。减 y^-1·1_{(0,1)} 得 principal pole1/(s−1)，剩余近0在 Re s>σ 绝对并 compact-uniform，y≥1 exponential tail 给 entire piece，故对该半平面 holomorphic continuation only possible pole1。Γ 在 Re>σ>0 无零无极点，meromorphic uniqueness 与真 ζ log derivative 一致，ζ 零将给 pole，不可能。故**假设性蕴含**：
\[
(3)\ {\rm unconditionally\ even}\ \Longrightarrow\quad
\zeta(s)\ne0\ \ (\Re s>7/8+\kappa/2).
\]
若假设 family all κ>0，则⇒ Re>7/8。未证明前件也未证明无条件 zero-free 新区域；只给 necessary condition，小于 GRH 的强度，不是 iff。

## 4. χ₃ 追加逆向蕴含 (latest §6)
θ₀=2π/3, D=L(θ₀)+L(θ₀+π)，两个 circular angles 的每个实际 alias |θ|≥π/3，所以 Fresnel abs≤√6 c/π<1 对任意 b 质量≤2，W₀ nonnegative cardinal ⇒ Re两 L>0, D≠0（可以 complex）。
 
乘 each d=6 even r=0,2,4 的 physical mean by e^−iθ₀r，和过 r，因为 e^−iθ₀N=e^−iθ₀r precisely。Orthogonality Σ_r e^{i(θ−θ₀)r}=3 if θ=θ₀ or θ₀+π modulo2π，否则0；原 pref1/6⇒1/2，inner m factors e^{−iθm}。在 m even 二者相等，odd m 权重 O(XlogX)；合并得稿 (15) D/2 times ∑_m R(m)e^−iθ₀m h(m/X) +同 quantitative error X^{7/4}logX. d 固定6，一切 q-step geometric constants uniform q（|1−e^-idθ|≫1/q），无需新增 PNT。
 
Deterministic mean with e^-iθ₀N：θ_a+ Fourier sign 与 twist combined θ_a−θ₀，even lattice 仅 above two 共振，reduced q=3,6，各 μ²/φ²=1/4。pref even1/2 得 D/8 X² I_h，sum_j gives L(θ_a) 正号。other q |1−e^{2i(θ_a−θ₀)}|≫1/(3q)，同 Abel bound 和 tail truncate√X valid。Cauchy hypothetical even MS 加权模1 不改误差，除 D/2 得 complex pair main X²I_h/4, same finite h seminorm remainder。multiplicative partition 及 absolutely summable errors 仍成立（不可再诉诸所有 complex terms nonnegative，但 Λ×unit twist 的绝对值由原 Λ保证；partition nonnegative 与 sum weights1，绝对 Fubini 可用 \sum R(m)e^-m/X<∞），于是 \(P_{\theta_0}(y)^2=\tfrac14y^{-2}+O(y^{-p}logs)\)。

复平方不能通过实正根。用 fixed q=3 的通常 PNT-AP（只需 known prime number theorem in fixed residue classes）得到 Σ_{n≤x}Λ(n)e^-iθ₀ n=−x/2+o(x)，Laplace 部分求和给 Pθ₀(y)=−1/(2y)+o(1/y)，故 factor \(P_{\theta_0}(y)-1/(2y)\) magnitude≍1/y，除 error 得 \(P_{\theta_0}(y)=-1/(2y)+O(y^{-\sigma}logs)\)。单位 mod3 有 e^-2πin/3=−1/2−i√3χ₃(n)/2；nonunit Λ 只含3^k，Laplace 权 Σ exp(-3^k y)≪log(2/y)（y3^k>1 的 geometric-exponential tail uniform bound）。结合 ordinary P(y)=1/y+O(y^-σ logs)，主要项抵消，得 χ₃ twist O(y^-σ logs)。Mellin Γ(−L'/L)(s,χ₃) 无 principal pole、holomorphic Re>σ；Γ无零与 uniqueness 得 L(s,χ₃) 同一 hypothetical zero-free line。对更一般分母不能假设所有 D 不消失，稿明确只证该 mod3 converse。两者皆从同一**假设** unconditional deterministic MS 推出。

## 5. 先例及边界
已核直接原文链接：[Bhowmik–Ruzsa, Average Goldbach and the Quasi-Riemann Hypothesis, arXiv:1711.06442](https://arxiv.org/abs/1711.06442)；[Bhowmik–Halupczok–Matsumoto–Suzuki, Goldbach Representations in Arithmetic Progressions and zeros of Dirichlet L-functions, arXiv:1704.06103v2](https://arxiv.org/abs/1704.06103), Mathematika 65 (2019), 57–97, DOI 10.1112/S0025579318000323。它们已研究精确 Goldbach averages 与 ζ/Dirichlet zeros 的反向关系，不能把本文 Laplace square → Mellin 的方向宣称原创。本文候选贡献是**从特定真实临界曲率谱的 deterministic debias mean-square 假设推到那类真实卷积估计**，并明确区分 actual Λ-data unconditional counterterm、Dirichlet-GRH deterministic predictor 与 inverse-warp alternative统计量。不将“必要的固定 zero-free line”描述为证明 RH/GRH、证明 Goldbach 或当前已知无条件数论定理。

