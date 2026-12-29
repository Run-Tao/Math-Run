# 全部独立 Farey 频率的真实素数最优拟合：GRH 下的精确主阶与无条件偏差项

这是标准 Farey 间隔、主特征/非主特征正交和 GRH 素数计数误差的推论；不主张文献优先权。它比上一稿 Ramanujan 拟合允许更多自由度，但不覆盖局部偏移频率、加性两素数相消或任意非线性拟合。

## 定理

令 N→∞ 为整数，I=(N/2,N]∩Z，X=|I|；v(n)=log n 若 n 为素数，否则为0。固定 0<θ<1/2，Q=⌊N^θ⌋，F_Q 为模1的所有不同既约有理数 a/q、q≤Q（q=1 取0）。设
$$
L_Q(N)=\inf_{(u_\xi)\in\mathbb C^{F_Q}}
  \sum_{n\in I}\left|v(n)-\sum_{\xi\in F_Q}u_\xi e(n\xi)\right|^2,
\qquad e(t)=e^{2\pi i t}.
$$

在 Dirichlet L-函数的广义 Riemann 假设下，
$$
\boxed{L_Q(N)=(1-\theta+o(1))X\log N.}
$$
每个 a/q 的系数独立可选，包括非主特征方向。没有奇数输入限制。将 v 换为 Λ 时也得同一渐近。更精确地，以下无条件等式给出非主特征究竟能多吸收多少能量。

## 1. 整体 Gram 的双边算子界

