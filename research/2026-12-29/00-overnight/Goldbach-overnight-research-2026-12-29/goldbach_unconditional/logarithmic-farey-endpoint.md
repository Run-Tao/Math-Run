# Gevrey 平滑窗把固定幂次退让缩到对数：端点反定理的正面对应

本稿与 endpoint-major-arc-leakage.md 的负面结论互补：在**特殊合法的固定 Gevrey-2 窗**上，若将最尖锐的自然宽度略加宽一个对数幂、分母上限略缩一个对数幂，则可以无条件保留 MS1 的指数 11/4，只损对数。真 β、真实 ζ 零点和 Λ 始终保留，无 RH/GRH；仍没有给单点负尾或哥德巴赫证明。此前 MS1 在任意固定 C^∞ 窗上给 11/4+δ 族；这里要求新的定量光滑性，不声称原 C^∞ 任意窗也能达到纯对数损失。

## 命题

固定实数 M>1、充分小的 c₀>0。设
$$
 \eta_N=N^{-1/2}(\log N)^{2M},\qquad
 Q_N=\left\lfloor c_0 N^{1/4}/(\log N)^M\right\rfloor.
$$
N 充分大，指定 b、B₀=W₀f 如 MS1：b 实偶、0≤b≤1、支于 [-1,1]、半平顶恒1；B₀ 固定支离原点、实偶、光滑。**额外要求**二者为 Gevrey-2，即对 A=b 或 B₀，任意整数 j≥0，
$$
 \|A^{(j)}\|_\infty≤C^{j+1}(j!)^2
$$
且固定紧支。令 W_N=B₀(1-P_{Q_N,η_N})，Z_f 为原真实同号双零点和（与 MS1 一致，不是 inverse chirped 窗）。则
$$
\boxed{\sum_{X≤N≤2X}|Z_f(N)|^2\ll_{M,b,B_0,c_0} X^{11/4}(\log X)^{M+12}.}
$$
故对于固定 c₁>0，|Z_f(N)|≥c₁X 的整数数目 ≪X^{3/4}(log X)^{M+12}。不把它外推到 η=N^{-1/2}、Q=N^{1/4} 的尖锐端点。

此窗族不是空假设：函数 e^{-1/(1-x²)} 取 |x|<1、外延零，是 Gevrey-2。证明为复圆 Cauchy：在实 x 临边时用半径小固定倍 (1−|x|) 的复圆，Re(1/(1-z²))≳(1−|x|)^{-1}；j 阶导数≤j! C^j (1−|x|)^{-j}exp[-c/(1−|x|)]≤C^{j+1}(j!)²。远边同理。缩放此非负偶 bump 作为支于 [-1/4,1/4] 的概率密度，卷积 [-3/4,3/4] 的指示函数即得合法 b（还精确有 ∫b=3/2）。B₀ 可选固定 Gevrey-2 窄偶 bump 在 W₀>0 的离0区，再定义 f=B₀/W₀ 于该区、外延零；f 光滑且 B₀ 确为所需乘积。无需假设整个原 W₀ 是 Gevrey。

## 1. 真实谱先变到准确物理核，不近似 Farey 掩膜

沿用 endpoint 反定理第3节及 MS1 (T1)。因 η_N≥N^{-1/2}、Q_N²η_N≤c₀²、B₀ 离原点，U16 的全部弧形算子与真实 β 处理适用。小常数 c₀ 还保证 N∈[X,2X] 的**整个** Q 上限与 η 最大值的孔互离。设 g_N(t)=χ(1+t/N)/(1+t/N)·\check W_N(N\log(1+t/N))，固定 χ 与上述证明一致，则
$$
Z_f(N)=\sum_{m} R(m)g_N(m-N)
 +O_\epsilon(N^{77/130+\epsilon}+(Q_N^2+\eta_N^{-1})\log^2 N).
$$
可取 ε 固定够小（例如 ε=1/100）；求平方后这些均远小于 X^{11/4}。取固定平滑 V=1 于 [0,3] 支于 [0,4]，S_X(α)=ΣΛ(n)V(n/X)e^{inα}。因 χ 限制 m≤3N/2≤3X，V 不改变任何相关 R(m) 项。Poisson 与 Fourier 号约定给精确
$$
\sum_mR(m)g_N(m-N)=\int_{-\pi}^{\pi}
 \mathcal G_N(-\alpha) S_X(\alpha)^2 e^{-iN\alpha}\frac{d\alpha}{2\pi},
\qquad \mathcal G_N=\operatorname{per}(\widehat g_N).
$$
重点是实际物理符号 G_N，不是其零阶 Taylor 近似。

## 2. 多孔平顶 core 上的高阶 Gevrey 削除：任意负幂统一误差

