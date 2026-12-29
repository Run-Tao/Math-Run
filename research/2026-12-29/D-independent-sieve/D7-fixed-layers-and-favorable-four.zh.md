# D7：中心 ramp 每个固定真因子层的正负预算与四因子补偿

2026-12-29。用 [D6](D6-semiprime-budget-almost-all.zh.md) 的核延伸至固定 $k$；目标是 [B29](../29-exact-center-ramp/B29/B29-exact-center-weighted-ramp-GRH-zh.md) 原始有号式中之前扔掉的有利项和仍未知的正部。**不是逐点定理，固定层结果不能对 $k\to\infty$ 交换，无条件解析结论不解除 B29 已注明的 GRH 条件。**

## 1. 固定层的真实几乎处处主常数

令 $k\ge2$ 固定，$a_i>0$，$R_k(\mathbf a)=\sum_{J\subseteq[k]}(-1)^{|J|}(\frac12\sum_i a_i-\sum_{i\in J}a_i)_+$，$w^\pm=(\pm R_k)_+$。对偶数 $N$ 记
$$T_k^\pm(N)=\sum_{\substack{P=p_1\cdots p_k<N,\ (P,N)=1\\p_1<\dots<p_k\ {\rm primes}}}\Lambda(N-P) w^\pm(\log p_1,\ldots,\log p_k).$$
设 $\Delta_k=\{0<t_1<\cdots<t_k,\ \sum_i t_i=1\}$，$dt=dt_1\cdots dt_{k-1}$，$t_k=1-\sum_{i<k}t_i$（不是 Euclidean surface measure）。则
$$c_k^\pm=\int_{\Delta_k}\frac{w^\pm(\mathbf t)}{\prod_{i=1}^k t_i}\,dt,\qquad
\left|T_k^\pm(N)/(NS(N))-c_k^\pm\right|\le\epsilon \tag{1}$$
对每个固定 $k,\epsilon,A>0$，在 $[X,2X]$ 的偶数中除 $O_{k,\epsilon,A}(X/\log^A X)$ 个外成立。若假设 Dirichlet GRH，例外可换 $O_{k,\epsilon}(X^{1-\delta_{k,\epsilon}})$，某 $\delta_{k,\epsilon}>0$。在每个固定层，仅留 B29 的 unmarked 数据亦得同一常数：凡所有因子 $\ge X^\alpha$（$\alpha$ 固定）均在其全部次幂级以下的标记带之外，而删去小因子的绝对代价下面逐点控制。若只保留首端真素数，而不是含所有素数幂，也不改 (1)。

### 逐 $N$ 删去小因子的绝对代价，不假设先得到奇偶相消

令 $M=\lfloor2X\rfloor$、$L=\log M$，固定 $0<\alpha<1/(2k)$。将子集项按是否含最小因子两两配对，利用 $u_+$ 是 1-Lipschitz，有 $w^\pm\le |R_k|\le2^{k-1}\log p_1$。对 $p_1\le Y=M^\alpha$ 的全部项都有上界
$$\ll_k NS(N)\alpha(1+\log(1/\alpha))^{k-2}+o_k(NS(N)). \tag{2}$$
固定前 $k-1$ 个真因子，$u=\prod_{i<k}p_i$，由排序 $u\le M^{1-1/k}$。删 $n=N-P<M^{1/(4k)}$ 或 $p_k<M^{1/(4k)}$，前者按 $n$ 唯一 $P$，后者迫 $P\le M^{1/4}$；权 $O_k(L^2)$，故代价幂小。高次幂 $n$ 的总数 $O(\sqrt M L)$；非单位真素首端必有 $n\mid N$。对保留项用 D1 §3 的两线性上筛 $p_k,N-up_k$ 于长 $K=M/u\ge M^{1/k}$ 区间，截 $w=M^{1/(1000k)}$；每个 $\ell\mid u$ 至多一个额外 $(\ell-1)/(\ell-2)$ 因子，合计 $\le2^{k-1}$（$N$ 偶、$u$ 与 $N$ 互素）。计数 $\ll_k S(N)M/(uL^2)$。乘 $L\log p_1$，再对排序的其它 $k-2$ 个素因子之倒数求和，至多 $O_k((1+\log(L/\log p_1))^{k-2})$。最后把 $\log p_1\le\alpha L$ 按倍减区间分块，$\sum_{\log p_1\le U}\log p_1/p_1\ll U$（$U\ge\log2$），几何收敛给 (2)。固定 $k$ 后 $\alpha\downarrow0$ 可把绝对代价做任意小；常数并不随 $k$ 一致。

