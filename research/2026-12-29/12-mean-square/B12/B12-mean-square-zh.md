# B12：真实平衡子层的无条件任意对数节约均方

2026-12-29｜路线 B 独立研究。本文将 B10 的 \(M_0,M_1\) 推广到全体整数目标的均方；还直接证明 B9 的**实际尖斜坡、素原始导子 \(r\mid m\) 平衡子层**在普通偶数平均上的均方小量，无需 primorial 核渐近。不是点态结果，不控制全体高导子项，不证明 Goldbach。

## 1. 定理

固定 \(B,D>0\)。对 \(N\) 充分大记
\[
 L_N=\log N,\quad R_N=\sqrt N/L_N^B,\quad J_N=N/R_N,\quad \alpha_N=\sqrt N/L_N^D.
\]
实际对为素数 \(R_N<r\le 2R_N,\ m=rj\in[N/3,2N/3]\), \((r,j)=1\), \(n=N-m\)。定义
\[
 M_t(N)=\sum_{r,j}\Lambda(n)\mu(j)\big(\log(j/J_N)\big)^t,\quad t=0,1,
\]
\[
 E_{\rm sub}(N)=-\sum_{\substack{r,j\\(r,N)=1}}\Lambda(n)\mu(j)\frac{r-2}{r-1}\,
 T_{rN}(j/\alpha_N),\qquad
 T_Q(x)=\sum_{\substack{d\le x\\(d,Q)=1}}\frac{\mu(d)}{\varphi(d)}\log(x/d).
\]
\(E_{\rm sub}\) 对偶数 \(N\) 正是 [B9 §5](../../09-high-frequency-and-transition/B9-transition/B9-transition-zh.md) 中所用的真实字符聚合权（锐 ramp，\(r\mid m\)）。在 B9 选择固定足够大的 \(B\)，所有这些导子都落在其高原始导子域；本文均方不需要该 BV 下界计数。

对每个 \(A>0\) 一致成立
\[
 \boxed{\ \sum_{X<N\le2X}\big(|M_0(N)|^2+|M_1(N)|^2+|E_{\rm sub}(N)|^2\big)
 \ll_{A,B,D}X^3/(\log X)^A.\ } \tag{1}
\]
对奇 \(N\)，第三项可视为上述算术式定义的辅助量；不将其解释成 Goldbach 高导子贡献。所有有限端点按原包含/排除定义处理。

## 2. 任意变端点的统一矩形卷积定理

写 \(L=\log X,\ell=\log L,R=\sqrt X/L^B,J=X/R\)。取 \(X\) 充分大使 \(R_N\) 单调，且 \(R\le R_N\le\sqrt2R\)。所有实际 \(r,m,j\) 分别落入固定整数区间
\[
 \mathcal R=[\lfloor R\rfloor+1,\lfloor3R\rfloor],\ 
 \mathcal M=[\lceil X/3\rceil,\lfloor4X/3\rfloor],\
 \mathcal J=[\lceil J/10\rceil,\lfloor2J\rfloor].
\]
例如 \(j=m/r\ge J/9\)，且 \(j\le4J/3\)。固定 \(a(r)\) 任意有界系数 \(|a(r)|\le1\)（本文只用 \(1\) 和 \((r-2)/(r-1)\)）；令 \(w_0(j)=1,\ w_1(j)=\log(j/J)\)。

对于每个 \(N\)，允许 \(\mathcal R_N\subset\mathcal R,\mathcal M_N\subset\mathcal M,\mathcal J_N\subset\mathcal J\) 为任意连续的整数子区间，依赖 \(N\) 的方式不限；可以是空区间。定义暂不排除 \(r\mid j\) 的
\[
 S_t(N)=\sum_{\substack{r\in\mathcal R_N\ {\rm prime},\ j\in \mathcal J_N\\rj\in\mathcal M_N}} a(r)\mu(j)w_t(j)\Lambda(N-rj),
 \quad t=0,1,
\]
其中 \(\Lambda(n)=0\) 对非正整数。证明
\[
 \|S_t\|_{\ell^2(X,2X]}\ll_{A,B}X^{3/2}L^{-A}\qquad(\text{任意固定 }A>0). \tag{2}
\]

