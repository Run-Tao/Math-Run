# B22：真实 B10 平衡素导子层的临界有号消去（GRH）

2026-12-29｜专门回到 [B10](../../10-resonance-and-bilinear/B10/B10-parity-window-zh.md) 的实际尖斜坡子层，而非另造数学模型。使用 [B20 真实反射 amplified prime–Cramér](../../20-reflected-prime-cramer/B20/B20-reflected-amplified-prime-cramer-GRH-zh.md) 的主定理及 [B21](../../21-reflected-mobius/B21/B21-reflected-mobius-correlation-GRH-zh.md) 的标记机制，通过有界的真实大素因子标记、逐 r 的少标记线性式筛和 Cramér 小模上的 µ 同余和，达到 B10 所需额外 \(1/\log N\) 及 \(\log\log N\) 精度。不使用 \(EH_\mu\) 或未证零点相关；**使用全 Dirichlet L 函数的 GRH 条件**，保留该条件。不宣称优先权或全双曲残差/Goldbach 的证明。

## 1. 还原 B10 的真实量与主结果

严格取 B10 §1 的设定：
\[
 N=\prod_{p\le y}p,\quad L=\log N,\quad\ell=\log L,\quad
 R=\sqrt N/L^B,\ J=N/R,\ \alpha=\sqrt N/L^D.
\]
B,D>0 固定且满足 B9/B10 的原参数条件；\(r\in(R,2R]\) 专取 prime（大 N 时 r>y，因而 r⊥N）；\(P=rj\in I=[N/3,2N/3]\)，\(n=N-P\)。实际 j∈[J/6,2J/3]。令
\[
 M_t(N)=
 \sum_{\substack{r,j:\,R<r\le2R,\ r\in\mathbb P,\ rj\in I\\ (r,j)=1}}
 \Lambda(N-rj)\mu(j)\big(\log(j/J)\big)^t,\qquad t=0,1.
\]
B10 §2 已无条件证明，对 \(H_0,\rho_0\) 为其固定 Dickman kernel 常数，
\[
 E_{\rm sub}=-\ell H_0 M_0-\rho_0 M_1+O_{B,D}(N/(L\ell)).
 \tag{1}
\]
该 E 是 B9 的一个指定 prime-conductor 子层，不是所有 \(E_\alpha\)。本稿新结果：

**在 GRH 条件下存在固定 \(\gamma>0\)，**
\[
 |M_0|+|M_1|\ll_B N L^{-1-\gamma},\qquad
 E_{\rm sub}=o(N/L).\tag{2}
\]
B10 的临界比值 \(P_N(-1)/P_N(1)=o(1/\ell)\) 也由其 §4 的精确等价得到。这里只对现有子层，尚未覆盖 \(r\nmid m\)、其他导子、其他过渡/高 r 层或全 \(E_\alpha\)。B21 全局 \(L_\mu=o(N)\) 自身不能推出 (2)；下面额外的标记和 sieve 精度正是所需。

## 2. 有界的真实 r-marker 可进入原放大 cofactor，不将 r 本身假装成 band prime

任意固定 bounded prime 系数 \(w_r\)（\(|w_r|\le1\)），定义
\[
 A_w(P)=\sum_{\substack{R<r\le2R\\ r\ {\rm prime},\ r|P}}w_r,\qquad
 S_w(I')=\sum_{n:\ P=N-n\in I'}\Lambda(n)\mu(P) A_w(P),
\quad I'\subset I.
\]
因为 \(R^3>N\)，任意 \(P\le N\) 至多有两个这样的**不同** r，故 \(|A_w(P)|\le2\)，且与 P 的平方性无关。取 \(w_r=1\) 或 \(w_r=\log(r/R)\)（后者在 [0,log2]），记 A0 与 A1。

