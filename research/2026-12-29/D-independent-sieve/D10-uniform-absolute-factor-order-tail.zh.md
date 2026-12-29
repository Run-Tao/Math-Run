# D10：中心 ramp 的指数绝对阶尾；把真实无限预算压缩为有限阶

**结果（数学上不需 GRH）。** 对中心 ramp \(R_k(a)=\sum_J(-1)^{|J|}(\frac12\sum_i a_i-\sum_{i\in J}a_i)_+\)、有序角测度 \(d\mu_k=dx_1\cdots dx_{k-1}/\prod_i x_i\)，设 \(B_k=\int|R_k(x)|d\mu_k=c_k^++c_k^-\)。从 (i) [F5](../F-independent-audit/F5-signed-coefficients-and-three-quarter-obstruction.md) 的 Fourier 恒等式，(ii) 额外的最小坐标负幂，以及 (iii) 无奇点 ratio cube，得到**绝对**阶数收敛，而非只对 signed \(s_k\) 抵消：
\[
 \sum_{k\ge K,\ k\ {\rm even}} B_k
 <57(100/111)^{K/2}\qquad (K\ge2\text{ 偶数}).\tag{1}
\]
更一般，对任意 \(\sqrt{8/9}<\rho<1\) 有 \(O_\rho(\rho^K)\)。这里的指数不是声称最优真实衰减率。借 [D9](D9-all-orders-real-angular-energy.zh.md) 的 **uniform k 矩形大筛**（不用交换 D7 定长极限）和 [F2](../F-independent-audit/F2-absolute-small-factor-erasure.md) 的真实小因子绝对删除，对于原 B29 unmarked, unit, squarefree \(P=N-n\) 的真实预算，有
\[
 \limsup_{N\to\infty,\,2|N}\frac1{N\mathfrak S(N)}
 \sum_{\substack{\omega(P)\ge K\ {\rm even}\\P\ {\rm unmarked,unit,sqfree}}}
        \Lambda(n)|R(P)| \le 228(100/111)^{K/2}.\tag{2}
\]
每个大偶数，不是舍掉稀疏例外。**\(K=200\)：全体更高偶阶合计不到 \(0.007\,N\mathfrak S(N)\)；\(K=240\)：不到 \(0.001\,N\mathfrak S(N)\)**（任意充分大 N）。包括正和负，不把它们相消。因而 B29 逐点证明可在任意固定误差预算内归约为有限阶真实项；这些有限阶包含粒度最大的 semiprime 及多项式大小素因子，并未解决。关于 B29 的 Goldbach 推论仍保留 B29 自身全部条件；没有证明 \(C_+<1\) 或 Goldbach。

## 1. 加权 Fourier 平方矩：为何需要用 \(\beta>1\)

在非负比值立方体设 \(a_k=1,\ a_i=\prod_{j=i}^{k-1}v_j,\ S=\sum_i a_i,\ x_i=a_i/S\)，\(d\mu_k=\prod_j dv_j/v_j\)。于是对 \(\beta>0\)
\[
 \int x_{\min}^{\beta}d\mu_k
 =\int_{[0,1]^{k-1}}\prod_j v_j^{\beta-1} S^{-\beta}\,dv
 \le \beta^{-(k-1)}. \tag{3}
\]
单用未加权 \(L^2\) 无法得到 \(L^1\) 阶尾（裸角测度无穷）。引入
\(A_{k,\beta}=\int R_k^2\sum_i x_i^{-\beta}d\mu_k\ge\int R_k^2 x_{\min}^{-\beta}d\mu_k\)。
下面证，对 \(1<\beta<2,\ b>1/2,\ \beta+2b<3\)，
\(\sum_{k\ge2,\ {\rm even}} b^k A_{k,\beta}<\infty\)。我们将特取 \(\beta b>1\)。

