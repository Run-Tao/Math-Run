# 第七轮最终独立审稿：截断符号障碍、多尺度反射能量、负尾集合边界

日期 2026-12-29。审阅 root 的 cutoff-sign-obstruction.md、alt 的多尺度统一截断/慢增截断结果，以及 phase 的 round4/coherent-negative-ap-obstruction.md。基础 CRT、BV、真实谱–物理核比较及全窗 Taylor 已在此前独立报告逐项审核；本附录独立核查新增论证，不把旧的条件结果改称无条件。三类结论均未证明 Goldbach，且不作发表优先权主张。

## 1. 普适截断符号障碍：通过

记 $N$ 为趋向无穷的偶整数，$G=N\mathfrak S(N)\gg N$。对 $n,m>0,\ n+m=N$ 作反射卷积。假设实值（可随 $N$ 变化）$P$ 满足 $\|P\|_\infty\le N^{o(1)}$、$P(p)=0$ 对所有真素数 $p>B$、$B\le N^{1-\delta}$（固定 $\delta>0$），且 $P*\Lambda=G+o(G)$。取 $V(p)=\log p$ 对 $p>B$ 真素数、其余零；$E=\Lambda-V$。在正整数 $<N$ 的域内 $\#\operatorname{supp}E\ll B+\sqrt N\log N$，$\|E\|_\infty\le\log N$。任意 $A$ 的 sup 范数为 $N^{o(1)}$ 时
$$
|(A*E)(N)|\le N^{o(1)}(B+\sqrt N\log N)\log N=o(N).
$$
故 $P*V=G+o(G)$；再去掉 $P$ 的自变量 $n$ 上的真素数和严格素数幂，前者 $p>B$ 为零，其余同样由稀疏性估 $o(N)$。在剩余的 $\Lambda(n)=0,\ m>B$ 真素数子集上，$L=\Lambda-P$ 满足 $L^-(n)=\max(P(n),0)\ge P(n)$，$L^+(m)=\log m$。即使 $P(n)$ 本身负，此不等式方向仍正确。因此
$$
L^-*L^+\ge G+o(G),\qquad
L*L=L^+*L^++L^-*L^--2L^-*L^+.
$$
这是绝对负正质量的**下界**而非签名尾的下界。若所求 $L*L\ge-(1-\varepsilon)G$，则同号质量至少 $(1+\varepsilon-o(1))G$；仅尝试直接证明负正项 $o(G)$ 在此假设族内不可能。

额外假设 $P*P=G+o(G)$ 时，令 $U=E-P$，因 $L=V+U$，
$$
V*U=-G+o(G),\quad U*U=G+o(G),\quad L*L=V*V-G+o(G).
$$
三块符号正确；计算可对任何给出的 $P$ 核验。这个公式准确反映已知主项彼此抵消，真素数–真素数的卷积 $V*V$ 没有被估计，**不是** sieve 理论的普适不可能性定理。若权函数域改成 $2\le n\le N-2$，该域仍反射不变，上述稀疏误差同样适用。

## 2. 多尺度截断的 rank-one 主项：通过，须固定参数并选择 BV 水平

令 $L_N=\log N$。固定 $0<\eta<1/2,\ D\ge0$，选 $A>2D+5$，再取固定 $K\ge\max(D+3,K_{\rm BV}(A))$。对任意有限数量的截断 $N^\eta\le B_i\le\sqrt N/L_N^K$ 及实系数 $w_i$，仅要求 $\sum_i|w_i|\le L_N^D$；截断、权、个数可随 $N$ 改变。定义
$$
P_i(n)=-\sum_{d\mid n,d\le B_i}\mu(d)\log d,\qquad P=\sum_iw_i P_i,\qquad t=\sum_iw_i.
$$
不同截断的交叉主项不是从对角式求导或默认，而要直接展开：
$$
(P_i*P_j)(N)=N\sum_{r\le\min(B_i,B_j)}{\mu^2(r)h_N(r)\over r^2}T_i(r)T_j(r)+O(NL_N^{2-2K}),
$$
其中 $h_N(r)=\prod_{p\mid r}(p1_{p\mid N}-1)$，$T_i(r)=\sum_{a\le B_i/r,(a,r)=1}\mu(a)\log(ra)/a$。恒等式来自平方自由 $g$ 上 $g1_{g\mid N}=\sum_{r\mid g}h_N(r)$。CRT 每项计数误差 $O(1)$，乘上两 log 权并求 $B_iB_j$ 项得所写误差；若卷积域去掉 1 和 $N-1$，$P_i(1)=0$ 故精确不影响总式。实值权交叉并无共轭符号。

