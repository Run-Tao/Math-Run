# B40：跨有限多个反射中心的真素数支撑谱删减界及共同重权障碍（GRH）

2026-12-29｜从 [B39 per-N ultra-rough model](../../39-ultrarough-bv-barrier/B39/B39-ultrarough-all-band-bv-model-GRH-zh.md) 转向**同一个真正素数序列**的 cross-N 结构。本稿首先对 actual prime n、actual prime N_i−n 的删集证明一个非平凡 polynomial-conductor spectral norm bound（所有指定有限多个反射中心一起）。由此可在同一真 prime support 上构造共同重权，删掉全部这些中心的 prime pairs 仍精确匹配每宏观短块的全部 low-conductor character moments，并支付任意区间前缀误差。polylog conductor 时重权真非负；polynomial range 仅 signed（有明确 L²、negative mass 控制），不能假设非负。**这不是原 Λ、不证明任何指定 Ni exceptional、也不从“删集可小”推得“删集非空”。** 它给 cross-N/prime-support 的明确可证约束以及仍需的更强正性/相关性。

## 1. Setting 与 theorem（真实素数，多个中心）

X→∞，固定有限 r≥1，取 r 个偶整数 \(N_i\asymp X\)（允许随 X 变），共同实整数 interval I 长度 \(|I|\asymp X\)，且对全部 n∈I、i，
\[
 c_*X\le n,\ N_i-n\le C_*X
\]
（同时两者下界也≥c_*X，固定 0<c_*<C_*）。令
\[
 \mathcal P(J)=\{n\in J:n\ {\rm prime}\},\quad
 D_i(J)=\{n\in\mathcal P(J):N_i-n\ {\rm prime}\},\quad
 D(J)=\cup_iD_i(J),\ S(J)=\mathcal P(J)\setminus D(J).
\]
均为**真 primes**；actual Λ(n)=log n 在 P(J) 上，proper powers **不**定义为 prime。设 H=X^γ，固定 γ=3/4，分 I 为固定不交 blocks J（各长介于 H 与2H+O(1)，末不足 H 的块并入前块，I≍X）。以下也可用于单个宏观 J（|J|≍X）。

令 \(\mathcal X_Q\) 是所有 conductor ≤Q 的 primitive Dirichlet characters（含 conductor1 trivial），不重复同一个 induced character。其数量 \(K\ll Q²\)。任意 coefficients cχ，\(F(n)=\sum_{\chi\in\mathcal X_Q}c_\chi \chi(n)\)，\(\|c\|_2²=\sum|c_\chi|²\)。
**谱定理（全部 Dirichlet GRH）：** 给定任意固定 0<ρ<1 及 r，存在固定 α>0（可很小），Q=X^α，且 α+γ<1，使每一 block J 一致
\[
 \begin{split}
 \sum_{n\in\mathcal P(J)}\Lambda(n)|F(n)|²
       &=(|J|+{\rm error})\|c\|_2²,\qquad |{\rm error}|=o(|J|),\\
 \boxed{\sum_{n\in D(J)}\Lambda(n)|F(n)|²
       \le \rho |J|\|c\|_2².} &
 \end{split}\tag{1}
\]
因而 \(\sum_{S(J)}\Lambda|F|²\ge(1-\rho-o(1))|J|\|c\|²\)。第一行解释为 quadratic form 的 uniform relative error，不声称各 c 的误差数完全同一个。此为 actual **multi-center deletion Gram** upper bound，比粗 \(K\sum_D\Lambda\) 强很多。

## 2. 真素数 Gram 与 disjoint-conductor sieve primes

对 distinct primitive χ,ψ（可能不同 moduli），\(\bar\chi\psi\) 在公倍模非主：若 quotient 为 principal，则两 primitive 都 induce 同一 character，故 conductor 与 primitive equality 强制相同。包含 conductor1 无异常。GRH Dirichlet PNT 对 q≤X^{O(1)} 的所有 characters 及任意当前 J 的前缀差：
\[
 \sum_{n\in\mathcal P(J)}\Lambda(n)\bar\chi(n)\psi(n)
   =1_{\chi=\psi}|J|+O(\sqrt X L²).
\]
原 \(\Lambda\) PNT 中 proper prime powers≤O(√X L²) 单列去掉；所有实际 prime n≫Q，χ 取0的 exceptional conductor primes 不在 J。K×K Hermitian Gram operator error 由行绝对和≤\(K\sqrt X L²\ll X^{1/2+2\alpha+o(1)}\)；选 \(1/2+2\alpha<\gamma\) 即 full Gram≈|J|。

