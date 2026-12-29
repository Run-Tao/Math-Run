# B18：原放大 bilinear estimate 的 balanced、单位端点、宏观位移版本（GRH）

2026-12-29｜接 [B16 minor-arc 全格谱压缩](../../16-extended-trace/B16/B16-lattice-compression-and-trace-zh.md) 与 [B17 major-arc 高模归一化平均](../../17-major-arc-characters/B17/B17-major-arc-GRH-zh.md)。这一稿逐步组装 Hughes [arXiv:2612.15815v1](https://arxiv.org/pdf/2612.15815v1) §8 p.29–36 所需的其余 reduction，得到一个**条件性的平衡单位宏观 shift 双线性定理**。可对正负 \(\nu\) 使用（允许 h 的整数符号），补齐同一受限 Type II block；尚未覆盖 Type I、真实反射的全部区间分解/筛 weights、非单位端点或全部不平衡区。不是 Goldbach 证明，不声称独立发表优先权。GRH 为本稿明确使用的假设；B16 部分无条件。

## 1. 定理

\(X=MN'\to\infty,\ L=\log X,\ M,N'=X^{1/2+o(1)},\ |\nu|\asymp X,\ \nu\in\mathbb Z\setminus\{0\}\)。固定原 Hughes bands/放大参数，在 \(f\ge L^{C_\flat}\) 处开始、\(Z=\exp(L^{1-\kappa})\)，保留每 band 的素数 \(f<p\le\exp(L^\vartheta),\ p\nmid\nu\)，\(V_i=\sum_{p\in\mathcal P_i}1/p\asymp1\)，以及 \(2\vartheta+3\kappa<1\)。\(\mathcal B=\{a=\prod_{i=1}^{K}p_i:p_i\in\mathcal P_i\}\)。不同 band disjoint，a squarefree。\(K,K_\flat\) 等参数按 B16/B17 选择（\(C_\flat\) 可在最后增大固定量）。

取 \(|\gamma(h)|\le1\) 任意定义在 h∈\(\mathbb Z\) 的函数，\(\xi(a)=\prod_{p\mid a}\xi(p)\), \(|\xi(p)|\le1\)。\(\alpha_m\) admissible 如原 §8（m 在 \((M,2M]\) 的子区间，\(\alpha_m=m^{iv_0}g_0(s(m))\mu(r(m))1_{r(m)>U_0}\)，Z-smooth part s，Z-rough part r，\(|g_0|\le1,\ |v_0|\le X^{O(1)},\ U_0\ge X^{\delta_0}\) 固定 \(\delta_0>0\)），且只留 \((m,\nu)=1\)。\(\beta_k\) 只留 \((N',2N']\) 的 Z-rough 择定区间且 \((k,\nu)=1,\ |\beta_k|\le L^C\)。原 Theorem28 的实际 \(U=x^{1/5},X\asymp x\) 满足阈值。

**在全 Dirichlet L 函数的 GRH（含 ζ）下，任意固定 \(D_*>0\)，存在原参数范围中充分大的固定 \(K,C_\flat\)，使统一有**
\[
 \boxed{
 \sum_{h\in\mathbb Z}\gamma(h)\sum_{a\in\mathcal B}\xi(a)
 \sum_{mk+\nu=ah}\alpha_m\beta_k\ll X L^{-D_*}.}\tag{1}
\]
阈值不依赖宏观 \(\nu\) 的具体值/符号，统一在所给 \(|\nu|/X\asymp1\) 与平衡 subpower 范围。没有将此条件性 theorem 应用到任何未验证的 pointwise Goldbach 归约中。

## 2. Cauchy、符号与非互素 a,b

令 \(\psi_0\) 为原非负实 smooth dyadic partition 的函数，支撑 [1,4]（只需固定有界的实 cutoff 且形成 partition）。按 a 拆 \(Y\) dyadic；每非空层 \(Y\gg f,\ \log Y\ll_K L^\vartheta\)，层数 \(O_K(L)\)。以 \(\prod V_i^{-1}\) 归一，定义
\[
 T_Y=\Big(\prod_i V_i^{-1}\Big)\sum_h\gamma(h)\sum_{a\in\mathcal B}
 \xi(a)\psi_0(a/Y)\sum_{mk+\nu=ah}\alpha_m\beta_k.
\]
由于 \(X<mk\le4X\)、\(|\nu|\ll X\)、\(a\asymp Y\)，任何有贡献的整数 h 满足 \(|h|\ll X/Y\)，数目 \(O(X/Y)\)；负 h 正常包含。h=0 要求 \(mk=-\nu\)，因 \((mk,\nu)=1,\ |\nu|>1\) 无项。故 Cauchy
\[
 |T_Y|^2\ll (X/Y)Q_Y^{\rm raw},
\]
其中
\[
 Q_Y^{\rm raw}=
 \Big(\prod_i V_i^{-2}\Big)\sum_{a,b}
 \xi(a)\bar\xi(b)\psi_0(a/Y)\psi_0(b/Y)
 \sum_{\substack{(mk+\nu)/a=(rs+\nu)/b\\\in\mathbb Z}}
 \alpha_m\bar\alpha_r\beta_k\bar\beta_s. \tag{2}
\]
此量非负，来自同 h 平方；\(\gamma\) 完全去除；只需 h∈所定义的整数域（不需 h>0）。

对任意 \(a\asymp Y,\ a\perp\nu\)，统一有
\[
 \sum_{h:ah-\nu\in[X,4X]}\tau(ah-\nu)^2\ll (X/Y)L^3.\tag{3}
\]
因为 \(\tau(n)^2\le\tau_4(n)\)，对每个四因子有至少一个≥\(n^{1/4}\)，其余产品 \(d\ll X^{3/4}\)，故 \(\tau_4(n)\le4\sum_{d\mid n,d\ll X^{3/4}}\tau_3(d)\)。若 \(d\mid ah-\nu\)，\((a,d)\mid\nu\) 且 \((a,\nu)=1\)，故 \((a,d)=1\)，h 在长度 \(O(X/Y)\) 区间内有唯一 mod d 类，数 \(O(X/(Yd)+1)\)。求和用 \(\sum_{d\ll X^{3/4}}\tau_3(d)/d\ll L^3,\ \sum_{d\ll X^{3/4}}\tau_3(d)\ll X^{3/4}L^2\) 且 \(Y=X^{o(1)}\)，得 (3)，对两种符号 \(\nu\) 同样成立。Cauchy h 并用 \(\sum_{mk=N}|\alpha_m\beta_k|\le L^C\tau(N)\)，得到每个 a,b 在 (2) 的绝对贡献 \(\ll(X/Y)L^{2C+3}\)。
有共同 prime 的 a,b 数至多 \(\sum_{p>f,p\le4Y}O((Y/p)^2)\ll Y^2/f\)。因此原始非互素 pairs 的绝对总和
\[
 \ll XY L^{2C+3}f^{-1}.
\]

令 \(Q_Y^{\rm maj}\) 为 B17 的全 pairs comparison（与 §8 的 \(H_\nu(bmk-ars;a,b)\) 相同）。此项每 a,b 的绝对贡献 \(\ll (X/Y)L^{2C+3+3A_0}\)，证明是 B16 §7 的统一非互素 comp 修复：\(\nu\mid bk'-a\ell'\), \(k'=mk,\ell'=rs\), \(|bk'-a\ell'|\ll nY\)，由于 \(a,b\perp n\)，每个 \(k'\) 仅 O(1) 个 \(\ell'\)（mod n 唯一类且区间长度 O(n)）；反向也同。用 \(2\tau(k')\tau(\ell')\le\tau(k')^2+\tau(\ell')^2,\ \sum_{j\ll X}\tau(j)^2\ll XL^3,\ |H_\nu|\ll L^{3A_0}/Y\) 即得，非互素时也不变。因此 comparison 的非互素 pairs 总 \(\ll XY L^{2C+3+3A_0}/f\)。

当 \((a,b)=1\)，两有理比等于同一整数 h 精确等价于 \(t=bmk-ars=\nu(a-b)\)：后者 mod a,b 给 \(a\mid mk+\nu,\ b\mid rs+\nu\)，相等来自恒等式，反向显然。令
\[
 D(a,b)=\psi_0(a/Y)\psi_0(b/Y)
 \sum_{m,k,r,s}\alpha_m\bar\alpha_r\beta_k\bar\beta_s
 (1_{t=\nu(a-b)}-H_\nu(t;a,b)).
\]
上文即证（原 (8.1) 的统一单位版）
\[
 Q_Y^{\rm raw}-Q_Y^{\rm maj}
 =\Big(\prod V_i^{-2}\Big)\sum_{(a,b)=1}\xi(a)\bar\xi(b)D(a,b)
 +O(XY L^{2C+3+3A_0}/f),\quad
 \sum_{(a,b)=1}|D(a,b)|\ll XY L^{2C+3+3A_0}. \tag{4}
\]
此步 raw 的整数 h 性质来自 coprime a,b，不能对非互素 pairs 直接假设。

## 3. σ 化和放大图的精确对应

独立为每 band prime 选随机 unimodular \(\sigma(p)\) 使 \(\mathbb E\sigma(p)=\xi(p)\)（在单位圆上两个点的凸组合即可）。乘法延拓 squarefree 产品。coprime 时才有 \(\mathbb E[\sigma(a)\bar\sigma(b)]=\xi(a)\bar\xi(b)\)，故只需对固定任意 σ 一致估 (4) 的 coprime sum。

如 B16 使用每 band \(J+1\) 个 primes 的 state lists G,G'，joined 则每 band share J 个 primes，公共积 D，独占 b∈首、a∈末；a,b 互素且 D⊥ab。为 D 取 dyadic \(d_0\le D<2d_0\)。设
\[
 P=(Dbm,s),\quad Q=(Dar,k),\quad
 W=[d_0 YM,16d_0 YM]\times[N',2N'].
\]
支撑上 P,Q∈W；m,r,k,s 单位和 bands⊥n 保证物理坐标都是 ν-unit。否则本稿不处理。所有 joined 核恰含 \(t=\det(P,Q)/D=bmk-ars\) 与 (4) 的 raw−comp（ψ1 在 raw 支撑的 \(|t/(\nu Y)|\le4\) 为1）。两项非零都须 \(\nu\mid t\)，\(|t/\nu|\ll Y\)。当 t≠0：如果 p|gcd(Db m,s)，因为 s Z-rough 且 list primes<Z，p>Z 且 p|m,s，故 p|t。又 p⊥ν，故 \(p\mid t/\nu\)，与 \(0<|t/\nu|\ll Y=o(Z)\) 矛盾。Q 同理，因此非零 t 自动是物理 primitive。原稿固定 ν 时用 \(|\nu|Y=o(Z)\)；这里替为精确同余除 \(\nu\)。

当 t=0 且 \((a,b)=1\)，mk=aℓ, rs=bℓ，\(\ell\ll X/Y\)。raw 非零会要求 a=b，不可能（每个 a 是至少一 band prime 的积且 a,b coprime），故只 comparison。每 a,b 对应 quadruple 数 ≤\(\sum_{\ell\ll X/Y}\tau(a\ell)\tau(b\ell)\ll 4^K(X/Y)L^3\)，因 \(\tau(a\ell)\le2^K\tau(\ell)\)，有 \(|H_\nu(0)|\ll L^{3A_0}/Y\)。总所有 a,b 的该项绝对贡献 \(\ll X L^{2C+3+3A_0}\)。在这一层可能有非 primitive，故比较原和与图和时**分别**估掉 t=0；图侧的 D 放大总质量将证明 ≤1，不会放大该误差。

在 B16 的**原单位图**（非扩图）上定义
\[
 F_\sigma(P,G)=\bar\sigma(\prod G)\,\alpha_{P_1/\prod G}\,\bar\beta_{P_2},
\]
仅对合法整数比例及支撑非零。joined P,Q 的
\(F_\sigma(P,G)\overline{F_\sigma(Q,G')}=
\sigma(a)\bar\sigma(b)\alpha_m\bar\alpha_r\beta_k\bar\beta_s\)，因 \(\prod G=Db,\prod G'=Da,\ |\sigma(D)|^2=1\)。K 为实核：\(\psi_0,\psi_1\) 实且 \(\mathcal M_\nu\) 关于0对称，所以 integral 实；不需要假设 K 自伴，使用 B16 的 AA* 矩。所有 t≠0 数据 D-list、a,b,m,k,r,s 与 joined states 一一对应，反向由共有/独占 list 和 P,Q 读出，不要求 m 不能含 band primes。t=0 如上独立绝对估。

\(\sup|F_\sigma|\le L^C\)。且
\[
 \|F_\sigma\|_*^2
 \le C_*^2 L^{2C} N' \sum_G O(d_0YM/\prod G)\ll d_0 Y X L^{2C},
\]
因为每 P1 是 \(\prod G\) 的倍数且 \(P_1\le16d_0YM\)，取 floor 界 \(O(d_0YM/\prod G)\) 不额外加1；若 \(\prod G\) 太大则本来无位置。又 \(C_*^2=\prod (J+1)!V_i^{-(J+1)}\)，且 \((J+1)!\sum_{|G_i|=J+1}\prod_{p\in G_i}p^{-1}\le V_i^{J+1}\)。因此满足 B16 (2) 全部条件。B16 对任意固定 E 统一给
\[
 |\langle F_\sigma,KF_\sigma\rangle_*|\ll d_0 Y X L^{2C-E}. \tag{5}
\]

## 4. Ordered harmonic draw、碰撞和总误差

关键 normalization 是
\[
 \frac{C_*^2}{d_0}\prod_{i=1}^{K}\frac1{V_i(J+1)}\,\frac{d_0}{D}
 =\Big(\prod_i V_i^{-2}\Big)\prod_{i=1}^{K}
  \frac{J!}{V_i^J\prod_{p\in D_i}p}. \tag{6}
\]
因为 \(D_i\) 是 unordered \(J\) 个共有素数，\(J!\) 恰把它变成带权 ordered list。每 band 独立按 \(p\mapsto1/(p V_i)\) 抽 J 次，全部质量1；跨所有 dyadic d0 每个合法 D 一次，因为 D 落在唯一 \([d_0,2d_0)\)。令 \(w(a,b)\) 为该 draw 的事件概率：抽到的素数在 band 内无重复且避开 a,b 中的两 prime。因此
\[
 0\le1-w(a,b)\ll_K\sum_i\left(J^2\sum_{p\in\mathcal P_i}(pV_i)^{-2}+J/f\right)
 \ll_K J^2/f\ll L/f.
 \tag{7}
\]
这是 union bound，0≤w≤1；用 \(2\kappa<1\)。不假设任何与端点的统计独立性，因为 draw 只是恒等放大的人为权；其质量和是固定 a,b 的精确组合数。

由 §3 t≠0 的对应、(6) 及 t=0 的独立两侧绝对 bound（图中的 harmonic valid draws 的总质量 w≤1）：
\[
 \sum_{d_0}\frac1{d_0}\langle F_\sigma,KF_\sigma\rangle_*
 =\Big(\prod V_i^{-2}\Big)
 \sum_{(a,b)=1}\sigma(a)\bar\sigma(b)w(a,b)D(a,b)
 +O(X L^{2C+3+3A_0}).\tag{8}
\]
\(d_0\) 可能值 O(L)（共有 primes 总数 KJ，\(\log D\ll_K J L^\vartheta=o(L)\)），(5) 给 (8) 左侧 \(\ll XY L^{2C+1-E}\)。由 (7) 与 \(\sum|D|\) 的 (4) bound，恢复权1 的误差 \(\ll XY L^{2C+4+3A_0}/f\)。又 \(Y\gg f\)，所以 (8) 的 t=0 误差亦被覆盖。对 σ 求期望及 (4) 得
\[
 |Q_Y^{\rm raw}-Q_Y^{\rm maj}|
 \ll XY\big(L^{2C+1-E}+L^{2C+4+3A_0}/f\big). \tag{9}
\]
这是 B16 推出原 raw–comparison 的完整**单位、平衡**组装，包含两种 \(\nu\) 符号以及 \(h\) 整数域。B16 允许任意固定 E（参数 \(A_0>E+1,K\ge(2E+2)/\kappa\) 且 \(C_\flat\) 最后充分大）。随后 B17 在 GRH 下给 \(|Q_Y^{\rm maj}|\ll XY L^{-D}\) 任意大固定 D。在 (9) 选择 E,C_\flat 与 B17 一致，令误差 \(\ll XY L^{-2D_*-4}\)；于是 \(Q_Y^{\rm raw}\) 同样有此界，\(T_Y\ll X L^{-D_*-2}\)。所有 Y 层 O(L)，并撤销 \(\prod_iV_i^{-1}\) 的固定常数归一，即 (1)。参数选择无 \(\nu\) 固定上界，均匀性保留。

## 5. 精确边界

原 B16/B17 + 本稿已给 (1)，不再只是孤立 graph moment 或 major-arc bound。此 theorem 条件性地支持对 \(p\) 与 \(N-p\) 的研究中的宏观反射平衡单位 Type II pieces，\(\nu=-N\) 本身符号无障碍（整数 h 域）。

但真正点态强 Goldbach/Lambda–Möbius reflection 的整条归约仍需：
- 从具体筛模型/Vaughan 分解中确定给出的 \(\alpha,\beta,\gamma,\xi\) 是否恰具有 (1) 的独立 admissibility、单位性、放大/正域支持与区间切分，不能凭类比宣称已经应用。
- 覆盖 \(M,N'\ge X^{1/6}\) 的实际非平衡 Type II range（当前 B16 root 计数证明专门限制到平衡）。
- Type I 尤其 \(\nu\) 的 moduli 依赖、任何共因子/素数幂例外，以及与 B9/B10/B13 所需真实点态有号量的桥接。即使 (1) 条件成立也并非整个 N 的 Goldbach 主项正性证明。

[verify-B18.mjs](verify-B18.mjs) 与 [verification.json](verification.json) 记录实际 V8 有限对照：239504 组正负 ν/coprime 原始等式（含506个负 h 成功），1656组 t=0 整数倍关系，11716组非零 t 的 primitive 与行列式/端点符号，132组 ordered harmonic draw 的整数计数与碰撞上界，全部通过。它们仅核精确代数，非分析定理或 GRH 的机器证明。未运行 Lean。

主要原文定位：[Hughes v1](https://arxiv.org/pdf/2612.15815v1) §8 theorem/admissibility pp.28–29、Cauchy 与非互素 pairs p.30–31、(8.3),(8.4) 与 primitivity/t=0 p.32–33、harmonic draw 与 collision p.35–36；B16/B17 分别替换 (8.10)–(8.12) 和 (8.13)–(8.15) 的宏观 shift 问题。
