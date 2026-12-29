# B33：全 central truncated-power 实际矩、极小 cutoff 补齐与排除低因子阶的正剩余（GRH）

2026-12-29｜接 [B30 continuum ramps](../../30-continuous-factor-geometry/B30/B30-continuous-cutoff-geometry-GRH-zh.md)、[B31 unsigned Cramér Euler model](../../31-parity-model-geometry/B31/B31-parity-model-geometry-barrier-zh.md)、[B32 true semiprime sieve](../../32-large-prime-marker/B32/B32-grh-semiprime-sieve-and-marker-obstruction-zh.md)。本稿给出真正 Λ(n) 权：将 B30 实际 short-ramp asymptotic 统一从固定 θ>0 推到 θ→0（α=exp(L^η)），并支付更小 t 的绝对积分成本及中心上端 BV gap，求出全部固定阶 centered truncated powers 的精确主项。进一步对固定充分大 k 给出**排除 Ω<4 后真实剩余高阶 D_k 总和严格为正**（可排除任意固定低 Ω 阶），但不是恰四素因子 P 的下界，也不是 B29 D1 有利项预算。最后给出 exact parity-selective moment 仍缺的部分；B31 正模型并不因增加此无号矩族就自动排除。

## 1. 定理及实际参数

N偶，L=log N，ℓ=log L，P=N−n，I任意中央整数子区间，n,P≥N/L^C 固定 C。延用 B20 amplifiers 的 bands, p⊥N，选择 \(0<\kappa<\vartheta<\eta<1/3\)，\(2\vartheta+3\kappa<1\)（例如足够小的合法 κ，ϑ=.1, η=.2）。K0 固定且≥4，足以满足下述指定任意 log 目标，w=L^{B_*}。记 \(\mathcal U(I)=\{n\in I:(P,N)=1,\varpi(P)<K_0\}\)。
定义真实截断
\[
 F_t(P)=\sum_{d|P}\mu(d)(t-\log d)_+,\qquad
 D_k(s;P)=\sum_{d|P}\mu(d)(s-\log d)_+^k,\qquad
 \mathscr D_k(P)=D_k(\tfrac12\log P;P).
\]
GRH（来自 B20/B23）下：

1. 对任意预给 A>0，取足够 D，uniform t↑范围
\[
 \boxed{ t\in[L^\eta,L/2-D\ell]\quad\Longrightarrow\quad
 \sum_{n\in\mathcal U(I)}\Lambda(n)\mu²(P)F_t(P)
 =|I|\mathfrak S(N)+O_A(NL^{-A}). }\tag{1}
\]
同一 bands、K0,w,D 可同时适用所有 t,I；选定一个 log 精度而非声称固定 K0 对所有 A 无限强。

2. 每个固定 k≥1（k 可任意大但先固定后 N→∞），
\[
 \boxed{\sum_{n\in\mathcal U(I)}\Lambda(n)\mu²(P)\mathscr D_k(P)
 =k|I|\mathfrak S(N)(L/2)^{k-1}+o(N\mathfrak S(N)L^{k-1}).}\tag{2}
\]
误差 uniform I，可取某固定正 log saving（依参数），不是同时 k→∞ 的 statement。

3. 对整个中央大区间、任意充分大的固定整数 k（绝对常数决定下限），
\[
 \boxed{\sum_{\substack{n\in\mathcal U(I_{\rm central})\\ \omega(P)\ge4}}
     \Lambda(n)\mu²(P)\mathscr D_k(P)
     \ge k\,2^{-k}N\mathfrak S(N)L^{k-1}>0.}\tag{3}
\]
同法可排除任意固定 \(\omega(P)\le r_0\)（k 需更大）。(3) 是实际 high-order signed kernel 的正剩余，**不限制 Ω 上端，不等于恰四 primes 的正下界，不意味着 D1 正或 B29 有利预算已满足**。

## 2. (1) 的 direct short proof：不再经过 B30 long signed Gα

### 2.1 true 全体 short 主项（ordinary maximal BV）

