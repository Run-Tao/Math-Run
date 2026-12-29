# B37：真 primes 的 polynomial-factor 局部 short-ramp 矩（含 rough 条件及 signed cofactor 的精确剩余）

2026-12-29｜接 [B33 short/centered powers](../../33-centered-power-geometry/B33/B33-centered-powers-and-large-factor-positive-GRH-zh.md)、[B34 rough residual](../../34-rough-centered-residual/B34/B34-single-small-prime-elimination-GRH-zh.md)、[B36 real favorable D1](../../36-thin-centered-sign/B36/B36-real-favorable-and-unfavorable-thin-sectors-GRH-zh.md)。本稿得到更细的实际 prime-weighted factor geometry：在原剩余 rough+few-mark 的物理 P 内，固定 polynomial-scale prime tuple 的 exponent shapes 亦有真实 short-ramp 主项，因而强制真 primes n 的 P 含指定多个 polynomial 因子。并将**带 cofactor parity**的同一 observable 化简为真正 unmarked arithmetic（signed Cramér 与 marked difference 任意 log 小），而没有把此剩余声称已控。这是一族新的 localized actual constraints—not a parity distinction alone.

## 1. 精确 tuples、权与 theorem

N偶 L=logN, P=N−n，I任意 B34 中央区间，单位及原 unmarked、y-rough 支撑
\[
 \mathcal W(I)=\{n\in I:(P,N)=1,\varpi_0(P)<K_0,\ (P,\Pi_y)=1\}.
\]
保留 B34 固定 \(\kappa<\vartheta<1/3,\ y=e^{L^\sigma}\) 及 K0,w 等，GRH 由 B20/B23 使用。取固定整数 r≥1、0<θ<1/2，固定 \(\varepsilon>0\)。令 f≥0 为有界连续函数，支撑于 ordered exponent region
\[
 \Omega=\{\varepsilon\le t_1\le\cdots\le t_r,\ \sum t_i\le\theta-\varepsilon\}
\]
并可取 support 在其中更小 compact boxes。记 \(\mathcal A_f\) 为由 r 个**互异**升序 prime \(p_1<\cdots<p_r\)、\(p_i\nmid N\) 组成的 squarefree u，exponents \(t_i=\log p_i/L\) 落该 support。定义
\[
 W_f(u)= f(t_1,\ldots,t_r)\prod_{i=1}^r t_i .
\]
权可以任意固定有界带号 f（实际 exact prelimit 甚至不需要连续）；非负、非零 f 只在推出 positive existence 时要求。显然所有 \(p_i≥N^\varepsilon\) 大于原 band primes 和 y，且 \(u≤N^{\theta-\varepsilon}\)。定义 localized polynomial divisor ramp
\[
 \mathcal G_f(P)=
 \sum_{\substack{u|P,u\in\mathcal A_f}}
   W_f(u) F_{\theta L-\log u}(P/u),
 \qquad F_t(h)=\sum_{d|h}\mu(d)(t-\log d)_+.
\]
考虑 squarefree P，故 u⊥P/u 自动；μ²(P) 必须保留。令精确 prelimit factor local constant
\[
 C_f(N)=\sum_{u\in\mathcal A_f}W_f(u)
              \prod_{p|u}\frac{p-1}{p(p-2)} .
\]
GRH 下对任意固定 A>0（B20精度及参数选择相应调大，固定后一致 θ,gap 中 compact ranges 与 I）：
\[
 \boxed{\sum_{n\in\mathcal W(I)}\Lambda(n)\mu²(P)\mathcal G_f(P)
       = |I|\mathfrak S(N) C_f(N)+O_A(NL^{-A}).}\tag{1}
\]
特别
\[
 C_f(N)\ \longrightarrow\ \int_{\Omega} f(\mathbf t)\,d\mathbf t .
\]
没有缺 factorial：u 是 sorted distinct tuple，因此 integral 也 over ordered domain；若 f symmetric 在未排序 simplex，才用相应 1/r!。预给任意精度是实际 \(C_f(N)\)，不是把任意连续 f 的 Riemann convergence 冒称任意 log。

