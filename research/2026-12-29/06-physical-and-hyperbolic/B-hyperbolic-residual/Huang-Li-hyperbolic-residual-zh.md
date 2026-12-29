# Huang–Li 双曲截断修复、带符号单侧剩余量与 Wu–Li 短除数障碍

2026-12-29｜B 线续研，主审整理。**未证明哥德巴赫猜想。** 以下为有完整推导的条件性充分目标及无条件辅助定理。对原论文的端点修复不否定原条件定理，不声称出版优先权。

## 1. 审稿定位：漏掉的补除数截断

参考 Jing-Jing Huang、Huixi Li, [On the connection between the Goldbach conjecture and the Elliott-Halberstam conjecture, arXiv:2005.03811v2](https://arxiv.org/pdf/2005.03811v2)，§3.2、(10)–(12)、(18)、(22)、Lemma 1/2。原文(18)的最后一次换序把内层端点写成 $n<N$；§3.2 后续同样延续此端点。主审已核对原文。

写 $m=N-n$，$G_\Lambda(N)=\sum_{n<N}\Lambda(n)\Lambda(N-n)$。实 $\alpha>1$，定义
$$S_1(\alpha)=\sum_{n<N}\Lambda(n)\mu^2(m)\sum_{d\mid m,d\le\alpha}\mu(d)\log(1/d),$$
$$S_2(\alpha)=\sum_{n<N}\Lambda(n)\mu^2(m)\sum_{d\mid m,d>\alpha}\mu(d)\log(1/d).$$
von Mangoldt 除数恒等式并去掉非平凡素数幂，给 $G_\Lambda=S_1+S_2+O(\sqrt N\log^3N)$。

令 $k=m/d$，$\mu^2(m)\mu(m/k)=\mu(m)\mu(k)$。然而 $d>\alpha$ 等价于 $k<m/\alpha$，即 $n<N-\alpha k$。故严格的长除数式是
$$
S_2=\sum_{k<(N-1)/\alpha}\mu(k)\sum_{\substack{n<N-\alpha k\\n\equiv N\pmod k}}\Lambda(n)\mu(N-n)\log\frac{k}{N-n}.
\tag{1}
$$
原文(18)遗漏内层双曲截断。小整数反例：$N=6,\alpha=2$，正确 $S_2=\log^2 3$；全区间错误展式多出 $n=4,m=2,k=1$ 的 $\log^22$。

漏区亦不能平凡地视作可忽略边界：固定 $X<N\le2X$，令 $\alpha_X=X^\theta$ ($0<\theta<1/2$)，或 $\sqrt X/\log^D X$，$K_X=X/\alpha_X$。独立取真素数 $d\in(.2\alpha_X,.3\alpha_X)$、$k\in(.2K_X,.3K_X)$、$p\in(X,1.5X)$，令 $N=p+dk$。大 $X$ 时 $N$ 偶，$X<N<2X$，$d<\alpha_N$、$k<(N-1)/\alpha_N$、$(k,N)=1$，$m=dk$ 方自由。每个 $(p,d,k)$ 给一个不同的 $(N,n,k)$（$n=p,d=(N-n)/k$），漏区正贡献为 $\Lambda(p)\mu(dk)\mu(k)\log(k/dk)=\log p\log d$。PNT 给三素数盒子 $\gg X^2/\log^3X$ 项，总正质量 $\gg X^2/\log X$；平均每目标达到 $N/\log N$ 尺度。**不宣称全漏区净贡献同号**，其余项可以抵消。

原论文所假设的 $EH_\mu$ 已含可变前缀的最大值，对每个 $k$ 使用正确端点 $N-\alpha k$ 并分部求和，即可修复，故并未否定其定理。

## 2. 接近平方根的单侧标量归约

定义 $L_\mu(N)=\sum_{n<N}\Lambda(n)\mu(N-n)$，
$$A(N)=\prod_{\substack{p>2\\p\nmid N}}(1-1/[p(p-1)]),\qquad
\mathfrak S(N)=2C_2\prod_{p\mid N,p>2}(p-1)/(p-2),$$
$C_2=\prod_{p>2}(1-1/(p-1)^2)$。固定 $A_0>2$，选足够大的固定 $D$，$\alpha=\sqrt N/\log^D N$。

定义一个待控的有号剩余量
$$
\begin{aligned}
\mathcal E_\alpha(N)
=&\sum_{\substack{k<(N-1)/\alpha\\(k,N)=1}}\mu(k)
\left[\sum_{\substack{n<N-\alpha k\\n\equiv N\pmod k}}
\Lambda(n)\mu(N-n)\log\frac{k}{N-n}\right.\\
&\left.\hspace{30mm}-
\frac1{\varphi(k)}\sum_{n<N-\alpha k}\Lambda(n)\mu(N-n)\log\frac{k}{N-n}\right].
\end{aligned}
$$
**无条件主项-剩余量分解：**
$$
G_\Lambda(N)=\mathfrak S(N)(N-L_\mu(N))+\mathcal E_\alpha(N)+O_{A_0}(N/\log^{A_0}N).
\tag{2}
$$

### 短除数部分

$\mu^2(m)=\sum_{j^2\mid m}\mu(j)$，取 $B=\log^b N$, $b\ge2A_0+20$。尾 $j>B$ 用 $\tau(j^2\ell)\le\tau(j^2)\tau(\ell)$ 及 $\tau(j^2)\ll j^{1/2}$：
$$N\log^3N \sum_{j>B}\tau(j^2)/j^2\ll N\log^3N\, B^{-1/2}.$$
小 $j,d$ 的模 $q=[j^2,d]\le\alpha B^2$；方自由 $j,d$ 下同 $q$ 的表示重数≤$\tau(q)$。非互素 $q$ 只可能对应 $n$ 为以 $N$ 的素因子为底的素数幂，贡献 $O(\alpha B\log^3N)$。设 $E_q$ 为普通素数级数误差，使用 $|E_q|\ll N\log N/q$、$\sum_{q\le x}\tau(q)^2/q\ll\log^4x$、BV 的误差指数 $B_0=2A_0+20$，得到
$$
\log N\sum\tau(q)|E_q|\le \log N(\sum|E_q|)^{1/2}(\sum\tau(q)^2|E_q|)^{1/2}
\ll N\log^{(7-B_0)/2}N.
$$
选 $D\ge 2b+C_{\rm BV}(B_0)+1$，保证 $\alpha B^2$ 在 BV 水平以内。于是
$$
S_1=N\sum_{\substack{d\le\alpha\\(d,N)=1}}
\mu(d)\log(1/d)\sum_{\substack{j\le B\\(j,N)=1}}
\frac{\mu(j)}{\varphi([j^2,d])}+O_{A_0}(N/\log^{A_0}N).
$$
延拓 $j$ 至无穷：$\varphi([j^2,d])=j\varphi(j)\varphi(d)/\varphi((j,d))$，用 $\varphi((j,d))\le\sum_{r\mid j,r\mid d}\varphi(r)$，方自由 $d$ 内按 $r\mid d$ 分组，尾部≤$O(\log^2N\sum_{j>B}\tau(j)/(j\varphi(j)))\ll\log^2 N B^{-1/2}$。Euler 因子
$$
\sum_{(j,N)=1}\frac{\mu(j)}{\varphi([j^2,d])}=\frac{A(N) g_N(d)}{\varphi(d)},\quad g_N(p)=\frac{1-1/p}{1-1/[p(p-1)]}=\frac{(p-1)^2}{p^2-p-1}\ (p\nmid N).
$$
Huang–Li Lemma 2, (8)–(9) 在 $\log N\ll\log\alpha$ 下给 $A(N)\sum_{d\le\alpha,(d,N)=1}\mu(d)g_N(d)\log(1/d)/\varphi(d)=\mathfrak S(N)+O(e^{-c\sqrt{\log\alpha}})$。从而 $S_1=N\mathfrak S(N)+O_{A_0}(N/\log^{A_0}N)$。此处只用普通 BV，不需要 EH 假设。

### 长除数部分

$(k,N)>1$ 的项粗估为 $O((N/\alpha)\log^C N)$；其余由 (1) 分离 $\mathcal E_\alpha$ 后交换真前缀，$m=N-n$ 的主系数（$R=m/\alpha$）为
$$
\sum_{\substack{k<R\\(k,N)=1}}\frac{\mu(k)}{\varphi(k)}\log(k/m)
=-\sum_{k<R,(k,N)=1}\frac{\mu(k)}{\varphi(k)}\log(R/k)
-\log\alpha\sum_{k<R,(k,N)=1}\frac{\mu(k)}{\varphi(k)}.
$$
$m>N^{3/4}$ 时 $\log R\gg\log N$，原 Lemma1 的两和分别为 $\mathfrak S(N)+O(e^{-c\sqrt{\log R}})$ 和 $O(e^{-c\sqrt{\log R}})$。严格 $k<R$ 与 $k\le R$ 的差：第一和端点权为0，第二和至多 $1/\varphi(R)$（当R为整数），可吸收。小 $m\le N^{3/4}$ 的截断系数 $O(\log^2N)$，总贡献 $O(N^{3/4}\log^3 N)$；基准主项亦可吸收。故 $S_2=-\mathfrak S(N)L_\mu+\mathcal E_\alpha+O_{A_0}(N/\log^{A_0}N)$，(2)成立。

### 平方自由数计数

$L_\mu(N)\le\sum_{n<N}\Lambda(n)\mu^2(N-n)=A(N)N+O_{A_0}(N/\log^{A_0}N)$。使用同上平方自由展开，$j\le B$ 处普通 BV，尾 $N\log N\sum_{j>B} j^{-2}$、Euler级数尾 $\sum_{j>B}1/\varphi(j^2)\ll(\log\log B)/B$。配合 $\mathfrak S(N)\ll\log\log N$（可在误差参数处再增加1），得到
$$G_\Lambda(N)\ge N\mathfrak S(N)(1-A(N))+\mathcal E_\alpha(N)-O_{A_0}(N/\log^{A_0}N).$$

## 3. 可用正余量的锐常数

**定理：**
$$\liminf_{2\mid N,\ N\to\infty}(\log N)\mathfrak S(N)(1-A(N))=e^\gamma.$$
主审独立提出锐常数并与代理复核。设 $L=\log N$，$a_p=1/[p(p-1)]$（奇素数），$D_N=1-A(N)$。

(1) 成本 $\sum_{p\mid N}\log p\le L$，每素因子的价值/成本 $a_p/\log p$ 随 $p$ 严降。选最长奇素数前缀 $p\le x$，成本≤L，但加入下一素数 $p_+$ 超L。分数背包估计：用前缀的漏选成本与后续选中成本配比，后续单位成本价值至多 $a_{p_+}/\log p_+$，前缀漏选价值不小于同一比率乘漏选成本。因此总选中值≤前缀值+$a_{p_+}$。PNT 给 $x,p_+\sim L$，尾 $\sum_{p>x}a_p\sim1/(x\log x)$，下一项 $o(1/(L\log L))$。故未选值至少 $(1-o)/(L\log L)$，又 $1-\prod(1-a_p)\ge1-e^{-\sum a_p}$，得
$$D_N\ge(1-o)/(L\log L).$$

(2) 沿任意 $L\mathfrak S(N)D_N$ 有界序列，由 $\mathfrak S\gg1$ 得 $D_N=O(1/L)$；未选 $p$ 均有 $D_N\ge a_p$，所以全部 $p<c\sqrt L$ 已选。Mertens 得 $\mathfrak S\gg\log L$，再得 $D_N=O(1/(L\log L))$，且 $\sum_{p\nmid N}a_p\le-\log(1-D_N)=O(D_N)$。对任意固定 $\varepsilon>0$，$y=L^{1-\varepsilon}$，漏掉的 $p\le y$ 满足
$$\sum_{p\le y,p\nmid N}1/p\le y\sum_{p\nmid N}a_p=o(1).$$
故补齐小素数对奇异级数的相对改变为 $1+o(1)$。Euler 乘积
$$2C_2\prod_{3\le p\le y}\frac{p-1}{p-2}
=\prod_{p\le y}(1-1/p)^{-1}\prod_{p>y}(1-1/(p-1)^2)
\sim e^\gamma\log y.$$
于是 $\mathfrak S(N)\ge(1-o)e^\gamma(1-\varepsilon)\log L$。结合 (1)，再令 $\varepsilon\downarrow0$，下界成立。

(3) primorial $N=\prod_{p\le x}p$ 上 $\log N\sim x$、$\mathfrak S(N)\sim e^\gamma\log x$、$D_N\sim1/(x\log x)$；达到 $e^\gamma$。这与原 Corollary 1 使用的粗 $1/\log^2N$ 余量不同，但不声称原定理错误。

## 4. 一个新的精确单侧充分目标，而非已证估计

固定 $\eta>0$。如果任意充分大的偶数满足
$$
\boxed{\mathcal E_\alpha(N)\ge-(e^\gamma-\eta)\frac{N}{\log N},\qquad \alpha=\frac{\sqrt N}{\log^D N},}
$$
则 $G_\Lambda\ge\eta N/(2\log N)$，除去 proper prime powers 的 $O(\sqrt N\log^3 N)$，真有序表示 $r(N)\gg_\eta N/\log^3N$。**此标量界尚未证明。**

一个较强的充分条件：令
$$D_\mu(k,y)=\sum_{n\le y,n\equiv N\pmod k}\Lambda(n)\mu(N-n)-\varphi(k)^{-1}\sum_{n\le y}\Lambda(n)\mu(N-n).$$
只需 $\sum_{k<(N-1)/\alpha,(k,N)=1}\max_{y<N-\alpha k}|D_\mu(k,y)|=o(N/\log^2N)$，由分部求和给 $\mathcal E_\alpha=o(N/\log N)$。这是固定余类 $a=N$、正确三角域、平方根乘对数幂模数的充分估计，且真正目标仅为单侧带权总和。原 Huang–Li 广泛 $EH_\mu$ 足以推出这些要求，不声称各假设严格逻辑不等价或已证明较弱条件。

## 5. Wu–Li 同权与短除数逼近障碍

前轮方自由权重 W 的参数 $(\kappa_1,\sigma_1)=(100/1149,1/3)$，$(\kappa_2,\sigma_2)=(50/309,183/766)$。其 $U_W-L_W=8r(N)+O(N^{1/3})$，$\lambda=\mu$ 在该支持上。前轮上筛对宏观端点可将 $L_W=\sum_{p\ prime}W(N-p)\mu(N-p)$ 改写为 $\frac1{\log N}\sum_{n<N}\Lambda(n)\mu(N-n)W(N-n)+o(\mathfrak S(N)N/\log^2N)$：小首端 $p<N/\log^B N$ 的真素数数目 $\ll N/\log^{B+1}N$，余端 $\log p=\log N+O(\log\log N)$、PP/P-P2 上筛总量 $O(\mathfrak S N/\log^2N)$、proper powers 低阶。两条充分靶不同；(4)保证的 $r(N)\gg N/\log^3 N$ 不必推出旧W阈值，W阈值也不推出整个EH或本轮E。

**五点刚性引理。** 固定 $N^{.38}\le K\le N^{.62}$，任意 $F(m)=\sum_{d\mid m,d\le K}c_d$。选不同与 N 互素的真素因子 $p_1\asymp N^{.31},p_2\asymp N^{.32},p_3\asymp N^{.37}$，使 $m_{123}=p_1p_2p_3\asymp .5N$。再选 $q_i\asymp N/(2p_i)$ 为素数、$m_i=p_iq_i$，以及宏观素数 $m_0$（所有因子避开N）。则 $p_i<K$，$q_i>K$、任意两 $p_i p_j>K$，故
$$F(m_1)+F(m_2)+F(m_3)-2F(m_0)-F(m_{123})=0.$$
上一轮 W 权对宏观五点分别为3,3,4,4,0（半素数较大因子>阈值且宏观使 $p_1p_2^2>N$，三素数权0），对应缺陷恰2。系数绝对和6，任意短除数函数至少一点有 $|F-W|\ge1/3$。

**宏观 L1/L2 强化。** 令 $\mathcal M_N=[.4N,.6N]\cap\{m:\mu^2(m)=1,(m,N)=1\}$。随机选真素数 $p_1\in[N^{.305},N^{.31}]$、$p_2\in[N^{.323},N^{.326}]$，按 $1/p_i$ 比例归一，给定它们后均匀选 $p_3\in[.4N/(p_1p_2),.6N/(p_1p_2)]$ 内真素数；给定 $p_i$ 均匀选 $q_i\in[.4N/p_i,.6N/p_i]$ 真素数，$m_0$ 在宏观区间真素数均匀抽。都排除 $N$ 的素因子。各指数分离，$p_3$ 指数约 $[.364,.372]+o$，每对 $p_i p_j>K$，每个 $q_i>K$。保持五点线性缺陷。

PNT 给 $p_1,p_2$ 区间素数倒数和 $\asymp1$；条件 $q_i$ 候选数 $\gg N/(p_i\log N)$。由标记唯一因式分解，$m_1,m_2,m_{123}$ 点概率 $\ll\log N/N$（$m_{123}$ 的两个 $1/p_i$ 与 $p_3$ 的条件概率 $O(p_1p_2\log N/N)$ 抵消）。对于 $m_3$，固定 $r=p_3$，$\Pr(p_3=r)\ll(\log N/N)\#\{p_1,p_2:p_1p_2\asymp N/r\}\ll1/r$，最后一界固定 $p_1$ 由PNT上界 $\ll N/(rp_1\log N)$，求和 $\sum1/p_1\ll1$。再乘 $q_3$ 条件概率 $O(r\log N/N)$ 得同一点概率。$m_0$ 亦然。

令 e=F−W。用带绝对系数权重的五点概率期望
$$2\le \sum_i|b_i|\mathbb E|e(m_i)|\le \sqrt6(\sum_i|b_i|\mathbb E|e(m_i)|^2)^{1/2},\quad b=(1,1,1,-2,-1).$$
分别用边际点概率上界，得
$$\sum_{m\in\mathcal M_N}|F(m)-W(m)|\gg N/\log N,\quad
\sum_{m\in\mathcal M_N}|F(m)-W(m)|^2\gg N/\log N.$$
这个L2是对五点概率的加权Cauchy，不是从全体整数L1直接Cauchy。它阻碍逐点和全体宏观平方自由整数上的短除数逼近；**不直接外推到反射真素数样本** $m=N-p$，也不否定以复杂方法使用 $EH_\mu$ 的可能。

## 6. 复验与文献边界

子代理用V8实查596组截断（正确变换一致，漏端点579组改变）、primorial近似与 $N=2^{40},K=2^{20}$ 的五点例。根另写可执行 Python 独立复核并记录JSON。所有浮点实验只检验恒等式、锐常数趋向及有限模型，不代替证明。此次无新增Lean编译。

参考 Huang–Li 原稿上引链接、Goldston–Yıldırım Lemma 2.1（Huang–Li Lemma1）、普通 BV 和 PNT/Mertens；此前 Wu–Li 权参见仓库05，Wu [arXiv:0709.3764](https://arxiv.org/abs/0709.3764)、Li 2026 [DOI](https://doi.org/10.59277/mrar.2026.28.78.1.2.39)。新增之处为严格边界修复、锐常数及单侧标量误差预算、短除数刚性障碍。剩余的单侧估计未证。
