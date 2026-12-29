# 第九轮｜高缩放高度的信息层障碍与近平方根过渡层

**仍未证明强哥德巴赫。** 两条研究路线各完成一个严格的新局部结果，均已独立复核其推导。以下合成谱与真实算术子层必须区分；未新增实际 Lean 编译。

## A｜任意高缩放高度的合成谱反例

[完整定理和证明](A9-high-frequency/HIGH_SCALED_HEIGHT_OBSTRUCTION.md)，[常数验证](A9-high-frequency/verify_constants.py)，[回执](A9-high-frequency/constant_checks.json)。

在同一实二次特征的抽象谱模型中，取充分大的固定整数 \(m\)，构造 \(4m\) 个共轭对称、单重、等衰减模式，\(d\in(\log(4m)(1-1/m),\log(4m)]\)，满足
\[
|C(t)|\le1\ (t\ge1/2),\quad |C(1)|=1,\quad C'(1)=0,\quad \sup_{a>0,b\in\mathbb R} R(a,b)<1/8.
\]
频率可整体增大载频而保持模式数、d 的紧区间、所有条件；权质量 \(\sum e^{-d}\le \exp(\log(4m)/m)\to1\)。

证明：独立选取整数 \(n_j\in[M,2M)\)、\(M=m^5\)，Hoeffding 与有限网格联合证存在间距至少 \(m^2\)、全域波动 \(9\sqrt{m\log m}\) 的频率多项式。用 \((1+e^{2\pi it})\) 在 \(t=1/2\) 取消危险边界，再连续调节共同衰减 d、重缩整个时间轴使真峰恰在 1；移位 resolvent 通过近簇两个根和远簇间距界整体 \(2/d+4/m<1/8\)。这一强界通过第七轮的全部非负系数 RP 测试（导子比取既定上限 1/4），且无 \(d\le 2.77\) 根，满足前两条 HB 低 d 抽象限制。

主审独立验证了 9 个关键整数常数，原报告给出精确常数程序的实际通过回执；**未枚举由存在性论证保证的巨大频谱**（明确充分 m 为 \(2^{4096}\)），也没有构造真实 L 函数。对任意固定 \(C,a<1\)，该 m 增大族必违反真实 log-free 密度 \(K(d)\le C(1+d)e^{ad}\)；固定巨大 m 也不声称适合真实显式常数。结论仅说明所有 RP、低 d 限制、跨尺度非负性加近1的总权质量，仍不足以排除高 g 完全抵消。下一步须利用真正更强的密度/相位算术。

## B｜把原始导子抽取推进至近平方根

[完整证明](B9-transition/B9-transition-zh.md)，[复现脚本](B9-transition/verify.mjs)，[结果](B9-transition/verification.json)。

令 \(L=\log N,\ell=\log\log N\)，\(Q\) 偶数且 \(Q\le N^B\)。Huang–Li 局部 Euler 和经显式卷积
\[
1_{(d,Q)=1}\frac{\mu(d)}{\varphi(d)}=(h_Q*(\mu/\mathrm{id}))(d),\quad
h_Q(p^k)=\begin{cases}p^{-k},&p\mid Q,\\-p^{-k}/(p-1),&p\nmid Q.\end{cases}
\]
取 \(\sigma=\log\ell/(2\ell)\)，统一 \(\sum |h_Q(d)|d^\sigma\le \exp(o_B(\ell))\)。VK Mertens 加卷积 Rankin 尾可证当 \(x\ge\exp(C_{A,B}\ell^2/\log\ell)\) 时，
\[
S_Q(x)=O(L^{-A}), \qquad T_Q(x)=\mathfrak S(Q)+O(L^{-A}).
\]
无对数及有对数卷积内层全部有界，避免错误额外 \(\log x\)；全域 \(|S_Q|+|T_Q|\ll \mathfrak S(Q)\)。

借 B7 最大加权大筛，低原始导子的真实局部化从 \(N^{1/2-\delta}\) 推进到
\[
R=\sqrt N\exp[-C_A\ell^2/\log\ell].
\]
使用 B7 原核、任意选择的低导子子集，误差仍 \(O_A(N/L^A)\)。高 r>R 仅出现于双曲层 \(t<N/R\)，与 \(\alpha_*=\sqrt N/L^D\) 的 log 宽只有 \(O(\ell^2/\log\ell)\)。但不要将窄宽度当作有号节约；无条件绝对上界尚仅 \(O(N\mathfrak S(N)L(1+\ell^2/\log\ell))\)。

## B｜真实 Dickman 障碍及绝对质量

沿 primorial \(N_y=\prod_{p\le y}p\)，对固定 u 紧区间，由有限粗素因子积分、延迟微分方程得到
\[
 S_{N_y}(y^u)\to\rho(u)>0,\qquad
 T_{N_y}(y^u)/\log y\to\int_0^u\rho(v)\,dv.
\]
而 \(\mathfrak S(N_y)\sim e^\gamma\log y\)。故任何固定多对数幂补商的一致常数核替换存在真实 Dickman 偏差。

更进一步，对于锐 ramp，\(r\) 为 \(\sqrt N/L^{B_0}<r\le2\sqrt N/L^{B_0}\) 的真实素原始导子（B0 足够大以满足 BV 的平方截断日志幂），\(m\in[N/3,2N/3]\)、\(r\mid m\)，真实 \(\Lambda(N-m)\mu^2(m)\) 质量经 BV 为 \( (2\log2/3+o(1))N/L\)。原始字符权为 \(-(r-2)/(r-1)\)，不偷换成主字符或任意权。该 log 宽仅 log2 的子层实际逐项绝对质量
\[
 \mathcal A_N\sim \frac{2\log2}{3}\left(\int_0^{B_0+D}\rho(v)dv\right)\frac{N\ell}{L}.
\]
比所需临界余量 \(N/L\) 多 \(\ell\)；这不证明该层净有号和为负，不排除真正抵消，也不是任意平滑核的相同常数下界。有限样本的净和反而为正。下一步需研究平衡素数–Möbius 双线性相关 \(\sum_{r,j}\Lambda(N-rj)\mu(j)J_{r,N}(rj)\) 的真实符号。

主审独立进行 9000 个 BigInt 精确 Euler 卷积等式重算全部通过；原代理又实际重跑 81 个 log 卷积与有限 Dickman/真素导子子层。此验证不替代渐近证明。

## 下一轮

A10：真实 log-free 密度和局部显式根计数（或高 g 快相位闭包几何必要条件），不能把未知常数当已证小量。B10：平衡素数–Möbius 双线性有号相关的 Fourier/Type II 结构。外部 PR #1 的既有审核和 Wu–Li 组合修正请见 NEXT；未合并外部稿。