于是取任意固定正体积 exponent box \(0<\varepsilon<t_1<\cdots<t_r\) 且 sum<.5，渐近主项正，真 n prime 的 actual residual P 中有至少 r 个指定 polynomial factor ranges 中的不同 primes（实际另有 cofactor≥N^{1-\theta+\varepsilon-o}，因此总 Ω≥r+1）。更具体，在 macroscopic I，\(\gg_f N L^{-18}\) 的 Λ-weighted mass、\(\gg_f N L^{-19}\) 个真 prime n 满足该 factor tuple 条件（见 §5）。这是 fixed prescribed shapes 的真实存在下界，不等同 exactly r+1 primes，不等同 parity。

## 2. full actual rough short calculation（先不限制 unmarked）

对 rough mask \(R_y(P)\) 作 B34 的 Bonferroni v expansion（v 为小 primes 的 squarefree product，m=O(ℓ)），使 \(|v|\le\exp(O(\ell L^\sigma))=N^{o(1)}\)。与 polynomial u 自动 (u,v)=1。局部 G kernel absolute≤C_f Lτ(P)^2（#r tuples≤τ(P)，divisor d count≤τ(P)）；true Λ≤L，故 Bonferroni error 乘 τ(P)^2，以 \(\sum_{P≤N,v|P}\tau(P)^2\ll\tau(v)^2 (N/v)L^3\)，即 omitted degree m+1 sum \(\ll NL^{O(1)}(4H)^{m+1}/(m+1)!\)，H=∑small primes 1/p=O(ℓ)。c sufficiently large可任意 log 小。μ²(P) 展开 j²|P、j≤B_s=L^b；有 |B_m|≤τ(P)，其 tail 用 τ(P)^3 及 \(\sum_{j^2|P}\tau(P)^3 \ll\tau(j²)^3 NL^C/j²\)，b 大支付。真 unit mask 删除仍仅 p|N prime powers exception，kernel各项最多 fixed τ(P) powers，所有 u,d,v,j 保留⊥N。

在 squarefree 原 P 上，d|P/u 必须 (d,u)=1；展开 μ² 之后也**保留** (d,u)=1，因为合法 squarefree 支撑自动如此，不能删此 gcd；d≤N^θ/u。实际模
\[
 l=[u d,v,j²]≤N^\theta\exp(O(\ell L^\sigma))L^{2b}
        \le\sqrt N/L^B
\]
（fixed θ<1/2）。n≡N mod l reduced，tuple u,d,v,j 的每个均 divisors l，且 u 的排序分解唯一，因此重计≤τ(l)^4，权 W_f bounded，log ramp≤L。B33/B34 weighted maximal BV 的同一 cutoff τ(l)^4≤L^H + tail (E(l)≪NL/l, divisor moments) 给任意 log 小。此处 **u 本身 polynomial 仍不新增 per-u BV error**；只能按 l 聚合。interval I uniform。

main
\[
 |I|\sum_{\substack{u\in \mathcal A_f,v,j,d\\
          \omega(v)\le m,v|\Pi_y,\ j\le B_s\\ud\le N^\theta,(d,u)=1\\
          (uvjd,N)=1}}
 W_f(u)\frac{\mu(v)\mu(j)\mu(d)}{\phi([u d,v,j²])}
                    \log(N^\theta/(u d)).\tag{2}
\]

### 2.1 所有 u,v,j,d 的 aggregate absolute coefficients

需保证不能 N^θ 或 N^o 个各自的任意-log error 直接相乘。d=d1 d2，d1|v、(d2,u v)=1，于是 t=[ud,v]=u v d2 squarefree（u⊥v）。对 squarefree j，
\[
 \phi([j²,t])=j\phi(j)\phi(t)/\phi((j,t)).
\]
同 B31：
\[
 \sum_{\substack{d\le N^\theta/u\\\mu²(d)=1,(d,u)=1}}
             \frac1{\phi([u d,v,j²])}
 \ll L\frac{\tau(v)\phi((j,u v))\tau(j)}
              {j\phi(j)\phi(u)\phi(v)}.
\]
证明拆 d1,d2，\(\phi((j,d2))\le\sum_{e|j,e|d2}\phi(e)\)，乘 \(\sum_{m≤N}1/\phi(m)\ll L\)；exact gcd 条件放宽只加正项。u,v 互素故 \(\phi((j,uv))=\phi((j,u))\phi((j,v))\)。

