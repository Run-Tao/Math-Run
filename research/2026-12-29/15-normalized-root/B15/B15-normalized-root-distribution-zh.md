# B15：宏观反射位移的规范化 root 联合等距分布（含小乘积的路径单位掩码）

2026-12-29｜路线 B、接 [B14 文献审计](../../14-shift-uniformity-audit/B14/B14-shift-audit-and-GRH-zh.md)。本文给 [Hughes, arXiv:2612.15815v1](https://arxiv.org/pdf/2612.15815v1) §8 Lemma 31/Lemma 32 与 §9 Lemma 35 的增长位移移植提供一个无条件算术模块：对与目标同阶的位移 \(\nu\)，在平衡端点中，对规范逆元、物理坐标、band 局部线、以及任意小素数乘积 \(Q\) 上的整条给定路径单位掩码，证明联合等距分布。**没有证明剩余全部 \(\nu\) 素因子的路径限制，不声称完成有号 trace、移位素数取消或 Goldbach。**

## 1. 记号和联合分布定理

令 \(X\to\infty\)，取整数 \(\nu\ne0,\ |\nu|\asymp X\)，两物理长度 \(A,B=X^{1/2+o(1)}\)（本文专门研究原稿的近平衡区；不声称适用任意不平衡 \(A,B\)）。所有 \(o(1)\) 都可在给定的统一缓慢增长参数界内控制。取平方自由 \(S,Q\)，满足
\[
 (S,\nu)=1,\quad Q\mid\operatorname{rad}(|\nu|),\quad S Q=X^{o(1)}.
\]
因此 \(S,Q\) 互素。以 \(I_1,I_2\subset[1,16]\) 和 \(I_3\subset[0,1)\) 为任意实区间，允许依赖 \(X\)，端点用半开约定；其他端点包含方式同样满足误差。

对满足
\[
 u,v\ge1,\quad (u,v)=1,\quad (uv,\nu)=1
\]
的整数 root，以 \(C\in[0,u)\cap\mathbb Z\) 为唯一满足 \(Cv\equiv-\nu\bmod u\) 的代表，定义规范矩阵
\[
 M_\nu(u,v)=
 \begin{pmatrix}u&C\\v&D_\nu\end{pmatrix},
 \qquad D_\nu=(\nu+Cv)/u,\qquad \det M_\nu=\nu.
\]
给定任意 \(M_0\bmod S\) 满足 \(\det M_0\equiv\nu\bmod S\)（不要求其左上角是单位），再给定任意 \(a,b\in(\mathbb Z/Q\mathbb Z)^*, c\in\mathbb Z/Q\mathbb Z\)。当 \(Q=1\) 此条件空。

记 \(\mathcal N\) 为同时满足
\[
 \frac u A\in I_1,\quad \frac v B\in I_2,\quad \frac C u\in I_3,\qquad
 M_\nu\bmod S=M_0,\quad (u,v,C)\equiv(a,b,c)\pmod Q
\]
的 root 个数。对全部这些参数，一致有
\[
 \boxed{\mathcal N
 =\frac{AB|I_1||I_2||I_3|}{\zeta(2)|SL_2(\mathbb Z/S\mathbb Z)|}\,
 \frac{\rho_\nu}{Q\varphi(Q)^2}+O\big(AB X^{-1/200+o(1)}\big),\quad
 \rho_\nu=\prod_{p\mid\nu}\frac{p-1}{p+1}.} \tag{1}
\]
特别地 \(\rho_\nu\gg(\log\log X)^{-2}\)（Mertens 与 \(p>\log X\) 的素因子数控制），故对固定正长度区间，单独指定所有这些剩余类的主项仍为 \(AB X^{-o(1)}\)，误差相对幂节约。式 (1) 对任意短区间是统一绝对误差；区间长度过小则不声称相对误差。

这正是 **normalized root 的联合分布**。它不要求同时计原来 \(c_{\rm old}/u\)（原 inverse）；§2 逐式证明原图的物理位置、局部行以及 goodness 可用新矩阵独立表述。未声称旧 inverse 与新 inverse 的额外联合独立性，因为本规范化不需要那一个变量。

## 2. 规范化代数及增长位移边界修复

原 Hughes Lemma 31 使用 \(g=\begin{pmatrix}u&c_{\rm old}\\v&d_{\rm old}\end{pmatrix}\in SL_2(\mathbb Z)\)，\(0\le c_{\rm old}<u\)，以及 \(E=\operatorname{diag}(1,-\nu)\)。设
\[
 q=\left\lfloor\nu c_{\rm old}/u\right\rfloor,\quad C=\nu c_{\rm old}-u q,\quad D_\nu=\nu d_{\rm old}-vq,\quad S_q=\begin{pmatrix}1&-q\\0&1\end{pmatrix}.
\]
则 \(uD_\nu-vC=\nu\)，而 \(C\) 正是 §1 唯一规范代表。矩阵恒等式
\[
 gE S_q^{-1}=\begin{pmatrix}u&-C\\v&-D_\nu\end{pmatrix}=G_\nu,\qquad \det G_\nu=-\nu .
\]
从旧坐标 \(z\) 变换成新坐标 \(z'=S_q z\)，物理位置完全相等 \(gEz=G_\nu z'\)，所有路径边规范化行列式 \(\det(z,z')\) 在此同一 unimodular shear 下不变，且 root \(e_1\) 固定。由此 Hughes Lemma 31(v) 对原始核和 major-arc 比较核的精确行列式正规化仍适用。

写 \(\eta=C/u\in[0,1)\)，\(\tilde\tau(z)=z_1-\eta z_2\)（以下都已在**新坐标**）。于是
\[
 (G_\nu z)_1=u\tilde\tau(z),\quad
 (G_\nu z)_2=v\tilde\tau(z)-\nu z_2/u. \tag{2}
\]
物理位置仅依 u,v,\(\eta\) 与 \(\nu\)，而不依 \(q\bmod S\) 或原 \(c_{\rm old}/u\)。

**局部 band lines**：\(p\mid (G_\nu z)_1\iff u z_1-C z_2\equiv0\bmod p\)。若 \(p\nmid\nu\)，\(M_\nu\bmod p\) 可逆，故 first-row kernel line 非退化；对于固定 \(G_\nu\bmod S\) 全部 band 线条件都可表示。

**goodness 的相位**：若 z primitive，取整向量 w 满足 \(\det(z,w)=1\)。若 \(P'=G_\nu z\) primitive 且 \(P'_1>0\)，取其补向量 e 使 \(\det(P',e)=1\)。因 \(\det(P',G_\nu w)=-\nu\)，有 \(G_\nu w+\nu e=\lambda P'\) 对某个整数 \(\lambda\)（primitive 的平行整向量性质），故 Hughes 中相位
\[
 -\nu e_1/P'_1\equiv (G_\nu w)_1/P'_1=\tilde\tau(w)/\tilde\tau(z)\pmod1.
\]
因此归一相位、goodness 两类测试及规定的 archimedean 区间条件全可写在新坐标，且无需保留旧逆元。

**primitive 和单位掩码**：若物理位置 primitive，则 factor \(G_\nu z\) 的新整数坐标 z 必 primitive（非平凡共同因子会整除物理向量两个坐标）。反向若 z primitive 且 \(\gcd(u z_1-Cz_2,\nu)=1\)，则物理位置也 primitive：任何共同素因子若不整除 \(\nu\)，\(G_\nu\bmod p\) 可逆，推出 \(p\mid z_1,z_2\) 矛盾；若整除 \(\nu\) 则违背单位条件。对 root 已满足 \((uv,\nu)=1\)，由 \(Cv\equiv uD_\nu\bmod \nu\) 得两个物理坐标的单位条件等价。因此规范路径上真正的逐顶点单位限制为 \(\gcd(u z_1-Cz_2,\nu)=1\)，不能省去。

**规范坐标不再膨胀**：设物理 W 是 Hughes §8 盒 \([A,16A]\times[B,2B]\)，其中 \(A=d_0 Y M,\ B=N'\) 且 \(MN'\asymp X,\ |\nu|\asymp X\)。root 与 Q 均在 W，故 \(1/16\le\tilde\tau(z)\le16\)；由 (2) 直接得到
\[
 |z_2|\ll AB/|\nu|\ll d_0Y,\quad |z_1|\le16+|\eta z_2|\ll1+d_0Y .
\]
这比逐边累加的旧 \(O(|\nu|R_{\rm tr}d_0Y)\) 坐标界强，并且对每个物理可行顶点独立成立。设 \(s=u/A,\ t=v/B\)，位置边界为 \(s\tilde\tau(z)\in\{1,16\}\) 和 \(t\tilde\tau(z)-\nu z_2/(ABs)\in\{1,2\}\)（限在相关区域内）。在原图 \(d_0Y=X^{o(1)}\) 参数下，一阶导数均 \(X^{o(1)}\)，不再出现增长 \(\nu\) 的大导数。对补向量 w，有 \((\tilde\tau(w)/\tilde\tau(z))'=-1/\tilde\tau(z)^2\)，也不再乘 \(\nu\)。在原文 (U3) 所限定的测试个数和 multiplier 尺度下，每条固定路径的 goodness 边界数仍 \(X^{o(1)}\)。这给回 Lemma32 的低复杂度几何模块。**尚需**相应算术路径单位掩码整个处理；下面只证明其小乘积 \(Q\) 的精确计数。

## 3. 统一 Kloosterman 计数，含 \((u,S)>1\) 分解

令 \(T=SQ=X^{o(1)}\)。给定 modulo T 的矩阵 \(M_T\)：在 S 上为 \(M_0\)；在 Q 上前三个坐标 \(u,v,C\) 固定如 (1)，第四个 \(D_\nu\equiv v C/u\bmod Q\) 被 \(\det\equiv\nu\equiv0\bmod Q\) 唯一决定。故 \(\det M_T\equiv\nu\bmod T\)。专门记其第四坐标为 \(d_0'\)，勿与图放大块 \(d_0\) 混淆。

先对 \((v,\nu)=1\) 做排容，写 \(v=f w,\ f\mid|\nu|\) 并乘 \(\mu(f)\)。当 \((f,Q)>1\) 无解（指定的 v 类为单位），故只取 \((f,Q)=1\)。在 \((u,\nu)=1\) 及 \(S\perp\nu\) 下，\((f,uT)=1\)。固定 \(u\equiv u_0\bmod T\) 且 \((u,\nu)=1\)，模 uT 的剩余对集合
\[
 \mathcal R_u=\{(C,w)\bmod uT:C\equiv c_0\bmod T,\ 
 w\equiv f^{-1}v_0\bmod T,\ 
 Cw\equiv f^{-1}(u d_0'-\nu)\bmod uT\}.
\]
该同余条件等价于所需 determinantν 的完整矩阵剩余类（从 \(D_\nu=(\nu+Cv)/u\) 还应取模 T），且自动保证 \((C,u)=(w,u)=1\)，因为右端在 u 上是单位。

令 \(T_1=(u,T)=(u,S)\)（u 与 Q 互素），\(T_2=T/T_1\)，以平方自由性得 \((uT_1,T_2)=1\)。在模 \(T_2\) 剩余类 C,w 固定，满足 determinant congruence；模 \(uT_1\) 则右端为单位，并且对每个 \(p\mid T_1\)，已有 \(u\equiv0\bmod p\)，因此 \(c_0 v_0\equiv-\nu\bmod p\ne0\)，两指定剩余类均为单位。给任意 \(C\) 为模 \(uT_1\) 单位且 \(C\equiv c_0\bmod T_1\)，\(w\) 由乘积条件唯一决定，且必为规定的 \(w\bmod T_1\)。故
\[
 |\mathcal R_u|=\varphi(uT_1)/\varphi(T_1)
 =u\prod_{p\mid u,\ p\nmid T}(1-1/p). \tag{3}
\]
此式包括 \((u,S)>1\)，不存在把所有 u 默认为 S 单位的问题。

**Kloosterman 的统一界。** 引用/复现 Hughes (9.1) 的初等界：对模 \(m\) 的完整 Kloosterman 和
\(K_m(h,k)=\sum_{x\in(\mathbb Z/m)^*} e((hx+kx^{-1})/m)\)，
\[
 |K_m(h,k)|\ll_\epsilon m^{3/4+\epsilon}(h,k,m)^{1/4}.
\]
简证：四次矩对 h,k 求和等于 \(m^2\) 乘满足同和及同逆元和的单位四元组数；消去第四变量得 \(m\mid (y_1+y_2)(z_1-y_1)(z_1-y_2)\)。映射到这三个因子至多 2 对 1（解 \(2z_1\)），把 \(m\) 的素数幂分配到三因子，可计 \(\ll m^2\tau_3(m)\) 个三元组。故总四次矩 \(\ll m^4\tau_3(m)\)。用单位共乘 \(h\mapsto hs,k\mapsto ks^{-1}\) 不变性，轨道大小 \(\varphi(m/(h,k,m))\)，除以该大小并开四次方即得。所需误差因此不依赖 \(\nu\) 的数值大小。

设 \(\gamma T_2\equiv1\bmod uT_1\)，\(\vartheta=f^{-1}(u d_0'-\nu)\bmod uT_1\) 是单位。CRT 及对 \(C\equiv c_0\bmod T_1\) 用正交性，给模 uT Fourier 系数上界
\[
 \left|\sum_{(C,w)\in\mathcal R_u}e\!\left(\frac{hC+kw}{uT}\right)\right|
 \le\frac1{T_1}\sum_{j\bmod T_1}
 |K_{uT_1}(\gamma h+ju,\gamma k\vartheta)|.
\]
对 \(0<\max(|h|,|k|)\le H:=\lfloor u^{1/20}\rfloor\)，若 \(k\ne0\)，gcd 因子至多 \(|k|\)，因为 \(\gamma,\vartheta\) 均单位；若 \(k=0,h\ne0\)，其与 u 的 gcd 等于 \((u,h)\)，与 uT1 的 gcd 至多 \(T_1|h|\)。于是上界 \(\ll u^{3/4+1/100+1/80} T^2\)（固定 \(\epsilon=1/100\)，放宽 T 幂）。特别地 \(\nu\) 的增长无 gcd 损失。

**任意短区间的绝对误差。** 对两个 torus 区间 \(J_1,J_2\)（长度可任意小），以宽度 \(\Delta=u^{-1/100}\) 的固定形状非负平滑 bump 卷积其 \(\Delta\) 扩大/缩小来构造点态上下界；Main Fourier 系数与区间长度差 \(O(\Delta)\)，其余系数至多常数且 \(\ll_m(1+\Delta |n|)^{-m}\)。零频率误差 \(O(u\Delta)\)，小频率总数 \(O(H^2)\)，故上述估计给误差 \(O(u^{0.873}T^2)\)。大频率仅用 \(\#\mathcal R_u\le u\)，因 \(\Delta H\gg u^{.04}\)，取 \(m=100\) 后乘积 Fourier 尾 \(\ll\Delta^{-2}(H\Delta)^{1-m}\)，可忽略。于是矩形内点数一致为
\[
 |\mathcal R_u| |J_1||J_2|+O(u^{99/100}T^3). \tag{4}
\]
不要求 \(J_i\) 长于任何特定尺度；只是短区间时绝对误差可以超过主项。此为不直接借用固定 \(\nu\) 长区间结论的自足推导。

物理要求 \(C/u\in I_3\), \(w\in (B/f)I_2\)。前者是 \(C/(uT)\) 的长度 \(|I_3|/T\) 区间，后者切成 \(O(B/(fuT)+1)\) 个周期 uT 的完整/部分区间。应用 (3),(4) 得固定 u、f 的 root 对数为
\[
 \frac{B |I_2||I_3|}{f T^2}\prod_{p\mid u,p\nmid T}(1-1/p)
 +O\!\left((B/(fuT)+1) u^{99/100}T^3\right). \tag{5}
\]
区间端点按半开处理，平滑上下界覆盖所有边界。由同余条件与 \(0\le C<u\)，每个合法 u,v 确有唯一 C。

## 4. 累加 u、排容 f、精确主密度

明确拆 f：先处理 \(f\le X^{1/100}\)。遍历 \((u,\nu)=1,\ u/A\in I_1,\ u\equiv u_0\bmod T\) 时 (5) 的总误差 \(\ll (B/f+A) A^{99/100}T^3\)。再乘至多 \(\tau(|\nu|)=X^{o(1)}\) 个因子，故相对 \(AB\) 误差 \(\ll X^{-1/200+o(1)}\)（这里用 \(A,B=X^{1/2+o(1)}\)），并无短 \(B/f\) 区间的隐藏相对精度假设。

对 \(f>X^{1/100}\) 不使用 (5)，直接以至多 \(O(A(B/f+1))\) 个 u,v 遍历对为界，每对最多一个 C，故所有这类项的绝对和 \(\ll \tau(|\nu|)(AB X^{-1/100}+A)=AB X^{-1/100+o(1)}\)。而主项把 \(f\le X^{1/100}\) 的和扩到全部同类 \(f\mid\nu\) 时，丢失 \(\sum 1/f\le\tau(|\nu|)X^{-1/100}\)，亦可忽略。

计算 u 的主权，令 \(P=\prod_{p\mid\nu,p\nmid Q}(1-1/p)\)。展开 \(\prod_{p\mid u,p\nmid T}(1-1/p)=\sum_{d\mid u,(d,T)=1}\mu(d)/d\)。已要求 \((u,\nu)=1\) 且 \(u_0\) 模 Q 单位，故 d 只取 \((d,T\nu)=1\)，并对 \((u,\prod_{p\mid\nu,p\nmid Q}p)=1\) 做排容。按 CRT 每个 \(d e\mid u\) 条件与 \(u\equiv u_0\bmod T\) 有唯一类，**即使 u0 模 S 非单位**。于是
\[
 \sum_{\substack{u/A\in I_1,\ u\equiv u_0\bmod T\\ (u,\nu)=1}}
 \prod_{p\mid u,p\nmid T}(1-1/p)
 =\frac{A|I_1|}{T}\,P\,\frac1{\zeta(2)}
 \prod_{p\mid T\nu}(1-p^{-2})^{-1}
 +O\big(\tau(|\nu|)\log(2A)\big).
\]
使用的是 \(d\le16A\) 的绝对 \(\sum1/d\) 平凡端点误差和（乘 \(\tau(|\nu|)\)）；补齐 \(\sum_d\mu(d)/d^2\) 长尾为 \(O(1/A)\)。再因 \(\sum_{f\mid\nu,(f,Q)=1}\mu(f)/f=P\)，总主项变为
\[
 \frac{AB|I_1||I_2||I_3|}{\zeta(2)T^3}\,P^2\prod_{p\mid T\nu}(1-p^{-2})^{-1}.
\]
这里所有缓慢增长的误差（\(\tau(|\nu|),T^3,\log(2A)\) 及 \(A/B\)）都是 \(X^{o(1)}\)。因 \(S\perp\nu, Q\mid\operatorname{rad}(\nu)\)，\(T=SQ\)，并且 \(|SL_2(\mathbb Z/S\mathbb Z)|=S^3\prod_{p\mid S}(1-p^{-2})\)，逐素数简化：
- \(p\mid\nu,\ p\nmid Q\)：局部因子 \((1-1/p)^2/(1-p^{-2})=(p-1)/(p+1)\)；
- \(p\mid Q\)：局部 \(p^{-3}(1-p^{-2})^{-1}\) 恰为 \(\frac{p-1}{p+1}\cdot[p(p-1)^2]^{-1}\)。

于是主项就是 (1)。特别地固定 \(M_0\bmod S\) 在所有 detν 矩阵上等权，固定三个 Q 剩余类 \((a,b,c)\) 在 \(u,v\) 为单位、C 任意的 \(Q\varphi(Q)^2\) 种上等权，二者乘积为联合主分布。这是明确的**渐近独立**，不是把整数条目假设成随机。

## 5. 直接用于固定路径的局部线与小乘积单位掩码

取任意已规范化的整向量路径列表 \(\mathcal Z\)，每个 z primitive（见 §2 真实 primitive 路径为何保证）。对 \(p\mid S\) 指定任意局部 band line \(\ell_p\in\mathbb P^1(\mathbb F_p)\)，要求 \(\ker(u,-C)\bmod p=\ell_p\)。由于 \(p\nmid\nu\)，非零 first row 的核为该线的可能行有 \(p-1\) 个，每行恰 \(p\) 个下行使 determinant 固定为 \(\nu\)，故在 \(p(p^2-1)\) 个合法矩阵中的比例为 \(1/(p+1)\)。

对 \(p\mid Q\) 要求整条给定路径都有 \(u z_1-C z_2\not\equiv0\bmod p\)。因 u 单位，它等价于均匀的 \(t=C/u\bmod p\) 不落入禁止集
\[
 \mathcal F_p(\mathcal Z)=\{z_1/z_2\bmod p:z\in\mathcal Z,\ z_2\not\equiv0\bmod p\}.
\]
若 \(z_2\equiv0\bmod p\) 而 \(z_1\not\equiv0\)，无禁止值；若两者均为零，该路径在模 p 的单位条件无解。primitive 路径中后者不可能（\((z_1,z_2)=1\)）。这准确处理了零分母情形。记 \(s_p=\#\mathcal F_p\)，则本地比例 \(1-s_p/p\)（若 s_p=p 整个模组无解）。在 (1) 的全部相应矩阵/剩余类上求和，得到联合 root 总数
\[
 \boxed{\frac{AB |I_1||I_2||I_3|}{\zeta(2)}\rho_\nu
 \prod_{p\mid S}\frac1{p+1}\prod_{p\mid Q}(1-s_p/p)
 +O\big(AB X^{-1/200+o(1)}\big).}\tag{6}
\]
之所以误差仍幂节约，是被求和剩余类数至多 \(S^3Q^3=X^{o(1)}\)。若所有局部因子正，小乘积因子的乘积至少 \(1/Q\)，\(S\) 的 line 比例也仅 \(X^{-o(1)}\)，故对于长区间主项相对误差仍为固定幂次节约。此式对任意给定路径列表的 local restrictions 一致，不需路径 z 值或列表大小的额外统计假设。

借 §2 的低复杂度归一几何，可将 (6) 用于单个给定路径的固定小素数掩码计数（原文 (U3) 局部参数假设下）。例如把三个 root 实坐标盒切成边长 \(X^{-1/2000}\) 的小盒，用上/下盒逼近位置/测试的真实集合 \(V(\mathcal Z)\)。在其导数和边界数量均 \(X^{o(1)}\) 的情形，边界盒体积 \(X^{-1/2000+o(1)}\)，总盒数 \(O(X^{3/2000})\)，而 (6) 误差 \(X^{-1/200+o(1)}\) 大于网格代价所需的节约，故相同积分形式的渐近在单路径层级有效。未由此推断对全部路径权的有号迹估计。

**不能把 \(Q\) 与全部 \(\nu\) 偷换。** 在真正 primorial \(\nu=P_y\sim X,\ y\sim\log X\)，取 \(Q=\prod_{p\le w}p\) 且 \(w=o(\log X)\) 可以保证 \(Q=X^{o(1)}\)，于是 (6) 给该子集的精确局部路径单位掩码。可是对剩余素因子 \(w<p\le y\) 的全部路径条件，根级的一致误差或概率并不天然小；例如 \(w=(\log X)^{.9}\) 时 \(\sum_{w<p\le y}1/p\) 仍是常数阶，路径顶点数增长时不能用简单并集界把这部分删除。带符号的 trace 又不能单纯用项对项删除来上界；全块 compression 的谱范数/全迹不等式与 rooted diagonal 必须另审。故此次证明是 joint root 等距分布及有限素因子路径约束的可用模块，**仍不是完整 Hughes 图方法在宏观 shift 的移植**。

## 6. 实际独立有限核验

同目录 [verify-B15.mjs](verify-B15.mjs) 实际 V8 运行，完整输出 [verification.json](verification.json)。对正负 \(\nu\)、多组 \((u,S)>1\) 等情况：
- 20576 组精确整数 shear 位置等式；20576 组单位掩码等式；3856 组 goodness phase 模同余，均通过。
- 8074 组 \(\mathcal R_u\) 精确 CRT 剩余类计数，包括 946 组 \(T_1=(u,S)>1\)，完全符合 (3)；22969 组 scaled inverse 整数关系通过。
- \(Q=2,3,6,30,42,210\) 及四种 primitive 路径，\((u,v,C)\) 枚举计数与 (6) 局部乘积精确吻合，含实际局部无解例；\(p=3,5,7,11\) 的多种 detν 值每条 band line 有 \(p(p-1)\) 矩阵，全部精确核验。

有限实验仅核精确恒等式、CRT 和路径局部密度，不取代 Kloosterman 渐近证明。无 Lean 运行、无机器形式验证声明。
