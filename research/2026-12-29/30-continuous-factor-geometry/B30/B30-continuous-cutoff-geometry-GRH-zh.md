# B30：连续 power-cutoff 的真实物理因子几何约束（GRH）

2026-12-29｜接 [B29 exact-center weighted ramp](../../29-exact-center-ramp/B29/B29-exact-center-weighted-ramp-GRH-zh.md)。本稿利用 B6 corrected hyperbolic identity、B29 纯 ramp 恒等式，**不再经过原始导子分解**，将 B20 amplified comparison 应用到任意固定幂次截断 \(\alpha=N^\theta\)，\(\theta\in(0,1/2)\)。得到统一于整个 compact θ-range 的 interval-weighted normalized divisor geometry 约束（包括其 step），在真正 unmarked physical P 上成立。GRH 条件来自 B20/B23；无 Goldbach 证明。最终约束有意消去显式 prime contribution，故它们是否足够强必须另检验，不能凭约束数量推断 Goldbach。

## 1. 定理与变量

N 偶，\(L=\log N,\ell=\log L\)，取任意固定 \(0<\theta_0<\theta_1<1/2\)，\(\theta\in[\theta_0,\theta_1]\)，\(\alpha=N^\theta\)。仍用 standard start bands \(f=e^{L^\kappa}\), prime⊥N，\(2\vartheta+3\kappa<1\)，\(\Pi\) missing-band union、\(\varpi(P)\) occupied band count，固定 sufficiently large K0，Cramer \(w=L^{B_*}\)。参数可统一选择，依固定 θ-range 和预给 log accuracy，不依 θ 或 N。
\(P=N-n,\ I\subset[N/L^C,N-N/L^C]\) 为任意中央子区间（C 任意给定固定）。记 \( \mathcal U(I)=\{n\in I:(P,N)=1,\ \varpi(P)<K_0\}\)。定义
\[
 F_\theta(P)=\sum_{d|P}\mu(d)(\theta L-\log d)_+,\qquad
 B_\theta(P)=\sum_{d|P,d\le N^\theta}\mu(d).
\]

**定理。** GRH 下，对任意固定 A>0 可统一 \(\theta,I\) 地证明
\[
 \boxed{\sum_{n\in\mathcal U(I)}\Lambda(n)\mu^2(P) F_\theta(P)
      = |I|\mathfrak S(N)+O_A(NL^{-A}).}\tag{1}
\]
这里 \(K_0,B_*\) 可依 A 调大。如果需要同时多个 A，固定任意最强所需 A 一次选参数即可，不声称同一个 K0 对所有 A 任意强。由 B28 型 double sieve 进一步得存在固定 \(\eta>0\)，
\[
 \boxed{\sup_{\theta,I}\left|\sum_{n\in\mathcal U(I)}
                          \Lambda(n)\mu^2(P)B_\theta(P)\right|
       \ll N L^{-\eta}.}\tag{2}
\]
若把阈值从 \(\theta L\) 换为 \(\theta\log P\)（允许区间中缓变），(1) 主项保留、误差 \(o(N\mathfrak S(N))\)（不冒称任意 log，因为近窗 absolute sieve 只有一个固定对数幂）。这给真实 normalized factor geometry 的连续线性约束。以下证明每环。

## 2. B6/B29 divisor identity 对 compact \(\theta\) 完全一致

