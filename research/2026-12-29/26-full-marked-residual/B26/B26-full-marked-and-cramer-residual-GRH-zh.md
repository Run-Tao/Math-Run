# B26：全部 \(\omega(r)\) 的 marked 原始导子剩余量与 Cramér 模型消去（GRH）

2026-12-29｜接 [B9 原始导子分解](../../09-high-frequency-and-transition/B9-transition/B9-transition-zh.md)、[B20 反射 amplified prime–Cramér](../../20-reflected-prime-cramer/B20/B20-reflected-amplified-prime-cramer-GRH-zh.md)、[B23 端点延伸](../../23-all-prime-conductors/B23/B23-all-prime-conductors-GRH-zh.md)、[B25 全 low Euler 核](../../25-full-cutoff-euler/B25/B25-full-cutoff-euler-and-sign-barrier-zh.md)。本稿**不限制 \(\omega(r)\)**，逐式把真实锐双曲余项里的全部 low 与 high 原始导子（包括 growing \(\omega(r)\)）送到 B20 的 marked 区，再证明整个 Cramér signed 模型以及少 mark Cramér signed 模型均可忽略。因此真正点态困难被压缩到**未达到固定 K0 个标记 bands 的物理整数 P 的真 prime 权**；不是说这一剩余量已可控。全 Dirichlet L 的 GRH 为显式条件。只处理 B9 定义的**锐** ramp；未将此结论外推到所有 smoothing（可另证）。不宣称全部 residual 小或 Goldbach。

## 1. 真实 kernel（含 high J 和单位修正）

沿 B6/B9 取偶数 \(N,L=\log N,\ell=\log L,\ \alpha=\sqrt N/L^D\)，\(D\) 原固定指数。\(P=N-n\)；B9 primitive conductor range \(1<r\le K\)（锐情形 \(K\le N/\alpha=\sqrt N L^D\)），\(R=R_{\rm low}=\sqrt N\exp(-C_A\ell^2/\log\ell)\)。所有 r 均 squarefree, \(r\perp N\)（这是原 μ(r) conductor 权的支持，而非新增截断）；原局部
\(f_r(P)=\prod_{p|r}[(p-2)^{-1}-(p-1)/(p-2)\,1_{p|P}],\ b(r)=\prod_{p|r}(p-1)/(p-2)\)。

**真实 low coefficient**
\[
 K_L(P)=\mathfrak S(N)\left(\sum_{\substack{r\le R,\mu^2(r)=1\\(r,N)=1}} f_r(P)-1\right).
\]
减1明确去 r=1（常数项不是 original conductor residual）；根据 B25 的 exact d,q 展开，括号中未减1的和即
\(\sum_{d|P,d\perp N,d\le R}\mu(d)b(d)\sum_{q\le R/d,\mu^2(q)=1,(q,dN)=1}c(q)\)，\(c(q)=\prod_{p|q}(p-2)^{-1}\)。

**真实 high coefficient**
\[
 K_H(P)=\sum_{\substack{R<r\le K,\mu^2(r)=1\\(r,N)=1}}f_r(P)J_{r,N}(P)/b(r),\quad
 J_{r,N}(P)=T_{rN}(P/(r\alpha)).
\]
由原 B9 kernel，\(T_Q(x)=\sum_{e\le x,(e,Q)=1}\mu(e)\varphi(e)^{-1}\log(x/e)\)，故
\[
 \begin{split}
 K_H(P)=
 \sum_{\substack{d|P,\ \mu^2(d)=1,d\perp N\\q\text{ squarefree}, (q,dN)=1\\ R<dq\le K}}
     \frac{\mu(d)}{\phi(q)}
 \sum_{\substack{e\le E_H,(e,dqN)=1}}\frac{\mu(e)}{\phi(e)}
  \left(\log\frac{P}{dqe\alpha}\right)_+,\qquad
 E_H=\left\lfloor \frac{N}{R\alpha}\right\rfloor=X^{o(1)} .
 \end{split}\tag{1}
\]
在本稿 \(X=N\)，\(E_H\le \exp(O(\ell^2/\log\ell))\ll f=e^{L^\kappa}\)（标准 start）。这里 \(\mathfrak S(rN)=\mathfrak S(N)b(r)\)，故
\(f_r(P)/b(r)=\prod_{p|r}[(p-1)^{-1}-1_{p|P}]\)，展开 \(r=dq\) 精确得到 \(\mu(d)/\phi(q)\)。没有另加 b(d) 或 c(q) 的 high 权，也没有将 J 替换为常数；正部 log 保持严格 ramp（等号权为0）。

