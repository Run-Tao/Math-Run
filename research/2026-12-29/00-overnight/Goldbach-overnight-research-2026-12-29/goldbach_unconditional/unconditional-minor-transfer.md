# 真实零点小弧与经典小弧：无需 RH 的算子控制

**结论限度。** 本文只比较两个小弧统计量，其权重沿用原稿的实高度窗口、Gamma 核保留各个真实 $\beta$。不估计普通小弧系数的负尾，也不从普通大弧无条件提取 $N\mathfrak S(N)$。不声称原式 (15) 脱离 GRH。这是新证明草稿，尚待第三方同行审查。

## 1. 命题

$W_0$ 为原稿的固定实偶光滑 cardinal 窗；$\sum_{k\in\mathbb Z}W_0(v+2\pi k)=1$。有理掩膜 $P_N=\sum_{\theta=2\pi a/q}b((\nu-\theta)/\eta)$、$W_m=W_0(1-P_N)$ 如原稿：$q\le Q$，包括 $0/1$；不同中心间距 $\gg Q^{-2}\gtrsim\eta$，重叠一致有界，取参数使 $P_N=1$ 在原点的 $\eta$ 倍固定邻域；$\eta\ge N^{-1/2},\,\eta\le1$。这里 $\gtrsim$ 只表示大于一个固定正倍数。令 $S_N(\alpha)=\sum_{n\ge1}\Lambda(n)V(n/N)e^{in\alpha}$，其中 $V$ 固定、$V=1$ 于 $[0,2]$、支于 $[0,3]$。令
\[
 Z_m^{\rm true}(N)=\sum_{\gamma_1\gamma_2>0}
 N^{\rho_1+\rho_2-1}\frac{\Gamma(\rho_1)\Gamma(\rho_2)}{\Gamma(\rho_1+\rho_2)}
 W_m((\gamma_1+\gamma_2)/N).
\]
此为真实零点**有限同号**和，不把 $\beta$ 用 $1/2$ 替掉。

**定理。** 无 RH/Dirichlet GRH 假设，任意固定 $\varepsilon>0$ 下，
\[
 Z_m^{\rm true}(N)=\frac1{2\pi}\int_{-\pi}^\pi(1-P_N(\alpha))
       S_N(\alpha)^2 e^{-iN\alpha}\,d\alpha
 +O_\varepsilon\big((1+Q^2)\eta^{-1}\log(2N)
       +\eta^{-2}\log^2(2N)+N^{77/130+\varepsilon}\big). \tag{U16}
\]
特别取 $Q=\lfloor N^{1/6}\rfloor,\eta=N^{-5/12}$ 得 $O(N^{5/6}\log^2(2N))$。这是**边界宽度** $\sigma_0=1/12$，并非原稿声称的所有严格 $0<\sigma_0<1/12$ 都自动有这个 $5/6$ 误差；对原稿固定 $\eta=N^{-1/2+\sigma_0}$，(U16) 直接给 $O_{\sigma_0}(N^{1-2\sigma_0}\log^2(2N))=o(N)$。无条件等价比较不提供所需下界。

## 2. 在真实实部下展开分布公式

记 $\widehat w(v)=\int w(u)e^{ivu}du=W_m(v)$。$w=\check W_m$ 是一个固定窗和 $O(1+Q^2)$ 个有界中心的窗之差；每窗形如
$w_\theta(u)=\eta e^{-i\theta u}\check A_\theta(\eta u)$，$A_\theta$ 的所有紧支撑光滑半范数一致有界。全窗部分可用 $\eta=1,\theta=0$ 单独处理。以 $\chi_0\in C_c^\infty([1/2,3/2])$, $\chi_0=1$ 于 $[3/4,5/4]$，置
\[
 g(t)=\chi_0(1+t/N)\frac{N}{N+t} w(N\log(1+t/N)).
\]
令 $D(f)=\sum_\rho\int_0^\infty x^{\rho-1}f(x)\,dx$，$f_N(x,y)=g(x+y-N)$ 在第一象限光滑紧支。普通积分两次分部使单系数等于 $(\rho(\rho+1))^{-1}\int_0^\infty x^{\rho+1}f''(x)\,dx$；因此分别在 $x,y$ 应用可用 $\sum_\rho (1+|\gamma|)^{-2}<\infty$ 绝对交换，无需 $\beta=1/2$。Beta 积分、再换 $u=N\log(1+t/N)$ 即得
\[
 (D\otimes D)(f_N)=\sum_{\rho_1,\rho_2}K_N(\rho_1,\rho_2)
 \int\chi_0(e^{u/N})w(u)e^{d u/N}e^{iS u/N}\,du,\quad
 S=\gamma_1+\gamma_2,\ d=\beta_1+\beta_2-1,\ |d|<1. \tag{F}
\]
$e^{du/N}$ 是无 RH 下绝不能默删的实部修正。

