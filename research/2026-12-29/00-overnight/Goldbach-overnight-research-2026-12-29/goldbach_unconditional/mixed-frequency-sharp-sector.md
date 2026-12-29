# 改进：先分离单零点和，恢复无条件平方根幂

沿用 unconditional-sector.md §1 的全部定义，特别是 $\rho=\beta+i\gamma$ 允许偏离临界线，真实窗按 $\gamma$ 而不是按复高度截断。只在固定内部角、固定径向紧支集上讨论。下面是对该稿的独立加强，不用 Guth–Maynard 或二阶零密度矩。

**定理。** 设 $L=\log(2N)$，则无条件地有
\[
 |Z(N;W_0)|\ll \sqrt N\,L^{10};\qquad
 |Z(N;W_m)|\ll Q\sqrt N\,L^{10}.
\]
结合前稿的另一种证明，第二式还可以取 $O(Q\sqrt N\,L^2)$（$Q=\lfloor N^{1/6}\rfloor$）。$\sqrt N\,L^{10}$ 比前稿 $N^{77/130+\varepsilon}$ 严格更强；这里不声称将无条件对数降到了 $L^2$。

### 1. 所需的只是一个一阶实部权重矩

对于非平凡零点按重数计，令 $z=(\rho-1/2)/i=\gamma+i d,\ d=1/2-\beta$。有
\[
 \mathcal B_N:=\sum_\rho e^{-\gamma^2/N^2}N^{\beta-1/2}\ll NL^5. \tag{A'}
\]
证：先对 $0<\gamma\le T$，以 $T$ 为底，在 $\beta\le1/2$ 的部分用 $O(T\log(2T))$；其余作积分分层。令 $D(\sigma)=3(1-\sigma)/(2-\sigma)$。Ingham 给出 $N(\sigma,T)\ll T^{D(\sigma)}\log^5(2T)$。在 $[1/2,1]$，$\sigma-1/2+D(\sigma)\le1-(\sigma-1/2)/3$，因为在左端等于 1，其导数 $1-3/(2-\sigma)^2\le-1/3$。故额外积分中的 $\log T\int_{1/2}^1 T^{-(\sigma-1/2)/3}d\sigma$ 有界，正半轴至 $T$ 的加权和 $\ll T\log^5(2T)$。对 $|\gamma|\le N$ 取 $T=N$；当 $|\gamma|\in[2^{j}N,2^{j+1}N]$，对 $\beta\ge1/2$ 将底数放大到 $T=2^{j+1}N$，其余用未加权计数，再乘 $e^{-4^j}$ 求和即得。负高度由对称性同界。

### 2. 混合单和：主频用复高度，微小频移用实高度

对 $\ell=\log(Nr_0)$ 或 $\log(N(1-r_0))$，实 $t$，定义
\[
 M_a(\ell,t)=\sum_\rho d^a\,e^{-(z/N)^2}e^{i\ell z}e^{it\gamma},\quad a=0,1.
\]
这两个函数对全部实 $t$ 有绝对值粗界 $\ll NL^5$，因为 $|e^{i\ell z}|\ll N^{\beta-1/2}$ 而 $|d|\le1/2$。频移 $t$ 仅乘实高度，所以此处没有 $e^{|t|/2}$ 的损失。

当 $|t|\le1$ 时，把 $M_0(\ell,t)$ 与无条件 Guinand–Weil 高斯单和 $A_N(\ell+t)=\sum_\rho e^{-(z/N)^2}e^{i(\ell+t)z}$ 比较。逐项的唯一差异是 $e^{it\gamma}-e^{itz}=e^{it\gamma}(1-e^{-td})$，其模 $\ll |t|$。由 (A') 与前稿公式 (1)，
\[
 |M_0(\ell,t)|\ll\sqrt N\,L+|t|N L^5
 \ll\sqrt N\,L^5(1+\sqrt N\,|t|). \tag{B'}
\]
这是关键：对两个变量分别控制微移误差，不对原双和中的差逐对取模。$M_1$ 不需要任何抵消，保留粗界就够。

### 3. 只对全纯 Gamma 振幅作一次 Taylor 展开

用前稿 §3 的记号，$U=f(s)h(u)W(s)$ 是按实高度的窗，$G_N$ 包括精确复余相位的指数、平方根、Gaussian 补偿。它在矩形一个固定复邻域的到二阶导数（以及实轴上一切固定阶）有与 $N,r_0$ 无关的界。写
\[
 v=(d_1+d_2)/N,\qquad y=((1-r_0)d_1-r_0d_2)/\sqrt N .
\]
在实矩形上，由真实 Gamma 核的 Stirling 展开 (2)，以及
\[
 G_N(s+iv,u+iy)
 =G_N(s,u)+iv\partial_sG_N(s,u)+iy\partial_uG_N(s,u)+O(N^{-1}),
\]
原始的和恰等于下述三个实变量核所得和，外加 $\ll\sqrt N L^{10}$ 的误差。误差的绝对上界直接取
\[
 N^{-1/2}N^{-1}
 \sum_{\rho_1,\rho_2}|e^{-(z_1/N)^2-(z_2/N)^2}e^{i\ell_1z_1+i\ell_2z_2}|
 \ll N^{-3/2}\mathcal B_N^2\ll \sqrt N L^{10}.
\]
上式中的误差只在支持内产生，故放大到全平面只增界；$U$ 一致有界。没有对任何实的紧支撑窗作解析延拓。三个实变量紧支撑核为 $H_0=G_N U,\ H_s=(\partial_sG_N)U,\ H_u=(\partial_uG_N)U$，分别乘 $1,iv,iy$。矩形外这些核恒零，且矩形内 $\gamma_j\asymp N$，两高度均正。因此可在未作 Fourier 变换以前就把原来的正高度求和等价地扩为全部零点。

### 4. 分离并计算量级

对每个这样的 $H$，按前稿的实变 Plancherel 估计 (3)，对于任意固定 $k$ 有
\[
 \int (1+\eta|\xi|+|\zeta|)^k|\widehat H(\xi,\zeta)|d\xi d\zeta\ll_k M_W,\quad M_W=1\ \text{或}\ 1+Q .
\]
在 $H_0$ 的项上做实变量 Fourier 反演，得到 $N^{-1/2}(2\pi)^{-2}\int\widehat H_0 M_0(\ell_1,t_1)M_0(\ell_2,t_2)$，其中 $t_1=\xi/N+(1-r_0)\zeta/\sqrt N,\ t_2=\xi/N-r_0\zeta/\sqrt N$。注意两者均为实数。对 $H_s,H_u$ 的项相同，只是每个线性项中恰一个 $M_0$ 替换为 $M_1$，另乘不超过 $1/\sqrt N$ 的显式系数。每一个积分与零点和的交换均由 (A') 和 Fourier 的 $L^1$ 可积性保证。

若 $\max(\eta|\xi|,|\zeta|)\le N^{1/8}$，则 $|t_j|<1$ 且 $\sqrt N|t_j|\le \eta|\xi|+|\zeta|$（$\eta\ge N^{-1/2}$）。由 (B')，两个 $M_0$ 的乘积经带权 Fourier $L^1$ 积分为 $O(M_W N L^{10})$。线性项只剩一个 $M_0$ 抵消，另一个用 $|M_1|\ll NL^5$；但它显式多一个 $1/\sqrt N$，故积分贡献相同。记入外面的 $N^{-1/2}$，全部为 $O(M_W\sqrt N L^{10})$。当该最大值 $>N^{1/8}$，两个单和均用全局粗界 $NL^5$，配合任意高矩带来的 $N^{-k/8}$ 把尾部降至任意所需负幂。加上前述 Stirling 和 Taylor 的总误差，得证。

**边界。** 本证明的平方根是单条带的尺度，不等于所有角条带相加后的单边下界。不提供实际零点或其相关性的统计假设，亦没有调用 RH。前稿更复杂的带限全纯延拓和二阶密度仍有用处：它在 $Q=N^{1/6}$ 的扣窗情形保留较小的对数因子。两个证明不应混同。

**依据。** Ingham (1940)，见 https://arxiv.org/abs/2507.15184 ；无条件 Guinand–Weil 显式公式，见 Carneiro–Milinovich 的 Lemma 2.2（前稿列出链接）；Stirling 展开，DLMF §5.11。这个证明尚未经独立同行评议，未声称发表优先权。
