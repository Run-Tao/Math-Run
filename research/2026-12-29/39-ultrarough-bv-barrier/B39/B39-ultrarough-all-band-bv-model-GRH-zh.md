# B39：ultra-rough 无素数模型，同时满足 ordinary fixed-power maximal BV、全部已测小带比较及新 cofactor 下界（GRH）

2026-12-29｜接 [B31 parity model](../../31-parity-model-geometry/B31/B31-parity-model-geometry-barrier-zh.md)、[B34 true rough reduction](../../34-rough-centered-residual/B34/B34-single-small-prime-elimination-GRH-zh.md)、[B35](../../35-disjoint-band-parity/B35/B35-exact-even-factor-and-parity-gap-GRH-zh.md)/[B36](../../36-thin-centered-sign/B36/B36-real-favorable-and-unfavorable-thin-sectors-GRH-zh.md) 的 genuine small-marker parity/sign sectors、[B37 localized polynomial tuples](../../37-localized-factor-geometry/B37/B37-polynomial-factor-localized-moments-GRH-zh.md) 与 [B38 true multi-large cofactor](../../38-two-large-cofactor/B38/B38-true-two-large-cofactor-weighted-lower-GRH-zh.md)。本稿强化 B31 的**方法障碍**：把 parity perturbation 限于比所有 subpower bands 都更 rough 的整数，使模型同时通过不同带族的精确 amplified comparisons，再证明对全部 reduced residue classes 的 ordinary maximal BV，level \(N^{1/2-\delta}\)（任意固定 δ>0），以及新 unsigned/小带 parity/sign tests 和 B38 positive two-large-cofactor lower。模型仍无 prime P。这是构造非真实权重的相容实例，不是 Goldbach 反例、也不声称优先权。**不把为每个 N 构造的不同模型冒称一个跨 N 一致 prime sequence，不把 fixed-power BV 推到 sqrtN/log级。**

## 1. 模型及命题

固定偶 N, L=logN, ℓ=logL，P=N−n；中央 I0 \(n,P\ge N/L^C\)，I任意其子区间。w=L^{B_*}，\(\Lambda_w(n)=c_w1_{(n,\Pi_w)=1}\)，\(\Pi_w=\prod_{p≤w}p\)，\(c_w=\prod(1-1/p)^{-1}\ll\ell\)。固定 \(1/2<\zeta<1\)（例如 .9），
\[
 Z=\exp(L^\zeta),\qquad
 \Pi_Z^{(N)}=\prod_{p≤Z,p\nmid N}p,\qquad
 R_Z(P)=1_{P\perp\Pi_Z^{(N)}}.
\]
定义 per-N 权重
\[
 A_N(n)=1_{n\in I_0,(P,N)=1}\Lambda_w(n)[1+\mu(P)R_Z(P)].
\]
所有其他 n 为0。0≤A_N≤2Λ_w≪ℓ。每个中央 prime P≫Z，μ(P)=-1 且 R_Z=1，故 A_N(n)=0 **精确**。对 unit central P 若含任何 p≤Z，则 A_N=Λ_w。这包括原 B20 admissible bands（upper exp(L^ϑ), ϑ<1/2）及之后任意合法 second-family selected bands。

全部 Dirichlet GRH 下：
* 对任意固定 δ>0,A>0，选择足够 w 等参数，Q=N^{1/2−δ}，
\[
 \boxed{\sum_{q≤Q}\max_{(b,q)=1}\ \sup_{I\subset I_0}
  \left|\sum_{\substack{n\in I\\n\equiv b\bmod q}}A_N(n)
               -\frac{|I|}{\phi(q)}\right|\ll_{\delta,A} NL^{-A}.}\tag{1}
\]
这是 ordinary maximal BV 全 reduced classes，而非仅 n≡N。以中央 I0 截权，|I| 是实际子区间长度。
* global \(\sum_{n\in I}A_N(n)\mu(P)\ll N L^{-\zeta+o(1)}\)；所有 B20 合法 marked amplifier tests 精确 A_N=Λ_w。 
* B30/B33/B34/B37 的**已证 unsigned centered/short/localized moments** 同样满足，B35/B36 带真实其余 prime factors 的 *权重公式* 在此替换 A_N 后保持（因为有 selected small-band factors）。
* B38 的 weighted at-least-two-ultra-large-cofactor 正下界也可在模型证明（ε选 sufficiently small，见 §5；注意 B38 的 \(z=e^{L/(C\ell)}\) **大于本 Z**，不能从 cutoff 包含关系假装自动）。没有声称模型满足未证的 true unmarked signed parity tests、也没有说 n 的实际 prime support 或跨 N 结构符合。 