若 \(r|P=rj\)，当 \(r\nmid j\) 时 \(\mu(P)=-\mu(j)\)（j 非 squarefree 两边均0）；当 \(r|j\) 时 \(\mu(P)=0\)。因此**精确**：
\[
 M_0=-S_0(I),\quad
 M_1=-\sum_{n:P\in I}\Lambda(n)\mu(P) A_0(P)\log(P/N) +S_1(I),
\]
因 \(\log(j/J)=\log(P/N)-\log(r/R)\)。不存在把 r²|P 的 μ(P)=0 样本错误赋值非零 μ(j)：定义正好排除这些项。作为独立粗界，若在某一步忘记该滤 r∤j，随 r 的可能 \(r^2|P\) 数≤\(O(N/r^2+1)=O(J/r+1)\)，乘 \(\#r\ll R/L\) 及首端 Λ≤L 后为 \(O(J+R)=\sqrt N L^{O(B)}\)，故亦幂小；正式证明保留精确滤。

只需对任意 \(I'\subset I\) 统一证明 \(S_w(I')\ll N L^{-1-\gamma}\)。则上式的 log(P/N) 在固定 I 上有界且全变差 \(O(1)\)，分部求和原样给 (2) 的 M1。n 非单位 N 的 \(\Lambda(n)\) 支撑至多 p^k,p|N，权总≤\(\omega(N)L=O(L^2)\)；乘 A_w≤2，故先在 n,P 都 N-unit 证明即可。

