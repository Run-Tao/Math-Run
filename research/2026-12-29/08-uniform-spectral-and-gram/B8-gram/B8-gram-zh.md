# B8：任意分数低导子抽取的正余量、真实 Gram 矩阵与符号协方差

日期：2026-12-29。状态：内部独立审稿通过；无条件联合矩与代价定理，非 Goldbach 证明。本轮属于 Huang–Li / 原始导子路线，与第五轮 Wu–Li 权重的后续勘误无关。

本轮得到三项主要结果：将完整小素因子格的负对照推广为任意分数抽取；在普通 BV 范围内建立真实素数首端的一阶、二阶联合矩及平方自由中心乘法正交基；给出负权抽取在相同 Gram–Cauchy 误差预算下的最优收益成本比。复现脚本见同目录 verify.mjs，运行回执见 verification.json。

## 1. 基本定义与局部测度

记 \(L=\log N\)、\(m=N-n\)，\(N\) 为充分大的偶数。对奇素数 \(p\nmid N\) 定义

\[
f_p(m)=\begin{cases}-1,&p\mid m,\\1/(p-2),&p\nmid m,\end{cases}
\quad
f_r(m)=\prod_{p\mid r}f_p(m).
\]

后者用于平方自由且 \((r,N)=1\) 的 \(r\)，约定空积为 1。定义

\[
a_p=\frac1{p(p-1)},\quad
A=A(N)=\prod_{\substack{p>2\\p\nmid N}}(1-a_p),\quad
w_p=\frac1{p-2},\quad h_p=\frac{a_p}{1-a_p}=\frac1{p^2-p-1}.
\]

\(w_r,h_r\) 为相应的乘法积。

普通素数首端的局部模型中，\(n\) 在模 \(p\) 单位类均匀，\(p\mid m\) 的概率为 \(1/(p-1)\)。于是

\[
\mathbf E_0 f_p=0,\qquad \mathbf E_0 f_p^2=w_p.
\]

在模 \(p^2\) 单位类上剔除 \(p^2\mid m\) 后，剩余局部质量为 \(1-a_p\)。条件概率为

\[
\mathbf P_1(p\mid m)=\frac{1/p}{1-a_p}=\frac{p-1}{p^2-p-1},
\quad
\mathbf P_1(p\nmid m)=\frac{p(p-2)}{p^2-p-1}.
\]

故

\[
\mathbf E_1f_p=h_p>0,\qquad
q_p:=\mathbf E_1f_p^2=
\frac{1/p+1/((p-1)(p-2))}{1-a_p}.
\]

定义 \(g_p=f_p-h_p\)，则

\[
v_p=q_p-h_p^2=
\frac{p(p-1)^3}{(p-2)(p^2-p-1)^2}\asymp1/p.
\]

令 \(g_r=\prod_{p\mid r}g_p\)、\(v_r=\prod_{p\mid r}v_p\)。注意 \(g_r\) 是逐素因子中心化而非单纯 \(f_r-h_r\)。

## 2. 普通 BV 所保证的统一联合矩

令 \(\mathcal R_R=\{r\le R:\mu^2(r)=1,\ (r,N)=1\}\)。对任意实系数

\[
F_\theta(m)=\sum_{r\in\mathcal R_R}\theta_rf_r(m),
\qquad
G_\theta(m)=\sum_{r\in\mathcal R_R}\theta_rg_r(m).
\]

以下误差对所有 \(\|\theta\|_\infty\le1\) 的系数一致成立。

### 定理 1（一阶联合矩）

固定 \(\delta>0,A_0>0\)。当 \(R\le N^{1/2-\delta}\) 时，

\[
\sum_{n<N}\Lambda(n)\mu^2(m)F_\theta(m)
=NA\sum_{r\in\mathcal R_R}\theta_r h_r+O_{A_0,\delta}(N/L^{A_0}),
\]

\[
\sum_{n<N}\Lambda(n)F_\theta(m)
=N\theta_1+O_{A_0,\delta}(N/L^{A_0}),
\]

\[
\sum_{n<N}\Lambda(n)\mu^2(m)G_\theta(m)
=NA\theta_1+O_{A_0,\delta}(N/L^{A_0}).
\]

### 定理 2（二阶联合矩）

当 \(R\le N^{1/4-\delta}\) 时，对任意 \(\|\theta\|_\infty,\|\eta\|_\infty\le1\)，

\[
\sum_{n<N}\Lambda(n)F_\theta(m)F_\eta(m)
=N\sum_r\theta_r\eta_rw_r+O_{A_0,\delta}(N/L^{A_0}),
\]

