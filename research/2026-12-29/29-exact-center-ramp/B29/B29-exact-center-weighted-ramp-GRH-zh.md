# B29：真实全锐核的精确纯 ramp 恒等式与 weighted exact-center 归约（GRH 下去标记）

2026-12-29｜接 [B26 全 marked/Cramér residual](../../26-full-marked-residual/B26/B26-full-marked-and-cramer-residual-GRH-zh.md)、[B28 全 near-cutoff 双筛](../../28-double-sieve-and-two-primes/B28/B28-double-sieve-ramp-and-two-primes-zh.md)，回到 [B6 真实 Huang–Li 双曲式](../../06-physical-and-hyperbolic/B-hyperbolic-residual/Huang-Li-hyperbolic-residual-zh.md)。本稿先证明一个**精确** all-r cancellation（不需要逐 q 的 affine asymptotic），再用两套合法 \(\alpha\) 截断和区间统一性，将真实 unmarked 的纯 ramp 移到**严格中心 \(\frac12\log P\)**，只在 prime-weighted 总和中而非逐 P。由此所有 odd \(\omega(P)\ge3\) 精确归零，\(\omega(P)=4\) 有 favorable sign，prime 本身给半 Goldbach 有利项，semiprime 给精确 min log 权，只需界剩余 even \(\omega(P)\ge6\) 的 positive centered ramp。条件性最终分界使用 B26 的 GRH；新 Euler/η-pair 恒等式、本节 short-step 和中心对称性是无条件。**不证明该最后的单侧上界，不宣布 Goldbach。**

## 1. 真实 pure ramp 的两个精确来源

令 N 偶，\(L=\log N,\ell=\log L,\ P=N-n\)。对 \(\alpha=\sqrt N/L^D\)（D 足够大的固定常数）定义
\[
 G_\alpha(P)=\sum_{\substack{d|P\\(d,N)=1}}\mu(d)\left(\log\frac{P}{\alpha d}\right)_+.
 \tag{1}
\]
unit P 时无 gcd 限制。对任意 \(I\subset[1,N-1]\) 的原 B6 剩余 \(\mathcal E_\alpha(I)\)（内层 n∈I），保留严格条件 \(k<P/\alpha\) 的 step：
\[
 U_\alpha(I)=\sum_{\substack{n\in I}}\Lambda(n)\mu(P)
 \sum_{\substack{k<P/\alpha\\(k,N)=1}}\mu(k)
       \left(1_{k|P}-1/\phi(k)\right).
\]
将 \(\log(k/P)=-\log(P/(\alpha k))-\log\alpha\)，带 log ramp 的端点恰0，得到纯代数恒等式
\[
 \boxed{\mathcal E_\alpha(I)=
 -\sum_{n\in I}\Lambda(n)\mu(P)\{G_\alpha(P)-T_N(P/\alpha)\}
 -\log\alpha\,U_\alpha(I).}\tag{2}
\]
不能把 strict k<P/α 的 step 误成 ≤；只有 ramp 权使端点不变。

### 1.1 从原全部 r kernel 精确 q,e cancellation