## 2. ordinary maximal BV：base Cramér、两 avoidance 尾的 AP aggregate

以下所有 tail 先估 \(\sum_{q≤Q}\max_b\sup_I\) 的 absolute，多次 \(\max,\sup\) 由统一非负 upper count 代替，不把单次 global bad集合粗乘 Q 造成错误。记 \(m=2\lceil C'\ell\rceil\) 偶数（C' 足够大）。对 \(\Pi_w\) 或 \(\Pi_Z^{(N)}\)，以 even Bonferroni
\[
 B_m(n;\Pi)=\sum_{d|n,d|\Pi,\ \omega(d)≤m}\mu(d),\qquad
 0≤B_m-1_{n\perp\Pi}≤E_{m+1}(n;\Pi)
     :=\sum_{d|n,d|\Pi,\ \omega(d)=m+1}1 .
\]
任一 support d≤\(\exp(O(\ell L^\zeta))=N^{o(1)}\)，个数也 N^o；presieve support 更小 exp(O(ℓ²))。H_Π=∑1/p=O(ℓ)，harmonic omitted-order mass ≤\(H_\Pi^{m+1}/(m+1)!\)。**不能**用 N^o 个各自 log order errors；以下分别聚合。

### 2.1 base ordinary BV

先去显式 unit mask 估 Λ_w(n) 在 n≡b mod q (b⊥q)。若 e|n 且 (e,q)>1 无项；若 e⊥q，CRT count = |I|/(q e)+O(1)。对 e tail aggregate：
\[
 \sum_{q≤Q}\max_b\sup_I\sum_{n\in I,n\equiv b(q)} E_{m+1}(n;\Pi_w)
 \ll NL \frac{H_w^{m+1}}{(m+1)!}+Q N^{o(1)}.
\]
factorial 选 C'足够大给任意 log saving；floor +1 数 Q #e≤N^{1/2-\delta+o(1)} 省幂。truncated CRT main 扩 e 至全 Π_w 时 same harmonic factorial tail（absolute /e 剩余级数也 \(\ll e^{H_w} H_w^{m+1}/(m+1)!\)；可增 C'支付）。精确 local
\[
 \frac{c_w}{q}\!\prod_{\substack{p≤w\\p\nmid q}}(1-1/p)
   =\frac1{\phi(q)}\prod_{p|q,p>w}(1-1/p)
   =\frac{1+O(L/w)}{\phi(q)} .
\]
因为 ∑p|q,p>w 1/p≤O(L/w)。乘 |I|≤N、\(\sum_{q≤Q}1/\phi(q)\ll L\)，选 B_* 大吸收任意 log。补回 unit mask \(n\perp N\iff P\perp N\)：Λ_w(n) 自动禁止 p≤w；仅 p|N,p>w。若 p|q，b reduced 令 p∤n；若 (p,q)=1，count≤N/(p q)+1。故加总坏量≤
\[
 c_w \sum_{p|N,p>w}\sum_{q≤Q}(N/(p q)+1)
 \ll c_w (NL\sum_{p|N,p>w}1/p+Q\,\omega(N))
 \ll NL^{O(1)}/w+N^{1/2-\delta+o(1)}.
\]
base unit ordinary BV 已完成。

### 2.2 Signed perturbation 的 Bonferroni tails

需给
\(\sum_{n\in I,n\equiv b(q),(P,N)=1}\Lambda_w(n)\mu(P)R_Z(P)\)
的 signed AP error。对 presieve n 与 rough P 各用 B_m，均 upper、nonnegative；两 indicator 的 product error 可由 \(E_e(n)+E_u(P)+E_e(n)E_u(P)\) 上界（B=indicator+δ 且 0≤δ≤E）。取 absolute、正放宽 unit、|μ|≤1。对 rough-u omitted order：
P≡N−b mod q、u|P 的 #≤\(N(q,u)/(q u)+1\)（无解则更小）。关键 exact gcd identity
\[
 \sum_{q≤Q}\frac{(q,u)}q
 =\sum_{d|u}\phi(d)\sum_{q≤Q,d|q}1/q
 \ll L\sum_{d|u}\phi(d)/d\le L\tau(u).
\]
故 aggregate \(\ll NL(2H_Z)^{m+1}/(m+1)!+QN^{o(1)}\)（u squarefree τ=2^ω）。对 mixed tail e|n,u|P：e⊥q 必须；若 (e,u)>1，某 p 同除 n,P ⇒ p|N，与 u|\(\Pi_Z^{(N)}\) 矛盾，因此**有项时 e⊥u**（虽然两个 ambient prime sets 重叠）。CRT count≤\(N(q,u)/(q u e)+1\)。两独立 harmonic factorial mass 及同一 gcd aggregate 给任意 log 误差；floor +1 数≤\(Q\,N^{o(1)}N^{o(1)}\) 安全。e-only tail 已 §2.1。统一 c_w 因子吸收。于是可用两个 truncated signed divisor expansions 估实际 signed AP sum，无未支付 global bad-set tail。

### 2.3 任意 reduced n-residue 的 μ cofactor gcd lift

固定 surviving squarefree u|Π_Z^{(N)}, e|Π_w（各 m cutoff），q,b,I。若 e 与 q 或 u 有交叠，按上节无项；若 e|N 的某 prime 且 unit P，n=N−P unit 同样无项，故 e⊥N。P=u j，u⊥N，先写 n≡b (mod q) ⇔ \(u j≡N-b\bmod q\)。设 \(g=(u,q)\)；若 \(g\nmid N-b\) 无项。否则 \(q'=q/g,u'=u/g\) coprime，\(j\equiv r\bmod q'\)，\(r\equiv u'^{-1}(N-b)/g\bmod q'\)。取 \(l=(r,q')\)（q'=1 时 l=1），故 j=l k，\(q''=q'/l,\ k\equiv r/l\bmod q''\) reduced。若 μ(l)=0 或 (l,uN)>1，unit μ(P) term 恒0。其余
\[
 \mu(P)=\mu(ul)\mu(k)1_{(k,ul)=1},\quad (P,N)=1\iff(k,N)=1.
\]
Cramer 要 e|N−u l k。e⊥q,u,N ⇒ e⊥l，k≡N(ul)^−1 mod e reduced；e⊥q''。因此 CRT k在单一 reduced residue mod \(e q''\)，其它 unit masks k⊥ulN 由 principal chars 精确施加。用模 \(e q''\) 的 characters **归一化 1/φ(e q'')** 平均，每个乘 principal mod ulN 形成 Dirichlet character 模 ≤e q'' u l N≤e q u N≤\(N^{3/2+o(1)}\)（允许 imprimitive）。k 区间由 n∈I 决定，k≤N，完全均匀。注意 j-residue 原本可非单位，若直接 χ expand in q 或 q' 就会漏掉这些 terms；本 lift 保留所有任意 b class。

