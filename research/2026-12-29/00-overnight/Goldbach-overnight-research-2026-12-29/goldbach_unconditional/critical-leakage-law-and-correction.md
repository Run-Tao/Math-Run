# 原形临界窗的无条件 Fresnel 泄漏律：几乎处处渐近、精确均方与修复代价

本稿在此前临界 Fresnel AP 反定理之上给出更强的**直接算术近似**，而不是只靠 AP 平均与负尾计数。研究对象始终是原形、完整 W₀、同号真实 ζ 双零点和；不需要 RH 或 GRH。结论精确描述了该临界零点窗的失效，并量化真正逆 chirp 修复的必要代价。并非强哥德巴赫证明；旧非临界 Q=N^{1/6}、η=N^{-5/12} 归约不受此反 theorem 影响。无发表优先权声明。

## 1. 设定、主定理与所有合法 b 的负系数

沿用原稿非负实偶 C_c^∞ cardinal W₀，支于 [−π−Δ,π+Δ], 0<Δ<π。b 实偶、0≤b≤1，支于 [-1,1]，在 |t|≤1/2 恒1。**不**要求 b 的质量≤1.1。固定临界 Q_N=⌊N^{1/4}⌋、η_N=N^{-1/2}，窗口 W_m=W₀(1−P_{Q_N,η_N})。真实同号 double-zero 统计量 Z_raw(N) 如原 U16，保留所有 β 与重数。置
$$
\begin{aligned}
K_\theta&=\int\check b(u)e^{i\theta u^2/2}du,\\
L(\alpha)&=\sum_{k\in\mathbb Z}W_0(\alpha+2\pi k)(1-K_{\alpha+2\pi k})
 =\sum_{j\in\mathbb Z}\ell_j e^{ij\alpha}.
\end{aligned}
$$
K 是实轴 θ 的函数，L 是周期和，L(0)=0、L(−α)=\overline{L(α)}；L∈C^∞，ℓ_j 均实且任意幂次快衰。对于正整数 n，记 Goldbach 奇异级数 𝔖(n)=Σ_{q≥1}μ²(q)c_q(n)/φ²(q)，偶数时正且有绝对常数下界，奇数时为0。定义移动目标近似（J_X=⌊X^{1/10}⌋）
$$
\mathcal P_X(N)=\sum_{|j|≤J_X}\ell_j\mathfrak S(N+j),\qquad X≤N≤2X .
$$
每个 N+j>0，故避免了 𝔖(0) 可能无定义的陷阱。

**主定理（完整原窗的 almost-all 泄漏律）：** 对任意固定 A>0，无条件
$$
\boxed{\sum_{X≤N≤2X}\left|\frac{Z_{\rm raw}(N)}N-\mathcal P_X(N)\right|^2
\ll_A X(\log X)^{-A}.}\tag{L}
$$
特别可得到任意对数幂节省的 L¹ 误差和几乎处处意义，并非点态公式。后续推论包括：
1. 精确全整数、偶整数两个均方常数（第5节）。
2. 每个固定 C>0，满足 Z_raw(N)/(N𝔖(N))<−C 的偶数集合有**正下密度**。并且每个固定 ε>0、每个充分大的 [X,2X]，至少 ≫_ε X/log^εX 个偶 N 上有 Z_raw/(N𝔖)≤−c logloglog X；实际上它对某个固定法则选出的缓增 primorial AP 的 (1−o(1)) 点都成立（第6节）。
3. 任何达到 power-saving 均方的真修复，必须在上述几乎全部 AP 点产生正方向的巨大改变量，且修复量本身不能有任何幂次均方节省，甚至确切保有原形窗的领先均方能量（第7节）。

**所有 b 的升级（不是小质量特例）。** 设 B=∫b≤2。对非零 θ 的 Fresnel 完成平方公式给
$$
K_\theta=(2\pi|\theta|)^{-1/2}e^{i\,\mathrm{sgn}(\theta)\pi/4}
 \int b(z)e^{-iz^2/(2\theta)}dz.
