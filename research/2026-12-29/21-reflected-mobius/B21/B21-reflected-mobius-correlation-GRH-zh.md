# B21：解除固定 band 放大并控制真实反射 \(\Lambda\)–\(\mu\) 相关（GRH）

2026-12-29｜接 [B20 真实反射的 amplified prime–Cramér 比较](../../20-reflected-prime-cramer/B20/B20-reflected-amplified-prime-cramer-GRH-zh.md)。本稿针对真正指定的 f=μ，取标准 start \(w_1=L^\kappa\) 和 polylogarithmic w，证明一个点态（所有目标 N 逐个）的条件性反射相关估计。未声明全乘性 f 的最佳误差、优先权或 Goldbach。原工具的 GRH 条件（全部 Dirichlet L）保留。

**结论。** 令
\[
 L_\mu(N)=\sum_{1\le n<N}\Lambda(n)\mu(N-n).
\]
则在上述 GRH 条件下 \(L_\mu(N)=o(N)\)。更具体地，对任意固定 \(0<c_0<1/2\)，中心区间 \(I\subset[c_0N,(1-c_0)N]\) 的相关和有统一的对数节约
\[
 \left|\sum_{n\in I}\Lambda(n)\mu(N-n)\right| \ll_{c_0} N(\log N)^{-\gamma}
 \tag{1}
\]
某固定 \(\gamma>0\)；不声称本估计自动有 \(N/\log N\) 的绝对精度。证明以下分三步。

## 1. 真实标记部分：B20 精确装回

