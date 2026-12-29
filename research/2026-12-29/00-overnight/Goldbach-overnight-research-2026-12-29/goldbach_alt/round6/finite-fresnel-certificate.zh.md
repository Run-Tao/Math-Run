# 完全有限的临界窗负泄漏有理区间证书（一个明确的平滑窗与模数）

2026-12-29。这里给出独立于渐近存在性论证的一个**完全有限**证书：
$$
A_D(D-2)<-0.08\,S_D(0),
\qquad D=\prod_{p\le Y}p,\quad Y=2^{10^{60}}.
$$
这个 $Y$ **非常巨大，完全不实用**；它只是根据保守的一致 Fourier 导数界得到的显式证明阈值。没有声称实际构造或枚举 $D$，也没有把双精度 FFT 当作证明。实际运行的 finite-fresnel-certificate.py 仅用 Python 标准库、有理区间整数运算，计算一个 Fourier 系数；最后通过显式不等式证明完整（非截断）$A_D$ 的符号。此结果关于临界窗统计量，不是对真正 Goldbach 表示数的负值断言。

## 1. 具体的合法光滑窗

令 $\varepsilon=1/1000,\ h=\varepsilon/7=1/7000,\ a=21/40$。用 $U_h(t)=1_{[-h,h]}(t)/(2h)$ 表示均匀概率密度。取明确的偶光滑概率密度
$$
\sigma_h(t)=c_h\begin{cases}\exp\big(-1/(1-(t/h)^2)\big),& |t|<h,\\0,& |t|\ge h,\end{cases}
$$
其中归一系数 $c_h>0$ 使积分为1。定义
$$
\rho_\varepsilon=U_h^{*6}*\sigma_h,\quad
W_0=1_{[-\pi,\pi]}*\rho_\varepsilon,\quad
b=1_{[-a,a]}*\rho_\varepsilon.
$$
$\rho_\varepsilon$ 是非负、实偶、支于 $[-\varepsilon,\varepsilon]$ 的 $C_c^\infty$ 密度。故
- $W_0\ge0$、实偶、光滑，支于 $[-\pi-\varepsilon,\pi+\varepsilon]$，由矩形区间周期平移几乎处处成分割与概率卷积可知 $\sum_{k\in\mathbb Z}W_0(\theta+2\pi k)=1$，且连续性给每一点成立。
- $b$ 实偶光滑、$0\le b\le1$，在 $|t|\le a-\varepsilon=0.524$ 恒1，支于 $[-0.526,0.526]\subset[-1,1]$。其积分 $2a=21/20=1.05$，满足原负尾稿的严格质量限制（$\pi/(2+1/\sqrt 2)> 1.05$）。

定义
$$
\check b(u)=(2\pi)^{-1}\int b(v)e^{-iuv}\,dv,\quad
K_\theta=\int\check b(u)e^{i\theta u^2/2}\,du,\quad
L(\alpha)=\sum_k W_0(\alpha+2\pi k)(1-K_{\alpha+2\pi k}).
$$
取 Fourier 系数 $\ell_j=(2\pi)^{-1}\int_{-\pi}^\pi L(\alpha)e^{-ij\alpha}\,d\alpha$。因为 $W_0,b$ 实偶，$L(-\alpha)=\overline{L(\alpha)}$，故 $\ell_j\in\mathbb R$。Cardinal 性说明 $j\ne0$ 时
$$
\ell_j=-\frac1{2\pi}\int_{\mathbb R}W_0(\theta)K_\theta e^{-ij\theta}\,d\theta
       =-\frac1\pi\operatorname{Re}\int_0^{\pi+\varepsilon}W_0(\theta)K_\theta e^{-ij\theta}\,d\theta. \tag{1}
$$

## 2. 把 $\ell_2$ 转为严格可计算的矩形 Fresnel 积分

对 $\theta>0$，Fresnel 式给
$$K_{b,\theta}=\frac{e^{i\pi/4}}{\sqrt{2\pi\theta}}\int_{\mathbb R}b(v)e^{-iv^2/(2\theta)}dv.$$
为避免实际平滑核的困难积分，用 **仅用于数值比较** 的矩形 $b_*=1_{[-a,a]}$、$W_*=1_{[-\pi,\pi]}$；对应的 Fresnel 表达式可直接定义，虽然 $b_*$ 本身不是合法的光滑 $b$。令
$$K_*(\theta)=e^{i\pi/4}\sqrt{\frac2\pi}\int_0^{a/\sqrt{\theta}}e^{-it^2/2}dt,\quad F(\theta)=\operatorname{Re}\{K_*(\theta)e^{-2i\theta}\}.$$
下列比较不要求矩形 $\check b_*$ 绝对可积，只比较上述有限 Fresnel 积分。