v 放宽至所有 avoidance primes 产品（含 Π_y 及稍后 band unions），
\(\sum_v \tau(v)\phi((j,v))/\phi(v)\ll3^{\omega(j)}L^{O(1)}\)（B31 exact Euler）。u 的 polynomial tuples 绝对权：
\[
 \sum_{u\in\mathcal A_f}|W_f(u)|\frac{\phi((j,u))}{\phi(u)}
 \le \|f\|_\infty
   \left(\sum_{p\ge N^\varepsilon,p\le N}
       \frac{\log p}{L}\frac{\phi((j,p))}{\phi(p)}\right)^r
 \ll_{r,f}(1+\omega(j))^r.
\]
p∤j 的 harmonic log weight sum O(1)，p|j 的各项≤1，正放宽允许重复/失去排序。故全 u,v,d,j 的 absolute reciprocal sum ≪L^{O(1)} 乘收敛
\(\sum_j \tau(j)3^{\omega(j)}(1+\omega(j))^r/(j\phi(j))\)，tail j>B_s≪L^{O(1)}B_s^-1/2。log ramp≤L 仍 polylog。由此扩 j至无穷，且以后为 Cramer 主因子 relative O(L/w)、e-tail 提供真实统一预算。

### 2.2 Euler cancellation 与 exact localized prime factor coefficient

B31 squarefree Euler：
\(\sum_{(j,N)=1}\mu(j)/\phi([j²,t])=A_0(N)a(t)\) 对 squarefree t，\(a(p)=(p-1)/(p²-p-1)\)。由 d=d1 d2 及 u⊥v，(2) 变
\[
 |I|A_0(N)\sum_{u\in\mathcal A_f} W_f(u)a(u)
   \sum_v\mu(v)a(v)
      \sum_{d_1|v}\mu(d_1) T^a_{N u v}(N^\theta/(u d_1)).
\]
所有 \(d1|v=N^{o(1)},\ u≤N^{\theta-\varepsilon}\) ⇒ x≥N^{\varepsilon-o(1)}，Q=Nuv≤N^{1+\theta+o(1)}。B31/B33 uniform convolution \(T^a_Q(x)=H^a_Q(0)+O_D(L^{-D})\)。对 v>1 constant 因 \(\sum_{d1|v}\mu(d1)=0\) 恰消，对 v=1 coefficient 1。error 乘 \(\sum_v a(v)\tau(v)\ll L^C\), \(\sum_u |W_f(u)|a(u)\ll_{r,f}1\)（polynomial prime weighted Mertens），总仍任意 log 小。 
\[
 A_0(N)a(u)H^a_{Nu}(0)
 = S(N)\prod_{p|u}\frac{a(p)}{1-a(p)}
 = S(N)\prod_{p|u}\frac{p-1}{p(p-2)} .
\]
特别**exact factor 是 \((p-1)/(p(p-2))\)，不是 \(1/(p-2)\)**；两者 polynomial primes 时渐近等价但不偷换 precision。故 full actual rough sum 即 |I|S C_f(N)+O_A(NL^-A)。

## 3. marked comparison 与 Cramér unsigned 主项（实际 unmarked）

P=a h0 的 B20 band factor reconstruction 上，a 仅 subpower band primes，u 的所有 p_i≥N^ε ⇒ **所有 u factors 在 h0 上**（u|P iff u|h0）。squarefree bad band squares 如 B33 删去超log小量。roughness R_y(P)=R_y(a)R_y(h0)，可重叠带。对每 u|h0，d|P/u 拆 d=d_a d_h，d_a|a,d_h|h0/u。连续 ramp argument θL−logu−logd_a−logd_h 恒在 O(L)，用 B30/B33 的 W_L Fourier representation，L1 O(L)、truncated tail 幂小。固定 d_a band subset 与频率 ξ，a-side multiplicative \(\mu(d_a)d_a^{-i\xi}R_y(a)\)；h0-side
\[
 \mu²(h0)\rho_T(h0)R_y(h0)
 \sum_{u|h0,u\in\mathcal A_f} W_f(u)u^{-i\xi}
              \sum_{d_h|h0/u}\mu(d_h)d_h^{-i\xi}.
\]
大小≤\(\|f\|_\infty\tau(h0)^2\)，截 cap L^M 后归一应用 B20 true−Cramer，超 cap tail 用 τ(h0)^4 及 \(\Lambda+\Lambda_w\ll L\) 的 fixed divisor moments，\(\sum_{a|P}\rho_T(h0)\le1\)。选择更强 log 精度吸收 \(2^{K0}\) 与 poly(ℓ) 个 T。α 标量/θ 不进入 coefficient bound。故 actual marked rough vs Cramer 差任意 log 小。

