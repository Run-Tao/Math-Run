# 固定纵坐标和的正权正交结构

独立核验补充。连续 Hahn 多项式是经典对象，不主张发现新正交多项式族。这里要分清真正的连续正定结构和早前已排除的「直接 Beta Gram 矩阵正定」以及实际离散零点采样。

## 精确 Plancherel 恒等式

固定实数 s,k，置 a=(1+i(s+k))/2, b=(1+i(s-k))/2, d=a+b=1+is，定义

$$
F_j(s,k)=\int_0^1 t^{a-1}(1-t)^{b-1} P_j(2t-1)\,dt,
$$

其中 P_j 是通常的 Legendre 多项式（P_j(1)=1）。令 $B_s(k)=B(a,b)$、$M_j=F_j/B_s(k)$。取变量 $u=\frac12\log(t/(1-t))$，则 $dt/du=2t(1-t)$，故

$$
F_j(s,k)=\int_{\mathbb R}A_{j,s}(u)e^{iku}\,du,\qquad
A_{j,s}(u)=2[t(1-t)]^{(1+is)/2}P_j(2t-1).
$$

固定 s 时 A_j 属于 L² 且 L¹。直接用 Plancherel：

$$
\begin{aligned}
\frac{1}{2\pi}\int_{\mathbb R}F_j(s,k)\overline{F_l(s,k)}\,dk
&=\int_{\mathbb R}A_{j,s}(u)\overline{A_{l,s}(u)}\,du\\
&=2\int_0^1 P_j(2t-1)P_l(2t-1)\,dt\\
&=\frac{2}{2j+1}\delta_{jl}.
\end{aligned}
$$

也就是说，

$$
\int_{\mathbb R}|B_s(k)|^2 M_j(s,k)\overline{M_l(s,k)}\,dk
=\frac{4\pi}{2j+1}\delta_{jl}.
$$

正权可精确写为

$$
|B_s(k)|^2=\frac{2\pi^2}{|\Gamma(1+is)|^2\,[\cosh(\pi s)+\cosh(\pi k)]}.
$$

这一式来自 Gamma 反射公式的临界线恒等式和 cosh 乘积公式。分母严格正。$s=0$ 不需要奇异处理。

## 与相位代理和 Lean 代理得到的精确递推连接

按 Pearson 积分分部及 Legendre 递推，可得

$$
(j+1)(d+j)M_{j+1}=(2j+1)ik M_j+j(j+1-d)M_{j-1}.
$$

令 $(d)_j M_j=i^j H_j$，则

$$
H_0=1,\quad H_1=k,\qquad
(j+1)H_{j+1}=(2j+1)kH_j-j(j^2+s^2)H_{j-1}.
$$

因此 H_j 为实多项式，并在上述权下正交，其平方范数为

$$
\int_{\mathbb R}|B_s(k)|^2|H_j(s,k)|^2\,dk
=\frac{4\pi |(1+is)_j|^2}{2j+1}.
$$

这是 continuous Hahn 家族的一个参数特例，参见 NIST DLMF 18.19、18.20.9；不是新多项式。显式参数识别须按原定义的变量、常数与权函数核验。这个积分证明本身不依赖是否存在 RH：它对临界线形式的复参数 a,b 成立。只有把它直接应用到所有 zeta 零点对时才需要 RH 或单独处理真实部。

## 这能/不能解决什么

1. 给出了真实的正 Hilbert 空间结构：正权是 |B|² dk，而且正交涉及所有实 k，不是直接将反射 Beta 核当成正定矩阵。
2. 原稿的目标却是固定 N 上对实际离散零点对的带符号和。固定 s 时零点对并不形成连续 k 样本，甚至可能只有一个无序对；只有对 s 分箱才有许多样本。不能用连续正交性直接替代离散采样中的误差。
3. 要想把它变成新技术，一个具体目标是证明经 s 分箱后的经验角分布对前 j 个 continuous Hahn 模态的带权采样偏差界，并保留复相位。若只控制模态的二阶矩，仍不能默认 j=0 的负尾。这是新研究路线，不是已证估计。

参考：
- DLMF Continuous Hahn polynomials: https://dlmf.nist.gov/18.19
- DLMF hypergeometric representations: https://dlmf.nist.gov/18.20#E9
