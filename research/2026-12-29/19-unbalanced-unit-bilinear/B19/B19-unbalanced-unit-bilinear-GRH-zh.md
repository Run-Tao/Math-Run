# B19：将 B18 扩展至全部 \(M,N'\ge X^{1/6}\) Type II 幂范围（仍是单位端点、GRH）

2026-12-29｜接 [B16 格块谱压缩](../../16-extended-trace/B16/B16-lattice-compression-and-trace-zh.md)、[B17 高模 major arcs](../../17-major-arc-characters/B17/B17-major-arc-GRH-zh.md)、[B18 平衡组装](../../18-balanced-unit-bilinear/B18/B18-balanced-unit-bilinear-GRH-zh.md)。本稿不另起图定理，只对原逐点证明中的真正平衡限制逐一移除。新范围与 Hughes [arXiv:2612.15815v1 §8 Theorem 28](https://arxiv.org/pdf/2612.15815v1) 的原 Type II 尺度相同，但现在 \(|\nu|\asymp X\)、指定 \(\nu\)-unit endpoints 且需 GRH 来完成 major arcs（minor-arc 部分无条件）。

**定理。** 在 B18 其余全套固定假设下，把 \(M,N'=X^{1/2+o(1)}\) 改为 \(M,N'\ge c X^{1/6},\, MN'=X\)，则 B18 (1) 仍成立，对任意固定 \(D_*>0\) 统一：
\[
 \sum_{h\in\mathbb Z}\gamma(h)\sum_{a\in\mathcal B}\xi(a)
 \sum_{mk+\nu=ah}\alpha_m\beta_k\ll X(\log X)^{-D_*}.
 \tag{1}
\]
不宣称已匹配 Goldbach 的具体 Type I/II 全分解、非单位质量或 sieve main term。特别地这只是**单位假设下**的条件性宏观位移整个 Type II 尺度，而非原 Theorem28 的无条件替代；不把 GRH 当成本稿定理。

## 1. 扩图 root 计数时选短坐标，而不是在大模 u 上误用平衡

B16 的物理长度 \(A=d_0 YM,\ B=N'\)，满足 \(\min(A,B)\gg X^{1/6}\), \(AB=d_0Y X=X^{1+o(1)}\)。仍在每个 \(\xi\in(\mathbb Z/|\nu|)^*\) 内扩到整格 primitive，保留各格独立态。B16 §2 的 kernel/phase 压缩与座标无平衡要求。

先取 A≤B。用 B16 §3 root
\(M=\left(\begin{smallmatrix}u&C\\v&D_\nu\end{smallmatrix}\right),\det M=\nu,\ 0\le C<u,\ (u,C)=(v,D_\nu)=1\)（此节的 M 是矩阵，不同于双线性尺度 M）。重做 B16 (4) 的误差，得到
\[
 \mathcal N_{\rm ext}(I_1,I_2,I_3;M_0\bmod S)
 = \frac{AB|I_1||I_2||I_3|}{\zeta(2)|SL_2(\mathbb Z/S\mathbb Z)|}
     \frac{\varphi(n)}n+O(AB X^{-1/600+o(1)}).
 \tag{2}
\]
这里固定于 \(|\nu|=n\asymp X,\ S\perp\nu,\ S=X^{o(1)}\)，仍为任意短区间绝对误差。证明逐项如下：
- 用 e|n 的 Möbius 展开第二行 gcd；e≤\(X^{1/100}\) 且 \(g=(u,\nu/e)\le X^{1/100}\) 时，固定 u 的 Kloosterman 和、CRT 配对数、torus 平滑、对物理 w 的整周期切分，均同 B16 §3。small frequency 误差 \(u^{.873}S^2X^{1/400}\)；由于 \(u\gg X^{1/6}\)，\(X^{1/400}\ll u^{.015}\)（固定倍数无关），故仍严格低于 \(u^{.99}S^3\)。不用假设 u≈√X。
- 每个 e 总固定 u 误差 \(\ll (B/e+A)A^{.99}S^3\)，遍历 e 得 \(\ll BA^{.99}X^{o(1)}=AB X^{-1/600+o(1)}\)，**这里选择 A≤B 至关重要**。
- 若小 e 但 g 大，u 候选 \(\ll A X^{-1/100+o(1)}+X^{o(1)}\)；每 u 的整数配对 ≤\(O(B/e+A)\ll B\)，故总 \(AB X^{-1/100+o(1)}+B X^{o(1)}\)（第二项由于 A≥X^{1/6} 亦幂节约）。主项补回同界。
- 大 e>\(X^{1/100}\)，\(\sum_{u\le16A,w\le16B/e}(u,w)\ll AB\log(2X)/e\) 完全不需平衡。遍历 e 仍幂小。B16 的 Euler product 主项、\(S_1=(u,S)\) 分解及单位第一行要求均原封不动。
因此 (2) 的主密度仍为 \(\varphi(n)/n\)，没有多出长度比 B/A 因子。指定 S 的局部 first-row kernel lines 时求和合法矩阵得同一个 \(\prod_{p\mid S}1/(p+1)\)，误差保持 \(X^{-1/600+o(1)}\)（S² 个类为 subpower）。

### A>B：交换行，然后用第二行的真正规范 root

此时不用以大 u 的 Kloosterman 误差。对每个扩格 primitive root \((\xi,P=(u,v))\)，调整该格有向补向量 W'（det(P,W')=−ν）加整数倍 P，使 \(-W'_2=D_\nu\in[0,v)\)，取 \(W'=-(C,D_\nu)^T\)。该规范矩阵仍两行 primitive（同一个格子投影至两个坐标都满射），且唯一。反向，任何 determinant ν、两行 primitive 的矩阵生成索引 n 且双坐标投影满射的格，从而唯一对应某单位 ξ 的格态；P 为格 primitive。与 B16 第一坐标规范的双向一一对应论证相同，只是改唯一性区间。交换两行后得到
\[
 \widehat M=\begin{pmatrix}v&D_\nu\\u&C\end{pmatrix},\quad
 \det\widehat M=-\nu,\quad 0\le D_\nu<v.
\]
其第一物理长度 B≤A 是短坐标，故刚证的 (2) 直接适用，模 S 的类经一一行交换（det 符号反转仍单位）。即对于新 root 实坐标 \(s=u/A,\ t=v/B,\ \eta=D_\nu/v\) 的任意盒、指定原 M 的模 S 行核条件，得到同 (2) 的精确主密度及幂误差。**不是**假设大 u 的原逆元 \(C/u\) 自动满足任意长度不平衡联合分布；改用了可数且短的 v 规范数据。

## 2. 第二坐标规范下模型位置、局部 phase 和 boundary 复杂度

以 \(\rho=C/u=\eta-\nu/(uv)=\eta-\nu/(ABst)\)。令 \(\tau_1(z)=z_1-\rho z_2,\ \tau_2(z)=z_1-\eta z_2\)。相对有向格基 \(G=(P,-(C,D_\nu)^T)\) 与 B16 一样满足 det G=−ν。对格 primitive z：
\[
 \frac{(Gz)_1}{A}=s\tau_2(z)+\frac{\nu z_2}{ABt}=s\tau_1(z),\qquad
 \frac{(Gz)_2}{B}=t\tau_2(z).
\]
若 \(Gz\in W\)，则 \(\tau_1(z)\in[1/16,16],\ \tau_2(z)\in[1/2,2]\)。差 \(\tau_1-\tau_2=\nu z_2/(uv)\) 故 \(|z_2|\ll AB/n\ll d_0Y\)，再 \(|z_1|\ll1+d_0Y\)。任选实 root \((s,t,\eta)\) 在原 box，取以上满足位置与规模的 primitive z 组成有限 \(\mathcal Z\)，含 \(e_1\) 且所有 \(\tau_1(z')/\tau_1(z)\in[1/16,16]\)。Hughes Theorem24 (4.5) 允许任意**实** \(\varrho\) 和这种 \(\mathcal Z\)（§4 p.24），所以 \(\varrho=\rho\) 即使稍超出 [0,1] 也无碍，完全同原模型。

band primes p⊥ν 时仍规定 first-row line \(\ell_p=\ker(u,-C)\bmod p\)，不是第二行 line；在交換矩阵模 S 的均匀分布下，该原首行非零，指定局部 line 仍有 \(p(p-1)\) 个合法 detν 矩阵，得到 \(1/(p+1)\)。

goodness 取 primitive z 的 complement w 使 det(z,w)=1，格内相位 \(\tau_1(w)/\tau_1(z)\bmod1\)；对应实际单位 P 的相位仍为 \(r_P=-\nu c_P/u\bmod1=-C/u\bmod1=-\rho\bmod1\)（B16 §2 平行补向量论证与规范选择无关）。根坐标 \(\eta\mapsto-\rho=-\eta+\nu/(ABst)\) 在固定 s,t 下模1保 Haar 测度，所以原 (8.5) 的 root failure measure \(O(f^{-1/3})\) 不变。

**网格复杂度：** 在 \((s,t,\eta)\) 上，第二位置边界 \(t\tau_2(z)\in\{1,2\}\) 对 t 的导数 \(\tau_2(z)\) 在该边界邻域有正下界；第一位置边界 \(s\tau_2(z)+\nu z_2/(ABt)\in\{1,16\}\) 对 s 的导数 \(\tau_2(z)\ge1/2\) 在第二位置合法处。先排除与第二边界相交的小盒，剩余第二位置合法小盒上可用第一导数下界计体积；第二位置不合法且未交边界的小盒无需计。全部其余导数 \(X^{o(1)}\)（\(|z|\ll d_0Y,\ |\nu|/(AB)\ll1/(d_0Y)\)）。goodness tests 的变量是 \(\rho\)，在 \(\tau_1(z)\in[1/16,16]\) 时未取模的 phase derivative 对 \(\rho\) 为 \(-1/\tau_1^2\)，而 \(\rho\) 在固定紧区间（原 root \(\eta\in[0,1),\nu/(ABst)=O(1/(d_0Y))\)）。所有 tests 的断点数仍 \(X^{o(1)}\)：每个 z、list、multiplier 与原 B16 (U3) 的候选数和大小相同。断点 \(\rho=\rho_*\) 在新参数变成 graph \(\eta=\rho_*+\nu/(ABst)\)，导数均 O(1)；\(\tau_1\) 区间端点亦只给 \(\rho\) 的有限常数。故 boundary cubes 的总体积仍 \(X^{-1/3600+o(1)}\)，网格 \(X^{-1/3600}\)、盒数 \(O(X^{1/1200})\)。在每盒用 (2) 的误差 \(AB X^{-1/600+o(1)}\)，累计 \(AB X^{-1/1200+o(1)}\)，小于 boundary 体积误差。于是 B16 (9) 相同精度成立，主项中 \(\mathcal Z,\rho\) 用本节的新定义。

因此 B16 (10) 的扩图有号全 trace transfer、(11) 的坏状态绝对边权长一根统计仍成立，最终 \(O(AB X^{-1/4000})\) 的幂误差吸收 \(X^{o(1)}\) 路径质量且不损长 moment。A≤B 用第一坐标规范同理。Schatten 全迹压缩及 slope-window 的格块论证只依 A=d0YM 和 det 增量 \(\nu\) 的 index，原 B16 §5 无平衡限制，故 B16 (1)-(2) 对所有 \(M,N'\gg X^{1/6}\) 同样成立。

## 3. Major arc 模块的唯一幂尺度调整

B17 其它主要步骤均只用 \(MN'=X\)、Q≥\(|\nu|\asymp X\)，m,k 为 \(\nu\)-units，\(\alpha\) rough part≥固定正幂：
- exact lift \(\phi=-\nu\theta\)、小分母 phase、gcd d-class Parseval、普通 MN polynomial residue collision O(1) 与 (11)，均与 M/N' 无关。
- admissible \(\alpha\) 的 uniform GRH log savings/d，使用 smooth part 分组与 \(\ell>U_0\ge X^{\delta_0}\)，若 M 太小则该端零贡献，否则界同。
- 真正需改的是稀疏 \(\beta\) 角色 Gram (13) 的 E 上限；依 B17 高次 prime-product moment 的证明，参数 \(\eta>0\) 可取任意小固定量、\(C_\flat\) 可最后任意大固定量。取例如 \(\eta=1/200,\ C_\flat>200(2A_s+2)\)，使 \(\log(|\mathcal E|/\varphi(Q))\le -0.98 L\) 对大 X，得到 \(|\mathcal E|\le X^{1/20}\)（\(Q\ll X L^{A_0}\)）。
- 再取 GRH smooth Gram 的离临界线和 conductor 指数 \(\delta=1/200\)，\(Q\le X L^{A_0}\) 且 \(N'\gg X^{1/6}\)，于是
\[
 \frac{|\mathcal E|(N')^{1/2+\delta}Q^\delta}{N'}
 \ll X^{1/20-(1/6)(1/2-\delta)+\delta+o(1)}
 =X^{-0.0275+o(1)}=o(1).
\]
故对偶平方 norm 仍 O(N′)，稀疏 \(\sum_{\chi\in\mathcal E}|N_\chi|^2\ll L^{2C}\)。不需平衡、且被归一角色数 \(\varphi(Q)\asymp_{\log} X\) 不变。
- 典型/大值两部分合成 (6) 及所有 Fourier tails、small mod rational character expansions 等对数成本不变。于是 \(Q^{\rm maj}_Y\ll XYL^{-D}\) 在新范围成立。

B18 的其余证明也未用平衡：raw Cauchy h 数由 mk∼X 给出；\(\tau_4\) progression 平均仅需 \(Y=X^{o(1)}\)、a⊥ν；t=0 的 \(\ell\ll X/Y\)、ν|t 的 primitive 修复、list 权 normalization 及 ordered draw 碰撞、norm \(d_0 Y MN'\) 与 B16 slope window 均没有长短要求。将 §2、§3 的新范围代至 B18 (9)，即证 (1)。

## 4. 有限核验和研究分界

[verify-B19.mjs](verify-B19.mjs) 与 [verification.json](verification.json)：执行 V8 整数检查，在正负 \(2\le|\nu|\le31\)、多种 A>B 的不平衡有限窗口，9152 个 second-normalized 格态矩阵（含2020非单位扩格状态），交换行反枚举恰9152；292864组相对座标同余/整数关系；9152个两种规范的补向量调整；7132个单位相位与原物理补向量一致。全部通过。仅核整数代数与互逆，不替代母定理，也不声称 Lean 形式化验证。

**后续**：本稿明确得到原 Hughes §8 的全部 \(M,N'\gg X^{1/6}\) 的 \(\nu\)-单位、高迁移 shift、GRH 条件 bilinear estimate。要变成反射素数–Möbius 点态 theorem，仍需将其真正嵌入指定的 Type I/II 恒等分解，重新证明增长 \(\nu\) 下 Type I 的多模素数/Möbius 带符号项、筛 main term 与非单位质量处置；且不能从任何一块 Type II 的成功推断强 Goldbach。