删集谱界更强的关键是选**不与任何 character conductor 共享 prime** 的 sieve band。
依次选 fixed H_* large 使 \(e^{-H_*}<\rho/(8r)\)，再选 fixed even m 使 \((H_*+1)^{m+1}/(m+1)!<\rho/(8r)\)，再选 β>0 很小（例如 \(\beta=(\gamma-1/2)/(8(m+2))\)），并令 \(\alpha=\beta e^{-H_*}\)。则
\[
 0<\alpha<\beta,\quad
 1/2+2\alpha+m\beta<\gamma,\quad \alpha+\gamma<1.
\]
对每个 i 设 \(\mathcal R_i=\{p:X^\alpha<p≤X^\beta,\ p\nmid N_i\}\)。这些 primes 全大于 Q，故与任意 χ,ψ 模互素。有 \(\sum_{p\in\mathcal R_i}1/(p-1)=H_*+o(1)\)（Mertens，p|N_i 删的 harmonic≤O(L/X^α)=o(1) uniformly i）。任意 fixed r 不随 X 增长。真 n 与 N_i−n 均宏观≫p；若 n∈D_i，显然没有 \(\mathcal R_i\) 中 prime p 除 \(N_i-n\)。因此
\[
 1_{D_i(J)}(n)\le 1_{P_i\perp\Pi_i}
    \le B_m(P_i):=
       \sum_{\substack{d|P_i,\ d|\Pi_i\\\omega(d)\le m}}\mu(d),
 \quad P_i=N_i-n,\ \Pi_i=\prod_{p\in\mathcal R_i}p .
\]
even Bonferroni upper 非负（适用于每实际 n），故可乘 \(\Lambda(n)|F(n)|²\)。所有 d≤\(X^{m\beta}\)，d⊥N_i 及所有 χ moduli。

## 3. actual prime AP × spectral characters

固定 d 上写 prime n≡N_i mod d（reduced），用 characters \(\eta\bmod d\) 的 **归一化平均** 1/φ(d)。因 d 与 χ,ψ 导子公倍模互素，CRT 因子独立，
\(\bar\chi\psi\,\eta\) 为 principal iff χ=ψ 且 η principal；若 distinct primitive χ,ψ 无法被只含 disjoint primes 的 η 消去。combined modulus≤\(X^{2\alpha+m\beta}\)，GRH PNT uniform（prime powers remove as above）。故
\[
 \sum_{\substack{n\in\mathcal P(J)\\n\equiv N_i(d)}}
       \Lambda(n)\bar\chi(n)\psi(n)
  =1_{\chi=\psi}\frac{|J|}{\phi(d)}+O(\sqrt X L²).
\]
**没有** χ modulo d 的个数 factor，因归一平均。乘 coefficients c、展开 |F|²，\((\sum|c|)^2≤K\|c\|²\)，得到
\[
 \sum_{n\in D_i(J)}\Lambda(n)|F(n)|²
 \le |J|\|c\|²
       \sum_{\substack{d|\Pi_i\\\omega(d)\le m}}\frac{\mu(d)}{\phi(d)}
      +O\big(X^{1/2+2\alpha+m\beta+o(1)}\|c\|²\big).
\]
d 的计数≤X^{mβ}（每 factor≤X^β），不误用每 d 的 GRH error 去当 main。所选 γ 使 error=o(|J|)。由于 \(\omega(d)\le m\) 已保证 product support，不存在额外隐藏 d 截断，主系数正是 truncated product：
\[
 \sum_{\omega(d)\le m,d|\Pi_i}\mu(d)/\phi(d)
 \le \prod_{p\in\mathcal R_i}(1-1/(p-1))
          +\frac{(H_*+o(1))^{m+1}}{(m+1)!}
 \le \rho/(2r)
\]
对大 X（product≈e^{-H_*}）。其中 upper tail由 even Bonferroni 作用于 independent Bernoulli variables with probs 1/(p-1)，或 elementary symmetric expansion 给精确夹；无需假设实际 prime phases 独立。error o(|J|) 后每 i ≤ρ/r，union D(J) 正 upper 相加，得 (1)。**纯实际 prime-support 与多个真实反射中心**，未使用 B39 model 或假设 center 间随机。

