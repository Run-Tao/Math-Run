# B10：真实素导子层的二项核、余因子素因子个数集中与奇偶频率

2026-12-29｜路线 B，独立内部技术笔记。目标是把 [B9 §5](../../09-high-frequency-and-transition/B9-transition/B9-transition-zh.md) 的 **实际** 尖斜坡子层压缩到临界精度，不把另一个模型的抵消当成原问题的解。本文不证明 Goldbach、不证明该层有号抵消，也不宣称优先权或已达到发表标准。除明确标示的待证判据，以下推论用无条件经典工具与 B9 的实际计数。

## 1. 设定与结论

\(N=\prod_{p\le y}p,\ L=\log N,\ \ell=\log L,\ R=\sqrt N/L^B,\ J=N/R,\ \alpha=\sqrt N/L^D\)。\(B\) 固定并满足 B9 的无号计数参数，\(D>0\) 固定。以下 \(r\) 总在 \((R,2R]\) 取素数，\(m=rj\in I=[N/3,2N/3]\)，\(n=N-m\)。因 \(J/6\le j\le 2J/3\)，写 \(\xi_j=\log(j/J)\) 有界。真实有号子层为
\[
E=-\sum_{r,j:(r,j)=1}\Lambda(N-rj)\mu(j)\frac{r-2}{r-1}\,T_{rN}(j/\alpha),\quad
T_Q(x)=\sum_{\substack{d\le x\\(d,Q)=1}}\frac{\mu(d)}{\varphi(d)}\log(x/d).
\]
这里 \(T_{rN}=T_N\) 在上述自变量上对于大 \(N\) 精确成立，因为 \(r>j/\alpha\)。B9 §5 对同一个域证明
\[
 C_N=\sum_{r,j}\Lambda(N-rj)\mu^2(rj)\sim \frac{2\log 2}{3}\frac N L. \tag{1}
\]
本文只使用这个单层计数，不应用于所有共振或所有偶数。

令 \(u_0=B+D,\ H(u)=\int_0^u\rho(v)\,dv,\ H_0=H(u_0),\rho_0=\rho(u_0)\)，\(\rho\) 为 Dickman 函数。定义 \(M_t=\sum_{r,j:(r,j)=1}\Lambda(N-rj)\mu(j)\xi_j^t,\ t=0,1\)。**结论一**：
\[
 E=-\ell H_0M_0-\rho_0M_1+O_{B,D}\!\left(\frac N{L\ell}\right). \tag{2}
\]
**结论二**：对每个固定 \(A>0\)，存在常数 \(c_A\)，使
\[
\mathcal K_A=\left\{k:\ |k-(\ell-\log\ell)|\le c_A\sqrt{\ell\log\ell}\right\}.
\]
在原有号和中要求 \(k=\omega(j)\in\mathcal K_A\)，丢掉部分的**逐项绝对值之和**
\[
 \ll_{A,B,D}N/(L\ell^A). \tag{3}
\]
同样可只保留 \(n\) 为真素数。在 \(\mu^2(rj)=1\) 的支集上，\(\omega(j)=\Omega(j)\)。这里的“集中”是上界，不是局部极限定理；亦不证明均值精确为 \(\ell-\log\ell\)（窗口宽于 \(\log\ell\)）。

## 2. 二项核的证明

