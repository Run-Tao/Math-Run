# 几何安全半径的第二步：反射粗糙掩码与可检验复合误差
2026-12-29 · 真算术 B 线。此稿消除了上一轮**全域**粗糙预测器的对数级几何劣势，并给出允许半素数误报的独立误差观测。没有取得粗糙候选对的逐点下界，因此没有证明强哥德巴赫。

## 1. 先做不依赖真配对的投影：精确距离与真误差
偶数 N，固定筛阈 z 满足 $z> N^{1/3}$、$z<\sqrt N$（实际固定幂 $z=N^\alpha,\ 1/3<\alpha<1/2$）。令
\[
\mathcal R_z=\{2\le n<N:\ \ell(n)>z\},\qquad
A=A_N(z)=\{n:\ n,N-n\in\mathcal R_z\},
\]
$\ell(n)$ 指最小素因子。$\mathcal R_z$ 不包含1，A自动排除1和N−1。A 反射不变，仅须筛到 z；不知道真素数对也能构造。每个粗糙 n 只能是真素数或半素数（允许平方）。

限制在坐标集合 A 的子空间，取正的加权度量 $w_n=(\log n)^{-2}$；$\theta_A(n)=\log n$ 若 n 为素数，否则0，仅在 A 上有意义。任何全局非负候选 $g\ge0$ 在 A 上的限制记 $g_A$；以下距离公式不适用于含负坐标的候选。零配对锥为 $\mathcal Z_A=\{x\ge0:\sum_{n\in A}x(n)x(N-n)=0\}$，精确距离
\[
d_{A,w}(g_A)^2=\sum_{\substack{n\in A\\n<N/2}}
\min\!\left\{\frac{g(n)^2}{\log^2n},\frac{g(N-n)^2}{\log^2(N-n)}\right\}
+\mathbf1_{N/2\in A}\frac{g(N/2)^2}{\log^2(N/2)} .
\]
各反射轨道独立取最小，证明同欧氏距离版；度量不需关于反射对称。若 $\|g_A-\theta_A\|_w^2<d_{A,w}(g_A)^2$，则 θ_A 不在零锥，有真正素数表示。

令全局粗糙候选 $g(n)=\log n\,\mathbf1_{\mathcal R_z}(n)$。定义
\[
C_N(z)=|A|,\quad B_N(z)=\#\{n\in A:\ n\text{ 为复合数}\},\quad
m_N(z)=\frac{C_N(z)+\mathbf1_{N/2\in A}}2 .
\]
几何距离平方正好 $m_N$（反射轨道数，中央只计一次），真误差平方正好 B_N（复合坐标个数）。因此非循环证书为 $B_N<m_N$，真素数对轨道数至少 $m_N-B_N$。数学上这是反射候选中的坏端点计数，几何化并不自动提供数值下界。现在能改变的是 B 的可证尺度：不能再把全部粗糙半素数都算作误报。

