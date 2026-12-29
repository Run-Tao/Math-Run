# 不用 RH 的奇偶主项：固定 Q=2 的精确研究目标

沿用 unconditional-minor-transfer.md 中真实实部、有限同号、实高度取样的 $Z_m^{\rm true}$。这里**改变要扣掉的分母集合**：固定 $Q=2$，只取模 $2\pi$ 的两个主弧 $0,\pi$，宽 $\eta=N^{-5/12}$。记此新统计量为 $Z_2^{\rm true}$。不以包含所有局部因子的奇异级数为主项，不把下面结论冒充原稿 $Q=\lfloor N^{1/6}\rfloor$ 的 (15)。

**无条件推论。** 对每个固定 $A>0$，
\[
 \boxed{\quad R(N)=(1+(-1)^N)(N-1)+Z_2^{\rm true}(N)
                 +O_A(N(\log(2N))^{-A}).\quad} \tag{P}
\]
这对每个充分大的整数成立，不是沿 $N$ 平均。使用的经典 Selberg 均方是对辅助素数短区间变量的均方，不能误解为对目标 $N$ 的均值。特别，若能证明存在固定 $\delta>0$ 使对所有充分大偶数
\[
 Z_2^{\rm true}(N)\ \ge -(2-\delta)N ,
\]
则不需要 RH/GRH 即可推出这些偶数的强哥德巴赫表示。有限剩余范围仍需另验。**这条负尾不等式本身没有证明**，而且固定 $Q=2$ 使所有奇素数局部算术结构仍留在有号余项中。这里没有证明相对原 GRH 目标变得更容易；只是把能无条件剥离的正主项与仍缺的估计分开。误差可省去任意固定对数幂，但不声称固定幂次节省。

### 1. 经典短区间输入及其适用范围

取 $S_N(\alpha)=\sum_{1\le n\le2N}\Lambda(n)e^{in\alpha}$，$D_N(\alpha)=\sum_{1\le n\le2N}e^{in\alpha}$。在 (U16) 可用此锐 cutoff 替代光滑 $V$：其证明仅需在 $m\le3N/2$ 上保留所有卷积系数，并用 $\sum_{n\le2N}\Lambda(n)^2\ll N\log^2 N$，未对 $V$ 求导。我们先证明
\[
 \int_{-\eta}^{\eta}|S_N(\alpha)-D_N(\alpha)|^2\,d\alpha
       \ll_A N(\log(2N))^{-A}. \tag{P1}
\]
出处：[Languasco–Settimi，Lemmas 3.10、3.11](https://www.impan.pl/shop/en/publication/transaction/download/product/83272#page=12)，引用 Brüdern–Cook–Perelli 与 Saffari–Vaughan 的经典无条件结果。该文两引理合用：在一个固定相对长度块 $[X/2,X]$，令以 $e^{2\pi i\alpha n}$ 加权的素数对数和减全整数和为 $E_X$，对 $1/X\le Y\le1/2$，$h=1/(2Y)$ 满足 $X^{1/6+\epsilon}\le h\le X$ 时，
\[
 \int_{-Y}^{Y}|E_X(\alpha)|^2d\alpha
 \ll_\epsilon Y^{-1}\log^2 X+Y^2X
            +X\exp\!\left(-c_\epsilon(\log X/\log\log X)^{1/3}\right).
\]
区间端点若重合可删去一项，误差无关紧要。换成弧度变量只改常数，取 $Y=\eta/(2\pi)$。将 $N^{0.99}\lesssim n\le2N$ 分成 $O(\log N)$ 个 dyadic 块，每块 $X\gg N^{0.99}$ 且 $X\ll N$，$h=\pi N^{5/12}$ 对所有块都在允许范围内（例如取上式 $\epsilon=1/12$）。用 Cauchy 在这些块求和，对数因子可吸入指数衰减。最下剩余 $n\ll N^{0.99}$ 用全周期 Parseval $\ll N^{0.99}\log^2 N$；从素数对数和换成 $\Lambda$ 再用全周期 Parseval，高次素数幂的平方系数总量 $\ll\sqrt N\log^3 N$。故得 (P1)。对每个指定的 $A$ 可在上一步取更大的对数幂，常数依赖 $A$。

### 2. 两个主弧分别计算

原点弧的周期权 $b(\alpha/\eta)$ 在 $|\alpha|\le\eta/2$ 等于 1、支于 $|\alpha|\le\eta$。由 $|S_N^2-D_N^2|\le|S_N-D_N|^2+2|D_N||S_N-D_N|$、$\int|D_N|^2\ll N$ 和 (P1)，把 $S_N^2$ 换成 $D_N^2$ 的有号系数误差 $\ll_A N(\log N)^{-A}$。又 $|D_N(\alpha)|\ll\min(N,|\alpha|^{-1})$ 在 $[-\pi,\pi]$ 成立，故将这个弧的 $D_N^2$ 延拓至全周期代价 $O(\eta^{-1})$。全周期第 $N$ Fourier 系数恰是 $\sum_{u+v=N,\ 1\le u,v\le2N}1=N-1$。

对 $\pi$ 弧，周期整体平移 $\alpha\mapsto\alpha+\pi$。因为唯一有非零 $\Lambda(n)$ 的偶数是 $n=2^j$，
\[
 S_N(\pi+\alpha)=-S_N(\alpha)+2\sum_{2^j\le2N}(\log2)e^{i2^j\alpha}
                 =-S_N(\alpha)+O(\log(2N)).
\]
平方后误差在弧上的积分 $\ll\sqrt{N\eta}\log^2 N+\eta\log^2 N$，由 Cauchy 与全周期 Parseval 即得；系数中的 $e^{-iN(\pi+\alpha)}$ 额外给 $(-1)^N$。所以两个弧的经典总贡献是 $(1+(-1)^N)(N-1)+O_A(N(\log N)^{-A})$。

全周期系数为 $R(N)$。普通小弧与 $Z_2^{\rm true}$ 的差由 (U16) 在 $Q=2$ 时为 $O(N^{5/6}\log^2 N)$，可吸收到任意固定的 $O_A(N\log^{-A}N)$。这就证明了 (P)。对偶数，若所列未知边界成立，则 (P) 给 $R(N)\gg_\delta N$，远大于包括一个高次素数幂的有序表示总权 $O(\sqrt N\log^2 N)$；因此出现真正的素数对。

### 3. 还可以精确到怎样的“尚缺引理”

若保留 (P1) 引用中实际的指数衰减，存在 $c>0$，使 (P) 的误差事实上为
\[
 O\!\left(N\exp\{-c(\log N/\log\log N)^{1/3}\}\right).
\]
理由：各 $X\gg N^{0.99}$ 时上述 Selberg 因子具有一致同阶的指数衰减，几何块总量及附加对数幂只须略减 $c$；交叉项 Cauchy 的平方根也只须再减小 $c$；$O(N^{5/6}\log^2 N)$ 等固定幂次节省比这里更小。因此一个更弱但仍单一的**未知充分引理**是，例如，对所有充分大偶数
\[
 Z_2^{\rm true}(N)\ \ge\ -2(N-1)+N\exp\{-(\log N)^{1/4}\}.
\]
因为 $(\log N/\log\log N)^{1/3}/(\log N)^{1/4}\to\infty$，这个裕量支配上式误差及高次素数幂污染。它比固定正比例裕量或任何固定 $N/\log^A N$ 都小，但仍**大于**每个固定 $N^{1-\delta}$；不能说从数值大小上胜过原 GRH 下的 $N^{5/6+\delta}$ 目标。这个引理没有被证明，也不是声称它逻辑上必要。