还可直接在 B9 的真实 primitive conductor kernel（统一单位局部类）中看到同一 pure ramp，不需 B28 近 r 的 triangular asymptotic。令 \(K=\lfloor N/\alpha\rfloor\)，\(b(r)=\mathfrak S(rN)/\mathfrak S(N)=\prod_{p|r}(p-1)/(p-2)\) 对 squarefree r⊥N。原式包含全部 r 的（未常数替换） kernel
\[
 \mathcal K_{\rm exact}^{(1)}(P)=
 \sum_{\substack{r\le K,\mu^2(r)=1\\(r,N)=1}}
 \frac{f_r(P)}{b(r)} T_{rN}(P/(r\alpha)).
\]
包括 r=1。逐 p 有 \(f_p(P)/b(p)=1/(p-1)-1_{p|P}\)，故展开 r=dq：
\[
 \mathcal K_{\rm exact}^{(1)}(P)=
 \sum_{\substack{d|P,\mu^2(d)=1\\(d,N)=1}}\mu(d)
 \sum_{\substack{q,e\ge1,\mu^2(q)=\mu^2(e)=1\\(q,e)=1,\ (qe,dN)=1\\dq\le K}}
 \frac{\mu(e)}{\phi(q)\phi(e)}
       \left(\log\frac{P}{dqe\alpha}\right)_+ .
\]
当 ramp 非零，\(dqe<P/\alpha\le(N-1)/\alpha<K+1\)，因此 dq≤K 自动；端点为零无影响。令 v=qe，则 v squarefree，与 dN 互素。对于每个 v，其任意 divisor e 决定 q=v/e，完全满足原 gcd 条件且 \(\phi(q)\phi(e)=\phi(v)\)。故内层因子
\(\phi(v)^{-1}\sum_{e|v}\mu(e)=1_{v=1}\)。**精确全部消去**：
\[
 \boxed{\mathcal K_{\rm exact}^{(1)}(P)=G_\alpha(P),\quad
 \mathcal K_{\rm exact}^{(>1)}(P)=G_\alpha(P)-T_N(P/\alpha).} \tag{3}
\]
没有固定 \(\omega(r)\) 限制、没有漏 r=1，后者正是应减去的 \(T_N\)（不是尚未证明的常数）。这是纯 finite sum 恒等式，不需 Mellin 渐近。它只有在真实单位局部类公式可用时才代表原字符 kernel；首端 n 非单位修正如 B26（prime n>K 自动单位 r；n≤K 与 proper prime powers 及 P 非单位 N 均 negligible 按 kernel 绝对展开 bound \(\tau(P)L^{O(1)}\)）。因此不会忽略真实角色零值。

## 2. 对所有中央子区间统一的 step 小量与 E invariance

取固定足够大 C 的 polylog 中央域 n,P≥\(N/L^C\)。\((n,N)=1\iff(P,N)=1\)；非单位 \(\Lambda(n)\) 权总 \(O(L^2)\)，乘 \(\tau(P)+\sum_{k≤K}1/\phi(k)\le N^{o(1)}\) 和 log 因子均 negligible。P=1 的单点另行 O(L^C)。

**Lemma：** 对每个固定需要的 A，选择 D 足够大（同 B6 的 close to \(\sqrt N\) BV 调参），在每一个中央子区间 I 一致 \(\ U_\alpha(I)\ll_A N L^{-A}\)。

证明：unit P>1 时 \(\mu(P)\sum_{k|P,k<P/\alpha}\mu(k)=\mu^2(P)\sum_{d|P,d>\alpha}\mu(d)=-\mu^2(P)\sum_{d|P,d\le\alpha}\mu(d)\)。故 U 的非 principal 项是“无 log 权的短 squarefree divisor sum”负号；principal 项是 \(-\sum_{n\in I}\Lambda(n)\mu(P) S_N^{<}(P/\alpha)\)。后者由 B9 theorem1 一致 \(O_A(NL^{-A})\)，因为中央 \(P/\alpha\gg \sqrt N L^{D-C}\) 远过 B9 的 \(e^{C_A\ell^2/\log\ell}\) 阈值，strict 与 ≤ 差至多 \(1/\phi(P/\alpha)\)（整数等号）幂小。