## 2. 复合除数观测可精确恢复任意误报模型在 A 内的误差
这一节允许 g 在粗糙半素数上非零，不预设真素数支持。设全局 $g\ge0$ 支撑于 $\mathcal R_z$，**不先将其在 A 外置零**，因为仍需读真正的粗糙因子。z>2，故 g 在所有偶数上为0。定义
\[
D_g(v)=\sum_{d|v}g(d)-\log v,\qquad
r_g(n)=D_g(2n)+\log2.
\]
粗糙 n 为奇数，2n 的奇因子就是 n 的因子，偶因子 g 权为0，于是 $r_g(n)=\sum_{d|n}g(d)-\log n$。只需观测到**复合点2n≤2N**，无需对子集直接读取真实 θ 值。
对任一粗糙 n，所有严格大于1、小于n的粗糙因子 d 都≤N/z<z²，故它们自动是真素数。这个锚点区可由同一 z 筛识别，无需先知道较大素数或配对。在该区校准 $g(d)=\log d$ 是免费的算术校准；并非逐点真 Goldbach 假设。
校准后有精确式
\[
g(n)-\theta(n)=r_g(n)+\tfrac12\log n\,\mathbf1_{n\ {\rm is\ a\ square}},
\qquad n\in\mathcal R_z.
\]
因为若 n 为素数，r 就是其权误差；若 n=pq,p≠q，r=g(n)+log p+log q−log(pq)=g(n)；若 n=p²，只有一个严格正因子 p，r=g(n)−log p，补半个 log n 即得。粗糙平方必为素数平方，平方标记仅需整数平方根。
代入掩码，证明误差的**可观测精确证书**：
\[
\|g_A-\theta_A\|_w^2=
\sum_{n\in A}\left|\frac{r_g(n)}{\log n}+\tfrac12\mathbf1_{n\ {\rm square}}\right|^2.
\tag{2.1}
\]
左侧看似涉及未知真素数；右侧只含候选、粗糙掩码、整数平方测试、复合除数和。结合距离公式成为有限目标的真正可执行证书。对于第1节粗糙预测器右式恰数 B_N。注意对每个 n 直接求除数和实际会辨识其因子，故这个身份本身不是新的低复杂度解析证明。

若不校准，令 $\mathcal D(n)=\{d|n:1<d<n,d\in\mathcal R_z\}$。其元素自动为上述锚点素数，$|\mathcal D(n)|\le2$。更一般的精确误差：
\[
g(n)-\theta(n)=r_g(n)-\sum_{d\in\mathcal D(n)}r_g(d)+\tfrac12\log n\,\mathbf1_{n\ {\rm square}}.
\]
Cauchy给一个允许只知观测能量的上界（令 $r_g^+(n)=r_g(n)+\tfrac12\log n\,\mathbf1_\square$）：
\[
\|g_A-\theta_A\|_w^2\le3\sum_{n\in A}\frac{|r_g^+(n)|^2}{\log^2 n}
+3\sum_{\substack{z<d\le N/z\\ d\in\mathcal R_z}}
\left(\sum_{\substack{n\in A\\d\in\mathcal D(n)}}\frac1{\log^2 n}\right)|r_g(d)|^2.
\tag{2.2}
\]
内层权是锚点的反射候选图度。下一节给其无需实际因子枚举的统一上界 $\ll \mathfrak S(N) N/(d\log^4 N)$，常数在固定 $\alpha$ 的紧区统一。对 d>√N，同一证明不要求 d 是最小因子，只需 q≥z；取 q≤N/d，长度≥z，因此适当选择下述统一筛层即可。若校准不精确，不能丢弃该项。

## 3. 真尺度提升：只界同时与粗糙点配对的复合误报
记标准 Goldbach 奇异级数 $\mathfrak S(N)=2\prod_{p>2,p\nmid N}(1-1/(p-1)^2)\prod_{p>2,p\mid N}(1+1/(p-1))$。它有绝对正下界且 $O(\log\log N)$。对固定 $\alpha\in(1/3,1/2)$，
\[
B_N(N^\alpha)\ll \frac{\mathfrak S(N)N}{\log^2N}
\left(\log\frac{1}{2\alpha}+o(1)\right).
\tag{3.1}
\]
相较全域粗糙半素数 $N/\log N$，真正节省一个对数。掩码上的普通（未按对数归一化）平方误差至多 $\log^2N\,B_N$，故是相对于 $\mathfrak S(N)N$ 的小系数界，而不是不带奇异级数的统一常数界。常数可对 $\alpha$ 在例如 $[0.4,0.5)$ 统一；若需要更广区间，可固定任一大于1/3的下界。误差项 o(1) 是固定 α 时的绝对误差；不将其当作相对于 $\log(1/(2\alpha))$ 的均匀小量。