连续积分也有限：$t_k\ge1/k$，$w^\pm\le2^{k-1}t_1$，先粗略在 $[t_1,1]$ 对 $t_2,\ldots,t_{k-1}$ 的倒数积分，再取 $0<t_1\le\alpha$，得 $O_k(\alpha(1+\log(1/\alpha))^{k-2})$。

### 大素因子区的真实 Fourier 系数

$t_i=\log p_i/L\in[\alpha,1]$。齐次性给原权 $Lw^\pm(\mathbf t)$。把紧盒分成有限个对数坐标矩形，用 $w^\pm$ 在各盒的上下确界两套非负步函数夹住它。积分误差随网格加密趋零（连续、分母离零），所以证明固定矩形、固定权 $cL$ 即可。始终只计 $p_1<\cdots<p_k$。

固定排序前 $k-1$ 个素数及其乘积 $u$，末素数 $s$ 的区间 $J_u$ 为自身对数盒与 $(p_{k-1},\infty)$ 的交；前缀 $v$ 再截 $s\le v/u$。对每个 $\chi\bmod q$、$q<Y$，非主角色在该 $s$ 区间求和，SW 给任意对数节约（$q\le L^B$）；GRH 给 $O(\sqrt{v/u}L^{O(1)})$。主角色均以 $\int_{J_u,\ s\le v/u}ds/\log s$ 替换。因为 $u$ 唯一决定已排序的素数元组，且 $u\le M^{1-1/k}$，
$$\sum_u \sqrt{M/u}\ll M^{1-1/(2k)},\qquad
\sum_{u}\frac1u\ll_{\alpha,k}1.$$
第二式由全体因子 $>Y$ 的素数倒数和 $O_\alpha(1)$ 给出。乘上固定权 $cL$ 后，前缀的 GRH 误差 $\ll M^{1-1/(2k)+o(1)}$；无条件版仍任意对数节约。单位类无缺漏。主角色的弧信号来自密度
$$f(v)=cL\sum_u\frac{1_{v/u\in J_u}}{u\log(v/u)}.$$
在 $[0,M]$ 上 sup 与总变差均 $O_{\alpha,k,c}(1)$：每个 $u$ 只有一个区间，区间内单调，幅度至多 $|c|/(\alpha u)$。如 D6 可将 Fourier 主项延至全实线并反演；由于标量权依固定盒，下面所有误差常数可依盒。$b(m)\ll_k L$，故小弧 Bessel 原样适用。取 $R=M^\rho$ 时，GRH 总主弧误差 $\ll M^{1-1/(2k)+(9/2)\rho+o(1)}=o(M)$，只需 $\rho<\min(\alpha,1/(9k))$。小弧例外数 $\ll_\eta M^{1-\rho+o(1)}$；无条件 $R=L^B$ 的 $O(S(N)/B)$ 级数尾按误差选 $B$。全部引用的是 D6 已写明的 $\Lambda$ 小弧/Vaughan、Ramanujan 尾和两种素数定理；此处没有假设 k 个素数在反射下相互独立。

主积分 $F(N)=\int_0^N f$ 还需算常数。把前 $k-1$ 个质数也逐个换成 $dx_i/\log x_i$：用 Fubini 固定其余实数或素数坐标，每个待替换变量只有一个区间（次序、固定盒、乘积 $\le N$），两端若可行皆 $\ge M^\alpha$；普通 PNT 的任意对数误差 $\ll_{D,\alpha}(N/\prod_{j\ne i}x_j)L^{-D}$。其余坐标的倒数积分/和是 $O_{\alpha,k}(1)$，故 $F(N)$ 误差 $o(M)$。换变量后对 $v=\sum t_i$，剩余积分密度
$$J(v)=\int_{\substack{\sum t_i=v,\ t_1<\cdots<t_k\\\mathbf t\ {\rm in~box}}}\frac{c}{\prod_i t_i}\,dt_1\cdots dt_{k-1}$$
在 $v=1$ 连续，有界收敛即可（盒和排序边界在投影中零测）。整个积分是 $L\int^{\log N/L}M^vJ(v)dv=N(J(1)+o(1))$，一致于 $N\in[X,2X]$；可令 $s=\log N-Lv$ 后对 $e^{-s}$ 积分。合计有限盒，上下夹逼再加 (2)，证明 (1)。不可将这里的极限偷换为 $k$ 无界的整层正部或总变差。

## 2. 真实四因子：闭式、独立有理下界与预算

