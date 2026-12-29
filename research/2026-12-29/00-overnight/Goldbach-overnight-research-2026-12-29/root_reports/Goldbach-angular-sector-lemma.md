# 双零点相位的角向微局部化：一个 RH 下的消去引理

2026-12-29 · 独立推导稿，未同行评审，未作全球新颖性查重。这里的目标是先取得一个实际可用的严格局部估计，而不是假定整个小弧负尾可控。

## 0. 与原归约的关系

现已检查正确的 Goldbach-zero-phase-kit.zip，正文 Goldbach-zero-phase-cn.tex 中 (3) 用平滑窗截断同号零点，并通过 (4)-(5) 的对数变换避免直接进行发散的裸双和；(15)-(16) 明确以 Dirichlet GRH 为条件。前一轮审稿的裸核发散在原稿 p.2 已被指出，不能把它当作对该正则化的反例。以下引理使用原稿的实际有限双和，与其符号约定一致，仅假设 RH。

设非平凡零点为 $1/2+i\gamma$，按重数计，$N\to\infty$。记

$$
B(\gamma_1,\gamma_2)=\frac{\Gamma(1/2+i\gamma_1)\Gamma(1/2+i\gamma_2)}{\Gamma(1+i(\gamma_1+\gamma_2))}.
$$

固定 $\epsilon_0>0$、$a,b$ 满足 $0<a<b<\infty$。选 $C^\infty$ 紧支撑 $f,h$，$\operatorname{supp} f\subset[a,b]$，$h$ 支于固定有界区间。令 $\epsilon_0\le r_0\le1-\epsilon_0$。定义一个正频率角向条带

$$
Z_{r_0}(N;W)=\sum_{\gamma_1,\gamma_2>0}
B(\gamma_1,\gamma_2)e^{iS\log N}\,
f(S/N)h\left(\frac{\gamma_1-r_0 S}{\sqrt N}\right) W(S/N),
\quad S=\gamma_1+\gamma_2.
$$

原稿全窗的 $W_0$ 为固定光滑函数；小窗余项 $W_{\mathfrak m}=W_0(1-P_N)$，其中
$Q=\lfloor N^{1/6}\rfloor$、$\eta=N^{-1/2+\sigma}$、$0<\sigma<1/12$，

