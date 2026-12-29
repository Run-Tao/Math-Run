# B53. 半素数亏口强制真实宏观正冲量：有号短 ramp 的无条件联合约束

**结论范围：** 逐个足够大偶数、无 GRH、非 almost-all。利用 D16b/D17 的真实粗半素数二选一与角上界、D13 的 BV–Euler 主项、D11/F7 的角谱及 D9 非负算术格。所得是一个**真实有号函数的联合预算**；函数本身不含整体 Möbius 奇偶权，不能把正部认作有利中心 $R(P)$。未证明强哥德巴赫。

令 $L=\log N,\ \ell=\log L,\ S=\mathfrak S(N)$，$P=N-n$，$w(P)=\Lambda(n)$，$g=G_\Lambda(N)/(NS)$。固定 $\sigma=1/4$，$y=\exp(L^\sigma)$，只取中央
\[
 \mathcal C=\{N/L^{10}\le n,P,\quad (P,N)=1,\ \mu^2(P)=1,\ P^->y\}.
\]
取真实素数标记族
\[
 \mathcal R=\{r\text{ prime}:N^{.260}\le r\le N^{.495},\ r\nmid N\},\quad
 m_{\mathcal R}(P)=\sum_{r\in\mathcal R}1_{r|P}\le3 .
\]
设
\[
 F_z(P)=\sum_{d|P}\mu(d)(z-\log d)_+,\qquad
 H(P)=F_{.002L}(P)-F_{.004L}(P).
\]
则
\[
 \boxed{\ \sum_{P\in\mathcal C}w(P)m_{\mathcal R}(P)H(P)=O_A(NL^{-A})\quad(\forall A>0).\ }\tag{1}
\]
同时
\[
 \boxed{\ \frac{1}{NS}\sum_{P\in\mathcal C}w(P)m_{\mathcal R}(P)[H(P)]_+
 \ge .002(.0227-g)_++o(1).\ }\tag{2}
\]
最后给出**固定真正 polynomial rough、有限阶**的形式：若 $g\le .01$，令
\[
 \alpha_*=10^{-5000},\qquad K_*=20000 .
\]
则所有充分大偶数中，至少有
\[
 \frac{2\cdot10^{-5}}{.012\cdot2^{K_*}}\,\frac{NS}{L^2}
\]
个不同的**真素数** $n$（常数极小但严格为正），其 $P=N-n$ 同时满足
\[
 \mu^2(P)=1,\ (P,N)=1,\ P^-\ge N^{\alpha_*},\
 4\le\omega(P)<K_*,\quad
 m_{\mathcal R}(P)\ge1,\quad H(P)>0.
 \tag{3}
\]
其中至少两个不同素因子 $\le N^{.004}$；没有亚幂 dust。更直接的加权下界是
\[
 \sum_{\substack{P\in\mathcal C,\ \alpha_*\le \log P^-/L\\
                  4\le\omega(P)<K_*,\ n\ {\rm true\ prime}}}
 w(P)m_{\mathcal R}(P)[H(P)]_+\ge 2\cdot10^{-5} NS.\tag{4}
\]
这说明若真实 prime-pair 预算很低，同一个 $N$ 必须出现一族宏观多因子正冲量，不能只在半素数层上加质量而保持所有短 ramp 条件不变。只是**新的必要信号**；额外因子的奇偶及中心符号仍未定。

## 1. 两个真实标记粗一阶矩，主项完全一样

固定 $\theta\in\{.002,.004\}$，证明
\[
 \sum_{P\in\mathcal C}\Lambda(N-P)m_{\mathcal R}(P)F_{\theta L}(P)
 =|I| S\sum_{r\in\mathcal R}\frac1{r-2}+O_{A,\theta}(NL^{-A}),\tag{5}
\]
其中 $I$ 是中央素数输入的整数区间，$|I|=N+O(NL^{-10})$。**不能**先将 $|I|$ 换成 $N$ 再保留任意高 log 省量，两项需用同一个精确主区间。

与 [D13 §1](../../D-independent-sieve/D13-unconditional-centered-rough-budget.zh.md) 的证明相同但保留真实大标记，逐步复核如下。

