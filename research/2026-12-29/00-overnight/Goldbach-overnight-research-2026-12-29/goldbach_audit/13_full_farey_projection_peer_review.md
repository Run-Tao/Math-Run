# 第十轮独立审稿：全部独立 Farey 频率投影与非主特征能量

2026-12-29。审核 full-farey-projection.md。GRH 下的首阶与无条件的精确能量分解均通过；无条件首阶**未证明**。此处为拟合平方误差而非目标偶数 Goldbach 的有符号卷积。无新颖性或发表优先权宣称。

## 1. Gram、主振幅与平方能量

令 $I=(N/2,N]\cap\mathbb Z$，$X=|I|$，$Q=\lfloor N^\theta\rfloor,\ 0<\theta<1/2$ 固定。$F_Q$ 是圆 $\mathbb R/\mathbb Z$ 上各不相同的既约 a/q（q≤Q，含 0/1），$v(n)=1_{n\ {\rm prime}}\log n$。设计矩阵 $A_{n,\xi}=e(n\xi)$，$G=A^*A$，$B=A^*v$，$D=\|v\|²$。不同频率的**圆距离**≥$Q^{-2}$。连续 X 个整数的几何和对非对角元素至多 $\min(X,(2\|\xi-\xi'\|)^{-1})$；按 $Q^{-2}$ 距离分箱，各方向每箱 O(1) 个点。故最大绝对行和 $O(Q^2\log(2Q))=o(X)$（固定 θ<1/2）。Hermitian G 于是可逆，$\|G-XI_{\rm id}\|_{op}\ll Q²\log Q$（$I_{\rm id}$ 指单位阵而非全1阵）。真正最小平方残差
$$
L_Q=D-B^*G^{-1}B
=D-\frac{\|B\|²}X+O\!\left(\frac{Q²\log(2Q)}{X²}\|B\|²\right).
$$
无需 GRH 即有 $\|B\|²\le\|A\|² D=\|G\|D\ll X²\log N$，因普通 PNT $D\sim X\log N$；因此余项 $o(X\log N)$ 在任何允许的 B 向量实际值上都成立。$\xi=a/q$ 系数的正确定义是 $b(a/q)=\sum_{p\in I}\log p\,e(-ap/q)$，差分符号按共轭 A*；最终能量不受共轭影响。

$T=\sum_{p\in I}\log p\sim X$。q≤Q 的所有 p∈I >q，因此均与 q 互素，常值的主单位类分布 $T/\varphi(q)$ 在 a 既约方向的振幅恰 $T\mu(q)/\varphi(q)$（不是 T μ(q)/q）。q=1 主频 0 给 T。总主能量 $T²H_Q$，$H_Q=\sum_{q\le Q}\mu²(q)/\varphi(q)=\log Q+O(1)$。Euler proof：
$$
\sum_{m\ge1}\frac{\mu²(m)}{\varphi(m)}m^{-s}
=\zeta(1+s)\prod_p(1-p^{-1-s})(1+p^{-s}/(p-1)).
$$
后一乘积局部 $1+\frac{p^{-s}-p^{-2s}}{p(p-1)}$，其系数级数在 $\Re s>-1/2$ 绝对收敛且 s=0 值1。与调和和卷积给 $\log Q+O(1)$（$\sum |c(d)|\log d<\infty$）。主系数1正确。没有假定均匀真素数 AP 即可抽取此向量，真实偏差能量在下节处理。

## 2. GRH 能量估计与 induced character：通过

对模 q 的乘法特征记 $T_\chi=\sum_{p\in I}\chi(p)\log p$。 induced χ 在 I 的 p 全部>q，故 $T_\chi=T_{\chi^*}$ 精确（χ* 为导体 d|q 的 primitive χ）。对 primitive 非主χ，标准 Dirichlet GRH 显式公式在两个区间端点给 $O(\sqrt N\log²(Nd))$，严格 prime powers 实际总 Λ 权至多 $O(\sqrt N\log² N)$，于是 $|T_\chi|\ll\sqrt N\log²N$。应要求所有相关 primitive 非主 Dirichlet L 的 GRH，非仅 ζ-RH；主角色精确 T 不需要 GRH。

剩余类偏差 E_q(r) 仅在单位类定义为真 prime log 权和−T/φ(q)，其它 r 为0。角色正交
$$
\sum_{r\bmod q}|E_q(r)|²=\varphi(q)^{-1}\sum_{\chi\ne\chi_0}|T_\chi|²\ll N\log^4N.
$$
对 E_q 作加法 Parseval，全部 a 的偏差能量 ≤$qN\log^4 N$；限制单位 a 只减小。对 q≤Q 求和 $O(NQ²\log^4 N)=o(X²\log N)$，因固定 θ<1/2。这里关键是两层正交，未逐剩余类先粗估再多付一次 q。主与偏差对单位 a 精确正交（见下节）。代入第1节得条件 $\|B\|²=T²H_Q+o(X²\log N)=(\theta+o(1))X²\log N$，即
$$
L_Q=(1-\theta+o(1))X\log N\quad(\mathrm{GRH}).
$$
若把 v 换为 Λ，则 $w=\Lambda-v$ 仅严格素数幂，$\|w\|²\ll\sqrt N\log N$（平方项 PNT，更高幂粗估 $N^{1/3}\log³N$）。任意子空间的 distance 为1-Lipschitz，两距离 $O(\sqrt{N\log N})$，平方残差之差 $O(N^{3/4}\log N)=o(X\log N)$。不能将这一普通 L² 误差等同于单个 Goldbach 系数的误差。

## 3. 精确 Gauss-sum 分解：通过（无条件）

写 $\tau_q(\chi)=\sum_{r\bmod q}\chi(r)e(r/q)$。单位类正交展开 b(a/q)，对单位 a 作 character Parseval：
$$
\sum_{a\bmod^*q}|b(a/q)|²=\varphi(q)^{-1}\sum_{\chi\bmod q}|\tau_q(\chi)|²|T_\chi|².
$$
展开时出现的是 $\tau_q(\bar\chi)$ 和 unit a 的无关相位，因 $|\tau_q(\bar\chi)|=|\tau_q(\chi)|$ 故等式正确。主项 $\tau_q(\chi_0)=\mu(q)$，$T_{\chi_0}=T$，与非主方向零交叉的原因是单位群角色正交。

对模 q 的 χ 由 primitive χ* 导体 d 诱导，m=q/d，则 χ(r)=χ*(r)·$1_{(r,m)=1}$（χ* 已在非既约 mod d 时为0）。Möbius 剔除 (r,m) 后，每 k|m 的项为 $\mu(k)\chi^*(k)\sum_{b\bmod q/k}\chi^*(b)e(b/(q/k))$；若 (k,d)>1，χ*(k)=0；否则 b 按 mod d 分组，每组几何和 $\sum_{t=0}^{m/k-1}e(t/(m/k))$，仅 k=m 时不零。故
$$
\tau_q(\chi)=\mu(m)\chi^*(m)\tau_d(\chi^*),\qquad
|\tau_q(\chi)|²=d\mu²(m)1_{(m,d)=1}.
$$
d=1（primitive principal 恒1）准确回到 μ(q)，其余用 primitive Gauss modulus $\sqrt d$。这包括非平方自由的 q、与 d 重素因子的 m 等零值边界，未错误应用 primitive 公式给所有 χ。因 p∈I 大于 q，Tχ 与 Tχ* 精确同值。于是
$$
\|B\|²=T²H_Q+\mathcal E_Q,\quad
\mathcal E_Q=\sum_{1<d\le Q}\frac d{\varphi(d)}H_d(Q/d)\sum_{\chi\bmod d}^{*}|T_\chi|²,\quad
H_d(Y)=\sum_{m\le Y,(m,d)=1}\frac{\mu²(m)}{\varphi(m)}.
$$
这是**无条件精确等式**，$\varphi(dm)=\varphi(d)\varphi(m)$ 仅在 (m,d)=1 的非零项使用。每一 primitive χ 的所有诱导 q 分别由不同 m 计入，计数无重漏，主与非主误差分开。整体 Gram 近对角仅引入已证 o(XlogN) 后，
$$
\frac{L_Q}{X\log N}=1-\theta-\frac{\mathcal E_Q}{X²\log N}+o(1).
$$
因此无条件的 1−θ 结论必要且充分为 $\mathcal E_Q=o(X²\log N)$，目前只得非负偏差导致残差**上界**。不能由抽取主角色的最佳能量误称完整空间的无条件最佳残差下界。

## 4. 小导体偏差的必要性、无条件弱下界：通过

任平方自由整数 m，按 k=(m,d) 分组，则 m=k r、(r,d)=1，k|d 且平方自由。因此
$$
H_1(Y)=\sum_{k|d}\frac{\mu²(k)}{\varphi(k)}H_d(Y/k)
\le H_d(Y)\prod_{p|d}(1+1/(p-1))
=\frac d{\varphi(d)}H_d(Y).
$$
若固定 0<η<θ 且出现 primitive 非主 χ、导体 d≤N^η，$|T_\chi|\ge\varepsilon X$（任固定 ε>0），则非负 E 中此单项给
$$
\frac{\mathcal E_Q}{X²\log N}\ge
\varepsilon² \frac{H_1(Q/d)}{\log N}\ge\varepsilon²(\theta-\eta+o(1)).
$$
因为 Q/d≥N^{θ−η}(1+o(1))，H1=logY+O(1)。故所期待的无条件首阶确实蕴含每个固定 η<θ 下 $\max_{d\le N^\eta,\chi^*\ne1}|T_{\chi^*}|=o(N)$ 的**统一**必要条件，不是仅逐个固定 χ 的 PNT。反向不能仅由每个 o(N) 推总能量 o(N²logN)。尤其标准 BV 平均偏差不能单独保证此种幂次范围的最大偏差，稿中没有把潜在异常角色偏差假装已排除。

亲核 Olivier Ramaré, [Notes on Restriction Theory in the Primes, Theorem 10.5, printed p.21](https://ramare-olivier.github.io/Maths/RestrictionTheory-IJM-06.pdf#page=21)，文中对任意区间长度 X≥1000、δ 分隔的圆频率集合 F、任意复素数权给倒易限制型平方采样界，常数确为 280：
$$
\|B\|²\le 280\,\frac{X+\delta^{-1}}{\log X}\log(2|F|)D.
$$
以 δ=Q^-2、$|F_Q|\le Q²$，$\log(2|F_Q|)\le2\theta\log N+O(1)$，$Q²=o(X)$。Gram 反演得无条件 $L_Q/(X\log N)\ge1-560\theta-o(1)$。仅当 θ<1/560 才有正的比例，绝非 θ=1/6 等研究尺度的 1−θ 定理。引用及常数准确。

## 5. 有限证书独立重跑及范围

已重跑 check-full-farey-projection.py，exit 0；7 个 EXACT、3 个 FLOAT 案例全部通过且输出与 certificate 一致。EXACT 因 $X$ 是 lcm(1,…,Q) 倍数，每一非零频差的分母整除 X，Gram **精确**是 XI。代码中 Decimal.ln at 55-digit correctly rounded，固定尺度 $10^{24}$ 的整数外包用 (v−1,v+2)，在这些 p 尺度足够保守；各 residue class log 权和非负，平方的上下界可直接传递。对 $\sum_{a\bmod^*q}|b|²$ 所用 Ramanujan identity $\sum_{d|q}d\mu(q/d)\sum_{r\bmod d}(\sum_{p\equiv r}\log p)^2$ 正确，各负系数反转区间端点，故证书非主能量及残差比例的外包逻辑成立。N=534240,Q=9 的 residual ratio 例为 [0.7346885,0.7346886]；有限结果并非 GRH 验证。FLOAT 例单独正确使用 $G_{ij}=\exp(i\pi z(2L+X-1))\sin(\pi X z)/\sin(\pi z)$，复正规方程与直接最小二乘一致；浮点输出没有被包装成严谨区间。

## 最终结论

标准 Farey spacing、精确 Gauss 分解及 GRH 角色估计确实推出所有独立 a/q 方向的最小残差主阶。(非主特征) E_Q 是无条件可能增加解释能量的精确统计量。较强普通拟合空间尚有正比例残差并不推出任何真实小弧有符号下界；也不是所有局部偏移频率或连续频带的最优界。Goldbach 的真实二元相消/正性仍无证明。

