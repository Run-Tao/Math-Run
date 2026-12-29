# 第十八轮：常规 mollifier 的无条件能量障碍，以及宏观位移双线性定理

2026-12-29 17:37（北京时间）。**仍未证明强哥德巴赫。** A18 与 B18 是独立结果：一个是实际 L family 的无条件下界，另一个是 GRH 下的明确双线性定理。不能把后者称为完成真实素数筛的全部工作。

## A18：普通时间均方中的系数能量

[完整证明](A18-ordinary-mollification/ORDINARY_MOLLIFIER_OBSTRUCTION.md)、[代码](A18-ordinary-mollification/verify.mjs)。q 为奇素数，σ=1/2+1/log q，Pχ(s)=∑_{d≤q^a}c_dχ(d)d^{-s}，0<a<b<1，系数公共且至多固定 q 幂。令 \(A_q(j)=\sum_{d|j,d\le q^a}c_d\)、\(B_q(j)=A_q(j)-1_{j=1}\)。对奇 χ 概率平均及普通时间均方：
\[
\frac1{2H}\int_{-H}^H\mathbb E_- |L(\sigma+it,\chi)P_\chi(\sigma+it)-1|^2dt
\ge(1-\varepsilon)\sum_{j\le q^b}|B_q(j)|^2 j^{-2\sigma}-o(1).
\]
只要求 H→∞（可任意慢）或足够大固定 H。**无条件**：nonprincipal L 无 pole、周期和 O(q) 的 Abel 估计足够将 contour 右移到绝对 Dirichlet series，再回移 bandlimited entire 平滑权。奇 χ 的正负同余在短索引 n,j<q/2 上精确为整数对角；公共系数必要。利用 \(\|D-Q\|^2\ge0\) 做 exact coefficient projection，无除以可能小的测试范数。卷积均匀 flat-top 密度保带宽并使 sup≤1/[2(1−ε)H]；尾超固定多项式小，故是普通时间均值而非仅特殊小窗口。

rough n>1、每个 prime>q^a 时只有小因子1，A_q(n)=c_1；常数频率 c_1−1。完成平方给能量≥\(S_{q,a,b}/(1+S_{q,a,b})\)，S 是 q^a-rough n≤q^b 的 n^{-1−2/L} 和。PNT 及 finite product weak convergence 给显式极限
\[
\mathcal S(a,b)=\sum_{k\le b/a}\frac1{k!}
\int_{u_i>a,\sum u_i\le b}\frac{e^{-2\sum u_i}}{u_1\cdots u_k}\,du_1\cdots du_k.
\]
prime 项正，重复 prime 贡献 o(1)，可取 b→1、ε→0 得普通均方 liminf≥S(a,1)/(1+S(a,1))>0。a≤1/2 时 b=.75,ε=.25 给严格显式下界 >3/64。若系数仅 q^o(1)，全primitive/偶非主也可控制去主项 error，不能将奇 χ 的任意幂系数结论全推广。附录用 flat-top 方法将 A17 真 reciprocal 的 GRH 下界升级为普通时间均方≥(1−ε)(3/π²)(e^{-2a'}−e^{-2b})log q−o(1) (H=C loglog q，足够大常数)。主审重跑 19231 exact comparisons。

这排除 fixed submodulus (L\cdot P\to1) 的通常均方策略，仍不排除联合比值带符号 cancellation。不能称实际 ratios 估计被否定。

## B18：平衡单位版本的宏观 shift amplified Type II

[完整证明](../18-balanced-unit-bilinear/B18/B18-balanced-unit-bilinear-GRH-zh.md)、[代码](../18-balanced-unit-bilinear/B18/verify-B18.mjs)。对照 Hughes [Theorem28 与 §8 p.29–36](https://arxiv.org/pdf/2612.15815v1)，组装 B16+B17。设 X=MN′, M,N′=X^{1/2+o}、正/负 ν 满足 |ν|∼X；原 bands 排除 p|ν，α admissible rough μ（rough part >X^δ）、β rough 且有界对数幂、双方端点⊥ν、ξ 乘法 band 权、γ 任意有界 h∈ℤ。已严格得 GRH 下任意固定 D：
\[
\boxed{\sum_{h\in\mathbb Z}\gamma(h)\sum_{a\in\mathcal B}\xi(a)\sum_{mk+\nu=ah}\alpha_m\beta_k\ll X(\log X)^{-D}.}
\]
常数与阈值在宏观范围内统一、ν 符号不影响。Cauchy 后 h∈长度 O(X/Y) 的整数区间，h=0 因单位限制无项。raw 共素数碰撞用 τ4 删除最大因子，d⊥a 因 a⊥ν，AP 同余单类 O(X/(Yd)+1)，故非互素 a,b 总误差 log-scale/f；comparison 同尺度由 ν|bk'−aℓ' 的 modν 单类与 O(ν) 窗得 O(1) 配对。coprime 原整数等式与 determinant raw 精确等价。消 ξ 通过随机 unimodular prime σ（只在 coprime pairs），不假设真实素因子独立。

非零 t 的 physical endpoints primitive 由 p>Z、p⊥ν,D、p|t/ν 且 0<|t/ν|≪Y≪Z 的矛盾；t=0 在 raw coprime 无项，在 comp 两侧独立绝对界 XL^{2C+3+3A0}。Fσ 的归一 norm 与 sup 满足 B16；放大 D 的精确权 \(C_*^2/d_0\prod_i[V_i(J+1)]^{-1}\cdot d_0/D=\prod_iV_i^{-2}\,J!/(V_i^J D_i)\)，ordered harmonic draw 合法质量≤1，碰撞损 O(J²/f)，O(L) 层不产生 |ν| 因子。B16 图 pairing 和 B17 comp 各任意 log savings，Cauchy 与 dyadic 层收束。

主审实际重跑 239504 个整数等式（506 负 h）、1656 t=0、11716 primitive 与端点关系、132 harmonic draw/collision 核验通过；测试非整个渐近证明或 GRH Lean 验证。

**意义：** 这是明确宏观负位移可用的 amplified Type II 模块，而不是只在 fixed shift 的原文引用。尚缺完整不平衡范围（B19 正在独立升级）、Type I 和真实 reflected sieve amplification 的单位/区间/非标记端点、与此前 Huang–Li S2 或其他 Goldbach 充分条件的桥。即使全部 Type II 可移植，原文针对 arbitrary multiplicative f 的误差级别也不能直接识别只有 N/log N 的对数加权 Goldbach 主项。尤其真正 prime m=N−p 不含任何 band mark，不能用 marked-support 取消冒认已控制 prime 本身。

## 第十九轮及后续

A19 扩展 A17/18 到全部偶数 N modulus 的 all odd family（有 imprimitive），精确短索引奇投影仍成立；另要求继续 joint-ratio 的实际 numerator-weighted/频率投影路线。B19 交换行使较短物理坐标作为规范 root modulus，把 unit Type II 推向原 M,N′≥X^{1/6} 全范围，待全文核验；B20 试审 Type I 的 reflected amplified prime-vs-Cramér：在单位支撑 P=N−n⊥N 等价 n⊥N，F=band product×cofactor 时直接加入 γ(h) 的单位指示而非 mod rad(N) 巨大分类；small conductor/rough Euler kernels、log n 通过 Abel 处理，仍需完整证明。两线本轮无新增实际 Lean 编译。