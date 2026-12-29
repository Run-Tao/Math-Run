# B34：真实余项的单小素因子扇区完全删除，signed/unsigned 高阶中心矩的 rough 化（GRH）

2026-12-29｜接 [B28 double sieve](../../28-double-sieve-and-two-primes/B28)、[B29 exact center](../../29-exact-center-ramp/B29/B29-exact-center-weighted-ramp-GRH-zh.md)、[B31 unsigned conditional Euler](../../31-parity-model-geometry/B31/B31-parity-model-geometry-barrier-zh.md)、[B33 extended short ramp](../../33-centered-power-geometry/B33/B33-centered-powers-and-large-factor-positive-GRH-zh.md)。B28 曾用实际 Euler 双配对删掉**至少两个** medium primes 的一部分物理 P；本稿使用真实 weighted-BV、条件 short ramp 的 Euler cancellation 与 interval-uniform double-sieve 边界，证明在 exact-center 层，**含任何一个 p≤y 的全部真实 unmarked P** 可以从残差中删去，且所有 fixed-order signed/unsigned centered moments 同样可 rough 化。是实际 Λ 的分析，不是 parity model；不证明剩余 rough sector 的 parity cancellation、恰四素因子下界或 Goldbach。

## 1. 定理和真实参数范围

N 偶, L=logN, ℓ=logL，P=N−n，n,P≥N/L^C，I任意中央整数子区间。沿用 B33 参数 \(0<\kappa<\vartheta<\eta<1/3\)，\(2\vartheta+3\kappa<1\)，B20/B23 K0 固定≥4、w=L^{B_*}。B28 missing-band double sieve 中有固定 δ>0，使任意 allowed <K0 bands 的其余 forbidden band harmonic ≥δℓ（可缩 δ）。选择任意固定
\[
 0<\sigma<\min(\delta,\eta),\qquad y=\exp(L^\sigma),\qquad
 \Pi_y=\prod_{p\le y,p\nmid N}p,\qquad R_y(P)=1_{(P,\Pi_y)=1}.
\]
unit P 上 R_y 就是没有 p≤y 的真 y-rough 指示。y 可以重叠 B20 selected bands；不偷换为 disjoint bands。B33 共用参数令 \(\vartheta<1/3\) 以支持低端积分；本稿 k=1 的独立 rough reduction 可另选允许的 \(\vartheta<1/2\) 与更大的 δ，无需低端积分；本文统一使用 B33 参数不混用两种常数。

\(\mathcal U(I)=\{n\in I:(P,N)=1,\varpi(P)<K_0\}\)，
\(\mathcal V(I)=\{n\in\mathcal U(I):R_y(P)=0\}\)。
\[
 F_t(P)=\sum_{d|P}\mu(d)(t-\log d)_+,\quad
 \mathscr D_k(P)=\sum_{d|P}\mu(d)(\tfrac12\log P-\log d)_+^k.
\]
GRH 下固定任意 k≥1：
\[
 \boxed{\sum_{n\in\mathcal V(I)}\Lambda(n)\mu²(P)\mathscr D_k(P)
        =o(NSL^{k-1}),\quad
        \sum_{n\in\mathcal V(I)}\Lambda(n)\mu(P)\mathscr D_k(P)
        =o(NSL^{k-1}).}\tag{1}
\]
误差 uniform 任意 I（NS=N𝔖(N)；绝对误差，不为极短 I 作相对 claim）。特别 k=1 B29 actual E 可以写
\[
 \boxed{\mathcal E_\alpha(I)
   =-\sum_{\substack{n\in\mathcal U(I)\\ R_y(P)=1}}
       \Lambda(n)\mu(P)\mathscr D_1(P)+o(NS)}\tag{2}
\]
（遵守 B29 原 α/中央/端点与 interval 归约；绝非对每 P 单点消失）。同时 B33 (2) 的完整 unsigned centered-power 主项 \(k|I|S(L/2)^{k-1}\) 保留在上述 y-rough 子域。对于 even k，B33 \(M_k^-\) parity-selective target 也只需在此 y-rough、few-mark physical subset 上研究。

## 2. 在真实 Λ 上直接加 roughness 条件的 short ramp