**证明。** 对每个复合端 $n=pq$ 唯一选其较小真素因子 p（相等时选一次），$N^\alpha<p\le\sqrt N$，q≥p 且 N−pq 粗糙。固定 p；q 为素数当然避开所有远小于 p 的素因子。把两线性式 $q,N-pq$ 同时筛于一个**另外选择的较小筛层** $w=N^{1/1000}$。对每个素数 $\ell\le w$，p 可逆，两者的坏 q 余类为0及 $N/p\bmod\ell$，故 $\nu_N(\ell)=1$ 若 $\ell|N$，否则2；因 N 偶，$\ell=2$ 也只有1个坏类。对平方自由 d，交集个数为区间主项 $H\nu_N(d)/d+O(\nu_N(d))$，CRT与起点无关。

使用标准筛法基本引理的上筛（Ford, Sieve Methods, Thm 3.6，统一有界筛维数，权绝对值≤1）。这里密度 $g(\ell)=\nu_N(\ell)/\ell\le2/\ell$，且 $\ell=2$ 时1/2；Mertens给二维上界乘积条件，常数与 N,p 无关。取区间长度 H 与 N/p 同阶（只求上界可直接用 q≤N/p），取水平 $D=H^{1/2}$；$H\ge\sqrt N$，$s=\log D/\log w\ge250$，基本引理给 $O(H\prod_{\ell\le w}(1-\nu_N(\ell)/\ell)+\sum_{d\le D}\nu_N(d))$。乘积由 Mertens 及局部因子为 $O(\mathfrak S(N)/\log^2 N)$，余项 $\sum_{d\le D}\nu_N(d)\le\sum_{d\le D}\tau(d)\ll D\log D=o(H/\log^2N)$。因此固定 p 的候选 q 数 $\ll\mathfrak S(N)N/(p\log^2N)$，统一常数。对 p 求和并用 PNT/Mertens $\sum_{N^\alpha<p\le\sqrt N}1/p=\log(1/(2\alpha))+o(1)$。证毕。这也证明(2.2)所述图度界：对固定粗糙锚点 d≤N/z，先检查该 d 自动为素数，q≥z，区间上限 N/d≥z>N^{1/3}，相同 w 和 D 即足够。不能把原来的巨大 z 直接当基本引理的筛层。

## 4. 固定倍数逼近平方根时的更细估计（独立证明）
令 z=$\sqrt N/L$，L>1 为固定常量。不能从(3.1)替换随 N 变化的 α 得到相对精度；改用短区间。仍写 n=pq、p≤q，p∈$(\sqrt N/L,\sqrt N]$。q 区间为 $[p,N/p]$，其长度 $H_p=N/p-p$。若 $H_p<N^{1/4}$，则 $p$ 距 $\sqrt N$ 不超过 $N^{1/4}$，直接按整数格点计该段 $O(N^{1/2})$，无需素数定理。否则可在此实际 q 区间仍用 $D=H_p^{1/2}$、$w=N^{1/1000}$（s≥125），上筛给 $O(\mathfrak S(N) H_p/\log^2N)$，所有余项可同比吸收。
PNT 在固定的 $p/\sqrt N$ 区间给
\[
\sum_{\sqrt N/L<p\le\sqrt N} (N/p-p)
=\frac{2N}{\log N}\left(\int_{1/L}^1(1/v-v)\,dv+o_L(1)\right).
\]
因此
\[
B_N(\sqrt N/L)\ll\frac{\mathfrak S(N)N}{\log^3N}
\left(\log L-\frac{1-L^{-2}}2+o_L(1)\right).
\tag{4.1}
\]
隐常数可独立于每个固定 L（例如1<L≤2），而 o_L 只在 L 固定时保证。系数在 L↓1 时二次趋零。平方端点和 q 区间整点取整误差已包含在上面的计数或 $O(N^{1/2})$ 小尾中。加权前 $g(n)=\log n$ 的普通平方误差在掩码上至多 $\log^2N\,B_N=o_L(\mathfrak S(N)N)$；相较上一轮全域的 N 级近平方根误差，又省一个对数。

