# 第十九轮：真实偶模全奇角色与原 Type II 的全部幂范围

2026-12-29 17:39（北京时间）。**强哥德巴赫仍未证明。** A19 将之前 prime conductor 的真实平均下界移到实际 even target N，B19 将已经证成的宏观双线性估计从平衡块推广到原 Thm28 的全部幂尺度（仍明确单位端点、使用 GRH）。

## A19：复合偶模全部奇角色的 actual inverse/product 下界

[完整证明](A19-all-odd-extension/ACTUAL_EVEN_MODULUS_EXTENSIONS.md)、[有限复验](A19-all-odd-extension/verify.mjs)。对 N>2，all odd char mod N 的概率投影，在 units n,j<N/2 时精确为 \(1_{n\equiv j(N)}-1_{n\equiv-j(N)}=1_{n=j}\)。nonunit indices 自由消失；不删低导子。因此 A18 的 bandlimited contour coefficient projection 无条件推广，sum 仅 coprime j。rough n 中排除 p|N 且 p>N^a 的至多1/a个分母素数，prime weighted measure loss O_a(N^-a)，所以同 \(\mathcal S(a,b)/(1+\mathcal S(a,b))\) limit；common coefficients，a≤1/2 的显式 >3/64 仍成立。

A17 的 GRH inverse 亦可推广 character-specific common-in-t coefficients。Imprimitive χ*=conduct r|N，额外有限 Euler factors 在 Re s>0 非零、inverse ≤N^C，primitive log-derivative 以 η=1/log N 控住 r≤N；全部 inverse growth 仍 \((2N(2+|t|))^{C_0\log\log N}\)。H=C loglog N 足够控制尾（不声称 A16 固定100）。测试 block 的平方自由主质量由
\[
\sum_{n\le x,(n,N)=1}\mu^2(n)=\frac6{\pi^2}\prod_{p|N}\frac p{p+1}x+O(\tau(N)\sqrt x)
\]
严格得出。ordinary all-odd 均方为
\[
\frac1{2H}\int_{-H}^H\mathbb E_-|1/L(\sigma+it,\chi)-M_\chi(t)|^2dt
\ge(1-\epsilon)\frac3{\pi^2}(e^{-2a'}-e^{-2b})\log N\prod_{p|N}\frac p{p+1}-o(1)
\gg \frac{\log N}{\log\log N}.
\]
Mertens及 p>log N 真素因子数控制乘积下界；\(\tau(N)N^{-a'/2}=o(1)\)。主审重跑 21286 finite exact checks。**这是 actual all-odd family，不能无证明删低导子后宣称同样精确投影，更非 actual joint ratio error 下界。**

## B19：扩展到原 Theorem28 全部 M,N′≥ X^{1/6}

[完整证明](../19-unbalanced-unit-bilinear/B19/B19-unbalanced-unit-bilinear-GRH-zh.md)、[整数复验](../19-unbalanced-unit-bilinear/B19/verify-B19.mjs)。复核 [Hughes Theorem24/28](https://arxiv.org/pdf/2612.15815v1)。在 B18 其余条件不变下，\(X=MN',\ M,N'\gg X^{1/6}\)，得到同一 GRH amplified bilinear 估计 \(\ll X\log^{-D}X\) 任意固定 D，宏观 |ν|∼X 正负，实际 unit endpoints。

Root 计数改用**较短的物理长度**作模逆元基：
- A=d0YM≤B=N′ 时 B16 证法的累计误差 \(\tau(\nu)(B+A) A^{.99} S^3\ll AB X^{-1/600+o(1)}\)，无平衡损失。小 gcd 非单位参数附加 \(X^{1/400}\ll u^{.015}\) 仍足；坏 gcd/大 e 同直接约束，精确主密度仍 φ(ν)/ν。
- 若 A>B，改用 0≤Dν<v 的第二行规范，交换两行得到 det -ν，短 v 上直接计数。ρ=C/u=η−ν/(ABst)、η=Dν/v。\(\tau_1=z_1-\rho z_2,\ \tau_2=z_1-\eta z_2\)。物理位置第一坐标/A 为 \(s\tau_2+\nu z_2/(ABt)\)，第二/B 为 \(t\tau_2\)。合法区域 τ2∈[1/2,2]、τ1∈[1/16,16]、|z|≪d0Y。其边界条带导数有正下界，goodness ρ 断点变为 η=ρ*+ν/(ABst) 的 Lipschitz 曲面；原 model Theorem24 允许 arbitrary real ρ（并非必须[0,1]）。固定 s,t，根相位−ρ 的模1平移保测度，坏边估计照旧。原网格 X^-1/3600、O(X^1/1200)盒，累计根误差 X^-1/1200+o，足够长迹 (X^{-1/4000}) 幂省。
- B17 rare character Gram 采用更小阈值 |E|≤X^{1/20}，可通过高矩和更大 C_flat 得到；δ=1/200，N′≥X^{1/6} 时 offdiag row bound/diagonal≪X^{.05−(1/6)(.495)+.005+o}=X^−.0275+o。其它 primitive orthogonality、admissible μ log savings 与 B18 碰撞/归一化没有平衡限制。

主审实跑 9152 第二行规范 roots（2020 非单位扩展格）、9152 反枚举相符、292864 相对坐标、9152 规范调整、7132 单位 phase。**因此 B16–19 在 units + GRH 下真正覆盖原 Theorem28 的全 Type II 尺度且宏观负反射符号无碍。** 未给 Type I/完整 reflected sieve 的实用结论。

## 第二十轮

B20 正在把原 §3 Type I、Vaughan rough 恒等式和 B19 组合成 central unit-amplified reflected prime vs Cramér 估计。初步方案：P=N−n>0，n⊥N⇔P⊥N；放大 F(P)=∑_{ah=P}ξ(a)γ(h) 并在 γ 中直接加入 1_{(h,N)=1}，避免原按 rad(N) 大量余类拆分。Type I y⊥N、P≡N mod y，标准大筛 lemma21/22 的 1/φ 预算统一；Lemma23 的 coprime rough kernels 使用 P N≤O(X²)，prime factors>Z 的代价仍 O(L/Z)，log n 用 Abel 处理，不用固定 shift 的 log n≈log P。模型仅小素数 p≤w,p⊥N 排容。待严审完整稿。即使该 amplified comparison 成立，也要特别处理没有标记 band prime 的数、真实 sieve 权、目标正性。A20 转 joint ratio 的实际带限 numerator-weighted projection 和临界长同余问题；不再只找孤立 mollifier 障碍。

没有新增实际 Lean 编译。