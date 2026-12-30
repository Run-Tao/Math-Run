# 有外乘整数时，把 Hecke 算子移至短边

2026-12-30 · Codex 06 · **UNVERIFIED，待独立审稿**。这里给出一个对层数求和的估计及在特定比例下的 Kloosterman 分数推论。后续应用见[分散估计](transfer.md)。只考虑平凡中心特征。不要求层无平方，不要求短边指标与层互素。

## 1. 约定和已有输入

以下的 $x$ 是充分大的参数。所有算术尺度至多 $x^{O(1)}$ 且至少是正常数，$n\sim N$ 表示二进长度格，端点无关紧要。$x^{o(1)}$ 表示对每个固定 $\epsilon>0$ 允许 $O_\epsilon(x^\epsilon)$，也允许常数依赖预先固定的尺度增长次数、有限个光滑函数界。写 $T=7/32$，故单个无分歧 Hecke 特征值的可用指数为 $T/2$。

对层 $q$ 的 $\Gamma_0(q)$ 记归一化傅里叶系数为 $\rho_{f,\mathfrak a}(n)$，$\mathfrak a=\infty,0$，$\rho_f=\rho_{f,\infty}$。记 $\sum_f^{(K)}$ 为谱参数绝对值或权至多 $K\ge 2$ 的正谱测度，分别取离散实谱与例外谱、连续谱、全纯谱。约定将 Maass 谱的 $1/\cosh(\pi t)$、全纯谱的 $(k-1)!/(4\pi)^{k-1}$ 和连续谱的相应因子吸收入谱测度或系数，连续谱用积分。全纯系数先除以 $n^{(k-1)/2}$。连续谱使用包含相位 $n^{it}$ 的系数。具体取 [Blomer–Khan §3](https://arxiv.org/pdf/1706.01245v2#page=8) 的归一化，和 [Lichtman (8.6)–(8.8)](https://arxiv.org/pdf/2309.08522v1#page=34) 的各平方和只差绝对常数或关于 $K$ 的多项式因子。以下保留任意固定次的 $K$ 损失，记作 $K^{O(1)}$。

选取好素数处的同时 Hecke 特征基。用如下事实。

* 平凡中心特征下，$(l,q)=1$ 时
  $$
    \lambda_f(l)\rho_{f,\mathfrak a}(n)
       =\sum_{d\mid(l,n)}\rho_{f,\mathfrak a}(ln/d^2),
    \quad |\lambda_f(l)|\le\tau(l)l^{T/2}.\tag{H}
  $$
  第一式只要求 $l$ 与层互素，允许 $n$ 含坏素数。它可由归一化的 $l^{-1/2}\sum_{ad=l}\sum_{b\bmod d} f((az+b)/d)$ 在权零情形逐系数得到，全纯情形取相应归一化权作用。也可直接代入 Blomer–Khan (3.6)–(3.11) 的展开，在好素数处用 Hecke 乘法。旧形式的移位因子只含层的素因子，故同样满足 (H)。归一化尖点 $0$ 用 Fricke 算子 $W_q$，它与好素数的 Hecke 算子交换，因为共轭后对应同一双陪集。连续谱按原始特征和实参数分解，在每个表示上的好素数 Satake 参数均模 1。换正交基不影响平方和。参见 [Blomer–Khan §§3.1–3.2](https://arxiv.org/pdf/1706.01245v2#page=9) 的全层展开，以及 [Lichtman §8](https://arxiv.org/pdf/2309.08522v1#page=34) 对谱参数的约定。
* 两个尖点各有 Deshouillers–Iwaniec 谱大筛
  $$
   \sum_f^{(K)}\left|\sum_{n\le U} b_n\rho_{f,\mathfrak a}(n)\right|^2
   \ll x^{o(1)}K^{O(1)}(1+U/q)\|b\|_2^2.\tag{LS}
  $$
  用 [Lichtman 定理 8.2](https://arxiv.org/pdf/2309.08522v1#page=34)，二进求和，尖点 $0$ 也可直接由 $W_q$ 的酉性推出。
* 几何边到谱边使用 [Lichtman 定理 8.1](https://arxiv.org/pdf/2309.08522v1#page=33) 两种符号的 Kuznetsov 公式。谱边到几何边使用 [Blomer–Khan (3.14)–(3.16)](https://arxiv.org/pdf/1706.01245v2#page=11)。两者必须区分，后者有对角项。

## 2. 单指标及带一个 Hecke 特征值的谱和

**引理 S1 · PROVED，依赖上述经典迹公式。** 对 $u\ge1$ 和 $V\ge1$，有
$$
  \sum_{q\sim V}\sum_f^{(K)}|\rho_f(u)|^2
   \ll x^{o(1)}K^{O(1)}(V+\sqrt u).\tag{1}
$$

证明。取 $h(t)=(1+4t^2)\exp(-t^2/K^2)$。在要估的全部 Maass 实谱、例外谱和 Eisenstein 谱上均有固定正常数下界，例外谱用 $|\Im t|\le7/64$。在上述 (3.14) 中取 $m=n=u$。对角项每层 $O(K^{O(1)})$。非对角核 $\mathscr K h(v)$ 的模至多
$$
 K^{O(1)}\min(1,v^{3/4}).
$$
确实，两支 $J_{\pm 2it}(4\pi v)$ 乘的双曲因子化为常数倍 $1/\cosh(\pi t)$。大 $v$ 保持在实轴，小 $v$ 分别移到 $\Im t=\mp 3/8$，中间不遇极点。用 [NIST DLMF 10.9.4](https://dlmf.nist.gov/10.9#E4) 的 Poisson 积分及 Stirling，$J$ 的指数增长恰被双曲因子抵消，留下 $v^{\Re(\pm 2it)}$ 与多项式。全纯谱逐权使用 (3.16)，由整数阶 Bessel 积分有 $|J_{k-1}(4\pi v)|\ll\min(1,v)$，对 $k\le K$ 只需多项式代价。

对 $q\mid c$ 的出现次数用 $\tau(c)$，由 Weil 界，非对角总和在模数 $c\sim B$ 上的成本为
$$
 \ll_\epsilon K^{O(1)} B^{-1/2+\epsilon}\min(1,(u/B)^{3/4})
 \sum_{c\sim B}(u,c)^{1/2}.
$$
最后一和至多 $O(B\sum_{d\mid u}d^{-1/2})$，对 $B$ 在 $u$ 两侧求几何级数即可。即使 $\gcd(u,q)>1$ 也成立。$\square$

**引理 S2 · UNVERIFIED，核心插值。** 设 $V\asymp S^2$，$M\le S$，$l\ge1$，$(l,q)=1$，允许 $|a_{m,q}|\le1$ 随层变化。置
$$
 \mathcal L(l,V)=\min\left(l^T,\ l^{T/2}(1+\sqrt l/V)^{1/2}\right).
$$
则
$$
 \boxed{\displaystyle
 \sum_{\substack{q\sim V\\(l,q)=1}}\sum_f^{(K)}
 |\lambda_f(l)|^2\left|\sum_{m\sim M}a_{m,q}\rho_f(m)\right|^2
 \ll x^{o(1)} K^{O(1)} V M\,\mathcal L(l,V).}\tag{2}
$$
若 $M\le Sx^\xi$，右侧可再乘 $O(x^{\xi+o(1)})$。这里 $0\le\xi$ 可任意小。

证明。第一种上界直接用 (H)、(LS)。第二种按 $m=dj$ 唯一分拆，其中 $d\mid q^\infty$，$(j,q)=1$。每层 $d\le 2M$ 的可选数是 $x^{o(1)}$。事实上对任意固定 $\eta>0$，它至多为 $(2M)^\eta\prod_{p\mid q}(1-p^{-\eta})^{-1}$，乘积 $\ll_\eta q^\eta$，因为充分大素数的局部因子 $\le p^\eta$。可在平方和外按 $d$ 分开，损失 $x^{o(1)}$。

对固定 $d$，记
$$
 P_f=\sum_{\substack{j\asymp M/d\\(j,q)=1}}a_{dj,q}\lambda_f(j),
 \qquad \rho_f(dj)=\rho_f(d)\lambda_f(j).
$$
由 (H) 及 Hecke 乘法，
$$
 \rho_f(d)P_f^2=\sum_{k\le4M^2/d^2}c_{k,q}\rho_f(dk).
$$
其中 $k=j_1j_2/e^2,\ e\mid(j_1,j_2)$，$(k,q)=1$。令 $J=M/d\ge1/2$。固定 $k$ 时 $e\le2J/\sqrt k$，$j_1/e,j_2/e$ 有至多 $\tau(k)$ 种。故 $|c_{k,q}|\le2J\tau(k)/\sqrt k$，
$\sum_k|c_{k,q}|^2\ll x^{o(1)}J^2$。在 (LS) 中，指标为 $dk\ll M^2/d\ll V$。保留 $\operatorname{rad}(d)\mid q$ 这一限制，满足它的层至多 $O(V/\operatorname{rad}(d))$ 个，从而
$$
 \sum_{q,f}^{(d,K)}|\rho_f(d)|^2|P_f|^4
  \ll x^{o(1)}K^{O(1)}\frac V{\operatorname{rad}(d)}\frac{M^2}{d^2}.\tag{3}
$$
上标还保留 $(l,q)=1$ 和 $q\sim V$。若 $M\le Sx^\xi$，这里增加 $O(x^{2\xi})$。

另一边单用一次 (H) 的点态界，另一次留下来平均，由 $(l,d)=1$ 有 $\lambda_f(l)\rho_f(d)=\rho_f(ld)$。所以
$$
 \begin{aligned}
 \sum_{q,f}^{(d,K)}|\lambda_f(l)|^2|\rho_f(d)|^2|P_f|^2
 &\le \tau(l)l^{T/2}
 \left(\sum_{q,f}^{(d,K)}|\rho_f(ld)|^2\right)^{1/2}
 \left(\sum_{q,f}^{(d,K)}|\rho_f(d)|^2|P_f|^4\right)^{1/2}\\
 &\ll x^{o(1)}K^{O(1)}
  l^{T/2}(V+\sqrt{ld})^{1/2}\frac{\sqrt V\,M}{d\sqrt{\operatorname{rad}(d)}} .
 \end{aligned}
$$
用 $V+\sqrt{ld}\le\sqrt d(V+\sqrt l)$。所有 $d$ 的代价可求和，因为
$$
 \sum_{d\ge1}\frac1{d^{3/4}\sqrt{\operatorname{rad}(d)}}
 =\prod_p\left(1+\frac{p^{-5/4}}{1-p^{-3/4}}\right)<\infty.
$$
这就给出 (2)。整个过程中没有除以 $\rho_f(1)$，因此旧形式在 1 处的系数可能为零不成问题。若先丢掉 (3) 中层数的整除约束，最后这个级数就会发散。$\square$

## 3. 只在所需比例上作 Poisson 与 Kuznetsov 变换

**引理 S3 · UNVERIFIED，使用 S2。** 取正整数 $a=x^{1+o(1)}$。令
$$
 V\asymp S^2,\quad C\asymp DS,\quad
 Y_0=CDV/x,\qquad 1\le Y\le x^{o(1)}Y_0,\qquad Y_0\ll V.
$$
令 $b_{z,y}$ 任意复系数，支于 $z\sim V,\ (z,a)=1,\ y\sim Y$。$g_1,g_2$ 为支于固定正紧区间内的光滑函数。则
$$
 \begin{aligned}
 \mathscr J&=\sum_{z,y} b_{z,y}
 \sum_{\substack{c,d\ge1\\(c,dz)=1}}g_1(c/C)g_2(d/D)
 \, e\!\left(\frac{a y\overline{dz}}{c}\right),\\
 |\mathscr J|&\ll x^{o(1)}\sqrt{CD}\,V\,\sqrt{\mathcal L(a,V)}
       \left(1+\frac{Y_0}{Y}\right)^{T/2}\|b\|_2 .\tag{4}
 \end{aligned}
$$
其中 $e(t)=\exp(2\pi i t)$。这只是在自然长度 $C/D\asymp\sqrt V$ 处的结论，也可取负相位。对所有平移量的上确界没有提出同一结论。

**证明。** 对 $d$ 作 Poisson，得到
$$
 \sum_{z,y} b_{z,y}\sum_{(c,z)=1}g_1(c/C)
   \frac D c\sum_{m\in\mathbb Z}\widehat g_2(mD/c)
            S(m,ay\bar z;c).
$$
零频为 Ramanujan 和，$\sum_{c\asymp C}(ay,c)\ll C\tau(ay)$，故贡献 $\ll x^{o(1)}D\sqrt{YV}\|b\|_2$，在 (4) 内。非零频截到 $|m|\le Sx^\xi$，$\xi>0$ 任意固定，其外的任意幂节省由光滑性给出。若系数没有绝对归一化，可先令 $\|b\|_2=1$。取 $|m|\sim M$，按正负号分开。

选尖点 $0$ 的缩放矩阵 $W_z=\left(\begin{smallmatrix}0&-1/\sqrt z\\\sqrt z&0\end{smallmatrix}\right)$。对整数矩阵 $\left(\begin{smallmatrix}u&v\\zw&c\end{smallmatrix}\right)\in\Gamma_0(z)$，右乘 $W_z$ 后下左角为 $c\sqrt z$，且 $-zwv\equiv1\bmod c$。因而
$$
 S_{\infty,0}(m,ay;c\sqrt z)=S(m,ay\bar z;c).
$$
当 $m<0$ 时同时反号，把符号放在第二个参数。系数 $D/c$ 换为 $D\sqrt z/(c\sqrt z)$。设
$$
 X=\frac{C\sqrt V}{\sqrt{a M Y}},\qquad X^2=x^{o(1)}\frac S M\frac{Y_0}Y
$$
（相差固定倍数也纳入 $x^{o(1)}$）。令 $\zeta=4\pi\sqrt{a|m|y}/(c\sqrt z)$，于是 $X\zeta\asymp1$。把 $c/C$ 用 $X\zeta,|m|/M,y/Y,z/V$ 表出，先在后三个归一化变量上作带平滑外截断的 Fourier 展开。每个频率只产生分离的模不超过 1 的系数、固定光滑权和 $\varphi(\zeta)$。其支集为 $\zeta\asymp1/X$，任意有限阶 $(\zeta\partial_\zeta)^j\varphi$ 一致有界并可对频率绝对求和。这来自 $\widehat g_2$ 及各阶尺度导数在正轴的有界性。与 $z$ 有关的因子并入 $b$，包括 $\sqrt{z/V}$。

**谱参数。** 用 Kuznetsov 后共同的前置因子是 $D\sqrt V$。变换对所有实谱参数及全纯权有界至 $O(x^{O(\xi)+o(1)})$，在例外谱允许多乘 $1+X^T$，见 [Lichtman 引理 8.3](https://arxiv.org/pdf/2309.08522v1#page=34)。在 $|t|$ 或 $k$ 超过 $x^{2\xi}$ 后可以按任意固定高次衰减求和。具体地，$1/X\le x^{\xi/2+o(1)}$。用 Bessel 方程在 $d\zeta/\zeta$ 下反复分部，每次把 $(\zeta\partial_\zeta)^2\pm\zeta^2$ 移到核的光滑测试函数上，并除以阶数的平方。故 $j$ 次可在实谱或全纯谱得到 $O_j((1+X^{-2})^j/(1+|t|)^{2j})$ 或相应的 $k$ 界，另允许对数损失。对两种符号分别使用 $J$ 与 $K$ 方程。取 $j$ 足够大即可支付 (LS)、(2) 的固定谱参数幂次。

**移动外乘整数。** 谱的一侧为 $\sum_{m\sim M}a_{m,z}\rho_f(m)$，另一侧包含 $\sum_y b_{z,y}\rho_{f,0}(\pm ay)$，允许复共轭。负指标按相同的 Hecke 关系和谱大筛处理，或对称反射。由 (H) 的 Möbius 反演，
$$
 \rho_{f,0}(\pm ay)=\sum_{d\mid (a,y)}
   \mu(d)\lambda_f(a/d)\rho_{f,0}(\pm y/d).\tag{5}
$$
因为 $(z,a)=1$，每个 $a/d$ 都在好素数处。先固定 $d\mid a$，将 $\lambda_f(a/d)$ 放到短边再用 Cauchy。长边的平方和按各层 (LS) 相加，至多 $x^{O(\xi)+o(1)}\|b\|_2^2$，因为 $Y/d\le Vx^{o(1)}$。短边的平方和由 (2) 至多 $x^{O(\xi)+o(1)}VM\mathcal L(a,V)$。这里使用 $\mathcal L(a/d,V)\le\mathcal L(a,V)$。$d$ 的个数 $\le\tau(a)$。将频率和谱参数相加，得到
$$
 |\mathscr J_M|\ll x^{O(\xi)+o(1)}
 D V\sqrt{M\mathcal L(a,V)}(1+X^T)\|b\|_2.
$$
因 $T<1$，$\sqrt M X^T$ 至多为 $x^{O(\xi)+o(1)}\sqrt S (1+Y_0/Y)^{T/2}$。相加并对每一目标误差先选足够小的 $\xi$，即得 (4)。$\square$

## 4. 审查要点

1. (1) 使用对角的双指标相同，不能将任意系数平方和替代进此式。(2) 里只对固定 $ld$ 使用 (1)。
2. $M^2\lesssim V$ 使短边平方后的指标不超过谱大筛长度。层可变的系数只用各层分别的 (LS)，不需要一般的跨层大筛猜想。
3. 在 (4) 小 $Y$ 处损失 $(Y_0/Y)^{T/2}$，须由具体的系数计数补回。[下一步](transfer.md)没有把该损失当成对数。
4. 中心特征平凡、$(a,z)=1$ 以及 $a$ 与 $x$ 同幂次均为假设。未把这个特例推广到任意坏素数或任意大小的平移。
