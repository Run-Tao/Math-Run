# 强哥德巴赫猜想：Gamma 双零点相位的独立审稿（首轮）

日期：2026-12-29。状态：**归约主稿未收到；以下为独立数学核验，不是哥德巴赫猜想的证明，也不主张结果的发表新颖性。**

## 0. 材料边界

实际收到 Goldbach-research-kit.zip（9 个文件，含 goldbach.tex、PDF、arcs.py、results.csv 等），不是消息所列的 Goldbach-zero-phase-kit.zip。收到的稿件公式编号止于 (10)，(3)–(7) 属于 Vaughan 分解与圆法，而非所要求的双零点公式。关联电脑离线；尚未取得零点实验源码、零点数据与公式 (11)–(16)。以下不把缺失公式标作通过或否决。

对收到稿件的局部检查：

- (3) Vaughan 恒等式可直接用 1*Λ=log、μ*1=δ₁ 验证。
- (4)–(5) 的分块及 Cauchy 机制给出文中所述经典小弧上界结构；这不等于双零点求和的控制，也不是 5/6 次方误差的证明。
- (6)–(7) 对数级 Q 的大弧绝对误差控制不能直接升级成 O(N^{5/6})。特别是固定 A 时 e^{-A} 只是常数，不是 N 的负幂；即便得到 N(log N)^{-B}，任何固定 B 也不能推出 N^{5/6}。
- (8)–(10) 是半素数因子限制与筛法转移，不是所要求的零点归约。本轮不认证其中外部定理的输入。

## 1. 相位：能严格验证的部分

令 $\rho_j=\beta_j+i\gamma_j$，$0<\beta_j<1$，$N>0$，定义**候选的连续卷积核**（不能未经证明认定它是点态 Goldbach 双零点项）

$$
K_N(\rho_1,\rho_2)=
N^{\rho_1+\rho_2-1}
\frac{\Gamma(\rho_1)\Gamma(\rho_2)}
{\Gamma(\rho_1+\rho_2)}.
$$

这个核精确等于有限的 Beta 积分 $\int_0^N t^{\rho_1-1}(N-t)^{\rho_2-1}\,dt$，对任意两枚这样的零点成立。

设 $\gamma_1,\gamma_2>0$，$S=\gamma_1+\gamma_2$。对固定实部范围，Stirling 展开给出

$$
\Gamma(\sigma+it)=\sqrt{2\pi}\,t^{\sigma-1/2}e^{-\pi t/2}
\exp\{i[t\log t-t+(\sigma-1/2)\pi/2]\}(1+O(t^{-1})).
$$

因此，当两个虚部都趋于正无穷时，

$$
K_N=\sqrt{2\pi} N^{\beta_1+\beta_2-1}
\frac{\gamma_1^{\beta_1-1/2}\gamma_2^{\beta_2-1/2}}
{S^{\beta_1+\beta_2-1/2}}
e^{i\Phi_N}(1+O(\gamma_1^{-1}+\gamma_2^{-1})),
$$

$$
\Phi_N=S\log N+\gamma_1\log(\gamma_1/S)
+\gamma_2\log(\gamma_2/S)-\pi/4.
$$

**结论：用户给出的相位在上述核和同号正虚部区域是正确的一阶渐近式，不需要 RH 才能验证相位。** 但实部决定振幅；将振幅简化为 $\sqrt{2\pi/S}$ 则要求两枚零点均在临界线上。

- 负虚部同号由共轭得到。
- 异号时指数因子为 $\exp[-\pi(|\gamma_1|+|\gamma_2|-|S|)/2]$。当 $S$ 小时要用精确 Gamma 函数，而不是将正虚部公式机械套入。
- 若采用 Cesàro 核且分母是 $\Gamma(\rho_1+\rho_2+k+1)$，相位常数变为 $-\pi/4-(k+1)\pi/2$；必须同时修改振幅。不同 Fourier 符号约定亦须从原积分验证。

若两枚零点均在临界线上且虚部为正，还可以从 Gamma 的反射公式得到**精确振幅**，无需对振幅使用渐近展开：

$$
|K_N|^2=\frac{\pi}{S}\frac{\sinh(\pi S)}{\cosh(\pi\gamma_1)\cosh(\pi\gamma_2)}.
$$

这个公式来自 $|\Gamma(1/2+it)|^2=\pi/\cosh(\pi t)$ 与 $|\Gamma(1+it)|^2=\pi t/\sinh(\pi t)$。因此平衡区振幅接近 $\sqrt{2\pi/S}$ 的误差实际上指数小；计算时建议用 log-sinh/log-cosh 避免溢出。

### 1.1 对称区的二阶改进（条件明确）

对临界线零点，固定 $\gamma_1,\gamma_2\in[T,2T]$，取 $B_2(\sigma)=\sigma^2-\sigma+1/6$。展开 $\log\Gamma(\sigma+it)$ 至 $1/t$ 后，相位的首个修正为

$$
\Delta=\frac{1}{24\gamma_1}+\frac{1}{24\gamma_2}+\frac{1}{12S}.
$$

于是