补充 parameter tradeoff（r=1）：若 \(H=\log(\beta/\alpha)\) fixed，m even，d-error 条件 \(2\alpha+m\beta<\gamma-1/2\)，truncated diagonal coefficient 实际趋 \(\sum_{j=0}^m(-H)^j/j!\)（weights max o(1)，fixed-degree distinct factors）。例如 macro J γ=1,m=2、H=1给 .5，\(\alpha<1/[4(1+e)]\approx.0672\)；当 H 小时对任何 α<1/8 仍可取得某 strict nontrivial <1 的 single-center spectral bound。short blocks γ=.75 的同型范围较小。本稿主要命题用 tiny α 以允许任意小 ρ 与有限 r，不声称对 Q close sqrtX。

## 4. 共同重权：exact character moments on blocks，signed polynomial range

每 block J，\(\lambda_n=\Lambda(n)\) for n∈ P(J)（正）。删除全部 D(J)（所有 centers 的 actual pair primes），保持同一 survivors S(J)。删质量
\[
 M_J=\sum_{n\in D(J)}\Lambda(n)\ll_r |J|\ S_{\max}/L
      \ll_r |J|\ell/L,
 \quad S_{\max}=\max_i\mathfrak S(N_i)\ll\ell .
\]
证法 uniform two-linear form positive sieve counting n、N_i−n both prime in J（length H, n,P macro X），sieve endpoint H^.01，禁同/异两类 local factors如 B27/B32，sieve floor errors幂小，log H≍L；乘Λ≤L。r finite union。这里真正用删集 prime support，不能把所有 rough P 质量误代 M_J。

设
\[
 G_{\chi,\psi}=\sum_{n\in S(J)}\lambda_n\bar\chi(n)\psi(n),
 \qquad d_\chi=\sum_{n\in D(J)}\lambda_n\bar\chi(n).
\]
(1) 给 \(\lambda_{\min}(G)\ge(1-\rho-o(1))|J|>0\)。取唯一 c=G^{-1}d，记 \(g(n)=\sum_\psi c_\psi\psi(n)\)。character 家族对共轭封闭，\(G_{\bar\chi,\bar\psi}=\overline{G_{\chi,\psi}},d_{\bar\chi}=\bar d_\chi\)，唯一性⇒\(c_{\bar\chi}=\bar c_\chi\)，所以 g(n) **real**。定义 common weight \(a(n)=\lambda_n(1+g(n))\) on S(J)，其余0。由线性代数**exact**
\[
 \sum_{n\in S(J)}a(n)\bar\chi(n)
 =\sum_{n\in\mathcal P(J)}\lambda_n\bar\chi(n)
 \qquad(\chi\in\mathcal X_Q). \tag{4}
\]
这匹配的是原 Λ 在真正 prime n 上的 character moments（非 prime powers）。每 block 共同 weight 对全部 r 个 centers 同时无 true prime counterpart（supports S(J)）。Q polynomial 时**signed weights**，不冒称非负。

L² control 直接来自谱 lemma 而非 crude K M_J：对 unit coefficient vector v，
\[
 |v^*d|^2\le M_J\sum_{n\in D(J)}\lambda_n
       |\sum_\psi v_\psi\psi(n)|²
 \le \rho |J| M_J.
\]
故 \(\|d\|²≤\rho |J| M_J\)。于是
\[
 \boxed{\sum_{n\in S(J)}\lambda_n |g(n)|²
       =d^*G^{-1}d
       \le\frac{\rho}{1-\rho-o(1)}M_J.}\tag{5}
\]
negative mass 上界：对实 t，\((-1-t)_+\le t²/4\)（t<-1 时 \(((-t)-2)^2\ge0\)），故
\[
 \sum_n(-a(n))_+ \le \frac14\frac{\rho}{1-\rho-o(1)}M_J.
\]
此为真实 small average/negative-mass bound，**不能**由 L²推出 pointwise nonnegative；poly Q 下 \(g(n)\) sup 可增长。若有必要可 clip negative，这会破坏 exact moments，本文不声称 clip 后仍 exact。