\[
\sum_{n<N}\Lambda(n)\mu^2(m)F_\theta(m)F_\eta(m)
=NA\sum_{r,s}\theta_r\eta_s
\prod_{p\mid r\triangle s}h_p\prod_{p\mid(r,s)}q_p
+O_{A_0,\delta}(N/L^{A_0}),
\]

其中 \(p\mid r\triangle s\) 表示 \(p\) 整除 \(r,s\) 中恰好一个。中心乘法基的 Gram 为对角：

\[
\sum_{n<N}\Lambda(n)\mu^2(m)G_\theta(m)G_\eta(m)
=NA\sum_r\theta_r\eta_rv_r+O_{A_0,\delta}(N/L^{A_0}).
\]

这些是真实 \(\Lambda\) 的确定性联合矩结果，不需要假设素数独立。

### 证明

**收集短除数系数。** 对平方自由 \(r\)，

\[
f_r(m)=w_r\sum_{d\mid r}\mu(d)\varphi(d)1_{d\mid m}.
\]

所以 \(F_\theta=\sum_{d\le R}c_d1_{d\mid m}\)，其中

\[
c_d=\mu(d)\varphi(d)w_d
\sum_{\substack{e\le R/d\\(e,dN)=1}}\mu^2(e)\theta_{de}w_e.
\]

注意 \(\varphi(d)w_d=\prod_{p\mid d}(1+w_p)\)，由 Mertens 估计有统一界

\[
|c_d|\le\prod_{p\mid d}(1+w_p)
\prod_{\substack{p\le R\\p\nmid d}}(1+w_p)\ll\log R\ll L.
\]

对 \(G_\theta\)，局部函数为 \(g_p=w_p-h_p-(1+w_p)1_{p\mid m}\)，且 \(0<w_p-h_p\le w_p\)，同样得到上述系数界。

点态上，

\[
|F_\theta(m)|\le\prod_{p\le R}(1+|f_p(m)|)
\ll2^{\omega(m)}L\le\tau(m)L.
\]

对于 \(G_\theta\)，若 \(p\mid m\) 则 \(|g_p(m)|=1+h_p\)，由 \(\sum_p h_p<\infty\) 同样得到 \(|G_\theta(m)|\ll\tau(m)L\)。