一方面，矩形平移的 $L^1$ 差至多 $2|s|$，故 $\|b-b_*\|_1\le2\varepsilon$，从 Fresnel 式
$$|K_\theta-K_*(\theta)|\le\frac{2\varepsilon}{\sqrt{2\pi\theta}}.$$
另一方面 $W_0-W_*$ 对正 $\theta$ 仅支于 $[\pi-\varepsilon,\pi+\varepsilon]$；其幅度≤1，而在那里 $|K_*(\theta)|\le2a/\sqrt{2\pi\theta}<1$。因此由 (1)
$$
\left|\ell_2+\frac1\pi\int_0^\pi F(\theta)\,d\theta\right|
\le
\frac1\pi
\left(\frac{4\varepsilon\sqrt{\pi+\varepsilon}}{\sqrt{2\pi}}+2\varepsilon\right)<0.002 .
\tag{2}
$$
最后一个严格数值界只需 $3<\pi<3.142$、$\sqrt{2\pi}>2.4$、$\sqrt{\pi+\varepsilon}<1.8$。

### 舍去两个短端点的误差

全 Fresnel 积分 $\int_0^\infty e^{-it^2/2}dt=e^{-i\pi/4}\sqrt{\pi/2}$（振荡积分）。从 $a$ 到 $\infty$ 对 $e^{-iv^2/(2\theta)}$ 作一次分部积分，得到
$$\left|\int_a^\infty e^{-iv^2/(2\theta)}\,dv\right|\le 2\theta/a.$$
于是 $|K_*(\theta)-1|\le4\sqrt\theta/(a\sqrt{2\pi})$。对 $0<\theta\le0.01$，有 $|F(\theta)|<1.4$，该段总误差 $<0.014$。对 $3.14\le\theta\le\pi$，$|F(\theta)|<1$，故误差 $<0.002$。合计舍端点误差 $<0.016$。

### 被积函数总变差与中点法误差

由可微的上限公式以及绝对值估计，
$$|K_*'(\theta)|=a(2\pi)^{-1/2}\theta^{-3/2},\quad |K_*(\theta)|\le 2a/\sqrt{2\pi\theta}.$$
因此
$$
\int_{.01}^{3.14}|F'(\theta)|d\theta
\le \frac{20a}{\sqrt{2\pi}}+\frac{8a\sqrt{3.14}}{\sqrt{2\pi}}
<8.
$$
分成 $n=2048$ 个等长区间，步长 $s=3.13/2048$。任一小区间 $I$ 内 $|F(t)-F(\mathrm{mid}\ I)|\le\int_I|F'(v)|dv$。对小区间积分并相加，严格中点求积误差≤$8s=313/25600$；不依赖数值求积收敛观察。

### 每个中点的严格区间计算

若 $x=a^2/(2\theta)$，则
$$
P(x)=\int_0^1 e^{-ixt^2}dt
=\sum_{m=0}^{120}\frac{(-ix)^m}{m!(2m+1)}+\mathcal E,
\quad |\mathcal E|\le\frac{x^{121}}{121!}.
$$
中点上 $0<x<14$，且整数比较 $14^{121}10^{50}<121!$，故余项小于 $10^{-50}$。同理使用 $e^{2i\theta}$ 的120阶 Taylor 展开（$2\theta<7$），严格余项小于 $10^{-50}$。写 $P=R+iJ$、$e^{2i\theta}=C+iT$，则
$$
F(\theta)=\frac{a}{\sqrt{\pi\theta}}\big[(R-J)C+(R+J)T\big].
$$

核心算术程序为整数区间类（端点为 $10^{-50}$ 的整数倍，每次加乘除或平方根向外舍入）。平方根使用整数 isqrt；$\pi$ 由 Machin 恒等式 $16\arctan(1/5)-4\arctan(1/239)$ 的有理交错级数包夹。上述余项向两个实坐标各追加一个最小单位，故每个中点值、合计乘步长与最终结果均为严格包含区间。代码中没有任何浮点计算。运行：
$$\texttt{python finite-fresnel-certificate.py}$$
产生保存的 finite-fresnel-certificate.txt，核心输出：
- 中点和：$[0.3358474039757871782898554,\ 0.3358474039757871782898555]$；
- 总变差、端点和光滑化修正全部加入后，
$$
\boxed{\ell_2\in[-0.117888342831389038,\,-0.095918755037919729]}.
\tag{3}
$$
这一数值精度下较宽的最终区间来自明确的解析误差，**不是**声称积分具有18位准确小数。

## 3. 从一个 Fourier 系数推出完整有限 $A_D(D-2)$

### 明确的光滑导数上界