写每孔 A_{θ,N}(z)=B₀(θ+η_N z)b(z)，有一致的 Gevrey-2 常数，因为 η≤1 且 Leibniz 中 \binom ja (a!)²((j-a)!)²≤(j!)²，并把 j+1 吸入 C^j。固定支于是逆 Fourier 有一致指数型尾
$$
|\check A_{\theta,N}(u)|\le C\exp[-a\sqrt{|u|}]
$$
某 a>0：反复分部积分得到 C^{j+1}(j!)²|u|^{-j}，选 j≈c√|u| 即证。同样适用于 base B₀。χ 本身无需 Gevrey，因为在下列核心 u 范围它恒1、在尾部只需有界。

令η=η_N，r=(Nη²)^{-1}=log^{-4M}N，e=rη，ζ=(α−θ)/η。精确孔符号为
$$
\widehat g_{N,θ}(α)=\int\check A_{\theta,N}(u)e^{iζu}\chi(e^{rηu})
\exp\left[ i\alpha\sum_{l\ge1}\frac{r^l\eta^{l-1}u^{l+1}}{(l+1)!}\right]du.
$$
ζ 的线性项保留。对任意固定 |α|≤C₁，括号内的复函数是 r 的整函数。在 |r|≤κ/(1+|u|)^2 圆盘，η≤1（作为此 Taylor 的固定实参数），有 |rηu|≤κ，因而
$$
\left|\sum_{l\ge1}\frac{r^l\eta^{l-1}u^{l+1}}{(l+1)!}\right|\ll\kappa
$$
（级数首项是 ru²/2，其余为 exp 小量因子）。故指数的 Taylor 系数 p_j(u;α,η) 由 Cauchy 有 |p_j|≤C₁′[C₂(1+|u|)²]^j。选
$$
U=(\log N)^p,\quad p=M+1\in(2,2M),\qquad J=\left\lceil C_A\log N/\log\log N\right\rceil
$$
其中 C_A 随目标幂次 A>0 足够大。|u|≤U 时 rη U→0，χ=1；实际 r C₂(1+U)^2≪log^{2p−4M}N=log^{-2(M−1)}N，故 Cauchy 尾几何和在此区间统一 ≤N^{-A-2}（常数可按目标加大）。积分 ‖\check A‖₁ 有一致常数，不丢 U 幂。

在 |u|>U 的实际积分中，χ 有界而指数纯虚，故 e^{-a√|u|} 尾任意负幂。对延拓的有限 Taylor 项 j<J 同样：因为 √U=log^{p/2}N≫J log U=O_A(log N)，且 x↦√x/log(1+x) 在充分大处递增，有 j log(C₂(1+|u|)²)≤(a/2)√|u| 对所有 |u|≥U、j<J（N充分大）。因此全部 J 项的外尾积分 ≤C J∫_{|u|>U}e^{-a√|u|/2}du，仍任意负幂。**这一步防止高阶展开的系数增长悄悄抹掉几何小量。**

所以可把有限 Taylor 系数的 u 积分延至全轴，以 N^{-A-2} 一致误差换成真正窗口导数。j=0 给 W_θ(α)。j≥1 的公式（和 MS1 附录相同）精确为
$$
 N^{-j}\sum_{k=1}^j c_{j,k}\,α^k W_θ^{(j+k)}(α),\qquad
 c_{j,k}=\frac{i^{-j}}{k!}
 \sum_{\substack{l_1+\cdots+l_k=j\\l_i≥1}}\prod_i\frac1{(l_i+1)!}.
$$
因为 p_j 的每一项为 (iα)^k η^{j-k}u^{j+k}/[k!∏(l_i+1)!]，积分乘 i^{-(j+k)} A^{(j+k)}(ζ)；A 导数再贡献 η^{j+k}，总 r^j η^{2j}=N^{-j}。这同时证明系数与孔中心无关。固定 base 用 η=1、θ=0（r=N^-1）完全同样选择 J。于是把所有孔从 base 扣去后，以上正阶项是**整窗 W 的导数**而非单孔平顶近似，全体恒零区内它们逐项为零。对 O(Q²) 孔求和，初取误差 N^{-A-2} 足以吸收。结论：在固定 |α|≤C₁、W_N 在 α 邻域严格为0的每一点，|\hat g_N(α)|≪_A N^{-A}。