$$
在 θ=π 有 cos(π/4−z²/(2π))≥1/√2（|z|≤1），故 Re K_π≥B/(2π)。L 的偶下标部分 L_e=(L(α)+L(α+π))/2，L(0)=0，π 的两 alias ±π 权重各1/2，所以 L_e(0)≤1/2−B/(4π)。π/2 的所有实轴代表绝对值≥π/2，且 W₀ 非负、总权1；Fresnel 绝对值界得 L_e(π/2)=ReL(π/2)≥1−B/π。差≥1/2−3B/(4π)≥(π−3)/(2π)>0。另一方面该差恰为 −2Σ_{j≡2 mod4}ℓ_j，由绝对收敛 Fourier 级数逐项计算。因此存在固定 **k₀≡2 mod4（特别 k₀≠0），ℓ_{k₀}<0**，对所有合法 b 都成立。此改进取代此前 B≤1.1 的不必要限制；不依赖任何数值负系数。

## 2. 真谱到物理符号，以及比密度上界更强的点态 bound

采用此前已独立核验的 U16/T1（见 endpoint-major-arc-leakage.md、full-window-critical-negative-tail.md）。令
$$
u_N(t)=N\log(1+t/N),\quad
g_N(t)=\frac{\chi(1+t/N)}{1+t/N}\check W_m(u_N(t)),\quad
\mathcal G_N=\operatorname{per}(\widehat g_N).
$$
χ 固定实光滑，支于 (1/2,3/2) 的缩放变量内，中心恒1。固定 V=1 于[0,3]，支于[0,4]，令所有 X≤N≤2X 共用 S_X(α)=ΣΛ(n)V(n/X)e^{inα}。真实 beta 处理及半轴端点估计、Poisson 给
$$
Z_{\rm raw}(N)=\frac1{2\pi}\int_{-\pi}^\pi\mathcal G_N(-\alpha)
 S_X(\alpha)^2 e^{-iN\alpha}d\alpha +
O_\epsilon(X^{77/130+\epsilon}+X^{1/2}\log^2X). \tag{T}
$$
这里特意保留准确物理符号 G_N，不把它替换成原 W_m 的平顶。负号来自 Fourier/Poisson 原式，不能因原窗偶而误以为 G_N 偶。此误差求平方为固定幂次地小于 X³。

对每个实际实轴孔 θ，A_{θ,η}(z)=W₀(θ+ηz)b(z)。令 e=(Nη)^{-1}, v_e(z)=log(1+ez)/e。在物理尺度 z=ηt，局部 Fourier 核为
$$
H_{N,η,θ}(z)=\frac{\chi(1+ez)}{1+ez}
 \check A_{θ,η}(v_e(z))\exp[i\theta(z-v_e(z))/\eta],
\quad
\widehat g_{N,θ}(α)=\int H_{N,η,θ}(z)e^{i(α-θ)z/\eta}dz.
$$
临界 e/η=1。χ 支撑 v_e≍z，且 1+ez 正且有界；固定阶导数仅多项式增长（下一节还给连续参数混导）。从一致 Schwartz 界得
$$
|\widehat g_{N,θ}(α)|\ll_L(1+|α−θ|/η)^{-L}.
$$
同一固定尺度的 base 核为一致 Schwartz。分母≤Q 的实际实轴中心距离≥2π/Q²≳η，周期别名有界重数；距离壳求和给 sup |G_N|≪1。这给出了一个被之前纯谱密度上界遮住的**无条件点态**估计
$$
 \boxed{|Z_{\rm raw}(N)|\ll N\log(2N).}
$$
因为 ∫|S_X|²/(2π)=ΣΛ²V²≪Xlog X（Λ≤log(4X)，ψ≪X），(T) 余项小于 X。它不证明负尾小，只把其可能幅度从之前的 N^{71/65+ε} 改为更好的几乎线性。

## 3. 低有理弧外的精确变窗：不假设孔的 Fourier 尾不相交

