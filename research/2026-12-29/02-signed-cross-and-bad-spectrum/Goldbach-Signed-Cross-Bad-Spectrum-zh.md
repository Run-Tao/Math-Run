# 第一圈小弧的幂次级剥离与危险零点对筛选

2026-12-29 下午，双线续研第二份报告。以下是独立推导和审查后的合并证明，使用真实 von Mangoldt 权。**不是强哥德巴赫猜想的证明**。对整个小弧以及原逐点负尾问题仍有大量未受控区域。

## 1. 结论及设置

取 \(Q=X^{1/4}\)，固定光滑权 \(V\) 支持于 \([0,4]\)，可在零端为 1。令
\[
S(\alpha)=\sum_{n\ge1}\Lambda(n)V(n/X)e^{in\alpha},\qquad X\le N\le2X.
\]
分母壳 \(\mathcal Q=\{q:3Q/2<q\le2Q\}\)，全部既约有理中心 \(2\pi a/q\)，半宽 \(Y/X\)，其中 \(Y=(\log(2X))^B\) 且 B 固定。它们在 X 充分大时互离，且处于前次临界逆相位修复后的未删区域。所有整数 q（不要求平方自由）均包括。令该壳真实有号贡献
\[
H(N)=\sum_{q\in\mathcal Q}\int_{|\beta|\le Y/X}
e^{-iN\beta}\sum_{a\bmod q}^* S(2\pi a/q+\beta)^2e^{-2\pi iNa/q}
\,\frac{d\beta}{2\pi}.
\]

**三个可证推进：**

- 无条件：壳内真分子平均与非主残差的带符号线性交叉项从任意对数节省加强到
  \[
  \ll_\varepsilon X^{7/9+\varepsilon}Y,
  \]
  因 Y 固定对数幂，严格低于 \(X^{5/6}\)。
- 条件正结果：若所有原始 Dirichlet L 函数非平凡零点均满足 \(\Re\rho\le\theta_0<5/6\) 的统一零界，则
  \[
  |H(N)|\ll_\varepsilon X^{\max(7/9,17/21,\theta_0)+\varepsilon}Y
  =o(X^{5/6}).
  \]
  这比 GRH 弱，仍是明确未假定成立的条件；不包括其他小弧。
- 无条件：给定 \(\theta\in[17/21,1)\)，将整壳难项化为零点实部 \(>\theta\) 的双重项。其共同导子与目标 \(N\) 的局部结构可逐素数筛选。特别地，对任意固定 \(\delta>0\)，在 \(o(X)\) 的目标尺度上，剩余危险对必须满足**乘积导子小、共同导子与 N 的公因数大**：
  \[
  \operatorname{cond}(\chi\psi)\ll X^{2\delta},\qquad
  (\gcd(r,s),N)\gg QX^{-2\delta}.
  \]
  其中 r,s 是两个原始特征的导子。这里强调的是共同导子和同一目标 N；不是所有高零点对都危险。以下给出严格的局部振幅及证明。

## 2. 平滑显式公式与原始特征矩

记 \(W_\chi(\beta)=\sum_n\Lambda(n)\chi(n)V(n/X)e^{in\beta}\)，对导子 \(r\le2Q\) 的非主原始特征。令 \(t=X\beta\)，
\[
G_t(s)=\int_0^\infty V(u)e^{itu}u^{s-1}\,du.
\]
在任意固定的正实部闭条带内，写 \(u=e^z\) 后分部积分，得到
\[
|G_t(\sigma+iv)|\ll_{k,V,\sigma_0,\sigma_1}(1+|t|)^k(1+|v|)^{-k}
\quad(0<\sigma_0\le\sigma\le\sigma_1).
\]
即便 V 在 0 处恒 1，因 \(e^{\sigma z}\) 在 \(z\to-\infty\) 衰减，边界仍合法；另外不分部时在 \(\sigma\ge\sigma_0\) 直接有绝对上界 O(1)。故对数厚度上的高高度尾可任意次压低。