1. 在原 rough 支撑上去掉 $\mu^2$ 不改变主误差。非 squarefree 候选 $\ll N\sum_{a>y}a^{-2}\ll N/y$，权 $|\Lambda m_{\mathcal R}F|\le3L^2\tau(P)$，Cauchy 与 $\sum_{P\le N}\tau(P)^2\ll NL^3$ 给 $O(NL^{7/2}/\sqrt y)$。对原 $P$ 单独的素数幂不再作 squarefree 计数。先在 $(P,N)=1$ 时将 $d$ 限于 $(d,N)=1$。令 $\Pi=\prod_{p\le y,p\nmid N}p$；此时 rough 等价 $(P,\Pi)=1$。随后放开原 unit 支撑，非unit 的非零 $\Lambda(N-P)$ 只在 $n=p^j,\ p|N$，共 $O(L^2)$ 项，每项 $\ll L^2\tau(P)$，省幂。真实 reduced AP 中 $(d,N)=(v,N)=(r,N)=1$ 始终保留。
2. 用 $\omega(v)\le J,\ v|\Pi$ 的截断 Bonferroni 代替 rough 指示，$J=\lceil C_A\ell\rceil$。绝对误差 $\ll NL^3(2\sum_{p\le y}1/p)^{J+1}/(J+1)!$，因 $\tau(vm)\le\tau(v)\tau(m)$ 且 $m_{\cal R}\le3$，选 $C_A$ 充分大即 $O_A(NL^{-A})$。保留 $v\le y^J=N^{o(1)}$。
3. 保留 $d\le N^\theta$，$r\in[N^{.26},N^{.495}]$，所以 $r$ 与 $d,v$ 均互素。实际模数
   \[
     q=r[d,v]\le N^{.495+.004+o(1)}=N^{.499+o(1)}.
   \]
   可用普通无条件最大 BV，不诉诸跨过一半的分布水平。每个 $q$ 中 $r$ 是**唯一**超过 $N^{.26}$ 的素因子，余 $(d,v)$ 分配至多 $\tau(q)^2$ 种；权至多 $L$。带 divisor 多重性的 BV 如 D13，由 log 阈值截断 $\tau(q)^2$ 后使用任意 log 省量，尾用 $E(q)\ll NL^2/q$ 与普通 divisor moments；区间 $I$ 的端点用两个前缀之差，实际留数 $N\bmod q$ 可移动。以 $|I|/\phi(q)$ 替换实际 AP 权，总误差 $O_A(NL^{-A})$。
4. 令 $X=N^\theta$，$T_Q(z)=\sum_{d\le z,(d,Q)=1}\mu(d)\log(z/d)/\phi(d)$。固定 $r,v$ 时，分解 $d=sm,\ s=(d,v)|v$，$(m,Nrv)=1$，得主项除以 $|I|$ 精确为
   \[
   \sum_{r\in\mathcal R}\frac1{\phi(r)}
   \sum_{v|\Pi,\omega(v)\le J}\frac{\mu(v)}{\phi(v)}
   \sum_{s|v}\mu(s)T_{Nrv}(X/s).
   \]
   D13 的**无条件** Euler 引理适用：$Q=Nrv<N^2$，$X/s\ge N^{\theta/2}$，$T_Q(X/s)=\mathfrak S(Q)+O_A(L^{-A})$ 一致。证明输入仅 $\zeta(1+z)^{-1}$ 的 classical zero-free Mertens 卷积与删有限局部因子，D13 已写明 Rankin $\xi=1/\ell$ 的绝对和。误差由
   \[
    \sum_{r\in\cal R}1/\phi(r)\ll1,\qquad
    \sum_{v|\Pi}\tau(v)/\phi(v)\ll L^{2\sigma}
   \]
   支付。每个 $v>1$ 的内层主项因 $\sum_{s|v}\mu(s)=0$ 精确消掉，仅 $v=1$ 保留。$\mathfrak S(Nr)/\phi(r)=S/(r-2)$。得到 (5)。

对 $\theta=.002,.004$ 相减，主项完全相同（即使不把 $\sum1/(r-2)$ 换成 Mertens 常数），证 (1)。这是普通 Möbius divisor ramp 的算术一阶矩，在粗支撑上无条件；并非 $\sum\Lambda\mu(P)F$ 的估计。

## 2. D16b / D17 的真实半素预算制造负份额