记 \(S_Q(x)=\sum_{d\le x,(d,Q)=1}\mu(d)/\varphi(d)\)。对固定 \(U\ge\max(2,u_0+1)\)，所有 \(0\le u\le U\) 和任意固定 \(a>0\)，
\[
 S_N(y^u)=\rho(u)+O_{U,a}((\log y)^{-a}). \tag{4}
\]
理由如下。在 \([1,U]\) 定义正测度 \(\sigma_y=\sum_{y<p\le y^U}(p-1)^{-1}\delta_{\log p/\log y}\)，\(\sigma=dt/t\)。定量 PNT 给 \(\pi(x)=\operatorname{Li}(x)+O_m(x/\log^m x)\) 及 \(\vartheta(x)=x+O_m(x/\log^m x)\)，每个固定 \(m\) 都可用；例如见 [Fiori–Kadiri–Swidinsky，PNT 误差](https://arxiv.org/abs/2204.01980)。对 \((y,y^t]\) 分部求和，用 \((p-1)^{-1}-p^{-1}=O(p^{-2})\) 总和 \(O(1/y)\)，得
\[
 \sup_{t\in\mathbb R}|(\sigma_y-\sigma)((-\infty,t])|\ll_{U,a}(\log y)^{-a}.
\]
具体地，积分主项为 \(\int_y^{y^t}dv/(v\log v)=\log t\)；误差端点 \(O((\log y)^{-m})\)，误差积分 \(O((\log y)^{1-m})\)，故取 \(m>a+2\)。\(t<1\) 或 \(t>U\) 为常数延拓。

写 \(D_k(\tau;u)=\tau^{*k}((-\infty,u])\)。对两个测度的第 \(k\) 次卷积之差逐因子相减，并先积分差测度：其积分域正是 \((-\infty,u-t_2-\cdots-t_k]\)。另外 \(k-1\) 个测度均为正且总质量 \(\le C_U\)，故单形边界上的一致误差 \(\le k C_U^{k-1}\|\mathrm{cdf}(\sigma_y)-\mathrm{cdf}(\sigma)\|_\infty\)。无需边界光滑或遗漏整数端点。被放回的重复素数元组的总权 \(\ll_{U,k}\sum_{p>y}(p-1)^{-2}\ll_{U,k}1/y\)。非零 Möbius 项至多有 \(\lfloor U\rfloor\) 个素因子，于是 \(S_N(y^u)\) 与 \(\sum_k(-1)^kD_k(\sigma;u)/k!\) 的差满足 (4)。该有限单形和等于 \(\rho(u)\)：在边界 \(\sum t_i=u\) 利用对称性有 \(uD_k'(u)=kD_{k-1}(u-1)\)，求和后解出 \(u\rho'(u)=-\rho(u-1)\)，初值 \([0,1]\) 恒为 1（B9 §4）。

积分恒等式 \(T_N(y^u)=(\log y)\int_0^u S_N(y^v)\,dv\) 将 (4) 转为 \(T_N(y^u)=(\log y)H(u)+O_{U,a}((\log y)^{-a})\)，用 (4) 时将指数增加 2。由 \(L=\vartheta(y)\) 可把 \(\log y\) 换成 \(\ell\)，差 \(O_a((\log y)^{-a})\)。\(\log(j/\alpha)=u_0\ell+\xi_j\)。函数 \(\rho\) 在固定紧区间上 Lipschitz（用微分延迟方程以及分段拼接），故 \(H\) 有一致的一阶 Taylor 余项 \(O(|\Delta u|^2)\)，即使 \(u_0\) 为整数也成立。于是
\[
 T_{rN}(j/\alpha)=\ell H_0+\rho_0\xi_j+O_{B,D}(1/\ell). \tag{5}
\]
另外 \((r-2)/(r-1)=1+O(1/R)\)，整个核为 \(O(\ell)\)。对 (5) 的误差取绝对值后必须按 (1) 而非按全体 \(N\) 个整数累加：\(\sum\Lambda(n)|\mu(j)|1_{(r,j)=1}=C_N\)。得到误差 \(\ll C_N(\ell/R+1/\ell)\)，即 (2)。只保留 \(\ell H_0\) 的一致点态误差是 \(O(1)\)，在无号求和下只能保证 \(O(N/L)\)，不足以直接宣称低于临界规模。

## 3. 两个线性式的统一上筛与层集中

(i) **排除特殊项。** \(n\) 为非平凡素数幂时，可能的 \(n\) 总数为 \(O(\sqrt N L)\)（枚举指数），每项 \(\Lambda(n)\le L\)。一个 \(m=N-n\) 至多有两个区间内的不同 \(r\)，因 \(R^3>N\) 对大 \(N\) 成立，且 \(r\) 给定时 \(j\) 唯一。即使 \(n\) 的底素数整除 \(N\)，总亦为 \(O(\sqrt N L^2)\)，可乘 \(O(\ell)\) 后忽略。其余 \(n\in I\) 是 \(>y\) 的真素数；若 \(p\mid (rj,N)\) 则 \(p\mid n\) 而 \(p\le y\)，矛盾。因此 \(r,j\) 的每个素因子均 \(>y\)。又只需 \(\mu^2(rj)=1\)，排除重复因子和 \(r\mid j\)。

(ii) **截去过大层。** \(j\le J,\ k=\omega(j)>\ell^2\) 时，\(1\le2^{\omega(j)-\ell^2}\)，并有 \(\sum_{j\le J}2^{\omega(j)}\le\sum_{j\le J}\tau(j)\ll J\log J\)。粗略乘 \(O(R/L)\) 个 \(r\) 与权 \(L\) 后，无核总量 \(\ll NL\,2^{-\ell^2}\)，即使再乘 \(\ell\)，也小于 (3)。\(k=0\) 对大 \(N\) 不可能，因为 \(j\ge J/6>1\)。

(iii) **最大素因子使筛长仍够。** \(1\le k\le\ell^2\)，令 \(q=P^+(j)\)，\(a=j/q\)。\(q\) 唯一，\(a\) 平方自由、恰有 \(k-1\) 个 \(>y\) 的素因子，并与 \(rN\) 互素；正是这里用到平方自由。实际解必有
\[
 (J/6)^{1/k}\le q\le Y:=2J/(3a),\qquad \log Y\gg L/k. \tag{6}
\]
只对这样的 \(a\) 启动上筛，否则计数为零。在计数上界中放宽 \(q\) 必须为最大因子、不得整除 \(a\) 等条件只会高估，不会减小上界。保留 \(N-raq\in I\) 且为正素数。

(iv) **两线性式统一上筛。** 对固定可行 \(r,a\)，取 \(z=Y^{1/100}\)。先付 \(O(z)\) 个 \(q\le z\)，此代价一致 \(\ll Y/\log^2Y\)，由 (6) 知 \(Y\to\infty\) 一致成立。\(q>z\) 且 \(N-raq\in I\) 为素数时，\(N-raq\ge N/3>z\)（\(Y\le J<N/3\) 最终成立），所以不能被 \(p\le z\) 整除。对 \(p\le z\) 禁止 \(q(N-raq)\equiv0\bmod p\) 的类数为
\[
\nu(p)=\begin{cases}2,&p\nmid Nra,\\1,&p\mid Nra.\end{cases}
\]
因 \((ra,N)=1\)：若 \(p\mid N\) 则两个零点合并，若 \(p\mid ra\) 则第二式为非零常数。\(2\mid N\)，故始终 \(\nu(p)<p\)。对 \(z<p\le Y\) 设禁止类数为零。直接应用 [Tao–Teräväinen, Lemma 3.2 (sieve upper bound)](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12663)：整数集于每个 \(p\le Y\) 避开这些类时，基数至多 \(C Y\prod_{p\le z}(1-\nu(p)/p)\)，常数仅依赖类数上界 \(2\)，与形式系数和 \(Y,r,a,N\) 无关。实数 \(Y\) 可取整，不改变常数。因 \((1-2/p)/(1-1/p)^2=1-1/(p-1)^2\)（\(p>2\)），Mertens 乘积即给
\[
 \#\{q\le Y:q,\ N-raq\in\mathbb P,\ N-raq\in I\}
 \ll \frac{Y}{\log^2Y}\prod_{\substack{p\mid Nra\\p>2}}\frac{p-1}{p-2}
 \ll \frac{Y k^2\ell}{L^2}. \tag{7}
\]
第一个上界的 \(\log z=(\log Y)/100\) 控制各个筛长，不是用 \(\log N\) 替代所有 \(\log Y\)。\(N\) 的局部因子乘积 \(\ll\log y\ll\ell\)（取对数用 \(\sum_{p\le y}1/p\)）；\(ra\) 上的至多 \(k\le\ell^2\) 个素因子均 \(>y\)，因子乘积 \(\le\exp(O(\ell^2/y))=O(1)\)。于是所有常数一致。

(v) **阶乘包络与尾。** 令 \(C_{N,k}^{(p)}=\sum\log n\)，对 \(n\in\mathbb P,\ \mu^2(rj)=1,\omega(j)=k\) 的实际对求和。\(M=\sum_{y<p\le J}1/p=\ell-\log\ell+O(1)\)，\(e^M\ll L/\ell\)，来自 Mertens 与 \(\log J=L/2+B\ell\)。由 \(\sum_a1/a\le M^{k-1}/(k-1)!\)（扩为有序素数元组）和 \(\#r\ll R/L\)，将 (7) 乘首端权 \(L\) 后得
\[
 C_{N,k}^{(p)}\ll \frac{N\ell}{L^2}\,k^2\frac{M^{k-1}}{(k-1)!}\qquad (1\le k\le\ell^2). \tag{8}
\]
因此任何固定 \(k\) 的含核绝对贡献是 \(O_{k,B,D}(N\ell^{k+1}/L^2)\)，严格小于临界规模。现设 \(X\sim\mathrm{Poisson}(M)\) **仅用于书写阶乘数列**，不是对真实素数的独立性假设。由 (8) 及 \(e^M\ll L/\ell\)，窗口外无核质量至多
\[
 \ll (N/L)\,\mathbb E[(X+1)^2\,1_{|X+1-(\ell-\log\ell)|>c_A\sqrt{\ell\log\ell}}]
\]
（另加 (i),(ii) 的小项）。用 \(\mathbb E[(X+1)^4]\ll\ell^4\) 与 Cauchy，右侧至多 \(O((N/L)\ell^2)\) 乘尾概率平方根。Poisson 指数矩 \( \mathbb E[e^{sX}]=\exp(M(e^s-1))\) 给 \(\Pr(|X-M|\ge t)\le 2\exp(-t^2/[2(M+t)])\)。取 \(t=c_A\sqrt{\ell\log\ell}-O(1)\)，其与 \(M\) 之比趋零；于是概率 \(\ll\ell^{-c_A^2/3}\) 对充分大 \(N\) 成立。取例如 \(c_A=10\sqrt{A+10}\) 足以吞掉平方根、\(\ell^2\) 以及 \(O(\ell)\) 的整个核。得到 (3)。同一 \(m\) 的不同 \(r\) 按原和重复计数是有意的，而最大因子 \(q\) 对每个 \(j\) 只有一个；无须对 \(m\) 的另一分解人为去重。

## 4. 真正剩下哪个 Fourier 模式？

选 \(A=2\) 的窗口，略去已证明可忽略的素数幂。定义非负层计数与实际对数权
\[
 A_k=\sum_{\rm real,\ \omega(j)=k}\log n,\qquad
 B_k=\sum_{\rm real,\ \omega(j)=k}(\log n)\xi_j,\qquad
 W_k=\ell H_0A_k+\rho_0B_k.
\]
“real”指 \(r,j,n\) 满足 §1 原域、\(\mu^2(rj)=1\) 且 \(n\) 为素数，窗口外设三者为零。由于 \(\xi_j\) 有界且 \(H_0>0\)，对大 \(N\)，\(W_k\ge0\) 且总和 \(\sim (2\log2/3)H_0N\ell/L\)。取有限生成多项式 \(P_N(z)=\sum_k W_k z^k\)。由 (2),(3) 得**按临界精度等价**：
\[
 E=-P_N(-1)+O(N/(L\ell)),\qquad E=o(N/L)\quad\Longleftrightarrow\quad
 \frac{P_N(-1)}{P_N(1)}=o(1/\ell). \tag{9}
\]
即只对 \(\omega(j)\) 的一个字符 \(k\mapsto e^{i\pi k}\) 要求相对 \(o(1/\ell)\) 的有号精度。单边目标则直接翻转符号，不能用绝对质量代换。注意：单独要求 \(M_0=o(N/(L\ell)), M_1=o(N/L)\) 足够但不是必要条件，两项也可能相消。也可要求窗口内 \(\sup_t\left|\sum_{j/J\le t}\Lambda(n)\mu(j)\right|=o(N/(L\ell))\)，其中仍对 \(r\) 及同一域求和：分部求和与 \(\xi=\log t\) 在 \([1/6,2/3]\) 有界变差便同时控制两项；这是较强的单个充分估计，不称已经证明。

一个可审计但未证的替代判据：把 \(W_k\) 在全体整数上零延拓，取 \(\Delta W_k=W_k-W_{k-1}\)。则无任何端点误差，
\[
 \sum_k(-1)^k\Delta^sW_k=2^sP_N(-1).
\]
例如 \(\sum_k|\Delta^3W_k|=o(N/L)\) 是充分条件，而不是把粗糙层分布默认成光滑曲线。严格反例检验：分别在偶/奇 \(k\) 上取权 \(\binom{h}{k}\)，再归一化，两种分布的 \(0,\ldots,h-1\) 阶阶乘矩完全一致（\((1-z)^h\) 在 1 消失 \(h\) 阶），但在 \(-1\) 的值分别为 \(+1,-1\)。可整体平移两者而保持低阶矩相等。该例是对“有限阶矩足以读出奇偶”这一推断的反例，不是实际算术权的反例。

**与 Huang–Li 的区别。** [Huang–Li, arXiv:2005.03811v2，第4页](https://arxiv.org/pdf/2005.03811v2#page=4) 的 \(EH_\mu\) 逐模数控制
\[
 \sum_{n\le t,\ n\equiv b\bmod r}F_N(n)-\frac1{\varphi(r)}\sum_{n\le t}F_N(n),
 \qquad F_N(n)=\Lambda(n)\mu(N-n)
\]
的模数平均绝对值（最大化约化类和端点）。本层 \((r,N)=1\)，在 \(n\equiv N\bmod r\)，若 \(r^2\mid N-n\) 则 \(F_N=0\)，否则 \(\mu(N-n)=-\mu(j)\)，所以对 **全窗口、无 \(\omega\) 截断** 的 \(M_0\) 精确有
\[
 M_0=-\sum_{r}\sum_{n\in I,\ n\equiv N\bmod r}F_N(n).
\]
故即便暂时假设在该范围有 \(EH_\mu\)，扣除分布误差仍留下
\(-(\sum_r1/\varphi(r))\sum_{n\in I}F_N(n)\)，并非零。此因子 \(\asymp1/L\)，未知全局有号均值仍关乎临界尺度。对 \(M_1\) 则有随 \(r,n\) 变化的对数权，可按端点分部求和，不能扔掉中心项。本文未调用 \(EH_\mu\)，也未说明本层等价于整个 Goldbach 余项。特别，原 B9 过渡层还有 \(r\nmid m\)、其他导子与其他 \(m\) 区间；其相消并未排除。

## 5. 实际计算与边界

同目录 [verify.mjs](verify.mjs) 及 [verification.json](verification.json) 为实际执行的复核脚本和输出。诊断使用 \(\sqrt N/8<r\le\sqrt N/4,\ \alpha=\sqrt N/4\)，**不是**冒充渐近 BV 参数。含正确素数幂与平方自由权时：
- \(N=30030\)：按原式和按 \(\omega(j)\) 分层算得的 \(E\) 一致至 \(1.4\cdot10^{-12}\)，\(E=2950.44239095\)。真素数首端对的 \(k=1,2\) 无权计数为 154、20。
- \(N=510510\)：相应误差 \(8.8\cdot10^{-11}\) 以下，\(E=22157.93653239\)；真素数首端计数为 1241、480。两个样本的有限差分恒等式在整数无权计数上均核到 \(s=4\)。
- \(u_0=2,\ \xi=-\log2\) 用 \(H(2)=3-2\log2,\rho(2)=1-\log2\)。\(y=800\) 时核与仅首项的差为 \(-0.213624\)，扣第二项后为 \(-0.000930\)；其他五个样本有波动，不用于外推。
- 奇偶矩反例对 \(h=8,16,24\) 逐阶用 BigInt 验证。未运行 Lean；无形式化验证主张。

**判断。** B9 的 \(N\ell/L\) 绝对质量并非由\(j\)只有一两个素因子的配置造成；在本层，远离素因子个数窗口的贡献可无条件付掉，且锐核在 \(N/L\) 临界精度上只有一个新对数权项。窗口内的交错和 (9) 仍未定号。下一步若能拿出真实权 \(W_k\) 的负频率信息或足够的层间差分正则性，才是超越本轮上筛的进展。
