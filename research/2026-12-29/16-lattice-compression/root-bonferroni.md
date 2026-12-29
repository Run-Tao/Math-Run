# B16-root：完整 \(\nu\) 单位掩码的短除数 Bonferroni 扩展

2026-12-29｜独立备选模块，建立在 [B15 定行列式 root law](../15-normalized-root/B15/B15-normalized-root-distribution-zh.md) 的证明上。**这是根计数，不是整图有号迹界，也不是 Goldbach 证明。** 不需假设任何路径顶点分布。

## 定理

保留 B15 的 \(|\nu|\asymp X, A,B=X^{1/2+o(1)}, S\perp\nu\) 且平方自由 \(S=X^{o(1)}\)，矩形区间及指定矩阵余类 \(M_0\bmod S\)。写
\[
D=\frac{AB}{\zeta(2)|SL_2(\mathbb Z/S\mathbb Z)|}\rho_\nu,
\quad\rho_\nu=\prod_{p\mid\nu}\frac{p-1}{p+1},
\qquad b=|I_1||I_2||I_3|.
\]
给定长度（允许随 X 增长）不超过 K 的任意 primitive 整向量列表 \(\mathcal Z\)。要求每个 root 的新规范坐标物理位置都满足 \(\gcd(uz_1-Cz_2,\nu)=1\)，即对每个 \(p\mid\nu\) 排除 \(s_p\) 个模 p 的 \(C/u\) 值，\(s_p\le\min(K,p)\)。设
\[
\mathcal T=K(1+\log\log\log X)+\log\log X=o(\sqrt{\log X}).
\]
若某 \(s_p=p\)，则计数与 main product 都恰为 0；否则，对任意固定 \(D_0>0\)，有
\[
\boxed{
\mathcal N_{\rm all}=Db\prod_{p\mid\nu}(1-s_p/p)
+O_{D_0}(D e^{-D_0\mathcal T}+AB X^{-c+o(1)})}
\]
其中 c>0 为绝对可选固定小常数，例如 1/100000；统一于列表、上述 mod S 余类及任意区间（短区间为绝对误差）。对于固定非零体积 b、足够大的 \(D_0\)，误差相对于主项趋于 0。若把 M0 换为指定 band lines，可在合法模 S 矩阵上求和；同一产品与相应的 line 主密度、同样幂误差（因 S³=X^o）成立。

## 1. 期望产品与组合截断

Mertens 及 \(p>\log X\) 的因子数估计给
\[
\sum_{p\mid\nu}\frac1p\le\log\log\log X+O(1).
\]
因此 \(U=\sum_{p\mid\nu}s_p/p\ll\mathcal T\)。当没有局部无解时，p≤2K 的每个因子 ≥1/p，且 \(\sum_{p\le 2K}\log p=O(K)\)；p>2K 时 \(\log(1-s_p/p)\ge-2s_p/p\)。从而完整独立产品
\[
P=\prod_{p\mid\nu}(1-s_p/p)\ge e^{-C\mathcal T}
\]
对某绝对 C 成立。

取 \(y=\exp(C_y\mathcal T)\) 与整数截断级 \(J\asymp C_J\mathcal T\)（取相邻偶数和奇数），常数只依赖 \(D_0\) 及上述绝对常数。对每个小素因子定义禁止事件 \(E_p\)。有限集合上的 Bonferroni 不等式上下夹住“无禁止事件”计数：对交集 \(\bigcap_{p|q}E_p\)，B15 计数和局部密度相乘给
\[
\#\bigcap_{p|q}E_p=Db\prod_{p|q}s_p/p+O(AB X^{-1/200+o(1)}).
\]
这里 q 平方自由，为最多 J+1 个 p≤y 的乘积，故 \(q\le y^{J+1}=\exp(O_{D_0}(\mathcal T^2))=X^{o(1)}\)。B15 在至多 q³ 个模 q 状态上求和，仍为同样幂误差；统一的慢增长尺度取上界 \(y^{J+1}\)。截断和包含的项数不超过 \((1+\omega(\nu))^{J+2}=\exp(O_{D_0}(\mathcal T\log\log X))=X^{o(1)}\)。