令 α=e^t∈[exp(L^η),√N/L^D]。对全部 unit P 的 \(\Lambda(n)\mu²(P)F_t(P)\)：
\(\mu²(P)=\sum_{j²|P}\mu(j)\)，截 j≤B_s=L^b。tail 按 \(|F_t(P)|≤ L\tau(P)\) 与 Λ≤L，
\(\sum_{P≤N,j²|P}\tau(P)\ll\tau(j²)NL/j²\)，故 j 大总尾 \(O(N L^{O(1)}B_s^{-1/2})\)，b 取大。d≤α、j≤B_s，模 \(r=[d,j²]\le√N/L^{D-2b}\)，且 r⊥N；AP 为 n≡N mod r。unit 限制可暂删（保留 d,j⊥N）：真正 Λ(n) 的例外 n 与 N 非互素只可能 p|N 的 prime powers，\(O(L^2)\) 个，乘任意固定 τ(P)^C L^C 仍 N^{o(1)}。普通 **maximal** BV（任意 I 取两前缀差）适用，D≥2b+B_{BV}。同模的 (d,j) 重计≤τ(r)^2；weighted BV 可由 unweighted maximal BV 加阈值切分得出：τ(r)^2≤L^H 部分乘 L^H；其余用 \(E(r)\ll NL/r\)（r≤√N 的每 AP 粗计）与 fixed \(\sum_{r≤N}\tau(r)^4/r=L^{O(1)}\)，任意选 H 大；log weight≤L 也吸收。未跳到 α=√N。

主项为
\[
 |I|\sum_{\substack{d≤\alpha,\ j≤B_s\\(dj,N)=1}}
    \frac{\mu(d)\mu(j)}{\phi([d,j²])}\log(\alpha/d).
\]
按 B31 §4.1 的 u=1 aggregate reciprocal bound，扩 j 的尾 \(\ll N L^{O(1)}B_s^{-1/2}\)；Euler
\(\sum_{(j,N)=1}\mu(j)/\phi([d,j²])=A_0(N)a(d)\)（squarefree d）。取 B31 的 \(a(p)=(p-1)/(p²-p-1)\)，\(A_0(N)=\prod_{p\nmid N}(1-1/[p(p-1)])\)，
得到 \(|I| A_0(N) T^a_N(\alpha)\)，其中 \(T_Q^a(x)=\sum_{d≤x,(d,Q)=1}\mu(d)a(d)\log(x/d)\)。

### 2.2 T^a_Q 在 subpower x 的一致补充

