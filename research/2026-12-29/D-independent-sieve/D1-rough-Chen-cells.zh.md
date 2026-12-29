# D1：粗糙 Chen 表示的四坐标非集中（无条件）

2026-12-29。面向内部审稿的推论。本文没有证明强哥德巴赫，也不声称文献首创。它加强的是**假如某个偶数的素数对很少，其真实、恰有两个素因子的替代表示必须分布得多广**。没有使用 GRH，没有独立性假设。

## 1. 定量陈述

令 $N$ 为充分大偶数，$L=\log N$，$S(N)=2C_2\prod_{\ell\mid N,\ell>2}(\ell-1)/(\ell-2)$，其中 $C_2=\prod_{\ell>2}(1-1/(\ell-1)^2)$，乘积均遍及素数。$G(N)=\#\{p\text{ 素}:N-p\text{ 素}\}$（按首端计，不除二）。取 $H=\lceil N^{2/3}\rceil$，任意整数 $1\le Q\le N^{1/16}$，不要求平方自由或与 $N$ 互素。取所有半开格
$$p\in[iH,(i+1)H),\quad r\in[2^j N^{1/8},2^{j+1}N^{1/8}),\quad (r,s)\equiv(a,b)\pmod Q,$$
其中 $0\le p<N$，$N^{1/8}\le r<\sqrt N$，$(ab(N-ab),Q)=1$。为统一举例，后文丢弃 $p<N^{1/3}$ 与 $N-p<N^{1/3}$ 的表示，所失至多 $2\lceil N^{1/3}\rceil$；它们的某些格子可以为空。记
$$M=M_N(Q)=\phi(Q) Q\prod_{\ell\mid Q}(1-\nu_N(\ell)/\ell), \qquad
\nu_N(\ell)=\begin{cases}1&\ell\mid N,\\2&\ell\nmid N.\end{cases}$$
约定 $Q=1$ 时 $M=1$。$M$ 正好是可容许的有序类对 $(a,b)$ 总数，见 §3。

**定理。** 存在绝对 $c_0,c_1,c_2>0$，对每个充分大的偶数 $N$，下列二者至少一项成立：
1. $G(N)\ge c_0 S(N)N/L^2$；
2. **对每个**上述 $Q$，有至少 $c_1(N/H)LM$ 个不同四坐标格，各自包含至少 $c_2 S(N)H/(ML^3)$ 个表示
$$N=p+rs,\qquad p,r,s\text{ 均为真素数},\quad N^{1/8}\le r<s,\quad (prs,N)=1.$$
且 $N^{1/3}\le p\le N-N^{1/3}$。各格使用同一批真实表示作投影，选中的好格可以随模数改变。不承诺预先指定的任一格或任一剩余类有解；不表明任一偶数真的落在第一项以外。数量、常数不依赖 $Q$。幂次保证每个“好格”中的下界随 $N$ 增长，即便最大 $Q$ 亦然。

## 2. 来源核查：确有同一批粗糙、平方自由的 Chen 表示