正径向 Laplace 变元：齐次度是 \(2-\beta\)，故
\[
 A_{k,\beta}=\frac1{k!\Gamma(2-\beta)}
 \int_{(0,\infty)^k}e^{-\sum a_i}R_k(a)^2\sum_i a_i^{-\beta}
                        \prod_i da_i/a_i .
\]
F5 中 \(R_k=(-1)^{k/2+1}2^{k-1}\pi^{-1}\int_0^\infty\prod_i\sin(ta_i)\,dt/t^2\)。平方后利用对称性，k 个相同的特殊坐标中的一项给
\[
 A_{k,\beta}=\frac{k\,4^{k-1}}{\pi^2 k!\Gamma(2-\beta)}
 \int_0^\infty\!\int_0^\infty J_\beta(t,u)J(t,u)^{k-1}
                 \frac{dtdu}{t^2u^2},
\]
\[
 J_\beta(t,u)=\int_0^\infty e^{-x}\sin(tx)\sin(ux)\frac{dx}{x^{1+\beta}},
 \qquad J=J_0=\frac14\log\frac{1+(t+u)^2}{1+(t-u)^2}\ge0.
\]
式子不以 \(J_\beta\) 具有任意符号为前提。固定 k 的 Fubini 绝对性：将两正弦取模的普通核在 \(t,u\ge1\) 为 \(O(1+\log(1+\min(t,u)))\)，在 \(t,u\le1\) 为 \(O(tu)\)，混合区 \(t\le1\le u\) 为 \(O(t)\)。特殊核取绝对也有 Cauchy
\(|J_\beta|_{\rm abs}\ll_\beta (tu)^{\beta/2}\)；\(t,u\le1\) 改 \(O_\beta(tu)\)，混合区 \(O_\beta(tu^{\beta/2})\)。故固定 k≥2 下在零点、双无穷、混合端分别可积，关键 \(\beta<2\)。不得在**随 k 求和**前把普通核都换成 \(\int|\sin\sin|\)，否则失去离对角消去。

对特殊核，\(\int_0^\infty\min(1,tx)^2 dx/x^{1+\beta}=[1/(2-\beta)+1/\beta]t^\beta\) 给显式
\(|J_\beta|\le C_\beta(tu)^{\beta/2}\)，\(\beta=3/2\) 时 \(C_\beta=8/3\)。取普通 \(J\) 的非负幂，特殊核才取模，Tonelli 对正 majorant 给
\[
 S_b:=\sum_{k\ge2,\ k\ {\rm even}}b^k A_{k,\beta}
 \le \frac{bC_\beta}{\pi^2\Gamma(2-\beta)}
 \int_0^\infty\!\int_0^\infty (tu)^{\beta/2-2}\sinh(b\lambda)\,dtdu,
 \quad \lambda=4J.
\tag{4}
\]
系数是 \(b\sinh(4bJ)\)：\(k4^{k-1}b^k/k!=b(4b)^{k-1}/(k-1)!\)。保留 \(\sinh\) 在零点的重要消失。

## 2. 双积分的显式上界与指数率

令 \(v=t+u,w=t-u\)；\(dtdu=dv\,dw/2\)，\(v\ge|w|\)，\(tu=(v^2-w^2)/4\)。固定 w，令 \(1+v^2=e^\lambda(1+w^2)\)。除去 (4) 外系数的双积分精确是
\[
 4^{1-\beta/2}\int_0^\infty
 e^\lambda (e^\lambda-1)^{\beta/2-2}\sinh(b\lambda)
  \int_{\mathbb R}\frac{(1+w^2)^{\beta/2-1}}{\sqrt{e^\lambda(1+w^2)-1}}\,
 dw\,d\lambda .
\tag{5}
\]
D 算出加权核界；F 对 (5) 的一维结构和可积性独立复审。大 \(\lambda\) 的 w 积分 \(\ll_\beta e^{-\lambda/2}\)（尾为 \(w^{\beta-3}\)），总有 \(e^{(b-(3-\beta)/2)\lambda}\) 衰减；小 \(\lambda\) 的 w 积分 \(\ll_\beta1+|\log\lambda|\)，乘 \(\sinh(b\lambda)\) 后为 \(O_{\beta,b}(\lambda^{-1+\beta/2}(1+|\log\lambda|))\)。故 (4) 绝对有限。