使用 B21 的标准起始 \(w_1=L^\kappa\) bands，\(f=e^{L^\kappa}\)，每 band prime ≤\(e^{L^\vartheta}\ll R\) 且 ⊥N。因此对放大因子 a∈\(\mathcal A_T\) 的分解 \(P=ah\)，**任何**目标 r 不整除 a，故
\(A_w(ah)=A_w(h)\) 恒等（无须 P squarefree）。在 B21 的 marked identity 中改权：
\[
 \mu(P)A_w(P)\mathcal F_T(P)=
 \sum_{a h=P,a\in\mathcal A_T}\mu(a)\,\mu(h)\,\rho_T(h) A_w(h)
\]
（无带内平方 prime 时精确；平方因素误差按上文 bound≤2）。取 \(\xi(a)=\mu(a)\), \(\gamma(h)=\mu(h)\rho_T(h)A_w(h)/2\) 对 \(0<h\le N\) 定义、域外0，故合法 \(|\gamma|\le1\)。如此**r prime 从始至终只是 bounded cofactor marker，不要求 r 属于放大 bands**。对 \(\Lambda,\Lambda_w\) 的坏平方 P 总误差 \(\ll L(X/f+X^{o(1)})(\log L)^{O(K_0)}\) 小于任何固定 log 目标，乘 A_w≤2 也不改变。于是 B20 对任意固定 D（选 w=L^{B_*}≪f）逐 T 求和得
\[
 \sum_{\substack{n:\ P\in I'\\ (n,N)=1}}
 (\Lambda(n)-\Lambda_w(n))\mu(P) A_w(P)1_{\varpi(P)\ge K_0}
 \ll_{D,B} X L^{-D}.
 \tag{3}
\]
B20 本身只给 marked arbitrary cofactor comparison；关键的额外 \(1/L\) 要求在 unmarked/模型续证明。

## 3. 少标记的实际双线性域：逐 r 筛 j，使绝对量多出 \(1/L\)

令 \(\gamma_0=(\vartheta-\kappa)\log c/\log(8c)>0\)，同 B21。若 \(\varpi(P)<K_0\) 则存在 \(|T'|<K_0\) 使 P⊥\(\Pi=\prod_{i\notin T'}\prod_{p\in\mathcal P_i}p\)。这样的配置数 \(\ll(\log L)^{O(K_0)}\)，任一的 harmonic mass \(\sum_{p|\Pi}1/p=\gamma_0\log L+O_{K_0}(1)\)。因 r>所有 band primes，P⊥Π 等价 j⊥Π。此处若只用 B21 对 n 全体的上界会失去 \(1/L\)，必须计 j 实际长度。

### 3.1 真素数首端的统一两线性式 upper sieve

先去非平凡 prime powers n 的质量：n∈central，个数 \(O(\sqrt N L)\)，\(\Lambda(n)\le L,\ |A_w(P)|\le2\)，总 \(O(\sqrt N L^2)\) 幂小。这覆盖底素数整除 N 的特殊项，不需要用线性式 prime sieve 处理它。真素数 n=N−rj≥N/3。

对固定 r∈(R,2R]、固定 missing bands Π，j∈[J/6,2J/3]，取 \(z=J^{1/100}\)，有 \(2< f <p\le e^{L^\vartheta}<z<r\)，且 \(z\ll N/3\)。以 \(1\le j\le J\) 做统一上筛：
- 对每个 prime \(p\le z\)，n 为真素数 >z 强制 \(N-rj\not\equiv0\pmod p\)，r>z 故唯一禁类 \(j\equiv Nr^{-1}\pmod p\)；
- 若 p∈Π，则 \(j\not\equiv0\pmod p\) 是额外禁类；因 band primes⊥N,r，两个禁类不同且 p>2；
- 若 p|N，第一禁类自然为0，但此 p 不在 Π；包括 p=2 时仍只一个禁类。p=r 不在筛区 \(p≤z\)，没有 line slope 非单位问题。对 z<p≤J 不施限制。

因此所有 prime 的禁类数≤2，<p。使用 [Tao–Teräväinen, Lemma 3.2](https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12663) 的统一 residue-exclusion upper sieve（与 B10 §3(iv) 同工具），对长度 J 的任意这种整数集合，人数 \(\ll J\prod_{p≤z}(1-\nu(p)/p)\)，常数只依禁类数上界2。这里乘积恰
\[
 \prod_{p\le z}(1-1/p)\prod_{p|\Pi}(1-1/(p-1))
 \ll (\log J)^{-1}L^{-\gamma_0}.
\]
故每个 r、Π 的 admissible j 真素数人数 \(\ll J L^{-1-\gamma_0}\)（\(\log J\asymp L\)）；乘 Λ≤L，再乘 \(\#r\ll R/L\)，得 \(N L^{-1-\gamma_0}\)。配置数仅 polyloglog，故取 \(\gamma=\gamma_0/2\) 有
\[
 \sum_{n:\,P\in I'}\Lambda(n) |A_w(P)|\,1_{\varpi(P)<K_0}
 \ll_B N L^{-1-\gamma}.
 \tag{4}
\]
单位、\(\mu^2\)、r∤j 等条件为 upper bound 可删除，不增未控制误差；每 m 的不同 r 分解仍按 \(A_R\) 重计，精确由对 r 求和控制。相比原无放大正计数，该额外 \(L^{-\gamma}\) 是缺标记质量，\(1/L\) 来自 r 的 prime 个数和首端真实 prime sieve 的相对比例；不是假设其余因子分布随机。

### 3.2 Cramér 模型的少标记绝对量

同固定 r，j⊥Π，普通一线性类 upper sieve（p∈Π 只禁止 j=0，其他 prime 无禁类）给人数 \(\ll J\prod_{p|\Pi}(1-1/p)\ll J L^{-\gamma_0}\)。不需要对 n 再筛一次，因为真实 \(\Lambda_w(n)\le c_w\ll\log L\)（w=polylogarithmic）。乘 \(\#r\ll R/L\) 及 missing-band 配置数，得
\[
 \sum_{n:\,P\in I'}\Lambda_w(n)|A_w(P)|\,1_{\varpi(P)<K_0}
 \ll_B N L^{-1-\gamma}.
 \tag{5}
\]
与 (3),(4) 合并，单位支撑上的**全 actual r-marker** prime–Cramér discrepancy 已达 \(N L^{-1-\gamma}\)，强于 \(o(N/(L\ell))\)。

## 4. 全 actual r-marker 的 signed Cramér 模型（直接用高模 GRH µ 正交）

仍先限单位。由 §2 的 μ(P) 关系，
\[
 \sum_{\substack{n:\,P\in I'\\(P,N)=1}}\Lambda_w(n)\mu(P)A_w(P)
 =-\sum_{r\sim R,r\in\mathbb P} w_r
      \sum_{\substack{rj\in I'\\(j,rN)=1}}\Lambda_w(N-rj)\mu(j).
 \tag{6}
\]
这里 r⊥N 是 primorial 实际域事实（r>y），右侧显式排 r∣j。

在单位支撑展开
\(\Lambda_w(n)=c_w\sum_{e|n,e|\Pi_w}\mu(e),\ \Pi_w=\prod_{p≤w,p\nmid N}p\)，取 \(E=N^{1/100}\)。e>E 的总绝对误差（直接回到 (6) 左侧的每 P）：
\[
 \le 2c_w \sum_{n\le N}\sum_{\substack{e|n,e|\Pi_w\\e>E}}1
 \ll N c_w\sum_{\substack{e|\Pi_w\\e>E}}1/e
 \ll_A N L^{-A}\quad \forall A,
\]
由 Rankin 指数 \(1/\log Z\) 控尾、\(\prod_{p≤w}(1+p^{-1+1/\log Z})\ll L^{O(1)}\)，\(E\) 为正幂；乘2来自 A_w(P)≤2。该全局误差绝不再乘 \(\#r\)。

每个 e≤E、r∼R，e⊥rN（因 e 的素数≤w≪R，且 e⊥N），故 \(e\mid N-rj\iff j\equiv N r^{-1}\pmod e\) 是唯一单位类。对任意对应的 j 区间 \(I'/r\subset[J/6,2J/3]\)：
\[
 \sum_{\substack{j\in I'/r\\ j\equiv Nr^{-1}(e)\\(j,rN)=1}}\mu(j)
 =\frac1{\phi(e)}\sum_{\chi\bmod e}
 \bar\chi(Nr^{-1}) \sum_{j\in I'/r}\mu(j)\chi(j)\chi_{0,rN}(j).
 \tag{7}
\]
右侧角色 \(\chi\chi_{0,rN}\) 模 \(erN\le X^{1.51+o(1)}\)，χ 的归一化平均仍是 1/φ(e)，不是 \(\varphi(erN)\) 个角色的非归一化和。主角色 \(rN\) 的因子自动落实 j⊥rN，不需要排容 \(r^2\) 质量近似。

B17 §4.1 的 GRH reciprocal uniform subpower 与截断 Perron（半整数端点，T=X⁵，移至 Re s=3/4，取足够小固定 \(\epsilon\) 在 \((erN(2+T))^\epsilon\)）给每个 χ、任意这样的 j 子区间 \(\ll J^{3/4}X^{1/100}\)，因为 \(erN\le X^{1.52}\)，J≥固定正幂且所有 horizontal 截断幂小。故 (7) 归一化均值也是如此。乘 \(\#r\ll R/L\) 与 \(\#e\le E=X^{.01}\) 和 c_w≪log L 得
\[
 c_w (R/L) E\, J^{3/4}X^{1/100}
 =X^{7/8+.02+o(1)}=X^{.895+o(1)}.
\]
这是严格幂节约（例如 \(\ll X^{.91}\) 足够）；不假设在高 conductor r 的 AP 中 Λ–μ 的未知分布，实际只用 Cramer 展开后 µ(j) 的 twisted one-variable Dirichlet series。结合 e 截尾，(6) 是 \(O_A(XL^{-A})\) 任意固定 A（仍在 GRH 条件下）。所有步骤支持 \(w_r\) 任意固定 bounded 权（包含 \(\log(r/R)\)），端点 \(I'\) 任意子区间，故可安全后续 Abel。

## 5. 结论与实际 B10 桥接

由 (3)–(7) 及最初非单位 prime-power 处理，
\[
  S_w(I')\ll_B X L^{-1-\gamma}\qquad(I'\subset[N/3,2N/3])
\]
界统一。因此 §2 的 \(M_0\) 同界，\(M_1\) 的 A0(P)\(\log(P/N)\) 用同一任意 I' 的 estimate 分部求和，\(\log(P/N)\) 在 I 有界/有界变差；A1 已是另一固定 bounded r-weight。这给 (2) 第一式。代入 B10 (1)，\(H_0,\rho_0\) 固定，
\[
 E_{\rm sub}\ll_{B,D} N\ell\,L^{-1-\gamma}+N/(L\ell)
          =o(N/L).
\]
同时原 B10 正总质量 \(P_N(1)\asymp N\ell/L\)，误差 \(O(N/(L\ell))\)，故其真正尖层奇偶频率比 \(P_N(-1)/P_N(1)=o(1/\ell)\)；不是把单层无号集中误认成 parity 签名。

这次得到的子层正是原 B10 的 primorial N、r∼\(\sqrt N/L^B\)、j 自然区间及锐斜坡核；没有缩窄到另一个测试模型。**仍只处理该子层**、且利用 GRH 条件性的 B20。不包含其他 r 大小、复合导子、r 不整除 P 的过渡项、或 B13 的整个双曲 \(E_\alpha\) 的 pointwise 控制。不应外推至全强 Goldbach。

## 6. 实验核验（非证明）

[verify-B22.mjs](verify-B22.mjs) 与 [verification.json](verification.json) 保存实际运行。213848组严格 r-marker μ 关系及 M1 对数重写（其中 log 检查浮点容差1e−12）、27305组真实拆 j/R 对数等式、170个 r²|P 被 μ(P) 自动清零样本、213848组 A_R≤2 检验、756个逐 prime 局部类数（含340个 p|N 合并情况）、259个 e 同余唯一单位类，全部通过。小 N 选取适合有限枚举的 R 区间，不能冒充渐近真参数结果。未运行 Lean，不声称形式化验证。