对对应独立产品，上下界差为阶 J 或 J+1 的 elementary symmetric sum，至多 \(U^J/J!\le(eU/J)^J\)。选足够大的 \(C_J\) 给 \(e^{-(D_0+2)\mathcal T}\)。所以所有小素因子掩码计数为
\[
Db\prod_{p|\nu,p\le y}(1-s_p/p)+O(D e^{-(D_0+2)\mathcal T}+AB X^{-1/200+o(1)}).
\]
不曾在实际 root 概率上假设独立；独立产品只来自 B15 对有限交集的已证密度。

## 2. 中等和大素因子的去除（保住 S 密度）

不能直接对 p>y 用不含 S 的粗计数并声称相对主项小，因为 S 可能远大于 \(\exp(O(\mathcal T))\)。分成 y<p≤X^δ 和 p>X^δ，取 \(\delta=1/10000\)。

中等 p 的单禁止事件沿用 B15 的**证明而非只引用其 X^o 结论**。B15 §3–4 的定剩余类矩形误差显式为
\[
O((B/f+A)A^{99/100}(Sp)^3)
\]
每个小 f∣ν，f≤X^.01；累计为 \(AB X^{-1/200+o(1)} (Sp)^3\)。大 f 的直接计数误差 \(AB X^{-1/100+o(1)}\) 不用模数，主项 u 和 f 排容的端点误差亦不增此预算。对模 p 的单位 u,v 与禁止 C/u 状态至多 p³ 个，故总误差 \(AB X^{-1/200+6\delta+o(1)}\)（大 f 项损失 ≤3δ 同样幂省）。B15 CRT 中 S 与 p 互素、模 u 的 determinant 参数仍为单位，Kloosterman 低频上界、主要 Fourier 项及剩余类计数完全照用；没有使用 p=X^o 的另外步骤。于是中等 p 的单禁止事件计数为
\[
Db\,s_p/p+O(AB X^{-1/200+6\delta+o(1)}).
\]
对 p|ν 总和，最多 O(log X) 项，主项合计 ≤ \(Db K O(\log X)/y\)，误差仍幂省。选择 \(C_y\) 充分大（\(\mathcal T\ge\log\log X\) 且 \(K\le\mathcal T\)），主项不超过 \(D e^{-(D_0+1)\mathcal T}\)。

大 p>X^δ 不需要任何模 S 分布。对每个 u，禁止 C∈[0,u) 落入至多 K 个模 p 剩余类，所以最多 \(K(u/p+1)\) 个 C。u 与 ν 共素、C 对应的 v 模 u 是唯一的（只计 C 单位）。v 的盒长 O(B)，每个 C 给 O(B/u+1) 个 v；故全盒事件计数
\[
O(K(A B/p+A^2/p+B+A))=AB X^{o(1)}O(K/p+K/A)
\]
用 A,B=X^.5+o。总计 p|ν, p>X^δ 至多 O(log X) 项，K=X^o，所得 \(AB X^{-\delta+o(1)}\) 足以补偿任意 S=X^o 的主密度。产品缺失部分自身误差也 ≤\(\sum_{p>y}s_p/p\le K O(\log X)/y\)。

实际全掩码计数介于小掩码计数和该计数减去全部中、大 p 单事件计数之间，结合各界即得定理。若 b 固定正、全部局部可行，主密度 \(D=AB X^{-o(1)}\)，P≥e^{-C\mathcal T}=X^o 的倒数，故选 D0>C+1 得相对 o(1)。

## 3. 局限与验证

此定理适用于如 K 为固定常数、K=(log log X)^C，乃至 \(K=o(\sqrt{\log X}/(1+\log\log\log X))\) 的路径规模。若真实 Hughes trace 长度 R 超过此范围，或者归一化的全部路径权绝对质量过大，则本项相对误差并不能直接控制 signed trace。即便各路径都有相对 o(1) 也不构成所需的极小有号总和界。完整格子算子压缩是另一种方案，不能把两者结论混用。

见 [verify-bonferroni.mjs](verify-bonferroni.mjs)，实际 V8 执行 3120 次 BigInt 独立 CRT 密度的精确 Bonferroni 上下界比较（包含局部无解、可行两类）；有限测试不替代 B15 Kloosterman 渐近或此处截断证明。没有新增 Lean 形式验证。