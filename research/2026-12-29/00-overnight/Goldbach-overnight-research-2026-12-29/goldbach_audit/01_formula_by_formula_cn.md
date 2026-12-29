# 逐式审稿：Goldbach-zero-phase-cn.tex（原包第 143–396 行）

原始 ZIP SHA256：85dc07d21af4c67ecffd3ae59c109ae82eccd49dbfd9387d6a86215732ef8038。审了 TeX，不把原稿数值实验作为证明。以下“通过”表示在写明假设下，本次能补齐所查推理，并非发表审查认证；没有原 (3)–(16) 的形式化核验。

| 式 | 判定及重点 |
|---|---|
| (3) | ζ 的 RH 下通过。紧支撑窗只取同号坐标，故是有限和；其负半与正半互为复共轭需要实偶窗（或更一般 Hermitian 窗）。同号未截断原双和不绝对收敛，不能替代 (3)。 |
| (4) | 这是配合 (3) 的精确变量替换，雅可比 $du=Ndt/(N+t)$ 与核中的因子抵消。分布/交换见下。 |
| (5) | RH 下通过，隐常数须可依 $\kappa$、统一支集和有限组半范数。$\eta^{-1}$ 在零中心宽尾项确实出现，不应单窗统一删掉。 |
| (6) | RH 下通过。$W_0$ 周期化为 1 ⇒ $\check W_0(k)=\mathbf1_{k=0}$；与线性取样核的差 $O_j(N^{-1}(1+|t|)^{-j})$；乘 $R(m)\ll m\log^2(2m)$ 后只花 $O(\log^2(2N))$。第一等式还保留 $2\psi(N)-N$，第二才作 RH 素数定理近似。 |
| (7) | 第一条 $R$ 的均值无条件（固定 $q$ 的 PNT-AP），关于 $Z$ 的第二条还依赖 (6)。分母渐近 $X^2/(2q)$，不是 $X^2/(2\phi(q))$；比值得 $q/\phi(q)-1$。“偶数 limsup”先固定一个偶素数阶乘，再令 $X\to\infty$，不是不加说明地令模数随 $X$ 增长。 |
| (8) | 有关本原 Dirichlet 特征 GRH 条件下通过；$q=1,2$ 仅需 ζ-RH。下列 Plancherel 和单位间隔计数能说明对所有 $q,H$ 的一致性。 |
| (9) | 条件、固定非零既约角 $\theta=2\pi a/q$ 下通过。符号为 $+i\theta N$，误差含 $M=\min(1,\sqrt N\,\eta)$，隐常数可依固定 $\theta$；不许将该常数套用到 $q$ 随 $N$ 的整族。 |
| (10) | 精确反演结果。变量替换后同时有振幅 $e^x$ 与相位 $+\theta N(e^x-1-x)$，两者都不应在超窄窗全实轴上一律泰勒截断。 |
| (11) | 临界 $\sqrt N\eta\to c_0>0$ 时由支配收敛通过：$\check b$ 可积，$\chi(e^x)e^x$ 有界。$c\to0$ 时此方法不能取得相对误差；原文另外用了二次相位标准化。 |
| (12) | 通过。Gaussian 正则化积分的系数是 $c/(\sqrt2\,\pi)$，不是 $c/\sqrt{2\pi}$；仅针对半权对称窗 $[W_\pi+W_{-\pi}]/2$。若窄窗 $c\to0$，实部正好给 $c\check b(0)$，检验了系数和零阶相位。 |
| (13) | 通过。$b$ 须在原点邻域恒为 1；仅有 $b(0)=1$ 不足。非零阶项是无常数项多项式，$\int u^k\check b(u)du$ 正比 $b^{(k)}(0)=0$。对 $h=(N\eta^2)^{-1}$ 做有截断余项的 Taylor，并把 $J$ 取到足以补偿固定 $\sigma$，不能让常数号称对 $\sigma\downarrow0$ 一致。 |
| (14) | 对所取 $Q,\eta,\sigma$ 在 (8) 假设下通过。直接逐窗用 (5)，非用 (9)；同一模的代表相位相同而 $W_0$ 周期化质量为 1。平方、交叉与相位主项误差的量级见下。 |
| (15) | 仅得**Dirichlet GRH 条件下** $O_\epsilon(N^{5/6+\epsilon})$；不是裸指数 $5/6$，亦不是 $Z_m=o(N)$。窗 $W_m$ 随 $\sigma$ 选取，不能把不同 $\epsilon$ 下的结论混作同一任意窄窗。 |
| (16) | 同一组假设下通过。右边是 $S^2$ 的复 Fourier 系数而非 $|S|^2$。由真实偶掩膜和整周期换元才可从负频平方过渡到该写法。结论表明原小弧问题重现在零点端，不给其下界。 |