**Dyadic 显式覆盖。** 对三个固定整数区间，分别在右端补齐成二的幂长度，建立递归一分为二的区间树。每个子区间可由其最大的完整树节点不交并成：每深度至多两个节点（只可能在左/右端点的路径旁）；各深度至多 \(O(L)\)，故整个区间至多 \(O(L)\) 个节点。三个变区间的 Cartesian 乘积至多 \(C L^3\) 个树盒，互不交叠。注意实际变量是满足 \(m=rj\) 的 pair，仍唯一落入每个覆盖的盒子；未独立计数 \(m\)。

取一个固定盒 \(\mathcal D=I_r\times I_m\times I_j\)，与上述固定区间相交（padding 部分无贡献）。写
\[
 H_{\mathcal D}(\beta)=\sum_{\substack{r\in I_r\cap\mathcal R\ {\rm prime},j\in I_j\cap\mathcal J\\ rj\in I_m\cap\mathcal M}}a(r)\mu(j)w_t(j)e(\beta rj),
\quad F(\beta)=\sum_{1\le n\le2X}\Lambda(n)e(\beta n),\quad e(x)=e^{2\pi i x}.
\]
对应卷积系数 \(c_{\mathcal D}(N)=\int_0^1F(\beta)H_{\mathcal D}(\beta)e(-N\beta)\,d\beta\)。上述覆盖给逐 \(N\) 精确等式 \(S_t(N)=\sum_{\mathcal D\in\mathcal C(N)}c_{\mathcal D}(N)\)。

