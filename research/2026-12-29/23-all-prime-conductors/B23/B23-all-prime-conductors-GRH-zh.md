# B23：全部素数原始导子的真实贡献 \(o(N\mathfrak S(N))\)（GRH）

2026-12-29｜接 [B9 原始导子抽取](../../09-high-frequency-and-transition/B9-transition/B9-transition-zh.md) 与 [B20](../../20-reflected-prime-cramer/B20/B20-reflected-amplified-prime-cramer-GRH-zh.md)、[B21](../../21-reflected-mobius/B21/B21-reflected-mobius-correlation-GRH-zh.md)、[B22 真实尖层](../../22-balanced-prime-conductor/B22/B22-actual-B10-layer-GRH-zh.md)。本稿把新的反射加性 marker 控制接回原 B9 的**全部 prime 原始导子子和**；不再限 primorial，也不只限 r≈√N/L^B 的具体一个 dyadic r 层。目标精度统一为 \(o(N\mathfrak S(N))\)，不宣称整个 prime-conductor 部分都达到 B22 更强的 \(o(N/L)\)。GRH 条件保留（全 Dirichlet L），不宣称证明 Goldbach、整个 \(\mathcal E_\alpha\) 或原始复合导子和。

## 1. 结论和真实导子式

令 N 为任意趋大的偶数，\(L=\log N,\ell=\log L,\ \alpha_*=\sqrt N/L^D\) 且 B9 的 \(R_{\rm low}=\sqrt N\exp(-C_A\ell^2/\log\ell)\)（适当固定 C_A），\(K\le\sqrt N L^{O(1)}\)。取 B9 §2 的真实 \(E_{\alpha_*}\) 原始导子分解中所有素数 \(r>1,(r,N)=1,r\le K\) 的那一部分（其非单位修正仅按原 B9 估计，并保留适用的锐/已定义 smoothing kernel），记 \(E_{\rm prime}\)。则在 B20/B21 的 GRH 条件下
\[
 \boxed{E_{\rm prime}=o(N\mathfrak S(N)).}\tag{1}
\]
B9 的低 r 定理对任意导子子集成立（误差 \(O_A(N L^{-A})\) 仍适用），且对于 \(r\) prime⊥N，真实 \(f_r(P)\) 为
\[
 f_r(P)=
 \begin{cases}-1&r|P,\\1/(r-2)&r\nmid P.\end{cases} \tag{2}
\]
理由：r≥3（N 偶），原始 characters sum 对单位 n≡N(r) 等于 r−2、其余单位类为−1；原权 \(\mu(r)/\phi(r)=-1/(r-1)\)，乘 \(\mathfrak S(rN)/\mathfrak S(N)=(r-1)/(r-2)\) 得 (2)。这是 B9 低导子真实局部函数，不是随机近似。非单位 n 修正按 B9 另计 \(O_A(NL^{-A})\) 于 aggregate，不在 (2) 中把零角色改为非零。
于是低 prime r≤R_low 的函数恰是
\[
 C_R-A_R(P),\quad
 C_R=\sum_{\substack{r\le R_{\rm low},\,r\ {\rm prime}\\r\perp N}}\frac1{r-2}\ll\ell,\quad
 A_R(P)=\sum_{\substack{r\le R_{\rm low},\,r\ {\rm prime}\\r\perp N,\,r|P}}(1+1/(r-2))\le2\omega(P).
 \tag{3}
\]
下文严格给出全物理域 \(P=N-n\ge1\) 的
\[
 \sum_{1\le n<N}\Lambda(n)\mu(P)\ll N L^{-\gamma},\qquad
 \sum_{1\le n<N}\Lambda(n)\mu(P)A_R(P)=o(N), \tag{4}
\]
某固定 \(\gamma>0\)。第一条是 B21 的定量端点扩展，第二条是真实有界单 prime 权的加性 marker，不用假设与 μ 独立。

## 2. B20/B21 延伸至 polylogarithmic 端点距离所需的全部参数检查

固定例如 \(C_b=10\)（可任意固定更大），取 \(I\subset[N/L^{C_b},\,N-N/L^{C_b}]\)。先证明原 B20 的 amplified unit 比较对这个 I 统一成立，然后 B21 的 marked、少 mark 证明原样应用。

