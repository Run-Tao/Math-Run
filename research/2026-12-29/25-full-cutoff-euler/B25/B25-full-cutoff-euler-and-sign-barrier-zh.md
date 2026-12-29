# B25：真实全 low-conductor Euler 核的 affine ramp 化及六素因子的点态双符号障碍

2026-12-29｜接 [B9](../../09-high-frequency-and-transition/B9-transition/B9-transition-zh.md) 的真实导子分解和 [B24 固定 \(\omega(r)\) 层](../../24-fixed-omega-conductors/B24/B24-fixed-omega-conductors-GRH-zh.md)。本稿试图直接研究 **所有** squarefree r 的低导子权，而不是继续逐层逐个消去固定 k。在统一 Euler 卷积下得到真实 kernel 的新渐近与全域上界，并构造真实 squarefree 中央物理 P 上的两族反例：全 \(r\le R_{\rm low}\) 的局部系数没有固定符号。该反例不是只对未经验证的 ramp；它经过统一 Euler 渐近转回真实 \(f_r\) 截断。此处的 Euler 估计和反例均**无条件**，不使用 B24 的 GRH（B24 的已证 signed 层当然仍有该条件）。不声称已经得到全 signed \(\mathcal E_\alpha\)，也不把某点 coefficient 的符号外推到 \(n=N-P\) 恰为真 prime 的条件样本。

## 1. 真实 Euler 权的统一 affine 渐近

令 \(N\to\infty\), \(L=\log N,\ell=\log L\)。固定 \(A,B>0\)，任意偶数 \(Q\le N^B\)。定义
\[
 \mathcal C_Q(x)=\sum_{\substack{q\le x,\ (q,Q)=1\\\mu^2(q)=1}}c(q),
 \qquad c(q)=\prod_{p|q}(p-2)^{-1}.
\]
p=2 被 Q 偶条件排除；c(1)=1。与 B9 中带 μ(d) 的 \(S_Q,T_Q\) 区别，这里是**正** squarefree d 的 c(q) harmonic 权，恰为全 \(f_r\) 的 d,q 展开所需。

**定理（无条件）。** 存在固定 \(C_{A,B}\)，当 \(x\ge\exp(C_{A,B}\ell^2/\log\ell)\) 时，一致有
\[
 \boxed{\mathcal C_Q(x)=\frac1{\mathfrak S(Q)}
 \left(\log x+\gamma_{\rm E}+\sum_{p|Q}\frac{\log p}{p-1}\right)
 +O_{A,B}(L^{-A}).}\tag{1}
\]
且所有 \(x\ge1\) 一致
\[
 \boxed{\mathfrak S(Q)\mathcal C_Q(x)\ll_B \log(2x)+\ell.}\tag{2}
\]
这里 \(\mathfrak S\) 是 B6/B9 的偶数奇异级数、\(\gamma_{\rm E}\) 是 Euler 常数。

### 证明 (1)

对 \(\Re s>0\) 有绝对收敛 Euler product
\[
 \sum_{(q,Q)=1,\mu^2(q)=1} c(q)q^{-s}=\zeta(1+s)H_Q(s),
\quad H_Q(s)=
 \prod_{p|Q}(1-p^{-1-s})\prod_{p\nmid Q}(1-p^{-1-s})(1+p^{-s}/(p-2)).
\]
故 \(H_Q(s)=\sum_{d\ge1}h_Q(d)d^{-s}\) 的 local coefficients 精确为
\[
 h_Q(p^j)=
 \begin{cases}
 -1/p,&p|Q,\ j=1,\\
 2/[p(p-2)],&p\nmid Q,\ j=1,\\
 -1/[p(p-2)],&p\nmid Q,\ j=2,\\
 0,&\text{其余 }j\ge1.
 \end{cases}
\]
即 \(μ^2(q)c(q)1_{(q,Q)=1}=(h_Q*(n\mapsto1/n))(q)\) 逐整数成立。