令有序坐标 $a\le b\le c\le d$，和为 $1$。实际
$$-R_4=2\min(a,(1/2-d)_+)\ge0.$$
若 $d\ge1/2$，不含 $d$ 的子集都在中心线性段，含 $d$ 的都在零段，有限差分为零；否则四个单因子项均在线性段，四个三因子项均为零，两因子正部由 $a+b,a+c$ 及 $a+d,b+c$ 中较小者决定，直接展开即得。整数缩放版本的全部16个子集到此简式由 [Lean 4.19 实编译](FourFactor.lean) 核验，无占位公理，未宣称形式化解析层。

与 F 线闭式交叉核验：对任一固定偶 $k\ge2$，对同一有号核，
$$s_k:=c_k^+-c_k^-=
\frac{(-1)^{k/2+1}2^{k-1}}{\pi k!}\int_0^\infty\frac{\arctan^k t}{t^2}\,dt.$$
证明：对全正坐标作径向 Laplace 提升，$\int e^{-\sum a_i}R_k(a)\prod da_i/a_i=k! s_k$，因齐次一次，径向因子只留 $\int_0^\infty e^{-v}dv=1$。用 $x_+=(|x|+x)/2$ 和 $|x|=2\pi^{-1}\int_0^\infty(1-\cos(tx))/t^2 dt$，单项常数/线性部分消去，剩下 $(-1)^{k/2+1}2^k\pi^{-1}\int\prod\sin(ta_i/2)\,dt/t^2$。交换积分合法：每个因子绝对积分 $\int e^{-a}|\sin(ta/2)|\,da/a\ll\min(t,1+\log(1+t))$，故在零和无穷均可积。带号内积分恰 $\arctan(t/2)$，伸缩得式。此为有号值，不能把 $\max$ 移入乘积傅里叶积分求更高层的正部。

$k=4$ 时，$J=\int \arctan^4t\,dt/t^2=\int_0^{\pi/2}u^4\csc^2u\,du=-12\int_0^{\pi/2}u^2\log\sin u\,du$。代 $\log\sin u=-\log2-\sum_{n\ge1}\cos(2nu)/n$（可先 Abel 正则化；$u^2$ 权在0可积），及 $\int u^2\cos(2nu)\,du$ 在上述两端的定积分 $=\pi(-1)^n/(4n^2)$。于是
$$c_4^-= -s_4= \pi^2\log2/6-3\zeta(3)/4=0.238638733\ldots,\qquad c_4^+=0.$$

**独立全有理证书。** $h=1/600$，取前三坐标的格子索引 $a,b,c$，末坐标上端索引 $d_+=600-a-b-c$，下端 $d_-=d_+-3$。只留 $1\le a,\ a+1\le b,\ b+1\le c,\ c+1\le d_-,\,d_+<300$。每格给积分下界 $2\min(a,300-d_+)/[(a+1)(b+1)(c+1)d_+]$。各格单独向下舍至 $10^{-14}$，709373 格总和 **21016930041166/10¹⁴ > 0.21016**。[Python 整数复验](verify_d7.py)、[实际回执](d7-check.json)。此下界不使用解析闭式，也不依赖浮点数值积分。

**对 B29 实际单侧式的作用。** 记 $W_4=T_{4,\rm unmarked}^-$。保留四因子而不是丢掉它，给
$$\tfrac12 G_\Lambda(N)\ \ge\ NS(N)-Q(N)-V(N)+W_4(N)-o(NS(N))$$
（依 B29 外部条件）。D6 与 (1) 同时用于除稀少例外外的 $N$，给已知预算 $1-\log2+c_4^-=0.545491552\ldots$。若在**同一**良好 $N$ 再证 $V/(NS)$ 小于此数一个固定余量（误差再比余量小），才能据此得正。它不是把所有 $N$ 的可用预算提升至该值。进一步核对：若还用经典几乎所有 $N$ 的 $G_\Lambda/(NS)\sim1$（GRH 條件版本可用 D6 对两端均取 $\Lambda$ 的同一圆法），在 B29 **有号等式**中写 $W^-_{\ge6}$ 为其余偶 $\ge6$ 的负-ramp 有利质量，则
$$\frac{V-W^-_{\ge6}}{NS}=c_4^-+\tfrac12-\log2+O(\epsilon)
=0.045491552\ldots+O(\epsilon)$$
在同一稀薄例外外成立。不要误把这说成 $V$ 的上界。若 $k\ge6$ 的正负两部都大，此式容许其相消。