### 2.4 GRH uniform μχ at almost square root, then q aggregate

用 B17 §4.1 的一般 conductor-uniform consequence：固定 \(\sigma_*>1/2,\eta>0\)，GRH 下 \(|1/L(\sigma+it,\chi)|\ll_{\sigma_*,\eta} (q_\chi(2+|t|))^\eta\)，对 imprimitive 和 principal reciprocal 同样（principal pole 是 reciprocal 的零）。B17 自足证明用 \(\log L\) Borel–Carathéodory/three-lines，principal 先消极点，不假设零点简单；[B17 full proof](../../17-major-arc-characters/B17/B17-major-arc-GRH-zh.md)。这里只要在 modulus≤N²、任意前缀 x≤N 的
\[
 \sup_\chi \left|\sum_{k≤x}\mu(k)\chi(k)\right|
 \ll_{\epsilon} N^{1/2+\epsilon}\tag{2}
\]
任意固定 ε>0。复核：半整数前缀、Perron on 1/L at c=1+1/log(2x), T=N^5；截断误差 O(x log²(2x)/T) 同 B17，移线到 \(\sigma=1/2+\epsilon/4\)。由 conductor≤N²、height≤N^5 的 reciprocal bound 取足够小 η，使 vertical≤\(N^{1/2+\epsilon/2}\log N\)，horizontal \(O(N^{1+\epsilon/4}/T)\)。短前缀 x<2 单列，差两前缀给任意 interval 一致。这里固定 δ>0，ε 可预先取 δ/4；不要求真正 square-root-plus-log 统一 stronger bound。