不能漏掉 Fourier 周期化的无界别名。单孔在任意 α 的精确变换，以 MS1 A1 的 H_k 变量 z=ηt 写出，经固定阶 z 导数分部，在 r≤1 时有
$$
|\hat g_{N,θ}(α)|\ll_L(1+|α-θ|/η)^{-L}
$$
统一任意固定 L（下一节含参数导数给同一事实）。取 C₁ 大于所有 θ 的绝对值加足够常数，对 |α+2πk|>C₁ 的孔尾和 O_L(Q²η^L)=O_A(N^{-A})（固定 L 足够大，log 因子可吸收）。**固定 base η=1 不享有这个 η^L。** 对它单独用 A1 中 H_k(k=1/N, θ=0,η=1) 的任意固定阶 k-Taylor 与固定 Schwartz 半范数余项；在 base 频支之外，所有 Taylor 系数（上述 B₀ 导数）为零，故该尾为 O_{A,L}(N^{-A}(1+|α|)^{-L})，周期求和安全。这仅用固定阶，不需再控制 α 无界时的大 J Cauchy。

定义整段安全集合 U_X={dist_{2π}(α,2πa/q)≥η_-/2 对全部 q≤Q_-}，Q_-为 X≤N≤2X 的 Q 最小值、η_-为 η 最小值。对 α∈U_X^c，全部实别名上的 W_N 都在该点的邻域恒0，因为实际每个 N 包含这些平顶，孔互不交。由上得
$$
\sup_{X≤N≤2X,\,α\notin U_X}|\mathcal G_N(α)|\ll_A X^{-A}.
$$
这里不仅扣掉了 core 的中心，而是**整个共用平顶内部**。边界点若等号属于 U_X；无边界分布问题。要求 M>1 恰为本证明选择 2<p<2M 留出空间：p>2 让 Gevrey 尾任意负幂，p<2M 让 Cauchy 几何因子趋零。M=1 时没有这样的 p，本论证不能直接给相同结论；并未证明更小的对数退让不可能。

## 3. safe U 上的真实非紧支符号和两个连续参数

设 Q_+,η_+为相应最大值。Q_±≍X^{1/4}/log^M X、η_±≍X^{-1/2}log^{2M} X。用参数 w=N/X∈[1,2]、v=η/η_-∈[1,C] 与独立 Q∈[Q_-,Q_+]，构造同精确物理核的函数 G_{w,v,Q}(α)。对任意上述参数有 |1/(wXη²)|≪log^{-4M}X≤1；不必给这些独立参数的全部 core 消除，只在上节对实际 N 符号已证明即可。

对各孔，取 z=ηt、e=(wXη)^{-1}、v_e(z)=log(1+ez)/e，精确 Fourier 核为
$$
H_{w,v,θ}(z)=\frac{χ(1+ez)}{1+ez}\check A_{θ,η}(v_e(z))
      \exp[iθ(z-v_e(z))/η],\qquad
 \hat g_{w,v,θ}(α)=\int H_{w,v,θ}(z)e^{i(α-θ)z/η}dz.
$$
在 χ 支撑，v_e(z)≍z，1+ez 有统一正下界。e 的 w,v 及混合一次导数为 O(e)，η 的 v 导数为 η_-=O(η)，η^{-1} 的相对 v 导数有界。v_e(z)=z∫_0^1(1+lez)^{-1}dl；其有限 e,z 导数在该支撑上有多项式界。相位改写为
$$
\frac{θ(z-v_e(z))}{η}=\frac{θ e}{η} z²\int_0^1\frac{l}{1+lez}dl .
$$
所以相位的任意固定 z 阶导数，以及 w,v 各至多一阶（含混合）再求固定 z 阶导数，都是一致多项式界；关键 e/η≤1，取参数导数不失该界。A_{θ,η} 参数导数至少含因子 η'=O(η)，仍统一光滑，逆变换 Schwartz。乘积链式法则给 H 和 w,v、混合导数全部一致固定 Schwartz 半范数。Fourier 端 ∂_v ζ=−ζ/v，额外对 ζ 求导只是乘 z；因此所有实际的 Fourier 参数导数（含混合）仍满足
$$
|\partial_w^i\partial_v^j\hat g_{w,v,θ}(α)|≤C_L(1+|α-θ|/η_-)^{-L},
\qquad i,j≤1 .
$$
固定 base 的 Fourier 符号及 ∂_w 亦有一致 Schwartz 半范数且无 v 依赖。周期化后，令 E_q(α) 为分母 q 的各相关实代表及周期别名的正 envelope 之和；∂_w^i∂_v^j G 的各孔族模≤E_q。由所有中心互离且 η/η_- 有界，距离 η_- 壳内数目一致有界（计实别名重数），故
$$
\sum_{q≤Q_+}E_q(α)\ll_L1.
$$