**二阶乘积的模数控制。** 对上述任意两个线性形式 \(H,H'\)，乘积可写作

\[
H(m)H'(m)=\sum_{\ell\le R^2}C_\ell1_{\ell\mid m},
\]

其中平方自由 \(\ell=[d,e]\) 对应的分解至多 \(3^{\omega(\ell)}\) 个，故 \(|C_\ell|\ll L^2 3^{\omega(\ell)}\)。

**平方自由展开尾部。** 设 \(B=L^b\) 为足够大的固定对数次方。展开 \(\mu^2(m)=\sum_{j^2\mid m}\mu(j)\)。对于一阶、二阶 \(t=1,2\)，对应函数绝对值至多 \(O(L^t\tau(m)^t)\)。故 \(j>B\) 贡献至多

\[
L^{t+1}\sum_{j>B}\sum_{\ell\le N/j^2}\tau(j^2\ell)^t
\ll NL^{t+2^t}\sum_{j>B}\frac{\tau(j^2)^t}{j^2}
\ll NL^{t+2^t}B^{-1/2}.
\]

这里用 \(\tau(j^2\ell)\le\tau(j^2)\tau(\ell)\) 和 \(\sum_{\ell\le X}\tau(\ell)^t\ll X(1+\log X)^{2^t-1}\)。选取 \(b\) 足够大即可吸收。

**BV 加权累计。** 当 \(j\le B\)，模数 \(q=[\ell,j^2]\le R^tB^2\)。一阶要求 \(RB^2\) 在 BV 水平下，二阶要求 \(R^2B^2\) 在 BV 水平下；定理给出的固定幂次余量保证两点。

由于 \(j,\ell\) 都平方自由，\(q\) 中指数为 1 的素因子必须在 \(\ell\) 中；指数为 2 的素因子必须在 \(j\) 中，但可选择是否在 \(\ell\) 中。按 \(q\) 收集后，二阶系数至多 \(O(L^2 4^{\omega(q)})\)。若 \((q,N)>1\)，则相关 \(\Lambda(n)\) 只能来自以 \(N\) 的素因子为底的素数幂，每模数总权 \(O(L^2)\)，结合 \(q\ll N^{1/2-\delta'}\) 与 \(4^{\omega(q)}\ll_\varepsilon q^\varepsilon\) 可吸收。

对于通常算术级数误差 \(E_q\)，使用 \(|E_q|\ll NL/q\) 和 \(\sum_{q\le x}16^{\omega(q)}/q\ll\log^{16}x\)，由 Cauchy–Schwarz，

\[
\sum_q4^{\omega(q)}|E_q|
\le
\left(\sum_q|E_q|\right)^{1/2}
\left(\sum_q16^{\omega(q)}|E_q|\right)^{1/2}.
\]

取足够大的 BV 节约指数后，总误差为 \(O_{A_0}(N/L^{A_0})\)。

**Euler 主项的长 \(j\) 扩展。** 对平方自由 \(j,\ell\)，

\[
\varphi([\ell,j^2])=
\frac{j\varphi(j)\varphi(\ell)}{\varphi((j,\ell))}.
\]

由 \(\varphi((j,\ell))\le\sum_{d\mid j,d\mid\ell}\varphi(d)\)，

\[
\sum_{\substack{\ell\le R^2\\d\mid\ell\\\mu^2(\ell)=1}}
\frac{3^{\omega(\ell)}}{\varphi(\ell)}
\ll\frac{3^{\omega(d)}}{\varphi(d)}L^3.
\]

所以 \(j>B\) 的主项扩展尾部至多

\[
NL^{t+3}\sum_{j>B}\frac{4^{\omega(j)}}{j\varphi(j)}
\ll NL^{t+3}B^{-1/2}.
\]

**主项解释。** 最终平方自由主项的除数指标 \(\ell\) 对应系数

\[
\sum_{\substack{j\ge1\\(j,N)=1}}
\frac{\mu(j)}{\varphi([\ell,j^2])}
=A\prod_{p\mid\ell}\frac{1/p}{1-a_p}.
\]

这是因为 \(p\nmid\ell N\) 的局部因子为 \(1-a_p\)，\(p\mid\ell\) 的局部因子为 \(1/(p-1)-1/[p(p-1)]=1/p\)。这正是第一节平方自由局部乘积测度对 \(1_{\ell\mid m}\) 的期望乘以 \(A\)。

无 \(\mu^2\) 时则是 \(1/\varphi(\ell)=\prod_{p\mid\ell}1/(p-1)\)。由 CRT 局部乘积结构即得到两定理。

**限制。** 统一误差为绝对的 \(O(N/L^{A_0})\)。当 \(r\) 很大、\(v_r\) 很小时，它不必是 Gram 对角元的相对小量。因此不据此宣称整个高维 Gram 矩阵都有一致相对谱精度。

## 3. 任意分数抽取单调消耗平方自由正余量

令

\[
V_\theta(m)=1+
\sum_{\substack{1<r\le R\\(r,N)=1}}
\theta_r\mu^2(r)f_r(m),
\quad0\le\theta_r\le1.
\]

B7 允许将这些比例的低原始导子抽取，余下 \(1-\theta_r\) 留在剩余项中。

若 \(V_\theta\ge0\)，则

\[
\sum\Lambda\mu V_\theta
\le\sum\Lambda\mu^2 V_\theta
=NA\left(1+\sum_{1<r\le R}\theta_rh_r\right)
+O_A(N/L^A).
\]

由于

\[
\sum_{\substack{r\ge1\\(r,N)=1}}\mu^2(r)h_r
=\prod_{p\nmid N}(1+h_p)=\frac1A,
\]

定义 \(\theta'_r=0\) 对 \(r>R\)，平方自由上界所留正余量精确为

\[
\boxed{B_\theta(N)
=1-A\left(1+\sum_{1<r\le R}\theta_rh_r\right)
=A\sum_{\substack{r>1\\(r,N)=1}}\mu^2(r)(1-\theta'_r)h_r.}
\]

它非负，且对任何允许的 \(r\) 严格随抽取比例增加而减少；未抽取时 \(B_0=1-A\)。可用主项从 \(N\mathfrak S(N)(1-A)\) 变为 \(N\mathfrak S(N)B_\theta(N)\)。

若 \(V_\theta\) 可能为负，则通常只能使用 \(\mu V_\theta\le\mu^2|V_\theta|\)，而

\[
\sum\Lambda\mu^2|V_\theta|
=\sum\Lambda\mu^2V_\theta+
2\sum\Lambda\mu^2(V_\theta)_-.
\]

这种绝对值上界不会改善余量。

**点态下降不等于渐近下确界必然严格下降。** 例如仅抽取 \(r=3\)，固定 \(0<t<1\)，令 \(\theta_3=t\)。此时 \(V_\theta=1+t f_3\ge0\)。当 \(3\nmid N\) 时，\(B_\theta\ge A(1-t)h_3\gg_t1\)，故 \(L\mathfrak S(N)B_\theta(N)\to\infty\)。当 \(3\mid N\) 时没有该导子可抽取，原余量不变。primorial 达界序列仍给出

\[
\liminf_{2\mid N\to\infty}L\mathfrak S(N)B_\theta(N)=e^\gamma.
\]

故点态单调与渐近锐常数下降需要区分。

## 4. 固定完整素因子格的锐常数

令 \(P_0\) 为固定奇平方自由整数。完整抽取 \(P_0\) 中不整除 \(N\) 的素因子格后，余量为 \(1-\prod_{p>2,p\nmid NP_0}(1-a_p)\)。则

\[
\boxed{
\liminf_{\substack{N\to\infty\\2\mid N}}
L\mathfrak S(N)
\left(1-\prod_{\substack{p>2\\p\nmid NP_0}}(1-a_p)\right)
=e^\gamma\prod_{p\mid P_0}\frac{p-2}{p-1}.}
\]

证明：覆盖素因子的成本 \(\log(NP_0)=L+O(1)\)，前轮分数背包估计仍给漏权下界 \((1-o(1))/(L\log L)\)。沿使左侧有界的序列，除固定 \(P_0\) 外，几乎所有 \(p\le L^{1-\varepsilon}\) 都必须整除 \(N\)，额外遗漏素数的倒数和为 \(o(1)\)。因此

\[
\mathfrak S(N)\ge
(1-o(1))e^\gamma(1-\varepsilon)\log L
\prod_{p\mid P_0}\frac{p-2}{p-1}.
\]

令 \(\varepsilon\to0\) 得下界。取 \(N_x=\prod_{p\le x,p\nmid P_0}p\)，\(\log N_x\sim x\)，补上 \(P_0\) 后覆盖全部低于 \(x\) 的素数，平方自由余量与 primorial 同阶，奇异级数恰好少了上述固定乘积，得到达界。

完整抽取 \(r=3\) 时锐常数为 \(e^\gamma/2\)，而固定比例 \(t<1\) 时仍为 \(e^\gamma\)。

## 5. 真实平方自由测度下的符号协方差

定义真实概率测度

\[
T_N=\sum_{n<N}\Lambda(n)\mu^2(m)=NA+O_A(N/L^A),\quad
\mathbf P_N(m)=\frac{\Lambda(N-m)\mu^2(m)}{T_N}.
\]

支撑上 \(Y(m)=\mu(m)\in\{-1,1\}\)。记

\[
\ell_N=\mathbf E_NY=L_\mu(N)/T_N,
\quad \operatorname{Var}_N(Y)=1-\ell_N^2,
\]

并定义 \(z_r=\mathbf E_N[(Y-\ell_N)g_r]\), \(r>1\)。

由真实 Gram 定理及齐次缩放，

\[
\operatorname{Var}_N(G_\theta)=
\sum_{r>1}\theta_r^2v_r
+O_{A,\delta}(\|\theta\|_\infty^2/L^A).
\]

Cauchy–Schwarz 因而给出

\[
\boxed{
\left|\sum_{r>1}\theta_r z_r\right|
\le
\sqrt{1-\ell_N^2}
\left(\sum_{r>1}\theta_r^2v_r+
\frac{C_{A,\delta}\|\theta\|_\infty^2}{L^A}\right)^{1/2}.}
\]

这不是独立性。它表示当 \(\ell_N\) 接近 \(1\) 或 \(-1\) 时、且权重方差足够小，真实符号协方差必然受到压制。

对有限导子子集 \(\mathcal T\)，令 \(v_{\min}=\min_{r\in\mathcal T}v_r\)，代入 \(\theta_r=z_r/v_r\) 可得

\[
\boxed{
\sum_{r\in\mathcal T}\frac{|z_r|^2}{v_r}
\le (1-\ell_N^2)
\left(1+\frac{C_{A,\delta}}{L^Av_{\min}}\right).}
\]

若 \(v_{\min}\) 具有固定对数幂下界，该式给出有效的近 Bessel 预算。对多项式规模导子区间，绝对 Gram 误差不保证该修正小量，应直接使用前一个统一协方差不等式。

利用

\[
f_r=\prod_{p\mid r}(g_p+h_p)
=\sum_{d\mid r}h_{r/d}g_d,
\]

有 \(F_\theta=\sum_d\gamma_d g_d\)，其中

\[
\gamma_d=\sum_{\substack{r\in\mathcal R_R\\d\mid r}}\theta_rh_{r/d},
\qquad |\gamma_d|\le\|\theta\|_\infty/A\ll\|\theta\|_\infty.
\]

所以

\[
\mathbf E_N[YF_\theta]=
\ell_N\mathbf E_NF_\theta+\sum_{d>1}\gamma_dz_d.
\]

真正未知的输入正是一阶符号均值 \(\ell_N\) 及中心符号投影 \(z_d\)。对非负权 \(V\)，更直接的精确关系为

\[
\sum\Lambda\mu V=\sum\Lambda\mu^2V-
2\sum_{\substack{m<N\\\mu(m)=-1}}\Lambda(N-m)V(m).
\]

要超越平方自由上界，需要最后一项的下界或其他剩余项的有号抵消。

仅知道所有无符号 Gram 恒等式不能推出符号所需信息。例如，在保持方自由支撑及全部无符号数据不变时，形式地替换符号为 \(Y\equiv+1\)，上述所有无符号 Gram 仍成立，负符号质量却为零。这是信息不足的抽象反例，而非真 Möbius 反例。

## 6. 负权抽取的最优 Gram–Cauchy 预算

令低导子抽取权为 \(\theta_r=-\beta_r\le0\)。平方自由基准的代数增益为

\[
NA\sum_r\beta_rh_r.
\]

剩余项必须多承担对应有号相关 \(\sum_r\beta_r\sum_{n<N}\Lambda(n)\mu(m)f_r(m)\)。

若仍用普通 Gram 及绝对 Cauchy–Schwarz，则新增主项风险预算为

\[
N\sqrt{A\sum_r\beta_r^2w_r}.
\]

同一估计机制下的最优收益成本比精确为

\[
\boxed{
\sup_{\beta\ne0}
\frac{\sqrt A\sum_r\beta_rh_r}{\sqrt{\sum_r\beta_r^2w_r}}
=\sqrt{A\sum_r h_r^2/w_r}.}
\]

等号由 \(\beta_r\propto h_r/w_r\) 给出，统一缩放可满足有限系数限制及 \(1-\sum\beta_rf_r\ge0\)。

逐素数

\[
h_p^2/w_p=\frac{p-2}{(p^2-p-1)^2}<h_p,
\]

故

\[
A\sum_{r>1}h_r^2/w_r
\le A\left(\prod_{p\nmid N}(1+h_p^2/w_p)-1\right)<1-A.
\]

于是最优收益成本比小于 \(\sqrt{1-A}<1\)。它只是对该绝对误差认证机制的结论，不证明真实新增负权相关一定达到预算，也不排除以更强 signed 信息取得净收益。

沿极端 primorial 序列 \(N=\prod_{p\le x}p\)，

\[
\sum_{p>x}h_p^2/w_p\sim\sum_{p>x}p^{-3}
\sim1/(2x^2\log x).
\]

故即便允许所有导子，最优主项收益成本比也仅为

\[
(1+o(1))/(x\sqrt{2\log x})
\asymp1/(\log N\sqrt{\log\log N}).
\]

## 7. 有限验证与当前边界

已实际用 V8 执行精确 CRT Gram 核验（整数交叉相乘），以及任意分数权的除数展开和中心基转换核验。

- 局部 CRT 素数集合：3、5、7、11；模数 1334025。
- 普通单位剩余类：554400；平方自由剩余类：424555。
- 普通 Gram 256 组、方自由 Gram 256 组、中心 Gram 256 组、一阶均值 16 组，全部通过。
- 对 N=202、R=80 的 201 组整数点，F 的短除数展开最大误差 8.88e-16；G 的短除数展开最大误差 2.22e-15；中心基转换最大误差 1.78e-15。

完整复跑脚本和实际回执在同目录。没有实际运行 Lean，故不把解析数论证明或 CRT 恒等式标记为 Lean 已形式化。CRT 有限测试不替代第二节的 BV 渐近证明。

最终边界：

- 任意分数抽取的平方自由余量 \(A\sum_{r>1}(1-\theta'_r)h_r\) 已确定。
- 普通 Gram 对角为 \(w_r\)，方自由中心 Gram 对角为 \(v_r\)。
- 符号未由这些无符号矩决定。仍需要非平凡局部权下 \(\mu=-1\) 的真实质量下界，中心符号投影的联合单边约束，或高导子双曲余量与低导子符号投影的实际抵消。

不声称由本轮得到强哥德巴赫猜想。