选 $R=N^{\eta/2}$（取整不影响），$r\le R$ 时 $Y_i=B_i/r\ge N^{\eta/2}\ge r$，因此第三轮已证的屏蔽 Möbius 导数尾对两个独立 $Y_i,Y_j$ 同时一致：
$$
T_i(r)=-r/\varphi(r)+O(\exp(-b_\eta\sqrt{\log N})).
$$
log r 因子仅是多项式对数损失。乘上小 r 权总和 $\sum (r,N)/r^2\ll N/\varphi(N)\ll\log\log(3N)$，不会错误乘上 $\tau(N)$ 破坏指数对数节省。大 r 有限尾用 $|T_i|\ll L_N^2$、$|h_N(r)|\le(r,N)$；由 $\sum_{r>R}(r,N)/r^2\ll\tau(N)/R$ 得幂节省。无限尾 $r/\varphi(r)\ll\log\log(3r)$ 一样可吸收任意小幂。于是均匀主项为
$$
N\prod_p(1+h_N(p)/(p-1)^2)=G,\qquad
P_i*P_j=G+O(NL_N^{2-2K}+Ne^{-b_\eta\sqrt{\log N}}).
$$
$\mathfrak S(N)$ 局部因子正确。第二种混合式用真正的 BV，不能援用跨平方根 CRT 替代。BV 对 $B_i\le\sqrt N/L_N^K$ 一致，乘 $\log d$ 至多 $L_N$，既约类误差 $O_A(N L_N^{1-A})$。非既约类只能出现单个素数的幂，其总 $\Lambda$ 权至多 $\log N$ 每 d；故 $O(B_iL_N^2)\le O(\sqrt N L_N^2)$；去掉内和端点亦如此。对 $(d,N)=1$ 的 $\mu(d)\log d/\varphi(d)$ 主项，第三轮 $b_N$ Euler 卷积补齐仅需 $B_i\ge N^\eta$，保持 $e^{-b_\eta\sqrt{\log N}}$。精确
$$
P_i*\Lambda=G+O_A(N L_N^{1-A}+\sqrt N L_N^2+Ne^{-b_\eta\sqrt{\log N}}).
$$
乘权误差最多分别 $(\sum |w_i|)^2\le L_N^{2D}$、$\sum|w_i|\le L_N^D$，按上述 A,K 选择都为 $o(N)$，甚至有任意指定固定对数节省（须相应重选 A,K）；不能固定一个 K 之后对任意 A 许诺 BV。结论
$$
P*P=t^2 G+o(N),\quad P*\Lambda=tG+o(N),\quad
L*L=R_\Lambda+(t^2-2t)G+o(N).
$$
$P(p)=0$ 当 $p>B_{\max}$；$\|P\|_\infty\ll L_N^{D+1}\tau(n)=N^{o(1)}$，故稀疏支集的普通内积与反射内积余项均为 $o(N)$。适用第1节的推广 $L^-*L^+\ge tG+o(N)$（$t>0$ 才是有效信息）；$V*U=-tG+o(N),\ U*U=t^2G+o(N)$。这里 rank-one 指**主项矩阵**全 1，绝非有限样本矩阵精确 rank 1，更非整个真 $\Lambda$ 的相关矩阵退化。

## 3. 反射奇能量及半素数数值常数：通过，并可加强系数一倍