令 \(G_\alpha(P)=\sum_{d|P,(d,N)=1}\mu(d)(\log(P/(\alpha d)))_+\) 原 pure ramp。B29 §1 exact E algebra 与 q,e cancellation 对任何 \(\alpha>1\) 都成立。B29 §2 的 uniform step estimate 也对 \(\theta_0\le\theta\le\theta_1\) 成立：short divisor expansion 的模 \(q=[j^2,d]\le N^{\theta_1}L^{2b}\)，因固定 \(\theta_1<.5\) 确实低于 BV level \(\sqrt N/L^C\)（不需 α 的 log adjustment）；squarefree truncation tail 同，Euler coefficient及 Mertens partial sums 对 \(\alpha\ge N^{\theta_0}\) 统一任意 log。central \(P/\alpha\ge N^{1-\theta_1}/L^C\) 亦为固定正幂，B9 \(S_N,T_N\) 小补商 threshold 无碍。strict endpoint step correction幂小。B6 short log S1 和 long principal 同样真前缀，任意 I 用 BV difference；因此在中央区
\[
 E_\alpha(I)=-\sum_{n\in I,(P,N)=1}\Lambda(n)\mu(P)[G_\alpha(P)-\mathfrak S(N)]
             +O_A(NL^{-A}),
\quad
 G_\Lambda(I)=|I|\mathfrak S(N)-\sum_{n\in I,(P,N)=1}\Lambda(n)\mu(P)G_\alpha(P)+O_A(NL^{-A}).
 \tag{3}
\]
第二式由 B6 \(G_\Lambda=|I|S−S L_\mu+E\) 中常数精确相消。nonunit \((n,N)>1\) 的首端只能 N-prime powers，权 O(L²)×polylog×τ(P)=N^{o(1)}；proper prime powers 初始 identity 误差亦幂小；P=1 不在中央域（如需另付 O(L²)）。这些是 B6/B29 存在的实际修正，不假设 E 在全体 α 任意时 invariant 无条件只要“合适”。

## 3. 直接对 pure ramp 做 marked comparison（无需 moving conductor proofs）

需要证明 \(\sum_{n\in I,unit,marked}\Lambda(n)\mu(P) G_\alpha(P)\) 任意 log 小。先对 prime−Cramer discrepancy 使用 B20/B23。标准 band start \(f=e^{L^\kappa}\)，µ(P)\(\mathcal F_T(P)=\sum_{a h=P}\mu(a)\mu(h)\rho_T(h)\) 于无带内平方 P，\((a,h)=1\)。对于 d|P 于是 \(d=d_a d_h,\ d_a|a,d_h|h\)，squarefree。在合法 unit 支撑，\((d,N)=1\) 自动。连续 ramp
\[
 v=\log\frac{P}{\alpha d}=\log\frac{a}{d_a}+\log\frac h{d_h}-\log\alpha,\qquad v_+.
\]
取固定紧支撑 \(\psi\) 等于1于足够宽 \([-C_1,C_1]\)，\(W_L(v)=\psi(v/L)v_+=L W_1(v/L)\)。所有候选 a,h,d、θ-range 都有 \(|v|\ll L\)，故该 kernel 等于真实 ramp。\(W_1\) 连续紧支撑、导数 BV，Fourier \(\widehat W_1(t)\ll(1+|t|)^{-2}\)，故截 |t|≤\(N^5\) 的 \(W_L\) 表示 L1 \(O(L)\)，tail \(O(N^{-5})\) 一致。这里没有把 log(整数/α) 的近等号当作 half-integer，连续 ramp 自己在等号为0。

对固定 band subset \(d_a\)（总 \(2^{K_0}\) 种）与 t，a 侧乘性 prime weight
\(\mu(a)\mu(d_a)(a/d_a)^{it}\)，模1，合法 ξ。
h 侧
\[
 H_t(h)=h^{it}\sum_{d_h|h}\mu(d_h)d_h^{-it},\quad |H_t(h)|\le\tau(h),
 \quad\gamma_t(h)=\mu(h)\rho_T(h)\,H_t(h)\alpha^{-it}.
\]
以 cap \(L^M\) 除整体系数并在 \(|H_t|>L^M\) 处置零；\(\sum_{a|P}\rho_T\le1,\tau(h)\le\tau(P)\)，tail 每 t 的 weighted绝对量 ≤\(L^{-M}\sum_{P≤N}(\Lambda+\Lambda_w)\tau(P)^2\ll N L^{4-M}\)。乘 L1 O(L)、所有 T 的 \((\log L)^{O(K_0)}\) 仍可任意对数幂小。坏带内平方 P 数 \(N/f+N^{o(1)}\)，展开权和原 P ramp 单点 ≤τ(P)L^{O(1)}，Cauchy 与 divisor moments 同 B26，幂/超对数小。Fourier tail 乘 τ(P)L 权亦幂小。B20 comparison 适用于 cap 后带相位的任意 ξ/γ，取 suffisamment 强 target D 吸收 cap 和有限子集。**B20 的参数不依 θ**；α^{-it} 是单位标量，亦可外提出。于是
\[
 \sum_{\substack{n\in I,\ (P,N)=1\\\varpi(P)\ge K_0}}
 (\Lambda-\Lambda_w)(n)\mu(P)G_\alpha(P)
 \ll_A NL^{-A}.\tag{4}
\]
没有限制 d 的 \(\omega\) 数，也没有 q 或 e 的 gcd 碰撞，因为 pure-ramp 已经精确合并。