取 \(\sigma=\log\ell/(2\ell)<1/4\)。对 p∤Q 的绝对 Euler 因子，log 总由 \(\sum_{p>2}O(p^{-2+2\sigma})\) 控制，一致有界。p|Q 的因子为 \(1+p^{-1+\sigma}\)，其 log 总 ≤\(\sum_{p|Q}p^{-1+\sigma}\)。小 p≤L 有 \(p^\sigma\le\sqrt\ell\)，故 ≤\(O(\sqrt\ell\log\ell)\)（Mertens）。大 p>L 的个数≤\(B L/\ell\)，每个 \(p^{-1+\sigma}\le\sqrt\ell/L\)，故 O\(_B(\ell^{-1/2})\)。于是
\[
 \sum_e|h_Q(e)|e^\sigma\le\exp(o_B(\ell)). \tag{3}
\]
非负绝对乘积收敛且允许 termwise derivative at0。对每 e≤x，harmonic sum \(H_{\lfloor x/e\rfloor}=\log(x/e)+\gamma_{\rm E}+O(e/x)\)（x/e≥1）。卷积给
\[
 \mathcal C_Q(x)=\sum_{e\le x}h_Q(e)H_{\lfloor x/e\rfloor}.
\]
误差 ≤\(\sum_{e\le x}|h_Q(e)|e/x\le x^{-\sigma}\sum|h_Q(e)|e^\sigma\)。把主项延拓 e>x 的误差至多 \(O(\sigma^{-1}x^{-\sigma})\sum|h_Q(e)|e^\sigma\)，因 \(1+\log(e/x)\ll \sigma^{-1}(e/x)^\sigma\)（σ≤1，e>x）。故
\[
 \mathcal C_Q(x)=H_Q(0)(\log x+\gamma_{\rm E})+H'_Q(0)
 +O(\sigma^{-1} x^{-\sigma}\exp(o_B(\ell))).
\]
当 \(\log x\ge C_{A,B}\ell^2/\log\ell\) 时该误差为 \(O_A(L^{-A})\)。

