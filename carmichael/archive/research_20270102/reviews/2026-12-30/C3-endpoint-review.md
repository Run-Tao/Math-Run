# 从 58/169 到 1/3，判别式在哪一步失去控制

2026-12-30 · [Math-Run 快照](https://github.com/Run-Tao/Math-Run/tree/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/) · [V2.1 论文](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/paper/C3-Manuscript-v2.1-58-over-169.tex) · [验证脚本](check_transfer.py)

**结论。** 论文用同余条件筛出候选，再利用判别式必须是一个正整数平方。现有界在一些尺度只能控制同余候选的总量，分辨真平方的能力不足。要改进全局上界，必须利用比逐个模数取绝对值更多的信息，或建立独立的计数界。下面的改进门槛与 [C3-25](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-25-combined-transfer-threshold.md) 一致，属于条件结论，未证明新的无条件指数。

## 1. 平方条件提供了什么信息

写三个素数为 $am+1,bm+1,cm+1$，取 $a<b<c$ 两两互素。记 $a,b,c,m$ 分别在 $A,B,C,M$ 的二进区间，$ABCM^3\le X$。放宽素性后，仍要求

$$m(ab+bc+ca)+a+b+c=kabc.$$

设 $s=b+c,\ h=ak-m,\ t=1+ka^2,\ H=AM/B,\ K=M/A$。由 $h(bc+as)=ts+a$，先只要求 $h\mid ts+a$，令

$$q=(ts+a)/h-as,\qquad \Delta=s^2-4q,\qquad G=h^2\Delta.$$

真解必有 $\Delta=(c-b)^2>0$。反过来还需检查大小、正性、互素及素性。给定 $a,k,s$ 后，$h$ 是正整数 $ts+a$ 的因子，故按元组计的候选数 $W\lesssim AKC=MC$。下文 $\lesssim$ 省略 $X^\varepsilon$。

## 2. 三个尺度回答三个问题

论文 §§8–9、[C3-14](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-14-uniform-square-sieve-58-over-169.md) 的平方筛给出

$$N\lesssim MC/P+KH^{3/2}P^2.$$

$P$ 为辅助素数大小。第一项随 $P$ 增大而减少。第二项来自固定 $h,k$ 后对两素数乘积模长约 $P^2$ 的相关和逐项取绝对值，再求和。坏素幂的代价已在平均中吸收。

| 设 $X=T^d$，表中四元组为 $A,B,C,M$ 的 $T$ 指数 | 算术量级 | 含义 |
|---|---|---|
| $d=169$，$(18,25,27,33)$ | $W\lesssim T^{60}$，筛误差 $T^{54}P^2$ | 取 $P=T^2$ 得 $T^{58}$。$BM,A^2M^{2/3}, A(CM)^{2/3}$ 同为 $T^{58}$。旧界的唯一取等点。|
| $d=35$，$(4,5,5,7)$ | $AC/H=\sqrt H=T^3$，$KH^{3/2}=T^{12}$ | 即便免费去掉 $P^2$，旧误差仍比 $T^{35/3}$ 大 $T^{1/3}$。这是逐模数估计的局限。|
| $d=21$，$(2,3,4,4)$ | $MC=T^8,\ A=T^2$，目标 $T^7$ | 在 C3-18 的第二分支，$F-\eta\alpha$ 要降到 $1/3$，临界值为 $\eta=1/2$。边界本身已有旧界取等，必须考虑从内部逼近的盒子。|

最后一点可从 $(2,3,4,4)/21$ 向 $(3,4,4,5)/26$ 作任意小的凸组合。后一点的 $B_1,B_2,V$ 均为 $9/26>1/3$，故组合后这三项均严格超出目标。若 $\eta<1/2$ 固定，邻近仍有 $F-\eta\alpha>1/3$。这只说明特定估计组合的限制，三个尺度均不提供实际解数下界。

## 3. 哪些路线已经受限

- [C3-15](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-15-swarm-unified-target-and-obstructions.md)、[C3-16](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-16-field-tail-and-joint-root-chart.md) 消去一些大公因子、大平方因子与窄条带。对同一对根作有理变换，所得判别式只差平方因子，不能当作两个独立的平方条件。
- [C3-19](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-19-square-modulus-hyperbola.md)、[C3-20](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-20-squarepart-tail-and-stationary-phase.md) 改写成模 $(ab)^2$ 的双曲线。按 [Pascadi 引理 4.4](https://doi.org/10.1017/fmp.2026.10025) 的一般估计，第二个尺度仍给 $T^{12}$。傅里叶展开的坐标轴总贡献为 $O(T^7)$，需要控制两个频率都非零的部分。
- [C3-21](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-21-factorable-modulus-joint-shifts.md) 的联合平移仅对 $h=qr$、$r$ 素且 $r\asymp A,\ (q,r)=1,\ q\le K\le r$ 等条件成立。第一尺度这部分能降到 $T^{463/8}$，但素数 $h$ 未覆盖。第二尺度同一路线仍给 $T^{95/8}>T^{35/3}$。
- [C3-22](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-22-universal-positive-amplifier-barrier.md) 给出非负放大器的限制。在其正性与支撑条件下，对每个模数单独计费再相加，优化后的表达式在第一尺度至少为 $T^{58-o(1)}$。这约束的是证明中使用的上界表达式。
- [C3-23](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-23-prime-modulus-relaxation-density.md) 在带轻微伸缩的第二尺度构造互素、判别式为正、通过指定局部检验却确定为非平方的大量候选。指定检验素数乘积须满足文中的限制。不能从这里推出整池多项式规模素数的有号平均失败。

## 4. 两个足够条件，任取其一

**保留正负号。** 按 [C3-17](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-17-uniform-signed-mean-reduction.md)、[C3-18](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-18-parametric-signed-mean-exponent.md)，取共同的素数池 $\mathcal P$，大小 $R$，素数尺度为 $P$。对每对不同素数先累计所有候选的符号，再取绝对值。

$$
S(P)=R^{-2}\sum_{\ell\ne r\in\mathcal P}
\left|\sum_{(a,k,h,s)\ {\rm candidates},\,(\ell r,2h)=1}
\chi_{\ell r}(G)\right|,\qquad N\lesssim MC/P+S(P).
$$

若在剩余各盒以 $P\asymp A$ 一致证明 $S(P)\lesssim MC/P^\eta$，就获得指数 $J_\eta=F-\eta\alpha$。端点 $\eta=1/2$ 时也可只在 $P\asymp\max\{(\log X)^3,(MC/X^{1/3})^2\}$ 证明所需估计。不能用任意不指明大小的 $P\le A$ 替换。

**统计相同判别式。** 按 [C3-24](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-24-discriminant-collision-transfer.md)，令 $w(D)$ 为正判别式 $\Delta=D$ 的全部候选重数。正平方只有 $O(C)$ 种，故

$$N^2\lesssim C\mathcal E,\qquad\mathcal E=\sum_{D>0}w(D)^2.$$

把 $\mathcal E$ 中四个坐标均对应不同的有序对计数记作 $\mathcal E_\times$。只需证明 $\mathcal E_\times\lesssim M^2C/A^\nu$，对应 $\eta=\nu/2$。理由如下。

- 相同 $a$ 或相同 $s$ 的贡献各 $\lesssim M^2C/A$。例如固定 $s,D,k$ 后，$q=(s^2-D)/4$ 固定，$q+as$ 是正整数 $kq^2+s^2-q$ 的因子。
- 相同 $h$ 或相同 $k$ 的贡献各 $\lesssim AMC$。固定 $a,h,D$ 后有 $s\mid hD+4a$。在下面的剩余区域，$\mu-\gamma=2B_1+B_2-Y\ge0$，故 $\alpha+\mu+2\gamma=Y-B_1-(\mu-\gamma)\le 1-z\le 2/3$。这两类对计数的贡献也已达标，无需声称其能量都满足更强的 $M^2C/A$。
- 第二尺度的平凡能量上界为 $T^{19+o(1)}$，达到端点只需要 $T^{55/3+o(1)}$。相同 $a$ 或相同 $s$ 两类各至多 $T^{15+o(1)}$，相同 $h$ 或相同 $k$ 两类各至多 $T^{16+o(1)}$。按同样的纤维计数，还可去掉 $|a-a'|$ 或 $|s-s'|$ 至多 $T^{10/3}$，以及 $|h-h'|$ 或 $|k-k'|$ 至多 $T^{7/3}$ 的对。不同箱需另算阈值。

## 5. 补充推导。把原平方筛界保留在条件推论里

下面用一个新权重恒等式和 C3-18 的旧界复核 [C3-25](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/research/2026-12-30/Dot-C3-25-combined-transfer-threshold.md) 的门槛。推导依赖论文局部不等式及上述两个未证条件之一，未经过外部同行审查。本文的 $E_0,E$ 分别对应 C3-25 的 $E,R$。变量用以 $X$ 为底的对数 $\alpha,\beta,\gamma,\mu$。记

$$
\begin{aligned}
Y&=\alpha+\beta+\gamma+3\mu\le1,\quad B_1=\beta+\mu,\quad B_2=\alpha-\beta+2\mu,\\
U&=2\alpha+2\mu/3,\quad V=\alpha+(\beta+\gamma)/3+2\mu/3,\\
F&=\gamma+\mu,\quad E_0=\alpha/2-3\beta/2+5\mu/2,\quad E=(2F+E_0)/3.
\end{aligned}
$$

对目标 $z\ge1/3$，由 V2.1 §§2–3，$M\ge BC$ 和 $BC$ 分支已解决。只须考虑 $B_1,B_2\ge z$ 且 $U\ge z$ 或 $V\ge z$。这里 $U,V$ 是和式的两个分支，不能把两者单独都当作对 $N$ 的界。

**先核对 $E$ 可用。** 此时 $\mu\ge\gamma\ge\beta$，故 $H\ge A,\ \mu\ge1/6$。由 C3-17 的恒等式，$F\le1/3+\alpha/2$，且 $\alpha\ge1/12$。因此

$$F-E_0\le 1/3-\mu\le1/6<3\alpha.$$

若 $F\le E_0$，原始因子计数 $N\lesssim X^F\le X^E$ 已够。否则取 $P_0=\max\{(\log X)^3,X^{(F-E_0)/3}\}\le A$，由论文 §8 得 $N\lesssim X^E$。这里的 $P_0$ 与条件估计的 $P$ 可以不同。

**再合并界。** 在 $U$ 分支直接展开可得

$$
(58-14\eta)B_1+(21+12\eta)U+(24-12\eta)E+30J_\eta=(46-8\eta)Y.
$$

对 $0\le\eta\le1/2$ 权重为正，总和 $133-14\eta$。因此若 $B_1,U,E$ 均不小于目标 $(46-8\eta)/(133-14\eta)$，则 $J_\eta$ 不超过该目标。在 $V$ 分支保留 C3-18 的恒等式

$$
(10+\eta)B_1+(3+\eta)B_2+(6+9\eta)V+7J_\eta=(9+3\eta)Y.
$$

结合 C3-18 原有的 $U$ 分支，得到条件上界 $C_3(X)\lesssim X^{z(\eta)}$，其中

$$
z(\eta)=\max\left\{\min\left(\frac{16}{46+5\eta},\frac{46-8\eta}{133-14\eta}\right),\frac{9+3\eta}{26+11\eta}\right\}.
$$

因为 $58(133-14\eta)-169(46-8\eta)=60(9\eta-1)$，且 $V$ 分支只需 $\eta>13/131$，故 **$\eta>1/9$ 或 $\nu>2/9$ 就足够严格改进 $58/169$**。在第一尺度 $\eta=1/9$ 恰好给 $J_\eta=58/169$，不能从等号推出严格改进。取 $\eta=3/25$ 可得条件指数 $1126/3283$。到达 $1/3$ 的充分条件仍为 $\eta=1/2$ 或 $\nu=1$。

对有号平均路线，如果只在未被原有界处理的盒子上使用新估计，上述权重也给出 $F-\eta\alpha\le z(\eta)$。当 $\eta>0$ 且 $F>z(\eta)$ 时，指定 $P\asymp\max\{(\log X)^3,(MC/X^{z(\eta)})^{1/\eta}\}$ 即可。尺度必须按新的目标重算。

**验证范围。** 本地复跑了[论文有理数证书](https://github.com/Run-Tao/Math-Run/blob/1e227fd1f1b674fd7542c351f743fe870998acb4/carmichael/paper/C3-Square-Sieve-Certificate.py)及本目录的分数脚本。后者用四个基向量和参数两端比较仿射恒等式的系数，同时检查临界尺度。这些检查不验证渐近抵消、碰撞假设或整篇分析证明。仓库中的 Lean 构建日志仅查阅，未在本机重编。

**文献背景。** [Heath-Brown 2007](https://hrj.episciences.org/156) 证明上界指数 $7/20$。[Granville 与 Pomerance 猜想 1](https://www.math.dartmouth.edu/~carlp/PDF/paper125.pdf) 对固定素因子个数给出预测。这里只考虑三素因子情形的上界，不推断下界或无穷性。

## 6. 怎样选择下一步要证的估计

对于给定目标 $z$，可以直接盯住 $\mathcal E_\times\lesssim X^{2z}/C$。若写成 $M^2C/A^\nu$，单盒只需 $\nu\ge 2(F-z)/\alpha$（当 $F>z$）。同理，在 $P\asymp A$ 时有号路线只需 $\eta\ge(F-z)/\alpha$。只在一个点成立，不能推出全局改进。

| 区域 | 目标 | $\mathcal E_\times$ 的充分上限，省略 $X^\varepsilon$ | 局部 $\nu$ |
|---|---|---|---|
| $X=T^{169}$ 的取等点 | $58/169$ | $T^{89}$，严格改进要再省一个正幂 | $2/9$ |
| 同一取等点 | $1/3$ | $T^{257/3}$ | $11/27$ |
| $X=T^{35}$ 的困难区 | $1/3$ | $T^{55/3}$ | $1/6$ |
| $X=T^{21}$ 的边界，按内部极限理解 | $1/3$ | $T^{10}$ | $1$ |

因此，以首次改进为目标时，可优先处理第一行邻域，尤其是 C3-21 未覆盖的模数。以端点为目标时，分区使用不同强度的估计可能更经济。上表只量化一组充分条件。
