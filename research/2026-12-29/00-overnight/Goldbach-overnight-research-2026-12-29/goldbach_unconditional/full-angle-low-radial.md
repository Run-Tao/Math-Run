# 不逐角求和：总高度低径块的全角振荡算子界

**主命题。** 令 $N$ 为大数，$T=N^\theta$, $13/30\le\theta\le13/15$，$\varphi=\varphi_{T,N}\in C_c^\infty([a,b])$，$0<a<b<\infty$，各固定阶导数一致有界。令
\[
 Z_T=\sum_{\gamma_1,\gamma_2>0} K_N(\rho_1,\rho_2)\varphi((\gamma_1+\gamma_2)/T).
\]
对真实全部 $\beta$（不需 RH）且**角向不作任何限制**，有
\[
 |Z_T|\ll_\epsilon N^{17/30+\epsilon}\sqrt T. \tag{R1}
\]
特别当 $T\asymp\sqrt N$ 时为 $O_\epsilon(N^{49/60+\epsilon})$，其中 $49/60<5/6$。在 $T\le N^{8/15-\delta}$ 的该段范围内求和 $O(\log N)$ 个 dyadic 块仍为 $o(N^{5/6})$。在 RH 下，可以直接使用同一个算子消去给 $|Z_T|\ll T\log^2(2T)$，无需零密度（此单独结论只用于与 RH 归约对照）。

## 1. 零点纵坐标上的卷积振荡算子

若 $x_j,y_k$ 均在 $[0,bT]$，允许实数非规则间距、允许重复，每个单位区间至多各有 $L$ 个点，且 $\psi\in C_c^\infty([a,b])$ 具一致的光滑界，置
\[
 h(v)=e^{iT\phi(v/T)}\psi(v/T),\qquad \phi(s)=s-s\log s .
\]
则对任意复数列 $u_j,v_k$ 有
\[
 \left|\sum_{j,k}u_jv_k h(x_j+y_k)\right|
 \ll_{\psi,a,b}\sqrt T\,L\,\|u\|_2\|v\|_2. \tag{R2}
\]
证明：$\widehat h(\xi)=T\int e^{iT(\phi(s)-\xi s)}\psi(s)ds$。$\phi''(s)=-1/s$ 在 $[a,b]$ 离 0 有固定下界，van der Corput 二阶导数估计给 $|\widehat h(\xi)|\ll\sqrt T$，对所有实 $\xi$ 一致。对 $|\xi|>2+2\sup|\phi'|$，另行分部积分至少三次，得 $O(T^{-2}(1+|\xi|)^{-3})$。因此 $|\widehat h(\xi)|\ll\sqrt T/(1+\xi^2)$。Fourier 反演后用 Cauchy–Schwarz，并注意
\[
 \int_\mathbb R\frac{|\sum_j u_j e^{ix_j\xi}|^2}{1+\xi^2}\,d\xi
 =\pi\sum_{j,k}u_j\bar u_k e^{-|x_j-x_k|}
 \ll L\sum_j |u_j|^2 .
\]
最后一步按距一个点的单位壳相加，每行和 $\ll L$，由 Schur 界或 $2|u_j u_k|\le|u_j|^2+|u_k|^2$ 即得。第二点列同理，证毕。实际零点计数 $L\ll\log(2T)$，包括重根，无须最小零点间距或两点相关假设。

## 2. 真实 Beta 核精确分解，实部依赖不偷放进数列