选预给 A>0，令 m=2⌈c'ℓ⌉（c' 固定足够大），Bonferroni
\[
 B_m^y(P)=\sum_{\substack{u|P,\ u|\Pi_y\\\omega(u)\le m}}\mu(u).
\]
误差逐点 ≤\(\sum_{u|P,u|\Pi_y,\omega(u)=m+1}1\)，|B_m^y|≤τ(P)。由于 \(H_y=\sum_{p|Π_y}1/p=O(\ell)\)，Λ≤L，\(|F_t|≤Lτ(P)\)，
\(\sum_{P≤N,u|P}\tau(P)\ll 2^{m+1}(N/u)L\)，故 Bonferroni 总误差
\[
 \ll N L^{O(1)}(2H_y)^{m+1}/(m+1)!
\]
可任意 log 小。尤须将所有 u 的尾一次聚合，不是乘个数 N^o。最大 u≤exp(m L^σ)。取 \(B_s=L^b\) 截 squarefree \(j²|P\) 的展式（j>B_s tail 用 τ(P)^2/τ(j²)^2 按 B31/B33，由 |B_m^y|≤τ(P) 吸收）。设
\[
 M=m L^\sigma+(2b+B_{\rm BV}+D_0)\ell,\qquad t_*=L/2-M,
 \qquad D_0\ {\rm fixed\ large}.
\]
则 M=O(ℓ L^σ)=o(L)。对 \(t\in[L^\eta,t_*]\)，α=e^t，真实模
\[
 l=[d,j²,u]\le \alpha B_s^2 e^{m L^\sigma}
        \le \sqrt N/L^{B_{\rm BV}+D_0}.
\]
u、j、d 均⊥N（unit P），AP n≡N mod l reduced。t*−ℓ 亦合法。去 explicit unit mask（仍保留 d,j,u⊥N），对真实 Λ 的例外只有 p|N 的 prime powers，按 B33 τ moments 幂小。**Weighted maximal BV aggregate multiplicity**：给定 l，所有 d、j、u 均为其 divisors（j²|l ⇒ j|l），组合数≤τ(l)^3，log weight≤L，绝对 coefficients ≤1；因此总 AP error \(\ll L\sum_{l\le\sqrt N/L^B}\tau(l)^3 E(l)\)，E(l) 是 ordinary maximal BV error。以 τ(l)^3≤L^H cutoff 加余尾 \(E(l)\ll NL/l\)、\(\sum\tau(l)^6/l=L^{O(1)}\) 给任意 log 小，参数先选 H，再 B_{BV}。这是真实 aggregate，未对每个 u 独立贴 log error 后乘 N^o。

对真正 rough 全体（尚未 unmarked），short 主项
\[
 |I|\sum_{\substack{u|\Pi_y,\omega(u)\le m\\d\le\alpha,\ j\le B_s\\(dju,N)=1}}
       \frac{\mu(u)\mu(d)\mu(j)\log(\alpha/d)}{\phi([d,j²,u])}.
\]
使用 B31 §4.1 aggregate bound（对 Π_y 的 H_y 同样 O(ℓ)）：
\[
 \sum_{u|\Pi_y}\tau(u)\phi((j,u))/\phi(u)\ll 3^{\omega(j)}L^{O(1)}.
\]
所以可把 j main 扩至无穷（尾 \(\ll NL^{O(1)}B_s^{-1/2}\)）。Euler 后为
\[
 |I|A_0(N)\sum_{u}\mu(u)a(u)\sum_{d_1|u}\mu(d_1)T^a_{Nu}(\alpha/d_1).
\]
其中 B31 的 \(a(p)=(p-1)/(p²-p-1)\)、\(A_0(N)=\prod_{p\nmid N}(1-1/[p(p-1)])\)。由于 max log u≤m L^σ=o(L^η)，\(\alpha/d_1\ge e^{L^\eta/2}\)，Q=Nu≤N^{1+o(1)}。B33 §2.2 的 uniform Rankin integrated Mertens 给 \(T_Q^a(x)=H_Q^a(0)+O_A(L^{-A})\)。u>1 时 \(\sum_{d1|u}\mu(d1)=0\) 恰消主项；u=1 系数1且 \(A_0(N)H_N^a(0)=S(N)\)。所有 T error 按 \(\sum_{u|\Pi_y}a(u)\tau(u)\ll L^{O(1)}\) 聚合。于是
\[
 \sum_{n\in I,unit}\Lambda(n)\mu²(P)R_y(P)F_t(P)
   =|I|S(N)+O_A(NL^{-A}) .\tag{3}
\]
无 roughness 的 full true 主项 B33 同样 |I|S，故 full small-prime-present complement 对 short F 为任意 log 小。

## 3. 移除 marked 部分，roughness overlap 完全处理

在 B20 reconstruction \(P=a h\)（a 每个指定 band 一 prime，a,h 合法分解），**精确**
\[
 R_y(P)=1_{(a,\Pi_y)=1}1_{(h,\Pi_y)=1}.
\]
即使 Π_y 与 selected band primes 相交，a-factor 只是 ξ(a) 的逐 prime 0/1 multiplicative weight，h-factor 乘 γ(h)。其余 \(\mu² F_t\) 按 B33 §2.3 unsigned ramp 分 d=d_a d_h、continuous Fourier、τ cap、带平方 tail，仍是 B20/B23 arbitrary bounded multiplicative ξ 与 cofactor γ 的合法测试。故 true−Cramer marked rough short discrepancy 任意 log 小；small-prime-present 可用 full−rough 差，不要求其指示本身 multiplicative。

