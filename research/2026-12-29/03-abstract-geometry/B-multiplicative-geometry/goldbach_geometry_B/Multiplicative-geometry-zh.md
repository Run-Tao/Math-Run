# 哥德巴赫的抽象几何路线：零配对锥、乘法图与稳定性尺度
2026-12-29 · 用户几何想法的独立 B 线。本稿有正面的、可检查的乘法一致性证书，也有证明其局限的尺度计算。它不证明强哥德巴赫，也不声称发明矩阵图谱方法。

## 1. 不是再写一次能量恒等式：离“所有配对为零”的距离
固定偶数 N，向量空间为 $\mathbb R^{N-1}$，反射 $R v(n)=v(N-n)$。证明素数和应取 $\theta(n)=\log p$ 当 $n=p$ 为**素数**、否则0；用 $\Lambda$ 时会把素数幂也算进去。非负向量的零配对集合
\[
\mathcal Z_N=\{x\ge0:\langle x,Rx\rangle=0\}
\]
不是凸锥，而是许多正交象限面组成的闭集合。每个无序反射二元轨道必须至少有一个坐标为0；中央坐标若存在必须为0。对任意非负预测器 $g$，精确欧氏距离
\[
d_N(g)^2:=\operatorname{dist}(g,\mathcal Z_N)^2
=\sum_{n<N/2}\min\{g(n)^2,g(N-n)^2\}+g(N/2)^2 .
\]
各轨道可独立最小化，故等号成立。最后一项仅在中央整数索引存在时计入。本判据不使用真 Goldbach 卷积：若能证明 $\|g-\theta\|_2<d_N(g)$，必有 $\langle\theta,R\theta\rangle>0$。这把问题转换为一个几何“安全半径”证书；仍需找到可在逐目标下证明距离足够大的 g 和足够小的误差，不能把 g=θ 当成完成。

## 2. 真乘法算术提供新的、与零点不同的观测
既有全平面极点一致反例的弱点在于它可改变一次素数权，绕过仅平滑/零点型观测；局部高次幂证书还可能昂贵。以下用混合半素数而非单素数的高次幂，尺度更低。
设 $f$ 是任意实值候选权，至少在 $1$ 和具有两个或以上不同素因子的整数上为0（即支撑在真素数幂）；不要求其高幂权何值。对**复合输入**定义
\[
D_f(n)=\sum_{d|n}f(d)-\log n,\qquad e_p=f(p)-\log p.
\]
真 Λ 对所有 n 有 $\sum_{d|n}\Lambda(d)=\log n$。对不同真素数 p,q，恰有 $D_f(pq)=e_p+e_q$，因为 $f(1)=f(pq)=0$。注意若允许 f 在 pq 自由取非零，则残差会多一项，下面定理不可照搬。
构造以素数为顶点、半素数积 pq 为边的无向图；观测矩阵 B 的每行在两个端点为1，其余0，$B^\top B$ 是图的无符号 Laplacian。此乘法二点测试不同于加法反射内积，且能直接证伪旧反例。它并非只知道 $\sum f$ 或一个零点列表，而要求真正的除数卷积一致性。也不要求任何原始 Euler 因子次数固定。

**(a) 已校准锚点，无需逐点真高次幂。** 若 $f(2)=\log2$，则对奇素数 p≤X 有 $D_f(2p)=e_p$。这使用的都是复合数，最大只到 2X，并在 $\ell^2$ 精确等距。若只允许在 $n\le L$ 的复合点作此种除数和测试，任何 $p>L/2$ 的素数权改变都完全不可见——任何非自身倍数至少2p。故在不读素数本身的通用恢复问题里，准确阈为 $2\max_{p\le X}p$（已知锚点2），由普通 PNT 得渐近必要尺度 $2X$，且可达到。此为针对该观测类别的尖锐尺度，并非一般证据的下界。

**(b) 锚点未知：投影或三角闭合。** 令 P 为一组非锚点素数（大小 m），A 为一组互不相交锚点（大小 k）。笛卡尔积的灵敏度可精确分解：
\[
\sum_{p\in P,q\in A}|D_f(pq)|^2
=k\sum_{P}|e_p-\bar e_P|^2+m\sum_A|e_q-\bar e_A|^2
+km|\bar e_P+\bar e_A|^2.
\]
故若普通总质量已校准，$|\sum_P e_p|\le M$，有
$\sum_P e_p^2\le k^{-1}\sum_{P,A}|D_f(pq)|^2+M^2/m$；这正是去掉二部图的一维未识别方向。