[D16b](../../D-independent-sieve/D16b-earlier-buchstab-balanced-02644.md) 在 $U=.2600$ 的真素二选一给
\[
 c_1+c_2(.2600)\ge .09495+o(1),
\]
归一化**个数**为 $L^2/(NS)$。中央端点和至少一端 proper prime power 改动 $o(NS/L^2)$（乘两 log 后也 $o(NS)$）；$c_1=g+o(1)$，二者同一有向计数约定。$S>1$。对较小素因子 $p>N^{.495}$ 的真半素数，实际角 $x=\log p/\log P\ge.495$；[D17](../../D-independent-sieve/D17-all-semiprime-angles-and-calibrated-budget.md) 的全部二阶角上限给
\[
  c_2(.495)\le C_* \int_{.495}^{.5}\frac{dx}{x(1-x)}+o(1)
  =\frac{1000}{277}\log(101/99)+o(1)<.07221+o(1).
\]
严格最后不等式通过 $\log(101/99)=2\operatorname{atanh}(1/100)$ 的正项级数，将 $j\ge1$ 诸项分母均以 3 代得（附 verifier）。所以较小素因子落于所选 $\mathcal R$ 的真实 semiprime 计数在同一归一化下
\[
 c_{2,\cal R}\ge (.0227-g)_++o(1).
\]
中央半素 $P=pq$、$p\le q$ 中 $q\ge\sqrt{P}>N^{.495}$（充分大），故唯一 $\cal R$ 标记即 $p$。二因子皆真实 $>N^{.260}$，符合 $\mathcal C$，两截断都小于 $\log p$，**逐样本** $H(P)=-.002L$。在中央 $\Lambda(n)=L+O(\ell)$；负预算归一化为
\[
 \frac{\sum_{\text{这些半素}}w(P)m_{\cal R}(P)[-H(P)]}{NS}
 =(.002+o(1))c_{2,\cal R}.
\]
统一 upper sieve 给该 $c_{2,\cal R}=O(1)$，无隐藏放大。任何其余负份额只会提高总负部，由 (1) 正部支付同量，证 (2)。

### 实际正样本的几何

令 $t_1=.002,t_2=.004$，
\[
 K(x)=(t_1-x)_+-(t_2-x)_+.
\]
其在 $x\le t_1$ 上常数 $t_1-t_2<0$，在 $[t_1,t_2]$ 单调增至零，之后零。$H(P)/L=\sum_{d|P}\mu(d)K(\log d/L)$。若 $P$ 没有素因子 $\le N^{t_2}$，仅 $d=1$ 有项；若只有一个 $p\le N^{t_2}$（squarefree），至多 $d=1,p$ 两项，$H/L=K(0)-K(\log p/L)\le0$。所以 $H>0$ 必有至少两个这类**不同**小幂因子。它们不同于标记 $r$。若 $\omega(P)\le3$ 且有标记，则 $P\le N^{.495+.004+.004}=N^{.503}$，和中央条件矛盾。故 $\omega(P)\ge4$。若恰四因子，则中心 $R(P)\le0$（D14 四阶公式）；但正 $H$ 也可发生于奇阶或更高偶阶，不能偷换成中心的负部信用。

## 3. 真非中心绝对尾和小角删除：给出显式但极粗的固定参数

这是将 (2) 的宏观正量从 subpower rough 支撑压到固定 polynomial rough / 有限阶的关键。不能引用 D10 中仅中心的数值尾直接处理本非中心函数。由 [D11 §1 (2)](../../D-independent-sieve/D11-all-order-threshold-holder.zh.md) 及 F7 一阶角等距，以下所有阶（含奇数阶，$k\ge2$）估计成立。

写有序角度 $x_i=\log p_i/\log P$，$d\mu_k=dx_1\cdots dx_{k-1}/\prod_i x_i$。真实径向 $R=\log P$，阈值 $s=t_1 L/R,\ t=t_2 L/R$。中央两点都在 $[\eta,1-\eta]$，$\eta=10^{-3}$；不将 $R$ 替换为 $L$。设 $\Delta_k(x)=R_{k,s}(x)-R_{k,t}(x)$，其中 $R_{k,s}(x)=\sum_{J}(-1)^{|J|}(s-\sum_{j\in J}x_j)_+$。于是 $H(P)=R\,\Delta_k(x)$。

