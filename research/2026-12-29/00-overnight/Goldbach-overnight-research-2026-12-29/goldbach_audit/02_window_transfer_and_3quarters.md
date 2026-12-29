# 非线性零点窗与经典小弧的比较（独立审稿补充）

研究对象：原 ZIP 的 Goldbach-zero-phase-cn.tex 式 (3)–(16)。本稿的两种窗互不相同。以下均非无条件哥德巴赫证明，不包含任何关于其发表优先权的判断。

## 定理 A：原形窗口的 RH-only 对照式

取原稿的实偶取样窗 $W_0$、平滑偶函数 $0\le b\le1$（$b=1$ 于零的固定邻域、支于 $[-1,1]$）、截断 $\chi$、平滑 $\Lambda$ 指数和 $S$。定义周期主弧掩膜 $P=\sum_{\theta=2\pi a/q,\,(a,q)=1,q\le Q} b((\alpha-\theta)/\eta)$，取 $W_m=W_0(1-P)$。设 $N$ 为充分大的整数、$1\le Q\le\sqrt N$、$N^{-1/2}\le\eta\le1$、$Q^2\eta\le c<\pi$。在 ζ 的 RH 下（不用任何非主 Dirichlet 特征 GRH），
\[
Z_{W_m}(N)=\frac1{2\pi}\int_{-\pi}^{\pi}(1-P(\alpha))S(\alpha)^2 e^{-iN\alpha}\,d\alpha
 +O_{b,W_0,\chi,V,c}\!\left((Q^2\sqrt N+\eta^{-2})\log^2(2N)\right).
\]
例如 $Q=\lfloor N^{1/6}\rfloor,\eta=N^{-5/12}$ 时是 $O(N^{5/6}\log^2 N)$。此处宽度相当于 $\sigma=1/12$；原稿任意固定 $0<\sigma<1/12$ 时本证明仅给第二项 $N^{1-2\sigma}\log^2 N$，不能冒称原 (16) 全范围降假设。此结论本身没有从主弧提取奇异级数，不能替换 (15)。

### A1. 一个中心的加权符号误差

置 $A_\theta(z)=W_0(\theta+\eta z)b(z)$、$W_\theta(\nu)=A_\theta((\nu-\theta)/\eta)$。只需 $|\theta|$ 有固定上界的中心，$A_\theta$ 具有一致有界的紧支撑光滑半范数。用稿件 (4) 的 $g_\theta$，令 $G_\theta(\beta)=\widehat g_\theta(\theta+\beta)$。则对每个固定 $j$，
\[
 |G_\theta(\beta)-A_\theta(\beta/\eta)|
 \le C_j (N\eta^2)^{-1}(1+|\beta|/\eta)^{-j}.
\]
证明：令 $z=\eta t,\ e=(N\eta)^{-1}\le\eta$；$v_k(z)=k^{-1}\log(1+kz)$ 且 $v_0(z)=z$。对 $0\le k\le e$ 定义
\[
 H_k(z)={\chi(1+kz)\over 1+kz}\check A_\theta(v_k(z))
             \exp\{ i\theta(z-v_k(z))/\eta\},
\]
在截断外延零。直接代换给出 $G_\theta(\beta)=\int H_e(z)e^{i(\beta/\eta)z}dz$，而 $H_0=\check A_\theta$。在 $\chi$ 或其导数的支集上 $1+kz\in[1/2,3/2]$ 且 $|v_k|\asymp |z|$。由
\[
 v_k=z\int_0^1(1+r k z)^{-1}dr,\qquad
 \partial_k v_k=-z^2\int_0^1r(1+r k z)^{-2}dr
\]
可知 $v_k$ 各阶 $z$ 导数（从一阶起）一致有界，$\partial_k v_k$ 的固定阶导数为 $O_j((1+|z|)^2)$。此外 $\partial_z(z-v_k)/\eta=kz/[\eta(1+kz)]$，高阶导数在 $k\le\eta\le1$ 时同样至多多项式增长。由乘积法则、$\check A_\theta$ 的一致 Schwartz 衰减，
\[
 \sup_z(1+|z|)^m|\partial_z^j\partial_k H_k(z)|\le C_{j,m}/\eta .
\]
在 $k=0$ 由上述积分式连续取值。积分 $0\le k\le e$，即得 $H_e-H_0$ 的任意 Schwartz 半范数 $O(e/\eta)$；最后对 Fourier 积分分部积分（不只是无权上界）即证。