甚至无需质量校准：取锚点2,3和三角边6，逐 p 有
\[
e_p=\tfrac12\{D_f(2p)+D_f(3p)-D_f(6)\}.
\]
令 $P$ 为 p≤X 的余下素数，m≥1，则只读复合点≤3X。记 $a=e_2,b=e_3$，
\[
\begin{aligned}
\mathcal E
&=\sum_{p\in P}(D_f(2p)^2+D_f(3p)^2)+mD_f(6)^2,\\
\mathcal E-\Big(\sum_P e_p^2+a^2+b^2\Big)
&=\sum_P(e_p+a+b)^2+(m-1)(a^2+b^2)\ge0.
\end{aligned}
\]
精确平方和证书。必须高权校准边6；若只计一次，令 a=b=t、所有 e_p=−t，全部长边残差为0，仅短边残差 $2t$，能量与平方误差之比为 $4/(m+2)$，故不存在与规模无关的谱隙。若将边6权设为 w，锚点对称/叶子常量子空间上的无符号Laplacian是矩阵
$\left(\begin{smallmatrix}m+2w&\sqrt{2m}\\\sqrt{2m}&2\end{smallmatrix}\right)$；
行列式4w，故 w 为 m 级才给无规模依赖的稳定性。取 w=m 的上式给显式常数1。

## 3. 证书如何排除伪权重、以及正面迁移的尺度
取候选 f 非负，限制到**真素数**后的向量记 $f_P$。给定参考点 N，权误差 $E=\sum_{p<N} e_p^2$ 由第2节的复合测试控制。直接三角不等式和 Cauchy：
\[
|G_{f_P}(N)-G_\theta(N)|\le
2\sqrt{E\,\|\theta\|_2^2}+E
\ll\sqrt{EN\log N}+E.
\]
可以更精细地只限于真实可能配对的端点，标准二元上筛给它的数目 $O(\mathfrak S(N)N/\log^2 N)$（也可用下一节自证的弱版多 $(\log\log N)^2$），从而第一项可换成 $O(\sqrt{E\,\mathfrak S(N)N})$，弱版再乘 $\log\log N$。**这是误差迁移而不是已知存在性**；不能先虚构一个正的 $G_{f_P}$ 再称已证明真猜想。当 $f$ 可能有非素数支持并用其全卷积，需另控那部分误差，不能套此式。

针对先前全平面模型在一些真实丰富的目标 $G_\theta(N)\ge cN$ 删除全部表示的情况，有更强的必要条件。扔掉任何一个端点 $<N^\delta$ 的对只损失 $O(N^\delta\log^2N)=o(N)$。对其余每条无序真素数边，候选 f 要使配对为0，至少杀掉一端；被杀端误差平方至少两端原权乘积的 $\delta$ 倍（log p 与 log q 都在 $[\delta\log N,\log N]$）。于是 $E\ge(\delta/2)(G_\theta(N)-O(N^\delta\log^2N))\gg N$。所以第2节复合测试能量必须 $\gg N$（含校准权）。原稀疏删点模型虽可能保持任意平滑检测，却逃不过这种混合乘法一致性。注意 $o(N\log N)$ 的相对能量准确性仍可能太弱。

更精确地，在给定真素数支持而允许删点、不要求保留质量时，锚点2固定的零配对锥最小误差平方恰是 $d_N(\theta)^2$：每无序真素数对选杀较小权即可，中央独立。它也可做**平均**评估而不证明逐目标：PNT给
\[
\sum_{\substack{X<N\le2X\\N\ {\rm even}}}d_N(\theta)^2\sim\tfrac34 X^2 .
\]
证明：将和交换为无序奇素数对 p,q 满足 $X<p+q\le2X$。截断 p,q≥εX 后，两端对数同 $\log X$，按 PNT 与二维矩形逼近，计数主项为对应面积乘 $X^2/\log^2X$，权 $\min(\log^2p,\log^2q)\sim\log^2X$；对角 $O(X\log X)$ 可忽略，低端贡献 $O(\varepsilon X^2)$。完整有序区域 $1<u+v\le2,u,v>0$ 面积3/2，无序除2即3/4。这说明平均安全半径平方为 X 级，不意味着每个 N 已具正半径。

## 4. 粗糙数几何预测器为什么在严格尺度上失败
想绕开真素数，取 $\alpha\in(1/3,1/2)$ 固定，
$u(n)=1_{\{2\le n<N:\ n\text{ 无 }\le N^\alpha \text{ 的素因子}\}}$。粗糙数只能是素数或两个素因子的积（含平方）。令 $g=A u$，$A>0$ 可任意优化，甚至事后择优。
普通 PNT 可得粗糙集的额外半素数数
\[
S_\alpha(N)\sim\frac{N}{\log N}c_\alpha,\qquad c_\alpha=\log\frac{1-\alpha}{\alpha}>0.
\]
确式为 $\sum_{N^\alpha<p\le\sqrt N}(\pi((N-1)/p)-\pi(p^-))$。下限项总量 $O(N/\log^2 N)$；PNT和分部求和将上限项变为 $N\int_{N^\alpha}^{\sqrt N}dt/(t\log t\,\log(N/t))=(N/\log N)c_\alpha$。此外 $\|\theta\|^2\sim N\log N,\langle u,\theta\rangle\sim N,\|u\|^2\sim(1+c_\alpha)N/\log N$。优化的是**归一化误差**，因为 $d_N(Au)=Ad_N(u)$：
\[
\inf_{A>0}\frac{\|Au-\theta\|^2}{A^2}
=\|u\|^2-\frac{\langle u,\theta\rangle^2}{\|\theta\|^2}
\sim c_\alpha N/\log N.
\]
相反，$d_N(u)^2$ 不超过同时粗糙的反射配对数。标准二维 Selberg 上筛给 $\ll \mathfrak S(N)N/\log^2N$；为无须另用该定理，下面给足够的初等弱界 $\ll \mathfrak S(N)N(\log\log N)^2/\log^2N$。奇异级数 $\mathfrak S(N)\ll\log\log N$（Mertens并在 $\log N$ 处拆分素因子乘积）。结论是：对**所有足够大**的偶数 N，即使任意优化标量 A，归一化几何误差仍比可用距离平方至少大 $\log N/(\log\log N)^3$ 量级。故这一整个常幅粗糙预测器族无法通过第1节证书；不是对某个 A 调参未找到。近邻文献中 parity problem 正是筛几何的经典障碍，本稿不称以上为一般筛法不可能定理。