Cramer full rough 与 Cramer exact occupied-set unmarked rough：使用 B31 §3–4，把每一 avoidance \(\mathbf1_{P\perp\Pi}\)（Π 是相应 forbidden bands union）乘 R_y 后变为单一 avoidance \(\mathbf1_{P\perp(\Pi\cup\Pi_y)}\)。非互素重叠用 union，不重复 prime。max u≤exp(O(ℓ L^{\max(\vartheta,\sigma)}))=N^o，且 \(\log u=o(L^\eta)\)；所有 Bonferroni、squarefree j、presieve e0 的 tails、unit mask p|N,p>w 的删去，CRT \((e0,l)>1\) 无项（l⊥N），p≤w 局部因子 \(c_w\prod(1-1/p)\) 与 p>w O(L/w) relative error，均由 B31 **整个 u 聚合**的证明付清。u=1 对每一 avoidance 主项 |I|S，其 exact occupied-set 全展开净系数仍1（仅 T'=∅）。非空 u 的 constant cancellation同 §2。故 Cramer marked rough = full−unmarked 任意 log 小。结合真实 marked difference，(3) 可去 marked，得到
\[
 \sum_{\mathcal U(I)}\Lambda\mu²R_y F_t=|I|S+O_A(NL^{-A}).
\]
与 B33 actual unmarked full (1) 作差：
\[
 \boxed{\sum_{n\in\mathcal V(I)}\Lambda(n)\mu²(P)F_t(P)
                =O_A(NL^{-A}),\quad L^\eta\le t\le t_*.}\tag{4}
\]
这是**带真实 short BV cancellation 的条件平均**，而不是把小素因子 P 的 pointwise ramp 当0。

## 4. 宽近中心窗口的误差支付真实尺度

对任意 unmarked P（故亦适用 V subset），B28 double sieve 对 \(d|P,\ \log d\) 落在宽 W 的窗口且 d,h=P/d=N^{1/2+o(1)} 给
\[
 \sum_{\mathcal U(I)}\Lambda(n)\#\{d|P:\log d\ \text{in window}\}
 \ll N(1+W) L^{-2\delta+o(1)} .\tag{5}
\]
即使中心 offset 是 M=O(ℓ L^σ) 而非原 B29 poly(ℓ)，仍两变量为固定正幂，B28 lower cutoff/upper sieve 尺度合法。细节：union over <K0 occupied bands poly(ℓ)；d、h 均避 missing bands，harmonic d 的 dyadic blocks 共 O(1+W)，each upper sieve saving L^-δ；固定 d 后对 h 使用实际 \(N-dh\) prime 与 h avoid 的 uniform two-linear local constraints（band p⊥N d），再得 L^-δ 并 Λ≤L 支付 prime sieve log，d/φd≪ℓ、其余固定 poly(ℓ) 可进 L^{o(1)}。各 block 均固定幂，floor sieve errors 幂小且 O(1+W)=N^o 仍吸收。proper prime powers首端另幂小。如条件 d 或 h 最短区间，可正上界放宽至相应完整 scale；不使用短区间相对 prime asymptotic。该 (5) 正上界可覆盖 t* 到 physical center 全 W=O(M)。