取 $\beta=8/5,\ b=69/100$，有 $(\beta+2b)=2.98<3$。记 D11 的 weighted energy 上界
\[
 M=\sup_{s\in[\eta,1-\eta]}\sum_{k\ge2}b^k\int |R_{k,s}(x)|^2
                       \sum_i x_i^{-\beta}d\mu_k.
\]
不仅 $M<\infty$，为可执行参数，下面从 D11 已有 Fourier majorant 数出很宽松的 $M<10^{25}$。它用两种相位 $c=h(\tau\pm u)$、$|h|\le1-2\eta$，核
\[
 J_c=\int_0^\infty e^{-x+icx}\sin(\tau x)\sin(ux)\,dx/x,\quad
 J_{\beta,c}=\int_0^\infty e^{-x+icx}\sin(\tau x)\sin(ux)\,dx/x^{1+\beta}.
\]
D11 的 Fubini/radial 归一给每种相位的正上界积分
\[
 M\le\frac{b}{2\pi^2\Gamma(2-\beta)}
  \sup_h\sum_{\pm}
  \iint |J_{\beta,c}|\{\exp(4b|J_c|)-1\}\frac{d\tau\,du}{\tau^2 u^2}.
 \tag{6}
\]
使用 $\operatorname{Re}z\operatorname{Re}w$ 的两项所致 $1/2$；即便去掉该 $1/2$，下面同样足够。这里保留减1以控制零端。按 D11 分区，令 $Q=2000=2/\eta$：

* **有限方盒 $\tau,u\le Q$.** 有 $|J_c|\le\tau u,\ |J_{\beta,c}|\le4\tau u$（$\Gamma(.4)<4$），且由四个 principal log 的公式，各项模小于 $\log(8001)+\pi/2<12$，故 $|J_c|<12$。$4b|J_c|<34$，被积式 $\le12 e^{34}$；方盒贡献 $\le12\cdot3^{34}\cdot Q^2<10^{24}$。
* **离对角** $\tau\ge Q\max(1,u)$ 或交换。由 $\log(1-i(c\pm\tau+v))$ 的导数在 $|v|\le u$ 上 $\le1/(\eta\tau)$，
  $|J_c|\le u/(\eta\tau)\le1/2$，因此 $\exp(4b|J|)-1\le20u/(\eta\tau)$。普通 $u\ge1$ 用 $|J_{\beta,c}|\le4(\tau u)^{.8}$，得 $(80/\eta)\tau^{-11/5}u^{-1/5}$；$u<1$ 用 $|J_{\beta,c}|\le4u\tau^{.8}$ 得 $(80/\eta)\tau^{-11/5}$。两轴合计积分 $<10^6$。
* **剩余可比区**（交换使 $\tau\ge u>1,\ \tau\le Qu$）。特殊核除 $\tau^2 u^2$ 后 $\le4Q^2\tau^{-12/5}$。由四主支 log（单个 args 有界，合虚部 $\le2\pi$）,
  \[
   \exp(4b|J|)\le e^{2\pi b}\{(D_+/D_-)^b+(D_-/D_+)^b\},
  \]
  其中 $D_\pm$ 是两个 $|1-i(A\tau+Bu)|$ 的积，分子 $\le25\tau^2$；每线性项 $|B|\ge2\eta$。Cauchy 给每个分母负 $b$ 次幂的 $u$ 积分
  $\le(2\eta)^{-1}(2+2/(2b-1))<4000$。故指数项对 $u$ 的积分 $\le 3^8\cdot 2\cdot25\cdot 4000\,\tau^{2b}<1.4\cdot10^9\tau^{2b}$；再乘 $4Q^2$ 和 $\int_1^\infty \tau^{-1.02}d\tau=50$，两轴合 $<3\cdot10^{18}$。

$\Gamma(.4)\ge e^{-1}/.4>5/6,\ \pi>3$，(6) 的前因子 $<1$，两相位均满足这些上界，故 $M<10^{25}$。这是非常保守的数值，未声称最优。