## 5. 精确的剩余缺口：不将同一问题重新命名为突破
记 $r(N)$ 为完整有序真素数对**计数**（不是 Λ 权卷积），$r_A(N)$ 为在 A 的真素数对数。$r(N)-r_A(N)$ 只可能由某一端≤z 的真素数引起，每个这样的 p 只有一个 N−p，故 $0\le r-r_A\le2z$。若 $C_{SS}(N,z)$ 计 A 中两端皆复合的有序端点（中央复合时计1），精确
\[
r_A=C_N-2B_N+C_{SS},\qquad
|C_N-r|\le2B_N+2z.
\]
这包含小素数表示、中央以及双复合重复扣除；不是假定所有候选边只有一个坏端。
所以固定 α 靠近1/2时，由(3.1)有
\[
\lim_{\alpha\uparrow1/2}\liminf_{\substack{N\to\infty\\2\mid N}}
\frac{C_N(N^\alpha)\log^2N}{\mathfrak S(N)N}
=\liminf_{\substack{N\to\infty\\2\mid N}}\frac{r(N)\log^2N}{\mathfrak S(N)N}.
\tag{5.1}
\]
标准奇异级数有正下界，故 $2z$ 的归一化误差消失。这说明若寻求对固定 α→1/2 一致的正比例候选下界，实际等价于真定量 Goldbach 的正下界；不能靠重新命名去掉困难。固定 L>1 的(4.1)进一步给 $C_N(\sqrt N/L)=r(N)+O_L(\mathfrak S(N)N/\log^3N)$（小素数损失被吸收）。
经典维数2的 DHR 下筛使用的临界参数约4.2665（其方法的值，不断言这是所有可能筛法的严格下限）；在此问题的直接整数分布、水平 D≤N 的情况下，$s=\log D/\log z\le1/\alpha<3$，该经典下筛函数没有正主项。这是明确的 parity barrier 尺度：上筛可以给 B，却没有给所需 C 下界，即便改成加权几何也不能假定后者。这也解释为何上一轮 A 的全谱输入不能直接换成粗糙预测器：这里 L² 误差小只在**目标依赖掩码**中，不能代回全频统一大筛估计。

## 6. 验证与文献
* check.py 只用 Python 标准库，真实 SPF 筛独立验证 A,B,真实素数对和中央预留；构造全局粗糙预测器及校准/未校准扰动，直接对复合点 2n 作除数求和。检查(2.1)、无校准精确式、(2.2)、(5.1)前的有限计数恒等式与安全半径判据。checked.json 含 N=10^4,10^5,3·10^5 的27组。误差重构最大浮点差约 $5.33\cdot10^{-15}$，非区间认证。α=0.40 的普通掩码误差/距离平方三个样本为0.3476,0.3776,0.3971（均通过），上一轮同目标的全域最优标量预测器则失败。有限证书确实成立，不证明无穷情况。
* MaskedGeometry.lean 用官方 Lean4.19.0 核心库实际编译通过七条有限定理；含单轨道和中央的计数/有向恒等式、一般有限列表的几何判据、普通半素数与素数平方的锚点校准消元。见 lean-receipt.txt，退出码0，无 sorry。所验是抽象有限代数；真实筛、解析上界、渐近及 Goldbach 未经 Lean 形式化。
* Kevin Ford, [Sieve methods notes, Thm 3.6 and Table 1](https://ford126.web.illinois.edu/sieve2023.pdf#page=38)：上筛基本引理和已知二维 sifting limit 界；Craig Franze, [Sifting limits for the Λ²Λ⁻ sieve](https://arxiv.org/abs/1012.3809) 给标准二维筛参数背景。用到的上筛是标准理论，掩码是本项目具体的误差预算和复合证书设计。
* [T. Tao, A general parity problem obstruction](https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/) 解释含 Goldbach 线型的经典奇偶筛障碍。本稿不宣称提出新筛法、撼动该障碍或改进已发表 Goldbach 全局结果。未能找到候选下界的非循环证法；真正剩下的是第5节的逐目标下界，或一种可突破 parity 的额外算术输入。

