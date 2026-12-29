# B36：真正 Λ-prime 物理余项的有利 D1 窄窗（及同尺度反号实例）（GRH）

2026-12-29｜接 [B35 disjoint-band exact parity](../../35-disjoint-band-parity/B35/B35-exact-even-factor-and-parity-gap-GRH-zh.md)、[B34 rough reduction](../../34-rough-centered-residual/B34/B34-single-small-prime-elimination-GRH-zh.md)、[B29 exact centered residual](../../29-exact-center-ramp/B29/B29-exact-center-weighted-ramp-GRH-zh.md)。B35 得到实际 exact even/odd-factor counts，但其 dominant-prime D1 为0。本稿改用三个真正 polynomial-scale prime factors、其中最大者落在 near-√N 的**窄对数窗**，辅以第二套 odd-numbered 高带 primes。给出实际 favorable D1 的严格 leading constant，在原 rough+few-mark remainder 的支持上有效；同法可构造真实 unfavorable sector（不再只是 B25 的 pointwise sign counterexample）。两者相对 NS 仍为 vanishing log-power，不声称固定正 margin 或 Goldbach。

## 1. 原支撑、新标记和有利扇区几何

沿 B35 选 \(K\) 固定奇数，K≥3 且足够大使 B20/B23 amplified comparison 的预给 log 精度成立；选第二套合法 ambient bands 的最后 K 个 \(\mathcal P_i\)（上端 exponent \(\vartheta_1>\vartheta_0\)，但 <1/2）。**所选** bands 在旧 \(\mathcal B_0\) 及 y 之上；即每个选带 prime 大于旧 bands upper 和 B34 cutoff y。每带 p⊥N，
\[
 A_T=\left\{a=\prod_{i=1}^K p_i:\ p_i\in\mathcal P_i,\ p_i\nmid N\right\},
 \quad V_i=\sum_{p_i\in\mathcal P_i,p_i\nmid N}1/p_i .
\]
选带下端 log \(w_i\asymp_{K,c_1}L^{\vartheta_1}\)，各 \(p_i\) 真 prime；
\[
 v=\tfrac1{10}\min_i w_i\asymp L^{\vartheta_1},\qquad A=\log a=O_K(L^{\vartheta_1})=o(L).
\]
每个 x_i=logp_i≥10v。固定 macroscopic 中央 n∈[N/3,2N/3]，P=N−n 同。I 任意此区间内子区间（最终相对渐近以 |I|≍N 为例，绝对 error 可统一 I）。选 polynomial prime windows：
\[
 p\in\mathcal P_{\rm thin}: [e^{L/2-2v},e^{L/2-v}],\qquad
 q\in[N^{\alpha},N^{\beta}],\quad \alpha=.24,\ \beta=.245,
 \qquad r\in[N^{.25},N^{.27}].
\]
均要求 p,q,r⊥N。定义物理 torus-free sector
\(P=a p q r,\ a\in A_T,\ n,p,q,r \ {\rm all\ prime}\)。
若 n 在上述 I，r=P/(a p q) 的实际指数
\[
 \log r/L=\tfrac12-\log q/L+O(L^{\vartheta_1-1})
 \in[.255-o(1),.26+o(1)],
\]
正好落 r 的固定宽盒内，且 q<r<p。h'=p q r prime product 根据三个不交范围唯一分解，a 的初乘积也唯一（全大 primes≫所有所选 bands）；因此 P squarefree、\(\omega(P)=K+3\) **恰偶数**，仍是原 U0、y-rough 的真实物理 P。没有用重复同素因子或 proper powers。

### 1.1 精确中心 ramp 符号

c=logP/2，\(\Delta=L/2-\log p\in[v,2v]\)，\(t=c-\log p=\Delta+(1/2)\log(P/N)\in[v-O(1),2v+O(1)]\)。充分大 N，
\(0<t<\min_i x_i\)。
定义小 prime spline
\[
 \psi(s)=\sum_{d|a}\mu(d)(s-\log d)_+ .
\]
K≥2 时，ψ(s)=0 for s≤0 或 s≥A（后者 full affine Möbius sum 0）；对 0<s<min x_i，ψ(s)=s；从 d↔a/d 和同一 affine sum，\(\psi(A-s)=(-1)^K\psi(s)\) 恰成立。

