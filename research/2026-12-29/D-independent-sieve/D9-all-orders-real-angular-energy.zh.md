# D9：真实目标上的全阶中心二次能量；大振幅坏预算小于 0.099

**对象。** 偶 \(N\)，\(L=\log N,\ell=\log L\)，固定 \(0<\sigma<1\)，\(y=\exp(L^\sigma)\)。对每个 \(P=p_1\cdots p_k\in(1,N)\) squarefree，\(R_{k,s}(u)=\sum_{J\subset[k]}(-1)^{|J|}(s\sum_i u_i-\sum_{i\in J}u_i)_+\)，\(u_i=\log p_i\)，中心 \(R(P)=R_{k,1/2}(u)\)。用 [F7](../F-independent-audit/F7-angular-bridge-isometry.md) 的有序单纯形 \(d\mu_k=dx_1\cdots dx_{k-1}/\prod x_i,\sum x_i=1\)。

**逐点全阶定理。** 设 \(\mathcal K\subset\{2,3,\dots\}\) 任意，\(f_k=\sum_j b_j R_{k,s_j}\)，\(s_j\in[0,1]\)，\(\sum_j|b_j|\le1\)；有限列可依 N 变。记 \(E=\sum_{k\in\mathcal K}\int |f_k(x)|^2d\mu_k\)。每个固定 \(A>0\)，
\[
 \sum_{\substack{P<N,\ \mu^2(P)=1,\ P^-(P)>y\\\omega(P)\in\mathcal K}}
   \Lambda(N-P)\,\frac{|f_{\omega(P)}(\log p_i)|^2}{L}
 \ \le (4+o_\sigma(1))N\mathfrak S(N) E + O_{\sigma,A}(NL^{-A}).\tag{1}
\]
误差和乘法常数可依 \(A,\sigma\)，而不依阈值或阶数集合。（若写绝对系数和≤2，先除以2再乘4。）结果不需异常 \(N\) 集。第1–3节先给较短的 Dirichlet GRH 证明；第4节给使用 Landau–Page 的**无条件版本**。不调用 B29 的条件性 reduction 来证明真实函数的 (1)。\(k=1\) 不在声明内；按需可另用 classical prime upper sieve。

**应用到真实正尾。** 中心偶阶 \(e_k=\int R_{k,1/2}^2d\mu_k\)，F7 给
\(\sum_{k\ge6,\text{even}}e_k=3/4-\log2-e_4\)。由 [四因子整数证书](verify_d9.py)（3,358,679个不交箱、四因子恒等式已在 D7 Lean 运行）有
\[
 e_4\ge 3230561070383122648/10^{20}>.03230561.
\]
从而对所有 \(u>0\)，真实所有 \(k\ge6\) 偶阶、有 \(P^->y\)、\(R(P)>uL\) 的**正一阶预算**满足
\[
 \sum\Lambda(N-P)(R(P))_+\le
  \bigl(.09819+o(1)\bigr) N\mathfrak S(N)/u. \tag{2}
\]
证明仅用该集 \(R\le R^2/(uL)\)。同样适用于负绝对尾、任意另加的 unmarked 条件。故 \(u=1\) 时该**振幅超过整段 \(\log N\)** 的部分不足约十分之一；\(u\to\infty\) 时为 \(o(NS)\)。对于 B29 所用的原始 unmarked 集，若 \(\sigma\) 亦满足 [F2](../F-independent-audit/F2-absolute-small-factor-erasure.md) 的 \(\sigma<\delta\)，则 \(P^-\le y\) 只再加 \(o(NS)\) 的 **L¹** 成本；绝不把 F2 的 L¹ 结论用作全域 L² 界。式(2)仍不能控制所有 \(R\le L\) 上的正部，亦未拔除素数筛的系数4。无发表优先性断言。

## 1. 全阶截断、无重计 grid

给定 \(A\)。取 \(K=\lceil (A+25)\ell/\log 2\rceil\)，因 \(|f_k(\log p)|\le2^k L\)，
\[
 \sum_{\omega(P)>K}\Lambda(N-P)|f|^2/L
 \le L^2 2^{-K}\sum_{P<N}8^{\omega(P)}
 \ll NL^9 2^{-K}\ll_A NL^{-A-5}.
\]
最后用 \(8^{\omega(P)}=\sum_{d|P}\mu^2(d)7^{\omega(d)}\) 和 Mertens 上积。此处是**实际整数求和**，非先固定 k 再交换极限。对保留 k≤K，非素真幂 \(N-P\) 的个数 \(\ll \sqrt N L\)，\(N-P<N^{1/3}\) 的个数 \(\le N^{1/3}\)，乘 \(4^K L^2=L^{O_A(1)}\) 均可舍。故可用 \(n=N-P\) 真素数且 \(>z\)，最后为 upper 将其 \(\Lambda(n)\) 替换成 \(L\)。

