# 第十三轮｜GRH 背景重归约与全真实双曲余项均方

**强哥德巴赫仍未证明。** 重大背景更正：凌晨第00轮报告§0 已记录 2026 年 11 月 Dirichlet GRH 的机器核验与12月 Li–Liu 条件稿；下午采用了较弱旧零区输入而未及时优先升级。A7–A12 的抽象定理/限制簇结论依然正确，但在接受经过独立机器核验的标准 Dirichlet GRH 外部输入后，真实近1零点不是当前核心障碍。本项目没有独立重跑外部数百万行 Lean，不冒称本方证明 GRH。人工解释和正式认可仍在推进。

## A｜全低导子配对商消去，第一圈及原 Gamma 相位

[完整报告](A13-reduction/POST_GRH_REDUCTION.md)，[核验](A13-reduction/verify.mjs)。资料：[MIT Sutherland GRH 11月](https://math.mit.edu/~drew/grh/)，[ERH 12月](https://math.mit.edu/~drew/erh/)（标准 Mathlib primitive Dirichlet L 非平凡根实部1/2），[Clay 12月23公告](https://www.claymath.org/news/millennium-prize-problems-update-2/)。第一壳已归档 GRH 公式 \(X/Q+Q\sqrt{XY}+Q^2Y^2\) 在 \(Q=X^{1/4},Y=X^{1/6-\delta}\) 的三项指数 \(3/4,5/6-\delta/2,5/6-2\delta\)，但**只覆盖第一圈完整壳及其限定宽度**，不等同原全小弧。对数厚壳为 \(X^{3/4+\varepsilon}\)。A2旧宽输入界在GRH为 \(X^{17/21+\varepsilon}\)。

GRH平滑显式公式和全高度局部计数给 \(q\le2X^{1/4},Y=X^t,t\in[1/2,1]\) 的真单位群归一化密度 Parseval：\(\|f_t-1\|_2^2\ll X^{-1/4}\log^2X=o(1)\)。故这些低模数的真平滑反射商障碍全无，**不等于逐整数配对**；当 \(q=N,Y\asymp N\) 时粗Parseval只有 \(O(\log^2N)\)。

完整 Beta 核的精确式（\(u=\gamma_1+\gamma_2\)）：
\[
 |B(1/2+i\gamma_1,1/2+i\gamma_2)|^2
 =\pi\sinh(\pi u)/(u\cosh(\pi\gamma_1)\cosh(\pi\gamma_2)).
\]
同号绝对总量 \(O(T^{3/2}\log^2 T)\)（同一 ζ 正双高径确有此阶）；异号 \(O(T^{1/2}\log^2 T)\)（导子项见正文），物理高度 T≈N 时仅异号完整核可绝对控制于5/6下。同号原 Γ 非线性相位仍在，完整裸和不绝对收敛，更不能自动移植到原截断/逆chirp窗或加法全小弧。5742 个有限精确检查，未新增 Lean。

## A｜新核心目标：近全导子、低物理高度的奇特征能量

[Li–Liu 作者官网](https://mrc.sdu.edu.cn/english/info/1018/1514.htm)，[12月10日修订稿](https://hexagonmath.org/pdf/2612.01076v1)（是 Hexagon 编号，不是 arXiv:2612.01076）。已审核 §8 的真加权奇特征投影：
\[
 C_\phi(N)=c_\phi\log N+l_\phi-\mathcal G(N)+O_\phi(N^{-1/2}\log^3N),\quad
 C_\phi(N)=\frac2{\varphi(N)}\sum_{\chi(-1)=-1}|Z_\chi(N)|^2.
\]
这里 \(\mathcal G\) 是中央支持的归一化真 Goldbach 加权相关，\(Z_\chi\) 是同一原始特征 GRH 根的 \(N^{i\gamma}\tilde\Phi(i\gamma)\) 和；差频相位不是原双根 Beta 和频。PC 与加性 o(1) 渐近等价，S 控制整个 Hardy 算子模而只给 \(O(\mathfrak S(N)/h(N))\)；PC不推出S，S推出PC需 \(\mathfrak S(N)/h(N)\to0\)。GRH 不足以推出 S 或 PC。

新严格归约：任意固定 A,c>0，取 \(D=\exp(K_A(\log\log N)^2),\ H=(\log N)^c\)。只保留奇χ的诱导导子 \(r>N/D\) 和 \(|\gamma|\le H\) 时，
\[
 C_\phi(N)=\mathcal C_{\mathrm{high},H}(N)+O_A(\log^{-A}N).
\]
证明：标准全高度零点计数和 Schwartz Mellin 控制交叉项；低导子字符比例用 \(\varphi(N/k)/\varphi(N)\) 并在奇平均乘2，Rankin 对 \(k\mid N, k\ge D\) 指数 \(1/\log\log N\) 给任意对数节约。只需每充分大偶数
\[
 \mathcal C_{\mathrm{high},H}(N)\le c_\phi\log N+l_\phi-\kappa,\ \kappa>0
\]
即真中央配对数 \(\gg_\kappa N/\log^2N\)。**未证该固定缺口**；不是额外独立已知事实。这比要求 PC 的加性渐近弱，且不要求全算子范数小，却与固定正尺度的加权 Goldbach 仍等价至小误差。同模数、相位 logN 的临界边界，普通导子平均不能自动供给。

## B｜全真实 Huang–Li 双曲余项的均方

[证明](../13-full-mean-square/B13/B13-full-E-mean-square-zh.md)，[脚本](../13-full-mean-square/B13/verify-B13.mjs)，[回执](../13-full-mean-square/B13/verification.json)。

不再局限于 B12 的素导子子层。对 B6 的完整锐残差（严格 \(m>\alpha_N k,\alpha_N=\sqrt N/\log^D N\)），有无条件
\[
 \sum_{X<N\le2X}|\mathcal E_\alpha(N)|^2\ll_{A,D}X^3/\log^A X.
\]
证明：共素 \((k,N)=1\) 精确 Möbius 排容 \(d\mid(k,N)\)。对固定 d 的核，\(m/k\) 所有有理值精确排序二叉树，真实严格 suffix，\(\Lambda(N-m)>0\) 自动约束 m<N。Div 部 \(\mu(k)\mu(kj)=\mu^2(k)\mu(j)1_{(j,k)=1}\)，用 smooth 卷积 \(μ*h_k\) 和固定 Rankin 1/4 给任意对数 Davenport；中心部普通 μ Davenport。固定树深真实质量 \(O(XL^2/\varphi(d))\)，统一 Fourier sup \(O_A(X L^{-A}/\varphi(d))\)，两界乘积、Parseval 及日志损失，得到固定 d 均方 \(O(X^3/(\varphi(d)^2L^M))\)。按每 N 加权 Cauchy（权1/d）并用 \(\sum_{d\mid N}1/d\ll\log\log N,\sum_{d\le K}d/\varphi(d)^2\ll L\)，完整真实掩码被控制，无偷换。原代理 2477 项精确卷积恒等式，28 个全重构差<8e−13，弱不等号或删共素掩码真实产生错误。

配 B6 已审主项分解和普通 \(L_\mu=\Lambda*\mu\) 的 Davenport/Parseval，恢复既有经典 almost-all Goldbach 加权渐近。**不宣称经典结论原创，更不证明所有偶数。** 任何真正 primorial 仍可能全部在极稀疏的例外集中。

## 下一轮（A14/B14）

A14 审查固定模数零点 pair correlation 在临界边界的精度，或推新的多窗口谱界，不能把 GRH 当作额外谱条件。B14 审近期 Lü–Wang–Wu、Lichtman、Hughes 和 OpenAI 固定 affine Chowla 的原文：固定移位不自动推广 N−p，需真实增长移位与反射，模数也要增长；Hughes root-dependent shear 的具体瓶颈正在定位；尝试利用 GRH pow-saving Davenport 提升全E均方例外集。此前PR2已审未合并。
