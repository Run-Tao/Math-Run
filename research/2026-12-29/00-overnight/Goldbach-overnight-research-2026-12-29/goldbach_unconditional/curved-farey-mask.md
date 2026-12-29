# 全角曲率与宽有理孔兼容，离散算子不付窗口数代价

沿用 full-angle-low-radial.md 中的 R2，$\phi(s)=s-s\log s$。加强之处：其振幅 $\psi_0(s)$ 还可以乘上
\[
 1-\sum_m b_0((s-c_m)/h)
\]
而保留同一个 $O(\sqrt T L)$ 算子界，无 $Q$ 或孔数损失。这里 $\psi_0$ 固定支于 $[a,b]\subset(0,\infty)$、光滑范数一致有界，$b_0$ 是固定光滑紧支撑函数，中心间隔 $\gtrsim h$，并且 $h\gtrsim T^{-1/2}$。对有理掩膜经 $S=Ts$ 缩放，$h=N\eta/T$。原参数 $N\eta\ge\sqrt N$、$T\ll N$，故条件在**所有径向块**成立；缩放后中心间距 $\gg h$，因为原中心间距 $\gg Q^{-2}\gg\eta$。本稿不覆盖 $\eta=N^{-3/4},T\asymp N$。

**证明。** 只需对
\[
 \widehat h_T(\xi)=T\int e^{iT(\phi(s)-\xi s)}\psi_0(s)
         \sum_m b_0((s-c_m)/h)\,ds
\]
证 $|\widehat h_T(\xi)|\ll\sqrt T/(1+\xi^2)$，再用 R2 的两个 Schur 估计。$h\ge1$ 时固定支集上只有 $O(1)$ 个孔，且导数一致，原 R2 直接适用。以下 $h\le1$。若 $|\xi|\le C_1$，在整个正半轴唯一驻点是 $s_0=e^{-\xi}$。$s$ 与 $s_0$ 都在固定正紧区间内，故 $|\phi'(s)-\xi|\asymp|s-s_0|$。离 $s_0$ 至多 $C_2h$ 的中心只有 $O(1)$ 个，其中 $C_2$ 取足够大以覆盖 bump 支撑半径；每个局部乘子的总变差 $O(1)$，故二阶 van der Corput 给 $\ll\sqrt T$。其他按中心距 $s_0$ 约 $jh$ 的单位壳求和，每壳 $O(1)$ 个窗，$j\gg1$。每窗代换 $s=c_m+h v$：新相位的一阶导数大小 $\gg Th^2 j$，二阶及更高的固定阶导数 $O_k(Th^2)$。光滑振幅导数一致有界。反复非驻相分部积分，每一窗有界
\[
 \ll_k T h\,(Th^2 j)^{-k}.
\]
$Th^2\gtrsim1$，取 $k=2$ 相加 $\ll Th(Th^2)^{-2}\ll\sqrt T$。若 $|\xi|>C_1$ 且 $C_1$ 足够大，新相位的一阶导数 $\gg Th(1+|\xi|)$，其余固定阶 $\ll_k Th^2$；至多 $O(1/h)$ 个窗，合计 $\ll_k T (Th)^{-k}(1+|\xi|)^{-k}$。取 $k=3$ 且 $Th\gtrsim\sqrt T$，所需带权 Fourier 上界得证。相同证明允许在 $\psi_0$ 中包含 Gamma 频率分离产生的 $c_T(s,\tau)$，常数只依赖有限导数，保持 $\tau$ 的可积衰减。

**后果。** RH 下对 dyadic $S\asymp T$ 的原小弧谱和，上下两号若对称则合计仍为 $O(T\log^2(2T))$，对所有 $T$ 作 smooth dyadic 聚合为 $O(N\log^2(2N))$。这是不用 Dirichlet GRH 或四则算术主弧估计的全角谱上界，不是所需负尾。无 RH 时，前稿 (R1) 也可无损加入这个多孔径向掩膜（以及有向下闭式界的其全部径向范围）；无 RH 分层密度界不提供 $O(N\log^2 N)$ 的全域结论。