### A2. 周期别名和相位

令 $\mathcal C$ 是所有被 $W_0$ 支撑截到的有理角实轴代表。不同约分角相隔至少 $2\pi/Q^2$；模 $2\pi$ 后每个中心至多有 $O_{W_0}(1)$ 个代表。对任意实 $\alpha$、$j>1$，
\[
 \sum_{\theta\in\mathcal C}\sum_{k\in\mathbb Z}
 (1+|\alpha+2\pi k-\theta|/\eta)^{-j}\ll_{j,c,W_0}1,
\]
因为每个宽度 $\eta$ 的区间至多含常数个点（计有界重数），其余距离壳的贡献为可和的 $\sum_{h\ge1}h^{-j}$。这一步必须保留 A1 的加权衰减。于是所有 $g$ 的 Fourier 变换之和周期化后等于 $P(\alpha)+O((N\eta^2)^{-1})$，这里用 $\sum_k W_0(\alpha+2\pi k)=1$。误差乘 $S(-\alpha)^2e^{iN\alpha}$ 积分，代价至多 $(N\eta^2)^{-1}\sum_n\Lambda(n)^2|V(n/N)|^2\ll\eta^{-2}\log^2 N$，绝非逐中心乘 $Q^2$。各中心应用原 (5) 的合计误差 $\ll Q^2\sqrt N\log N$；其零频质量和为 1，故减去 $2\psi-N$ 一次。再用原 (6) 的第一式和整数 Fourier 取样；最后由 $P$ 偶对积分以 $\alpha\mapsto-\alpha$ 换号，得定理 A。

---

## 定理 B：反方向构造窗口，一种 $3/4+\epsilon$ 的条件归约

**假设与代价先说清。** 取原稿 (8) 的局部均方估计（Dirichlet GRH 下可用）以及 ζ 的 RH。新定义的零点窗口不是 $W_0(1-P)$，失去逐点非负性和原有窄弧的谱解释；若保留原窗口，本节不声称改进其 $5/6$。新窗口维持共轭对称，故零点统计量仍实。本文只证明恒等式的近似与误差，不证明负尾下界。已有条件圆法估计很可能包含相关指数；不能据此宣称首创或达到独立发表标准。

取 $Q=\lfloor N^{1/4}\rfloor,\eta=N^{-3/4}$，沿用上面周期掩膜 $P$。角之间相距至少 $2\pi/Q^2\gg\eta$。令 $F=W_0P$, $g=\check F$, $h(t)=\chi(1+t/N)g(t)$，定义
\[
 L_N(\nu)=\int_{\mathbb R}h(t)(1+t/N)^{iN\nu}\,dt.
\]
取固定实偶 $\vartheta\in C_c^\infty$，在 $|\nu|\le C$ 等于 1，在 $|\nu|\ge 2C$ 等于 0；$C$ 是充分大常数，例如 $C=100(1+\sup_{\alpha\in\operatorname{supp}W_0}|\alpha|)$。取新窗 $W_* = W_0-\vartheta L_N$ 并由原 (3) 定义 **有限** 零点和 $Z_*=Z_{W_*}(N)$。则
\[
 R(N)=N\mathfrak S(N)+Z_*+O_\epsilon(N^{3/4+\epsilon}).
\]
且 $Z_*$ 与上述 $P$ 的经典小弧系数相差 $O(N^{3/4}\log^{O(1)}N)$。假设 $\chi,V$ 均取实函数。

