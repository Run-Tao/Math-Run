# 很窄的有理窗：只数真正进入窗的零点

**定理。** 沿用两篇配套稿件的 $Z(N;W_m)$ 与固定内部角条带；改令 $1\le Q\le C N^{1/4}$，$N^{-1+\kappa}\le\eta\le1$，$\kappa>0$ 固定。照常要求有理窗支集一致有界重叠（例如 $\eta\le c/Q^2$）；中心为 *不同的既约* $2\pi a'/q$, $q\le Q$。则无条件有
\[
 |Z(N;W_m)|\ll_{\varepsilon,\kappa,C} (1+Q)\sqrt N\,\log^2(2N)
       + N^{77/130+\varepsilon}.
\]
特别 $Q\asymp N^{1/4},\ \eta\asymp N^{-3/4}$ 时，每条固定内角带为 $O(N^{3/4}\log^2 N)$。这仍不是对所有角条带或 Goldbach 点态负尾的控制。

**证明。** 全窗部分沿用 unconditional-sector.md 第 7 节；以下仅讨论 $P_N$ 部分。前稿实 Fourier 加权估计 (3) 保持 $O(Q)$，因为只用到了有界重叠、面积 $O(Q^2\eta)$ 和尺度偏导数估计。带限截止取 $R=N^c$, $0<c<\min(\kappa,1/2)/2$。频移及虚位移乘 Fourier 变量均不超过 $O(R((N\eta)^{-1}+N^{-1/2}))=O(N^{-c})$。仍可将全频的非解析实窗用有限阶带限 Taylor jet 逼近，矩形外或一切有理窗支集外是任意阶 $O_B(N^{-B})$，全体零点的带高斯尾控制与前稿一样；带限积分主项是 $O(Q\sqrt N\log^2 N)$。矩形 $\mathcal R$ 内，误差 $O((N\eta)^{-1}+N^{-1/2})$ 仅在 $s$ 也落入有理窗支集时才需要支付。这里关键是 $P_N$ 项已单独拆开，没有把整个 $1-P_N$ 当作稀疏支持。

若 $\eta\ge N^{-1/2}$，这一误差 $\ll N^{-1/2}$，直接用前稿二阶密度。若 $\eta<N^{-1/2}$，固定 $\gamma_1$，条带内所有伙伴使 $s=(\gamma_1+\gamma_2)/N$ 落在长 $O(N^{-1/2})$ 的区间。相邻既约有理中心间距 $\ge 2\pi/Q^2\gg N^{-1/2}$；计入半窗宽 $O(\eta)$ 后仍只与 $O(1)$ 个窗相交。每一个窗对 $\gamma_2$ 只允许长 $O(N\eta)$ 的区间，故至多 $O((1+N\eta)\log N)=O(N\eta\log N)$ 个伙伴。固定 $\gamma_2$ 倒数 $\gamma_1$ 完全同样。于是前稿 (6) 在交集 $\mathcal R\cap\{s\in\mathrm{supp}\,P_N\}$ 上改为
\[
 N^{-1/2}\sum_{\rm intersection}|\omega|
 \ll \frac{N\eta}{\sqrt N}\log(2N)
       \sum_{\gamma\asymp N}N^{2\beta-1}
 \ll_\varepsilon \frac{N\eta}{\sqrt N}N^{71/65+\varepsilon}.
\]
在这个窄窗情形，乘以 $O((N\eta)^{-1}+N^{-1/2})=O((N\eta)^{-1})$，刚好是 $O(N^{77/130+\varepsilon})$。Stirling 的相对误差 $O(N^{-1})$ 也被吸收。整个结论由此得证。