## 4. Signed Cramér model 在所有 θ 的幂余量（包含精确 marked）

先全 model。由于 \(\mu(P)\mu(d)=\mu^2(d)\mu(j)1_{(d,j)=1}\) 当 \(P=dj\)，且 nonzero ramp 要 d≤\(N/\alpha\le N^{1-\theta_0}\)。因此
\[
 \sum_{\substack{n\in I\\(P,N)=1}}\Lambda_w(n)\mu(P)G_\alpha(P)
 =\sum_{\substack{d\le N/\alpha,\mu^2(d)=1\\(d,N)=1}}
   \sum_{\substack{j:dj\in N-I\\(j,dN)=1}}
    \Lambda_w(N-dj)\mu(j)(\log(j/\alpha))_+.
\]
（outer μ(d) 与 μ(P)=μ(d)μ(j) 相消。）展开 \( \Lambda_w(n)=c_w\sum_{e_0|n,e_0|\Pi_w}\mu(e_0)\), \(\Pi_w=\prod_{p\le w,p\nmid N}p\)，截
\[
 E_0=N^{\theta_0/16}.
\]
因 \(\theta_0>0\) 固定，所有 e0-tail（含 smooth part>N^正幂）仍超任意 log 小（B20/B26 Rankin 与 divisor moments）；这里**不用**原固定 .01，确保 θ0 小时仍有 GRH Cramer 幂余量。