对 $\gamma>0$ 令 $d=\beta-1/2$，置
\[
 a_\rho=e^{\pi\gamma/2}\Gamma(\rho)(N/T)^d e^{i\gamma\log(N/T)}.
\]
按实 $\sigma=\beta_1+\beta_2\in[0,2]$，$s=(\gamma_1+\gamma_2)/T$，定义
\[
 D_T(s,\sigma)=\sqrt T\,T^{\sigma-1}
 \frac{e^{iTs\log T-\pi Ts/2-iT\phi(s)}}{\Gamma(\sigma+iTs)} .
\]
则恒等地有
\[
 K_N=T^{-1/2}a_{\rho_1}a_{\rho_2}\,e^{iT\phi(s)} D_T(s,\beta_1+\beta_2).
\]
在 $s\in[a,b],\ \sigma\in[0,2]$ 的固定复邻域，$D_T$ 全纯且一致有界，稍缩邻域后一切固定阶导数也一致有界。因为一项扇形 Stirling 在此邻域直接给 $D_T=(2\pi)^{-1/2}s^{1/2-\sigma}e^{-i\pi(\sigma-1/2)/2}(1+O(T^{-1}))$；这里仅以 Stirling 确认精确符号有界，不累加逐项近似误差。分母倒数全纯。对 $\sigma$ 乘在 $[0,2]$ 上为 1 的光滑紧支撑函数后做 Fourier 反演，把
\[
 D_T(s,\beta_1+\beta_2)=\tfrac1{2\pi}\int_{\mathbb R}c_T(s,\tau)
 e^{i\tau\beta_1}e^{i\tau\beta_2} d\tau.
\]
对固定 $j,A$，$\sup_{a\le s\le b}|\partial_s^j c_T(s,\tau)|\ll_{j,A}(1+|\tau|)^{-A}$。于是对每一 $\tau$，(R2) 的光滑核为 $\psi(s)=\varphi(s)c_T(s,\tau)$，两个单权的额外因子模为 1。$\tau$ 积分代价常数。绝不能先将一个任意依赖 $\beta_1,\beta_2$ 的双变量振幅当作可分离矩阵。

由 Stirling 及正纵坐标有固定正下界，$|a_\rho|\ll ((1+\gamma)N/T)^{d}$。在本题非空和中 $0<\gamma\le bT$；对 $\beta\le1/2$，$|a_\rho|\ll1$，对 $\beta\ge1/2$ 有 $|a_\rho|\ll N^{\beta-1/2}$。这兼顾失衡端点。

## 3. 稀疏取平凡界、稠密取振荡界

