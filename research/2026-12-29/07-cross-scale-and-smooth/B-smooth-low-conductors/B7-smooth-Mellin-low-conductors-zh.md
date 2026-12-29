# B7：单侧双曲剩余量的平滑化、正 Mellin 谱与原始导子局部化

2026-12-29｜独立研究与主审整理。以下归约无条件，但最终单侧不等式未证，未证明强哥德巴赫猜想。Mathematical source: [Huang–Li, arXiv:2005.03811v2](https://arxiv.org/pdf/2005.03811v2), Lemma 1/2；使用上一轮修正的补除数换序。

## 1. BV 窗口内无 log 双曲余项的消元
记 $L=\log N$, $a_m=\Lambda(N-m)\mu(m)$, $\Delta_k(m)=1_{k\mid m}-1/\varphi(k)$，$k$ 与 $N$ 互素。
$$E_\alpha=-\sum_{k<N,(k,N)=1}\mu(k)\sum_{m<N}a_m\Delta_k(m)1_{m>\alpha k}\log(m/k),$$
$$U_\alpha=\sum_{k<N,(k,N)=1}\mu(k)\sum_{m<N}a_m\Delta_k(m)1_{m>\alpha k}.$$

**定理1。** 固定 $0<\theta<1/2,A_0>0$，适当固定 $D$ 令 $\alpha_*=\sqrt N/L^D$。一致地对 $N^\theta\le\alpha\le\alpha_*$ 有
$$U_\alpha=O_{A_0,\theta}(N/L^{A_0}).$$

真除数项经 $d=m/k$，$\mu(m)\mu(k)=\mu^2(m)\mu(d)$，严格条件 $m>\alpha k\iff d>\alpha$。恢复 $(k,N)>1$ 的非单位项，仅 $\Lambda(N-m)$ 为 $N$ 素因子底的素数幂，并有除数上界 $\tau(m)\ll_\epsilon N^\epsilon$，误差 $O_\epsilon(N^\epsilon L^3)$。利用 $\sum_{d\mid m}\mu(d)=1_{m=1}$，真除数尾等于
$$\Lambda(N-1)-\sum_{n<N}\Lambda(n)\mu^2(N-n)\sum_{d\mid N-n,d\le\alpha}\mu(d)+O_\epsilon(N^\epsilon L^3).$$
上一轮短除数 BV 证明去掉原 $\log(1/d)$ 权重后仍成立（$j\le B=L^b$ 平方自由展开，$[j^2,d]\le\alpha B^2$，加权 BV Cauchy，尾界不变）。得到短和为
$$NA(N)\sum_{d\le\alpha,(d,N)=1}\frac{\mu(d)g_N(d)}{\varphi(d)}+O_{A_0}(N/L^{A_0}),$$
$A(N)=\prod_{p>2,p\nmid N}(1-1/[p(p-1)])$，$g_N(p)=(p-1)^2/(p^2-p-1)$。

令 $b_N(d)=1_{(d,N)=1}\mu(d)g_N(d)/\varphi(d)$。HL Lemma2 在 $\log N\ll\log R$ 给 $B_N(R)=\sum_{d\le R} b_N(d)\log d=B_\infty+O(e^{-c\sqrt{\log R}})$，$B_\infty=-\mathfrak S(N)/A(N)$。$A(N)$ 有统一正下界。分部求和得到
$$\sum_{R<d\le T}b_N(d)=\frac{B_N(T)-B_\infty}{\log T}-\frac{B_N(R)-B_\infty}{\log R}+\int_R^T\frac{B_N(u)-B_\infty}{u\log^2u}\,du.$$
故无log级数收敛且一致尾指数小。固定N，实 $s>0$ 时 Euler 函数 $\sum b_N(d)d^{-s}=\zeta(1+s)^{-1}h_N(s)$，其中
$$h_N(s)=\prod_{p\mid N}(1-p^{-1-s})^{-1}\prod_{p\nmid N}\frac{1-\frac{p-1}{p^2-p-1}p^{-s}}{1-p^{-1-s}}.$$
后一乘积在 $s=0$ 附近收敛，两局部系数差 $1/[p(p^2-p-1)]=O(p^{-3})$，故 Abel 极限 $\sum b_N=0$。一致尾界给短和指数小，真除数项小。

模型项 $\sum_{m<N} a_m\sum_{k<m/\alpha,(k,N)=1}\mu(k)/\varphi(k)$。在 $m>N^{3/4}$，尺度 $m/\alpha\ge N^{1/4}$，HL Lemma1无log版适用；整数端点最多 $1/\varphi(m/\alpha)$。$m\le N^{3/4}$ 由 $\sum_{k\le N}1/\varphi(k)\ll L$ 直接给 $O(N^{3/4}L^2)$。定理成立。

**精确积分消元。** 逐点有 $\log(m/k)1_{m/k>\alpha}=\log\alpha\cdot1_{m/k>\alpha}+\int_\alpha^N1_{m/k>t}dt/t$，包括等号端点。因此
$$E_\alpha=-\log\alpha\,U_\alpha-\int_\alpha^N U_t\frac{dt}{t}
=-\int_{\alpha_*}^N U_t\frac{dt}{t}+O_{A_0}(N/L^{A_0}),$$
后二式在BV窗口成立（初始误差指数多取2）。若 $t\ge(N-1)/3$ 则 $U_t=0$（$k=1$ 偏差零，偶N排k=2）。真正未知标量缩为
$$\int_{\alpha_*}^{(N-1)/3}U_t\,dt/t\le(e^\gamma-\eta)N/L.$$
在 $(N-1)/5<t<(N-1)/3$ 且 $3\nmid N$，只有k3活跃，$U_t=-\sum_{m>3t}\Lambda(N-m)\mu(m)(1_{3\mid m}-1/2)$。普通BV不控制这个二点相关；低尺度累积为零并不能免费外推大尺度（两个相反符号的较高跳点即可形成抽象非零积分，不是真素数反例）。

## 2. 正 Mellin 概率测试
取 $w>0$, $a=\log\alpha_*-w$，保证 $[a-w,a+w]\subset[\theta L,\log\alpha_*]$。取 $b=L+2w$, $h=b-a$。令光滑非负紧支概率密度 $\kappa$ 支在 $[-1/2,1/2]$，缩放 $\kappa_w(v)=w^{-1}\kappa(v/w)$，$\rho_w=\kappa_w*\widetilde\kappa_w$ 是偶概率密度、支撑 $[-w,w]$，谱 $|\widehat\kappa(wt)|^2$。三角核 $T_h(x)=(h-|x|)_+$，$F(s)=(T_h*\rho_w)(s-b)$。

真实 $s=\log(m/k)\le L$ 故始终在三角核左支：
$$F(s)=\int\rho_w(v)(s-a-v)_+\,dv.$$
定义 $\widetilde E=-\sum_{k\le K,(k,N)=1}\mu(k)\sum_m a_m\Delta_k(m)F(\log(m/k))$, $K=\lfloor Ne^{-a+w}\rfloor$。对每v的斜坡等于 $E_{e^{a+v}}+(a+v)U_{e^{a+v}}$，故由定理1及积分恒等式 $\widetilde E=E_{\alpha_*}+O_A(N/L^A)$。

以 $\hat f(t)=\int f(x)e^{-itx}dx$，$\widehat T_h(t)=4\sin^2(ht/2)/t²\ge0$。
令 $M=h-\int |v|\rho_w(v)dv$（$w<h$），
$$d\nu(t)=\frac1{2\pi M}\frac{4\sin^2(ht/2)}{t²}|\widehat\kappa(wt)|²\,dt$$
是正概率测度（总质量由反演 $(T_h*\rho_w)(0)=M$）。写
$$H_b(t)=\sum_{k\le K,(k,N)=1}\mu(k)\sum_{m<N}a_m\Delta_k(m)(m/(ke^b))^{it}.$$
由实核及Fourier反演，
$$E_{\alpha_*}=-M\int\Re H_b(t)d\nu(t)+O_A(N/L^A).$$
因此新单侧充分目标是 $\int\Re H_b(t)d\nu\le(e^\gamma-\eta)N/(ML)$，并未证明。

粗略 $|H_b|\ll NL²$，真除数用 $\sum_{k\le K}N/k$，模型 $\sum1/\varphi(k)\ll L$。光滑性使 $|\widehat\kappa(wt)|²\ll_J(1+w|t|)^{-J}$，$wT\ge1$ 时未归一谱尾 $\ll_J w^{-J}T^{-J-1}$。宽 $w=\varepsilon L$ 时 $K\ll N^{1/2+2\varepsilon}L^D$，截 $|t|\le L^{-1+\beta}$，取J充分大则误差任意对数幂。近平方根窗口 $w=C\log L$，$K\ll\sqrt N L^{D+2C}$，$M\sim L/2$，截 $|t|\le L^\beta/w$，同样有效。后者谱平均所需尺度约 $2(e^\gamma-\eta)N/L²$。这是正概率测试，不是已经可控的谱量。任何重现长度$\asymp L$单位斜率斜坡的有限Fourier测度总变差至少长度的一半（若同时保持正高度则至少该高度）；其一阶绝对矩至少1。仅换平滑核不能免费降掉log尺度。

## 3. 低原始导子双曲核的无条件消元

字符展开必须含非单位修正：$n=N-m$，
$$\Delta_k(m)=\frac1{\varphi(k)}\sum_{\chi\bmod k,\chi\ne\chi_0}\overline\chi(N)\chi(n)-\frac{1_{(n,k)>1}}{\varphi(k)}.$$
因为 $\Lambda(n)$ 非零时为素数幂，$\sum_{(n,k)>1}\Lambda(n)\le L\omega(k)$，$F\ll L$，此误差可粗估 $O(KL^3)$。μ(k)使k方自由，按原始导子 r|k，$k=rd,(r,d)=1$。诱导与原始字符差仅 $(n,d)>1$；每k字符计数与 $1/\varphi(k)$ 抵消，同样粗估 $O(KL^3)$。两个平滑方案 $K\le N^{1-\varepsilon_0}$，故误差任意对数幂可吸收。得到
$$
-\widetilde E=\sum_{1<r\le K,(r,N)=1}\frac{\mu(r)}{\varphi(r)}
\sum_{\chi^*\bmod r}\overline{\chi^*(N)}\sum_{n<N}\Lambda(n)\mu(m)\chi^*(n)J_{r,N}(m)+O_A(N/L^A),
$$
$$J_{r,N}(m)=\int\rho_w(v)\sum_{d<m/(r e^{a+v}),(d,rN)=1}\frac{\mu(d)}{\varphi(d)}\log\frac{m}{r e^{a+v}d}\,dv.$$

固定 $0<\delta<1/2$, $R=N^{1/2-\delta}$, $M_0=N^{1-\delta/2}$. 当 $r\le R,m\ge M_0$，$m/(r e^{a+v})\ge N^{\delta/2}$，由 HL Lemma1 一致
$$J_{r,N}(m)=\mathfrak S(rN)+O(e^{-c_\delta\sqrt L}),\quad \frac{\partial J_{r,N}}{\partial\log m}=O(e^{-c_\delta\sqrt L}).$$
导数为无log Euler 和（积分或几乎处处导数）。不能把逐r小误差直接乘R；用加权最大大筛。对长度T区间I，二进分段乘法大筛
$$\sum_{r\le R}\frac r{\varphi(r)}\sum_{\chi^*}\max_y|S_{\chi,I}(y)|^2\ll L^2(T+R^2)\sum_{n\in I}|u_n|²,$$
$S_{\chi,I}$ 为前缀；Cauchy 的另一因子平方 $\sum_{r\le R}\#\{\chi^*\}/(r\varphi(r))\ll L$。取 $u_n=\Lambda(n)\mu(N-n)$，$\sum |u_n|²\ll TL²$，故
$$\sum_{r\le R}\varphi(r)^{-1}\sum_{\chi^*}\max|S_{\chi,I}|\ll L^{5/2}\sqrt{T(T+R²)}.$$
对大m以 $J-\mathfrak S$ 分部求和，误差 $\ll NL^{7/2} e^{-c_\delta\sqrt L}=O_{A,\delta}(N/L^A)$。小m中 $|J|\ll L²$ 且全变差 $O(L²)$，$\mathfrak S(rN)\ll\log L$，$R²\le M_0$，同一大筛给 $M_0L^{9/2}$，亦低阶。故整个低导子区间可将 $J$ 替成常数 $\mathfrak S(rN)$。

方自由 $r$ 且 $(r,nN)=1$，原始字符和按CRT分解为
$$\sum_{\chi^*\bmod r}\overline\chi^*(N)\chi^*(n)=\prod_{p\mid r}[(p-1)1_{p\mid m}-1].$$
与 $\mathfrak S(rN)/\mathfrak S(N)=\prod_{p\mid r}(p-1)/(p-2)$、$\mu(r)/\varphi(r)$ 结合，得到局部因子
$$f_p(m)=\begin{cases}-1,&p\mid m,\\1/(p-2),&p\nmid m.\end{cases}$$
若 $p\mid n$，原始字符和局部为0而f表达可能非零；需单独删去，贡献至多 $\mathfrak S(N)L\sum_{r\le R}\omega(r)\ll R\operatorname{polylog}N$（每r的n只涉及r的素因子幂，且 $|f_p|\le1$）。于是**无条件的局部化**
$$E_{\rm low}=-\mathfrak S(N)\sum_{m<N}\Lambda(N-m)\mu(m)
\sum_{1<r\le N^{1/2-\delta},(r,N)=1}\mu²(r)\prod_{p\mid r}f_p(m)+O_{A,\delta}(N/L^A).$$
同样适用于该导子区间任意选定子集（误差由绝对值或Cauchy控制）。它不证明低导子有界；它将低导子变成独立乘法相关，高导子仍保留双曲。

## 4. 完整 smooth divisor lattice 的锐负对照
选方自由P、$(P,N)=1,P\le R$，抽取所有 $r\mid P$（r=1并入 $L_\mu$ 基准）。局部因子和等于
$$V_P(m)=\sum_{r\mid P}\prod_{p\mid r} f_p(m)=\prod_{p\mid P}(1+f_p(m))=C_P1_{(m,P)=1},\qquad C_P=\prod_{p\mid P}(p-1)/(p-2).$$
于是 $G_\Lambda=\mathfrak S(N)(N-\sum a_m V_P(m))+E_{\rm rest}+O_A(N/L^A)$。

取固定 $0<c<1/2-\delta$，$P=P_N=\prod_{3\le p\le cL,p\nmid N}p$，PNT保证 $P\le R$。由于 $V_P\ge0$，可用平方自由上界。普通BV给
$$\sum_{m<N}\Lambda(N-m)\mu²(m)V_P(m)=N A_P(N)+O_A(N/L^A),\quad A_P(N)=\prod_{p>2,p\nmid NP}(1-1/[p(p-1)]).$$
证明：平方自由展开 $\mu²(m)=\sum_{j²\mid m}\mu(j)$，$j\le B=L^b$ 再展开门函数为 $d\mid P$，模 $[d,j²]\le PB²$在BV有效范围，重数如上≤τ。长j尾先用 $C_P\ll\log L$，避免τ(P)损失。非互素模贡献来自有限素数幂；粗估 $\tau(P)B\operatorname{polylog}N=N^{o(1)}$。局部 $p\mid P$ 的Euler主因子 $1-1/(p-1)-1/[p(p-1)]+1/[p(p-1)]=(p-2)/(p-1)$，与$C_P$抵消；其余即原平方自由因子。误差同前轮BV。

**锐负对照：**
$$\liminf_{\substack{N\to\infty\\2\mid N}} (\log N)(\log\log N)\mathfrak S(N)(1-A_{P_N}(N))=\frac{2C_2}{1+c}.$$
证明：联合素因子成本 $\sum_{p\mid NP_N}\log p\le(1+c+o(1))L$。上一轮分数背包比较按 $a_p/\log p$ 排序给漏权 $\sum_{p\nmid NP_N} a_p\ge(1-o)/[(1+c)L\log L]$；取$\mathfrak S(N)\ge2C_2$ 下界成立。达界选 $N_x=2\prod_{cx<p\le(c+1)x}p$，$L_x\sim x$，$P_{N_x}$补小素数至$cL_x=cx+o(x)$。若缺口在两端之间，PNT给 $o(x/\log x)$ 个素数，其权和 $o(1/(x\log x))$。因此新尾 $\sim1/((1+c)x\log x)$，而 $\mathfrak S(N_x)\to2C_2$（窄相对区间内素数倒数和趋0）。结论成立。

所以完整局部门筛块的移除虽然精确，若仅继续使用 $\mu\le\mu²$，最坏正余量从 $e^\gamma N/L$ 降为 $(2C_2/(1+c))N/(L\log L)$。这不排除剩余量变得更易估计，但量化了所需真实符号增益，不能称更多局部过滤自动突破奇偶障碍。

## 5. 验证及边界
代理独立V8运行：316组 E/U积分恒等式（最大误差 3.98e−13）；682639组平滑三角 核与平均斜坡（8.88e−16）；237846组 原始导子/诱导/非单位等式、207828组单位局部核和5000组完整格，完全整数通过；79组带平滑权的完整字符分解（7.11e−15）。核心可运行 JS 随稿保存，主审实际运行结果另附。未运行Lean，不宣称形式化。这些有限样本不证明分析估计。
