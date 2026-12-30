# 一个光滑长变量和两个有系数的变量

2026-12-30 · **UNVERIFIED**。方法对照 [Runbo Li，Hexagon 2612.01824v1，命题 8.8 与引理 13.1(h)](https://hexagonmath.org/pdf/2612.01824v1#page=17)，那里取固定余数。以下为移动余数重新给出估计。谱输入为[本轮 (7.1)](moments.md)和[第六轮 S3 的变换](../round06/spectral.md)。

## 1. 命题 H7

$K L M\asymp x$，指数依次为 $\kappa,\lambda,w$，$Q=x^\theta$，$a=x^{1+o(1)}$ 为正整数。令 $u_k,v_l,\gamma_q$ 模至多 1，$k\sim K,l\sim L,q\sim Q$，要求 $(k,a)=(q,a)=1$。$g$ 是固定正紧区间上的光滑函数，允许每个固定阶的导数均为 $x^{o(1)}$。若
$$
 .17\le\kappa\le.25,\qquad w\ge.36,\qquad
 \theta\le.527,\qquad \lambda\ge.08,
$$
则对某个绝对 $\delta>0$，
$$
 \left|\sum_{q,k,l}\gamma_q u_k v_l\sum_m g(m/M)
 \left(1_{klm\equiv a\bmod q}-\frac{1_{(klm,q)=1}}{\phi(q)}\right)\right|
 \ll x^{1-\delta}.\tag{H7}
$$
这里可以把固定正余量内的微小扰动吸收掉。$\lambda$ 没有上限条件。各变量间除所写的条件外权须分离。

## 2. 先在光滑块上完成

当 $(kl,q)>1$ 时两项都为零。对 $m$ 作 Poisson，零频是 $M\widehat g(0)/q$。单位平均的同一零频精确相等，其非零频用对 $m$ 的互素容斥，按每个 $d\mid q$ 的整数区间计数或 Euler 求和，误差至多 $x^{o(1)}/q$。按 $q,k,l$ 相加只需 $x^{1-w+o(1)}$。

令 $\xi>0$ 任意小，$H=x^\xi Q/M$。若 $H<1$ 则非零频任意幂小。否则只需考虑 $1\le|h|\le H$，剩余尾部由分部积分任意次节省。将 $Q/q$ 和 $\widehat g(hM/q)$ 按 $h/H$ 作光滑 Fourier 分离，损失 $x^{O(\xi)+o(1)}$，亦可在 $\asymp Q/M$ 的频率尺度上分二进以消去这项损失。于是非零频至多为该损失乘
$$
 \frac M Q (QL)^{1/2}\mathscr W^{1/2},\qquad
 \mathscr W=\sum_{(c,d)=1}g_1(c/Q)g_2(d/L)
 \left|\sum_{(k,c)=1}u_k\sum_{1\le|h|\le H}
   \eta_h e(ah\overline{dk}/c)\right|^2 .
$$
这是对 $q,l$ 用 Cauchy 再用固定非负光滑上界延拓，$|\eta_h|\le1$。目标为 $\mathscr W/(QLK^2)$ 有固定幂节省。$H/K\ll x^{-.003+\xi+o(1)}$。对角 $h_1k_2=h_2k_1$ 按除数重数至多 $O(x^{o(1)}QLHK)$，足够。

## 3. 短边长度不一定等于层的平方根

非对角令 $z=k_1k_2,\ y=|h_1k_2-h_2k_1|\sim Y$，分开符号，$V\asymp K^2$。这里 $(a,z)=1$。按[第六轮分散稿 (9)](../round06/transfer.md)取 $f=1$，合并的系数满足
$$
 \|b\|_2^2\ll x^{o(1)}H K Y,\qquad
 Y\ll x^\xi Y_0,\quad Y_0=KQ/M,\quad Y_0\ll V .
$$
同一计数允许 $k_1,k_2$ 不互素。

对 $d$ 作 Poisson 得 $L/c$ 乘 $S(j,\pm ay\bar z;c)$，权含 $\widehat g_2(jL/c)$。零频的 Ramanujan 和按 $\sum_{c\asymp Q}(ay,c)\ll Q\tau(ay)$ 估计，至多 $x^{o(1)}L\sqrt{YV}\|b\|_2$。因 $Y\ll HK$，这至多 $x^{o(1)}L K^2 H^{3/2} K^{1/2}$。除以目标后指数为 $\tfrac32(\theta-w)+\tfrac12\kappa-\theta+O(\xi)+o(1)\le-.151+O(\xi)+o(1)$。

非零频写 $|j|\sim J\le x^\xi J_0,\ J_0=Q/L$；若该截断不含正整数，只有前述零频。此处不能固定取 $J_0=K$。相应的 Kuznetsov 参数满足
$$
 X^2=\frac{Q^2 V}{a J Y}\asymp x^{o(1)}\frac{J_0}{J}\frac{Y_0}{Y}.
$$
和第六轮 S3 一样用 Fricke 矩阵及 Fourier 分离。具体把 $c/Q$ 用
$X\zeta,j/J,y/Y,z/V$ 表出，其中 $\zeta=4\pi\sqrt{a|j|y}/(c\sqrt z)$。权 $\widehat g_2$ 的自变量是 $(j/J)(J/J_0)/(c/Q)$，其尺度导数一致有界。谱变换保留 $1+X^T$，共同因子为 $L\sqrt V$。对 $a$ 用第六轮谱稿 (5) 分离，再对短边取 (7.1)，另一边取 (LS)，每一段至多
$$
 x^{O(\xi)+o(1)}L V\sqrt{J\,\mathcal H}
 (1+X^T)\|b\|_2,\qquad
 \mathcal H=a^{T/3}(1+\sqrt a/V)^{2/3}(1+J_0^3/V)^{1/3}.
$$
此处 $J^3/V$ 到 $J_0^3/V$ 允许 $x^{O(\xi)}$ 损失。合并时
$\sqrt{JY}(1+X^T)\ll x^{O(\xi)+o(1)}\sqrt{J_0Y_0}$，所以总计至多
$x^{O(\xi)+o(1)}\sqrt{QL}\,K^2 HK\sqrt{\mathcal H}$。

相对目标 $QLK^2$ 的平方指数为
$$
 \begin{aligned}
 4\kappa+\lambda+\theta-2+\sigma_3,\qquad
 \sigma_3&=\tfrac7{96}+\tfrac23(1/2-2\kappa)_+
            +(\theta-\lambda-2\kappa/3)_+ .
 \end{aligned}
$$
用 $\kappa\le.25$ 和 $\lambda=1-w-\kappa+o(1)$，该指数至多为下列两式之大，加 $o(1)$，
$$
 \tfrac53\kappa+\theta+\tfrac{13}{32}-1-w,\qquad
 2\kappa+2\theta+\tfrac{13}{32}-2.
$$
第一式小于 $-.010$，第二式小于 $-.039$。取足够小的 $\xi$ 即得 (H7)。这里 $x^{O(\xi)+o(1)}$ 中的 $O$ 只来自固定阶分离或谱界；需要更高阶的截断误差可先固定 $\xi$ 再逐次取足。

**边界检查。** 若只用第六轮的 $\sigma(\kappa)$，在 $(\kappa,\lambda,w,\theta)=(.25,.39,.36,.526)$ 得 $1+.39+.526+7/64>2$。六次矩的 $\sigma_3$ 在此处为 $7/96$，可用。该例只否定那条充分条件能涵盖整盒的说法。
