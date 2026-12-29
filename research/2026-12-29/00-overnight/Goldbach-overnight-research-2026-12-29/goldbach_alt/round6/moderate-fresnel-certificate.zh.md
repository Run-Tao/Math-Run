# 实用模数的严格临界窗负泄漏证书：D=510510

2026-12-29。独立给出三个**实际中等模数**上的严格数值证书。不是浮点 FFT、不是只求一个 Fourier 系数、不是渐近 DCT 论证，也不是在天文模数上只断言存在。

对于本稿具体构造的合法光滑 $W_0,b$，完整 coefficient $A_D(r)$ 满足：

| $Y$、$D=\prod_{p\le Y}p$ | $r$ | 严格区间 $A_D(r)/S_D(0)$ |
|---|---:|---:|
| $17,\ 510510$ | $510508$ | $[-0.006141826876355758,-0.004052937979413547]$ |
| $19,\ 9699690$ | $9699688$ | $[-0.013469811000815679,-0.011380922104297321]$ |
| $23,\ 223092870$ | $223092868$ | $[-0.019155715410318483,-0.017066826514131858]$ |

其中 $Y=17$ 已独立证实严格负值。用 $S_D(r)/S_D(0)=(495/2048,935/4096,1785/8192)$ 分别换算，在三个模数上亦有 $A_D(r)/S_D(r)<-0.0167,-0.0498,-0.0783$。下述程序实际运行，退出码0，输出见 moderate-fresnel-certificate.txt。此处的 $b$ 积分为1.5，属于完整合法窗（适用 all-b 负尾定理），**不同于**前一份 $B=1.05$ 的窄质量窗证书。前一份天文阈值的证明仍为独立合法结果。两份均未声称为真实 Goldbach 表示数计算。

## 1. 实际合法窗

记 $G_\sigma(t)=(2\pi)^{-1/2}\sigma^{-1}e^{-t^2/(2\sigma^2)}$。令 $\eta(x)$ 为明确的 $C^\infty$ 单调光滑阶跃，例如在 $0<x<1$ 取
$$\eta(x)=\frac{e^{-1/x}}{e^{-1/x}+e^{-1/(1-x)}}$$
在 $x\le0$ 置0，在 $x\ge1$ 置1。

取 $\sigma_b=3/50=0.06,\ \sigma_W=3/5=0.6,\ a=3/4$，定义
$$
\chi_b(t)=\eta\left(\frac{0.25-|t|}{0.01}\right),\quad
\chi_W(t)=\eta\left(\frac{3-|t|}{0.1}\right),
$$
$$
\rho_b=\frac{G_{\sigma_b}\chi_b}{\int G_{\sigma_b}\chi_b},\quad
\rho_W=\frac{G_{\sigma_W}\chi_W}{\int G_{\sigma_W}\chi_W}.
$$
两截断函数在原点邻域恒1，故虽写绝对值，仍为 $C^\infty$；均实偶非负，归一后概率密度。最终合法窗为
$$b=1_{[-a,a]}*\rho_b,\qquad W_0=1_{[-\pi,\pi]}*\rho_W.$$
$b$ 在 $|t|\le a-.25=.5$ 恒1，支于 $[-1,1]$，实偶、光滑、$0\le b\le1$，$\int b=1.5$。$W_0$ 非负实偶光滑，支于 $[-\pi-3,\pi+3]$，$0<3<\pi$；由指示函数平移平铺且卷积密度归一，$\sum_k W_0(\theta+2\pi k)=1$ 对每一点成立。

沿用定义
$$
\check b(u)=(2\pi)^{-1}\int b(v)e^{-iuv}dv,\quad
K_\theta=\int\check b(u)e^{i\theta u^2/2}du,\quad
L(\theta)=\sum_k W_0(\theta+2\pi k)(1-K_{\theta+2\pi k}).
$$
对平方自由 $D$，定义
$$
S_D(t)=\prod_{p\mid D}(1+c_p(t)/(p-1)^2),\quad
A_D(r)=\sum_{q\mid D}\frac1{\phi(q)^2}\sum_{m\bmod^*q}L(2\pi m/q)e^{2\pi imr/q}.
$$
$S_D(0)=\prod_{p\mid D}(1-1/p)^{-1}=\sum_{q\mid D}1/\phi(q)$。因此归一化泛函 $F\mapsto A_D(r;F)/S_D(0)$ 在周期连续函数的 sup 范数上算子范数不超过1：分母恰为所有有限复指数项的绝对权和。这个事实可严格传递窗函数一致扰动误差，**无需把 Fourier 系数误差乘无穷项数**。