**可复核粗常数。** 取 \(\beta=3/2,b=37/50=.74\)。\(0<\lambda<1\) 用 \(e^\lambda<3,\ e^\lambda-1\ge\lambda,\ \sinh(b\lambda)\le2\lambda\)。w 分成 \(|w|\le\sqrt\lambda,\sqrt\lambda<|w|\le1,|w|\ge1\) 的双侧积分分别 ≤ \(2,\log(1/\lambda),4\)。故这段 (5) <\(9\int_0^1\lambda^{-1/4}(6+|\log\lambda|)d\lambda<90\)。\(\lambda\ge1\) 的 w 积分 ≤\(6\sqrt2 e^{-\lambda/2}\)（\(\int(1+w^2)^{-3/4}dw\le6\)），\(e^\lambda-1\ge e^\lambda/2\)，\(\sinh(b\lambda)\le e^{b\lambda}/2\)。这段 (5) 上界 \(6\cdot2^{5/4}\int_1^\infty e^{-(.75-.74)\lambda}d\lambda<1500\)。合计 <2000；外因子 \((8b)/(3\pi^2\sqrt\pi)<1/5\)，故 \(S_b<400\)。

逐 k 用带 \(x_{\min}^{\pm\beta}\) 的 Cauchy，再跨阶 Cauchy：
\[
 \sum_{k\ge K,\ 2|k}B_k\le
  S_b^{1/2}\left(\sum_{k\ge K,\ 2|k} b^{-k}\int x_{\min}^\beta d\mu_k\right)^{1/2}
 \le\sqrt{\frac{400\beta}{1-(\beta b)^{-2}}}\,(\beta b)^{-K/2}
 <57(100/111)^{K/2}.
\]
这证 (1)。固定 \(\beta=3/2\)，\(b\uparrow3/4\) 给任意 \(\rho>\sqrt{8/9}\)（常数随 \(\rho\) 变化）；并未取发散的临界点。零阶和奇数阶没有混入。

## 3. 真算术 transfer：不是无限个定长渐近相加

任意偶数 \(N\)，固定 \(0<\sigma<1,\ y=e^{L^\sigma}\)。对任何集合 \(\mathcal K\subset\{2,4,\ldots\}\)，下式对 \(W_k=|R_k|,(R_k)_+,(-R_k)_+\) 均成立，\(A>0\) 固定：
\[
 \sum_{\substack{P<N,\ \mu^2(P)=1,\ P^-(P)>y\\\omega(P)\in\mathcal K}}
 \Lambda(N-P) W_{\omega(P)}(\log p_i)
 \le (4+o(1))N\mathfrak S(N)\sum_{k\in\mathcal K}\int W_k d\mu_k
       +O_A(NL^{-A}). \tag{6}
\]
复核 [D9](D9-all-orders-real-angular-energy.zh.md) 第1–4节所需改动：(i) \(W\le2^k L\)，\(\omega>K_N=\lceil(A+25)\ell/\log2\rceil\) 的整数尾仍被 D9 的 \(L^2 4^\omega\) 粗界支配；\(k\le K_N\) 的小反射 prime 与 proper prime powers 仍需去掉。(ii) 同一全乘法盒 \(\rho_{\rm grid}=e^{-\ell^3}\)，\(W\) oscillation ≤\(k2^k\rho_{\rm grid}\)，上界 \(\ll2^k L\)，都小于 D9 已支付的 polylog 成本。同时放宽全有序元组，除 \(k!\)，不丢 squarefree 项；允许重复只在 upper 中。(iii) D9 的 super-log BV 式(3)完全作用于**不计权真实素数盒**，与 \(W\) 次数无关；本式只在每盒乘非负上包络 \(W_\Box\)，筛出的真素数再乘 \(\Lambda\le L\)。故 unconditional Landau–Page 除单质因子法和另列的 GRH 简证均原样成立。(iv) 径向普通积分对 degree one \(W(r x)=r W(x)\) 如今为 \(\int_0^{\log Z}e^r dr\le(1+o(1))N\)，不是二次的 \(e^r r\,dr/L\)。三种 \(W\) 的全阶正角度质量均由 (1) 有界，故消除盒 oscillation、ordinary PNT、uniform in \(\mathcal K\) 都合法。没有以 F2 的 L¹ 界替代任何平方界。