使用 Bordignon、Johnston、Starichkova，[论文全文](https://arxiv.org/pdf/2207.09452)，§5 式 (104)–(109)、引理 37、§9 定理 3 证明。注意：仅引用“素数加至多两素数”这句定理**不能推出**这里的粗糙性。须取其实际估计的筛组合。

按该文 $z=N^{1/8}$，$y=N^{1/3}$，$A=\{N-p:p\le N,\ p\nmid N,\ p\text{ 素}\}$，$P(w)$ 为所有不整除 $N$ 且小于 $w$ 的素数之积。所有 $m\in A$ 均与 $N$ 互素，故 $(m,P(z))=1$ 就是没有任何小于 $z$ 的素因子。写
$$W=S(A,P(z))-\tfrac12\!\sum_{z\le q<y,\ q\nmid N} S(A_q,P(z))-\tfrac12S(B,P(y)),$$
其中 $B$ 是 $N-u v w$ 的集合，$z\le u<y\le v\le w$ 为素数，$uvw<N$，$(uvw,N)=1$。引理 37 给下界的右端为 $W-2N^{7/8}-N^{1/3}$；§9 正是对该右端逐项下/上估计，得到 $\gg S(N)N/L^2$（论文 $U_N=e^{-\gamma}S(N)$）。因此此次需要的是 $W\gg S(N)N/L^2$，而不是倒推“因为 $\pi_2$ 大所以 $W$ 大”。

下面独立校验筛权。前两项中，每个粗糙 $m$ 的权为 $1-k(m)/2$，$k$ 是落入 $[z,y)$ 的**相异**素因子个数，不粗糙者权为零。$m=1$ 至多一项。粗糙而非平方自由的 $m$ 至多
$$\sum_{d\ge\lceil z\rceil}^{\lfloor\sqrt N\rfloor}\lfloor N/d^2\rfloor=O(N/z).$$
这些 $m$ 的正权最多是 1。对余下平方自由 $m<N$，若 $k\ge2$，权非正；若 $k=0$，不可能有三个均 $\ge y$ 的因子，因为 $y^3=N$；若 $k=1$ 且有至少三个因子，只能是 $m=u v w$，$z\le u<y\le v<w$。对应的 $p=N-m$ 若 $p\ge y$，则 $p\in B$ 且 $(p,P(y))=1$，其在最后一项的 $-1/2$ 抵掉 $+1/2$。不同 $m$ 给不同 $p$，无需把同一个 $B$ 元素扣两次；$p<y$ 共 $O(y)$ 个。于是
$$W \le G(N)+T(N)+O(N^{7/8}+N^{1/3}),$$
其中 $T$ 仅计定理第二项定义的 $\{p,r,s\}$（按 $r<s$ 唯一记数）。这里已容许再丢弃两端长度 $N^{1/3}$；若某素因子 $r\mid N$ 同时 $r\mid N-p$，必有 $p=r\mid N$，原 $A$ 即无此项。故对某绝对 $c>0$，$G+T\ge cS(N)N/L^2$。若第一项以 $c_0=c/2$ 失败，则 $T\ge(c/2)S(N)N/L^2$。这是陈氏下界唯一使用处。

## 3. 每一格的真素数上界：不能拿全局平均来除 $M$

对任意单位 $a\bmod Q$，模 $\ell\mid Q$，$b$ 需要避开 $0$ 和 $N/a$，两者重合当且仅当 $\ell\mid N$。中国剩余定理（包括素数幂的自由提升）给出 $M$ 的公式；$N$ 偶使 $\ell=2$ 永无局部矛盾。所计素数 $p,r,s>Q$，故每个表示均自动落入某一可容许格。取 $r$ 落入固定壳 $[R,2R)$、$r\equiv a\bmod Q$。由 Brun–Titchmarsh 的区间上界（[Montgomery–Vaughan, *The large sieve*](https://doi.org/10.1112/S0025579300004708)，Theorem 2）及 $R\ge N^{1/8}$、$Q\le N^{1/16}$，
$$\sum_{R\le r<2R,\ r\equiv a\bmod Q,\ r\ {\rm prime}}\frac1r
 \ll \frac{1}{\phi(Q)\log(R/Q)}\ll\frac1{\phi(Q)L}.$$
端点舍入只改绝对常数；$Q=1$ 也可直接用 Chebyshev 上界。

固定一个这样的 $r$，令 $s=b+Qk$。$p=N-rs$ 落入固定长度 $H$ 的区间只给 $k$ 一个长度 $K=H/(rQ)$ 的区间，端点与长短无关，上筛可用完整的长 $K$ 区间作上界。对原始格限制 $r<\sqrt N$ 有 $K\ge N^{5/48}$，又 $K\ll N$。取 $w=K^{1/200}$。我们计的两数 $b+Qk$ 和 $N-r(b+Qk)$ 均为大于 $w$ 的素数，必通过所有 $\ell<w$ 的筛。对于 $\ell\nmid Q$ 且 $\ell<w<r$，这两条线性式的禁类数为 $\nu_N(\ell)$；对于 $\ell\mid Q$，可容许 $(a,b)$ 保证禁类数为零。从而该 $r$ 的合格 $k$ 数至多
$$\ll K \prod_{\ell<w,\,\ell\nmid Q}(1-\nu_N(\ell)/\ell)
 \ll \frac{H S(N)}{r Q L^2}\prod_{\ell\mid Q}(1-\nu_N(\ell)/\ell)^{-1}.$$
末式使用 Mertens 乘积和 $w$ 的固定幂尺度：常规两根因子的乘积为 $O(1/\log^2w)$；$\ell=2$ 单独处理；每个奇素 $\ell\mid N$ 的局部修正为 $(\ell-1)/(\ell-2)$。将遗漏的 $\ell\mid Q$ 逆因子扩至所有 $\ell\mid Q$ 只增大右侧。这里不能把两个剩余类看作相互独立，否则会归一化错误。

为明确第一个 $\ll$ 有统一常数：设 $D=K^{1/10}$，$v_\ell\in\{0,1,2\}$ 为禁类数且 $v_\ell<\ell$，只筛 $\ell<w$。标准 Selberg 二次上筛为
$$\frac{K}{G(D)}+O(D^2(1+\log D)^2),\quad G(D)=
 \sum_{d\le D,\,d\mid\prod_{\ell<w,\,v_\ell>0}\ell}
 \ \prod_{\ell\mid d}\frac{v_\ell}{\ell-v_\ell}.$$
简证：每个平方自由模 $d$ 出现 $\prod_{\ell\mid d}v_\ell$ 个禁类组合，每类区间误差至多 1。把 Selberg 平方权展开，对角化主项，最优主项为 $K/G(D)$，系数 $|\lambda_d|\le1$；故误差绝对值至多 $(\sum_{d\le D}2^{\omega(d)})^2\le D^2(1+\log D)^2$。对角化的具体公式见附录。把全 Euler 乘积归一化为随机平方自由 $d$，素数 $\ell$ 独立进入概率 $v_\ell/\ell$（纯有限乘积恒等式，和素数随机性无关）。$\mathbb E\log d\le 2\sum_{\ell<w}\log\ell/\ell\le2\log w+O(1)$，故 Markov 得 $\Pr(d\le D)\ge1/2$，从而 $G(D)\ge\tfrac12\prod_{\ell<w}(1-v_\ell/\ell)^{-1}$。误差因 $D=K^{1/10}$ 为 $o(K/\log^2K)$；而允许密度乘积至少 $\gg1/\log^2K$（最坏情况为所有奇素数删除两类、2 删除一类），故统一吸收。

把固定 $r$ 上界乘相应倒数素数和，得到**每格**上界
$$U = C\, \frac{S(N)H}{M L^3}.$$
它不是全局上界的平均；壳、两个模类和短区间是同时指定的。

## 4. 容量计数、尺度检验、反例检验

位置格数 $\lceil N/H\rceil$，壳数 $\asymp L$，所以总格数 $B\asymp(N/H)LM$。若 $T\gg S(N)N/L^2$，取固定足够小的 $\tau=c_2S(N)H/(M L^3)$，则所有 $<\tau$ 的格贡献至多 $B\tau\le T/2$；余下格每个不超过 $U$，其数至少 $T/(2U)\gg(N/H)LM$。两种尺度相乘确为 $S(N)N/L^2$。推论：从全部可容许格中任意（甚至事后、自适应）删掉 $\eta B$ 个格，$\eta$ 为足够小的绝对常数，仍保留 $\gg S(N)N/L^2$ 个真实混合表示。

边界检查：排除 $\ell\mid N$ 时 $b\equiv0$ 与 $N/a$ 重合；$Q$ 含素数幂时由 CRT 提升；$N-p=r^2$ 不计，$r<s$ 杜绝双计。每格给真计数下界与“事先指定的一个格有解”并不等价；例如 $N\equiv0\pmod{2}$ 与 $Q=3$ 不能把 $ab\equiv N\pmod3$ 当作允许格。仅把正质量均匀放在一固定比例格、留出其余格，便反驳从容量推“全部格都好”。即便每个格都有 $p+rs$，也不推出有一个 $p+p'$；筛法奇偶障碍没有消失。

## 5. 相对已有结果的定位

[项目 B05](../05-quotient-and-parity/overview.zh.md) 对大量 $N$ 的混合分支平均质量作下界；[B32](../32-large-prime-marker/B32/B32-grh-semiprime-sieve-and-marker-obstruction-zh.md) 是 GRH 下带权半素数的显式上筛；[B38](../38-two-large-cofactor/B38/B38-true-two-large-cofactor-weighted-lower-GRH-zh.md) 涉及不同的余因子标记。D1 是**逐个偶数的二择一**，目标是四个坐标同时非集中，并非让原误差项取得所需符号。文献中已有 Chen 短区间与算术级数定理（例如 BJS 文末引 Lu–Cai 1998/1999）；本稿不声称优于它们的逐区间或指定类结论，也没有为末两因子的特定类对证明下界。较新的 [Grimmelt–Teräväinen](https://arxiv.org/abs/2508.16400) 研究两个 Chen 素数的 Goldbach 例外集，命题不同。以上 D1 可作真实替代分支后续方案的容量约束，不是独立发表价值已确立的定理。

### 附录：上筛二次型

记 $g(d)=\prod_{\ell\mid d}v_\ell/\ell$，$h(d)=\prod_{\ell\mid d}v_\ell/(\ell-v_\ell)$（仅保留 $0<v_\ell<\ell$ 的素数）。因 $1/g(t)=\sum_{e\mid t}1/h(e)$ 对平方自由 $t$ 成立，归一化主项
$\sum_{d,e}\lambda_d\lambda_e g([d,e])=\sum_t y_t^2/h(t)$，其中 $y_t=\sum_{t\mid d}\lambda_d g(d)$；$\lambda_1=1$ 等价于 $\sum_t\mu(t)y_t=1$。取 $y_t=\mu(t)h(t)/G(D)$（筛因子集内 $t\le D$）得到所述主项。反演给
$|\lambda_d|=\prod_{\ell\mid d}(1-g(\ell))^{-1}\sum_{j\le D/d,(j,d)=1}h(j)/G(D)\le1$，这里 $j$ 同样限平方自由筛因子。最后不等式由将满足条件的 $j$ 与每个 $d$ 的因子相乘都不超过 $D$ 得到。区间误差和取绝对值，不依赖首端位置。