逐 p，\(H_Q(0)\) 的 p|Q 因子 \(1-1/p\)，p∤Q 因子 \((p-1)^2/[p(p-2)]\)，确为 \(\mathfrak S(Q)^{-1}\)。
**其 log 导数也完全显式：** p∤Q 的两个部分的 log derivatives 在 s=0 恰相消：
\[
 \frac{\log p}{p-1}-\frac{(p-2)^{-1}\log p}{1+(p-2)^{-1}}=0.
\]
p|Q 的 log derivative 为 \(\log p/(p-1)\)。故 \(H'_Q(0)=H_Q(0)\sum_{p|Q}\log p/(p-1)\)。这正是 (1)。特别令 \(c_N=\gamma_{\rm E}+\sum_{p|N}\log p/(p-1)\ll\ell\)：p≤L 的和由 Mertens 为 O(log L)，p>L 部分用 \(\sum_{p|N}\log p\le L\) 得至多2。

### 证明 (2)

正 summands 给 \(\mathcal C_Q(x)\le\prod_{p\le x,p\nmid Q}(1+c(p))\)。Mertens 与绝对收敛的 \(\prod_{p>2}(1-1/(p-1)^2)\) 给 \(\prod_{3\le p\le x}(p-1)/(p-2)\ll \log(2x)\)；其中剔除 p|Q（p>2）后乘 \(\mathfrak S(Q)\) 得
\[
 \mathfrak S(Q)\mathcal C_Q(x)\ll \log(2x)\prod_{p|Q,\,p>x,p>2}(p-1)/(p-2).
\]
当 \(x\ge L^2\)，末尾乘积 log≤\(O(\sum_{p|Q,p>x}1/p)\ll_B L/(x\log x)\)，故一致有界。当 \(x<L^2\)，单调性 \(\mathcal C_Q(x)\le\mathcal C_Q(L^2)\)，因此 \(\ll_B\ell\)。这证明 (2)，它比简单 \(\sum |h_Q|\) 的绝对方法更适合截断附近。

## 2. 回到真实所有 r low-conductor coefficient

原 B9/B23 对 P=N−n 的真实
\[
 \mathcal F_R(P)=\sum_{\substack{r\le R,\mu^2(r)=1\\(r,N)=1}} f_r(P),
 \quad f_r(P)=\prod_{p|r}\left[\frac1{p-2}-\frac{p-1}{p-2}1_{p|P}\right].
\]
此处含 r=1（空积1），原 B9 的 low 子和只要 \(1<r\le R\)，故在原残差使用 \(\mathcal F_R(P)-1\)，下文乘 S(N) 减去该1只产生 \(\mathfrak S(N)\ll\ell\) 的点态误差。固定 \(R=R_{\rm low}=\sqrt N\exp[-C_A\ell^2/\log\ell]\)。
令 \(b(d)=\prod_{p|d}(p-1)/(p-2)\)，原 B24 的 d,q 展开直接取消 \(\omega\) 限制：
\[
 \mathcal F_R(P)=\sum_{\substack{d|P,\ (d,N)=1\\d\le R}}
     \mu(d)b(d)\mathcal C_{Nd}(R/d). \tag{4}
\]
（μ(d) 已强制 squarefree；r=dq, q⊥Nd。）若 d⊥N，\(\mathfrak S(Nd)=\mathfrak S(N)b(d)\) 精确。
令 \(H=C_{A,B}\ell^2/\log\ell,\ x_0=e^H\)（Nd≤N²，故取 B=2），
\(D_{\rm near}(P)=\#\{d|P:(d,N)=1,\ R/x_0<d\le R\}\)。
对 \(d\le R/x_0\)，(1) 乘 \(\mathfrak S(N)b(d)=\mathfrak S(Nd)\ll\ell\)：
\[
 \mathfrak S(N)b(d)\mathcal C_{Nd}(R/d)
 =\log(R/d)+c_N+\sum_{p|d}\frac{\log p}{p-1}
 +O_A(\ell L^{-A}), \tag{5}
\]
其中 d 与 N 互素保证 prime contributions 分开。
对 \(R/x_0<d\le R\)，(2) 给左侧 \(O(H+\ell)\)，右主项亦为 \(O(H+\ell)\)（d≤N 且 \(\sum_{p|d}\log p/(p-1)\ll\ell\)）。故由 (4)
\[
 \boxed{\mathfrak S(N)\mathcal F_R(P)=
 \sum_{\substack{d|P,\ d\le R\\(d,N)=1}}\mu(d)
 \left(\log(R/d)+c_N+\sum_{p|d}\frac{\log p}{p-1}\right)
 +O_A(\tau(P)\ell L^{-A}+(H+\ell)D_{\rm near}(P)).} \tag{6}
\]
这是**真实全部导子 coefficient** 的 affine divisor-ramp 转化，含明确 constant、prime-local correction 和近界处统一 error，不假装所有 \(R/d\) 都够长。

这一误差的意义：首项 \(τ(P)\ell L^{-A}\) 在实际 \(\Lambda\) weighted 绝对和上任意 log 小，因为 \(\sum_{P<N}\Lambda(N-P)\tau(P)\ll L\sum_{P<N}\tau(P)\ll N L^2\)。第二项真正未受控；若绝对计 \(D_{\rm near}\)，对真 prime n 每 d⊥N 部分给 \(\ll N/\varphi(d)\)（d≤R<√N，uniform BT）。同时
\(\sum_{A<d≤B}1/\varphi(d)\ll 1+\log(B/A)\)：展开 \(d/\phi(d)=\sum_{e|d}\mu^2(e)/\phi(e)\)，乘 \(d^{-1}\)，内调和和
\(\sum_{A/e<j≤B/e}1/j\ll1+\log(B/A)\)（A/e<1 时也成立），外 \(\sum\mu^2(e)/(e\phi(e))\) 收敛。非平凡 prime powers 首端乘 \(D_{\rm near}\le\tau(P)=N^{o(1)}\) 后幂小。因此
\[
 \sum_{P<N}\Lambda(N-P)D_{\rm near}(P)\ll N(H+1)+N^{1/2+o(1)},
\]
从此误差估算至多 \(O(N(H+\ell)(H+1))\) 太大于 \(N\mathfrak S(N)\)（\(\mathfrak S(N)\ll\ell,\ H\asymp\ell^2/\log\ell\)）。这不是说误差实际有该下界，而是指出直接绝对计数无法完成目标；要么对真实短补商核取有号信息，要么在 near 区域有更强表示，不能直接丢弃全部边界。B9 Dickman 小补商障碍与此一致。

## 3. 中心 divisor ramp 的有限几何结论：偶数六因子已双符号

对任意正实 \(a_i\)（可视为 \(\log p_i\) 的比例），定义
\[
 \mathcal R_k(a_1,\ldots,a_k)=
 \sum_{S\subset\{1,\ldots,k\}}(-1)^{|S|}
      \left(\tfrac12\sum_{i=1}^k a_i-\sum_{i\in S}a_i\right)_+ .
\]
对 k≥3 奇数，配对 S 与 S^c：符号反转、线性楔的未截断值反转，因此两个半和的 signed 部分相等；而未截断全线性和在 k≥2 为0，所以 \(\mathcal R_k=0\)。k=1 不满足该消去。对 k=2，此式非负。k=4 的式子总 ≤0：令 \(I_j(x)=1_{[-a_j/2,a_j/2]}(x)\)、\(W=I_1*I_2*I_3*I_4\)。由于 \(I_j'=\delta_{-a_j/2}-\delta_{a_j/2}\)，卷积 ramp 的第二导数是 δ，故 \(W''(0)=\mathcal R_4\)（左端 support 下为0，分布积分两次，或直接四阶有限差分）。令 \(V=I_1*I_2,\ U=I_3*I_4\)，各为对称、非增于正轴的连续分段线性梯形；\(W''(0)=\int V'(x)U'(-x)dx=-\int V'(x)U'(x)dx\le0\)。这不是对 k≥6 的符号定理。

**六因子已经双符号。** 以下是精确整数 example，可直接遍历64 subsets：
\[
 a^-=(14,9,27,43,17,91),\quad A^-=201,\quad
 \mathcal R_6(a^-)=-18;
 \qquad
 a^+=(10,11,12,13,14,15),\quad A^+=75,\quad
 \mathcal R_6(a^+)=56.
 \tag{7}
\]
分别用 twice-ramp integer sum 为−36、112。两组总和均奇数，所有 subset 值距中心至少1/2，恰32个在下半区、32个在上半区。详见实际核验脚本。故试图以配对 \(d\leftrightarrow P/d\) 对所有 even \(\omega(P)\) 推出同一 signed inequality 是错误的（甚至从6开始），不能凭 2/4 情形外推。

## 4. 双符号反例可实现于**真实** \(\mathcal F_R(P)\)（非只简化 ramp）

对 (7) 任一固定整数向量 \(a_i\)，令独立尺度 T→∞，选不同 odd primes \(p_i\asymp T^{a_i}\)（PNT 给每区间足够多 prime），\(P=\prod_{i=1}^6 p_i,\ N=2P+2\)。则 N 偶，P∼N/2、\((P,N)=1\)（odd P, \((P,2)=1\)），P squarefree、\(\mu(P)=1\)。若 \(A=\sum a_i\)，有
\[
 \log P=A\log T+O(1),\quad
 \log d=\Big(\sum_{i\in S}a_i\Big)\log T+O(1)\ \ (d|P),\quad
 \log R_{\rm low}=\tfrac A2\log T+O(1)-C_A\ell^2/\log\ell.
\]
所有 subset gap≥1/2，所以大 T 时 d≤R **精确**对应 \(\sum_{i\in S}a_i<A/2\)，每个这种 d 的 \(\log(R/d)\ge(1/2-o(1))\log T\gg L\)，远超过固定阈值 H；换言之本族的 \(D_{\rm near}(P)=0\)。有至多64个 divisor，\(c_N=O(\ell)=o(\log T)\)，\(\sum_{p|d}\log p/(p-1)=o(1)\)（每个 exponent 固定>0）。故真实式 (6) 直接给
\[
 \mathfrak S(N)\mathcal F_{R_{\rm low}}(P)
 =\mathcal R_6(a)\log T+o(\log T).
\]
即第一族 \(-18\log T+o(\log T)\)，第二族 \(+56\log T+o(\log T)\)。由于原 low conductor 去 r=1 只减 \(\mathfrak S(N)=O(\ell)=o(\log T)\)，**原真实全部 \(1<r\le R_{\rm low}\) 的局部 coefficient 同样两种相反符号**，而 \(\mu(P)=1\) 也无法翻成统一 sign。截断修正 \(R_{\rm low}/\sqrt N\) 已明确吸收，并非借用 exact √P 不适用的 sign。

本族 \(n=N-P=P+2\) 未知是否真 prime（也可能 \(\Lambda(n)=0\)）。所以它严格反驳真实 low coefficient 的**普适点态同符号**企图，而**不**证明 Λ-weighted 真相关的大下界，不反驳任何实际 Goldbach 命题，也不表明这两族使总残差一定失控。B20/B24 的有号总和方法仍必要；此反例说明仅以 subset-sum 的中心对称性做普适单边 bound 不足。

## 5. 复验、结论边界

[verify-B25.mjs](verify-B25.mjs) 与 [verification.json](verification.json) 记录实际 V8：3200组 Euler 卷积 rational exact、7个局部 log derivative 比率相消、330个四因子整数 ramp 非正、792个五因子整数 ramp=0、两组6因子整数 twice-ramp −36、112，各32/32 subset，全部通过。解析 uniform asymptotic (1)–(6)、PNT 选 primes 及实际反例转移靠上述数学证明，不从有限实验外推。无 Lean 运行声明。

真正新增的工具是全 \(\omega(r)\) 的实际 \(\mathcal C_Q\) 统一 affine 展开、全域 bound、精确 \(c_N\) 与 \(\log p/(p-1)\) correction，以及真实完整 low coefficient 的双符号障碍。这提供下一步可以控制的精确 near-ramp error，而尚未控制其真实有号 \(\Lambda\mu\) 累加或全部 B9 high r 的 many-prime 层。不能由 B24 的固定 k 证明和本稿的 pointwise 变形相加得到强 Goldbach。
