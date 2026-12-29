# 第十四轮｜取消对数对角的谱交叉窗与增长移位的明确瓶颈

**强哥德巴赫仍未证明。** 采用已由外部多重机器检查的 Dirichlet GRH，未宣称自行重证或完成人工数学审稿。第十三轮过渡后，集中研究临界线的实际异根有号相关与增长移位的算术障碍。未新增 Lean 编译。

## A14｜左右镜像窗消掉大对角，精确负 Gamma 常数

[完整证明](A14-gamma-diagonal/CROSS_WINDOW_GAMMA_DIAGONAL.md)，[核验脚本](A14-gamma-diagonal/verify.mjs)。

取 \(f,g\ge0\) 光滑分别在 \((1/3,1/2)\)、\((1/2,2/3)\)，\(g(v)=f(1-v)\)，归一化中心有号目标
\[
G_{fg}(N)=N^{-1}\sum_{n+m=N,(nm,N)=1}\Lambda(n)\Lambda(m)f(n/N)g(m/N).
\]
奇χ投影在不交支集上精确为 \(-G_{fg}\)，无 \(\log N\) 级算术对角主项。令 \(Z_{\chi,f}\) 为标准 GRH 平滑零和，奇平均交叉 \(C^-_{fg}=2\sum_{\chi\ {\rm odd}}Z_f\overline{Z_g}/\varphi(N)\)。

**Weil 显式公式的负对角：** 每个 primitive nonprincipal 诱导χ，取同一个索引零点的 diagonal（重复 ordinate 但不同索引仍留在 off-index）。用 log u 变量相交核 k(v) 的 Fourier 归一化，支集严格在 \((-\log 2,0)\)，故 \(k(0)=k(\pm\log p^n)=0\)。导子项与全部素数幂项严格消失，只剩 Gamma：
\[
D_1=-\kappa_o,\quad D_0=-\kappa_e,\qquad
\kappa_o=\iint_{u<v} f(u)g(v)\frac{u}{v^2-u^2}du\,dv,\quad
\kappa_e=\iint_{u<v}f(u)g(v)\frac{v}{v^2-u^2}du\,dv.
\]
奇/偶分别成立，主χ另处理；复χ无需单个函数的零点共轭对称。主审核 contour、Fourier \(1/(2\pi)\) 和 \(\psi\) 积分的符号、因子与支集。令 \(O^-\) 为同一原始L函数的 distinct-index（含同ordinate不同索引）奇χ交叉平均，则
\[
 G_{fg}(N)=\kappa_o-\Re O^-(N)+O(N^{-1/2}\log^2N).
\]
若 f=1 在 \([11/32,15/32]\)、支持 \([27/80,19/40]\)，g镜像，严格有 \(\kappa_o\ge11/640\)。因此实际截断高导子/低高度异索引平均 \(\Re O^-_{\rm high,H}\le11/1280\) 对所有充分大偶数是明确充分条件。A13 任意log截断精度适用；若只要 gap \(N^{-\eta}\)（0<η<1/2），可保留 \(r>N^{1-\delta}\)（η<δ<1）, \(|\gamma|\le N^c\)，省略项及素数幂误差 \(o(N^{-\eta})\)，得到 \(\gg N^{1-\eta}/\log^2 N\) 真中央配对。**尚未证明异索引上界。** 新内容是移除大的对角并精确定位 Gamma 常数，不是简单命名 Goldbach 误差。

奇偶和差：偶非主平均 \(O^+\) 保持 \(2/\varphi(N)\) 归一化，主χ精确按 \(2NI_fI_g/\varphi(N)\) 渐近去除。于是
\[
\begin{aligned}
\Re(O^-+O^+)&=\kappa_o+\kappa_e-2NI_fI_g/\varphi(N)+o(1),\\
\Re(O^--O^+)&=\kappa_o-\kappa_e+2NI_fI_g/\varphi(N)-2G_{fg}(N)+o(1).
\end{aligned}
\]
全字符总和不含 Goldbach 信息；奇相对偶的有号差才关键。因为 \(\kappa_e-\kappa_o\le1.5I_fI_g,\ N/\varphi(N)\ge2\)（N偶），若待证比较 \(\Re(O^--O^+)\le o(1)\) 对每个N成立，则 \(G_{fg}\ge1.25 I_fI_g-o(1)>0\)。