### B1. 反变换与同、异号零点

由于各弧不交，对每个固定 $j$，
\[
 \|\alpha^j F\|_2^2+\eta^2\|(\alpha^j F)'\|_2^2\ll_j Q^2\eta.
\]
Plancherel 后以 $(1+\eta^2t^2)^{-1}$ 加权 Cauchy，得 $\|g^{(j)}\|_1\ll_j Q$。在 $u=N\log(1+t/N)$ 下，$L_N$ 是 $H(u)=h(t)(1+t/N)$ 的正号 Fourier 变换。截断区 $1+t/N\asymp1$，$\|H^{(j)}\|_1\ll_j Q$，故 $|L_N(\nu)|\ll_j Q(1+|\nu|)^{-j}$。

令 $f(x,y)=h(x+y-N)$，两变量各用两次 Euler 导数分部积分后可双重交换，Beta 公式恰给
\[
 (D\otimes D)(f)=\sum_{\rho,\rho'} B(\rho,\rho')N^{i(\gamma+\gamma')}L_N((\gamma+\gamma')/N).
\]
原 (2) 中异号 Gamma 因子在较小高度指数衰减。以单位区间计数并 dyadic 求和，上式异号总量绝对值 $\ll Q\sqrt N\log(2N)$。同号的截断 $\vartheta$ 不伤主精度：逐窗写 $g_\theta(t)=\eta e^{-i\theta t}\check A_\theta(\eta t)$。当 $|\nu|>C$，相位 $\phi(t)=N\nu\log(1+t/N)-\theta t$ 在截断支撑上满足 $|\phi'|\gg|\nu|$、$|(\partial_t)^k(1/\phi')|\ll_k|\nu|^{-1}N^{-k}$。振幅的第 $j$ 阶导数 $L^1$ 范数 $\ll_j\eta^j$。故逐窗 $L_{N,\theta}(\nu)\ll_j(\eta/|\nu|)^j$；至多 $O(Q^2)$ 个窗；对同号对用 $\sum|B|(1+|s|/N)^{-j}\ll_j N^{3/2}\log^2 N$（$j>2$）得截断花费 $O_A(N^{-A})$，任取足够大的 $j=j(A)$。由此把非紧支变换安全地截为有限零点和。

### B2. 极点与端点

用原稿的 $D=B+E$ 分解。$\chi g_\theta$ 各固定阶导数满足 $\ll_j\eta(1+\eta|t|)^{-j}$。因此每窗含 $E$ 的交叉或两 $E$ 项共 $\ll\log(2N)$，全体 $O(Q^2\log N)$。 $\int h=F(0)+O_A(N^{-A})=1+O_A(N^{-A})$，因为截断在 $|t|\gg N$ 才改变 $g$，而 $N\eta=N^{1/4}$。

以每窗的全质量减半线尾估计展开 $B\otimes B$：
* $\theta=0$ 的窗，总质量为 1。对 $t\ge0$ 用右尾、$t<0$ 用左尾，与阶跃的差为 $O_j((1+\eta |t|)^{-j})$。因此 $\int (N+t)h$ 的零窗误差 $O(\eta^{-1})$，混合项与 $\psi(N)$ 的差 $O(\eta^{-1}\log N)$。
* $\theta\ne0$ 时 $|\theta|\gg1/Q\gg\eta$，单窗级的 $\int h_\theta=O_A(N^{-A})$。在相应半轴端点对 $e^{-i\theta t}$ 一次分部积分，得到 $O_j(\eta |\theta|^{-1}(1+\eta |t|)^{-j})$；适用于右尾或左尾，另一边由总质量补回。于是极点一阶矩和混合项误差每窗 $O(|\theta|^{-1}\log N)$。$|\theta|$ 有界、按 $a/q$ 求和得 $\sum_{\theta\ne0}|\theta|^{-1}\ll Q^2\log(2Q)$。总质量的可忽略误差只在 $O(N)$ 范围计入，端点外左/右尾严格为零。