为证明 model 的 marked 部分也是任意 log 小，直接 proof of unmarked model 如 B26 §3.2：按确切 occupied set \(T'\)（|T'|<K0）展开 \(\prod_{i\in T'}(1-1_{P\perp\Pi_i})\prod_{j\notin T'}1_{P\perp\Pi_j}\)，和为有限带号 avoidance 条件。对每个 Π 使用 even \(m=2\lceil C'\log L\rceil\) 的 Bonferroni \(B_m(P)=\sum_{u|P,u|\Pi,\omega(u)\le m}\mu(u)\)。pointwise 夹误差≤\(\sum_{u|P,u|\Pi,\omega(u)=m+1}1\)。由于 \(|G_\alpha(P)|\le L\tau(P)\)，\(\Lambda_w\le c_w\ll\log L\)，误差按每个 u 的 \(\sum_{P≤N,u|P}\tau(P)\ll 2^{m+1}(N/u)L\) 加总≤\(N L^{O(1)}(2H)^{m+1}/(m+1)!\)（\(H=\sum_{p|\Pi}1/p=O(\log L)\)），取 C' 大给任意 log 小。涉及 u 的数与最大值都≤\(\exp(O(m L^\vartheta))=N^{o(1)}\)。先在整个 \(B_m(P)\) 上估 e0-tail，因 \(|B_m(P)|\le\tau(P)\)，故 \(\tau(P)^2\tau(n)\) fixed moments + smooth part rare 给任意 log 小；**不得**先把 e0 的 log tail error 分给 \(N^{o(1)}\) 个 u 再乘。

截 e0 后，对于任一 u（全 model 取u=1）、d≤\(N^{1-\theta_0}\)、l=[d,u] squarefree, \(l\le N^{1-\theta_0+o(1)}\)，令 \(P=l j\)。µ(P)µ(d)=\(\mu(l)\mu(d)\mu(j)1_{(j,l)=1}\) 真实保留 sign。若 (e0,l)>1，则 e0∣n=N−l j 与 l⊥N 冲突无项。否则 j≡\(N l^{-1}\) mod e0 单位类，\((P,N)=1\) 和 µ² relation 要 j⊥lN。展开的是模 e0 与 mod lN principal character 的乘积，导子至多模 \(e_0 l N\le N^{2-\theta_0+\theta_0/16+o(1)}<N^3\)，归一化平均系数为 \(1/\phi(e_0)\)。B17 GRH reciprocal uniform subpower，半整数截断 Perron \(T=N^5,\ \sigma=3/4\)，预先取足够小 \(\epsilon\) 使 conductor cost ≤\(N^{\theta_0/16}\)。任意 j prefix/interval 的 \(\mu(j)\) twisted sum 于是 \(\ll (N/l)^{3/4}N^{\theta_0/16}\)（N/l≥\(N^{\theta_0-o(1)}\)；短 prefix still uniform absolute based on N/l）。Ramp \(\log(lj/(d\alpha))_+\) total variation 与 sup O(L)，Abel 保留该幂余量。e0 的 \(\phi(e_0)^{-1}\) 角色正交平均不增因子。遍历 e0≤E0、d、全部 u 的 \(N^{o(1)}\) 项，总
\[
 N^{\theta_0/16+\theta_0/16+o(1)}
 \sum_{d\le N^{1-\theta_0}}(N/d)^{3/4}
 \ll N^{1-\theta_0/8+o(1)}.
\]
故全 Cramer model 和 unmarked Cramer model 都为 O_A(NL^-A) uniform θ,I（取差亦 marked model negligible）。这里没有以同一 exponent .01 在 θ→0 时不查预算。这与 (4) 合并，
\[
 \sum_{\substack{n\in I,(P,N)=1\\\varpi(P)\ge K_0}}
       \Lambda(n)\mu(P)G_\alpha(P)\ll_A NL^{-A}.
 \tag{5}
\]
其成立对 θ 是统一实际 inequality，而非按每个 θ 单独选择新 bands 参数。

## 5. 真正 continuum 约束（显式 prime contribution 恰消掉）

对 \(P>1\) unit，
\[
 \mu(P)G_\alpha(P)=\mu^2(P)\sum_{k|P}\mu(k)(\log k-\log\alpha)_+
 =\mu^2(P)[F_\theta(P)-\Lambda(P)] .
 \tag{6}
\]
第一步是 squarefree 时 d↔P/k、非 squarefree 时两侧均0。第二步用 \(v_+=v+(-v)_+\)，\(\sum_{k|P}\mu(k)=0,\ \sum_{k|P}\mu(k)\log k=-\Lambda(P)\)。P=1 需另项（中央不存在），不能无条件外推。这意味着不能把 sign parity 的净和直接当成 prime density constraint。

在 (3) 中以 (5) 移除 marked，代 (6)，得
\[
 G_\Lambda(I)= |I|S(N)-
      \sum_{n\in\mathcal U(I)}\Lambda(n)\mu^2(P) F_\theta(P)
   +\sum_{n\in\mathcal U(I)}\Lambda(n)\mu^2(P)\Lambda(P)+O_A(NL^{-A}).
\]
最后项恰是真 prime P 的贡献，因 µ²(P)Λ(P) 只在 true prime 非零，所有中央 prime P≫bands、故 unmarked。Unit 例外和 proper prime powers P 对 \(G_\Lambda(I)\) 的差为 \(N^{1/2+o(1)}\)，所以最后项等于 \(G_\Lambda(I)+O_A(NL^{-A})\)。左右相消得 (1)。**目标量 \(G_\Lambda\) 故意在等式中消失**；这并不是下界 Goldbach。它是整个 interval 的 continuum geometrical constraints，显式依 \(\mu^2(P)\)（squarefree positive weight），而不是假设 parity 均匀。

### 5.1 Step 前缀

给 θ∈[θ0,θ1]，在稍宽 fixed compact subrange 中取 \(\theta'=\theta+\ell/L\)。每 d 的线性化：
\[
 (\theta' L-\log d)_+-(\theta L-\log d)_+
 =\ell\,1_{d\le N^\theta}+\varepsilon_d,\quad
 |\varepsilon_d|\le\ell\,1_{N^\theta\le d\le N^\theta L}.
\]
strict equality 的 d=N^\theta 如果存在，右式仍正确（左侧ℓ）；端控制范围包含等号无害。对 unmarked P，near d 在该窗口时 d∼N^θ polylog, h=P/d=N^{1-\theta+o(1)}；θ-range 离0、1固定距离，**二者均为固定正幂**。B28 的 self-contained Selberg 双 sieve 同样适用：把其中 \(J=N^{1/2+o(1)}\) 换为这些固定幂长度，z=J^.01、y=z^1/8 仍远超过全部 band primes，\(\log J\asymp L\) 常数由 θ0 固定；n≥N/L^C>y；d 的 dyadic harmonic block 也固定正幂，\((d,h)\) 无需互素（upper bound 放宽）。同样每 missing Π： harmonic d window width O(\ell) 及 h-sieve 双 \(L^{-\delta}\) savings，得
\[
 \sum_{n\in\mathcal U(I)}\Lambda(n)\#\{d|P:N^\theta\le d\le N^\theta L\}
   \ll N L^{-2\delta+o(1)}
\]
均匀 θ、I（proper prime powers 首端幂小，µ² 可在正上界中删去）。因此 (1) 在 θ′和θ 作差（共享 params/K0,w），除 ℓ 后得 (2)，取固定 \(\eta<2\delta\)。这是真实 prime-weighted cumulative divisor µ-step 的统一 θ 区间控制，并非每个 P 的 step 小。对应 θ 有更细小窗口也可放宽到上述 O(ell) near bound。

### 5.2 physical normalized factors 而非全局 L

令 \(\tilde F_\theta(P)=\sum_{d|P}\mu(d)(\theta\log P-\log d)_+\)。在中央，\(\Delta(P)=\theta(\log P-L)\) 的 sup 和全变差均 O(ℓ) uniformly θ。逐 d 的 ramp 线性化：
\[
 \tilde F_\theta(P)=F_\theta(P)+\Delta(P)B_\theta(P)+O\big(\ell\#\{d|P:|\log d-\theta L|\le C'\ell\}\big).
\]
near divisor error 仍同 §5.1 的 d,h 固定幂 double sieve（窗口允许左右 \(\pm C'\ell\)，长度改固定倍数），primes Λ weighted total \(O(NL^{-2\delta+o(1)})\)；step 由 (2) 的任意 interval bound 对 Δ Abel，给 \(O(NL^{-\eta}\ell)=o(NS)\)。于是
\[
 \sum_{n\in\mathcal U(I)}\Lambda(n)\mu^2(P)\tilde F_\theta(P)
 =|I|S(N)+o(N S(N)).
 \tag{7}
\]
对 squarefree \(P\)，\(\mathbf a(P)=(\log p/\log P)_{p|P}\) 为有序或无序 prime ratios，正数且 sum1。定义 \(\mathcal R_\theta(\mathbf a)=\sum_{S}(-1)^{|S|}(\theta-\sum_{i\in S}a_i)_+\)。精确 \(\tilde F_\theta(P)=\log P\,\mathcal R_\theta(\mathbf a(P))\)。
所以令有限正测度（不声明概率归一化）
\[
 \mathcal M_{N,I}=\frac1{N\mathfrak S(N)}
   \sum_{n\in\mathcal U(I)}\Lambda(n)\mu^2(P)\log P\,\delta_{\mathbf a(P)},
\]
则 \(\int \mathcal R_\theta\,d\mathcal M_{N,I}=|I|/N+o(1)\) 对固定 compact θ-range 一致。这是新的真实因子几何**线性矩条件**。它不是单个 P pointwise equality，也不自动控制该测度总质量或正质量在 k=1。最后半阈值 θ=.5 另由 B29 exact-center weighted reduction 支持；这里没有把原 S1 的普通 BV 范围未经修复推到 \(\alpha=\sqrt N\)。

## 6. 范围与验证

[verify-B30.mjs](verify-B30.mjs) 与 [verification.json](verification.json) 实际有限 V8：2994 组 µ-complement ramp relation (6)、2994 组 θ step linearization 及误差≤threshold shift，含570个 prime 和1164个 non-squarefree 实测。全部在浮点容差内通过。无 Lean 运行、GRH 或 prime asymptotic 的机器证明声明。

(1)–(7) 构成连续 factor-ramp 约束；没有得出 \(\mathcal M_{N,I}\) 必须在 k=1 有正质量，也没有把条件体系误作完整数论。若存在非真实 prime 的正模型满足同一 family 且 k=1 为零，就证明仅凭这些线性约束不足；需独立构造并核实（不是实际 Λ 的反例）。这是下一可检验方向。实际 B29 的 semiprime+even≥6 单边预算仍未解除。
