# 交叉审稿：unconditional-sector.md

对象：/workspace/shared/goldbach_unconditional/unconditional-sector.md 第 1–142 行。结论：原稿的内部角条带定理和 Guth–Maynard 改进有完整可补齐的证明链；本轮未发现致命漏洞。下文另外给出一个可以把全窗保留指数降为 $1/2$ 的改进，其依据仍只有无条件零密度和显式公式；该改进应接受独立复查，不把条带估计称为全局哥德巴赫证明。

## I. 逐项判决

### (1) 高斯单零点和：通过

记 $\mathcal H(z)=e^{-(z/N)^2}\cos(\ell z)$。它在任何固定水平条带内全纯、横向快速衰减；计重数的零点在 $z\mapsto-z$ 下对称，故余弦替代正确，不需要假设 $\beta=1/2$。查了 [Carneiro–Milinovich 论文](https://www.math.bas.bg/mathmod/Proceedings_CTF/CTF-2023/files_CTF-2023/05-Carneiro-Milinovich.pdf) Lemma 2.2（印刷页7），其 Guinand–Weil 公式明确不假定 RH，条件正好满足。其 Fourier 用 $2\pi$ 标度，译成稿件约定后素数项的峰确实在 $\log m=\pm\ell$，不是 $2\pi\log m$。

极点项 $O(e^{|\ell|/2})=O(\sqrt N)$，零频常数项 $O(N e^{-N^2\ell^2/4})$ 可忽略（原稿可添后一项）。Gamma 因子 $\psi(\tfrac14+it/2)$ 及其导数在实轴的指数界来自 Stirling 与紧区间光滑性，乘高斯后总变差 $O(\log(2N))$；乘 $\cos(\ell t)$ 积分分部一次。素数项近峰部分 $x=e^\ell\asymp N$: 若 $x/2\le m\le 2x$，均值定理给 $N|\log(m/x)|\gg|m-x|$；这里的一单位实格点峰宽而非 $N$ 个素数，因此 $N\sum\Lambda(m)m^{-1/2}e^{-N^2\log^2(m/x)/4}\ll\sqrt N\log N$。远峰上方按 $2^j x$ 分块，每块绝对总量在乘外部 $N$ 前 $\ll(2^jx)^{1/2}\log(2^{j+1}x)e^{-cN^2 j^2}$；下方非负整数则直接用至多 $O(N)$ 个项与 $e^{-cN^2}$。中心 $-\ell$ 的峰对所有 $m\ge2$ 更远。

重要条件：$\ell$ 必须在 $\log N+O(1)$；稿件没有把同一估计未经证明地延伸到 $\ell=0$ 或巨大实频率。其常数对固定 $0<\epsilon_0\le r_0\le1-\epsilon_0$ 可统一。

### (2) 复高度的 Stirling 与相位退相：通过

设 $z_j=\gamma_j-i(\beta_j-\tfrac12)$。由支撑，$z_j$ 与 $z_1+z_2$ 均在右半面的固定窄角域，模长 $\asymp N$。取 $a=1/2$（分子）及 $a=1$（分母），从扇区 Stirling 得
\[
 \Gamma(a+iz)=\sqrt{2\pi}\exp((iz+a-1/2)(\log z+i\pi/2)-iz)(1+O(N^{-1})).
\]
$-iz$ 与 $-\pi z/2$ 在商中分别精确相消；分母多出的 $(i(z_1+z_2))^{1/2}$ 留下 $N^{-1/2}\sqrt{2\pi/t}\,e^{-i\pi/4}$。如果 $\beta$ 在临界线外，这些消去仍是复等式，不是仅模长近似。乘 $N^{\rho_1+\rho_2-1}=e^{i(z_1+z_2)\log N}$，且 $r=r_0+w/(\sqrt Nt)$，有
\[
 z_1\log(z_1/(z_1+z_2))+z_2\log(z_2/(z_1+z_2))=
 z_1\log r_0+z_2\log(1-r_0)+J_N(t,w)
\]
恰由解析 $F$ 的积分余项给出，因为 $J_N=(z_1+z_2)(r-r_0)^2\int_0^1(1-h)F''(r_0+h(r-r_0))dh$。原式的 $e^{(z_1/N)^2+(z_2/N)^2}$ 与外部高斯因子精确抵消。$r_0$ 远离 0、1 且 $t$ 远离 0，故存在固定复邻域使所有分支全纯，Cauchy 估计给所有固定阶导数统一有界。支集之外不调用这一局部 Stirling。核对 [DLMF](https://dlmf.nist.gov/5.11)。

### (3)–(5) 带限 Taylor：通过

设 $H=G U$。缩放 Sobolev 界可以更精确地写：对任何整数 $k$，取 $m>k+2$，
\[
 \int (1+\eta|\xi|+|\zeta|)^k|\widehat H|
 \le \left[\int(1+\eta|\xi|+|\zeta|)^{-2(m-k)}d\xi d\zeta\right]^{1/2}
       \|(1+\eta|\xi|+|\zeta|)^m\widehat H\|_2 .
\]
前因子 $O(\eta^{-1/2})$，后因子对扣窗部分 $O_m(Q\sqrt\eta)$（面积与一致缩放导数），对固定 W0 部分用不缩放 Sobolev 直接 $O_m(1)$。因此文本中的 $M_W$ 正确，未支付 $Q^2$。$H$ 零延拓光滑是因为 $U$ 紧支于实矩形且 $G$ 在其邻域定义，不是因为任意 $C_c^\infty$ 有解析延拓。

频域截断 $R=N^{1/8}$ 后 $|v\xi+y\zeta|\le C R((N\eta)^{-1}+N^{-1/2})\ll N^{-3/8}$。截断支中的复指数 Taylor 是一致的，阶 $m$ 余项 $O_m(M_W N^{-3(m+1)/8})$。截断外每个 Taylor 单项由更高频域矩压到任意负幂。$M_W\ll 1+Q\ll N^{1/6}$，故给 $O_B(N^{-B})$ 选择 $m,L$ 足够大合法。估计对全体 $(s,u)\in\mathbb R^2$ 一致，因为实振荡模长为1。矩形以外连真实导数都为0，不需要外推 $G$，所以没有假设非全纯窗等于其解析延拓。

矩形内部 Taylor 余项的自然尺度是 $|v|\eta^{-1}+|y|\ll N^{-1/2}$；故原 (5) 点态界正确但非最优（见第二部分）。这项误差不可凭提高 $m$ 就声称任意负幂。

### 无限高度、异号泄漏与乘积：通过

全球 $|e^{i\ell_j z_j}|\le C N^{1/2}$，$\sum_\rho |e^{-(z/N)^2}|\ll N\log N$。每个矩形外残值 $O_B(N^{-B})$ 与二次和、外因子 $N^{-1/2}$ 组合后即 $O_B(N^{5/2-B}\log^2N)$。包含异号、负高度与任意高零点；不能用只在矩形内成立的近似来覆盖它们。复 $G$ 没有在矩形外出现。带限 Fourier 分离时 $\ell_j$ 两边最多 $\log(Nr_j)+O(N^{-3/8})$，仍处于 (1) 的合法范围。频域有限且各零点和被高斯截断，绝对收敛允许 Fubini。

第 23 行“负频由共轭同阶”应限定为将 $f,h,W$ 作相应反射与复共轭的负半侧；若希望使用同名实偶窗并直接相加，需额外明确实性、负号侧 $u$ 对称。此是陈述精确性补充，不影响正半侧定理。

### (6) 与 Ingham / Guth–Maynard：通过

矩形约束固定 $\gamma_1$ 后，$\gamma_2$ 所获区间长度 $\ll\sqrt N$，反向亦同，因 $r_0,1-r_0\ge\epsilon_0$；包含多重零点由单位区间零点计数覆盖。用 $X_1X_2\le(X_1^2+X_2^2)/2$ 正确约化为
\[
 N^{-1/2}\sum_{\rm rect}|\omega|\ll\log N\sum_{\gamma\asymp N} N^{2\beta-1}.
\]
核对 [Ingham 指数与对数幂的来源](https://arxiv.org/abs/2507.15184) 及 [Guth–Maynard 2026 Annals 原始论文](https://annals.math.princeton.edu/2026/203-2/p06)。后者确实证明 $N(\sigma,T)\ll_\varepsilon T^{30(1-\sigma)/13+\varepsilon}$。有限网格可消除隐常数是否对 $\sigma$ 一致的疑问。Ingham 的函数 $2\sigma-1+3(1-\sigma)/(2-\sigma)$ 最大值为 $6-2\sqrt6$；与 Guth–Maynard 取小后，交点 $\sigma=7/10$，之前单调增、之后单调减，最大值为 $2(7/10)-1+9/13=71/65$，减 $1/2$ 为 $77/130$。原文指数正确。用 Ingham 即可知 $6-2\sqrt6<7/6$，所以扣窗的 $O(N^{2/3}\log^2N)$ 主界吸收原误差。原文对“无条件异号绝对和界推得零自由半平面”的末尾提醒也正确：具有共轭同对的正绝对值单项已足够。

---

## II. 独立加强版：只把二阶误差交给密度，而把一阶因子化

在原定理完全相同的设定下，证明以下更强的全窗估计（此处尚未发表、尚无完整 Lean 核验）：
\[
 \boxed{|Z(N;W_0)|\ll \sqrt N\log^5(2N),\qquad
 |Z(N;W_m)|\ll N^{2/3}\log^2(2N).}
\]
第二条直接沿用已审过的原证明；第一条下面独立推出，**不需要 RH/GRH/Guth–Maynard**；也不冒称解决宽角或整个零点和。

### II.1. 把 (5) 的一阶偏差明确留出来

记 $d_j=\beta_j-1/2$，$z_j=\gamma_j-i d_j$，则 $v=-(d_1+d_2)/N$、$y=-((1-r_0)d_1-r_0d_2)/\sqrt N$。令
\[
 C_s(s,u)=G(s,u)\partial_s U(s,u),\qquad
 C_u(s,u)=G(s,u)\partial_u U(s,u).
\]
两者均用零延拓。固定 W0 时它们的各阶导数一致有界；扣窗 Wm 的带权 Fourier $L^1$ 均分别有 $O_k(M_W/\eta)$ 和 $O_k(M_W)$ 的界（与原 (3) 相同证明）。按原相同的 $\chi_R$ 定义其带限整延拓 $C_s^*,C_u^*$。

在矩形内，多元 Taylor 用至一阶、余项用尺度
$\delta_N=|v|/\eta+|y|\ll N^{-1/2}$，给
\[
 H^*(t,w)-G(t,w)U(s,u)
  =iv C_s(s,u)+iy C_u(s,u)+O(N^{-1}).
\]
原因是 $H_s=G_s U+G U_s,\ H_u=G_u U+G U_u$，而 $G(t,w)U(s,u)$ 的解析一阶 Taylor 正好抵消前两项。$H^*$ 的高阶 Taylor 总和 $O(\delta_N^2)$；$G$ 的复邻域 Hessian 统一有界，故其二阶剩余也至多 $O(N^{-1})$。

同样的截断 Taylor 给
\[
 C_s^*(t,w)-C_s(s,u)=O(\eta^{-1}\delta_N),\qquad
 C_u^*(t,w)-C_u(s,u)=O(\delta_N).
\]
乘回 $v,y$，总替换成本 $O(\delta_N^2)=O(N^{-1})$。在矩形之外，按原证明 $H^*,C_s^*,C_u^*$ 因其真实全部导数为零，都可取 $O_B(N^{-B})$（吸收 $\eta^{-1}\ll N^{1/2}$）。所以
\[
 Z(N;W)=N^{-1/2}\sum_{\rho_1,\rho_2}\omega \left(H^*(t,w)-iv C_s^*(t,w)-iy C_u^*(t,w)\right)
             + O(N^{5-2\sqrt6}\log^7(2N)) .
\]
误差兼含 Stirling 的 $O(N^{-1})$ 和矩形内二阶余项；用原 (6) 及 Ingham 加总。$5-2\sqrt6\approx0.1010$。异号及无限远泄漏依然由原全局高斯论证可忽略。请注意上式所有项都定义在全零点集，只有已经计入总误差的原核比较限于正半侧矩形。

### II.2. 只需一个含真实部偏差的单零点和

引入
\[
 B_N(\lambda)=\sum_\rho (\beta-\tfrac12)e^{-(z/N)^2}e^{i\lambda z}.
\]
它不宣称本身是全纯试验函数的显式公式；不用这样的不合法操作。只求绝对上界，但仅损失一个单零点因子。对 $\lambda=\log N+O(1)$，有
\[
 |B_N(\lambda)|\ll N\log^4(2N).
\]
证明：在绝对值内为 $C|d|N^d e^{-\gamma^2/N^2}$。若 $d\le0$，利用 $|d|N^d\le1/\log N$ 和 Riemann–von Mangoldt 即可。若 $d\in[0,1/2]$，先取高度 $\le T$，$T\ge N$。由
\[
 dT^d=\int_0^d (1+r\log T)T^r\,dr
\]
以及 Ingham，得总和
\[
 \sum_{\substack{0\le\beta-1/2\le1/2\\|\gamma|\le T}} dT^d
 \ll T\log^5(2T)\int_0^{1/2}(1+r\log T) e^{-r\log T/3}dr
 \ll T\log^4(2T).
\]
其中严格的指数理由是 $D(\sigma)=3(1-\sigma)/(2-\sigma)$，$D'(\sigma)=-3/(2-\sigma)^2\le-4/3$ 全段成立，故 $D(1/2+r)+r\le1-r/3$。最后对 $T=N,2N,4N,\ldots$ 的高斯衰减求和，即得统一 $B_N$ 的界。没有使用复高度的“预期随机性”，也不假设任何 pair correlation。

### II.3. 乘积估计完成

原 $H^*$ 项为 $O(M_W\sqrt N\log^2(2N))$。新的两项里 $iv,iy$ 是 $d_1,d_2$ 的线性组合，分别乘 $1/N$ 和 $1/\sqrt N$。例如由频域反演，$d_1$ 项内两个零点和恰变为
\[
 B_N(\ell_1+\xi/N+(1-r_0)\zeta/\sqrt N)
 A_N(\ell_2+\xi/N-r_0\zeta/\sqrt N).
\]
它们仍在原 (1) 的合法实频率范围内。故对一阶的两类修正整体有
\[
 \ll N^{-1/2}\left(\frac{M_W}{N\eta}+\frac{M_W}{\sqrt N}\right)
       (N\log^4(2N))(\sqrt N\log(2N))
 \ll M_W\sqrt N\log^5(2N).
\]
这不是对原双零点和逐对取绝对值，保留了另一个未乘 $d_j$ 的全体零点振荡。取 W0，$M_W=1$，二阶误差 $N^{5-2\sqrt6}\log^7N$ 小于主界，即证一阶修正加强。用 Wm 时本证明给较弱对数幂，故第二条仍采用原证明。

### II.4. 反证测试与应用边界

- 若把 $B_N$ 误写成可直接使用 Guinand–Weil 的全纯 $\beta$ 乘子并给 $O(\sqrt N)$，这个改进即无合法证明。本稿只绝对估计 $B_N$。
- 若把 $iv,iy$ 的整延拓视为仅复平面中的某全纯变量，可能丢真实部偏差；本稿在实际零点上使用其严格线性表示。
- 若忽略 $C_s^*,C_u^*$ 的矩形外泄漏，就不能从局部因子化为两条全零点和。本稿分别对其高阶 Fourier 矩压尾。
- 该证明仍限 $r_0$ 有界远离端点、角尺度 $N^{-1/2}$ 的单条带，无法逐带拼成 $o(N)$；即便每条为 $O(\sqrt N\log^5N)$，内部角域有 $\asymp\sqrt N$ 条。没有得到强哥德巴赫的整体负尾。