对 short sum 无 log 版本逐式复用 B6 §2 的普通 BV：
- \(\mu^2(P)=\sum_{j^2|P}\mu(j)\)，截 j≤B_s=L^b（b 大固定）。tail \(\sum_n L\sum_{j>B_s,j²|P}\tau(P)\ll N L^2\sum_{j>B_s}\tau(j^2)/j^2\ll N L^2 B_s^{-1/2}\)，故任意 log 小。
- 模 \(q=[j^2,d]\le\alpha B_s^2\)，同 q 的 squarefree j,d 表示≤τ(q)。unit P 保证所有 mod q⊥N（其余已删非单位 powers）。用 BV 的最大前缀对两个端点作差，误差 E_q 同样有 $\sum |E_q|\ll N L^{-B_0}$、平凡 \(|E_q|\ll N L/q\)。Cauchy 与 \(\sum_{q≤N}\tau(q)^2/q\ll L^4\)，带 τ 误差≤\(N L^{(5-B_0)/2}\)，选 D≥\(2b+C_{\rm BV}(B_0)+1\)。
- 主项为 \(|I| A(N)\sum_{d\le\alpha,(d,N)=1}\mu(d)g_N(d)/\phi(d)\)，与 B6 §2 同一 Euler j-sum（j tail 的绝对估少一个 log 因子，任意 log 小）。证明该无 log d-sum 小：设 \(a_p=g_N(p)/\phi(p)=(p-1)/(p^2-p-1)\)（p∤N）。Euler factor \(\prod_{p\nmid N}(1-a_p p^{-s})=\zeta(1+s)^{-1}H(s)\)。对 p∤N，
\(h(p^j)=p^{-j}-a_p p^{-(j-1)}=-p^{-(j-1)}/[p(p^2-p-1)]\)，因为 \(a_p-1/p=1/[p(p^2-p-1)]\)；p|N 则 \(h(p^j)=p^{-j}\)。完全同 B9 的 absolute moment with \(\sigma=\log\ell/(2\ell)\)，\(\sum |h(v)|v^\sigma=\exp(o(\ell))\)。与 \(\mu(m)/m\) 卷积，在 v≤√α 用经典 VK/PNT Mertens 前缀 \(\sum_{m≤\alpha/v}\mu(m)/m\ll_A L^{-A}\)（因 \(\alpha/v\ge\sqrt\alpha\) 是 N 固定正幂），其余 v>√α Rankin 任意 log 小。\(A(N)\) bounded，得到该无 log sum small，uniform I。
故 lemma 成立。B26 不需要对近整数 P/α 的 discontinuous step 做近似分离；这里严格补除数恒等式和 BV 已控制该 weighted step。

于是 (2) 在中央给
\[
 \mathcal E_\alpha(I)=
 -\sum_{n\in I,(P,N)=1}\Lambda(n)\mu(P)[G_\alpha(P)-\mathfrak S(N)]
 +O_A(NL^{-A}),\tag{4}
\]
B9 \(T_N(P/\alpha)=\mathfrak S(N)+O_A(L^{-A})\)。原 B6 的主项–余项公式同样**统一每个 I**：
\[
 G_\Lambda(I)=|I|\mathfrak S(N)-\mathfrak S(N)\sum_{n\in I}\Lambda(n)\mu(P)
              +\mathcal E_\alpha(I)+O_A(NL^{-A}). \tag{5}
\]
这里 \(G_\Lambda(I)=\sum_{n\in I}\Lambda(n)\Lambda(P)\)，|I| 可用整数长度或实际区间长度（差 O(1)），短 log-weight S1 的原证明用同 BV prefix 差，tail 与 Euler coefficient 不变；proper prime powers 全域可忽略；long principal step/triangular 核逐 P 中央均匀（B6 proof 或 B9 theorem1）。因此**同一个 I**、任意两套 sufficiently-large 固定 \(D_1\ne D_2\)，
\[
 \mathcal E_{\alpha_1}(I)-\mathcal E_{\alpha_2}(I)=O_A(NL^{-A}),\quad
 \alpha_i=\sqrt N/L^{D_i}. \tag{6}
\]
这是来自原 Goldbach divisor identity 的真实 invariant，不是把两个任意 cutoff 默认相等。

## 3. 用 B26 在共同 marked 定义下得到纯 unmarked ramp