$$
P_N(s)=\sum_{q\le Q}\sum_{(a',q)=1}
b_0((s-2\pi a'/q)/\eta)
$$

取原稿内的固定光滑紧支撑 bump $b_0$；在固定 $s$ 区间中仅有 $O(Q^2)$ 个窗，支集不重叠。角向符号 $r_0$ 与有理角 $\theta$ 不同：前者是 $\gamma_1/S$。

**定理（条件式）。** 在 RH 下，常数对上述紧集内 $r_0$ 一致，

$$
|Z_{r_0}(N;W_0)|\ll \sqrt N\log^2 N,
\qquad
|Z_{r_0}(N;W_{\mathfrak m})|\ll Q\sqrt N\log^2 N
\ll N^{2/3}\log^2 N.
$$

若对负同号项使用对称共轭窗，两倍实部满足相同阶的估计。取 $r_0=1/2$ 时，该定理涵盖 $|\gamma_1-\gamma_2|=O(\sqrt N)$ 的光滑近对角带。

### 1. 单变量高斯零点和

令

$$
A_N(\ell)=\sum_\gamma e^{-(\gamma/N)^2} e^{i\ell\gamma},
$$

包括正负全部纵坐标。在 RH 下，对于任意两固定正数 $c,C$，在 $cN\le e^\ell\le CN$ 上一致有

$$
|A_N(\ell)|\ll_{c,C}\sqrt N\log(2N). \tag{A}
$$

另有全局粗界 $|A_N(\ell)|\ll N\log(2N)$，直接来自零点计数。

**证明。** 对称性将指数改为余弦。用 Guinand–Weil 显式公式作用于整函数 $g(t)=e^{-(t/N)^2}\cos(\ell t)$。它在任意固定水平条带内快速衰减，故符合公式要求。采用 $\widehat{g}(v)=\int_{\mathbb R}g(t)e^{-ivt}\,dt$，则

$$
\widehat g(v)=\frac{N\sqrt\pi}{2}
\left(e^{-N^2(v-\ell)^2/4}+e^{-N^2(v+\ell)^2/4}\right).
$$

零点和等于极点项 $g(i/2)+g(-i/2)$、Gamma 因子的积分项及由 $\Lambda(n)n^{-1/2}\widehat g(\pm\log n)$ 构成的素数幂和（常数按上述 Fourier 约定）。极点项是 $O(\sqrt N)$。Gamma 积分中把实部 digamma 因子减去 $\log\pi$ 记作 $D(t)$，有 $D(t)=O(\log(2+|t|))$、$D'(t)=O((1+|t|)^{-1})$；乘高斯后的总变差为 $O(\log N)$，在 $\ell\asymp\log N$ 处一次分部积分即足够。

设 $x=e^\ell\asymp N$。当 $n\in[x/2,2x]$ 时，

$$
|\log(n/x)|\ge |n-x|/(2x),
$$

故由 $N\asymp x$，$\sum_n e^{-N^2\log^2(n/x)/4}=O(1)$ 在该区间内一致。这段素数幂贡献 $\ll N(\log N)/\sqrt N$。区间之外按 $\log(n/x)$ 的长度 1 划片；高斯因子的 $e^{-cN^2 j^2}$ 衰减压倒 $\sum_{n\le x e^{j+1}} n^{-1/2}\log n$ 的指数增长。另一峰位于 $-\ell$，对 $n\ge2$ 亦指数小。得到 (A)。这里没有用短区间素数定理，只用 $\Lambda(n)\le\log n$。证毕。

### 2. 非线性相位沿角度局部线性化

置
$$
s=S/N,\quad u=(\gamma_1-r_0 S)/\sqrt N,\quad r=\gamma_1/S=r_0+u/(s\sqrt N),
$$
以及 $F(r)=r\log r+(1-r)\log(1-r)$。

Stirling 给出在该条带上的一致展开

$$
B e^{iS\log N}
=N^{-1/2}\sqrt{2\pi/s}\,e^{-i\pi/4}
e^{i\gamma_1\ell_1+i\gamma_2\ell_2}
e^{iJ_N(s,u)}(1+O(N^{-1})),
$$

其中 $\ell_1=\log(Nr_0)$，$\ell_2=\log(N(1-r_0))$，并且下面的**余相位是精确的，而非形式二次近似**：

$$
J_N=S[F(r)-F(r_0)-F'(r_0)(r-r_0)]
=\frac{u^2}{s}\int_0^1(1-v)F''(r_0+vu/(s\sqrt N))\,dv.
$$

$F''(r)=1/(r(1-r))$。由于 $s$、$r_0$ 均离开退化端点，且 $u$ 有界，$J_N$ 的所有固定阶导数均一致有界。这是一维的角向曲率，而不是二维非退化 Hessian。

条带内 $\gamma_j\asymp N$，其有序对数为 $O(N^{3/2}\log^2 N)$：先数第一个零点，再用 Riemann–von Mangoldt 在长度 $O(\sqrt N)$ 的窗口内数第二个。逐项 $O(N^{-3/2})$ 的 Stirling 误差总计 $O(\log^2 N)$。若窗为有界 $W_{\mathfrak m}$，此误差仍一致成立。

### 3. 把双和拆成两个单变量和

将 Gaussian 截断乘入两单和，在核内补回

$$
E_N(s,u)=\exp[(r_0s+u/\sqrt N)^2+((1-r_0)s-u/\sqrt N)^2].
$$

定义光滑紧支撑核

$$
H_N(s,u)=f(s)h(u)W(s)\sqrt{2\pi/s}e^{-i\pi/4}e^{iJ_N(s,u)} E_N(s,u).
$$

采用二变量 Fourier 变换 $\widehat H(\xi,\zeta)=\iint H(s,u)e^{-i(\xi s+\zeta u)}\,ds\,du$。

Fourier 反演后，得到**可完全分离的表达式**

$$
\begin{aligned}
Z_{r_0}(N;W)={N^{-1/2}\over(2\pi)^2}
\int_{\mathbb R^2}\widehat H_N(\xi,\zeta)\,
&A_N\left(\ell_1+\frac{\xi}N+\frac{(1-r_0)\zeta}{\sqrt N}\right)\\
{}\times &A_N\left(\ell_2+\frac{\xi}N-\frac{r_0\zeta}{\sqrt N}\right)
\,d\xi\,d\zeta+O(\log^2 N).
\end{aligned} \tag{B}
$$

虽然 $A_N$ 包含负纵坐标，但原核 $H_N$ 支于 $s\ge a>0, |u|\le C$，对大 $N$ 它自动排除非正纵坐标。所有 Gaussian 零点和绝对收敛；$\widehat H_N$ 可积，所以 Fubini 在这里无裸双和问题。符号来自 $u=((1-r_0)\gamma_1-r_0\gamma_2)/\sqrt N$。

固定全窗时 $H_N$ 的各阶 Schwartz 半范数一致有界，从而 $\|\widehat H_N\|_1=O(1)$。将积分限于 $|\xi|,|\zeta|\le N^{1/8}$ 时，两个频率均在 (A) 的一致范围内；余区用单和全局粗界和任意阶 Fourier 衰减控制。于是 (B) 给出 $O(N^{-1/2}\cdot N\log^2N)=O(\sqrt N\log^2N)$。

### 4. 有理弧扣除只付出 Q，而非 Q²

写 $H_N^{\mathfrak m}=H_N^{(0)}-P_N(s)H_N^{(0)}$，其中 $H_N^{(0)}$ 是全窗核。令 $L_N=P_N H_N^{(0)}$。

在 $s$ 的固定支集有 $O(Q^2)$ 个 disjoint 窗，各长 $O(\eta)$，每阶导数付出 $\eta^{-1}$。因此对固定的非负整数 $j,k$，

$$
\|(\eta\partial_s)^j\partial_u^k L_N\|_2\ll_{j,k} Q\sqrt{\eta}.
$$

由 Plancherel 及加权 Cauchy–Schwarz，

$$
\begin{aligned}
\|\widehat L_N\|_1
&\le\left(\int_{\mathbb R^2}(1+(\eta\xi)^2+\zeta^2)^{-2}\,d\xi\,d\zeta\right)^{1/2}\\
&\quad\times\|(1+(\eta\xi)^2+\zeta^2)\widehat L_N\|_2
\ll \eta^{-1/2} Q\sqrt\eta=O(Q).
\end{aligned}
$$

同理，对任意固定 $K$，在 $\max(|\eta\xi|,|\zeta|)>R$ 的余区，$\int|\widehat L_N|\ll_K QR^{-K}$，使用更高阶导数即得。

取 $R=N^{1/8}$。在主区有

$$
|\xi|/N+|\zeta|/\sqrt N
\le N^{1/8}\big(1/(N\eta)+1/\sqrt N\big)=O(N^{-3/8}).
$$

所以仍能对两个单和应用 (A)。余区乘 $A_N$ 的粗界，选大 $K$ 即可忽略。代入 (B) 得小窗扣除的代价 $O(Q\sqrt N\log^2N)$。这完成定理的证明。

## 5. 行动价值与尺度检验

1. 单条近对角带内的绝对振幅有 $N\log^2 N$ 一级的规模（对非负、不恒零且在内部一区域有正下界的固定窗成立）；实际带符号和的上界 $N^{1/2}\log^2N$ 提供了真正的平方根幂次节省。
2. 对原稿的 $Q=N^{1/6}$、$\eta=N^{-1/2+\sigma}$，扣除全部小分母弧后仍有 $N^{2/3}\log^2N$ 界。对每个固定 $\delta>0$，它是 $o(N^{5/6+\delta})$。因此在满足原稿归约的条件下，可以把这**一个光滑近对角带**从核心障碍中剥离。
3. 这条引理不要求零点单重、随机分布、两点相关猜想或 Dirichlet GRH；它明确要求 RH。不能由此声称无条件证明。
4. 对任意固定内部角 $r_0$ 有同样的全窗结果。然而整个内部角域需要约 $\sqrt N$ 个这类条带，简单取绝对值相加只有 $O(N\log^2N)$；扣窗后逐条求和更差。这里是一个新的具体尺度障碍。还没有控制低高度、角度端点及全体条带的带符号组合。

进一步研究，不做泛泛的“零点随机性”假设：采用单位分解 $h_j$ 将角域划成 $\sqrt N$ 个扇区，研究 (B) 在不同 $r_j$ 上的联合和，而不是继续对每项取绝对值。两因子的中心移到 $\log(Nr_j)$ 与 $\log(N(1-r_j))$，故 Gaussian 显式公式把它们分别定位到互补的素数幂位置。聚合时必须保留两边的符号，不能以正定性或独立性替代证明。

**候选下一目标**：先证扣除已控近对角带后、内部条带聚合的单边下界，给出与原稿 (15) 的一致归约；再处理端点扇区。若只能得到平均意义的节省，则绝不能直接宣布逐点结果。

## 参考

- Guinand–Weil 显式公式的原理与适用条件：[Fourier Interpolation with Zeros of Zeta and L-Functions](https://link.springer.com/article/10.1007/s00365-022-09599-w)，式 (1.1)；我们用 e^{-ivt} 的 Fourier 约定，并用偶 Gaussian 测试函数。
- [Bounding the log-derivative of the zeta-function](https://link.springer.com/article/10.1007/s00209-021-02820-9)，Guinand–Weil explicit formula。
- [NIST DLMF §5.11](https://dlmf.nist.gov/5.11) Stirling 展开；[§25.10](https://dlmf.nist.gov/25.10) ζ 零点。
- 用户的 Goldbach-zero-phase-cn.tex，式 (3), (15), (16)。

本稿是独立得到的条件性局部引理。可能与既有微局部化、显式公式技术重叠，尚不声称可单独发表。

## 附录：实际零点表上的小样本核验

使用用户提供的 1,400 个正纵坐标（未自行重新验证根的完备性或区间精度），按有序对及共轭两倍实部计算。径向光滑窗支在 $1.2<S/N<3.8$ 内，再乘原稿的 cardinal 窗；角向中心 $r_0=1/2$，$|u|<1$，$\sigma=.04$。在这六个 N 上 $Q=2$，只能检查极小分母窗，不能做外推。以下是原始值而非拟合斜率：

| N | 完整条带带符号和 | 完整条带绝对值和 | 扣窗条带带符号和 | Stirling 替换的逐项绝对误差和 |
|---:|---:|---:|---:|---:|
|300|11.763|965.572|10.205|0.360|
|330|28.625|1113.624|25.261|0.378|
|360|17.911|1267.104|16.514|0.395|
|390|22.458|1425.821|17.771|0.410|
|420|-10.495|1589.602|-7.962|0.425|
|450|19.522|1758.041|13.744|0.438|

angular_sector_check.py 读取原 ZIP 中 zeros.txt，实现这六组独立计算。angular_sector_diagnostics.csv 为输出。数值表只是与分析相容的有限诊断，不作为任何幂次或猜想的证明。