记 step \(B_s(P)=\sum_{d|P,d≤e^s}\mu(d)\)。由 (4) 在 t*,t*−ℓ 作差，
\[
 F_{t_*}-F_{t_*-\ell}
   =\ell B_{t_*}+O(\ell\#\{d:t_*-\ell≤\log d≤t_*\}).
\]
(5) 的 W=ℓ 给 V 上 \(\sum\Lambda\mu² B_{t_*}\ll NL^{-2\delta+o(1)}\)，可取更大 A 让 BV log error 吸收。对 t*≤s≤L/2+C'ℓ，令 W=O(M)，逐 d 线性化
\[
 F_s(P)-F_{t_*}(P)
 = (s-t_*)B_{t_*}(P)+O(M\#\{d:t_*\le\log d\le L/2+C'\ell\}).
\]
因此 V 上的 short ramp 无 main（4），此上端 gap 总量
\[
 \ll N M^2 L^{-2\delta+o(1)}
   \ll N L^{2\sigma-2\delta+o(1)}=o(NS).
\]
step \(B_s-B_{t_*}\) 本身用 (5) 得 \(\ll N M L^{-2\delta+o(1)}\)。所有估计 uniform 任意 interval 前缀/suffix；不把这些 weighted 小量声称为 pointwise kernel。σ<δ 是实际必要预算，若 y 为固定正幂 N^ε 则本 proof 并不适用。

## 5. unsigned all powers、再由真 prime sieve 支付 parity-selected polynomial

k=1：由 §4 在 global center s=L/2 及物理 c(P)=logP/2 的 step suffix integration（B33 §3.3，差 O(ℓ)，条件 P≤e^{2s} 是 interval）立即 \(\sum_{\mathcal V}\Lambda\mu²\mathscr D_1=o(NS)\)。

k≥2：同 B33 exact layercake。t<L^η 的 absolute cost 直接用 full unit true \(\sum\Lambda|F_t|\ll N(1+t)^2\)（B33 BV），对 V 正放宽，积分乘 L^{k−2} 为 \(NL^{k-2+3\eta}=o(NSL^{k-1})\)。中段 (4) 任意 log 小；上端 gap §4 有固定 log saving，乘 L^{k−1} 的积分总仍 o(NSL^{k−1})。physical c(P) 以与 B33 相同 prefix/suffix derivative integration（k−1 阶）支付 O(ℓ/L) relative。如此证明 (1) unsigned 对所有 fixed k；并由 B33 total moment 得 y-rough 子集同一真正主项。

**带真实 parity 的第二部分不是假设 sign 平衡**。B33 exact identity
\[
 T_k(P)=\sum_{d|P}\mu(d)(c(P)-\log d)^k
       =[1+(-1)^k\mu(P)]\mathscr D_k(P)\quad(\mu²(P)=1).
\]
T_k=0 当 r=ω(P)>k。若 r≤k，r重有限差分/derivative 无绝对截断误差给
\[
 |T_k(P)|\ll_k L^{k-r}\prod_{p|P}\log p ,
\]
即 r 重 difference integral of degree k 引出 r 个 interval lengths；derivative magnitude≤k!/(k−r)! L^{k-r}。在 V，若 r=1 prime P 不可能有 p≤y（central P≫y），故 r≥2 且至少一个较小 factor p≤y。固定 h=∏ smaller r−1 primes，q=largest prime，h≤N^{1-1/r}, q≥N^{1/r-o(1)}。B27 两线性式 sieve 原理同 B33 §4 扩至此任意 **固定 r≤k** 的范围：J=N/h≥N^{1/r}，两真 primes 均大于 J^.01，logJ≍_r L，局部 b(h)≤2^{r−1} 常数依 r。得 \(\sum_q\Lambda(N-hq)\ll_r NS/(hL)\)。把 largest logq≤L、V unmarked 条件正放宽，加上 proper prime powers首端幂小。于是
\[
 \sum_{\mathcal V,\omega(P)=r}\Lambda(n)|T_k(P)|
 \ll_k NS\,L^{k-r}
       \left(\sum_{p≤y}\frac{\log p}{p}\right)
       \left(\sum_{p≤N}\frac{\log p}{p}\right)^{r-2}
 \ll_k NS L^{k-2+\sigma}.
\]
若最小 factor p≤y，当作排序首个，放宽其余选择只增正界；固定 r 不重复出超常数。由于 σ<1，此为 \(o(NSL^{k-1})\)；对 r=2..k 加总仍同。k=1 则 V 无满足 r≤1 的 P，T1 恰0。由 exact parity relation 及 unsigned (1)，得到 signed μ(P)D_k 的 (1)，未用任何未证 parity cancellation。对于 k=1 也可直接见 squarefree composite odd Ω≥3 的 D1=0，even Ω 的 μ=+1；所以 V 的 **整片 signed center kernel** 合同 unsigned，不能只说去掉某个 divisor term。这给 (2) 的真实 residual rough 化。

## 6. 范围与核验

[verify-B34.mjs](verify-B34.mjs)、[verification.json](verification.json) 实际 V8 检验6372个 union 空项净 coefficient，101072个 small-prime avoidance 与 occupied bands 重叠的真值恒等式，5760个 centered signed parity relation，4080 个 exact polynomial prime-factor bound。全部通过；无Lean运行，有限检查不证明 BV/GRH/渐近。

新剩余：全部 centered moments 的 parity-selective 障碍可放在 y-rough (y=e^{L^σ}) 且 few marks 的 actual P；已经**完全删了一次 single small factor 的整个中心 weighted subset**。但在 y-rough 中的真 prime/semiprime 及高偶数因子形态仍需特别控制；本稿没有证明 \(M_k^- \ge -(1-\varepsilon) M_k^+\) 或 any favorable D1 下界，也不称 Goldbach 完成。
