# 第十轮｜非零慢拍频逆定理与真实有号窄带

**强哥德巴赫仍未证明。** 本轮两条独立路线完成可复核的数学归约；没有新的 Lean 编译。两子代理原执行中断后以实际支持的 GPT-6.2 Astra ultra 重新运行。本报告不冒称已知组件首创或已达发表标准。

## A｜跨尺度完全抵消强迫非零慢拍频

[主证明](A10-fast-phase/ANNULAR_BEAT_AND_HAAR.md)；[卷积窗强化](A10-fast-phase/SMOOTH_WINDOW_SHARPENING.md)；[精确系数核验](A10-fast-phase/verify.mjs)。

正有限谱 \(C(t)=\sum_{j=1}^J w_j e^{-d_jt}\cos(g_jt)\)，\(d_j\ge d_0>0\)，假设 \( |C(1)|\ge1-\eta\) 与早区间 \(I=[s-h,s+h]\) 有 \(C(t)\le1+\epsilon\)，且真实保留质量的缺额有统一正间隙。若所有相位同时接近零就违背早区上界。非负积核 \(P_K=\prod_j[(1+\cos\theta_j)/2]^K\) 的系数 \(c_k\ge0,\sum c_k=1\)，其常项 \(c_0=(4^{-K}{2K\choose K})^J\)。用早区间对齐禁区上界 \(q^K\)，取 \(\Delta=c_0-q^K>0,\ D=\Delta/(1-c_0)\)，则存在短整数关系 \(0\ne k\in\mathbb Z^J,\|k\|_\infty\le K\) 的 **非零有界慢拍频**，不能用精确同频或趋零关系解释。

使用偶数个小均匀窗卷积，将粗矩形窗频率上界 \(1/(hD)\) 强化为
\[
 \cos(s\nu)\le-D,\qquad
 \frac{\arccos(-D)}s\le |\nu| \le \frac{e}{h}(2+\log(1/D)),\quad \nu=k\cdot g.
\]
取明确 \(K=O_q(J\log(2J))\) 与 \(q^K\le(2K+1)^{-J}/2\)，上界至多 \(e(2+\log2+J\log(2K+1))/h\)，由原本随 J 的指数尺度降到 \(O_q((1+J\log(2J))/h)\)。这限制频率窗口，不限制候选关系数量为多项式；至少一部分正系数质量来自上述严格负核区。若 \(g_j=\gamma_j\log X\)，对应的零点组合尺度是 \(1/\log X\)，须先严证实际有限正谱及有效尾。当前不能断言真实 Dirichlet 根不具有这些组合。

另证快相位闭包：固定 J 取子序列，有界整数形式构成饱和格 \(L\)，极限 \(\ell:L\to\mathbb R\)，缩微时间窗分布收敛到沿 \(\ell\) 平移的 Haar 子环面。真实连续跨尺度约束强迫整个陪集上的多项式包络，饱和点满足一阶梯度与二阶 Hessian 必要条件（不是对原高频导数取不合法的极限）。统一早区正间隙下 \(\ell\ne0\)，纯同频不能支撑完全分离。这是比“存在某个有界关系”更强的几何逆条件。

主审重新计算 243 项精确系数/常数；原代理两程序累计 3759 个有限精确验证，非真实零点验证。现有云端未找到 Lean/lake/elan，本轮没有新增编译，不反复安装工具链。

## B｜真正的平衡素导子子层只剩正常 Ω 窗口的奇偶

[主证明](B10/B10-parity-window-zh.md)；[脚本](B10/verify.mjs)；[实际回执](B10/verification.json)。

继续 B9 primorial 的锐斜坡真实子层。\(N=\prod_{p\le y}p,\ L=\log N,\ell=\log L,\ R=\sqrt N/L^B,\ J=N/R,\ \alpha=\sqrt N/L^D\)，r 为 \(R<r\le2R\) 的素数，\(m=rj\in[N/3,2N/3]\)，\(\xi_j=\log(j/J)\)，\(u_0=B+D,H_0=\int_0^{u_0}\rho,\rho_0=\rho(u_0)\)。
定量 PNT 产生有限粗素因子单形测度的任意固定 \((\log y)^{-a}\) 误差；用真实 BV 质量 \(C_N\sim(2\log2/3)N/L\) 而非全 N 个整数累加，
\[
T_{rN}(j/\alpha)=\ell H_0+\rho_0\xi_j+O(1/\ell),\quad E=-\ell H_0M_0-\rho_0M_1+O(N/(L\ell)).
\]
仅保留第一项误差为临界 \(N/L\)，二项核必要以达到本方法的次临界精度。

每个平方自由 j 剥去最大素因子 q，叠加 q、N−ra q 两线性式的统一上筛（已核 Tao–Teräväinen [Lemma 3.2](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12663)，每素数禁至多2类），实际筛长 logY≳L/k，primorial 奇异因子 O(ell)。由素因子倒数和 \(M=\ell-\log\ell+O(1)\) 与阶乘包络，标准 Poisson 指数尾只是确定性上界的计算器，不假设素数独立；得到任何 A>0 存在固定 \(c_A\)，窗口
\[
|\Omega(j)-(\ell-\log\ell)|\le c_A\sqrt{\ell\log\ell}
\]
外所有逐项绝对贡献为 \(O_A(N/(L\ell^A))\)。素数幂与异常大量素因子另行付掉。故该实际子层的困难并非 P1、P2 或任意固定 Pk，而来自正常素因子个数的奇偶差。范围只针对 B9 素原始导子 r|m 的真实子层和 primorial，不推广到全高导子层或一般 N。

将该窗口的真实非负二项层权记作 W_k，以 \(P_N(z)=\sum W_kz^k\) 表示，则
\[
E=-P_N(-1)+O(N/(L\ell)),\qquad
E=o(N/L)\iff P_N(-1)/P_N(1)=o(1/\ell).
\]
需要的新增信息为负频率（奇偶字符），不是普通矩。有限阶阶乘矩完全相同、奇偶相反的二项式权反例已独立核验48项；真实有限样本按两种求和顺序一致，未导出真实渐近符号。三阶差分的总变差 \(o(N/L)\) 仅是待证充分条件；不能从粗集中推出。Huang–Li 模数偏差假设即使成立于此 r 层也还留下无符号中心项的**有号均值**，不是自动零。本轮未证该层有号抵消，也没把该层等同整个 Goldbach。

## 仍缺的最小关键输入

A：控制真正 Dirichlet L 零点满足的非零短整数关系在负核区的质量（或另外更强的约束），以及实际谱尾/多字符/原小弧的连接。B：证明实际 W_k 的奇偶 Fourier 频率与其他层的有号总误差达到足够尺度。两条新归约均不会自动推出哥德巴赫。
