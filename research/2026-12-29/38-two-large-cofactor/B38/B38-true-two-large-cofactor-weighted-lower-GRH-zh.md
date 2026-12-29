# B38：真实 localized cofactor 中至少两个超小带 prime 的主尺度正剩余（GRH）

2026-12-29｜接 [B37 polynomial tuple localization](../../37-localized-factor-geometry/B37/B37-polynomial-factor-localized-moments-GRH-zh.md) 与 [B34 rough residual](../../34-rough-centered-residual/B34/B34-single-small-prime-elimination-GRH-zh.md)。本稿直接利用 B37 真 Λ weighted moment、短余因子 ramp 的 exact affine cancellation、真两线性式 upper sieve 及 Rankin small-prime part tail，证明在 prescribed polynomial tuple 之外，cofactor 含至少两个**超过 \(e^{L/(C\ell)}\)** 的 distinct true primes 的 actual localized signed ramp 总量严格为正且达到 NS 主尺度。此 cutoff 远大于所有 B20 subpower bands 与 B34 y，亦非固定 \(N^\varepsilon\)（指数 1/(Cℓ)→0）。不等同 exact prime count、even parity、exact k4 或 B29 D1 favorable；这是从 true cofactor arithmetic 排除 single-large-prime case 的正结果。

## 1. 定理与参数（ε 固定，f 后选）

N偶，L=log N，ℓ=log L，\(S=\mathfrak S(N)\)，取固定 \(0<\theta<1/2\)（例如 θ=.4），固定 r≥1，\(\epsilon_0>0\) sufficiently small（例如 θ/(10r)）。在 B37 exact sorted distinct primes tuple \(u=\prod_{i=1}^r p_i,\ p_i\nmid N\) 中要求 \(t_i=\log p_i/L\ge\epsilon_0\)，且取非负连续 f 支撑于
\[
 \theta-2\epsilon\le\sum_{i=1}^r t_i\le\theta-\epsilon,
 \qquad \epsilon_0\le t_1\le\cdots\le t_r
\]
内一固定 compact positive-volume ordered box，\(\epsilon>0\) sufficiently small（先按下述 uniform sieve constant 定，再选 f）。记 \(W_f(u)=f(\mathbf t)\prod t_i\)，\(J_f=\int f\,d\mathbf t>0\)，C_f(N) 同 B37：\(\sum_u W_f(u)\prod_{p|u}(p-1)/(p(p-2))\to J_f\)，且 \(\sum_u W_f(u)/u\to J_f\)（因各 p≥N^{\epsilon_0}，局部比1+o(1)）。令 \(I\) 为固定 macroscopic 中央整数区间，例如 \([N/3,2N/3]\)，\(|I|\sim N/3\)。P=N−n， \(\mathcal W(I)\) 为 B37 真 unit、原 unmarked、B34 y-rough subset。对 u|P，\(h=P/u\)，
\[
 t=\theta L-\log u\in[\epsilon L,2\epsilon L],\qquad
 F_t(h)=\sum_{d|h}\mu(d)(t-\log d)_+.
\]
squarefree P support（μ²(P)）。B37 已证真实 moment
\[
 \mathcal M:=\sum_{n\in\mathcal W(I)}\Lambda(n)\mu²(P)
       \sum_{u|P,u\in\mathcal A_f}W_f(u)F_t(h)
 =|I|S J_f+o(NS)
\]
且可从 actual 首端删 proper prime powers n（see below）。