$$
K_N=\sqrt{2\pi/S}\exp(i[\Phi_N+\Delta])(1+O(T^{-2})).
$$

这里误差是逐项复相对误差，且在这个双临界线、平衡区内对 $N>0$ 一致。每个 dyadic 壳含 $O(T^2\log^2T)$ 个有序对，因此修正后的壳误差绝对和是 $O(T^{-1/2}\log^2T)$，对 dyadic $T$ 可求和。只保留原相位，逐项 $O(T^{-1})$ 的相对误差直接求和只能给 $O(T^{1/2}\log^2T)$，不能用它证明全局余项可求和。

此结论只处理**平衡的同号临界线区**。不平衡区、非临界线零点和从连续到离散的归约仍须独立处理。该条件结论不假设所有零点都在临界线上。

## 2. 障碍一：裸双零点核绝对不收敛（无条件）

**命题。** 对固定 $N>0$，以重数计入全部非平凡零点，候选核在 $T<\gamma_1,\gamma_2\le 2T$ 上满足

$$
\sum_{T<\gamma_1,\gamma_2\le 2T}|K_N(\rho_1,\rho_2)|
\asymp_N T^{3/2}(\log T)^2.
$$

证明：$0<\beta_j<1$，平衡区内 $\gamma_1,\gamma_2,S\asymp T$，Stirling 的幂次抵消至 $T^{-1/2}$，对固定 $N$，$N^{\beta_1+\beta_2-1}$ 上下有界。故 $|K_N|\asymp_N T^{-1/2}$。Riemann–von Mangoldt 零点计数给出该区 $\asymp T\log T$ 枚零点。乘积即结论。证毕。

这否定的是裸核的**绝对收敛与无条件 Fubini 交换**，不是否定某种指定正则化下的分布公式。甚至在 RH 下也成立。

严谨路线：先设有限截断或 Abel 正则化，在光滑紧支撑测试函数空间内证明收敛；明确截断次序、边界项、恢复特定整数系数的合法性。分布收敛不保证在某点有定义；一般不能直接把两个分布相乘，也不能未经论证乘以不光滑的大小弧指示函数。有限截断处的卷积等式本身不解决极限交换。

现成文献提供**加权平均**而不是裸点态展开的可检验基准：Languasco–Zaccagnini 的 Cesàro 平均公式 (k>1)，以及 Brüdern–Kaczorowski–Perelli 的任意 k>0 Cesàro–Riesz 平均公式。不应把这些平均公式直接解释成单个偶数的表示数。

简单离散反例：定义 $F(N)=\sum_{m<N}(N-m)r(m)$，严格有 $r(N)=F(N+1)-2F(N)+F(N-1)$。若只有 $F(N)=M(N)+O(N^a)$，未经控制的误差二阶差分仍可为 $O(N^a)$；例如交替误差 $(-1)^N N^a$。因此仅对平滑误差作形式微分或差分不产生新的幂次节省。

## 3. 障碍二：相位的曲率只有秩一

$$
\nabla\Phi_N=
\begin{pmatrix}\log(N\gamma_1/S)\\\log(N\gamma_2/S)\end{pmatrix},
\qquad
H=\begin{pmatrix}1/\gamma_1-1/S&-1/S\\-1/S&1/\gamma_2-1/S\end{pmatrix}.
$$

其行列式恒为零，$H(\gamma_1,\gamma_2)^T=0$，另一个特征值为正。也就是说沿同尺度射线，相位只有线性变化，不能直接援引二维非退化驻相估计。$N>2$ 时全正区域内没有同时令两个一阶导数为零的点，但无连续驻点不能推出离散零点和的取消。

用 $d=\gamma_1-\gamma_2$ 改写，

$$
\Phi_N=S\log(N/2)+\frac{d^2}{2S}
+\frac{d^4}{12S^3}+O(d^6/S^5)-\pi/4
\quad (|d|\le S/2).
$$

特别地 $|d|\lesssim\sqrt T$ 时，横向的相位变化仅为常量级。Riemann–von Mangoldt 计数在平衡壳内部长度为 $\sqrt T$ 的窗口内提供 $\asymp\sqrt T\log T$ 个零点；故这条带中有 $\asymp T^{3/2}\log^2T$ 个有序对，临界线模型中的绝对振幅规模为 $T\log^2T$，并不自动可忽略。这是绝对规模，不是已证负尾或正尾。

对角 $d=0$ 的相位为 $2\gamma\log(N/2)-\pi/4$，对应频率 $\log((N/2)^2)$。若 $N/2$ 是素数幂，存在 Landau 型显式公式中的算术共振频率。不能从固定频率公式外推出随 N 增大的均匀估计；这只标识值得分别检验的子族。

## 4. 障碍三：自然的共轭 Beta 核并不正定（严格反例）

**命题。** 对任意 $\sigma>0$、不同实数 $t_1,t_2$，令 $z_j=\sigma+it_j$，构造 Hermitian 矩阵

$$
G_{ij}=\frac{\Gamma(z_i)\Gamma(\overline{z_j})}
{\Gamma(z_i+\overline{z_j})}.
$$

则这个 2×2 矩阵不正定，且具有一个负特征值。

