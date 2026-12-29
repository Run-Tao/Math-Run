# B16：宏观位移的整格块谱压缩与均衡 minor-arc 图矩

2026-12-29｜路线 B，接 [B15](../../15-normalized-root/B15/B15-normalized-root-distribution-zh.md)。本稿以 Scott D. Hughes, [Two-point Chowla and multiplicative functions at shifted primes, arXiv:2612.15815v1](https://arxiv.org/pdf/2612.15815v1) 的 §4 Theorem 24 为黑盒（其证明的删 band 素数适用性见 §1），给出 §8 中 Lemma 32、(8.10)–(8.12) 的一个**增长位移、平衡、单位端点限制**版本。新方法不对有号路径逐项删去单位掩码，而是把整张算术图嵌入索引 \(|\nu|\) 的格子块的直和，用 Schatten 范数压缩，再对扩图做独立的 root 等距分布。原 trace 长度无需为 Bonferroni 缩短。

**范围警告：** 本文证明的是实际已指定的单位端点算术核的 raw–comparison 差的对数节约及其图矩；未证明独立的 comparison/major-arc 项小、Type I、全 Type II、点态 \(E_\alpha(N)\) 或 Goldbach；不声称优先权。本文引用的模型矩定理并不是本项目新证明的部分。

## 1. 明确定义与结论

令 \(X\to\infty,\ L=\log X,\ |\nu|\asymp X,\ \nu\in\mathbb Z\setminus\{0\}\)。只取 Hughes §8 的近平衡尺度：\(MN'\asymp X,\ M,N'=X^{1/2+o(1)}\)。用不同字母避免和算子混淆：
\[
 A_{\rm len}=d_0 YM,\quad B_{\rm len}=N',\quad
 W=[A_{\rm len},16A_{\rm len}]\times[B_{\rm len},2B_{\rm len}],\quad
 A_{\rm len}B_{\rm len}\asymp d_0YX.
\]
以下根计数暂简记长度为 \(A,B\)。所有一致性陈述在原参数的固定常数与统一 subpower 界内解释。

取原 §8 (U1)–(U5) 的 bands 与尺度：\(K=K_0\) 固定，\(J=\lfloor L^\kappa\rfloor,\ R=\lceil L^{\vartheta+2\kappa}\rceil,\ 2\vartheta+3\kappa<1,\ 0<\kappa<\vartheta\)。band 素数皆 \(f<p\le \exp(L^\vartheta),\ V_i=\sum_{p\in\mathcal P_i}1/p\asymp_c1\)。额外要求 \(p\nmid\nu\)。可从原 band 删除整除 \(\nu\) 的素数：每 band 所失 harmonic mass \(\ll L/(f\log f)=o(1)\)（固定 \(C_\flat>2,\ f\ge L^{C_\flat}\)），重算 \(V_i\)，仍有 U1/U4 的 \(\sum (pV_i)^{-1}=1,\ \sum (V_i(p+1))^{-1}\le1\)。在 Theorem24 的原证明中，换成这些子集不产生新假设：§5 的寄存器分解/Parseval frame 对任何有限素数集成立、Lemma25 范数靠上述总质量；§6 Lemma26 把守恒的共同 primes 固定，clean part 是扩大到整数 \(a,b\) 的 Fourier 核双边乘有界 \(Ym(a),Ym(b)\) 与限制支持的投影，删 primes 后仍有效，重复项用 \(\max_p(V_i(p+1))^{-1}\ll f^{-1}\)；§7 Lemma27 对剩余 primes 的加权 Schur 和只用质量 ≤1、\(V_i\gg1\) 和 goodness 中按同一删后 bands 定义的例外集质量及 spacing。这些均保持；(8.5) 的失败概率证明中所用整数乘积数的上界在删 primes 后不增。故同一证明给删后 bands 的 (4.5) 与 (8.5)。不是从某个 rooted diagonal 项的压缩单调性推导。

定义原物理单位图的 states \(s=(P,\mathcal G)\)：\(P=(u,v)^T\in W\cap\mathbb Z^2\), \((u,v)=1,\ (uv,\nu)=1\)，band list \(\mathcal G=(G_i)_{i=1}^K\) 各有 \(J+1\) 个相应 band 素数，皆整除 \(P_1\)。称 joined 当每 band 的两 list 交集大小为 \(J\)。\(D\) 为交集产品，\(b,a\) 为从首、末 list 分别去掉的 primes 产品，所以 \(Db=\prod \mathcal G,\ Da=\prod\mathcal G'\)。原核 \(\Psi_\nu\) 由 (4.1) 按 Lemma31(v) 写成（当 \(D\mid \det(P,Q),\ t=\det(P,Q)/D\)；否则零）：
\[
 \frac{d_0}{D}1_{d_0\le D<2d_0}\psi_0(a/Y)\psi_0(b/Y)
 \psi_1(-t/(\nu Y))
 \left[1_{t=\nu(a-b)}-
 \int_{\mathcal M_\nu}e(\theta(t-\nu(a-b)))d\theta\right],
\quad \mathcal M_\nu=\{\theta:-\nu\theta\in\mathcal M_1\}.
\]
定义 \(K\) 为 joined 时 \(\prod_i[V_i(J+1)]^{-1}\Psi_\nu\)、否则零；按方括号两项拆作 \(K_{\rm raw}-K_{\rm comp}\)。goodness 是原 §4 tests (4.3) 与其前一测试，用 \(r_P=-\nu c_P/P_1\bmod1,\ \det(P,(c_P,d_P)^T)=1\)，定义 \(\mathcal A=1_{\rm good}K1_{\rm good}\)。两项各自有 \(\nu\mid\det(P,Q)\) 的支持：raw 显然；comp 的积分区域按 \(1/|\nu|\) 平移不变，故对应 Fourier coefficient 非零须 \(\nu\mid t\)。\(C_*^2=\prod_i V_i^{-(J+1)}(J+1)!\) 是所有 states 的同一权，内积 \(C_*^2\sum_s f(s)\bar h(s)\)。

**结果。** 给定任意固定 \(E>0\)，按 Hughes p.35 对参数作足够大的固定选择（\(A_0>E+1,\ K_0\ge (2E+2)/\kappa,\ C_\flat\) 满足原要求），则
\[
 C_*^2\operatorname{tr}[(\mathcal A\mathcal A^*)^R]
 \ll A_{\rm len}B_{\rm len} L^{-2RE}. \tag{1}
\]
若任意单位图上的 F 满足 \(\|F\|_*^2\ll A_{\rm len}B_{\rm len}L^{2C}\), \(\sup|F|\le L^C\)（原 (8.3) 的 \(\alpha,\beta\) 所给 F 在这里的 (8.4) 仍成立，因为只减少支持），则
\[
 |\langle F,KF\rangle_*|\ll A_{\rm len}B_{\rm len}L^{2C-E}. \tag{2}
\]
常数与阈值与增长的 \(\nu\) 一致，不含 \(|\nu|^\epsilon\) 代价；可根据给定 E 选大固定参数。结论是对于**单位图**定义本身，不假设实际 prime–Möbius 筛分解已等价于此图。

## 2. 整格块扩图：权、局部线、goodness 完全兼容

令 \(n=|\nu|\)。每单位位置 \(P=(u,v)^T\) 唯一属于 \(\xi=u/v\bmod n\in(\mathbb Z/n)^*\) 的格子
\[
 \Lambda_\xi=\{(u,v)\in\mathbb Z^2:u\equiv\xi v\bmod n\},\qquad
 B_\xi=\begin{pmatrix}-\nu&\xi\\0&1\end{pmatrix}.
\]
其基矩阵 \(B_\xi\) 行列式 \(-\nu\)。两单位位置 \(\nu\mid\det(P,Q)\) 恰等价于位于同一格，故实际图按 \(\xi\) 直和。若 \(P=B_\xi z\)，单位 P 下物理 primitive 等价于 z primitive：p⊥ν 时基变换模 p 可逆，p|ν 时单位条件已排除共同素因子。

**扩图**在每个格 \(\xi\) 内允许全部 \(P=B_\xi z\in W\) 且 \(z\in\mathbb Z^2\) primitive，不再要求 P 物理 primitive 或单位。不同格可能有同一非单位物理 P，必须把它们作为**不同格态**计，不能按物理坐标合并。band 列表仍要求整除物理 \(P_1\)。仍用同一公式定义原物理 raw 和 comp 的两项、同一 normalized list factor，且仅在各格内部连接；扩图的 goodness 相位新定义为
\[
 r_P^{\mathrm{ext}}=\frac{(B_\xi w)_1}{P_1}\pmod1,\qquad
 \det(z,w)=1.
\]
改变补向量 \(w\) 只加整数倍 z，所以 well-defined。对于原单位位置，若 physical complement \(e\) 满足 \(\det(P,e)=1\)，则 \(\det(P,B_\xi w+\nu e)=0\)，因 P 物理 primitive，后者是 P 的整数倍，故 \(r_P^{\mathrm{ext}}\equiv-\nu e_1/P_1\) 正是原相位。由此原 goodness 是扩图 goodness 的精确限制，并未将原物理 primitive 的补向量假定存在于非单位位置。

对同格任意 primitive lattice coords z,z'：
\[
 \det(P,Q)=-\nu\det(z,z'),\quad
 D\mid\det(P,Q)\iff D\mid\det(z,z')
\]
因 D⊥ν。band prime p⊥ν 下，\(p\mid P_1\iff\ker((B_\xi)_{\rm first\ row})=[z]_p\)，因为该行模 p 非零。令 \(t'=\det(z,z')/D\)。raw 指示 \(t=\nu(a-b)\) 化为 \(t'=b-a\)，cutoff \(\psi_1(-t/(\nu Y))=\psi_1(t'/Y)\)。comparison 的积分在测度保持映射 \(\theta\mapsto-\nu\theta\) 下**完全相等**于模型 \(\int_{\mathcal M_1}e(\theta'(t'-b+a))d\theta'\)。因此原 raw 与 comp 均精确化为 §4 kernel；无新增符号、权或次数因子。新 goodness 也就是相对格基中的 \(\tau(w)/\tau(z)\)。

令 \(\widetilde{\mathcal A}\) 为所有 \(\xi\) 扩图的直和，good 两侧投影已含。实际算子与扩图的区别只有删除 states 的正交投影 \(\mathcal P\)：
\[
 \mathcal A=\mathcal P\widetilde{\mathcal A}\mathcal P
 \quad\text{(在扩图空间将实际矩阵补零)}.
\]
这在恒定 \(C_*^2\) 加权内积中仍是通常的正交投影，adjoint 仍为共轭转置。无需假定权矩阵 Hermitian。Schatten 理想性质（或 \(s_j(\mathcal P T\mathcal P)\le s_j(T)\) 的最小秩逼近刻画）给
\[
 \operatorname{tr}[(\mathcal A\mathcal A^*)^R]
 =\|\mathcal A\|_{\mathcal S_{2R}}^{2R}
 \le\|\widetilde{\mathcal A}\|_{\mathcal S_{2R}}^{2R}
 =\operatorname{tr}[(\widetilde{\mathcal A}\widetilde{\mathcal A}^*)^R].\tag{3}
\]
不能用 rooted diagonal 替代全 trace：例如 \(T=\left(\begin{smallmatrix}1&0&1\\100&0&-100\\0&0&0\end{smallmatrix}\right)\)，投影保留前两坐标，\(R=2\)，第一坐标的 \((TT^*)^2\) 对角元为4，压缩后为10001。式 (3) 是对**整个直和的谱全迹**，不犯此错。

## 3. 扩图的 root 正规矩阵与一致计数

### 3.1 精确一一对应

对每扩图位置 \((\xi,P=(u,v))\)，P 为该格的 primitive vector；取该格补向量 \(W'\) 使 \(\det(P,W')=-\nu\)。调整整数倍 P 到 \(-W'_1=C\in[0,u)\)。定义
\[
 M_0'=\begin{pmatrix}u&C\\v&D_\nu\end{pmatrix},\quad
 W'=-(C,D_\nu)^T,\quad uD_\nu-vC=\nu.
\]
其两行均 primitive：格 \(\Lambda_\xi\) 的两个整坐标投影均是 \(\mathbb Z\)，因为 \(\xi\) 单位。因此在格基上，每个系数行的 gcd 为1。

反过来，若 \(M=\left(\begin{smallmatrix}u&C\\v&D_\nu\end{smallmatrix}\right)\) 整数，\(\det M=\nu,\ 0\le C<u,\ (u,C)=(v,D_\nu)=1\)，其格 \(\langle (u,v),-(C,D_\nu)\rangle_\mathbb Z\) 指数 n，第二坐标投影满射，必有基 \((n,0),(\xi,1)\)（水平子群长度 n），第一坐标满射再推出 \((\xi,n)=1\)。P 是此格基的一员，故是格内 primitive。规范补向量的唯一性来自同一有向格基的第二列只能差整数倍首列。于是完整 root 数据的计数等于这些矩阵的数；即使一个非单位 P 在多个格内出现，也由不同规范 C 分开。没有再乘 n 的重计。

### 3.2 Root law（扩图所需新算术定理）

设 \(A,B=X^{1/2+o(1)},\ |\nu|\asymp X\)；\(S=X^{o(1)}\) 平方自由且 \(S\perp\nu\)。给任意 \(\det M_0\equiv\nu\bmod S\) 的矩阵剩余类、任意区间 \(I_1,I_2\subset[1,16]\), \(I_3\subset[0,1)\)。扩图 root 满足 \(u/A\in I_1,\ v/B\in I_2,\ C/u\in I_3,\ M\equiv M_0\bmod S\) 的数为
\[
 \boxed{\frac{AB|I_1||I_2||I_3|}{\zeta(2)|SL_2(\mathbb Z/S\mathbb Z)|}
 \frac{\varphi(n)}{n}
 +O(AB X^{-1/200+o(1)}).} \tag{4}
\]
均匀绝对误差，允许区间任意短。不把 B15 的单位 root 密度 \(\prod_{p\mid\nu}(p-1)/(p+1)\) 偷换到扩图；这里的主项确是 \(\varphi(n)/n\)。

**证明。** 在约束 \((u,C)=1\) 下，任何 \((v,D_\nu)\) 因子整除 n。用 Möbius 反演 \(1_{(v,D_\nu)=1}=\sum_{e\mid(v,D_\nu), e\mid n}\mu(e)\)，令 \(v=e w,\ D_\nu=e d\)。那么 \(ud-Cw=\nu/e\)。固定 \(u\equiv u_0\bmod S\) 且 \(M\bmod S=M_0\) 的其他条目为 \(C_0,v_0,D_0\)，令 \(w_0=e^{-1}v_0,\ d_0'=e^{-1}D_0\bmod S\)（e⊥S）。正确的模 uS 配对条件是
\[
 C\equiv C_0\bmod S,\ w\equiv w_0\bmod S,\quad
 Cw\equiv u d_0'-\nu/e \pmod{uS},\quad (u,C)=1. \tag{5}
\]
它比只用模 u 更强，恰等价所指定的完整矩阵剩余类。令 \(S_1=(u,S),\,S_2=S/S_1\)。在模 \(uS_1\) 中 C 是单位，且右侧 \(t= u d_0'-\nu/e\) 模每个 \(p\mid S_1\) 为单位（但在 u 上**可以不是单位**）。固定 C 后 w 唯一，模 \(S_1\) 自动正确。模 \(S_2\) 两者剩余类固定，满足行列式条件。因此所有模 uS 的配对 \(\mathcal R_u\) 数为
\[
 |\mathcal R_u|=\frac{\varphi(uS_1)}{\varphi(S_1)}
 =u\prod_{p\mid u,\ p\nmid S}(1-p^{-1}). \tag{6}
\]

需要处理右端非单位的 Fourier 退化。令 \(\delta=1/100,\ g=(u,\nu/e)\)。先取 \(e\le X^\delta,\ g\le X^\delta\)。\(m=uS_1,\ \gamma S_2\equiv1\bmod m\)。模 uS 的 Fourier 非零系数（取 \(\max(|h|,|k|)\le H=u^{1/20}\)）由 CRT 及 C 模 \(S_1\) 正交性界为
\[
 \frac1{S_1}\sum_{j\bmod S_1}
 |K_m(\gamma h+ju,\gamma k t)|,\quad
 K_m(a,b)=\sum_{x\bmod m,(x,m)=1}e((ax+bx^{-1})/m).
\]
B15 §3 已自足证明 Hughes (9.1) 界 \( |K_m(a,b)|\ll_\epsilon m^{3/4+\epsilon}(a,b,m)^{1/4}\)。在 k≠0 时 gcd ≤\(S_1 |k| g\)（t 与 u 的 gcd 即 g），k=0 时 ≤\(S_1 |h|\)。故取 \(\epsilon=1/100\)，小频率总误差（O(H²) 项）\(\ll u^{.873}S^2 X^{\delta/4}\)，对 \(u\asymp A\cong X^{1/2+o(1)}\) 严格小于 \(u^{.99}S^3\)。

对 torus 任意矩形两区间，使用 B15 §3 宽 \(\Delta=u^{-1/100}\) 平滑上下界：零频误差 \(O(u\Delta)\)，高频以 \(\#\mathcal R_u\le u\) 和系数尾 \(\ll_m(1+\Delta|h|)^{-m}\) 估，\(H\Delta=u^{.04}\)，可取 100 次衰减。得到矩形主项 \(\#\mathcal R_u\) 乘长度积，统一绝对误差 \(O(u^{.99}S^3)\)。将 C 的物理区间缩到模 uS 的长度 \(|I_3|/S\)，而 w 的区间长度 \((B/e)|I_2|\) 切成 \(O(B/(euS)+1)\) 个周期，遂固定 u,e 计数为
\[
 \frac{B|I_2||I_3|}{e S^2}\prod_{p\mid u,p\nmid S}(1-p^{-1})
 +O\!\left((B/(euS)+1)u^{.99}S^3\right). \tag{7}
\]
无短 \(B/e\) 区间相对误差的假设。

所有小 e 和 g 的 (7) 误差加总 \(\ll \tau(n)(B+A)A^{.99}S^3=AB X^{-1/200+o(1)}\)。对小 e 但 g 大，u 的数 ≤\(\sum_{d|n,d>X^\delta}O(A/d+1)\ll A X^{-\delta+o(1)}\)。固定 u 时 C 有 ≤u 个且 w 在模 u 唯一，故 root ≤\(O(B/e+u)\)，总绝对误差及被删主项均为 \(AB X^{-\delta+o(1)}\)。对大 e \(>X^\delta\)，不依赖小频估计：遍历 u≤16A,w≤16B/e，方程 \(Cw\equiv-\nu/e\bmod u,\ 0\le C<u\) 至多 (u,w) 解，且
\[
 \sum_{u\le16A,w\le16B/e}(u,w)
 =\sum_{d\le\min(16A,16B/e)}\varphi(d)\Big\lfloor\frac{16A}{d}\Big\rfloor\Big\lfloor\frac{16B}{ed}\Big\rfloor
 \ll (AB/e)\log(2X).
\]
对所有因子加总 \(AB X^{-\delta+o(1)}\)。边界整除不引入 +1 的高 e 主项；w≥1，无可行 w 时即零。再恢复所有 u 到小 e 主项、扩展 e 主项到全部因子，相同尾界成立。

最后
\[
 \sum_{\substack{u/A\in I_1\\u\equiv u_0\bmod S}}
 \prod_{p\mid u,p\nmid S}(1-p^{-1})
 =\frac{A|I_1|}{S\zeta(2)}\prod_{p\mid S}(1-p^{-2})^{-1}+O(\log(2A)).
\]
证明是展开 \(\sum_{d|u,(d,S)=1}\mu(d)/d\)，CRT 给唯一剩余类，逐项端点误差 \(\sum_{d\le16A}1/d\)，补齐主项 \(\sum\mu(d)/d^2\) 仅 O(1/A)。这也涵盖 u0 模 S 非单位。乘 \(\sum_{e|n}\mu(e)/e=\varphi(n)/n\)，及 \(|SL_2(S)|=S^3\prod_{p|S}(1-p^{-2})\)，即 (4)。对负 \(\nu\) 仅同余右端换符号，不影响上述 gcd 及误差。

**Band 局部约束密度。** 在每个 \(p\mid S\) 上，指定 \(\ker(u,-C)=\ell_p\in\mathbb P^1(\mathbb F_p)\) 的矩阵有 \(p-1\) 种非零第一行、每行 p 种第二行满足 \(\det M=\nu\bmod p\)，在全部 \(p(p^2-1)\) 种中比例 \(1/(p+1)\)。将 (4) 在 ≤\(S^2\) 个矩阵类求和，一致得到
\[
 \mathcal N(\boldsymbol\ell;I)
 =\frac{AB|I_1||I_2||I_3|}{\zeta(2)}
   \frac{\varphi(n)}n\prod_{p\mid S}\frac1{p+1}
   +O(AB X^{-1/200+o(1)}). \tag{8}
\]
局部线与扩图 root 的 coprime 密度因此已严格独立。

## 4. 原有号 trace 在扩图上的全长度传递

给规范 root M，取相对基 \(G=(P,-(C,D_\nu)^T)\)，其 \(\det G=-\nu\)。写 \(\eta=C/u,\ \tau(z)=z_1-\eta z_2\)。于是任意扩图顶点 Q 的相对格坐标 z 满足
\[
 Q_1=u\tau(z),\quad Q_2=v\tau(z)-\nu z_2/u,\quad z \text{ primitive}.
\]
\(P,Q\in W\) 强制 \(\tau(z)\in[1/16,16],\ |z_2|\ll AB/|\nu|\ll d_0Y,\ |z_1|\ll1+d_0Y\)。这对每个格位置直接成立，不必逐边加上 \(|\nu|\) 损失。与根独立的模型位置有穷范围 \(|z|\le C_{\rm pos}(1+d_0Y)\)，只需固定充分大常数。对任意实参数 \((s,t,\eta)\in\mathcal B=[1,16]\times[1,2]\times[0,1)\)，令 \(u=As,v=Bt\)，用上述位置公式定义 \(\mathcal Z(s,t,\eta)\) 为所有满足 W 的 primitive z 及规模界。它含 \(e_1\) 且任意两点 \(\tau(z')/\tau(z)\in[1/16,16]\)（两者物理第一坐标皆在 \([A,16A]\)），故符合 §4 Theorem24。

对固定的长度 \(2R\) 闭路径 \(\mathfrak p=((z_j,G_j))\)（首末 \(z=e_1,G=G_0\)），权 \(w(\mathfrak p)\) 为上述 normalized kernel 乘积，AA* 的相应步使用共轭转置，完全不依赖 root。每个出现在列表中的 prime p 局部条件要求 \([z_j]_p\) 在 p 出现的各顶点相等；不一致则该路径物理计数为零。对一致路径，某 \(p\mid S(\mathfrak p)\) 仅要求一条确定的局部线。全部顶点的 goodness 和 W 限制定义实集合 \(V(\mathfrak p)\subset\mathcal B\)。由于相对基是该格的基，路径中每个 z primitive 即一个合法扩图位置，**无剩余 \(\nu\) 素因子的掩码**。此为扩图核心；原单位图仍是 §2 的整格压缩，不做路径逐项删权。

将 (8) 从小盒推广到 \(V(\mathfrak p)\)：其位置边界写为 \(s\tau(z_j)\in\{1,16\}\) 或 \(t\tau(z_j)-\nu(z_j)_2/(ABs)\in\{1,2\}\)，相关区域 \(\tau\in[1/16,16]\)，各自对 s 或 t 的导数为 \(\tau\)（有正下界），其余一阶导数 \(X^{o(1)}\)；因本范围 \(|\nu|/(AB)=O(1/(d_0Y))\)，无 \(\nu\) 级爆炸。对 det(z,w)=1 的补向量，\(r_z=\tau(w)/\tau(z)\bmod1\)，对 \(\eta\) 的未取模实值导数 \(-1/\tau(z)^2\)；取任一有 \(|w|\ll 1+|z|\) 的 Bezout 补向量。原 §4 tests 仅涉及 \(X^{o(1)}\) 个且大小 \(X^{o(1)}\) 的整数 multiplier：列表 J 固定层数、各 band primes ≤exp(L^ϑ)、所有乘积与遗漏次数满足 (U3)，故每个测试的真假变化点及加权例外质量改变边界的总数 \(X^{o(1)}\)。这也涵盖失败状态的 V。沿用原 (8.9) 网格 \(X^{-1/3600}\)：交边界格总体积 \(X^{-1/3600+o(1)}\)（由导数下界对 s,t 估条带；\(\eta\) 的边界为区间端点集合）。格子数 \(O(X^{1/1200})\)，(8) 每格误差为 \(ABX^{-1/200+o(1)}\)，故
\[
 \mathcal N_{\rm ext}(\mathfrak p)
 =\frac{AB}{\zeta(2)}\frac{\varphi(n)}n
 \left(\prod_{p\mid S(\mathfrak p)}\frac1{p+1}\right)\operatorname{vol}V(\mathfrak p)
 +O(AB X^{-1/3600+o(1)}). \tag{9}
\]
单路径一致绝对误差，不假定路径幅度随机。

(U3) 确保 \(\log S(\mathfrak p)\ll_K L^{2\vartheta+2\kappa}=o(L)\) 和
\(C_*^2\sum_{\mathfrak p}|w(\mathfrak p)|=X^{o(1)}\)。后者也可直接从 \(O(d_0Y)^2\) 个位置、每步至多 \(K\) 个新 primes（数目 ≤exp(\(K L^\vartheta\))）及遗漏 J 的选择、首列表数 ≤exp(\(K(J+1)L^\vartheta\))、单核 \(O(1)\) 或 \(O(L^{3A_0})\)、常数 band 权及 \(C_*^2\le\exp(O_K(J\log J))\) 得 \(\log\) 总量 \(O_K(R\log(Rd_0Y)+R(J+1)L^\vartheta+R(J+1)\log(J+1))=o(L)\)。因此 (9) 的有号误差可绝对求和，得到
\[
 C_*^2\operatorname{tr}[(\widetilde{\mathcal A}\widetilde{\mathcal A}^*)^R]
 =\frac{AB}{\zeta(2)}\frac{\varphi(n)}n
 \int_{\mathcal B}\sum_{G} M_R^{(G)}(s,t,\eta)\,ds\,dt\,d\eta
 +O(AB X^{-1/4000}). \tag{10}
\]
此处 \(M_R^{(G)}\) 就是模型 §8 (8.8) 每一固定初始 list 的单独 rooted moment：对独立均匀 \(\ell_p\)，\(u_G=C_*\Pi_\omega\delta_{(e_1,G)}\) 所得期望 \(\langle u_G,(\mathcal A_\omega\mathcal A_\omega^*)^Ru_G\rangle\)。同原 §8，coherent 路径概率恰 \(\prod 1/(p+1)\)，所以 (10) 是全算术 trace，而非错误地把跨初始 lists 的非对角项当对角项。维数放大恰包含于 §3 的 root 个数（密度 \(\varphi(n)/n\le1\)），没有额外 \(\varphi(n)\) 因子。

原 §5 (5.4) 的 truncated-register norm 控制每个 \(u_G\)（都从 \(E=\emptyset\) 出发），且 \(\sum_G\|u_G\|^2\le1\)（Lemma25），故 \(\sum_G M_R^{(G)}\) obeys Theorem24 (4.5)，如 §8 p.35。选参数使右端 \(L^{-2RE}\)。由于 \(R\log L=o(L)\)，(10) 的幂误差小于 \(AB L^{-2RE}\)。再用 (3)，得 (1)。

同样对原 §8 (8.7) 的失败项，使用长度一（不闭）扩图路径，权取 \(|K_{\rm raw}|\) 或 \(|K_{\rm comp}|\)，根位于失败的一端，另一端失败则交换。这是无符号绝对边权和，实际单位图的坏边是扩图坏边的子集。用 (9) 计入失败根，将 (8.5)（根相位 \(-\eta\) 均匀）以及 (4.2) 的固定 det 至多16位置、comp 的 \(O(Y)\) 个 determinant 和 \(|\mathcal M_1|\ll L^{3A_0}/Y\) 合用。和原 p.35 一样，初始 G 的质量 \(\sum\|u_G\|^2\le1\)，遗漏为归一平均，新 primes 的 \(\sum (V_i(p+1))^{-1}\le1\)。主项只多了 ≤1 的 \(\varphi(n)/n\)，得
\[
 C_*^2\sum_{s,t}|K_{\rm raw/comp}(s,t)|
 (1-1_{\rm good(s)}1_{\rm good(t)})
 \ll AB(L^{3A_0}f^{-1/3}+X^{-1/4000}). \tag{11}
\]
这里的子集论证只用于**绝对权**，不是有号 trace；后者使用 (3)。

## 5. Moments → pairings：宽窗须与格块一起改

Hughes p.35 原窗宽 \(1/(d_0 YM^2)\)，边邻窗 O(|ν|)，宏观 shift 时不可接受。实际图已是格块直和；在每个固定 \(\xi\) 内取 slope \(P_2/P_1\) 的半开区间 \(I_j\)，长度改成
\[
 h=\frac{|\nu|}{d_0 Y M^2}=\frac{|\nu|d_0Y}{A^2}.
\]
任意边 \(|\det(P,Q)|\ll |\nu|d_0Y\)，故只邻同格 O(1) 个窗。每个非空窗固定任何一 primitive-lattice P（实际单位点亦 primitive-lattice），对同窗 Q 有 \(|\det(P,Q)/\nu|\ll d_0Y\) 是整数。固定这一整数的两个解相差 P 的整数倍：在格基坐标这是 primitive z 的平行整数向量性质。又 \(u\in[A,16A]\)，每 determinant 只 O(1) 位置。故每窗 \(O(d_0Y)\) 位置、\(\#j\ll d_0Y L^{O(KJ)}\) states；后者因 \(P_1\le X^{1+o(1)}\) 有 O(L) 个 prime factors。若忘记先分格，扩大窗将不获此界。

将 F 限制在每个 (ξ,j) 的 \(F_j\)，令 \(H_j\) 为 F 在其能相互作用的同格常数个窗的限制；\(T=\mathcal A\mathcal A^*\) 为半正定，\({\rm tr}_j=\sum_{s\in j}[T^R]_{s,s}\ge0\)。\(T^R\) 的窗限制的 λmax≤tr_j，故
\[
 \langle F_j,T^RF_j\rangle_*\le C_*^2{\rm tr}_j\#j\,L^{2C}.
\]
谱 Hölder 给 \(\|\mathcal A^*F_j\|_*^2\le \|F_j\|_*^{2-2/R}\langle F_j,T^R F_j\rangle_*^{1/R}\)。于是
\[
 |\langle F,\mathcal AF\rangle_*|\le
 \sum_j\|H_j\|_*\,\|F_j\|_*^{1-1/R}\langle F_j,T^RF_j\rangle_*^{1/(2R)}.
\]
在包括全部 ξ 的 j 上用 Hölder 指数 \(2,2R/(R-1),2R\)（R≥2），\(\sum\|H_j\|_*^2\ll\|F\|_*^2,\ \sum\|F_j\|_*^2=\|F\|_*^2,\ \sum C_*^2{\rm tr}_j\ll AB L^{-2RE}\) 从 (1)，而
\(\max_j(\#j)^{1/(2R)}=O(1)\)：(U2) 的 \(\log(d_0Y)/R\ll L^{-\kappa}\) 与 \(J\log L=o(R)\)。得到 \(|\langle F,\mathcal AF\rangle_*|\ll AB L^{2C-E}\)。最后 (11) 乘 \(\sup|F|^2\)，按原充分大 \(C_\flat\) 使 \(L^{3A_0} f^{-1/3}\le L^{-E}\)，即 (2)。不存在 \(\nu\) 数量格的额外 Cauchy 因子，因为用的是所有窗的总 norm 和全 trace。

## 6. 全单位掩码的固定路径备选（非谱主证明）

同一方法另见主审独立 [Bonferroni 归档](../../16-lattice-compression/root-bonferroni.md)（含其整数核验）。

若直接在真实单位 root 做 B15 小模联合分布，不扩图，设固定路径 K_v 个 primitive lattice vertices（含 \(e_1\)），令 \(\mathcal F_p\) 为 \(C/u\bmod p\) 的禁止集，\(s_p=|\mathcal F_p|\le \min(K_v,p)\)。出现 \(s_p=p\) 则真实路径根数精确零。无此局部障碍时
\[
 \mathfrak P=\prod_{p\mid n}(1-s_p/p)\ \ge
 \exp[-O(K_v(1+\log\log\log X))].
\]
理由：p≤2K_v 时每因子≥1/p，利用 Chebyshev；p>2K_v 时 \(\log(1-s_p/p)\ge-2K_v/p\)，\(\sum_{p\mid n}1/p\ll1+\log\log\log X\)（分 p≤L 与 p>L，Mertens 和素因子数）。

可计 B15 全掩码的固定路径相对主项。设
\(T=K_v(1+\log\log\log X)+\log\log X\)，假设 \(T=o(\sqrt{\log X})\)。取 \(y=e^{C_1 T}\)，对 p≤y 的禁止事件用 Bonferroni 截断至 \(m\asymp C_2T\) 阶的相邻两个奇偶截断。B15 §5 对每个所选素数子集产品 \(q\le y^{m+1}=\exp(O(T^2))=X^{o(1)}\) 给联合事件主项（相乘 \(s_p/p\)；对允许选择的局部剩余类求和）。零频截断差由 \(H^{m+1}/(m+1)!\) 界，\(H=\sum s_p/p=O(T)\)；增大 C2 可使其 ≤\(e^{-D T}\) 对任意预先固定 D。用 (B15) 根公式逐项求误差，q 和所有剩余类总数 \(X^{o(1)}\)，所以总绝对幂误差仍有效。这样主项包含共同的 S band 线密度和 \(\rho_\nu\)。

大 p>y 不能只把未含 S 局部条件的粗计数与小到 \(S^{-3}\) 的主项相比。对 \(y<p\le X^{1/10000}\) 用 B15 §3–4 显式误差证明在 T_mod=Sp 下仍有 \(O(AB X^{-1/200+o(1)}p^3)\) 每矩阵类误差，局部剩余类和 ≤\(S^3 p^3\)，即 \(p^6\) 损失仍保幂误差。分别数每一处禁止事件，主项仍带 S 密度、\(\rho_\nu\) 和 \(s_p/p\)；并集主项误差相对无单位掩码的质量 ≤\(K_v L/y\)。对 p>\(X^{1/10000}\) 则固定 u（单位）、C 的禁止剩余类 ≤\(K_v(u/p+1)\)，每 C 因 (C,u)=1 确定唯一 v 模 u，v≤O(B) 有 O(B/u+1) 可选，遍历 u\(\asymp A\) 得 \(O(K_v(AB/p+A^2/p+A+B))\)，加总 ≤\(AB X^{-c+o(1)}\)（\(K_v=X^{o(1)}\)，A/B=X^{o(1)}）。此绝对幂误差可吸收 S 密度 \(X^{-o(1)}\)。选择 C1,C2 大，以上误差小于 \(\mathfrak P\) 的固定任意对数节约。故对固定正区间长度，单位 root 全掩码主项为 B15 (6) 中 Q=rad(n) 的形式，误差可相对 \(O(L^{-D'})\)；任意短盒只声称相应绝对误差（对误差中的区间长度积作上述界，极短盒幂误差可占主导）。

这个结果不要求真正 primorial，但只控制 \(K_v(1+\log\log\log X)+\log\log X=o(\sqrt L)\)。原实际 \(K_v\le2R+1,\ R=\lceil L^{\vartheta+2\kappa}\rceil\)，\(2\vartheta+3\kappa<1\) **并不自动**推出 \(\vartheta+2\kappa<1/2\)。即使某参数区满足，误差只做到单路径相对小并不自动抵过全部有号 path mass；故本文主定理用整格压缩及 (10) 的**幂**误差，未以此备选替代。

## 7. 未解决处与有限验证

- (2) 对单位图的 raw−comparison 核。原 §8 开头 comparison 粗计数（p.31，(8.1) 前）的 O(|ν|) 可严格消除：\(\mathcal M_\nu\) 在 \(1/|\nu|\) 平移下不变，所以 \(H_\nu(bk'-a\ell';a,b)\ne0\) 必须 \(\nu\mid bk'-a\ell'\)。对于每个 \(k'=mk\)，\(\ell'=rs\) 被限制在模 n 的**唯一**剩余类，因为 band 产品 \(a\) 与 n 互素；cutoff 又给 \(|bk'-a\ell'|\ll nY,\ a\asymp Y\)，即 \(\ell'\) 位于长 O(n) 区间，故只有 O(1) 个可选，反向同理（b⊥n）。无需 (a,b)=1，这也适用于共素数碰撞的 comparison 粗计数。与 \(2\tau(k')\tau(\ell')\le\tau(k')^2+\tau(\ell')^2\) 及 \(\sum_{m\ll X}\tau(m)^2\ll X L^3\) 合用，恢复每 a,b 的比较绝对和 \(\ll (X/Y)L^{2C+3+3A_0}\)，总比较及 bad \((a,b)>1\) 的碰撞计数仍有原 logarithmic 尺度。此仅修复 comparison 的绝对粗界；原 raw 的 common-prime/amplification 异常、正域与负反射的真实端点来源、(8.12) 后的 sieve 扩展仍须核验，不冒认全 (8.1) 移植。
- 对真实双线性端点，若 \(m,r,k,s\) 都和 ν 互素且 bands ⊥ν，则它们物理位置是单位；原 p.32 对非零 t 的 primitive 论证可局部修：\(\nu\mid t,\ |t/\nu|\ll Y\)，公因子 p>Z（用 k,s rough 及 list primes<Z），又 p⊥ν，故整除 t/ν 不可能。t=0 的原比较独立计数须仍单列（本图即实际 primitive 子集，不将 nonprimitive 端点直接加入实际 F）。
- 原 §8 最后 p.36 major arcs 的独立取消使用 \(\mathcal M_\nu\) 所对应有理分母 \(q\ll|\nu|L^{A_0}\)；固定 ν 时 q<f、可用小模 \(\mu\) 估计与角色展开。宏观 ν 时这些步骤不能直接使用（q 甚至与 X 同阶），虽通过格子变化比较核仍精确化为 \(\mathcal M_1\)，这不意味着原算术端点独立求和中的 character 分母也变成小模。
- 原更早 Type I、坐标非单位端点及其他增长位移依赖也未证明。当前真正获得的是 balanced 单位 restricted graph 模块，不是全宏观反射素数–Möbius 定理；对 Goldbach 的点态障碍仍在。

独立 finite checks：[verify-B16.mjs](verify-B16.mjs)（Node.js/V8、无包依赖）和 [verification.json](verification.json)。对正负 \(\nu,\,2\le|\nu|\le25\) 的 8392 个精确扩格 root，包含1774个非单位位置，规范矩阵—格态双向唯一性通过；6618 个单位位置旧 goodness 相位通过；282688 个格内行列式等式及5424个等 determinant 解差为倍数通过；187136 组 CRT 配对公式 (6)（其中45850组右端在 u 上非单位，35252组 u,S 非互素）全通过；12400 个有限有号矩阵全 Schatten trace 压缩不等式精确整数核验，并复现上面的 rooted diagonal 反例。数值只核代数恒等式/整数计数与矩阵反例，不替代任何渐近证明。未运行 Lean，不声称形式化验证。

**引用定位：** Hughes v1，pp.23–24 §4 (4.1)-(4.5) 与 Theorem24；pp.25–28 Lemmas25–27 的 clean/dirty 部分；p.29 §8 (U1)–(U5)；pp.31–35 Lemma31(v)、(8.3)-(8.12)；p.36 major-arc 余项；§9 (9.1)。本新增的 root law (4)、格态扩张 (3)、trace transfer (10) 与格分 slope 窗证明明确保持 \(|\nu|\asymp X\) 的参数一致性。