取反射保持的域 $\{2,\dots,N-2\}$，$Jf(n)=f(N-n)$，普通实内积 $\langle f,g\rangle$；$f_e=(f+Jf)/2,\ f_o=(f-Jf)/2$。$J$ 自伴、等距且平方为恒等。因此
$$
\langle P_e,\Lambda_e\rangle=\tfrac12(\langle P,\Lambda\rangle+P*\Lambda),\
\langle P_o,\Lambda_o\rangle=\tfrac12(\langle P,\Lambda\rangle-P*\Lambda).
$$
普通内积仅 $P$ 不为零的少量小素数和严格幂有贡献，$\langle P,\Lambda\rangle=o(N)$，于是
$$
\|L_o\|^2=\|\Lambda_o\|^2+\|P_o\|^2+tG+o(N),\
\|L_e\|^2=\|\Lambda_e\|^2+\|P_e\|^2-tG+o(N).
$$
对 t=1 或固定正 t，“奇能量增加”成立；一般 t<0 或趋零时表达式正确，但不能宣称必然增加。

为取得基线 $\|\Lambda_o\|^2\sim\frac12N\log N$，**必须同时用** PNT $\|\Lambda\|^2\sim N\log N$ 和已知上界 sieve $R_\Lambda(N)\ll N\mathfrak S(N)=o(N\log N)$。PNT 或 Cauchy 单独不足以得到 latter。上界 sieve 见前 07 审稿的 Ford Thm 2.4，取所有奇素数 $p\le N^{1/4}$ 筛除 $0,N\bmod p$，CRT 每 d 误差 $\le 2^{\omega(d)}\le d$，上界 $\ll \mathfrak S(N)N/\log^2N$；任一小素数或严格幂贡献 $\ll N^{1/4}\log^2 N+\sqrt N\log^3N$。$\mathfrak S(N)\ll\log\log N$ 亦可由 Mertens 分割 $p\mid N$ 至 $p\le\log N$ 与其余（其余数目最多 $\log N/\log\log N$ 且每个 $1/p\le1/\log N$）得到。以上均无 Goldbach 下界输入。

固定 $\eta\in(0,1/2)$ 的半素数下界。对每个真素数 $q\le N^\eta$，取真素数 $p>B_{\max}$，并要求 $n=pq\in[2,N-2]$。$q\le B_i$、$p>B_i$ 令全部截断只留下 d=q 的非零项，故 $P(n)=t\log q$。由于 $p>B_{\max}\ge N^\eta\ge q$，不同 (p,q) 给出不同 n。原稿限 $p\in[N/(2q),(N-2)/q]$，PNT 支持其 $\frac12t^2$ 系数；**无需限 n 在后一半：** 可对完整 $B_{\max}<p\le(N-2)/q$ 求和。因为 $\eta<1/2$ 固定，$\pi(B_{\max})=o(\pi((N-2)/q))$ 对所有 q 一致，且 PNT 对 $(N-2)/q\gg N^{1-\eta}$ 一致，遂
$$
\begin{aligned}
\|P\|^2&\ge t^2\sum_{q\le N^\eta,\ q\ {\rm prime}}(\log q)^2[\pi((N-2)/q)-\pi(B_{\max})]\\
&=t^2N(1+o(1))\sum_{q\le N^\eta,\ q\ {\rm prime}}{(\log q)^2\over q(\log N-\log q)}.
\end{aligned}
$$
通过 Stieltjes 权 $\int {\log x\over x(\log N-\log x)}d\vartheta(x)$、PNT $\vartheta(x)=x+o(x)$、分部求和，最后的和式为
$$
\log N\int_0^\eta {u\over 1-u}\,du+o(\log N)
=\log N \big[-\eta-\log(1-\eta)\big]+o(\log N).
$$
统一性可先分割 $q\ge N^\epsilon$ 应用 PNT，再用 Chebyshev 对 $q<N^\epsilon$ 估 $O(\epsilon^2\log N)$，随 $\epsilon\downarrow0$，故并非把不一致 PNT 用在固定小 q。记 $c_\eta=-\eta-\log(1-\eta)>0$。
$$
\|P\|^2\ge t^2c_\eta N\log N(1+o(1)),\qquad
\|P_o\|^2=\tfrac12(\|P\|^2-P*P).
$$
当 t=1（归一化真实混合项），$P*P=G+o(N)=o(N\log N)$，故**加强版**
$$
\boxed{\ \|L_o\|^2\ \ge\ [\,\tfrac12+\tfrac12c_\eta+o(1)\,]N\log N.\ }
$$
原稿采用后一半区间给 $\frac12+c_\eta/4$ 亦通过。证明不依赖权数和权的符号，仅依赖总和 t 与 TV 界；t=0 时半素数下界平凡。它说固定正幂级的多尺度截断在普通二次范数的奇空间不能削弱残余，不排除通过有符号奇偶能量精确抵消，亦不能从能量下界推出 $L*L$ 的负值。

