# 第五轮独立审查：复杂参数软筛、解析外推与固定参数平均

审稿对象：complex-parameter-barrier.zh.md 与 fixed-parameter-average-and-hard-term.zh.md。主定理与反例均通过严格核算；未见致命错误。双重极限不等于固定参数逐点极限，卷积弱收敛不等于每个偶数处的系数下界，抽象反模型不等于真整数乘法反模型。未作发表优先权或完整 Lean 核验。

## 1. 复参数的一致界与 Montel

$|c|\le K,K\ge1$；$a=\log p/\log N$。积分公式 $1-e^{-ca}=ca\int_0^1e^{-tca}dt$ 给 $|1-e^{-ca}|\le Ka e^{Ka}$。两边共享素数计两次，$\sum a\le2$。故
\[
 |F_c(n)|\le e^{2K}\prod Ka\le e^{4K}\prod\min(1,Ka).
\]
第二步利用 $Ka>1$ 时 $Ka\le e^{Ka}$。取 $z=N^{1/(4K)}$，只留小奇素因子（$Ka\le1/4$），共享因子的平方改一次只增大上界。以概率 $1-Ka$ 开启对应禁类的并集，由第四轮已核对的 Ford Thm2.4、统一筛维条件及 $r_d$ 余项，期望 Euler 乘积比硬筛的对数比 $O(\frac K{\log N}\sum_{p\le z}\frac{\log p}{p})=O(1)$。硬筛 $O(\mathfrak S(N)/\log^2 z)$，余 $O(z^2)$。所以 $\sup_{|c|\le K}|H_N(c)|\ll e^{4K}K^2$ 对各固定 K 和足够大 N 成立，有限小 N 吸收。这里的上界并非 N、K 任意共同变化的统一渐近，但足够 Montel。

H_N 为有限指数多项式整个函数；局部一致界排除 Montel 的无穷极限，任何偶 N_j 序列有局部一致收敛子列，Cauchy 公式保证各阶导数收敛。二阶**系数** $H_N''(0)/2=R_\Lambda(N)/(\mathfrak S(N)N)$ 精确。只有在一列有有限聚点的固定参数上获得**精确点态极限**才允许用恒等定理证明所有整个子极限相同；若其二阶系数正，扣去严格素数幂污染才推出定量 Goldbach。稿件没有取得这项额外的逐点精确极限。

## 2. Ford 基本引理、随机标签与大参数