给定 $J,B$，单个积分等于
\[
 \sum_{k=0}^{J-1}\frac{d^k}{k!(iN)^k}W_m^{(k)}(S/N)
 +O_{B,J}\!\left((1+Q^2)(N\eta)^{-J}(1+|S|/N)^{-B}\right). \tag{T}
\]
证明：在每窗上将 $\chi_0(e^{u/N})e^{du/N}$ 作 $J-1$ 阶实 Taylor；在 $|u|<cN$ 幂展开如常，在 $|u|\ge cN$ 用截断因子或多项式界。若 $F$ 是与 Taylor 多项式之差，则 $0\le l\le J$ 时
$|F^{(l)}(u)|\ll_{J,l}N^{-l}(|u|/N)^{J-l}$；$l>J$ 则 $\ll N^{-l}$。后者依靠原指数受 $\chi_0$ 截断。每窗的 $w_\theta$ 及任意固定阶导数为 $O_K(\eta(1+\eta |u|)^{-K})$，因 $\theta$ 有界、$\eta\le1$。Leibniz 与 $u$ 的 $B$ 次分部积分给 (T)（正指数 Fourier 约定下是 $1/i^k$）。

裸双和不可绝对使用，但 (T) 的残差带有可求和权重。具体地，
\[
 |K_N|\ll N e^{-\pi(|\gamma_1|+|\gamma_2|-|S|)/2}
 (1+|\gamma_1|)^{1/2}(1+|\gamma_2|)^{1/2}(1+|S|)^{1/2}.
\]
同号时 $m\le |S|<m+1$ 的有序对 $\ll(1+m)\log^2(2+m)$；异号时先对较小高度 $\ell\le \min |\gamma_j|<\ell+1$ 以其 $e^{-\pi\ell}$ 求和。故例如 $B=10$ 时
$\sum|K_N|(1+|S|/N)^{-10}\ll N^6$。现在 $\eta\ge N^{-1/2}$、$Q\ll\sqrt N$，取 $J=30$，总残差 $O(N^{-5})$。每个 Taylor 主项实频紧支；异号尾仍由上式的指数小高度权保证收敛。

## 3. 在全部角度同时控制 $k\ge1$ 的真实部修正