## 4. 慢增截断是必要限定：通过

固定正幂 $\eta$ 的额外常比例能量不能误称所有 cutoff 的障碍。设 $\ell=\log\log N$，$B_*= \exp(\ell^3)$（整数部分）。可仍取 $B_i\ge B_*$ 至 $\sqrt N/(\log N)^K$；统一主项证明中的 $R$ 改为 $B_*^{1/4}$、$\delta=1/\ell$，对大 r 不可再花 $\tau(N)$。准确 Rankin 界是
$$
\sum_{r\ge1}{(r,N)\over r^{2-\delta}}
=\zeta(2-\delta)\sum_{g\mid N}{\varphi(g)\over g^{2-\delta}}
\le \zeta(2-\delta)\prod_{p\mid N}(1-p^{-1+\delta})^{-1}
\ll \ell^C.
$$
$p\le(\log N)^2$ 有 $p^\delta\le e^2$，乘积取 log 由 Mertens 倒数素数和为 $O(\log\ell)$；较大 p 的个数 $\le \log N/\log 2$、每项 $\ll(\log N)^{-2+o(1)}$。故 $r>R$ 尾在乘上任意固定 $\log^D N$ 后仍有 $\exp(-c\ell^2)$ 衰减；无限尾中的 $(r/\varphi(r))^2$ 可用 $C\delta^{-2}r^{\delta/2}$ 粗吸收，仍有 Rankin 节省。小 r 满足 $r\le Y_i$、$Y_i=B_i/r\ge B_*^{3/4}$，Möbius 导数尾 $\exp(-b\sqrt{\log Y_i})\le\exp(-b'\ell^{3/2})$ 胜于任何固定 $\log^{-A}N$，包括所有权的 TV 损失。$b_N$ 的绝对 Rankin 范数也以同一素因子分割 $\ll\ell^C$；$k>\sqrt{B_i}$ 尾 $\ll\ell^C\exp(-\ell^2/2)$。故无需固定正指数下限，BV/CRT 混合主项仍有效。

对单个 $B=B_*$，展开普通平方用正绝对权上界（不必任何 prime-pair 信息）：
$$
\|P_B\|^2 \le N(\log B)^2\sum_{d,e\le B}{1\over[d,e]}\ll N(\log B)^5=N\ell^{15}=o(N\log N).
$$
其中 $[d,e]^{-1}=(d,e)/(de)$，设 $g=(d,e)$，忽略剩余互素约束，和 $\ll\sum_{g\le B}g^{-1}(1+\log(B/g))^2=O((\log(2B))^3)$。因而 t=1 的普适奇能量增加项 $G$ 以及普适负正质量下界仍在，但**额外固定比例**的半素数质量不再由这一论证强制；这是有用的精确边界，不是矛盾。

## 5. 高径谱异常集合 d-步边界（phase 最新稿）：通过

沿用之前已逐式审核的真实谱 U16 转移、端点加强以及 full-window Taylor。固定 $0<a<1/4,\ 2a\le\tau<1/2$，$Q_N=\lfloor N^a\rfloor,\eta_N=cN^{-\tau}$，$X\le N\le2X$，$Q_-=\lfloor X^a\rfloor,\eta_-=c(2X)^{-\tau}$。c 足够小，整个 dyadic 参数范围所有孔支撑不交。令 $U$ 为剔除 $q\le Q_-$ 孔核后安全区域，$B_0=fW_0$ 固定光滑窗（不必本身 cardinal），共同 $S_X=\sum_n\Lambda(n)V(n/X)e^{in\alpha}$，$V=1$ 于 [0,3]，支于 [0,4]。

对于 $E$ 整数有限集合与 $1\le d\le Q_-$，$V_d(E)=\sum_n|1_E(n+d)-1_E(n)|$ 等于每条最大 d-步连续段计两端。Fourier 差分恒等式正确：
$$
(1-e^{id\alpha})\sum_{N\in E}e^{-iN\alpha}
=\sum_n(1_E(n)-1_E(n+d))e^{-in\alpha}.
$$
交实区间 $I$ 后每段仍至多一段，$V_d(E\cap I)\le V_d(E)$。对各段加权 $(X/N)^j$，Abel 分部与单调性-有界性保证代价只 $O(V_d(E)/|1-e^{id\alpha}|)$；这不是直接删掉随 N 变化的权。基底完整窗 $A_{Q_-,1}$、$q>Q_-$ 的新增孔和参数 FTC 项使用相同核界。

具体核对参数选择：$v_N=\eta_N/\eta_-$ 单调不增，而 $Q_N$ 单调不减。对固定 $q,v$，采样项 $N$ 要满足 $Q_N\ge q$ 及 $v_N\ge v$，即后缀与前缀的交，仍然是**一个区间**，故上式可用于每个 q 和 v（不是任意散点集合的错估）。基底完整窗的全部阶导数在 $q\le Q_-$ 平顶核内恒零；新增 $q>Q_-$ 的孔族互不交且支于 U；$\partial_v$ 只在各窗过渡带，其全部固定阶 $\alpha$ 导数依然如此，非嵌套别名不会制造不同 q 重叠。$\alpha^r$ 乘于周期化之前的固定紧支范围，因而有界。对 j 阶、$D=j+r\le2j$，对应系数及 $\partial_v$ 的范数逐点求 q 绝对和仅 $O(X^{-j}\eta_-^{-D})\le O((X\eta_-^2)^{-j})$，不付 $Q^2$。全 Taylor 保持外乘真实 $(X/N)^j$；选 J 使 $X r_X^J\ll1$，$r_X=(X\eta_-^2)^{-1}=o(1)$，余项 $\ll Xr_X^J\log^2X$ 吸收，其余真实谱误差 $O(X^\tau\log^2 X+X^{77/130+\varepsilon})=o(X)$（$2a\le\tau$，取固定小 $\varepsilon$）。真实 $\beta$ 被保留，Fourier 变号 −α 与原公式一致。

因此
$$
\left|\sum_{N\in E}Z_f(N)\right|
\ll V_d(E)J_d(X)+|E|\,o(X),\
J_d(X)={1\over2\pi}\int_U {|S_X(\alpha)|^2\over |1-e^{id\alpha}|}\,d\alpha.
$$
$o(X)$ 一致于 d,E。$Z_f$ 由共轭对称为实数，若每个 $N\in E$ 都 $\le-c_1X$（固定 $c_1>0$），则 $V_d(E)J_d\gg c_1X|E|$。仅在存在长 d-段时有力，不排除孤立异常。

无条件 J_d：任意 $2\pi r/d$ 既约分母 $\le d\le Q_-$，所以 $\alpha\in U$ 到最近角中心距离 $|\beta|\ge\eta_-/2$ 且 $\le\pi/d$，$|1-e^{id\alpha}|\gg d|\beta|$. Parseval 的粗界 $X\log^2X$ 足够；**可直接加强**为 $\sum_n\Lambda(n)^2V^2(n/X)\ll \log(4X)\psi(4X)\ll X\log X$（Chebyshev/PNT），故 $J_d\ll X\log X/(d\eta_-)$. 当固定 f 别名支集远离 d 分母中心时，核分母有固定正下界，$J_d$ 限域版 $\ll X\log X$。

在 conductor 整除 d 的本原 Dirichlet L 函数 GRH 条件下，按最近中心的既约分母 q 分组，确有 $q\mid d$、每 q 有 $\varphi(q)$ 个中心；$T_X(\beta)=\int_0^\infty V(x/X)e^{i\beta x}dx\ll\min(X,|\beta|^{-1})$，主项系数 $\mu(q)/\varphi(q)$。平方主项给
$$
O\left(d^{-1}\eta_-^{-2}\sum_{q\mid d}{\mu(q)^2\over\varphi(q)}\right)
=O(\eta_-^{-2})\ll X,
$$
使用 $\tau(d)\le d$。$|\beta|\ge1$ 仅对 d≤3 可能出现，正弦分母常量下界，直接 Parseval。剩余 $H\le|\beta|\le2H$ 的壳（限制在 $|\beta|\le1$）以 $H^{-1}$ 乘原稿 (8) 的均方，$XH\gg1$，产生 $O(qX\log^3(2qX))$。原 (8) 的常数已独立核查对 q≤X 和切断上限 H≤1 一致；此处 V 支于 [0,4]、低 x 平滑截断只更换固定常数。在此不能把固定 q 的结果悄悄套到增长 q，现有一致定理恰好适用。对 O(log X) 个壳求和且 $d^{-1}\sum_{q\mid d}q=\sum_{r\mid d}1/r\le1+\log d$，得到条件 $J_d\ll X\log^5X$。d=1,2 的本原特征全是 ζ，RH 足够；不声称 RH 已证明。

固定 d 的 far/near 分割取 $\chi_d$ 平滑偶 2π 周期函数，等于1于各 $2\pi r/d$ 的固定小邻域。远离部分 $f(1-\chi_d)W_0$ 的别名支集确实远离所有极点，任何普通导数、q 差、v 导数都不会在原支持外凭空造非零。因此 far 的全部 signed dual 控制定理无条件，只剩有限中心周围的 near 局部能量；d=1 high radial f 离0且 W0 支严格在 $(-2\pi,2\pi)$ 内足以排除别名零，d=2 仍可能有 ±π 外圈。增长 d 时邻域不可保持固定，不能沿用这些常数，所以条件增长 d 结果确实从上面的 (8) 来。这是局部一变量算术风险条件，并非将原二元 Goldbach 重新命名。所有结论只针对所指高径真实零点统计量，不推出真 Goldbach 例外集计数、逐点不存在异常、或未知异常传播。

## 6. 文献边界与最终意见

此次进一步浏览的相关原始或作者自述资料：
- Goldston–Yıldırım，[Higher correlations of divisor sums related to primes I](https://arxiv.org/abs/math/0111212)，研究 $\Lambda_R$ 这类截断除数和的相关及真 $\Lambda$ 混合相关。
- Goldston–Yıldırım，[Higher correlations … II](https://arxiv.org/abs/math/0412366)，不同截断近似与 Selberg 型平方范数。
- Coppola–Laporta，[On the correlations, Selberg integral and symmetry of sieve functions in short intervals, III](https://arxiv.org/abs/1003.0302)，sieve function 的 Kloosterman 分数双线性相关方法；本轮在平方根以下本无需 BC。
- Terence Tao，[A general parity problem obstruction](https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/)（作者明确讨论偶 Goldbach 的线性形式 n,N−n）。它说明本轮不能将符号障碍包装成首个 sieve parity 障碍。二者不完全相同：这里对实际真 $\Lambda$ 与有符号截断 P 推导具体反射质量，并未设立模拟 sieve 数据。
- Kevin Ford，[Sieve methods lecture notes, Thm 2.4](https://ford126.web.illinois.edu/sieve2023.pdf#page=18)，已在第 07 审稿逐字核对的上界 sieve 来源。

本附录通过的证明全部为真实数学上的递推、误差累积或必要条件（注明 GRH 的部分除外）；强制半素数能量常数可比原证加强一倍，但它尤其不是新真素数下界。rank-one、odd-energy 与 cutoff 符号恒等式的特别表述可作为后续文献比较对象；未穷尽已发表定理，不能承诺发表新颖性。核心仍缺一个具有点态、相位敏感性或真正奇偶信息的单边引理，控制 signed 残余而不将其当作非负量。此夜审稿到此封存。


## 7. 最后附加：smooth-triple-tail 符号分类与小最小素因子预算（通过）

根稿 smooth-triple-tail.md 取固定 K>1、$B=\sqrt N/(\log N)^K$，$n=pqr>B$，三素数互异且 $p<q<r\le B$。令 k 为 pq、pr、qr 中 ≤B 的数量。由于 n>B 本身不在截断内，$P_B(n)=\log(pqr)$ 减去所有入截断的两因子 log，$L(n)=-P_B(n)$。k=0,1,2,3 分别是 $-\log n,-\log r,+\log p,+\log n$（k=2 必 pq、pr 两项）。对 $m=N-n>B$ 真素数 $L(m)=\log m$. k=1 必 pq≤B，乘 r≤B 得 n≤B²，唯一质因数分解使每个 n 至多计一次，因此绝对量≤$B²\log²N=o(G)$，K>1 必须保留。

k=0 与 $p\le N^\varepsilon,\ 0<\varepsilon\le1/4$：从 pq>B 及 $pq^2<pqr<N$ 得 $B/p<q<\sqrt{N/p}$，因此 $Y=N/(pq)\ge\sqrt{N/p}\ge N^{3/8}$。在 **原始合法范围** $p,q\le B$ 中，若 $(pq,N)>1$ 且 m 真素数，则 m 必整除 pq，故 m≤B 被排除；在处理此限制后才可把后面的非负外层求和扩展到完整 q 区间。固定 a=pq 且 $(a,N)=1$，对 r 与 N−ar 使用二元上界筛，根数在素数 ℓ|aN 时为1，否则2（ℓ=2 此 N 偶亦为1）；$g(\ell)\le\min(2/3,2/\ell)$ 一致。Ford Thm2.4 的统一常数适用：$z=Y^{1/4}<B$，CRT 余数 $\sum_{d\le z}|r_d|\ll z^2=Y^{1/2}$，任一素值≤z 的例外 O(z)，皆吸收入 $Y/\log²Y$。局部因子乘积同比 $\mathfrak S(N)$ 至多 $C a/\varphi(a)$，由额外 p|a 的 $(p-1)/(p-2)$ 和与 p/(p−1) 的收敛比；不用假定固定线性形式常数可用于增长系数。遂 admissible r 数量 $\ll \mathfrak S(N)N/(\varphi(pq)\log² N)$ 一致（$\log Y\ge(3/8)\log N$）。乘两 log 绝对权，得到
$$
\ll G\sum_{p\le N^\varepsilon,\ {\rm prime}}{1\over p-1}
\sum_{B/p<q<\sqrt{N/p},\ {\rm prime}}{1\over q-1}.
$$
设 $x=B/p,\ y=\sqrt{N/p}$，$\log x\ge(1/4-o(1))\log N$，$\log(y/x)=\frac12\log p+K\log\log N$。Chebyshev $\pi(t)\ll t/\log t$ 分部求和给内层 $\ll(1+\log(y/x))/\log x$，不需短区间 PNT。非空时 $\sum_{p\le N^\varepsilon}\log p/(p-1)\ll \varepsilon\log N$，$\sum_{p\le N^\varepsilon}1/(p-1)\ll\log\log N$，常数对 $0<\varepsilon\le1/4$ 统一（若 $N^\varepsilon<2$ 空和）。最终
$$
\ll_K [\varepsilon+(\log\log N)^2/\log N]G.
$$
k1 与 k0 小 p 的负正预算均通过，但没有 k0 的 p>N^ε、重复素因子、其他 ω、非真素数正端点等总负尾估计，故不能声称绝对负尾已小于临界 G。它也不与第1节总绝对负正下界矛盾。


## 8. 真正的替换 cutoff 后，可绝对移除所有 smooth 端点（通过）

根稿 subpower-smooth-elimination.md。取 $\ell=\log\log N,\ B=\lfloor e^{\ell^3}\rfloor$。第4节已审的 norm $\|P_B\|^2\ll N(\log B)^5=o(N\log N)$ 与 $\|\Lambda\|^2\ll N\log N$ 给 $\|L\|^2\ll N\log N$。此处不借助任何 Goldbach 相关性。固定 $0<c<1$、$\sigma=1-c/\ell^2\ge3/4$（充分大 N），Rankin 对 B-smooth 数给
$$
\sum_{n\le N,P^+(n)\le B}\tau(n)^2\le N^\sigma\prod_{p\le B}\sum_{k\ge0}(k+1)^2p^{-k\sigma}.
$$
$\tau^2$ 乘性无问题且 $\sum_{k\ge0}(k+1)^2 x^k=(1+x)/(1-x)^3$；$0\le x\le2^{-3/4}<1$ 时该因子的 log 至多 Cx。故
$$
\log\prod_{p\le B}\sum_{k\ge0}(k+1)^2p^{-k\sigma}
\ll B^{c/\ell^2}\sum_{p\le B}p^{-1}\ll e^{c\ell}\log\ell
=o(e^\ell/\ell^2).
$$
这里 $e^\ell=\log N$，比值 $\ell^2\log\ell\,e^{-(1-c)\ell}\to0$，所以**固定** c<1 确保节省。$N^\sigma=N\exp(-c\log N/\ell^2)$，合计至多 $N\exp(-\frac c2\log N/\ell^2)$。$|L(n)|\le\log N+\log B\,\tau(n)\le2\log N\,\tau(n)$，所花 log²N 正确吸收（其对数 O(ℓ) 小于 $\log N/\ell^2$），于是
$$
\sum_{n\le N,\ P^+(n)\le B}|L(n)|^2\ll N\exp(-c'\log N/\ell^2).
$$
对固定 N 的反射相关 Cauchy–Schwarz，第二个 $\ell^2$ 范数是 $\|L\|^2\ll N\log N$，不需对 N 取平均；所以对任意固定 A
$$
\sum_{n+m=N,\ P^+(n)\le B}|L(n)L(m)|\ll_A N(\log N)^{-A}.
$$
交换端点亦如此，故任一端点完全 B-smooth 的**整个** signed/absolute 类均可删去。与平方根级的数值实验不是同一 cutoff，不可声称已经在原来的 cutoff 下控制那些项，也不称该结果超越经典 smooth number 理论。

对于剩余精确结构：若 n 的所有素因子>B，则 $P_B(n)=0$，$L(n)=\Lambda(n)$；其中真合数只有严格素数幂可非零。严格素数幂的一侧也可绝对删除：它们总数 $O(\sqrt N\log N)$、$\|L\|_\infty\le N^{o(1)}$，故全部反射贡献 $\le N^{1/2+o(1)}$. 对 mixed n=ab，a>1 为 n 的完整 ≤B 素因子各次幂之积，b>1 为 B-rough 部分，因 b 的任一非平凡除子>B，截断内 n 的所有除子恰是 a 的 ≤B 除子，$P_B(n)=P_B(a)$，而 mixed n 非素数幂，即 $L(n)=-P_B(a)$. 若 a≤B，完整 divisor identity 给 $-\Lambda(a)$；此时负值只在 a 是素数幂才出现。若 a>B，真正的截断符号仍在，不可从 a “smooth” 推断 n smooth，故不能误用已删的 smooth 估计。最终除真实大素数外，剩余 mixed ab（两侧均可）正是非平凡 signed 难项。第1节普适 $L^-*L^+\ge(1-o(1))G$ 强制该难项仍携带 G 级反号质量；没有逐点净下界。

以上补充已经独立审核，至此封存本轮。