亲查 [Ford, Sieve Methods lecture notes, Thm3.6(b)，印刷页38](https://ford126.web.illinois.edu/sieve2023.pdf#page=38)。在 $2\le z\le D^{1/2}$、(g),(r),(Ω) 且 $\kappa\le\kappa_0,B\le B_0$ 时，确有 $s=\max(100,\log D/\log z)$，
\[
 S(A,z)=XV(z)(1+O(e^{-s\log s+s\log_3s+O_{\kappa_0,B_0}(s)}))+\Delta\sum_{d\le D,d\in P(z)}|r_d|,\quad|\Delta|\le1 .
\]
$\log_3$ 是三次迭代对数；常数只由筛维上界决定。每个实现 $g(p)\le \min(2/p,2/3)$；p=2（因 N 偶）不同禁类至多一个，$g(2)\le1/2$。未开启可取 g=0。故 (Ω0) 及 (Ω) 常数统一；CRT 的余项 $|r_d|\le d$ 总量 $O(D^2)=O(N^{2/3})$。固定充分大 c，$\delta=c^{-1/2}<1/6$，z=floor(N^δ), D=floor(N^{1/3}) 满足整数条件。先 N→∞ 得 $s\to\max(100,\sqrt c/3)$，再 c→∞ 得筛相对误差 $O(e^{-C\sqrt c\log c})$；固定 c 时 s 不自动趋无穷。

每个 p 的两个**有标签**禁类分别以概率 $q=p^{-c/\log N}$ 独立开启。p∤N 时所选不同类数期望 2q；p|N 时是两标签至少一开启概率 $2q-q^2$，包括2。共同 p 所致两侧留存概率必须为 $(1-q)^2$（不能改成一次 $1-q$），恰还原小素因子的原两侧乘积。跨素数的独立性只在人工选择有限筛位的概率空间，不是对真实素数对的独立假设。取期望得
\[
 U_{c,N}=\prod_{p\le z,p\nmid N}(1-2q/p)\prod_{p\le z,p\mid N}(1-(2q-q^2)/p).
\]
p>floor(N^δ) 即 p>N^δ；两侧大素因子数≤2/δ，遗漏乘积至少 $(1-e^{-c\delta})^{2/\delta}$，相对损失 $O(\sqrt c e^{-\sqrt c})$，仍须先固定 c 再放大 c。

## 3. Mertens、真实奇异级数与 Euler 常数

硬筛 $V_N(z)=(1+o_c(1))e^{-2\gamma}\mathfrak S(N)/(\delta^2\log^2 N)$，对偶 N 一致：非因子的大 p 尾由 $\sum_{p>z}p^{-2}$ 控制，p|N且p>z 的 $\sum1/p\le\log N/(z\log z)=o_c(1)$；Mertens 给剩余常数。非公因子的 U/V_N 因子 $1+2(1-q)/(p-2)$，log=2(1-q)/p+O((1-q)/p²)。共同因子的比值 $1+(1-q)^2/(p-1)$（p=2 同样成立），与统一 log 主项的偏差 O((1-q)/p)。平方分母误差 $O(c/\log N)$；公因子误差 $\ll(c/\log N)\sum_{p|N}\log p/p=o_c(1)$，p≤logN 部分 O(loglogN)，其余 O(1)。于是比值对数主项确为 $2\sum_{p≤z}(1-q)/p$。

t=logp/logN 坐标上固定区间 [a,b] 的素数倒数质量趋 $\log(b/a)$。小端 t≤ε 以 $\sum_{p≤N^\varepsilon}\log p/p\ll\varepsilon\log N$ 得权贡献 O(cε)，所以
\[
 \sum_{p≤z}(1-q)/p\to\int_0^\delta(1-e^{-ct})dt/t.
\]
Euler 常数证明有效：$J(n)-H_n=\int_0^n((1-u/n)^n-e^{-u})du/u$，u≤1 的绝对被积项≤1，u>1 时≤e^{-u}/u；支配收敛趋0。由 J(v)−logv 导数 −e^{-v}/v，把整数极限扩展至全 v，再积分尾得 $J(v)=\log v+\gamma+O(e^{-v}/v)$。取 v=cδ=√c，正规化 U 常数 $e^{-2\gamma}\delta^{-2}e^{2J(v)}=c²(1+O(e^{-\sqrt c}/\sqrt c))$，Euler 常数发生准确消去。$N^{2/3}$ 加性误差正规化后消失。故 $\lim_{c\to\infty}\limsup_{N\to\infty,\,2|N}|H_N(c)/c²-1|=0$ 严格成立，内层不能换固定 c 的已知精确极限。

## 4. 指数精确的抽象反例

J0 的正积分近零 O(u)、远端 O(u^{-3})，故严格正有限。I(c) 的裸权 $t^{-3}dt$ 总质量无限，不应称有限正测度；但四个小因子在复紧集上一致 O_K(t⁴)，带核积分被 O_K(t) 控制，按参数积分或 Morera 可知整个。所有核两侧分别参数和为1。c→0 时 I(c)=O(c⁶)，8(1-e^{-c/2})⁴=c⁴/2+O(c⁵)，所以 F 二阶系数为0。c→+∞ 时 $1-2t\ge1/2$，大因子与1差 O(e^{-c/2})；主积分
\[
 \int_0^{1/4}(1-e^{-ct})^4t^{-3}dt=c^2J_0-8+O(e^{-c/4}),
\]
扣掉的8=∫_{1/4}^\infty t^{-3}dt。附加8倍项准确恢复 $8+O(e^{-c/2})$，故 F=c²+O(c²e^{-c/4})。指数型亦可由总参数和2给 $\sup_{|c|\le K}|I(c)|\ll K^6e^{2K}$，兼容 H_N 的宽松 $K²e^{4K}$ 界。此反例确实排除“正规族+正核结构+指数准确的正参数大渐近⇒正二阶系数”的一般逻辑；但未声称由真实整数实现或满足全部 μ 除子恒等式。

## 5. 固定 c 一维均值与卷积弱测度

原稿链接的 *On some effective results involving zeros...* 确列经典 Mertens 界，但页面是 PhD Abstract，而非原始论文。建议改引直接研究 [Lee–Leong, New explicit bounds for Mertens function and the reciprocal of the Riemann zeta-function, v5](https://arxiv.org/abs/2208.06141v5)，其中 $x\log x\,e^{-\eta\sqrt{\log x}}$ 缩小 η 吸收对数后正给 $M(x)\ll xe^{-a\sqrt{\log x}}$。此为引用文字修补，不影响所用数学输入。

$W_s(n)=\sum_{d|n}\mu(d)d^{-s}$，0<s≤1。d≤√X 地板误差≤√X；补无限主和的尾由
$\sum_{d>D}\mu(d)d^{-1-s}=-M(D)D^{-1-s}+(1+s)\int_D^\infty M(t)t^{-2-s}dt$，
D=√X，统一 $O(e^{-b\sqrt{\log X}})$。大 d 换和 m≤√X，内和用 M(t) 的衰减及 $t^{-s}\le1,s\le1$，得 $O((X/m)e^{-a'\sqrt{\log X}})$；再调和求和吸收 logX。故 $\sum W_s(n)=X/\zeta(1+s)+O(Xe^{-b\sqrt{\log X}})$ 对 s 一致。

$M(x)=M_{\rm odd}(x)-M_{\rm odd}(x/2)$（非零偶 μ 来自2·奇数），迭代得 $M_{\rm odd}(x)=\sum_{j\ge0}M(x/2^j)$（参数<1 取0）。x/2^j≥√x 采用衰减及几何级数，余段总 O(√x)，所以仍同型。奇 n 的 d,m 都奇，奇倍数计数 $X/(2d)+O(1)$，且 $\sum_{d\,odd}\mu(d)d^{-1-s}=1/[(1-2^{-1-s})\zeta(1+s)]$；故奇 n 的主系数准确为 $1/[2(1-2^{-1-s})\zeta(1+s)]$，不是只将总权除2。取 s=c/logY 得奇权累计在 [0,tY] 主量 c tY/logY；偶权量 o(Y/logY)。

正权规范至 [0,2] 上有限测度，奇测度累计质量趋 t（n=1 的质量趋0）；弱收敛 Lebesgue。乘积测度在 1≤x+y≤2 的质量趋三角带面积 2−1/2=3/2，边界2D零测度；可以矩形网格严格夹逼，无配对独立假设。N 偶即两坐标同奇偶，偶–偶总质量趋0。对真实 s_N=c/logN，N∈[Y,2Y] 时 $|\log(s_N/s)|=O(1/\log Y)$；n≤2Y 的 $\omega(n)\ll\log Y/\log\log Y$；每因子的对数 s 弹性 $s\log p/(e^{s\log p}-1)\le1$，故全体真实权比 $1+o(1)$ 一致。得到
\[
 \sum_{Y≤N≤2Y,\,2|N}A_c(N)\sim\frac32c^2Y^2/\log^2Y,\quad
 \sum D_c(N)\sim\frac{3}{32}c^2Y^2/\log^2Y.
\]
D 的非零常数 $1/4-3/16=1/16$ 允许相减，均值对任意固定 c>0；若要逐项符号证书则仍须 c≤1/2。均值不推出所有 N 的符号。

## 6. 原结构的硬项

固定 c 时 δ 固定留着常相对筛误差；δ→0 虽使筛深参数趋无穷，大素因子截断下界 $(1-e^{-cδ})^{2/δ}$ 却趋0。此为当前方法误差不能同时消失，不是证明其他路线不可能。

中心 n,m∈(N/3,2N/3) 有 p|n 且 p>N/3 时必 n=p（否则 n≥2p>2N/3）；同理 m。z<N/3 时两小筛权均1，校正中交叉二阶项精确为 $\sum_{p+q=N,\ p,q\in(N/3,2N/3)}(pq)^{-c/\log N}$；固定 c 下等于 $e^{-2c}(1+O_c(1/\log N))R_{\rm center}(N)$。这是一项可达主量级的常系数，不能靠 N→∞ 丢掉；其它有号校正可能与其抵消，故不能径自把此正项当整体下界。等价的中心最大素因子恒等式 $W(n)=U(n)-1_{\mathbb P}(n)n^{-s_N}$ 正确：中国化解释是中心合数的任一素因子都≤n/2<N/3。

**结论：** 本轮两个主稿的筛引理、常数、正规族、反模型、固定参数总体均值与精确硬项均通过。所需开放命题仍是固定小 c 对所有大偶数的逐点正性，或固定参数的精确逐点整个极限；现有双重极限和均值均不足。没有证明 Goldbach。

