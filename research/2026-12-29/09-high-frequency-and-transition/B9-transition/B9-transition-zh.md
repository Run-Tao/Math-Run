# B9：近平方根原始导子抽取与真实过渡层的绝对质量障碍

日期：2026-12-29。内部独立稿，已经主审初审。本轮无条件改进 B7 的低原始导子抽取，并给出真实过渡层的绝对值下界；不声称证明 Goldbach。实际复验见 verify.mjs 与 verification.json。

## 0. 结果概览

低原始导子抽取范围可以扩大为

\[
R=\sqrt N\exp\left[-C_A\frac{(\log\log N)^2}{\log\log\log N}\right].
\]

高原始导子只可能出现在对数宽度 \(O_A((\log\log N)^2/\log\log\log N)\) 的过渡层。但在 primorial 序列上一个宽度仅 \(\log2\) 的真实素导子子层，其逐 \((r,m)\) 原始字符聚合项的绝对贡献已经达到 \(N\log\log N/\log N\) 尺度。这超过临界余量 \(N/\log N\) 一个 \(\log\log N\) 因子，不能靠宽度或绝对值控制解决；它不意味着净有号贡献为负。

## 1. 统一扩展 Huang–Li Euler 和

记 \(L=\log N,\ \ell=\log\log N\)。设偶数 \(Q\le N^B\)，其中 \(B>0\) 固定。定义

\[
S_Q(x)=\sum_{\substack{d\le x\\(d,Q)=1}}\frac{\mu(d)}{\varphi(d)},\qquad
T_Q(x)=\sum_{\substack{d\le x\\(d,Q)=1}}\frac{\mu(d)}{\varphi(d)}\log(x/d).
\]