B26 的 actual coefficient K_L+K_H 中 low 把 J 以 \(\mathfrak S(rN)\) 替换（因 R=√N \(e^{-C_A\ell^2/\log\ell}\)）；在本文中央逐 r≤R 一致 \(J_{r,N}(P)=\mathfrak S(rN)+O_A(L^{-A})\)，取 C_A 充分大因 \(P/(r\alpha)\ge e^{C_A\ell^2/\log\ell}L^{D-C}\)，仍满足 B9 threshold。原 \(\sum|f_r(P)|/b(r)\le \sum|f_r(P)|\ll\tau(P)L\)（逐 local Euler majorant，B26 (3)）乘 \(\Lambda\) sum \(O(NL^{O(1)})\)，故在 prime-weighted 总和内替换误差任意 log 小，对任意物理 subset 都可用绝对计。

B26 的 marked/Cramér 全 kernel comparison 对任意中央子区间 I 一致（B20 本身允许任意 interval，B23 扩到 polylog 中央区；B26 的 d/q/e cutoff 在 P 物理范围 unchanged，Cramer 模型的 μ 区间和与 ramp Abel 亦统一）。选择**同一**标准 bands、K0、w 用于 \(\alpha_1,\alpha_2\)：D1,D2 固定均满足上述 BV要求；B26 的 list K0、cap、常数可用两套 proof 的最大固定要求，B16 moment 允许足够大的 K0 及随后调 f，B17/20 同，w=L^{B_*} 选大。不能对两不同 marked subsets 做差。以下所有 unmarked 的 \(\varpi(P)<K_0\) 是完全相同的 physical subset。

