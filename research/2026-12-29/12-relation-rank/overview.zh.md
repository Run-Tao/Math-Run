# 第十二轮｜相位格秩障碍与真实平衡子层均方

**强哥德巴赫仍未证明。** 本轮两条线分别得到加强的几何必要条件和实际有号素导子子层的 almost-all 均方估计。两者范围明示，均未新增 Lean 编译。

## A｜用 pivot 对齐相位：至少三或四条独立关系

[完整定理](A12-pivot/PIVOT_PHASE_RANK_OBSTRUCTION.md)，[精确程序](A12-pivot/verify.mjs)。

固定有限的正频单位根重数谱（含共轭，权2），\(d_j\ge1.39,\ g_j\to+\infty\)，且在同一真模数/物理高度受 HB 低根数限制，至多一个正根 \(d<2.78\)。假如跨尺度早期上界与目标饱和成立，设有限关系格 \(\mathcal L=\{k:k\cdot g_n\text{ 有限收敛}\}\)（取稳定子序列）。则
\[
\boxed{\operatorname{rank}\mathcal L\ge3;\quad \text{无低衰减根时}\quad \operatorname{rank}\mathcal L\ge4.}
\]
不再只需要一条短关系。是真实阈值适用的**有限谱必要条件**，不是已经证明真实零点不能有这些关系。

关键：A10 局部 Haar 陪集 \(Kz=\phi\bmod2\pi\) 中，任意满秩 pivot 列集 \(P\) 可将其余相位全置零，解 \(K_P z_P=\phi\)。早期幅值 \(p_j(t)=2e^{-d_jt},M(t)=\sum_jp_j(t)\)。取半尺度从右的 Haar 连续极限（不跨未证端点），每个满秩列集必须满足
\[
\sum_{j\in P}p_j(1/2)\ge\frac{M(1/2)-1}{2}.
\]
删掉任一单列仍保秩：否则有 rational 行组合仅支撑该坐标，饱和格含 e_j，与高正频发散矛盾。所以有唯一低根时可选择全高根的主元。用有理 \(q=2.003<e^{.695}\)，无低根 rank≤3 的 Haar 点贡献 \(>q^2-12/q^2>1.01\)；有低根 rank≤2 的贡献 \(>q^2-2+2/q-8/q^2>1.01\)。主审独立精确核三项，代理 5040 项有理回归。

进一步：关系格联合支集至少4（低根在内）、5（低根在外）、7（无低根）；对任一早期低权坐标集合，不足主元半质量则补集中必有一条独立关系。若 \(J\) 个根分成 \(m\) 组有界差频簇，中心关系格 \(\mathcal L_c\)，则 \(\operatorname{rank}\mathcal L=J-m+\operatorname{rank}\mathcal L_c\)，明确分离簇内差值与真正的跨簇关系。另有 zonotope 覆盖充足条件（可对齐所有相位则不可能饱和）。早期跨尺度有效统一有限谱仍待真数论误差控制；若实根或 bounded-g 项、额外χ、未控尾存在，不应用此结论。

## B｜真实平衡子层：任意对数节约的无条件均方

[完整定理](../12-mean-square/B12/B12-mean-square-zh.md)，[复验脚本](../12-mean-square/B12/verify-B12.mjs)，[实际输出](../12-mean-square/B12/verification.json)。

对任意 \(N\) 取 \(R_N=\sqrt N/\log^B N,J_N=N/R_N,\alpha_N=\sqrt N/\log^D N\)，r素数在 \((R_N,2R_N]\)、\(m=rj\in[N/3,2N/3]\)、\(n=N-m\)、\((r,j)=1\)。实际有号 \(M_t(N)=\sum \Lambda(n)\mu(j)(\log(j/J_N))^t,t=0,1\)。对于偶数 N，此处锐 ramp 的真原始导子子层
\[
 E_{\rm sub}=-\sum_{r,j;(r,N)=1}\Lambda(N-rj)\mu(j)\frac{r-2}{r-1}T_{rN}(j/\alpha_N).
\]
不使用 primorial 的核渐近，得任意固定 A>0
\[
 \sum_{X<N\le2X}(|M_0|^2+|M_1|^2+|E_{\rm sub}|^2)\ll_{A,B,D} X^3/\log^A X.
\]

证明：用三个目标可变的 r、m=rj、j 区间树的精确不交二叉盒分解，每目标 \(O(\log^3X)\) 盒，固定树深度三元组全部 pair 总数 \(O(X/\log X)\)。固定盒 Fourier \(H\) 内层 μ(j) 由一致 Davenport，限定在交集整数区间，日志权有界变差。故 \(\|H\|_\infty\ll_A X/\log^{A+1}X\)，同时不超过盒 pair 数；两界相乘再按不交盒相加避免损失盒总数；与 Λ Fourier 做卷积 Parseval，吸收 \(O(\log^6X)\) 层级开销。\(r\mid j\) 每目标删除绝对误差 \(O(\sqrt X\log^B X)\)；\(r\mid N\) 的原加权项实际为零（\(r^2<N/3,r^3>2N\)）。在真锐核中 \(d\le2\log^{B+D}X<r\)，把 \(T\) 精确展开成有限短 \(d\) 和，保留真实 \((d,N)=1\) 0/1 掩码并增 j 下端点，\(\sum_{d}|μ(d)|/φ(d)\ll\log\log X\)，全部误差可吸收。

因此任意固定 K,T>0，例外目标 \(\{|E_{\rm sub}|>N/\log^K N\}\) 至多 \(O_{K,T}(X/\log^T X)\)。限制在 \(P_y\le\log^C X\) 的小 primorial 倍数，亦有任意对数的相对例外节约。**不控制真正单个 \(N=P_y\asymp X\) 的极端 primorial**（dyadic 区间至多一个，可全部处于例外）；不包含其他导子、\(r\nmid m\) 或其他 m 区域，不是全 Goldbach。经典 almost-all Goldbach 已存在，不声称整体新优先权。

实际 V8 29 目标、223170 盒、162 个非零共素修正，M0/M1/E 两种求和一致至 1.2e−12 以下；错误删 \((d,N)\) 掩码差高达117.287；单盒离散 Parseval 一致。样本验证不替代 Davenport 解析定理。

## 下一轮

A13 查真正可审计的 HB/Pintz 显式零密度与本秩/权质量条件，判断可否排除更多真实谱而非再增加纯形式条件。B13 尝试将均方方法扩展到全真实双曲 Eα（具体 gcd 掩码分解与 weighted Cauchy），若成功也仅是 almost-all 层面，点态及极端目标仍独立。外部PR之前两份已独立审查，未merge。