令 \(K(P)=K_L(P)+K_H(P)\)。由 B9 的 low 原始导子 theorem（取所需任意大 A 决定 R 的 C_A），及 high primitive-character exact local formula 在 \((n,r)=1\) 的单位类上，结合原 B9 的非单位修正，可写真实锐剩余
\[
 \mathcal E_\alpha(N)=-
 \sum_{\substack{1\le n<N\\(n,N)=1}}\Lambda(n)\mu(P)K(P)+O_A(NL^{-A}). \tag{2}
\]
这里解释为何不能把非单位角色强行设为局部乘积：原 \(\chi(n)=0\) 当 \((n,r)>1\)。若 n 为 prime>K，则自动对所有 r≤K 单位；其余 n≤K 的 prime 和所有 proper prime powers 总 \(\Lambda\) 权 \(N^{1/2+o(1)}\)。下文 kernel 逐点 \(N^{o(1)}\) 的绝对界给该集合修正 \(N^{1/2+o(1)}\)；B9 已有同样的 nonunit/prime-power 处理。n 与 N 非单位时 \(\Lambda(n)\ne0\) 必为 \(p^j,\ p|N\)，总权 \(O(L^2)\)，故 (2) 的 unit n 限制误差亦 \(N^{o(1)}\)。符号为原 B9 的整体负号。这些量均远小于任意固定对数余量。

为后续绝对估，使用 \(b(d)\le \mathfrak S(Nd)/\mathfrak S(N)\ll \ell\)，\(\mathfrak S(N)\ll\ell\)，\(\sum_{q≤K,\mu²(q)=1}c(q)\ll L\)（Mertens product），\(\sum_{q≤K}1/\phi(q)\ll L\)，\(\sum_{e≤E_H}1/\phi(e)\ll L\)，正部 log≤\(O(L)\)。因此两 kernel **逐项绝对展开的质量**及其数值均满足
\[
 |K_L(P)|+|K_H(P)|\le C\,\tau(P)L^{4}, \tag{3}
\]
含减 r=1 的常数。这给上述非单位修正幂小，也控制以下坏平方、cap、smoothed e0 truncation 误差。

**本稿结论。** 任意给定固定 \(A>0\)，按 B20/B23 选择参数（fixed K0，polylog w），
\[
 \boxed{\mathcal E_\alpha(N)=-
 \sum_{\substack{1\le n<N,\ (n,N)=1\\\varpi(P)<K_0}}
       \Lambda(n)\mu(P)K(P)+O_A(NL^{-A})}
 \tag{4}
\]
在 GRH 下统一。K0 可依所需 A 及固定原参数选大，不依 N。此式仍包含全部 unmarked 的真实 kernel（low 和 high），不能把未标记 physical numbers 简单视为偶然/小总量，因为其 divisor/log 权的绝对质量未达目标。

## 2. 真实 marked prime–Cramér comparison：无 \(\omega(r)\) 截断