令 A_{n,ξ}=e(nξ)，G=A* A，B=A* v。X 个连续整数之和给 G 的对角元 X。不同既约频率在实圆上相距至少 Q^{-2}；每个非对角元模 ≤min(X,1/(2‖ξ−ξ'‖))。给定 ξ，对距离按 Q^{-2} 分箱，每箱两侧至多常数个点。Hermitian 矩阵的绝对行和界给
$$
\|G-X\mathbf1\|_{op}\ll Q^2\log(2Q)=o(X).
$$
所以对 N 充分大，G 正定，最优系数 u=G^{-1}B，残差是
$$
L_Q(N)=D-B^*G^{-1}B=D-\frac{\|B\|^2}{X}
 +O\left(\frac{Q^2\log(2Q)}{X^2}\|B\|^2\right),\quad
D=\sum_{n\in I}v(n)^2.
$$
无条件 ‖B‖²≤‖G‖ D=O(X²log N)，故这里的误差确实是 o(Xlog N)，即使不知道任何非主特征估计。

## 2. GRH 条件足够：按特征作 Parseval 而非逐剩余类剥离

记 T=Σ_{p∈I}log p~X，D~Xlog N（PNT），H_Q=Σ_{q≤Q}μ²(q)/φ(q)=log Q+O(1)。后一个常数为1，可将 Dirichlet 生成函数写成 ζ(1+s) 乘 ∏_p(1−p^{-1-s})(1+p^{-s}/(p−1))；乘积对应在 Re s>−1/2 绝对收敛的系数级数，在 s=0 值为1。与调和和卷积即得所述 O(1)。

取 q≤Q<N/2。I 中素数均不整除 q，令 T_χ=Σ_{p∈I}χ(p)log p，Λ 对应的 Ψ_χ=Σ_{n∈I}χ(n)Λ(n)。标准 GRH 显式公式给对 primitive 非主 χ、导体 d≤Q，|Ψ_χ|≪√N log²(Nd)（对区间两端应用估计再相减）；所有素数幂 k≥2 的总 Λ 权 ≪√N，或粗估 ≪√Nlog² N，故换成 T_χ 同样成立。对模 q 的不本原 χ，I 中每个素数均 >q，故它与所诱导 primitive χ^* 的 T 完全相等。此处 GRH 施于**所有非主 primitive Dirichlet L-函数**，单独 ζ 的 RH 不足。主特征我们用精确 T，不需要 GRH 才知道 T~X。

令 E_q(r)=Σ_{p∈I,p≡r(q)}log p −T/φ(q)（当 (r,q)=1），其他剩余类令 E_q(r)=0。乘法角色正交给
$$
\sum_{r\bmod q}|E_q(r)|^2=
\phi(q)^{-1}\sum_{\chi\ne\chi_0}|T_\chi|^2
\ll N\log^4 N.
$$
对 E_q 再按模 q 加法 Parseval，
$$
\sum_{a\bmod q}\left|\sum_r E_q(r)e(-ar/q)\right|^2
\ll qN\log^4N.
$$
只保留既约 a 不会增大这个误差能量。全部 q≤Q 的合计 ≤O(NQ²log⁴N)=o(X²log N)（固定 θ<1/2）。每个实际 Farey 系数 b(a/q)=Σ_{p∈I}log p e(-ap/q) 的主项为 T μ(q)/φ(q)。下节还证明对每个 q，主项和偏差向量精确正交。故
$$
\|B\|^2=T^2 H_Q+O(NQ^2\log^4N)
           =(\theta+o(1))X^2\log N.
$$
代入第1节即得条件定理。若硬用逐剩余类的点态 sqrt N 界，再粗乘一个 q，会无谓丢额外的 q；此处正交避免该损失。

GRH 的经典输入可核对 [Montgomery–Vaughan, Multiplicative Number Theory I, 13.5–13.8](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf)，由截到高度约 x 的 primitive Dirichlet L 显式公式、每单位高度零点计数 O(log(d(|t|+2)))、β=1/2 得平方根和两个对数。

**Λ 换回纯素数不会偷换精度。** 在 I 上 Λ−v 非零点只有高次素数幂，∑_{n∈I}|Λ(n)−v(n)|²≪√N log N：平方项用 PNT 的 Σ_{p≤√N}(log p)²≪√Nlog N，更高幂总 ≪N^{1/3} log³N。对任何线性子空间 U，|dist(Λ,U)−dist(v,U)|≤‖Λ−v‖₂；且两个距离都 O(√(NlogN))。因此两个最优平方残差只差 O(N^{3/4}log N)=o(Xlog N)，不需为 Λ 单独重复角色分解。这个误差估计是拟合残差非负尺度的比较，不直接是某个 Goldbach 系数之差。

## 3. 非主特征加成的精确无条件等式

记 τ_q(χ)=Σ_{r mod q}χ(r)e(r/q)。对 a 既约，乘法角色正交展开 b(a/q) 后，按 a∈(Z/qZ)^* 作 Parseval 得
$$
\sum_{a\bmod^*q}|b(a/q)|^2
=\phi(q)^{-1}\sum_{\chi\bmod q}|\tau_q(\chi)|^2|T_\chi|^2.
$$
主特征 τ_q(χ₀)=μ(q)、T_χ₀=T，故主能量完全分离，不与非主项产生交叉。对于 primitive χ^* 导体 d|q、m=q/d，诱导角色的 Gauss 模方满足
$$
|\tau_q(\chi)|^2=d\,\mu^2(m)\,\mathbf1_{(m,d)=1}.
$$
证明：在全 a mod q 的 Σ χ^*(a)e(a/q) 中插入 (a,m)=1 的 Möbius 去除；a=kb（k|m）且 (k,d)=1 时，b 的完整和长 d·m/k，沿 d 分组后指数的几何和仅在 m=k 时非零。剩下 μ(m)χ^*(m)τ_d(χ^*)，primitive Gauss 模为√d；(m,d)>1 或 μ(m)=0 时自动为0。包括 d=1 时就是主特征。由于 I 里的 p>q，诱导 χ 的 T 与 χ^* 的 T 精确相等。

定义
$$
\begin{aligned}
H_d(Y)&=\sum_{m≤Y,(m,d)=1}\frac{\mu^2(m)}{\phi(m)},\\
\mathcal E_Q(N)&=\sum_{1<d≤Q}\frac d{\phi(d)}H_d(Q/d)
 \sum_{\chi\bmod d}^{*}|T_\chi|^2.
\end{aligned}
$$
从上一式无损求和得 **精确** ‖B‖²=T²H_Q+𝓔_Q(N)。所有 primitive 非主方向都纳入，𝓔≥0。代回正交 Gram 的无条件误差：
$$
\boxed{\frac{L_Q(N)}{X\log N}
=1-\theta-\frac{\mathcal E_Q(N)}{X^2\log N}+o(1).}
$$
故无条件的 1−θ 渐近等价于 𝓔_Q=o(X²log N)，并非仅因 PNT 就自动成立。它总给 L_Q≤(1−θ+o)XlogN 的**上界**。在上一稿共同 Ramanujan 系数空间中不含这些非主方向，所以在那里无条件的 1−θ 结论没有矛盾。

## 4. 无条件版实际缺少什么、不应用大筛误差伪装成已证定理

对 Y≥1，将 μ²(m)/φ(m) 的调和和按 gcd(m,d) 分组，得到
$$
H_1(Y)\le H_d(Y)\sum_{k|d}\frac{\mu^2(k)}{\phi(k)}
=\frac d{\phi(d)}H_d(Y).
$$
若另有固定 0<η<θ、某些增长的 N 及 primitive 非主 χ，d≤N^η 且 |T_χ|≥ε X（任取固定 ε>0），这个**单一非主角色**就产生
$$
\frac{\mathcal E_Q(N)}{X^2\log N}
≥\epsilon^2(\theta-\eta+o(1)).
$$
因此所期望的无条件渐近必然蕴含
$$
\max_{1<d≤N^\eta,\,\chi\bmod d\ {\rm primitive}}\big|T_\chi\big|=o(N)
\qquad(\text{每个固定 }\eta<\theta).
$$
这类统一幂次模数偏差排除远强于只在 log^A N 范围的 Siegel–Walfisz 结论。标准 B-V 控制平均剩余类误差，BDH 通常给非加权平方和的 N²log^{-A} 余项；直接乘 q 再用加法 Parseval 不能得到所需结果。举例说，**假使**一个小于 N^η 的导体出现持续的 Θ(N) 角色偏差（如可能的异常实零点所提示的机制），上面等式就会改变领先比例。本稿既没有证实这类偏差存在，也没有证明异常零点必产生所需数量级的偏差。无条件版不能把这种情况无声排除；即使逐角色都有 o(N) 也不自动保证总能量小。

作为较弱但已知的真无条件下界，可使用 [Ramaré, Restriction theory in the primes, Theorem 10.5](https://ramare-olivier.github.io/Maths/RestrictionTheory-IJM-06.pdf#page=21)：长度 X 的任意素数区间上、圆距 ≥δ 的频率集合, 其采样能量 ≤280(X+δ^{-1})log(2|F|)D/log X。这里 δ=Q^{-2}、|F_Q|≤Q²。结合 Gram 上述反演，
$$
L_Q/(X\log N)≥1-560\theta-o(1).
$$
只有 θ<1/560 时才给出严格正的残差比例，很弱，不能代替 θ=1/6 时的主阶结论。不通过改常数掩盖缺失统计。本稿不主张所有可能的无条件途径都已穷尽。

## 5. 与原 Goldbach 任务的关系

Euler 探针将奇滞后谱等价地映射到真实素数权。如果在最大允许的 q≤N^θ 上采用所有独立 Farey 频率而非固定 Ramanujan 限系数，则在 GRH 下仍留下约 1−θ 个单位比例的全局 L² 能量。该结果不能直接覆盖频率 a/q+β（随 β 选择系数或连续频带）上的局部模型。它没有证明小弧有号量不能小，也没有证明其可以显著为正；从绝对全局拟合误差到单个目标偶数的有号下界仍缺一个双线性配对信息。

复现脚本分两种：选择 X 是 lcm(1,…,Q) 倍数时全 Farey Gram **精确**为 X I，此时利用 Möbius/Ramanujan 计数计算投影能量，真实 log p 用整数向外取整区间，不近似求解；另外用浮点数几何 Gram 和复正规方程检验普通区间，清楚标为数值检查而非区间证明。
