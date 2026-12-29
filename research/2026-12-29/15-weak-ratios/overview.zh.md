# 第十五轮：Mellin 零点选择器与规范 root 联合分布

2026-12-29 17:14（北京时间）。**强哥德巴赫仍未证明。** 本轮两个结果性质完全不同：A15 是削弱比值猜想精度的条件归约，B15 是在限定平衡尺度内的无条件算术计数模块。按已独立核验的 Dirichlet GRH 研究；不再追逐实际近 1 零点。

## A15：移去 parity inverse 的近反对角奇性

[完整证明（英文）](A15-mellin-selector/WEAK_RATIOS_MELLIN_SELECTOR.md)、[有限检验](A15-mellin-selector/verify.mjs)。对照 Gou–Wang–Xu [原稿 §3、Appendix A](https://arxiv.org/html/2611.18825v1)。原文 Goldbach 需要 primitive 2/2 ratios 的正幂节约，而其他 Landau 问题在附录已有定性误差版本。

假定移动分母线 \(\Re s=\Re t=1/2+\eta\)，\(1/(2\log(2q))\le\eta\le1/\log(2q)\)，高度至 \(100\log\log(3q)\)；direct 与 reflected 两种 numerator configuration 在 \(|u|,|v|\le\eta/4\) 误差至多 \(\varphi^*(q)\epsilon(q)(1+|x|+|y|)^B\)，\(\epsilon(q)\log^2q\to0\)，使用原作者明确的算术 main terms。实际只需两条 \((u,v)=(w,\pm w)\) 圆周上的 L¹ 误差，以及解析性，由 \(4\partial_u\partial_v=\partial_w^2|_+-\partial_w^2|_-\)。

关键构造，对固定中央紧支撑 \(f,g\) 令
\[
V(u,v)=(1-u-v)f(u)g(v),\quad W=-(u\partial_u+v\partial_v+1)V.
\]
在 \(u+v=1\) 上 \(W=fg\ge0\)，而 Mellin 变换 \(\widetilde W(s,t)=(s+t-1)\widetilde V(s,t)\)，恰能抵消 parity inverse 中 \(\sin(\pi(a+b-1)/2)^{-1}\) 的近反对角损失。严格在 Cauchy 圆盘上有 base \(z=s+t-1\) 和 perturbed \(z'=z+u+v\) 的比值控制，未偷换变量。固定 rational weights 的 Gamma Mellin 衰减吸收大高度指数放大，Cauchy 混合导数仍有 \(\eta^{-2}\) 成本，但消去了额外 \(\log(1/\eta)\)。移动线 \(\eta=1/\log(2N)\)、\(q>\sqrt N\) 用条件估计，小导子与双对数高度外用 GRH 及固定 log-power kernel 界；\(\sum_{q|N}\varphi^*(q)=\varphi(N)\)，无额外导子数损失。精确 Euler/主极点抵消沿用原文。加权 C¹ rational approximation 通过无条件上界筛作比较，未暗中使用原强 ratios。得定性中央 Goldbach 渐近：
\[
N^{-1}\sum_{m+n=N}\Lambda(m)\Lambda(n) f(m/N)g(n/N)
=\mathfrak S(N)\int_0^1f(u)g(1-u)du+o(\mathfrak S(N)).
\]
如果积分正，则有真素数对 \(\gg N\mathfrak S(N)/\log^2N\)（充分大偶数）。**新的 near-line uniformity 不是原固定 η 假设的自动推论。** 仅误差精度/高度要求更宽松，不称逻辑上无条件更弱。核心实际 ratios 估计仍待证，定性率也没有有效数值阈值；不能宣布所有偶数已证。主审重跑 961 项有限恒等式/归一化核验通过，非条件估计证明或 Lean。

## B15：把宏观位移的剪切障碍变成标准定行列式计数

[完整 B15 证明](../15-normalized-root/B15/B15-normalized-root-distribution-zh.md)、[代码](../15-normalized-root/B15/verify-B15.mjs)。对照 Hughes [原稿 Lemmas 31,32,35](https://arxiv.org/pdf/2612.15815v1) 的固定 shift 根分布。令 \(|\nu|\asymp X, A,B=X^{1/2+o(1)}\)，\((uv,\nu)=(u,v)=1\)，以唯一 \(0\le C<u\) 满足 \(Cv\equiv-\nu\pmod u\) 建立
\[
M_\nu=\begin{pmatrix}u&C\\v&(\nu+Cv)/u\end{pmatrix},\quad \det M_\nu=\nu.
\]
旧坐标的整数剪切（保 determinant）把物理位置写成 \(u\tau,v\tau-\nu z_2/u\)，\(\tau=z_1-(C/u)z_2\)。物理盒内 \(|z|\ll1+AB/|\nu|\)，goodness 的归一相位与 band lines 也只依赖新矩阵。对固定平方自由 \(S\perp\nu,Q\mid\operatorname{rad}(\nu)\), \(SQ=X^{o(1)}\)，指定 mod S 的 detν 矩阵及 mod Q 三个(u,v,C)余类（u,v units），任意三个实区间的一致计数主项为
\[
\frac{AB |I_1||I_2||I_3|}{\zeta(2)|SL_2(\mathbb Z/S\mathbb Z)|}\,
\frac{\prod_{p|\nu}(p-1)/(p+1)}{Q\varphi(Q)^2},
\]
误差 \(AB X^{-1/200+o(1)}\)。主审确认 CRT 分裂 \(T_1=(u,S)\) 亦涵盖非单位 u mod S 的状态，Kloosterman 参数为 mod u 的单位；四次矩法界、任意短区间平滑上下界、大 e 除数直接计数与主密度逐素数化均检查。固定 primitive 路径的单位掩码，小乘积 Q 上条件比率精确为 \(\prod_{p|Q}(1-s_p/p)\)，其中 \(s_p\) 为禁止的不同有限斜率数，primitive 确保两坐标不同时为 0。**全部 ν 素因子的路径限制及 signed trace 未处理**。主审实跑得到 20576 shear、20576 paired units、3856 goodness、8074 CRT（946 非平凡 T1）、22969 scaled inverse、24 路径 mask、15 局部线分布实例全部通过。

## 下一轮

A16 研究正/反两条 numerator 方向不同半径是否能消去 \(\eta^{-2}\) 成本。反向保持 z' 不变；正向跨零点及 \(q^{-\Re z'}\) 放大必须严审。若一般解析函数模型仍有 log² 障碍，明确它不能证明实际 ratios 的误差下界。

B16 尝试按 unit slope \(\xi\pmod{|\nu|}\) 的 determinant-ν lattice 做全块算子压缩，扩大状态至格内 primitive 点，以 Schatten \(2R\) 全迹单调性绕开逐顶点单位掩码（不能用 rooted diagonal 单调性）。局部斜率窗宽增至 \(|\nu|/(d_0YM^2)\) 但在同格内 normalized determinant 整数，可能避免 moments-to-pairings 的 O(|ν|) 邻窗损失；扩 root 计数与真实权定义待完整审查。另独立 Bonferroni 路径方案以控制同一目标。仍须区别修补 minor-arc 模块与完整增长位移定理，尤其 major arc 和 Type I。

两线本轮无新增实际 Lean 编译。历史 197 条有限形式检查仍只指此前条目，不能称本轮解析证明已形式化。