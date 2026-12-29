# 第十七轮：实际倒数短多项式障碍与宏观主弧突破

2026-12-29 17:32（北京时间）。**尚未证明强哥德巴赫。** 两线已不只改变旧假设：A 对真实 Dirichlet L 的短 reciprocal 替换给出定量障碍；B 在 GRH 下解决了上轮明确留下的宏观主弧模块。

## A17：固定幂长倒数多项式在近临界线的均方残余

[完整证明](A17-block-obstruction/RECIPROCAL_BLOCK_OBSTRUCTION.md)、[代码](A17-block-obstruction/verify.mjs)。设 q 为趋于无穷奇素数，L=log q，σ=1/2+1/L，0<a<a'<b<1。对任意长度≤q^a 的 Dirichlet polynomial Mχ（系数至多固定 q 幂、可随χ但不可随 t 变），选 q-dependent 非负归一 bandlimited power-sinc 权 w，其 Fourier support≤δL，\(\delta<\min(a'-a,1-b)/2\)，配测试块
\[
B_\chi(t)=\sum_{q^{a'}<j\le q^b}\mu(j)\chi(j)j^{-\sigma-it}.
\]
每个 χ 的 M 与 B 完全带限正交。真 \(1/L(\sigma+it,\chi)\) 与 B 的配对，则用 GRH 将 t 对应 contour 移至 Re(s)=2、绝对收敛 Dirichlet series，再把 entire Fourier weight 投回原线；权支持使参与的 n,j<q/2。对奇角色平均，\(\mathbf1_{n=j\bmod q}-\mathbf1_{n=-j\bmod q}\) 恰为整数对角；对全primitive则 −1/(q−2) 项绝对 o(1)。GRH 近线 log derivative 积分给 reciprocal 粗界 \((2q(2+|t|))^{C_0\log L}\)，sinc 大 t 的极高次尾吸收该增长，在 H=C loglog q 内的误差 o(1)（C 为足够大固定常数，**不宣称原 A16 的100必足**）。Cauchy 得
\[
\int_{-H}^{H} w_q(t)\mathbb E|1/L(\sigma+it,\chi)-M_\chi(t)|^2dt
\ge \frac3{\pi^2}(e^{-2a'}-e^{-2b}) L+o(1).
\]
此为**均方**下界，不是均方根；真 L family 的结论，针对 stand-alone reciprocal approximation，不推出 joint ratios 误差大。主审重跑 25801 exact finite checks。

进一步（主审）：用 sinc-power 权以宽 H/2 构造并卷积均匀密度 H⁻¹1_[−H/2,H/2]，带宽不增、归一权≤1/H、尾在 |t|≥H 仍由 |t−u|≥|t|/2 给相同型指数预算，只增固定 C。相同证明给普通无权时间平均均方 \((2H)^{-1}\int_{-H}^H \mathbb E|F-M|^2\gg L\)。详见后续 A18 的补论；即使不卷积，原权 sup≪√(L/H) 已推出普通均方≫√(L/H)。

另 GRH 给实际指数截断 reciprocal \(\sum\mu(n)\chi(n)n^{-s}e^{-n/X}\) 误差 \(\ll X^{-1/(2L)}\exp(C_1L\log L)\)，取 \(X=\exp(KL^2\log L)\) 足够任意 inverse power（粗充分长度，不是最优）。AFE numerator 的自然长度 q^{1/2+o}，短 reciprocal 长 a<1/2 可强制整数对角，但所有固定 a<1 的独立 L² 替换已被排除；长乘积同余的 off-diagonal 真实符号仍待攻。A18 研究 (L\cdot M-1) 的 ordinary mollification 更强障碍，尚待全文。

## B17：宏观 comparison/major arc 的 GRH 估计

[完整证明](../17-major-arc-characters/B17/B17-major-arc-GRH-zh.md)、[代码](../17-major-arc-characters/B17/verify-B17.mjs)。实用范围是原 Hughes [§8 p.36–37](https://arxiv.org/pdf/2612.15815v1) admissible α、rough β、平衡 M,N'=X^{1/2+o}、|ν|∼X、所有实际端点 ν-unit，band primes ⊥ν；使用 GRH（本项目外部机器核验输入）而非声称无条件新证明。在该范围任意固定 D 有
\[
|Q_Y^{maj}|\ll XY(\log X)^{-D}.
\]

原固定 shift 把大分母 q≪|ν|L^A 的相位展开为六角色，会付不可接受的 q^6 与大量弧代价。修复：

1. 统一 pullback \(\phi=-\nu\theta\bmod1\) 的 |ν| 个等权原像，精确提取 \(\nu\mid U-V\)，剩小弧 M1 和 quotient phase。对小分母 r0，分 j=(U−V)/ν mod r0，q=|ν|r0 下仅 r0 个 residue shift pairing；Cauchy 用 counting norm 无 q 因子。(a,b) 的小分母相位用 mod r0 有界 ℓ¹ 角色展开。宏观尺度 X/ν∼1 保证双 Mellin kernel 的频率和 L¹ 预算只有对数幂。
2. \(d=(m,q)=(U,q)\mid r_0, d\perp\nu\)，Q=q/d≥|ν|∼X，gcd class 与 units mod Q 一一对应。这处理了 m 含小分母素因子的情况。精确 Parseval：\(\|F\|_2^2=\sum_d\varphi(Q)^{-1}\sum_{\chi\bmod Q}|B_\chi M^{(d)}_\chi N_\chi|^2\)。
3. 普通角色正交给 MN 均方 ≪X⁻¹ d⁻¹ log^C X。抽一个 band prime polynomial，对 K 次高矩取 \((2P)^K<X^{1-\eta}<Q\)，故 congruence=integer equality，unique factorization 得 k!(2/P)^k。阈值 log^{-A_s} 下 exceptional characters ≤X^{1/8}（C_flat 可选大）。典型部分直接省对数。
4. 稀有角色部分以 GRH 的**稀疏 dual Gram**：对不同 χχ̄′ nonprincipal，平滑权 Mellin shift 到 1/2+δ 与 GRH subpower 界给 offdiag \(\ll (N')^{1/2+\delta}Q^\delta\)，行和 o(N')，故稀有 χ 的 β normalized energy 总量≪log^{2C} X，除以 φ(Q) 给 X⁻¹（带对数因子）。实际 α 的 rough μ 用 GRH reciprocal Perron+smooth convolution；大 smooth factor Rankin 仅亚幂节约，足以给 M 任意 log saving/d；**不假装有幂节约**。结合 rare 角色能量得到所需总体 X⁻¹ log^{-D1}。
5. 外尺度 \((YX)^2\cdot X^{-1}\cdot Y^{-1}=XY\)，全部小 r0、频率、d 素因子成本仅对数幂，取 D1 足够大。此处不是原模型粒度下的虚假 major arc 丢失。

独立主审复核 GRH subpower 的 BC+three-lines 证明及引用、rare Gram smooth majorant、exact gcd-class、t/u Fourier tail。实跑原脚本2070 shift、4764非单位、414 gcd norm、50高矩3385 products均通过；另[独立相位/norm检查](../17-major-arc-characters/root-lift-check.mjs) 208673 项（相位 double 容差1e−8、gcd整计数）通过。非渐近/Lean验证。

B16 的 raw−comparison 有号图已证，本轮 B17 的 comparison 本身已在相同明确 block 上有任意 log saving。故下一步是严谨组装**平衡单位版本的原 Thm28 双线性估计**，不是说所有真实 Goldbach 剩余项已控。仍须全边界/符号/碰撞；若组装通过，继续不平衡端点：在 A>B 时交换 root matrix 两行以较短坐标作规范逆元，第一坐标线性 form ρ=C/u=η−ν/(uv)，同样 bounded derivatives；rare χ 阈值选择更小正幂以适应 N'≥X^1/6。此前用户希望创新而不拘泥原路线；这是现有可严格验证的推进，不宣称完整反射/全部 Type I 或猜想。 
 
本轮没有新增实际 Lean 编译。