**polylog conductor 的真非负版本**：若改 \(Q_0=L^c\) 固定 0<c<1/2，K≪L^{2c}（上谱证明仍可使用其子家族），crude \(\|d\|≤\sqrt K M_J\) 及 sup |g(n)|≤√K‖c‖ 得
\[
 \sup_{n\in S(J)}|g(n)|\ll K M_J/|J|
       \ll L^{2c-1}\ell=o(1).
\]
所以这些共同重权真正 **nonnegative**，甚至 \(a(n)=(1+o(1))\Lambda(n)\) on surviving primes。它们删掉 D 的 exact target pairs、保留原真 prime 支撑的子集并 match all q≤Q0 char moments。非负声称仅此 polylog range。

## 5. 任意区间/前缀的实际 aggregate AP 误差

每 q≤Q 的任意 Dirichlet character 由 conductor≤q 的 primitive 诱导；在 J 的真实 prime n≫Q 上，induced 与 primitive 值相同（mod q 的非单位 primes 不在 J）。由 (4) 与 character orthogonality，完整块 J 的每个 reduced AP count 精确匹配原真 prime Λ weight。conductor1 包含其中保证 total mass exact。

对任意区间 \(I'\subset I\)，完整块精确，其余至多两个边缘块部分。每个 J 的 L¹ correction
\[
 \sum_{n\in J}|a(n)-\Lambda(n)1_{n\ {\rm prime}}|
  \le M_J +\Big(\sum_S\lambda_n\Big)^{1/2}
             \Big(\sum_S\lambda_n |g(n)|²\Big)^{1/2}
  \ll |J|\ll H
\]
由 (5) 与 GRH total prime mass。于是
\[
 \boxed{\sum_{q≤Q}\max_{(b,q)=1}\sup_{I'\subset I}
  \left|\sum_{\substack{n\in I'\\n\equiv b\bmod q}}
       [a(n)-\Lambda(n)1_{n\ {\rm prime}}]\right|
 \ll QH=X^{\alpha+\gamma+o(1)}=o(XL^{-A}).}\tag{6}
\]
任意 A（固定 α+γ<1）。polylog Q likewise。原 true prime Λ AP main on q≤Q 本由 GRH PNT 单模误差 \(O(\sqrt X L²)\) 和 Q sum 省幂，所以这些共同 weights 亦满足相应 ordinary maximal AP/BV main（只至所证 Q，不等于 √X level）。其 prime counterparts 在给定有限 centers 的支持 exact 被删去；如果测试使用 Λ(N_i−n) 而包含 proper prime powers，**不能**称全 Λ convolution严格0，只称 true primes pair eliminated。本文模型使用真正的 prime supports，却已经重权且删 n，绝不是原同一 Λ 序列。

## 6. 范围、障碍及下一真实谱目标

(1) 是 actual prime-n/multi-center deletion Gram upper，不是假想 weights；它指出有限多个 actual Goldbach counterpart sets 即使被共同删去，在 small polynomial conductor **quadratic spectral tests** 中也可以很难察觉。B39 per-N model 的 support 不是 prime；B40 的 polylog nonnegative version 把障碍推进到 actual-prime-supported common weights 并含 maximal prefixes，保留所有固定 centers 同时，精确 character moments on blocks。polynomial version 有 exact moments 与 L² correction，但仅 signed。

该结果**不能**证明某个 D_i 非空，更不能从少量/大量真实 exceptional centers 自动反证。若 N_i exceptional，D_i 为空，谱上界 trivially 成立。Varying centers over r→∞ 也未获统一（α,β,m 依 fixed r）。要利用真 prime support 排除这个模型，需要能够用于原 unmodified Λ、关键 ≥sqrtN 或全部 ad hoc prime-pair supports 的新相关性/正性，而不是只基于 low-conductor positive definite/AP information。更强的 spectral/Jacobian 引理例如控制 deleted operator 对更高 conductors 或控制正锥所需 uniform L1 leverage；普通 L² 小并不提供 polynomial range 的非负 exact matching，故本稿不冒称 nonnegative polynomial Q。可考虑 weighted Selberg upper sieve 的更一般 local quadratic operator，或真实跨 N rough parity joint correlation，但尚欠证明。

## 7. 有限核验

[verify-B40.mjs](verify-B40.mjs)、[verification.json](verification.json)：实际 V8 执行 1408 个 distinct primitive real-character CRT orthogonality（完整 reduced residues），4 个 exact rational Bonferroni product bounds，16 个 exact rational moment reweighting checks，106 个 finite common-prime-supported surviving examples（测试用 unit weights，非真Λ渐近）。全部通过，无Lean；有限代数 checks 不代替 GRH spectral estimate 或 actual prime distribution theorem。