由 B26 (4)、(3) 的全 r exact convolution、上述 low replacement error，在任何中央 I
\[
 \mathcal E_\alpha(I)=-
 \sum_{\substack{n\in I,(P,N)=1\\\varpi(P)<K_0}}\Lambda(n)\mu(P)
                  [G_\alpha(P)-T_N(P/\alpha)]
 +O_A(NL^{-A}).
\]
B9 的 T_N≈S(N)，再由 B21 的 unmarked 正质量≤\(N L^{-\gamma}\)（对中央/全 n 真 prime+proper powers 都成立），最后
\[
 \mathcal E_\alpha(I)=-
 \sum_{\substack{n\in I,(P,N)=1\\\varpi(P)<K_0}}\Lambda(n)\mu(P)G_\alpha(P)
 +O(N\mathfrak S(N)L^{-\gamma'}),\tag{7}
\]
一些固定 \(\gamma'>0\)（或更强日志误差）。常数 S(N) 项在 α 差分时甚至精确取消；末式已吸收。此步得到 whole unmarked pure ramp，较 B28 affine+high step 简洁。

## 4. 两个 α + interval invariance ⇒ weighted exact center

对 squarefree unit \(P>1\)，定义
\[
 t_P=\tfrac12\log P,\quad
 R_{\mathrm{mid}}(P)=\sum_{d|P}\mu(d)(t_P-\log d)_+,
 \quad S_{\mathrm{mid}}(P)=\sum_{d|P,d\le\sqrt P}\mu(d).
\]
P≠1 squarefree 故 \(\sqrt P\) 不是整数，无端点模糊。真实 \(G_{\alpha_i}(P)\) 在 \(t_P+\Delta_i(P)\) 处，其中
\(\Delta_i(P)=D_i\ell+\tfrac12\log(P/N)\)，中央 \(|\Delta_i(P)|\ll\ell\)、variation O(ℓ)，\(\Delta_1-\Delta_2=(D_1-D_2)\ell\) 与 P 无关。逐 d 的 piecewise linear 函数给
\[
 G_{\alpha_i}(P)=R_{\mathrm{mid}}(P)+\Delta_i(P)S_{\mathrm{mid}}(P)+\epsilon_i(P),\quad
 |\epsilon_i(P)|\le |\Delta_i(P)|\#\{d|P:|\log d-t_P|\le|\Delta_i(P)|\}.
\]
**这不是点态声称 \(\epsilon=0\)**。由于中央 \(t_P=\frac12 L+O(\ell)\)，这些 divisor 全落于固定 \([\sqrt N L^{-C_4},\sqrt N L^{C_4}]\)（适当固定 C4 依 C,D1,D2）。均长 \(N^{1/2+o(1)}\)，harmonic window O(ℓ)。在 unmarked unit P 上，用 B28 §2–3 的两 factor banned-band double sieve（d 与 h=P/d 都避开共用 missing-band Π，d harmonic by Selberg upper sieve，h 真实 reflected prime upper-sieve 含 \(\phi(d)\)），得到整个该 window 的
\(\Lambda\)-weighted divisor count \(\ll N L^{-2\delta+o(1)}\)，absolute error乘 O(ℓ) 后 \(\ll N L^{-\delta}\) 对固定 \(\delta>0\)（polylog 中央 prime powers negligible，C 可固定大）。

将两个 α 的 (7) 作差，再由 (6)，故对于任何中央 interval I，
\[
 (D_1-D_2)\ell
 \sum_{\substack{n\in I,(P,N)=1\\\varpi(P)<K_0}}\Lambda(n)\mu(P)S_{\mathrm{mid}}(P)
 \ll N\mathfrak S(N)L^{-\gamma'}+N L^{-\delta}.
\]
取固定 \(\eta_0<\min(\gamma',\delta)\)，得到真实 weighted step prefix 估计 \(\ll N\mathfrak S(N)L^{-\eta_0}/\ell\)。I 的任意端点一致性是关键；只知全区间总和不足以移除 P-dependent Δ。对 Δ_i(P) 的 total variation 和 endpoint sup O(ℓ) 用 Abel，故
\(\sum_{\mathrm{unmarked,unit}}\Lambda\mu(P)\Delta_i(P)S_\mathrm{mid}(P)=O(N\mathfrak S(N)L^{-\eta_0})\)。
代回 (7) 即统一
\[
 \boxed{\mathcal E_\alpha(N)=-
 \sum_{\substack{n<N,\ (P,N)=1\\\varpi(P)<K_0}}
       \Lambda(n)\mu(P)R_{\mathrm{mid}}(P)+o(N\mathfrak S(N)).}\tag{8}
\]
去 polylog 外端时 true \(\mathcal E\) kernel 的 absolute bound \(\tau(P)L^{O(1)}\)（(2) 直接或 B26），center ramp ≤\(L\tau(P)\)，weighted endpoint Cauchy 按 B26；C 固定充分大可任意 log 小。µ(P)=0 非平方自由权本来消失，P=1 单项 negligible。
(8) 是**真实全 unmarked physical domain 的 prime-weighted exact-center 归约**，并非对每个 P 的点态 equality，也未对该域内任意额外 signed subset 证明 step 消去（B28/B27 的更细按原 kernel 的 sector 删除，不自动等价在 center expression 的逐 sector 删除）。 

## 5. 中心对称性给新的单侧困难：只有 semiprime 与 even ≥6 的 positive ramp

B25 的几何结论对 R_mid 精确有效。令 P squarefree、\(k=\omega(P)\)，令 p_i 为其 primes。\(R_{\mathrm{mid}}(P)=\mathcal R_k(\log p_i)\)，对 \(d\leftrightarrow P/d\)：
- k≥3 奇数：\(\mu(P/d)=-\mu(d)\)，两相对中心的线性值也反号，半区的 signed ramp 两份相同；全线性 sum=0（k≥2），故 R_mid=0。**这包括所有 odd k growth，无 fixed k 限制。**
- k=1, P prime：R_mid=\(\frac12\log P>0\)，µ=-1，原 −Λµ R_mid 正好是 \(+\frac12\Lambda(n)\log P\)。prime P 的 bands≤1<K0，皆在 unmarked。prime powers P 的 GΛ mass 及非单位例外幂小，故该有利项为 \(+\frac12\,G_\Lambda(N)+o(NS)\)（实际真 prime部分精确 half；不假设 GΛ 已正）。
- k=2, \(P=pq,p<q\)：R_mid=\(\log p\)，µ=+1，原贡献 \(-\Lambda(n)\log p\)。所有 semiprime P unmarked（K0≥3）。令 
\[
 \mathcal Q_{\mathrm{mid}}(N)=
 \sum_{\substack{P=pq<N,\,p<q,\,p,q\ {\rm prime}\\(P,N)=1}}\Lambda(N-P)\log p\ge0.
\]
B27 的 true \(\mathcal Q\) 加权 \((p-2)/(p-1)\log p\) 与此相差 \(\sum \Lambda(n)\log p/(p-1)\ll NS/L\)（固定 p 的 uniform two-line sieve、\(\sum_{p≥3} b(p)\log p/[p(p-1)]<∞\)）。所以本精确 center sector 与 B27 的已证识别相容。
- k=4：B25 给 \(\mathcal R_4\le0\)（对称 interval convolution 二阶导在0非正），µ=+1，故 **全该层有利**（−Λµ R_mid≥0）。也可写成两个对称非增梯形 convolution 的二阶导等于 \(-\int V'U'\le0\)，不靠有限实验。
- 偶 k≥6：µ=+1，但 R_mid 可正可负；B25 的 k=6 双符号反例即其内在障碍。只有 \(R_\mathrm{mid}>0\) 部分给负 E；其余可在下界删（不声称小）。

于是定义
\[
 \mathcal V(N)=
 \sum_{\substack{n<N,\,(P,N)=1,\ \mu^2(P)=1,\ \varpi(P)<K_0\\
             \omega(P)\ {\rm even}\ge6}}
       \Lambda(n)\big(R_\mathrm{mid}(P)\big)_+\ge0 .
\]
由 (8) 得**真正单边** \(\mathcal E_\alpha(N)\ge\frac12 G_\Lambda(N)-\mathcal Q_\mathrm{mid}(N)-\mathcal V(N)-o(NS)\)，其中 \(NS=N\mathfrak S(N)\)。再用 (5) 全区及 B23 的 GRH \(L_\mu\ll N L^{-\gamma}\)，得到
\[
 \boxed{\tfrac12 G_\Lambda(N)\ \ge\
 N\mathfrak S(N)-\mathcal Q_\mathrm{mid}(N)-\mathcal V(N)-o(N\mathfrak S(N)).}\tag{9}
\]
这将原全复合导子的 many-prime 难题，转为真实 prime-weighted物理 P 中 **semiprime 和 even ≥6 positive centered ramp 的单边预算**。若能证 \(\mathcal Q_\mathrm{mid}+\mathcal V\le(1-\eta)NS\) 固定 \(\eta>0\) 对所有大偶数，便在 GRH 下推进 Goldbach；当前**未证此预算**。B27 的 \(\log2 NS\) 只是 \(\mathcal Q\) 的 HL heuristic，不将其当严格值，更未知 \(\mathcal V\) 的正确大小。B28 的已删双小 prime sector 可用于原 kernel 的其它下界，但 (8) 的 center移除仅在全共同 unmarked 上证成，不能未核验就将该 sector 从 \(\mathcal V\) 逐点移走。

## 6. 复验与证据边界

[verify-B29.mjs](verify-B29.mjs)、[verification.json](verification.json) 实际 V8 检验：453组真实 all-r kernel 的有限 q,e cancellation 与 pure ramp 浮点容差、453组 strict-step complement identity、453组 center linearization 误差 support、305个 integer μ divisor cancellation、另外实际 odd squarefree P 的3组中心零和与 k4 两组 favorable。均通过。分析 proof 重在 BV 一致区间、真实 GRH B26 comparison、double sieve near 除数及两 cutoff 差分；无 Lean 编译、不以有限计算替代证明。