选很小固定 \(\eta>0\)，\(T=X^\eta\)。对每个非主原始特征选择左线 \(\sigma_\chi\in[1/2-2\eta,1/2-\eta]\)，避开 \(|\gamma|\le2T\) 的零点实部，距离至少 \(c\eta/(T\log(rT+2))\)；这是从每个特征的标准零点数 \(O(T\log(rT+2))\) 划去窄区间得到。再分别选上下高度在 \([T,T+1]\)、\([-T-1,-T]\)，避开各自邻近零点虚部至少 \(c/\log(rT+2)\)。标准局部对数导数公式（可由完成 L 函数的 Hadamard 对数导数在 \(2+iv\) 与 \(s\) 相减得到）给在左线上 \(|L'/L|\ll_\eta T\log^2(rT+2)\)，在横边为对数级；这里取左线严格在正实部，未经过平凡零点。Mellin 反演从实部 2 移至左线，横边、高截尾用上述任意阶衰减。因为 \(\sigma_\chi\le1/2-\eta\)，左线积分至多 \(O(X^{1/2}\log^C X)\)（C 依赖 B,V,η）。非主原始特征没有 s=1 极点。于是
\[
W_\chi(\beta)=-
\sum_{\substack{\rho\text{ of }L(s,\chi)\\ \Re\rho>\sigma_\chi,\ |\Im\rho|\le T}}
X^\rho G_t(\rho)+O_{\eta,B,V}(X^{1/2}\log^C X).
\tag{2.1}
\]
将所选上下高度和 T 间的零计入余项是合法的：其 \(|\gamma|\asymp T\)，Mellin 衰减任意幂。高于 T 的尾同理。这个步骤不是假设 GRH。

### 2.1 已核查的无条件密度输入

使用 D. R. Heath-Brown, *The density of zeros of Dirichlet's L-functions*, Canadian Journal of Mathematics 31 (1979), 231–240, [DOI 10.4153/CJM-1979-024-0](https://doi.org/10.4153/CJM-1979-024-0)。原文 Theorem 1 适用于 \(11/14\le\sigma\le1\)，参数为 \((R^2T)^{2(1-\sigma)+\varepsilon}\)；Theorem 2 全区 \(1/2\le\sigma\le1\)，可分别取 \((R^2T^{6/5})^{5(1-\sigma)/(3-\sigma)+\varepsilon}\) 和 \((R^2T^{6/5})^{(20/9)(1-\sigma)+\varepsilon}\)。这里均计及零点重数，并对所有导子至多 R 的原始特征求和。主代理核对 Cambridge 原始 PDF 的定理陈述。

令 \(R=2Q\)，取 η 和密度定理的 ε 足够小，使额外幂可计入最终任意小的 ε。有效密度指数
\[
d(\sigma)=\begin{cases}
5(1-\sigma)/(2(3-\sigma)),&1/2\le\sigma\le3/4,\\
(10/9)(1-\sigma),&3/4<\sigma<11/14,\\
1-\sigma,&11/14\le\sigma\le1.
\end{cases}
\]
即零点计数 \(Z(\sigma)\ll_\varepsilon X^{d(\sigma)+\varepsilon}\)。低于 1/2 的零用总数 \(O(Q^2T\log(2QT))\) 即可。

### 2.2 一次矩与二次矩的精确指数预算

利用 (2.1)，Mellin 直接 O(1)，所有原始特征的零分布按实部以 \(1/\log X\) 的小段分层，一次矩满足
\[
\sum_{r\le2Q}\sum_{\chi\bmod r}^{*,\,\chi\ne1}|W_\chi(\beta)|
\ll_\varepsilon X^{37/36+\varepsilon}.
\tag{2.2}
\]
指数计算如下。\(1/2\le\sigma\le3/4\) 时
\[
\sigma+\frac{5(1-\sigma)}{2(3-\sigma)}\le37/36,
\]
乘正分母可化为 \(2(4\sigma-3)(9\sigma-7)\ge0\)。第二段的 \(\sigma+d(\sigma)=10/9-\sigma/9\)，最大在 3/4；第三段为 1。低实部总贡献为 \(O(X^{1+\eta}\log^C X)\)。误差项对 \(\ll Q^2\) 个原始特征相加为 \(O(X\log^C X)\)。所以 (2.2) 实部峰值确实为 37/36，并非数值拟合。

给定 \(\theta\ge17/21\)，将 (2.1) 里 \(\Re\rho>\theta\) 的高零点部分记为 \(B_\chi(\beta)\)，包括负号。余下（含误差）记为 \(G_\chi(\beta)\)，不与前述单个测试的 Mellin 变换 \(G_t\) 混淆。每个特征的截断零数为 \(O(T\log(2rT))\)，Cauchy 的这一因子 \(X^{\eta+o(1)}\) 可吸收。用密度定理得
\[
\sum_{\chi\ {\rm prim}} |G_\chi(\beta)|^2
\ll X^{1+\theta+\varepsilon},\qquad
\sum_\chi |B_\chi(\beta)|\ll X^{1+\varepsilon}.
\tag{2.3}
\]
二次指数：\(2\sigma+d(\sigma)\le16/9\) 在第一段（乘正分母可化为 \((4\sigma-3)(9\sigma-17)\ge0\)）；第二段最大趋向 \(38/21\)，最后一段 \(1+\sigma\)。故在 \(17/21\le\theta<1\) 时总峰 \(\max(38/21,1+\theta)=1+\theta\)。低实部总零数对二次矩只给 \(X^{3/2+O(\eta)}\)，逐特征误差平方累积 \(O(X^{3/2}\log^C X)\)。高零点的一次矩由第一密度定理的指数 \(\sigma+1-\sigma=1\) 直接给出，不用拿坏特征数的平方作振幅上界。含高零点的原始特征数另外至多 \(X^{1-\theta+\varepsilon}\)，只用于计目标例外集合。

若有统一零界 \(\Re\rho\le\theta_0<1\)，同一个矩证明对全部非主原始 \(W_\chi\) 给
\[
\sum_\chi |W_\chi|^2\ll X^{\max(38/21,1+\theta_0)+\varepsilon}.
\tag{2.4}
\]
在 \(\theta_0<17/21\) 时此式可粗用低段峰，不声称最佳。

## 3. 无条件线性交叉改进到 \(7/9\)

记真正平均 \(U_q^*=\varphi(q)^{-1}\sum_a^* S(2\pi a/q+\beta)\)，秩一预测 \(P_q=\mu(q)S(\beta)/\varphi(q)\)，差 \(U_q^*-P_q=O_V(\log^2 X)\)（仅坏素数幂，上一轮已严证）。先去掉非单位 \(p\mid q\) 的素数幂，并在单位群上展开非主特征：
\[
D^0_{q,a}=\frac1{\varphi(q)}\sum_{\chi\ne1}
\tau_q(\bar\chi;1)\chi(a)W_{q,\chi}(\beta).
\]
这里 \(\tau_m(\xi;k)=\sum_{a\bmod m}^*\xi(a)e^{2\pi i ka/m}\)。每个诱导特征的 \(W_{q,\chi}\) 换为原始诱导 \(W_\chi\) 只差 \(O(\log^2X)\) 的坏素数幂。非单位项及平均的中心修正同样小。可统一吸收：特征正交及 \(\sum_\chi|\tau_q(\chi;1)|^2=\varphi(q)^2\) 给这些误差在全部 q,a 上的平方和 \(O(Q^2\log^4X)\)，而实际加法大筛给原和的能量 \(O(X^2\log X)\)。平方差交叉以 Cauchy 再积分宽度 \(O(Y/X)\)，总误差 \(O(X^\varepsilon QY)\)；秩一主项的能量也不大于此绝对能量量级。对真实平均的线性交叉修正直接以 \(\Delta_q=U_q^*-P_q\) 的一致界及同一 Cauchy 控制。

现只需处理
\[
\sum_{q\in\mathcal Q}\int e^{-iN\beta}\frac{2\mu(q)S(\beta)}{\varphi(q)^2}
\sum_{\chi\ne1}\tau_q(\bar\chi;1)\tau_q(\chi;-N)W_{\chi^*}(\beta)\,\frac{d\beta}{2\pi}.
\]
因为 μ(q) 非零时 q 平方自由，设 q=r d，r 为 χ 的原始导子，\((r,d)=1\)。CRT 与原始 Gauss 恒等式给
\(|\tau_q(\bar\chi;1)|=\sqrt r\)，\(|\tau_q(\chi;-N)|\le\sqrt r\,|c_d(N)|\)。对每个固定原始 χ，其总权
\[
\sum_{rd\in\mathcal Q}\frac{r|c_d(N)|}{\varphi(rd)^2}
\ll_\varepsilon
X^\varepsilon\frac r{Q^2}\sum_{d\le2Q/r}(d,N)
\ll_\varepsilon X^\varepsilon/Q,
\]
最后用 \(\sum_{d\le L}(d,N)\le L\tau(N)\)。\(|S(\beta)|\ll X\)，积分宽度 \(O(Y/X)\)，代入 (2.2)：
\[
|\text{线性交叉}|\ll_\varepsilon
Y X^{37/36+\varepsilon}/Q + X^\varepsilon QY
\ll X^{7/9+\varepsilon}Y .
\]
这里已包含全 q 的真实平均修正，不需要把非平方自由模数假装成零。原先的 BV 只给任意对数节省，这次通过真实高迹项和零密度获得了幂次节省。

## 4. 好谱能量移除：条件/无条件区别

将单位非主部分中的 \(W_\chi\) 拆为 \(G_\chi+B_\chi\)。非零诱导 Gauss 权意味着 \(q=r d\)，\((r,d)=1,\mu^2(d)=1\)，且 \(|\tau_q(\bar\chi;1)|^2=r\)。对每个原始特征，诱导至整个壳后正交给总能量权
\[
\sum_{rd\in\mathcal Q} r/\varphi(rd)\ll X^\varepsilon
\]
（由 \(r/Q\) 每项乘至多 \(2Q/r\) 个 d）。因此原始好谱 \(\ell^2\) 控制壳中各既约分子的二次能量，(2.3) 给 \(\sum_{q,a}|D^G_{q,a}|^2\ll X^{1+\theta+\varepsilon}\)。坏谱总能量不需要零点良性假设：原始特征大筛给真实 \(W\) 能量 \(\ll X^2\log X\)，加好谱并统一吸收诱导误差，故坏谱能量 \(\ll X^{2+\varepsilon}\)。Cauchy 后积分，所有好好、好坏混合贡献为
\[
O_\varepsilon\bigl(X^{(1+\theta)/2+\varepsilon}Y\bigr).
\]
条件情形若所有零点 \(\Re\rho\le\theta_0<1\)，完全不用坏谱，(2.4) 给全二次项 \(O(X^{\max(17/21,\theta_0)+\varepsilon}Y)\)。加第3节线性和先前秩一主项 \(O(X^{3/4+\varepsilon})\)，当 θ0<5/6 得第1节所述条件成果。

无条件时，剩下的是坏×坏，仍有可能达到线性量级；以下用不能随意指定的真实导子约束进一步剥离。

## 5. 两个原始坏特征的精确壳核因子化

对原始 \(\chi,\psi\) 的导子 r,s，若它们在某个模 q 的输入 Gauss 权均非零，则 \(q/r,q/s\) 均平方自由，分别与 r,s 互素。因此可以写
\[
r=ha,\quad s=hb,\quad h=(r,s),\quad \ell=h ab,\quad q=\ell d,
\]
其中 h,a,b 两两互素，a,b 平方自由，\((d,\ell)=1,\mu^2(d)=1\)。特别是所有出现在任一导子中的 p 的高次幂必须由两个输入同时共享。以下均令 \(\chi_\ell,\psi_\ell\) 为诱导到模 \(\ell\) 的特征。

**精确因子化。** 对由模 \(\ell\) 诱导的 \(\xi\)，CRT 得
\[
\tau_q(\xi;k)=\xi_\ell(d)\tau_\ell(\xi_\ell;k)c_d(k).
\]
理由：按 \(\ell,d\) 分解单位类，两个指数的逆元分别为 \(d^{-1},\ell^{-1}\)；第一部分对单位频率缩放给因子 \(\xi_\ell(d)\)，第二部分 Ramanujan 和对单位倍数不变。两输入的 \(\bar\chi_\ell(d),\bar\psi_\ell(d)\) 与第三因子 \((\chi_\ell\psi_\ell)(d)\) 相消，两个 \(\mu(d)\) 相乘。故一对固定原始输入在整壳的系数确切为
\[
K_{\chi,\psi}(N)=
\frac{\tau_\ell(\bar\chi_\ell;1)\tau_\ell(\bar\psi_\ell;1)
\tau_\ell(\chi_\ell\psi_\ell;-N)}{\varphi(\ell)^2}
\sum_{\substack{\ell d\in\mathcal Q\\(d,\ell)=1}}
\frac{\mu^2(d)c_d(N)}{\varphi(d)^2}.
\tag{5.1}
\]
这是保留符号和复相位的等式，不是先对 q 求模的松界。第三因子的局部零点筛选可以精确读取。

令 \(\operatorname{cond}(\chi_\ell\psi_\ell)=abu\)，其中 \(u\mid h\)（独占素数上的局部特征不可能相消）。若 \((ab,N)>1\)，整对贡献恰为零。对共同 \(p^e\Vert h\)，令 \(f=v_p(u)\)。若 \(f>0\)，本地诱导 Gauss 和只在 \(v_p(N)=e-f\) 时非零，模为 \(p^{e-f}\sqrt{p^f}\)；若 \(f=0\)，本地为主特征，值（至单位缩放不变）是 \(c_{p^e}(N)\)，要求 \(v_p(N)\ge e-1\)。这来自把模 \(p^e\) 的单位和按模 \(p^f\) 分组，非零条件为整数周期和及原始 Gauss 的单位条件。定义
\[
M=\prod_{p^e\Vert h,f>0}p^{e-f}\,
\prod_{p^e\Vert h,f=0}|c_{p^e}(N)|,\qquad F=\sqrt u\,M,
\]
任一上述条件不满足时令 F=0。于是三 Gauss 模的乘积恰为 \(\ell F\)（两输入为 \(\sqrt{rs}=h\sqrt{ab}\)，第三为 \(\sqrt{abu}M\)）。

由于 \(\ell d\asymp Q\)，除数和给
\[
\sum_{d\asymp Q/\ell}\frac{|c_d(N)|}{\varphi(d)^2}
\ll X^\varepsilon\ell/Q.
\]
结合 (5.1) 得每对壳核界
\[
\boxed{|K_{\chi,\psi}(N)|\ll_\varepsilon X^\varepsilon F/Q,\qquad
F\le \min\{h/\sqrt u,\sqrt{h(h,N)}\}.}
\tag{5.2}
\]
后一不等式来自 \(M\le h/u\) 以及 \(M\le(h,N)\)。这比只用 \((q,N)\) 或 Gauss 范数的整体绝对界更精细。

## 6. 加权稀疏、目标例外及意义

坏×坏的壳贡献在统一吸收诱导和非单位素数幂误差 \(O(X^\varepsilon QY)\) 后，为
\[
\sum_{\chi,\psi{\rm\ bad}}\!K_{\chi,\psi}(N)
\int_{|\beta|\le Y/X} B_\chi(\beta)B_\psi(\beta)e^{-iN\beta}\frac{d\beta}{2\pi}.
\]
注意完全没有把 \(B_\chi B_\psi\) 误作带共轭的正平方。利用 (2.3) 的高零点加权一次矩，两重绝对振幅和至多为 \((\sum |B_\chi|)^2\ll X^{2+\varepsilon}\)，**不需要坏特征数的平方损失**。因而任意满足 \(F\le L\) 的坏对集合贡献
\[
\ll_\varepsilon X^{1+\varepsilon}Y L/Q.
\tag{6.1}
\]
取 \(L=X^{1/12-\delta}\) 时，这部分严格低于 \(X^{5/6}\)。例如共同导子 \(h\ll X^{1/12-\delta}\)，或者 \((h,N)=1\) 且 \(h\ll X^{1/6-2\delta}\)，均满足这类充分条件。若两个原始坏特征都是实的，共享的每个奇素数处只有唯一非主二次特征，故局部乘积为主；共同部分的 \(u\mid8\)，从而 \(F\ll(h,N)\)。这时即便个别坏导子很大，只要与 N 公因数小仍能去掉全部实实坏对。这不排除复特征或同导子的奇实异常项；没有假定异常零不存在。

对于整体主项的 \(o(X)\) 目标，取 \(L=QX^{-\delta}\)。剩余对必须 \(F>L\)。结合 \(F\le h/\sqrt u\) 与 \(hab=\ell\le2Q\)，得 \(ab\sqrt u\ll X^\delta\)，于是乘积导子
\[
\operatorname{cond}(\chi_\ell\psi_\ell)=ab u
\le (ab\sqrt u)^2\ll X^{2\delta}.
\]
另由 \(F\le\sqrt{h(h,N)}\) 和 \(h\le2Q\)，得 \((h,N)\gg Q X^{-2\delta}\)。即高零点对必须同时具备低乘积导子和与 N 的大公因数，才逃出这次子线性界；不能简单继续把所有高导子都算成真正硬点。

如果没有一个坏原始导子 r 令 \((r,N)\gg QX^{-2\delta}\)，则坏×坏整体 \(O(X^{1-\delta+\varepsilon}Y)\)。对固定 X 及与 N 无关的 V、窗、壳，坏导子至多 \(X^{1-\theta+\varepsilon}\) 个；对每个 r，具有上述大公因数的 N 数通过按 r 的除数求和至多 \(O(X\tau(r)/(QX^{-2\delta}))\)。故候选异常目标集大小
\[
\ll X^{3/4+1-\theta+2\delta+\varepsilon}.
\]
取 \(\theta=1-a\)、\(a>0\) 固定任意小、\(0<\delta<a/4\)，再选小的 ε，结合第4节好谱混合项，得到：对每个固定 \(\varepsilon_0>0\)，可有某个 \(c_{\varepsilon_0}>0\)，使**该第一圈对数厚壳**对除 \(O(X^{3/4+\varepsilon_0})\) 个目标外有 \(O(X^{1-c_{\varepsilon_0}})\) 子线性幂节省。不是全局 Goldbach 异常集定理。

另外固定 X/V 按 N 平均，由 \(M\le(h,N)\)，\(\frac1X\sum_{N\sim X}(h,N)\ll \tau(h)\)，得到坏×坏绝对平均 \(\ll X^{7/8+\varepsilon}Y\)，实实子集合因 \(u\mid8\) 改为 \(\ll X^{3/4+\varepsilon}Y\)。仍只能用在固定壳而不能任意变换窗口。

## 7. 文献边界、最小障碍、建议

Bhowmik–Grimmelt, *The exceptional set of the Goldbach problem*（[arXiv:2607.27282v2 §6.2](https://arxiv.org/html/2607.27282v2)，[Anal. Math. DOI](https://doi.org/10.1007/s10476-026-00191-z)）已总结 Pintz 通过广义奇异级数（式6.4–6.7）将主要异常贡献限制在导子除 N 的有界倍数、乘积导子较小的准对角零点对。主代理查过原文，故不把这种准对角思想或因子化机制声称为文献首创。这里的内容是针对此项目固定临界修复的第一圈小弧和对数宽度，得到了具体幂次预算 \(7/9\)、精确截断壳系数和逐素数赋值判据，以及与项目昨天 \(5/6\) 门槛的关系。

最重要的边界是：**即便整第一圈可剥离，也不是全部小弧。** 剩的低乘积导子、高共同目标公因数的坏对的有号和仍未取得通用逐点负尾；已知奇实特征在 q|N 情况下的自配对能有负号，不能用正定性跳过。更远噪声/较大分母、其他角区、以及恢复真实 Goldbach 的完整误差一致性也须另行处理。

下一步有价值的方向是把核心坏对的有限厚窗 Beta/Gamma 积分做精确近似，研究同/反高度以及共轭特征的真实符号，与 Pintz 的广义奇异级数有号二次项直接比照。应当先验证现有结果能否已覆盖，不把旧准对角结果重新冠名。

本轮为解析手证，经两条路线及主代理核查。原代理新提出的 Lean 源码在云环境重置期间未确认实际编译，不计入验证。主代理恢复官方 Lean 4.19.0 后独立编写并实际编译了 **5 条** 一般自然数代数关系（共同公因数上界、乘积导子阈值、局部幂次关系及两个高因子推论），无 sorryAx。源码 LocalKernelScale.lean 和完整退出码/公理回执随包；并非 Gauss 或零密度分析定理的形式化。前一轮已有的 13 条编译回执及原晨间 152 条另见原存档。本合并稿是依据已复核完整数学推导重新整理，后续工作可直接从式 (5.1)–(6.1) 开始。


## 8. 严格有限交叉验证：分素数 Gauss 核与 CRT 三相位

`exact_local_gauss.py` 以整数多项式模分圆多项式 \(\Phi_m\) 进行严格等式检查，不调用浮点近似比较。对 \(q=3,9,27,5,25,7,4,8,16\) 的全部单位群特征和全部剩余频率，按真实导子计算 Gauss 和，再用 \(\tau\bar\tau\) 的整数多项式剩余同时检验精确零值和模平方公式，共 **1276 项实际通过**。此外对五个共享/独占导子组合（含 9 的非平凡共享导子以及 8 的二次特征），在合数模下精确核对式 (5.1) 的 CRT 三相位抵消，另 **112 项实际通过**。所有输入、检查计数及实际 JSON 输出存于同包。这是有限代数证据，不能代替一般 Gauss 和证明，它也不测量真实零点尾。