初等上界细节：取偶整数 $k\asymp100\log\log N$，$w=N^{1/(4k)}<N^\alpha$。筛每个 p≤w 的坏余类 $n\equiv0,N\pmod p$，个数 $\nu(p)=1$ 若 p|N，否则2（p=2且N偶，个数1）。平方自由乘积 d 的交集大小 $N\nu(d)/d+O(\nu(d))$。用至偶数 k 的 Bonferroni 上界；取独立 Bernoulli 主密度场，截断与乘积的差不超过 $(\sum_{p≤w}\nu(p)/p)^{k+1}/(k+1)!$（下一交项），由 Mertens 与 Stirling 是 $O(\log^{-10}N)$。误差项绝对总和 $\ll\sum_{d≤w^k}\nu(d)\ll w^k\log^C N$；也可粗估 $(k+1)2^k w^k$，皆为 $N^{1/4+o(1)}$。主密度乘积 $\prod_{p≤w}(1-\nu(p)/p)\ll\mathfrak S(N)/(\log w)^2$。故得上面的弱界。无需假设真 Goldbach。

**临界尺度细化。** 取 $z=\sqrt N/L$，L>1固定，预测器 $g(n)=\log n$ 若 n≥2 且最小素因子>z，其余0。小素数缺失只贡献 $O(\sqrt N\log N)=o(N)$。额外半素数以 $p/\sqrt N\in[1/L,1]$、$q/\sqrt N\in[p/\sqrt N,\sqrt N/p]$ 刻画；PNT给这区域内半素数按 $\frac{4N}{\log^2 N}$ 乘面积
$\int_{1/L}^{1}(1/u-u)\,du=\log L-(1-L^{-2})/2$。其每个 $\log^2(pq)\sim\log^2 N$，故
\[
\|g-\theta\|^2\sim4N\Big(\log L-\frac{1-L^{-2}}2\Big).
\]
这是**原始误差 N 级**的明确临界窗：L→1 时常数趋0；但逐点证明此时粗糙配对距离大于误差，已经逼近真正的 Goldbach 下界，特别 L<√2 则额外半素数都>N/2，中央窄区的粗糙点就是素数。不能把这一步假定为已完成。

## 5. 复现、阅读线索和边界
- geometry_check.py 为真实筛表、小目标锥距离、真复合除数和、最优标量几何误差、近平方根面积常数的独立双精度交叉检查。checked.json 给 N=10^4,10^5,3·10^5；有些接近1/2的固定 $\alpha$ 在这些有限 N 上仍能通过判据，**不矛盾**：上面的反证是每个固定 α 的渐近结论，而有限规模的安全半径可以是真的正数。脚本用实际素数数据而非随机代理；有限样本的对数权不是区间认证。α=0.40 的归一化误差/距离平方三个样本约1.46,1.92,1.08；N=3·10^5 时实际最小删点能量462625.35。
- MultiplicativeGeometry.lean 为本轮代数四小引理的 Mathlib 草案（本轮云端工具链重置，未编译，不声称Lean已核验）。主证明用上面的直接平方和。
- [Iwaniec, ICM 2006 论筛与 parity phenomenon](https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM2006.1/ICM2006.1.ocr.pdf)，[Tao: A general parity problem obstruction](https://terrytao.wordpress.com/2014/11/21/a-general-parity-problem-obstruction/)，以及 [Tao, Notes 4: Some sieve theory](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/) 是相关文献。无符号 Laplacian、正交投影及筛障碍均是既有理论；本稿只是为该 Goldbach 项目构造具体的复合除数证书、其最优2X尺度、与粗糙预测器的对照，未做首创性/投稿判断。
- 真正下一关是构造能以可证小 $\ell^2$ 误差穿越零锥距离的非循环预测器，或者直接建立真几何局部配对正的下界。乘法图证书回答了什么样的额外数据足以排除旧模型；它不单独给加法正性。