对 $S>0$ 的同正号对，在 $S$ 轴作固定光滑 dyadic 分解 $S\asymp T$，非空 $T\ll N$。$T$ 小于固定常数时因 $W_m$ 及其各阶导数在 $|S|<cN\eta$ 全为零可略去。上一稿 full-angle-low-radial.md 的 (R2) 与 curved-farey-mask.md 给出了适用于 $\eta^k W_m^{(k)}(S/N)$ 的全角算子范数：逐项 Leibniz 后为统一光滑全窗或稀疏孔之和，每孔固定轮廓 $b^{(j)}$；在 $s=S/T$ 上其宽 $N\eta/T\gg T^{-1/2}$。有限个额外因子 $\eta^{k-j}$ 无害。真实 Gamma 核中的 $D_T(s,\beta_1+\beta_2)d^k$ 仍有相同的有界实部 Fourier 分解，因 $k<J$ 固定且 $d=\beta_1+\beta_2-1$。保持外因子 $T^{-1/2}$ 后，(R2) 的 $\sqrt T$ 准确相消。其余两列单权 $a_\rho$ 在 $\gamma\le C T$ 有
$|a_\rho|\ll N^{\max(\beta-1/2,0)}$。由 Ingham 与 Guth–Maynard (1.4) 的层积分（见 unconditional-sector.md §7），
\[
 \sum_{0<\gamma\le C T}|a_\rho|^2
 \ll \sum_{0<\gamma\le C'N}N^{2\max(\beta-1/2,0)}
 \ll_\varepsilon N^{71/65+\varepsilon}.
\]
于是每个 $T$ 的 $\ell^2$ 乘积代价为 $O_\varepsilon(N^{71/65+\varepsilon})$，单位高度离散采样的 $\log T$、以及 dyadic 块数 $\log N$ 均可吸收入 $\varepsilon$。两个负高度使用共轭估计。乘回 $(N\eta)^{-k}$，$k\ge1$ 的同号各项一共
\[
 \ll_\varepsilon (N\eta)^{-1}N^{71/65+\varepsilon}
 \ll_\varepsilon N^{77/130+\varepsilon}.
\]
注意这个指数来自 $71/65-1/2$，不是在没有负尾估计时先宣称真正小弧本身这么小。

对异号对，$\eta^k W_m^{(k)}(\nu)$ 对 $\nu$ 一致有界，且对一切 $k$ 均支于 $c\eta\le|\nu|\le C$，因 $0/1$ 中心孔是真的恒零。opposite-sign-minor.md 的绝对界以 $\kappa=1/2$ 给 $O_\varepsilon(N^{71/130+\varepsilon})$；乘上 $(N\eta)^{-k}$ 更小。该论证**包含 $k=0$ 的异号对**。故从 (F) 得无条件谱比较
\[
 (D\otimes D)(f_N)=Z_m^{\rm true}(N)+O_\varepsilon(N^{77/130+\varepsilon}). \tag{S}
\]

## 4. 算术侧与通常的小弧系数

写 $B=dx-\sum_{m\ge1}\Lambda(m)\delta_m$、$E=D-B$。无条件显式公式给 $E|_{x>1}=-dx/[x(x^2-1)]$；在原点和 1 旁以紧支至多二阶分布处理，其余为 $L^1$ 尾。逐窗的 $|g_\theta^{(j)}(t)|\ll_{j,k}\eta(1+\eta|t|)^{-k}$，因而 $E\otimes B,B\otimes E$ 与 $E\otimes E$ 每窗 $\ll\log(2N)$，可按 $O(1+Q^2)$ 个窗求和。展开 $B\otimes B$：双原子项 $\sum_m R(m)g(m-N)$。其余连续项和混合项每窗等于 $-(2\psi(N)-N)W_\theta(0)+O(\eta^{-1}\log(2N))$：由 $g_\theta(t)dt=\chi_0(e^{u/N})w_\theta(u)du$，$\int g_\theta=W_\theta(0)+O_J((N\eta)^{-J})$，而 $|\int tg_\theta|\ll\eta^{-1}$；$\int_{m-N}^\infty g_\theta(t)dt$ 换为 $\mathbf1_{m\le N}W_\theta(0)$ 的格点总加权误差只来自动宽 $\eta^{-1}$ 的快衰尾，每格 $\Lambda(m)\le\log(2N)$（大 $m$ 则为 0）。总窗 $W_m(0)=0$，所以不需要 PNT 误差，也不需 RH 估计 $\psi$。得到
\[
 (D\otimes D)(f_N)=\sum_m R(m)g(m-N)+O((1+Q^2)\eta^{-1}\log(2N)).
\]

最后采用独立审稿 02_window_transfer_and_3quarters.md 的 *纯实变* A1/A2：对每个中心 $W_\theta(\nu)=A_\theta((\nu-\theta)/\eta)$，
\[
 |\widehat g_\theta(\theta+\alpha)-A_\theta(\alpha/\eta)|
 \ll_j (N\eta^2)^{-1}(1+|\alpha|/\eta)^{-j},\qquad \eta\ge N^{-1/2}.
\]
其证明仅将 $v=N\log(1+t/N)$ 在 $\eta^{-1}$ 的物理尺度与 $t$ 比较、对光滑 Schwartz 核逐阶求导，不涉及 ζ 零点。按周期加总时每个固定余类只有有界多个 $W_0$ 支集代表，中心间距 $\gg\eta$，所以快衰尾和 $\ll1$；$W_0$ 自身的固定窗版本误差 $\ll N^{-1}$。由 $\sum_k W_m(\alpha+2\pi k)=1-P_N(\alpha)$，$\widehat g$ 的周期化距 $1-P_N$ 为一致 $O((N\eta^2)^{-1})$。逆 Fourier 的符号可用原掩膜的偶性消去；更明确地 $\sum_k g(k)e^{ik\alpha}$ 等于 $\sum_n\widehat g(\alpha+2\pi n)$，于是 $\sum_mR(m)g(m-N)$ 用 $S_N(-\alpha)^2e^{iN\alpha}$ 配对，再代 $\alpha\mapsto-\alpha$。因 $g$ 支于 $m\le3N/2$，物理侧用 $V(n/N)$ 对这些系数不改变值。用 Parseval $\int |S_N|^2\ll N\log^2(2N)$ 控制周期符号误差，代价 $\ll\eta^{-2}\log^2(2N)$。与 (S) 合并即 (U16)。

**文献依赖。** 无条件 Ingham 密度与 Guth–Maynard 零密度：https://annals.math.princeton.edu/2026/203-2/p06 ；其余分别是分布显式公式、扇形 Gamma Stirling、标准 van der Corput 二阶导数估计与 Parseval。弧形改变到 $\eta=N^{-3/4}$ 或窗口换成反向构造 $W_*$ 时，本命题不自动适用。