**定理。** 取 C>0 sufficiently large fixed（依 ε 与所需 log precision），\(z=\exp(L/(C\ell))\)。记 \(\omega_{>z}(h)=\#\{p|h:p>z\}\)。则 GRH 下，在 *true n prime* 上
\[
 \boxed{\sum_{\substack{n\in\mathcal W(I)\\ n\ {\rm prime}}}
       \Lambda(n)\mu²(P)
       \sum_{\substack{u|P,u\in\mathcal A_f\\
                       \omega_{>z}(P/u)\ge2}}
       W_f(u)F_t(P/u)
 \ge \tfrac12\,|I|\,S\,J_f } \tag{1}
\]
对充分大 N（可把1/2减小而不需调 ε）；这里 F_t 可有 sign，不声称逐点 nonnegative。作为实际 existence，至少 \(\gg_f N L^{-19}\) 个真 prime n 的 P squarefree、在原 rough 剩余中，拥有 r 个 prescribed polynomial primes 以及至少两个其它 distinct primes >z。此“两 prime cofactor”结论是在 **localized weighted main NS scale** 排除了 at-most-one-large-prime cofactor，不是仅计数任意几何样本。

## 2. uniform true 两线性 sieve（常数独立 ε）

对 squarefree a⊥N，a≤N^{\theta+o(1)}（θ<.5 fixed），\(X=N/a\ge N^{1-\theta-o(1)}\)，考虑真正 q prime、n=N-aq prime 且 n∈I。q∼X 宏观中央。B27 §3 的 elementary upper sieve 在此完全一致：sieve primes ≤\(X^{.01}\)，n,q≫\(X^{.01}\)；每 rprime|N 或 a 禁1类、rprime∤Na 禁2类（2|N 单类）。局部 product 和 \(\log X\asymp_\theta L\)（θ<.5, uniform constant 可取整个 θ≤.5−一小量）给
\[
 \sum_{\substack{q\ {\rm prime}\\N-aq\in I\ {\rm prime}}}\Lambda(N-aq)
 \le C_0\, \frac{N S(Na)}{a L}. \tag{2}
\]
C0 固定绝对或依固定 θ；不依随后选择的 ε、f 或 prime factorization a。本上界无需新的 GRH（经典 uniform two-form sieve），使用的判定是 n 与 q 都真 prime，不能用于任意 q 代prime。

r 固定，u 的各 prime≥N^ε0，
\[
 S(Nu)/S(N)=\prod_{p|u}(p-1)/(p-2)=1+o(1)
\]
一致于 u，不同于 B37 exact C_f 的 \((p-1)/(p(p-2))\) 只是这里已经有1/u。在 upper sieve sum 里 \(\sum W_f(u)S(Nu)/(uS)= (1+o(1))J_f\)，与 actual localized main constant C_f(N) **相同极限**。若再乘一个 prime b≤z，则 \(a=u b≤N^{\theta-\epsilon}z≤N^\theta\) 对充分大 N，b⊥Nu，one extra factor \(S(Nu b)/S(Nu)=(b-1)/(b-2)≤2\)（b=2 因 N偶、unit 原条件排除）。

## 3. 超大 small-prime part 的 power-log Rankin tail

定义 \({\rm rad}_z(P)=\prod_{p≤z,p|P}p\)。在 μ²(P)=1 的本问题它是真 small-prime part。取 \(s=1/\log z=C\ell/L>0\)，
\[
 \sum_{1≤P≤N}{\rm rad}_z(P)^s
    =\sum_{P≤N}\prod_{\substack{p≤z\\p|P}}(1+(p^s-1))
 \le N\prod_{p≤z}(1+(p^s-1)/p)\ll N .
\]
最后 absolute constant：0≤s logp≤1，凸性 \(e^x-1≤(e-1)x\) for x∈[0,1] ⇒ \(\sum(p^s-1)/p≤(e-1)(\log z)^{-1}\sum_{p≤z}\log p/p\ll1\)。这里是 **有 p^s−1** 的 exact Rankin 展开，不用较粗 \(\prod(1+p^s/p)\) 多出的 log 幂。

因此 bad 集合 \(\mathcal H=\{P:\ {\rm rad}_z(P)>N^{\epsilon/2}\}\) 数
\[
 \#\mathcal H\ll N\,\exp(-(\epsilon/2)sL)=N L^{-C\epsilon/2}.
\]
P prime n 的权可正放宽 Λ≤L。localized tuple kernel absolute ≤\(\|f\|_\infty L\tau(P)^2\)（每 u|P 数≤τ(P)，每 d|P/u 数≤τ(P)，weight W≤||f||）。于是 bad 全 weighted absolute
\[
 \ll_f L^2 (\#\mathcal H)^{1/2}
           \left(\sum_{P≤N}\tau(P)^4\right)^{1/2}
 \ll_f N L^{19/2-C\epsilon/4}.
\]
取 fixed C sufficiently large（依 ε）可任意 log 小。此 Cauchy 保留所有 tuple重计，**不按每个 u 或 b 单独付 log error**。z 的指数 \(1/(C\ell)\to0\)，仍远大于原 y 和所有 exp(L^ϑ) with ϑ<1。

实际 n proper prime powers 的数量 \(\ll\sqrt N L\)，\(\tau(P)^2=N^{o(1)}\)，乘 kernel 与 Λ≤L 的总量 \(N^{1/2+o(1)}\)，故 B37 主项同样在 n 真 prime 上成立；以下 true upper sieve 不混进这批 prime powers。

## 4. 至多一个 >z 的 prime 因子：正项显式排除

对 P squarefree、u 的全部 primes>N^ε0≫z，若 h=P/u 有 at most one prime >z，令 b=rad_z(h)≤rad_z(P)。已删 \(\mathcal H\)，所以 b≤N^{\epsilon/2}。h≥N^{1-\theta+\epsilon-o(1)}≫b，故必**恰有一个**大 prime q>z，h=bq；并
\[
 \log q=\log P-\log u-\log b
 \ge t+(1-\theta-\epsilon/2)L-O(\ell)>t .
\]
因此包含 q 的所有 divisors 都不贡献 F_t，不含者全部 d|b≤b≤e^{\epsilon L/2}<e^t，ramp 恰 affine：
\[
 F_t(h)=F_t(b)=\sum_{d|b}\mu(d)(t-\log d)
 =\begin{cases}
 t,&b=1,\\
 \log b,&b \text{ prime},\\
 0,&\omega(b)\ge2.
 \end{cases}\tag{3}
\]
这是 exact arithmetic cancellation，**不把 small composite b 的 contribution 用 τ(b) 粗上界**，也不用 parity assumption。q、b 与 u 无重叠，因 P squarefree。若 b=1 则 h=q 真 prime，若 b prime≤z 则 h 为一小一大 distinct primes。

b=1：按 §2 固定 u，q真 prime、n真 prime，退掉 original unmarked/rough only for positive upper bound；\(t\le2\epsilon L\) 与 (2) 给
\[
 \sum_{u,h=q\ {\rm prime}}\Lambda(n) W_f(u)F_t(h)
 \le 2C_0\epsilon NS\sum_u W_f(u)\frac{S(Nu)}{uS}
 = (2C_0\epsilon+o(1)) NS\,J_f .
\]
若 \(|I|/N\to\lambda_I>0\)（例1/3），预选 \(\epsilon>0\) 使 \(2C_0\epsilon<\lambda_I/4\)，并保留定义 compact exponent box 的可行性（θ−2ε>rε0）。然后再固定 f，J_f>0，不能在 N→∞ 时继续缩 f。

b≤z prime：固定 u,b⊥N，对 q 使用 (2) with a=ub（unit, a≤N^θ），kernel=log b。于是
\[
 \begin{split}
 \sum_{u,b\le z\ {\rm prime},q\ {\rm prime}}
       \Lambda(n) W_f(u) \log b
 &\le \frac{C_0 NS}{L}
         \sum_u\frac{W_f(u)S(Nu)}{uS}
         \sum_{b≤z}\frac{\log b}{b}\frac{b-1}{b-2}\\
 &\ll NS\,J_f\frac{\log z}{L}=o(NS\,J_f).
 \end{split}
\]
这里 b=2 不合法（N偶），和从 odd primes 开始；最大 q 的真实 scale N/(u b)≥N^{1-\theta-o}，所以 sieve常数没有因为 cofactor 缩短而爆掉。b composite≥2 primes 情况 (3) exactly0。不把 at-most-one-large 替换为 h prime 直接误删其他 cases。

从 B37 true total \(|I| S J_f+o(NS)\) 减去 bad set（绝对任意log小）和 (3) 的 at-most-one-large 全部可能，总扣除 ≤\((\lambda_I/4+o(1))NS J_f\)，留下≥\(\frac12 |I|SJ_f\)。即 (1) 证明完成。

## 5. 真实含至少两个超大 primes 的 abundance 与局限

(1) 是 signed F 的**真实正 aggregate**，所以至少这组 actual P,u 的 F 有非零正部分，并有固定主尺度下界。若只问满足 \(\omega_{>z}(h)\ge2\) 的真 primes n 数，定义 E 为实际 \(\mathcal W(I)\) 内 squarefree P 含至少一个 \(W_f(u)>0\) 的 tuple且该 h 有≥2 大 primes。用与 B37 相同 Cauchy，
\[
 c_f NS \le L\|f\|_\infty
 (\sum_{n\in E}\Lambda(n))^{1/2}
 (\sum_{P≤N}\Lambda(N-P)\tau(P)^4)^{1/2},
\]
后因子平方≤NL^{16}，得 weighted mass ≫N L^-18，除 Λ≤L 且已删 prime powers 得实际 n primes 数≫N L^-19。所有 p_i polynomial≥N^ε0≫z，h 的两个大 p 与 u 互异（P squarefree），故至少 r+2 个 distinct actual large primes。z 超任何原 exp(L^ϑ) band upper，是真 residual beyond small-mark examples 的较强存在结构。

限制：
* \(z=N^{1/(C\ell)}\) 的 exponent趋0，不是给定 δ>0 的 \(N^\delta\)。若 z=N^δ fixed，本 Rankin tail 仅 constant，不足以支付 L^{19/2} weighted divisor moments；不声称已做到两个 fixed polynomial cofactor factors。
* 这里是至少两个，不是恰两个；h 的 parity、其余 small factors、D1 sign 不由 (1) 确定。对于真 signed μ cofactor correlation 及 favorable center D1，B37/B36 的主尺度障碍仍在。
* 此 lower 不用 parity model，而且不需要外部 Chen at-most-two result。是否某个 ultra-rough parity model 同时满足 (1) 要另证；若满足，则它仍非 Goldbach-specific 强制条件。

## 6. 有限核验

[verify-B38.mjs](verify-B38.mjs)、[verification.json](verification.json)：实际 V8 exact integer ramp identity (3) 80 个 prime-cofactor、80 个 one-small-prime times large、720 个 composite-small-part cancellation，9910 个数值 convexity checks（不是 exact rational，实际 inequality 解析来自 convexity）。全部通过，无Lean。有限检查不代替真实 upper sieve、GRH/B37 或解析尾证明。