因此 §2.3 每 (q,b,I,e,u) 的 signed sum O(N^.5+ε)，无额外 φ因子；e/u truncated support 总 N^o。对所有 q≤N^.5−δ、exact occupancy 如需的 poly(ℓ) terms、c_w：
\[
 \sum_{q≤Q}\max_b\sup_I |\text{surviving signed terms}|
 \ll N^{1-\delta+\epsilon+o(1)}
\]
有真正 power saving。配合 §2.2 tails、§2.1 base，证 (1)。**不宣称**可直接取 Q=√N/L^B：在此 proof (2) 的 N^ε 与 e/u N^o 未压成 log，故只得任意固定 δ>0（正是 conventional every-fixed-power level 1/2 下的模型 property）。

## 3. 所有既有 band/unsigned 矩约束与 global parity

unit central n,P 的 ultra-rough perturbation 只支持没有 prime≤Z 的 P。对一切原合法 amplifier 系数 \(F(P)=\sum_{a h=P}\xi(a)\gamma(h)\)，a 含 subpower selected band prime≤exp(L^ϑ)<Z（ϑ<.5），故在 F 支撑上 \(A_N-\Lambda_w=0\) **exact**，同时对原与后来任意此类带族、任意 ξ,γ、I 成立。不像 B31 仅 original marked family，B35/B36 新的 disjoint-band exact-prime-cofactor 与 favorable/unfavorable sign 例子也不会排除此模型：他们的 P 包含至少 K 个新带 primes≤Z，A=Λw；其证明的 Cramer 部分即得到**同一加权观测**。注意 actual n prime 在真实 weighted formulas 由 Λ(n) 表达；模型只替换权，不冒认 n 的真实 prime support。

global parity exact
\[
 \sum_{I}A_N\mu(P)
 =\sum_{I,unit}\Lambda_w\mu(P)+\sum_{I,unit}\Lambda_w R_Z\mu²(P).
\]
第一项 Cramer GRH signed μ（§2.3–4 取 q=1、无 u mask 或同 Bonferroni）任意 log 小。第二项 positive粗≤c_w \#\{P≤N:P\perp\prod_{p≤Z}p\}（unit 补了 p|N）；用 even Bonferroni m=O(ℓ)（支持 Z^m=N^o、floor N^o、harmonic tail arbitrary log small）和 ordinary Mertens product，得 ≪Nℓ/\log Z=NL^{-ζ+o(1)}。A_N mean 的 perturb \(\sum Λ_w μ R_Z\) 同样 signed Cramer 任意 log 小。