真实 centered D1：
\[
 \mathscr D_1(P) =\sum_{U\subseteq\{p,q,r\}}(-1)^{|U|}
      \psi(c-\log\textstyle\prod_{u\in U}u).
\]
所有 U 除 {p} 及 {q,r} 外都在 ψ 的零支撑：∅ 的 c≫A；q、r 个体 exponent ≤.27 ⇒ c−logq/r≫A；含 p 与 q 或 r 的 log sum ≥(.74−o(1))L>c；{p,q,r} 同。仅有 {p} 的 s=t，而
\(\log(qr)=\log P-\log a-\log p=c+t-A\)，故 {q,r} 的 s=A−t，均在 [0,A]。K奇，所以
\[
 \boxed{\mathscr D_1(P)=-\psi(t)+\psi(A-t)=-2t<0.}\tag{1}
\]
exact pointwise，无 approximating sign 或 random subsets。且 μ(P)=+1，故 B29 真实 residual \(-\Lambda(n)\mu(P)\mathscr D_1(P)=2t\Lambda(n)>0\) **有利**。这不是 B35 D1=0 的 dominant-prime construction；最大 prime p 低于 √P。

## 2. 真实 prime 计数的统一方法（B20+GRH）

对任意 \(\lambda(p)\in[0,1]\)（p∈thin window），在 B20 新带的 amplified test 取 ξ(a)=1，\(\gamma(h')=\lambda(p)\) 若 h'=p q r 为上述三个不交 fixed ranges 的 distinct true prime 且 unit，否则0。**γ 不依赖 a**，也不依赖 c(P)；后者的中心 t sign 来自宏观 I，使 \(\log(P/N)=O(1)\) 自动。h' factorization unique，ξ multiplicative，γ bounded。B20/B23 的 actual reflected comparison给
\[
 \sum_{\substack{P=a p q r\\n\in I,unit}}
   [\Lambda(n)-\Lambda_w(n)]\lambda(p)=O_D(N L^{-D})
\]
任意所定 D（K 预选足够大）；γ 含 p,q,r 真 prime 条件。proper prime powers n 后续总 \(N^{1/2+o(1)}\)，各 P 重计唯一。不能从该式要求 K=1。

Cramer model：w=L^B，所有 a factors,p,q,r≫w，固定 a,p,q，r∈\((N-I)/(apq)\)，其整个区间自动位于 r 的 fixed wider range。e|Π_w 时 (e,apq)=1。e|N-apqr 若 (e,N)>1 则某 small p0|r，与 r 真大 prime 矛盾；故只有 (e,N)=1 及 reduced class \(r\equiv N(apq)^{-1}\pmod e\)。保留 p,q,a unit，r|N 的 prime 例外每 a,p,q O(L) 个，总 \(N^{.745+o(1)}\)，在预计的 N/log^C 尺度 negligible；也可直接额外删除。

展开 \(\Lambda_w(n)=c_w\sum_{e|\Pi_w}\mu(e)1_{e|n}\)，截 e≤N^.01。大 e-tail 用 B31 global Rankin：坏 n small-prime radical>N^.01 数 \(N^{1-\epsilon+o(1)}\)，乘 fixed powers τ(n),τ(P),L（此 sector canonical，其实无需 τ(P) 重计，但可正放宽）仍 power small。此 tail 在所有 a,p,q 的实际 sum 上先付，不按 a,p,q 单项累加。

Dirichlet GRH prime PNT in AP via partial summation，在 r interval J=(N−I)/(apq)（尺度 R=N/(apq)=N^{.255+o(1)}至N^{.26+o(1)}），e≤N^.01，
\[
 \#\{r\in J:r\ {\rm prime},r\equiv b\bmod e\}
 =\frac1{\phi(e)}\int_J\frac{dx}{\log x}
       +O(\sqrt R L^2+1).
\]
此统一 absolute error 可对短 I，亦适用 imprimitive characters（GRH explicit formula 与从 Λ 删 prime powers）。(M=a,p,q 的总 error)
\[
 \sum_{a}\sum_{p\le\sqrt N}\sum_{q≤N^\beta}\sqrt{N/(a p q)}
 \ll N^{1/2+o(1)}(\sqrt N)^{1/2}(N^\beta)^{1/2}
 =N^{.8725+o(1)}.
\]
再 e≤N^.01 与 c_w,log factors，仍 power small。ordinary PNT 的 h 长度不要求 >e²，GRH 给上述绝对误差而它的**aggregate** 显式有效。Cramer main 扩 e 至所有 Π_w 的 \(1/\phi(e)\) tail Rankin 同 B35；local
\(c_w\sum_{e|\Pi_w,(e,N)=1}\mu(e)/\phi(e)
=(1+O(L/w))S(N)\)（p=2|N 在 joint factor中无异常），局部主因子非 void。

对于全部保留 a,p,q,r，
\[
 \int_{(N-I)/(a p q)}\frac{dx}{\log x}
 =(1+O(L^{\vartheta_1-1}))\frac{|I|}{a p q L(1/2-\log q/L)}
\]
（一致相对误差，P macro意味着 log P=L+O(1)，log a,Δ=o(L)）。因此真实 \(\Lambda(n)\lambda(p)\) 加权 count
\[
 \boxed{
 C(\lambda)= (1+o(1))\frac{|I|S(N)}L
   \Big(\prod_i V_i\Big)
   \sum_{\substack{p\in\mathcal P_{\rm thin}\\p\nmid N}}\frac{\lambda(p)}p
   \sum_{\substack{q\in[N^\alpha,N^\beta]\\q\nmid N}}
                \frac1{q(1/2-\log q/L)}
 +O_D(NL^{-D}).}\tag{2}
\]
误差一致固定非负 bounded λ（relative o(1) 来自 integral approximation；若主项为0，解释为乘一个 bounded relative error 加 absolute）。prime powers n（Λ>0却非 prime）每 P unique，Λ-weighted cost N^{1/2+o(1)}，已在 arbitrary-log error 支付；故 C(λ) 真为 n prime 的 count。

## 3. 有利 D1 的精确 leading constant

由 Mertens \(\sum_{p≤x}1/p=\log\log x+M+O(1/\log x)\)（standard PNT consequence），thin window 上
\[
 \sum_{p\in\mathcal P_{\rm thin}}\frac1p
 =\log\frac{L/2-v}{L/2-2v}+O(1/L)
 =(2+o(1))\,v/L .
\]
删 primes p|N 误差 ≤\(L e^{-L/2+2v}\)，小于任意负 log。q 的 weighted Mertens–Stieltjes 给
\[
 J_q=\int_\alpha^\beta \frac{du}{u(1/2-u)}>0,\quad
 \sum_q 1/[q(1/2-\log q/L)]\to J_q
\]
（q|N 误差同样 negligible）。故 C(1)≈2|I|S \prod V_i v L^-2 J_q，真实 prime n 的 weighted count≍NS v/L² 对 macroscopic I。

为求 (1) 的精确加权 t，用 (2) 的 \(\lambda(p)=\Delta/(2v)\in[1/2,1]\)，undo normalization。thin window 上加权 harmonic
\[
 \sum_p\frac{2\Delta}p
 =2\int_v^{2v}\frac{\Delta}{L/2-\Delta}\,d\Delta+O(v/L)
 =(6+o(1))\,v²/L.
\]
这里 Mertens remainder sup O(1/L) 乘线性权 total variation O(v)，严格低于主项 v²/L（v→∞）。\(-\mathscr D_1(P)=2t=2\Delta+O(1)\)，故 t 与 Δ 的替换误差 O(C(1))=o(NS v²/L²)。得到
\[
 \boxed{
 -\sum_{\rm favorable\ sector}\Lambda(n)\mu(P)\mathscr D_1(P)
 =(6+o(1))\,|I|\mathfrak S(N)\Big(\prod_{i=1}^{K}V_i\Big)
       J_q\,\frac{v²}{L²}.}\tag{3}
\]
对 |I|≍N 为严格相对渐近；任意 I 可写为同主项 +o(NS v²/L²)。特别 full macro interval 上真 positive contribution
\[
 \gg NS\,L^{-2(1-\vartheta_1)}.
\]
常数仅依固定所选参数。**至此已有实际 favorable D1，而不是上一稿高阶模型 gap，也没有 D1 dominant=0 陷阱**。比例仍→0，不能用它单独支付全部 semiprime/rough-even 正 ramp。

## 4. 对照：实际 unfavorable sign 的同尺度扇区（可独立阅读）

此节不用于 (3)。选择另一 sufficiently large **偶数 K**（同一类高选带、仍 disjoint old bands，定义 V_i,v 同前）。取四个 disjoint polynomial prime roles \((p_1,p_2,p_3,p_4)\)：
\[
 p_1\in[N^{.14},N^{.16}],\quad
 p_1p_2\in[e^{L/2-2v},e^{L/2-v}],\quad p_2\in[N^{.33},N^{.37}],
 \quad p_3\in[N^{.19},N^{.21}],\quad p_4\in[N^{.28},N^{.32}].
\]
P=a p1 p2 p3 p4 与原 macroscopic I。实际 p2 exponent [.34−o,.36−o]，p4=[.29−o,.31+o]；p1<p3<p4<p2 disjoint，角色唯一。K+4 偶。令 t=c(P)−log(p1p2)=Δ+.5log(P/N)，Δ=L/2−log(p1p2)∈[v,2v]，同样 \(0<t<\min x_i\)。仅两个互补大因子 subsets {p1,p2} 与 {p3,p4} 在小 spline 支撑附近：
- singles ≤.36+o<.5；triples ≥.14+.19+.29−o>.5。
- 其余四 pair sums p1+p3≤.37、p1+p4≤.47，p2+p3≥.53−o、p2+p4≥.63−o，统一固定 gap。
- 特殊两 pairs sum 分别 c−t、c+t−A（A=log a），给 ψ(t)、ψ(A−t)。
二者 subsets 都偶，且 K偶 ⇒ ψ(A−t)=ψ(t)。因此 \(\mathscr D_1(P)=+2t>0\) exact unfavorable（μ(P)=+1，E contribution 为负）。这不是抽象构造 p_i 时忘记 n prime。

用 B20 同法，γ(h') 依独一 four-prime factorization 与 thin p1p2 condition，bounded normalized weight Δ/(2v)；Cramer fixed a,p1,p2,p3 后 p4 interval prime AP，单位局部和 tail 同 §2。GRH error sum：
\[
 \sqrt N\sum_a a^{-1/2}
           \sum_{p_1p_2≤\sqrt N}(p_1p_2)^{-1/2}
           \sum_{p_3≤N^{.21}}p_3^{-1/2}
 \ll N^{.5+.25+.105+o(1)}=N^{.855+o(1)};
\]
中间可放宽成 \(\sum_{d≤\sqrt N}\tau(d)/\sqrt d\)。e≤N^.01 仍省幂。proper powers n、p4|N 也仅 N^{.71+o(1)} 或更小规模的额外坏量（p1p2≤√N,p3≤N^.21），不伤主项。

固定 p1，t1=logp1/L，p2 的 log window \((.5-t1)L-[v,2v]\)，故 uniform weighted Mertens
\[
 \sum_{p_2:p_1p_2\ {\rm thin}} 2\Delta/p_2
   =(3+o(1))v²/[(.5-t1)L]
\]
（同 §3 两端 sup error）。再 sum p1 harmonic、p3 harmonic 与 p4 logarithmic factor，得到
\[
 \sum_{\rm unfavorable}\Lambda(n)\mu(P)\mathscr D_1(P)
 =(3+o(1))|I|S(N)\Big(\prod_i V_i\Big)\frac{v²}{L²}
      \left[\int_{.14}^{.16}\frac{dt}{t(.5-t)}\right]
      \left[\int_{.19}^{.21}\frac{dt}{t(.5-t)}\right].
\]
同样真实 positive weighted D1 ≍NS L^{-2(1-ϑ1)}（此回在 E 中作负贡献）。这两个 actual signs 不可随意相抵：K不同、exponent boxes不同，只证各自确实发生。它说明 B25/B29 sign 障碍在 actual arithmetic 层并非虚拟 factor tuples 才有。

## 5. 结论与有限核验

[verify-B36.mjs](verify-B36.mjs)、[verification.json](verification.json) 实际 V8 整数精确：favorable thin geometry 240 组，unfavorable 240 组，small spline complement 240 组，验证 −2t / +2t 及奇 K complement。全部通过；无Lean运行，无数值代解析 claim。

真正进展：首次在本路线剩余 y-rough、原 unmarked physical sector 中证明一块**非零、明确 favorable 的 D1 weighted mass**，尺度只亏两次 \(v/L\)（近半窗口概率与 ramp 幅度），不再亏 K 个小因子全部 log。但 ϑ1<.5 原 amplified 图尺度，v=o(L)，因此 (3) 仍是 vanishing fraction，不足把 Goldbach 全右侧推正；unfavorable 对照也明确指出必须有真实相关性/单侧算术控制，不能只把正扇区相加而默认负扇区不存在。