选 B21 标准 bands p≥f, p⊥N，\(\varpi(P)=\#\) occupied bands。对 \(I\subset[N/L^C,N-N/L^C]\) 使用 B23 的 polylogarithmic extension of B20（C 可固定足够大）。外端 n,P≤N/L^C 用 (3) 与 Cauchy：
\[
 \sum_{\rm endpoints}(\Lambda+\Lambda_w)|K(P)|
 \ll L^{5}(N/L^C)^{1/2}(\sum_{P<N}\tau(P)^2)^{1/2}
 \ll N L^{13/2-C/2}.
\]
选 C 依 A 大，损失任意 log 小（\(\sum\tau^2\ll NL^3\)）。所以只在 polylog 中央区调用 B20。

对 K0-subset T 使用原 \(\mathcal F_T,\rho_T\)（B21）。若 P 无 band squared prime，\(\mu(P)\mathcal F_T(P)=\sum_{ah=P}\mu(a)\mu(h)\rho_T(h)\) 且 \((a,h)=1\)、\(\sum_a\rho_T(h)\le1\)。在 kernel 的 d|P 展开中 split d=d_a d_h，\(d_a|a,d_h|h\)，squarefree。d_a 仅 T 的固定 K0 prime 的 subset，最多 \(2^{K_0}\) 个选择。a 的所有 prime>f。

**统一解除 q⊥d_a 的小误差，保留其它 gcd。** low q c-weight、high q \(1/\phi\)-weight 中每个 p|d_a 有 harmonic 权 ≤C/f（p>f），故
\[
 \sum_{\substack{q\le K\\p|q,\mu^2(q)=1}}c(q)
 \ll L/f,\qquad
 \sum_{\substack{q\le K\\p|q,\mu^2(q)=1}}\frac1{\phi(q)}\ll L/f.
\]
理由是 q=pq′、q′⊥p 时精确乘积，放宽其它限制使 q′ 总正权≤O(L)。因此对 fixed a,h 删除 q⊥d_a 造成 pointwise 误差 at most \(\tau(P)L^{O(1)}/f\)：d_h≤τ(h)，low b(d_a)b(d_h)≤ell（或固定常数×ell），high e 正绝对 \(O(L)\)，r-window、ramp cutoff 放宽仅以 max log O(L) 估；有限 d_a/p 只依 K0。高项的 e⊥d_a 自动（e≤E_H≪f），故 high e 的其它条件 \(e\perp d_h q N\) 精确保留。所有 q 与 d_h、N 仍要求互素。乘 \(\Lambda+\Lambda_w\le O(L)\)、\(\sum_{P≤N}\tau(P)\ll NL\)、\(\sum_a\rho_T(h)\le1\)，再乘 \(\ell^{O(K_0)}\) 个 T，误差 \(NL^{O(1)}/f\) 任意 log 小。此处**不把 q⊥e 或 q⊥d_h 删掉**。

### 2.1 Low 全 r：Perron 及 bounded cofactor

low 的 \(d_a d_h q\le R\) 以真正半整数 \(\lfloor R\rfloor+1/2\) 和1/2的 log 区间 indicator，截 \(|t|\le N^5\)，与 B24 (5) 同，其 L1 \(O(L)\)、对所有候选 \(d_h,q\le K,\ d_a=N^{o(1)}\) 的整数 product 误差 O(N^-3)。low 逐 t 的剩余 h 权（在 d_a subset 固定后）
\[
 H^{L}_t(h)=
 \sum_{\substack{d_h\mid h,\,d_h\le R\\\mu^2(d_h)=1,(d_h,N)=1}}
 \mu(d_h)b(d_h)d_h^{-it}
 \sum_{\substack{q\le R,\mu^2(q)=1\\(q,d_hN)=1}}c(q)q^{-it},
\]
依 h,t,N 而不再依 a。绝对 ≤\(\tau(h)L^{O(1)}\)。a 侧 \( \mu(a)\mu(d_a)b(d_a)d_a^{-it}\) 是固定选择 subset 中各 prime 权的乘积，除 \(2^{K_0}\) 固定常数保持 \(|\xi(p)|≤1\)，不需要限制 a 的 \(\omega\) 之外的因素。整体乘 \(\mathfrak S(N)\ll\ell\)，减1 的 marked term 由 B21 (2) 已处理（或直接 ξ=μ、γ=μρ_T）。

### 2.2 High 全 r：两个 Fourier integrals，真实 J 不近似为常数

第一个 integral 是 \(R<d_a d_h q\le K\) 的 log indicator，真正半整数两个端点，截 \(|t|\le N^5\)，同上误差 O(N^-3) 和 L1 O(L)。第二个是整个连续 ramp：
\[
 v=\log\frac{P}{d_a d_h q e\alpha},\qquad
 W_L(v)=\psi(v/L)\,v_+,
\]
\(\psi\) 固定 \(C_c^\infty\) 且在足够宽的 \([-C_1,C_1]\) 上为1。所有物理候选（即使 first indicator 近似的窗外、P≥1）都有 \(|v|\ll L\)，故真实 ramp=W_L(v)。W_L(v)=L W_1(v/L)，\(W_1\) 为 Lipschitz 紧支撑，导数 BV，\(\widehat W_1(u)\ll(1+|u|)^{-2}\)（二次分部积分的分布版）。所以
\[
 W_L(v)=\int_{|u|\le N^5}\widehat W_L(u)e^{iuv}\,du+O(N^{-5}),\quad
 \int|\widehat W_L|\ll L.
\]
截断尾界用 \(L\int_{|s|>LN^5}(1+|s|)^{-2}ds\ll N^{-5}\)；连续 ramp 在 threshold 等号为0，无需假称 P/α 远离整数，整个范围精确成立。

写 \(P=ah\)。则 \(e^{iuv}=a^{iu}h^{iu} d_a^{-iu}d_h^{-iu}q^{-iu}e^{-iu}\alpha^{-iu}\)（此式中的 e 为补 divisor 整数，\(e^{-iu}\) 表其幂）。合并两个 kernel 后，a 侧 \(\mu(a)\mu(d_a)a^{iu}d_a^{-i(t+u)}\) 仍逐 prime multiplicative modulus1；h 侧乘 \(\alpha^{-iu}h^{iu}\mu(h)\rho_T(h)\) 及
\[
 H^H_{t,u}(h)=
 \sum_{\substack{d_h|h,\ d_h\le K,\ \mu^2(d_h)=1\\(d_h,N)=1}}
 \mu(d_h)d_h^{-i(t+u)}
 \sum_{\substack{q\le K,\ \mu^2(q)=1\\(q,d_h N)=1}}
 \frac{q^{-i(t+u)}}{\phi(q)}
 \sum_{\substack{e\le E_H\\(e,d_h q N)=1}}\frac{\mu(e)e^{-iu}}{\phi(e)} .
\]
(1) 中原 r-window 及 e ramp 已由两 Fourier 因子精确恢复，仅 q⊥d_a 被前证 negligible 删除；\(e\perp d_a\) 恒真故无遗漏。h 权的绝对值≤\(\tau(h)O(L^2)\)；无 fixed \(\omega\) 假设。两 kernel L1 合 \(\ll L^2\)。所有截 t,u 的 approximation errors 乘全候选绝对质量 ≤\(\tau(P)L^{O(1)}\) 和 \(\Lambda+\Lambda_w\le O(L)\) 后依然幂小。

### 2.3 cap、坏 square 与放大比较

对每 t,u（或 low 的 t），H 的统一绝对 bound \(\tau(h)L^{C_2}\) 只含固定指数，故定义 γ 除以 cap \(L^D\)（D 随目标 A 先取大），并令 \(|H|>L^D\) 样本零；乘 µ(h)ρ_T(h) 和 unit mask 如上，合法 arbitrary bounded gamma。尾 \(|H|1_{|H|>L^D}\le L^{-D}|H|^2\le L^{2C_2-D}\tau(P)^2\)；逐 P 的 a sum 有 \(\sum \rho_T\le1\)，故 weighted total ≤\(N L^{2C_2+4-D}\)，因为 \(\sum\tau(P)^2\ll NL^3\)。这对每 Fourier 频率一致，选择 D 足够大再乘 kernel L1 O(L²)、2^K0、所有 T \((\log L)^{O(K_0)}\) 后任意 log 小。

坏 band square P 的数≤N/f+N^o，用 Cauchy 与 (3)、\(\sum \tau^2(P)\ll NL^3\) 估原 kernel、加入放大后按 \(\sum\rho_T\le1\) 的 kernel（\(\tau(h)\le\tau(P)\)），都为 \(N L^{O(1)}f^{-1/2}+N^{1/2+o(1)}\)。附加 cap 不增权；不能在这些 P 上假设 \(\mu(P)=\mu(a)\mu(h)\)。

对 cap 后每个 Dickman/Fourier term、指定 band subset 及 T 应用 B20 的 arbitrary log accuracy 和 B23 的端点扩展；参数 \(K_0,B_*,C_\flat\) 取固定足够大，乘回 \(L^D\)、\(\ell\)、kernel L1 和固定 band 数量。D 由固定 weight exponent 与目标 A 可先选，K0 的影响只是常数和 \(\ell^{O(K_0)}\)，不形成循环参数依赖。综上任意 A
\[
 \sum_{\substack{n,\ (n,N)=1}}(\Lambda-\Lambda_w)(n)
         \mu(P)K(P)1_{\varpi(P)\ge K_0}
 \ll_A N L^{-A}. \tag{6}
\]
两边均可包括全中心及外端（先以 absolute endpoint bound 估外端）。这是**全 original conductor kernel marked discrepancy**，不再只是 B24 fixed k。

## 3. 整个 signed Cramér kernel 以及任意小标记模型

以下直接证明，不从未标记 prime 的未知符号推定模型。

先证对额外 squarefree \(u\perp N\) 的 divisibility \(u|P\) 的统一 model bound；u 将来自 missing-band Bonferroni，满足 \(u=N^{o(1)}\)，所有这种 u 的个数亦 \(N^{o(1)}\)。Cramer 展开
\(\Lambda_w(n)=c_w\sum_{e_0|n,e_0|\Pi_w}\mu(e_0)\)，\(\Pi_w=\prod_{p≤w,p\nmid N}p,\ w=L^{B_*}\)，截 \(e_0\le E_0=N^{.01}\)。全模型先看 u=1。

对于 low kernel 的 d,q 全展开，以及 high (1)，固定 d⊥N squarefree≤K，另有 u|P，令
\[
 l=[d,u]\ \text{squarefree},\quad (l,N)=1,\quad l\le K u=N^{1/2+o(1)},\quad P=lj .
\]
\(\mu(P)=\mu(l)\mu(j)1_{(j,l)=1}\)，故原 μ(P)μ(d) 精确为 \(\mu(l)\mu(d)\mu(j)\) 在 \((j,l)=1\) 的支集（**一般不会像 u=1 时自动相消**，仅取 bounded sign）。若 \((e_0,l)>1\)，e0|n=N−lj 的条件无解，因为 l⊥N；否则 j≡\(N l^{-1}\bmod e_0\) 是唯一单位类。unit \(P\perp N\) 要求 \(j\perp N\)。所以任意 j 区间的 µ sum 用 mod e0 正交，乘 \(\chi_{0,lN}(j)\)：
\[
 \frac1{\phi(e_0)}\sum_{\chi\bmod e_0}\bar\chi(Nl^{-1})
 \sum_{j\in J_l}\mu(j)\chi(j)\chi_{0,lN}(j).
\]
角色模 \(e_0 l N\le N^{1.51+o(1)}\)，GRH 的 B17 §4.1 reciprocal L bound 与半整数 Perron 移到 \(\sigma=3/4\), T=N^5，给每 χ 的绝对界 \(\ll (N/l)^{3/4}N^{1/100}\)（prefix interval 任意，小 prefix 可按同上大上界，\(\frac Nl\ge N^{1/2-o(1)}\)）。归一化保留2者相同，不乘任何额外 φ(lN)。high 正部 log(P/(d q e α)) 随 j 单调，sup+total variation \(O(L)\)，用该统一 prefix bound 做 Abel，仍只多 L。

固定 d 之后 q 正绝对和 \(O(L)\)（low c, high 1/φ），high e 正绝对和也是 \(O(L)\)。low 的 \(b(d)\mathfrak S(N)\ll\ell\)，r=1 减项是同模型 µ(P) 权（可视为 d=q=1 single term）并已包含。所有其他 restrictions 放宽作 absolute bound。由于 \(l\ge d\)，总 d 和至多
\[
 \sum_{d\le K}(N/d)^{3/4}\ll N^{7/8+o(1)}.
\]
e0 个数 \(N^{.01}\)，GRH 小幂 \(N^{.01}\)，乘 c_w、L 的固定幂，故单个 u 的带截断 model \(\ll N^{.895+o(1)}\)，多个 u（数量 \(N^{o(1)}\)）也仍幂节约。这对 high 的原 J 核精确有效，不把 e 个数 \(N^{o(1)}\) 换成 q 个数的巨大倍数，真正用 \(\sum_{q,e}1/\phi(q)\phi(e)\ll L^2\)。

### 3.1 全模型的 e0 tail

u=1 时直接从 \(\mu(P)K(P)\) 原物理系数估截尾，逐 n 若某 \(e_0>E_0, e_0|n,e_0|\Pi_w\)，必 \(s_w(n)>E_0\)。Rankin 得此类 n 个数 \(\ll N L^{-B}\) 任意固定 B（甚至用 Z-smooth 比其更大，B20 §3）。每 n 截尾 Cramer absolute≤\(c_w\tau(n)\)，乘 (3)。Cauchy/Hölder 用 fixed divisor moments
\(\sum_{n<N}\tau(n)^j\ll_j NL^{O_j(1)}\) 和 \(\sum\tau(P)^j\) 同 bound，故总 tail 任意 log 小。不把 \(\sum_{e_0}e_0^{-1/2}\) 等到超高 smooth 产品硬求和。结合上文 u=1，整个 signed 模型任意 log saving。

### 3.2 精确少 mark 的 signed Cramér model（使最终只剩真 prime，不剩 comparison）

令 \(T'\) 为**确切** occupied bands set，\(|T'|<K_0\)。其 indicator
\[
 \prod_{i\in T'}(1-1_{(P,\Pi_i)=1})
 \prod_{j\notin T'}1_{(P,\Pi_j)=1},
 \quad \Pi_i=\prod_{p\in\mathcal P_i}p.
\]
对所有这样的 T′（数量 \(\ell^{O(K_0)}\)）加和，并展开前面 ≤\(2^{K_0}\) 个 factors，得到 unmarked indicator 的精确有限有号和，每项为 \(1_{(P,\Pi)=1}\)，Π 为某些 bands 的并产品。**没有将 union bound 当有号恒等式。**

对任一 Π，用偶 \(m=2\lceil C_3\log L\rceil\) 截 Bonferroni：
\[
 B_m(P)=\sum_{\substack{u|P,u|\Pi\\\omega(u)\le m}}\mu(u),\quad
 0\le B_m(P)-1_{(P,\Pi)=1}\le
     \sum_{\substack{u|P,u|\Pi\\\omega(u)=m+1}}1 .
\]
这是由相邻奇偶截断的精确上下 bound；乘 \(|K|\) 后才能估误差（未直接以 μ signed 做不等式）。因为 \(\Lambda_w\le c_w\ll\log L,\ |K(P)|\le\tau(P)L^4\)，固定 u squarefree 有
\[
 \sum_{P\le N,u|P}\tau(P)
 \le \tau(u)\sum_{j\le N/u}\tau(j)
 \ll 2^{m+1}(N/u)L.
\]
以 \(H_\Pi=\sum_{p|\Pi}1/p=O(\log L)\)，故全部 Bonferroni 误差
\[
 \ll N L^{O(1)}\,\frac{(2H_\Pi)^{m+1}}{(m+1)!}
 =O_A(NL^{-A})
\]
当 C3 足够大。之后只需处理 \(\omega(u)\le m,u|\Pi\) 的 u，个数及最大值≤\(\exp(O(m L^\vartheta))=N^{o(1)}\)，确是上面所需的 small-u 范围。次数 \(\ell^{O(K_0)}\) 不损幂。

重要的是此时 **不能**把每个 u 的 e0 large-tail 误差 \(N L^{-A}\) 乘 \(N^{o(1)}\) 个 u。应在 B_m(P) 作为整体时估：\(|B_m(P)|\le\tau(P)\)。因此大 e0 截尾 absolute ≤\(L^{O(1)}\tau(n)\tau(P)^2\,1_{s_w(n)>E_0}\)，与 3.1 相同 Rankin+固定 divisor moments Hölder，在展开 u 之前已经任意 log 小。截尾后每 u 用 §3 主 estimate 幂小，才在 \(N^{o(1)}\) 个 u 上求和。于是少 mark 的 signed Cramér 全 kernel \(\ll_A NL^{-A}\)。从全 model 同样 negligible 也得 marked model negligible。
 
结合 (6) 与这一点，**marked 真 prime signed kernel** 本身 \(\ll_A NL^{-A}\)。代回原 (2) 即声明的 (4)。所有 low、high、r=1、unit correction 已逐步跟踪，未将 fixed k 的参数界偷换为 growing ω。

## 4. 下一道真正数学障碍

(4) 只余 few-mark physical P 的真 prime 权。B21 的无 divisor 权少标记绝对质量 \(\ll NL^{-\gamma}\) 不能直接乘 (3) 得 \(o(N\mathfrak S(N))\)：例如 \(\tau(P)\) 的平均约 L、原 bands 的 harmonic gain \(\gamma_0=(\vartheta-\kappa)\log c/\log(8c)<1/2\)，即使 weighted sieve 取得 \(\tau\)-mass 的双倍 gain \(L^{-2\gamma_0}\)，仍不自动抵消初始 L，更遑论 log kernel。B25 已给 full Euler ramp 的 actual six-factor 双符号反例，不能为 unmarked 凭直觉指定低权单边符号。

few marked 包括**真 prime P**（无小 band 素因子），所以一概要求全部 unmarked E 为 \(o(N\mathfrak S(N))\) 甚至可能过强。下一步应区分真 prime 的有利 coefficient、semiprime 及更高 rough composite，或利用 small prime pairing 的实际有限差分来作上界。这里没有把真实 Goldbach 数作为对外已知正项，也不假设 unknown rough signed tail。另需将 B25 的主项/近界误差与真实 high J 统一处理，可能对 dominant-prime composite 的 divisor subset 给出更细结果。

## 5. 有限验证

[verify-B26.mjs](verify-B26.mjs)、[verification.json](verification.json) 实际 V8 执行：12263组实际 high local 有理系数 \(f_r/b(r)\) 的整数公分母等式、1009个完整高 ramp 逐项展开浮点核验、501166个 marked \(d_a d_h\) 分裂/e 条件两两一致、6511个 squarefree lcm 与 µ 历史关系，均通过。有限 R/K/α 为方便枚举的 mock，不声称模拟渐近真实参数。原 model/conductor 的解析估计使用 B9、B19–23 与 GRH，并非由有限值推出；未运行 Lean。
