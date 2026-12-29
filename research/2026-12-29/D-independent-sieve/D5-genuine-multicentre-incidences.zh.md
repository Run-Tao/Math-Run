# D5：真正混合三素数与可比 Goldbach 中心的同时交叉计数

2026-12-29。用于审查“由 D2/D3 的许多素数向已知邻居借配对”的具体想法。结论是普通上筛估计，不是哥德巴赫进展证明。令 $0<\gamma<1/2$ 固定，$N$ 大偶数，$L=\log N$。令 $\mathcal E$ 为所有真实表示 $N=p+rs$，$p,r,s$ 是素数，$N^\gamma\le r<s$。不必假设 GRH、Chen 下界或 $G(N)=0$。

对任意可比偶中心 $M\in[N/2,2N]$，至少一个 $M-p,M-r,M-s$ 为真素数的边数满足
$$\#\mathcal E_{\rm hit}(M)\ll_\gamma N(\log L)^{C}/L^3$$
对某绝对 $C$（如取 10），常数不依赖 $N,M$。因此对任意 $K\le L^{1-\epsilon}$ 个这类中心，在删去所有命中边后，总损失 $o_\epsilon(S(N)N/L^2)$；对任意含主尺度总量的真实边子集同样成立。是“对指定中心有真素数配对”的**实际素数**条件，不构造假权，不假定历史目标自己是未解还是已解。

**因子项。** 令 $x$ 为要测试的因子（先取 $r$，再取 $s$）；在两种方向 $N^\gamma\le x\le N^{1-\gamma}$，$n=N-xy$ 素，另一因子 $y$ 素。丢弃小 $p<N^{\gamma/2}$ 至多 $O(N^{\gamma/2})$ 条边（每 $p$ 的有序分解 $r<s$ 唯一）。固定 $x$，$y$ 在长 $\le N/x$ 的区间，两线性式 $y,N-xy$；用全区间 $[1,N/x]$ 上筛，$K=N/x\ge N^\gamma$。取 $w=K^{\gamma/400}$，$\ell<w$ 不含素 $x$，$y,p>w$。除 $\ell\mid 2N$ 外两根相异，上筛给 $\ll_\gamma S(N)N/(xL^2)$（$x\mid N$ 时 $N-xy$ 被 $x$ 整除，仅可能 $p=x$；全体这种例外至多 $\omega(N)$）。只加 $x,M-x$ 同为素数者，按 $[R,2R)$ 分壳：$R\gg N^\gamma,\ x\le N^{1-\gamma}$，故 $M-x\gg N$。对 $x,M-x$ 再施同样二维上筛，每壳计数 $\ll_\gamma S(M)R/L^2$（上筛补全整壳无妨），故 $\sum1/x\ll_\gamma S(M)/L$；壳数 $O(L)$。两项分别 $\ll_\gamma S(N)S(M)N/L^3$。

**首端项。** $M=N$ 则 $M-p=rs$ 不可能是素数。设 $D=M-N\ne0$。丢 $p<N^{\gamma/2}$ 或 $0<M-p<N^{\gamma/2}$ 至多 $O(N^{\gamma/2}+1)$ 个 $p$，仍每个至多一边。固定 $N^\gamma\le r\le\sqrt N$，筛 $s,N-rs,D+rs$ 三个素数；长 $K=N/r\ge\sqrt N$，取 $w=K^{\gamma/400}$，所以 $r>w$，所有被计数的三个素数都大于 $w$。对于 $\ell<w$ 且 $\ell\nmid 6NMD$，三个根 $0,N/r,-D/r$ 模 $\ell$ 两两不同；三点重合分别只会发生在 $\ell\mid N,D,M$。若任何素数禁掉全部剩余类，则所有幸存数都过不了此筛，计数为零。其余局部情况下，同 D1 Selberg 平方权（$v_\ell\le3$，误差 $(\sum_{d\le K^{1/10}}3^{\omega(d)})^2\ll K^{1/5}\log^4K$，由 $3^{\omega(d)}\le\tau_3(d)$；期望 $\log d\le3\log w+O(1)$）。Mertens 得每 $r$ 的上界
$$\ll_\gamma \frac{N}{r L^3}\prod_{\ell\mid 6N M |D|,\ \ell\ge5}(1-3/\ell)^{-1}.$$
此为上界，完整去掉坏素数筛条件只加大主项。在 $T=6NM|D|\ll N^3$ 上，该乘积 $\ll(\log\log(3T))^{C}$：$\ell\le\log T$ 用 Mertens，$\ell>\log T$ 用素因子个数 $\le\log T/\log2$ 及 $\sum_{\ell\mid T,\ \ell>\log T}1/\ell\ll1$；2、3、5 可独立作绝对常数。即使 $r\mid D$，$r>w$ 不改此上筛，若 $D+rs=r$ 为素数也已包含。最后 Mertens 给 $\sum_{N^\gamma\le r\le\sqrt N}1/r\ll_\gamma1$。合并即得结论。

**对 D2/D3 的具体含义。** 在 $T\gg H_N=S(N)N/L^2$ 的分支，删后仍 $\gg H_N$，D1 的逐格上界仍然成立；重新运用容量计数和 D2/D3 抽取（不是在原先选出的一个矩形中硬删边）。若希望可对所有原来主尺度的一个子样本使用。此结果仅能排除“直接用少量目标的现成互补素数”来强迫纯素数对，不能证明约 $\log N$ 个中心就足够；也不证明 B29 的坏贡献 $Q+V$ 变小。