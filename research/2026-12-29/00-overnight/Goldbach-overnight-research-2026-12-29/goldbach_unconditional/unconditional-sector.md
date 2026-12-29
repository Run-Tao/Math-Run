# 无需 RH 的双零点角条带估计

独立推导，2026-12-29。未作外部同行评议或新颖性认定。下列定理是一个局部估计，不是强哥德巴赫猜想的归约或证明。

## 1. 原始对象与结论

记所有 ζ 的非平凡零点（按重数）为 $\rho=\beta+i\gamma$。取固定光滑紧支撑函数 $f,h$，其中 $\mathrm{supp}(f)\subset[a,b]\subset(0,\infty)$，$\mathrm{supp}(h)\subset[-D,D]$。取固定 $\epsilon_0\le r_0\le1-\epsilon_0$。写 $s=(\gamma_1+\gamma_2)/N$, $u=((1-r_0)\gamma_1-r_0\gamma_2)/\sqrt N$。定义
\[
 K_N(\rho_1,\rho_2)=N^{\rho_1+\rho_2-1}\frac{\Gamma(\rho_1)\Gamma(\rho_2)}{\Gamma(\rho_1+\rho_2)},\qquad
 Z(N;W)=\sum_{\gamma_1,\gamma_2>0} K_N(\rho_1,\rho_2) f(s)h(u)W(s).
\]
$W_0$ 为固定光滑函数，在 $[a,b]$ 相邻域的各阶导数有界。令 $Q=\lfloor N^{1/6}\rfloor$、$\eta=N^{-1/2+\sigma_0}$，$0<\sigma_0<1/12$，$P_N(s)$ 为与径向支集相交的 $O(Q^2)$ 个中心在 $2\pi a'/q$ 的约分有理窗之和；各窗是固定 $C^\infty_c$ 函数 $b_0((s-2\pi a'/q)/\eta)$，且支集不重合。事实上只需一致有界重叠。$W_m=W_0(1-P_N)$。

**定理（无条件）。** 当 $N\to\infty$，对内部中心 $r_0$ 一致，
\[
 |Z(N;W_0)|\ll_\varepsilon N^{11/2-2\sqrt6+\varepsilon},\qquad
 |Z(N;W_m)|\ll N^{2/3}\log^2(2N).
\]
指数 $11/2-2\sqrt6=0.60102051\ldots$。更准确地，对上述两类窗分别有
\[
 |Z(N;W)|\ll \sqrt N\,M_W\log^2(2N)+N^{11/2-2\sqrt6}\log^7(2N), \qquad M_{W_0}=1,\quad M_{W_m}=1+Q.
\]
负频同号侧由共轭对称性同阶。与 RH 模型不同，定义使用**真实的** $\beta$ 进入 Γ 核及 $N$ 的幂，不以 $1/2$ 强行代替；紧截断则仍在**真实纵坐标**上进行。尤其不能据此称原稿涉及 Dirichlet GRH 的算术大弧步骤已无条件化。

## 2. 无条件单零点估计