## 分布、端点与双重交换

对固定光滑试验函数 $f$，$x=0$ 附近 $\Re\rho=1/2$ 使两次用 $x\partial_x$ 分部积分边界为零。对 $f_N(x,y)=g(x+y-N)$ 分别积分，得
\[
 \left|\iint f_N x^{\rho-1}y^{\rho'-1}dxdy\right|
 \le C_N(1+|\gamma|)^{-2}(1+|\gamma'|)^{-2}.
\]
固定 $N$，$C_N<\infty$ 足以先交换；此处不把 $C_N$ 冒充后面的统一渐近常数。零点分布公式在 $x>1$ 给 $E=D-B=-dx/[x(x^2-1)]$，不把该密度硬延拓过 $x=1$。在 $[0,3]$ 保留秩至多二的紧支分布，余下尾部 $O(x^{-3})$。导数、格点和按 (181) 控制，故 $E$ 与 $B$ 交叉项每窗 $O(\log N)$；$E\otimes E$ 至多用 $g$ 四阶导数，全有界。

精确 Beta 积分先于删截断。$\check W(u)=\eta e^{-i\theta u}\check A(\eta u)$；对 $|u|\gg N$ 的截断尾做四次 Fourier 分部积分（$\theta$ 有界），得 $(N\eta)^{-J}(1+|s|/N)^{-4}$。同号按同向总高度 dyadic 计数，$(1+|s|/N)^{-4}$ 加权的绝对 Beta 质量 $\ll N^{3/2}\log^2 N$；异号由 $e^{-\pi\min(|\gamma|,|\gamma'|)}(1+|s|)^{-1/2}$ 及单位零点数给 $\ll\sqrt N\log N$。取 $J$ 依 $\kappa$ 足够大。特别地，试验函数支持碰到 $x=0$ 并不会在 RH 下造成附加边界项。

## Fourier 符号的反例式单元测试

稿件约定 $\hat g(\alpha)=\int g(t)e^{+i\alpha t}dt$，故
\[
 \sum_m R(m)g(m-N)=\frac1{2\pi}\int_{\mathbb R}\hat g(\alpha)S(-\alpha)^2e^{+iN\alpha}d\alpha
\]
（此处 $V=1$ 于有贡献的整数）。若在不反转 $\hat g$ 时把后两处符号同时改掉，计算的是 $g(N-m)$，与原和不相等。显式测试：以单原子序列 $s_1=1$ 替代 $\Lambda$，则 $R(2)=1$；取 $N=3$、光滑 $g$ 支于 $(-5/4,-3/4)$ 且 $g(-1)=1$。正确答案 1，误号给 0。标准原公式通过此测试。中心为 $\theta$ 时的主因子 $e^{+i\theta N}$ 因此由定义固定；$\theta=\pi$ 的纯实奇偶测试单独不能识别误号。

## (8) 的一致性与 (9) 的窄窗

在 $\log u$ 方向，$|\gamma|>10Y,\;Y=1+NH,\;u\le3,\; |t|\le NH$ 时相位导数 $|\gamma+tu|\gg|\gamma|$，小 $u$ 光滑截断 $\omega(Nu)$ 的各阶 Euler 导数一致有界。故 $I_\gamma(t)\ll_j|\gamma|^{-j}$；每个单位高度有 $O(\log(2q(2+|\gamma|)))$ 个零点（含重数），舍尾足够。低频 $O(Y\log(2qN))$ 个零点做整实轴 Plancherel，Gram 矩阵每项 $\ll \min(\log(2N),|\gamma-\gamma'|^{-1})$，约定对角取第一项。每行先计 $|\gamma-\gamma'|\le1$，再按单位距离求和，合计 $O(\log^2(2qN))$。由有限 Fourier 正交从本原、再一般特征回到既约类；每个非本原修正或非互素项逐点 $\ll\log^2(2qN)$，其积分总误差 $\ll qH\log^4(2qN)$ 可吸收到 (8)，因 $q\le N$。不要求每个零点单重。

(9) 对固定非零中心用振荡半尾使端点误差降至 $O(\log N)$；若 $\theta$ 依 $N$ 逼近零则常数不可照搬。$\hat g(\theta+\beta)$ 的加权支撑尺度 $d=\eta+(N\eta)^{-1}$ 和驻相大小 $M$ 同时使用。取 $H=N^{\kappa/4}d$；$NH\ge1$、$H\ll N^{-3\kappa/4}$，Cauchy 交叉加平方误差 $O(MN\sqrt H\log^3N)$ 小于所列 $O(MN^{1-\kappa/4})$。原有 $O(\sqrt N\log N)$ 也可吸收，因为 $\eta\ge N^{-1+\kappa}$。不可简单去掉 $M$ 后仍声称窄窗相对渐近。

## (14)–(16) 的幂次账与未解事项

同一 $q$，由 (8) 得平方误差 $O(qN\eta\log^3N)$，求和 $O(Q^2N\eta\log^3N)$。交叉项从 $H=1/N$ 分块，$\int_H^{2H}|T|^2\ll1/H$，得每模每块 $O(q|u_q|\sqrt N\log^{3/2}N)$；总量小于 (14) 的误差。原来逐窗的 $O(Q^2\sqrt N\log N)$ 和宽平顶纠正也可吸收；(13) 余项乘 $N\sum_{q\le Q}1/\phi(q)\ll N\log^2Q$，取依 $\sigma$ 的 $J$。奇异级数尾用 $|c_q(N)|\le(q,N)$ 与除数分拆，$d>Q$ 时内层和 $\ll1$，外因子 $d^{-1+\delta}\le Q^{-1+\delta}$；故合计 $\ll_\delta\tau(N)Q^{-1+\delta}$，包含每个 $\delta>0$ 的损失。$Q=N^{1/6},\,\eta=N^{-1/2+\sigma}$ 后三主误差依次为 $N^{5/6+\sigma},N^{5/6},N^{5/6+o(1)}$。此为原幂次账；没有独立的负尾控制。

**定量逻辑勘误（不是对 (15) 的反例）**：若 $Z_m\ge-N\mathfrak S+N^{5/6+\delta}$，取 $0<\epsilon<\delta$，则 $R(N)\ge(1-o(1))N^{5/6+\delta}$。去掉含高次素数幂的 $O(\sqrt N\log^2N)$，再除每个有序素数对最大权 $\log^2N$，仍给 $\gg N^{5/6+\delta}/\log^2 N$ 个有序表示。这远强于存在一对，并非“强哥德巴赫的最小等价引理”。按当前归约即使证成负尾，结论也仍条件于所调用的 GRH；另有充分大到所有偶数的阈值有效接合问题。

### 外部核对限度

- [Brüdern–Kaczorowski–Perelli, Explicit formulae for averages of Goldbach representations](https://arxiv.org/abs/1712.00737)：对象是 Cesàro–Riesz 平均，不等于本文单点等式或小弧下界。
- [Bennett–Martin–O'Bryant–Rechnitzer, Counting Zeros of Dirichlet L-Functions](https://arxiv.org/abs/2005.02989)：用于单位高度零点数的背景。未把数值证据当作 GRH。
- [NIST DLMF §5.11](https://dlmf.nist.gov/5.11)：核查正高度区的 Stirling 约定；反号和低高度应使用精确 Beta/有界估计，不沿用大参数近似。