先分出 $\beta\le1/2$ 一组，其“标签”为 $\sigma=1/2$，个数 $\ll T\log T$。把 $[1/2,1]$ 按固定小步长 $\delta_0$ 分层，$\sigma$ 为桶下端，令 $n(\sigma)$ 为该桶内 $0<\gamma\le bT$ 的零点数。设 $k=30/13$。Guth–Maynard, Annals (2026), Theorem 1.2 后的 (1.4)，给
\[
 n(\sigma)\ll_{\epsilon'}T^{k(1-\sigma)+\epsilon'}
\]
并对 $\sigma=1/2$ 的独立低实部组也成立（用粗计数即可）。只调用有限个固定的 $\sigma$，不需假定密度估计对参数的一致性。每层单权上界 $O(N^{\sigma-1/2+\delta_0})$。对一对桶，用平凡绝对界和 (R2) 的较小值：
\[
 |Z_{\sigma_1,\sigma_2}|
 \ll N^{\sigma_1+\sigma_2-1+2\delta_0}
 \min\!\left(T^{-1/2}n_1n_2,\ \log(2T)\sqrt{n_1n_2}\right).
\]
令 $d=2-\sigma_1-\sigma_2\in[0,1]$，代入零密度，两种界都随 $n_1 n_2$ 单调，故幂指数至多
\[
 1-d+\min(\theta k d-\theta/2,\ \theta k d/2)+O(\delta_0+\epsilon').
\]
$d\le1/k$ 取第一支，斜率 $\theta k-1\ge0$；$d\ge1/k$ 取第二支，斜率 $\theta k/2-1\le0$。两支最大值在 $d=1/k=13/30$，为 $17/30+\theta/2$。取 $\delta_0,\epsilon'$ 足够小，有限桶对相加即得 (R1)。无需声称这些上界在真实零点上都会达到。

RH 对照：此时所有 $a_\rho$ 有界，$n\ll T\log T$。直接用 (R2)（此时 $\beta_1+\beta_2=1$ 是常数）及外因子 $T^{-1/2}$ 得 $O(T\log^2 T)$。这并非无条件的加强，在 RH 对象上是无需角向绝对合并即可取得的全角界。

## 4. 何时可把原小弧窗写进 $\varphi$

原参数 $Q=\lfloor N^{1/6}\rfloor,\eta=N^{-1/2+\sigma_0}$。最邻近零频的非零 Farey 中心 $|\nu|\ge2\pi/Q$，所以在 $S\ll N^{8/15}$ 只有 $0/1$ 中心，绝不会遇到其它主弧。 $W_0(S/N)$ 有一致缩放导数；$1-b(S/(N\eta))$ 或常数 0、或常数 1；若其导数在固定 $a\le S/T\le b$ 有支撑，则 $T/(N\eta)=O(1)$。所以乘以这个小弧窗后的 $\varphi$ 满足所需的**所有统一光滑半范数**。孔以下 $S\le N\eta/2$ 真实为零。取 $0<\sigma_0<1/30$ 并取 $0<\delta<1/30-\sigma_0$，则有非空的区间 $N\eta\ll S\ll N^{8/15-\delta}$ 可以整体（非逐角）剥离。可用平滑低通做结；未给锐利 $S$ 截止作统一估计。在 RH 下相同论证与 (R2) 给 $S\lesssim N^{5/6-\delta}$ 全角低径对原小弧贡献 $o(N^{5/6})$，仍离 $S\asymp N$ 的难区有距离。

主依据：Guth–Maynard, https://annals.math.princeton.edu/2026/203-2/p06 ，原文全文定理及 (1.4) 见 https://arxiv.org/html/2405.20552 。此稿是待交叉审查的谱和局部结果，无强哥德巴赫猜想点态下界或独立发表优先权主张。

## 5. 可复核运算的强化区间，不以数值拟合替代证明

将前面的统一密度 $k(1-\sigma)$ 替换成三条现成的精确形状的较小者
\[
 D_*(\sigma)=\min\!\left(\frac{3(1-\sigma)}{2-\sigma},\,\frac{3(1-\sigma)}{3\sigma-1},\,\frac{15(1-\sigma)}{3+5\sigma}\right).
\]
这三条均是无条件定理，分别见 Guth–Maynard 文中 (1.2)、(1.3)、Theorem 1.2。对每个实部小箱，两对数的比较仍为第 3 节的同一式。以下只需有理数有限枚举，可以独立检查每一个放大的方向：

- 取 $q=1024$，对 $\sigma\in[j/q,(j+1)/q]$，$j=512,\ldots,1023$，实部权重取区间右端，密度取左端（三个有理函数均单调下降）。首箱也可含独立的 $\beta\le1/2$ 一组，其个数仍 $\ll T^{D_*(1/2)+\epsilon'}$。
- 令 $K=65536$，$D_j=\lceil K D_*(j/q)\rceil$，有理化**向上**取整。设 $d=(D_j+D_l)/K$，则一对箱的总指数不超过 $(j+l+2)/q-1+\theta\min(d-\tfrac12,d/2)+\epsilon'$。
- 后式对 $\theta$ 是仿射函数，因此对 $1/2\le\theta\le4/7$ 只需查两端。配套 check-radial-envelope.py 对全部 $512^2$ 个有序箱对用精确整数运算，输出在 radial-envelope-output.txt。两个端点的统一上界分别为 $13071/16384$、$23845/28672$。后者与 $5/6$ 的严格间距为 $145/86016$。固定足够小的 $\epsilon'$ 仍有正间隔。

于是无条件地，对 $\sqrt N\le T\le N^{4/7}$ 的全部上述平滑径向块，$\ |Z_T|\ll_\varepsilon N^{23845/28672+\varepsilon}$。这是对所有连续参数的有理上证书，非一组对零点的数值取样；较简洁的闭式 (R1) 则无需该计算。若 $0<\sigma_0<1/14$，原小弧窗现在有一块非空的全角低径区域可一直剥至 $N^{4/7}$。别把这个不带 RH 的指数与在 RH 下的 $T\log^2T$ 互相替代。RadialEnvelope.lean 检验 (R1) 的两个线性优化支；此处有限上证书由 Python 精确运算检查，并非整条解析定理已在 Lean 形式化。