设 $z=(\rho-\tfrac12)/i=\gamma-i(\beta-\tfrac12)$，其虚部绝对值小于 $1/2$。对 $cN\le e^\ell\le CN$，有
\[
 A_N(\ell)=\sum_\rho e^{-(z/N)^2}e^{i\ell z}\ll_{c,C}\sqrt N\log(2N). \tag{1}
\]
零点按 $z\leftrightarrow-z$ 成对，故和等于用余弦的和。Guinand–Weil 显式公式可以无条件作用于 $e^{-(z/N)^2}\cos(\ell z)$：该函数在固定水平条带内全纯快速衰减。其 Fourier 变换（$e^{-ivt}$ 约定）是 $N\sqrt\pi/2$ 乘以中心 $\pm\ell$ 的二个 $e^{-N^2(v\mp\ell)^2/4}$。极点项 $\ll\sqrt N$。实轴的 Gamma 项的高斯乘子总变差 $\ll\log(2N)$，这是由 $\Re\psi(\tfrac14+it/2)=O(\log(2+|t|))$ 及实轴导数 $O(1/(1+|t|))$ 得到；乘 $\cos(\ell t)$ 并分部积分一次足够。素数幂项形如 $N\sum_{m\ge2}\Lambda(m)m^{-1/2}e^{-N^2\log^2(m/e^\ell)/4}$。邻近峰 $x=e^\ell\asymp N$，对 $x/2\le m\le2x$，高斯 $\le e^{-c'(m-x)^2}$，故贡献 $\ll\sqrt N\log N$。其余 dyadic 区间、以及中心在 $-\ell$ 的峰由高斯尾求和可忽略。这证明 (1)。不假设在临界线外不存在零点。重要地，(1)不用于任意实频率。

## 3. 在复高度上对真实 Gamma 核退相

定义复变量
\[
 t=(z_1+z_2)/N=s+iv,\quad w=((1-r_0)z_1-r_0z_2)/\sqrt N=u+iy.
\]
有 $|v|\le1/N$、$|y|\le1/(2\sqrt N)$。若 $(s,u)$ 在固定矩形 $\mathcal R=[a,b]\times[-D,D]$ 内，则 $\Re z_1,\Re z_2\asymp N$，均正。令
\[
 \ell_1=\log(Nr_0),\quad \ell_2=\log(N(1-r_0)),\quad
 F(r)=r\log r+(1-r)\log(1-r),
\]
\[
 J_N(t,w)=\frac{w^2}{t}\int_0^1 (1-h)F''\!\left(r_0+\frac{hw}{t\sqrt N}\right)\,dh,\quad
 E_N(t,w)=e^{(r_0t+w/\sqrt N)^2+((1-r_0)t-w/\sqrt N)^2},
\]
\[
 G_N(t,w)=\sqrt{2\pi/t}\,e^{-i\pi/4} e^{iJ_N(t,w)}E_N(t,w).
\]
这些在矩形的某固定复邻域全纯且各固定阶导数一致有界（取 $t$ 的正实支）。$J_N$ 等于 $(z_1+z_2)[F(r)-F(r_0)-F'(r_0)(r-r_0)]$，其中 $r=z_1/(z_1+z_2)$。在矩形内的复高度上，一致地有
\[
 K_N=N^{-1/2}e^{-(z_1/N)^2-(z_2/N)^2}
       e^{i\ell_1z_1+i\ell_2z_2}G_N(t,w)(1+O(N^{-1})). \tag{2}
\]
验证：取 $\Gamma(a+iz)=\sqrt{2\pi}(iz)^{iz+a-1/2}e^{-iz}(1+O(|z|^{-1}))$，在 $a=1/2,1$、本题所在角域一致，分母用 $a=1$ 及 $z=z_1+z_2$。主幂相除得 $\sqrt{2\pi/(i(z_1+z_2))}$ 乘以 $\exp(i[z_1\log z_1+z_2\log z_2-(z_1+z_2)\log(z_1+z_2)])$。乘 $e^{i(z_1+z_2)\log N}$、精确作上述线性拆分即为 (2)。没有把包含 $\beta$ 的实振幅视作独立或有界。

## 4. 只在带限以后作 Fourier 延拓

设 $U(s,u)=f(s)h(u)W(s)$，实平面上的紧支撑函数 $H_N=G_N U$；在 $\mathcal R$ 之外以 0 延拓。在 $s$ 轴尺度 $\eta$、$u$ 轴单位尺度上，对每一 $k\ge0$，
\[
 \int (1+\eta|\xi|+|\zeta|)^k|\widehat H_N(\xi,\zeta)|\,d\xi\,d\zeta
 \ll_k M_W. \tag{3}
\]
证明时把全窗部分与 $P_N G_N f h W_0$ 分开。前者由固定支集和导数一致有界得 (3)，甚至不需 $\eta$ 缩放。后者对于任意 $j,l$ 有 $\|(\eta\partial_s)^j\partial_u^l(P_N G_N f h W_0)\|_2\ll Q\sqrt\eta$，因为其支集面积 $O(Q^2\eta)$ 并且尺度导数一致有界。加权 Cauchy–Schwarz 和 Plancherel 给出 $(3)$：吸收 Fourier 积分测度只付 $\eta^{-1/2}$。

设 $R=N^{1/8}$，在 $\max(\eta|\xi|,|\zeta|)\le R$ 时 $\chi_R=1$，当该最大值 $\ge 2R$ 时 $\chi_R=0$，取平滑有界的这样的截止，置
\[
 H_N^*(t,w)=\frac1{(2\pi)^2}\iint \chi_R\,\widehat H_N(\xi,\zeta)e^{i\xi t+i\zeta w}\,d\xi\,d\zeta .
\]
这是整函数，**不把一般 $C_c^\infty$ 窗当作有解析延拓**。对任何固定 $B>0$，取足够大的整数 $m=m(B)$，在全体实 $s,u$ 及上述允许的 $v,y$ 上一致有
\[
 H_N^*(s+iv,u+iy)=
 \sum_{j+k\le m}\frac{(iv)^j(iy)^k}{j!k!}
 \partial_s^j\partial_u^k H_N(s,u)+O_B(N^{-B}). \tag{4}
\]
的确，频域支撑内 $|v\xi+y\zeta|\ll R((N\eta)^{-1}+N^{-1/2})\ll N^{-3/8}$，可把 $e^{-v\xi-y\zeta}$ 展至 $m$ 阶，余项按 (3) $\ll_m M_W N^{-3(m+1)/8}$。在 Taylor 多项式的每一项中去掉 $\chi_R$，按 (3) 的任意高矩版本误差 $\ll_{m,L} M_W R^{-L}$，因为 $|v|/\eta+|y|\ll1$。此即 (4)，$s,u$ 的取值完全不受限制。

矩形之外，Taylor 多项式各导数都等于 0，所以**所有**非正高度、其它方向、无限远处、临界线外零点等被滤窗泄漏至多 $O_B(N^{-B})$（后一句指矩形外的零点组合，矩形内的 off-line 零点照常保留）。矩形之内，$|\partial_s^j\partial_u^k H_N|\ll_{j,k}\eta^{-j}$；由 (4) 及 $G_N$ 复邻域内的一致 Lipschitz 界得
\[
 H_N^*(s+iv,u+iy)=G_N(s+iv,u+iy)U(s,u)+O(N^{-1/2}), \tag{5}
\]
因为 $(N\eta)^{-1}+N^{-1/2}\ll N^{-1/2}$。这一步的误差并非 $O_B(N^{-B})$；真实窗不是全纯函数，必须付出后述零密度代价。

权重 $\omega=e^{-(z_1/N)^2-(z_2/N)^2}e^{i\ell_1z_1+i\ell_2z_2}$。在零点上 $|e^{i\ell_j z_j}|\ll N^{1/2}$，且 $\sum_\rho |e^{-(z/N)^2}|\ll N\log(2N)$（Riemann–von Mangoldt）。故全平面泄漏对 $N^{-1/2}\sum\omega H_N^*$ 的总影响不超过 $O_B(N^{5/2-B}\log^2 N)$，包括了异号对和任意高的零点。

## 5. 支集内误差：零密度的关键作用

写 $X_\rho=N^{\beta-1/2}$。在 $\mathcal R$ 内 $|\omega|\ll X_1X_2$，固定任一零点，另一零点只有 $O(\sqrt N\log(2N))$ 种（因为另一高度局限在长 $O(\sqrt N)$ 的区间，直接用单位区间零点数 $O(\log(2N))$）。这一步在两个方向都成立，误差常数对内部中心一致。由 $X_1X_2\le(X_1^2+X_2^2)/2$，
\[
 N^{-1/2}\!\sum_{(s,u)\in\mathcal R}|\omega|
 \ll\log(2N)\sum_{\gamma\asymp N}N^{2\beta-1}. \tag{6}
\]
Ingham 正确的无条件密度定理为 $\mathcal N(\sigma,T)\ll T^{3(1-\sigma)/(2-\sigma)}\log^5(2T)$，$1/2\le\sigma\le1$。对于 $\beta\le1/2$，对右边的零点和使用 $O(N\log N)$；对于 $\beta>1/2$，将 $N^{2\beta-1}=1+2\log N\int_{1/2}^\beta N^{2\sigma-1}\,d\sigma$ 分部求和，得到
\[
 \sum_{\gamma\asymp N}N^{2\beta-1}
 \ll N^{E}\log^6(2N),\qquad
 E=\max_{1/2\le\sigma\le1}
 \left(2\sigma-1+\frac{3(1-\sigma)}{2-\sigma}\right)
 =6-2\sqrt6.
\]
最后一步令 $v=2-\sigma$，括号等于 $6-2v-3/v$，最大值在 $v=\sqrt{3/2}$。所以 (2),(5) 的支集内误差分别为 $O(N^{E-1}\log^7 N)$、$O(N^{E-1/2}\log^7 N)$。注意 $E-1/2=0.60102051\ldots<2/3$，主小弧窗估计超过这些误差。

## 6. 得到乘积与局限性

由 (2),(4),(5),(6)，原始和 $Z(N;W)$ 与 $N^{-1/2}\sum_{\rho_1,\rho_2}\omega H_N^*(t,w)$ 的差可用上述总误差控制。在后者插入带限 Fourier 公式，两个和分开成
\[
 \frac{N^{-1/2}}{(2\pi)^2}\iint \chi_R\widehat H_N(\xi,\zeta)
 A_N\!\left(\ell_1+\frac{\xi}{N}+\frac{(1-r_0)\zeta}{\sqrt N}\right)
 A_N\!\left(\ell_2+\frac{\xi}{N}-\frac{r_0\zeta}{\sqrt N}\right)d\xi d\zeta.
\]
因为频域紧，高斯绝对收敛允许 Fubini。两个实频率只偏离各自中心 $O(N^{-3/8})$，故都能应用 (1)。按 (3) 此积分为 $O(M_W\sqrt N\log^2 N)$。各误差相加即得定理。切勿直接在整条 Fourier 实轴上套用 (1)；无 RH 时 $|A_N(\ell)|$ 的粗界含有 $e^{|\ell|/2}$。

尺度：该结论覆盖一个固定内部角的 $O(N^{-1/2})$ 宽度（高度差 $O(\sqrt N)$），含真正对角 $r_0=1/2$。整段内部角域需要 $\asymp\sqrt N$ 个这样的窗；逐窗相加不能证明所需的点态下界。无条件处理本局部真实零点和，不代表整体公式和其它弧段脱离了其原假设。我们并未证明新的 ζ 零点密度界或证明存在临界线外零点。

## 可追溯依据

- Carneiro–Milinovich，Guinand–Weil 无条件显式公式，Lemma 2.2：https://www.math.bas.bg/mathmod/Proceedings_CTF/CTF-2023/files_CTF-2023/05-Carneiro-Milinovich.pdf
- Ingham (1940) 零密度；显式版本及原文索引：https://arxiv.org/abs/2507.15184
- Stirling 的扇区一致展开：https://dlmf.nist.gov/5.11

## 7. 改进的零密度推论（Guth–Maynard）

用 Guth–Maynard, *New large value estimates for Dirichlet polynomials*, Annals of Mathematics **203** (2026), Theorem 1.2 及 (1.4) 的 $\mathcal N(\sigma,T)\ll_\delta T^{30(1-\sigma)/13+\delta}$（出处 https://annals.math.princeton.edu/2026/203-2/p06 ）。用它与 Ingham 较小的一项，$N^{2\beta-1}$ 总质量的幂指数由
\[
 \sup_{1/2\le\sigma\le1}\left[2\sigma-1+
 \min\left(\frac{3(1-\sigma)}{2-\sigma},\frac{30(1-\sigma)}{13}\right)\right]
 =\frac{71}{65}
\]
给出：$\sigma\le7/10$ 取第一项，其导数 $2-3/(2-\sigma)^2$ 在该区间严格为正；$\sigma\ge7/10$ 取第二项，导数 $2-30/13=-4/13<0$。两式在 $7/10$ 交会。若不愿借用对 $\sigma$ 的一致余项，可将区间分成步长 $\delta$ 的有限网格，对每一段以左端零点计数、右端权重求上界，再依目标 $\varepsilon$ 取 $\delta$ 足够小，使用有限个固定 $\sigma$ 的常数。由此得到全窗界
\[
 |Z(N;W_0)|\ll_\varepsilon N^{77/130+\varepsilon},\qquad 77/130=0.5923076923\ldots .
\]
小弧扣窗主界仍是 $O(N^{2/3}\log^2 N)$。更精细的 Guth–Maynard 在交点本身取同一指数，不会仅靠替换该分段函数就去掉 $77/130-1/2$。

## 8. 推广全局时一个不能忽视的反向检验

对原稿固定全窗 $W_0(0)=1$，若打算像 RH 证明一样，*取绝对值后* 将全体异号对删去，注意任一固定零点与其共轭配对给出
\[
 |K_N(\rho,\bar\rho)|=N^{2\beta-1}\frac{|\Gamma(\rho)|^2}{\Gamma(2\beta)}>0 .
\]
故若无条件声称所有异号对的绝对和是 $O_\varepsilon(N^{5/6+\varepsilon})$，将推出所有零点有 $\beta\le11/12$；若声称 $O_\varepsilon(N^{1/2+\varepsilon})$，将推出 $\beta\le3/4$。在较大 $\gamma$ 时固定正系数可以极小，但不随 $N$ 改变，不能改变这一蕴涵。这个观察**并非**对带符号的异号和给出反例，更不能证明有这样的 $\beta$；它表明把绝对值法直接接到无条件全局结论，比本地带估计所需的输入强得多。