选 \(\mathcal K=\{k\ge K:k\ {\rm even}\}\)，结合 (1)。回到原 B29 选 \(0<\sigma<\min(\delta,1)\)，F2 对有一个因子 \(\le y\) 的全部 unmarked 原始数据给 unconditional \(o(NS)\) absolute upper；unit/其它真实子集可取正子集。因此严格得 (2)。若 \(K=K(N)\to\infty\)，(6) 的实际粗尾和 (1) 仍一致，F2原有绝对误差保留，故真实原始 unmarked \(\omega\ge K(N)\) 一概是 \(o(NS)\)。

## 4. 现在可以严格通过的无限阶极限，以及仍未解的有限问题

定义 \(C_\pm=\sum_{k\ge2,\ k{\rm even}} c_k^\pm\)，两者都有限。\(C_+=\log2+\sum_{k\ge6,\ k{\rm even}}c_k^+\)，因为 k=2 为正，k=4 非正。D7 的固定层真实 almost-all 定理 + (1),(2) 统一尾给：对固定 \(\epsilon,A>0\)，区间 \([X,2X]\) 中除 \(O_{\epsilon,A}(X/\log^A X)\) 个偶数外，
\[
 (\mathcal Q_{\rm mid}+\mathcal V)/(N\mathfrak S(N))=C_++O(\epsilon).
\]
负部总预算对应 \(C_-\) 也相同。在 GRH 的 D7 异常界下，为同一固定容差可取 \(O_{\epsilon}(X^{1-c_\epsilon})\)，不对 \(\epsilon\to0\) 统一声称固定省幂。证明：先按 \(\epsilon\) 选固定 K 使 (1),(2) 尾均小于指定容差，再把 D7 对其**有限**低层例外取并集；各固定层含或不含 unmarked 有同一常数。从而 F5 的 signed 恒等式 \(\sum s_k=1/2\) 可以实际解释为 \(C_+-C_-=1/2\)，而非用它假设未证的 absolute 收敛。F4–F6 提供真实 lower certificates；本文**不判定 \(C_+\) 是否跨过1**。即使算得 \(C_+<1\)，almost-all 也不是 all \(N\)。

**反例序列必须留下的有限层偏差（条件性）。** 若接受 B29 归约本身的全部假设（含其 Dirichlet GRH），而存在无真素数对的偶数无穷序列，则 \(G_\Lambda=o(NS)\) 沿该序列，因至少一端为 proper prime power。B29 (5),(8) 保留四因子及所有有利偶阶而不丢项时，给总 signed 偶层 \(=(1+o(1))NS\)，但 continuum signed 均值为 \(1/2\)。在 \(K=164\) 处截断，真实和模板高阶绝对尾分别≤\(228(100/111)^{82}+o(1)\)、\(57(100/111)^{82}\)。因此必有某个固定偶数 \(k\in\{2,4,\ldots,162\}\)，沿一条无限子列，
\[
 T_{k,\mathrm{unmarked}}^{\rm signed}/(N\mathfrak S(N))-s_k>.0054 .
\]
因为 \(81(.0054)+285(100/111)^{82}<1/2\) 有严格余量。该措辞是必要条件而非证伪该子列；尚缺的是逐点排除有限低阶的上偏，特别不能拿 D7 的异常集把指定 \(N\) 移走。

**机器证书范围。** [TailBudget.lean](TailBudget.lean) 的 Lean 4.19.0 只形式化有限数值余量及其随偶阶单调保持；无 sorry。核积分、无条件 BV 和趋近极限仍为上文解析证明，不伪称全篇 Lean。