**每盒的 Davenport 界。** 使用经典 [Davenport 一致 Möbius 指数和；亦见 Green–Tao (2008) Appendix A, (1.3)](https://www.numdam.org/item/10.5802/aif.2401.pdf)：
\[
 \sup_{\gamma\in\mathbb R}\left|\sum_{j\le x}\mu(j)e(\gamma j)\right|\ll_M x/(\log x)^M,\qquad M>0.
\]
统一于 \(x\in[1,2J]\)：若 \(x<J/L^{M+2}\)，直接用 \(x\)；否则 \(\log x\asymp L\)，Davenport 可用（或当 \(x<2\) 时直接估计）。因此前缀、任意整数端点之差均 \(\ll_M J/L^M\)。固定 \(r\) 的 \(j\) 合法域是 \(I_j\cap\mathcal J\) 与 \((I_m\cap\mathcal M)/r\) 的交，即一个整数区间，不需要均匀短区间版 PNT。对 \(\gamma=\beta r\) 用上述估计；若有 \(w_1\)，在 \(J/10\le j\le2J\) 上其上确界与总变差均 \(O(1)\)，Abel 分部求和保持同一界。于是
\[
 \|H_{\mathcal D}\|_\infty\ll_M (\#\{r\in I_r\cap\mathcal R:r\ {\rm prime}\})J L^{-M}\ll_M X L^{-M-1}.
\]
最后只使用经典素数计数上界 \(\#\{r\le3R\}\ll_B R/L\)。

**总 pair 数而非总盒数。** 令 \(b_{\mathcal D}\) 为盒中所有潜在 \((r,j)\) 对的数量（不按 \(\mu(j)\) 或 \(\Lambda(n)\) 过滤）。平凡有 \(\|H_{\mathcal D}\|_\infty\ll b_{\mathcal D}\)。固定三个树深度时，所有盒在各自坐标是分割，故一个 pair \((r,j)\) 及其 \(m=rj\) 只被计数一次；从而
\[
 \sum_{\mathcal D\ {\rm fixed\ depths}} b_{\mathcal D}
 \le \#\{r\in\mathcal R:r\ {\rm prime}\}\#\mathcal J\ll_B X/L.
\]
与一致 Davenport 界相乘（取二界的最小值的平方 \(\le\) 二界之积），得
\[
 \sum_{\mathcal D\ {\rm fixed\ depths}}\|H_{\mathcal D}\|_\infty^2\ll_M X^2 L^{-M-2}. \tag{3}
\]
这是避免对所有短 dyadic 区间直接付完整长和代价的关键，不需要假设小盒独立。

**卷积 Parseval。** \(\int|F|^2=\sum_{n\le2X}\Lambda(n)^2\ll XL\)（\(\Lambda\le\log(2X)\) 及 PNT/Chebyshev \(\sum\Lambda\ll X\)）。对每个盒
\[
 \sum_{N\in\mathbb Z}|c_{\mathcal D}(N)|^2=\int_0^1|FH_{\mathcal D}|^2
 \le\|H_{\mathcal D}\|_\infty^2\int |F|^2 .
\]
每个 \(N\) 的精确覆盖内用 Cauchy 得 \(|S_t(N)|^2\le C L^3\sum_{\mathcal D\in\mathcal C(N)}|c_{\mathcal D}(N)|^2\)。扩为所有盒求和，每个深度三元组的 Parseval 总量由 (3) 控制；深度三元组至多 \(O(L^3)\)。于是
\[
 \sum_{X<N\le2X}|S_t(N)|^2\ll_{M,B}L^6 X^3 L^{-M-1}.
\]
给定 \(A\)，选择 \(M>2A+6\) 即得 (2)。所有隐常数对变区间统一。

**恢复 \((r,j)=1\)。** 由于 \(r\) 为素数，删 \(r\mid j\)。在全部固定域，\(r^2s=m\le4X/3\)，每个 \(r\) 有 \(O(X/R^2)\) 个可能 \(s\)（\(X/R^2=L^{2B}\to\infty\)）。所有这样的 pair 数 \(\ll (R/L)X/R^2=\sqrt X\,L^{B-1}\)。每个 \(N\) 的绝对删项损失至多这个数乘 \(\Lambda(n)\le O(L)\) 与有界 \(a,w_t\)，即 \(O_B(\sqrt X L^B)\)。均方损失 \(\ll_B X^2L^{2B}\)，小于任意固定对数节约的 \(X^3\) 尺度。故加上 \((r,j)=1\) 的 \(S_t^*(N)\) 仍满足 (2)。

## 3. 应用于 B10 的 \(M_t\) 与 B9 的真实锐核

对 \(r,m\) 取原目标区间，对 \(j\) 用全部 \(\mathcal J\)，取 \(a(r)=1\)。即 \(M_0=S_0^*\)，而
\[
 M_1(N)=S_1^*(N)-\log(J_N/J)S_0^*(N).
\]
因 \(1\le J_N/J\ll_B1\)，(2) 直接适用，证明 (1) 的前两项。

下面不依赖 \(N\) 为 primorial，直接处理真实 \(E_{\rm sub}\) 的短 Euler 核。先看 \((r,N)=1\)：若 \(r\mid N\) 则 \(r\mid n\)。\(\Lambda(n)>0\) 意味 \(n=r^k\)。因 \(B>0\)，对整个域
\[
 r^2\ll X/L^{2B}<X/3,\quad r^3\gg X^{3/2}/L^{3B}>2X
\]
最终一致成立。\(n\in[N/3,2N/3]\subset[X/3,2X]\)，所以 \(k\le2\) 与 \(k\ge3\) 均矛盾。在本域可无损去掉 \((r,N)=1\) 条件（非单位类项完全为零）。

\(\alpha_N\) 对充分大 \(X\) 单调，\(j\le2J\)。令 \(Y=\lfloor2L^{B+D}\rfloor\)，则 \(d\le j/\alpha_N\implies d\le Y\)，且 \(r>Y\) 一致，故 \((d,rN)=1\iff(d,N)=1\)。交换全为有限的求和得
\[
\begin{aligned}
E_{\rm sub}(N)&=-\sum_{d\le Y}\frac{\mu(d)}{\varphi(d)}1_{(d,N)=1}
 \left(S_{1,d}^*(N)+c_d(N)S_{0,d}^*(N)\right),\\
c_d(N)&=\log\frac J{d\alpha_N}.
\end{aligned}\tag{4}
\]
此处 \(S_{t,d}^*\) 用相同 \(r,m\) 区间，取 \(a(r)=(r-2)/(r-1)\)，并额外限制 \(\mathcal J_N=\mathcal J\cap[\lceil d\alpha_N\rceil,\infty)\)（整数端点等号的对数权为零）。这是 (2) 允许的任意变端点。\(c_d(N)=O_{B,D}(\ell)\)（\(\log(J/\alpha_N)=(B+D)\ell+O(1)\), \(1\le d\le Y\)），而 \(1_{(d,N)=1}\) 始终保留为 \(N\) 依赖掩码，绝未假定可从 Fourier 和删去。

还需核系数总和：
\[
 \sum_{d\le Y}\frac{|\mu(d)|}{\varphi(d)}
 \le\sum_{d\le Y}\frac1{\varphi(d)}
 =\sum_{k\le Y}\frac{\mu^2(k)}{k\varphi(k)}\sum_{j\le Y/k}\frac1j
 \ll1+\log Y\ll_{B,D}\ell .
\]
中间恒等式来自 \(d/\varphi(d)=\sum_{k\mid d}\mu^2(k)/\varphi(k)\)；延伸 \(k\) 到无穷的非负和 \(\prod_p(1+1/[p(p-1)])\) 收敛。因此在 \(\ell^2(X,2X]\) 上对 (4) 用三角不等式，掩码范数至多 1，得
\[
 \|E_{\rm sub}\|_2\ll_{A,B,D}\ell(1+\ell)X^{3/2}L^{-A}.
\]
因为 (2) 中 \(A\) 可任意提高，吸收 \(\ell^2\) 后即完成 (1)。

**边界说明。** 此处用的是实际的单素数导子共振 \(r\mid m\)、固定多对数幂近平方根区间、中央 \(m\) 窗口的锐核，并未给其他导子、\(r\nmid m\) 或其他 \(m\) 窗口的全和作估计。

## 4. 例外集与小 primorial 倍数

对任意固定 \(K,T>0\)，用 (1) 的指数大于 \(2K+T\) 并按 Markov/Chebyshev 不等式，得
\[
 \#\{X<N\le 2X:\ \max(|M_0(N)|,|M_1(N)|,|E_{\rm sub}(N)|)>N/(\log N)^K\}
 \ll_{K,T,B,D} X/(\log X)^T.
\]
因为 \(N\asymp X,\log N\asymp L\)，用任意固定 \(K>1\) 得这一真实子层对几乎所有整数（从而几乎所有偶数）小于旧 \(N/\log N\) 临界预算任意要求的对数幂。也可按 \(M_0,M_1\) 分别取不同指数。它们的均方小量本身不是控制全 \(E_{\rm high}\) 的信息。

若只看 \(P_y=\prod_{p\le y}p\) 的倍数且 \(P_y\le L^C\)（固定 \(C\)），该集合在 dyadic 区间中至少 \(\gg X/P_y\) 个目标。选 \(T>C+T'\)，则相对例外比例 \(\ll L^{-T'}\)（任意固定 \(T'>0\)），对这些 \(P_y\) 统一。由 \(\log P_y=\vartheta(y)\sim y\)，该条件对应 \(y\le(C+o(1))\log\log X\)。若只限制偶数，\(y\ge2\) 的 primorial 已偶，或乘以 2 不改变比例阶数。更一般地，这一结论适用于任何至少 \(X/L^C\) 个目标的集合。

但 B9 的真正 primorial 障碍为 \(N=P_y\asymp X,\ y\asymp\log X\)。大 primorial 相邻比是下一个素数，最终大于 2；dyadic 区间内至多一个真正 primorial。无论固定任意大 \(T\)，\(X/L^T\) 都远大于 1，因此 (1) **完全不能排除这些 primorial 全部落在例外集**。对于多于任意固定对数幂阶的稀疏 primorial 倍数集合，也不提供相对比例保证。不能把均方结果误宣称攻克 B9/B10 的点态奇偶障碍。

## 5. 复验

同目录 [verify-B12.mjs](verify-B12.mjs) 实际在 V8 运行、输出 [verification.json](verification.json)：
- \(X=16384,B=.7,D=.05\)，29 个不同目标（含 primorial \(30030\) 与普通偶数、奇数），逐项显式算 \(\mu,\Lambda,\phi\) 与真实 Euler ramp；和精确 dyadic 三坐标分箱、\(r\mid j\) 删除再套 (4) 比较。共遍历 223170 个盒切片，162 次非零共素修正，203 个实际截断核项；\(M_0,M_1,E\) 最大误差分别不超过 \(4.6\cdot10^{-13},9.1\cdot10^{-13},1.2\cdot10^{-12}\)。错误去掉 \((d,N)\) 掩码时最大差约 117.287，故该掩码不是形式多余。
- 独立 512 点离散 Parseval 复核一个固定盒卷积，时域总平方 1583.8192013226765、频域乘积均值 1583.8192013226667，绝对差 \(9.8\cdot10^{-12}\)。该有限频点最大值**不**用作连续 \(\|H\|_\infty\) 的认证。
- 有限样本是代数和端点复验，不取代 Davenport 或例外集解析证明。未运行 Lean，不作形式化完成的声明。