对 unsigned short/power moments 的 parity perturbation 项正是**带 μ(P)** 的 Cramer short sum。原 unmarked U 内 R_Z 自动1⇒U=1；B34 rough(y) 亦 R_Z⇒R_y=1（y<Z）。将 \(R_Z\) 以 Bonferroni u 处理，max u=N^o、H=O(ℓ)，其余按 B31 §2–3：对 fixed u,d≤e^t≤\(\sqrt N L^{O(1)}\)，P=[d,u] j，\(\mu(P)\mu(d)=\mu([d,u])\mu(d)\mu(j)1_{(j,[d,u])=1}\)，CRT modulus e small (N^.01 或 B39 Bonferroni N^o), principal masks。GRH (2) 或 B17 σ=.75 给 \(\ll (N/[d,u])^{.75}N^{.01}\)（长度≥N^.5−o；或 prefix absolute）。求和 d 总≤N^{.875+o}, 其余 N^o（采用 presieve e Bonferroni 或 B31 fixed e cutoff 也<1），log weight≤L。故在整个 t∈[0,L/2+O(ℓ)] 随任意 I，unsigned ramp 的 perturb 任意 log 小。B31 Cramer base unsigned moments 已证；B33 low endpoint integral 也适用 Cramer（小 t 可粗乘 c_wℓ，不影响 3η<1；B31 local Euler T^a for t≥L^η，Cramer floor proof可覆盖 sqrtN+polylog），且近端 step/physical center 用同 finite difference、ordinary integer missing-band double sieve。故 A_N 匹配全部实际 **unsigned** centered D_k 主项。对 polynomial tuple 的 B37 unsigned G_f test，perturbation \(\mu(P)R_Z G_f=(-1)^r\mu(P/u)R_Z\) 在 squarefree P 每 selected tuple 上，u polynomial factors≫Z，故与 R_Z-Bonferroni v disjoint。B37 §4 signed Cramer proof exactly works for avoidance primes upper Z（v≤exp(O(ℓ L^ζ))=N^o），real cutoff ud≤N^θ，总幂 ≪N^{.895+o} 仍保留。Cramer base B37 localized main 已证；所以 A_N 同样匹配其 unsigned localized moments。

B34 small-prime-present subset V (cut y≪Z) 上 A_N=Λ_w exact，原 Cramer unsigned short/power removal 给相同小量。其 parity-selected full polynomial T_k 的小素因子 contribution 可用下节 joint Cramer upper bound（固定其它 ≤k−1 因子，最长 prime cofactor J≥N^{1/k}）按 B34 计算，故 signed small-prime moments 也小。**这些不包括真 unmarked signed overall/cofactor M^- 尚未证明的目标**；model deliberately has parity bias 在 ultra-rough domain，不能因此说它符合未知 parity cancellation。

## 4. Cramér 对“固定 multiplier + 真大 prime”统一上界（B38所需）

B38 的 \(z_*=e^{L/(C_*\ell)}\) 最终**远大于**本 Z=e^{L^ζ}。故 ultra-rough perturb 并不自动避开 B38 的 at-least-two cofactor cutoff。需另证 model lower 同样成立。

固定 squarefree a⊥N、a≤N^{\theta+o(1)}（θ<1/2），q true prime, n=N−a q∈I0, X=N/a≥N^{1-\theta-o(1)}，q≥X/L^C≫w。Cramer presieve n 用 even Bonferroni e⊂Π_w,m=O(ℓ), e≤N^o。对真 prime q，e ∩ aN≠∅ 则无项：若 p|e,a 则 n≡N≠0；若 p|e,N而 p∤a，则 q≡0 mod p，但 q≫w 不可能。e⊥aN 时 q∈reduced class N a^-1 mod e。e omitted-degree count 可正放宽 q 整数，≤X/e+1，故总 tail \(X H_w^{m+1}/(m+1)!+N^o\) 超log小 **相对于 X**，uniform a。

true prime q PNT in AP（Dirichlet GRH）给 weighted Λ(q) 主项 \(|I|/(a\phi(e))+O(\sqrt X L²)\)，proper prime powers q 的差同误差；sum e N^o 后 \(\sqrt X N^{o(1)}\) power saving relative X。再扩 e-main（harmonic φ-tail）得 local
\(c_w \prod_{p≤w,p\nmid aN}(1-1/(p-1))=(1+O(L/w))S(Na)\)（p|aN,w外总≤O(L/w)；N a≤N^{1+\theta+o}）。log q≥log X−O(ℓ)≍L，故
\[
 \sum_{\substack{q\ {\rm true\ prime}\\N-aq\in I_0}}\Lambda_w(N-aq)
       \ll \frac{N S(Na)}{aL}.
\]
不需 n=N-aq 真 prime，因为这只是 model weight。由于 0≤A_N≤2Λ_w，完全同常数型上界
\[
 \sum_{q\ {\rm true\ prime},\,N-aq\in I_0}A_N(N-aq)
       \ll \frac{N S(Na)}{aL} .\tag{3}
\]
固定更 r≤k 的 a≤N^{1-1/k} 也可同理，X≥N^{1/k} 仍使 e=N^o ·√X error power-small；常数依固定 k。这支付 §3 B34 parity-selected polynomial 小素因子 sector。