证明：
$G_{ii}=|\Gamma(z_i)|^2/\Gamma(2\sigma)>0$。
Gamma 积分的严格三角不等式给出
$|\Gamma(2\sigma+i\tau)|<\Gamma(2\sigma)$（$\tau\ne0$），因为 $e^{i\tau\log u}$ 在正测度区间上不是常相位。因此

$$
\det G=|\Gamma(z_1)\Gamma(z_2)|^2
\left(\frac{1}{\Gamma(2\sigma)^2}
-\frac{1}{|\Gamma(2\sigma+i(t_1-t_2))|^2}\right)<0.
$$

乘入 $N^{z_i+\overline{z_j}-1}$ 仅相当于对角可逆合同和正标量，仍不能恢复正定性。证毕。

几何解释：Beta 积分的第二个函数取在 $1-u$，而不是 $u$，反射算子的负子空间不能忽略。因此不能直接将这一共轭核当作 Gram 矩阵做平方和下界。该反例不排除真正引入带有算术权重的其他正定方法，但提出任何此类方法必须明确新核、正定证明及从新核向原有带符号双零点和转移的误差。

## 5. 5/6 指数到底需要什么

令 $R_\Lambda(N)=\sum_{a+b=N}\Lambda(a)\Lambda(b)$，$R_p$ 仅计素数对（权为 log a log b）。含至少一个真素数幂的项数 $O(\sqrt N)$，故

$$
0\le R_\Lambda(N)-R_p(N)\ll \sqrt N\log^2 N.
$$

这说明：**若**能在所有充分大偶数上证明
$R_\Lambda=N\mathfrak S(N)+Z_\mathfrak m(N)+E(N)$ 且 $|E|\ll N^{5/6}(\log N)^C$，再证明所提出的带正固定余量 $N^{5/6+\delta}$，那么确能得到 $R_p>0$（定量阈值另需与已核验范围衔接）。这个推论不确认前两项假设成立。

收到的资料并未定义该 $Z_\mathfrak m$，也无证明 $E$ 的 5/6 指数，故目前有两个互不等价的缺口：**归约恒等式及一致误差**、**其指定正则化下的逐偶数单边界**。不能把二者合写为已证引理。即使逐偶数单边界成立，仍需实际阈值才能证明全部强哥德巴赫猜想。

一个可先单独证明的较小引理不是最终单边界：在明确正则化后，建立平衡的同号块 $\sum_{T<\gamma_j\le2T}K_N$ 的统一界，再与不平衡、异号、共振扣除和截断误差共同核算。不能用单一块估计就假设整个双和满足所需的下界。

## 6. 下一轮顺序

1. 获取真正的 Goldbach-zero-phase-kit.zip 和包含 (3)–(16) 的主稿，核对具体 Fourier 约定、零点集合（是否涉及 Dirichlet L 函数）、截断方法与误差依赖。当前不把用户的相位视为已证归约。
2. 分别处理同号平衡块、近对角区、同号不平衡区、异号及实零点；先用精确 loggamma 验证符号与振幅，再以 1/24 修正相位计算截断差。
3. 分离同一 N 上原始负尾和扣除有理频率后的负尾；记录截断高度、区间、零点缺失、误差和明确定义。固定样本最高风险只能当数值诊断。
4. 若尝试谱方法，先做两维矩阵反例测试；若尝试驻相，先分离退化方向、近对角带，以及实部问题和算术共振。

## 附录：小规模独立数值核验

使用 60 位精度的 mpmath 精确 loggamma，对四组**人工选择的虚部**（不是零点数据）核验相位。取 N=10^6，实部均取 1/2，误差为折叠到 (-π,π] 的相位差：

| 虚部 (t,u) | 原相位误差 (rad) | 加 Δ 后误差 (rad) |
|---|---:|---:|
| (14,21) | 7.34248449e-3 | 1.214648357e-6 |
| (100,120) | 1.142680866e-3 | 4.098109583e-9 |
| (1000,1300) | 1.099498365e-4 | 3.765167371e-12 |
| (10000,10001) | 1.249937506e-5 | 5.20755225e-15 |

附带 phase_check.py 可独立复现，每组也检查了标准化 Beta 核行列式为负。该测试仅核对渐近式和代数反例，没有检验实际零点的相关性，更不是关于 Goldbach 的数值证据。

## 参考依据

- NIST DLMF, §5.11 Gamma Function asymptotics: https://dlmf.nist.gov/5.11
- NIST DLMF, §25.10 zeta zeros: https://dlmf.nist.gov/25.10
- A. Languasco and A. Zaccagnini, *A Cesàro average of Goldbach numbers*, https://arxiv.org/abs/1206.0251
- J. Brüdern, J. Kaczorowski and A. Perelli, *Explicit formulae for averages of Goldbach representations*, https://arxiv.org/abs/1712.00737
- H. Helfgott, *Minor arcs for Goldbach's problem*, https://arxiv.org/abs/1205.5252

以上命题的证明为本轮独立推导。未完成查重，不宣称学术首创；未使用 RH 或随机性作为无条件引理。若涉及临界线模型，均已显式限制适用区域。