由于 $U_h'$ 是总变差 $1/h$ 的有符号测度，$0\le k\le6$ 可把 $\rho_\varepsilon$ 的每个微分分配给一个不同的 $U_h$，从而
$$\|\rho_\varepsilon^{(k)}\|_1\le h^{-k},\quad \|b^{(k)}\|_1\le 2a h^{-k},\quad \|W_0^{(k)}\|_\infty\le h^{-k}.$$
对任意 $C_c^\infty$ 的 $f$，分别用无分部与两次分部积分，
$$\int_{\mathbb R}|\check f(u)|du\le (\|f\|_1+\|f''\|_1)/\pi.$$
取 $f=b^{(2j)}$、$j=0,1,2$，因 $u^{2j}\check b(u)=(-1)^j\check{b^{(2j)}}(u)$ 且导数可由绝对可积支配进入积分，
$$\|K^{(j)}\|_\infty\le 2^{-j}\frac{2a}{\pi}(h^{-2j}+h^{-2j-2})\le h^{-2j-2}.$$
用乘积规则，$h\le1/2$ 时每个实代表的 $|[W_0(1-K)]''|\le4h^{-6}$。任一角度至多两个非零别名，所以
$$\|L''\|_\infty\le8h^{-6}=8(7000)^6<10^{24}=:M.$$
Cardinal 与 $W_0$ 非负给 $\|L\|_\infty\le1+h^{-2}$。两次 Fourier 分部得到 $|\ell_j|\le M/j^2$ ($j\ne0$)。因此
$$\sum_j|\ell_j|\le1+h^{-2}+4M<5M,\qquad
\sum_{|j|>J}|\ell_j|\le 2M/J .\tag{4}$$
这虽保守但完全显式。

### 有限模数下的真权重，而非随机模型

固定任意 $Y\ge3$，$D=\prod_{p\le Y}p$，令 $r=D-2$（合法偶剩余类），
$$S_D(t)=\prod_{p\mid D}\left(1+c_p(t)/(p-1)^2\right),\quad A_D(r)=\sum_{j\in\mathbb Z}\ell_j S_D(r+j).$$
这个 Fourier/有限 Ramanujan 展开由有限分母求和与绝对收敛 Fourier 展开交换合法。对奇 $t$，$S_D(t)=0$；对偶 $t$，
$$0\le \frac{S_D(t)}{S_D(0)}=\prod_{\substack{3\le p\le Y\\p\nmid t}}\frac{p-2}{p-1}\le1.$$
若 $t$ 为非零偶数，则
$$
\begin{aligned}
\frac{S_D(t)}{S_D(0)}
&=\prod_{3\le p\le Y}\frac{p-2}{p-1}
 \prod_{\substack{3\le p\le Y\\p\mid t}}\frac{p-1}{p-2}\\
&\le \prod_{3\le p\le Y}(1-1/p)|t|
 =\frac{2|t|}{S_D(0)}
 \le\frac{2|t|}{\log Y}.
\end{aligned}
$$
最后使用 $S_D(0)=\prod_{p\le Y}(1-1/p)^{-1}\ge\sum_{n\le Y}1/n\ge\log Y$，无须有效 Mertens。中间因子 $(p-1)/(p-2)\le p$，乘积不超过 $|t|$。对奇 $t$ 的同一上界自动成立。

令 $J=10^{28}$，保留 $j=2$ 唯一 $t=j-2=0$ 的贡献。其他 $|j|\le J$ 满足 $|t|\le2J$，其绝对总贡献由上界与 (4) 控制。
$$
\frac{A_D(D-2)}{S_D(0)}
\le \ell_2+ \frac{4J(5M)}{\log Y}+\frac{2M}{J}.
$$

现在取**明确整数** $Y=2^{10^{60}}$，$\log Y>10^{60}/2$。这不要求生成 $Y$ 的展开，更不要求枚举其全部素数。实际程序用整数、有理数检查：
$$
4J(5M)/(10^{60}/2)=1/2500000,\qquad 2M/J=1/5000,
$$
故将 (3) 的上界代入后
$$
\boxed{A_D(D-2)/S_D(0)<-0.095718355037919729<-0.08}.
$$
这已经是完整无穷 Fourier 级数对应的**一个具体、有限、合法** AP 系数负值证书；不取 $Y\to\infty$，不使用支配收敛，不使用数值 FFT。其 $S_D(0)>0$ 由有限正欧拉乘积直接给出。

## 4. 证据边界

- 窗函数满足原临界窗定理的所有 $W_0,b$ 条件。模数定义为一个虽不可实际枚举却数学上完全明确的有限整数，剩余类 $D-2$ 明确。
- 以上证书的阈值比实际需要大得多；**不是**声称负尾第一次出现的 primorial 需要如此大。另有原报告的浮点 FFT（例如另一合法窗上 $Y=31,61,\ldots$ 的负值），只能作为不同窗/较小规模的数值探索，不等同这一严格证书。
- 独立证明从 $\ell_2$ 积分严格符号与有限 $S_D$ 权重建立 $A_D$ 负值。若把它接到已审的 AP 谱平均定理，可得到该固定算术进程的真实临界窗谱负平均；本附加证书本身未重新核验 U16 和谱变换，也不建立真实 Goldbach 负值。
- 无 Lean 形式化的实分析闭包声明：这份代码是整数区间验证且每项误差有显式数学证明；没有声称 Lean 已形式验证 Fresnel 恒等式、Fourier 分部或全部代码。 