取 R=⌊(log X)^B⌋、H=(log X)^C/X（B,C 是随目标 A 选择的大常数，下面 C 可远大于 B），定义低分母集合 M_X 为 q≤R、既约 a 的角 θ=2πa/q 周围 |α−θ|≤H（模2π）。这些弧对大 X 相互不交。令 U_X 为其圆周补集。Dirichlet 逼近 α/(2π) 时选上限 T≈16π/H；若 α∈U_X，所得 q 满足 R<q≤T 且 |α/(2π)−a/q|≤q^-2，否则角距< H。Vaughan 逐截点 Y≤4X 再对固定 V 部分求和：
$$
\sup_{\alpha\in U_X}|S_X(α)|\ll
 (X/\sqrt R+X^{4/5}+\sqrt{XT})\log^4X .
$$
如 q>Y，平凡 YlogY≤√(Yq)logY 也够。故 B,C 取足够大，可令
$$
E_X=\int_{U_X}|S_X|^4\frac{d\alpha}{2\pi}
\ll_{A}X³(\log X)^{-A}
$$
带任意指定 A（先以 sup² 乘全域 Parseval）。注意 U_X 是**低分母物理弧的补集**，无需原形 G_N 真正消于每一个 Farey 平顶。

现在需控制 N 变窗的真 Fourier 系数；绝不能把统一点态界当作普通固定窗 Parseval。令 Q_+=⌊(2X)^{1/4}⌋，η_-=(2X)^{-1/2}，η_+=X^{-1/2}。引入独立参数 w=N/X∈[1,2]、v=η/η_-∈[1,√2]、Q∈[1,Q_+]。以这些参数定义同一物理核与 G_{w,v,Q}；e=(wXη)^{-1}，e/η≤2。每孔仍可写上述 H，关键相位
$$
\frac{\theta(z-v_e(z))}{\eta}
=\frac{\theta e}{\eta}z²\int_0^1\frac{s}{1+sez}ds .
$$
在 χ 支撑 1+ez 有统一正下界。e 的 w、v 各一次及混合导数为 O(e)，η 的 v 导数为 O(η)；故 e/η 的相应相对变化有界。v_e=z∫_0^1(1+sez)^-1ds，所有固定 z 阶与上述 w,v 混导仅至多多项式增长。A_{θ,η} 参数导数通过固定 B₀ 得一致紧支光滑半范数；其逆变换连同导数 Schwartz。由链式法则 H、∂_w H、∂_v H、∂_w∂_v H 有一致任意固定 Schwartz 半范数。Fourier 频移 ζ=(α−θ)/η 对 v 求导得到 −ζ/v；ζ 导数仅在核乘 z，继续是 Schwartz，因此
$$
|\partial_w^i\partial_v^j\widehat g_{w,v,θ}(α)|\ll_L
 (1+|α−θ|/η_-)^{-L},\qquad i,j≤1 .
$$
base η=1 仅 w 依赖，同样统一 Schwartz。期化后记 E_q(α) 为分母 q 的全部实代表及别名的正 envelope；所有 q≤Q_+ 总和≪1，由中心距离≳η_-。这些 exact physical 符号虽有 Schwartz 尾重叠，**没有用不成立的正交**。对固定 w,v，把 q 前缀分解为至多 O(log X) 个 dyadic block。每一 dyadic 层的块 J 划分 q 指标，故
$$
\sum_{J\text{ 同层}}|\sum_{q\in J}G_q(α)|²
≤(\sum_q E_q(α))²\ll1 .
$$
在 U_X 乘 S_X² 后 Parseval，每层块系数平方和≤C E_X；系数逐点对 prefix 拆块 Cauchy，再求和，共 O(log²X E_X)。base 单独处理。对 ∂_w、∂_v、∂_w∂_v 同样成立；因为 U_X 偶、实际 G(-α) 号不损总 envelope。对每个 n 的系数 I_{w,v,Q}(n)，二维 FTC 分成 I_{1,1,Q} 加两边单积分及一个双积分的混导。其 ℓ² 范数用 Minkowski，取 sup_Q 后在固定参数矩形上积分，得到
$$
\sum_n\sup_{w,v,Q}|I_{w,v,Q}(n)|²\ll\log²X E_X .
$$
实际 N 选其中三个参数；故 U_X 上的真物理符号贡献在 N∈[X,2X] 的均方有任意 log 节省。没有使用窗与频率独立的臆测。