取 \(\rho=\exp(-\ell^3)\)。每个坐标从 \(y\) 开始，用完整的乘法比 \(1+\rho\) 区间剖分；上端保留所有与原始乘积≤N支撑相交的盒，不裁出极短末盒。所有 \(k!\) 个排列都求和后除 \(k!\)，不引入难估的对角 simplex cells；允许重复 prime 的非负额外项是真正 upper 才能做的事。保留盒有 \(\prod_i \sup I_i\le (1+\rho)^K N\le2N\)，\(A_i=\inf I_i\ge y\)。每维总格数 \(\ll L/\rho\)，全部 k≤K 的格数至多 \(\exp(O_A(\ell^4))\)。

记 \(W=|f_k(\log u_i)|^2/L\)，每盒用 \(W_\Box=\sup_\Box W\)。在其上 \(|f|\ll2^k L\)，差分 Lipschitz 给 \(\operatorname{osc}_\Box f\ll 2^k k\rho\)，故 \(\operatorname{osc}_\Box W\ll4^k k\rho\)，\(W_\Box\ll4^k L\)。同样的界均匀于所有阈值线性组合。这种超多对数的细网格避免 \(2^k\) 导数损失。

## 2. GRH 的简单证明：真正处理增长的 k

记 \(D=\sqrt N\exp(-2\ell^7),\ z=\sqrt D,\ M_0=\prod_i\#\{p\in I_i\}\)。B32 的 exact Selberg weights \((d,N)=1,\ d\le z,\ |\lambda_d|\ll L\)，主二次型 \(1/G_N(z)=(4+o(1))\mathfrak S(N)/L\)。同 D8 检测真 \(n>z\)。在每个模 \(q=[d,e]\le D\) 的乘法矩形，character orthogonality 给主角色 \(M_0/\phi(q)\)，删 \(p|q\) 的误差 \(\ll k 2^{O(k)}NL/(y\phi(q))\)。对每个非主 \(\chi\) 模 q，GRH twisted PNT（包括 imprimitive）给各素数区间和 \(O(\sqrt{A_i} L^2)\)；归一后非主误差 \(\ll \sqrt N \exp(O_A(\ell^2))\)。这两个误差分别用 B32 的 \(\sum|\lambda_d\lambda_e|/\phi([d,e])\ll L^5\)、\((\sum|\lambda_d|)^2\ll D L^2\)，加总仅
\[
 N\exp[-L^\sigma+O_A(\ell^2)] + N\exp[-2\ell^7+O_A(\ell^2)]
\]
每盒。它可支付 \(\exp(O_A(\ell^4))\) 个盒以及 \(W_\Box L\) 的权。于是全部真反射素数的和 \(\le (L/G_N(z))\sum_{\Box,k}(W_\Box/k!)M_0+O_A(NL^{-A})\)。第4节无条件替代本段，并保留同一最终主项系数 \(4+o(1)\)。

## 3. 正的连续主质量一次处理全部阶

普通 PNT 在每一完整 \(I_i=[A_i,(1+\rho)A_i]\) 给
\(\#\{p\in I_i\}=(1+O(\rho^{-1}L^{O(1)}\exp[-c L^{\sigma/2}]))\int_{I_i}dv/\log v\)，因为 \(A_i\ge y\)。相对误差可同时连乘 K 次。把 \(W_\Box\) 退回 \(W\)，总加性误差 \(\ll N L^{-A-10}\)：用第1节 oscillation 乘上粗体积，\(k\le K\) 且 \(\prod u_i\le2N\) 下 \(\int\prod du_i/\log u_i\ll 2N(2L)^k\)，所有阶成本不超过 \(N\exp(O_A(\ell^2))\)（可用 \(\prod 1/u_i\) 积分、\(\prod u_i\le2N\) 立即得此界）。这是正积分，合并所有全盒后可安全去掉下界，放宽上端至 \(Z=(1+\rho)^K N\)。

现在 \(t_i=\log u_i,\ r=\sum t_i,\ x_i=t_i/r\)。\((1/k!)\prod du_i/\log u_i=(1/k!)e^r\, dr/r\, \prod_{i<k}dx_i/\prod_i x_i\)，在 full simplex 先除 \(k!\)，等价有序 chamber。齐次性给 \(W=(r^2/L)|f_k(x)|^2\)。因此所有保留阶上界**精确受控于**
\[
 \int_0^{\log Z}e^r (r/L)\,dr
 \sum_{k\in\mathcal K}\int |f_k(x)|^2d\mu_k
 \ \le N(1+O(K\rho))E .
\]
这里先对实际 k 作整数 tail 截断，再以非负连续项扩和，不是把 D7 的 fixed-k 渐近式对无限多个阶互换。F7 给 \(\sum_{k\ge1}\int |f_k|^2\le1\)（实或复系数用 Hilbert 范数）；发散的裸 simplex 体积并未被当作有限常数。由此证 (1) 的 GRH 版。

## 4. 无条件：漏掉一个潜在例外导子的素因子，不损主常数

先声明这是定长 D8 之外的新 uniform estimate，不能直接套 D8 的 fixed-k 小量。采用标准无条件解析输入：乘法大筛，Dirichlet L 的 classical exceptional-zero PNT（Montgomery–Vaughan, *Multiplicative Number Theory I*, Thm 11.16），以及 [Maynard §6 使用 Landau–Page 删除最大素因子](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B49458BB98CB2D9C93ACF3BB09B4B08D/S0010437X16007296a.pdf)。[Drappeau–Fiorilli, Thm 1.2 及 (1.4)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/tlm3.12030) 亦陈述此 exceptional term / Landau–Page 型区域；不需要高于 1/2 的分布结论。

令 \(Q_0=\exp(\ell^7)\)，固定每个 N 上至多一个 conductor \(r_E\le Q_0\) 的 primitive real nonprincipal character，其 real zero \(>1-c/\log Q_0\)（选 Landau–Page 绝对 c）。如存在，令 b 为 \(r_E\) 最大素因子，否则 b=1。若沿某序列有例外，则 \(r_E\to\infty\)：有限群 primitive characters 在1处均非零，有限个函数的 real zeros 离1有正距。primitive real conductor 是 fundamental discriminant 的绝对值，奇部 squarefree、2部≤8，故其最大素因子 \(b\to\infty\)。在 sieve weights 中改用 \((d,Nb)=1\)，从而所用 \(q=[d,e]\) 皆与 b 互素，永不会有 conductor \(r_E\mid q\)。B25 uniform Euler 和用于 \(Nb\le NQ_0=N^{1+o(1)}\) 给
\[
 1/G_{Nb}(z)=(4+o(1))\,\mathfrak S(Nb)/L
            =(4+o(1))\,\mathfrak S(N)/L
\]
（若新添奇素数 b，奇异级数只乘 \((b-1)/(b-2)=1+o(1)\)；已整除 N 则比值1）。剔除这个筛素数并未剔除 \(N\) 或真实素数样本；若 \(n\) 是 \(>z\) 的素数，平方 Selberg majorant 仍为1。

**超多对数 BV。** 每个第1节盒统一，以 \(C_q(a)\) 为 k 个真素数乘积进 reduced class 的数目：
\[
 \sum_{\substack{q\le D\\(q,b)=1}}\tau_3(q)\max_{(a,q)=1}
 |C_q(a)-M_0/\phi(q)| \ll_A N e^{-c_A\ell^6}. \tag{3}
\]
主χ删 q 中素数如第2节，乘 \(\sum\tau_3(q)/\phi(q)\ll L^{O(1)}\)，可忽略。非主χ按 conductor \(r>1,\ q=hr\)，\(\chi=\chi^*1_{(\cdot,h)=1}\)，不假设 \(h,r\) 互素。暂去 \(\tau_3\)。

- \(r\le Q_0\) 且 \(r\mid q,\ (q,b)=1\)：对各自的 possible real zero \(\beta\)，有 \(1-\beta\ge c/\log Q_0\)；否则会是已经删除的唯一例外。classical primitive twisted PNT 在 \(x\ge \sqrt y,\ r\le Q_0\ll\exp(c_1\sqrt{\log x})\) 给 \(\psi(x,\chi^*)=O(xe^{-c_2\sqrt{\log x}}+x^{\beta}/\beta)\)，第二项仅在有 exceptional zero 时出现，\(\beta>1/2\)。此项 \(\ll x\exp[-c\log x/\log Q_0]\)。因此通过两前缀、素数幂去除及 partial summation，任一 \(I_i\) 不计权 prime sum 均为 \(O(A_i\exp[-c' L^{\sigma/2}])\)。额外去 \(p|h\) 仅损 \(O(L)\)，被吸收；其余变量放宽到整数只花 \(2^{O(k)}\prod_{j\ne i}A_j\)。将 \(\phi(hr)^{-1}\le[\phi(h)\phi(r)]^{-1}\) 后小导子归一总权 \(\ll Q_0 L\)，仍远小于 \(N e^{-2\ell^7}\)。
- \(r\sim R>Q_0/2\)：把 k 个坐标分为两个非空组（这里 k≥2），记组乘积支持 \([1,X],[1,Y]\)，\(XY\le2N,\ \min(X,Y)\ge y\)。固定 h，去 \((n,h)>1\) 只截两个系数；标准素因子唯一分解给每项系数 ≤\(k!\le \exp(O_A(\ell\log(2+\ell)))\)。如 D8 般对 primitive χ 用乘法大筛两次和 Cauchy，归一块和
\[
 \ll \exp(O_A(\ell\log(2+\ell)))\,
    [\,N/R+N/\sqrt y+\sqrt N R\,].
\]
\(Q_0/2\le R\le D\)，\(D=\sqrt N\exp(-2\ell^7)\)，再和 \(O(L)\) dyads 与 \(\sum_h1/\phi(h)\ll L\)，得 \(N\exp[-\ell^7+O_A(\ell\log(2+\ell))]\)；全程取绝对值，uniform reduced class \(a\)。
- 恢复 \(\tau_3(q)\)：低尾 \(\tau_3\le e^{\ell^6}\) 可由上述余量支付；高尾用真素数组合 \(|C_q(a)|\le k!(2N/q+1)\)，主项同样 \(\ll N L^{O(1)}/q\)（\(M_0\ll 2^{O(k)}N\) 亦可）。\(\sum_{q\le D}\tau_3^2(q)/q\ll L^9\)，于是高尾 \(O(N\exp[-\ell^6+O_A(\ell\log(2+\ell))])\)。这证 (3)。

平方 Selberg 权按 \(q=[d,e]\) 汇集至多 \(\tau_3(q)L^2\)。式(3) 支付全体 boxes 及权后仍 \(O_A(NL^{-A})\)，剩余主项如第3节。此处需普通 PNT 的超多对数强形式与 excluded conductor，对经典 fixed-exponent Siegel–Walfisz 直接累加膨胀格子是不够的。

## 5. 真实中心位移与适用边界

取两个阈值相减。F7 总平方能量是 \(|s-t|\)，删去一因子 prime stratum 后是 \(|s-t|-(s-t)^2\)。式(1) 遂给真实全部 rough composite（不是只在 \(\theta,\psi<1/4\)）
\[
 \sum\Lambda |R_s-R_t|^2/L
 \le(4+o(1))NS\,[|s-t|-(s-t)^2]+O_A(NL^{-A}).
\]
这是 **上界**，不与 B42 的短区间等式冒充替代。换成固定对数位移 \(H\)（阈值 \(r/2\mapsto r/2+H,\ r=\log P\)），直接使用同一证明：越端阈值 clamp 至 \([0,r]\) 不改变 k≥2 的实际 ramp，因超过 \(r\) 时 affine 项在交错和中抵消；盒 oscillation 仍 \(O(2^kk\rho)\)。径向积分中 F7 对每个 r 用 \(|s-t|\le |H|/r\)，所以未除 L 的真实平方差上界 \((4+o(1))NS |H|+O_A(NL^{-A})\)。此论证不把 \(r=\log P\) 错当常数 L。结合 F3 §local estimate 的普通两留数上筛 \(\sum_{P^- >y}\Lambda(N-P)\ll NS/\log y\)（其 (F3.2) 取 \(A=1,J=N,Q=y\)；极小 prime 或 prime powers 项可忽略），Cauchy 得全部 rough composite 的**真实一阶绝对位移代价**
\[
 \sum \Lambda |F_{r/2+H}(P)-F_{r/2}(P)|
 \ll_\sigma NS\sqrt{|H|/\log y}+O_A(NL^{-A}).
\]
从而 \(H=o(\log y)\) 的中心平滑误差为 \(o(NS)\)，不保证 \(H\asymp\log y\) 或 polynomial prime markers。所有结论都不把平方矩误报成所缺的全体正一阶预算。