参考 Huang–Li [arXiv:2005.03811v2](https://arxiv.org/pdf/2005.03811v2)，原 Lemma 1 的适用条件为 \(\log Q\ll\log x\)。这里改用卷积证明，不套用原参数限制。

### 定理 1

固定 \(A,B>0\)。存在 \(C_{A,B}>0\)，使对于充分大的 \(N\)、所有偶数 \(Q\le N^B\) 和

\[
x\ge\exp\left(C_{A,B}\frac{\ell^2}{\log\ell}\right)
\]

一致成立

\[
S_Q(x)=O_{A,B}(L^{-A}),\qquad
T_Q(x)=\mathfrak S(Q)+O_{A,B}(L^{-A}).
\]

此外，对所有 \(x\ge1\) 有统一全域粗界

\[
|S_Q(x)|+|T_Q(x)|\ll\mathfrak S(Q).
\]

### 证明

**精确 Euler 卷积。** 令 \(b_Q(d)=1_{(d,Q)=1}\mu(d)/\varphi(d)\)。其 Dirichlet 级数为

\[
\sum b_Q(d)d^{-s}=\zeta(1+s)^{-1}H_Q(s),
\]

\[
H_Q(s)=
\prod_{p\mid Q}(1-p^{-1-s})^{-1}
\prod_{p\nmid Q}
\frac{1-p^{-s}/(p-1)}{1-p^{-1-s}}.
\]

写 \(h_Q\) 为 \(H_Q\) 的系数。逐素因子展开得

\[
h_Q(p^k)=
\begin{cases}p^{-k},&p\mid Q,\\
-p^{-k}/(p-1),&p\nmid Q,
\end{cases}\qquad k\ge1.
\]

故逐点成立

\[
b_Q(d)=\sum_{e\mid d}h_Q(e)\frac{\mu(d/e)}{d/e}.
\]

**统一绝对矩。** 取 \(\sigma=(\log\ell)/(2\ell)<1/4\)。对 \(p\nmid Q\)，

\[
\sum_{k\ge1}|h_Q(p^k)|p^{k\sigma}
=\frac{p^{-1+\sigma}}{(p-1)(1-p^{-1+\sigma})},
\]

对应的 Euler 乘积一致有界。对于 \(p\mid Q\)，绝对乘积的对数至多为常数乘以 \(\sum_{p\mid Q}p^{-1+\sigma}\)。

当 \(p\le L\)，有 \(p^\sigma\le L^\sigma=\sqrt\ell\)，故这部分至多 \(O(\sqrt\ell\log\ell)=o(\ell)\)。当 \(p>L\)，由 \(Q\le N^B\) 可知这种素因子至多 \(BL/\ell\) 个，每个不超过 \(L^{-1+\sigma}=\sqrt\ell/L\)，总计 \(O_B(\ell^{-1/2})\)。因此

\[
\sum_{d\ge1}|h_Q(d)|d^\sigma\le\exp(o_B(\ell)).
\]

于是 Rankin 尾界为

\[
\sum_{d>\sqrt x}|h_Q(d)|
\le x^{-\sigma/2}\exp(o_B(\ell)).
\]

若 \(\log x\ge C\ell^2/\log\ell\)，则此尾不超过 \(\exp(-(C/4-o_B(1))\ell)\)。

在 \(\sigma=0\) 时，对 \(p\nmid Q\)，绝对与带符号局部因子分别为 \(1+1/(p-1)^2\) 与 \(1-1/(p-1)^2\)，二者比值的全体素数乘积有限。对 \(p\mid Q\) 则相同，且 \(Q\) 偶所以 \(p=2\) 必属于后者。故

\[
\sum_d|h_Q(d)|\ll H_Q(0)=\mathfrak S(Q).
\]

这里 \(H_Q(0)\) 的局部因子对 \(p\mid Q\) 为 \(p/(p-1)\)，对 \(p\nmid Q\) 为 \(1-1/(p-1)^2\)，正是奇异级数。

**基本 Mertens 和。** 由 Vinogradov–Korobov 无零区给出的无条件 Mertens 估计

\[
\sum_{n\le y}\mu(n)
\ll y\exp\left(-c\frac{(\log y)^{3/5}}{(\log\log y)^{1/5}}\right)
\]

（参见 Lee–Leong, [arXiv:2208.06141](https://arxiv.org/abs/2208.06141)，其中额外对数因子可吸收到指数常数），分部求和与 Abel 极限给出

\[
S_1^*(y):=\sum_{n\le y}\frac{\mu(n)}n
\ll\exp\left(-c'\frac{(\log y)^{3/5}}{(\log\log y)^{1/5}}\right).
\]

定义 \(T_1^*(y)=\sum_{n\le y}\mu(n)n^{-1}\log(y/n)\)。逐点积分有 \(T_1^*(y)=\int_1^yS_1^*(t)dt/t\)。又

\[
\int_1^\infty S_1^*(t)\frac{dt}{t}
=\lim_{s\downarrow0}\frac1{s\zeta(1+s)}=1.
\]

尾积分吸收进指数常数，故

\[
T_1^*(y)=1+
O\left(\exp\left[-c''\frac{(\log y)^{3/5}}{(\log\log y)^{1/5}}\right]\right).
\]

特别 \(S_1^*,T_1^*\) 全域 \(y\ge1\) 均有界。

**卷积求和。** 精确地

\[
S_Q(x)=\sum_{d\le x}h_Q(d)S_1^*(x/d),\qquad
T_Q(x)=\sum_{d\le x}h_Q(d)T_1^*(x/d).
\]

第二式的截断对数权已经包含在 \(T_1^*\) 中，后者全域有界，故大 \(d\) 尾不需要再乘 \(\log x\)。

对于 \(d\le\sqrt x\)，当 \(\log x\gg\ell^2/\log\ell\) 时，VK 指数满足

\[
\frac{(\log x)^{3/5}}{(\log\log x)^{1/5}}
\gg\frac{\ell^{6/5}}{(\log\ell)^{4/5}}=\omega(\ell),
\]

产生任意固定的对数幂节约。对于 \(d>\sqrt x\)，使用前述统一绝对矩尾界，取 \(C\) 足够大即可。

特别，

\[
T_Q(x)-H_Q(0)
=\sum_{d\le x}h_Q(d)(T_1^*(x/d)-1)
-\sum_{d>x}h_Q(d),
\]

两部分都可用上述界，主项正是 \(\mathfrak S(Q)\)，没有额外 \(\log x\) 损失。全域粗界也直接由 \(\sum|h_Q|\ll\mathfrak S(Q)\) 与基本 Mertens 和有界得到。定理得证。

严格截断 \(d<x\) 与 \(d\le x\) 的区别，无对数和在整数端点至多 \(1/\varphi(x)\)，在新阈值上可吸收；对数和端点权恰为零。

## 2. 近平方根的低原始导子抽取

沿用 B7 的剩余量，取

\[
\alpha_*=\sqrt N/L^D.
\]

使用 B7 的平滑平均斜坡，若宽度 \(w=C_0\ell\)，则有效模数范围 \(K\le\sqrt N L^{D+2C_0}\)。也可使用等价锐斜坡 \(F(s)=(s-\log\alpha_*)_+\)，下文真实绝对层专门采用此锐形式。

记 \(m=N-n,\ a_m=\Lambda(N-m)\mu(m)\)。B7 给出原始导子分解

\[
E_{\alpha_*}
=-\sum_{\substack{1<r\le K\\(r,N)=1}}
\frac{\mu(r)}{\varphi(r)}
\sum_{\chi^*\bmod r}\overline{\chi^*(N)}
\sum_{n<N}a_m\chi^*(n)J_{r,N}(m)+O_A(N/L^A).
\]

平滑情况下 \(J_{r,N}(m)=\int\rho_w(v)T_{rN}(m/(re^{a+v}))\,dv\)；锐斜坡情况下 \(J_{r,N}(m)=T_{rN}(m/(r\alpha_*))\)。非单位类、诱导字符的修正 \(O(KL^3)\) 可吸收。

### 定理 2

固定任何需要的误差指数 \(A>0\)，适当选取常数 \(C_A\)，令

\[
R=\sqrt N\exp(-C_A\ell^2/\log\ell).
\]

一致地对低原始导子 \(r\le R\) 的任意子集，B7 局部核替换仍成立。完整低导子式为

\[
\boxed{
E_{\mathrm{low}}=-\mathfrak S(N)\sum_{m<N}a_m
\sum_{\substack{1<r\le R\\(r,N)=1}}
\mu^2(r)\prod_{p\mid r}f_p(m)+O_A(N/L^A).}
\]

**证明。** 令 \(M_0=N/L^M\)，\(M>A+10\) 固定。对于 \(r\le R,m\ge M_0,\alpha\le\alpha_*\)，有

\[
\log(m/(r\alpha))
\ge C_A\ell^2/\log\ell+(D-M)\ell.
\]

选足够大的 \(C_A\) 即满足定理 1，且 \(rN\le N^2\)。故一致地

\[
J_{r,N}(m)=\mathfrak S(rN)+O_A(L^{-A-10}),\quad
\partial_{\log m}J_{r,N}(m)=O_A(L^{-A-10}),
\]

导数由同一截断的 \(S_{rN}\) 控制。小 \(m\) 只用全域粗界，甚至粗取 \(J=O(L^2)\)、总变差 \(O(L^2)\) 即可。

B7 加权最大大筛给出

\[
\sum_{r\le R}\frac1{\varphi(r)}
\sum_{\chi^*\bmod r}\max_y|S_\chi(y)|
\ll L^{5/2}\sqrt{T(T+R^2)},
\]

\(T\) 为对应 \(n\) 区间长度。现在

\[
R^2=N\exp(-2C_A\ell^2/\log\ell)\ll M_0.
\]

大 \(m\) 使用大筛规模 \(NL^{5/2}\)，配合 \(J-\mathfrak S(rN)\) 及其变差的小量；小 \(m\) 误差不超过 \(M_0L^{9/2}\)。均为 \(O_A(N/L^A)\)。

完成常数核替换后，CRT 与局部 \(f_p\) 计算同 B7，非单位类误差至多 \(R\operatorname{polylog} N\)。由于累计使用绝对值/ Cauchy–Schwarz，任意导子子集均允许。得证。

## 3. 真实过渡层范围及无条件上界

无对数双曲和 \(U_t\) 的真实域要求 \(k<m/t\)。若原始导子 \(r>R\)，则 \(k\ge r>R\)，故 \(t<N/R\)。因此高原始导子只在 \(\alpha_*\lesssim t<N/R\)（平滑向左延伸 \(O(\ell)\)）出现。其对数宽度为

\[
H=C_A\ell^2/\log\ell+O(\ell).
\]

这是精确范围约束，不是小量证明。

定理 1 全域界给 \(|J_{r,N}|\ll\mathfrak S(rN)\)。原始字符权在单位类上为

\[
\frac{\mu(r)}{\varphi(r)}\sum_{\chi^*}\overline{\chi^*(N)}\chi^*(n)
=\frac{\mathfrak S(N)}{\mathfrak S(rN)}f_r(m).
\]

互相抵消 \(\mathfrak S(rN)\) 后

\[
|E_{\mathrm{high}}|\ll
\mathfrak S(N)\sum_{\substack{R<r\le K\\(r,N)=1}}\mu^2(r)
\sum_{n<N}\Lambda(n)\mu^2(m)|f_r(m)|+O_A(N/L^A).
\]

非平凡素数幂首端用 B8 的点态界
\(\sum_{r\le K}|f_r(m)|\ll\tau(m)L\) 控制，贡献 \(O_\varepsilon(N^{1/2+\varepsilon}L^2)\)。

真素数首端有非负展开

\[
|f_r(m)|=w_r\sum_{d\mid r}\prod_{p\mid d}(p-3)1_{d\mid m}.
\]

由于 \(d\le K<N^{0.6}\)，且 \((d,N)=1\)，Brun–Titchmarsh 给出 \(\sum_{n<N,\ n\ {\rm prime},\ n\equiv N(d)}\log n\ll N/\varphi(d)\)。因此

\[
\sum_{n<N,\ n\ {\rm prime}}\log n\,|f_r(m)|
\ll N\,2^{\omega(r)}/\varphi(r).
\]

标准平均估计 \(\sum_{r\le X}\mu^2(r)2^{\omega(r)} r/\varphi(r)\ll X\log X\) 可由 \(r/\varphi(r)=\sum_{d\mid r}\mu^2(d)/\varphi(d)\) 和除数函数均值得到。

分部求和给

\[
\sum_{R<r\le K}\mu^2(r)2^{\omega(r)}/\varphi(r)\ll L(1+H).
\]

故无条件有

\[
\boxed{|E_{\mathrm{high}}|\ll N\mathfrak S(N)L(1+\ell^2/\log\ell).}
\]

该上界仍远大于 \(N/L\)，不能把小对数宽度当成充分节约。

## 4. 固定多对数幂补商的真实 Euler 障碍

取 primorial \(N_y=\prod_{p\le y}p\)。于是 \(L\sim y,\ell\sim\log y\)。

### 定理 3

对任意固定 \(U>0\)，一致地于 \(0\le u\le U\)：

\[
S_{N_y}(y^u)\to\rho(u),\quad
T_{N_y}(y^u)/\log y\to\int_0^u\rho(v)\,dv,
\]

其中 Dickman 函数满足 \(\rho(u)=1\)（\(0\le u\le1\)）及 \(u\rho'(u)=-\rho(u-1)\)（\(u>1\)）。

**证明。** 与 \(N_y\) 互素的非平凡整数所有素因子均大于 \(y\)。由于 \(d\le y^u,\ u\le U\)，素因子个数至多 \(\lfloor U\rfloor\)。故

\[
S_{N_y}(y^u)=
\sum_{k=0}^{\lfloor U\rfloor}\frac{(-1)^k}{k!}
\sum_{\substack{p_1,\ldots,p_k>y\\p_1\cdots p_k\le y^u\\p_i\ {\rm distinct}}}
\prod_{i=1}^k\frac1{p_i-1}.
\]

固定 \(U\) 时，将 \(1/(p-1)\) 换成 \(1/p\) 及恢复重复素数元组都只产生 \(o(1)\) 误差，因为 \(\sum_{p>y}p^{-2}=O(1/y)\)，相关素数倒数和有界。

由 Mertens 定理 \(\sum_{y<p\le y^t}1/p\to\log t\)。对数素数测度在 \([1,U]\) 上弱收敛至 \(dt/t\)，固定乘积测度的单形累积分布收敛，边界的极限测度为零；极限累积分布连续，所以在紧 \(u\) 区间上一致。

因此 \(S_{N_y}(y^u)\) 的极限为有限单形积分

\[
D(u)=\sum_{k\ge0}\frac{(-1)^k}{k!}
\int_{\substack{t_i\ge1\\\sum_i t_i\le u}}\prod_i\frac{dt_i}{t_i}.
\]

令 \(I_k(u)\) 为其中 \(k\) 重积分。边界上 \(\sum_i t_i=u\)，对积分变量作对称置换得到 \(uI_k'(u)=kI_{k-1}(u-1)\)；于是

\[
uD'(u)=-D(u-1),\quad D(u)=1\ (0\le u\le1).
\]

由唯一性 \(D=\rho\)。再由精确积分 \(T_{N_y}(y^u)=\int_1^{y^u}S_{N_y}(t)dt/t\) 得第二式。

由 \(u\rho(u)=\int_{u-1}^{u}\rho(v)dv\) 可知任何有限 \(u\) 都有 \(\rho(u)>0\)。且 \(\rho(n)\le1/n!\)，故积分有限。对 Laplace 变换积分分部得 \(s\widehat\rho'(s)=(e^{-s}-1)\widehat\rho(s)\)。利用 \(s\widehat\rho(s)\to1\)（\(s\to+\infty\)）和经典 \(\int_0^s(1-e^{-t})dt/t=\log s+\gamma+o(1)\)，得到

\[
\int_0^\infty\rho(v)dv=e^\gamma.
\]

由于 \(\mathfrak S(N_y)\sim e^\gamma\log y\)，固定 \(u>0\) 时

\[
\boxed{
S_{N_y}(y^u)\to\rho(u)>0,\quad
T_{N_y}(y^u)-\mathfrak S(N_y)
\sim-\log y\int_u^\infty\rho(v)dv.}
\]

故固定多对数幂补商 \(x=L^u\) 不能提供所需一致 Euler 小量。该障碍不证明定理 1 的亚幂次截断最优，也不排除使用变核精确处理更短补商。

## 5. 真素导子层的绝对质量

继续取 \(N=N_y=\prod_{p\le y}p\)，固定 \(B_0>0\) 足够大，取素原始导子集合

\[
\mathcal P_N=\{r\ {\rm prime}:\sqrt N/L^{B_0}<r\le2\sqrt N/L^{B_0}\}.
\]

\(B_0\) 是为以下 BV 平方自由截断专门选定的固定常数，必须大于平方截断对数幂的两倍再加 BV 所需日志幂；它与原 \(\alpha_*=\sqrt N/L^D\) 中的固定 \(D\) 独立且可同时满足。由于 \(R\) 是亚幂次截断，充分大时全部这些 \(r\) 都满足 \(r>R,\ r\nmid N,\ r<K\)。

这一层只有 \(\log2\) 对数宽度。为给出精确结论，以下专门采用锐斜坡 \(J_{r,N}(m)=T_{rN}(m/(r\alpha_*))\)；不声称任意 smoothing 的相同逐项绝对值常数。

取 \(m\in I=[N/3,2N/3],\ r\mid m\)。则 \(m/(r\alpha_*)=L^{B_0+D+o(1)}\)，一致成立。由于 \(r\) 远大于该补商，补数与 \(rN\) 互素等价于与 \(N\) 互素，故定理 3 给出

\[
J_{r,N}(m)=(J_0+o(1))\ell,\quad
J_0=\int_0^{B_0+D}\rho(v)dv>0.
\]

**真实平方自由计数。** 定义

\[
C_N=\sum_{r\in\mathcal P_N}
\sum_{\substack{m\in I\\r\mid m}}\Lambda(N-m)\mu^2(m).
\]

则

\[
C_N\sim (2\log2/3)N/L.
\]

证明：展开 \(\mu^2\)，在 \(j\le B_s=L^b\) 截断，长尾每个 \(m\) 的 \(r\) 重数至多 \(\tau(m)\)，按 B8 的除数均值给任意要求的对数节约。短模数 \(q=[r,j^2]\le2\sqrt N B_s^2/L^{B_0}\)，选择 \(B_0>2b+C_{\rm BV}+1\) 即保证普通 BV 水平。固定 \(q\) 的素导子 \(r\) 至多 \(\omega(q)\) 个，误差可用 BV 的额外日志节约控制。非互素项只涉及以 \(N\) 的素因子为底的素数幂，可吸收。

主项 \(j\) 扩到全部，使用

\[
\sum_{r\in\mathcal P_N}\frac{\varphi((j,r))}{\varphi(r)}\ll1+\omega(j)
\]

和 \(j^{-1}\varphi(j)^{-1}\) 可和尾控制。Euler 计算得

\[
C_N=\frac N3 A(N)
\sum_{r\in\mathcal P_N}\frac1{r(1-a_r)}+O_A(N/L^A).
\]

在 primorial 序列 \(A(N)\to1\)，故由 PNT 和 \(\log(\sqrt N/L^{B_0})\sim L/2\)，即得上述渐近。

**真实原始字符权。** 因 \(r\) 是素数，\(r\mid m\)、\(r\nmid N\) 时 \(n\equiv N\bmod r\)、\((n,r)=1\)，全部非主字符均原始，因此

\[
\sum_{\chi^*\bmod r}\overline{\chi^*(N)}\chi^*(n)=r-2,\quad
\frac{\mu(r)}{\varphi(r)}\sum_{\chi^*}\overline{\chi^*(N)}\chi^*(n)
=-\frac{r-2}{r-1}.
\]

没有遗漏原始字符或非单位类限制。

**绝对质量。** 该子层逐 \((r,m)\) 单项（先对原始字符作真实聚合，后取绝对值）的总质量

\[
\mathcal A_N=
\sum_{r\in\mathcal P_N}\sum_{\substack{m\in I\\r\mid m}}
\Lambda(N-m)\mu^2(m)
\left|\frac{\mu(r)}{\varphi(r)}
\sum_{\chi^*\bmod r}\overline{\chi^*(N)}\chi^*(n)J_{r,N}(m)\right|
\]

严格满足

\[
\boxed{
\mathcal A_N\sim\frac{2\log2}{3}
\left(\int_0^{B_0+D}\rho(v)dv\right)\frac{N\ell}{L}.}
\]

这是仅 \(\log2\) 宽的真实素导子过渡层中 **锐 ramp 的实际绝对单项质量**。它大于临界 \(N/L\) 尺度一个 \(\ell\) 因子，不是净高导子残差的下界，也不宣称所有 smoothing 都具相同常数。

真实有号贡献含有如下相关（平方自由 \(m=rj\) 时 \(\mu(m)=-\mu(j)\)）：

\[
-\sum_{r\in\mathcal P_N}
\sum_{\substack{j:rj\in I\\(r,j)=1}}
\Lambda(N-rj)\mu(j)\frac{r-2}{r-1}J_{r,N}(rj).
\]

这仍是双线性素数–Möbius 相关。绝对质量结果完全不证明该净有号和为负或同量级。

## 6. 实际有限验证

V8 运行结果见 verify.mjs 与 verification.json。

1. 九个偶数 Q、全部 1≤d≤1000 的 Euler 卷积：9000 个整数公分母恒等式，全通过。81 组截断卷积中，S 最大误差 3.89e-16，T 最大误差 3.46e-14。
2. 固定补商 Dickman 极限数值检查：y=20,50,100,200 与 u=1.5,2,2.5。以 u=2 为例，S 分别为 0.386481、0.336720、0.317938、0.325793，理论极限 0.306853；T/log y 为 1.675098、1.635051、1.619822、1.629681，理论极限 1.613706。有限值存在波动，不作单调收敛宣称。
3. 有限真实 primorial 样本采用 α=√N/4、√N/8<r≤√N/4（并非渐近证明所用的 BV 参数），直接复核 Λ、μ、字符局部权与 J。N=30030、510510 的素导子个数分别为 6、16，绝对质量分别约 3857.72、51105.38，净有号和分别约 +2950.44、+22157.94。这验证了绝对/有号必须区分。

未实际运行 Lean，不宣称形式化完成。有限核验并不替代解析数论证明。

## 7. 结论

- B7 的固定幂次低导子截断可增大为平方根乘 \(\exp(-C_A\ell^2/\log\ell)\)。
- 固定多对数幂补商不能提供统一 Euler 常数核小量；这是一条真算术 Dickman 障碍。
- 剩余高导子只在亚对数宽度窗口出现，但一个固定宽度的真实素导子子层已有 \(N\ell/L\) 的绝对质量。
- 仍缺真实素数–Möbius 的有号抵消；不声称证明 Goldbach。
