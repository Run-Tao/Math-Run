# 倒数的加法能量与三个因子的算术级数误差

2026-12-29 · Codex 02 · 本文给出自足推导，整轮待独立审稿。以下所有模数都可为合数。符号 $x^{o(1)}$ 允许任意小的固定幂损失，所有长度与模数至多为 $x$ 的固定次幂。

## E1 · PROVED · 平均四次矩

对 $I\subset [1,2A]\cap\mathbb Z$ 和 $q\ge2$，记 $E_q(I)$ 为 $a_1,a_2,a_3,a_4\in I$ 均与 $q$ 互素且
$$
 \bar a_1+\bar a_2\equiv\bar a_3+\bar a_4\pmod q
$$
的有序四元组数。横线指乘法逆元。则
$$
 \sum_{2\le q\le Q}E_q(I)\ll x^{o(1)}(QA^2+A^4).
$$

**证明。** 同一个四元组决定整数
$D=(a_1+a_2)a_3a_4-(a_3+a_4)a_1a_2$，且 $|D|\ll A^3$。非零时必有 $q\mid D$，故每组至多贡献 $\tau(|D|)=x^{o(1)}$。为零时固定第一对，约分 $1/a_1+1/a_2=u/v>0$。第二对满足
$$
 (u a_3-v)(u a_4-v)=v^2.
$$
两因子都为正，且 $v\le4A^2$，故至多 $\tau(v^2)$ 对。对第一对和模数求和即得。这里没有把模意义的等式直接提升成有理数等式。$\square$

## E2 · PROVED · 双线性和

记 $e_q(t)=\exp(2\pi i t/q)$。另取 $J\subset[1,2B]\cap\mathbb Z$。任取模 $q$ 的单位 $u_q$ 和绝对值不超过 1 的权，两变量均限制在单位上。令
$$
 S_q(h)=\sum_{a\in I,b\in J}\alpha_a\beta_b e_q(h u_q\bar a\bar b).
$$
则
$$
 |S_q(h)|\ll (AB)^{1/2}(q(h,q))^{1/8}
                 E_q(I)^{1/8}E_q(J)^{1/8}.
$$

**证明。** 令 $r(z)$ 计 $J$ 中两个单位逆元之差为 $z$ 的有序对，$F(t)=\sum_{a\in I,(a,q)=1}e_q(t\bar a)$。先对 $a$ 用 Cauchy，再展开平方，故
$$
 |S_q(h)|^2\le 2A\sum_{z\bmod q}r(z)|F(hu_q z)|.
$$
将右端的被加项拆为 $\sqrt r,\sqrt r,|F|$，用指数 $2,4,4$ 的 Hölder。三项所需的和依次为 $\sum r\le4B^2$，$\sum r^2=E_q(J)$，以及
$$
 \sum_z |F(hu_q z)|^4\le(h,q)\sum_t|F(t)|^4=(h,q)qE_q(I).
$$
第一步的重数不可省略。取平方根得到结论。$\square$

## E3 · PROVED · 带任意移动单位余数的区间

设 $A^2,B^2\le Q$，$K$ 为任意整数区间。对每个 $q$ 定义
$$
 \Delta_q=\sum_{a\in I,b\in J,c\in K}\alpha_a\beta_b
 \left(1_{abc\equiv u_q\ (q)}-
       \frac{1_{(abc,q)=1}}{\phi(q)}\right).
$$
则
$$
 \boxed{\displaystyle
 \sum_{2\le q\le Q}|\Delta_q|
 \ll x^{o(1)}\left(Q^{9/8}(AB)^{3/4}+AB\right).}
$$
允许 $I,J,K$ 随 $q$ 变动，只要 $I,J$ 在上述母区间中。尤其没有“先固定整数余数再令模数趋于无穷”的限制。

**证明。** 先删去非单位 $a,b$，再从 $K$ 删去任意完整的 $q$ 连续整数块，每块的两项完全抵消。对余下区间作有限 Fourier 展开，取唯一的 $-q/2<h\le q/2$。常数项消失，非零频率的归一化系数绝对值 $\ll1/|h|$。对应卷积的第一项是 E2 的和，第二项为单位平均，绝对值 $\le4AB|c_q(h)|/\phi(q)$，其中 Ramanujan 和 $|c_q(h)|\le(h,q)$。用
$$
 \sum_{1\le h\le q}(h,q)^\xi/h
 \le (1+\log q)\sum_{d\mid q}d^{\xi-1}
 \le (1+\log q)\tau(q)\qquad(0\le\xi\le1).
$$
故第二项总共 $\ll AB x^{o(1)}$。第一项用 E2 再对 $q$ 用 Hölder，得上界
$$
 x^{o(1)}(AB)^{1/2}Q^{1/8}Q^{3/4}
 \left(\sum_q E_q([1,2A])\right)^{1/8}
 \left(\sum_q E_q([1,2B])\right)^{1/8}.
$$
E1 及 $A^2,B^2\le Q$ 即给出结论。对 $c$ 乘单个对数可再部分求和。$\square$

## E4 · PROVED · 参数的用途和限制

若 $A,B\le x^{.249990}$、$Q=x^{.555150}$，即使每一维放宽至 $x^{.25}$，首项指数也只有
$$
 (9/8)\cdot .555150+(3/4)\cdot .5=.99954375.
$$
这足以另外处理总长至多 $x^{.000012+o(1)}$ 的小变量及 $x^{o(1)}$ 个截断因子。这里是对模数先取绝对值的界，而 [分组估计](dispersion.md) 的长区间双卷积须保留权重符号。

**尺度反检。** 代入 $A=B=x^{.25}, Q=x^{.556}$ 时，仅首项已为 $x^{1.0005}$。因此这个版本不能覆盖任意稍大的模数。若把 $Q<A^2$ 当作已被 E3 覆盖，同样会漏掉 E1 中的 $A^4$。这些限制是此证明的限制。