因此
\[
 Z_{\vartheta L_N}=\sum_m h(m-N)R(m)-(2\psi(N)-N)
   +O((Q\sqrt N+\eta^{-1}+Q^2)\log^2 N).
\]
将 $\chi$ 去掉只花任意负幂，利用每窗 $g_\theta$ 的快速衰减、$N\eta=N^{1/4}$、$R(m)\ll m\log^2(2m)$。插入与 $S$ 对应的 $V$ 时也只损失任意负幂：当 $|m-N|\le N/2$ 时各因子均 $\le3N/2$、$V=1$；再外用同一尾估计。$F$ 周期化后正是 $P$；直接 Fourier 反演与偶性说明上面的加权和等于 $I_M=\int P S^2e^{-iN\alpha}d\alpha/(2\pi)$ 至任意负幂。用 (6) 的第一式相减，得 $Z_*=R-I_M+O(N^{3/4}\log^2 N)$。

### B3. 经典弧的条件误差与指数

在中心 $2\pi a/q$ 写 $S=u_qT+E_{a,q}$。由 (8) 与支撑，$E^2$ 项全体 $\ll Q^2(1+N\eta)\log^3 N$。交叉项先取 $|\beta|\le N^{-1}$，再在 $1/N$ 与 $\eta$ 之间 dyadic；每层每模至多 $O(|u_q|q\sqrt N\log^{3/2}N)$，因 $\sum_a\int_H^{2H}|T|^2\ll q/H$ 而 $\sum_a\int_{-2H}^{2H}|E|^2\ll qNH\log^3 N$。中心层同量级。全部 $O(Q\sqrt N\log^{O(1)}N)$，只用了 $q/\phi(q)\ll\log(2q)$。主项扩弧时 $b=1$ 于零的固定邻域且 $|T|\ll1/|\beta|$，每窗误差 $O(|u_q|^2/\eta)$，合计 $O(\eta^{-1}\log^2 Q)$。全轴 $T^2$ 的第 $N$ 个 Fourier 系数是连续卷积 $\int_0^N V(x/N)V(1-x/N)dx=N$；Ramanujan 和出现。原稿 (15) 前的除数界给奇异级数尾 $O_\epsilon(N^{1+\epsilon}/Q)$。不论正负代表，约分角的完整求和都产生同一个实 $c_q(N)$。
代入选定参数，$Q^2N\eta,Q\sqrt N,\eta^{-1},N/Q$ 全为 $N^{3/4}$（忽略取整）；此外 $Q^2\le N^{1/2}$，得到定理 B。把它写成新的充分条件确可将所需的**幂次余量**降至 $N^{3/4+\delta}$；然而主项仍为 $N\mathfrak S(N)$，关键的一侧点态消去一点没有证明。

### 可证伪检查与证据边界

1. 若反变换漏掉 $dt/du=1+t/N$，B1 不再是 Beta 配对恒等式；若先以非线性相位近似直线，则回到定理 A 的曲率代价。
2. 若误把全体窗口逐点绝对值相加来估 $L_N$，平凡 $\|g\|_1\ll Q^2$ 会带来 $Q^2\sqrt N=N$，抹掉 $3/4$；加权 Plancherel 与不交支撑不可删除。
3. 若误给每个非零角相同 $\eta^{-1}$ 端点损失，总误差会超过 $N$；半线载波分部积分和近零角倒数计数不可删除。
4. 若希望回到原非负窗，需要另外比较 $W_*$ 与之的零点和；本文没有取得该比较。
5. 定理 A 与 B 是本轮独立数学推导，非 Lean 核验、不以测试作证明、不声称新颖性；两者均未给所有充分大偶数的无条件正性。