Cramer full rough 及 exact unmarked rough：B31/B34 avoidance expansion（每 occupied term 加 Π_y union；所有 v primes subpower，与 polynomial u 自动 gcd1），同 §2 Bonferroni μ² 截断。去 unit mask 时 p|N,p≤w 已被 Λ_w 淘汰，其余 p>w 的坏集合 fixed τ(P)^C weighted sum \(\ll NL^C/w\)，选 w 大。展开 presieve e≤N^.01，大 e tail 由 B31 Rankin 整体坏集合与 τ(n),τ(P) moments 聚合。CRT l=[ud,v,j²]⊥N；若 (e,l)>1 无解，否则计 \(|I|/(e l)+O(1)\)。floor error 项数不能用 (#u)(#d) 粗乘 N^{2θ}；真实 ud≤N^θ，所有 pairs (u,d)≤\(\sum_{n≤N^\theta}\tau(n)\ll N^\theta L\)；再 v N^o,j polylog,e≤N^.01，总 \(N^{\theta+.01+o(1)}=o(NL^{-D})\)。权 ≤L 常数。

主项 e 扩至全部 presieve、local \(c_w/l\prod_{p≤w,p\nmid l}(1-1/p)=\phi(l)^{-1}\prod_{p|l,p>w}(1-1/p)\)。原 j≤B_s,l≤N^\theta+o，relative O(L/w)；§2.1 aggregate 支付，先换 local factor 再扩 j（避免用 finite l bound 到 infinite j）。Euler calculation §2.2 对所有 nonempty v main消；每个 avoidance 的 v=1 coefficient1。occupied exact polynomial net empty coefficient1，R_y union 同样（重叠 deduplicate prime）。故 Cramer marked rough = full rough−unmarked rough 任意 log 小。真实 marked rough 同 comparison 小，扣除 full true rough，得 (1)。此证明使用实际 BV / B20—not 从 B31 model 直接移植 true claim。

## 4. precise signed cofactor counterpart：哪一步尚缺

定义 localized parity test
\[
 \mathcal H_f(P)=\mu²(P)\sum_{u|P,u\in\mathcal A_f}
      W_f(u)\mu(P/u)F_{\theta L-\log u}(P/u).
\]
注意 polynomial u 恰 r distinct factors，squarefree P 上 \(\mu(P/u)=(-1)^r\mu(P)\)，所以它针对实际 factor-selective parity；并非再许诺一个 unsigned moment。

在 marked comparison §3，只需再将 sign \(\mu(a)\) 置 a-factor,\(\mu(h0/u)\) 置 h-factor（squarefree合法），bounded cap 同样。故真 marked signed rough 与 Cramer difference 任意 log 小。对 Cramer full/rough/unmarked 的 signed 本身可严格给任意 log saving；证明如下（非 true rough cancellation）：

v avoidance Bonferroni（相同 overlap处理），presieve e≤N^.01，tail 在整个局部 kernel τ(P)^2 和 B_m 上预先 aggregate。u,d squarefree且⊥，令 l=[ud,v]、P=l j（这里 j 是 cofactor，不是 squarefree truncation index）。真实 sign
\[
 \mu²(P)\mu(P/u)\mu(d)
   = \mu(l/u)\mu(d)\mu(j)\,1_{(j,l)=1}.
\]
l(u,d,v) squarefree，requires (l,N)=1，非 squarefree j 自然 μ(j)=0；此式没有把 µ(P/u) 的符号扔掉。若 (e,l)>1, e|N−l j 无解；否则 j≡N l^{-1} mod e，j⊥lN 的额外条件由 principal chars lift，合并 modulus e l N≤N^{1+\theta+.01+o}，normalized 1/φ(e) 平均。B17/B30 GRH twisted μ prefix bound 在 length N/l≥N^{1−θ-o} 给 \((N/l)^{3/4}N^{.01}\)（预选 ε，Perron height N^5），log(N^θ/(ud)) 与 W_f bounded 可放宽。遍历 e、v (N^o)、u,d，真实 ud≤N^θ，l≥ud：
\[
 \sum_{u,d}(N/l)^{3/4}\ll N^{3/4}\sum_{n≤N^\theta}\tau(n)n^{-3/4}
          \ll N^{3/4+\theta/4}L^C.
\]
总 \(N^{3/4+\theta/4+.02+o(1)}\le N^{.895+o(1)}\)，任意 log 小。e-tail 在 v polynomial 层一次处理，没有每个 u 的 tail 误差随 N^θ 重复。由 full、rough、exact unmarked Cramer 皆小，marked model 取差也小，继而 actual marked signed rough 小。

**但实际 unmarked y-rough weighted signed \(\sum_{\mathcal W}\Lambda\mathcal H_f(P)\) 尚未被证明小。** (1) 的 actual unsigned BV 计算用 \(\mu²(P)\) 能 Euler 局部去掉 squarefree，\(\mu(P/u)\) 保留在 cofactor 无法同样替代。换言之，本稿使真正剩余变成明确 localized μ cofactor correlation；不能用 GRH twisted μ for Cramer 误作 true Λ 的 estimate。即使抹去所有 marked contributions，B35/B36 已给 actual arithmetic evidence，仍不强迫本 signed family 的主项。目前 precise challenge 是 polynomial u 与 prime first factor 的真实 mixed correlation，关联 B32 四角色非主相位。

## 5. 实际正 factor-shape existence 的定量含义

对 fixed ε,θ gap，prime measures
\[
 \sum_{p}\frac{\log p}{L p}\delta_{\log p/L}
 \ \to\ dt
\]
在 fixed compact 正 exponents 上弱收敛（weighted Mertens/PNT）；删 p|N,p≥N^ε 的损失≤N^-ε（一切 logp 的总和≤L）。exact local \( (p-1)/(p(p-2))=(1+O(N^{-\varepsilon}))/p\)；相异 prime 条件删对角质量≤O(N^-ε)（最大原子 N^-ε，total mass bounded）；排序边界 t_i=t_j 的 limiting Lebesgue measure0。故 \(C_f(N)\to\int_\Omega f\) for continuous f supported in ordered region。若 f≥0 且 integral>0，在 full macro central I 主项≥c_f NS。kernel absolute ≤C L τ(P)^2，于 support \(E_f=\{P: \exists\ u|P,u\in \mathcal A_f,\ f(\mathbf t)>0\}\)，
\[
 c_f NS \le \left|\sum_{\mathcal W}\Lambda\mu²\mathcal G_f\right|
       \le C L\big(\sum_{\mathcal W\cap E_f}\Lambda\big)^{1/2}
                \big(\sum_{P≤N}\Lambda(N-P)\tau(P)^4\big)^{1/2}.
\]
标准 fixed divisor moment \(\sum_{P≤N}\tau(P)^4\ll NL^{15}\)，Λ≤L，最后和≤NL^{16}。故 \(\sum_{\mathcal W\cap E_f}\Lambda\gg_f N S^2 L^{-18}\gg_f NL^{-18}\)；prime powers n 的贡献 ≤N^{1/2+o(1)}, 除真实 prime Λ≤L 后至少 \(\gg_f NL^{-19}\) 个真 prime n。这里支持里 P 的 squarefree condition 应保留：上述 Cauchy 可对 \(\mu²(P)=1\) 的 E_f 进行（第二因子正放宽），所以实际 primes n 后端 P 真实 squarefree，u 的 r 个 primes 确切存在。cofactor P/u≥N^{1-\theta+\varepsilon-o(1)}>1，故至少另一个 prime factor；不说 cofactor 为 prime，也不宣称 precise parity 或 exact Ω=r+1。

特别取 r=3 或4，任一固定 polynomial shape boxes with sum<.5，可迫使原 residual rough subset 的真 Λ-prime samples 拥有这些大因子；此比 B33 排除低 Ω 的高阶正剩余更细。可是 unsigned localized family 恐仍与适当 parity model 相容；没有真实 signed short-cofactor correlation 的额外结论，不能从 (1) 自行推出 prime mass 或 Goldbach。

## 6. 有限核验

[verify-B37.mjs](verify-B37.mjs)、[verification.json](verification.json) 为实际 V8 BigInt/整数检验：13 exact local ratios、2006 conditional nonempty v split cancellation、36720 signed cofactor lcm sign identities、684 φ overlap identity。全部通过；无Lean，有限符号验证不证明 GRH/VB 或渐近。

B37 正结果是 exact weighted local constants 与真实 factor-shape positive abundance in original remaining support；真实 parity selective gap 仍需新 arithmetic (B35/B36 只是 vanishing-scale 已证实例)，而不是保证任意局部 unsigned moment 管够。