## 4. 低有理弧的 Fresnel 主项和 Ramanujan 移位卷积

**真实物理符号。** 在 |α−θ|≤H、q≤R 低弧上，对圆周实际代表 −θ（T 式的负号），其孔及有限实轴 aliases 均确实在 Q_N 内。对每个 own hole θ'，精确 u 变量变换为
$$
 \widehat g_{N,θ'}(θ'+ηζ)=\int χ(e^{u/\sqrt N})\check A_{θ',η}(u)
\exp\{i[ζu+(θ'+ηζ)N(e^{u/\sqrt N}-1-u/\sqrt N)]\}du .
$$
这里 ζ=(−β)/η，|ζ|≤H/η≪ X^-1/2 (log X)^C。A_{θ',η}−W₀(θ')b 的全部固定半范数 O(η)，故其逆变换差为 O(η) 乘任意 Schwartz 权。限 |u|≤N^{1/8} 时 χ=1、二次相位 θ' u²/2 与实际相位之差≪|ζ||u|+H u²+N^-1/2|u|³；用 |e^{ia}−e^{ib}|≤|a-b| 乘 Schwartz，积分误差 O(η+|ζ|+H+N^-1/2)。外尾任意负幂，统一于所有有界 θ'（包括 θ'=0）。故每 own hole 的值 W₀(θ')K_{θ'}+O(X^-1/2(log X)^C)。

其余低/高分母孔与该既约 θ 的圆距≥2π/(RQ_+)；减掉 β≤H 仍有同阶间距。scaled 距离/η≳X^1/4/log^B，上一节 envelope 乘 O(Q²) 及别名和可压任意负幂。固定 base 期化值是原 W₀ cardinal 之和1 加 O(X^-1)（同 U16 A1 固定 Schwartz 核估计，远 aliases 用其带权余项）。于是真正低弧上统一
$$
 \mathcal G_N(-\theta-\beta)=L(-\theta)+O(X^{-1/2}(\log X)^C). \tag{G}
$$
此式没有把 θ 的 K 先 mod2π 导致别名错误；L 的定义包含全部实际代表。

**SW 加权主项。** 对 q≤R=log^B，|β|≤H，令 T_X(β)=Σ_{n≥1}V(n/X)e^{inβ}（注意这是整数和）。Siegel–Walfisz 对固定对数模数范围（低 t<X^.5 用 ψ≪t 平凡）给均匀累计式 Σ_{n≤t}Λ(n)e^{iθn}=μ(q)t/φ(q)+O_D(Xlog^-D X)，t≤4X，D 任意；将 y 主项改为 floor(y) 只差常数，用加权 Abel 得
$$
S_X(θ+β)=\frac{\mu(q)}{\phi(q)}T_X(β)+O_D(X\log^{-D} X).
$$
权 V(t/X)e^{iβt} 的总变差 O(1+X|β|)=O(log^C X)，由预先增大 SW 的节省幂次吸收。这里没有使用增长幂次模数的点态 PNT。

在低弧积分，以 (G) 替 G_N 的误差≤O(X^-1/2log^C)∫|S_X|²≪X^1/2log^{C+1}。S_X² 替主平方的点态误差 O(X²log^-D)，因两和均 O(X)；低弧总长度 O(R²H)，故积分误差 O(X log^{2B+C-D}X)，D 可任意增大。主项延伸 β 到 [-π,π]：|T_X(β)|≪min(X,|β|^-1)（有限几何和与分部），故去 |β|>H 的绝对平方积分≤O(H^-1)。总权 Σ_{q≤R}μ²(q)/φ(q)≪log(2R)（见 ramanujan-projection-obstruction.md 的调和 Dirichlet 卷积证明；不限制奇分母时该和为 log R+O(1)），所以扩弧损失≪X(log X)^-C loglogX，可取 C 很大。完整周期的平方第 N 系数精确
$$
\frac1{2\pi}\int_{-\pi}^\pi T_X(β)^2e^{-iNβ}dβ
 =\sum_{n=1}^{N-1}V(n/X)V((N-n)/X)=N-1.
$$
利用低弧因子 L(−θ)e^{-iNθ} 再把 a 换成 −a，得到正号（与已有固定 AP 定理一致）
$$
P_R(N)=\sum_{q≤R}\frac{\mu(q)^2}{\phi(q)^2}
 \sum_{a\bmod^*q}L(2\pi a/q)e^{2\pi iaN/q}.
$$
综合第3节及上述低弧误差，对任意 A 选 B,C,D 足够大，即严格有
$$
 \boxed{\sum_{X≤N≤2X}|Z_{\rm raw}(N)-(N-1)P_R(N)|²
 \ll_A X³\log^{-A}X.} \tag{P}
$$
若只看 N 偶同样成立。P_R 大小 O(log(2R))，用 N 代替 N−1 后除 N 的误差可忽略。

**移位级数的 L² 尾，强于 L¹。** 以 a_q=μ²(q)/φ²(q)。有限 q 和与 L 的绝对收敛展开得 P_R(N)=Σ_j ℓ_j Σ_{q≤R} a_q c_q(N+j)。截 |j|≤J_X，长移位尾由 |Σ_{q≤R}a_qc_q(t)|≤Σμ²/φ≪log(2R) 与 ℓ 任意幂次快衰吸收。对短移位 m=N+j∈[1,3X]，|c_q(m)|≤gcd(q,m)（q 平方自由）。展开 gcd 可得
$$
 \frac1X\sum_{1≤m≤3X}\gcd(q,m)\gcd(r,m)
 ≤3\sum_{d|q,e|r}\frac{\phi(d)\phi(e)}{[d,e]} .
$$
令 qq′均平方自由，对任意固定 0<δ<1，
$$
 \sum_{q,r\ge1} a_q a_r(qr)^δ
 \sum_{d|q,e|r}\frac{\phi(d)\phi(e)}{[d,e]}<\infty .
$$
逐 prime Euler 因子证明：p 仅出现于 q（或仅 r）时内和局部为1+(p−1)/p，带权增量 O(p^{-2+δ})；p 同时出现于 q,r 时内和局部为1+2(p−1)/p+(p−1)^2/p=O(p)，带权 O(p^{-3+2δ})；两者因 δ<1 都可和。所有因子非负，可全由有限积单调收敛来交换。于是
$$
 \sum_{X≤N≤2X}\left(\sum_{q>R} a_q |c_q(N+j)|\right)^2
 \ll_δ X R^{-2δ}
$$
一致于 |j|≤J_X（整个 m 落[1,3X]，正项可增大到全区间）。对 ℓ_j 加权用 Minkowski，总 ∑|ℓ_j| 有限，无 j 计数损失。故可将 P_R 的截断 q 全部替成真实 𝔖(N+j)，带 L² 任意 log saving（增大 B）。与 (P) 结合即得主定理 (L)。

## 5. 原形谱均方的**精确**领先常数与归一化的极限律

对 ξ=a/q mod1（既约）定义 a(ξ)=μ²(q)L(2πξ)/φ²(q)，此处 a(0)=L(0)=0。有限和 P_R(N)=Σ_{ξ∈F_R}a(ξ)e^{2πiNξ}。有
$$
 C_L=\sum_{\xi\in\mathbb Q/\mathbb Z}|a(\xi)|²
 =\sum_q\frac{\mu(q)^2}{\phi(q)^4}\sum_{a\bmod^*q}|L(2\pi a/q)|²<\infty .
$$
因为 L 有界、Σ_sf φ(q)^-3 收敛。且 C_L>0：q=2 的 L(π)=1−ReKπ≥1−2/(√2π)>0。

对有限 log^B R，任何两不同 ξ 间圆距≥R^-2，∑_{N∈[X,2X]}(N−1)² e^{2πiN(ξ−ξ′)}≪X²R²（几何和+Abel），而 Σ |a|≪log R。故非对角总≪X²R²log²R=o(X³)。对角 ∑(N−1)²∼(7/3)X³。再由 (P) 的 o(X³) 平方误差和 Cauchy，
$$
 \boxed{\sum_{X≤N≤2X}|Z_{\rm raw}(N)|²\sim\frac73 C_L X³.} \tag{MS}
$$
不是仅 Ω(X³)。

对实际偶数，步长2的相同证明把 ξ 与 ξ+1/2 配为一类，对角组权是其系数和（有限 R 外取 a=0）。不同组在倍频圆上仍距离≥R^-2。令
$$
 C_{L,e}=\sum_{\xi\in\mathbb Q/(\tfrac12\mathbb Z)}|a(\xi)+a(\xi+\tfrac12)|².
$$
每组取规范代表，两项平方和有界，且 ξ=0 组 a(0)=0,a(1/2)=L(π)>0，故 C_{L,e}>0。由同一有限组近似在 ℓ² 的收敛，
$$
 \boxed{\sum_{X≤N≤2X,\,2\mid N}|Z_{\rm raw}(N)|²\sim\frac76 C_{L,e}X³.} \tag{MSe}
$$

**极限律（可选但严格）。** 在 profinite 整数 \hat{\mathbb Z} 的 Haar 概率空间上，ξ 既约的 e^{2πiξN} 通过模 q 剩余类定义并正交；有限 P_R 随 R→∞ 在 L² Cauchy，极限记 P。限制 even Haar（均匀在2\hat{\mathbb Z} 的子群上）亦由上述成对频率正交得 L² Cauchy，极限 P_e。对任意固定 R₀，P_{R₀} 周期有限，故在 dyadic 整数或 dyadic 偶整数上的经验均值趋相应 Haar。动态 R=log^B X 与固定 R₀ 的差的经验 L² 平均（N 此时不乘 N²）由相同 Farey 非对角界 O(R²log²R/X)+系数平方尾控制；even 用配对。结合 (P)，先 X→∞ 再 R₀→∞，对每个有界 Lipschitz 测试函数（差用 L²/Cauchy 控制）即得 Z_raw(N)/N 的 weak limiting law，分别为 P 或 P_e 的分布。真实 even singular series 同样由第4节 gcd-product L² 尾控制，并且有统一正下界；Haar 极限也保留这个下界：改沿 primorial 部分和 S_D=∏_{p|D}(1+c_p/(p−1)^2) 取 L² 逼近，在 even Haar 上每个 S_D≥2∏_{p>2}(1−1/(p−1)^2)>0，而对 q∤D 的系数尾按 Ramanujan 正交平方和（even 配对同界）趋0。取 a.e. 收敛子列即得。因此在 even Haar 上，可用同样的截断和有界 Lipschitz 测试证明 Z_raw/(N𝔖(N)) 的 limiting law：若担心 ratio 中分母变化，先把分子限制在固定大闭区间（L² 给任意小比例尾），并把分母截下界，所得截断函数 Lipschitz；再去截断。下面正下密度结论还显示该 ratio law 向负方向没有有界支撑（选带严格裕量的 C 及连续测试函数）。

## 6. 真正多的负尾：固定模正下密度、缓增模几乎全部 AP 点

令 k₀≡2 mod4 的 ℓ_{k₀}=−a<0 如第1节。primorial d=2∏_{3≤p≤Y}p，r≡−k₀ mod d。有限 S_d(t)=∏_{p|d}(1+c_p(t)/(p−1)^2)，满足 0≤S_d(t)≤S_d(0)，且固定非零 t 时 S_d(t)/S_d(0)→0（p∤t 的奇素因子比值 (p−2)/(p−1)，偶因子奇 t 为零）。因此
$$
 \frac1{S_d(0)}\sum_{j\ne k_0}|\ell_j| S_d(j-k_0)\to0\quad(Y\to\infty);
$$
由可和支配收敛；并且 S_d(r)=S_d(k₀) 渐近严格正的有限常数，因 k₀≠0 只有有限素因子。S_d(0)≥log Y（Euler 乘积包含所有 n≤Y 的倒数）。

首先说明**统一的移位 AP 平均**。对 d≤(log X)^D、任意 r、|j|≤J_X 和任意 A>0，
$$
 \sum_{\substack{X≤N≤2X\\N≡r(d)}}\mathfrak S(N+j)
 =\frac{X}{d}S_d(r+j)+O_{A,D}(X\log^{-A}X). \tag{Sshift}
$$
证明：在 q>log^B X 的 Σ μ²|c_q(N+j)|/φ² 尾，按 m=N+j≤3X 的 gcd 平均为 ≤3X τ(q)，即全尾 ≪_ε X (log^B X)^(-1+ε)；B 取充分大。有限 q≤log^B X，每个 a 的相位 e^{2πia(N+j)/q} 在步长 d 上仅当 q|d 才共振，其余几何和 O(q)，故合计误差即使粗估为 polylog 也足够。q|d 均在截断内，格点计数 X/d+O(1) 精确给主项；e^{2πiaj/q} 不增任何误差。所有 j 统一。这里无须 PNT AP；这是奇异级数本身的正项局部因子平均。

在该 AP 上，N+k₀ 为 d 的倍数且为正偶数，真实奇异级数有下界
$$
\mathfrak S(N+k_0)≥S_d(0)\prod_{p>Y}(1-(p-1)^{-2})=S_d(0)(1-o_Y(1)).
$$
其余移位项绝对值的平均，由 (Sshift),
$$
\sum_{N∈\mathrm{AP}}\sum_{|j|≤J_X,j\ne k_0}
 |\ell_j|\mathfrak S(N+j)
 \le\frac{X}{d}\sum_{j\ne k_0}|\ell_j|S_d(j-k_0)
 +O_A(X\log^{-A}X).
$$
奇异级数为非负（奇数为零），故可对这一随机/经验非负量直接 Markov，无需独立性假设。选 Y=c_ε loglog X，以 Chebyshev 令 d≤log^ε X（任意固定 ε>0，c_ε 足够小）；于是上式为 o((X/d)S_d(0))。所以除 o(X/d) 个 N，其余项绝对值≤(a/4)S_d(0)。从 (L) 对整个 dyadic 段 Markov，取 A≫ε，移除 o(X/d) 个异常点后 |Z_raw/N−\mathcal P_X(N)|≤1。故在剩余 (1−o(1)) 该 AP 点，
$$
Z_{\rm raw}(N)/N≤-(a/2)S_d(0).
$$
分母本身：对同一 AP，𝔖(N)≥S_d(r)∏_{p>Y}(1−(p−1)^-2)=S_d(r)(1-o_Y(1))，且由 (Sshift) j=0，平均为 S_d(r)+o(1)。因为 S_d(r) 有统一正下界及上界，从非负超出最低值的部分再用 Markov，可去除 o(X/d) 点使 𝔖(N)≤2S_d(r)（也可在允许更慢阈值时得 (1+o(1))）。由此
$$
\boxed{\#\left\{X≤N≤2X,\ 2|N:\ \frac{Z_{\rm raw}(N)}{N\mathfrak S(N)}
 ≤-c\log\log\log X\right\}\gg_\epsilon X/(\log X)^\epsilon.}
$$
实际上几乎全部该 primorial AP 的点都满足不等式。此计数比仅由负平均及点态 bound 推得的 XlogloglogX/log^{1+ε} 强，也比此前 X^{59/65−ε} 强；完全无条件。

**每个固定强度的负尾有正下密度。** 任取 C>0。先取**固定且足够大 Y,d,r**，使 Σ_{j≠k₀}|ℓ_j|S_d(j-k₀)≤(a/100)S_d(0)，prod_{p>Y}≥0.9，并使 a S_d(0)/(16 S_d(r))>C+1。这些由上述 DCT 及 S_d(0)→∞ 保证。然后令 X→∞，(Sshift) 和两次 Markov 仍用：其他移位绝对总量≤aS_d(0)/4 的 AP 点比例至少 .95−o(1)；用 𝔖(N) 平均 S_d(r) 与非负性，𝔖(N)≤4S_d(r) 的比例至少 .75−o(1)。再由 (L) 移除 o(1) 比例 AP 异常点。交集有固定正比例，且 Z_raw/N≤−aS_d(0)/2（若必要再增大 Y），所以 ratio<−C。每个大 dyadic 至少 c_C X/d 个真偶 N，故整体中的偶数集合有严格正下密度。这里 d 可以依 C 很大，但固定，不把固定模均匀性偷换到幂次模。

## 7. 精确修复的可达尺度，以及任何有效修复都必须支付的真实大改动

先确认**普通 additive 物理 minor mask**的均方上界。在同一 Q_N、η_N=N^-1/2 处，令 I_N=∫(1−P_{Q_N,η_N})S_X²e^{-iNα}dα/(2π)。共用安全集合去掉 q≤Q_-=⌊X^.25⌋ 各中心 η_-/2 内芯。固定 v=η/η_-，所有实际 1−P 支持在该集合；∂_v P 仅在过渡带且仍位于安全集合（所有大 dyadic 孔互离）。Dirichlet 逼近选 T≈1/η_- 给 Q_-<q≤T，Vaughan sup≪ X^{7/8}log⁴ X，全域 ΣΛ²≪Xlog X，故安全区 ∫|S_X|⁴≪X^{11/4}log⁹X。同第3节的 q-prefix 最大值（此处真实不交）与 v 一维 FTC 再付 log²X，得到**普通真 additive minor**的无条件
$$
\sum_{X≤N≤2X}|I_N|²\ll X^{11/4}\log^{11}X.
$$
独立 inverse-warp/显式 inverse Fresnel 证明 exact-warped-critical-mask.md 已构造真实 beta 零点窗 W_inv（以及显式 quadratic Fresnel 版），其 (IT) 给 Z_inv(N)=I_N+O_ε(N^{77/130+ε}+N^{1/2}log²N)，故同样达到此均方。这里只确认 additive phase 一贯、真正指数与校正代价；不重复那个真实 beta warped 窗传递证明。新窗不是原形 W_m，不能以此声称原形窗均方被证明改进。

更普遍地，对任意序列 C_N（可能复数），若在偶数上的均方 Σ|C_N|²=o(X³)，三角不等式与 (MSe) **强迫**
$$
\boxed{\sum_{X≤N≤2X,\,2|N}|C_N-Z_{\rm raw}(N)|²
 \sim\frac76 C_{L,e}X³.}
$$
即修复量本身携带原窗的全部领先均方能量。若在所有整数上有小均方，亦有与 (MS) 相应的精确全整数常数。这个必要结论只依赖修复后的小均方，**与任何局部 Fourier/零点 multiplier 支持假设无关**；即便差值只在若干有理孔附近改 multiplier，也不能绕过它。不是说点态 multiplier 自身必须大发散（聚集后算术系数可以放大），而是整个修复统计量不可能被当作均方小扰动。

更强的逐点数量：取第6节 Y=c_ε loglog X、d≤log^ε X。假设 Σ_{X≤N≤2X}|C_N|²≪X^{3−σ}log^B X 某固定 σ>0（实际 inverse warped 有 σ=1/4、B=11）。甚至只需 o(X³(logY)²/d)。因 even G(N)=N𝔖(N)≥c_*X，Markov 表明 |C_N|>(c/2)G(N)logY 的例外仅 o(X/d) 个（后一较弱假设也给此）。去掉这些例外，第6节仍留下 (1−o(1)) 的整条 AP 点，且
$$
\boxed{\Re(C_N-Z_{\rm raw}(N))\ge c' N\mathfrak S(N)\log\log\log X.}
$$
因此每个大 dyadic 至少 ≫_ε X/log^ε X 个真偶 N 要作如此**正方向**的大校正。特别 C_N=Z_inv 或 Z_Fr 是真正存在的修复，完全无 RH。这进一步否定了把 inverse chirp 视作小的均方误差。若只在这一窄 AP 求和，校正能量仍≥cX³(logY)²/d；全域的精确常数结论更强（对实际 inverse MS-saving 成立）。

以上仅说明原形临界统计量的负尾由真实算术 Fresnel 泄漏主导、修复后的 additive minor 才符合 classic 小弧均方。即使校正后，还需要独立解决大弧逐点余项以及小弧在**每个**偶 N 的一侧估计；不能凭任何一个均方、极限律、负尾反 theorem 便宣称证明或反驳 Goldbach。