令 E_X=∫_{U_X}|S_X|⁴ dα/(2π)。对固定 w,v，取真实 Fourier 系数的 q-prefix 可变；其每个 dyadic 层的块 J 互不重叠地分割分母指标，但**孔符号本身的 Fourier 尾有重叠，不能错误使用频域正交**。代替它的是
$$
\sum_{\text{同层 }J}\left|\sum_{q\in J}G_q(α)\right|²
≤\left(\sum_{q≤Q_+}E_q(α)\right)^2\ll1.
$$
在 U_X 乘 S_X² 再 Parseval，每层块系数平方和≤C E_X。任一 q 前缀拆至多 O(log(2Q_+)) 个 dyadic 块；对每个系数用 Cauchy 再求和，得
$$
\sum_n\sup_Q|I_{w,v,Q}(n)|²\ll\log^2 X\cdot E_X,
$$
其中 I 是 G(-α)S_X²1_{U_X} 的第 n 个系数。固定 base 单独用其有界符号；注意 U_X 是偶集合，−α 不改 envelope 总界。对 ∂_w、∂_v、∂_w∂_v 的 I 逐条重复同一估计。二维 FTC：
$$
 I_{w,v,Q}=I_{1,1,Q}+\int_1^w ∂_w I_{s,1,Q}ds
  +\int_1^v∂_v I_{1,t,Q}dt
  +\int_1^w\int_1^v ∂_w∂_v I_{s,t,Q}dtds .
$$
在 n 的 ℓ² 中以 Minkowski、固定有界参数范围积分，得 Σ_n sup_{Q,w,v}|I_{w,v,Q}(n)|²≪log²X·E_X。特别适用于 n=N 的实际三个参数。没有对 N 变窗直接误用普通 Parseval。上一节 U_X^c 的整体 O_A(X^-A) 给每点误差 O_A(X^{1-A}log²X)。

## 4. 真正的 Vaughan 素数弧估计完成尺度

对 α∈U_X，Dirichlet 逼近 α/(2π) 选 R≈16π/η_-；得到既约 a/q 且 Q_-<q≤R、|α/(2π)−a/q|≤q^-2（若 q≤Q_- 就落入被挖去的 core）。经典 Vaughan 估计对 Λ 截到 Y≤4X、再对固定 V 部分求和：
$$
 |S_X(α)|\ll(X/\sqrt q+X^{4/5}+\sqrt{Xq})\log^4 X
 \ll X^{7/8}(\log X)^{M/2+4}.
$$
最后用 Q_-≍X^1/4/log^M、R≪√X/log^{2M}；q>Y 时原和可用平凡 YlogY≤√(Yq)logY。故 E_X≤sup²·∫|S_X|²≪X^{11/4}log^{M+10}X，使用保守 Parseval ∑Λ²V²≪Xlog²X 即足够。加上最大前缀的 log²X，及第1节、2节的均方微小余项，即得声明的无条件定理。

依赖前文真实谱到物理核 T1 和 R2/密度步骤、普通 Schwartz/Parseval、标准 Cauchy 系数估计、Vaughan prime-sum estimate。该结论仍未把 W=原尖锐端点的失败窗改称有效；它是 Gevrey 特定窗族在 log 扩宽下的真实正面改进。

## 附：任意 Gevrey-s 与接近最小对数退让

以上正文独立采用 s=2。完全相同证明允许固定实数 s>1 的 Gevrey-s，即 C^{j+1}(j!)^s 的导数控制，且 M>s/2。此时优化分部次数 j≈c|u|^{1/s}，得固定指数尾 e^{-a|u|^{1/s}}；在第 2 节取固定 p∈(s,2M)（例如 p=(s+2M)/2），则 Cauchy 因子 r U²=log^{2p−4M}→0，系数延拓尾因 U^{1/s}=log^{p/s}≫J log U=O_A(log N)，其他证明、最终 log^{M+12} 完全不变。

这样的非零紧支窗存在：令 a=1/(s−1)>0，g(t)=exp(−t^{-a}) 对 t>0，外延零。复圆半径 c_a t 足够小，使选择正实分支上的 Re(z^{-a})≥c′_a t^{-a}；故 |g^{(j)}(t)|≤j! (c_a t)^{-j}exp(−c′_a t^{-a})。置 y=t^{-a} 后，最大 y^{j/a}e^{-c′_a y} 给 C_a^{j+1}(j!)^{1/a}，乘回 j! 就是 Gevrey-s（j=0 另用有限常数）。在 t=0 各导数因指数衰减连续为0。乘 g(t)g(1−t) 得紧支 bump（Leibniz 只损 C^j）；平移缩放归一再卷积区间指示函数即得合法平顶 b。同理可构造 B₀。因而**对每个固定 M>1/2，可选择某固定 1<s<2M 的合法窗族**，仍得 X^{11/4}log^{M+12}。这不等同于对任意给定 C∞ 窗成立；M=1/2 没有 1<s<p<2M 的空间，本方法不能覆盖。不存在非零紧支实解析 bump 也是为什么不能直接取 s=1 作为本证明的参数。