记 \(X=N,\ L=\log X,\ P=N-n\)，先限 \((n,N)=1\) 即 \((P,N)=1\)。用 Hughes [arXiv:2612.15815v1](https://arxiv.org/pdf/2612.15815v1) §2 的同一 bands：标准 start \(w_1=L^\kappa\)、\(w_{i+1}=8c w_i,\ c w_{N_*}\le L^\vartheta\)，删去所有 p|N 的 band primes（B16 证明其合法）。令 \(f=e^{L^\kappa}\) 和每 band \(\mathcal P_i\)；\(0<\kappa<\vartheta,\ 2\vartheta+3\kappa<1\)。总 band 数
\[
 N_*=\frac{(\vartheta-\kappa)\log L}{\log(8c)}+O_c(1),\quad
 \sum_i\sum_{p\in\mathcal P_i}1/p=\gamma_0\log L+O_c(1),\quad
 \gamma_0=(\vartheta-\kappa)\frac{\log c}{\log(8c)}>0 .
\]
Mertens 每 band mass \(\log c+O(1/w_i)\)，误差 geometric 求和有界；删 primes p|N 的总 harmonic mass ≤\(O(L/f)=o(1)\)，故该式仍统一。固定 K0 为 B20 所需的放大层数。对每个 P，\(\omega_i(P)=\#\{p\in\mathcal P_i:p|P\}\)，\(\varpi(P)=\#\{i:\omega_i(P)\ge1\}\)。说至少 K0 个 bands 被标记。

对每个 K0-subset T，设 \(T^-=\{j<\max T:j\notin T\}\)、
\[
 \mathcal F_T(P)=\prod_{i\in T}1_{\omega_i(P)\ge1}\prod_{j\in T^-}1_{\omega_j(P)=0},
 \qquad\rho_T(h)=\prod_{i\in T}(1+\omega_i(h))^{-1}\prod_{j\in T^-}1_{\omega_j(h)=0}.
\]
原 Lemma14 是纯组合恒等式，删 p|N 不影响：\(\sum_T\mathcal F_T(P)=1_{\varpi(P)\ge K_0}\)，若被选 bands 的素数均未平方整除 P，则 \(\mathcal F_T(P)=\sum_{a|P,a\in\mathcal A_T}\rho_T(P/a)\)；任意 P 后者≤1。理由：每个本 band \(\omega_i(P)\) 个选法，选其一且只出现一次时 \(1+\omega_i(P/a)=\omega_i(P)\)，若重复则 denominator 更大；exclusion bands 与选中 primes 不交。

若无任何 band prime 的平方整除 P，则 \((a,P/a)=1\)，\(\mu(P)=\mu(a)\mu(P/a)\)（若其余素因子重复，两边同为0）。所以
\[
 \mu(P)\mathcal F_T(P)=
 \sum_{a h=P,a\in\mathcal A_T}\mu(a)\mu(h)\rho_T(h).
\]
这是 B20 所需的乘性 \(\xi(a)=\mu(a)\)、有界 \(\gamma(h)=\mu(h)\rho_T(h)\)。坏平方因素的 P 数至多
\(\sum_{p\in\cup_i\mathcal P_i}(X/p^2+1)\ll X/f+X^{o(1)}\)，因为 band primes ≤\(e^{L^\vartheta}=X^{o(1)}\)；\(|\Lambda(n)|\le L,\ \Lambda_w(n)\le c_w\) 取 \(w=L^{B_*}\)（B20 允许，\(c_w\ll\log L\)，且 w≪f）。即使每 T 付一个该误差，总 \( \binom{N_*}{K_0}=(\log L)^{O(K_0)}\) 倍仍小于 \(X L^{-D}\) 任意固定 D。于是对固定预给 D，B20 (1) 加总所有 T 得
\[
 \sum_{\substack{n\in I,(n,N)=1}}
 (\Lambda(n)-\Lambda_w(n))\mu(P)1_{\varpi(P)\ge K_0}
 \ll_{D,c_0} X L^{-D}. \tag{2}
\]
这是 marked discrepancy，尚不是未标记全和。

## 2. 少标记配置的绝对质量（真实 reflected prime，不假设随机标记）

若 \(\varpi(P)<K_0\)，则 P 避开 \(\Pi_{T'}=\prod_{i\notin T'}\prod_{p\in\mathcal P_i}p\) 的所有 prime，其中 \(|T'|<K_0\) 的选择数 \((\log L)^{O(K_0)}\)。对任一该集
\[
 H=\sum_{p|\Pi_{T'}}1/(p-1)=\gamma_0\log L+O_{K_0}(1),\qquad
 \prod_{p|\Pi_{T'}}(1-1/(p-1))\ll_{K_0} L^{-\gamma_0}.
\]
因为所有 p>f，大于2；去掉<Ｋ0 个 bands 损失 O(K0) harmonic mass。

采用 Bonferroni 高偶阶 \(m=2\lceil C_1\log L\rceil\)：
\[
 1_{(P,\Pi)=1}\le \sum_{\substack{d|(P,\Pi)\\\omega(d)\le m}}\mu(d).
\]
这是点态 inclusion-exclusion 上界，不能将有号 μ(P) 直接因此删除；这里仅估绝对质量。任意所用 d≤\(\exp(O(m L^\vartheta))=X^{o(1)}\)，均 \((d,N)=1\)，因此原真实 prime 的事件 \(d\mid P\) 等价于 \(n\equiv N\bmod d\) 的**约化剩余类**。用经典 Bombieri–Vinogradov（任意固定对数精度，最大化约化类和端点；亦为 Hughes Theorem3 的原 unmarked 步骤）在这些 d 上求和：
\[
 \sum_{n\in I}\Lambda(n)1_{(P,\Pi)=1}
 \le |I|\sum_{\substack{d|\Pi\\\omega(d)\le m}}\frac{\mu(d)}{\varphi(d)}
     +O_A(X L^{-A}).
\]
截断主项与完整 Euler product 的偏差 ≤\(H^{m+1}/(m+1)!\le(eH/(m+1))^{m+1}\)，取充分大 C1 得任意固定 log saving。所用 BV 模数全在 \(X^{o(1)}\) 远低于 BV 的 \(\sqrt X/L^B\)，和 N 的变化无冲突。unit 条件可在上界中直接删除（\(\Lambda\ge0\)）。所以单一配置质量 \(\ll XL^{-\gamma_0}\)。
对 \(\Lambda_w\) 的绝对质量可更直接：\(\Lambda_w(n)\le c_w\ll\log L\)，普通整数对每个 \(d|P\) 数 \(|I|/d+O(1)\)，沿用上面 Bonferroni，H 换 \(\sum 1/p\)。所用 d 的数 ≤\(X^{o(1)}\)，总整数误差幂小，完整主项 \(\ll XL^{-\gamma_0}\)。故少标记的真 prime + Cramer 绝对总质量
\[
 \sum_{n\in I}(\Lambda(n)+\Lambda_w(n))1_{\varpi(P)<K_0}
 \ll X L^{-\gamma_0}(\log L)^{O(K_0)+1}
 \ll X L^{-\gamma_0/2}. \tag{3}
\]
这是真实 prime 的 upper sieve 和实际 marked definition，不把 μ 平均的未知符号藏入随机性。取 \(\gamma=\gamma_0/2>0\)。

由 (2),(3) 已有全单位 discrepancy：
\[
 \sum_{\substack{n\in I\\(n,N)=1}}(\Lambda(n)-\Lambda_w(n))\mu(P)
 \ll X L^{-\gamma}.
 \tag{4}
\]
这里只对 f=μ 写式，不宣称任意 divisor-bounded f 同误差。

## 3. 全 Cramér signed 模型直接抵消（不需要再把 marked Cramér 的角色逐项展开）

在单位支撑精确
\(\Lambda_w(n)=c_w\sum_{e|n,e|\Pi_w}\mu(e)\),
\(\Pi_w=\prod_{p\le w,p\nmid N}p\)。截到 e≤\(E=X^{1/100}\) 丢掉项仅在 n 含 \(s_w(n)>E\) 的 w-smooth part，Rankin 如 B20 §3 且 \(|\mu(P)|\le1\) 即总绝对误差 \(X L^{-D}\) 任意固定 D（对截尾项的 divisor multiplicity 用相同 Cauchy，亦可直接求 \(\sum_{e>E,e|\Pi_w}X/e\) 因 e≤X 才可能整除）。
对每个 e≤E，n≡0(e) 等价 P≡N(e)，e⊥N，故
\[
 \sum_{\substack{P\in N-I,\ P\equiv N\pmod e\\(P,N)=1}}\mu(P)
 =\frac1{\phi(e)}\sum_{\chi\bmod e}\bar\chi(N)
       \sum_{P\in N-I}\mu(P)\chi(P)\chi_{0,N}(P).
\]
\(\chi_{0,N}\) 是 mod N 的主角色，\(\chi\chi_{0,N}\) 是模 eN 的（可能 imprimitive）角色，精确吸收单位限制；除法的归一化仍只有 \(\phi(e)\)，不需展开 \(\phi(N)\) 个类。\(\,eN\le X^{1.01}\)。用 B17 §4.1 的 GRH uniform reciprocal bound \(1/L(\sigma+it,\chi)\ll_{\epsilon,\sigma}(q(2+|t|))^\epsilon,\ \sigma>1/2\) 于截断 Perron 的 \(\sigma=3/4,T=X^5\)，对每个 χ 的 μ 区间和 \(\ll X^{4/5}\)（任选足够小固定 ε，半整数端点的截断误差幂小；完全同 B17 §4.2，conductors 更一般仍 fixed polynomial）。角色归一化平均保持该界。故所有 e 的和乘 \(c_w=O(\log L)\) 至多 \(X^{.81+o(1)}\)，得到
\[
 \sum_{\substack{n\in I\\(n,N)=1}}\Lambda_w(n)\mu(N-n)
 \ll_D X L^{-D}\qquad(D\text{ 任意固定}).\tag{5}
\]
这直接解决全 Cramer 模型的签名；没有把 marked 与 unmarked 权的相消误认为正性，也不假设 Cramer 内的 μ 与局部筛独立。结合同样得到 marked Cramer 部分 \(O(X L^{-\gamma})\)（用全和减去已估绝对少 mark 的部分），无需更复杂的 Selberg–Delange marked 推导。

(4)+(5) 证中心区单位 (1)。试图去掉 \((n,N)=1\) 的非单位 n：若 \(\Lambda(n)\ne0\) 必为 \(p^j,\ p|N\)，总 \( \sum_{p|N}\sum_{j≤\log N/\log p}\log p\le\omega(N)\log N=O(L^2)\)，乘 μ≤1 可忽略。最后去中心区，对任意固定 c0>0，两端 \(\sum_{n<c_0N}\Lambda(n)+\sum_{n>(1-c_0)N,n<N}\Lambda(n)\le(2c_0+o(1))N\)，由 PNT。令 N→∞ 后 c0→0，得到 \(L_\mu(N)=o(N)\)（对整数 N 逐个，不是例外集结果）。本稿不宣称 quantitative 全区的任意 log exponent，因为中心参数固定。

## 4. 与真正 B10 的区别和下一步

[B10 §4](../../10-resonance-and-bilinear/B10/B10-parity-window-zh.md) 的实际 balanced prime-conductor 层包含
\[
 M_0=-\sum_{r\sim\sqrt N/L^B\ {\rm prime}}
 \sum_{n\in[N/3,2N/3],\,n\equiv N(r)}\Lambda(n)\mu(N-n),
\]
（真实 primorial 下 r⊥N、μ 自动删除 r²|P），及带 bounded log(j/J) 的 \(M_1\)。该层临界量是 \(N/(L\log L)\)，因为 \(E_{\rm sub}=-\ell H_0M_0-\rho_0M_1+O(N/(L\ell))\)。只知道本稿全局 \(L_\mu=o(N)\) 或中心 \(N L^{-\gamma}\) 并不能控制高 conductor A.P. 加权和，更不能把消去全局均值当成 EHμ。须对实际 r-marker 和少 mark 质量保留额外 1/L；有一条候选可用不需要 EHμ：\(A_R(P)=\sum_{r\sim R,r|P}1\) bounded≤2 且 r 远大于 bands，故 A_R(ah)=A_R(h) 可直接放进 γ，少 mark 按每固定 r 的 j-sieve 重做，模型按 r 及小模 e 的 µ 角色和逐项估。它需要另作 B22 的完整 proof，不能从本稿直接替换临界点态余项，更不等同全 \(E_\alpha\)。

## 5. 有限核验与出处

[verify-B21.mjs](verify-B21.mjs)、[verification.json](verification.json) 记录实际运行。70,000组 band amplifier 有界权核验，9207个无 band square 样本的 μ-marked 恒等式（5793个需单列 exceptional 样本），482组整数 Bonferroni 点态上下界，3656个反射非单位样本检查，全部通过。代数测试中的小 band 归一权以浮点容差1e−10核验；Bonferroni 用 BigInt；非证明渐近或 GRH。未运行 Lean。

出处：Hughes [v1](https://arxiv.org/pdf/2612.15815v1) p.7 bands and Lemma14、p.9 unmarked mass 与 BV 截断；B17 §4.1 大模 GRH reciprocal 自足证明；B20 amplified 真实反射比较。未将 fixed shift 的最终 Theorem3 直接用于 N−n。
