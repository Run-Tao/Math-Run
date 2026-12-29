# D4 附录：把真实半素数二次符号谱间隙量化为 $4\cdot10^{-6}$

[D4 主文](D4-residue-minorisation-and-sign-gap.zh.md)。绝对、渐近、无 GRH 的一个保守常数；不提供生效的显式 $N_0$。记 $H_N=S(N)N/(\log N)^2$。保留同一 $\mathcal C_N,\mathcal T_N$，同一允许导子。证明三步如下。

**1. 逐类下界。** Lu–Cai 原文定理 2 的 $0.001 C(N,q)/\phi(q)$ 对应 $0.0005 S(N)/A_N(q)$。由其引理 5 与实际加权和估计，主文中平方因子、端点、非单位的误差计为 $O(N^{1-1/10.93}+N^{1/3}+\log N)$；与逐类最小主量 $N^{1-1/37}/\log^2N$ 比趋于零，且相对于 $q,v$ 一致。所以对充分大 $N$，主文 (1) 可以取 $c=0.00048$。从好倍数下降不损失常数。未宣称 $0.00048$ 是原论文的显式有效版本，也不把“至多两素数”原定理倒推成粗糙计数。

**2. 上界 $|\mathcal C_N|\le 40H_N$。** 记 $\kappa=1/10.93$, $w=N^\kappa$, $D=N^{0.499}$。只筛 $\ell<w$，全体样本的 $p$ 和 $N-p$ 通过每个筛，因此可用完整区间 $1\le p\le N$ 作上界，用的是与 D1 相同的 Selberg 平方权。局部禁类数 $v_\ell=\nu_N(\ell)\le2$，$v_2=1$。于是
$$|\mathcal C_N|\le N/G(D)+O(D^2(1+\log D)^2),$$
误差 $O(N^{0.998}L^2)=o(H_N)$。设 $V(w)=\prod_{\ell<w}(1-v_\ell/\ell)$。将所有由 $\ell<w$ 组成的平方自由 $d$ 以 $\prod_{\ell\mid d}v_\ell/(\ell-v_\ell)$ 作权并归一化，可得精确恒等式 $G(D)=V(w)^{-1}\Pr(d\le D)$；素因子入选概率 $v_\ell/\ell$ 相互独立。这只是在计算有限 Euler 乘积，不是对现实素数作随机模型假设。

取 $t=3/2$，$x_\ell=\log\ell/\log w\in[0,1]$。由 $\log(1+y)\le y$ 及 Taylor 展开 $e^{tx}-1\le tx+(e^t-1-t)x^2$，
$$\log \mathbb E\, d^{\,t/\log w}
 \le \sum_{\ell<w}\frac{v_\ell}{\ell}(e^{t x_\ell}-1)
 \le 2t+(e^t-1-t)+o(1).$$
后一步用 $\sum_{\ell<w}(\log\ell)/\ell=\log w+O(1)$，分部求和给 $\sum_{\ell<w}(\log\ell)^2/\ell=\frac12\log^2w+O(\log w)$。因此
$$\Pr(d>D)\le \exp(2t+(e^t-1-t)-0.499t/\kappa)+o(1)<0.041+o(1).$$
由 Mertens，
$$V(w)\le(1+o(1))\,S(N)e^{-2\gamma_E}/(\kappa L)^2.$$
验证：先除以 $\prod_{\ell<w}(1-1/\ell)^2$，在 2 处得到 2，奇素数常规项为 $1-1/(\ell-1)^2$；$\ell\mid N$ 再乘 $(\ell-1)/(\ell-2)$。将后者扩至所有 $\ell\mid N$ 只增大乘积；常规无穷乘积的尾误差 $o(1)$ 不依赖 $N$。合并得
$$\limsup_{N\to\infty,\ 2\mid N}|\mathcal C_N|/H_N\le
 \frac{e^{-2\gamma_E}}{\kappa^2[1-\exp(2t+e^t-1-t-0.499t/\kappa)]}
 <39.27.$$
$40$ 留有足够余量。若只用均值 Markov，也能得到较松的 $60$，不影响原 D4。

**3. 得到可读的绝对数字。** 对 D4 中任一非空 Legendre 乘积 $\chi$（各标记 $\ell\ge5$），可容许类的均匀分布使两个符号占比各 $\ge1/3$。所以 $\mathcal C_N$ 各标记符号质量至少 $0.00016 H_N$。若 $G\le0.00008 H_N$，则即使把全部纯素数对集中删在一个符号上，$\mathcal T_N$ 的两边也各至少 $0.00008H_N$，于是
$$\left|\mathbb E_{m=rs\in\mathcal T_N}\chi(r)\chi(s)\right|
\le 1-\frac{2(0.00008)}{40}=1-0.000004.$$
若 $G=0$，同法给 $1-0.000008$。这一数字限制的是低导子乘积二次符号，**不**涉及 $\lambda(rs)$，也不是哥德巴赫真素数对的下界。