## 2. 未截断高斯模型与真实合法窗的统一比较

先用未截断高斯定义 $b_G=1_{[-a,a]}*G_{\sigma_b}$、$W_G=1_{[-\pi,\pi]}*G_{\sigma_W}$，并相应定义 $K_G,L_G$。高斯模型本身不紧支，不是合法窗；仅作可控计算中间对象。

### 2.1 单个任意移位矩形的 Fresnel 一致界

对任意实数 $\alpha,\beta$，$\left|\int_\alpha^\beta e^{-it^2/2}dt\right|\le6$。证明：正半轴从0到1的积分长度≤1，从1到任意 $T\ge1$，一次分部积分的边界和剩余绝对值≤2；故任意 $\left|\int_0^x\right|\le3$（负半轴由对称性）。两端相减得6。由 Fresnel 公式，对任意移位的 $1_{[s-a,s+a]}$，任意 $\theta\ne0$，对应 $K_\theta$ 的模≤$6/\sqrt{2\pi}<2.5$，无需其距离原点有下界。

所以对两个平移混合密度 $\rho,\rho'$，通过各自矩形的 Fresnel 有限积分交换（绝对 Fubini），
$$\sup_\theta|K_\theta(\rho)-K_\theta(\rho')|\le2.5\|\rho-\rho'\|_1,$$
在 $\theta=0$ 可直接使用 $K_0=b(0)$ 与 $L^1$ 密度差。特别 $\sup_{\mathbb R}|K_G|\le2.5$。

### 2.2 Mills 尾的常数

归一截断满足 $\|\rho-g\|_1\le2\int g(1-\chi)$。标准 Mills 由一次分部积分（或 $1\le t/x$）得到
$$\Pr(|\mathcal N(0,1)|\ge x)\le\frac{2}{\sqrt{2\pi}x}e^{-x^2/2}.$$
$b$ 的截断平台边界为 $.24$，即 $4\sigma_b$，用 $\sqrt{2\pi}>2.4$、$e^8>2900$，得 $\|\rho_b-G_{\sigma_b}\|_1<1/6960$。
$W$ 的截断平台为 $2.9$，即 $(29/6)\sigma_W>4.8\sigma_W$，且 $(4.8)^2/2>23/2$，用 $e^{23/2}>90000$，得 $\|\rho_W-G_{\sigma_W}\|_1<4\cdot10^{-6}$。上述 $e$ 的下界在程序中用有限有理 Taylor 正.项和核验。

### 2.3 周期别名的统一扰动

$W_G$ 亦有平铺性质。由对平铺指示函数的正卷积，
$$
\sum_k|W_0(\theta+2\pi k)-W_G(\theta+2\pi k)|\le\|\rho_W-G_{\sigma_W}\|_1.
$$
因此
$$
\sup_{\theta\in\mathbb R}|L(\theta)-L_G(\theta)|
\le2.5\|\rho_b-G_{\sigma_b}\|_1+3.5\|\rho_W-G_{\sigma_W}\|_1
<10^{-3}. \tag{1}
$$
这是最终完整 $A_D/S_D(0)$ 的合法窗修正，不随 $D$ 放大。

## 3. 高斯模型 Fourier 尾有指数衰减

对复 $z$ 且 $|\Im z|\le v=27/10000=.0027$，
$$
K_G(z)=\int_{\mathbb R}\frac{\sin(au)}{\pi u}e^{-\sigma_b^2u^2/2}e^{iz u^2/2}du
=\operatorname{erf}\left(\frac{a}{\sqrt{2(\sigma_b^2-iz)}}\right).
$$
第一式在开半平面 $\Im z>-\sigma_b^2$ 解析。第二式可在 $a=0$ 从0开始，对 $a$ 微分并使用绝对收敛复高斯积分得到；平方根取主支（$\Re(\sigma_b^2-iz)>0$）。对闭条带利用 $\sigma_b^2-v=.0009$，
$$|K_G(z)|\le\frac{a}{\pi}\int_{\mathbb R}e^{-(\sigma_b^2-v)u^2/2}du
=\frac{a\sqrt{2/\pi}}{\sqrt{.0009}}<25.$$
另由高斯卷积核复延拓，若 $z=x+iy$，
$$|W_G(z)|\le e^{y^2/(2\sigma_W^2)}W_G(x),\qquad
\sum_k|W_G(z+2\pi k)|\le e^{v^2/(2\sigma_W^2)}.$$
别名和在紧致条带局部一致收敛，给周期解析 $L_G(z)$，并有
$$|L_G(z)|\le26e^{v^2/(2\sigma_W^2)}<30.$$
（可用 $e^t\le1/(1-t)$，这里 $t=v^2/(2\sigma_W^2)<1/1000$。）上下平移 Fourier 系数的积分路径（两竖直边借整数频率与周期性相消），得
$$|\ell_j^G|\le30 e^{-v|j|}.$$

## 4. 16384 点 FFT 的精确 alias 误差

令 $N=16384$（**这是采样网格大小，不是原 Goldbach 目标**），用定义
$$d_k=\frac1N\sum_{m=0}^{N-1}L_G(2\pi m/N)e^{-2\pi i km/N}.$$
由 Fourier 绝对收敛和有限几何和，**精确地**
$$d_k=\sum_{j\equiv k\pmod N}\ell_j^G.$$
令频率代表集合 $J=[-N/2,N/2-1]\cap\mathbb Z$，$r=D-2$，$R_D(t)=S_D(t)/S_D(0)\in[0,1]$。若把完整无限 Fourier 加权和 $\sum_j\ell_j^G R_D(j-2)$ 用 $\sum_{k\in J}d_k R_D(k-2)$ 计算，则对每个未在 $J$ 内的 $j$，差权至多1（不是2）：
$$
\left|\frac{A_D(r;L_G)}{S_D(0)}-\sum_{k\in J}d_kR_D(k-2)\right|
\le\sum_{|j|\ge N/2}|\ell_j^G|
\le\frac{60e^{-vN/2}}{1-e^{-v}}<\frac1{22500}.
\tag{2}
$$
程序用精确有理数证明 $\sum_{m=0}^{60}(vN/2)^m/m!>10^9$，并用 $1-e^{-v}>v/2$，得 (2) 的最终常数。这是真正的谱尾上界，不是两网格结果相近的启发。

对于 $D=\prod_{p\le Y}p$，程序使用完全有理的局部因子
$$R_D(t)=0\quad(t\ \text{奇}),\qquad
R_D(t)=\prod_{\substack{3\le p\le Y\\p\nmid t}}\frac{p-2}{p-1}\quad(t\ \text{偶}).$$
不枚举真实模数下的所有角度。

## 5. 单个采样值及整个 FFT 的有理区间证书

程序以整数存放区间端点（$10^{-90}$ 的整数倍），所有乘除都做保守上下取整，平方根用整数 isqrt。$\pi$ 从 Machin 公式的有理交错级数包夹。没有调用浮点、SciPy、mpmath 或其它未经认证 special function。

### 5.1 复误差函数的 Taylor 余项

若 $w=a^2/[2(\sigma_b^2-i\theta)]$，对实 $\theta$ 有 $\Re w>0, |w|\le 78.125$。令 $P(w)=\int_0^1e^{-wt^2}dt$。于是
$$
K_G(\theta)=\frac{2\sqrt w}{\sqrt\pi}P(w),\quad
P(w)=\sum_{m=0}^{M}\frac{(-w)^m}{m!(2m+1)}+\mathcal E,\qquad
|\mathcal E|\le |w|^{M+1}/(M+1)!.
$$
最后不等式来自指数函数积分余项，因为 $\Re w\ge0$，余项积分内模≤1。程序按 $|w|$ 的整数上包络 $n\le80$ 自动选 $M$ 使 $n^{M+1}10^{65}\le(M+1)!$，并向两个实分量各追加 $10^{-65}$ 的误差。主支平方根由 $\Re\sqrt w=\sqrt{(|w|+\Re w)/2}$、$\Im\sqrt w=\Im w/(2\Re\sqrt w)$ 区间计算。

实高斯卷积 $W_G$ 的标准闭式为
$$
W_G(\theta)=\tfrac12\left[\operatorname{erf}\left(\frac{\pi-\theta}{\sqrt2\sigma_W}\right)+\operatorname{erf}\left(\frac{\pi+\theta}{\sqrt2\sigma_W}\right)\right].
$$
实 $\operatorname{erf}(x)$ 用同样的 $xP(x^2)$ 级数验证；当 $|x|\ge6$ 则采用 $\operatorname{erfc}(|x|)\le e^{-x^2}/(\sqrt\pi|x|)<10^{-15}$ 的明确端区间。$e^{36}>10^{15}$ 同样在代码中用精确正项和证明。

### 5.2 实代表截断的 Gaussian 尾

对于 $0\le\theta\le\pi$，代码只加 $k=-1,0,1$。其他 $W_G(\theta+2\pi k)$ 的总和等于高斯平移量落入某些互不相交区间的概率，所有这些区间满足 $|t|\ge2\pi$。$\sigma_W=.6$ 使相对偏差 $>10$。Mills 尾用 $e^{50}>10^{21}$ 给总概率 $<10^{-22}$；与 $|1-K_G|\le3.5$ 相乘小于 $10^{-20}$。程序向实/虚部各添此误差。负半轴由 $L_G(-\theta)=\overline{L_G(\theta)}$ 严格得到，其端点0及π虚部为0。

### 5.3 整个 FFT 也严格包夹

单位根从 $\pi/2$ 的正余弦开始用二分角公式和区间平方根，计算 $e^{-2\pi i/N}$ 再递推各幂。随后使用正规的二进制 Cooley–Tukey FFT（位反转与分层蝶形），**每次复加乘仍然是向外舍入的整数区间操作**。对输入样本、中间单位根、所有 FFT 操作都保留区间，因此输出必包含真实 $d_k$。由于共轭对称，$d_k$ 理论为实数，程序检查每一个虚区间都包含0。

最后对每个 $Y$ 计算有理局部权和，全程区间运算，再对结果加上 (1)、(2) 两个确定的误差，从而得到最终的合法窗完整 coefficient 包络。

## 6. 可复现与输出

运行：
$$\texttt{python -u moderate-fresnel-certificate.py}$$
无依赖下载，实际运行约半分钟量级。保存的输出摘录如下：
- Gaussian 模型的离散 $\ell_2$ 包络 $[-0.136830050526150271,-0.136830050526149143]$。
- 整体 alias tail = $1/22500$；合法窗统一扰动 = $1/1000$。
- $Y=17$ 的 aliased model coefficient 在 $[-0.005097382431911313,-0.005097382423857991]$；最终合法窗完整系数在 $[-0.006141826876355758,-0.004052937979413547]$。
- $Y=19$ 最终包络 $[-0.013469811000815679,-0.011380922104297321]$。
- $Y=23$ 最终包络 $[-0.019155715410318483,-0.017066826514131858]$。

以上 final 区间全部严格在负轴；有理区间运算的严格包夹性质依赖所附标准数学误差推导，而非高精度浮点输出的一致性。

## 7. 意义边界

此证书比天文模数的独立有限证书提供了真正可复现的小得多的固定 AP 例（甚至 $D=510510$）。它使用更宽的合法 $b$ 和 $W_0$ 平滑肩部，不是原先数值脚本中的同一窗。已证明的是精确的 $A_D(r)$，结合已审临界谱 AP 平均公式才推得相应进程的真实零点谱负平均；并非直接计算真实双零点谱或 $R(N)$。没有用本构造证明强 Goldbach，亦未声称 Lean 已形式化整套实分析与区间 FFT。

