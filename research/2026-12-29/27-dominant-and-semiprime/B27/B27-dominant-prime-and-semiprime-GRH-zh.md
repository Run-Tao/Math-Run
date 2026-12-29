# B27：原残差的 dominant-prime 扇区、真 prime 的有利项及精确 semiprime 障碍

2026-12-29｜接 [B25 全 low Euler 核](../../25-full-cutoff-euler/B25/B25-full-cutoff-euler-and-sign-barrier-zh.md) 与 [B26 全 marked/Cramér 消去](../../26-full-marked-residual/B26/B26-full-marked-and-cramer-residual-GRH-zh.md)。本稿将剩余物理 P=N−n 再分为三类：真 prime，semiprime，以及具有一个超过 K 的 dominant prime 且较小余因子 h 的 rough composite。严格得到前者对真实 E 的**有利**半 Goldbach 项，第二者的**不利**精确加权 semiprime 项，第三类中至少三素因子的未标记 dominant 部分可忽略。局部 Euler 与 sieve 估计本身无条件；把剩余量限制 unmarked 是 B26 的 **GRH 条件**，该条件保留。不证明剩余 rough composite 的符号，不宣布 Goldbach。

## 1. 定义和结果概览

沿 B26 锐截断，N 偶，\(L=\log N,\ell=\log L,\ \alpha=\sqrt N/L^D\)，\(R=R_{\rm low}=\sqrt N\exp(-C_A\ell^2/\log\ell)\)，\(K=\lfloor N/\alpha\rfloor\)（\(K>\sqrt N\) 对充分大的 N）。\(P=N-n\)，\(Q_{\rm ramp}\) 不使用额外 smoothing。令 \(H=1+\log(K/R)+C'\ell^2/\log\ell=O(1+\ell^2/\log\ell)\)（C' 足够大用于下面统一 Euler asymptotic），\(x_0=\exp(C'\ell^2/\log\ell)\)。记 K(P)=K_L(P)+K_H(P) 为 B26 的**真实**低/高 coefficient：
\[
 \begin{split}
 K_L(P)&=\mathfrak S(N)\left(G_R(P)-1\right),\\
 G_R(P)&=\sum_{r\le R,(r,N)=1,\mu^2(r)=1}f_r(P)
       =\sum_{\substack{d|P,d\le R\\(d,N)=1}}\mu(d)b(d)\mathcal C_{Nd}(R/d),\\
 K_H(P)&=\sum_{\substack{d|P,\mu^2(d)=1,d\perp N\\q\ {\rm sqfree},(q,dN)=1,\ R<dq\le K}}
 \frac{\mu(d)}{\phi(q)}\sum_{\substack{e\le E_H,\ (e,dqN)=1}}
 \frac{\mu(e)}{\phi(e)}\left(\log\frac{P}{dq e\alpha}\right)_+,\quad
 E_H=\lfloor N/(R\alpha)\rfloor .
 \end{split}
 \tag{1}
\]
其中 \(b(d)=\prod_{p|d}(p-1)/(p-2)\)，\(\mathcal C_Q\) 是 B25 的正 Euler 和。明确去掉 low r=1。由 B26，GRH 下
\(\mathcal E_\alpha=-\sum_{n<N,(n,N)=1,\varpi(P)<K_0}\Lambda(n)\mu(P)K(P)+O_A(NL^{-A})\)。
取原参数 K0≥3（B20 可固定取充分大）。

**结果。** 设
\[
 \mathcal Q(N)=\sum_{\substack{P=pq<N,\ p<q,\ p,q\ {\rm prime}\\(pq,N)=1}}
        \Lambda(N-pq)\,\frac{p-2}{p-1}\log p.
 \tag{2}
\]
此量非负、\(\ll N\mathfrak S(N)\) 无条件。令 \(\mathcal R_{\rm rem}(N)\) 为 B26 的真正剩余 unmarked 子和，进一步只保留 \(P\) squarefree、\(\omega(P)\ge3\)、且不属下述 dominant sector：
\[
 P=p_{\rm big}h,\quad p_{\rm big}>K\ {\rm prime},\quad h\le R/x_0 .
\]
则在 GRH 下
\[
 \boxed{
 \mathcal E_\alpha(N)=(1/2+o(1))\,G_\Lambda(N)-\mathcal Q(N)+\mathcal R_{\rm rem}(N)
       +o(N\mathfrak S(N)).}\tag{3}
\]
这是确切的 signed physical-sector reduction，不是将 \(\mathcal Q\) 的猜想尺度当定理；尤其不说真 prime P 的 sector 本身 \(o(N\mathfrak S(N))\)。若将 B6 identity \(G_\Lambda=\mathfrak S(N)(N-L_\mu)+\mathcal E_\alpha+O_A(NL^{-A})\) 和 B21/B23 的条件 \(L_\mu=o(N)\) 代入，得到
\[
 (1/2+o(1))\,G_\Lambda(N)=N\mathfrak S(N)-\mathcal Q(N)+\mathcal R_{\rm rem}(N)+o(N\mathfrak S(N)).
 \tag{4}
\]
该式不已知右侧为正；精确暴露了还需的 \(\mathcal Q-\mathcal R_{\rm rem}\le (1-\delta)N\mathfrak S(N)\) 一类单侧目标，不能当作 Goldbach 定理。

## 2. 正 q-weight 的另一个统一 affine Euler 公式

定义与 B25 \(\mathcal C_Q\) 不同的
\[
 \mathcal D_Q(x)=\sum_{\substack{q\le x,\mu^2(q)=1\\(q,Q)=1}}\frac1{\phi(q)}.
\]
任意偶 Q≤N^B 固定 B，若 \(x\ge x_0=\exp(C'\ell^2/\log\ell)\)，则给定 A 选充分大 C'，统一
\[
 \mathcal D_Q(x)=\frac{\phi(Q)}{Q}
 \left(\log x+\gamma_{\rm E}+\sum_{p|Q}\frac{\log p}{p-1}
                   +\sum_{p\nmid Q}\frac{\log p}{p(p-1)}\right)+O_{A,B}(L^{-A}).
 \tag{5}
\]
证明完全按 B25 的 harmonic convolution。Dirichlet series factor \(\zeta(1+s)H_Q^*(s)\)：
p|Q 的 H 因子 \(1-p^{-1-s}\)，p∤Q 为 \((1-p^{-1-s})(1+p^{-s}/(p-1))\)。local h coefficients：排除 p 时 h(p)=−1/p、其余0；保留 p 时 h(p)=1/[p(p−1)], h(p²)=−1/[p(p−1)], 其余0。取 \(\sigma=\log\ell/(2\ell)\) 得 \(\sum|h(v)|v^\sigma=\exp(o_B(\ell))\)（排除 primes 的绝对矩同 B25，保留的 \(\sum p^{-2+2\sigma}\) 收敛）。harmonic number 卷积
\(\sum_{v≤x}h(v)H_{\lfloor x/v\rfloor}=H_Q^*(0)(\log x+\gamma_{\rm E})+(H_Q^*)'(0)+O(\sigma^{-1}x^{-\sigma}e^{o(\ell)})\)。H_Q^*(0) 的保留 local factor恰1、排除因子 \((1-1/p)\)，故 \(\phi(Q)/Q\)；保留 log derivative \(\log p/(p−1)-\log p/p=\log p/[p(p−1)]\)，排除导数 \(\log p/(p-1)\)。即 (5)，适用 Q 的固定 polynomial upper bound，不调用 fixed h 渐近于 growing h。

另常用无条件粗界
\[
 \sum_{a<q\le b}1/\varphi(q)\ll 1+\log(b/a)\quad(0<a\le b).
 \tag{6}
\]
同 B25 §2，展开 \(q/\phi(q)=\sum_{d|q}\mu^2(d)/\phi(d)\)，内 harmonic interval \(O(1+\log(b/a))\)（即使 a/d<1），外 \(\sum_d\mu^2(d)/(d\phi(d))<\infty\)。故在任何 P 上由 (1) 可取
\[
 |K_H(P)|\ll \tau(P)(1+H)^3 . \tag{7}
\]
因 fixed d 时 q 窗宽 \((R/d,K/d]\) 的 harmonic 质量 O(H)，e≤E_H 的 harmonic 质量 O(H)，ramp \(\log^+(P/(dq e\alpha))\ll H\)（因为 dq>R）。比 B26 纯 polylog bound 更适合 prime/semiprime P。

## 3. Uniform 双线性式上筛：随后所有物理 sector 共用

可先限 polylogarithmic 中央域
\[
 N/L^{C_b}\le P,n=N-P\le N-N/L^{C_b}
\]
并固定 C_b 充分大；B26 (3) 的 \(\tau(P)L^4\) 与 Cauchy 已给出两端任意 log 小量。以下 p_big, q 等为真正 prime，不是作为 µ 的无号替代。

任意固定或随 N 变化的 squarefree \(h\le\sqrt N,\ h\perp N\)，数 prime v、prime \(n=N-hv\)，且 \(hv,n\) 在该域、v≥\(N^{1/2-o(1)}\)。取 \(Y=N/h\), \(z=Y^{1/100}\)，于是 v,n≫z，\(\log Y\asymp L\)。对每 prime \(p\le z\)，两线性式 \(v\) 与 \(N-hv\) 合计 forbidden residue 数：
- \(p\mid h\) 时后者非零常数（h⊥N），禁 v=0 一类；
- \(p\mid N\) 时 h⊥p，两个零点合并为0，一类；
- \(p\nmid Nh\) 时恰两类不同的零点；
p=2|N 始终只禁一类。故 \(\nu(p)<p\)，至多2。对 p>z 无限制。Tao–Teräväinen Lemma3.2（B10 使用的统一 residue upper sieve）给 prime v 人数≤
\[
 CY\prod_{p\le z}(1-\nu(p)/p)
 \ll \frac{Y}{(\log Y)^2}\prod_{p\mid Nh,p>2}\frac{p-1}{p-2}
 \ll \frac{N\mathfrak S(Nh)}{h L^2}.
\]
常数**不依 h 或 growing N 的 prime divisors**，只用禁类数固定上界2；最后 \(\log Y\asymp L\)，幂端点保证 prime v/n 不等于筛小素数。乘 \(\Lambda(n)\le L\)，得
\[
 \sum_{\substack{v\ {\rm prime},\,N-hv\ {\rm prime}\\{\rm central\ above}}}\Lambda(N-hv)
 \ll \frac{N\mathfrak S(Nh)}{hL},\qquad
 \mathfrak S(Nh)=\mathfrak S(N)b(h).
 \tag{8}
\]
h=1 亦成立。接下来不需要对 growing h 的任何 asymptotic，只用这个 upper sieve。proper prime powers 首端 n：总数 O(√N L)，Λ≤L；在 prime/semiprime/unique dominant-prime sector 后端至多一份合适的因式分解（p_big>K>√N 唯一；p<q semiprime 唯一），kernel bound (3) 乘 \(\tau(P)=N^{o(1)}\) 后 total \(N^{1/2+o(1)}\)。非单位首端已在 B26 另记，同样可忽略。 

## 4. dominant-prime sector 的 ≥3 因子物理整数：真实 high 和的绝对小量

设 squarefree \(P=p_{\rm big}h\)，\(p_{\rm big}>K\), \(h\le R/x_0\), \((P,N)=1\)，p_big 唯一，且暂不要求 ω(h)≥2。所有 \(d|P,d\le K\) 必为 \(d|h\)。low kernel 全部 d|h 都≤\(R/x_0\)，B25 (5) 一致给
\[
 \mathfrak S(N)G_R(P)
 =\sum_{d|h}\mu(d)
    [\log R-\log d+c_N+\sum_{p|d}\log p/(p-1)]
   +O_A(\tau(h)\ell L^{-A}).
\]
若 ω(h)≥2，\(\sum_{d|h}\mu(d)=0\)、\(\sum_{d|h}\mu(d)\log d=0\)，且任意 additive prime weight \(\sum_{d|h}\mu(d)\sum_{p|d}u(p)=0\)，因为其每 p contribution 是固定项乘 \(\sum_{\tilde d|h/p}\mu(\tilde d)=0\)。所以真实 low coefficient
\[
 K_L(P)=-\mathfrak S(N)+O_A(\tau(h)\ell L^{-A}).\tag{9}
\]
**不是** K_L≈0，减 r=1 的 correction 必保留。在 B26 unmarked 剩余量上，乘 B21 的正少标质量 \(\ll NL^{-\gamma}\)，该常数项 \(o(NS)\)；错误按 \(\sum\Lambda\tau(P)\ll NL^2\) 与足够大 A 给 negligible。这一步不声明未施 unmarked 限制的该 sector 的 low signed sum 自动小。

high (1) 中 d|h。固定 e⊥dN，q 在 \((R/d,K/d]\) 及 q⊥deN 上，定义 \(W(t)=\log(P/(de\alpha t))_+\) 非负单调，受 \(H\) 控制，total variation ≤H。\(\,R/d\ge x_0\)，故在整个 q 窗用 (5) 对 \(Q=deN\)（≤N^{2}）做 Abel；affine-log 的常数项在相减中**直接消失**，得
\[
 \sum_{\substack{R/d<q\le K/d\\(q,deN)=1,\ \mu^2(q)=1}}\frac{W(q)}{\phi(q)}
 =\frac{\phi(deN)}{deN}\,I(P,e)+O_A(H L^{-A}),
\quad I(P,e)=\int_R^K \left(\log\frac{P}{e\alpha u}\right)_+\frac{du}{u}.
\]
主积分代 \(u=dt\)，完全取消 d；\(0\le I(P,e)\ll (1+H)^2\)。再 sum e,d（\(\sum_{e≤E_H}1/\phi(e)\ll H+1\)），误差 \(\ll_A\tau(h)L^{-A}\)（提高 A 吸收 \(H^2\)）。主项因 d⊥eN、e⊥N，有
\[
 \frac{\phi(deN)}{deN}=
 \frac{\phi(d)}d\frac{\phi(e)}e\frac{\phi(N)}N,\qquad
 \sum_{\substack{d|h\\(d,e)=1}}\mu(d)\frac{\phi(d)}d
 =\prod_{\substack{p|h\\p\nmid e}}1/p=\frac{\gcd(e,h)}h
\]
（h squarefree）。故原 high kernel 具有精确近似
\[
 K_H(P)=\frac{\phi(N)}{N h}
 \sum_{\substack{e\le E_H\\(e,N)=1}}
       \frac{\mu(e)\gcd(e,h)}{e} I(P,e)
   +O_A(\tau(h)L^{-A}). \tag{10}
\]
用 \((e,h)=\sum_{g|e,g|h}\phi(g)\) 及 \(\sum_{e≤E_H}\gcd(e,h)/e\le\tau(h)(1+\log E_H)\ll\tau(h)(1+H)\)，遂
\[
 |K_H(P)|\ll \frac{\tau(h)}h(1+H)^3+O_A(\tau(h)L^{-A}).
\]
在 h≤R/x0 的真实范围用 (8) 得
\[
 \sum_{\rm dominant\ sector}\Lambda(n)|K_H(P)|
 \ll \frac{N\mathfrak S(N)(1+H)^3}{L}
       \sum_{\substack{h\ge1\\\mu^2(h)=1,(h,N)=1}}\frac{\tau(h)b(h)}{h^2}
       +o(NS)
 =o(N\mathfrak S(N)).
\]
因为 b(h)≤\(2^{\omega(h)}=\tau(h)\)、\(\sum_h\tau(h)^2/h^2\) 收敛（固定 Euler product），H 为 poly(ℓ)。注意这是 high 的**绝对** bound，不依赖 Cramer、mark 或 µ 符号；用了 h≤R/x0 的 gap 令每个 d 的 q-window uniform (5)。结合 (9) 与 B26 只剩 unmarked 的事实，所有 \(\omega(h)\ge2\) 的该 dominant sector 都可从剩余量删除成 \(o(N\mathfrak S(N))\)。

## 5. 真 prime P 与 semiprime P 单独精确识别，不把它们误当全残差

这两种物理 P 的 occupied bands 数≤2<K0，故在 B26 的真实 unmarked 支撑，不会被前述 marked 消去误删。只需 squarefree；n,P unit 的约束如前，所有 exceptional prime powers/端点误差可幂小或任意 log 小。

### 5.1 真 prime P 的有利项

在 polylog central 区，P≥N/L^{C_b}≫R。d≤R 的 divisor 只有1，故 \(G_R(P)=\mathcal C_N(R)\) 精确。B25 Euler 式给
\[
 K_L(P)=\log R+c_N-\mathfrak S(N)+O_A(\ell L^{-A})
       =\tfrac12 L+O(H+\ell),\qquad \mu(P)=-1.
\]
即对真 prime P，原余项的低部 \(-\Lambda(n)\mu(P)K_L(P)\) 有利（正），且因 \(\log P=L+O(\ell)\) uniformly central，
\[
 E_{\rm low,prime\ P}
   =(1/2+O((H+\ell)/L))G_\Lambda(N)+o(N\mathfrak S(N)).
\]
写 multiplicative error 对 \(G_\Lambda\) 保留未知真实值：中心真 prime P 时 \(\Lambda(P)=\log P\)，外端的 GΛ weighted mass 至多 \(N L^{2-C_b}\)，prime powers P 的份额≤\(N^{1/2+o(1)}\)（unit P prime dividing N 的次要项另忽略）。任意 N 正主项大小不预设。
由 (7)，此 sector high coefficient \(O((1+H)^3)\)，且 h=1 的 (8) 真 prime pair weighted count≪\(N\mathfrak S(N)/L\)，故 high 份额绝对 \(o(N\mathfrak S(N))\)。因此全部 prime-P 的贡献确为 ~½ Goldbach 加小量。**若试图把整个 low kernel 都证明小，会错误地把此明确有利项也要求消去。**

### 5.2 真实 semiprime P 的非负加权障碍

设 squarefree \(P=pq\)，\(p<q\) primes，unit。polylog central 时 \(q>\sqrt P\ge\sqrt{N}/L^{C_b/2}\gg R\)（\(R=\sqrt N e^{-H_R}\) 的 \(H_R\gg\ell\)），故 low 的 divisors 只有1与可能的 p≤R：
\[
 G_R(P)=\mathcal C_N(R)-1_{p\le R}b(p)\mathcal C_{Np}(R/p).
\]
若 \(p\le R/x_0\)，B25 (5) 给真正
\[
 \mathfrak S(N)G_R(P)
 =(\log R+c_N)-[\log(R/p)+c_N+\log p/(p-1)]+O_A(\ell L^{-A})
 =\frac{p-2}{p-1}\log p+O_A(\ell L^{-A}).
\]
若 \(p>R/x_0\)，则 \(\log p=\frac12L+O(H+\ell)\)；若 p≤R，第二项 \(b(p)\mathfrak S(N)\mathcal C_{Np}(R/p)=\mathfrak S(Np)\mathcal C_{Np}(R/p)=O(H+\ell)\) 由 B25 全域 positive kernel bound (2)，若 p>R 该项为0。故在 transition 区也有
\[
 K_L(P)=\frac{p-2}{p-1}\log p-\mathfrak S(N)+O(H+\ell)
\]
与 away-transition 的更小误差兼容。这里 \(\log p/(p-1)\) 来自实际 Euler derivative，减 \(\mathfrak S(N)\) 是 r=1 correction，不应遗忘。

按 (8) 取 h=p，q≥√P≥N^{1/2-o(1)}，对所有 p≤√N 的 uniform sieve 得 semiprime weighted **count**
\[
 \sum_{\substack{n\ {\rm prime}\\P=pq,\,p<q}}\Lambda(n)
 \ll \frac{N\mathfrak S(N)}{L}\sum_{3\le p\le\sqrt N}\frac{b(p)}p
 \ll \frac{N\mathfrak S(N)\ell}{L}.
\]
因此 \(O(H+\ell)\) 以及 \(-\mathfrak S(N)\) 的 low 误差总均为 \(o(N\mathfrak S(N))\)；high 用 (7) 的 τ(P)=4，同样小（\(H^3\ell/L=o(1)\)）。由于 μ(P)=+1，原 \(-\Lambda\mu K\) 的总 semiprime 项即 \(-\mathcal Q(N)+o(N\mathfrak S(N))\)，其中 (2) 包含整个区间（polylog 外端 trivial weighted \(O(NL^{2-C_b})\)，proper prime power 首端 negligible）。相同 sieve 加 \(\log p\) 权：
\[
 \mathcal Q(N)
 \ll \frac{N\mathfrak S(N)}{L}\sum_{p\le\sqrt N}\frac{b(p)\log p}{p}
 \ll N\mathfrak S(N)
\]
非负且至多常数倍主尺度；该 bound 没有证明常数 <1。

**只作标识的 HL heuristic（未用作证明）：** 若对每 p 的真 prime-pair \(q,N-pq\) 有相应 uniform HL 渐近，主候选为 \(\frac{N\mathfrak S(Np)}{p\log(N/p)}\)。乘 \((p-2)/(p-1)\log p\) 恰消去 \(\mathfrak S(Np)/\mathfrak S(N)=b(p)\)，然后以素数积分估
\(\sum_{p\le\sqrt N}\log p/[p\log(N/p)]\approx\int_2^{\sqrt N}dt/[t\log(N/t)]\to\log2\)。故 \(\mathcal Q\) 的 heuristic 常数 \(\log2\approx0.693\)，但当前 upper sieve 仅 \(O(NS)\)，绝不使用这一猜测值作为已证单侧 margin。

综上 prime P、semiprime P 和 dominant p_big h(ω(h)≥2) unmarked sector 已全部按其真实 kernel 去除，(3)–(4) 成立。P=1 的项至多 \(L^{O(1)}\) negligible，非 squarefree P 因 μ(P)=0 没有 contribution。其余 unmarked squarefree rough composite 仍待研究。

## 6. 有限核验

[verify-B27.mjs](verify-B27.mjs) 与 [verification.json](verification.json) 保存实际执行的精确整数/有理数对照：2400组 \(\mathcal D_Q\) Euler coefficient convolution，6840组 \(\sum_{d|h,(d,e)=1}\mu(d)\phi(d)/d=(e,h)/h\) 恒等式，4440组至少两素因子的线性/加性 Möbius sums 消失，1730组 semiprime 的真实 \(\mathcal C_N(R)-b(p)\mathcal C_{Np}(R/p)\)（含 p>R 情形），全部通过。未运行 Lean；数值不验证 GRH、HL heuristic 或解析渐近。

真实余项已进一步隔离，但**未证明** \(\mathcal Q\) 的必要单侧常数及其余 \(\mathcal R_{\rm rem}\) 的符号，故 (4) 不是 Goldbach 证明。
