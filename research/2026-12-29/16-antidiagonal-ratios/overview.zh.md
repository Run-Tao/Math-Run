# 第十六轮：反向比值偏移与整格块谱压缩

2026-12-29 17:22（北京时间）。**未证明强哥德巴赫。** 本轮解析路线得出新的条件归约；几何/双线性路线在明确单位端点、平衡尺度下取得了完整有号图矩模块，而不是只计单条路径。

## A16：只需一个方向的固定半径比值信息

[完整 A16](A16-one-direction/ANTIDIAGONAL_ONE_DIRECTION.md)、[代码](A16-one-direction/verify.mjs)。对照 Gou–Wang–Xu [§2.1, §3.1–3](https://arxiv.org/html/2611.18825v1) 和 [A15](../15-weak-ratios/overview.zh.md)。

给定移动分母 \(\Re s=\Re t=1/2+\eta\)、\(\eta\asymp1/\log q\) 与双对数高度；只要求固定 \(\rho=1/100\) 的反向 numerator 圆 \((u,v)=(w,-w), |w|=\rho\)，direct 及 reflected untwisted ratios 相对 \(\varphi^*(q)\) 的**绝对**误差圆周 L¹ 均值 o(1)（允许高度固定多项式因子）。不是整个双圆盘，不是向前偏移。反向保持 \(a+b-1=s+t-1=z\) 不变，A15 Mellin-zero 消近反对角奇性，Cauchy 成本为固定 \(2/\rho^2\)。

新关键：\(D_-^2R=\partial_u^2R+\partial_v^2R-2\partial_u\partial_vR\)。真实 ratio 的纯导数 \(L''(s)/L(s)\) 独立 t；integrated rational detector 的 t-Mellin 反演恰为 \(g(1/N)\)，归一后二纯项均为 \(O(N^{-1/2}\log^C N)\)。模型在两轴 direct Euler 局部因子恰 1、reflected 因 reciprocal \(\zeta_q(1)\) 零而消失，纯导数为零。因此只须单方向固定半径，无需 forward polarization。A15 的 primitive 导子和低高度尾、Euler 投影、主极点抵消及无条件上界筛的 C¹ 逼近继续有效，得到同样中央定性 Goldbach 渐近（充分大偶数）。**条件 AD 未证；固定反向圆半径的新一致性可能比 A15 强，不能称所有意义都更弱。**

严格压力测试：仅要求自然 conductor-normalized error \(\varphi^*(q)\epsilon(q)e^{\log q|\Re w|}\) 并不从解析信息自动给积分余项小。构造 \(U(w)=\sinh((\log q)w/4)\)，四因子 \(U(u)U(v)U(u+z)U(v+z)\) 在功能方程反射下不变、两轴严格 0，乘 completion ratio 给 exact parity FE compatibility，并以 \(q^{1-s-t}u_*^{-s}v_*^{-t}\) 作基倍数。取 \(N=q=2^m\)，mixed derivative 的 Mellin 积分精确为
\[
\frac{\varphi^*(q)}{\varphi(q)}\frac{\epsilon(q)\log^2q}{64}
[q^{-1/2}W(u_*/\sqrt q,v_*/\sqrt q)+q^{1/2}W(u_*\sqrt q,v_*\sqrt q)-2W(u_*,v_*)].
\]
前两项由 boundedness/decay 消失，若 \(\epsilon=1/\log q\) 仍增长。该例只是抽象 analytic error 模型，不是真实 L 函数或对 ratios 猜想的反例；它排除单靠自然增长界/功能方程/轴零的形式推导。独立主审重跑 1708 exact checks。

## B16：宏观位移上平衡 unit-slope lattice 的完整有号 minor-arc 图矩

[完整 B16](../16-extended-trace/B16/B16-lattice-compression-and-trace-zh.md)、[代码](../16-extended-trace/B16/verify-B16.mjs)。根据 Hughes [原稿 §4 Theorem24 与 §8](https://arxiv.org/pdf/2612.15815v1) 的模型矩定理。限制 \(|\nu|\asymp X, M,N'=X^{1/2+o(1)}\)，物理盒 \(A=d_0YM, B=N'\)，原单位位置 \((uv,\nu)=1, (u,v)=1\)。band primes 排除 \(p|\nu\) 后只丢 o(1) harmonic mass，原模型证明仍适用（审文详见 §1）。

对 unit slope \(\xi=u/v\pmod{|\nu|}\)，按格 \(\Lambda_\xi=\{(u,v):u\equiv\xi v\bmod{|\nu|}\}\) 直和。将各格内 primitive 格坐标的物理点均纳入扩图，不再要求物理 primitive 或单位；不同格中相同非单位 P 为不同格态。原 raw 与 comparison 核、band lines、goodness 相位都精确为扩图限制；原图 \(\mathcal A=P\widetilde{\mathcal A}P\)。全 Schatten trace 单调：
\[
\mathrm{tr}(\mathcal A\mathcal A^*)^R\le\mathrm{tr}(\widetilde{\mathcal A}\widetilde{\mathcal A}^*)^R.
\]
必须对全空间；rooted diagonal 压缩不成立，3×3 有号矩阵反例由 4 变为10001。

扩图根一一对应规范 detν 且两行 primitive 的矩阵 \(M_\nu\)；新计数主密度为 \(\varphi(|\nu|)/|\nu|\)（**不是** B15 原单位根 \(\rho_\nu\)），给定 detν residue mod S，误差 \(ABX^{-1/200+o(1)}\)。对第二行 gcd 作 e∣ν 排容、处理 nonunit Kloosterman parameter gcd(u,ν/e)（过大直接删）、大 e 用 \(\sum_{u,w}(u,w)\ll AB\log X/e\)。局部 band kernel line 分布独立；normalized 坐标与边界复杂度为 X^o，按原网格将每条任意原长度 2R 的路径计数；全路径绝对质量 X^o，故误差仍幂省。使用现成 model Theorem24 得 \(C_*^2\mathrm{tr}(\mathcal A\mathcal A^*)^R\ll AB L^{-2RE}\)，任意固定 E 可选参数。再分格取宽 \(|\nu|/(d_0YM^2)\) 的斜率小窗，det/ν 是整数、同一 determinant 解仅差 P 的整数倍，因此每窗 O(d0Y) 位置、只有常数邻窗，消除原 O(|ν|) 的邻窗损耗。得到 unit-restricted F 的 \(|\langle F,K F\rangle_*|\ll AB L^{2C-E}\)（K=raw−comparison）。原 (8.1) comparison 的每 k' 候选 ℓ' 原粗 O(|ν|)，由 \(\nu|bk'-a\ell'\)、a⊥ν、候选区间 O(|ν|) 精确修成 O(1)。

这比 B15 根计数大一步：**原固定 shift 的 balanced unit-restricted 有号图迹和对应 raw−comparison pairing 被恢复到宏观 shift**。没有证明 comparison 本身小、真实 sieve 端点全归约、raw 碰撞全估计、unbalanced Type II、Type I 或 Goldbach。原模型矩定理已发表部分不能据为新证明。主审实跑 8392 roots（1774 非单位）、6618 phases、282688 normalized determinant、5424 同 determinant 线差、187136 CRT（45850 非单位右端、35252 S 与u 非互素）、12400 finite trace 压缩均通过。

独立备选 [完整 ν 路径 Bonferroni 掩码](../16-lattice-compression/root-bonferroni.md)（主审 3120 BigInt checks）证明短路径 K 满足 \(K(1+\log\log\log X)+\log\log X=o(\sqrt{\log X})\) 时全部 ν-prime unit masks 的完整独立局部产品主项及统一误差；R 的原参数范围并不自动保证该条件，更重要的是不能把单路径相对误差当有号全迹界。

## 第十七轮下一步

A17 从形式弱化转向实际 ratio-family 估计：近临界线 reciprocal mollification、approximate functional equation、确定性截断和 congruence off-diagonal scale，认真核负矩文献。B17 尝试修剩余宏观 major arcs：先对 \(\phi=-\nu\theta\) 的所有 lift 求平均，得到 \(\nu\mid U-V\) 与小分母 r 的 quotient phase，按 mod νr residue Cauchy 而非 q⁶ 角色展开；宏观尺度 Fourier kernel 频率 log^C。候选证明用归一化角色平均、典型/稀有 band Dirichlet polynomial 的高次矩及 GRH 稀疏角色 Gram 大筛，稀有部分只需 α 任意 log-saving（大 smooth-factor 尾仅亚幂，不能说幂省）。仍在独立严证，不能把这个候选当作已移植的 major-arc 定理。

本轮无新增实际 Lean 编译，数值有限测试不替代解析证明。