令 $\lambda=7/8,\ \alpha_0=\beta\lambda=7/5,\ \alpha_1=139/100,\ b_0=b^\lambda$. F7 给 $\sum_{k\ge2}\int |\Delta_k|^2\le |s-t|\le1$；与 D11(2) 插值，
\[
 \sum_{k\ge2}b_0^k\int |\Delta_k|^2 x_{\min}^{-\alpha_0}d\mu_k
 \le(4M)^\lambda .
\]
D10's ratio-cube 界 $\int x_{\min}^{a}d\mu_k\le a^{-(k-1)}$。Cauchy 于是给两个独立绝对尾（均匀 $s,t$）：
\[
\begin{split}
 \sum_{k\ge K}\int|\Delta_k|d\mu_k
 &\le (4M)^{\lambda/2}\sqrt{\frac{\alpha_0}{1-(\alpha_0b_0)^{-1}}}
                         (\alpha_0 b_0)^{-K/2},\\
 \sum_{k\ge2}\int_{x_{\min}\le a}|\Delta_k|d\mu_k
 &\le (4M)^{\lambda/2}\sqrt{\frac{\alpha_1}{1-(\alpha_1b_0)^{-1}}}
                         a^{(\alpha_0-\alpha_1)/2}.
\end{split}\tag{7}
\]
第二式用 $x_{\min}^{\alpha_0}\le a^{\alpha_0-\alpha_1}x_{\min}^{\alpha_1}$。精确整数校验 $\alpha_0b_0>1.01,\ \alpha_1b_0>1.004$（两边8次方），且 $(4M)^{7/16}<10^{12}$. 两个外常数都 $<2\cdot10^{13}$. 因而选择 $K_*=20000$, $\alpha_*=10^{-5000}$，两式右侧分别 $<2\cdot10^{13} (1.01)^{-10000}$ 和 $<2\cdot10^{13}(2\alpha_*)^{.005}$，前者 $<2\cdot 10^{-17}$（$(1.01)^{100}>2,\ 2^{100}>10^{30}$），后者 $<4\cdot10^{-12}$。

**转移到真实算术，保留径向及掩码。** D9/D11 的 growing-k 真乘法格上筛对非负物理权 $|H(P)|$ 可用：它度一且有 $|H|\le2^k L$（宽松常数），各 log 坐标 Lipschitz $\ll k2^k$。在真实 rough 支撑，$k>C_A\ell$ 的实际整数尾由 D9 的 $L^2 4^{\omega(P)}$ 粗界支付；有限以下的格 oscillation $\ll k2^k e^{-\ell^3}$，原 D9 超 log 多素矩形 BV 误差不受次级权改变。对 $k\ge K_*$ 的 positive weight 可按阶直接截取；对 $\log P^-/L<\alpha_*$，中央有 $x_{\min}<1.01\alpha_*$，通过连续非负上包络在角度 $x_{\min}\le2\alpha_*$ 支撑内扩张（固定 $\alpha_*$，格 Lipschitz 损失常数虽巨大但与 N 无关），仅增加 (7) 的已付角尾。每个径向 $R$ 用其**真实** $s,t$ 作 (7) 再积 $e^R dR$；绝非将常数阈值定理按样本逐个套用。真实素数标记乘数 $\le3$，尾部上界只放宽它并付因子3，不假设其分布。不必精确追踪格内 $m_{\mathcal R}$ 的跳动。D9 上筛系数 $4+o(1)$，故归一化全部尾支付不到 $10^{-6}$。真正 prime power 输入 $n=p^j,\ j\ge2$ 仅 $O(\sqrt N L)$ 个，$L^2\tau(P)=N^{o(1)}$，绝对误差省幂。$k=1$ 无可能 $H>0$，本尾证明仅用 k≥2。

当 $g\le .01$，(2) 给至少 $.002\cdot .0127 NS=.0000254 NS$ 的正预算（加 $o(NS)$）；删掉上面的全部尾，保守留下 (4)。每个样本 $\Lambda m_{\cal R}[H]_+\le 3L\cdot (.004 L\,2^{K_*})$，即得到 (3) 的不同真素数样本数。

## 4. 可复验及限制

附 \`verify-B53.mjs\`：1286 个有限「至多一个小幂因子」不正检查，1716 个真实指数型 semiprime 负恒等式，2958 个二小因子正部例与精确近平方上限、两条指数比较。有限校验不代替解析证明；未运行 Lean。

这个联合约束比单独的真 semiprime 下界多一条**同一目标上的约束**：在 $g$ 很小的假设下，必须出现有限、非 dust 的多因子正短冲量与半素数负短冲量相抵消。其正层可含奇数阶 $k\ge5$ 或较高偶阶，且 $H$ 与中心 $R(P)$ 不同；没有证明在其中四阶占正的固定比例，更没有推出 prime-pair 正性。要获得真正有利中心的常数，仍需控制这些正冲量的 parity/角分布，或与另一个已证明的实算术条件耦合。