几何 sharp bound：\(\kappa_o\le\frac\pi2\|f\|_2\|g\|_2\)，常数是固定平滑窗族中的上确界（非单窗达到）。核分为半个 Carleman \(1/(x+y)\) 与非奇异负部分，Schur 权 \(x^{-1/2}\) 得 π 范数；\(x^{-1/2}\) 的截断 log 坐标极限由 \((2\cosh(s/2))^{-1}\) 实现。每个窗须在 N→∞ 前固定。代理4721精确有限核验，不替代理论证明。

文献范围：q-aspect Chandee–Lee–Liu–Radziwiłł（1211.6725）混合不同模数，精度仍涉及 full logarithmic moment，不能把其 α≈1范围直接当固定 N 奇偶差的加性界；Gou–Wang–Xu（[arXiv:2611.18825v1](https://arxiv.org/html/2611.18825v1)）在 GRH + uniform primitive Dirichlet Ratios 额外假设下从两种 untwisted ratios 用函数方程提 parity 并解决 Goldbach；该条件未证且不等同于本方对角恒等式。

## B14｜2026 新文献的增长移位范围与 GRH 均方强化

[独立审计与推导](../14-shift-uniformity-audit/B14/B14-shift-audit-and-GRH-zh.md)。

OpenAI 固定 affine 两点 Chowla、Lü–Wang–Wu ([2610.20242v2](https://arxiv.org/pdf/2610.20242v2)，Remark3 仅说增长正 shift 可望在 Quasi-RH推广)、Lichtman ([2611.28392](https://arxiv.org/abs/2611.28392)) 及 Hughes ([2612.15815v1](https://arxiv.org/pdf/2612.15815v1)) 的已述定理不是 \(N-p\) 的负斜率反射加增长模数。直接共同仿射重参数不能把两个相反斜率变为同号，μ非模N周期。固定 shift→随 N 增长、固定 q→近平方根 q 需要另证。若未来一致反射每素r的Λ−μ误差达到 \((N/r)L^{-1/2+\eta}\)（0<η<1/2），B10 该子层经素r倒数和就可到 \(o(N/L)\)，但其他层仍需控制。

具体图方法缺口：Hughes Lemma31 的整行列式 ν 正规化代数对增长 ν 仍精确，两处估计可局部修补（头部单位、放大 primes 避 ν、模ν条件避免大窗数）；Lemma32 的路径坐标 \(z_1\) 与根等距分布导数却随 |ν| 放大，固定ν误差不再够。根依赖整剪切 \(\tilde z_1=z_1-\lfloor \nu c/u\rfloor z_2\) 可恢复小坐标，须重新证明联合模逆分布与逐路径单位掩码；这是明确可检验的新模块，尚未证整图有号迹。

B13 的完整 \(\mathcal E_\alpha\) 均方在真正外部 Dirichlet GRH 下可用 Baker–Harman 一致 μ 指数和 \(O_\epsilon(z^{3/4+\epsilon})\) 进一步强化（[Zhang 2204.04613v2 Lemma2.2](https://arxiv.org/pdf/2204.04613v2) 明确有理逼近式）。共素 smooth 因子和 \(e^{O(\sqrt L)}=X^{o(1)}\)，d|k 的 div Fourier sup \(X^{7/8+\epsilon}/d\)，中心 \(X^{3/4+\epsilon}/\varphi(d)\)；树层绝对质量 \(X^{1+\epsilon}/\varphi(d)\)，结合 Parseval/加权Cauchy 得
\[
 \sum_{X<N\le2X}|\mathcal E_\alpha(N)|^2\ll_{\epsilon,D}X^{23/8+\epsilon}, \qquad
 \#\{N:|\mathcal E_\alpha(N)|>N/\log^H N\}
 \ll_{H,\epsilon,D}X^{7/8+\epsilon}.
\]
只提升我方指定余项的均方节约，不声称优于经典 Goldbach 例外集或控制极端单 N。

## 下一轮

A15 查 Gou–Wang–Xu 现有 ratios 条件能否在交叉窗目标上真正减弱，特别是函数方程 parity inverse 的指数放大、Mellin窗及加性精度。B15 攻增长ν的正规化模逆联合分布与真实单位 path masks，不将 root-level 分布冒充整图。所有新结果仍需外部专家优先权核查。 