B31 §4.3 用 \(\prod_{p\nmid Q}(1-a(p)p^{-s})=\zeta(1+s)^{-1}H^a_Q(s)\)，h(p^j)=p^-j (p|Q) 或 \(-p^{-(j-1)}/[p(p²-p-1)]\) (p∤Q)。现在 Q≤N^{1+o(1)}、\(x\ge \exp(\tfrac12 L^\eta)\)，不用 fixed σ=1/4 的较粗矩；改取 \(\sigma=\log\ell/(2\ell)\)。p|Q 的绝对矩因子 log 和≤\(O(\sum_{p|Q}p^{-1+\sigma})\)。分 p≤L²（\(p^\sigma≤\ell,\ \sum_{p≤L²}1/p=O(\log\ell)\)）及 p>L²（数量≪L/ℓ，每项≤O(\ell/L²)），得 \(O(\ell\log\ell)\)。非 Q primes 绝对乘积 uniformly bounded。故
\[
 \sum_v|h_Q(v)|v^\sigma\le \exp(O(\ell\log\ell)),\qquad
 \sum_{v>\sqrt x}|h_Q(v)|\le \exp(-c L^\eta\log\ell/\ell)
\]
（缩小 c，充分大 N）。对 v≤√x，用经典 integrated Mertens \(T_1^*(y)=\sum_{m≤y}\mu(m)m^{-1}\log(y/m)=1+O(e^{-c'\sqrt{\log y}})\)（B9），及 \(\sum|h_Q(v)|\ll L^{O(1)}\)。卷积得到
\[
 T^a_Q(x)=H^a_Q(0)+O_A(L^{-A})
\]
一致于所有上述 x,Q。Euler exact \(A_0(N)H^a_N(0)=\mathfrak S(N)\) 同 B31。于是全 unit true short unsigned sum 正是 \(|I|S+O_A(NL^{-A})\)。

### 2.3 从全体移除 marked：B20 对 unsigned ramp 直接成立

在 marked P 写 B20 的标准分解 \(P=a h\)（a 从 K0 个 selected bands 每带一个 prime），以相同 multiplicative ξ 和 cofactors ρ_T(h) 作确切 marked reconstruction，坏带内平方数按 B26/B30 用 divisor moments 和 \(p\ge f\) 的超log小量删除。squarefree 支持上 \(\mu²(P)=\mu²(a)\mu²(h)\)（(a,h)=1；a 已 squarefree），\(d=d_a d_h,\ d_a|a,d_h|h\)。**这里没有外乘 μ(P)**。取连续紧支撑 ramp \(W_L(v)=L W_1(v/L)\) 在真实全部 v=t−log d 的范围恒等 v_+；Fourier \(\widehat W_1(s)\ll(1+|s|)^{-2}\)，截高≤N^5，L1 O(L)，尾=o(N^{-2})；与 B30 §3 同法，实际只需 α≤N 的总范围。每固定 band subset d_a 与 Fourier frequency，a-side weight \(\mu(d_a)d_a^{-i\xi}\) 为 selected band primes 的合法 multiplicative function（ξ频率这里只是名字），h-side \(\mu²(h)\rho_T(h)\sum_{d_h|h}\mu(d_h)d_h^{-i\xi}\) 幅度≤τ(h)，α^{iξ} unit scalar。cap τ(h) at L^M 后除 L^M 应用 B20/B23 true prime−Cramer amplified comparison；cap tail ≤\(L^{-M}\sum(\Lambda+\Lambda_w)\tau(P)^2\ll NL^{4-M}\)，取更强精度支付 L1、\(2^{K0}\) 与 poly(ℓ) 个 T。故 marked \((\Lambda-\Lambda_w)\mu² F_t\) 任意 log 小，参数不依 t。

对 unsigned Cramer，B31 §3–4 的 **full minus exact occupied-set unmarked** 证明直接延用。唯一新要核的量：Bonferroni u≤exp(O(ℓ L^ϑ))（θ 固定处原仅记 N^o，但此处要显式），所以对 d1|u，\(x=\alpha/d1\ge\exp(\tfrac12 L^\eta)\)（η>ϑ），Q=Nu≤N^{1+o(1)}。于是 §2.2 uniform T^a_Q 适用。u>1 的 \(\sum_{d1|u}\mu(d1)=0\) 仍精确消 constant；u=1 仍 \(|I|S\)。B31 aggregate \( \sum_{u|\Pi}\tau(u)\phi((j,u))/\phi(u)\ll 3^{\omega(j)}L^{O(1)}\) 与 \(\sum_{u}a(u)\tau(u)\ll L^{O(1)}\) 支付所有 log errors；CRT floor errors至多 α N^.01+o≤N^.51+o。故 Cramer marked unsigned F 任意 log 小，与真实 marked discrepancy 合并，完成 (1)。此 proof 比 B30 signed long Gα 更直接，尤其 α subpower 时不强求短 μ character sums 的 long complement uniformity。

## 3. 上端 BV gap、下端绝对积分、physical center

### 3.1 upper gap O(ℓ) 不能用 ordinary BV 硬过 √N

设 t0=L/2-Dℓ，t0−ℓ仍在 (1) 范围。令 \(B_t(P)=\sum_{d|P,d≤e^t}\mu(d)\)。逐点
\(F_{t0}-F_{t0-\ell}=\ell B_{t0}+O(\ell\#\{d|P:e^{t0-\ell}≤d≤e^{t0}\})\)（等号包含在误差）。B28 double missing-band sieve 对固定 √N log^O(1) divisor windows、真实 prime Λ、unit P 与 unmarked U，给该 near-divisor weighted count \(\ll N L^{-2\delta+o(1)}\)（δ>0 固定），d 与 h=P/d 均固定正幂；恢复 proper prime powers 已幂小。将 (1) 作差，main 消，得 \(\sum_{\mathcal U(I)}\Lambda\mu² B_{t0}\ll NL^{-\delta'}\)，固定 δ'<2δ。用同 near sieve，对于任意 \(s\in[t0,L/2+O(\ell)]\)，step 与 t0 的差由 near count控制，且
\(F_s-F_{t0}=(s-t0)B_{t0}+O(\ell\,\#\{d|P:|\log d-L/2|\le C'\ell\})\)。
所以整个上端 gap 的 unsigned ramp sum 仍 \(|I|S+O(NL^{-\delta''})\)（固定较小 δ''>0），并 \(B_s\) 的 interval prefix \(\ll NL^{-\delta'}\)。这是在真实 **weighted sum** 上的延伸，不是 pointwise F 或 BV beyond √N。

### 3.2 小 t 到0：无需另猜 parity

对 0≤t≤L^η，使用 ordinary maximal BV 于 d≤e^t，unit d⊥N，放宽 unmarked、μ²并去 sign：
\[
 \sum_{\mathcal U(I)}\Lambda(n)\mu²(P)|F_t(P)|
 \le\sum_{d≤e^t,(d,N)=1}(t-\log d)
        \sum_{\substack{n\in I\\n\equiv N\bmod d}}\Lambda(n)
 \ll N(1+t)^2 .
\]
因 \(\sum_{d≤x}1/\phi(d)\ll\log(2x)\) 与 BV error 乘 t≤L；以最大 threshold e^{L^η} 一次给 uniform bound。于是 \(\int_0^{L^\eta}|H(t)|dt\ll N(1+L^\eta)^3\)，这里 H 是 weighted unsigned ramp sum。3η<1 正是这一低端成本的真实条件。

### 3.3 layercake and variable physical center

每 k≥2 的逐点精确
\[
 D_k(s;P)=k(k-1)\int_0^s(s-t)^{k-2}F_t(P)\,dt .
\]
逐 d 的 beta integral 即 \((s-\log d)_+^k\)。取任何 \(s=L/2+O(\ell)\)，在 [L^η,s] 用 (1) 和 §3.1；低端绝对成本（含应补 main）为 \(O_k(N L^{k-2+3\eta})+O_k(NS L^{k-2+\eta})=o(NS L^{k-1})\)，NS≳N。高端统一误差 \(O_k(N L^{k-1-\delta''})\)。故 interval-uniform
\[
 \sum_{\mathcal U(I)}\Lambda\mu² D_k(s;P)=k|I|S\,s^{k-1}+o(NS L^{k-1}).
 \tag{4}
\]
k=1 由上端 ramp extension 本身。

实际 \(a(P)=\frac12\log P\in[L/2-C'\ell,L/2]\)。对固定 k≥2，精确差
\(D_k(a(P);P)-D_k(L/2;P)=-k\int_{L/2-C'\ell}^{L/2}D_{k-1}(s;P)1_{a(P)\le s}\,ds\)。
条件 \(P≤e^{2s}\) 对应 n 的 suffix interval；(4) 的 uniform interval bound 令其 weighted cost ≪NS L^{k-2}ℓ=o(NS L^{k-1})。k=1 用 \(dF_s/ds=B_s\)（有限 knots 无碍）及 §3.1 step-prefix，成本≪NL^-δ' ℓ=o(NS)。这完整支付 physical logP 变化，没有混同 constant global L。证明 (2)。

## 4. 真正低因子阶排除：固定大 k 的高阶正剩余

设 actual squarefree P 含 r=ω(P) 个 primes，\(x_i=\log p_i\) 从小到大，c=logP/2。对于整数 k≥r，\(\mathscr D_k(P)\) 是 \(f(t)=(c-t)_+^k\) 在0的 r重 forward differences（定义 Δ_x f(t)=f(t)-f(t+x)）。其积分表示
\[
 \mathscr D_k(P)= k(k-1)\cdots(k-r+1)
       \int_0^{x_1}\!\cdots\!\int_0^{x_r}
       (c-u_1-\cdots-u_r)_+^{k-r}\,du_1\cdots du_r\ge0
\]
（k=r 时截幂0解释为正支撑指示，measure-zero boundary无碍）。任意部分 m≤r 的差分也非负且随 t 非增，因此 drop 其它差分逐次只会**增加**上界。对选中 subset S 用 derivative bound \(k^{|S|}(L/2)^{k-|S|}\prod_{i∈S}x_i\)（c≤L/2）。取 S 为 i<r 中 \(2kx_i/L<1\) 的那些，即精确普适
\[
 0\le \mathscr D_k(P)\le (L/2)^k
       \prod_{i<r}\min(1,2k\log p_i/L)\quad(r≤k). \tag{5}
\]
不依赖 balanced shape。

r≤3 时固定 h=∏_{i<r}p_i≤P^{(r-1)/r}≤N^{2/3}、q=p_r≥P^{1/r}。B27 §3 的 uniform two-linear-form sieve 直接可扩到这一 h≤N^{2/3} 范围：J=N/h≥N^{1/3}, q≥J/L^C（central P）, n≥N/L^C，筛 z=J^.01 仍小于两实际 prime；mod p|h,N 的局部禁类数依旧1类，其余两类，整体常数固定，logJ≍L。因 h⊥N 且 r−1≤2，\(S(Nh)=S(N)b(h)≤4S(N)\)。遂
\[
 \sum_{\substack{q\ {\rm prime},\,N-hq\ {\rm prime}\\{\rm central}}}\Lambda(N-hq)
 \ll NS/(hL)
\]
常数与 k 无关。proper prime powers n 的总成本 N^{1/2+o(1)}L^k；此 sector P factor 唯一排序，不能重复膨胀。删除 unmarked 条件用于非负 upper bound 合法。由 (5)，r≤3 contribution
\[
 \ll NS L^{k-1}2^{-k}
       \left(1+\sum_{p≤N}\frac{\min(1,2k\log p/L)}p\right)^2.
\]
对每固定 k，按 p≤\(N^{1/(2k)}\) 与其余分：
small \((2k/L)\sum \log p/p\ll1\)；large \(\sum1/p\le\log(2k)+O(1)\)（Mertens，常数独立 k，N→∞ 先于 k 固定）。故存在绝对 C0，使 r≤3 总≤\(C_0 (1+\log k)^2 NS L^{k-1}2^{-k}\) 对充分大 N（依 k）。而 (2) 在完整中央 I 给 total \((2k+o(1)) NS L^{k-1}2^{-k}\)。选固定 k≥3 且 \(C_0(1+\log k)^2<k/2\)，充分大 N 后剩余 r≥4 严格 ≥k NS L^{k-1}2^-k，即 (3)。同样 r≤r0 固定时 h≤N^{1-1/r0}, J≥N^{1/r0}，sieve 常数只依 r0，upper \(\ll_{r0}(1+\log k)^{r0-1}2^{-k}NS L^{k-1}\)，选择 k大于此固定增长即可排除全部该低阶。这里只证明 **signed high-order** D_k 的正质量，r>k 时 D_k 未必正；总和正当然蕴含一些真实 P 的 D_k>0，却不等同 favorability of D1，也不能据 k large 声称 k4。 

## 5. parity-selective 剩余的精确公式、与 Bombieri 传统的关系

对 squarefree P，设 \(T_k(P)=\sum_{d|P}\mu(d)(\frac12\log P-\log d)^k\)（不截断）。用 d↔P/d，
\[
 T_k(P)=[1+(-1)^k\mu(P)]\mathscr D_k(P). \tag{6}
\]
其中 T_k=0 当 r>k（finite difference degree），r=k 时 \(T_k=k!\prod_{p|P}\log p\)。例如 k=4:
- r=4，\(\mathscr D_4=12\prod\log p\)，positive genuine four-prime weighted sector；
- r=2，\(T_4=xy(x²+y²)\)（x=logp,y=logq），\(\mathscr D_4=\tfrac12xy(x²+y²)\)；
- r>4 even 时 D4=0；odd r 时 (6) 不能控制 D4 全值。

(2) 只给 \(M_k^+=\sum_{\mathcal U}\Lambda\mu²\mathscr D_k\)，另一个**带真实 parity**的 \(M_k^-=\sum_{\mathcal U}\Lambda\mu(P)\mathscr D_k\) 未由此前推出。k=4 的 \(M_4^++M_4^-\) 正是 even sector r=2,4 的 \(T_4\) weighted sum。要从该式求 exact favorable r=4，必须控制 M^- 并支付 r=2 真 semiprime weight；(3) 无法替代。B31 parity replacement 的正模型（甚至可变成 odd-only unsigned model，保留这些无号 moment family）说明增加 unsigned powers 本身不排除 parity 偏置。经典 Bombieri generalized \(\Lambda_k=\mu*\log^k\) 与本 centered truncated \(\mathscr D_k\) 不同，不冒认前者的全 asymptotic。Evans、Bombieri 的 shifted-prime result 不能直接偷换 macro reflected N；Ford [*On Bombieri’s asymptotic sieve*, pp.1664–1666](https://ford126.web.illinois.edu/wwwpapers/asymsieve.pdf) 也明确说明一般的 fixed ν<1 distribution 加某些 parity 信息不强迫所有 generalized full moments。原 [Bombieri, *On twin almost-primes*, 1975](https://matwbn.icm.edu.pl/ksiazki/aa/aa28/aa2828.pdf) 得大 k 的 approximate 而非 ordinary BV 下所有 fixed k 的 exact asymptotic。本稿直接证明实际 reflected **center truncation**，不引用 twin shift 结论作为反射步骤。

## 6. 有限核验

[verify-B33.mjs](verify-B33.mjs)、[verification.json](verification.json)：实际执行 2530 个 exact rational beta layercake，12000 个 parity-complement 与 full polynomial degree/leading coefficient，7500 个 r≤k finite difference nonnegative，3300 个 r≤3 low-factor product upper bound；全部通过。未运行 Lean，有限代数检查不能代替 GRH/BV/解析证明。

本阶段真实新增 (1)–(3)，尤其已给排除任意固定低因子阶后的高阶正剩余；强哥德巴赫仍欠真正 parity-selective moment/四相位或真实 favorable k4-D1 预算，不宣布攻克。