## 5. B38 at least two large primes 的 positive weighted test 模型也满足

采用 B38 的 fixed θ、fixed small ε>0、r 及 f support \(\theta-2\epsilon≤\sum t_i≤\theta-\epsilon\)，选择 ε sufficiently small 同时服从 true B38 sieve constant 与 model (3) 常数（B38 本来允许先取任意小 fixed ε，没有指定较大数值）。令 \(t=\theta L-\log u\)，\(h=P/u\)，B38 \(z_*=\exp(L/(C_*\ell))\)。§3 已证明 model total B37 unsigned localized moment 同 \(|I|S J_f+o(NS)\)。对 small-prime radical \(\mathrm{rad}_{z_*}(P)>N^{\epsilon/2}\) 的坏集合，B38 positive Rankin \(\sum\mathrm{rad}_{z_*}(P)^{1/\log z_*}\ll N\) 与 bad count \(N L^{-C_*\epsilon/2}\) 只用整数计数，不需 true Λ；A≤2c_w≪L，故相同 τ(P)^2 weighted Cauchy tail 任意 log 小。

好集合若 h 至多一个 >z_* prime，b=small part≤N^ε/2，h=b q，q≫e^t；B38 **exact** \(F_t(h)=t\) when b=1，=\log b when b prime，=0 when b有≥2 distinct small primes。这 purely pointwise，不看 A。于是以 (3) on fixed a=u 删 h prime 的 positive contribution≤\(C'\epsilon NS\,J_f\)，a=u b,b≤z_* prime 时 ≤\(C'NS\,J_f(\log z_*/L)=o(NSJ_f)\)（c_w upper constant已含2，local S(Nub)/S(Nu)≤2）。u polynomial exponents >fixed ε0 ≫z_*（z_* = N^{1/(Cℓ)}），a≤N^{\theta-\epsilon} z_*≤N^\theta，合法。选 ε 足够小、C_* 足够大，推出同 B38 的模型对应 weighted sum on h having≥2 distinct true primes >z_* ≥\(\frac12|I|SJ_f\)（macroscopic I）。这是对该**正 lower statement 的 matching**，**不声称** model 与 actual restricted signed sum 有相同 exact asymptotic，也不把 model weight 下的 n 叫真 prime。

## 6. 结论、真实剩余及有限核验

B39 与 B31 的区别在于更高 roughness perturb domain，不再只满足一套 bands：它满足目前所有合法 small-marker amplified tests、B35/B36 真因子 sign 权重公式，以及 B38 same positive cofactor lower，并且普通 maximal BV every fixed ν<1/2（所有 reduced classes）也成立；仍无 any central prime P 支撑。它**只**是构造性的 per-N non-prime positive weight，不能把实际 Λ 在 prime n 上的已知支撑、跨 N coherence、或尚未证的真实 unmarked signed correlations 当作匹配。尤其 (1) 没有 sqrtN/log-level 的更精细误差结论。这一道模型障碍说明此前全部观测的结合仍不能单独强迫 Goldbach，下一数学信息必须穿透 ultra-rough parity/真正 prime 支撑或跨 N/强相位相关，而非继续只增加已有 unsigned moment。

[verify-B39.mjs](verify-B39.mjs)、[verification.json](verification.json)：实际 V8 执行972820个任意 residue 的 unit/nonunit gcd-lift exact signed integer checks、4500个 harmonic gcd aggregate identity 数值 checks、4900个 ultra-rough model exact sign/zero tests。全部通过；无Lean，有限检查不证明 GRH 或 BV 渐近。