**Type I 的 global scale 不变。** 仍使用 \(X=N\)、\(U=N^{1/5},E=N^{1/100},Q=N^{9/20}\) 与标准 bands \(f=e^{L^\kappa}\)、\(w=L^{B_*}\)。F(P) 在 P≤N 的全和、progression 大筛 (B20 §2) 不使用 I 有固定比例长度，支持任意短 interval；半整数 Perron 在 P>0≤N 时 \(|\log P-\log(\text{endpoint})|\gg1/N\)（离端点最近整数），对半整数边界取 T=N⁴ 即幂小误差，L1 至多 O(L)（\(\log(b/a)\le O(L)\)）。I 仍 n>U。Vaughan rough 截尾是全体 n≤N 的 smooth part 计数，继续适用；prime-power 误差因 Z=N^o 也不变。T1D 用精确 \(\log n\) 的 Abel：在新 I 上端点 log≤L，总变差≤\(C_b\log L\ll L\)，任意子区间的 Type I estimate 统一。低 conductor Euler 因子只依 PN≤N²，故 B20 §5–6 全部逻辑无变化。

**T3 的可比尺度改变是唯一需要审查的地方。** dyadic d,k>U 在 n∈I 的非空 product block，记 \(X'=MN'\)，则
\[
 N/L^{C_b+O(1)}\ll X'\ll N,\quad
 \nu=-N,\quad |\nu|/X'\in[c,L^{C_b+O(1)}],\quad
 \min(M,N')\ge U/2\gg N^{1/5}.
\]
使用 \(\log N=L\) 定义 B16–19 的所有 graph/model/band 参数（Theorem24 本来是抽象模型，参数 x=N；不需把标准 start 减小到 \((\log X')^\kappa\)）。因 \(X'=N^{1+o(1)}\)，仍有 \(A=d_0 YM,\ B=N',\ AB=d_0YX'=N^{1+o(1)}\)，最短长度 \(\gg N^{1/6}\)。逐项检查：
- **B19 root law/第二规范形**：求和 divisors e|ν、短 u/v 的 Kloosterman 主误差只用 \(|\nu|=N\)、\(A,B\ge N^{1/6}\) 且 A≤B 或交换行；\(\nu/e\) 的 gcd 分割仍 \(\tau(N)=N^{o(1)}\)，其余指数也不变，故保 \(AB N^{-1/600+o(1)}\)。网格错误 \(N^{-1/4000}\) 依然可用。
- **B16–19 几何**：坐标上界是 \(|z_2|\ll AB/|\nu|\le O(d_0Y)\)，第二规范 \(\nu/(AB)\ll L^{C_b+O(1)}/(d_0Y)\)（因 \(d_0Y\gg f\) 指数起始，甚至 o(1)），因此 position 与 goodness surface 导数为 subpower。局部线与模型允许任意实 \(\rho\)，格压缩相位准确，原模型 moment 的 U2/U3 未改（只依 d0,Y,band primes,R_tr）。最终误差 \(AB N^{-1/4000}\) 仍压过 \(AB L^{-2R_{\rm tr}E_*}\)。格分斜率窗宽使用真实 \(|\nu|/(d_0Y M^2)\)，每形状窗只邻 O(1) 块，固定 det/\nu 的整数解差为倍数 P；位置基数仍 \(O(d_0Y)\) 每格窗。故 graph bilinear bound \(O(d_0YX' L^{-D})\) 任意固定 D 成立。
- **B17 major arcs**：q=n r0（n=|\nu|=N）及 Q=q/d≥N≥cX'，单位同余和 gcd-class 与 n/X' 无关。普通 MN' normalized polynomial长度 \(O(X'/d)\)，仍每 residue O(1) 个数；Q≤N L^A，rare prime product moment 以 L=logN 选 k，Q≥N 严格对角保持。N'≥N^.2，sparse Gram (B19) 更容易。Mellin kernel 的 \(w=P_1/(YX')\) 仍在固定紧区间，频率 scale \(X'/\nu\le O(1)\)，没有大 ratio 导数；模型 µ reciprocal 界保持 fixed-polynomial conductor。归一化均方 (6) 可得 \((X')^{-1}L^{-D}\)（rare 用 \(1/\phi(Q)\ll L/N\ll L/X'\)，typical 用 length \(X'\)），总 major arc \(O(X'Y L^{-D})\)。
- **B18 组装**：raw Cauchy 的全局 h 范围改为 O(N/Y)，不再是 X'/Y；这是唯一额外 prefactor，对 \(|T_Y|^2\) 只损 \(N/X'\le L^{C_b+O(1)}\)，仍可由任意 log savings 吸收。固定 a/b 的 h 区间 \(ah-\nu\asymp X'\) 的长度仍 O(X'/Y)，只是中心位置变，\(\tau_4\) 删最大因子 d≤(4X')^.75 的计数 unchanged。comparison 精确 \(\nu|t\)、\(\ell'\) 落模 \(|ν|\) 唯一类、区间长 O(|ν|) 仍 O(1) 候选；primitivity 除 t/\nu 与 t=0 的 \(\ell\ll X'/Y\) 不变；权归一、碰撞和 d0-sum unchanged。故 \(Q_Y^{\rm raw}\ll X'Y L^{-D}\), \(|T_Y|^2\ll NX'L^{-D}\ll N^2 L^{-D}\)。
由此 B19 对 T3 的实际 polylog-ratio blocks 仍成立所需 \(T_3\ll N L^{-A}\)。T3 的截断 Perron \(|t|\le N^4\) 在 n∼X' 的支撑同样 pointwise 幂小误差，且 \(\alpha\) 的 rough threshold U≥N^.2≥\((X')^\delta\)，相位在固定 polynomial height 内。因此 B20 amplified comparison 无损延伸到整个新中心区 I；各 \(\nu/X'\) 比例全部显式核掉。

B21 的 amplifier 装回、few-mark 的 BV/integer Bonferroni 本来对任意 J'⊂[1,N] 的端点成立；全 Cramér signed µ 的 GRH Perron 界亦只需 P≤N、q=eN≤N^1.01，取半整数端点（P 小至 N/L^C 不影响 vertical bound 的 O(N^.8)）。故得到
\(\sum_{n\in I,(n,N)=1}\Lambda(n)\mu(P)\ll N L^{-\gamma}\) 对固定 \(\gamma>0\)，选 \(\gamma\le\gamma_0/2\)（B21 的常数可固定）。非单位项在 Λ 上是 \(O(L^2)\) 的 N-prime powers，两端去掉 n 或 P≤N/L^{C_b} 时每项绝对值≤L，故 \(O(N L^{1-C_b})\)。得 (4) 第一式，**不**用不够的固定小比例端点论证乘发散的 \(\ell\)。

## 3. 加性 marker 的真实乘法拆分、尾与少 mark

以下取 (3) 的 \(A_R(P)\)，为非负加性函数（仅 distinct primes；每项 ≤2）。在单位支撑，
\[
 \sum_{n<N,(n,N)=1}\Lambda(n)\omega(P)^2\ll N\ell^2. \tag{5}
\]
证明：先真素数 n。P 的 prime≥\(N^{1/4}\) 的 distinct 个数≤4，故 \(\omega(P)^2\ll1+\omega_{\le N^{1/4}}(P)^2\)。小 prime p 及不同 p,q 的 product≤\(N^{1/2}\)，与 N 互素（单位支撑）；相应 \(p|P\) 或 \(pq|P\) 是 n≡N mod p/pq 的约化类。Brun–Titchmarsh 对总区间≤N 的 prime-log weighted count 给 \(\ll N/\varphi(p)\) 或 \(N/\varphi(pq)\)（\(\log(N/pq)\ge L/2\)），对角与双和由 \(\sum_{p\le N^{1/4}}1/(p-1)\ll\ell\) 控制。prime powers 的数 \(O(\sqrt N L)\)，每项 Λ≤L、ω(P)²≤O(L²)，故幂小。(5) 亦可在不要求 unit时把以 N 的 prime 为基的 powers 单列。Cramér 情形用 \(\Lambda_w\le c_w\ll\ell\)，以及普通整数的 \(\sum_{P<N}\omega(P)^2\ll N\ell^2\)（按 p,q 的 floor N/(pq)，完全上界），所以
\[
 \sum_{n<N}(\Lambda(n)+\Lambda_w(n)) A_R(P)^2\ll N\ell^3. \tag{6}
\]

在上述 polylogarithmic 中央区，用 B21 的 marked identity。无带内 square 的 \(P=ah\) 选法下恰有 \((a,h)=1\)，故
\(A_R(ah)=A_R(a)+A_R(h)\)。坏 square P 数 \(N/f+N^{o(1)}\)（f 指数起始），每项 \(A_R(P)\le 2\omega(P)\ll L\)，乘 Λ/Λ_w 与 T 的 subpolylog 计数后仍任意 log 小。于是 marked 的每 T 只要处理两类：
- \(A_R(a)=\sum_{i\in T}(1+1/(p_i-2))1_{p_i\le R_{\rm low},\,p_i\perp N}\)。有固定 \(K_0\) 项，每项可作为 \(\xi(a)=\mu(a)\) 的该 band prime weight（除以2保持≤1），其余 primes 仍 \(-1\)；\(\gamma(h)=\mu(h)\rho_T(h)\) 不变，满足 B20 的乘性 ξ。不能遗漏 A_R(a)；此时不像 B22 的 r 大 prime marker 全部在 h。
- \(A_R(h)\) 不全局 bounded，取 cap \(H=L^\epsilon\) 固定小 \(\epsilon>0\)，定义 \(\gamma(h)=\mu(h)\rho_T(h)A_R(h)1_{A_R(h)\le H}/H\)（h 不在正支撑处为0），合法 \(|\gamma|\le1\)。丢失的原绝对权在 \(A_R(P)>H\) 上 ≤\(A_R(P)^2/H\)，因为 \(A_R(h)\le A_R(P)\) 且 \(\sum_{a|P}\rho_T(h)\le1\)（原 Lemma14(iii)）。由 (6) 即 \(O(N L^{-\epsilon}\ell^3)\) 每 T，T 数 \(\ell^{O(K_0)}\) 仍 \(o(N)\)。对保留 cap 的权，B20 任意 log saving 吸收 H 倍和所有 T。得到 marked additive marker 的 prime−Cramer comparison 为 \(o(N)\)。

对 unmarked \(\varpi(P)<K_0\) 部分，用 B21 原 true prime/Cramér 各自正绝对质量 \(\ll N L^{-\gamma}\)（BV/Bonferroni；§2 延伸区间无需变化），以 (6) Cauchy：
\[
 \sum_{n:\,\varpi(P)<K_0}(\Lambda(n)+\Lambda_w(n)) A_R(P)
 \ll (N L^{-\gamma})^{1/2}(N\ell^3)^{1/2}=o(N).
\]
于是整个 polylogarithmic 中央区 \(I\) 的
\[
 \sum_{\substack{n\in I\\(n,N)=1}}(\Lambda(n)-\Lambda_w(n))\mu(P)A_R(P)=o(N). \tag{7}
\]
不假定 A(P) 的全平均 \(\omega(P)\) 与 parity 独立；尾和未标记使用绝对 Cauchy/BT，真正有号部用放大 theorem。

## 4. 直接消去 additive marker 的全 signed Cramér

令 \(w_r=(1+1/(r-2))\), r≤R_low, r⊥N prime。由于 \(|w_r|\le2,\ \mu(rj)=-\mu(j)\) 当 \(r\nmid j\)，r|j 时 μ(P)=0，Cramer 相关恰
\[
 -\sum_{r\le R_{\rm low}\ {\rm prime},\,r\perp N}w_r
       \sum_{\substack{j:\ rj\in N-I\\(j,rN)=1}}\Lambda_w(N-rj)\mu(j).
\]
在单位支撑用 B20 Cramer expansion \(c_w\sum_{e|n,e|\Pi_w}\mu(e)\)，截 \(e\le E=N^{1/100}\)；e-tail 直接回到物理 P，乘 \(A_R(P)\le O(L)\)，故 \(O_A(NL^{-A})\) 仍成立（如 B22 §4 的平凡 n 数与 Rankin，绝对尾不再乘所有 r 的数）。

固定 e,r，若 r|e，则 r|n 且 r|P ⇒r|N，与 r⊥N 矛盾，故**无项**（小 r 与 e 允许重合，但精确删除）。若 \((e,r)=1\)，e⊥N 由单位筛，j≡Nr^{-1} mod e 是单位类，和 B22 (7) 一样展开 e 的角色，再乘 mod rN principal 吸收 \((j,rN)=1\)。统一 q=erN≤\(N^{1.51}\)，j 支撑上界 \(O(N/r)\)（下界 N/(L^{C_b}r)），\(N/r\ge\sqrt N\)，由 B17 §4.1 reciprocal GRH、半整数截断 Perron 和 \(\sigma=3/4\) 给任意子区间的
\[
 \left|\sum_{j:\,rj\in N-I}\mu(j)\chi_e(j)\chi_{0,rN}(j)\right|
 \ll (N/r)^{3/4}N^{1/100}.
\]
对前缀也可统一取该上界：T=N⁵ 的 truncation 大小小于1、vertical bound 用 y≤O(N/r)。χ 归一化的 \(1/\phi(e)\) 保持，不引入 N、r 或 φ(rN) 倍。求和全部 r≤R_low（甚至所有整数）：
\[
 \sum_{r\le R_{\rm low}} (N/r)^{3/4}\ll N^{3/4}R_{\rm low}^{1/4}\ll N^{7/8}.
\]
再乘 e 数≤\(N^{.01}\)、GRH 小幂 \(N^{.01}\)、\(c_w\ll\ell\)，总 \(\ll N^{.895+o(1)}\)。故 signed Cramer A-marker \(\ll_A NL^{-A}\)。由 (7)，中央区真实 \(\Lambda\mu A_R=o(N)\)。

非单位 n 的 Λ 支持 p^j,p|N，总 Λ 权 \(O(L^2)\)，再乘 A≤O(L) 残≤O(L³)。两端 n 或 P≤N/L^{C_b}，\(\Lambda A\le O(L^2)\)，贡献 ≤\(O(N L^{2-C_b})\)。取例如 \(C_b=10\)，证全域 (4) 第二式。这里全端点已明确控制，不是先取 N 极限再忽略固定比例时的 \(\ell\) 因子。

## 5. 接回 B9 全 prime 低、高原始导子

由 B9 §2 的 theorem 任意 subset 版本，\(r\le R_{\rm low}\) 的 prime 子集结论为
\[
 E_{\rm low,prime}=-\mathfrak S(N)\sum_{n<N}\Lambda(n)\mu(P)
 [ C_R-A_R(P) ]+O_A(N L^{-A}).
\]
由 (3),(4)，\(C_R L_\mu(N)\ll \ell N L^{-\gamma}=o(N)\)，而 additive marker 本身 \(o(N)\)。偶 N 的 \(\mathfrak S(N)\) 有绝对正常数下界，故误差小到足以得 \(E_{\rm low,prime}=o(N\mathfrak S(N))\)。

对 \(R_{\rm low}<r\le K,\ r\perp N\) 的 prime 子集，B9 §3 的原 high-conductor absolute bound 可原样限制到它：
\[
 |E_{\rm high,prime}|\ll \mathfrak S(N)
 \sum_{\substack{R_{\rm low}<r\le K\\r\ {\rm prime},r\perp N}}
 \sum_{n<N}\Lambda(n)\mu^2(P)|f_r(P)|+O_A(NL^{-A}).
\]
在真素数 n 上，(2) 给 \(|f_r(P)|\le1_{r|P}+1/(r-2)\)，r|P 即 n≡N mod r 的约化类。r≤K<N^.6 对充分大 N 成立，由 Brun–Titchmarsh \(\sum_{n<N,n\in\mathbb P,n\equiv N(r)}\log n\ll N/\phi(r)\)，所以每 r 的绝对和 \(\ll N/r\)。非平凡 prime powers n：总 Λ 权 \(O(\sqrt N L^2)\)，且 r>R_low=N^{1/2-o(1)} 的 divisor marker ≤2（r³>N），其余 \(\sum1/(r-2)\) 如下小；即使直接用 B9 §3 的 prime-power bound 也足够。以 dyadic r 的 PNT upper \(\#\{r:P<r\le2P\}\ll P/L\)（P≥\(R_{\rm low}\)），块数 \(O(1+\log(K/R_{\rm low}))=O(1+\ell^2/\log\ell)\)，故
\[
 \sum_{R_{\rm low}<r\le K,r\ {\rm prime}}\frac1r\ll
 \frac{1+\ell^2/\log\ell}{L}=o(1).
\]
于是 \(E_{\rm high,prime}=o(N\mathfrak S(N))\)，加低 r 得 (1)。B22 的某实际层强 signed cancellation 没有被当作整个 high primitive primes 的临界加权估；在本稿更宽的 \(N\mathfrak S(N)\) 余量，全部该 prime 区可直接绝对估。**剩余原始导子只差复合 squarefree r 子和，但它并不是本稿已控制的 prime 子和，也可能占主尺度；不据此给出 Goldbach 证明。**

## 6. 有限核验

[verify-B23.mjs](verify-B23.mjs) 与 [verification.json](verification.json) 是实际 V8 运行结果：113739组真实 prime 局部函数和与 C_R−A_R 相同、223363组互素分解加性、98967组 rj 的 μ 精确规则、113739组高 r marker≤2；亦检查 unit r 时无法同时 r|P,r|N−P。局部 marker 的实权比较使用浮点容差，μ/整除为整数精确。这些只验证代数，不证明大筛、GW/BV/GRH 或全复合导子取消。无 Lean 运行声明。
